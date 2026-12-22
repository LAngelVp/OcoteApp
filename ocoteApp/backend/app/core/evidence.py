import csv
import hashlib
import io
import json
import os
import socket
import struct
import subprocess
import warnings
import zipfile
from datetime import UTC, datetime, timedelta
from pathlib import Path, PurePosixPath
from uuid import UUID, uuid4

from defusedxml.ElementTree import fromstring
from PIL import Image
from pydantic import Field

from app.core.config import BACKEND_DIR, EnvironmentSettings
from app.core.errors import CommandError

MAX_BYTES = 10485760
BASE_TYPES = ("pdf", "png", "jpeg")
CATALOG = {
    "pdf": ("PDF", "application/pdf", (".pdf",)),
    "png": ("PNG", "image/png", (".png",)),
    "jpeg": ("JPEG", "image/jpeg", (".jpg", ".jpeg")),
    "docx": ("Word sin macros",
             "application/vnd.openxmlformats-officedocument.wordprocessingml.document", (".docx",)),
    "xlsx": ("Excel sin macros",
             "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", (".xlsx",)),
    "pptx": ("PowerPoint sin macros",
             "application/vnd.openxmlformats-officedocument.presentationml.presentation",
             (".pptx",)),
    "csv": ("CSV", "text/csv", (".csv",)),
    "txt": ("Texto UTF-8", "text/plain", (".txt",)),
    "webp": ("WebP", "image/webp", (".webp",)),
    "gif": ("GIF", "image/gif", (".gif",)),
    "tiff": ("TIFF", "image/tiff", (".tif", ".tiff")),
    "odt": ("Texto OpenDocument sin macros", "application/vnd.oasis.opendocument.text", (".odt",)),
        "ods": ("Hoja OpenDocument sin macros",
            "application/vnd.oasis.opendocument.spreadsheet", (".ods",)),
    "odp": ("Presentacion OpenDocument sin macros",
            "application/vnd.oasis.opendocument.presentation", (".odp",)),
    "md": ("Markdown", "text/markdown", (".md",)),
    "rtf": ("RTF", "application/rtf", (".rtf",)),
    "log": ("Registro UTF-8", "text/x-log", (".log",)),
    "tsv": ("TSV", "text/tab-separated-values", (".tsv",)),
    "json": ("JSON", "application/json", (".json",)),
    "yaml": ("YAML", "application/yaml", (".yaml", ".yml")),
    "xml": ("XML", "application/xml", (".xml",)),
}
ODF = {"odt": "text", "ods": "spreadsheet", "odp": "presentation"}
TEXT_TYPES = {"txt", "csv", "md", "rtf", "log", "tsv", "json", "yaml", "xml"}
IMAGE_TYPES = {"webp": "WEBP", "gif": "GIF", "tiff": "TIFF"}
GROUPS = {
    "Imagenes": {"png", "jpeg", "webp", "gif", "tiff"},
    "Ofimatica sin macros": {"docx", "xlsx", "pptx", "odt", "ods", "odp"},
    "Documentacion": {"pdf", "txt", "md", "rtf", "log"},
    "Datos": {"csv", "tsv", "json", "yaml", "xml"},
}
TYPES = {mime: set(extensions) for _label, mime, extensions in CATALOG.values()}
OOXML = {
    "docx": ("word/document.xml", "wordprocessingml.document",
             "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "document"),
    "xlsx": ("xl/workbook.xml", "spreadsheetml.sheet",
             "http://schemas.openxmlformats.org/spreadsheetml/2006/main", "workbook"),
    "pptx": ("ppt/presentation.xml", "presentationml.presentation",
             "http://schemas.openxmlformats.org/presentationml/2006/main", "presentation"),
}


def allowed_types(values):
    if (not isinstance(values, list | tuple) or not values
            or any(not isinstance(value, str) for value in values)
            or len(values) != len(set(values)) or set(values) - CATALOG.keys()):
        raise CommandError(422, "INVALID_EVIDENCE_POLICY")
    return [code for code in CATALOG if code in values]


def policy_metadata(settings, storage=None):
    try:
        selected = allowed_types(settings["evidence_allowed_types"])
        maximum = settings["evidence_max_bytes"]
        if type(maximum) is not int or not 1 <= maximum <= MAX_BYTES:
            raise ValueError("Invalid evidence limit")
    except (KeyError, ValueError, CommandError):
        raise CommandError(409, "EVIDENCE_POLICY_INCOMPLETE") from None
    if storage is not None and hasattr(storage, "allowed_mime"):
        selected = [code for code in selected if CATALOG[code][1] in storage.allowed_mime]
        maximum = min(maximum, storage.client.config["evidence_max_bytes"])
    entries = [{"code": code, "label": CATALOG[code][0], "media_type": CATALOG[code][1],
                "extensions": list(CATALOG[code][2])} for code in selected]
    extensions = [extension for entry in entries for extension in entry["extensions"]]
    return {"allowed_types": entries, "allowed_extensions": extensions,
            "accept": ",".join(extensions), "upload_limit_bytes": min(maximum, MAX_BYTES)}


def validate_zip_entries(archive):
    entries = archive.infolist()
    if (not 1 <= len(entries) <= 1024
            or sum(entry.file_size for entry in entries) > 64 * 1024**2):
        raise ValueError("Office expansion limit")
    names = set()
    for entry in entries:
        name, parts = entry.filename, PurePosixPath(entry.filename).parts
        if (not name or "\\" in name or ":" in name or name.startswith("/")
                or any(part in {".", ".."} for part in name.split("/"))
                or any(ord(character) < 32 for character in name)
                or name.casefold() in names or entry.flag_bits & 1
                or entry.compress_type not in {zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED}
                or (entry.external_attr >> 16) & 0o170000 == 0o120000
                or entry.file_size > 32 * 1024**2
                or entry.file_size > max(entry.compress_size, 1) * 100
                or any("vba" in part.casefold() or part.casefold() in {
                    "activex", "embeddings", "basic", "scripts",
                } for part in parts)
                or Path(name).suffix.lower() in {".docm", ".xlsm", ".pptm", ".dotm", ".xlsb",
                    ".xlam", ".ppam", ".doc", ".xls", ".ppt", ".exe", ".bat", ".cmd",
                    ".ps1", ".psm1", ".js", ".py", ".vbs", ".vbe", ".sh", ".com", ".scr",
                    ".svg", ".html", ".htm", ".zip", ".rar", ".7z"}):
            raise ValueError("Unsafe office entry")
        names.add(name.casefold())
        if name.lower().endswith(".rels"):
            related = fromstring(archive.read(entry), forbid_dtd=True)
            if any(any(token in relation.get("Type", "").lower()
                       for token in ("vba", "macro", "activex", "oleobject", "/package"))
                   for relation in related):
                raise ValueError("Active office relationships are forbidden")
    return names


def validate_ooxml(content, kind):
    if not content.startswith(b"PK\x03\x04"):
        raise ValueError("OOXML signature required")
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        names = validate_zip_entries(archive)
        part, document_type, namespace, element = OOXML[kind]
        if any(name.split("/")[0] in {"word", "xl", "ppt"} - {part.split("/")[0]}
             for name in names):
            raise ValueError("Mixed OOXML document types")
        if not {part.casefold(), "[content_types].xml", "_rels/.rels"} <= names:
            raise ValueError("Incomplete OOXML package")
        types = fromstring(archive.read("[Content_Types].xml"))
        if types.tag != "{http://schemas.openxmlformats.org/package/2006/content-types}Types":
            raise ValueError("Invalid content types")
        expected = "application/vnd.openxmlformats-officedocument." + document_type + ".main+xml"
        if not any(child.tag == "{http://schemas.openxmlformats.org/package/2006/content-types}Override"
               and child.get("PartName") == "/" + part and child.get("ContentType") == expected
                   for child in types):
            raise ValueError("Wrong OOXML document type")
        if any("macroenabled" in child.get("ContentType", "").lower()
               or "vba" in child.get("ContentType", "").lower() for child in types):
            raise ValueError("Macros are forbidden")
        document = fromstring(archive.read(part))
        if document.tag != "{" + namespace + "}" + element:
            raise ValueError("Wrong OOXML main part")
        relations = fromstring(archive.read("_rels/.rels"))
        relation_namespace = "http://schemas.openxmlformats.org/package/2006/relationships"
        if relations.tag != "{" + relation_namespace + "}Relationships":
            raise ValueError("Invalid OOXML relationships")
        relation_type = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
        if not any(child.tag == "{" + relation_namespace + "}Relationship"
                   and child.get("Type") == relation_type
                   and child.get("Target", "").lstrip("/") == part
                   and child.get("TargetMode") != "External" for child in relations):
            raise ValueError("Missing OOXML main relationship")
        if archive.testzip() is not None:
            raise ValueError("Damaged OOXML package")


def validate_odf(content, kind):
    if not content.startswith(b"PK\x03\x04"):
        raise ValueError("ODF signature required")
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        names = validate_zip_entries(archive)
        if not {"mimetype", "content.xml", "meta-inf/manifest.xml"} <= names:
            raise ValueError("Incomplete ODF package")
        mime = archive.infolist()[0]
        if (mime.filename != "mimetype" or mime.compress_type != zipfile.ZIP_STORED
                or mime.extra or archive.read(mime) != CATALOG[kind][1].encode("ascii")):
            raise ValueError("Wrong ODF mimetype")
        office = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"
        manifest_namespace = "urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"
        document = fromstring(archive.read("content.xml"), forbid_dtd=True)
        body = document.find("{" + office + "}body")
        if (document.tag != "{" + office + "}document-content" or body is None
                or body.find("{" + office + "}" + ODF[kind]) is None):
            raise ValueError("Wrong ODF body")
        manifest = fromstring(archive.read("META-INF/manifest.xml"), forbid_dtd=True)
        if (manifest.tag != "{" + manifest_namespace + "}manifest" or not any(
                child.get("{" + manifest_namespace + "}full-path") == "/"
                and child.get("{" + manifest_namespace + "}media-type") == CATALOG[kind][1]
                for child in manifest)):
            raise ValueError("Wrong ODF manifest")
        for entry in archive.infolist():
            if not entry.filename.lower().endswith(".xml"):
                continue
            tree = fromstring(archive.read(entry), forbid_dtd=True)
            for element in tree.iter():
                local_name = element.tag.rsplit("}", 1)[-1].lower()
                if (local_name in {"script", "event-listener"}
                        or (local_name == "scripts"
                            and (len(element) or (element.text or "").strip()))
                        or any(str(value).strip().lower().startswith((
                            "macro:", "javascript:", "vnd.sun.star.script:",
                        )) or any(token in str(value).lower() for token in (
                            "basic-library", "script-library", "vnd.sun.star.basic",
                            "application/javascript", "text/javascript",
                            "x-python", "x-shellscript",
                        )) for value in element.attrib.values())):
                    raise ValueError("ODF scripts are forbidden")
        if archive.testzip() is not None:
            raise ValueError("Damaged ODF package")


def validate_image(content, kind):
    signature = {"webp": (content[:4] == b"RIFF" and content[8:12] == b"WEBP"
                 and len(content) >= 12
                 and int.from_bytes(content[4:8], "little") + 8 == len(content)),
                 "gif": content[:6] in {b"GIF87a", b"GIF89a"} and content.endswith(b";"),
                 "tiff": content[:4] in {b"II*\x00", b"MM\x00*"}}
    if not signature[kind]:
        raise ValueError("Wrong image signature")
    with warnings.catch_warnings():
        warnings.simplefilter("error", UserWarning)
        warnings.simplefilter("error", Image.DecompressionBombWarning)
        with Image.open(io.BytesIO(content)) as image:
            if image.format != IMAGE_TYPES[kind]:
                raise ValueError("Wrong image format")
            image.verify()
        with Image.open(io.BytesIO(content)) as image:
            frames = getattr(image, "n_frames", 1)
            if not 1 <= frames <= 100:
                raise ValueError("Image frame limit")
            pixels = 0
            for frame in range(frames):
                image.seek(frame)
                width, height = image.size
                pixels += width * height
                if (not 1 <= width <= 4096 or not 1 <= height <= 4096
                        or width * height > 16777216 or pixels > 33554432):
                    raise ValueError("Image pixel limit")
                image.load()


def validate_text(content, kind):
    if b"\x00" in content:
        raise ValueError("NUL bytes are forbidden")
    text = content.decode("utf-8-sig", errors="strict")
    if kind == "json":
        def reject_constant(_value):
            raise ValueError("Nonfinite JSON is forbidden")
        json.loads(text, parse_constant=reject_constant)
    elif kind == "xml":
        fromstring(text, forbid_dtd=True)
    elif kind == "rtf":
        if not text.startswith("{\\rtf") or not text.rstrip().endswith("}"):
            raise ValueError("RTF header required")
        active = ("\\object", "\\objdata", "\\filetbl", "\\htmltag")
        if any(token in text.lower() for token in active):
            raise ValueError("Active RTF objects are forbidden")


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


def validate_content(content, name, media_type, limit, enabled=BASE_TYPES):
    if not content or len(content) > min(limit, MAX_BYTES):
        raise CommandError(413, "PAYLOAD_TOO_LARGE")
    if (
        not name
        or len(name) > 255
        or any(ord(character) < 32 for character in name)
        or any(character in name for character in "/\\:")
    ):
        raise CommandError(422, "INVALID_FILE_NAME")
    suffix = Path(name).suffix.lower()
    kind = next((code for code, (_label, _mime, extensions) in CATALOG.items()
                 if suffix in extensions), None)
    if kind not in allowed_types(enabled):
        raise CommandError(415, "INVALID_EVIDENCE_TYPE")
    expected_mime = CATALOG[kind][1]
    if kind in BASE_TYPES and media_type != expected_mime:
        raise CommandError(415, "INVALID_EVIDENCE_TYPE")
    if kind in OOXML or kind in ODF or kind in IMAGE_TYPES or kind in TEXT_TYPES:
        try:
            if kind in OOXML:
                validate_ooxml(content, kind)
            elif kind in ODF:
                validate_odf(content, kind)
            elif kind in IMAGE_TYPES:
                validate_image(content, kind)
            else:
                validate_text(content, kind)
        except Exception:
            raise CommandError(415, "INVALID_EVIDENCE_TYPE") from None
        return expected_mime
    valid = {
        "application/pdf": content.startswith(b"%PDF-") and content.rstrip().endswith(b"%%EOF"),
        "image/png": content.startswith(b"\x89PNG\r\n\x1a\n")
        and content.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"),
        "image/jpeg": content.startswith(b"\xff\xd8\xff") and content.endswith(b"\xff\xd9"),
    }
    if not valid[media_type]:
        raise CommandError(415, "INVALID_EVIDENCE_TYPE")
    return expected_mime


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
