import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, relative, baseline, installed=None):
    file = ROOT / relative
    if baseline:
        source = subprocess.run(
            ["git", "show", os.environ.get("OCOTE_PROFILE_BASELINE", "HEAD") + ":./" + relative],
            cwd=ROOT,
            capture_output=True, text=True, check=True,
        ).stdout
        spec = importlib.util.spec_from_loader(name, loader=None)
        module = importlib.util.module_from_spec(spec)
        module.__file__ = str(installed or file)
        sys.modules[name] = module
        exec(compile(source, module.__file__, "exec"), module.__dict__)
    else:
        spec = importlib.util.spec_from_file_location(name, file)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        if installed is None:
            spec.loader.exec_module(module)
        else:
            module.__file__ = str(installed)
            exec(compile(file.read_text(encoding="utf-8"), str(installed), "exec"), module.__dict__)
    return module


def child(baseline, host_only=False):
    origin = time.perf_counter()

    def wrap(module, name, label=None):
        original = getattr(module, name)

        def measured(*args, **kwargs):
            started = time.perf_counter()
            try:
                return original(*args, **kwargs)
            finally:
                print(json.dumps({"profile": label or name,
                                  "ms": round((time.perf_counter() - started) * 1000)}), flush=True)

        setattr(module, name, measured)

    bundle = Path(os.environ["LOCALAPPDATA"]) / "Programs/OCOTE Desktop"
    base = Path(os.environ["LOCALAPPDATA"]) / "OCOTE"
    sys.path.insert(0, str(ROOT / "desktop"))
    bootstrap = load("bootstrap", "desktop/bootstrap.py", baseline)
    for name in ("verify_bundle", "verify_artifact", "validate_tls", "configure_installed"):
        wrap(bootstrap, name)
    launcher = load("launcher", "desktop/launcher.py", baseline)
    wrap(launcher, "load_config")
    wrap(launcher, "port_open")
    if host_only:
        config = launcher.load_config(base / "desktop-config.json")
        release = Path(config.local["release_directory"])
        sys.path.insert(0, str(release / "backend"))
        host = load("runtime_host", "desktop/runtime_host.py", baseline)
        wrap(host, "verify_release")
        wrap(host, "runtime_identity", "tls_readiness")
        original_verify = host.verify_release

        def verify_and_instrument(selected):
            result = original_verify(selected)
            started = time.perf_counter()
            delivery = load("tools.delivery", "backend/tools/delivery.py", baseline,
                            release / "backend/tools/delivery.py")
            from app.services import portable_postgres
            from tools import delivery_runtime

            print(json.dumps({"profile": "cold_backend_imports",
                              "ms": round((time.perf_counter() - started) * 1000)}), flush=True)
            for module, names in (
                (delivery, ("verify_directory", "dispose_application", "start_server")),
                (portable_postgres, ("ensure_started", "verify_version", "native_command")),
                (delivery_runtime, ("read_bootstrap", "runtime_app")),
            ):
                for name in names:
                    wrap(module, name)
            delivery.logging_profile = lambda *_args: {
                "version": 1, "disable_existing_loggers": False,
                "handlers": {"null": {"class": "logging.NullHandler"}},
                "loggers": {"uvicorn": {"handlers": ["null"], "propagate": False}},
            }
            return result

        host.verify_release = verify_and_instrument
        host.run(config)
        return
    if not baseline:
        bootstrap.verify_launcher(bundle)
    opening = bootstrap.activate_bundle(bundle)
    managed = load("managed_update", "desktop/managed_update.py", baseline)
    wrap(managed, "plan_transition")
    bootstrap.normalize_private = lambda path: bootstrap.private_directory(path) if path.is_dir() \
        else bootstrap.plain_path(path.absolute())
    arguments = {} if baseline else {"opening": opening}
    config_path, created = bootstrap.configure_installed(bundle, base, **arguments)
    if created:
        raise RuntimeError("PROFILE_REQUIRES_EXISTING_CONFIGURATION")
    config = launcher.load_config(config_path)
    print(json.dumps({"profile": "preflight_total",
                      "ms": round((time.perf_counter() - origin) * 1000)}), flush=True)
    command = [config.local["python_executable"], "-I", "-B", str(Path(__file__)),
               "--child", "--host-only"] + (["--baseline"] if baseline else [])
    process = launcher.silent_process(
        command, cwd=ROOT, stdin=sys.stdin, stdout=sys.stdout, stderr=sys.stderr,
    )
    if process.wait():
        raise RuntimeError("PROFILE_HOST_FAILED")


def snapshot(base):
    paths = [base / "desktop-config.json"]
    paths.extend((base / "desktop-installation/tls").iterdir())
    paths.extend(path for path in (base / "desktop-installation/state").iterdir()
                 if path.is_file() and path.suffix in {".json", ".dpapi"})
    return {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--child", action="store_true")
    parser.add_argument("--host-only", action="store_true")
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--baseline-ref", default=os.environ.get("OCOTE_PROFILE_BASELINE", "HEAD"))
    parser.add_argument("--stop-existing", action="store_true")
    arguments = parser.parse_args()
    os.environ["OCOTE_PROFILE_BASELINE"] = arguments.baseline_ref
    if arguments.child:
        child(arguments.baseline, arguments.host_only)
        return
    sys.path.insert(0, str(ROOT / "desktop"))
    import bootstrap
    import launcher
    import runtime_host

    base = Path(os.environ["LOCALAPPDATA"]) / "OCOTE"
    config = launcher.load_config(base / "desktop-config.json")
    before = snapshot(base)
    bootstrap.verify_bundle(Path(config.local["python_executable"]).parent.parent)
    release, identity = runtime_host.verify_release(config)
    if launcher.port_open(config.port):
        if not arguments.stop_existing:
            raise RuntimeError("PREEXISTING_LISTENER_NOT_TOUCHED")
        sys.path.insert(0, str(release / "backend"))
        from tools.delivery_runtime import read_bootstrap

        sealed = read_bootstrap(Path(config.local["state_directory"]))
        try:
            if not runtime_host.runtime_identity(config, sealed, identity):
                raise RuntimeError("PREEXISTING_IDENTITY_NOT_VERIFIED")
        finally:
            sealed.clear()
        from installer_maintenance import request_launcher_stop

        if not request_launcher_stop(base):
            raise RuntimeError("COOPERATIVE_STOP_UNAVAILABLE")
        waiting = threading.Event()
        deadline = time.monotonic() + 30
        while launcher.port_open(config.port) and time.monotonic() < deadline:
            waiting.wait(0.1)
        if launcher.port_open(config.port):
            raise RuntimeError("PREEXISTING_STOP_PENDING_NO_FORCE")
    output = Path(tempfile.mkdtemp(prefix="ocote-desktop-profile-"))
    bootstrap.normalize_private(output)
    bootstrap.private_directory(output)
    results = {}
    for label in ("before", "after"):
        records, ready = [], threading.Event()
        start = time.perf_counter()
        command = [config.local["python_executable"], "-I", "-S", "-B", str(Path(__file__)),
                   "--child"] + (["--baseline"] if label == "before" else [])
        with (output / (label + ".log")).open("w", encoding="utf-8") as log:
            process = launcher.silent_process(
                command, cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                stderr=log, text=True, bufsize=1,
            )

            def read(process=process, records=records, start=start, ready=ready):
                for line in process.stdout:
                    try:
                        message = json.loads(line)
                    except ValueError:
                        continue
                    records.append(message)
                    if message.get("event") in {"ready", "error"}:
                        message["double_click_to_ready_ms"] = round(
                            (time.perf_counter() - start) * 1000
                        )
                        ready.set()
                ready.set()

            reader = threading.Thread(target=read, daemon=True)
            reader.start()
            try:
                ready.wait(300)
            finally:
                if process.poll() is None:
                    process.stdin.write("STOP\n")
                    process.stdin.flush()
                    process.stdin.close()
                process.wait(timeout=30)
                reader.join(timeout=2)
            results[label] = {"returncode": process.returncode, "records": records}
            (output / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
            print(json.dumps({label: results[label]}), flush=True)
    print(json.dumps({"output": str(output), "profile_preserved": snapshot(base) == before,
                      "port_free": not launcher.port_open(config.port)}), flush=True)


if __name__ == "__main__":
    main()