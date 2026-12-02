import csv
import hashlib
import os
import socket
import struct
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import UUID, uuid4

from pydantic import Field

from app.core.config import BACKEND_DIR, EnvironmentSettings
from app.core.errors import CommandError

MAX_BYTES = 10485760
TYPES = {"application/pdf": {".pdf"}, "image/png": {".png"}, "image/jpeg": {".jpg", ".jpeg"}}


class EvidenceSettings(EnvironmentSettings):
    evidence_storage_root: Path | None = None
    evidence_clamav_port: int | None = Field(default=None, ge=1, le=65535)
    evidence_scan_timeout: int = Field(default=5, ge=1, le=8)


def failure():
    return CommandError(503, "EVIDENCE_STORAGE_OR_SCANNER_UNAVAILABLE")


def private_root(root):
    if not root.is_absolute() or not root.is_dir() or root.is_symlink() or root.is_junction():
        raise failure()
    if root.resolve().is_relative_to(BACKEND_DIR.parent.resolve()):
        raise failure()
    if os.name == "nt":
        windows_private_acl(root)
    elif root.stat().st_mode & 0o077:
        raise failure()


def default_storage_root(identity):
    from app.core.file_validation import known_folder

    local = known_folder("f1b32785-6fba-4fcf-9d55-7b8e7f157091")
    return local / "OCOTE" / "instances" / str(UUID(str(identity))) / "evidence"


def storage_location(root):
    root = Path(root)
    if not root.is_absolute() or ".." in root.parts:
        raise failure()
    for path in (root, *root.parents):
        if path.is_symlink() or path.is_junction() or (path / ".git").exists():
            raise failure()
    if root.resolve().is_relative_to(BACKEND_DIR.parent.resolve()):
        raise failure()
    return root


def windows_create_private_directory(path):
    import ctypes
    from ctypes import wintypes

    pointer = ctypes.c_void_p
    security = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.restype = pointer
    kernel.CloseHandle.argtypes = [pointer]
    kernel.LocalFree.argtypes = [pointer]
    security.OpenProcessToken.argtypes = [pointer, wintypes.DWORD, ctypes.POINTER(pointer)]
    security.OpenProcessToken.restype = wintypes.BOOL
    security.GetTokenInformation.argtypes = [pointer, ctypes.c_int, pointer, wintypes.DWORD,
                                           ctypes.POINTER(wintypes.DWORD)]
    security.GetTokenInformation.restype = wintypes.BOOL
    security.ConvertSidToStringSidW.argtypes = [pointer, ctypes.POINTER(wintypes.LPWSTR)]
    security.ConvertSidToStringSidW.restype = wintypes.BOOL
    security.ConvertStringSecurityDescriptorToSecurityDescriptorW.argtypes = [
        wintypes.LPCWSTR, wintypes.DWORD, ctypes.POINTER(pointer), pointer]
    security.ConvertStringSecurityDescriptorToSecurityDescriptorW.restype = wintypes.BOOL

    class Attributes(ctypes.Structure):
        _fields_ = [("length", wintypes.DWORD), ("descriptor", pointer),
                    ("inherit", wintypes.BOOL)]

    kernel.CreateDirectoryW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(Attributes)]
    kernel.CreateDirectoryW.restype = wintypes.BOOL
    token, descriptor, sid = pointer(), pointer(), wintypes.LPWSTR()
    if not security.OpenProcessToken(kernel.GetCurrentProcess(), 0x0008, ctypes.byref(token)):
        raise failure()
    try:
        size = wintypes.DWORD()
        security.GetTokenInformation(token, 1, None, 0, ctypes.byref(size))
        if not ctypes.sizeof(pointer) <= size.value <= 65536:
            raise failure()
        buffer = ctypes.create_string_buffer(size.value)
        if not security.GetTokenInformation(token, 1, buffer, size.value, ctypes.byref(size)):
            raise failure()
        owner = pointer.from_buffer(buffer)
        if not security.ConvertSidToStringSidW(owner, ctypes.byref(sid)):
            raise failure()
        sddl = "D:P(A;OICI;FA;;;" + sid.value + ")"
        if not security.ConvertStringSecurityDescriptorToSecurityDescriptorW(
            sddl, 1, ctypes.byref(descriptor), None
        ):
            raise failure()
        attributes = Attributes(ctypes.sizeof(Attributes), descriptor, False)
        if not kernel.CreateDirectoryW(str(path), ctypes.byref(attributes)):
            if ctypes.get_last_error() != 183:
                raise failure()
    finally:
        if sid:
            kernel.LocalFree(ctypes.cast(sid, pointer))
        if descriptor:
            kernel.LocalFree(descriptor)
        kernel.CloseHandle(token)


def prepare_storage_root(root):
    root = storage_location(root)
    for directory in (root, root / "quarantine", root / "objects"):
        storage_location(directory)
        missing = []
        ancestor = directory
        while not ancestor.exists():
            missing.append(ancestor)
            ancestor = ancestor.parent
        for path in reversed(missing):
            storage_location(path)
            try:
                if os.name == "nt":
                    windows_create_private_directory(path)
                else:
                    path.mkdir(mode=0o700, exist_ok=True)
                private_root(path)
            except (OSError, ValueError, subprocess.SubprocessError):
                raise failure() from None
        private_root(directory)
    return root


def windows_private_acl(root):
    import ctypes
    from ctypes import wintypes

    result = subprocess.run(
        ["whoami", "/user", "/fo", "csv", "/nh"],
        capture_output=True,
        text=True,
        timeout=5,
        check=True,
    )
    current_sid = next(csv.reader([result.stdout.strip()]))[-1]
    allowed = {current_sid, "S-1-5-18", "S-1-5-32-544"}
    security = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    pointer = ctypes.c_void_p
    security.GetNamedSecurityInfoW.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        wintypes.DWORD,
        pointer,
        pointer,
        ctypes.POINTER(pointer),
        pointer,
        ctypes.POINTER(pointer),
    ]
    security.GetNamedSecurityInfoW.restype = wintypes.DWORD
    security.GetAce.argtypes = [pointer, wintypes.DWORD, ctypes.POINTER(pointer)]
    security.GetAce.restype = wintypes.BOOL
    security.ConvertSidToStringSidW.argtypes = [pointer, ctypes.POINTER(wintypes.LPWSTR)]
    security.ConvertSidToStringSidW.restype = wintypes.BOOL
    kernel.LocalFree.argtypes = [pointer]
    kernel.LocalFree.restype = pointer
    owner, acl, descriptor = pointer(), pointer(), pointer()
    if security.GetNamedSecurityInfoW(
        str(root), 1, 5, ctypes.byref(owner), None, ctypes.byref(acl), None,
        ctypes.byref(descriptor),
    ):
        raise failure()
    try:
        owner_sid = wintypes.LPWSTR()
        if not owner.value or not security.ConvertSidToStringSidW(owner, ctypes.byref(owner_sid)):
            raise failure()
        try:
            if owner_sid.value == current_sid:
                allowed.add("S-1-3-4")
        finally:
            kernel.LocalFree(ctypes.cast(owner_sid, pointer))
        if not acl.value:
            raise failure()
        ace_count = ctypes.c_ushort.from_address(acl.value + 4).value
        for index in range(ace_count):
            entry = pointer()
            if not security.GetAce(acl, index, ctypes.byref(entry)):
                raise failure()
            kind = ctypes.c_ubyte.from_address(entry.value).value
            if kind == 1:
                continue
            if kind != 0:
                raise failure()
            sid = wintypes.LPWSTR()
            if not security.ConvertSidToStringSidW(pointer(entry.value + 8), ctypes.byref(sid)):
                raise failure()
            try:
                if sid.value not in allowed:
                    raise failure()
            finally:
                kernel.LocalFree(ctypes.cast(sid, pointer))
    finally:
        kernel.LocalFree(descriptor)


class ClamAV:
    def __init__(self, port, timeout=5):
        self.port, self.timeout = port, timeout

    def exchange(self, command, content=None):
        with socket.create_connection(("127.0.0.1", self.port), self.timeout) as connection:
            connection.settimeout(self.timeout)
            connection.sendall(command)
            if content is not None:
                for offset in range(0, len(content), 65536):
                    chunk = content[offset : offset + 65536]
                    connection.sendall(struct.pack("!I", len(chunk)) + chunk)
                connection.sendall(struct.pack("!I", 0))
            reply = bytearray()
            while not reply.endswith(b"\0"):
                chunk = connection.recv(1024)
                if not chunk or len(reply) + len(chunk) > 1024:
                    raise failure()
                reply.extend(chunk)
            return bytes(reply[:-1]).decode("ascii", errors="strict")

    def __call__(self, content):
        try:
            version = self.exchange(b"zVERSION\0")
            parts = version.split("/")
            if len(parts) != 3 or not parts[0].startswith("ClamAV ") or not parts[1].isdigit():
                raise failure()
            updated = datetime.strptime(parts[2], "%a %b %d %H:%M:%S %Y").replace(tzinfo=UTC)
            age = datetime.now(UTC) - updated
            if not -timedelta(minutes=5) <= age <= timedelta(days=1):
                raise failure()
            result = self.exchange(b"zINSTREAM\0", content)
            if result.endswith(" FOUND"):
                raise CommandError(422, "MALWARE_DETECTED")
            if result != "stream: OK":
                raise failure()
            return version[:200]
        except (OSError, ValueError, UnicodeError, subprocess.SubprocessError):
            raise failure() from None


def validate_content(content, name, media_type, limit):
    if not content or len(content) > min(limit, MAX_BYTES):
        raise CommandError(413, "PAYLOAD_TOO_LARGE")
    if (
        not name
        or len(name) > 255
        or any(ord(character) < 32 for character in name)
        or any(character in name for character in "/\\:")
    ):
        raise CommandError(422, "INVALID_FILE_NAME")
    if media_type not in TYPES or Path(name).suffix.lower() not in TYPES[media_type]:
        raise CommandError(415, "INVALID_EVIDENCE_TYPE")
    valid = {
        "application/pdf": content.startswith(b"%PDF-") and content.rstrip().endswith(b"%%EOF"),
        "image/png": content.startswith(b"\x89PNG\r\n\x1a\n")
        and content.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"),
        "image/jpeg": content.startswith(b"\xff\xd8\xff") and content.endswith(b"\xff\xd9"),
    }
    if not valid[media_type]:
        raise CommandError(415, "INVALID_EVIDENCE_TYPE")


class EvidenceStore:
    def __init__(self, root, scanner):
        self.root, self.scanner = Path(root), scanner

    def path(self, key):
        if len(key) != 32 or any(character not in "0123456789abcdef" for character in key):
            raise failure()
        candidate = self.root / "objects" / key
        if candidate.is_symlink():
            raise failure()
        return candidate

    def publish(self, content):
        try:
            private_root(self.root)
            for name in ("quarantine", "objects"):
                directory = self.root / name
                if not directory.is_dir() or directory.is_symlink():
                    raise failure()
                private_root(directory)
            key = uuid4().hex
            staging = self.root / "quarantine" / key
            try:
                with staging.open("xb") as output:
                    output.write(content)
                    output.flush()
                    os.fsync(output.fileno())
                scan_version = self.scanner(content)
                from app.core.file_validation import scan_metadata

                scan_metadata(scan_version)
                destination = self.path(key)
                os.replace(staging, destination)
                return key, hashlib.sha256(content).hexdigest(), scan_version
            finally:
                staging.unlink(missing_ok=True)
        except (OSError, subprocess.SubprocessError):
            raise failure() from None

    def available(self, key, size, digest):
        try:
            private_root(self.root)
            private_root(self.root / "objects")
            path = self.path(key)
            if path.stat().st_size != size:
                raise failure()
            with path.open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != digest:
                    raise failure()
            return path
        except (OSError, subprocess.SubprocessError):
            raise failure() from None


def configured_store(db=None):
    if db is None:
        raise failure()
    from app.services.platform import configured_store as from_database

    return from_database(db)
