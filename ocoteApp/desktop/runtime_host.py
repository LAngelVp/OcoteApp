import argparse
import base64
import hashlib
import importlib
import json
import ssl
import subprocess
import sys
import threading
import urllib.request
import zipfile
from contextlib import contextmanager
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
launcher = importlib.import_module("launcher")
DesktopError, NoRedirect, load_config = (
    launcher.DesktopError,
    launcher.NoRedirect,
    launcher.load_config,
)


@contextmanager
def hidden_native_children():
    original = subprocess.Popen

    class HiddenProcess(original):
        def __init__(self, *arguments, **options):
            options["creationflags"] = options.get("creationflags", 0) | launcher.NO_WINDOW
            super().__init__(*arguments, **options)

    subprocess.Popen = HiddenProcess
    try:
        yield
    finally:
        subprocess.Popen = original


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True).encode("ascii")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def plain_path(path):
    return all(not part.is_symlink() and not part.is_junction() for part in (path, *path.parents))


def verify_release(config):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    local = config.local
    root = Path(local["release_directory"])
    if (
        not root.is_dir()
        or not plain_path(root)
        or any((parent / ".git").exists() for parent in (root, *root.parents))
    ):
        raise DesktopError(
            "RELEASE_REJECTED",
            "Selecciona una distribucion extraida fuera del repositorio de desarrollo.",
        )
    artifact, signature, public = (
        Path(local[name]) for name in ("artifact", "signature", "public_key")
    )
    if any(not plain_path(path) for path in (artifact, signature, public)):
        raise ValueError("Linked trust input")
    key = serialization.load_pem_public_key(public.read_bytes())
    if not isinstance(key, Ed25519PublicKey):
        raise ValueError("Expected Ed25519")
    envelope = json.loads(signature.read_text(encoding="utf-8"))
    with zipfile.ZipFile(artifact) as archive:
        manifest = json.loads(archive.read("manifest.json"))
    expected = {
        "format": "ocote-ed25519-v1",
        "algorithm": "Ed25519",
        "key_id": hashlib.sha256(
            key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        ).hexdigest(),
        "zip_sha256": digest(artifact),
        "manifest_sha256": hashlib.sha256(canonical(manifest)).hexdigest(),
    }
    if set(envelope) != {"payload", "signature"} or envelope["payload"] != expected:
        raise ValueError("Signed payload differs")
    key.verify(base64.b64decode(envelope["signature"], validate=True), canonical(expected))
    if manifest.get("application") != "OCOTE" or manifest.get("format") != 1:
        raise ValueError("Unsupported application")
    if json.loads((root / "manifest.json").read_text()) != manifest:
        raise ValueError("Extracted manifest differs")
    for name, metadata in manifest["files"].items():
        relative = PurePosixPath(name)
        candidate = root.joinpath(*relative.parts)
        if (
            relative.is_absolute()
            or ".." in relative.parts
            or "\\" in name
            or ":" in name
            or not plain_path(candidate)
            or not candidate.resolve().is_relative_to(root.resolve())
            or not candidate.is_file()
            or candidate.stat().st_size != metadata["bytes"]
            or digest(candidate) != metadata["sha256"]
        ):
            raise ValueError("Extracted file differs")
    return root, expected["manifest_sha256"]


class OwnedPostgres:
    def __init__(self):
        self.record = None

    def observe(self, original, state, metadata, binaries):
        result = original(state, metadata, binaries)
        if result.get("started"):
            data = Path(metadata["data_directory"])
            lines = (data / "postmaster.pid").read_text().splitlines()
            self.record = (Path(state), dict(metadata), Path(binaries), int(lines[0]))
        return result

    def close(self):
        if self.record is None:
            return
        from app.services.portable_postgres import (
            native_command,
            process_matches,
            state_data_directory,
        )

        state, metadata, binaries, pid = self.record
        data = state_data_directory(state, metadata["data_directory"])
        pid_file = data / "postmaster.pid"
        if not pid_file.exists():
            self.record = None
            return
        lines = pid_file.read_text().splitlines()
        if (
            len(lines) < 4
            or int(lines[0]) != pid
            or Path(lines[1]).resolve() != data.resolve()
            or int(lines[3]) != metadata["port"]
            or not process_matches(pid, binaries / "bin/postgres.exe", data)
        ):
            raise DesktopError(
                "POSTGRES_IDENTITY_CHANGED",
                "PostgreSQL cambio de identidad; no se detuvo ni se borro su PID.",
            )
        native_command(
            binaries / "bin/pg_ctl.exe",
            ["-D", data, "-m", "fast", "-w", "-t", "60", "stop"],
            state,
            label="desktop-safe-stop",
        )
        self.record = None


def runtime_identity(config, bootstrap, manifest_hash):
    context = ssl.create_default_context(cafile=config.local["ca_file"])
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect(), urllib.request.HTTPSHandler(context=context)
    )
    with opener.open(config.origin + "/api/v1/health/live", timeout=3) as response:
        if response.status != 200 or json.loads(response.read(4096)) != {"status": "alive"}:
            return False
    request = urllib.request.Request(
        config.origin + "/api/v1/health/ready",
        headers={"X-Health-Token": bootstrap["health_token"]},
    )
    with opener.open(request, timeout=3) as response:
        return (
            response.status == 200
            and json.loads(response.read(4096)) == {"status": "ready"}
            and response.headers.get("X-OCOTE-Instance") == bootstrap["instance"]
            and response.headers.get("X-OCOTE-Manifest") == manifest_hash
        )


def run(config, check_running=False):
    root, manifest_hash = verify_release(config)
    sys.path.insert(0, str(root / "backend"))
    import uvicorn
    from app.services import portable_postgres
    from tools.delivery import start_server
    from tools.delivery_runtime import read_bootstrap

    state = Path(config.local["state_directory"])
    bootstrap = read_bootstrap(state)
    if bootstrap["auth_origin"] != config.origin or (state / "maintenance.json").exists():
        raise DesktopError(
            "STATE_REJECTED", "El origen sellado no coincide o existe mantenimiento pendiente."
        )
    monitor = {name: bootstrap[name] for name in ("instance", "health_token")}
    bootstrap.clear()
    if check_running:
        if not runtime_identity(config, monitor, manifest_hash):
            raise DesktopError("FOREIGN_RUNTIME", "El servicio no corresponde a esta instalacion.")
        return
    stop = threading.Event()
    server_holder = []
    owned = OwnedPostgres()
    original_start = portable_postgres.ensure_started
    original_run = uvicorn.run

    def observe(state, metadata, binaries):
        return owned.observe(original_start, state, metadata, binaries)

    def control():
        for line in sys.stdin:
            if line.strip() == "STOP":
                break
        stop.set()
        if server_holder:
            server_holder[0].should_exit = True

    def serve(app, **options):
        server = uvicorn.Server(uvicorn.Config(app, **options))
        server_holder.append(server)
        if stop.is_set():
            return

        def ready():
            while not stop.wait(0.2):
                try:
                    if server.started and runtime_identity(config, monitor, manifest_hash):
                        print('{"event":"ready"}', flush=True)
                        return
                except (OSError, ValueError):
                    continue

        threading.Thread(target=ready, daemon=True).start()
        server.run()

    portable_postgres.ensure_started = observe
    uvicorn.run = serve
    threading.Thread(target=control, daemon=True).start()
    try:
        start_server(
            SimpleNamespace(
                action="runtime",
                state=state,
                port=config.port,
                behind_approved_proxy=False,
                tls_cert=Path(config.local["tls_certificate"]),
                tls_key=Path(config.local["tls_key"]),
                artifact=Path(config.local["artifact"]),
                signature=Path(config.local["signature"]),
                public_key=Path(config.local["public_key"]),
                log_file=state / "desktop-runtime.log",
                log_max_bytes=10485760,
                log_files=5,
            )
        )
    finally:
        stop.set()
        uvicorn.run = original_run
        portable_postgres.ensure_started = original_start
        owned.close()
        monitor.clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--check-running", action="store_true")
    arguments = parser.parse_args()
    try:
        with hidden_native_children():
            run(load_config(arguments.config), arguments.check_running)
    except Exception as error:
        code = getattr(error, "code", "DESKTOP_RUNTIME_FAILED")
        allowed = {
            "PACKAGE_REQUIRED",
            "CONFIG_INVALID",
            "RELEASE_REJECTED",
            "STATE_REJECTED",
            "SETUP_SEAL_FAILED",
            "SETUP_LOCAL_PORT_IN_USE",
            "SETUP_LOCAL_RECOVERY_REQUIRED",
            "SETUP_LOCAL_IDENTITY_REJECTED",
            "POSTGRES_IDENTITY_CHANGED",
        }
        code = code if code in allowed else "DESKTOP_RUNTIME_FAILED"
        print(json.dumps({"event": "error", "code": code}), flush=True)
        raise SystemExit(1) from None
