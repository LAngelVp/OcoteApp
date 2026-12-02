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


def public_key(path):
    key = Ed25519PrivateKey.generate()
    path.write_bytes(key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    ))
    return path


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


def test_render_checks_python_before_decoding_the_payload(release_tools, tmp_path):
    public = public_key(tmp_path / "approved.pem")
    output = tmp_path / "ocote-web-instalar.cmd"
    release_tools.render_web(output, public)
    content = output.read_text()
    assert content.index("sys.version_info[:3]==(3,13,12)") < content.index("base64.b64decode")
    assert "keygen" not in content
    assert sys.version_info[:2] == (3, 13)