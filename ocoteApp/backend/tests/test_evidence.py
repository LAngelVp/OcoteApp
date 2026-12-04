import os
import subprocess
from datetime import UTC, datetime, timedelta

import pytest

from app.core import evidence
from app.core.errors import CommandError

PDF = b"%PDF-1.7\nSynthetic local test only\n%%EOF\n"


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
