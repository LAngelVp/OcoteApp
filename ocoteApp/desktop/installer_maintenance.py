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
from contextlib import contextmanager
from pathlib import Path
from uuid import UUID, uuid4

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent))

bootstrap = importlib.import_module("bootstrap")
DesktopError = importlib.import_module("launcher").DesktopError


@contextmanager
def process_handle(pid):
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = ctypes.c_void_p
    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel.WaitForSingleObject.argtypes = [ctypes.c_void_p, wintypes.DWORD]
    handle = kernel.OpenProcess(0x1000 | 0x100000 | 1, False, pid)
    if not handle:
        if ctypes.get_last_error() == 87:
            yield kernel, None
            return
        raise DesktopError("PROCESS_CHECK_FAILED", "No se pudo verificar PID " + str(pid))
    try:
        yield kernel, handle
    finally:
        kernel.CloseHandle(handle)


def process_details(kernel, handle):
    from ctypes import wintypes

    pointer = ctypes.c_void_p
    kernel.QueryFullProcessImageNameW.argtypes = [pointer, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    image, size = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
    if not kernel.QueryFullProcessImageNameW(handle, 0, image, ctypes.byref(size)):
        raise DesktopError("PROCESS_CHECK_FAILED", "No se pudo identificar el ejecutable.")
    native = ctypes.WinDLL("ntdll")
    native.NtQueryInformationProcess.argtypes = [pointer, ctypes.c_int, pointer, wintypes.ULONG,
                                               ctypes.POINTER(wintypes.ULONG)]
    native.NtQueryInformationProcess.restype = ctypes.c_long

    class UnicodeString(ctypes.Structure):
        _fields_ = [("length", wintypes.USHORT), ("maximum", wintypes.USHORT), ("buffer", pointer)]

    length = wintypes.ULONG()
    native.NtQueryInformationProcess(handle, 60, None, 0, ctypes.byref(length))
    if not ctypes.sizeof(UnicodeString) <= length.value <= 1048576:
        raise DesktopError("PROCESS_CHECK_FAILED", "Comando no verificable.")
    buffer = ctypes.create_string_buffer(length.value)
    if native.NtQueryInformationProcess(handle, 60, buffer, length.value, None):
        raise DesktopError("PROCESS_CHECK_FAILED", "Comando no disponible.")
    command = UnicodeString.from_buffer(buffer)
    if (not command.buffer or command.length % 2
            or not ctypes.addressof(buffer) <= command.buffer
            or command.buffer + command.length > ctypes.addressof(buffer) + len(buffer)):
        raise DesktopError("PROCESS_CHECK_FAILED", "Comando fuera de limites.")
    shell = ctypes.WinDLL("shell32")
    shell.CommandLineToArgvW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_int)]
    shell.CommandLineToArgvW.restype = ctypes.POINTER(wintypes.LPWSTR)
    kernel.LocalFree.argtypes = [pointer]
    count = ctypes.c_int()
    arguments = shell.CommandLineToArgvW(
        ctypes.wstring_at(command.buffer, command.length // 2), ctypes.byref(count)
    )
    if not arguments:
        raise DesktopError("PROCESS_CHECK_FAILED", "Comando no interpretable.")
    try:
        return Path(image.value).absolute(), [arguments[index] for index in range(count.value)]
    finally:
        kernel.LocalFree(ctypes.cast(arguments, pointer))


def owned_python(image, arguments, base, programs):
    if image.name.lower() not in {"python.exe", "pythonw.exe"}:
        return False
    if not (image.is_relative_to(programs) or image.is_relative_to(base / "versions")):
        return False
    for argument in arguments[1:]:
        if argument in {"-c", "-m"}:
            return False
        if argument.startswith("-"):
            continue
        script = Path(argument)
        return (script.is_absolute() and ".." not in script.parts
                and script.name in {
                    "ocote_desktop.pyw", "runtime_host.py", "installer_maintenance.py",
                }
                and (script.is_relative_to(programs / "desktop")
                     or script.is_relative_to(base / "versions")))
    return False


def stop_owned_python(pid, base, programs):
    with process_handle(pid) as (kernel, handle):
        if handle is None or kernel.WaitForSingleObject(handle, 0) == 0:
            return
        image, arguments = process_details(kernel, handle)
        if not owned_python(image, arguments, base, programs):
            raise DesktopError("PROCESS_IDENTITY_REJECTED", "Python no pertenece al launcher: PID "
                               + str(pid))
        if any(argument in {"--upgrade", "--reopen"} for argument in arguments):
            raise DesktopError(
                "UPDATE_IN_PROGRESS", "Actualizacion SQL en curso; no se termina su proceso. "
                "Conserva el estado y espera su cierre o recuperacion verificada.",
            )
        kernel.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        if not kernel.TerminateProcess(handle, 0) or kernel.WaitForSingleObject(handle, 10000) != 0:
            raise DesktopError("PROCESS_STOP_PENDING", "Python propio no termino: PID " + str(pid))


def process_image(pid):
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    pointer = ctypes.c_void_p
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = pointer
    kernel.QueryFullProcessImageNameW.argtypes = [pointer, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    kernel.CloseHandle.argtypes = [pointer]
    kernel.WaitForSingleObject.argtypes = [pointer, wintypes.DWORD]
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
    kernel.WaitForSingleObject.argtypes = [pointer, wintypes.DWORD]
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
                handle = kernel.OpenProcess(0x1000 | 0x100000, False, entry.pid)
                if not handle:
                    available = kernel.Process32NextW(snapshot, ctypes.byref(entry))
                    continue
                try:
                    image, size = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
                    if not kernel.QueryFullProcessImageNameW(handle, 0, image, ctypes.byref(size)):
                        if kernel.WaitForSingleObject(handle, 0) == 0:
                            available = kernel.Process32NextW(snapshot, ctypes.byref(entry))
                            continue
                        raise DesktopError("PROCESS_CHECK_FAILED", "No se pudo identificar PID "
                                           + str(entry.pid))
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
    try:
        value = json.loads(record.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return False
    if not isinstance(value, dict):
        return False
    if type(value.get("port")) is not int or not 1 <= value["port"] <= 65535:
        return False
    token = value.get("token")
    if not isinstance(token, str) or not 32 <= len(token) <= 128:
        return False
    try:
        with socket.create_connection(("127.0.0.1", value["port"]), timeout=2) as connection:
            connection.settimeout(2)
            connection.sendall((token + " STOP\n").encode("ascii"))
            reply = json.loads(connection.recv(512))
            if not isinstance(reply, dict) or reply.get("state") not in {
                "STARTING", "RUNNING", "CLOSING", "STOP_PENDING", "STOPPED"
            }:
                return False
        return True
    except (OSError, ValueError, UnicodeError):
        return False


def stop_owned_postgres(base, programs, support=None):
    config_path = base / "desktop-config.json"
    config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.is_file() else {}
    if config.get("mode") == "remote":
        return
    state = base / "desktop-installation/state"
    metadata = state / "portable-postgres.json"
    candidates = []
    if metadata.is_file():
        value = json.loads(metadata.read_text(encoding="utf-8"))
        candidates.append(Path(value["data_directory"]))
    candidates.extend([state / "postgres-data", base / "desktop-installation/postgres-data"])
    for data in dict.fromkeys(candidates):
        data = bootstrap.plain_path(data.absolute())
        if not data.is_relative_to(base / "desktop-installation"):
            raise DesktopError("PG_IDENTITY_REJECTED", "PGDATA no pertenece a OCOTE.")
        pid_file = data / "postmaster.pid"
        if not pid_file.is_file():
            continue
        lines = pid_file.read_text().splitlines()
        if len(lines) < 4 or Path(lines[1]).resolve() != data.resolve():
            raise DesktopError("PG_IDENTITY_REJECTED", "No se pudo confirmar PGDATA.")
        with process_handle(int(lines[0])) as (kernel, handle):
            if handle is None or kernel.WaitForSingleObject(handle, 0) == 0:
                continue
            image, arguments = process_details(kernel, handle)
            if (image.name.lower() != "postgres.exe" or not (
                image.is_relative_to(programs) or image.is_relative_to(base / "versions")
            )):
                raise DesktopError("PG_IDENTITY_REJECTED", "PostgreSQL no pertenece a OCOTE.")
            binaries = [image.parent.parent]
            if support is not None:
                binaries.insert(0, support / "postgres")
            selected = next(
                (path for path in binaries if (path / "bin/pg_ctl.exe").is_file()), None,
            )
            if selected is None:
                raise DesktopError(
                    "PG_BINARY_MISSING", "Falta pg_ctl aprobado para cerrar PostgreSQL.",
                )
            bootstrap.plain_path(selected.absolute())
            if not any(
                value == "-D" and index + 1 < len(arguments)
                and Path(arguments[index + 1]).absolute() == data.absolute()
                for index, value in enumerate(arguments)
            ):
                raise DesktopError("PG_IDENTITY_REJECTED", "El comando no coincide con PGDATA.")
            for mode in ("fast",):
                if kernel.WaitForSingleObject(handle, 0) == 0:
                    break
                if pid_file.read_text().splitlines() != lines:
                    raise DesktopError("PG_IDENTITY_REJECTED", "PostgreSQL cambio de identidad.")
                try:
                    result = subprocess.run(
                        [str(selected / "bin/pg_ctl.exe"), "-D", str(data), "-m", mode,
                         "-w", "-t", "15", "stop"],
                        stdin=subprocess.DEVNULL, capture_output=True, timeout=20,
                        env=importlib.import_module("launcher").runtime_environment(),
                        creationflags=subprocess.CREATE_NO_WINDOW,
                    )
                except subprocess.TimeoutExpired:
                    continue
                if result.returncode == 0 or kernel.WaitForSingleObject(handle, 0) == 0:
                    break
            else:
                raise DesktopError("PG_STOP_PENDING", "PostgreSQL propio no confirmo cierre.")


def stop_running(base, programs, support=None):
    requested = request_launcher_stop(base)
    deadline = time.monotonic() + (30 if requested else 0)
    waiting = threading.Event()
    while requested and time.monotonic() < deadline:
        if not managed_processes(base, programs):
            return
        waiting.wait(0.2)
    for pid, name in managed_processes(base, programs):
        if name.lower() in {"python.exe", "pythonw.exe"}:
            raise DesktopError("PROCESS_STOP_PENDING",
                               "El proceso propio sigue cerrando: PID " + str(pid)
                               + ". No se reemplazaron binarios ni se forzo el runtime.")
    stop_owned_postgres(base, programs, support)
    blockers = managed_processes(base, programs)
    from launcher import browser_executable, profile_processes

    profiles = base / "desktop/browser-profile"
    if profiles.is_dir():
        for profile in profiles.iterdir():
            if profile.is_dir() and re.fullmatch(r"[a-f0-9]{32}", profile.name):
                for choice in ("edge", "chrome"):
                    try:
                        executable = browser_executable(choice)
                    except DesktopError:
                        continue
                    blockers.extend((pid, executable.name) for pid in profile_processes(
                        executable, profile,
                    ))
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


def uninstall_previous(base, programs, *, clean_shortcuts=True):
    folders = [path for path in programs.iterdir()
               if path.is_dir() and re.fullmatch(r"1\.2\.0-.*", path.name)]
    for folder in folders:
        bootstrap.plain_path(folder.absolute())
        if any(path.is_symlink() or path.is_junction() for path in folder.rglob("*")):
            raise DesktopError("LEGACY_LINK_FOUND", "Enlaces inesperados; no se desinstalo.")
        if any(folder.rglob("PG_VERSION")):
            raise DesktopError("LEGACY_DATA_FOUND", "Datos en binarios; no se desinstalo.")
        if folder.exists():
            if any(folder.rglob("PG_VERSION")):
                raise DesktopError("LEGACY_DATA_FOUND", "Datos en carpeta legada; no se elimino.")
            shutil.rmtree(folder)
    if not clean_shortcuts:
        return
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


def maintenance_step(stage, action):
    try:
        return action()
    except Exception as error:
        error.stage = stage
        raise


def check_disk_budget(programs, payload, *, cluster_bytes=0):
    manifest = bootstrap.bundle_manifest(payload)
    footprint = sum(item["bytes"] for item in manifest["files"].values())
    required = footprint * 3 + max(cluster_bytes * 3, 1024**3)
    if shutil.disk_usage(programs).free < required:
        raise DesktopError("DESKTOP_DISK_SPACE_REQUIRED",
                           "Espacio insuficiente para binarios, version, PostgreSQL y respaldos. "
                           "Se requieren " + str((required + 1024**2 - 1) // 1024**2)
                           + " MiB libres.")
    return required


def managed_cluster_size(base):
    state = Path(base) / "desktop-installation/state"
    metadata = state / "portable-postgres.json"
    if not metadata.is_file():
        return 0
    bootstrap.plain_path(metadata.absolute())
    values = json.loads(metadata.read_text())
    data = bootstrap.plain_path(Path(values["data_directory"]).absolute())
    if data == state or not data.is_relative_to(state):
        raise DesktopError("PG_IDENTITY_REJECTED", "PGDATA no pertenece al estado gestionado.")
    total, pending = 0, [data]
    while pending:
        directory = pending.pop()
        with os.scandir(directory) as entries:
            for entry in entries:
                path = Path(entry.path)
                if entry.is_symlink() or path.is_junction():
                    raise DesktopError("PG_IDENTITY_REJECTED", "Enlace inesperado en PGDATA.")
                if entry.is_dir(follow_symlinks=False):
                    pending.append(path)
                else:
                    total += entry.stat(follow_symlinks=False).st_size
    return total


def remove_obsolete_binary_files(programs, payload):
    programs = bootstrap.plain_path(Path(programs).absolute())
    if not (programs / "offline-manifest.json").is_file():
        return []
    previous = bootstrap.verify_bundle(programs)
    following = bootstrap.bundle_manifest(payload)
    obsolete = set(previous["files"]) - set(following["files"])
    selected = []
    for name in sorted(obsolete):
        relative = bootstrap.relative_path(name)
        if relative.parts[0] not in {"python", "desktop", "delivery"}:
            continue
        if any(part.lower() in {"state", "postgres-data", "postmaster.pid", "pg_version"}
               for part in relative.parts):
            raise DesktopError("DESKTOP_OBSOLETE_DATA_REJECTED", "Datos inesperados en binarios.")
        path = bootstrap.plain_path(programs / name)
        if bootstrap.digest(path) != previous["files"][name]["sha256"]:
            raise DesktopError("DESKTOP_OBSOLETE_CHANGED", "El archivo anterior cambio.")
        selected.append(path)
    for path in selected:
        path.unlink()
    return [str(path.relative_to(programs)) for path in selected]


def maintenance_failure(error):
    messages = {
        "DESKTOP_PRIVATE_DIRECTORY_REJECTED": "La ACL privada o el propietario no son validos.",
        "DESKTOP_PATH_REJECTED": "Ruta no absoluta o con enlaces; no se reemplazo la instalacion.",
        "DESKTOP_REPOSITORY_REJECTED": "La ruta de instalacion esta dentro de un repositorio.",
    }
    code = getattr(error, "code", None)
    if code is None:
        code = str(error) if str(error) in messages else "INSTALLER_MAINTENANCE_FAILED"
    detail = (error.message if isinstance(error, DesktopError) else messages.get(
        code, "Fallo " + type(error).__name__ + "; conserva los datos y revisa esta etapa.",
    ))
    return getattr(error, "stage", "ARGUMENTS") + ":" + code + ": " + detail


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "stop-running", "uninstall"])
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--payload", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--profile-root", type=Path)
    parser.add_argument("--isolated-profile", action="store_true")
    arguments = parser.parse_args()
    if arguments.profile_root is not None:
        os.environ["LOCALAPPDATA"] = str(bootstrap.plain_path(arguments.profile_root.absolute()))
    base = Path(os.environ["LOCALAPPDATA"]) / "OCOTE"
    programs = Path(os.environ["LOCALAPPDATA"]) / "Programs/OCOTE Desktop"
    bootstrap.normal_directory(base)
    bootstrap.normal_directory(programs)
    if arguments.action == "prepare":
        maintenance_step("PROFILE_ACL", lambda: bootstrap.normalize_profile(base))
    support = None
    if arguments.payload is not None:
        payload = bootstrap.plain_path(arguments.payload.absolute())
        support = maintenance_step("NEW_PACKAGE_VERIFY", lambda: bootstrap.prepare_release(
            payload / "delivery/release.zip", payload / "delivery/release.zip.sig",
            payload / "delivery/public.pem", payload / "support",
        ))
        sys.path.insert(0, str(support / "backend"))
    if arguments.action == "prepare":
        from managed_update import guided_upgrade, pending_reopening

        resume = pending_reopening(base)
        if resume is not None:
            import tkinter as tk

            root = tk.Tk()
            root.withdraw()
            try:
                guided_upgrade(root, resume)
            finally:
                root.destroy()
    maintenance_step("STOP_PROCESSES", lambda: stop_running(base, programs, support))
    if arguments.action == "prepare":
        maintenance_step("PREVIOUS_BINDING", lambda: preserve_binding(base, arguments.payload))
        if arguments.payload is not None:
            maintenance_step("DISK_BUDGET", lambda: check_disk_budget(
                programs, arguments.payload, cluster_bytes=managed_cluster_size(base),
            ))
            maintenance_step("OBSOLETE_BINARIES", lambda: remove_obsolete_binary_files(
                programs, arguments.payload,
            ))
        maintenance_step("LEGACY_BINARIES", lambda: uninstall_previous(
            base, programs, clean_shortcuts=not arguments.isolated_profile,
        ))
        if arguments.clean:
            print("Respaldo de instalacion limpia:", maintenance_step(
                "CLEAN_PROFILE_BACKUP", lambda: clean_profile(base),
            ))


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
        message = maintenance_failure(error)
        print(message)
        write_report(message)
        raise SystemExit(1) from None