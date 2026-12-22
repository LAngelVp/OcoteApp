import argparse
import getpass
import hashlib
import json
import os
import shutil
import socket
import ssl
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from urllib.parse import urlsplit
from uuid import uuid4


def trusted_bootstrap():
    if "BOOTSTRAP_SOURCE" not in globals() or "APPROVED_KEY_ID" not in globals():
        raise ValueError("Usa ocote-web-instalar.cmd de la entrega aprobada")
    module = ModuleType("ocote_web_trusted_bootstrap")
    source = globals()["BOOTSTRAP_SOURCE"]
    exec(compile(source, "<approved-web-bootstrap>", "exec"), module.__dict__)
    return module


def command(arguments, release):
    environment = {
        name: value for name, value in os.environ.items()
        if not name.upper().startswith(("PG", "PYTHON", "PIP"))
    }
    environment.update(PYTHONPATH=str(release / "backend"), PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([str(item) for item in arguments], cwd=release,
                   env=environment, shell=False, check=True)


def verified_package(boot, folder):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    artifacts = list(folder.glob("ocote-*.zip"))
    if len(artifacts) != 1:
        raise ValueError("La entrega debe contener exactamente un ZIP")
    artifact = artifacts[0]
    signature = artifact.with_name(artifact.name + ".sig")
    public = folder / "ocote-release-public.pem"
    for file in (artifact, signature, public):
        boot.plain_path(file.absolute())
        if not file.is_file():
            raise ValueError("Falta ZIP/firma/publica en la entrega")
    key = serialization.load_pem_public_key(public.read_bytes())
    if not isinstance(key, Ed25519PublicKey):
        raise ValueError("La publica debe ser Ed25519")
    fingerprint = hashlib.sha256(key.public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )).hexdigest()
    if fingerprint != globals()["APPROVED_KEY_ID"]:
        raise ValueError("La publica no coincide con la incrustada en el CMD aprobado")
    manifest, identity = boot.verify_artifact(artifact, signature, public)
    if manifest.get("python") != "3.13.12":
        raise ValueError("El ZIP firmado no es Python3.13.12; no se extrajo")
    return artifact, signature, public, manifest, identity


def connection_open(port):
    for host in ("127.0.0.1", "::1"):
        try:
            with socket.create_connection((host, port), timeout=1):
                return True
        except OSError:
            continue
    return False


def check_release(boot, release, artifact, signature, public, identity):
    manifest, verified = boot.verify_artifact(artifact, signature, public)
    ready = release.parent / "ready.json"
    if (verified != identity or not ready.is_file()
            or json.loads(ready.read_text(encoding="utf-8")).get("manifest_sha256") != identity):
        raise ValueError("Version sin recibo o identidad correspondiente")
    expected = {**manifest["files"], "manifest.json": {
        "bytes": len(boot.canonical(manifest)),
        "sha256": hashlib.sha256(boot.canonical(manifest)).hexdigest(),
    }}
    actual = {name: value for name, value in boot.tree_files(release).items()
              if not name.startswith("backend/.venv/")}
    if actual != expected:
        raise ValueError("Los archivos de la version no coinciden con el ZIP firmado")


def prepare_version(boot, home, artifact, signature, public, identity):
    release = home / "versions" / identity / "release"
    if release.parent.exists():
        check_release(boot, release, artifact, signature, public, identity)
    else:
        release = boot.prepare_release(artifact, signature, public, home / "versions")
    environment = release / "backend/.venv"
    ready = release.parent / "python-ready.json"
    if ready.exists():
        receipt = json.loads(ready.read_text(encoding="utf-8"))
        if (not (environment / "Scripts/python.exe").is_file()
                or receipt.get("manifest_sha256") != identity
                or receipt.get("python_version") != "3.13.12"
                or receipt.get("files") != boot.tree_files(environment)):
            raise ValueError("Entorno Python incompleto; requiere revision, no regeneracion")
        return release
    if environment.exists():
        raise ValueError("Entorno Python parcial; no se sobrescribio")
    command(["py", "-3.13", "-I", "-B", "-m", "venv", environment], release)
    python = environment / "Scripts/python.exe"
    command([python, "-I", "-B", "-c", "import struct,sys; "
             "assert sys.version_info[:3]==(3,13,12) and struct.calcsize('P')==8"], release)
    arguments = [python, "-B", "-m", "pip", "--isolated", "install", "--require-hashes",
                 "--only-binary=:all:", "--no-compile", "-r", release / "backend/requirements.lock"]
    wheels = os.environ.get("OCOTE_WEB_WHEELHOUSE")
    if wheels:
        arguments += ["--no-index", "--find-links", boot.plain_path(Path(wheels).absolute())]
    else:
        arguments += ["--index-url", "https://pypi.org/simple"]
    command(arguments, release)
    command([python, "-B", "-m", "pip", "check"], release)
    boot.atomic_json(ready, {"manifest_sha256": identity, "python_version": "3.13.12",
                             "files": boot.tree_files(environment)})
    return release


def package_copy(boot, home, package):
    artifact, signature, public, _manifest, identity = package
    destination = home / "delivery" / identity
    boot.private_directory(destination)
    result = []
    for source in (artifact, signature, public):
        target = destination / source.name
        if target.exists():
            if boot.digest(source) != boot.digest(target):
                raise ValueError("Entrega persistente diferente; no se reemplazo")
        else:
            with source.open("rb") as content, target.open("xb") as output:
                shutil.copyfileobj(content, output)
        result.append(str(target))
    return result


def server_arguments(profile, action):
    values = ["--state", profile["state"], "--port", str(profile["port"])]
    values += ["--artifact", profile["artifact"], "--signature", profile["signature"],
               "--public-key", profile["public_key"],
               "--log-file", profile["logs"] + "/" + action + ".log"]
    if profile["behind_proxy"]:
        values += ["--behind-approved-proxy"]
    else:
        values += ["--tls-cert", profile["tls"] + "/server.crt",
                   "--tls-key", profile["tls"] + "/server.key"]
    if action == "setup":
        values += ["--origin", profile["origin"]]
    return values


def run_delivery(profile, action, extra):
    release = Path(profile["release"])
    command([release / "backend/.venv/Scripts/python.exe", "-B", "-m", "tools.delivery",
             action, *extra], release)


def check_profile(boot, home, profile):
    release = boot.plain_path(Path(profile["release"]).absolute())
    package = verified_package(boot, Path(profile["artifact"]).parent)
    if release != home / "versions" / package[4] / "release":
        raise ValueError("El perfil no corresponde a su version firmada")
    prepare_version(boot, home, package[0], package[1], package[2], package[4])
    for name in ("state", "tls", "logs"):
        if not boot.plain_path(Path(profile[name]).absolute()).is_relative_to(home):
            raise ValueError("El perfil referencia otra instalacion")


def install(boot, home, package):
    state = home / "state"
    if any(path.exists() for path in (
        state, home / "web-profile.json", home / "pending-update.json",
    )):
        raise ValueError("Existe una instalacion o intento; no repetir Setup")
    origin = os.environ.get("OCOTE_WEB_ORIGIN", "https://localhost:8443").rstrip("/")
    address = urlsplit(origin)
    if (address.scheme != "https" or not address.hostname or address.username or address.password
            or address.query or address.fragment or address.path):
        raise ValueError("Origen HTTPS invalido")
    port = int(os.environ.get("OCOTE_WEB_PORT", str(address.port or 443)))
    behind = os.environ.get("OCOTE_WEB_BEHIND_PROXY", "0")
    if behind not in {"0", "1"} or not 1 <= port <= 65535 or connection_open(port):
        raise ValueError("Proxy invalido o puerto ocupado; no se detuvo ningun proceso")
    boot.private_directory(home)
    boot.private_directory(home / "logs")
    artifact, signature, public, _manifest, identity = package
    release = prepare_version(boot, home, artifact, signature, public, identity)
    tls = home / "tls"
    if behind == "0":
        if tls.exists():
            boot.private_directory(tls)
            if address.hostname == "localhost":
                boot.validate_tls(tls)
            else:
                context = ssl.create_default_context(cafile=str(tls / "ca.crt"))
                context.load_cert_chain(str(tls / "server.crt"), str(tls / "server.key"))
        elif address.hostname == "localhost":
            boot.prepare_tls(tls)
        else:
            raise ValueError("TI debe preparar HTTPS empresarial privado antes de instalar")
    stored = package_copy(boot, home, package)
    profile = {"release": str(release), "state": str(state), "port": port, "origin": origin,
               "behind_proxy": behind == "1", "tls": str(tls), "logs": str(home / "logs"),
               "artifact": stored[0], "signature": stored[1], "public_key": stored[2]}
    boot.atomic_json(home / "web-profile.json", profile)
    print("Abre", origin + "/instalacion", "y usa el codigo temporal mostrado por Setup.")
    print("No se instala confianza HTTPS ni se crea el Administrador sin entrada humana.")
    run_delivery(profile, "setup", server_arguments(profile, "setup"))


def templates(boot, home, profile):
    parent = home / "plantillas"
    boot.private_directory(parent)
    destination = parent / uuid4().hex
    run_delivery(profile, "operations-templates", ["--output", destination])
    print("Plantillas generadas, no instaladas:", destination)


def update(boot, home, profile, package):
    state = Path(profile["state"])
    if boot.installation_state(state) != "SEALED" or (home / "pending-update.json").exists():
        raise ValueError("Estado no sellado o intento de actualizacion pendiente")
    if connection_open(profile["port"]):
        raise ValueError("Deten primero API y workers mediante su supervisor")
    if input("API y workers detenidos? Escribe ACTUALIZAR: ").strip() != "ACTUALIZAR":
        raise ValueError("Actualizacion no confirmada")
    artifact, signature, public, _manifest, identity = package
    release = prepare_version(boot, home, artifact, signature, public, identity)
    stored = package_copy(boot, home, package)
    target = {**profile, "release": str(release), "artifact": stored[0],
              "signature": stored[1], "public_key": stored[2]}
    evidence = home / "evidencia-upgrade" / uuid4().hex
    boot.private_directory(evidence.parent)
    marker = state / "maintenance.json"
    if evidence.exists() or marker.exists():
        raise ValueError("No se puede reutilizar evidencia ni mantenimiento")
    pg_bin = release / "postgres/bin"
    if not (pg_bin / "pg_dump.exe").is_file():
        pg_bin = Path(os.environ.get("OCOTE_WEB_PG_BIN", ""))
    if not (pg_bin / "pg_dump.exe").is_file():
        raise ValueError("Faltan binarios PostgreSQL18 aprobados")
    operator = input("Operador responsable [" + getpass.getuser() + "]: ").strip()
    operator = operator or getpass.getuser()
    boot.atomic_json(home / "pending-update.json", {
        "profile": target, "receipt": str(evidence / "complete.json"),
    })
    run_delivery(target, "upgrade", ["--artifact", stored[0], "--signature", stored[1],
                 "--public-key", stored[2], "--pg-bin", pg_bin, "--evidence", evidence,
                 "--maintenance", marker, "--trusted-sha256", boot.digest(artifact),
                 "--restore-database", "ocote_f2_restore_" + uuid4().hex,
                 "--operator", operator, "--writers-stopped", "--execute"])
    boot.atomic_json(home / "web-profile.json", target)
    print("Upgrade verificado; inicia la API nueva en mantenimiento y usa reabrir.")
    print("Release:", release)
    print("Runtime:", str(release / "backend/.venv/Scripts/python.exe"),
          "-m tools.delivery runtime", " ".join(map(str, server_arguments(target, "runtime"))))


def reopen(boot, home, profile):
    pending_file = home / "pending-update.json"
    pending = json.loads(pending_file.read_text(encoding="utf-8"))
    target = pending["profile"]
    if (any(target.get(name) != profile.get(name) for name in (
        "state", "tls", "logs", "origin", "port", "behind_proxy",
    )) or not Path(pending["receipt"]).is_file()):
        raise ValueError("No hay recibo correspondiente a la version activa")
    check_profile(boot, home, target)
    profile = target
    sealed = json.loads((Path(profile["state"]) / "sealed.json").read_text(encoding="utf-8"))
    if not sealed.get("instance"):
        raise ValueError("Falta identidad sellada")
    run_delivery(profile, "reopen", ["--state", profile["state"], "--receipt", pending["receipt"],
                 "--maintenance", str(Path(profile["state"]) / "maintenance.json"),
                 "--ca-file", profile["tls"] + "/ca.crt", "--artifact", profile["artifact"],
                 "--signature", profile["signature"], "--public-key", profile["public_key"],
                 "--expected-instance", sealed["instance"], "--origin", profile["origin"],
                 "--operator", getpass.getuser(), "--execute"])
    boot.atomic_json(home / "web-profile.json", profile)
    pending_file.rename(home / ("reopened-" + uuid4().hex + ".json"))
    print("Reapertura verificada por HTTPS, identidad y recibo autenticado")


def main():
    if sys.version_info[:3] != (3, 13, 12) or sys.maxsize <= 2**32:
        raise ValueError("Se requiere Python3.13.12 x64 antes de extraer")
    parser = argparse.ArgumentParser(description="OCOTE Web: entrega verificada")
    parser.add_argument("action", choices=["instalar", "plantillas", "actualizar", "reabrir"])
    arguments = parser.parse_args(sys.argv[2:])
    boot = trusted_bootstrap()
    folder = Path(sys.argv[1]).resolve().parent
    home = boot.plain_path(Path(os.environ.get("OCOTE_WEB_HOME", "C:/OCOTE")).absolute())
    package = verified_package(boot, folder)
    if arguments.action == "instalar":
        install(boot, home, package)
        return
    boot.private_directory(home)
    profile = json.loads((home / "web-profile.json").read_text(encoding="utf-8"))
    check_profile(boot, home, profile)
    {"plantillas": lambda: templates(boot, home, profile),
     "actualizar": lambda: update(boot, home, profile, package),
     "reabrir": lambda: reopen(boot, home, profile)}[arguments.action]()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        if isinstance(error, ModuleNotFoundError):
            print("Falta Python3.13.12/cryptography confiable; no se instalo desde el ZIP.",
                  file=sys.stderr)
        elif isinstance(error, ValueError):
            print("OCOTE Web bloqueado:", str(error), file=sys.stderr)
        else:
            print("OCOTE Web detenido; conserva estado y logs privados para revision.",
                  file=sys.stderr)
        raise SystemExit(1) from None