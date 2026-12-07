import argparse
import base64
import ctypes
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
RELEASES = Path.home() / "OCOTE-Releases"
DEFAULT_INPUTS = RELEASES / "offline-inputs/python31312"
PYTHON_VERSION = "3.13.12"


def promote_directory(candidate, output, *, attempts=5, wait=None):
    from threading import Event

    wait = wait or Event().wait
    if output.exists():
        raise FileExistsError("La salida ya existe; no se reemplaza.")
    for attempt in range(attempts):
        try:
            candidate.rename(output)
            return
        except PermissionError as error:
            if getattr(error, "winerror", None) not in {None, 5, 32} or attempt + 1 == attempts:
                raise
            wait(0.05 * (attempt + 1))


def require_python():
    if os.name != "nt" or sys.version_info[:3] != (3, 13, 12):
        raise ValueError("Se requiere exactamente Python3.13.12 en Windows")
    if ctypes.sizeof(ctypes.c_void_p) != 8:
        raise ValueError("Se requiere Python de64 bits")


def module_at(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def bootstrap():
    return module_at("ocote_packaging_bootstrap", ROOT / "desktop/bootstrap.py")


def builder():
    sys.path.insert(0, str(ROOT / "desktop"))
    sys.path.insert(0, str(ROOT / "backend"))
    return module_at("ocote_packaging_builder", ROOT / "desktop/installer/prepare_payload.py")


def environment():
    values = {
        name: value for name, value in os.environ.items()
        if not name.upper().startswith(("PG", "PYTHON", "PIP"))
        and name.upper() not in {"TCL_LIBRARY", "TK_LIBRARY"}
    }
    values.update(
        PYTHONDONTWRITEBYTECODE="1", OCOTE_RUN_PG_TESTS="0", PYTHONPATH=str(ROOT / "backend"),
        NG_CLI_ANALYTICS="false", NG_BUILD_PARALLEL_TS="0", NG_BUILD_MAX_WORKERS="1",
    )
    return values


def execute(arguments, *, capture=False):
    return subprocess.run(
        [str(value) for value in arguments], cwd=ROOT, env=environment(), shell=False,
        check=True, capture_output=capture, text=True,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def python_probe(runtime):
    script = (
        "import json,pathlib,struct,sys,tkinter; "
        "assert sys.version_info[:3]==(3,13,12) and struct.calcsize('P')==8; "
        "assert not any('site-packages' in item.lower() for item in sys.path); "
        "window=tkinter.Tk(); window.withdraw(); window.update_idletasks(); "
        "result={'python':sys.version.split()[0], 'prefix':sys.prefix, "
        "'tcl':window.tk.eval('info patchlevel'), 'tk':window.tk.eval('package provide Tk'), "
        "'tcl_library':window.tk.eval('info library'), "
        "'tk_library':window.tk.eval('set tk_library')}; "
        "window.destroy(); print(json.dumps(result))"
    )
    result = execute([runtime / "python.exe", "-I", "-S", "-B", "-c", script], capture=True)
    proof = json.loads(result.stdout)
    if Path(proof["prefix"]).resolve() != runtime.resolve():
        raise ValueError("Python depende de otro directorio")
    if proof["tcl"] != "8.6.15" or proof["tk"] != "8.6.15":
        raise ValueError("Se requiere Tcl/Tk8.6.15 exacto")
    if any(not Path(proof[name]).resolve().is_relative_to(runtime.resolve())
           for name in ("tcl_library", "tk_library")):
        raise ValueError("Tcl/Tk dependen de archivos externos al runtime")
    return proof


def copy_clean(source, destination):
    excluded = {"scripts", "doc", "tools", "__pycache__", "site-packages"}

    def ignore(directory, names):
        for name in names:
            candidate = Path(directory) / name
            if candidate.is_symlink() or candidate.is_junction():
                raise ValueError("Python fuente contiene enlaces; no se copio")
        return [name for name in names if name.casefold() in excluded
                or name.casefold().endswith((".pyc", ".pyo"))]

    shutil.copytree(source, destination, ignore=ignore)


def native_license(runtime, component):
    local = runtime / "tcl" / (component.casefold() + "8.6") / "license.terms"
    origin = local.relative_to(runtime).as_posix()
    if local.is_file():
        content = local.read_bytes()
    else:
        origin = (
            "https://raw.githubusercontent.com/tcltk/" + component.casefold()
            + "/core-8-6-15/license.terms"
        )

        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *_arguments, **_options):
                return None

        with urllib.request.build_opener(NoRedirect()).open(origin, timeout=30) as response:
            content = response.read(262145)
        if len(content) > 262144 or not content.startswith(b"This software is copyrighted"):
            raise ValueError("No se obtuvo la licencia original de " + component)
    licenses = runtime / "licenses"
    licenses.mkdir(exist_ok=True)
    target = licenses / (component + "-LICENSE.txt")
    with target.open("xb") as stream:
        stream.write(content)
    return {
        "name": component, "version": "8.6.15",
        "license_files": [target.relative_to(runtime).as_posix()], "license_source": origin,
    }


def wheel_licenses(wheels):
    from packaging.utils import parse_wheel_filename

    records = []
    for wheel in sorted(wheels.glob("*.whl")):
        name, version, _build, _tags = parse_wheel_filename(wheel.name)
        licenses = []
        with zipfile.ZipFile(wheel) as archive:
            for entry in archive.infolist():
                if (not entry.is_dir() and Path(entry.filename).name.casefold().startswith(
                    ("license", "licence", "copying", "notice")
                )):
                    if entry.file_size > 2 * 1024**2:
                        raise ValueError("Licencia excesiva en " + wheel.name)
                    licenses.append({
                        "path": entry.filename,
                        "content_base64": base64.b64encode(archive.read(entry)).decode("ascii"),
                    })
        if not licenses:
            raise ValueError("Wheel sin textos de licencia: " + wheel.name)
        records.append({"name": str(name), "version": str(version), "licenses": licenses})
    return records


def prepare_inputs(arguments):
    boot, build = bootstrap(), builder()
    destination = boot.plain_path(Path(arguments.inputs or DEFAULT_INPUTS).absolute())
    if destination.exists():
        if not arguments.force:
            raise ValueError("Los insumos ya existen; usa --force o --inputs con una ruta nueva")
        inventory = destination / "python-runtime-inventory.json"
        if not inventory.is_file() or json.loads(inventory.read_text(encoding="utf-8")).get(
            "format"
        ) != "ocote-python313-tk-v1":
            raise ValueError("Destino previo no identificado como insumos313; usa una ruta limpia")
    boot.private_directory(destination.parent)
    work = destination.parent / (".python31312-preparing-" + uuid4().hex)
    boot.private_directory(work)
    lock = ROOT / "backend/requirements.lock"
    lock_hash = boot.digest(lock)
    try:
        from tools.delivery_sbom import python_inventory

        components = python_inventory(lock)
        if len(components) != 60:
            raise ValueError("Se requieren exactamente60 pins; revisar antes de preparar")
        wheels = work / "wheelhouse"
        boot.private_directory(wheels)
        execute([
            sys.executable, "-B", "-m", "pip", "--isolated", "--disable-pip-version-check",
            "download", "--only-binary=:all:", "--require-hashes", "--no-deps",
            "--platform", "win_amd64", "--implementation", "cp", "--python-version", "3.13",
            "--abi", "cp313", "--index-url", "https://pypi.org/simple", "--dest", wheels,
            "-r", lock,
        ])
        verified = build.wheel_inputs(wheels, components)
        legal = wheel_licenses(wheels)
        runtime = work / "python-runtime"
        source = Path(sys.base_prefix).resolve()
        copy_clean(source, runtime)
        proof = python_probe(runtime)
        proof["prefix"] = "."
        for name in ("tcl_library", "tk_library"):
            proof[name] = Path(proof[name]).relative_to(runtime).as_posix()
        if not (runtime / "LICENSE.txt").is_file():
            raise ValueError("Falta LICENSE.txt original de CPython")
        document = {
            "format": "ocote-python313-tk-v1", "python_version": PYTHON_VERSION,
            "source_mode": "from-local-python", "source_directory": str(source),
            "pilot_only": True, "production_approved": False, "native_probe": proof,
            "components": [
                {"name": "CPython", "version": PYTHON_VERSION, "license_files": ["LICENSE.txt"]},
                native_license(runtime, "Tcl"), native_license(runtime, "Tk"),
            ],
            "files": boot.tree_files(runtime),
        }
        inventory = work / "python-runtime-inventory.json"
        boot.atomic_json(inventory, document)
        build.runtime_input(runtime, inventory, boot.digest(inventory))
        (work / "python-runtime-inventory.sha256").write_text(boot.digest(inventory) + "\n")
        (work / "python-runtime-inventory.json.sha256").write_text(boot.digest(inventory) + "\n")
        boot.atomic_json(work / "wheelhouse-inventory.json", {
            "format": "ocote-wheelhouse-input-v1", "python_target": "CPython3.13.12 Windows x64",
            "requirements_sha256": lock_hash, "packages": len(verified),
            "files": boot.tree_files(wheels), "components": legal,
        })
        boot.atomic_json(work / "pilot.json", {"pilot_only": True, "production_approved": False})
        if boot.digest(lock) != lock_hash:
            raise ValueError("El lock cambio durante la preparacion; no se promovieron insumos")
        previous = None
        if destination.exists():
            previous = destination.with_name(destination.name + ".previous-" + uuid4().hex)
            destination.rename(previous)
        try:
            work.rename(destination)
        except OSError:
            if previous is not None:
                previous.rename(destination)
            raise
        print("Insumos listos:", destination)
        print("Python3.13.12/Tcl-Tk8.6.15 y60 wheels verificados; solo piloto")
        print("SHA256 inventario:", boot.digest(destination / inventory.name))
        if previous is not None:
            print("Insumos anteriores preservados:", previous)
    except Exception:
        boot.atomic_json(work / "failed.json", {"state": "failed", "promoted": False})
        print("Preparacion fallida conservada:", work, file=sys.stderr)
        raise


def signing_inputs(*, require_private=True):
    boot = bootstrap()
    directory = Path(os.environ.get(
        "OCOTE_SIGNING_DIR", str(Path(os.environ["LOCALAPPDATA"]) / "OCOTE/release-signing")
    )).absolute()
    private, public = directory / "signing-private.pem", directory / "signing-public.pem"
    if not public.is_file() or (require_private and not private.is_file()):
        raise ValueError("Faltan signing-private.pem/signing-public.pem en la custodia aprobada")
    boot.plain_path(private)
    boot.plain_path(public)
    return private, public


def key_fingerprint(public):
    import hashlib

    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    key = serialization.load_pem_public_key(public.read_bytes())
    if not isinstance(key, Ed25519PublicKey):
        raise ValueError("La clave publica debe ser Ed25519")
    return hashlib.sha256(key.public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )).hexdigest()


def render_web(destination, public):
    boot = bootstrap()
    destination = boot.plain_path(destination.absolute())
    if destination.exists():
        raise ValueError("El CMD de salida ya existe; no se reemplazo")
    source = (ROOT / "desktop/bootstrap.py").read_text(encoding="utf-8")
    web = (ROOT / "packaging/ocote_web_bootstrap.py").read_text(encoding="utf-8")
    payload = base64.b64encode((
        "BOOTSTRAP_SOURCE = " + repr(source) + "\n"
        + "APPROVED_KEY_ID = " + repr(key_fingerprint(public)) + "\n" + web
    ).encode("utf-8")).decode("ascii")
    lines = [
        "@echo off", "setlocal EnableExtensions DisableDelayedExpansion",
        'py -3.13 -I -B -c "import struct,sys; '
        "assert sys.version_info[:3]==(3,13,12) and struct.calcsize('P')==8\" >nul 2>&1",
        "if errorlevel 1 exit /b 1",
        'py -3.13 -I -B -c "import base64,pathlib,sys; '
        "text=pathlib.Path(sys.argv[1]).read_text(encoding='ascii'); "
        "payload=''.join(line[10:] for line in text.splitlines() "
        "if line.startswith('REM OCOTE:')); "
        "exec(compile(base64.b64decode(payload),'<trusted-ocote-web-bootstrap>','exec'))"
        '" "%~f0" %*', "exit /b %errorlevel%",
    ]
    lines.extend("REM OCOTE:" + payload[index:index + 120]
                 for index in range(0, len(payload), 120))
    with destination.open("xb") as stream:
        stream.write(("\r\n".join(lines) + "\r\n").encode("ascii"))
    wrapper = destination.with_name("ocote-cliente.cmd")
    with wrapper.open("xb") as stream:
        stream.write((
            "@echo off\r\nsetlocal EnableExtensions DisableDelayedExpansion\r\n"
            'if not exist "%~dp0ocote-web-instalar.cmd" exit /b 1\r\n'
            'call "%~dp0ocote-web-instalar.cmd" %*\r\nexit /b %errorlevel%\r\n'
        ).encode("ascii"))


WORKING_TREE_PROOF = None


def working_tree_proof():
    names = execute(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
                     "--", "."], capture=True).stdout.split("\0")
    files = {}
    for name in sorted(set(names) - {""}):
        path = ROOT / name
        if path.is_symlink() or path.is_junction():
            raise ValueError("El build piloto no admite enlaces en sus fuentes")
        files[name] = bootstrap().digest(path) if path.is_file() else None
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode("utf-8")).hexdigest()


class GitStateError(ValueError):
    def __init__(self, stage, detail):
        self.stage = stage
        super().__init__("Etapa " + stage + ": " + detail)


def git_clean(stage="preflight", *, expected_commit=None):
    result = execute(["git", "status", "--porcelain", "--untracked-files=all", "--", "."],
                     capture=True)
    if WORKING_TREE_PROOF is not None:
        if working_tree_proof() != WORKING_TREE_PROOF:
            raise GitStateError(stage, "Las fuentes cambiaron durante el build piloto")
    elif result.stdout.strip():
        raise GitStateError(stage, "Git en ocoteApp debe estar limpio; entradas pendientes: "
                            + str(len(result.stdout.splitlines())))
    commit = execute(["git", "rev-parse", "HEAD"], capture=True).stdout.strip()
    if expected_commit is not None and commit != expected_commit:
        raise GitStateError(stage, "HEAD cambio; no se promovio la salida")
    return commit


def checked_execute(arguments, stage, commit):
    print("Etapa:", stage, flush=True)
    result = execute(arguments)
    git_clean(stage, expected_commit=commit)
    return result


def installer_signature_payload(executable, public, version, commit):
    return {
        "format": "ocote-desktop-installer-ed25519-v1", "algorithm": "Ed25519",
        "key_id": key_fingerprint(public), "file": "OCOTE-Setup.exe",
        "version": version, "commit": commit, "bytes": executable.stat().st_size,
        "sha256": bootstrap().digest(executable),
        "build_proof_sha256": bootstrap().digest(executable.with_name("build-proof.json")),
    }


def verify_installer(executable, signature, public, version, commit):
    from cryptography.hazmat.primitives import serialization
    from tools.delivery_security import canonical

    payload = installer_signature_payload(executable, public, version, commit)
    envelope = json.loads(signature.read_text(encoding="utf-8"))
    if set(envelope) != {"payload", "signature"} or envelope["payload"] != payload:
        raise ValueError("La firma del instalador no coincide con EXE/version/commit/ancla")
    key = serialization.load_pem_public_key(public.read_bytes())
    key.verify(base64.b64decode(envelope["signature"], validate=True), canonical(payload))
    checksum = executable.with_name("OCOTE-Setup.exe.sha256")
    if checksum.read_text(encoding="ascii").strip() != payload["sha256"] + "  OCOTE-Setup.exe":
        raise ValueError("La huella del instalador no coincide con el EXE firmado")
    return payload


def sign_installer(executable, private, public, version, commit):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from tools.delivery_security import canonical, private_location, private_root

    private = private_location(private)
    private_root(private.parent)
    key = serialization.load_pem_private_key(private.read_bytes(), password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError("Se requiere la clave Ed25519 existente")
    payload = installer_signature_payload(executable, public, version, commit)
    signature = executable.with_name("OCOTE-Setup.exe.sig")
    with signature.open("xb") as stream:
        stream.write(canonical({
            "payload": payload,
            "signature": base64.b64encode(key.sign(canonical(payload))).decode("ascii"),
        }))
    verify_installer(executable, signature, public, version, commit)
    return signature


def validate_version(version):
    if not re.fullmatch(r"v\d+\.\d+\.\d+(?:-[A-Za-z0-9.]+)?", version):
        raise ValueError("Version invalida; ejemplo: v1.2.0-rc4")


def artifact_inputs(version, public, private, commit):
    boot, build = bootstrap(), builder()
    name = "ocote-" + version + ".zip"
    cache = RELEASES / ".artifact-cache" / version
    for directory in (RELEASES / version / "web", cache):
        artifact = directory / name
        if artifact.exists():
            receipt = cache / "source.json"
            expected_source = {"commit": commit, "key_id": key_fingerprint(public)}
            if WORKING_TREE_PROOF is not None:
                expected_source["working_tree_sha256"] = WORKING_TREE_PROOF
            if (not receipt.is_file()
                    or json.loads(receipt.read_text(encoding="utf-8")) != expected_source):
                raise ValueError("Version existente de otro checkout; usa otra version")
            signature = artifact.with_name(name + ".sig")
            manifest, _identity = boot.verify_artifact(artifact, signature, public)
            if manifest.get("python") != PYTHON_VERSION:
                raise ValueError("El ZIP firmado no es Python3.13.12")
            build.package_lock(artifact)
            git_clean("artifact-cache", expected_commit=commit)
            return artifact, signature
    if cache.exists():
        raise ValueError("Cache de artefacto incompleta; conserva el intento y usa otra version")
    python = ROOT / "backend/.venv/Scripts/python.exe"
    checked_execute([python, "-B", "-m", "ruff", "check", "backend", "desktop", "packaging"],
                    "ruff", commit)
    checked_execute([python, "-B", "-m", "pip", "check"], "pip-check", commit)
    checked_execute([python, "-B", "-m", "pytest", "-q", "--tb=short", "backend/tests"],
                    "pytest", commit)
    checked_execute(["node", ROOT / "backend/tools/delivery_build.cjs"], "architect", commit)
    boot.private_directory(cache)
    artifact, signature = cache / name, cache / (name + ".sig")
    checked_execute([python, "-B", "-m", "tools.delivery", "package", "--build",
                     "dist/ocote-app/browser", "--postgres-dir", "database/postgres",
                     "--application-version", version.removeprefix("v"),
                     "--output", artifact], "package", commit)
    checked_execute([python, "-B", "-m", "tools.delivery", "sign", artifact,
                     "--private-key", private, "--signature", signature], "sign", commit)
    boot.verify_artifact(artifact, signature, public)
    build.package_lock(artifact)
    source = {"commit": commit, "key_id": key_fingerprint(public)}
    if WORKING_TREE_PROOF is not None:
        source["working_tree_sha256"] = WORKING_TREE_PROOF
    boot.atomic_json(cache / "source.json", source)
    git_clean("artifact-verified", expected_commit=commit)
    return artifact, signature


def build_release(arguments):
    global WORKING_TREE_PROOF

    validate_version(arguments.version)
    if getattr(arguments, "working_tree_pilot", False):
        if arguments.action != "build-desktop" or "-rc" not in arguments.version:
            raise ValueError("El build sin commit solo admite desktop piloto -rc*")
        WORKING_TREE_PROOF = working_tree_proof()
    commit = git_clean()
    private, public = signing_inputs()
    channel = "web" if arguments.action == "build-web" else "desktop"
    boot, build = bootstrap(), builder()
    output = boot.plain_path((RELEASES / arguments.version / channel).absolute())
    if output.exists():
        raise ValueError("La salida ya existe; no se reemplazo: " + str(output))
    inputs = Path(os.environ.get("OCOTE_OFFLINE_INPUTS", str(DEFAULT_INPUTS))).absolute()
    expected = None
    compiler = None
    if channel == "desktop":
        if not inputs.is_dir():
            raise ValueError("Faltan insumos; ejecuta bash packaging/prepare-offline-inputs.sh")
        inventory = inputs / "python-runtime-inventory.json"
        expected = (inputs / "python-runtime-inventory.sha256").read_text().strip()
        document = build.runtime_input(inputs / "python-runtime", inventory, expected)
        if document.get("pilot_only") is not False and not re.fullmatch(
            r"v\d+\.\d+\.\d+-rc[A-Za-z0-9.]*", arguments.version
        ):
            raise ValueError("Los insumos piloto solo permiten sufijos -rc*")
        compiler = Path(os.environ.get("OCOTE_ISCC", str(
            Path(os.environ["LOCALAPPDATA"]) / "Programs/Inno Setup 7/ISCC.exe"
        ))).absolute()
        boot.plain_path(compiler)
        if not compiler.is_file() or not (compiler.parent / "Languages/Spanish.isl").is_file():
            raise ValueError("Falta Inno Setup7/Spanish.isl aprobado; configura OCOTE_ISCC")
    parent = RELEASES / ".build-work"
    boot.private_directory(parent)
    work = parent / uuid4().hex
    boot.private_directory(work)
    try:
        artifact, signature = artifact_inputs(arguments.version, public, private, commit)
        candidate = work / channel
        boot.private_directory(candidate)
        if channel == "web":
            for source in (artifact, signature):
                shutil.copy2(source, candidate / source.name)
            shutil.copy2(public, candidate / "ocote-release-public.pem")
            render_web(candidate / "ocote-web-instalar.cmd", public)
            (candidate / "SHA256SUMS.txt").write_text("".join(
                boot.digest(file) + "  " + file.name + "\n"
                for file in sorted(candidate.iterdir()) if file.is_file()
            ), encoding="ascii")
        else:
            payload = build.prepare(
                artifact, signature, public, work / "payload",
                python_runtime=inputs / "python-runtime", runtime_inventory=inventory,
                runtime_inventory_sha256=expected, wheelhouse=inputs / "wheelhouse",
            )
            boot.verify_bundle(payload)
            runtime_proof = json.loads((payload / "runtime-inventory.json").read_text())
            bytecode = runtime_proof.get("derived_bytecode", {})
            if runtime_proof.get("bytecode_mode") != "checked-hash" or not bytecode:
                raise ValueError("El payload debe incluir bytecode checked-hash inventariado")
            for name in bytecode:
                with (payload / "python" / name).open("rb") as stream:
                    header = stream.read(8)
                if header[:4] != importlib.util.MAGIC_NUMBER or int.from_bytes(
                    header[4:8], "little"
                ) != 3:
                    raise ValueError("Bytecode incompatible o no checked-hash")
            sources = {}
            for source in sorted((ROOT / "desktop").iterdir()):
                if source.is_file() and source.suffix in {".py", ".pyw"}:
                    copied = payload / "desktop" / source.name
                    if boot.digest(source) != boot.digest(copied):
                        raise ValueError("El payload no coincide con las fuentes desktop actuales")
                    sources[source.name] = boot.digest(copied)
            boot.atomic_json(candidate / "build-proof.json", {
                "format": "ocote-desktop-build-proof-v1", "commit": commit,
                "source_state": "working-tree-pilot" if WORKING_TREE_PROOF else "clean-commit",
                "working_tree_sha256": WORKING_TREE_PROOF,
                "version": arguments.version, "artifact_sha256": boot.digest(artifact),
                "offline_manifest_sha256": boot.digest(payload / "offline-manifest.json"),
                "runtime_inventory_sha256": boot.digest(payload / "runtime-inventory.json"),
                "runtime_input_sha256": expected, "desktop_sources": sources,
                "bytecode_mode": "checked-hash", "derived_bytecode_count": len(bytecode),
            })
            git_clean("payload", expected_commit=commit)
            checked_execute([compiler, "/DDesktopVersion=" + arguments.version.removeprefix("v"),
                             "/DOfflinePayload=" + str(payload), "/O" + str(candidate),
                             ROOT / "desktop/installer/ocote-desktop.iss"], "iscc", commit)
            executable = candidate / "OCOTE-Setup.exe"
            if not executable.is_file():
                raise ValueError("Inno no produjo OCOTE-Setup.exe")
            (candidate / "OCOTE-Setup.exe.sha256").write_text(
                boot.digest(executable) + "  OCOTE-Setup.exe\n", encoding="ascii"
            )
            sign_installer(executable, private, public, arguments.version, commit)
            shutil.copy2(public, candidate / "ocote-release-public.pem")
        git_clean("promotion", expected_commit=commit)
        boot.private_directory(output.parent)
        promote_directory(candidate, output)
        print("Entregable listo:", output)
    except Exception as error:
        failure = {"state": "failed", "promoted": False}
        if isinstance(error, GitStateError):
            failure["stage"] = error.stage
        boot.atomic_json(work / "failed.json", failure)
        print("Intento fallido conservado:", work, file=sys.stderr)
        raise
    else:
        shutil.rmtree(work)


def main():
    require_python()
    parser = argparse.ArgumentParser(
        description="Herramientas OCOTE versionadas sin datos ni claves"
    )
    commands = parser.add_subparsers(dest="action", required=True)
    prepare = commands.add_parser("prepare-inputs")
    prepare.add_argument("--force", action="store_true")
    prepare.add_argument("--inputs", type=Path)
    for action in ("build-web", "build-desktop"):
        command = commands.add_parser(action)
        command.add_argument("version")
        if action == "build-desktop":
            command.add_argument("--working-tree-pilot", action="store_true")
    render = commands.add_parser("render-web")
    render.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    if arguments.action == "prepare-inputs":
        prepare_inputs(arguments)
    elif arguments.action == "render-web":
        _private, public = signing_inputs(require_private=False)
        render_web(arguments.output, public)
    else:
        build_release(arguments)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print("OCOTE detenido:", str(error), file=sys.stderr)
        raise SystemExit(1) from None