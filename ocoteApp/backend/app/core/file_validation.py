import csv
import ctypes
import hashlib
import io
import os
import re
import subprocess
import tempfile
import warnings
import zipfile
from pathlib import Path, PurePosixPath
from uuid import UUID

from PIL import Image, UnidentifiedImageError

from app.core.errors import CommandError
from app.core.evidence import MAX_BYTES, ClamAV, failure, validate_content

SCANNERS = ("clamav", "windows_defender", "structural_only")
PREFIXES = {"clamav": "ClamAV ", "windows_defender": "WindowsDefender ",
            "structural_only": "StructuralOnly "}
LABELS = {"clamav": "Verificada con antivirus (ClamAV)",
          "windows_defender": "Verificada con antivirus (Windows Defender)",
          "structural_only": "Validada solo en formato (sin antivirus)"}


def scan_metadata(version):
    if isinstance(version, str):
        for mode, prefix in PREFIXES.items():
            if version.startswith(prefix) and len(version) > len(prefix):
                return {"validation_mode": mode, "antimalware_verified": mode != "structural_only",
                        "validation_label": LABELS[mode]}
    raise failure()


def known_folder(identity):
    if os.name != "nt":
        raise failure()
    shell = ctypes.WinDLL("shell32", use_last_error=True)
    ole = ctypes.WinDLL("ole32", use_last_error=True)
    guid = (ctypes.c_byte * 16).from_buffer_copy(UUID(identity).bytes_le)
    value = ctypes.c_wchar_p()
    shell.SHGetKnownFolderPath.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_void_p,
                                         ctypes.POINTER(ctypes.c_wchar_p)]
    shell.SHGetKnownFolderPath.restype = ctypes.c_long
    ole.CoTaskMemFree.argtypes = [ctypes.c_void_p]
    if shell.SHGetKnownFolderPath(ctypes.byref(guid), 0, None, ctypes.byref(value)) < 0:
        raise failure()
    try:
        return Path(value.value)
    finally:
        ole.CoTaskMemFree(ctypes.cast(value, ctypes.c_void_p))


def defender_locations():
    return (known_folder("905e63b6-c1bf-494e-b29c-65b732d3d21a"),
            known_folder("62ab5d82-fdc1-4dc3-a9dd-070d1d495d97"))


def unlinked(path):
    return all(not parent.is_symlink() and not parent.is_junction()
               for parent in (path, *path.parents))


def defender_binary():
    program_files, program_data = defender_locations()
    platform = program_data / "Microsoft/Windows Defender/Platform"
    candidates = []
    if platform.is_dir() and unlinked(platform):
        versions = [folder for folder in platform.iterdir() if folder.is_dir()
                    and re.fullmatch(r"\d+(?:\.\d+){3}(?:-\d+)?", folder.name)]
        versions.sort(key=lambda folder: tuple(map(int, re.findall(r"\d+", folder.name))),
                      reverse=True)
        candidates.extend(folder / "MpCmdRun.exe" for folder in versions)
    candidates.append(program_files / "Windows Defender/MpCmdRun.exe")
    for candidate in candidates:
        if candidate.is_file() and unlinked(candidate):
            return candidate
    raise failure()


class WindowsDefender:
    def __init__(self, timeout=30):
        if type(timeout) is not int or not 1 <= timeout <= 120:
            raise failure()
        self.timeout = timeout

    def __call__(self, content):
        from app.services.installation import private_directory, write_private

        try:
            binary = defender_binary()
            with tempfile.TemporaryDirectory(prefix="ocote-file-validation-") as temporary:
                directory = Path(temporary)
                private_directory(directory)
                target = directory / "quarantine.file"
                write_private(target, content)
                result = subprocess.run(
                    [str(binary), "-Scan", "-ScanType", "3", "-File", str(target),
                     "-DisableRemediation"], shell=False, stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=directory,
                    env={name: value for name, value in os.environ.items()
                         if not name.upper().startswith("PG")}, timeout=self.timeout, check=False,
                )
                if result.returncode == 2:
                    raise CommandError(422, "MALWARE_DETECTED")
                if result.returncode != 0:
                    raise failure()
                digest = hashlib.sha256(binary.read_bytes()).hexdigest()
                return "WindowsDefender MpCmdRun-sha256:" + digest
        except (OSError, ValueError, subprocess.SubprocessError):
            raise failure() from None


def structural_content(content):
    if not content or len(content) > MAX_BYTES:
        raise CommandError(413, "PAYLOAD_TOO_LARGE")
    try:
        if content.startswith(b"%PDF-"):
            validate_content(content, "file.pdf", "application/pdf", MAX_BYTES)
        elif content.startswith((b"\x89PNG", b"\xff\xd8")):
            with warnings.catch_warnings():
                warnings.simplefilter("error", Image.DecompressionBombWarning)
                with Image.open(io.BytesIO(content)) as image:
                    if image.format not in {"PNG", "JPEG"} or image.width * image.height > 16777216:
                        raise ValueError("Invalid image")
                    image.verify()
        elif content.startswith(b"PK"):
            with zipfile.ZipFile(io.BytesIO(content)) as archive:
                entries = archive.infolist()
                names = {entry.filename for entry in entries}
                if (len(entries) > 1000 or len(names) != len(entries)
                        or not {"[Content_Types].xml", "xl/workbook.xml"}.issubset(names)
                        or sum(entry.file_size for entry in entries) > 33554432
                        or any(entry.flag_bits & 1 or ".." in PurePosixPath(entry.filename).parts
                               or PurePosixPath(entry.filename).is_absolute()
                               or "\\" in entry.filename or "vbaproject" in entry.filename.lower()
                               for entry in entries)):
                    raise ValueError("Invalid workbook")
        else:
            text = content.decode("utf-8-sig")
            if any(ord(character) < 32 and character not in "\r\n\t" for character in text):
                raise ValueError("Invalid text")
            if not next(csv.reader(io.StringIO(text), strict=True), None):
                raise ValueError("Missing CSV header")
    except (ValueError, OSError, UnicodeError, csv.Error, zipfile.BadZipFile,
            UnidentifiedImageError, Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise CommandError(415, "INVALID_FILE_STRUCTURE") from None


class StructuralOnly:
    def __call__(self, content):
        structural_content(content)
        return "StructuralOnly format-v1"


def build_scanner(kind, config):
    if kind == "clamav":
        return ClamAV(config["port"], config["timeout"])
    if kind == "windows_defender":
        return WindowsDefender(config["timeout"])
    if kind == "structural_only" and config == {}:
        return StructuralOnly()
    raise failure()