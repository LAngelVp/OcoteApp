import base64
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


@pytest.fixture
def release_tools():
    path = Path(__file__).resolve().parents[2] / "packaging/ocote_release_tools.py"
    spec = importlib.util.spec_from_file_location("ocote_packaging_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def web_bootstrap():
    path = Path(__file__).resolve().parents[2] / "packaging/ocote_web_bootstrap.py"
    spec = importlib.util.spec_from_file_location("ocote_web_packaging_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_runtime_bytecode_is_checked_hash_and_reproducible(tmp_path, monkeypatch):
    import importlib.util
    import struct

    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "desktop"))
    spec = importlib.util.spec_from_file_location(
        "bytecode_builder_test", root / "desktop/installer/prepare_payload.py"
    )
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    inventories = []
    binaries = []
    for name in ("first", "second"):
        runtime = tmp_path / name
        source = runtime / "Lib/site-packages/synthetic.py"
        source.parent.mkdir(parents=True)
        source.write_bytes(b"VALUE = 42\n")
        inventory = builder.compile_runtime_bytecode(runtime)
        inventories.append(inventory)
        file = runtime / next(iter(inventory))
        content = file.read_bytes()
        assert content[:4] == importlib.util.MAGIC_NUMBER
        assert struct.unpack("<I", content[4:8])[0] == 3
        binaries.append(content)
    assert inventories[0] == inventories[1]
    assert binaries[0] == binaries[1]


def test_backend_bytecode_is_deterministic_source_bound_and_preserves_file(tmp_path, monkeypatch):
    import hashlib
    import importlib
    import json
    import zipfile

    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "desktop"))
    import bootstrap

    spec = importlib.util.spec_from_file_location(
        "backend_cache_builder", root / "desktop/installer/prepare_payload.py",
    )
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    artifact = tmp_path / "signed-synthetic.zip"
    sources = {"backend/app/__init__.py": b"", "backend/app/cache_sample.py": b"VALUE=42\n"}
    with zipfile.ZipFile(artifact, "w") as archive:
        for name, content in sources.items():
            archive.writestr(name, content)
    inventories = []
    for name in ("first", "second"):
        desktop = tmp_path / name / "desktop"
        desktop.mkdir(parents=True)
        inventories.append(builder.compile_backend_bytecode(artifact, desktop))
    assert inventories[0] == inventories[1]
    bundle = tmp_path / "first"
    (bundle / "runtime-inventory.json").write_text(json.dumps({"backend_bytecode": inventories[0]}))
    release = tmp_path / "release"
    for name, content in sources.items():
        path = release / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    (release / "manifest.json").write_text(json.dumps({"files": {
        name: {"sha256": hashlib.sha256(content).hexdigest()} for name, content in sources.items()
    }}))
    monkeypatch.syspath_prepend(str(release / "backend"))
    for name in list(sys.modules):
        if name == "app" or name.startswith("app."):
            monkeypatch.delitem(sys.modules, name)
    finder = bootstrap.install_backend_bytecode(bundle, release)
    try:
        module = importlib.import_module("app.cache_sample")
        assert module.VALUE == 42
        assert Path(module.__file__) == release / "backend/app/cache_sample.py"
    finally:
        sys.meta_path.remove(finder)
        sys.modules.pop("app.cache_sample", None)
        sys.modules.pop("app", None)


def public_key(path):
    key = Ed25519PrivateKey.generate()
    path.write_bytes(key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    ))
    return path


def test_promotion_retries_only_transient_permission_and_never_merges(release_tools, tmp_path):
    candidate, output = MagicMock(), tmp_path / "new-output"
    candidate.rename.side_effect = [PermissionError("busy"), PermissionError("busy"), None]
    waiting = MagicMock()
    release_tools.promote_directory(candidate, output, wait=waiting)
    assert candidate.rename.call_count == 3
    assert waiting.call_count == 2
    output.mkdir()
    with pytest.raises(FileExistsError):
        release_tools.promote_directory(candidate, output, wait=waiting)
    assert candidate.rename.call_count == 3


def test_technical_rotation_never_touches_receipts_or_evidence(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[2] / "desktop"))
    import bootstrap

    log = tmp_path / "launcher.log"
    receipt = tmp_path / "complete.json"
    log.write_bytes(b"x" * 2048)
    receipt.write_bytes(b"preserved authenticated receipt")
    bootstrap.rotate_technical_log(log, maximum=1024)
    assert not log.exists() and (tmp_path / "launcher.log.1").stat().st_size == 2048
    bootstrap.rotate_technical_log(receipt, maximum=1024)
    assert receipt.read_bytes() == b"preserved authenticated receipt"


def test_rendered_cmd_embeds_current_public_and_bootstrap_without_private_key(
    release_tools, tmp_path
):
    public = public_key(tmp_path / "approved.pem")
    output = tmp_path / "ocote-web-instalar.cmd"
    release_tools.render_web(output, public)
    content = output.read_bytes()
    assert b"\r\n" in content and b"py -3.13 -I -B" in content
    decoded = base64.b64decode("".join(
        line[10:] for line in content.decode("ascii").splitlines()
        if line.startswith("REM OCOTE:")
    )).decode("utf-8")
    assert release_tools.key_fingerprint(public) in decoded
    assert "PRIVATE KEY" not in decoded
    compile(decoded, "synthetic-rendered-bootstrap", "exec")
    assert 'call "%~dp0ocote-web-instalar.cmd" %*' in output.with_name(
        "ocote-cliente.cmd"
    ).read_text()
    with pytest.raises(ValueError):
        release_tools.render_web(output, public)


def test_web_rejects_wrong_public_before_reading_or_extracting_zip(
    web_bootstrap, tmp_path, monkeypatch
):
    (tmp_path / "ocote-v1.2.0-rc4.zip").write_bytes(b"synthetic; never executable")
    (tmp_path / "ocote-v1.2.0-rc4.zip.sig").write_text("{}")
    public_key(tmp_path / "ocote-release-public.pem")
    monkeypatch.setattr(web_bootstrap, "APPROVED_KEY_ID", "0" * 64, raising=False)
    boot = MagicMock()
    with pytest.raises(ValueError, match="incrustada"):
        web_bootstrap.verified_package(boot, tmp_path)
    boot.verify_artifact.assert_not_called()
    boot.prepare_release.assert_not_called()


def test_missing_keys_never_generates_them(release_tools, tmp_path, monkeypatch):
    monkeypatch.setenv("OCOTE_SIGNING_DIR", str(tmp_path))
    execute = MagicMock()
    monkeypatch.setattr(release_tools, "execute", execute)
    with pytest.raises(ValueError, match="Faltan"):
        release_tools.signing_inputs()
    execute.assert_not_called()
    assert not list(tmp_path.iterdir())


def test_dirty_checkout_blocks_build_before_keys_or_subprocesses(release_tools, monkeypatch):
    monkeypatch.setattr(release_tools, "execute", lambda *_args, **_kwargs: SimpleNamespace(
        stdout="?? packaging/build-web.sh\n"
    ))
    keys = MagicMock()
    monkeypatch.setattr(release_tools, "signing_inputs", keys)
    with pytest.raises(ValueError, match="limpio"):
        release_tools.build_release(SimpleNamespace(action="build-web", version="v1.2.0-rc4"))
    keys.assert_not_called()


def test_git_checkpoint_identifies_stage_without_disclosing_paths(release_tools, monkeypatch):
    execute = MagicMock(side_effect=[SimpleNamespace(stdout=""), SimpleNamespace(
        stdout=" M private/customer-secret.json\n"
    )])
    monkeypatch.setattr(release_tools, "execute", execute)
    with pytest.raises(release_tools.GitStateError, match="Etapa pytest.*limpio") as failure:
        release_tools.checked_execute(["synthetic-test"], "pytest", "approved")
    assert failure.value.stage == "pytest"
    assert "customer-secret" not in str(failure.value)
    assert execute.call_count == 2
    assert execute.call_args.args[0] == [
        "git", "status", "--porcelain", "--untracked-files=all", "--", "."
    ]


def test_clean_checkout_with_changed_head_still_blocks_promotion(release_tools, monkeypatch):
    monkeypatch.setattr(release_tools, "execute", MagicMock(side_effect=[
        SimpleNamespace(stdout=""), SimpleNamespace(stdout="changed\n")
    ]))
    with pytest.raises(release_tools.GitStateError, match="Etapa promotion.*HEAD cambio"):
        release_tools.git_clean("promotion", expected_commit="approved")


@pytest.mark.parametrize(
    "tamper", [None, "exe", "checksum", "version", "signature", "proof", "public", "commit"]
)
def test_installer_signature_binds_exact_exe_checksum_and_release(
    release_tools, tmp_path, tamper
):
    import json

    from cryptography.exceptions import InvalidSignature

    key = Ed25519PrivateKey.generate()
    private = tmp_path / "private.pem"
    private.write_bytes(key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ))
    public = tmp_path / "public.pem"
    public.write_bytes(key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo,
    ))
    executable = tmp_path / "OCOTE-Setup.exe"
    executable.write_bytes(b"MZ synthetic installer; never execute")
    (tmp_path / "build-proof.json").write_text('{"synthetic": true}')
    checksum = executable.with_name("OCOTE-Setup.exe.sha256")
    checksum.write_text(release_tools.bootstrap().digest(executable) + "  OCOTE-Setup.exe\n")
    signature = release_tools.sign_installer(
        executable, private, public, "v1.2.0-rc11", "approved"
    )
    if tamper == "exe":
        executable.write_bytes(b"MZ altered; never execute")
    elif tamper == "checksum":
        checksum.write_text("0" * 64 + "  OCOTE-Setup.exe\n")
    elif tamper == "signature":
        envelope = json.loads(signature.read_text())
        envelope["signature"] = base64.b64encode(bytes(64)).decode("ascii")
        signature.write_text(json.dumps(envelope))
    elif tamper == "proof":
        (tmp_path / "build-proof.json").write_text('{"synthetic": false}')
    elif tamper == "public":
        public_key(public)
    version = "v1.2.0-rc12" if tamper == "version" else "v1.2.0-rc11"
    commit = "changed" if tamper == "commit" else "approved"
    if tamper:
        with pytest.raises((ValueError, InvalidSignature)):
            release_tools.verify_installer(executable, signature, public, version, commit)
    else:
        proof = release_tools.verify_installer(executable, signature, public, version, "approved")
        assert proof["bytes"] == executable.stat().st_size
        assert proof["commit"] == "approved"
        assert proof["key_id"] == release_tools.key_fingerprint(public)


def test_existing_inputs_require_force_without_writes(release_tools, tmp_path, monkeypatch):
    destination = tmp_path / "python31312"
    destination.mkdir()
    marker = destination / "preserved"
    marker.write_bytes(b"original inputs")
    monkeypatch.setattr(release_tools, "builder", MagicMock())
    execute = MagicMock()
    monkeypatch.setattr(release_tools, "execute", execute)
    with pytest.raises(ValueError, match="--force"):
        release_tools.prepare_inputs(SimpleNamespace(inputs=destination, force=False))
    execute.assert_not_called()
    assert marker.read_bytes() == b"original inputs"


def test_desktop_update_delegates_to_verified_upgrade_and_reopen(tmp_path, monkeypatch):
    import json
    from uuid import uuid4

    from tools import delivery_desktop

    state = tmp_path / "state"
    identity = str(uuid4())
    config = SimpleNamespace(origin="https://localhost:8443", local={
        "state_directory": str(state), "release_directory": str(tmp_path / "release"),
        "artifact": str(tmp_path / "app.zip"), "signature": str(tmp_path / "app.sig"),
        "public_key": str(tmp_path / "pub.pem"), "ca_file": str(tmp_path / "ca.crt"),
    })
    (tmp_path / "app.zip").write_bytes(b"synthetic artifact")
    sealed = {
        "instance": identity, "auth_origin": config.origin,
        "connection": {"mode": "local", "host": "127.0.0.1", "approved_address": "127.0.0.1",
                       "port": 5432, "database": "ocoteAppDatabase",
                       "runtime_role": "ocote_runtime", "migrator_role": "ocote_migrador",
                       "sslmode": "disable", "ca_pem": "", "runtime_password": "sealed-old"},
        "portable_postgres": {"data_directory": str(state / "postgres-data"), "port": 5432},
    }
    monkeypatch.setattr(
        delivery_desktop, "read_bootstrap", lambda _state: json.loads(json.dumps(sealed))
    )
    monkeypatch.setattr(delivery_desktop, "verify_directory", lambda _root: None)
    digest = delivery_desktop.sha((tmp_path / "app.zip").read_bytes())
    monkeypatch.setattr(delivery_desktop, "verify_signature", lambda *_args: {"zip_sha256": digest})
    upgrade = MagicMock(return_value={"state": "verified_pending_reopening"})
    reopening = MagicMock(return_value={"state": "reopened"})
    monkeypatch.setattr(delivery_desktop, "upgrade", upgrade)
    monkeypatch.setattr(delivery_desktop, "reopen", reopening)
    preflight = MagicMock()
    isolated = MagicMock()
    isolated.return_value.__enter__.return_value = "ocote_f2_restore_" + "a" * 32
    monkeypatch.setattr(delivery_desktop, "preflight_credentials", preflight)
    monkeypatch.setattr(delivery_desktop, "isolated_restore", isolated)
    monkeypatch.setattr(delivery_desktop.psycopg, "connect", MagicMock(
        side_effect=AssertionError("Unit test cannot connect to PostgreSQL")
    ))
    owner = MagicMock()
    credentials = {"operator": "Synthetic operator", "runtime_password": "runtime-secret",
                   "migrator_password": "migrator-secret"}
    evidence = tmp_path / "evidence"
    delivery_desktop.desktop_update(config, evidence, credentials, owner)
    owner.observe.assert_called_once()
    preflight.assert_called_once()
    isolated.assert_called_once()
    isolated.return_value.__exit__.assert_called_once()
    assert upgrade.call_args.kwargs["restore_database"].startswith("ocote_f2_restore_")
    assert len(upgrade.call_args.kwargs["restore_database"].removeprefix("ocote_f2_restore_")) == 32
    assert upgrade.call_args.kwargs["maintenance"] == state / "maintenance.json"
    delivery_desktop.desktop_update(config, evidence, credentials, owner, reopening=True)
    assert reopening.call_args.kwargs["expected_instance"] == identity
    assert reopening.call_args.kwargs["receipt"] == evidence / "complete.json"


def test_desktop_upgrade_helper_is_in_signed_package_inventory():
    import inspect

    from tools import delivery

    assert '"delivery_desktop.py"' in inspect.getsource(delivery.inventory)


@pytest.mark.parametrize("active", [False, True])
def test_prepare_to_install_uses_new_temporary_helper_not_legacy_apps(
    tmp_path, monkeypatch, active
):
    import importlib
    import os

    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "desktop"))
    maintenance = importlib.import_module("installer_maintenance")
    base = tmp_path / "LocalAppData"
    programs = base / "Programs/OCOTE Desktop"
    for version in ("1.2.0-rc5", "1.2.0-rc6"):
        folder = programs / version
        folder.mkdir(parents=True)
        (folder / "unins000.exe").write_bytes(b"synthetic; never execute")
        assert not (folder / "desktop/installer_maintenance.py").exists()
    payload = tmp_path / "installer-temp/ocote-maintenance"
    (payload / "desktop").mkdir(parents=True)
    for name in ("installer_maintenance.py", "bootstrap.py", "launcher.py",
                 "managed_update.py", "runtime_host.py"):
        (payload / "desktop" / name).write_bytes((root / "desktop" / name).read_bytes())
    maintenance.bootstrap.atomic_json(payload / "offline-manifest.json", {
        "format": "ocote-desktop-offline-v1", "files": maintenance.bootstrap.tree_files(payload),
    })
    (payload / "desktop/offline-anchor.sha256").write_text(
        maintenance.bootstrap.digest(payload / "offline-manifest.json"),
    )
    monkeypatch.setattr(maintenance.shutil, "disk_usage", lambda _path: SimpleNamespace(
        free=10 * 1024**3,
    ))
    order = []
    monkeypatch.setenv("LOCALAPPDATA", str(base))
    monkeypatch.setattr(sys, "argv", [str(payload / "desktop/installer_maintenance.py"),
                                    "prepare", "--payload", str(payload)])
    monkeypatch.setattr(
        maintenance.bootstrap, "prepare_release", lambda *_args: payload / "release"
    )
    monkeypatch.setattr(maintenance, "preserve_binding", lambda *_args: None)
    def stop_requested(_base):
        if active:
            order.append("STOP")
        return active

    monkeypatch.setattr(maintenance, "request_launcher_stop", stop_requested)
    monkeypatch.setattr(maintenance, "managed_processes", lambda *_args: [])
    monkeypatch.setattr(maintenance, "stop_owned_postgres", lambda *_args: order.append("pg_stop"))
    monkeypatch.setattr(maintenance, "known_folder", lambda _identity: tmp_path / "shortcuts")
    uninstall = MagicMock(side_effect=lambda *_args, **_options: order.append("uninstall"))
    monkeypatch.setattr(maintenance.subprocess, "run", uninstall)
    maintenance.main()
    assert not (programs / "1.2.0-rc5").exists()
    assert not (programs / "1.2.0-rc6").exists()
    assert order.count("uninstall") == 0
    if not active:
        assert order[0] == "pg_stop"
    else:
        assert order[0] == "STOP"
    uninstall.assert_not_called()
    assert os.environ["LOCALAPPDATA"] == str(base)


def test_working_tree_pilot_keeps_source_fingerprint_gate(release_tools, monkeypatch):
    from types import SimpleNamespace

    monkeypatch.setattr(release_tools, "WORKING_TREE_PROOF", "approved-synthetic-source")
    monkeypatch.setattr(release_tools, "working_tree_proof", lambda: "approved-synthetic-source")
    monkeypatch.setattr(release_tools, "execute", lambda arguments, **_kwargs: SimpleNamespace(
        stdout=" M desktop/launcher.py\n" if "status" in arguments else "synthetic-head",
    ))
    assert release_tools.git_clean() == "synthetic-head"
    monkeypatch.setattr(release_tools, "working_tree_proof", lambda: "changed-source")
    with pytest.raises(release_tools.GitStateError, match="fuentes cambiaron"):
        release_tools.git_clean("payload", expected_commit="synthetic-head")


def test_render_checks_python_before_decoding_the_payload(release_tools, tmp_path):
    public = public_key(tmp_path / "approved.pem")
    output = tmp_path / "ocote-web-instalar.cmd"
    release_tools.render_web(output, public)
    content = output.read_text()
    assert content.index("sys.version_info[:3]==(3,13,12)") < content.index("base64.b64decode")
    assert "keygen" not in content
    assert sys.version_info[:2] == (3, 13)