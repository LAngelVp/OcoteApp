import ctypes
import hashlib
import json
import math
import os
import queue
import secrets
import socket
import ssl
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
from uuid import uuid4

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
LIFECYCLE_STATES = frozenset({"STARTING", "RUNNING", "CLOSING", "STOPPED", "STOP_PENDING"})
LOCAL_FIELDS = frozenset(
    {
        "release_directory",
        "python_executable",
        "state_directory",
        "artifact",
        "signature",
        "public_key",
        "ca_file",
        "tls_certificate",
        "tls_key",
    }
)


class DesktopError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code, self.message = code, message


@dataclass(frozen=True)
class Configuration:
    mode: str
    url: str
    browser: str = "auto"
    startup_timeout: int = 120
    local: dict | None = None

    @classmethod
    def parse(cls, values):
        if not isinstance(values, dict) or set(values) - {
            "mode",
            "url",
            "browser",
            "startup_timeout",
            "local",
        }:
            raise DesktopError("CONFIG_INVALID", "La configuracion contiene campos no permitidos.")
        mode, url = values.get("mode"), values.get("url")
        if mode not in {"local", "remote"} or not isinstance(url, str):
            raise DesktopError(
                "CONFIG_INVALID", "Selecciona Local o Servidor y una direccion HTTPS."
            )
        try:
            parsed = urlsplit(url)
            port = parsed.port if parsed.port is not None else 443
            valid = (
                parsed.scheme == "https"
                and parsed.hostname
                and not parsed.username
                and not parsed.password
                and not parsed.query
                and not parsed.fragment
                and not any(ord(character) < 33 for character in url)
                and 1 <= port <= 65535
            )
        except ValueError:
            valid = False
        if not valid:
            raise DesktopError(
                "URL_REJECTED", "La direccion debe ser HTTPS, sin claves ni parametros."
            )
        browser = values.get("browser", "auto")
        timeout = values.get("startup_timeout", 120)
        if (
            browser not in {"auto", "edge", "chrome"}
            or type(timeout) is not int
            or not 10 <= timeout <= 600
        ):
            raise DesktopError("CONFIG_INVALID", "Navegador o tiempo de espera no valido.")
        local = values.get("local")
        if mode == "local":
            if parsed.hostname != "localhost" or parsed.path not in {"", "/", "/login"}:
                raise DesktopError(
                    "LOCAL_ORIGIN_REJECTED",
                    "El modo Local requiere https://localhost y el puerto aprobado.",
                )
            if not isinstance(local, dict) or set(local) != LOCAL_FIELDS:
                raise DesktopError(
                    "PACKAGE_REQUIRED", "Falta configurar el paquete firmado y su estado sellado."
                )
            if any(
                not isinstance(value, str) or not Path(value).is_absolute()
                for value in local.values()
            ):
                raise DesktopError(
                    "CONFIG_INVALID", "Selecciona rutas absolutas para la instalacion local."
                )
            if Path(local["python_executable"]).name.lower() not in {"python.exe", "pythonw.exe"}:
                raise DesktopError(
                    "PYTHON_REJECTED", "Selecciona el Python 3.13.12 del entorno aprobado de OCOTE."
                )
        elif local is not None:
            raise DesktopError(
                "CONFIG_INVALID", "El modo Servidor no admite procesos ni configuracion local."
            )
        return cls(mode, url.rstrip("/"), browser, timeout, local)

    def document(self):
        result = {
            "mode": self.mode,
            "url": self.url,
            "browser": self.browser,
            "startup_timeout": self.startup_timeout,
        }
        if self.local is not None:
            result["local"] = self.local
        return result

    @property
    def origin(self):
        parsed = urlsplit(self.url)
        return f"https://{parsed.netloc}"

    @property
    def port(self):
        return urlsplit(self.url).port or 443


def load_config(path):
    try:
        if path.is_symlink() or path.is_junction() or path.stat().st_size > 32768:
            raise ValueError()
        return Configuration.parse(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        raise DesktopError(
            "CONFIG_UNREADABLE", "No se pudo leer la configuracion local de escritorio."
        ) from None


def runtime_environment():
    values = {
        name: value
        for name, value in os.environ.items()
        if not name.upper().startswith(("PG", "PYTHON"))
    }
    values["PYTHONDONTWRITEBYTECODE"] = "1"
    return values


class AuxiliaryJob:
    def __init__(self):
        from ctypes import wintypes

        self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        pointer = ctypes.c_void_p
        self.kernel.CreateJobObjectW.argtypes = [pointer, wintypes.LPCWSTR]
        self.kernel.CreateJobObjectW.restype = pointer
        self.kernel.CloseHandle.argtypes = [pointer]
        self.kernel.SetInformationJobObject.argtypes = [
            pointer, ctypes.c_int, pointer, wintypes.DWORD,
        ]
        self.kernel.AssignProcessToJobObject.argtypes = [pointer, pointer]
        self.kernel.QueryInformationJobObject.argtypes = [pointer, ctypes.c_int, pointer,
                                                        wintypes.DWORD, pointer]
        self.handle = self.kernel.CreateJobObjectW(None, None)
        limits = ctypes.create_string_buffer(144)
        struct.pack_into("<I", limits, 16, 0x2000)
        if not self.handle or not self.kernel.SetInformationJobObject(self.handle, 9, limits, 144):
            self.close()
            raise DesktopError("DESKTOP_AUX_JOB_REJECTED", "No se pudo aislar el navegador propio.")

    def assign(self, process):
        if not self.kernel.AssignProcessToJobObject(self.handle, int(process._handle)):
            raise DesktopError("DESKTOP_AUX_JOB_REJECTED", "El navegador no quedo aislado.")
        native = ctypes.WinDLL("ntdll")
        native.NtResumeProcess.argtypes = [ctypes.c_void_p]
        if native.NtResumeProcess(int(process._handle)):
            raise DesktopError("DESKTOP_AUX_JOB_REJECTED",
                               "No se pudo iniciar el navegador aislado.")

    def active(self):
        accounting = ctypes.create_string_buffer(48)
        if not self.kernel.QueryInformationJobObject(self.handle, 1, accounting, 48, None):
            raise DesktopError("DESKTOP_AUX_JOB_REJECTED",
                               "No se pudo confirmar cierre del navegador.")
        return struct.unpack_from("<I", accounting, 40)[0]

    def close(self):
        if self.handle:
            self.kernel.CloseHandle(self.handle)
            self.handle = None


def silent_process(arguments, *, auxiliary_profile=None, **options):
    job = None
    if auxiliary_profile is not None:
        from bootstrap import plain_path

        profile = plain_path(Path(auxiliary_profile).absolute())
        allowed = Path(os.environ["LOCALAPPDATA"]) / "OCOTE/desktop/browser-profile"
        if (Path(arguments[0]).name.lower() not in {"chrome.exe", "msedge.exe"}
                or profile.parent != allowed or len(profile.name) != 32
                or any(char not in "0123456789abcdef" for char in profile.name)
                or "--user-data-dir=" + str(profile) not in arguments):
            raise DesktopError("DESKTOP_AUX_JOB_FORBIDDEN", "Solo el navegador propio admite Job.")
        job = AuxiliaryJob()
    try:
        process = subprocess.Popen(
            arguments, creationflags=NO_WINDOW | (4 if job is not None else 0),
            shell=False, env=runtime_environment(), **options
        )
    except Exception:
        if job is not None:
            job.close()
        raise
    if job is not None:
        try:
            job.assign(process)
        except Exception:
            process.terminate()
            process.wait(timeout=5)
            job.close()
            raise
        process.desktop_job = job
    return process


def native_port_open(port):
    from ctypes import wintypes

    api = ctypes.WinDLL("iphlpapi", use_last_error=True)
    api.GetExtendedTcpTable.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD), wintypes.BOOL,
        wintypes.ULONG, ctypes.c_int, wintypes.ULONG,
    ]
    api.GetExtendedTcpTable.restype = wintypes.DWORD
    for family, stride, position in ((socket.AF_INET, 24, 8), (socket.AF_INET6, 56, 20)):
        size = wintypes.DWORD()
        status = api.GetExtendedTcpTable(None, ctypes.byref(size), False, family, 3, 0)
        if status not in {0, 122} or size.value < 4:
            raise OSError("TCP_TABLE_UNAVAILABLE")
        buffer = ctypes.create_string_buffer(size.value)
        if api.GetExtendedTcpTable(buffer, ctypes.byref(size), False, family, 3, 0):
            raise OSError("TCP_TABLE_CHANGED")
        rows = struct.unpack_from("<I", buffer.raw)[0]
        if 4 + rows * stride > len(buffer):
            raise OSError("TCP_TABLE_INVALID")
        for row in range(rows):
            encoded = struct.unpack_from("<I", buffer.raw, 4 + row * stride + position)[0]
            if socket.ntohs(encoded & 0xffff) == port:
                return True
    return False


def port_open(port):
    if os.name == "nt":
        try:
            return native_port_open(port)
        except OSError:
            pass
    for host in ("127.0.0.1", "::1"):
        try:
            with socket.create_connection((host, port), timeout=1):
                return True
        except OSError:
            continue
    return False


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_arguments, **_options):
        return None


def live_health(config):
    if config.mode != "local":
        raise DesktopError("LOCAL_CHECK_ONLY", "La comprobacion local no aplica al modo Servidor.")
    try:
        context = ssl.create_default_context(cafile=config.local["ca_file"])
        opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({}),
            NoRedirect(),
            urllib.request.HTTPSHandler(context=context),
        )
        with opener.open(config.origin + "/api/v1/health/live", timeout=2) as response:
            return response.status == 200 and json.loads(response.read(4096)) == {"status": "alive"}
    except (OSError, ValueError, urllib.error.URLError):
        return False


class Lifecycle:
    transitions = {
        "STARTING": {"RUNNING", "CLOSING", "STOP_PENDING"},
        "RUNNING": {"CLOSING"},
        "CLOSING": {"STOPPED", "STOP_PENDING"},
        "STOP_PENDING": {"CLOSING"},
        "STOPPED": set(),
    }

    def __init__(self):
        self.state = "STARTING"

    def transition(self, state):
        if state != self.state and state not in self.transitions[self.state]:
            raise DesktopError(
                "LIFECYCLE_REJECTED", "La operacion no coincide con el estado de OCOTE."
            )
        self.state = state


class RuntimeSession:
    def __init__(self, config, config_path, log_path, *, cancelled=None, started=None):
        self.config, self.config_path, self.log_path = config, config_path, log_path
        self.cancelled = cancelled if cancelled is not None else threading.Event()
        self.started = started if started is not None else time.monotonic()
        self.process = None
        self.log = None
        self.messages = []
        self.failure = None
        self.ready = threading.Event()
        self.lifecycle = Lifecycle()
        self.stop_requested = False
        self.progress = "starting"
        self.reader = None
        self.allow_maintenance = False
        self.startup_stage = "RUNTIME_START"
        self.startup_code = None
        self.close_timings = {}
        self.setup_code = None
        self.setup_expires_at = None
        self.setup_mode = False
        self.setup_generation = 0
        self.setup_renewal_pending = False
        self.setup_notice = ""
        self.control_lock = threading.RLock()

    @property
    def entry_url(self):
        return (
            self.config.origin + "/instalacion"
            if self.setup_mode or self.setup_code
            else self.config.origin + "/login" if self.config.mode == "local" else self.config.url
        )

    @property
    def state(self):
        return self.lifecycle.state

    @property
    def closed(self):
        return self.state == "STOPPED"

    def command(self, check=False):
        command = [
            self.config.local["python_executable"],
            "-I",
            "-B",
            str(Path(__file__).with_name("runtime_host.py")),
            "--config",
            str(self.config_path),
            "--verification-cache",
            str(self.config_path.absolute().parent / "desktop/verification"),
        ]
        return command + (["--check-running"] if check else []) + (
            ["--maintenance-runtime"] if self.allow_maintenance else []
        )

    def start(self, *, allow_maintenance=False):
        if self.cancelled.is_set():
            raise DesktopError("START_CANCELLED", "El inicio fue cancelado.")
        if self.config.mode == "remote":
            self.lifecycle.transition("RUNNING")
            return "remote"
        from bootstrap import installation_state

        self.allow_maintenance = allow_maintenance
        try:
            state = Path(self.config.local["state_directory"])
            installation_state(state, allow_maintenance=allow_maintenance)
        except (ValueError, OSError):
            raise DesktopError(
                "DESKTOP_RECOVERY_REQUIRED",
                "El estado es parcial o esta en mantenimiento. Requiere recuperacion aprobada.",
            ) from None
        if port_open(self.config.port):
            raise DesktopError(
                "PORT_OCCUPIED",
                "El puerto " + str(self.config.port) + " esta ocupado por otro servidor. "
                "No se abrio el navegador ni se detuvo ese proceso. "
                "Cierra la instancia anterior mediante su cierre seguro; no borres state.",
            )
        local = self.config.local
        if any(not Path(local[name]).exists() for name in LOCAL_FIELDS - {"state_directory"}):
            raise DesktopError(
                "PACKAGE_REQUIRED",
                "Falta instalar el paquete, Python, un certificado o el estado sellado de OCOTE.",
            )
        from bootstrap import rotate_technical_log

        rotate_technical_log(self.log_path)
        self.log = self.log_path.open("a", encoding="utf-8")
        with self.control_lock:
            if self.stop_requested or self.closed or self.cancelled.is_set():
                self.log.close()
                raise DesktopError("START_CANCELLED", "El inicio fue cancelado.")
            from bootstrap import startup_log

            startup_log("HOST_SPAWN", self.started, path=self.log_path)
            self.process = silent_process(
                self.command(),
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=self.log,
                text=True,
                bufsize=1,
                cwd=Path(local["release_directory"]) / "backend",
            )
        self.reader = threading.Thread(target=self._read, daemon=True)
        self.reader.start()
        deadline = time.monotonic() + self.config.startup_timeout
        while time.monotonic() < deadline:
            if self.stop_requested or self.cancelled.is_set():
                raise DesktopError("START_CANCELLED", "El inicio fue cancelado.")
            if self.failure is not None:
                raise self.failure
            if self.ready.wait(0.1):
                if self.stop_requested:
                    raise DesktopError("START_CANCELLED", "El inicio fue cancelado.")
                if self.failure is not None:
                    raise self.failure
                self.lifecycle.transition("RUNNING")
                return "started"
            if self.process.poll() is not None:
                if self.reader is not None:
                    self.reader.join(timeout=0.5)
                if self.failure is not None:
                    raise self.failure
                raise DesktopError(
                    "RUNTIME_FAILED",
                    "OCOTE no pudo arrancar o verificar su identidad. "
                    "Revisa la instalacion y el log privado.",
                )
        raise DesktopError(
            "START_TIMEOUT",
            "OCOTE no quedo listo dentro del tiempo configurado ("
            + self.startup_stage + (":" + self.startup_code if self.startup_code else "")
            + "). Se solicito su cierre seguro.",
        )

    def _read(self):
        for line in self.process.stdout:
            try:
                message = json.loads(line)
            except ValueError:
                continue
            self.messages.append(message.get("event", "unknown"))
            if message.get("event") == "startup" and message.get("stage") in {
                "APP_MANIFEST", "RUNTIME_IMPORTS", "STATE_CLASSIFICATION", "RUNTIME_BUILD",
                "HTTP_START", "TLS_VERIFY", "HEALTH_READY", "READY",
            }:
                self.startup_stage = message["stage"]
                code = message.get("code")
                self.startup_code = code if isinstance(code, str) and code in {
                    "HEALTH_AUTH_REJECTED", "HEALTH_READY_UNAVAILABLE", "HEALTH_HTTP_REJECTED",
                    "TLS_VERIFY_FAILED", "TLS_HANDSHAKE_FAILED", "TLS_CA_MISSING",
                    "HEALTH_RESPONSE_INVALID", "HEALTH_CONNECTION_PENDING",
                    "HEALTH_LIVE_REJECTED", "HEALTH_READY_REJECTED",
                    "RUNTIME_INSTANCE_MISMATCH", "RUNTIME_MANIFEST_MISMATCH",
                    "TLS_PROFILE_REJECTED", "TLS_LEGACY_LOCAL",
                } else None
                diagnostic = {"stage": self.startup_stage, "code": self.startup_code}
                elapsed = message.get("elapsed_ms")
                if (isinstance(elapsed, (int, float)) and not isinstance(elapsed, bool)
                        and math.isfinite(elapsed) and elapsed >= 0):
                    diagnostic["elapsed_ms"] = elapsed
                if self.log is not None and not self.log.closed:
                    self.log.write("DESKTOP_START:" + json.dumps(diagnostic) + "\n")
                    self.log.flush()
            if message.get("event") == "error":
                code = message.get("code", "RUNTIME_FAILED")
                if not isinstance(code, str) or not code.replace("_", "").isalnum():
                    code = "RUNTIME_FAILED"
                self.failure = DesktopError(
                    code,
                    "El runtime rechazo el arranque ("
                    + code
                    + "). Revisa el log privado y la instalacion firmada.",
                )
                self.failure.stage = message.get("stage", "RUNTIME_START")
                if self.log is not None:
                    stage = message.get("stage", "RUNTIME_START")
                    if stage not in {
                        "APP_MANIFEST", "RUNTIME_INVENTORY", "STATE_CLASSIFICATION", "TLS_VERIFY",
                        "CONFIG_INVALID", "PRIVATE_DATA_ACL", "RUNTIME_START", "HEALTH_READY",
                    }:
                        stage = "RUNTIME_START"
                    self.log.write("DESKTOP_UNAVAILABLE:" + stage + ":" + code + "\n")
                    self.log.flush()
            if message.get("event") == "ready":
                self.ready.set()
            if message.get("event") == "setup_ready":
                code = message.get("code")
                if isinstance(code, str) and 32 <= len(code) <= 128:
                    with self.control_lock:
                        self.setup_code = code
                        self.setup_expires_at = message.get("expires_at")
                        self.setup_mode = True
                        self.setup_generation += 1
                        self.setup_renewal_pending = False
                        self.setup_notice = ""
                    self.ready.set()
            if message.get("event") == "setup_sealed":
                with self.control_lock:
                    self.setup_mode = False
                    self.setup_code = None
                    self.setup_renewal_pending = False
                    self.setup_notice = "Instalacion sellada; no se puede generar otro codigo."
            if message.get("event") == "setup_renewal_rejected":
                with self.control_lock:
                    self.setup_renewal_pending = False
                    self.setup_notice = (
                        "Instalacion ocupada; espera y reintenta."
                        if message.get("code") == "SETUP_BUSY"
                        else "Renovacion bloqueada; se requiere recuperacion de la instalacion."
                    )
            if message.get("event") == "lifecycle" and message.get("phase") in {
                "server_stopping",
                "http_forced",
                "http_stopped",
                "db_disposing",
                "db_disposed",
                "postgres_stopping",
                "complete",
                "stop_pending",
            }:
                self.progress = message["phase"]
                diagnostic = {"phase": self.progress}
                for name in ("http_stop_ms", "db_dispose_ms", "pg_stop_ms"):
                    value = message.get(name)
                    if (isinstance(value, (int, float)) and not isinstance(value, bool)
                            and math.isfinite(value) and value >= 0):
                        diagnostic[name] = value
                        self.close_timings[name] = value
                if message.get("timeout_stage") in {"http_stop", "db_dispose", "pg_stop"}:
                    diagnostic["timeout_stage"] = message["timeout_stage"]
                if self.log is not None and not self.log.closed:
                    self.log.write(json.dumps(diagnostic) + "\n")
                    self.log.flush()

    def can_renew_pairing(self):
        return (
            self.setup_mode and not self.setup_renewal_pending and self.state == "RUNNING"
            and not any((Path(self.config.local["state_directory"]) / name).exists() for name in (
                "installing.json", "sealed.json", "local-failure.json", "maintenance.json",
            ))
        )

    def renew_pairing(self):
        with self.control_lock:
            if (
                not self.can_renew_pairing() or self.process is None
                or self.process.poll() is not None
            ):
                raise DesktopError("SETUP_RENEWAL_REJECTED", "No se puede renovar en este estado.")
            self.process.stdin.write("RENEW_SETUP\n")
            self.process.stdin.flush()
            self.setup_renewal_pending = True
            self.setup_notice = "Generando codigo nuevo..."

    def close(self):
        if self.closed:
            return
        with self.control_lock:
            first_stop = not self.stop_requested
            self.stop_requested = True
            self.cancelled.set()
        self.lifecycle.transition("CLOSING")
        try:
            if self.process is not None:
                if self.process.poll() is None:
                    if first_stop:
                        try:
                            self.process.stdin.write("STOP\n")
                            self.process.stdin.flush()
                            self.process.stdin.close()
                        except (OSError, ValueError):
                            pass
                    try:
                        self.process.wait(timeout=30)
                    except subprocess.TimeoutExpired:
                        if self.log is not None and not self.log.closed:
                            self.log.write(json.dumps({
                                "phase": "stop_pending", "timeout_stage": self.progress,
                                **self.close_timings,
                            }) + "\n")
                            self.log.flush()
                        raise DesktopError(
                            "STOP_PENDING",
                            "El cierre sigue pendiente en " + self.progress
                            + ". No se forzo PostgreSQL "
                            "ni se borro su PID; contacta a soporte.",
                        ) from None
                if self.reader is not None:
                    self.reader.join(timeout=2)
                if self.process.returncode:
                    raise DesktopError(
                        "STOP_FAILED",
                        "El proceso termino con un error. "
                        "Revisa el log privado antes de volver a iniciar.",
                    )
            self.lifecycle.transition("STOPPED")
        except (DesktopError, OSError):
            self.lifecycle.transition("STOP_PENDING")
            raise
        finally:
            if self.closed and self.log is not None:
                self.log.close()


def private_directory(directory):
    from bootstrap import normal_directory, normalize_private

    normal_directory(directory)
    normalize_private(directory)


def save_config(config, path, private):
    temporary = private / (uuid4().hex + ".json")
    try:
        with temporary.open("x", encoding="utf-8") as stream:
            json.dump(config.document(), stream, ensure_ascii=True, indent=2)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def browser_executable(choice):
    import winreg

    names = (
        ["msedge.exe", "chrome.exe"]
        if choice == "auto"
        else ["msedge.exe" if choice == "edge" else "chrome.exe"]
    )
    for name in names:
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            for view in (winreg.KEY_WOW64_64KEY, winreg.KEY_WOW64_32KEY):
                try:
                    with winreg.OpenKey(
                        hive,
                        "SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\" + name,
                        0,
                        winreg.KEY_READ | view,
                    ) as key:
                        path = Path(winreg.QueryValue(key, None).strip('"'))
                    if (
                        path.is_absolute()
                        and path.is_file()
                        and path.name.lower() == name
                        and not path.is_symlink()
                        and not path.is_junction()
                    ):
                        return path
                except OSError:
                    continue
    raise DesktopError(
        "BROWSER_REQUIRED", "No se encontro Edge o Chrome instalado y registrado para Windows."
    )


def browser_owns_window(pid, executable, profile):
    from ctypes import wintypes

    pointer = ctypes.c_void_p
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    native = ctypes.WinDLL("ntdll")
    shell = ctypes.WinDLL("shell32")
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = pointer
    kernel.CloseHandle.argtypes = [pointer]
    kernel.QueryFullProcessImageNameW.argtypes = [pointer, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    native.NtQueryInformationProcess.argtypes = [pointer, ctypes.c_int, pointer, wintypes.ULONG,
                                               ctypes.POINTER(wintypes.ULONG)]
    native.NtQueryInformationProcess.restype = ctypes.c_long
    shell.CommandLineToArgvW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_int)]
    shell.CommandLineToArgvW.restype = ctypes.POINTER(wintypes.LPWSTR)
    kernel.LocalFree.argtypes = [pointer]
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        return False

    class UnicodeString(ctypes.Structure):
        _fields_ = [("length", wintypes.USHORT), ("maximum", wintypes.USHORT), ("buffer", pointer)]

    try:
        image, size = ctypes.create_unicode_buffer(32768), wintypes.DWORD(32768)
        if not kernel.QueryFullProcessImageNameW(handle, 0, image, ctypes.byref(size)):
            return False
        if Path(image.value).resolve() != Path(executable).resolve():
            return False
        length = wintypes.ULONG()
        native.NtQueryInformationProcess(handle, 60, None, 0, ctypes.byref(length))
        if not ctypes.sizeof(UnicodeString) <= length.value <= 1048576:
            return False
        buffer = ctypes.create_string_buffer(length.value)
        if native.NtQueryInformationProcess(handle, 60, buffer, length.value, None):
            return False
        command = UnicodeString.from_buffer(buffer)
        if (not command.buffer or command.length % 2
                or not ctypes.addressof(buffer) <= command.buffer
                or command.buffer + command.length > ctypes.addressof(buffer) + len(buffer)):
            return False
        count = ctypes.c_int()
        arguments = shell.CommandLineToArgvW(
            ctypes.wstring_at(command.buffer, command.length // 2), ctypes.byref(count)
        )
        if not arguments:
            return False
        try:
            values = [arguments[index] for index in range(count.value)]
            for index, value in enumerate(values):
                if value.startswith("--user-data-dir="):
                    return Path(value.split("=", 1)[1]).resolve() == Path(profile).resolve()
                if value == "--user-data-dir" and index + 1 < len(values):
                    return Path(values[index + 1]).resolve() == Path(profile).resolve()
            return False
        finally:
            kernel.LocalFree(ctypes.cast(arguments, pointer))
    finally:
        kernel.CloseHandle(handle)


def app_window(pid, focus=False, close=False, *, executable=None, profile=None):
    from ctypes import wintypes

    user = ctypes.WinDLL("user32", use_last_error=True)
    user.IsWindowVisible.argtypes = [wintypes.HWND]
    user.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    user.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    user.SetForegroundWindow.argtypes = [wintypes.HWND]
    user.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    found = []

    def visit(window, _parameter):
        owner = wintypes.DWORD()
        user.GetWindowThreadProcessId(window, ctypes.byref(owner))
        kind = ctypes.create_unicode_buffer(256)
        user.GetClassNameW(window, kind, len(kind))
        if (
            user.IsWindowVisible(window)
            and kind.value == "Chrome_WidgetWin_1"
            and (
                browser_owns_window(owner.value, executable, profile)
                if profile is not None else owner.value == pid
            )
        ):
            found.append(window)
        return True

    callback = callback_type(visit)
    user.EnumWindows.argtypes = [callback_type, wintypes.LPARAM]
    user.EnumWindows(callback, 0)
    if found and focus:
        user.ShowWindow(found[0], 9)
        user.SetForegroundWindow(found[0])
    if close:
        for window in found:
            user.PostMessageW(window, 0x0010, 0, 0)
    return bool(found)


class BrowserSession:
    def __init__(self, process, executable, profile):
        self.process, self.executable, self.profile = process, executable, profile
        self.pid = process.pid

    def visible(self, *, focus=False, close=False):
        return app_window(
            self.pid, focus=focus, close=close, executable=self.executable, profile=self.profile
        )

    def active(self):
        job = vars(self.process).get("desktop_job")
        if job is not None:
            return job.active()
        return bool(profile_processes(self.executable, self.profile))


def profile_processes(executable, profile):
    from ctypes import wintypes

    class Entry(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("usage", wintypes.DWORD),
                    ("pid", wintypes.DWORD), ("heap", ctypes.c_size_t),
                    ("module", wintypes.DWORD), ("threads", wintypes.DWORD),
                    ("parent", wintypes.DWORD), ("priority", wintypes.LONG),
                    ("flags", wintypes.DWORD), ("name", wintypes.WCHAR * 260)]

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    kernel.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
    kernel.Process32FirstW.argtypes = [ctypes.c_void_p, ctypes.POINTER(Entry)]
    kernel.Process32NextW.argtypes = [ctypes.c_void_p, ctypes.POINTER(Entry)]
    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
    snapshot = kernel.CreateToolhelp32Snapshot(2, 0)
    if snapshot in {None, ctypes.c_void_p(-1).value}:
        raise DesktopError("DESKTOP_BROWSER_PROCESS_UNAVAILABLE", "No se verificaron procesos.")
    result = []
    try:
        entry = Entry(size=ctypes.sizeof(Entry))
        available = kernel.Process32FirstW(snapshot, ctypes.byref(entry))
        while available:
            if (entry.name.lower() == Path(executable).name.lower()
                    and browser_owns_window(entry.pid, executable, profile)):
                result.append(entry.pid)
            available = kernel.Process32NextW(snapshot, ctypes.byref(entry))
    finally:
        kernel.CloseHandle(snapshot)
    return result


def close_browser(process):
    if isinstance(process, BrowserSession):
        process.visible(close=True)
        deadline = time.monotonic() + 10
        waiting = threading.Event()
        while process.visible() or process.active():
            if time.monotonic() >= deadline:
                raise DesktopError("BROWSER_CLOSE_PENDING", "La ventana propia sigue cerrando.")
            waiting.wait(0.1)
        job = vars(process.process).get("desktop_job")
        if job is not None:
            job.close()
        close_profile(process.executable, process.profile)
        return
    if process is None or process.poll() is not None:
        return
    app_window(process.pid, close=True)
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        raise DesktopError(
            "BROWSER_CLOSE_PENDING",
            "La ventana sigue cerrando. No se forzo el navegador; cierra sus dialogos y reintenta.",
        ) from None


def close_profile(executable, profile):
    import shutil

    from bootstrap import atomic_json, plain_path, private_directory

    profile = Path(profile).absolute()
    private = Path(os.environ["LOCALAPPDATA"]) / "OCOTE/desktop"
    if (profile.parent != private / "browser-profile" or len(profile.name) != 32
            or any(char not in "0123456789abcdef" for char in profile.name)):
        return
    plain_path(profile)
    if profile_processes(executable, profile):
        raise DesktopError("DESKTOP_BROWSER_CLOSE_PENDING", "El perfil sigue en uso.")
    receipts = private_directory(private / "closed-browser-profiles")
    receipt = receipts / (profile.name + ".json")
    atomic_json(receipt, {"format": "ocote-closed-browser-profile-v1",
                         "profile": str(profile), "executable": str(executable)})
    if profile.exists():
        for entry in profile.rglob("*"):
            plain_path(entry)
        try:
            shutil.rmtree(profile)
        except PermissionError:
            return
    receipt.unlink(missing_ok=True)


def clean_closed_profiles(private):
    receipts = Path(private) / "closed-browser-profiles"
    if not receipts.is_dir():
        return
    from bootstrap import plain_path

    plain_path(receipts.absolute())
    for receipt in receipts.glob("*.json"):
        plain_path(receipt)
        if receipt.stat().st_size > 32768:
            continue
        value = json.loads(receipt.read_text())
        if (value.get("format") != "ocote-closed-browser-profile-v1"
                or Path(value.get("profile", "")).name != receipt.stem
                or Path(value.get("executable", "")).name.lower()
                not in {"chrome.exe", "msedge.exe"}):
            continue
        close_profile(value["executable"], value["profile"])


class PairingDialog:
    def __init__(self, root, session):
        import tkinter as tk
        from tkinter import ttk

        self.session = session
        self.window = tk.Toplevel(root)
        self.window.title("OCOTE - Emparejamiento")
        self.window.geometry("560x230")
        self.window.resizable(False, False)
        self.code = tk.StringVar()
        self.validity = tk.StringVar()
        self.notice = tk.StringVar()
        self.generation = -1
        self.closed = False
        self.window.protocol("WM_DELETE_WINDOW", self.window.withdraw)
        ttk.Label(self.window, text="Codigo de emparejamiento", font=("Segoe UI", 14)).pack(pady=12)
        self.entry = ttk.Entry(self.window, textvariable=self.code, state="readonly", width=54)
        self.entry.pack(padx=18, fill="x")
        ttk.Label(self.window, textvariable=self.validity).pack(pady=10)
        actions = ttk.Frame(self.window)
        actions.pack()
        ttk.Button(actions, text="Copiar c\u00f3digo", command=self.copy_code).pack(
            side="left", padx=5
        )
        self.renew_button = ttk.Button(
            actions, text="Generar nuevo c\u00f3digo", command=self.renew
        )
        self.renew_button.pack(side="left", padx=5)
        ttk.Label(self.window, textvariable=self.notice, wraplength=520).pack(pady=10)
        self.sync()

    def copy_code(self):
        if self.code.get():
            self.window.clipboard_clear()
            self.window.clipboard_append(self.code.get())
            self.notice.set("Copiado")

    def renew(self):
        try:
            self.session.renew_pairing()
        except (DesktopError, OSError, ValueError):
            self.notice.set("No se pudo renovar. Conserva el estado y solicita revision.")
        self.sync()

    def sync(self):
        if self.generation != self.session.setup_generation:
            self.generation = self.session.setup_generation
            self.code.set(self.session.setup_code or "")
            try:
                expiry = datetime.fromisoformat(self.session.setup_expires_at).astimezone()
                self.validity.set(
                    "Vigencia: 15 minutos. Expira a las " + expiry.strftime("%H:%M:%S")
                )
            except (TypeError, ValueError):
                self.validity.set("Vigencia: 15 minutos; comprueba la hora del servidor.")
            self.notice.set("")
        if not self.session.setup_mode:
            self.code.set("")
        if self.session.setup_notice:
            self.notice.set(self.session.setup_notice)
        self.renew_button.configure(
            state="normal" if self.session.can_renew_pairing() else "disabled"
        )

    def close(self):
        if self.closed:
            return
        self.closed = True
        try:
            if self.code.get() and self.window.clipboard_get() == self.code.get():
                self.window.clipboard_clear()
        except Exception:
            pass
        self.code.set("")
        self.window.destroy()


class SingleInstance:
    def __init__(self, path):
        self.path, self.handle, self.server = path, None, None
        self.requests = queue.SimpleQueue()
        self.token = secrets.token_hex(32)
        self.stopping = threading.Event()
        self.state_provider = lambda: "STARTING"
        self.remote_state = "STARTING"
        self.remote_visible = False
        self.recovering = False
        self.worker = None

    def acquire(self):
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_wchar_p]
        kernel.CreateMutexW.restype = ctypes.c_void_p
        name = (
            "Local\\OCOTE.Desktop."
            + hashlib.sha256(str(self.path.resolve()).lower().encode()).hexdigest()
        )
        ctypes.set_last_error(0)
        self.handle = kernel.CreateMutexW(None, False, name)
        error = ctypes.get_last_error()
        if not self.handle:
            raise DesktopError(
                "INSTANCE_LOCK_FAILED", "No se pudo reservar la instancia de escritorio."
            )
        if error == 183:
            kernel.CloseHandle.argtypes = [ctypes.c_void_p]
            kernel.CloseHandle(self.handle)
            self.handle = None
            try:
                self.focus_existing()
            except DesktopError:
                self.remote_state = "UNRESPONSIVE"
                self.remote_visible = False
            return False
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        self.server.bind(("127.0.0.1", 0))
        self.server.listen(4)
        self.server.settimeout(0.2)
        from bootstrap import atomic_json

        atomic_json(self.path, {"port": self.server.getsockname()[1], "token": self.token})
        self.worker = threading.Thread(target=self._serve, daemon=True)
        self.worker.start()
        return True

    def focus_existing(self, *, command="PROBE"):
        try:
            if (self.path.stat().st_size > 32768
                    or self.path.is_symlink() or self.path.is_junction()):
                raise ValueError()
            record = json.loads(self.path.read_text())
            if type(record["port"]) is not int or not 1 <= record["port"] <= 65535:
                raise ValueError()
            with socket.create_connection(("127.0.0.1", record["port"]), timeout=0.2) as connection:
                connection.settimeout(0.5)
                connection.sendall((record["token"] + " " + command + "\n").encode("ascii"))
                reply = bytearray()
                deadline = time.monotonic() + 0.5
                while len(reply) <= 512 and not reply.endswith(b"\n"):
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise ValueError()
                    connection.settimeout(min(0.5, remaining))
                    chunk = connection.recv(512 - len(reply) + 1)
                    if not chunk:
                        break
                    reply.extend(chunk)
                if len(reply) > 512:
                    raise ValueError()
                response = json.loads(reply)
                state = response["state"]
                if state not in LIFECYCLE_STATES:
                    raise ValueError()
                self.remote_state = state
                self.remote_visible = response.get("visible") is True
        except (OSError, ValueError, KeyError):
            raise DesktopError(
                "INSTANCE_BUSY",
                "OCOTE ya esta abierto o terminando de cerrar. "
                "Espera y vuelve a seleccionar su ventana.",
            ) from None

    def _serve(self):
        while not self.stopping.is_set():
            try:
                connection, _address = self.server.accept()
                with connection:
                    connection.settimeout(0.2)
                    value = connection.recv(256).decode("ascii").strip()
                    token, _, command = value.partition(" ")
                    if (secrets.compare_digest(token, self.token)
                            and command in {"", "STOP", "PROBE"}):
                        visible = False
                        if command == "PROBE":
                            acknowledged, answer = threading.Event(), []
                            self.requests.put((acknowledged, answer))
                            if acknowledged.wait(0.35):
                                visible = bool(answer and answer[0])
                        else:
                            self.requests.put("stop" if command == "STOP" else "focus")
                        state = self.state_provider()
                        state = state if state in LIFECYCLE_STATES else "STOP_PENDING"
                        connection.sendall((json.dumps({"state": state, "visible": visible})
                                            + "\n").encode("ascii"))
            except (OSError, UnicodeError):
                continue

    def close(self):
        self.stopping.set()
        if self.server is not None:
            self.server.close()
            if self.worker is not None:
                self.worker.join(timeout=1.5)
            self.path.unlink(missing_ok=True)
        if self.handle is not None:
            kernel = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel.CloseHandle.argtypes = [ctypes.c_void_p]
            kernel.CloseHandle(self.handle)
            self.handle = None


def service_instance(instance, focus, stop):
    while not instance.requests.empty():
        request = instance.requests.get()
        if isinstance(request, tuple):
            signal, answer = request
            try:
                answer.append(bool(focus()))
            finally:
                signal.set()
        elif request == "stop":
            stop()
        else:
            focus()


class ReopenWait:
    def __init__(self, instance, timeout=12, clock=time.monotonic):
        self.instance, self.clock = instance, clock
        self.deadline = clock() + timeout

    def check(self):
        if self.instance.acquire():
            return "acquired"
        if (self.instance.remote_state in {"STARTING", "RUNNING"}
                and self.instance.remote_visible is True):
            return "focused"
        if (self.instance.remote_state in {"UNRESPONSIVE", "STARTING", "RUNNING"}
                and not self.instance.recovering):
            raise DesktopError(
                "INSTANCE_UNRESPONSIVE",
                "La otra instancia no confirma una ventana visible. "
                "Se puede solicitar su cierre seguro por IPC; si no responde, "
                "requiere revision de soporte. No borres state ni postmaster.pid.",
            )
        if self.clock() >= self.deadline:
            raise DesktopError(
                "STOP_PENDING",
                "OCOTE sigue iniciando o cerrando de forma segura. "
                "No se inicio otra instancia ni se forzo ningun servicio. "
                "Espera o consulta el log privado.",
            )
        return "waiting"


def wait_for_instance(root, instance):
    import tkinter as tk
    from tkinter import messagebox, ttk

    waiter = ReopenWait(instance)
    try:
        result = waiter.check()
    except DesktopError as error:
        if error.code != "INSTANCE_UNRESPONSIVE":
            raise
        if not messagebox.askyesno(
            "OCOTE - Recuperacion segura",
            error.message + "\n\nSolicitar cierre seguro y reintentar?",
            parent=root,
        ):
            return False
        try:
            instance.focus_existing(command="STOP")
        except DesktopError:
            messagebox.showwarning("OCOTE - Recuperacion pendiente", error.message, parent=root)
            return False
        instance.recovering = True
        result = "waiting"
    if result != "waiting":
        return result == "acquired"
    window = tk.Toplevel(root)
    window.title("OCOTE")
    window.geometry("410x155")
    ttk.Label(window, text="Esperando a que termine el cierre de OCOTE...", wraplength=370).pack(
        padx=18, pady=(20, 12)
    )
    spinner = ttk.Progressbar(window, mode="indeterminate", length=345)
    spinner.pack(padx=18, pady=8)
    spinner.start(40)
    events = queue.SimpleQueue()
    cancelled = threading.Event()
    acquired = []
    complete = tk.BooleanVar(root, value=False)

    def run():
        while not cancelled.wait(0.25):
            try:
                state = waiter.check()
                if state != "waiting":
                    events.put((state, None))
                    return
            except DesktopError as error:
                events.put(("error", error))
                return

    def poll():
        if not window.winfo_exists():
            return
        if not events.empty():
            event, error = events.get()
            if event == "acquired":
                acquired.append(True)
            elif event == "error":
                messagebox.showwarning("OCOTE - Cierre pendiente", error.message, parent=window)
            if event != "acquired":
                window.destroy()
            complete.set(True)
            return
        window.after(100, poll)

    worker = threading.Thread(target=run, daemon=True)
    worker.start()
    window.after(100, poll)
    def cancel():
        cancelled.set()
        window.destroy()
        complete.set(True)

    window.protocol("WM_DELETE_WINDOW", cancel)
    try:
        root.wait_variable(complete)
    finally:
        cancelled.set()
        worker.join()
    if acquired:
        instance.waiting_window = window
    return bool(acquired)


def run_preflight(root, instance, splash, operation, *, cancelled=None):
    import tkinter as tk

    events = queue.SimpleQueue()
    cancelled = cancelled if cancelled is not None else threading.Event()
    done = tk.BooleanVar(root, value=False)
    result, failures = [], []

    def cancel():
        cancelled.set()
        instance.state_provider = lambda: "CLOSING"
        done.set(True)

    splash.protocol("WM_DELETE_WINDOW", cancel)

    def on_ui(action):
        signal, value, error = threading.Event(), [], []
        events.put(("ui", (action, signal, value, error)))
        while not signal.wait(0.1):
            if cancelled.is_set():
                raise DesktopError("START_CANCELLED", "Inicio cancelado; se conservaron los datos.")
        if error:
            raise error[0]
        return value[0]

    def prepare():
        try:
            from bootstrap import cancellable_inventory

            with cancellable_inventory(cancelled):
                events.put(("result", operation(on_ui)))
        except Exception as error:
            events.put(("error", error))

    def poll():
        def focus():
            if splash.winfo_exists():
                splash.deiconify()
                splash.lift()
                splash.focus_force()
                return splash.winfo_ismapped()
            return False

        service_instance(instance, focus, cancel)
        while not events.empty():
            event, value = events.get()
            if event == "ui":
                action, signal, answer, error = value
                try:
                    if cancelled.is_set():
                        raise DesktopError("START_CANCELLED", "Inicio cancelado.")
                    answer.append(action())
                except Exception as exception:
                    error.append(exception)
                finally:
                    signal.set()
            else:
                (result if event == "result" else failures).append(value)
                done.set(True)
                return
        root.after(50, poll)

    worker = threading.Thread(target=prepare, daemon=True)
    worker.start()
    root.after(50, poll)
    completed = False
    try:
        root.wait_variable(done)
        completed = True
    finally:
        if not completed:
            cancelled.set()
        worker.join(timeout=1)
    if cancelled.is_set():
        return None
    if failures:
        raise failures[0]
    return result[0]


def show_shutdown(splash, status, spinner):
    if splash.winfo_exists():
        splash.geometry("410x210")
        splash.deiconify()
        splash.lift()
        spinner.start(40)
        status.configure(text="Cerrando OCOTE y deteniendo servicios...")


def configure(root, config_path, private):
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    result = []
    window = tk.Toplevel(root)
    window.title("OCOTE - Configuracion de escritorio")
    window.geometry("720x650")
    window.minsize(580, 600)
    container = ttk.Frame(window, padding=18)
    container.pack(fill="both", expand=True)
    ttk.Label(container, text="OCOTE", font=("Segoe UI", 18, "bold")).grid(
        row=0, column=0, sticky="w"
    )
    mode, url, browser = tk.StringVar(value="remote"), tk.StringVar(), tk.StringVar(value="auto")
    ttk.Label(container, text="Modalidad").grid(row=1, column=0, sticky="w", pady=5)
    ttk.Combobox(container, textvariable=mode, values=("remote", "local"), state="readonly").grid(
        row=1, column=1, sticky="ew"
    )
    ttk.Label(container, text="Direccion HTTPS").grid(row=2, column=0, sticky="w", pady=5)
    ttk.Entry(container, textvariable=url).grid(row=2, column=1, sticky="ew")
    ttk.Label(container, text="Navegador").grid(row=3, column=0, sticky="w", pady=5)
    ttk.Combobox(
        container, textvariable=browser, values=("auto", "edge", "chrome"), state="readonly"
    ).grid(row=3, column=1, sticky="ew")
    labels = {
        "release_directory": "Paquete extraido",
        "python_executable": "Python 3.13.12 del runtime",
        "state_directory": "Estado sellado",
        "artifact": "ZIP firmado",
        "signature": "Firma del ZIP",
        "public_key": "Clave publica aprobada",
        "ca_file": "CA publica HTTPS",
        "tls_certificate": "Certificado HTTPS local",
        "tls_key": "Llave HTTPS local",
    }
    values = {}
    fields = ttk.LabelFrame(container, text="Solo Local: instalacion ya preparada", padding=8)
    fields.grid(row=4, column=0, columnspan=3, sticky="nsew", pady=12)
    fields.columnconfigure(1, weight=1)
    for row, (name, label) in enumerate(labels.items()):
        variable = tk.StringVar()
        values[name] = variable
        ttk.Label(fields, text=label).grid(row=row, column=0, sticky="w", pady=5)
        ttk.Entry(fields, textvariable=variable).grid(row=row, column=1, sticky="ew")

        def choose(key=name, selected=variable):
            value = (
                filedialog.askdirectory(parent=window)
                if key in {"release_directory", "state_directory"}
                else filedialog.askopenfilename(parent=window)
            )
            if value:
                selected.set(value)

        ttk.Button(fields, text="...", width=3, command=choose).grid(row=row, column=2)
    container.columnconfigure(1, weight=1)
    ttk.Label(
        container,
        text="Local usa un paquete firmado y sellado existente. No instala ni migra la base.",
        wraplength=620,
    ).grid(row=5, column=0, columnspan=3, sticky="w", pady=8)

    def save():
        try:
            document = {"mode": mode.get(), "url": url.get(), "browser": browser.get()}
            if mode.get() == "local":
                document["local"] = {key: value.get() for key, value in values.items()}
            config = Configuration.parse(document)
            save_config(config, config_path, private)
            result.append(config)
            window.destroy()
        except DesktopError as error:
            messagebox.showerror("OCOTE", error.message, parent=window)

    ttk.Button(container, text="Guardar y abrir OCOTE", command=save).grid(
        row=6, column=1, sticky="e", pady=12
    )
    window.protocol("WM_DELETE_WINDOW", window.destroy)
    root.wait_window(window)
    return result[0] if result else None


def installer_active():
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenMutexW.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.LPCWSTR]
    kernel.OpenMutexW.restype = ctypes.c_void_p
    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
    handle = kernel.OpenMutexW(0x00100000, False, "Local\\OCOTE-Desktop-Installer")
    if handle:
        kernel.CloseHandle(handle)
        return True
    if ctypes.get_last_error() not in {0, 2}:
        return True
    return False


def main(*, started=None):
    started = started if started is not None else time.monotonic()
    import tkinter as tk
    from tkinter import messagebox, ttk

    root = tk.Tk()
    root.withdraw()
    from bootstrap import startup_log

    startup_log("TK_READY", started)
    icon = Path(__file__).with_name("assets") / "ocote.ico"
    if icon.is_file():
        root.iconbitmap(default=str(icon))
    session = browser = instance = None
    log_path = None
    startup_stage = "PRIVATE_DATA_ACL"
    try:
        if os.name != "nt" or not os.environ.get("LOCALAPPDATA"):
            raise DesktopError(
                "WINDOWS_REQUIRED",
                "OCOTE escritorio requiere Windows y un perfil de usuario valido.",
            )
        base = Path(os.environ["LOCALAPPDATA"]) / "OCOTE"
        private = base / "desktop"
        log_path = private / "launcher.log"
        from bootstrap import ensure_private, normal_directory

        normal_directory(base)
        if private.exists():
            ensure_private(private)
        private_directory(private)
        startup_log("PRIVATE_ACL", started, path=log_path)
        if installer_active():
            raise DesktopError("INSTALLER_ACTIVE", "Termina el instalador antes de abrir OCOTE.")
        config_path = base / "desktop-config.json"
        instance = SingleInstance(private / "instance.json")
        application_lifecycle = Lifecycle()
        instance.state_provider = lambda: application_lifecycle.state
        if not wait_for_instance(root, instance):
            return
        startup_log("IPC_ACQUIRED", started, path=log_path)
        cancelled = threading.Event()
        splash = getattr(instance, "waiting_window", None) or tk.Toplevel(root)
        for child in splash.winfo_children():
            child.destroy()
        splash.title("OCOTE")
        splash.geometry("390x140")
        splash.resizable(False, False)
        ttk.Label(splash, text="OCOTE", font=("Segoe UI", 20, "bold")).pack(pady=(18, 8))
        status = ttk.Label(
            splash, text="Comprobando instalacion y conexion segura...", wraplength=350,
            justify="center",
        )
        status.pack()
        spinner = ttk.Progressbar(splash, mode="indeterminate", length=340)
        spinner.pack(pady=(10, 4))
        spinner.start(40)
        bundle = Path(__file__).resolve().parent.parent
        if (bundle / "desktop/offline-anchor.sha256").is_file():
            from bootstrap import activate_bundle, configure_installed, trust_current_user_ca

            startup_stage = "RUNTIME_INVENTORY"
            def prepare(on_ui):
                startup_log("BUNDLE_VERIFY", started, path=log_path)
                opening = activate_bundle(bundle, cache_directory=private / "verification")
                startup_log("SIGNATURE_VERIFIED", started, path=log_path)
                from managed_update import guided_upgrade

                return configure_installed(
                    bundle, base, opening=opening,
                    update_sealed=lambda plan: on_ui(lambda: guided_upgrade(root, plan)),
                )

            prepared = run_preflight(root, instance, splash, prepare, cancelled=cancelled)
            if prepared is None:
                return
            instance.state_provider = lambda: application_lifecycle.state
            clean_closed_profiles(private)
            config_path, created = prepared
            if created or "--trust-ca" in __import__("sys").argv:
                candidate = load_config(config_path)
                if candidate.mode == "local":
                    consent = messagebox.askyesno(
                        "OCOTE - Confianza HTTPS del usuario",
                        "Instalar la CA local de OCOTE en el almacen ROOT de tu usuario Windows? "
                        "Solo valida esta instalacion local; no se modifica LocalMachine. "
                        "Sin aceptar, el navegador puede bloquear el certificado.",
                        parent=root,
                    )
                    trust_current_user_ca(Path(candidate.local["ca_file"]).parent, consent=consent)
        startup_stage = "CONFIG_INVALID"
        config = (
            configure(root, config_path, private)
            if not config_path.exists() or "--configure" in __import__("sys").argv
            else load_config(config_path)
        )
        if config is None:
            return
        startup_log("BOOTSTRAP_END", started, path=log_path)
        startup_stage = "BROWSER_RESOLVE"
        executable = browser_executable(config.browser)
        session = RuntimeSession(
            config, config_path, log_path, cancelled=cancelled, started=started,
        )
        events = queue.SimpleQueue()
        closing = False
        window_seen = False
        browser_deadline = None
        pairing_dialog = None

        def start():
            try:
                session.start()
                events.put(("ready", None))
            except Exception as error:
                events.put(("error", error))

        def shutdown():
            nonlocal closing
            if closing:
                return
            closing = True
            cancelled.set()
            application_lifecycle.transition("CLOSING")
            def show_pending_shutdown():
                if closing and application_lifecycle.state in {"CLOSING", "STOP_PENDING"}:
                    show_shutdown(splash, status, spinner)

            root.after(500, show_pending_shutdown)
            if pairing_dialog is not None:
                pairing_dialog.close()

            def finish():
                try:
                    try:
                        session.close()
                    finally:
                        close_browser(browser)
                    events.put(("closed", None))
                except Exception as error:
                    events.put(("close_error", error))

            threading.Thread(target=finish, daemon=True).start()

        splash.protocol("WM_DELETE_WINDOW", shutdown)

        def report(error):
            code = error.code if isinstance(error, DesktopError) else "DESKTOP_UNAVAILABLE"
            message = (
                error.message
                if isinstance(error, DesktopError)
                else "No se pudo completar la operacion. "
                "Solicita revision de la instalacion y sus certificados."
            )
            with log_path.open("a", encoding="utf-8") as log:
                log.write("DESKTOP_UNAVAILABLE:" + getattr(error, "stage", "RUNTIME_START")
                          + ":" + code + "\n")
            messagebox.showerror(
                "OCOTE", message + "\n\nLog privado: " + str(log_path), parent=root
            )

        def poll():
            nonlocal browser, window_seen, browser_deadline, pairing_dialog
            def focus():
                if closing and splash.winfo_exists():
                    splash.deiconify()
                    splash.lift()
                    return splash.winfo_ismapped()
                elif browser is not None:
                    visible = browser.visible(focus=True)
                    if pairing_dialog is not None:
                        pairing_dialog.window.deiconify()
                    return visible
                elif splash.winfo_exists():
                    splash.deiconify()
                    splash.lift()
                    return splash.winfo_ismapped()
                return False

            service_instance(instance, focus, shutdown)
            while not events.empty():
                event, value = events.get()
                if event == "ready":
                    if closing:
                        continue
                    application_lifecycle.transition("RUNNING")
                    try:
                        profile = private / "browser-profile" / uuid4().hex
                        private_directory(profile)
                        process = silent_process(
                            [
                                str(executable),
                                "--app=" + session.entry_url,
                                "--user-data-dir=" + str(profile),
                                "--no-first-run",
                                "--no-default-browser-check",
                                "--disable-background-mode",
                                "--disable-extensions",
                            ],
                            stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            auxiliary_profile=profile,
                        )
                        browser = BrowserSession(process, executable, profile)
                        browser_deadline = time.monotonic() + 30
                        status.configure(text="Abriendo ventana de OCOTE...")
                        if session.setup_code:
                            pairing_dialog = PairingDialog(root, session)
                    except Exception as error:
                        report(error)
                        shutdown()
                elif event == "error":
                    if not closing:
                        report(value)
                    shutdown()
                elif event == "close_error":
                    application_lifecycle.transition("STOP_PENDING")
                    report(value)
                    status.configure(
                        text="El cierre seguro sigue pendiente. "
                        "Revisa el log o reintenta; no se forzaron servicios."
                    )
                    if not retry.winfo_ismapped():
                        retry.pack(pady=5)
                elif event == "closed":
                    application_lifecycle.transition("STOPPED")
                    root.quit()
                    return
            if browser is not None and not closing:
                if pairing_dialog is not None:
                    pairing_dialog.sync()
                visible = browser.visible()
                if visible:
                    window_seen = True
                    if splash.winfo_exists():
                        splash.withdraw()
                elif window_seen:
                    shutdown()
                elif time.monotonic() > browser_deadline:
                    report(
                        DesktopError(
                            "BROWSER_WINDOW_FAILED",
                            "No se pudo abrir una ventana propia. "
                            "Cierra las ventanas OCOTE anteriores y revisa Edge o Chrome.",
                        )
                    )
                    shutdown()
            root.after(150, poll)

        def retry_shutdown():
            nonlocal closing
            closing = False
            retry.pack_forget()
            shutdown()

        retry = ttk.Button(splash, text="Reintentar cierre seguro", command=retry_shutdown)
        threading.Thread(target=start, daemon=True).start()
        root.after(150, poll)
        root.mainloop()
    except Exception as error:
        message = (
            error.message
            if isinstance(error, DesktopError)
            else "No se pudo preparar el escritorio. "
            "Revisa permisos, configuracion e instalacion de Python 3.13.12."
        )
        if log_path is not None:
            try:
                from bootstrap import plain_path

                plain_path(log_path.absolute())
                with log_path.open("a", encoding="utf-8") as log:
                    code = error.code if isinstance(error, DesktopError) else getattr(
                        error, "error_code", type(error).__name__.upper()
                    )
                    log.write("DESKTOP_UNAVAILABLE:" + getattr(error, "stage", startup_stage)
                              + ":" + code)
                    log.write("\n")
                message += "\n\nLog privado: " + str(log_path)
            except (OSError, ValueError):
                message += "\nNo fue posible escribir el log privado; revisa permisos."
        messagebox.showerror("OCOTE", message, parent=root)
    finally:
        try:
            if session is not None and not session.closed:
                try:
                    session.close()
                finally:
                    close_browser(browser)
        finally:
            if instance is not None:
                instance.close()
            root.destroy()


if __name__ == "__main__":
    main()
