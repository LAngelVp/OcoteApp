import os
import subprocess
from datetime import UTC, datetime, timedelta

import pytest

from app.core import evidence
from app.core.errors import CommandError

PDF = b"%PDF-1.7\nSynthetic local test only\n%%EOF\n"


def evidence_fixture():
    from types import SimpleNamespace
    from uuid import uuid4

    return SimpleNamespace(id=uuid4(), task_id=uuid4(), uploaded_by=uuid4(),
                           created_at=datetime.now(UTC), original_name="synthetic.pdf",
                           media_type="application/pdf", size_bytes=len(PDF), sha256="a" * 64,
                           scan_engine="clamav", scan_version=version())


@pytest.mark.parametrize("withdraw", [False, True])
def test_evidence_metadata_or_withdrawal_is_append_only_audited_and_versioned(
    monkeypatch, withdraw,
):
    from types import SimpleNamespace
    from unittest.mock import MagicMock
    from uuid import uuid4

    from app.models.operations import TaskHistory
    from app.schemas.operations import EvidenceChange
    from app.services import evidence as service

    record = evidence_fixture()
    original = dict(vars(record))
    task = SimpleNamespace(id=record.task_id, version=7, completed_at=None)
    user = SimpleNamespace(id=record.uploaded_by, role="colaborador")
    request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
    db = MagicMock()
    db.get.return_value = record
    db.scalar.return_value = None
    monkeypatch.setattr(service.service, "task_context", lambda *_args: (
        SimpleNamespace(status="active"), None, task, None,
    ))
    monkeypatch.setattr(service.service, "instant", lambda _db: datetime.now(UTC))
    monkeypatch.setattr(service.service, "task_view", lambda *_args: {
        "id": task.id, "version": task.version,
    })
    audited = MagicMock()
    monkeypatch.setattr(service, "audit", audited)
    result = service.change_metadata(db, user, record.id, EvidenceChange(
        expected_version=7, reason="Synthetic justified change", description="Updated description",
    ), request, withdraw=withdraw)
    assert task.version == 8 and result["task"]["version"] == 8
    assert vars(record) == original
    event = next(call.args[0] for call in db.add.call_args_list
                 if isinstance(call.args[0], TaskHistory))
    assert event.event_type == "evidence_added" and event.reason == "Synthetic justified change"
    command = "evidence_withdrawn" if withdraw else "evidence_description_changed"
    assert event.after_data["command"] == command
    audited.assert_called_once()
    db.delete.assert_not_called()
    task.version = 8
    with pytest.raises(CommandError) as error:
        service.change_record(db, user, record.id, 7)
    assert error.value.status == 409
    task.completed_at = datetime.now(UTC)
    with pytest.raises(CommandError, match="TASK_COMPLETED"):
        service.change_record(db, user, record.id, 8)


def test_evidence_mutations_deny_manager_before_any_lookup():
    from types import SimpleNamespace
    from unittest.mock import MagicMock
    from uuid import uuid4

    from app.services import evidence as service

    db = MagicMock()
    with pytest.raises(CommandError) as error:
        service.change_record(db, SimpleNamespace(role="gerente"), uuid4(), 1)
    assert error.value.status == 403
    db.get.assert_not_called()


def test_withdrawn_evidence_is_filtered_by_correlated_task_history_query():
    from uuid import uuid4

    from sqlalchemy.dialects import postgresql

    from app.services.evidence import active_query

    query = str(active_query(uuid4()).compile(dialect=postgresql.dialect()))
    assert "NOT (EXISTS" in query and "task_history.task_id = evidence_files.task_id" in query


def test_replacement_uses_publish_contract_and_preserves_original(monkeypatch):
    from types import SimpleNamespace
    from unittest.mock import MagicMock

    from app.services import evidence as service

    record = evidence_fixture()
    original = dict(vars(record))
    task = SimpleNamespace(id=record.task_id, version=8)
    db = MagicMock()
    db.get.return_value = task
    monkeypatch.setattr(service, "change_record", lambda *_args: (record, task))
    result = {"evidence": {"id": "synthetic-replacement"}, "task": {"version": 8}}
    publish = MagicMock(return_value=result)
    event = MagicMock()
    monkeypatch.setattr(service, "attach", publish)
    monkeypatch.setattr(service, "evidence_event", event)
    user, request = SimpleNamespace(), SimpleNamespace()
    assert service.replace(db, user, record.id, 7, PDF, "new.pdf", "application/pdf",
                           "Synthetic replacement reason", request) == result
    publish.assert_called_once_with(
        db, user, record.task_id, 7, PDF, "new.pdf", "application/pdf", request,
    )
    assert event.call_args.args[5] == "evidence_withdrawn"
    assert event.call_args.kwargs["replacement_id"] == "synthetic-replacement"
    assert vars(record) == original
    db.delete.assert_not_called()


def test_replacement_short_decoded_reason_returns_safe_422():
    import asyncio
    from types import SimpleNamespace
    from uuid import uuid4

    from app.routers.execution import evidence_replace

    with pytest.raises(CommandError) as error:
        asyncio.run(evidence_replace(uuid4(), SimpleNamespace(), SimpleNamespace(),
                                    SimpleNamespace(), 7, "file.pdf", "%61%62%63%64"))
    assert error.value.status == 422 and error.value.code == "EVIDENCE_REASON_INVALID"


def test_content_validates_size_extension_mime_signature_and_names():
    evidence.validate_content(PDF, "synthetic.pdf", "application/pdf", 1000)
    for content, name, media, limit, status in [
        (PDF, "synthetic.pdf", "application/pdf", 1, 413),
        (b"", "synthetic.pdf", "application/pdf", 1000, 413),
        (PDF, "../../unsafe.pdf", "application/pdf", 1000, 422),
        (PDF, "unsafe\r\n.pdf", "application/pdf", 1000, 422),
        (b"<svg></svg>", "synthetic.svg", "image/svg+xml", 1000, 415),
        (b"<html></html>", "synthetic.pdf", "application/pdf", 1000, 415),
        (PDF, "synthetic.png", "image/png", 1000, 415),
    ]:
        with pytest.raises(CommandError) as error:
            evidence.validate_content(content, name, media, limit)
        assert error.value.status == status


def version(age=timedelta()):
    return "ClamAV 1.4.3/99999/" + (datetime.now(UTC) - age).strftime("%a %b %d %H:%M:%S %Y")


@pytest.mark.parametrize(
    "reply,status", [("stream: OK", None), ("stream: Test FOUND", 422), ("ERROR", 503)]
)
def test_scanner_requires_exact_clean_response(monkeypatch, reply, status):
    scanner = evidence.ClamAV(3310)
    monkeypatch.setattr(
        scanner,
        "exchange",
        lambda command, content=None: version() if command == b"zVERSION\0" else reply,
    )
    if status:
        with pytest.raises(CommandError) as error:
            scanner(PDF)
        assert error.value.status == status
    else:
        assert scanner(PDF).startswith("ClamAV ")


def test_old_definitions_and_missing_scanner_fail_closed(monkeypatch):
    scanner = evidence.ClamAV(3310)
    monkeypatch.setattr(scanner, "exchange", lambda *arguments: version(timedelta(days=2)))
    with pytest.raises(CommandError):
        scanner(PDF)

    def unavailable(*arguments):
        raise OSError()

    monkeypatch.setattr(evidence.socket, "create_connection", unavailable)
    with pytest.raises(CommandError):
        evidence.ClamAV(3310)(PDF)


def test_quarantine_publication_and_rejection_cleanup(tmp_path, monkeypatch):
    monkeypatch.setattr(evidence, "private_root", lambda root: None)
    for name in ("quarantine", "objects"):
        (tmp_path / name).mkdir()
    store = evidence.EvidenceStore(tmp_path, lambda content: version())
    key, digest, _version = store.publish(PDF)
    assert store.available(key, len(PDF), digest).read_bytes() == PDF
    assert list((tmp_path / "quarantine").iterdir()) == []
    store.scanner = lambda content: (_ for _ in ()).throw(CommandError(422, "MALWARE_DETECTED"))
    with pytest.raises(CommandError):
        store.publish(PDF)
    assert len(list((tmp_path / "objects").iterdir())) == 1
    assert list((tmp_path / "quarantine").iterdir()) == []
    with pytest.raises(CommandError):
        store.available("../unsafe", 1, digest)


def test_store_detects_tampered_content(tmp_path, monkeypatch):
    monkeypatch.setattr(evidence, "private_root", lambda root: None)
    for name in ("quarantine", "objects"):
        (tmp_path / name).mkdir()
    store = evidence.EvidenceStore(tmp_path, lambda content: version())
    key, digest, _version = store.publish(PDF)
    store.path(key).write_bytes(b"!" * len(PDF))
    with pytest.raises(CommandError):
        store.available(key, len(PDF), digest)


def test_native_private_acl_rejects_shared_access(tmp_path):
    from tools.f1_local import private_directory

    private_directory(tmp_path)
    evidence.private_root(tmp_path)
    if os.name == "nt":
        subprocess.run(
            ["icacls", str(tmp_path), "/grant", "*S-1-1-0:(OI)(CI)R"],
            check=True,
            capture_output=True,
        )
    else:
        tmp_path.chmod(0o755)
    try:
        with pytest.raises(CommandError):
            evidence.private_root(tmp_path)
    finally:
        if os.name == "nt":
            subprocess.run(
                ["icacls", str(tmp_path), "/remove:g", "*S-1-1-0"], check=True, capture_output=True
            )
        else:
            tmp_path.chmod(0o700)


@pytest.mark.skipif(os.name != "nt", reason="Native Windows OWNER RIGHTS required")
def test_native_owner_rights_requires_current_descriptor_owner(tmp_path, monkeypatch):
    from types import SimpleNamespace

    root = tmp_path / "python313-private"
    root.mkdir(mode=0o700)
    evidence.private_root(root)
    monkeypatch.setattr(
        evidence.subprocess,
        "run",
        lambda *_arguments, **_options: SimpleNamespace(
            stdout='"synthetic-other-user","S-1-5-21-0-0-0-1001"'
        ),
    )
    with pytest.raises(CommandError):
        evidence.private_root(root)


def test_storage_under_checkout_is_not_private():
    with pytest.raises(CommandError):
        evidence.private_root(evidence.BACKEND_DIR)


def test_storage_preparation_creates_private_tree_idempotently(tmp_path):
    root = tmp_path / "instance" / "evidence"
    assert evidence.prepare_storage_root(root) == root
    marker = root / "objects" / "synthetic-existing"
    marker.write_bytes(b"preserved")
    assert evidence.prepare_storage_root(root) == root
    assert marker.read_bytes() == b"preserved"
    for directory in (root, root / "quarantine", root / "objects"):
        evidence.private_root(directory)


def test_default_storage_is_instance_scoped_without_creating_directories(tmp_path, monkeypatch):
    from uuid import uuid4

    from app.core import file_validation

    monkeypatch.setattr(file_validation, "known_folder", lambda _identity: tmp_path)
    identity = uuid4()
    assert evidence.default_storage_root(identity) == (
        tmp_path / "OCOTE" / "instances" / str(identity) / "evidence"
    )
    assert not (tmp_path / "OCOTE").exists()


def test_storage_preparation_rejects_git_tree_without_creating_children(tmp_path):
    (tmp_path / ".git").mkdir()
    root = tmp_path / "private-storage"
    with pytest.raises(CommandError):
        evidence.prepare_storage_root(root)
    assert not root.exists()


def test_storage_preparation_never_repairs_existing_acl(tmp_path, monkeypatch):
    root = tmp_path / "existing"
    root.mkdir()
    marker = root / "preserved.txt"
    marker.write_text("existing data")

    def rejected(_path):
        raise evidence.failure()

    monkeypatch.setattr(evidence, "private_root", rejected)
    with pytest.raises(CommandError):
        evidence.prepare_storage_root(root)
    assert marker.read_text() == "existing data"
    assert not (root / "quarantine").exists()


def test_saving_local_storage_prepares_explicit_path_but_does_not_activate(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from unittest.mock import MagicMock
    from uuid import uuid4

    from app.models.platform import IntegrationConfig
    from app.schemas.platform import IntegrationWrite
    from app.services import platform

    root = tmp_path / "private-provider"
    record = IntegrationConfig(id=uuid4(), kind="local_storage", config={"root": str(root)},
                               version=1, config_revision=1, is_active=True,
                               tested_version=1, tested_at=datetime.now(UTC))
    database = MagicMock()
    database.scalar.return_value = record
    monkeypatch.setattr(platform, "revision", MagicMock())
    body = IntegrationWrite(expected_version=1, config={"root": str(root)},
                            reason="Explicit synthetic local configuration")
    platform.save_integration(database, "local_storage", body, None, SimpleNamespace(id=uuid4()))
    assert (root / "quarantine").is_dir() and (root / "objects").is_dir()
    assert record.is_active is False and record.tested_version is None
    assert record.config == {"root": str(root)}


def test_storage_migration_guard_runs_before_creating_a_new_directory(tmp_path):
    from unittest.mock import MagicMock
    from uuid import uuid4

    from app.models.platform import IntegrationConfig
    from app.schemas.platform import IntegrationWrite
    from app.services import platform

    root = tmp_path / "must-not-be-created"
    database = MagicMock()
    database.scalar.side_effect = [IntegrationConfig(id=uuid4(), kind="local_storage", version=1,
        config={"root": str(tmp_path / "original")}), 1]
    with pytest.raises(CommandError) as error:
        platform.save_integration(database, "local_storage", IntegrationWrite(
            expected_version=1, config={"root": str(root)}, reason="Synthetic blocked migration",
        ), None, None)
    assert error.value.code == "EVIDENCE_STORAGE_MIGRATION_REQUIRED"
    assert not root.exists()


def test_administrative_health_exposes_default_without_preparing_it(tmp_path, monkeypatch):
    from unittest.mock import MagicMock
    from uuid import uuid4

    from app.models.platform import DeploymentInstance
    from app.services import platform

    record = DeploymentInstance(id=uuid4(), version=1)
    database = MagicMock()
    database.scalar.side_effect = [record, None]
    database.scalars.return_value = []
    monkeypatch.setattr(platform, "vault", lambda *_args: MagicMock())
    expected = tmp_path / "not-created-by-get"
    monkeypatch.setattr(platform, "default_storage_root", lambda _identity: expected)
    assert platform.health(database, None)["default_local_storage_root"] == str(expected)
    assert not expected.exists()
