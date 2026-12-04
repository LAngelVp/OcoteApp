import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest


@pytest.fixture(scope="module")
def desktop():
    path = Path(__file__).resolve().parents[2] / "desktop/launcher.py"
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("ocote_desktop_test_launcher", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def local_values(tmp_path):
    return {
        "mode": "local",
        "url": "https://localhost:8443",
        "local": {
            name: str(tmp_path / ("python.exe" if name == "python_executable" else name))
            for name in (
                "release_directory",
                "python_executable",
                "state_directory",
                "artifact",
                "signature",
                "public_key",
                "ca_file",
                "tls_certificate",
                "tls_key",
            )
        },
    }


@pytest.fixture(scope="module")
def bootstrap():
    path = Path(__file__).resolve().parents[2] / "desktop/bootstrap.py"
    spec = importlib.util.spec_from_file_location("ocote_desktop_test_bootstrap", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("role", ["RUNTIME", "MIGRATOR", "RESTORE_ADMIN"])
def test_desktop_update_authentication_has_safe_role_cause(role, monkeypatch):
    import psycopg

    from app.core.errors import CommandError
    from tools import delivery_desktop

    def rejected(**_options):
        raise psycopg.OperationalError("password authentication failed: never-log-secret")

    monkeypatch.setattr(delivery_desktop.psycopg, "connect", rejected)
    with pytest.raises(CommandError) as caught:
        with delivery_desktop.checked_connection({"password": "never-log-secret"}, role):
            pytest.fail("Rejected credentials must not reach the consumer")
    assert caught.value.code == "DESKTOP_" + role + "_AUTH_REJECTED"
    assert "never-log-secret" not in str(caught.value)


def test_desktop_update_does_not_reclassify_consumer_failure(monkeypatch):
    from tools import delivery_desktop

    connection = MagicMock()
    monkeypatch.setattr(delivery_desktop.psycopg, "connect", lambda **_options: connection)
    with pytest.raises(ValueError, match="consumer failure"):
        with delivery_desktop.checked_connection({}, "MIGRATOR"):
            raise ValueError("consumer failure")
    connection.close.assert_called_once()


def test_desktop_update_host_cause_excludes_exception_content(host):
    from app.core.errors import CommandError

    assert host.update_failure(CommandError(409, "DELIVERY_EXISTING_ATTEMPT")) == {
        "event": "error", "code": "DELIVERY_EXISTING_ATTEMPT", "stage": "DESKTOP_UPGRADE",
    }
    result = host.update_failure(RuntimeError("password authentication failed: never-log-secret"))
    assert result["code"] == "DESKTOP_SQL_AUTH_REJECTED"
    assert "never-log-secret" not in str(result)


@pytest.mark.parametrize("maintenance", [False, True])
def test_desktop_update_failure_receipt_and_safe_retry(
    managed_transition, desktop, monkeypatch, maintenance,
):
    import json
    import subprocess

    managed, _previous, current, base, config, state, _tls = managed_transition
    state.mkdir()
    sealed = b'{"state":"sealed","instance":"synthetic"}'
    (state / "sealed.json").write_bytes(sealed)
    plan = managed.plan_transition(current, base, config)
    original = config.read_bytes()
    credentials = {"operator": "synthetic", "runtime_password": "never-log-secret",
                   "migrator_password": "never-log-secret"}

    def failed(command, **options):
        assert "-I" in command and "-B" in command
        assert options["env"]["PYTHONDONTWRITEBYTECODE"] == "1"
        evidence = Path(command[command.index("--evidence") + 1])
        assert not evidence.exists()
        if maintenance:
            (state / "maintenance.json").write_text('{"state":"maintenance"}')
        return subprocess.CompletedProcess(command, 1, json.dumps({
            "event": "error", "code": "DESKTOP_MIGRATOR_AUTH_REJECTED",
            "password": "never-log-secret",
        }), "never-log-secret")

    monkeypatch.setattr(subprocess, "run", failed)
    with pytest.raises(managed.DesktopError) as caught:
        managed.perform_upgrade(plan, credentials)
    assert caught.value.code == "DESKTOP_MIGRATOR_AUTH_REJECTED"
    assert caught.value.stage == "DESKTOP_UPGRADE"
    receipts = list((base / "desktop-installation").glob("upgrade-*/failure.json"))
    assert len(receipts) == 1
    value = json.loads(receipts[0].read_text())
    assert value["source_untouched"] is not maintenance
    assert value["retryable"] is not maintenance
    assert (base / "desktop-installation/desktop-update.pending.json").exists() is maintenance
    assert "never-log-secret" not in receipts[0].read_text()
    assert config.read_bytes() == original
    assert (state / "sealed.json").read_bytes() == sealed
    assert credentials == {}


def test_desktop_update_stage_is_not_relabelled_inventory(bootstrap, desktop):
    error = desktop.DesktopError("DESKTOP_MIGRATOR_AUTH_REJECTED", "safe message")
    error.stage = "DESKTOP_UPGRADE"

    def failed():
        raise error

    with pytest.raises(desktop.DesktopError) as caught:
        bootstrap.startup_check("RUNTIME_INVENTORY", failed)
    assert caught.value.stage == "DESKTOP_UPGRADE"


@pytest.mark.parametrize("reopen_failure", [False, True])
def test_desktop_update_success_or_reopen_failure_always_closes_runtime(
    managed_transition, desktop, monkeypatch, reopen_failure,
):
    import json
    import subprocess

    managed, _previous, current, base, config, state, _tls = managed_transition
    state.mkdir()
    (state / "sealed.json").write_text('{"state":"sealed","instance":"synthetic"}')
    (state / "preserved-data").write_bytes(b"synthetic parameters catalogs plans")
    original_config = config.read_bytes()
    plan = managed.plan_transition(current, base, config)
    events = []

    class Session:
        def __init__(self, *_arguments):
            pass

        def start(self, *, allow_maintenance=False):
            assert allow_maintenance
            events.append("start")

        def close(self):
            events.append("close")

    def run(command, **options):
        assert "-B" in command
        evidence = Path(command[command.index("--evidence") + 1])
        if "--upgrade" in command:
            assert not evidence.exists()
            managed.bootstrap.private_directory(evidence)
            (evidence / "complete.json").write_text('{"state":"verified_pending_reopening"}')
            (state / "maintenance.json").write_text('{"state":"maintenance"}')
        else:
            assert json.loads(options["input"]) == {"operator": "synthetic"}
            if reopen_failure:
                return subprocess.CompletedProcess(command, 1, json.dumps({
                    "event": "error", "code": "DELIVERY_HEALTH_REJECTED",
                }), "")
            (state / "maintenance.json").unlink()
            (evidence / "reopen.json").write_text(json.dumps({
                "state": "reopened", "instance": "synthetic",
                "artifact_sha256": managed.bootstrap.digest(current / "delivery/release.zip"),
            }))
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setitem(sys.modules, "launcher", desktop)
    monkeypatch.setattr(desktop, "RuntimeSession", Session)
    monkeypatch.setattr(subprocess, "run", run)
    credentials = {"operator": "synthetic", "runtime_password": "synthetic",
                   "migrator_password": "synthetic"}
    if reopen_failure:
        with pytest.raises(managed.DesktopError):
            managed.perform_upgrade(plan, credentials)
        assert (base / "desktop-installation/desktop-update.pending.json").exists()
        assert (state / "maintenance.json").exists()
    else:
        plan["verified_reopening"] = managed.perform_upgrade(plan, credentials)
        assert config.read_bytes() == original_config
        managed.commit_transition(plan)
        assert desktop.load_config(config).local["python_executable"].startswith(str(current))
        assert not (state / "maintenance.json").exists()
    assert events == ["start", "close"]
    assert (state / "preserved-data").read_bytes() == b"synthetic parameters catalogs plans"
    assert credentials == {}


def test_desktop_update_real_child_failure_records_no_private_output(
    managed_transition, monkeypatch,
):
    import subprocess

    managed, _previous, current, base, config, state, _tls = managed_transition
    state.mkdir()
    (state / "sealed.json").write_text('{"state":"sealed","instance":"synthetic"}')
    plan = managed.plan_transition(current, base, config)
    original_run = subprocess.run

    def actual_child(command, **options):
        assert "-I" in command and "-B" in command
        script = (
            'import json,sys; print(json.dumps({"event":"error",'
            '"code":"DESKTOP_MIGRATOR_AUTH_REJECTED","password":"never-log-secret"}));'
            'print("never-log-secret",file=sys.stderr);sys.exit(1)'
        )
        return original_run([sys.executable, "-I", "-B", "-c", script], **options)

    monkeypatch.setattr(subprocess, "run", actual_child)
    with pytest.raises(managed.DesktopError):
        managed.perform_upgrade(plan, {"operator": "synthetic"})
    receipt, = (base / "desktop-installation").glob("upgrade-*/failure.json")
    assert "DESKTOP_MIGRATOR_AUTH_REJECTED" in receipt.read_text()
    assert "never-log-secret" not in receipt.read_text()
    assert not list((base / "desktop-installation").rglob("__pycache__"))


@pytest.mark.parametrize("failure", ["unknown", "missing-receipt", "cleanup", "pending"])
def test_desktop_update_uncertain_failures_keep_blocking_marker(
    managed_transition, monkeypatch, failure,
):
    import json
    import subprocess

    managed, _previous, current, base, config, state, _tls = managed_transition
    state.mkdir()
    (state / "sealed.json").write_text('{"state":"sealed","instance":"synthetic"}')
    plan = managed.plan_transition(current, base, config)
    pending = base / "desktop-installation/desktop-update.pending.json"
    if failure == "pending":
        pending.write_bytes(b'{"owner":"another attempt"}')
    database = "ocote_f2_restore_" + "a" * 32

    def failed(command, **_options):
        if failure == "missing-receipt":
            return subprocess.CompletedProcess(command, 0, "", "")
        output = json.dumps({"event": "error", "code": "DESKTOP_RESTORE_CLEANUP_REQUIRED",
                             "restore_database": database}) if failure == "cleanup" else ""
        return subprocess.CompletedProcess(command, 1, output, "never-log-secret")

    monkeypatch.setattr(subprocess, "run", failed)
    with pytest.raises(managed.DesktopError):
        managed.perform_upgrade(plan, {"operator": "synthetic"})
    receipt, = (base / "desktop-installation").glob("upgrade-*/failure.json")
    value = json.loads(receipt.read_text())
    assert value["retryable"] is False
    assert pending.exists()
    if failure == "cleanup":
        assert value["restore_database"] == database
    if failure == "pending":
        assert pending.read_bytes() == b'{"owner":"another attempt"}'
    assert "never-log-secret" not in receipt.read_text()


@pytest.mark.parametrize("failure", [None, "consumer", "sessions", "oid", "cluster", "role"])
def test_desktop_update_restore_database_is_owned_isolated_and_cleaned(
    monkeypatch, tmp_path, failure,
):
    from types import SimpleNamespace

    from app.core.errors import CommandError
    from tools import delivery_desktop

    body = SimpleNamespace(database="ocoteAppDatabase", approved_address="127.0.0.1", port=5432)
    metadata = {"data_directory": str(tmp_path / "private-cluster")}
    connections, statements = [], []

    class Result:
        def __init__(self, value):
            self.value = value

        def fetchone(self):
            return self.value

    class Connection:
        def __init__(self, options):
            self.options, self.closed = options, False

        def execute(self, command, parameters=None):
            text = command if isinstance(command, str) else command.as_string()
            statements.append((text, parameters))
            if text.startswith("SELECT current_database()"):
                return Result((body.database, body.approved_address, body.port,
                               "180004", "postgres", failure != "role"))
            if "current_setting('data_directory')" in text:
                directory = tmp_path / "foreign" if failure == "cluster" and len(
                    connections
                ) == 3 else Path(metadata["data_directory"])
                return Result((str(directory),))
            if text.startswith("SELECT oid"):
                return Result((999 if failure == "oid" and len(connections) == 3 else 123,
                               "ocote_migrador"))
            if "pg_stat_activity" in text:
                return Result((1 if failure == "sessions" else 0,))
            return Result(None)

        def close(self):
            self.closed = True

    def connect(**options):
        assert options["user"] == "postgres"
        assert options["password"] == "never-log-secret"
        assert options["autocommit"]
        connection = Connection(options)
        connections.append(connection)
        return connection

    monkeypatch.setattr(delivery_desktop.psycopg, "connect", connect)

    def exercise():
        with delivery_desktop.isolated_restore(
            body, {"dbname": body.database}, {"restore_admin_password": "never-log-secret"},
            metadata,
        ) as database:
            assert database.startswith("ocote_f2_restore_")
            assert connections[0].closed and connections[1].closed
            assert connections[1].options["dbname"] == database
            if failure == "consumer":
                raise ValueError("synthetic restore failure")

    if failure == "consumer":
        with pytest.raises(ValueError, match="synthetic restore failure"):
            exercise()
    elif failure:
        with pytest.raises(CommandError) as caught:
            exercise()
        expected = "DESKTOP_RESTORE_ADMIN_PERMISSIONS" if failure == "role" else (
            "DESKTOP_RESTORE_CLEANUP_REQUIRED"
        )
        assert caught.value.code == expected
        if failure != "role":
            assert caught.value.restore_database.startswith("ocote_f2_restore_")
    else:
        exercise()
    assert all(connection.closed for connection in connections)
    commands = [text for text, _parameters in statements]
    assert not any("FORCE" in text or "ALTER ROLE" in text for text in commands)
    drops = [text for text in commands if text.startswith("DROP DATABASE")]
    assert bool(drops) is (failure in {None, "consumer"})
    if drops:
        assert drops[0].startswith('DROP DATABASE "ocote_f2_restore_')
    assert "never-log-secret" not in str(statements)


def test_desktop_update_credentials_are_readonly_and_connections_close(monkeypatch):
    from types import SimpleNamespace
    from uuid import UUID

    from pydantic import SecretStr

    from tools import delivery_desktop

    identity = UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
    body = SimpleNamespace(runtime_role="ocote_runtime", migrator_role="ocote_migrador",
                           runtime_password=SecretStr("synthetic-runtime"),
                           migrator_password=SecretStr("synthetic-migrator"))
    events = []

    class Connection:
        def __init__(self, role):
            self.role = role

        def execute(self, command):
            events.append((self.role, command))
            return SimpleNamespace(fetchone=lambda: (identity,))

        def close(self):
            events.append((self.role, "close"))

    def connect(**options):
        events.append((options["user"], "connect"))
        return Connection(options["user"])

    monkeypatch.setattr(delivery_desktop.psycopg, "connect", connect)
    monkeypatch.setattr(delivery_desktop, "inspect_role", lambda *_args, **_kwargs: None)
    delivery_desktop.preflight_credentials(body, {}, str(identity))
    assert events == [
        (role, command) for role in ("ocote_runtime", "ocote_migrador")
        for command in ("connect", "BEGIN READ ONLY", "SELECT id FROM deployment_instances",
                        "ROLLBACK", "close")
    ]


def test_inherited_windows_profile_is_normalized_without_changing_parents(bootstrap, tmp_path):
    import os
    import subprocess

    from app.core.evidence import private_root

    base = tmp_path / "OCOTE"
    desktop = base / "desktop"
    desktop.mkdir(parents=True)
    (desktop / "launcher.log").write_text("synthetic existing log")
    home = base / "desktop-installation"
    for name in ("state", "tls", "app"):
        (home / name).mkdir(parents=True)
    config = base / "desktop-config.json"
    config.write_text("{}")
    before = None
    if os.name == "nt":
        before = subprocess.run(["icacls", str(base)], capture_output=True, check=True).stdout
    bootstrap.normalize_profile(base)
    bootstrap.normalize_profile(base)
    for directory in (desktop, home, home / "state", home / "tls", home / "app"):
        private_root(directory)
    assert (desktop / "launcher.log").read_text() == "synthetic existing log"
    assert config.read_text() == "{}"
    if os.name == "nt":
        after = subprocess.run(["icacls", str(base)], capture_output=True, check=True).stdout
        assert after == before


def test_inventory_checks_root_once_and_preserves_hashes(bootstrap, tmp_path, monkeypatch):
    import hashlib

    root = tmp_path / "inventory"
    (root / "nested").mkdir(parents=True)
    (root / "one.py").write_bytes(b"one")
    (root / "nested/two.py").write_bytes(b"two")
    validate = MagicMock(wraps=bootstrap.plain_path)
    monkeypatch.setattr(bootstrap, "plain_path", validate)
    assert bootstrap.tree_files(root) == {
        "one.py": {"bytes": 3, "sha256": hashlib.sha256(b"one").hexdigest()},
        "nested/two.py": {"bytes": 3, "sha256": hashlib.sha256(b"two").hexdigest()},
    }
    validate.assert_called_once_with(root.absolute())


def test_opening_verification_is_process_local_and_rejects_changes(
    bootstrap, tmp_path, monkeypatch
):
    root = tmp_path / "bundle"
    root.mkdir()
    file = root / "one.py"
    file.write_bytes(b"one")
    verify = MagicMock(return_value={"format": "verified"})
    monkeypatch.setattr(bootstrap, "verify_bundle", verify)
    opening = bootstrap.OpeningVerification(root)
    assert opening.bundle(root) == {"format": "verified"}
    assert opening.bundle(root) == {"format": "verified"}
    verify.assert_called_once_with(root)
    file.write_bytes(b"changed")
    with pytest.raises(ValueError, match="OPENING_CHANGED"):
        opening.bundle(root)


def test_opening_reuses_same_signed_zip_with_identical_public_anchor(
    bootstrap, tmp_path, monkeypatch
):
    artifact, signature, public, anchor = [tmp_path / name for name in (
        "release.zip", "release.sig", "public.pem", "anchor.pem",
    )]
    for path in (artifact, signature):
        path.write_bytes(b"signed fixture")
    for path in (public, anchor):
        path.write_bytes(b"same public identity")
    monkeypatch.setattr(bootstrap, "verify_bundle", MagicMock(return_value={}))
    verify = MagicMock(return_value=({}, "signed-manifest"))
    monkeypatch.setattr(bootstrap, "verify_artifact", verify)
    opening = bootstrap.OpeningVerification(tmp_path)
    opening.artifact(artifact, signature, public)
    opening.artifact(artifact, signature, anchor)
    assert verify.call_count == 1
    anchor.write_bytes(b"different public identity")
    opening.artifact(artifact, signature, anchor)
    assert verify.call_count == 2


def test_verified_distribution_rejects_changes_and_other_root(bootstrap, tmp_path):
    file = tmp_path / "one.py"
    file.write_bytes(b"one")
    receipt = bootstrap.VerifiedDistribution(tmp_path, "signed-manifest")
    assert receipt.check(tmp_path) == "signed-manifest"
    with pytest.raises(ValueError, match="OPENING_CHANGED"):
        receipt.check(tmp_path / "other")
    file.write_bytes(b"changed")
    with pytest.raises(ValueError, match="OPENING_CHANGED"):
        receipt.check(tmp_path)


def test_inventory_cancellation_is_local_and_does_not_modify_files(bootstrap, tmp_path):
    import threading

    file = tmp_path / "one.py"
    file.write_bytes(b"unchanged")
    cancellation = threading.Event()
    cancellation.set()
    with bootstrap.cancellable_inventory(cancellation):
        with pytest.raises(ValueError, match="START_CANCELLED"):
            bootstrap.digest(file)
    assert bootstrap.digest(file)
    assert file.read_bytes() == b"unchanged"


def test_inventory_rejects_nested_git(bootstrap, tmp_path):
    root = tmp_path / "inventory"
    (root / "nested/.git").mkdir(parents=True)
    with pytest.raises(ValueError, match="REPOSITORY_REJECTED"):
        bootstrap.tree_files(root)


def test_inventory_rejects_reparse_entries_without_following(bootstrap, tmp_path, monkeypatch):
    import stat
    from types import SimpleNamespace

    root = tmp_path / "inventory"
    root.mkdir()
    entry = SimpleNamespace(
        name="junction", path=str(root / "junction"),
        stat=MagicMock(return_value=SimpleNamespace(
            st_mode=stat.S_IFDIR, st_file_attributes=0x400,
        )),
    )
    scan = MagicMock()
    scan.__enter__.return_value = [entry]
    monkeypatch.setattr(bootstrap.os, "scandir", lambda _path: scan)
    with pytest.raises(ValueError, match="PATH_REJECTED"):
        bootstrap.tree_files(root)
    entry.stat.assert_called_once_with(follow_symlinks=False)


def test_existing_private_acl_is_checked_without_rewriting(bootstrap, tmp_path, monkeypatch):
    root = tmp_path / "private"
    root.mkdir()
    native = MagicMock()
    repair = MagicMock()
    monkeypatch.setattr(bootstrap, "_windows_directory", native)
    monkeypatch.setattr(bootstrap, "normalize_private", repair)
    bootstrap.ensure_private(root)
    native.assert_called_once_with(root, False)
    repair.assert_not_called()
    native.side_effect = ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
    bootstrap.ensure_private(root)
    repair.assert_called_once_with(root)


@pytest.mark.parametrize("outcome", ["success", "error", "cancel"])
def test_preflight_services_focus_and_stop_without_blocking_ui(desktop, monkeypatch, outcome):
    import queue
    import threading
    import time
    from types import SimpleNamespace

    callbacks = queue.SimpleQueue()
    done = SimpleNamespace(value=False, set=lambda value: setattr(done, "value", value))
    root, splash = MagicMock(), MagicMock()
    instance = SimpleNamespace(requests=queue.SimpleQueue())
    instance.requests.put("focus")
    if outcome == "cancel":
        instance.requests.put("stop")
    root.after.side_effect = lambda _delay, action: callbacks.put(action)

    def wait(_variable):
        deadline = time.monotonic() + 2
        pause = threading.Event()
        while not done.value and time.monotonic() < deadline:
            if not callbacks.empty():
                callbacks.get()()
            pause.wait(0.001)
        assert done.value

    root.wait_variable.side_effect = wait
    monkeypatch.setitem(sys.modules, "tkinter", SimpleNamespace(BooleanVar=lambda *_a, **_k: done))

    def operation(on_ui):
        if outcome == "error":
            raise ValueError("synthetic")
        return on_ui(lambda: "configured")

    if outcome == "error":
        with pytest.raises(ValueError, match="synthetic"):
            desktop.run_preflight(root, instance, splash, operation)
    else:
        assert desktop.run_preflight(root, instance, splash, operation) == (
            None if outcome == "cancel" else "configured"
        )
    splash.lift.assert_called()


def test_bootstrap_classifies_new_state_without_creating_it(bootstrap, tmp_path):
    state = tmp_path / "state"
    assert bootstrap.installation_state(state) == "NEW"
    assert not state.exists()


@pytest.mark.parametrize("marker", [None, "prepared.json", "maintenance.json", "installing.json"])
def test_bootstrap_blocks_partial_state_without_repairing_it(bootstrap, tmp_path, marker):
    state = tmp_path / "state"
    state.mkdir()
    if marker:
        (state / marker).write_text("{}")
    before = list(state.iterdir())
    with pytest.raises(ValueError, match="RECOVERY_REQUIRED"):
        bootstrap.installation_state(state)
    assert list(state.iterdir()) == before


def test_bootstrap_accepts_only_matching_completed_installation_checkpoint(bootstrap, tmp_path):
    import json

    sealed = {"state": "sealed", "instance": "synthetic-instance",
              "request_id": "synthetic-request", "head": "20261130_0012"}
    checkpoint = {"state": "installing", "instance": sealed["instance"],
                  "request_id": sealed["request_id"], "target": sealed["head"]}
    (tmp_path / "sealed.json").write_text(json.dumps(sealed))
    (tmp_path / "installing.json").write_text(json.dumps(checkpoint))
    (tmp_path / "prepared.json").write_text("{}")
    (tmp_path / "paired.json").write_text("{}")
    (tmp_path / "desktop-runtime.log").write_text("synthetic closed runtime")
    before = {path.name: path.read_bytes() for path in tmp_path.iterdir()}
    assert bootstrap.installation_state(tmp_path) == "SEALED"
    assert {path.name: path.read_bytes() for path in tmp_path.iterdir()} == before
    checkpoint["request_id"] = "another-attempt"
    (tmp_path / "installing.json").write_text(json.dumps(checkpoint))
    with pytest.raises(ValueError, match="RECOVERY_REQUIRED"):
        bootstrap.installation_state(tmp_path)


def test_bootstrap_recognizes_sealed_state_without_rewriting_it(bootstrap, tmp_path):
    (tmp_path / "sealed.json").write_text("{}")
    assert bootstrap.installation_state(tmp_path) == "SEALED"
    assert (tmp_path / "sealed.json").read_text() == "{}"


def test_prepared_reopen_archives_only_ephemeral_state_and_refuses_pgdata(bootstrap, tmp_path):
    home = bootstrap.private_directory(tmp_path / "private-profile")
    state = home / "state"
    bootstrap.private_directory(state)
    (state / "prepared.json").write_text('{"state":"prepared"}')
    (state / "paired.json").write_text('{"state":"paired"}')
    (state / "desktop-runtime.log").write_text("synthetic setup closed")
    assert bootstrap.installation_state(state) == "PREPARED"
    archive = bootstrap.reopen_prepared_state(state)
    assert not state.exists() and (archive / "prepared.json").is_file()
    bootstrap.private_directory(state)
    (state / "prepared.json").write_text('{"state":"prepared"}')
    (state / "postgres-data").mkdir()
    with pytest.raises(ValueError):
        bootstrap.reopen_prepared_state(state)
    assert state.exists() and (state / "postgres-data").is_dir()


def test_startup_diagnostics_include_stage_without_exception_content(bootstrap):
    def invalid():
        raise ValueError("synthetic-password-never-log")

    with pytest.raises(bootstrap.StartupError) as error:
        bootstrap.startup_check("STATE_CLASSIFICATION", invalid)
    assert str(error.value) == "DESKTOP_UNAVAILABLE:STATE_CLASSIFICATION:VALUEERROR"
    assert "synthetic-password" not in str(error.value)


@pytest.fixture
def signed_delivery(bootstrap, tmp_path):
    import base64
    import hashlib
    import json
    import zipfile

    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

    def create(name="example.txt", extra_files=None, python_version="3.13.12",
               application_version=None, signing_key=None):
        artifact, signature, public = (
            tmp_path / item for item in ("app.zip", "app.sig", "pub.pem")
        )
        content = b"synthetic content; never execute"
        files = {name: content, **(extra_files or {})}
        manifest = {
            "application": "OCOTE",
            "head": "20261130_0012",
            "application_version": application_version,
            "format": 1,
            "python": python_version,
            "files": {
                name: {"bytes": len(value), "sha256": hashlib.sha256(value).hexdigest()}
                for name, value in files.items()
            },
        }
        with zipfile.ZipFile(artifact, "w") as archive:
            archive.writestr("manifest.json", bootstrap.canonical(manifest))
            for name, value in files.items():
                archive.writestr(name, value)
        key = signing_key or Ed25519PrivateKey.generate()
        public.write_bytes(
            key.public_key().public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )
        payload = {
            "format": "ocote-ed25519-v1",
            "algorithm": "Ed25519",
            "key_id": hashlib.sha256(
                key.public_key().public_bytes(
                    serialization.Encoding.Raw,
                    serialization.PublicFormat.Raw,
                )
            ).hexdigest(),
            "zip_sha256": bootstrap.digest(artifact),
            "manifest_sha256": hashlib.sha256(bootstrap.canonical(manifest)).hexdigest(),
        }
        signature.write_text(
            json.dumps(
                {
                    "payload": payload,
                    "signature": base64.b64encode(
                        key.sign(bootstrap.canonical(payload)),
                    ).decode(),
                }
            )
        )
        return artifact, signature, public

    return create


def test_bootstrap_checks_signature_before_creating_a_version(bootstrap, signed_delivery, tmp_path):
    from cryptography.exceptions import InvalidSignature

    artifact, signature, public = signed_delivery()
    record = __import__("json").loads(signature.read_text())
    record["signature"] = "AA=="
    signature.write_bytes(bootstrap.canonical(record))
    versions = tmp_path / "versions"
    with pytest.raises((ValueError, InvalidSignature)):
        bootstrap.prepare_release(artifact, signature, public, versions)
    assert not versions.exists()


@pytest.mark.parametrize("name", ["../escape", "C:/escape", "CON.txt", "foo\\bar", "bad. "])
def test_bootstrap_rejects_signed_unsafe_paths(bootstrap, signed_delivery, tmp_path, name):
    artifact, signature, public = signed_delivery(name)
    with pytest.raises(ValueError):
        bootstrap.prepare_release(artifact, signature, public, tmp_path / "versions")
    assert not (tmp_path / "versions").exists()


def test_bootstrap_extracts_only_verified_release_and_checks_reuse(
    bootstrap, signed_delivery, tmp_path
):
    artifact, signature, public = signed_delivery()
    root = bootstrap.prepare_release(artifact, signature, public, tmp_path / "versions")
    assert (root / "example.txt").read_bytes() == b"synthetic content; never execute"
    assert bootstrap.prepare_release(artifact, signature, public, tmp_path / "versions") == root
    (root / "example.txt").write_text("tampered")
    with pytest.raises(ValueError, match="RECOVERY_REQUIRED"):
        bootstrap.prepare_release(artifact, signature, public, tmp_path / "versions")


def tls_handshake(tls, context, *, hostname="localhost"):
    import socket
    import ssl
    import threading

    server_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    server_context.load_cert_chain(str(tls / "server.crt"), str(tls / "server.key"))
    errors = []
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        listener.settimeout(3)

        def handshake():
            try:
                connection, _address = listener.accept()
                with connection, server_context.wrap_socket(connection, server_side=True) as secure:
                    secure.sendall(b"ok")
            except (OSError, ValueError) as error:
                errors.append(error)

        worker = threading.Thread(target=handshake)
        worker.start()
        try:
            with socket.create_connection(listener.getsockname(), timeout=3) as connection:
                with context.wrap_socket(connection, server_hostname=hostname) as secure:
                    assert secure.recv(2) == b"ok"
        finally:
            worker.join(timeout=4)
        assert not worker.is_alive()
        assert not errors


def test_bootstrap_tls_is_distinct_valid_and_never_rotated_silently(bootstrap, tmp_path):
    import ssl
    from datetime import UTC, datetime, timedelta

    from cryptography import x509

    tls = tmp_path / "tls"
    bootstrap.prepare_tls(tls)
    ca = bootstrap.validate_tls(tls)
    server_certificate = x509.load_pem_x509_certificate((tls / "server.crt").read_bytes())
    assert server_certificate.extensions.get_extension_for_class(
        x509.AuthorityKeyIdentifier
    ).value.key_identifier == ca.extensions.get_extension_for_class(
        x509.SubjectKeyIdentifier
    ).value.digest
    context = ssl.create_default_context(cafile=str(tls / "ca.crt"))
    assert context.verify_flags & ssl.VERIFY_X509_STRICT
    tls_handshake(tls, context)
    assert (tls / "ca.crt").read_bytes() != (tls / "server.crt").read_bytes()
    before = bootstrap.tree_files(tls)
    bootstrap.prepare_tls(tls)
    assert bootstrap.tree_files(tls) == before
    with pytest.raises(ValueError, match="TLS_REJECTED"):
        bootstrap.validate_tls(tls, now=datetime.now(UTC) + timedelta(days=400))
    assert ca.extensions


@pytest.mark.parametrize("case", [
    "local", "external", "hostname", "foreign_signature", "noncritical",
])
def test_legacy_tls_compatibility_is_local_and_preserves_certificates(
    bootstrap, desktop, tmp_path, monkeypatch, case
):
    import ssl

    from cryptography import x509

    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    tls = tmp_path / ("external-tls" if case == "external" else "OCOTE/desktop-installation/tls")
    original = x509.CertificateBuilder.add_extension

    def legacy_extension(builder, extension, critical):
        if isinstance(extension, (x509.SubjectKeyIdentifier, x509.AuthorityKeyIdentifier)):
            return builder
        if isinstance(extension, x509.KeyUsage) and not extension.key_cert_sign:
            return builder
        if case == "noncritical" and isinstance(extension, x509.BasicConstraints):
            critical = False
        return original(builder, extension, critical)

    with monkeypatch.context() as legacy:
        legacy.setattr(x509.CertificateBuilder, "add_extension", legacy_extension)
        bootstrap.prepare_tls(tls)
    if case == "foreign_signature":
        other = tmp_path / "other-tls"
        bootstrap.prepare_tls(other)
        for name in ("server.crt", "server.key"):
            (tls / name).write_bytes((other / name).read_bytes())
    values = local_values(tmp_path)
    values["local"].update({
        "ca_file": str(tls / "ca.crt"), "tls_certificate": str(tls / "server.crt"),
        "tls_key": str(tls / "server.key"),
    })
    config = desktop.Configuration.parse(values)
    before = bootstrap.tree_files(tls)
    if case == "foreign_signature":
        with pytest.raises(bootstrap.StartupError) as error:
            bootstrap.runtime_tls_context(config)
        assert error.value.stage == "TLS_VERIFY"
    else:
        strict = ssl.create_default_context(cafile=str(tls / "ca.crt"))
        with pytest.raises(ssl.SSLCertVerificationError):
            tls_handshake(tls, strict)
        context = bootstrap.runtime_tls_context(config)
        assert context.verify_mode == ssl.CERT_REQUIRED
        assert context.check_hostname
        if case in {"external", "noncritical"}:
            assert context.verify_flags & ssl.VERIFY_X509_STRICT
        else:
            assert not context.verify_flags & ssl.VERIFY_X509_STRICT
        if case in {"external", "hostname", "noncritical"}:
            with pytest.raises(ssl.SSLCertVerificationError):
                tls_handshake(tls, context, hostname="wrong.example" if case == "hostname"
                              else "localhost")
        else:
            tls_handshake(tls, context)
    assert bootstrap.tree_files(tls) == before


def test_bootstrap_rejects_partial_tls_without_generating_secrets(bootstrap, tmp_path):
    tls = tmp_path / "tls"
    bootstrap.private_directory(tls)
    (tls / "server.key").write_bytes(b"existing-partial-key")
    with pytest.raises((ValueError, OSError)):
        bootstrap.prepare_tls(tls)
    assert sorted(path.name for path in tls.iterdir()) == ["server.key"]


def test_ca_installation_requires_explicit_consent_and_current_user_only(
    bootstrap, tmp_path, monkeypatch
):
    import ctypes

    tls = tmp_path / "tls"
    bootstrap.prepare_tls(tls)
    ca = bootstrap.validate_tls(tls)
    crypt = MagicMock()
    monkeypatch.setattr(ctypes, "WinDLL", lambda *_args, **_kwargs: crypt)
    monkeypatch.setattr(bootstrap, "validate_tls", lambda _directory: ca)
    assert bootstrap.trust_current_user_ca(tmp_path, consent=False) is False
    crypt.CertOpenStore.assert_not_called()
    assert bootstrap.trust_current_user_ca(tls, consent=True)
    assert crypt.CertOpenStore.call_args.args[3] & 0x00010000
    assert crypt.CertOpenStore.call_args.args[3] & 0x00020000 == 0
    crypt.CertCloseStore.assert_called_once()


def test_automatic_configuration_blocks_partial_before_preparing_anything(
    bootstrap, tmp_path, monkeypatch
):
    home = tmp_path / "desktop-installation"
    state = home / "state"
    state.mkdir(parents=True)
    (state / "prepared.json").write_text("{}")
    monkeypatch.setattr(bootstrap, "verify_bundle", lambda _bundle: {"format": "synthetic"})
    prepare = MagicMock()
    monkeypatch.setattr(bootstrap, "prepare_release", prepare)
    with pytest.raises(ValueError, match="RECOVERY_REQUIRED"):
        bootstrap.configure_installed(tmp_path / "bundle", tmp_path)
    prepare.assert_not_called()
    assert not (home / "tls").exists()
    assert not (tmp_path / "desktop-config.json").exists()


@pytest.fixture(scope="module")
def offline_builder():
    path = Path(__file__).resolve().parents[2] / "desktop/installer/prepare_payload.py"
    spec = importlib.util.spec_from_file_location("ocote_offline_builder_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("prefix", ["LICENSE", "LICENCE", "COPYING", "NOTICE"])
def test_offline_builder_includes_all_approved_license_spellings(offline_builder, tmp_path, prefix):
    import base64

    metadata = tmp_path / "Lib/site-packages/synthetic_package-1.0.dist-info"
    metadata.mkdir(parents=True)
    (metadata / "METADATA").write_text("Name: synthetic-package\nVersion: 1.0\n")
    filename = prefix + ".txt"
    (metadata / filename).write_text("Synthetic license text, never distribute")
    (metadata / "RECORD").write_text("synthetic_package-1.0.dist-info/" + filename + ",,\n")
    result = offline_builder.installed_components(
        tmp_path, [{"name": "synthetic-package", "version": "1.0"}],
        {"synthetic-package": ["0" * 64]},
    )
    license = result[0]["licenses"][0]["license"]
    assert license["name"] == filename
    assert base64.b64decode(license["text"]["content"]) == (
        b"Synthetic license text, never distribute"
    )


def test_offline_builder_rejects_unapproved_runtime_hash(offline_builder, tmp_path):
    inventory = tmp_path / "runtime.json"
    inventory.write_text("{}")
    with pytest.raises(ValueError, match="huella aprobada"):
        offline_builder.runtime_input(tmp_path / "missing", inventory, "0" * 64)


def test_offline_builder_checks_signature_before_runtime_or_pip(
    offline_builder,
    signed_delivery,
    tmp_path,
    monkeypatch,
):
    artifact, signature, public = signed_delivery()
    signature.write_text("{}")
    process = MagicMock()
    monkeypatch.setattr(offline_builder.subprocess, "run", process)
    output = tmp_path / "output"
    with pytest.raises(ValueError):
        offline_builder.prepare(
            artifact,
            signature,
            public,
            output,
            python_runtime=tmp_path / "missing",
            runtime_inventory=tmp_path / "missing.json",
            runtime_inventory_sha256="0" * 64,
            wheelhouse=tmp_path / "missing-wheels",
        )
    process.assert_not_called()
    assert not output.exists()


def test_inno_uses_bundled_python_spanish_and_never_cmd():
    content = (
        Path(__file__).resolve().parents[2] / "desktop/installer/ocote-desktop.iss"
    ).read_text()
    assert "Spanish.isl" in content
    assert "python313.dll" in content
    assert 'Filename: "{app}\\python\\pythonw.exe"' in content
    assert "-I -S -B" in content
    assert "RegQueryStringValue" not in content
    assert "ocote-cliente.cmd" not in content


@pytest.mark.parametrize("python_version", ["3.12", "3.13", "3.13.11", None])
def test_offline_builder_rejects_other_python_targets(
    offline_builder, signed_delivery, python_version
):
    artifact, _signature, _public = signed_delivery(
        extra_files={
            "backend/app/services/installation.py": (
                b"class Setup:\n    def prepare_evidence(self): pass\n"
            ),
            "backend/requirements.lock": b"synthetic==1.0\n",
        },
        python_version=python_version,
    )
    with pytest.raises(ValueError, match="ZIP nuevo firmado"):
        offline_builder.package_lock(artifact)


def test_synthetic_offline_build_checks_bundle_and_generates_all_nine_paths(
    bootstrap,
    offline_builder,
    signed_delivery,
    desktop,
    tmp_path,
    monkeypatch,
):
    import importlib
    import json
    import shutil

    from tools import delivery

    source = tmp_path / "python-input"
    names = [
        "python.exe",
        "pythonw.exe",
        "python313.dll",
        "DLLs/_tkinter.pyd",
        "DLLs/tcl86t.dll",
        "DLLs/tk86t.dll",
        "tcl/tcl8.6/init.tcl",
        "tcl/tk8.6/tk.tcl",
        "LICENSE.txt",
    ]
    for name in names:
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"synthetic only; not executable or a distributable license")
    native = {
        "format": "ocote-python313-tk-v1",
        "python_version": "3.13.12",
        "files": bootstrap.tree_files(source),
        "components": [
            {"name": name, "version": "synthetic", "license_files": ["LICENSE.txt"]}
            for name in ("CPython", "Tcl", "Tk")
        ],
    }
    inventory = tmp_path / "runtime.json"
    inventory.write_bytes(bootstrap.canonical(native))
    wheels = tmp_path / "wheels"
    wheels.mkdir()
    wheel = wheels / "synthetic_package-1.0-py3-none-any.whl"
    wheel.write_bytes(b"synthetic wheel; pip is mocked")
    lock = f"synthetic-package==1.0 --hash=sha256:{bootstrap.digest(wheel)}\n".encode()
    artifact, signature, public = signed_delivery(
        name="frontend/index.html",
        application_version="1.2.0-rc7",
        extra_files={
            "backend/requirements.lock": lock,
            "backend/app/services/installation.py": (
                b"class Setup:\n    def prepare_evidence(self): pass\n"
            ),
        }
    )
    monkeypatch.setattr(
        delivery, "verify", lambda _artifact: {"portable_postgres": {"included": True}}
    )
    commands = []

    def process(arguments, **options):
        commands.append(arguments)
        assert not any(name.upper().startswith(("PG", "PYTHON", "PIP")) for name in options["env"])
        if "--target" in arguments:
            assert "--no-index" in arguments and "--require-hashes" in arguments
            site = Path(arguments[arguments.index("--target") + 1])
            metadata = site / "synthetic_package-1.0.dist-info"
            (metadata / "licenses").mkdir(parents=True)
            (metadata / "METADATA").write_text("Name: synthetic-package\nVersion: 1.0\n")
            (metadata / "licenses/LICENSE.txt").write_text("synthetic license; never distribute")
            (metadata / "RECORD").write_text(
                "synthetic_package-1.0.dist-info/licenses/LICENSE.txt,,\n"
            )

    actual_run = offline_builder.subprocess.run
    monkeypatch.setattr(offline_builder.subprocess, "run", process)
    bundle = offline_builder.prepare(
        artifact,
        signature,
        public,
        tmp_path / "bundle",
        python_runtime=source,
        runtime_inventory=inventory,
        runtime_inventory_sha256=bootstrap.digest(inventory),
        wheelhouse=wheels,
    )
    assert len(commands) == 3
    required_modules = {
        "bootstrap.py", "launcher.py", "runtime_host.py", "ocote_desktop.pyw",
        "managed_update.py", "installer_maintenance.py",
    }
    for name in required_modules:
        assert (bundle / "desktop" / name).is_file()
    inventory_files = json.loads((bundle / "offline-manifest.json").read_text())["files"]
    assert {"desktop/" + name for name in required_modules} <= inventory_files.keys()
    import ast
    import os

    for name in required_modules:
        tree = ast.parse((bundle / "desktop" / name).read_text())
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.append(node.module)
            elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                  and node.func.attr == "import_module" and node.args
                  and isinstance(node.args[0], ast.Constant)):
                imports.append(node.args[0].value)
        for imported in imports:
            if isinstance(imported, str) and (
                Path(__file__).resolve().parents[2] / "desktop" / (imported + ".py")
            ).is_file():
                assert (bundle / "desktop" / (imported + ".py")).is_file()
    compiler = Path(os.environ.get("OCOTE_ISCC", str(
        Path(os.environ["LOCALAPPDATA"]) / "Programs/Inno Setup 7/ISCC.exe"
    )))
    assert compiler.is_file(), "ISCC7 es requerido para esta prueba de compilacion real"
    compiled = tmp_path / "compiled-installer"
    result = actual_run(
        [str(compiler), "/Qp", "/DDesktopVersion=1.2.0-rc7", "/DOfflinePayload=" + str(bundle),
         "/O" + str(compiled),
         str(Path(__file__).resolve().parents[2] / "desktop/installer/ocote-desktop.iss")],
        capture_output=True, text=True,
    )
    (tmp_path / "iscc-compilation.log").write_text(result.stdout + result.stderr)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (compiled / "OCOTE-Setup.exe").is_file()
    staged = bundle
    bundle = tmp_path / "Programs/OCOTE Desktop"
    shutil.copytree(staged, bundle)
    managed = importlib.import_module("managed_update")
    monkeypatch.setattr(managed, "managed_root", lambda: bundle)
    assert bootstrap.verify_bundle(bundle)["format"] == "ocote-desktop-offline-v1"
    sbom = json.loads((bundle / "sbom.cdx.json").read_text())
    assert all(item.get("licenses") for item in sbom["components"] if item["type"] != "file")
    base = tmp_path / "profile"
    base.mkdir()
    (base / "desktop").mkdir()
    (base / "desktop/launcher.log").write_text("synthetic inherited log")
    import subprocess

    before_binary_acl = None
    if os.name == "nt":
        before_binary_acl = actual_run(
            ["icacls", str(bundle)], capture_output=True, check=True
        ).stdout
    config, created = bootstrap.configure_installed(bundle, base)
    values = desktop.load_config(config)
    assert created and set(values.local) == desktop.LOCAL_FIELDS
    assert not Path(values.local["state_directory"]).exists()
    assert bootstrap.configure_installed(bundle, base) == (config, False)
    monkeypatch.setattr(offline_builder.subprocess, "run", actual_run)
    monkeypatch.setattr(desktop, "port_open", lambda _port: False)
    child = MagicMock(returncode=0)
    child.poll.return_value = None
    child.stdout = []
    monkeypatch.setattr(desktop, "silent_process", lambda *_args, **_kwargs: child)
    first = desktop.RuntimeSession(values, config, base / "first-launch.log")
    first.setup_mode = True
    first.ready.set()
    assert first.start() == "started" and first.entry_url.endswith("/instalacion")
    from uuid import uuid4

    from app.core.vault import OSSealedFile
    from app.services.installation import Setup
    from tools.delivery_runtime import read_bootstrap

    state = Path(values.local["state_directory"])
    setup = Setup(state, values.origin, legacy_paths=())
    setup.pair()
    request_id = str(uuid4())
    instance = str(setup.identity)
    checkpoint = {"state": "installing", "instance": instance,
                  "request_id": request_id, "target": "20261130_0012"}
    seal = {"state": "sealed", "instance": instance,
            "request_id": request_id, "head": "20261130_0012"}
    (state / "installing.json").write_bytes(bootstrap.canonical(checkpoint))
    OSSealedFile(state / "bootstrap.dpapi", setup.identity).create(bootstrap.canonical({
        "state": "sealed", "instance": instance, "auth_origin": values.origin,
        "health_token": "synthetic-health-token",
        "connection": {"runtime_password": "synthetic-sealed-password"},
    }))
    (state / "sealed.json").write_bytes(bootstrap.canonical(seal))
    (state / "desktop-runtime.log").write_text("synthetic clean close")
    (state / "postgres-data").mkdir()
    (state / "postgres-data/PG_VERSION").write_text("18")
    before_config = config.read_bytes()
    tls_directory = Path(values.local["ca_file"]).parent
    before_tls = {path.name: path.read_bytes() for path in tls_directory.iterdir()}
    first.close()
    child.stdin.write.assert_called_once_with("STOP\n")
    assert first.closed and read_bootstrap(state)["instance"] == instance
    assert bootstrap.configure_installed(bundle, base) == (config, False)
    second = desktop.RuntimeSession(desktop.load_config(config), config, base / "second-launch.log")
    second.ready.set()
    assert second.start() == "started" and second.entry_url.endswith("/login")
    second.close()
    assert config.read_bytes() == before_config
    assert {path.name: path.read_bytes() for path in tls_directory.iterdir()} == before_tls
    import threading

    import uvicorn

    from app.core.evidence import private_root

    host_path = Path(__file__).resolve().parents[2] / "desktop/runtime_host.py"
    spec = importlib.util.spec_from_file_location("cold_real_runtime_host", host_path)
    cold_host = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cold_host)
    monkeypatch.setattr(cold_host.launcher, "port_open", lambda _port: False)
    started = threading.Event()

    class StopInput:
        def __iter__(self):
            assert started.wait(5)
            yield "STOP\n"

    class ColdServer:
        def __init__(self, _config):
            self.started = False
            self.should_exit = False
            self.force_exit = False

        def run(self):
            self.started = True
            started.set()
            waiting = threading.Event()
            for _attempt in range(100):
                if self.should_exit:
                    return
                waiting.wait(0.02)
            raise AssertionError("Cold server did not stop")

    def cold_start(_arguments, *, verified_manifest=None):
        private_root(state)
        delivery.verify_directory(Path(values.local["release_directory"]))
        uvicorn.run(object(), host="127.0.0.1", port=8443, access_log=False)

    monkeypatch.setattr(delivery, "start_server", cold_start)
    monkeypatch.setattr(uvicorn, "Server", ColdServer)
    for _opening in range(2):
        assert bootstrap.configure_installed(bundle, base) == (config, False)
        started.clear()
        monkeypatch.setattr(cold_host.sys, "stdin", StopInput())
        cold_host.run(desktop.load_config(config))
        private_root(state)
        assert read_bootstrap(state)["instance"] == instance
        assert desktop.RuntimeSession(values, config, base / "log").entry_url.endswith("/login")
    assert (state / "installing.json").read_bytes() == bootstrap.canonical(checkpoint)
    assert bootstrap.installation_state(state) == "SEALED"
    bytecode = __import__("json").loads(
        (bundle / "runtime-inventory.json").read_text(encoding="utf-8")
    )
    assert bytecode["bytecode_mode"] == "checked-hash"
    assert {"python/" + name for name in bytecode["derived_bytecode"]} <= inventory_files.keys()
    assert not list(Path(values.local["release_directory"]).rglob("*.pyc"))
    if os.name == "nt":
        after_binary_acl = subprocess.run(
            ["icacls", str(bundle)], capture_output=True, check=True
        ).stdout
        assert after_binary_acl == before_binary_acl
    import site

    monkeypatch.setattr(sys, "path", list(sys.path))
    enable = MagicMock()
    monkeypatch.setattr(site, "main", enable)
    bootstrap.activate_bundle(bundle)
    enable.assert_called_once()
    (bundle / "python/python.exe").write_bytes(b"tampered")
    with pytest.raises(ValueError, match="BOOTSTRAP_INTEGRITY"):
        bootstrap.verify_bundle(bundle)


def test_offline_builder_rejects_signed_package_without_point1_capability(
    offline_builder, signed_delivery
):
    artifact, _signature, _public = signed_delivery()
    with pytest.raises(ValueError, match="ZIP nuevo firmado"):
        offline_builder.package_lock(artifact)


def test_bootstrap_does_not_enable_site_before_signature(bootstrap, tmp_path, monkeypatch):
    import site

    (tmp_path / "delivery").mkdir()
    for name in ("release.zip", "release.zip.sig", "public.pem"):
        (tmp_path / "delivery" / name).write_bytes(b"untrusted fixture")
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(bootstrap, "verify_bundle", lambda _root: {})
    monkeypatch.setattr(
        bootstrap, "verify_artifact", MagicMock(side_effect=ValueError("altered signature"))
    )
    enable = MagicMock()
    monkeypatch.setattr(site, "main", enable)
    with pytest.raises(ValueError, match="altered signature"):
        bootstrap.activate_bundle(tmp_path)
    enable.assert_not_called()


@pytest.mark.parametrize("kind", ["missing", "wrong-hash", "sdist"])
def test_offline_wheelhouse_rejects_missing_or_unapproved_inputs(offline_builder, tmp_path, kind):
    components = [
        {
            "name": "synthetic-package",
            "version": "1.0",
            "hashes": [
                {"alg": "SHA-256", "content": "0" * 64},
            ],
        }
    ]
    if kind != "missing":
        name = "synthetic_package-1.0-py3-none-any.whl" if kind == "wrong-hash" else "source.tar.gz"
        (tmp_path / name).write_bytes(b"unapproved")
    with pytest.raises(ValueError):
        offline_builder.wheel_inputs(tmp_path, components)


def test_setup_capability_stays_off_url_and_log(desktop, tmp_path):
    from types import SimpleNamespace

    config = desktop.Configuration.parse(local_values(tmp_path))
    session = desktop.RuntimeSession(config, tmp_path / "config", tmp_path / "log")
    code = "synthetic-capability-" + "x" * 32
    session.process = SimpleNamespace(
        stdout=[
            __import__("json").dumps(
                {
                    "event": "setup_ready",
                    "code": code,
                }
            )
        ]
    )
    session.log = MagicMock()
    session._read()
    assert session.ready.is_set() and session.setup_code == code
    assert session.entry_url == "https://localhost:8443/instalacion"
    assert code not in session.entry_url and code not in session.messages
    session.log.write.assert_not_called()


@pytest.mark.parametrize("marker", ["prepared.json", "maintenance.json", "local-failure.json"])
def test_desktop_blocks_partial_before_port_probe_or_process(
    desktop, tmp_path, monkeypatch, marker
):
    config = desktop.Configuration.parse(local_values(tmp_path))
    state = Path(config.local["state_directory"])
    state.mkdir()
    (state / marker).write_text("{}")
    probe, process = MagicMock(), MagicMock()
    monkeypatch.setattr(desktop, "port_open", probe)
    monkeypatch.setattr(desktop, "silent_process", process)
    with pytest.raises(desktop.DesktopError) as error:
        desktop.RuntimeSession(config, tmp_path / "config", tmp_path / "log").start()
    assert error.value.code == "DESKTOP_RECOVERY_REQUIRED"
    probe.assert_not_called()
    process.assert_not_called()


def test_desktop_setup_reuses_pairing_dispatch_and_human_admin_flow(host, tmp_path, monkeypatch):
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    from app.services import installation
    from tools import delivery_runtime

    setup = MagicMock(code="synthetic-capability-not-in-html")
    constructor = MagicMock(return_value=setup)
    runtime = FastAPI()
    monkeypatch.setattr(installation, "Setup", constructor)
    monkeypatch.setattr(delivery_runtime, "runtime_app", lambda _state: runtime)
    monkeypatch.setattr(
        delivery_runtime,
        "read_bootstrap",
        lambda _state: {
            "instance": "synthetic-instance",
            "health_token": "synthetic-health",
        },
    )
    frontend = tmp_path / "frontend"
    frontend.mkdir()
    (frontend / "index.html").write_text("synthetic existing Angular entry")
    monitor = {}
    app, selected = host.setup_application(
        tmp_path, tmp_path / "state", "https://localhost:8443", monitor
    )
    assert selected is setup and app.state.runtime is None
    setup.prepare_evidence.assert_called_once()
    setup.install.assert_not_called()
    setup.pair.assert_not_called()
    with TestClient(app) as client:
        response = client.get("/instalacion")
        assert response.status_code == 200 and setup.code not in response.text
        assert client.get("/api/unknown").status_code == 404
    assert app.state.activate_runtime() is runtime
    assert monitor["instance"] == "synthetic-instance"


def test_remote_configuration_does_not_need_a_local_package(desktop):
    config = desktop.Configuration.parse({"mode": "remote", "url": "https://ocote.example.invalid"})
    assert config.local is None and config.origin == config.url


@pytest.mark.parametrize(
    "url",
    [
        "http://localhost:8443",
        "https://user:password@example.invalid",
        "https://example.invalid/?token=secret",
        "file:///private",
    ],
)
def test_configuration_rejects_unsafe_urls(desktop, url):
    with pytest.raises(desktop.DesktopError):
        desktop.Configuration.parse({"mode": "remote", "url": url})


def test_local_configuration_is_explicit_and_never_uses_developer_defaults(desktop, tmp_path):
    config = desktop.Configuration.parse(local_values(tmp_path))
    assert config.mode == "local" and config.port == 8443
    assert config.local["state_directory"] == str(tmp_path / "state_directory")
    with pytest.raises(desktop.DesktopError):
        desktop.Configuration.parse({"mode": "local", "url": "https://localhost:8443"})


def test_port_detection_is_read_only_and_handles_unavailable_port(desktop, monkeypatch):
    monkeypatch.setattr(desktop, "native_port_open", MagicMock(side_effect=OSError()))
    connection = MagicMock()
    monkeypatch.setattr(desktop.socket, "create_connection", lambda *_args, **_kwargs: connection)
    assert desktop.port_open(8443)
    monkeypatch.setattr(desktop.socket, "create_connection", MagicMock(side_effect=OSError()))
    assert not desktop.port_open(8443)


def test_silent_children_strip_pg_and_python_environment(desktop, monkeypatch):
    monkeypatch.setenv("PGPASSWORD", "synthetic-not-an-operational-secret")
    monkeypatch.setenv("PYTHONPATH", "untrusted-path")
    process = MagicMock()
    monkeypatch.setattr(desktop.subprocess, "Popen", process)
    desktop.silent_process(["synthetic-python.exe", "runtime_host.py"])
    options = process.call_args.kwargs
    assert options["shell"] is False and options["creationflags"] == desktop.NO_WINDOW
    assert "PGPASSWORD" not in options["env"] and "PYTHONPATH" not in options["env"]


def test_remote_never_starts_or_stops_local_processes(desktop, tmp_path, monkeypatch):
    process = MagicMock(side_effect=AssertionError("No local runtime permitted"))
    monkeypatch.setattr(desktop, "silent_process", process)
    config = desktop.Configuration.parse({"mode": "remote", "url": "https://ocote.example.invalid"})
    session = desktop.RuntimeSession(config, tmp_path / "config.json", tmp_path / "log")
    assert session.start() == "remote"
    session.close()
    process.assert_not_called()


def test_foreign_port_is_never_reused_or_stopped(desktop, tmp_path, monkeypatch):
    config = desktop.Configuration.parse(local_values(tmp_path))
    monkeypatch.setattr(desktop, "port_open", lambda _port: True)
    monkeypatch.setattr(desktop, "live_health", lambda _config: False)
    process = MagicMock()
    monkeypatch.setattr(desktop, "silent_process", process)
    session = desktop.RuntimeSession(config, tmp_path / "config.json", tmp_path / "log")
    with pytest.raises(desktop.DesktopError, match="puerto"):
        session.start()
    session.close()
    process.assert_not_called()


def test_owned_runtime_receives_cooperative_stop_without_terminate(desktop, tmp_path):
    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)),
        tmp_path / "config.json",
        tmp_path / "log",
    )
    process = MagicMock(returncode=0)
    process.poll.return_value = None
    session.process = process
    session.close()
    process.stdin.write.assert_called_once_with("STOP\n")
    process.wait.assert_called_once_with(timeout=30)
    process.terminate.assert_not_called()
    process.kill.assert_not_called()


def test_slow_shutdown_never_force_kills_postgres(desktop, tmp_path):
    import subprocess

    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)),
        tmp_path / "config.json",
        tmp_path / "log",
    )
    process = MagicMock()
    process.poll.return_value = None
    process.wait.side_effect = subprocess.TimeoutExpired("synthetic", 90)
    session.process = process
    with pytest.raises(desktop.DesktopError, match="No se forzo"):
        session.close()
    assert session.state == "STOP_PENDING" and session.closed is False
    process.terminate.assert_not_called()
    process.kill.assert_not_called()


def test_shutdown_retry_confirms_exit_and_sends_stop_only_once(desktop, tmp_path):
    import subprocess

    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)),
        tmp_path / "config.json",
        tmp_path / "log",
    )
    process = MagicMock(returncode=0)
    process.poll.return_value = None
    process.wait.side_effect = [subprocess.TimeoutExpired("synthetic", 90), 0]
    session.process = process
    with pytest.raises(desktop.DesktopError):
        session.close()
    assert not session.closed
    session.close()
    assert session.state == "STOPPED" and session.closed
    process.stdin.write.assert_called_once_with("STOP\n")
    process.kill.assert_not_called()


def test_lifecycle_rejects_reopening_a_stopped_session(desktop):
    lifecycle = desktop.Lifecycle()
    for state in ("RUNNING", "CLOSING", "STOP_PENDING", "CLOSING", "STOPPED"):
        lifecycle.transition(state)
        assert lifecycle.state == state
    with pytest.raises(desktop.DesktopError):
        lifecycle.transition("RUNNING")


@pytest.fixture(scope="module")
def host():
    path = Path(__file__).resolve().parents[2] / "desktop/runtime_host.py"
    spec = importlib.util.spec_from_file_location("ocote_desktop_test_host", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_postgres_reused_by_runtime_is_never_stopped(host):
    owner = host.OwnedPostgres()
    original = MagicMock(return_value={"started": False, "already_running": True})
    owner.observe(original, "synthetic-state", {}, "synthetic-binaries")
    assert owner.record is None
    owner.close()


def test_postgres_owned_stop_is_identity_bound_and_graceful(host, tmp_path, monkeypatch):
    from app.services import portable_postgres

    data = tmp_path / "data"
    data.mkdir()
    (data / "postmaster.pid").write_text("9999\n" + str(data) + "\n0\n55432\n")
    metadata = {"data_directory": str(data), "port": 55432}
    owner = host.OwnedPostgres()
    owner.observe(lambda *_args: {"started": True}, tmp_path, metadata, tmp_path / "postgres")
    monkeypatch.setattr(portable_postgres, "state_data_directory", lambda *_args: data)
    monkeypatch.setattr(portable_postgres, "process_matches", lambda *_args: True)
    command = MagicMock()
    monkeypatch.setattr(portable_postgres, "native_command", command)
    owner.close()
    arguments = command.call_args.args[1]
    assert arguments == ["-D", data, "-m", "fast", "-w", "-t", "10", "stop"]
    assert owner.record is None


def test_postgres_pid_change_blocks_stop_without_removing_pid(host, tmp_path, monkeypatch):
    from app.services import portable_postgres

    data = tmp_path / "data"
    data.mkdir()
    pid_file = data / "postmaster.pid"
    pid_file.write_text("9999\n" + str(data) + "\n0\n55432\n")
    owner = host.OwnedPostgres()
    owner.observe(
        lambda *_args: {"started": True},
        tmp_path,
        {"data_directory": str(data), "port": 55432},
        tmp_path / "postgres",
    )
    pid_file.write_text("8888\n" + str(data) + "\n0\n55432\n")
    monkeypatch.setattr(portable_postgres, "state_data_directory", lambda *_args: data)
    command = MagicMock()
    monkeypatch.setattr(portable_postgres, "native_command", command)
    with pytest.raises(host.DesktopError):
        owner.close()
    assert pid_file.exists()
    command.assert_not_called()


@pytest.mark.parametrize("fail_after_start", [False, True])
def test_prepare_ownership_is_captured_even_if_setup_fails(host, tmp_path, fail_after_start):
    from types import SimpleNamespace

    data = tmp_path / "data"
    data.mkdir()
    (data / "postmaster.pid").write_text("9999\n" + str(data) + "\n123456\n55432\n")
    cluster = SimpleNamespace(
        created=True,
        started=False,
        state=tmp_path,
        data=data,
        binaries=tmp_path / "postgres",
        configuration=SimpleNamespace(port=55432),
    )
    owner = host.OwnedPostgres()

    def prepare(selected):
        selected.started = True
        if fail_after_start:
            raise ValueError("synthetic setup failure")
        return {"port": 55432}

    if fail_after_start:
        with pytest.raises(ValueError, match="synthetic"):
            owner.prepare(prepare, cluster)
    else:
        assert owner.prepare(prepare, cluster) == {"port": 55432}
    assert owner.record[3:] == (9999, "123456")


def test_prepare_that_did_not_start_postgres_does_not_claim_it(host, tmp_path):
    from types import SimpleNamespace

    cluster = SimpleNamespace(created=True, started=False)
    owner = host.OwnedPostgres()
    with pytest.raises(ValueError):
        owner.prepare(MagicMock(side_effect=ValueError("synthetic")), cluster)
    assert owner.record is None


def test_postgres_observers_are_restored_on_error(host):
    from types import SimpleNamespace

    original_prepare, original_start = MagicMock(), MagicMock()
    portable = SimpleNamespace(
        ensure_started=original_start, PortablePostgres=SimpleNamespace(prepare=original_prepare)
    )
    with pytest.raises(ValueError):
        with host.observe_postgres(host.OwnedPostgres(), portable):
            assert portable.ensure_started is not original_start
            assert portable.PortablePostgres.prepare is not original_prepare
            raise ValueError("synthetic")
    assert portable.ensure_started is original_start
    assert portable.PortablePostgres.prepare is original_prepare


def test_healthy_existing_runtime_is_not_adopted(desktop, tmp_path, monkeypatch):
    config = desktop.Configuration.parse(local_values(tmp_path))
    state = Path(config.local["state_directory"])
    state.mkdir()
    (state / "sealed.json").write_text("{}")
    monkeypatch.setattr(desktop, "port_open", lambda _port: True)
    monkeypatch.setattr(desktop, "live_health", lambda _config: True)
    process = MagicMock(return_value=MagicMock(returncode=0))
    monkeypatch.setattr(desktop.subprocess, "run", process)
    session = desktop.RuntimeSession(config, tmp_path / "config.json", tmp_path / "log")
    with pytest.raises(desktop.DesktopError, match="puerto"):
        session.start()
    process.assert_not_called()
    session.close()
    assert session.process is None


def test_single_instance_secondary_only_sends_focus(desktop, tmp_path, monkeypatch):
    kernel = MagicMock()
    kernel.CreateMutexW.return_value = 123
    monkeypatch.setattr(desktop.ctypes, "WinDLL", lambda *_args, **_kwargs: kernel)
    monkeypatch.setattr(desktop.ctypes, "set_last_error", lambda _code: None)
    monkeypatch.setattr(desktop.ctypes, "get_last_error", lambda: 183)
    instance = desktop.SingleInstance(tmp_path / "instance.json")
    focus = MagicMock()
    monkeypatch.setattr(instance, "focus_existing", focus)
    assert instance.acquire() is False
    focus.assert_called_once()
    assert instance.server is None
    assert instance.handle is None
    instance.close()


def test_reopen_waits_for_closing_then_acquires_without_duplicate_runtime(desktop):
    instance = MagicMock(remote_state="CLOSING")
    instance.acquire.side_effect = [False, False, True]
    moment = [0.0]
    waiter = desktop.ReopenWait(instance, clock=lambda: moment[0])
    assert waiter.check() == "waiting"
    moment[0] = 5
    assert waiter.check() == "waiting"
    moment[0] = 10
    assert waiter.check() == "acquired"


def test_reopen_reports_pending_only_after_twelve_seconds(desktop):
    instance = MagicMock(remote_state="STOP_PENDING")
    instance.acquire.return_value = False
    moment = [0.0]
    waiter = desktop.ReopenWait(instance, clock=lambda: moment[0])
    for second in (0, 5, 11.9):
        moment[0] = second
        assert waiter.check() == "waiting"
    moment[0] = 12
    with pytest.raises(desktop.DesktopError) as error:
        waiter.check()
    assert error.value.code == "STOP_PENDING"


@pytest.mark.parametrize("state", ["STARTING", "RUNNING"])
def test_reopen_running_instance_only_focuses(desktop, state):
    instance = MagicMock(remote_state=state)
    instance.acquire.return_value = False
    assert desktop.ReopenWait(instance).check() == "focused"
    instance.acquire.assert_called_once()


@pytest.mark.parametrize("wait_failure", [False, True])
def test_cancelled_reopen_joins_pending_acquisition(desktop, monkeypatch, wait_failure):
    from types import SimpleNamespace

    root, window, worker = MagicMock(), MagicMock(), MagicMock()
    tkinter = SimpleNamespace(
        Toplevel=MagicMock(return_value=window), messagebox=MagicMock(), ttk=MagicMock(),
        BooleanVar=MagicMock(),
    )
    monkeypatch.setitem(sys.modules, "tkinter", tkinter)
    monkeypatch.setattr(desktop.threading, "Thread", MagicMock(return_value=worker))
    instance = MagicMock(remote_state="CLOSING")
    instance.acquire.return_value = False
    if wait_failure:
        root.wait_variable.side_effect = RuntimeError("synthetic window failure")
        with pytest.raises(RuntimeError, match="synthetic"):
            desktop.wait_for_instance(root, instance)
    else:
        assert desktop.wait_for_instance(root, instance) is False
    worker.start.assert_called_once()
    worker.join.assert_called_once()
    instance.acquire.assert_called_once()


@pytest.mark.parametrize("state", ["STARTING", "RUNNING"])
def test_secondary_open_never_creates_closing_dialog(desktop, monkeypatch, state):
    from types import SimpleNamespace

    window, messages = MagicMock(), MagicMock()
    monkeypatch.setitem(sys.modules, "tkinter", SimpleNamespace(
        Toplevel=window, messagebox=messages, ttk=MagicMock(),
    ))
    instance = MagicMock(remote_state=state)
    instance.acquire.return_value = False
    assert desktop.wait_for_instance(MagicMock(), instance) is False
    window.assert_not_called()
    messages.showwarning.assert_not_called()


def test_shutdown_redisplays_splash_and_runs_indeterminate_indicator(desktop):
    splash, status, spinner = MagicMock(), MagicMock(), MagicMock()
    splash.winfo_exists.return_value = True
    desktop.show_shutdown(splash, status, spinner)
    splash.deiconify.assert_called_once()
    splash.lift.assert_called_once()
    spinner.start.assert_called_once_with(40)
    status.configure.assert_called_once_with(text="Cerrando OCOTE y deteniendo servicios...")


def test_child_browser_window_survives_parent_and_closes_cooperatively(desktop, monkeypatch):
    parent = MagicMock(pid=9999)
    parent.poll.return_value = 0
    window = MagicMock(side_effect=[True, True, False])
    monkeypatch.setattr(desktop, "app_window", window)
    browser = desktop.BrowserSession(parent, Path("edge.exe"), Path("private-profile"))
    assert browser.visible()
    desktop.close_browser(browser)
    assert window.call_args_list[1].kwargs["close"] is True
    assert window.call_args_list[1].kwargs["profile"] == Path("private-profile")
    parent.terminate.assert_not_called()
    parent.kill.assert_not_called()
    parent.wait.assert_not_called()


def test_profile_matching_uses_native_process_argv(desktop, tmp_path):
    import os
    import subprocess

    if os.name != "nt":
        pytest.skip("Native Windows process identity required")
    profile = tmp_path / "private-profile"
    process = subprocess.Popen(
        [sys.executable, "-I", "-B", "-c", "import sys; sys.stdin.readline()",
         "--user-data-dir=" + str(profile)],
        stdin=subprocess.PIPE, text=True,
    )
    try:
        assert desktop.browser_owns_window(process.pid, Path(sys.executable), profile)
        assert not desktop.browser_owns_window(
            process.pid, Path(sys.executable), tmp_path / "other"
        )
    finally:
        process.stdin.write("STOP\n")
        process.stdin.flush()
        process.stdin.close()
        process.wait(timeout=10)


def test_port_check_includes_ipv6(desktop, monkeypatch):
    monkeypatch.setattr(desktop, "native_port_open", MagicMock(side_effect=OSError()))
    connection = MagicMock()
    connection.side_effect = [OSError(), MagicMock()]
    monkeypatch.setattr(desktop.socket, "create_connection", connection)
    assert desktop.port_open(8443)
    assert connection.call_args.args[0] == ("::1", 8443)


def test_port_check_uses_native_listener_table_without_connection(desktop, monkeypatch):
    native = MagicMock(return_value=True)
    probe = MagicMock()
    monkeypatch.setattr(desktop, "native_port_open", native)
    monkeypatch.setattr(desktop.socket, "create_connection", probe)
    assert desktop.port_open(8443)
    native.assert_called_once_with(8443)
    probe.assert_not_called()


def test_loopback_tls_keeps_localhost_hostname_and_closes_failed_socket(host, monkeypatch):
    context, connection = MagicMock(), MagicMock()
    probe = MagicMock(return_value=connection)
    monkeypatch.setattr(host.launcher.socket, "create_connection", probe)
    client = host.LoopbackHTTPSConnection("localhost", port=8443, timeout=3, context=context)
    client.connect()
    probe.assert_called_once_with(("127.0.0.1", 8443), 3)
    context.wrap_socket.assert_called_once_with(connection, server_hostname="localhost")
    context.wrap_socket.side_effect = ValueError("rejected")
    with pytest.raises(ValueError):
        client.connect()
    connection.close.assert_called_once()


def test_private_renewal_command_and_dialog_copy(desktop, tmp_path):
    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)), tmp_path / "config", tmp_path / "log"
    )
    session.lifecycle.transition("RUNNING")
    session.setup_mode = True
    session.process = MagicMock()
    session.process.poll.return_value = None
    session.renew_pairing()
    session.process.stdin.write.assert_called_once_with("RENEW_SETUP\n")
    session.process.terminate.assert_not_called()
    dialog = desktop.PairingDialog.__new__(desktop.PairingDialog)
    dialog.code, dialog.notice, dialog.window = MagicMock(), MagicMock(), MagicMock()
    dialog.code.get.return_value = "synthetic-private-pairing"
    dialog.copy_code()
    dialog.window.clipboard_append.assert_called_once_with("synthetic-private-pairing")
    dialog.notice.set.assert_called_once_with("Copiado")


@pytest.mark.parametrize("checkpoint", [
    "installing.json", "sealed.json", "local-failure.json", "maintenance.json",
])
def test_desktop_does_not_request_renewal_after_checkpoint(desktop, tmp_path, checkpoint):
    config = desktop.Configuration.parse(local_values(tmp_path))
    state = Path(config.local["state_directory"])
    state.mkdir()
    (state / checkpoint).write_text("{}")
    session = desktop.RuntimeSession(config, tmp_path / "config", tmp_path / "log")
    session.lifecycle.transition("RUNNING")
    session.setup_mode = True
    session.process = MagicMock()
    with pytest.raises(desktop.DesktopError):
        session.renew_pairing()
    session.process.stdin.write.assert_not_called()


@pytest.mark.parametrize("keep_alive,pool_failure", [(False, False), (True, False), (False, True)])
def test_host_stop_closes_server_then_owned_postgres(
    host, desktop, tmp_path, monkeypatch, capsys, keep_alive, pool_failure
):
    import threading
    import time
    from types import SimpleNamespace

    import uvicorn

    from tools import delivery

    config = desktop.Configuration.parse(local_values(tmp_path))
    root = tmp_path / "release"
    root.mkdir()
    started = threading.Event()
    order = []
    stop_requested_at = []

    class Input:
        def __iter__(self):
            assert started.wait(5)
            stop_requested_at.append(time.monotonic())
            yield "STOP\n"

    class Server:
        def __init__(self, options):
            assert options["timeout_graceful_shutdown"] == 2
            assert options["timeout_keep_alive"] == 2
            self.started = False
            self.should_exit = False
            self.force_exit = False

        def run(self):
            self.started = True
            started.set()
            waiting = threading.Event()
            for _attempt in range(200):
                if self.should_exit and (not keep_alive or self.force_exit):
                    order.append("http_stopped")
                    return
                waiting.wait(0.02)
            raise AssertionError("Server did not receive cooperative STOP")

    owner = MagicMock(record="owned-synthetic-pg")
    owner.close.side_effect = lambda: order.append("postgres_stopped")
    engine = MagicMock()

    def dispose():
        order.append("db_disposed")
        if pool_failure:
            raise RuntimeError("synthetic pool failure")

    engine.dispose.side_effect = dispose
    app = SimpleNamespace(state=SimpleNamespace(
        runtime=None, session_factory=SimpleNamespace(kw={"bind": engine})
    ))
    monkeypatch.setattr(host, "verify_release", lambda _config: (root, "synthetic-manifest"))
    monkeypatch.setattr(host, "setup_application", lambda *_args: (app, SimpleNamespace()))
    monkeypatch.setattr(host, "OwnedPostgres", lambda: owner)
    monkeypatch.setitem(sys.modules, "launcher", desktop)
    monkeypatch.setattr(desktop, "port_open", lambda _port: False)
    monkeypatch.setattr(host.sys, "stdin", Input())
    monkeypatch.setattr(uvicorn, "Config", lambda *_args, **options: options)
    monkeypatch.setattr(uvicorn, "Server", Server)
    monkeypatch.setattr(delivery, "logging_profile", lambda *_args: {})
    if pool_failure:
        with pytest.raises(RuntimeError, match="pool failure"):
            host.run(config)
    else:
        host.run(config)
    assert len(stop_requested_at) == 1
    assert time.monotonic() - stop_requested_at[0] < 3
    assert order == ["http_stopped", "db_disposed", "postgres_stopped"]
    owner.close.assert_called_once()
    engine.dispose.assert_called_once()
    output = capsys.readouterr().out
    if pool_failure:
        assert '"timeout_stage": "db_dispose"' in output
        assert '"phase": "complete"' not in output
    else:
        assert "stop_pending" not in output
        for name in ("http_stop_ms", "db_dispose_ms", "pg_stop_ms"):
            assert name in output
        assert ('"phase": "http_forced"' in output) is keep_alive


@pytest.mark.parametrize("instance,manifest,code", [
    ("other-instance", "signed-manifest", "RUNTIME_INSTANCE_MISMATCH"),
    ("sealed-instance", "other-manifest", "RUNTIME_MANIFEST_MISMATCH"),
    ("sealed-instance", "signed-manifest", None),
])
def test_runtime_readiness_requires_sealed_identity(
    host, desktop, tmp_path, monkeypatch, instance, manifest, code
):
    import io
    from types import SimpleNamespace

    config = desktop.Configuration.parse(local_values(tmp_path))
    live, ready = MagicMock(), MagicMock()
    live.__enter__.return_value = SimpleNamespace(
        status=200, read=io.BytesIO(b'{"status":"alive"}').read
    )
    ready.__enter__.return_value = SimpleNamespace(
        status=200, read=io.BytesIO(b'{"status":"ready"}').read,
        headers={"X-OCOTE-Instance": instance, "X-OCOTE-Manifest": manifest},
    )
    opener = MagicMock()
    opener.open.side_effect = [live, ready]
    monkeypatch.setattr(host.ssl, "create_default_context", MagicMock())
    monkeypatch.setattr(host.urllib.request, "build_opener", lambda *_args: opener)
    monitor = {"instance": "sealed-instance", "health_token": "private-monitor-token"}
    if code is None:
        assert host.runtime_identity(config, monitor, "signed-manifest")
    else:
        with pytest.raises(host.DesktopError) as error:
            host.runtime_identity(config, monitor, "signed-manifest")
        assert error.value.code == code
        assert "private-monitor-token" not in str(error.value)


@pytest.mark.parametrize("kind,code,retry,stage", [
    ("certificate", "TLS_VERIFY_FAILED", False, "TLS_VERIFY"),
    ("forbidden", "HEALTH_AUTH_REJECTED", False, "HEALTH_READY"),
    ("unavailable", "HEALTH_READY_UNAVAILABLE", True, "HEALTH_READY"),
    ("connection", "HEALTH_CONNECTION_PENDING", True, "HEALTH_READY"),
    ("json", "HEALTH_RESPONSE_INVALID", False, "HEALTH_READY"),
])
def test_readiness_failure_does_not_hide_permanent_errors(host, kind, code, retry, stage):
    import ssl
    import urllib.error

    errors = {
        "certificate": urllib.error.URLError(ssl.SSLCertVerificationError("private detail")),
        "forbidden": urllib.error.HTTPError("https://localhost", 403, "private detail", {}, None),
        "unavailable": urllib.error.HTTPError("https://localhost", 503, "private detail", {}, None),
        "connection": urllib.error.URLError(ConnectionRefusedError("private detail")),
        "json": ValueError("private detail"),
    }
    result = host.readiness_failure(errors[kind])
    assert result == (code, retry, stage)
    assert "private detail" not in str(result)


@pytest.mark.parametrize("failure", ["auth", "tls", "identity", "transient"])
def test_sealed_host_reports_readiness_failure_or_recovers(
    host, desktop, tmp_path, monkeypatch, capsys, failure
):
    import json
    import ssl
    import threading
    import urllib.error
    from types import SimpleNamespace

    import bootstrap
    import uvicorn

    from tools import delivery, delivery_runtime

    config = desktop.Configuration.parse(local_values(tmp_path))
    root = tmp_path / "release"
    root.mkdir()
    finished = threading.Event()
    controllers = []
    owner = MagicMock(record=None)
    app = SimpleNamespace(state=SimpleNamespace(runtime=None))
    errors = {
        "auth": urllib.error.HTTPError("https://localhost", 403, "private detail", {}, None),
        "tls": urllib.error.URLError(ssl.SSLCertVerificationError("private detail")),
        "identity": host.DesktopError("RUNTIME_INSTANCE_MISMATCH", "private detail"),
        "transient": urllib.error.HTTPError("https://localhost", 503, "private detail", {}, None),
    }
    identity = MagicMock(side_effect=[errors[failure], True])

    class Input:
        def __iter__(self):
            controllers.append(threading.current_thread())
            assert finished.wait(5)
            yield "STOP\n"

    class Server:
        def __init__(self, _options):
            self.started = False
            self.should_exit = False
            self.force_exit = False

        def run(self):
            self.started = True
            waiting = threading.Event()
            for _attempt in range(300):
                if self.should_exit:
                    finished.set()
                    return
                if failure == "transient" and identity.call_count == 2:
                    finished.set()
                waiting.wait(0.01)
            raise AssertionError("Readiness did not finish cooperatively")

    monkeypatch.setattr(bootstrap, "installation_state", lambda *_args, **_kwargs: "SEALED")
    monkeypatch.setattr(host, "verify_release", lambda _config: (root, "signed-manifest"))
    monkeypatch.setattr(delivery_runtime, "read_bootstrap", lambda _state: {
        "auth_origin": config.origin, "instance": "sealed-instance",
        "health_token": "private token",
    })
    monkeypatch.setattr(host, "runtime_identity", identity)
    monkeypatch.setattr(host, "runtime_tls_context", lambda _config: SimpleNamespace(
        verify_flags=ssl.VERIFY_X509_STRICT,
    ))
    monkeypatch.setattr(host, "OwnedPostgres", lambda: owner)
    monkeypatch.setitem(sys.modules, "launcher", desktop)
    monkeypatch.setattr(desktop, "port_open", lambda _port: False)
    monkeypatch.setattr(host.sys, "stdin", Input())
    monkeypatch.setattr(uvicorn, "Config", lambda *_args, **options: options)
    monkeypatch.setattr(uvicorn, "Server", Server)
    monkeypatch.setattr(
        delivery, "start_server", lambda _arguments, **_kwargs: uvicorn.run(app)
    )
    host.run(config)
    for controller in controllers:
        controller.join(timeout=1)
        assert not controller.is_alive()
    owner.close.assert_called_once()
    output = capsys.readouterr().out
    messages = [json.loads(line) for line in output.splitlines()]
    assert "private detail" not in output
    assert "private token" not in output
    assert any(message.get("phase") == "complete" for message in messages)
    if failure == "transient":
        assert identity.call_count == 2
        assert any(message.get("event") == "ready" for message in messages)
        assert not any(message.get("event") == "error" for message in messages)
    else:
        assert identity.call_count == 1
        assert not any(message.get("event") == "ready" for message in messages)
        assert any(message.get("event") == "error" for message in messages)


def test_launcher_rejects_readiness_error_without_waiting_for_host_exit(
    desktop, tmp_path, monkeypatch
):
    import json

    import bootstrap

    config = desktop.Configuration.parse(local_values(tmp_path))
    for name, value in config.local.items():
        if name != "state_directory":
            path = Path(value)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
    session = desktop.RuntimeSession(config, tmp_path / "config", tmp_path / "log")
    process = MagicMock()
    process.poll.return_value = None
    process.stdout = [json.dumps({
        "event": "error", "stage": "TLS_VERIFY", "code": "TLS_VERIFY_FAILED",
    })]
    monkeypatch.setattr(bootstrap, "installation_state", lambda *_args, **_kwargs: "SEALED")
    monkeypatch.setattr(desktop, "port_open", lambda _port: False)
    monkeypatch.setattr(desktop, "silent_process", lambda *_args, **_kwargs: process)
    reader = MagicMock()
    reader.start.side_effect = session._read
    monkeypatch.setattr(desktop.threading, "Thread", lambda **_kwargs: reader)
    session.ready = MagicMock()
    with pytest.raises(desktop.DesktopError) as error:
        session.start()
    assert error.value.code == "TLS_VERIFY_FAILED"
    session.ready.wait.assert_not_called()
    process.poll.assert_not_called()
    process.terminate.assert_not_called()
    process.kill.assert_not_called()
    session.log.close()


def test_launcher_records_only_safe_startup_diagnostics(desktop, tmp_path):
    import io
    import json
    from types import SimpleNamespace

    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)), tmp_path / "config", tmp_path / "log"
    )
    session.log = io.StringIO()
    session.process = SimpleNamespace(stdout=[json.dumps({
        "event": "startup", "stage": "HEALTH_READY", "code": "HEALTH_READY_UNAVAILABLE",
        "elapsed_ms": 1200, "health_token": "private detail",
    }), json.dumps({
        "event": "startup", "stage": "TLS_VERIFY", "code": "private detail", "elapsed_ms": -1,
    })])
    session._read()
    assert session.startup_stage == "TLS_VERIFY"
    assert session.startup_code is None
    assert "HEALTH_READY_UNAVAILABLE" in session.log.getvalue()
    assert '"elapsed_ms": 1200' in session.log.getvalue()
    assert "private detail" not in session.log.getvalue()
    assert '"elapsed_ms": -1' not in session.log.getvalue()


def test_missing_owned_pg_pid_skips_stop_without_waiting(host, tmp_path, monkeypatch):
    from app.services import portable_postgres

    owner = host.OwnedPostgres()
    data = tmp_path / "new-data"
    owner.record = (tmp_path, {"data_directory": str(data), "port": 5432}, tmp_path, 123, "0")
    command = MagicMock()
    monkeypatch.setattr(portable_postgres, "state_data_directory", lambda *_args: data)
    monkeypatch.setattr(portable_postgres, "native_command", command)
    owner.close()
    assert owner.record is None
    command.assert_not_called()


def test_launcher_logs_only_safe_shutdown_metrics(desktop, tmp_path):
    import io
    import json
    from types import SimpleNamespace

    session = desktop.RuntimeSession(
        desktop.Configuration.parse(local_values(tmp_path)), tmp_path / "config", tmp_path / "log"
    )
    session.log = io.StringIO()
    session.process = SimpleNamespace(stdout=[json.dumps({
        "event": "lifecycle", "phase": "complete", "http_stop_ms": 2010,
        "db_dispose_ms": 4, "pg_stop_ms": 20, "password": "never-log-this",
    })])
    session._read()
    assert session.close_timings == {"http_stop_ms": 2010, "db_dispose_ms": 4, "pg_stop_ms": 20}
    assert "never-log-this" not in session.log.getvalue()
    assert '"http_stop_ms": 2010' in session.log.getvalue()


def test_host_port_race_is_rejected_before_setup_or_postgres(host, desktop, tmp_path, monkeypatch):
    config = desktop.Configuration.parse(local_values(tmp_path))
    monkeypatch.setattr(host, "verify_release", lambda _config: (tmp_path, "synthetic-manifest"))
    monkeypatch.setitem(sys.modules, "launcher", desktop)
    monkeypatch.setattr(desktop, "port_open", lambda _port: True)
    setup = MagicMock()
    owner = MagicMock()
    monkeypatch.setattr(host, "setup_application", setup)
    monkeypatch.setattr(host, "OwnedPostgres", owner)
    with pytest.raises(host.DesktopError):
        host.run(config)
    setup.assert_not_called()
    owner.assert_not_called()


@pytest.fixture
def managed_transition(desktop, signed_delivery, tmp_path, monkeypatch):
    import importlib
    import shutil

    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

    managed = importlib.import_module("managed_update")
    boot = managed.bootstrap
    programs = tmp_path / "Programs/OCOTE Desktop"
    previous, current = programs / "1.2.0-rc4", programs / "1.2.0-rc5"
    key = Ed25519PrivateKey.generate()
    for bundle in (previous, current):
        artifact, signature, public = signed_delivery(
            application_version=bundle.name, signing_key=key
        )
        (bundle / "delivery").mkdir(parents=True)
        (bundle / "python").mkdir()
        (bundle / "python/python.exe").write_bytes(b"synthetic runtime; never execute")
        for source, name in ((artifact, "release.zip"), (signature, "release.zip.sig"),
                             (public, "public.pem")):
            shutil.copy2(source, bundle / "delivery" / name)
    base = tmp_path / "profile"
    tls, state = base / "desktop-installation/tls", base / "desktop-installation/state"
    tls.mkdir(parents=True)
    for name in ("ca.crt", "server.crt", "server.key"):
        (tls / name).write_bytes(b"synthetic preserved TLS")
    release = base / "versions" / ("0" * 64) / "release"
    release.mkdir(parents=True)
    config = base / "desktop-config.json"
    boot.atomic_json(config, {"mode": "local", "url": "https://localhost:8443", "local": {
        "release_directory": str(release), "python_executable": str(previous / "python/python.exe"),
        "state_directory": str(state), "artifact": str(previous / "delivery/release.zip"),
        "signature": str(previous / "delivery/release.zip.sig"),
        "public_key": str(previous / "delivery/public.pem"), "ca_file": str(tls / "ca.crt"),
        "tls_certificate": str(tls / "server.crt"), "tls_key": str(tls / "server.key"),
    }})
    monkeypatch.setattr(managed, "managed_root", lambda: programs)
    monkeypatch.setattr(managed, "port_open", lambda _port: False)
    monkeypatch.setattr(boot, "verify_bundle", lambda _bundle: {"python_version": "3.13.12"})
    monkeypatch.setattr(boot, "validate_tls", lambda _tls: True)
    monkeypatch.setattr(boot, "prepare_release", lambda *_args: release)
    managed.remember_binding(previous, base, config)
    return managed, previous, current, base, config, state, tls


@pytest.mark.parametrize("removed", [False, True])
def test_managed_preinstallation_rebinds_and_preserves_tls(managed_transition, desktop, removed):
    import shutil

    managed, previous, current, base, config, state, tls = managed_transition
    managed.bootstrap.private_directory(state)
    (state / "prepared.json").write_text('{"state":"prepared"}')
    (state / "paired.json").write_text('{"state":"paired"}')
    before = {file.name: file.read_bytes() for file in tls.iterdir()}
    if removed:
        shutil.rmtree(previous)
    plan = managed.plan_transition(current, base, config)
    assert plan["sealed"] is False
    managed.commit_transition(plan)
    updated = desktop.load_config(config)
    assert updated.local["python_executable"] == str(current / "python/python.exe")
    assert updated.local["state_directory"] == str(state)
    assert not state.exists()
    assert list((base / "desktop-installation").glob("setup-before-*/prepared.json"))
    assert list(base.glob("desktop-config-before-*.json"))
    assert {file.name: file.read_bytes() for file in tls.iterdir()} == before
    session = desktop.RuntimeSession(updated, config, base / "log")
    session.setup_mode = True
    assert session.entry_url == "https://localhost:8443/instalacion"


@pytest.mark.parametrize("removed", [False, True])
def test_managed_sealed_requires_protocol_and_preserves_data(managed_transition, removed):
    import json
    import shutil

    managed, previous, current, base, config, state, tls = managed_transition
    managed.bootstrap.private_directory(state)
    (state / "sealed.json").write_text(json.dumps({"state": "sealed", "instance": "synthetic"}))
    (state / "postgres-data").mkdir()
    (state / "postgres-data/PG_VERSION").write_text("18")
    before = (state / "sealed.json").read_bytes(), (tls / "server.key").read_bytes()
    if removed:
        shutil.rmtree(previous)
    plan = managed.plan_transition(current, base, config)
    assert plan["sealed"] is True
    with pytest.raises(managed.DesktopError, match="actualizar"):
        managed.bootstrap.configure_installed(current, base)
    def completed_protocol(_plan):
        receipt = base / "desktop-installation/test-upgrade/reopen.json"
        managed.bootstrap.atomic_json(receipt, {
            "state": "reopened", "instance": "synthetic",
            "artifact_sha256": managed.bootstrap.digest(current / "delivery/release.zip"),
        })
        return receipt

    with pytest.raises(managed.DesktopError):
        managed.commit_transition(plan)
    protocol = MagicMock(side_effect=completed_protocol)
    managed.bootstrap.configure_installed(current, base, update_sealed=protocol)
    protocol.assert_called_once()
    assert (state / "sealed.json").read_bytes() == before[0]
    assert (state / "postgres-data/PG_VERSION").read_text() == "18"
    assert (tls / "server.key").read_bytes() == before[1]
    assert json.loads(config.read_text())["local"]["python_executable"].startswith(str(current))


@pytest.mark.parametrize("marker", ["installing.json", "maintenance.json", "local-failure.json"])
def test_managed_transition_rejects_partial_state_without_changes(managed_transition, marker):
    managed, _previous, current, base, config, state, _tls = managed_transition
    managed.bootstrap.private_directory(state)
    (state / marker).write_text("{}")
    before = config.read_bytes()
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(current, base, config)
    assert error.value.code == "PARTIAL_INSTALL_BLOCKED"
    assert config.read_bytes() == before and (state / marker).exists()


def test_managed_transition_rejects_downgrade_and_signer_change(managed_transition):
    import shutil

    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

    managed, previous, current, base, config, _state, _tls = managed_transition
    older = previous.with_name("1.2.0-rc3")
    shutil.copytree(current, older)
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(older, base, config)
    assert error.value.code == "DOWNGRADE_REJECTED"
    other = Ed25519PrivateKey.generate().public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    )
    (current / "delivery/public.pem").write_bytes(other)
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(current, base, config)
    assert error.value.code == "SIGNER_MISMATCH"


def test_managed_transition_rejects_renamed_signed_package(managed_transition):
    import shutil

    managed, _previous, current, base, config, _state, _tls = managed_transition
    renamed = current.with_name("1.2.0-rc6")
    shutil.copytree(current, renamed)
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(renamed, base, config)
    assert error.value.code == "VERSION_UNVERIFIED"


def test_preinstallation_with_pgdata_is_never_reset(managed_transition):
    managed, _previous, current, base, config, state, _tls = managed_transition
    managed.bootstrap.private_directory(state)
    (state / "postgres-data").mkdir()
    (state / "postgres-data/PG_VERSION").write_text("18")
    before = config.read_bytes()
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(current, base, config)
    assert error.value.code == "PARTIAL_INSTALL_BLOCKED"
    assert config.read_bytes() == before
    assert (state / "postgres-data/PG_VERSION").read_text() == "18"


@pytest.mark.parametrize("mode", ["remote", "custom"])
def test_managed_transition_never_overwrites_remote_or_external_paths(managed_transition, mode):
    import json

    managed, _previous, current, base, config, _state, _tls = managed_transition
    if mode == "remote":
        values = {"mode": "remote", "url": "https://ocote.example.invalid"}
    else:
        values = json.loads(config.read_text())
        values["local"]["python_executable"] = str(base / "custom/python/python.exe")
    managed.bootstrap.atomic_json(config, values)
    before = config.read_bytes()
    assert managed.plan_transition(current, base, config) is None
    assert config.read_bytes() == before


def test_managed_transition_rejects_corrupt_routes(managed_transition):
    import json

    managed, _previous, current, base, config, _state, _tls = managed_transition
    values = json.loads(config.read_text())
    values["local"]["state_directory"] = str(base / "foreign-state")
    managed.bootstrap.atomic_json(config, values)
    with pytest.raises(managed.DesktopError) as error:
        managed.plan_transition(current, base, config)
    assert error.value.code == "MANAGED_PATH_REJECTED"


def test_installer_mutex_blocks_launcher_without_stopping_processes(desktop, monkeypatch):
    kernel = MagicMock()
    kernel.OpenMutexW.return_value = 123
    monkeypatch.setattr(desktop.ctypes, "WinDLL", lambda *_args, **_kwargs: kernel)
    assert desktop.installer_active()
    kernel.CloseHandle.assert_called_once_with(123)


@pytest.fixture
def installer_maintenance(desktop):
    import importlib

    return importlib.import_module("installer_maintenance")


def test_installer_uses_authenticated_stop_ipc(desktop, installer_maintenance, tmp_path):
    base = tmp_path / "OCOTE"
    (base / "desktop").mkdir(parents=True)
    (base / "desktop/launcher.log").write_text("normal inherited log")
    instance = desktop.SingleInstance(base / "desktop/instance.json")
    instance.state_provider = lambda: "RUNNING"
    try:
        assert instance.acquire()
        assert installer_maintenance.request_launcher_stop(base)
        assert instance.requests.get(timeout=2) == "stop"
    finally:
        instance.close()


@pytest.mark.parametrize("temporary_binary", [False, True])
def test_installer_stops_verified_pg_with_fast_15s(
    installer_maintenance, tmp_path, monkeypatch, temporary_binary
):
    import json

    from app.services import portable_postgres

    base, programs = tmp_path / "OCOTE", tmp_path / "Programs/OCOTE Desktop"
    data = base / "desktop-installation/state/postgres-data"
    data.mkdir(parents=True)
    (data / "postmaster.pid").write_text("12345\n" + str(data) + "\n111\n5432\n")
    release = base / "versions/synthetic/release"
    (release / "postgres/bin").mkdir(parents=True)
    (release / "postgres/bin/pg_ctl.exe").write_bytes(b"synthetic; never execute")
    (base / "desktop-config.json").write_text(json.dumps({
        "mode": "local", "local": {"release_directory": str(release)},
    }))
    command = MagicMock()
    monkeypatch.setattr(portable_postgres, "process_matches", lambda *_args: True)
    monkeypatch.setattr(portable_postgres, "native_command", command)
    monkeypatch.setattr(
        installer_maintenance, "process_image", lambda _pid: release / "postgres/bin/postgres.exe"
    )
    support = tmp_path / "signed-support" if temporary_binary else None
    if temporary_binary:
        (release / "postgres/bin/pg_ctl.exe").unlink()
        (support / "postgres/bin").mkdir(parents=True)
        (support / "postgres/bin/pg_ctl.exe").write_bytes(b"synthetic fallback; never execute")
    installer_maintenance.stop_owned_postgres(base, programs, support)
    assert command.call_args.args[1] == ["-D", data, "-m", "fast", "-w", "-t", "15", "stop"]
    expected = (support if temporary_binary else release) / "postgres/bin/pg_ctl.exe"
    assert command.call_args.args[0] == expected
    assert (data / "postmaster.pid").is_file()


def test_installer_does_not_force_a_remaining_python(installer_maintenance, tmp_path, monkeypatch):
    monkeypatch.setattr(installer_maintenance, "request_launcher_stop", lambda _base: False)
    pg_stop = MagicMock()
    monkeypatch.setattr(installer_maintenance, "stop_owned_postgres", pg_stop)
    monkeypatch.setattr(
        installer_maintenance, "managed_processes", lambda *_args: [(123, "python.exe")]
    )
    with pytest.raises(installer_maintenance.DesktopError) as error:
        installer_maintenance.stop_running(tmp_path / "OCOTE", tmp_path / "Programs")
    assert error.value.code == "PROCESS_STOP_PENDING"
    pg_stop.assert_called_once()


@pytest.mark.parametrize("clean", [False, True])
def test_fixed_installer_preserves_or_archives_data_and_removes_legacy_shortcuts(
    installer_maintenance, tmp_path, monkeypatch, clean
):
    base, programs = tmp_path / "OCOTE", tmp_path / "Programs/OCOTE Desktop"
    state = base / "desktop-installation/state/postgres-data"
    state.mkdir(parents=True)
    (state / "PG_VERSION").write_text("18")
    (base / "desktop").mkdir()
    (base / "desktop/launcher.log").write_text("normal inherited log")
    (base / "desktop-config.json").write_text("{}")
    (base / "release-signing").mkdir()
    (base / "release-signing/preserved-key-reference.txt").write_text("never change")
    legacy = programs / "1.2.0-rc4"
    legacy.mkdir(parents=True)
    (legacy / "unins000.exe").write_bytes(b"synthetic; subprocess mocked")
    links = tmp_path / "links"
    links.mkdir()
    (links / "OCOTE 1.2.0-rc4.lnk").write_text("old shortcut")
    (links / "OCOTE.lnk").write_text("current shortcut")
    (links / "OCOTE/1.2.0-rc4").mkdir(parents=True)
    (links / "OCOTE/1.2.0-rc4/OCOTE.lnk").write_text("old version menu entry")
    monkeypatch.setattr(installer_maintenance, "known_folder", lambda _identity: links)
    uninstall = MagicMock()
    monkeypatch.setattr(installer_maintenance.subprocess, "run", uninstall)
    installer_maintenance.uninstall_previous(base, programs)
    assert uninstall.call_args.args[0][1:] == ["/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART"]
    assert not legacy.exists() and not (links / "OCOTE 1.2.0-rc4.lnk").exists()
    assert (links / "OCOTE.lnk").exists()
    assert not (links / "OCOTE/1.2.0-rc4/OCOTE.lnk").exists()
    if clean:
        archive = installer_maintenance.clean_profile(base)
        assert (archive / "desktop-installation/state/postgres-data/PG_VERSION").read_text() == "18"
        assert not (base / "desktop-installation").exists()
    else:
        assert (state / "PG_VERSION").read_text() == "18"
    assert (base / "release-signing/preserved-key-reference.txt").read_text() == "never change"


def test_fixed_path_uses_saved_previous_version_and_requires_upgrade(
    managed_transition, monkeypatch
):
    import shutil

    managed, previous, current, base, config, state, _tls = managed_transition
    programs = previous.parent
    for folder in ("python", "delivery"):
        shutil.copytree(previous / folder, programs / folder)
    values = __import__("json").loads(config.read_text())
    for name in ("python_executable", "artifact", "signature", "public_key"):
        values["local"][name] = values["local"][name].replace(str(previous), str(programs))
    managed.bootstrap.atomic_json(config, values)
    managed.remember_binding(programs, base, config)
    state.mkdir()
    (state / "sealed.json").write_text('{"state":"sealed","instance":"synthetic"}')
    for folder in ("python", "delivery"):
        shutil.rmtree(programs / folder)
        shutil.copytree(current / folder, programs / folder)
    plan = managed.plan_transition(programs, base, config)
    assert plan is not None and plan["sealed"] and plan["version"] == "1.2.0rc5"


def test_new_inno_blocks_processes_and_keeps_shortcuts_versioned():
    source = (
        Path(__file__).resolve().parents[2] / "desktop/installer/ocote-desktop.iss"
    ).read_text()
    assert "function InitializeSetup" in source and "function InitializeUninstall" in source
    assert "function PrepareToInstall" in source and "Win32_Process" in source
    assert "AppId=OCOTE.Desktop\n" in source
    assert "OCOTE-Desktop-Installer" in source and "DeinitializeUninstall" in source
    assert '{autodesktop}\\OCOTE"' in source
    assert "DefaultDirName={localappdata}\\Programs\\OCOTE Desktop\n" in source
    assert "CurUninstallStepChanged" in source and "--clean" in source
    assert "[UninstallDelete]" not in source


def test_app_mode_browser_cleanup_cannot_touch_runtime(desktop, monkeypatch):
    window = MagicMock()
    monkeypatch.setattr(desktop, "app_window", window)
    browser = MagicMock(pid=9999)
    browser.poll.return_value = None
    desktop.close_browser(browser)
    window.assert_called_once_with(9999, close=True)
    browser.wait.assert_called_once_with(timeout=10)
    browser.terminate.assert_not_called()


def test_slow_browser_close_does_not_force_any_process(desktop, monkeypatch):
    import subprocess

    monkeypatch.setattr(desktop, "app_window", MagicMock())
    browser = MagicMock(pid=9999)
    browser.poll.return_value = None
    browser.wait.side_effect = subprocess.TimeoutExpired("synthetic-browser", 10)
    with pytest.raises(desktop.DesktopError) as error:
        desktop.close_browser(browser)
    assert error.value.code == "BROWSER_CLOSE_PENDING"
    browser.terminate.assert_not_called()
    browser.kill.assert_not_called()


@pytest.mark.parametrize("state", ["RUNNING", "CLOSING", "STOP_PENDING"])
def test_instance_ipc_reads_authenticated_status_without_starting_runtime(
    desktop, tmp_path, monkeypatch, state
):
    import json

    record = tmp_path / "instance.json"
    record.write_text(json.dumps({"port": 12345, "token": "synthetic-private-token"}))
    connection = MagicMock()
    connection.__enter__.return_value = connection
    connection.recv.return_value = (json.dumps({"state": state}) + "\n").encode()
    monkeypatch.setattr(desktop.socket, "create_connection", lambda *_args, **_kwargs: connection)
    instance = desktop.SingleInstance(record)
    instance.focus_existing()
    assert instance.remote_state == state
    connection.sendall.assert_called_once_with(b"synthetic-private-token\n")


@pytest.mark.parametrize("slow_reply", [False, True])
def test_instance_ipc_rejects_empty_or_unbounded_status(desktop, tmp_path, monkeypatch, slow_reply):
    import json

    record = tmp_path / "instance.json"
    record.write_text(json.dumps({"port": 12345, "token": "synthetic-private-token"}))
    connection = MagicMock()
    connection.__enter__.return_value = connection
    connection.recv.side_effect = [b"{", b'"state":"RUNNING"}\n'] if slow_reply else [b""]
    moments = iter([0.0, 0.0, 0.6])
    monkeypatch.setattr(desktop.time, "monotonic", lambda: next(moments))
    monkeypatch.setattr(desktop.socket, "create_connection", lambda *_args, **_kwargs: connection)
    with pytest.raises(desktop.DesktopError) as error:
        desktop.SingleInstance(record).focus_existing()
    assert error.value.code == "INSTANCE_BUSY"
    connection.recv.assert_called_once()


@pytest.mark.parametrize("mutation", [None, "extracted", "signature"])
def test_desktop_requires_exact_ed25519_signed_release(host, desktop, tmp_path, mutation):
    import base64
    import hashlib
    import json
    import zipfile

    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

    root = tmp_path / "release_directory"
    root.mkdir()
    content = b"synthetic package file - never executed"
    (root / "example.txt").write_bytes(content)
    manifest = {
        "application": "OCOTE",
        "format": 1,
        "files": {
            "example.txt": {
                "bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        },
    }
    (root / "manifest.json").write_bytes(host.canonical(manifest))
    artifact = tmp_path / "artifact"
    with zipfile.ZipFile(artifact, "w") as archive:
        archive.writestr("manifest.json", host.canonical(manifest))
        archive.writestr("example.txt", content)
    key = Ed25519PrivateKey.generate()
    public = key.public_key()
    (tmp_path / "public_key").write_bytes(
        public.public_bytes(
            serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )
    payload = {
        "format": "ocote-ed25519-v1",
        "algorithm": "Ed25519",
        "key_id": hashlib.sha256(
            public.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        ).hexdigest(),
        "zip_sha256": host.digest(artifact),
        "manifest_sha256": hashlib.sha256(host.canonical(manifest)).hexdigest(),
    }
    signature = key.sign(host.canonical(payload))
    if mutation == "signature":
        signature = bytes([signature[0] ^ 1]) + signature[1:]
    (tmp_path / "signature").write_text(
        json.dumps({"payload": payload, "signature": base64.b64encode(signature).decode()})
    )
    if mutation == "extracted":
        (root / "example.txt").write_bytes(b"tampered")
    config = desktop.Configuration.parse(local_values(tmp_path))
    if mutation:
        with pytest.raises((ValueError, InvalidSignature)):
            host.verify_release(config)
    else:
        assert host.verify_release(config)[0] == root


def test_native_runtime_children_are_hidden_only_inside_desktop_host(host, monkeypatch):
    captured = []

    class Child:
        def __init__(self, *_arguments, **options):
            captured.append(options)

    monkeypatch.setattr(host.subprocess, "Popen", Child)
    with host.hidden_native_children():
        host.subprocess.Popen(["synthetic-pg-ctl.exe"])
        assert captured[0]["creationflags"] & host.launcher.NO_WINDOW == host.launcher.NO_WINDOW
    assert host.subprocess.Popen is Child


@pytest.mark.parametrize(
    "status,body,expected",
    [
        (200, b'{"status":"alive"}', True),
        (200, b'{"status":"another-service"}', False),
        (503, b'{"status":"alive"}', False),
    ],
)
def test_health_requires_https_exact_ocote_response(
    desktop, tmp_path, monkeypatch, status, body, expected
):
    config = desktop.Configuration.parse(local_values(tmp_path))
    context = MagicMock()
    tls = MagicMock(return_value=context)
    monkeypatch.setattr(desktop.ssl, "create_default_context", tls)
    response = MagicMock(status=status)
    response.read.return_value = body
    opener = MagicMock()
    opener.open.return_value.__enter__.return_value = response
    monkeypatch.setattr(desktop.urllib.request, "build_opener", lambda *_args: opener)
    assert desktop.live_health(config) is expected
    tls.assert_called_once_with(cafile=config.local["ca_file"])
    opener.open.assert_called_once_with("https://localhost:8443/api/v1/health/live", timeout=2)
