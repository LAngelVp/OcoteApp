import base64
import hashlib
import json
import os
import shutil
import ssl
import stat
import sys
import time
import zipfile
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, datetime, timedelta
from pathlib import Path, PurePosixPath
from uuid import uuid4

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
_cancellation = ContextVar("desktop_inventory_cancellation", default=None)
WINDOWS_RESERVED = {"CON", "PRN", "AUX", "NUL"} | {
    prefix + str(number) for prefix in ("COM", "LPT") for number in range(1, 10)
}


def safe_update_details(value):
    if not isinstance(value, dict):
        return {}
    result = {}
    for name in ("substage", "comparison_code"):
        token = value.get(name)
        if (isinstance(token, str) and 1 <= len(token) <= 100 and token.isascii()
                and all(character.isalnum() or character == "_" for character in token)):
            result[name] = token
    for name in ("expected_sha256", "actual_sha256"):
        digest_value = value.get(name)
        if (isinstance(digest_value, str) and len(digest_value) == 64
                and all(character in "0123456789abcdef" for character in digest_value)):
            result[name] = digest_value
    sections = value.get("sections", [])
    if isinstance(sections, list):
        result["sections"] = sorted(set(sections) & {
            "tables", "rows", "columns", "constraints", "indexes", "functions", "triggers",
        }) if all(isinstance(item, str) for item in sections) else []
    indexes = value.get("indexes", [])
    if isinstance(indexes, list):
        result["indexes"] = sorted({item for item in indexes[:100] if isinstance(item, str)
            and 1 <= len(item) <= 63 and item.isascii()
            and all(character.isalnum() or character == "_" for character in item)})
    return result


@contextmanager
def cancellable_inventory(event):
    token = _cancellation.set(event)
    try:
        yield
    finally:
        _cancellation.reset(token)


def check_cancelled():
    event = _cancellation.get()
    if event is not None and event.is_set():
        raise ValueError("DESKTOP_START_CANCELLED")


def startup_log(stage, started, *, path=None, occurred=None):
    directory = Path(os.environ["LOCALAPPDATA"]) / "OCOTE/desktop"
    path = Path(path) if path is not None else private_directory(directory) / "launcher.log"
    plain_path(path.absolute())
    rotate_technical_log(path)
    if path.exists():
        ensure_private(path)
    with path.open("a", encoding="utf-8") as stream:
        normalize_private(path)
        stream.write("DESKTOP_START:" + json.dumps({
            "stage": stage, "pid": os.getpid(), "timestamp": datetime.now(UTC).isoformat(),
            "launcher_elapsed_ms": round(((occurred if occurred is not None else time.monotonic())
                                          - started) * 1000),
        }) + "\n")
        stream.flush()


def rotate_technical_log(path, *, maximum=2 * 1024**2, retained=3, maximum_age_days=14):
    path = plain_path(Path(path).absolute())
    if path.name not in {"launcher.log", "desktop-upgrade.log"} or not path.exists():
        return
    if not 1 <= retained <= 5 or maximum < 1024 or not 1 <= maximum_age_days <= 90:
        raise ValueError("DESKTOP_LOG_POLICY_REJECTED")
    metadata = path.stat()
    if (metadata.st_size <= maximum
            and time.time() - metadata.st_mtime <= maximum_age_days * 86400):
        return
    paths = [path.with_name(path.name + "." + str(index)) for index in range(1, retained + 1)]
    for selected in paths:
        plain_path(selected)
    try:
        paths[-1].unlink(missing_ok=True)
        for index in range(retained - 1, 0, -1):
            if paths[index - 1].exists():
                os.replace(paths[index - 1], paths[index])
        os.replace(path, paths[0])
    except PermissionError:
        return


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True).encode("ascii")


def digest(path):
    with Path(path).open("rb") as stream:
        checksum = hashlib.sha256()
        while True:
            check_cancelled()
            block = stream.read(1024 * 1024)
            if not block:
                return checksum.hexdigest()
            checksum.update(block)


def plain_path(path):
    path = Path(path)
    if not path.is_absolute() or any(
        part.is_symlink() or part.is_junction() for part in (path, *path.parents)
    ):
        raise ValueError("DESKTOP_PATH_REJECTED")
    if any((part / ".git").exists() for part in (path, *path.parents)):
        raise ValueError("DESKTOP_REPOSITORY_REJECTED")
    return path


def relative_path(name):
    path = PurePosixPath(name)
    if (
        not name
        or path.is_absolute()
        or str(path) != name
        or "\\" in name
        or ":" in name
        or any(ord(character) < 32 for character in name)
        or any(
            part in {".", ".."}
            or part.rstrip(" .") != part
            or part.split(".")[0].upper() in WINDOWS_RESERVED
            for part in path.parts
        )
    ):
        raise ValueError("DESKTOP_ARCHIVE_PATH_REJECTED")
    return path


def tree_files(root, *, metadata_only=False, bundle_scope=False):
    root = plain_path(Path(root).absolute())
    result = {}
    pending = [(root, "")]
    while pending:
        directory, prefix = pending.pop()
        with os.scandir(directory) as entries:
            names = set()
            for entry in entries:
                check_cancelled()
                if bundle_scope and not prefix and entry.name not in {
                    "python", "desktop", "delivery", "offline-manifest.json",
                    "sbom.cdx.json", "runtime-inventory.json",
                }:
                    continue
                name = prefix + entry.name
                relative_path(entry.name)
                folded = entry.name.casefold()
                if folded in names:
                    raise ValueError("DESKTOP_CASE_COLLISION")
                names.add(folded)
                if folded == ".git":
                    raise ValueError("DESKTOP_REPOSITORY_REJECTED")
                metadata = entry.stat(follow_symlinks=False)
                if (stat.S_ISLNK(metadata.st_mode)
                        or getattr(metadata, "st_file_attributes", 0) & 0x400):
                    raise ValueError("DESKTOP_PATH_REJECTED")
                path = Path(entry.path)
                if metadata_only:
                    result[name] = file_stamp(metadata)
                    if stat.S_ISDIR(metadata.st_mode):
                        result[name][1:3] = [0, 0]
                if stat.S_ISDIR(metadata.st_mode):
                    pending.append((path, name + "/"))
                elif stat.S_ISREG(metadata.st_mode) and not metadata_only:
                    result[name] = {"bytes": metadata.st_size, "sha256": digest(path)}
                elif not stat.S_ISREG(metadata.st_mode):
                    raise ValueError("DESKTOP_PATH_REJECTED")
    if len({name.casefold() for name in result}) != len(result):
        raise ValueError("DESKTOP_CASE_COLLISION")
    return result


def file_stamp(metadata):
    return [metadata.st_ino, metadata.st_size, metadata.st_mtime_ns, metadata.st_ctime_ns,
            metadata.st_mode, getattr(metadata, "st_file_attributes", 0)]


def verification_seal(content, *, decrypt=False):
    import ctypes
    from ctypes import wintypes

    if os.name != "nt":
        raise ValueError("DESKTOP_VERIFICATION_PLATFORM")

    class Blob(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("data", ctypes.POINTER(ctypes.c_ubyte))]

    source_buffer = (ctypes.c_ubyte * len(content)).from_buffer_copy(content)
    purpose = b"OCOTE.Desktop.VerifiedTree.v1"
    entropy_buffer = (ctypes.c_ubyte * len(purpose)).from_buffer_copy(purpose)
    source = Blob(len(content), source_buffer)
    entropy, output = Blob(len(purpose), entropy_buffer), Blob()
    crypt = ctypes.WinDLL("crypt32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    operation = crypt.CryptUnprotectData if decrypt else crypt.CryptProtectData
    operation.argtypes = [ctypes.POINTER(Blob), ctypes.c_void_p, ctypes.POINTER(Blob),
                          ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(Blob)]
    operation.restype = wintypes.BOOL
    if not operation(ctypes.byref(source), None, ctypes.byref(entropy), None, None, 1,
                     ctypes.byref(output)):
        raise ValueError("DESKTOP_VERIFICATION_SEAL")
    try:
        return ctypes.string_at(output.data, output.size)
    finally:
        kernel.LocalFree(output.data)


def verified_tree(root, expected, cache_directory, *, snapshot=None, bundle_scope=False):
    root = plain_path(Path(root).absolute())
    options = {"bundle_scope": True} if bundle_scope else {}
    snapshot = snapshot if snapshot is not None else tree_files(root, metadata_only=True, **options)
    identity = hashlib.sha256(canonical(expected)).hexdigest()
    document = {"format": "ocote-verified-tree-v1", "root": str(root),
                "identity": identity, "snapshot": snapshot}
    cache = None
    if cache_directory is not None:
        directory = private_directory(cache_directory)
        cache = directory / (hashlib.sha256(str(root).encode()).hexdigest() + ".json")
        try:
            plain_path(cache)
            if cache.stat().st_size > 16 * 1024**2:
                raise ValueError("DESKTOP_VERIFICATION_SIZE")
            ensure_private(cache)
            sealed = json.loads(cache.read_text(encoding="utf-8"))
            previous = json.loads(verification_seal(
                base64.b64decode(sealed["sealed"], validate=True), decrypt=True,
            ))
            if previous == document:
                check_cancelled()
                return snapshot
        except (OSError, ValueError, KeyError, TypeError):
            pass
    actual = tree_files(root, **options)
    if actual != expected:
        raise ValueError("DESKTOP_PACKAGE_INTEGRITY")
    if tree_files(root, metadata_only=True, **options) != snapshot:
        raise ValueError("DESKTOP_OPENING_CHANGED")
    check_cancelled()
    if cache is not None:
        atomic_json(cache, {"sealed": base64.b64encode(
            verification_seal(canonical(document)),
        ).decode("ascii")})
    return snapshot


def verify_artifact(artifact, signature, public_key, *, artifact_hash=None):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    key = serialization.load_pem_public_key(Path(public_key).read_bytes())
    if not isinstance(key, Ed25519PublicKey):
        raise ValueError("DESKTOP_TRUST_ANCHOR_REJECTED")
    envelope = json.loads(Path(signature).read_text(encoding="utf-8"))
    with zipfile.ZipFile(artifact) as archive:
        entries = archive.infolist()
        names = [entry.filename for entry in entries]
        if (
            len(entries) > 20000
            or len({name.casefold() for name in names}) != len(names)
            or sum(entry.file_size for entry in entries) > 3 * 1024**3
            or any(
                entry.file_size > 512 * 1024**2
                or entry.is_dir()
                or (entry.external_attr >> 16) & 0o170000 == 0o120000
                for entry in entries
            )
        ):
            raise ValueError("DESKTOP_ARCHIVE_REJECTED")
        for name in names:
            relative_path(name)
        if archive.getinfo("manifest.json").file_size > 8 * 1024**2:
            raise ValueError("DESKTOP_MANIFEST_REJECTED")
        manifest = json.loads(archive.read("manifest.json"))
        expected = {
            "format": "ocote-ed25519-v1",
            "algorithm": "Ed25519",
            "key_id": hashlib.sha256(
                key.public_bytes(
                    serialization.Encoding.Raw,
                    serialization.PublicFormat.Raw,
                )
            ).hexdigest(),
            "zip_sha256": artifact_hash if artifact_hash is not None else digest(artifact),
            "manifest_sha256": hashlib.sha256(canonical(manifest)).hexdigest(),
        }
        if set(envelope) != {"payload", "signature"} or envelope["payload"] != expected:
            raise ValueError("DESKTOP_SIGNATURE_REJECTED")
        key.verify(base64.b64decode(envelope["signature"], validate=True), canonical(expected))
        if (
            manifest.get("application") != "OCOTE"
            or manifest.get("format") != 1
            or set(names) != {"manifest.json", *manifest["files"]}
        ):
            raise ValueError("DESKTOP_MANIFEST_REJECTED")
        for name, metadata in manifest["files"].items():
            check_cancelled()
            if artifact_hash is not None:
                if archive.getinfo(name).file_size != metadata["bytes"]:
                    raise ValueError("DESKTOP_PACKAGE_INTEGRITY")
                continue
            with archive.open(name) as stream:
                checksum = hashlib.sha256()
                while block := stream.read(1024 * 1024):
                    check_cancelled()
                    checksum.update(block)
                actual = checksum.hexdigest()
            if archive.getinfo(name).file_size != metadata["bytes"] or actual != metadata["sha256"]:
                raise ValueError("DESKTOP_PACKAGE_INTEGRITY")
    return manifest, expected["manifest_sha256"]


def bundle_manifest(directory):
    directory = Path(directory).absolute()
    if any((directory / name).exists() for name in ("failed.json", "building.json")):
        raise ValueError("DESKTOP_BOOTSTRAP_INCOMPLETE")
    expected = (directory / "desktop/offline-anchor.sha256").read_text().strip()
    manifest_path = directory / "offline-manifest.json"
    if len(expected) != 64 or digest(manifest_path) != expected:
        raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("format") != "ocote-desktop-offline-v1":
        raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")
    return manifest


def verify_bundle(directory):
    directory = Path(directory).absolute()
    manifest = bundle_manifest(directory)
    actual = {}
    for folder in ("python", "desktop", "delivery"):
        actual.update(
            {folder + "/" + name: item for name, item in tree_files(directory / folder).items()}
        )
    actual.pop("desktop/offline-anchor.sha256", None)
    for name in ("sbom.cdx.json", "runtime-inventory.json"):
        file = directory / name
        actual[name] = {"bytes": file.stat().st_size, "sha256": digest(file)}
    if manifest.get("format") != "ocote-desktop-offline-v1" or actual != manifest["files"]:
        raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")
    return manifest


def verify_launcher(directory):
    directory = plain_path(Path(directory).absolute())
    path = directory / "offline-manifest.json"
    if digest(path) != (directory / "desktop/offline-anchor.sha256").read_text().strip():
        raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("format") != "ocote-desktop-offline-v1":
        raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")
    for name in ("desktop/bootstrap.py", "desktop/launcher.py"):
        source = plain_path(directory / name)
        expected = manifest["files"][name]
        if source.stat().st_size != expected["bytes"] or digest(source) != expected["sha256"]:
            raise ValueError("DESKTOP_BOOTSTRAP_INTEGRITY")


class OpeningVerification:
    def __init__(self, directory, *, cache_directory=None):
        self.directory = Path(directory).absolute()
        self.bundle_scope = cache_directory is not None
        self.snapshot = self._snapshot()
        self.cached = cache_directory is not None
        if self.cached:
            self.manifest = bundle_manifest(self.directory)
            files = {**self.manifest["files"]}
            for name in ("offline-manifest.json", "desktop/offline-anchor.sha256"):
                path = self.directory / name
                files[name] = {"bytes": path.stat().st_size, "sha256": digest(path)}
            verified_tree(self.directory, files, cache_directory, snapshot=self.snapshot,
                          bundle_scope=True)
        else:
            self.manifest = verify_bundle(self.directory)
        if not self.cached and self._snapshot() != self.snapshot:
            raise ValueError("DESKTOP_OPENING_CHANGED")
        self.artifacts = {}

    def _snapshot(self):
        options = {"bundle_scope": True} if getattr(self, "bundle_scope", False) else {}
        return tree_files(self.directory, metadata_only=True, **options)

    def bundle(self, directory):
        if Path(directory).absolute() != self.directory:
            return verify_bundle(directory)
        if self._snapshot() != self.snapshot:
            raise ValueError("DESKTOP_OPENING_CHANGED")
        return self.manifest

    def artifact(self, artifact, signature, public):
        paths = tuple(Path(path).absolute() for path in (artifact, signature, public))
        for path in paths:
            plain_path(path)
        metadata = [path.stat() for path in paths[:2]]
        stamps = tuple((item.st_size, item.st_mtime_ns, item.st_ctime_ns, item.st_ino)
                       for item in metadata)
        key = (paths[:2], stamps, hashlib.sha256(paths[2].read_bytes()).hexdigest())
        if key not in self.artifacts:
            options = {}
            if self.cached and all(path.is_relative_to(self.directory) for path in paths[:2]):
                self.bundle(self.directory)
                name = paths[0].relative_to(self.directory).as_posix()
                options["artifact_hash"] = self.manifest["files"][name]["sha256"]
            self.artifacts[key] = verify_artifact(*paths, **options)
        return self.artifacts[key]


class VerifiedDistribution:
    def __init__(self, directory, manifest_hash, *, snapshot=None):
        self.directory = plain_path(Path(directory).absolute())
        self.manifest_hash = manifest_hash
        self.snapshot = snapshot if snapshot is not None else OpeningVerification._snapshot(self)

    def check(self, directory):
        if (Path(directory).absolute() != self.directory
                or OpeningVerification._snapshot(self) != self.snapshot):
            raise ValueError("DESKTOP_OPENING_CHANGED")
        return self.manifest_hash


def install_backend_bytecode(bundle, release):
    import importlib.abc
    import importlib.machinery
    import importlib.util
    import marshal
    from types import CodeType

    bundle, release = Path(bundle), Path(release)
    runtime_inventory = json.loads((bundle / "runtime-inventory.json").read_text())
    inventory = runtime_inventory.get("backend_bytecode", {})
    if not inventory:
        return None
    root = release / "backend"
    manifest = json.loads((release / "manifest.json").read_text())
    for name, item in inventory.items():
        relative_path(name)
        relative_path(item["cache"])
        if (not item["cache"].startswith("backend-bytecode/")
                or manifest["files"]["backend/" + name]["sha256"] != item["source_sha256"]):
            raise ValueError("DESKTOP_BACKEND_BYTECODE_SOURCE_REJECTED")

    class Loader(importlib.machinery.SourceFileLoader):
        def get_code(self, fullname):
            relative = Path(self.path).relative_to(root).as_posix()
            item = inventory[relative]
            content = plain_path((bundle / "desktop" / item["cache"]).absolute()).read_bytes()
            source = Path(self.path).read_bytes()
            if (hashlib.sha256(content).hexdigest() != item["sha256"]
                    or content[:8] != importlib.util.MAGIC_NUMBER + b"\x03\x00\x00\x00"
                    or content[8:16] != importlib.util.source_hash(source)):
                raise ImportError("DESKTOP_BACKEND_BYTECODE_REJECTED")
            result = marshal.loads(content[16:])
            if not isinstance(result, CodeType):
                raise ImportError("DESKTOP_BACKEND_BYTECODE_REJECTED")
            return result

    class Finder(importlib.abc.MetaPathFinder):
        def find_spec(self, fullname, path=None, target=None):
            if fullname.split(".")[0] not in {"app", "tools"}:
                return None
            spec = importlib.machinery.PathFinder.find_spec(fullname, path)
            if spec is None or spec.origin is None:
                return None
            source = Path(spec.origin)
            if source.is_relative_to(root) and source.relative_to(root).as_posix() in inventory:
                spec.loader = Loader(fullname, str(source))
                return spec
            return None

    finder = Finder()
    sys.meta_path.insert(0, finder)
    return finder


def activate_bundle(directory, *, opening=None, cache_directory=None):
    import site
    import sys

    directory = Path(directory).absolute()
    opening = opening or OpeningVerification(directory, cache_directory=cache_directory)
    if not opening.cached:
        opening.bundle(directory)
    sys.path.append(str(directory / "python/Lib/site-packages"))
    delivery = directory / "delivery"
    opening.artifact(
        delivery / "release.zip", delivery / "release.zip.sig", delivery / "public.pem"
    )
    site.main()
    return opening


def _windows_directory(path, create, *, repair=False):
    import ctypes
    from ctypes import wintypes

    pointer = ctypes.c_void_p
    security = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.restype = pointer
    kernel.CloseHandle.argtypes = [pointer]
    kernel.LocalFree.argtypes = [pointer]
    security.OpenProcessToken.argtypes = [pointer, wintypes.DWORD, ctypes.POINTER(pointer)]
    security.GetTokenInformation.argtypes = [
        pointer,
        ctypes.c_int,
        pointer,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
    ]
    security.ConvertSidToStringSidW.argtypes = [pointer, ctypes.POINTER(wintypes.LPWSTR)]
    security.ConvertStringSecurityDescriptorToSecurityDescriptorW.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        ctypes.POINTER(pointer),
        pointer,
    ]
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
    security.GetAce.argtypes = [pointer, wintypes.DWORD, ctypes.POINTER(pointer)]

    class Attributes(ctypes.Structure):
        _fields_ = [("length", wintypes.DWORD), ("descriptor", pointer), ("inherit", wintypes.BOOL)]

    kernel.CreateDirectoryW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(Attributes)]
    token, descriptor, acl, acl_descriptor = pointer(), pointer(), pointer(), pointer()
    owner = pointer()
    sid = wintypes.LPWSTR()
    if not security.OpenProcessToken(kernel.GetCurrentProcess(), 0x0008, ctypes.byref(token)):
        raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
    try:
        size = wintypes.DWORD()
        security.GetTokenInformation(token, 1, None, 0, ctypes.byref(size))
        if not ctypes.sizeof(pointer) <= size.value <= 65536:
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        buffer = ctypes.create_string_buffer(size.value)
        if not security.GetTokenInformation(
            token, 1, buffer, size.value, ctypes.byref(size)
        ) or not security.ConvertSidToStringSidW(pointer.from_buffer(buffer), ctypes.byref(sid)):
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        current_sid = sid.value
        if create:
            if not security.ConvertStringSecurityDescriptorToSecurityDescriptorW(
                "D:P(A;OICI;FA;;;" + current_sid + ")",
                1,
                ctypes.byref(descriptor),
                None,
            ):
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            attributes = Attributes(ctypes.sizeof(Attributes), descriptor, False)
            if not kernel.CreateDirectoryW(str(path), ctypes.byref(attributes)):
                if ctypes.get_last_error() != 183:
                    raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        if repair:
            if descriptor:
                kernel.LocalFree(descriptor)
                descriptor = pointer()
            if not security.ConvertStringSecurityDescriptorToSecurityDescriptorW(
                "D:P(A;OICI;FA;;;" + current_sid + ")", 1, ctypes.byref(descriptor), None
            ):
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            present, defaulted, replacement = wintypes.BOOL(), wintypes.BOOL(), pointer()
            security.GetSecurityDescriptorDacl.argtypes = [
                pointer, ctypes.POINTER(wintypes.BOOL), ctypes.POINTER(pointer),
                ctypes.POINTER(wintypes.BOOL),
            ]
            security.SetNamedSecurityInfoW.argtypes = [
                wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD, pointer, pointer, pointer, pointer,
            ]
            security.SetNamedSecurityInfoW.restype = wintypes.DWORD
            if not security.GetSecurityDescriptorDacl(
                descriptor, ctypes.byref(present), ctypes.byref(replacement),
                ctypes.byref(defaulted),
            ) or not present.value:
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            if security.SetNamedSecurityInfoW(
                str(path), 1, 0x80000004, None, None, replacement, None
            ):
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        if (
            security.GetNamedSecurityInfoW(
                str(path),
                1,
                5,
                ctypes.byref(owner),
                None,
                ctypes.byref(acl),
                None,
                ctypes.byref(acl_descriptor),
            )
            or not acl.value
        ):
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        owner_sid = wintypes.LPWSTR()
        if not owner.value or not security.ConvertSidToStringSidW(owner, ctypes.byref(owner_sid)):
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
        try:
            allowed = {current_sid, "S-1-5-18", "S-1-5-32-544"}
            if owner_sid.value == current_sid:
                allowed.add("S-1-3-4")
        finally:
            kernel.LocalFree(ctypes.cast(owner_sid, pointer))
        for index in range(ctypes.c_ushort.from_address(acl.value + 4).value):
            entry, entry_sid = pointer(), wintypes.LPWSTR()
            if not security.GetAce(acl, index, ctypes.byref(entry)):
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            kind = ctypes.c_ubyte.from_address(entry.value).value
            if kind == 1:
                continue
            if kind != 0 or not security.ConvertSidToStringSidW(
                pointer(entry.value + 8),
                ctypes.byref(entry_sid),
            ):
                raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            try:
                if entry_sid.value not in allowed:
                    raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
            finally:
                kernel.LocalFree(ctypes.cast(entry_sid, pointer))
    finally:
        if sid:
            kernel.LocalFree(ctypes.cast(sid, pointer))
        for value in (descriptor, acl_descriptor):
            if value:
                kernel.LocalFree(value)
        kernel.CloseHandle(token)


def private_directory(path):
    path = plain_path(Path(path).absolute())
    if not path.exists() and not path.parent.exists():
        private_directory(path.parent)
    if os.name == "nt":
        _windows_directory(path, not path.exists())
    else:
        path.mkdir(mode=0o700, exist_ok=True)
        if path.stat().st_mode & 0o077:
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
    if not path.is_dir():
        raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
    return path


def normal_directory(path):
    path = plain_path(Path(path).absolute())
    path.mkdir(parents=True, exist_ok=True)
    if not path.is_dir():
        raise ValueError("DESKTOP_PARENT_DIRECTORY_REJECTED")
    return path


def normalize_private(path):
    path = plain_path(Path(path).absolute())
    if not path.exists():
        raise ValueError("DESKTOP_PRIVATE_PATH_MISSING")
    if os.name == "nt":
        _windows_directory(path, False, repair=True)
    else:
        path.chmod(0o700 if path.is_dir() else 0o600)
    return path


def ensure_private(path):
    path = plain_path(Path(path).absolute())
    try:
        if os.name == "nt":
            _windows_directory(path, False)
        elif path.stat().st_mode & 0o077:
            raise ValueError("DESKTOP_PRIVATE_DIRECTORY_REJECTED")
    except ValueError as error:
        if str(error) != "DESKTOP_PRIVATE_DIRECTORY_REJECTED":
            raise
        normalize_private(path)
    return path


def normalize_profile(base):
    base = normal_directory(base)
    desktop = normal_directory(base / "desktop")
    home = base / "desktop-installation"
    targets = [desktop]
    if (desktop / "launcher.log").is_file():
        targets.append(desktop / "launcher.log")
    if home.exists():
        targets.append(home)
        for name in ("state", "tls", "app"):
            target = home / name
            if target.exists():
                targets.append(target)
    config = base / "desktop-config.json"
    if config.exists():
        targets.append(config)
    for target in targets:
        ensure_private(target)
    return base


def atomic_json(path, value):
    path = plain_path(Path(path).absolute())
    normal_directory(path.parent)
    temporary = path.with_name(uuid4().hex + ".tmp")
    try:
        with temporary.open("xb") as stream:
            normalize_private(temporary)
            stream.write(canonical(value))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


class StartupError(ValueError):
    def __init__(self, stage, error_code="UNAVAILABLE"):
        self.stage = stage
        self.error_code = error_code
        super().__init__("DESKTOP_UNAVAILABLE:" + stage + ":" + error_code)


def startup_check(stage, action):
    try:
        return action()
    except Exception as error:
        if getattr(error, "code", None):
            if getattr(error, "stage", None) not in {"DESKTOP_UPGRADE", "DESKTOP_REOPEN"}:
                error.stage = stage
            raise
        raise StartupError(stage, type(error).__name__.upper()) from None


def installation_state(directory, *, allow_maintenance=False):
    directory = Path(directory)
    if any(path.is_symlink() or path.is_junction() for path in (directory, *directory.parents)):
        raise ValueError("DESKTOP_STATE_LINKED")
    if not directory.exists():
        return "NEW"
    if not directory.is_dir() or any(
        (directory / name).exists()
        for name in (
            "local-failure.json",
        )
    ):
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    if (directory / "maintenance.json").exists() and not allow_maintenance:
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    sealed = directory / "sealed.json"
    if not sealed.is_file():
        entries = list(directory.iterdir())
        markers = [path for path in entries if path.name in {"prepared.json", "paired.json"}]
        if (not (directory / "maintenance.json").exists() and markers
                and all(path.is_file() and path.name in {
                    "prepared.json", "paired.json", "desktop-runtime.log",
                } for path in entries)):
            for path in markers:
                plain_path(path.absolute())
                value = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(value, dict) or value.get("state") != path.stem:
                    raise ValueError("DESKTOP_RECOVERY_REQUIRED")
            return "PREPARED"
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    plain_path(sealed.absolute())
    receipt = json.loads(sealed.read_text(encoding="utf-8"))
    if not isinstance(receipt, dict):
        raise ValueError("DESKTOP_STATE_INVALID")
    checkpoint = directory / "installing.json"
    if checkpoint.exists():
        plain_path(checkpoint.absolute())
        installing = json.loads(checkpoint.read_text(encoding="utf-8"))
        if (
            not isinstance(installing, dict)
            or receipt.get("state") != "sealed"
            or installing.get("state") != "installing"
            or not receipt.get("instance") or not receipt.get("request_id")
            or not receipt.get("head")
            or installing.get("instance") != receipt["instance"]
            or installing.get("request_id") != receipt["request_id"]
            or installing.get("target") != receipt["head"]
        ):
            raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    return "SEALED"


def reopen_prepared_state(directory):
    directory = Path(directory).absolute()
    if installation_state(directory) != "PREPARED":
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    private_directory(directory.parent)
    archive = directory.with_name("setup-reopen-" + uuid4().hex)
    directory.rename(archive)
    return archive


def prepare_release(artifact, signature, public_key, versions):
    manifest, identity = verify_artifact(artifact, signature, public_key)
    directory = plain_path(Path(versions).absolute()) / identity
    release = directory / "release"
    expected = {
        **manifest["files"],
        "manifest.json": {
            "bytes": len(canonical(manifest)),
            "sha256": hashlib.sha256(canonical(manifest)).hexdigest(),
        },
    }
    if directory.exists():
        if not (directory / "ready.json").is_file() or tree_files(release) != expected:
            raise ValueError("DESKTOP_RELEASE_RECOVERY_REQUIRED")
        return release
    private_directory(directory)
    private_directory(release)
    with zipfile.ZipFile(artifact) as archive:
        for name in manifest["files"]:
            target = release.joinpath(*relative_path(name).parts)
            private_directory(target.parent)
            with archive.open(name) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)
    atomic_json(release / "manifest.json", manifest)
    if tree_files(release) != expected:
        raise ValueError("DESKTOP_PACKAGE_INTEGRITY")
    atomic_json(directory / "ready.json", {"manifest_sha256": identity})
    return release


def validate_tls(directory, now=None):
    from cryptography import x509
    from cryptography.hazmat.primitives import serialization
    from cryptography.x509.oid import ExtendedKeyUsageOID

    directory = plain_path(Path(directory).absolute())
    if not directory.is_dir():
        raise ValueError("DESKTOP_TLS_REQUIRED")
    private_directory(directory)
    ca = x509.load_pem_x509_certificate((directory / "ca.crt").read_bytes())
    server = x509.load_pem_x509_certificate((directory / "server.crt").read_bytes())
    key = serialization.load_pem_private_key((directory / "server.key").read_bytes(), password=None)
    moment = now or datetime.now(UTC)
    if (
        ca == server
        or not ca.extensions.get_extension_for_class(x509.BasicConstraints).value.ca
        or server.extensions.get_extension_for_class(x509.BasicConstraints).value.ca
        or any(
            not cert.not_valid_before_utc <= moment < cert.not_valid_after_utc
            for cert in (ca, server)
        )
        or "localhost"
        not in server.extensions.get_extension_for_class(
            x509.SubjectAlternativeName,
        ).value.get_values_for_type(x509.DNSName)
        or ExtendedKeyUsageOID.SERVER_AUTH
        not in server.extensions.get_extension_for_class(
            x509.ExtendedKeyUsage,
        ).value
        or key.public_key().public_bytes(
            serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
        )
        != server.public_key().public_bytes(
            serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
        )
    ):
        raise ValueError("DESKTOP_TLS_REJECTED")
    ca.verify_directly_issued_by(ca)
    server.verify_directly_issued_by(ca)
    context = ssl.create_default_context(cafile=str(directory / "ca.crt"))
    context.load_cert_chain(str(directory / "server.crt"), str(directory / "server.key"))
    return ca


def runtime_tls_context(config):
    import ipaddress
    from uuid import UUID

    from cryptography import x509
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import ExtendedKeyUsageOID, ExtensionOID, NameOID

    local = config.local
    context = ssl.create_default_context(cafile=local["ca_file"])
    directory = Path(os.environ.get("LOCALAPPDATA", "")) / "OCOTE/desktop-installation/tls"
    expected = {
        "ca_file": directory / "ca.crt",
        "tls_certificate": directory / "server.crt",
        "tls_key": directory / "server.key",
    }
    if config.mode != "local" or any(
        Path(local[name]).absolute() != path.absolute() for name, path in expected.items()
    ):
        return context
    ca = startup_check("TLS_VERIFY", lambda: validate_tls(directory))
    server = x509.load_pem_x509_certificate(expected["tls_certificate"].read_bytes())
    if {item.oid for item in ca.extensions} != {
        ExtensionOID.BASIC_CONSTRAINTS, ExtensionOID.KEY_USAGE,
    } or {item.oid for item in server.extensions} != {
        ExtensionOID.BASIC_CONSTRAINTS, ExtensionOID.SUBJECT_ALTERNATIVE_NAME,
        ExtensionOID.EXTENDED_KEY_USAGE,
    }:
        return context
    names = ca.subject.get_attributes_for_oid(NameOID.COMMON_NAME)
    prefix = "OCOTE Desktop CA "
    if len(names) != 1 or not names[0].value.startswith(prefix):
        return context
    suffix = names[0].value[len(prefix):]
    try:
        legacy_name = len(suffix) == 32 and UUID(suffix).hex == suffix
    except ValueError:
        legacy_name = False
    if not legacy_name:
        return context
    ca_key, server_key = ca.public_key(), server.public_key()
    constraints = ca.extensions.get_extension_for_class(x509.BasicConstraints)
    usage = ca.extensions.get_extension_for_class(x509.KeyUsage)
    server_constraints = server.extensions.get_extension_for_class(x509.BasicConstraints)
    san = server.extensions.get_extension_for_class(x509.SubjectAlternativeName)
    purpose = server.extensions.get_extension_for_class(x509.ExtendedKeyUsage)
    if (
        not isinstance(ca_key, rsa.RSAPublicKey) or ca_key.key_size != 3072
        or not isinstance(server_key, rsa.RSAPublicKey) or server_key.key_size != 3072
        or ca.signature_hash_algorithm.name != "sha256"
        or server.signature_hash_algorithm.name != "sha256"
        or len(ca.subject) != 1
        or server.subject != x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "localhost")])
        or not constraints.critical or constraints.value.path_length != 0
        or not server_constraints.critical or server_constraints.value.path_length is not None
        or san.critical or purpose.critical
        or purpose.value != x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH])
        or not usage.critical
        or usage.value != x509.KeyUsage(False, False, False, False, False, True, True, False, False)
        or san.value != x509.SubjectAlternativeName([
            x509.DNSName("localhost"), x509.IPAddress(ipaddress.ip_address("127.0.0.1")),
            x509.IPAddress(ipaddress.ip_address("::1")),
        ])
    ):
        return context
    context.verify_flags &= ~ssl.VERIFY_X509_STRICT
    return context


def prepare_tls(directory):
    import ipaddress

    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

    directory = plain_path(Path(directory).absolute())
    if directory.exists():
        validate_tls(directory)
        return
    private_directory(directory)
    now = datetime.now(UTC)
    authority_key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    server_key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    authority = x509.Name(
        [x509.NameAttribute(NameOID.COMMON_NAME, "OCOTE Desktop CA " + uuid4().hex)]
    )
    ca = (
        x509.CertificateBuilder()
        .subject_name(authority)
        .issuer_name(authority)
        .public_key(authority_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=3650))
        .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
        .add_extension(
            x509.KeyUsage(False, False, False, False, False, True, True, False, False),
            critical=True,
        )
        .add_extension(
            x509.SubjectKeyIdentifier.from_public_key(authority_key.public_key()), critical=False
        )
        .add_extension(
            x509.AuthorityKeyIdentifier.from_issuer_public_key(authority_key.public_key()),
            critical=False,
        )
        .sign(authority_key, hashes.SHA256())
    )
    server = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "localhost")]))
        .issuer_name(authority)
        .public_key(server_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=397))
        .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
        .add_extension(
            x509.KeyUsage(True, False, True, False, False, False, False, False, False),
            critical=True,
        )
        .add_extension(
            x509.SubjectKeyIdentifier.from_public_key(server_key.public_key()), critical=False
        )
        .add_extension(
            x509.AuthorityKeyIdentifier.from_issuer_public_key(authority_key.public_key()),
            critical=False,
        )
        .add_extension(
            x509.SubjectAlternativeName(
                [
                    x509.DNSName("localhost"),
                    x509.IPAddress(ipaddress.ip_address("127.0.0.1")),
                    x509.IPAddress(ipaddress.ip_address("::1")),
                ]
            ),
            critical=False,
        )
        .add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False)
        .sign(authority_key, hashes.SHA256())
    )
    values = {
        "ca.crt": ca.public_bytes(serialization.Encoding.PEM),
        "server.crt": server.public_bytes(serialization.Encoding.PEM),
        "server.key": server_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
    }
    for name, content in values.items():
        with (directory / name).open("xb") as stream:
            stream.write(content)
    validate_tls(directory)


def trust_current_user_ca(directory, *, consent=False):
    if consent is not True:
        return False
    import ctypes
    from ctypes import wintypes

    from cryptography.hazmat.primitives import serialization

    certificate = validate_tls(directory).public_bytes(serialization.Encoding.DER)
    crypt = ctypes.WinDLL("crypt32", use_last_error=True)
    pointer = ctypes.c_void_p
    crypt.CertOpenStore.argtypes = [pointer, wintypes.DWORD, pointer, wintypes.DWORD, pointer]
    crypt.CertOpenStore.restype = pointer
    crypt.CertAddEncodedCertificateToStore.argtypes = [
        pointer,
        wintypes.DWORD,
        pointer,
        wintypes.DWORD,
        wintypes.DWORD,
        pointer,
    ]
    crypt.CertCloseStore.argtypes = [pointer, wintypes.DWORD]
    store = crypt.CertOpenStore(
        pointer(10),
        0,
        None,
        0x00010000 | 0x00004000,
        ctypes.cast(ctypes.c_wchar_p("ROOT"), pointer),
    )
    if not store:
        raise ValueError("DESKTOP_CA_STORE_REJECTED")
    try:
        buffer = ctypes.create_string_buffer(certificate)
        if not crypt.CertAddEncodedCertificateToStore(store, 1, buffer, len(certificate), 4, None):
            raise ValueError("DESKTOP_CA_STORE_REJECTED")
    finally:
        crypt.CertCloseStore(store, 0)
    return True


def configure_installed(bundle, base, *, update_sealed=None, opening=None):
    bundle, base = Path(bundle).absolute(), Path(base).absolute()
    startup_check("PRIVATE_DATA_ACL", lambda: normalize_profile(base))
    manifest = startup_check("RUNTIME_INVENTORY", lambda: (
        opening.manifest if opening is not None and opening.cached
        else opening.bundle(bundle) if opening is not None else verify_bundle(bundle)
    ))
    home = base / "desktop-installation"
    state, tls, config = home / "state", home / "tls", base / "desktop-config.json"
    if config.exists():
        startup_check("CONFIG_INVALID", lambda: plain_path(config))
        existing = startup_check("CONFIG_INVALID", lambda: json.loads(
            config.read_text(encoding="utf-8")
        ))
        if existing.get("mode") == "remote":
            return config, False
        from launcher import Configuration

        startup_check("CONFIG_INVALID", lambda: Configuration.parse(existing))
        from managed_update import pending_reopening

        pending = pending_reopening(base)
        if pending is not None:
            if update_sealed is None:
                raise StartupError("STATE_CLASSIFICATION", "RESUME_REQUIRED")
            update_sealed(pending)
            return configure_installed(bundle, base, update_sealed=update_sealed, opening=opening)
        selected_state = Path(existing["local"]["state_directory"])
        startup_check("STATE_CLASSIFICATION", lambda: installation_state(selected_state))
        if (home / "bootstrap.pending.json").exists():
            raise StartupError("STATE_CLASSIFICATION")
        if Path(existing["local"]["tls_key"]).parent == tls:
            startup_check("TLS_VERIFY", lambda: validate_tls(tls))
        from managed_update import commit_transition, plan_transition

        plan = startup_check("APP_MANIFEST", lambda: plan_transition(
            bundle, base, config, opening=opening
        ))
        if plan is not None:
            if plan["sealed"]:
                if update_sealed is None:
                    from launcher import DesktopError

                    raise DesktopError("UPGRADE_REQUIRED", "Se requiere actualizar antes de abrir.")
                plan["verified_reopening"] = update_sealed(plan)
            commit_transition(plan)
        phase = startup_check("STATE_CLASSIFICATION", lambda: installation_state(selected_state))
        if phase == "PREPARED":
            from launcher import Configuration, port_open

            if selected_state != state or port_open(Configuration.parse(existing).port):
                raise StartupError("STATE_CLASSIFICATION")
            startup_check("STATE_CLASSIFICATION", lambda: reopen_prepared_state(selected_state))
        return config, False
    installation_state(state)
    if (home / "bootstrap.pending.json").exists():
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    if home.exists():
        raise ValueError("DESKTOP_RECOVERY_REQUIRED")
    private_directory(home)
    atomic_json(home / "bootstrap.pending.json", {"state": "preparing"})
    delivery = bundle / "delivery"
    release = prepare_release(
        delivery / "release.zip",
        delivery / "release.zip.sig",
        delivery / "public.pem",
        base / "versions",
    )
    prepare_tls(tls)
    values = {
        "release_directory": str(release),
        "python_executable": str(bundle / "python/python.exe"),
        "state_directory": str(state),
        "artifact": str(delivery / "release.zip"),
        "signature": str(delivery / "release.zip.sig"),
        "public_key": str(delivery / "public.pem"),
        "ca_file": str(tls / "ca.crt"),
        "tls_certificate": str(tls / "server.crt"),
        "tls_key": str(tls / "server.key"),
    }
    atomic_json(config, {"mode": "local", "url": "https://localhost:8443", "local": values})
    atomic_json(home / "bootstrap.json", {"format": manifest["format"], "release": str(release)})
    (home / "bootstrap.pending.json").unlink()
    from managed_update import remember_binding

    remember_binding(bundle, base, config)
    return config, True
