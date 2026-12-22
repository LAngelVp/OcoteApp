from uuid import UUID, uuid4

from sqlalchemy import String, cast, select

from app.core.errors import CommandError
from app.core.evidence import validate_content
from app.models.operations import EvidenceFile, Task, TaskHistory
from app.services import operations as service
from app.services.administration import check_version
from app.services.identity import audit


def store(request, db, *, department_id=None, captured=None, historical=False):
    from app.services.object_integrations import configured_store

    return getattr(request.app.state, "evidence_store", None) or configured_store(
        db, request, department_id=department_id, captured=captured, historical=historical
    )


def view(record):
    from app.core.file_validation import scan_metadata

    return {
        field: getattr(record, field)
        for field in (
            "id",
            "created_at",
            "task_id",
            "uploaded_by",
            "original_name",
            "media_type",
            "size_bytes",
            "sha256",
        )
        } | {"scan_engine": record.scan_engine, "scan_version": record.scan_version,
            **scan_metadata(record.scan_version)}


def withdrawn_query():
    return select(TaskHistory.id).where(
        TaskHistory.task_id == EvidenceFile.task_id,
        TaskHistory.event_type == "evidence_added",
        TaskHistory.after_data["command"].astext == "evidence_withdrawn",
        TaskHistory.after_data["evidence_id"].astext == cast(EvidenceFile.id, String),
    ).correlate(EvidenceFile).exists()


def active_query(task_id):
    return select(EvidenceFile).where(EvidenceFile.task_id == task_id, ~withdrawn_query())


def withdrawn(db, record):
    return db.scalar(select(TaskHistory.id).where(
        TaskHistory.task_id == record.task_id, TaskHistory.event_type == "evidence_added",
        TaskHistory.after_data["command"].astext == "evidence_withdrawn",
        TaskHistory.after_data["evidence_id"].astext == str(record.id),
    ).limit(1)) is not None


def list_views(db, records):
    identities = {str(record.id) for record in records}
    if not identities:
        return []
    updates = list(db.scalars(select(TaskHistory).where(
        TaskHistory.event_type == "evidence_added",
        TaskHistory.after_data["command"].astext == "evidence_description_changed",
        TaskHistory.after_data["evidence_id"].astext.in_(identities),
    ).order_by(TaskHistory.created_at, TaskHistory.id)))
    descriptions = {
        item.after_data["evidence_id"]: item.after_data["description"] for item in updates
    }
    return [{**view(record), "description": descriptions.get(str(record.id), "")}
            for record in records]


def change_record(db, user, identity, expected_version):
    service.permit(user, "admin", "lider", "colaborador")
    record = db.get(EvidenceFile, identity)
    if record is None:
        raise CommandError(404, "RESOURCE_NOT_FOUND")
    plan, _objective, task, _child = service.task_context(db, user, record.task_id)
    service.open_task(plan, task)
    check_version(task, expected_version)
    if withdrawn(db, record):
        raise CommandError(409, "EVIDENCE_WITHDRAWN")
    return record, task


def evidence_event(db, user, record, task, request, command, reason, **details):
    db.add(TaskHistory(
        task_id=task.id, actor_id=user.id, event_type="evidence_added", reason=reason,
        before_data={"evidence_id": str(record.id), "version": task.version - 1},
        after_data={"command": command, "evidence_id": str(record.id),
                    "version": task.version, **details},
        request_id=UUID(request.state.request_id),
    ))
    audit(db, request, "administration_changed", actor=user.id, entity="evidence_files",
            entity_id=record.id, before={"task_version": task.version - 1},
            after={"command": command, "task_id": str(task.id), "task_version": task.version,
                 "reason": reason, **details})


def change_metadata(db, user, identity, body, request, *, withdraw=False):
    record, task = change_record(db, user, identity, body.expected_version)
    service.bump(db, task)
    command = "evidence_withdrawn" if withdraw else "evidence_description_changed"
    details = {} if withdraw else {"description": body.description}
    evidence_event(db, user, record, task, request, command, body.reason, **details)
    db.flush()
    return {"evidence": {**view(record), **details, "withdrawn": withdraw},
            "task": service.task_view(db, task, user)}


def replace(db, user, identity, expected_version, content, name, media_type, reason, request):
    record, _task = change_record(db, user, identity, expected_version)
    result = attach(db, user, record.task_id, expected_version, content, name, media_type, request)
    task = db.get(Task, record.task_id)
    evidence_event(db, user, record, task, request, "evidence_withdrawn", reason,
                   replacement_id=str(result["evidence"]["id"]))
    db.flush()
    return result


def attach(db, user, identity, expected_version, content, name, media_type, request):
    service.permit(user, "admin", "lider", "colaborador")
    settings = service.configuration(db)
    plan, objective, task, _ = service.task_context(db, user, identity)
    service.open_task(plan, task)
    check_version(task, expected_version)
    try:
        storage = store(request, db, department_id=objective.department_id)
        from app.core.evidence import policy_metadata

        policy = policy_metadata(settings, storage)
        enabled = [entry["code"] for entry in policy["allowed_types"]]
        if not enabled:
            raise CommandError(415, "INVALID_EVIDENCE_TYPE")
        media_type = validate_content(content, name, media_type,
                          policy["upload_limit_bytes"], enabled)
        key, digest, scan_version = storage.publish(content)
    except CommandError as error:
        from app.services.platform import reject_file

        reject_file(db, request, user, error, "evidence")
    from app.core.file_validation import scan_metadata

    metadata = scan_metadata(scan_version)
    db.info.setdefault("rollback_files", []).append(storage.path(key))
    record = EvidenceFile(
        id=uuid4(),
        task_id=task.id,
        uploaded_by=user.id,
        original_name=name,
        storage_key=key,
        storage_config_id=getattr(storage, "configuration_id", None),
        storage_config_version=getattr(storage, "configuration_version", None),
        media_type=media_type,
        size_bytes=len(content),
        sha256=digest,
        scan_engine=metadata["validation_mode"],
        scan_version=scan_version,
        scanned_at=service.instant(db),
    )
    before = service.state(task)
    db.add(record)
    service.bump(db, task)
    db.flush()
    from app.models.operations import TaskHistory

    db.add(
        TaskHistory(
            task_id=task.id,
            actor_id=user.id,
            event_type="evidence_added",
            before_data={"version": before["version"]},
            after_data={
                "evidence_id": str(record.id),
                "version": task.version,
                "sha256": digest,
                "size_bytes": len(content),
            },
            request_id=UUID(request.state.request_id),
        )
    )
    audit(
        db,
        request,
        "administration_changed",
        actor=user.id,
        entity="evidence_files",
        entity_id=record.id,
        after={"task_id": str(task.id), "sha256": digest, "command": "evidence_added"},
    )
    db.flush()
    return {"evidence": view(record), "task": service.task_view(db, task, user)}


def available(db, user, identity, request, task_id=None):
    record = db.get(EvidenceFile, identity)
    if record is None or (task_id is not None and record.task_id != task_id):
        raise CommandError(404, "RESOURCE_NOT_FOUND")
    service.visible(db, Task, record.task_id, user)
    if withdrawn(db, record):
        raise CommandError(404, "RESOURCE_NOT_FOUND")
    path = store(request, db, captured=record.storage_config_id, historical=True).available(
        record.storage_key, record.size_bytes, record.sha256
    )
    return record, path
