import argparse
import base64
import hashlib
import http.client
import importlib
import json
import os
import ssl
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import zipfile
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

sys.path.insert(0, str(Path(__file__).resolve().parent))
launcher = importlib.import_module("launcher")
DesktopError, NoRedirect, load_config = (
    launcher.DesktopError,
    launcher.NoRedirect,
    launcher.load_config,
)
runtime_tls_context = importlib.import_module("bootstrap").runtime_tls_context
_verified_snapshots = {}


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


def verify_release(config, *, cache_directory=None):
    if cache_directory is not None:
        from bootstrap import OpeningVerification, verified_tree

        local = config.local
        root = Path(local["release_directory"])
        bundle = Path(local["python_executable"]).parent.parent
        if any(Path(local[name]) != bundle / "delivery" / file for name, file in (
            ("artifact", "release.zip"), ("signature", "release.zip.sig"),
        )):
            return verify_release(config)
        opening = OpeningVerification(bundle, cache_directory=cache_directory)
        manifest, identity = opening.artifact(
            local["artifact"], local["signature"], local["public_key"],
        )
        encoded = canonical(manifest)
        if (root / "manifest.json").read_bytes() != encoded:
            raise ValueError("Extracted manifest differs")
        snapshot = verified_tree(root, {**manifest["files"], "manifest.json": {
            "bytes": len(encoded), "sha256": hashlib.sha256(encoded).hexdigest(),
        }}, cache_directory)
        _verified_snapshots[(root.absolute(), identity)] = snapshot
        return root, identity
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
    from bootstrap import tree_files

    encoded = canonical(manifest)
    files = {**manifest["files"], "manifest.json": {
        "bytes": len(encoded), "sha256": hashlib.sha256(encoded).hexdigest(),
    }}
    if tree_files(root) != files:
        raise ValueError("Extracted file differs")
    return root, expected["manifest_sha256"]


class OwnedPostgres:
    def __init__(self):
        self.record = None

    def observe(self, original, state, metadata, binaries):
        import inspect

        options = {}
        if "on_started" in inspect.signature(original).parameters:
            options["on_started"] = self.capture
        result = original(state, metadata, binaries, **options)
        if result.get("started"):
            self.capture(state, metadata, binaries)
        return result

    def capture(self, state, metadata, binaries):
        data = Path(metadata["data_directory"])
        lines = (data / "postmaster.pid").read_text().splitlines()
        if (
            len(lines) < 4
            or Path(lines[1]).resolve() != data.resolve()
            or int(lines[3]) != metadata["port"]
        ):
            raise DesktopError(
                "POSTGRES_IDENTITY_CHANGED",
                "No se pudo confirmar la identidad del PostgreSQL iniciado.",
            )
        candidate = (Path(state), dict(metadata), Path(binaries), int(lines[0]), lines[2])
        if self.record is not None and self.record != candidate:
            raise DesktopError(
                "POSTGRES_IDENTITY_CHANGED",
                "No se puede reemplazar la propiedad de otro PostgreSQL.",
            )
        self.record = candidate

    def prepare(self, original, cluster):
        try:
            return original(cluster)
        finally:
            if cluster.created and cluster.started:
                self.capture(
                    cluster.state,
                    {"data_directory": str(cluster.data), "port": cluster.configuration.port},
                    cluster.binaries,
                )

    def close(self, *, timeout=10, stop_binary=None):
        if self.record is None:
            return
        from app.services.portable_postgres import (
            native_command,
            process_matches,
            state_data_directory,
        )

        state, metadata, binaries, pid, started_at = self.record
        data = state_data_directory(state, metadata["data_directory"])
        pid_file = data / "postmaster.pid"
        if not pid_file.exists():
            self.record = None
            return
        lines = pid_file.read_text().splitlines()
        if (
            len(lines) < 4
            or int(lines[0]) != pid
            or lines[2] != started_at
            or Path(lines[1]).resolve() != data.resolve()
            or int(lines[3]) != metadata["port"]
            or not process_matches(pid, binaries / "bin/postgres.exe", data)
        ):
            raise DesktopError(
                "POSTGRES_IDENTITY_CHANGED",
                "PostgreSQL cambio de identidad; no se detuvo ni se borro su PID.",
            )
        native_command(
            stop_binary or binaries / "bin/pg_ctl.exe",
            ["-D", data, "-m", "fast", "-w", "-t", str(timeout), "stop"],
            state,
            label="desktop-safe-stop",
        )
        self.record = None


@contextmanager
def observe_postgres(owner, portable):
    original_start = portable.ensure_started
    original_prepare = portable.PortablePostgres.prepare

    def start(state, metadata, binaries):
        return owner.observe(original_start, state, metadata, binaries)

    def prepare(cluster):
        return owner.prepare(original_prepare, cluster)

    portable.ensure_started = start
    portable.PortablePostgres.prepare = prepare
    try:
        yield
    finally:
        portable.ensure_started = original_start
        portable.PortablePostgres.prepare = original_prepare


def lifecycle_event(phase, **metrics):
    print(json.dumps({"event": "lifecycle", "phase": phase, **metrics}), flush=True)


def readiness_failure(error):
    if getattr(error, "stage", None) == "TLS_VERIFY":
        return "TLS_PROFILE_REJECTED", False, "TLS_VERIFY"
    if isinstance(error, DesktopError):
        return error.code, False, "HEALTH_READY"
    if isinstance(error, urllib.error.HTTPError):
        if error.code in {401, 403}:
            return "HEALTH_AUTH_REJECTED", False, "HEALTH_READY"
        if 500 <= error.code < 600:
            return "HEALTH_READY_UNAVAILABLE", True, "HEALTH_READY"
        return "HEALTH_HTTP_REJECTED", False, "HEALTH_READY"
    reason = error.reason if isinstance(error, urllib.error.URLError) else error
    if isinstance(reason, ssl.SSLCertVerificationError):
        return "TLS_VERIFY_FAILED", False, "TLS_VERIFY"
    if isinstance(reason, ssl.SSLError):
        return "TLS_HANDSHAKE_FAILED", False, "TLS_VERIFY"
    if isinstance(reason, FileNotFoundError):
        return "TLS_CA_MISSING", False, "TLS_VERIFY"
    if isinstance(reason, ValueError):
        return "HEALTH_RESPONSE_INVALID", False, "HEALTH_READY"
    return "HEALTH_CONNECTION_PENDING", True, "HEALTH_READY"


class LoopbackHTTPSConnection(http.client.HTTPSConnection):
    def connect(self):
        if self.host != "localhost" or self._tunnel_host:
            raise ValueError("DESKTOP_TLS_TARGET_REJECTED")
        connection = launcher.socket.create_connection(("127.0.0.1", self.port), self.timeout)
        try:
            self.sock = self._context.wrap_socket(connection, server_hostname="localhost")
        except Exception:
            connection.close()
            raise


class LoopbackHTTPSHandler(urllib.request.HTTPSHandler):
    def https_open(self, request):
        return self.do_open(LoopbackHTTPSConnection, request, context=self._context)


def runtime_identity(config, bootstrap, manifest_hash, *, context=None):
    context = context if context is not None else runtime_tls_context(config)
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect(), LoopbackHTTPSHandler(context=context)
    )
    with opener.open(config.origin + "/api/v1/health/live", timeout=3) as response:
        if response.status != 200 or json.loads(response.read(4096)) != {"status": "alive"}:
            raise DesktopError("HEALTH_LIVE_REJECTED", "La comprobacion de salud no coincide.")
    request = urllib.request.Request(
        config.origin + "/api/v1/health/ready",
        headers={"X-Health-Token": bootstrap["health_token"]},
    )
    with opener.open(request, timeout=3) as response:
        if response.status != 200 or json.loads(response.read(4096)) != {"status": "ready"}:
            raise DesktopError("HEALTH_READY_REJECTED", "La instalacion no esta lista.")
        if response.headers.get("X-OCOTE-Instance") != bootstrap["instance"]:
            raise DesktopError("RUNTIME_INSTANCE_MISMATCH", "La instancia no coincide.")
        if response.headers.get("X-OCOTE-Manifest") != manifest_hash:
            raise DesktopError("RUNTIME_MANIFEST_MISMATCH", "El manifiesto no coincide.")
        return True


def setup_application(root, state, origin, monitor):
    from app.routers.setup import create_setup_app
    from app.services.installation import Setup
    from fastapi import HTTPException
    from fastapi.responses import FileResponse
    from tools.delivery_runtime import read_bootstrap, runtime_app

    if not callable(getattr(Setup, "prepare_evidence", None)):
        raise ValueError("DESKTOP_NEW_SIGNED_RELEASE_REQUIRED")
    setup = Setup(state, origin, portable_directory=root / "postgres")
    setup.prepare_evidence()
    app = create_setup_app(setup)

    def activate():
        runtime = runtime_app(state, channel="desktop")
        sealed = read_bootstrap(state)
        monitor.update({name: sealed[name] for name in ("instance", "health_token")})
        sealed.clear()
        print('{"event":"setup_sealed"}', flush=True)
        return runtime

    app.state.activate_runtime = activate
    frontend = root / "frontend"

    @app.get("/{spa_path:path}", include_in_schema=False)
    def spa(spa_path: str):
        if spa_path == "api" or spa_path.startswith("api/"):
            raise HTTPException(404)
        candidate = (frontend / spa_path).resolve()
        if not candidate.is_relative_to(frontend.resolve()):
            raise HTTPException(404)
        return FileResponse(candidate if candidate.is_file() else frontend / "index.html")

    return app, setup


def run(config, check_running=False, allow_maintenance=False, *, cache_directory=None,
        exit_before_runtime=False):
    from bootstrap import cancellable_inventory, startup_check

    startup_started = time.monotonic()
    stop = threading.Event()
    startup_lock = threading.Lock()
    runtime_entered = False
    server_holder = []
    applications = []
    http_done = threading.Event()
    stop_started = []
    timings = {}
    setup = None

    def control():
        for line in sys.stdin:
            if line.strip() == "STOP":
                break
            if line.strip() == "RENEW_SETUP" and setup is not None and not stop.is_set():
                try:
                    print(json.dumps(pairing_event(setup, renew=True)), flush=True)
                except Exception as error:
                    code = getattr(error, "code", "SETUP_RECOVERY_REQUIRED")
                    if code not in {"SETUP_BUSY", "SETUP_RECOVERY_REQUIRED"}:
                        code = "SETUP_RECOVERY_REQUIRED"
                    print(json.dumps({"event": "setup_renewal_rejected", "code": code}), flush=True)
        stop_started.append(time.monotonic())
        with startup_lock:
            stop.set()
            if exit_before_runtime and not runtime_entered:
                os._exit(0)
        if server_holder:
            server_holder[0].should_exit = True
        lifecycle_event("server_stopping")

        def force_http_exit():
            if not http_done.wait(2) and server_holder:
                server_holder[0].force_exit = True
                lifecycle_event("http_forced", timeout_stage="http_stop")

        threading.Thread(target=force_http_exit, daemon=True).start()

    if not check_running and exit_before_runtime:
        threading.Thread(target=control, daemon=True).start()

    def startup_event(stage, code=None):
        print(json.dumps({
            "event": "startup", "stage": stage, "code": code,
            "elapsed_ms": round((time.monotonic() - startup_started) * 1000),
        }), flush=True)

    startup_event("APP_MANIFEST")
    with cancellable_inventory(stop):
        root, manifest_hash = startup_check("APP_MANIFEST", lambda: (
            verify_release(config, cache_directory=cache_directory)
            if cache_directory is not None else verify_release(config)
        ))
    from bootstrap import VerifiedDistribution

    verified = VerifiedDistribution(root, manifest_hash, snapshot=_verified_snapshots.pop(
        (root.absolute(), manifest_hash), None,
    ))
    sys.path.insert(0, str(root / "backend"))
    if cache_directory is not None:
        from bootstrap import install_backend_bytecode

        install_backend_bytecode(Path(config.local["python_executable"]).parent.parent, root)
    startup_event("RUNTIME_IMPORTS")
    import uvicorn
    from app.services import portable_postgres
    from tools.delivery import dispose_application, logging_profile, pairing_event, start_server
    from tools.delivery_runtime import read_bootstrap

    from bootstrap import installation_state

    state = Path(config.local["state_directory"])
    startup_event("STATE_CLASSIFICATION")
    phase = startup_check("STATE_CLASSIFICATION", lambda: installation_state(
        state, allow_maintenance=allow_maintenance
    ))
    monitor = {}
    if phase == "SEALED":
        bootstrap = read_bootstrap(state)
        if bootstrap["auth_origin"] != config.origin:
            raise DesktopError("STATE_REJECTED", "El origen sellado no coincide.")
        monitor.update({name: bootstrap[name] for name in ("instance", "health_token")})
        bootstrap.clear()
    if check_running:
        if phase != "SEALED" or not runtime_identity(config, monitor, manifest_hash):
            raise DesktopError("FOREIGN_RUNTIME", "El servicio no corresponde a esta instalacion.")
        return
    from launcher import port_open

    if port_open(config.port):
        raise DesktopError("PORT_OCCUPIED", "El puerto HTTP esta ocupado; no se inicio OCOTE.")
    owned = OwnedPostgres()
    original_run = uvicorn.run

    def serve(app, **options):
        options["limit_concurrency"] = getattr(
            getattr(getattr(app, "state", None), "settings", None), "http_concurrency", 64,
        )
        options.update(timeout_graceful_shutdown=2, timeout_keep_alive=2)
        server = uvicorn.Server(uvicorn.Config(app, **options))
        server_holder.append(server)
        applications.append(app)
        if stop.is_set():
            return
        startup_event("HTTP_START")

        def ready():
            last_failure = None
            tls_context = None
            while not stop.wait(0.2):
                if not server.started:
                    continue
                try:
                    if setup is not None:
                        print(json.dumps(pairing_event(setup)), flush=True)
                        return
                    if tls_context is None:
                        tls_context = runtime_tls_context(config)
                        if not tls_context.verify_flags & ssl.VERIFY_X509_STRICT:
                            startup_event("TLS_VERIFY", "TLS_LEGACY_LOCAL")
                    if runtime_identity(config, monitor, manifest_hash, context=tls_context):
                        startup_event("READY")
                        print('{"event":"ready"}', flush=True)
                        return
                except (DesktopError, OSError, ValueError) as error:
                    code, retry, stage = readiness_failure(error)
                    if code != last_failure:
                        startup_event(stage, code)
                        last_failure = code
                    if not retry:
                        print(json.dumps({
                            "event": "error", "stage": stage, "code": code,
                        }), flush=True)
                        server.should_exit = True
                        return

        threading.Thread(target=ready, daemon=True).start()
        try:
            server.run()
        finally:
            http_done.set()
            timings["http_stop_ms"] = round(
                (time.monotonic() - stop_started[0]) * 1000 if stop_started else 0
            )
            lifecycle_event("http_stopped", **timings)

    uvicorn.run = serve
    if not exit_before_runtime:
        threading.Thread(target=control, daemon=True).start()
    try:
        with startup_lock:
            if stop.is_set():
                return
            runtime_entered = True
        startup_event("RUNTIME_BUILD")
        with observe_postgres(owned, portable_postgres), portable_postgres.desktop_profile():
            if phase in {"NEW", "PREPARED"}:
                if phase == "PREPARED":
                    from bootstrap import reopen_prepared_state

                    reopen_prepared_state(state)
                app, setup = setup_application(root, state, config.origin, monitor)
                serve(
                    app,
                    host="127.0.0.1",
                    port=config.port,
                    access_log=False,
                    proxy_headers=False,
                    ssl_certfile=config.local["tls_certificate"],
                    ssl_keyfile=config.local["tls_key"],
                    log_config=logging_profile(state / "desktop-runtime.log", 10485760, 5),
                )
            else:
                start_server(
                    SimpleNamespace(
                        action="runtime",
                        runtime_channel="desktop",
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
                    ),
                    verified_manifest=verified,
                )
    finally:
        stop.set()
        http_done.set()
        uvicorn.run = original_run
        started = time.monotonic()
        try:
            try:
                lifecycle_event("db_disposing")
                for app in applications:
                    dispose_application(app)
                timings["db_dispose_ms"] = round((time.monotonic() - started) * 1000)
                lifecycle_event("db_disposed", **timings)
            except Exception:
                timings["db_dispose_ms"] = round((time.monotonic() - started) * 1000)
                lifecycle_event("stop_pending", timeout_stage="db_dispose", **timings)
                raise
            finally:
                started = time.monotonic()
                try:
                    if owned.record is not None:
                        lifecycle_event("postgres_stopping")
                    owned.close()
                    timings["pg_stop_ms"] = round((time.monotonic() - started) * 1000)
                except Exception:
                    timings["pg_stop_ms"] = round((time.monotonic() - started) * 1000)
                    lifecycle_event("stop_pending", timeout_stage="pg_stop", **timings)
                    raise
        finally:
            monitor.clear()
        lifecycle_event("complete", **timings)


def update_from_stdin(config, evidence, reopening=False, *, validate_only=False):
    root, _manifest_hash = verify_release(config)
    sys.path.insert(0, str(root / "backend"))
    from tools.delivery_desktop import desktop_update

    text = sys.stdin.read(32769)
    if len(text) > 32768:
        raise ValueError("Private input too large")
    credentials = json.loads(text)
    if validate_only:
        from tools.delivery_operations import authenticate_reopen
        from tools.delivery_runtime import read_bootstrap

        state = Path(config.local["state_directory"])
        sealed = read_bootstrap(state)
        try:
            checked = authenticate_reopen(
                state=state, receipt=evidence / "complete.json",
                maintenance=state / "maintenance.json",
                expected_instance=sealed["instance"], origin=config.origin,
                ca_file=config.local["ca_file"], artifact=config.local["artifact"],
                signature=config.local["signature"], public_key=config.local["public_key"],
                operator=credentials["operator"],
            )
            checked["bootstrap"].clear()
            message = {"event": "resume_validated", "instance": sealed["instance"]}
            print(json.dumps(message), flush=True)
            return
        finally:
            sealed.clear()
            credentials.clear()
    owner = OwnedPostgres()
    try:
        from tools.delivery_upgrade import operation_budget

        with operation_budget(120 if reopening else 1800):
            desktop_update(config, evidence, credentials, owner, reopening=reopening)
    finally:
        credentials.clear()
        owner.close()


def update_failure(error, *, reopening=False):
    code = "DESKTOP_UPDATE_FAILED"
    candidate = getattr(error, "code", None)
    if isinstance(candidate, str) and candidate.startswith("RESTORED_"):
        candidate = "DELIVERY_" + candidate
    if (isinstance(candidate, str) and len(candidate) <= 80 and candidate.isascii()
            and candidate.startswith(("DESKTOP_", "DELIVERY_", "SETUP_", "POSTGRES_"))
            and all(character == "_" or "A" <= character <= "Z" for character in candidate)):
        code = candidate
    elif (getattr(error, "sqlstate", None) == "28P01"
          or "password authentication failed" in str(error).lower()):
        code = "DESKTOP_SQL_AUTH_REJECTED"
    elif reopening:
        causes = {
            "Upgrade receipt authentication failed": "DESKTOP_REOPEN_RECEIPT_AUTH_REJECTED",
            "Upgrade is not verified for this maintenance state": "DESKTOP_REOPEN_RECEIPT_REJECTED",
            "Expected runtime is not healthy; maintenance retained":
                "DESKTOP_REOPEN_HEALTH_REJECTED",
            "Operating state changed during health verification": "DESKTOP_REOPEN_STATE_CHANGED",
            "Reopening receipt already exists": "DESKTOP_REOPEN_ALREADY_RECORDED",
            "Reopening instance or origin differs from sealed bootstrap":
                "DESKTOP_REOPEN_IDENTITY_REJECTED",
            "Strict TLS verification required": "DESKTOP_REOPEN_TLS_REJECTED",
        }
        code = causes.get(str(error), "DESKTOP_REOPEN_FAILED")
        if isinstance(error, FileNotFoundError):
            code = "DESKTOP_REOPEN_INPUT_MISSING"
        elif isinstance(error, PermissionError):
            code = "DESKTOP_REOPEN_ACCESS_REJECTED"
        elif isinstance(error, ssl.SSLError):
            code = "DESKTOP_REOPEN_TLS_REJECTED"
    result = {"event": "error", "code": code,
              "stage": "DESKTOP_REOPEN" if reopening else "DESKTOP_UPGRADE"}
    details = importlib.import_module("bootstrap").safe_update_details(
        getattr(error, "delivery_diagnostic", None),
    )
    if details:
        result["diagnostic"] = details
    database = getattr(error, "restore_database", None)
    if (isinstance(database, str) and database.startswith("ocote_f2_restore_")
            and len(database) == 49 and all(char in "0123456789abcdef" for char in database[17:])):
        result["restore_database"] = database
    return result


def runtime_failure(error):
    allowed = {
        "PORT_OCCUPIED", "PACKAGE_REQUIRED", "CONFIG_INVALID", "RELEASE_REJECTED",
        "STATE_REJECTED", "SETUP_SEAL_FAILED", "SETUP_LOCAL_PORT_IN_USE",
        "SETUP_LOCAL_RECOVERY_REQUIRED", "SETUP_LOCAL_IDENTITY_REJECTED",
        "POSTGRES_IDENTITY_CHANGED", "DESKTOP_VERIFICATION_PATH",
    }
    stages = {
        "APP_MANIFEST": "DESKTOP_APP_MANIFEST_REJECTED",
        "RUNTIME_INVENTORY": "DESKTOP_RUNTIME_INVENTORY_REJECTED",
        "STATE_CLASSIFICATION": "DESKTOP_RUNTIME_STATE_REJECTED",
        "TLS_VERIFY": "DESKTOP_RUNTIME_TLS_REJECTED",
        "CONFIG_INVALID": "DESKTOP_RUNTIME_CONFIG_REJECTED",
        "PRIVATE_DATA_ACL": "DESKTOP_RUNTIME_ACL_REJECTED",
    }
    stage = getattr(error, "stage", "RUNTIME_START")
    stage = stage if stage in stages else "RUNTIME_START"
    code = getattr(error, "code", None)
    if code not in allowed:
        code = stages.get(stage, "DESKTOP_RUNTIME_FAILED")
        if isinstance(error, ImportError):
            code = "DESKTOP_RUNTIME_IMPORT_FAILED"
    return {"event": "error", "code": code, "stage": stage}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--check-running", action="store_true")
    parser.add_argument("--maintenance-runtime", action="store_true")
    parser.add_argument("--verification-cache", type=Path)
    operation = parser.add_mutually_exclusive_group()
    operation.add_argument("--upgrade", action="store_true")
    operation.add_argument("--reopen", action="store_true")
    operation.add_argument("--validate-reopen", action="store_true")
    parser.add_argument("--evidence", type=Path)
    arguments = parser.parse_args()
    try:
        with hidden_native_children():
            config = load_config(arguments.config)
            if arguments.upgrade or arguments.reopen or arguments.validate_reopen:
                if arguments.evidence is None:
                    raise ValueError("New evidence directory required")
                update_from_stdin(config, arguments.evidence, arguments.reopen,
                                  validate_only=arguments.validate_reopen)
            else:
                if (arguments.verification_cache is not None
                        and arguments.verification_cache.absolute()
                        != arguments.config.absolute().parent / "desktop/verification"):
                    raise DesktopError(
                        "DESKTOP_VERIFICATION_PATH",
                        "La recepcion de verificacion no corresponde a la configuracion.",
                    )
                run(config, arguments.check_running, arguments.maintenance_runtime,
                    cache_directory=arguments.verification_cache, exit_before_runtime=True)
    except Exception as error:
        if arguments.upgrade or arguments.reopen or arguments.validate_reopen:
            print(json.dumps(update_failure(
                error, reopening=arguments.reopen or arguments.validate_reopen,
            )), flush=True)
            raise SystemExit(1) from None
        print(json.dumps(runtime_failure(error)), flush=True)
        raise SystemExit(1) from None
