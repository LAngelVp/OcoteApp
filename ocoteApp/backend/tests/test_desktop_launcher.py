import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest


@pytest.fixture(scope="module")
def desktop():
    path = Path(__file__).resolve().parents[2] / "desktop/launcher.py"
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
    process.wait.assert_called_once_with(timeout=90)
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
    process.terminate.assert_not_called()
    process.kill.assert_not_called()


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
    assert arguments == ["-D", data, "-m", "fast", "-w", "-t", "60", "stop"]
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


def test_healthy_existing_runtime_is_checked_and_reused(desktop, tmp_path, monkeypatch):
    config = desktop.Configuration.parse(local_values(tmp_path))
    monkeypatch.setattr(desktop, "port_open", lambda _port: True)
    monkeypatch.setattr(desktop, "live_health", lambda _config: True)
    process = MagicMock(return_value=MagicMock(returncode=0))
    monkeypatch.setattr(desktop.subprocess, "run", process)
    session = desktop.RuntimeSession(config, tmp_path / "config.json", tmp_path / "log")
    assert session.start() == "reused"
    assert "--check-running" in process.call_args.args[0]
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
    instance.close()


def test_app_mode_browser_cleanup_cannot_touch_runtime(desktop, monkeypatch):
    window = MagicMock()
    monkeypatch.setattr(desktop, "app_window", window)
    browser = MagicMock(pid=9999)
    browser.poll.return_value = None
    desktop.close_browser(browser)
    window.assert_called_once_with(9999, close=True)
    browser.wait.assert_called_once_with(timeout=10)
    browser.terminate.assert_not_called()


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
