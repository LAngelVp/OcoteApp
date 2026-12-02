import argparse
import ctypes
import importlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from uuid import UUID, uuid4

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent))

bootstrap = importlib.import_module("bootstrap")
DesktopError = importlib.import_module("launcher").DesktopError


def process_image(pid):
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    pointer = ctypes.c_void_p
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = pointer
    kernel.QueryFullProcessImageNameW.argtypes = [pointer, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    kernel.CloseHandle.argtypes = [pointer]
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        raise DesktopError("PG_IDENTITY_REJECTED", "PostgreSQL no es verificable; no se borro PID.")
    try:
        image, size = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
        if not kernel.QueryFullProcessImageNameW(handle, 0, image, ctypes.byref(size)):
            raise DesktopError("PG_IDENTITY_REJECTED", "No se pudo identificar PostgreSQL.")
        return Path(image.value).absolute()
    finally:
        kernel.CloseHandle(handle)


def managed_processes(base, programs):
    from ctypes import wintypes

    class Entry(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("usage", wintypes.DWORD),
                    ("pid", wintypes.DWORD), ("heap", ctypes.c_size_t),
                    ("module", wintypes.DWORD), ("threads", wintypes.DWORD),
                    ("parent", wintypes.DWORD), ("priority", wintypes.LONG),
                    ("flags", wintypes.DWORD), ("name", wintypes.WCHAR * 260)]

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    pointer = ctypes.c_void_p
    kernel.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    kernel.CreateToolhelp32Snapshot.restype = pointer
    kernel.Process32FirstW.argtypes = [pointer, ctypes.POINTER(Entry)]
    kernel.Process32NextW.argtypes = [pointer, ctypes.POINTER(Entry)]
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = pointer
    kernel.QueryFullProcessImageNameW.argtypes = [pointer, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    kernel.CloseHandle.argtypes = [pointer]
    snapshot = kernel.CreateToolhelp32Snapshot(2, 0)
    if snapshot in {None, pointer(-1).value}:
        raise DesktopError("PROCESS_CHECK_FAILED", "No se pudieron verificar procesos.")
    result = []
    try:
        entry = Entry(size=ctypes.sizeof(Entry))
        available = kernel.Process32FirstW(snapshot, ctypes.byref(entry))
        while available:
            if (entry.name.lower() in {"python.exe", "pythonw.exe", "postgres.exe"}
                    and entry.pid not in {os.getpid(), os.getppid()}):
                handle = kernel.OpenProcess(0x1000, False, entry.pid)
                if not handle:
                    raise DesktopError("PROCESS_CHECK_FAILED", "Proceso no verificable: "
                                       + entry.name + " PID " + str(entry.pid))
                try:
                    image, size = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
                    if not kernel.QueryFullProcessImageNameW(handle, 0, image, ctypes.byref(size)):
                        raise DesktopError("PROCESS_CHECK_FAILED", "No se pudo identificar el PID.")
                    path = Path(image.value).absolute()
                    if path.is_relative_to(programs) or path.is_relative_to(base / "versions"):
                        result.append((entry.pid, entry.name))
                finally:
                    kernel.CloseHandle(handle)
            available = kernel.Process32NextW(snapshot, ctypes.byref(entry))
    finally:
        kernel.CloseHandle(snapshot)
    return result


def request_launcher_stop(base):
    record = base / "desktop/instance.json"
    if not record.is_file():
        return False
    bootstrap.plain_path(record.absolute())
    value = json.loads(record.read_text(encoding="utf-8"))
    if type(value.get("port")) is not int or not 1 <= value["port"] <= 65535:
        raise DesktopError("IPC_INVALID", "El registro de cierre no es valido.")
    token = value.get("token")
    if not isinstance(token, str) or not 32 <= len(token) <= 128:
        raise DesktopError("IPC_INVALID", "Falta autorizacion local de cierre.")
    try:
        with socket.create_connection(("127.0.0.1", value["port"]), timeout=2) as connection:
            connection.settimeout(2)
            connection.sendall((token + " STOP\n").encode("ascii"))
            reply = json.loads(connection.recv(512))
            if reply.get("state") not in {"RUNNING", "CLOSING", "STOP_PENDING", "STOPPED"}:
                raise DesktopError("IPC_INVALID", "El launcher no confirmo cierre.")
        return True
    except ConnectionRefusedError:
        return False


def stop_owned_postgres(base, programs, support=None):
    from runtime_host import OwnedPostgres

    config_path = base / "desktop-config.json"
    config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.is_file() else {}
    if config.get("mode") == "remote":
        return
    local = config.get("local", {})
    state = base / "desktop-installation/state"
    metadata = state / "portable-postgres.json"
    candidates = []
    if metadata.is_file():
        value = json.loads(metadata.read_text(encoding="utf-8"))
        candidates.append(Path(value["data_directory"]))
    candidates.extend([state / "postgres-data", base / "desktop-installation/postgres-data"])
    for data in dict.fromkeys(candidates):
        bootstrap.plain_path(data.absolute())
        if not data.is_relative_to(base / "desktop-installation"):
            raise DesktopError("PG_IDENTITY_REJECTED", "PGDATA no pertenece a OCOTE.")
        pid_file = data / "postmaster.pid"
        if not pid_file.is_file():
            continue
        lines = pid_file.read_text().splitlines()
        if len(lines) < 4 or Path(lines[1]).resolve() != data.resolve():
            raise DesktopError("PG_IDENTITY_REJECTED", "No se pudo confirmar PGDATA.")
        binaries = []
        if local.get("release_directory"):
            binaries.append(Path(local["release_directory"]) / "postgres")
        binaries.extend(path.parent.parent for path in programs.rglob("pg_ctl.exe"))
        if support is not None:
            binaries.append(support / "postgres")
        selected = next((path for path in binaries if (path / "bin/pg_ctl.exe").is_file()), None)
        if selected is None:
            raise DesktopError("PG_BINARY_MISSING", "Falta pg_ctl aprobado para cerrar PostgreSQL.")
        image = process_image(int(lines[0]))
        if (image.name.lower() != "postgres.exe" or not (
            image.is_relative_to(programs) or image.is_relative_to(base / "versions")
        )):
            raise DesktopError("PG_IDENTITY_REJECTED", "PostgreSQL no pertenece a OCOTE.")
        owner = OwnedPostgres()
        owner.record = (data.parent, {"data_directory": str(data), "port": int(lines[3])},
                        image.parent.parent, int(lines[0]), lines[2])
        owner.close(timeout=15, stop_binary=selected / "bin/pg_ctl.exe")


def stop_running(base, programs, support=None):
    requested = request_launcher_stop(base)
    deadline = time.monotonic() + (30 if requested else 0)
    waiting = threading.Event()
    while requested and time.monotonic() < deadline:
        if not managed_processes(base, programs):
            return
        waiting.wait(0.2)
    stop_owned_postgres(base, programs, support)
    blockers = managed_processes(base, programs)
    if blockers:
        raise DesktopError("PROCESS_STOP_PENDING", "Proceso bloqueando instalacion: "
                           + ", ".join(name + " PID " + str(pid) for pid, name in blockers))


def preserve_binding(base, payload=None):
    from packaging.version import Version

    from managed_update import managed_version, signer

    config = base / "desktop-config.json"
    if not config.is_file():
        return
    value = json.loads(config.read_text(encoding="utf-8"))
    if value.get("mode") == "remote":
        return
    bundle = Path(value["local"]["python_executable"]).parent.parent
    programs = Path(os.environ["LOCALAPPDATA"]) / "Programs/OCOTE Desktop"
    if bundle != programs and bundle.parent != programs:
        return
    binding = base / "desktop-installation/desktop-binding.json"
    home = binding.parent
    version = managed_version(bundle)
    if binding.is_file():
        previous = json.loads(binding.read_text(encoding="utf-8"))
        if previous.get("config_sha256") != bootstrap.digest(config):
            raise DesktopError("CONFIG_CHANGED", "La configuracion previa no coincide.")
        version = Version(previous["version"])
        anchor = home / "signing-public.pem"
    else:
        anchor = Path(value["local"]["public_key"])
    if version is None or not anchor.is_file():
        raise DesktopError("SIGNER_ANCHOR_MISSING", "Falta la version o ancla previa autorizada.")
    if payload is not None:
        delivery = payload / "delivery"
        if signer(anchor) != signer(delivery / "public.pem"):
            raise DesktopError("SIGNER_MISMATCH", "La nueva firma no coincide con la del equipo.")
        manifest, _identity = bootstrap.verify_artifact(
            delivery / "release.zip", delivery / "release.zip.sig", anchor
        )
        current = Version(manifest["application_version"])
        if current < version:
            raise DesktopError("DOWNGRADE_REJECTED", "No se puede instalar una version anterior.")
        if current == version and manifest:
            previous_hash = (previous.get("artifact_sha256") if binding.is_file()
                             else bootstrap.digest(Path(value["local"]["artifact"])))
            if previous_hash != bootstrap.digest(delivery / "release.zip"):
                raise DesktopError("SAME_VERSION_REJECTED", "Misma version con artefacto distinto.")
    if not binding.exists():
        destination = home / "signing-public.pem"
        if not destination.exists():
            with destination.open("xb") as stream:
                stream.write(anchor.read_bytes())
        bootstrap.atomic_json(binding, {
            "format": "ocote-desktop-binding-v1", "version": str(version), "bundle": str(bundle),
            "signer": signer(destination), "config_sha256": bootstrap.digest(config),
            "artifact_sha256": bootstrap.digest(Path(value["local"]["artifact"])),
        })


def known_folder(identity):
    from ctypes import wintypes

    shell = ctypes.WinDLL("shell32")
    memory = ctypes.WinDLL("ole32")
    pointer = ctypes.c_void_p
    shell.SHGetKnownFolderPath.argtypes = [pointer, wintypes.DWORD, pointer,
                                         ctypes.POINTER(wintypes.LPWSTR)]
    shell.SHGetKnownFolderPath.restype = ctypes.c_long
    memory.CoTaskMemFree.argtypes = [pointer]
    identifier = ctypes.create_string_buffer(UUID(identity).bytes_le)
    selected = wintypes.LPWSTR()
    if shell.SHGetKnownFolderPath(identifier, 0, None, ctypes.byref(selected)):
        raise DesktopError("SHORTCUT_PATH_FAILED", "No se pudo localizar el menu o escritorio.")
    try:
        return Path(selected.value)
    finally:
        memory.CoTaskMemFree(ctypes.cast(selected, pointer))


def clean_profile(base):
    archive = base / ("desktop-clean-backup-" + uuid4().hex)
    bootstrap.normal_directory(archive)
    bootstrap.normalize_private(archive)
    for name in ("desktop-installation", "desktop-config.json", "desktop"):
        source = base / name
        if source.exists():
            bootstrap.plain_path(source.absolute())
            source.rename(archive / name)
    return archive


def uninstall_previous(base, programs):
    folders = [programs] + [path for path in programs.iterdir()
                            if path.is_dir() and re.fullmatch(r"1\.2\.0-.*", path.name)]
    for folder in folders:
        bootstrap.plain_path(folder.absolute())
        if any(path.is_symlink() or path.is_junction() for path in folder.rglob("*")):
            raise DesktopError("LEGACY_LINK_FOUND", "Enlaces inesperados; no se desinstalo.")
        if any(folder.rglob("PG_VERSION")):
            raise DesktopError("LEGACY_DATA_FOUND", "Datos en binarios; no se desinstalo.")
        for uninstaller in sorted(folder.glob("unins*.exe")):
            subprocess.run([str(uninstaller), "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART"],
                           check=True, creationflags=subprocess.CREATE_NO_WINDOW)
        if folder != programs and folder.exists():
            if any(folder.rglob("PG_VERSION")):
                raise DesktopError("LEGACY_DATA_FOUND", "Datos en carpeta legada; no se elimino.")
            shutil.rmtree(folder)
    links = [known_folder("b4bfcc3a-db2c-424c-b029-7fe99a87c641"),
             known_folder("a77f5d77-2e2b-44c3-a6a2-aba601054a51")]
    for root in links:
        for link in root.rglob("OCOTE 1.2.0-*.lnk"):
            bootstrap.plain_path(link.absolute())
            link.unlink()
        for folder in (root / "OCOTE").glob("1.2.0-*"):
            bootstrap.plain_path(folder.absolute())
            if folder.is_dir():
                for link in folder.rglob("*.lnk"):
                    bootstrap.plain_path(link.absolute())
                    link.unlink()
                if not list(folder.iterdir()):
                    folder.rmdir()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "stop-running", "uninstall"])
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--payload", type=Path)
    parser.add_argument("--report", type=Path)
    arguments = parser.parse_args()
    base = Path(os.environ["LOCALAPPDATA"]) / "OCOTE"
    programs = Path(os.environ["LOCALAPPDATA"]) / "Programs/OCOTE Desktop"
    bootstrap.normal_directory(base)
    bootstrap.normal_directory(programs)
    bootstrap.normalize_profile(base)
    support = None
    if arguments.payload is not None:
        payload = bootstrap.plain_path(arguments.payload.absolute())
        support = bootstrap.prepare_release(
            payload / "delivery/release.zip", payload / "delivery/release.zip.sig",
            payload / "delivery/public.pem", payload / "support",
        )
        sys.path.insert(0, str(support / "backend"))
    elif (base / "desktop-config.json").is_file():
        from launcher import load_config
        from runtime_host import verify_release

        config = load_config(base / "desktop-config.json")
        if config.mode == "local":
            release, _identity = verify_release(config)
            sys.path.insert(0, str(release / "backend"))
    if arguments.action == "prepare":
        preserve_binding(base, arguments.payload)
    stop_running(base, programs, support)
    if arguments.action == "prepare":
        uninstall_previous(base, programs)
        if arguments.clean:
            print("Respaldo de instalacion limpia:", clean_profile(base))


def write_report(value):
    if "--report" not in sys.argv:
        return
    index = sys.argv.index("--report")
    if index + 1 >= len(sys.argv):
        return
    path = bootstrap.plain_path(Path(sys.argv[index + 1]).absolute())
    if not path.is_relative_to(Path(tempfile.gettempdir()).absolute()):
        raise ValueError("Report must remain in installer temporary directory")
    path.write_text(value + "\n", encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
        write_report("OK")
    except Exception as error:
        message = (getattr(error, "code", "INSTALLER_MAINTENANCE_FAILED") + ": "
                   + (error.message if isinstance(error, DesktopError) else "Operacion bloqueada."))
        print(message)
        write_report(message)
        raise SystemExit(1) from None