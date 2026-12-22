from typing import Annotated, Literal
from urllib.parse import quote, unquote
from uuid import UUID

from fastapi import APIRouter, Depends, Header, Query, Request
from fastapi.responses import FileResponse, Response
from sqlalchemy import func, select
from starlette.concurrency import run_in_threadpool

from app.core.errors import CommandError
from app.models.identity import WorkflowStage
from app.models.operations import AnnualPlan, EvidenceFile, Objective, Subtask, Task
from app.routers.operations import Limit, page
from app.schemas.operations import EvidenceChange
from app.services import evidence
from app.services import operations as service
from app.services.identity import CurrentUser, Database, audit

router = APIRouter(prefix="/api/v1", tags=["execution"])


def filters(
    annual_plan_id: UUID | None = None,
    department_id: UUID | None = None,
    objective_id: UUID | None = None,
    assignee_id: UUID | None = None,
    stage_id: UUID | None = None,
    priority_id: UUID | None = None,
    punctuality_status: Literal["on_time", "late", "pending", "overdue"] | None = None,
    f9_filters: Annotated[str, Query(max_length=8192)] | None = None,
):
    return {
        "annual_plan_id": annual_plan_id,
        "department_id": department_id,
        "objective_id": objective_id,
        "assignee_id": assignee_id,
        "stage_id": stage_id,
        "priority_id": priority_id,
        "punctuality_status": punctuality_status,
        "f9_filters": f9_filters,
    }


Filters = Annotated[dict, Depends(filters)]


def task_query(db, user, selected):
    query = service.task_query(
        user, **{key: value for key, value in selected.items()
             if key not in {"punctuality_status", "f9_filters"}}
    )
    if selected["punctuality_status"]:
        query = service.punctuality_filter(query, selected["punctuality_status"], db)
    if selected.get("f9_filters"):
        from app.services.collaboration import execution_filter

        query = execution_filter(db, user, query, selected["f9_filters"])
    return query


@router.get("/kanban")
def kanban(
    user: CurrentUser,
    db: Database,
    selected: Filters,
    limit: Limit = 25,
    lane_id: UUID | None = None,
    cursor: UUID | None = None,
):
    query = task_query(db, user, selected)
    stages = (
        select(WorkflowStage)
        .where(WorkflowStage.is_active)
        .order_by(WorkflowStage.position, WorkflowStage.id)
    )
    if lane_id:
        stages = stages.where(WorkflowStage.id == lane_id)
    columns = []
    for stage in db.scalars(stages):
        scoped = query.where(Task.stage_id == stage.id)
        count = db.scalar(select(func.count()).select_from(scoped.subquery()))
        rows, following = page(db, scoped, Task, limit, cursor)
        columns.append(
            {
                "stage": service.state(stage),
                "count": count,
                "items": [service.task_view(db, row, user) for row in rows],
                "next_cursor": following,
            }
        )
    return {"columns": columns}


@router.get("/timeline")
def timeline(
    kind: Literal["plan", "objective", "task", "subtask"],
    user: CurrentUser,
    db: Database,
    selected: Filters,
    limit: Limit = 50,
    cursor: UUID | None = None,
):
    task_selection = task_query(db, user, selected)
    task_ids = task_selection.with_only_columns(Task.id)
    if kind in {"plan", "objective"}:
        service.permit(user, "admin", "gerente", "lider")
        objectives = service.scope(select(Objective), Objective, user)
        for column, key in [
            (Objective.annual_plan_id, "annual_plan_id"),
            (Objective.department_id, "department_id"),
            (Objective.id, "objective_id"),
        ]:
            if selected[key]:
                objectives = objectives.where(column == selected[key])
        if any(
            selected[key]
            for key in (
                "assignee_id", "stage_id", "priority_id", "punctuality_status", "f9_filters"
            )
        ):
            objectives = objectives.where(
                Objective.id.in_(task_selection.with_only_columns(Task.objective_id))
            )
        if kind == "objective":
            model, query = Objective, objectives
        else:
            model, query = AnnualPlan, service.scope(select(AnnualPlan), AnnualPlan, user)
            if selected["annual_plan_id"]:
                query = query.where(AnnualPlan.id == selected["annual_plan_id"])
            if any(value for key, value in selected.items() if key != "annual_plan_id"):
                query = query.where(
                    AnnualPlan.id.in_(objectives.with_only_columns(Objective.annual_plan_id))
                )
    elif kind == "subtask":
        model, query = Subtask, select(Subtask).where(
            Subtask.task_id.in_(task_ids), Subtask.cancelled_at.is_(None))
    else:
        model, query = Task, task_selection
    rows, following = page(db, query, model, limit, cursor)
    items = []
    for row in rows:
        value = service.state(row)
        task = row if kind == "task" else db.get(Task, row.task_id) if kind == "subtask" else None
        if task:
            from app.services.collaboration import task_indicators

            objective = db.get(Objective, task.objective_id)
            value.update(
                collaboration=task_indicators(db, user, task),
                scope_department_id=objective.department_id,
                scope_assignee_id=task.assignee_id,
                task_id=task.id,
            )
            value.update(service.timeliness(row, service.instant(db), service.timezone(db)))
        elif kind == "objective":
            value["scope_department_id"] = row.department_id
        items.append({**value, "row_type": kind})
    return {
        "items": items,
        "next_cursor": following,
        "organization_timezone": str(service.timezone(db)),
    }


@router.get("/tasks/{identity}/evidence")
def evidence_list(
    identity: UUID, request: Request, user: CurrentUser, db: Database,
    limit: Limit = 5, cursor: UUID | None = None
):
    service.visible(db, Task, identity, user)
    rows, following = page(
        db,
        evidence.active_query(identity),
        EvidenceFile,
        limit,
        cursor,
    )
    configured = False
    validation = {}
    from app.core.evidence import policy_metadata

    settings = service.configuration(db)
    policy = policy_metadata(settings)
    try:
        _, objective, _, _ = service.task_context(db, user, identity)
        storage = evidence.store(request, db, department_id=objective.department_id)
        from app.core.file_validation import LABELS, StructuralOnly, WindowsDefender

        selected = ("windows_defender" if isinstance(storage.scanner, WindowsDefender)
                else "structural_only" if isinstance(storage.scanner, StructuralOnly)
                else "clamav")
        validation = {"validation_mode": selected, "validation_label": LABELS[selected],
                  "antimalware_verified": selected != "structural_only"}
        policy = policy_metadata(settings, storage)
        configured = bool(policy["allowed_types"])
    except CommandError:
        pass
    from app.services.read_labels import task_actors

    task = service.visible(db, Task, identity, user)
    return {
        "items": task_actors(db, task, evidence.list_views(db, rows), "uploaded_by"),
        "next_cursor": following,
        **policy,
        "uploads_configured": configured,
        **validation,
    }


@router.post("/tasks/{identity}/evidence", status_code=201)
async def upload(
    identity: UUID,
    request: Request,
    user: CurrentUser,
    db: Database,
    expected_version: Annotated[int, Query(ge=1)],
    file_name: Annotated[str, Header(alias="X-File-Name", max_length=1024)],
):
    name = unquote(file_name, errors="strict").strip()
    content = await request.body()
    return await run_in_threadpool(
        evidence.attach,
        db,
        user,
        identity,
        expected_version,
        content,
        name,
        request.headers.get("content-type", "").split(";", 1)[0].strip().lower(),
        request,
    )


@router.post("/evidence/{identity}/metadata")
def evidence_metadata(identity: UUID, body: EvidenceChange,
                      request: Request, user: CurrentUser, db: Database):
    return evidence.change_metadata(db, user, identity, body, request)


@router.post("/evidence/{identity}/withdrawals")
def evidence_withdraw(identity: UUID, body: EvidenceChange,
                      request: Request, user: CurrentUser, db: Database):
    return evidence.change_metadata(db, user, identity, body, request, withdraw=True)


@router.post("/evidence/{identity}/replacement", status_code=201)
async def evidence_replace(
    identity: UUID, request: Request, user: CurrentUser, db: Database,
    expected_version: Annotated[int, Query(ge=1)],
    file_name: Annotated[str, Header(alias="X-File-Name", max_length=1024)],
    reason: Annotated[str, Header(alias="X-Evidence-Reason", min_length=10, max_length=12000)],
):
    from pydantic import ValidationError

    name = unquote(file_name, errors="strict").strip()
    try:
        validated = EvidenceChange(expected_version=expected_version, reason=unquote(reason))
    except ValidationError:
        raise CommandError(422, "EVIDENCE_REASON_INVALID") from None
    content = await request.body()
    return await run_in_threadpool(
        evidence.replace, db, user, identity, expected_version, content, name,
        request.headers.get("content-type", "").split(";", 1)[0].strip().lower(),
        validated.reason, request,
    )


@router.get("/evidence/{identity}/content")
def download(identity: UUID, request: Request, user: CurrentUser, db: Database):
    record, path = evidence.available(db, user, identity, request)
    audit(
        db,
        request,
        "administration_changed",
        actor=user.id,
        entity="evidence_files",
        entity_id=record.id,
        after={"command": "evidence_download_requested", "task_id": str(record.task_id)},
    )
    db.flush()
    if isinstance(path, bytes):
        return Response(
            path, media_type=record.media_type,
            headers={"Content-Disposition": "attachment; filename*=UTF-8''" +
                     quote(record.original_name, safe=""), "X-Content-Type-Options": "nosniff"},
        )
    return FileResponse(
        path,
        media_type=record.media_type,
        filename=record.original_name,
        content_disposition_type="attachment",
        headers={"X-Content-Type-Options": "nosniff"},
    )
