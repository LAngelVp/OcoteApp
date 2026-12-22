from pathlib import Path
from unittest.mock import MagicMock

import pytest
from alembic.config import Config
from alembic.script import ScriptDirectory


def migration_directory():
    backend = Path(__file__).resolve().parents[1]
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "alembic"))
    return ScriptDirectory.from_config(config)


def test_0012_upgrade_plans_single_revision_and_second_upgrade_is_noop():
    directory = migration_directory()
    assert directory.get_revision("20261130_0012").down_revision == "20261126_0011"
    assert len(directory._upgrade_revs("20261130_0012", "20261126_0011")) == 1
    assert directory._upgrade_revs("20261130_0012", "20261130_0012") == []


def test_0012_preserves_existing_provider_expressions_and_truthful_metadata(monkeypatch):
    migration = migration_directory().get_revision("20261130_0012").module
    operations = MagicMock()
    monkeypatch.setattr(migration, "op", operations)
    migration.upgrade()
    sql = "\n".join(call.args[0] for call in operations.execute.call_args_list)
    assert sql.count("CHECK((%s) OR") == 3
    assert "uq_active_file_validator" in sql
    for provider in ("ClamAV %", "WindowsDefender %", "StructuralOnly %"):
        assert provider in sql
    assert "UPDATE " not in sql and "DELETE " not in sql
    assert "powershell" not in sql.lower()
    with pytest.raises(RuntimeError, match="approved"):
        migration.downgrade()


@pytest.fixture
def defender(tmp_path, monkeypatch):
    from app.core import file_validation as validation
    from app.services import installation

    program_files, program_data = tmp_path / "Program Files", tmp_path / "ProgramData"
    binary = program_files / "Windows Defender/MpCmdRun.exe"
    binary.parent.mkdir(parents=True)
    binary.write_bytes(b"synthetic binary - never executed")
    monkeypatch.setattr(validation, "defender_locations", lambda: (program_files, program_data))
    monkeypatch.setattr(installation, "private_directory", lambda *_args: None)
    monkeypatch.setattr(installation, "private_root", lambda *_args: None)
    return validation, binary


@pytest.mark.parametrize("code,status", [(0, None), (2, 422), (1, 503), (7, 503)])
def test_defender_closed_arguments_and_result(defender, monkeypatch, code, status):
    from types import SimpleNamespace

    from app.core.errors import CommandError

    validation, binary = defender
    commands = []

    def run(arguments, **options):
        commands.append(arguments)
        assert arguments[0] == str(binary)
        assert arguments[1:5] == ["-Scan", "-ScanType", "3", "-File"]
        assert arguments[-1] == "-DisableRemediation"
        assert options["shell"] is False and options["timeout"] == 30
        assert Path(arguments[5]).read_bytes() == b"synthetic content"
        return SimpleNamespace(returncode=code)

    monkeypatch.setattr(validation.subprocess, "run", run)
    if status:
        with pytest.raises(CommandError) as error:
            validation.WindowsDefender()(b"synthetic content")
        assert error.value.status == status
    else:
        assert validation.WindowsDefender()(b"synthetic content").startswith("WindowsDefender ")
    assert len(commands) == 1 and not Path(commands[0][5]).exists()


@pytest.mark.parametrize("problem", ["missing", "timeout", "error"])
def test_defender_unavailable_never_falls_back(defender, monkeypatch, problem):
    import subprocess

    from app.core.errors import CommandError

    validation, binary = defender
    if problem == "missing":
        binary.unlink()
    else:

        def run(*_args, **_options):
            if problem == "timeout":
                raise subprocess.TimeoutExpired("synthetic", 30)
            raise OSError("synthetic")

        monkeypatch.setattr(validation.subprocess, "run", run)
    with pytest.raises(CommandError) as error:
        validation.build_scanner("windows_defender", {"timeout": 30})(b"%PDF-1.7\n%%EOF")
    assert error.value.status == 503


def test_structural_only_is_truthfully_labelled_and_rejects_disguised_files():
    from app.core.errors import CommandError
    from app.core.evidence import validate_content
    from app.core.file_validation import StructuralOnly, scan_metadata

    result = StructuralOnly()(b"%PDF-1.7\nsynthetic\n%%EOF")
    assert scan_metadata(result) == {
        "validation_mode": "structural_only",
        "antimalware_verified": False,
        "validation_label": "Validada solo en formato (sin antivirus)",
    }
    with pytest.raises(CommandError):
        validate_content(b"MZ executable", "file.pdf", "application/pdf", 1000)
    with pytest.raises(CommandError):
        StructuralOnly()(b"\x89PNG\r\n\x1a\nforged image")
    with pytest.raises(CommandError):
        scan_metadata("Unknown scanner")


@pytest.mark.parametrize("password,accepted,status", [(None, True, 401), ("synthetic", False, 422)])
def test_structural_activation_requires_reauthentication_and_acceptance(password, accepted, status):
    from datetime import UTC, datetime
    from types import SimpleNamespace
    from uuid import uuid4

    from app.core.errors import CommandError
    from app.models.platform import IntegrationConfig
    from app.schemas.platform import Activation
    from app.services import platform

    record = IntegrationConfig(
        id=uuid4(),
        kind="structural_only",
        version=1,
        config={},
        config_revision=1,
        tested_version=1,
        tested_at=datetime.now(UTC),
    )
    database = MagicMock()
    database.scalar.return_value = record
    body = Activation(
        expected_version=1,
        is_active=True,
        current_password=password,
        risk_accepted=accepted,
        reason="Explicit synthetic decision",
    )
    with pytest.raises(CommandError) as error:
        platform.activate_integration(
            database, "structural_only", body, None, SimpleNamespace(id=uuid4(), role="admin")
        )
    assert error.value.status == status
    assert not record.is_active


def test_structural_acceptance_is_recorded_without_password(monkeypatch):
    from datetime import UTC, datetime
    from types import SimpleNamespace
    from uuid import uuid4

    from starlette.requests import Request

    from app.models.platform import ConfigurationRevision, IntegrationConfig
    from app.schemas.platform import Activation
    from app.services import enterprise, platform

    record = IntegrationConfig(
        id=uuid4(),
        kind="structural_only",
        version=1,
        config={},
        config_revision=1,
        tested_version=1,
        tested_at=datetime.now(UTC),
    )
    database = MagicMock()
    database.scalar.return_value = record
    database.scalars.return_value = []
    request = Request({"type": "http", "headers": [], "client": ("127.0.0.1", 1234)})
    request.state.request_id = str(uuid4())
    body = Activation(
        expected_version=1,
        is_active=True,
        current_password="synthetic-secret",
        risk_accepted=True,
        reason="Explicit synthetic risk acceptance",
    )
    reauthentication = MagicMock()
    monkeypatch.setattr(enterprise, "reauthenticate", reauthentication)
    platform.activate_integration(
        database, "structural_only", body, request, SimpleNamespace(id=uuid4(), role="admin")
    )
    reauthentication.assert_called_once()
    revisions = [
        call.args[0]
        for call in database.add.call_args_list
        if isinstance(call.args[0], ConfigurationRevision)
    ]
    assert len(revisions) == 1 and "risk_accepted" in revisions[0].changed_keys
    assert revisions[0].reason == "Explicit synthetic risk acceptance"
    assert "synthetic-secret" not in str(body.model_dump())
    assert record.is_active and record.configuration_revision_id == revisions[0].id


@pytest.mark.parametrize("source", ["20261126_0011", "20261130_0012"])
def test_release_supports_only_declared_source_heads(source):
    from app.core.errors import CommandError
    from tools.delivery_upgrade import supported_source

    assert supported_source([(source,)]) == source
    for rows in ([], [("20261126_0010",)], [(source,), (source,)]):
        with pytest.raises(CommandError):
            supported_source(rows)


def test_backup_context_preserves_source_revision_and_restores_authenticated_bytes(tmp_path):
    import json
    import os
    from uuid import uuid4

    from tools.delivery_upgrade import encrypt_backup, restore_payload

    dump = tmp_path / "source.dump"
    dump.write_bytes(b"synthetic PostgreSQL11-schema backup; never executed")
    root, identity = os.urandom(32), uuid4()
    encrypted = encrypt_backup(dump, root, identity, head="20261126_0011")
    metadata = json.loads(encrypted.with_suffix(".json").read_text())
    assert json.loads(metadata["context"])["head"] == "20261126_0011"
    with restore_payload(encrypted, root, identity) as restored:
        assert restored.read_bytes() == dump.read_bytes()


def test_scanner_selection_rejects_missing_ambiguous_or_unattested_configuration():
    from app.core.errors import CommandError
    from app.models.platform import IntegrationConfig
    from app.services.platform import file_scanner

    database = MagicMock()
    for records in (
        [],
        [MagicMock(), MagicMock()],
        [
            IntegrationConfig(
                kind="structural_only",
                config={},
                config_revision=1,
                tested_version=1,
                configuration_revision_id=None,
            )
        ],
    ):
        database.scalars.return_value = records
        database.get.return_value = None
        with pytest.raises(CommandError):
            file_scanner(database)


def test_configured_clamav_failure_does_not_call_structural_only(monkeypatch):
    from app.core.errors import CommandError
    from app.core.file_validation import StructuralOnly
    from app.models.platform import IntegrationConfig
    from app.services import platform

    database = MagicMock()
    database.scalars.return_value = [
        IntegrationConfig(
            kind="clamav",
            config={"port": 3310, "timeout": 5},
            config_revision=1,
            tested_version=1,
        )
    ]
    forbidden = MagicMock(side_effect=AssertionError("No fallback permitted"))
    monkeypatch.setattr(StructuralOnly, "__call__", forbidden)
    monkeypatch.setattr(platform.ClamAV, "exchange", MagicMock(side_effect=OSError("synthetic")))
    with pytest.raises(CommandError):
        platform.file_scanner(database)(b"%PDF-1.7\n%%EOF")
    forbidden.assert_not_called()


def test_structural_activation_rejects_missing_reason():
    from pydantic import ValidationError

    from app.schemas.platform import Activation

    with pytest.raises(ValidationError):
        Activation(
            expected_version=1, is_active=True, current_password="synthetic", risk_accepted=True
        )


@pytest.mark.parametrize("source_head", ["20261126_0011", "20261130_0012", "20261221_0013"])
def test_upgrade_rehearses_target_before_source_and_preserves_receipt(
    tmp_path,
    monkeypatch,
    source_head,
):
    import json
    import os
    from contextlib import nullcontext
    from types import SimpleNamespace
    from uuid import uuid4

    from tools import delivery_support
    from tools import delivery_upgrade as upgrade

    target_head = upgrade.HEAD
    source_name, restore_name = "ocoteAppDatabase", "ocote_f2_restore_" + "a" * 32
    heads = {source_name: source_head, restore_name: source_head}
    stages, ledger = [], []
    identity, root = uuid4(), os.urandom(32)
    root_path = tmp_path / "root.dpapi"
    root_path.write_bytes(b"synthetic sealed root")
    artifact = tmp_path / "release.zip"
    artifact.write_bytes(b"synthetic artifact fixture")
    binaries = tmp_path / "bin"
    binaries.mkdir()
    for name in ("pg_dump.exe", "pg_restore.exe"):
        (binaries / name).write_bytes(b"synthetic; never execute")

    def connect(**options):
        connection = MagicMock()
        connection.database_name = options["dbname"]
        connection.__enter__.return_value = connection

        def execute(query, *_parameters):
            result = MagicMock()
            result.rowcount = 1
            result.fetchone.return_value = (0,)
            if "pg_try_advisory_lock" in query:
                result.fetchone.return_value = (True,)
            elif "SELECT version_num" in query:
                result.fetchall.return_value = [(heads[connection.database_name],)]
            elif "SELECT id FROM deployment_instances" in query:
                result.fetchone.return_value = (identity,)
            elif query.startswith("INSERT INTO release_history"):
                stages.append("ledger")
                ledger.append('{"id":"synthetic-release"}')
            return result

        connection.execute.side_effect = execute
        return connection

    def snapshot(connection):
        return {
            "tables": ["alembic_version", "business", "release_history"],
            "rows": {
                "alembic_version": [json.dumps({"version_num": heads[connection.database_name]})],
                "business": ['{"value":"original"}'],
                "release_history": list(ledger) if connection.database_name == source_name else [],
            },
            "schema": heads[connection.database_name],
        }

    def migrate(options):
        name = options["dbname"]
        stages.append("migrate:" + name)
        heads[name] = target_head

    def pg_run(executable, _options, _database, extra):
        stages.append(executable.name)
        for value in extra:
            if value.startswith("--file="):
                Path(value[7:]).write_bytes(b"synthetic dump")

    preserved = delivery_support.load_support().preserved
    comparator = SimpleNamespace(
        snapshot=snapshot,
        preserved=preserved,
        security_catalog=lambda _connection: {"grants": "unchanged"},
    )

    def compare(expected, actual, *_connections):
        assert expected == actual

    def compare_release(selected, expected, actual, source, destination, head):
        assert head in {source_head, target_head}
        return selected.compare_restored(expected, actual, source, destination)

    comparator.compare_restored = compare
    monkeypatch.setattr(upgrade, "compare_release_snapshot", compare_release)
    monkeypatch.setattr(delivery_support, "load_support", lambda: comparator)
    monkeypatch.setattr(upgrade, "verify", lambda _artifact: {"head": target_head})
    monkeypatch.setattr(
        upgrade, "connection_options", lambda _body: nullcontext({"dbname": source_name})
    )
    monkeypatch.setattr(upgrade, "role_options", lambda options, *_args: options)
    monkeypatch.setattr(upgrade.psycopg, "connect", connect)
    monkeypatch.setattr(upgrade, "quiet", lambda _connection: None)
    monkeypatch.setattr(upgrade, "inspect_role", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(upgrade, "verify_vault", lambda *_args: None)
    monkeypatch.setattr(upgrade, "seal_path", lambda _identity: root_path)
    monkeypatch.setattr(upgrade, "OSSealedFile", lambda *_args: SimpleNamespace(read=lambda: root))
    monkeypatch.setattr(
        upgrade, "private_directory", lambda directory: directory.mkdir(parents=True, exist_ok=True)
    )
    monkeypatch.setattr("app.services.installation.private_root", lambda _directory: None)
    monkeypatch.setattr(upgrade, "pg_run", pg_run)
    monkeypatch.setattr(upgrade, "migrate", migrate)
    evidence = tmp_path / "evidence"
    upgrade.upgrade(
        SimpleNamespace(database=source_name, mode="local"),
        artifact=artifact,
        trusted_sha256=upgrade.sha(artifact.read_bytes()),
        restore_database=restore_name,
        pg_bin=binaries,
        evidence=evidence,
        maintenance=tmp_path / "state/maintenance.json",
        operator="synthetic operator",
    )
    assert stages.index("ledger") > stages.index("pg_restore.exe")
    assert stages[:5] == [
        "pg_dump.exe",
        "pg_restore.exe",
        "migrate:" + restore_name,
        "migrate:" + restore_name,
        "ledger",
    ]
    assert stages[-2:] == ["migrate:" + source_name, "migrate:" + source_name]
    receipt = json.loads((evidence / "complete.json").read_text())
    assert receipt["source_revision"] == receipt["backup"]["head"] == source_head
    assert receipt["backup"]["target_head"] == target_head
    assert receipt["schema_change"] is (source_head != target_head)
    assert receipt["receipt_mac"] and (tmp_path / "state/maintenance.json").exists()


def test_0012_postgresql_preservation_noop_and_constraints_opt_in():
    import os

    if os.environ.get("OCOTE_RUN_PG_TESTS") != "1":
        pytest.skip("New explicit PostgreSQL authorization required; offline session only")
    import app.main  # noqa: F401
    from tools.f2_local import isolated_database, migration_engine, snapshot, upgrade

    with isolated_database() as name:
        upgrade(name, "20261126_0011")
        engine = migration_engine(name)
        try:
            with engine.connect() as connection:
                before = snapshot(connection.connection.driver_connection)
            upgrade(name, "20261130_0012")
            with engine.connect() as connection:
                first = snapshot(connection.connection.driver_connection)
            upgrade(name, "20261130_0012")
            with engine.connect() as connection:
                assert snapshot(connection.connection.driver_connection) == first
            assert before["tables"] == first["tables"]
            assert {
                key: value for key, value in before["rows"].items() if key != "alembic_version"
            } == {key: value for key, value in first["rows"].items() if key != "alembic_version"}
        finally:
            engine.dispose()
