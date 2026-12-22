import importlib.util
import io
import zipfile
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from app.core.errors import CommandError
from app.core.evidence import (
    BASE_TYPES,
    CATALOG,
    IMAGE_TYPES,
    MAX_BYTES,
    ODF,
    OOXML,
    allowed_types,
    validate_content,
)


def office(kind, extra=None):
    part, document_type, namespace, element = OOXML[kind]
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/'
            'package/2006/content-types"><Override PartName="/' + part + '" ContentType="'
            'application/vnd.openxmlformats-officedocument.' + document_type
            + '.main+xml"/></Types>')
        archive.writestr("_rels/.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/'
            'package/2006/relationships"><Relationship Id="r1" Target="' + part
            + '" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
            'officeDocument"/></Relationships>')
        archive.writestr(part, '<' + element + ' xmlns="' + namespace + '"/>')
        for name, content in (extra or {}).items():
            archive.writestr(name, content)
    return stream.getvalue()


@pytest.mark.parametrize("kind", ["docx", "xlsx", "pptx", "csv", "txt"])
def test_enabled_curated_file_content_passes_and_disabled_fails(kind):
    content = office(kind) if kind in OOXML else b"name,value\nsynthetic,1\n"
    expected = CATALOG[kind][1]
    assert validate_content(content, "file." + kind, expected, MAX_BYTES, [kind]) == expected
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file." + kind, CATALOG[kind][1], MAX_BYTES)
    with pytest.raises(CommandError, match="PAYLOAD_TOO_LARGE"):
        validate_content(content, "file." + kind, CATALOG[kind][1], len(content) - 1, [kind])


@pytest.mark.parametrize("values", [[], ["exe"], ["pdf", "pdf"], "pdf", [1]])
def test_empty_arbitrary_or_duplicate_policy_is_rejected(values):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_POLICY"):
        allowed_types(values)


def test_browser_mime_does_not_override_curated_validated_content():
    assert validate_content(b"name,value\nsynthetic,1", "data.csv", "application/vnd.ms-excel",
                            MAX_BYTES, ["csv"]) == "text/csv"
    assert validate_content(office("docx"), "document.docx", "application/zip",
                            MAX_BYTES, ["docx"]) == CATALOG["docx"][1]


def test_renamed_macro_relationship_is_rejected_even_with_generic_binary_name():
    content = office("docx", {"word/custom.bin": b"disguised macro",
        "word/_rels/document.xml.rels": '<Relationships xmlns="http://schemas.openxmlformats.org/'
        'package/2006/relationships"><Relationship Id="rVba" Target="custom.bin" '
        'Type="http://schemas.microsoft.com/office/2006/relationships/vbaProject"/></Relationships>'})
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file.docx", CATALOG["docx"][1], MAX_BYTES, ["docx"])


@pytest.mark.parametrize("kind", ["docx", "xlsx", "pptx"])
@pytest.mark.parametrize("extra", [{"word/vbaProject.bin": b"macro"}, {"../escape": b"x"},
                                   {"/absolute": b"x"}, {"word/bomb": b"x" * 1000000}])
def test_unsafe_office_is_rejected(kind, extra):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(office(kind, extra), "file." + kind, CATALOG[kind][1], MAX_BYTES, [kind])


@pytest.mark.parametrize("content", [b"disguised", b"\x00hidden", b"\xffinvalid"])
def test_disguised_office_and_invalid_utf8_fail(content):
    for kind in ("docx", "txt", "csv") if content != b"disguised" else ("docx",):
        with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
            validate_content(content, "file." + kind, CATALOG[kind][1], MAX_BYTES, [kind])


def test_0014_is_additive_and_no_grants_or_historical_rewrites():
    path = Path(__file__).parents[1] / "alembic/versions/20261221_0014_evidence_policy.py"
    spec = importlib.util.spec_from_file_location("f14_migration", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    executed = MagicMock()
    original = module.op
    module.op = MagicMock(execute=executed)
    try:
        module.upgrade()
    finally:
        module.op = original
    text = "\n".join(call.args[0] for call in executed.call_args_list)
    assert module.revision == "20261221_0014" and module.down_revision == "20261221_0013"
    assert "ON CONFLICT(key) DO NOTHING" in text and "10485760" in text
    assert "GRANT " not in text and "UPDATE system_settings" not in text
    assert list(BASE_TYPES) == ["pdf", "png", "jpeg"]


def test_0015_catalog_matches_curated_backend_and_preserves_base_and_historical_rows():
    path = Path(__file__).parents[1] / "alembic/versions/20261221_0015_evidence_catalog.py"
    spec = importlib.util.spec_from_file_location("f15_migration", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    executed = MagicMock()
    module.op = MagicMock(execute=executed)
    module.upgrade()
    text = "\n".join(call.args[0] for call in executed.call_args_list)
    assert module.revision == "20261221_0015" and module.down_revision == "20261221_0014"
    assert len(module.CODES) == len(CATALOG) == len(module.MIMES) == 21
    assert module.CODES == list(CATALOG)
    assert module.MIMES == [value[1] for value in CATALOG.values()]
    assert "BETWEEN 1 AND 21" in text and "10485760" in text
    assert all(word not in text for word in ("GRANT ", "INSERT ", "UPDATE ", "DELETE "))


@pytest.mark.parametrize("provider", ["s3", "azure_blob"])
def test_external_policy_intersection_and_smallest_limit(provider):
    from types import SimpleNamespace

    from app.core.evidence import policy_metadata

    store = SimpleNamespace(allowed_mime=[CATALOG["docx"][1]], client=SimpleNamespace(
        config={"provider": provider, "evidence_max_bytes": 1024}))
    settings = {"evidence_allowed_types": ["pdf", "docx"], "evidence_max_bytes": 2048}
    policy = policy_metadata(settings, store)
    assert policy["accept"] == ".docx" and policy["upload_limit_bytes"] == 1024
    assert [item["code"] for item in policy["allowed_types"]] == ["docx"]
    settings["evidence_allowed_types"] = ["pdf"]
    assert policy_metadata(settings, store)["allowed_types"] == []


def test_policy_schema_is_curated_nonempty_and_size_bounded():
    from pydantic import ValidationError

    from app.schemas.enterprise import EvidencePolicyWrite

    body = {"allowed_types": ["pdf", "docx"], "evidence_max_bytes": 2048,
            "expected_version": 1, "expected_size_version": 2,
            "reason": "Synthetic policy change", "current_password": "synthetic"}
    assert EvidencePolicyWrite(**body).evidence_max_bytes == 2048
    for changed in ({"allowed_types": []}, {"allowed_types": ["pdf", "pdf"]},
                    {"allowed_types": ["exe"]}, {"evidence_max_bytes": MAX_BYTES + 1}):
        with pytest.raises((ValidationError, CommandError)):
            EvidencePolicyWrite(**(body | changed))


def test_preservation_allows_only_new_default_policy_and_preserves_old_settings():
    import json

    from tools import delivery_support

    support = delivery_support.load_support()
    old = json.dumps({"key": "evidence_max_bytes", "value": 2048})
    before = {"rows": {"system_settings": [old]}}
    new = {"key": "evidence_allowed_types", "value": ["pdf", "png", "jpeg"],
           "version": 1, "updated_by": None}
    after = {"rows": {"system_settings": before["rows"]["system_settings"] + [json.dumps(new)]}}
    support.preserved(before, after)
    for altered in (new | {"value": ["docx"]}, new | {"version": 2}):
        with pytest.raises(RuntimeError):
            support.preserved(before, {"rows": {"system_settings": [json.dumps(altered)]}})


def test_admin_policy_updates_both_versioned_settings_and_audits(monkeypatch):
    from datetime import UTC, datetime
    from types import SimpleNamespace
    from uuid import uuid4

    from app.models.identity import SystemSetting
    from app.schemas.enterprise import EvidencePolicyWrite
    from app.services import administration, enterprise

    moment = datetime.now(UTC)
    rows = [SystemSetting(id=uuid4(), key=key, value=value, version=2,
                          created_at=moment, updated_at=moment)
            for key, value in (("evidence_allowed_types", ["pdf"]), ("evidence_max_bytes", 2048))]
    db = MagicMock()
    db.scalars.side_effect = [rows, rows]
    authenticated = MagicMock()
    audited = MagicMock()
    monkeypatch.setattr(enterprise, "reauthenticate", authenticated)
    monkeypatch.setattr(administration, "audit_change", audited)
    body = EvidencePolicyWrite(allowed_types=["txt"], evidence_max_bytes=1024,
        expected_version=2, expected_size_version=2, current_password="synthetic",
        reason="Synthetic policy update")
    result = enterprise.save_evidence_policy(db, body, None, SimpleNamespace(id=uuid4()))
    assert result["allowed_types"] == ["txt"] and result["evidence_max_bytes"] == 1024
    assert result["version"] == result["size_version"] == 3
    authenticated.assert_called_once()
    assert audited.call_count == 2
    db.scalars.side_effect = [rows]
    with pytest.raises(CommandError, match="VERSION_CONFLICT"):
        enterprise.save_evidence_policy(db, body, None, SimpleNamespace(id=uuid4()))
    assert audited.call_count == 2


@pytest.mark.parametrize("kind", ["docx", "xlsx", "pptx", "csv", "txt"])
def test_attach_new_format_uses_active_provider_and_canonical_mime(monkeypatch, kind):
    from datetime import UTC, datetime
    from types import SimpleNamespace
    from uuid import uuid4

    from app.models.operations import EvidenceFile
    from app.services import evidence as service

    content = office(kind) if kind in OOXML else b"name,value\nsynthetic,1"
    user = SimpleNamespace(id=uuid4(), role="colaborador")
    task = SimpleNamespace(id=uuid4(), version=7)
    request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
    db = MagicMock()
    db.info = {}
    storage = SimpleNamespace(publish=MagicMock(return_value=("a" * 32, "b" * 64, "ClamAV 1.0")),
                              path=lambda _key: Path("synthetic-object"))
    monkeypatch.setattr(service.service, "configuration", lambda _db: {
        "evidence_allowed_types": [kind], "evidence_max_bytes": MAX_BYTES})
    monkeypatch.setattr(service.service, "task_context", lambda *_args: (
        SimpleNamespace(status="active"), SimpleNamespace(department_id=uuid4()), task, None))
    monkeypatch.setattr(service.service, "open_task", lambda *_args: None)
    monkeypatch.setattr(service.service, "state", lambda _task: {"version": 7})
    monkeypatch.setattr(service.service, "instant", lambda _db: datetime.now(UTC))
    monkeypatch.setattr(service.service, "task_view", lambda *_args: {"version": task.version})
    monkeypatch.setattr(service, "store", lambda *_args, **_options: storage)
    monkeypatch.setattr(service, "audit", MagicMock())
    service.attach(db, user, task.id, 7, content, "file." + kind,
                   "application/octet-stream", request)
    storage.publish.assert_called_once_with(content)
    record = next(call.args[0] for call in db.add.call_args_list
                  if isinstance(call.args[0], EvidenceFile))
    assert record.media_type == CATALOG[kind][1] and task.version == 8


def odf(kind, extra=None, scripts="", manifest_entries=""):
    stream = io.BytesIO()
    office_namespace = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"
    manifest_namespace = "urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("mimetype", CATALOG[kind][1], compress_type=zipfile.ZIP_STORED)
        archive.writestr("content.xml", '<office:document-content xmlns:office="'
            + office_namespace + '"><office:scripts>' + scripts + '</office:scripts><office:body>'
            '<office:' + ODF[kind] + '/></office:body></office:document-content>')
        archive.writestr("META-INF/manifest.xml", '<manifest:manifest xmlns:manifest="'
            + manifest_namespace + '"><manifest:file-entry manifest:full-path="/" '
            'manifest:media-type="' + CATALOG[kind][1] + '"/>' + manifest_entries
            + '</manifest:manifest>')
        for name, content in (extra or {}).items():
            archive.writestr(name, content)
    return stream.getvalue()


def new_content(kind):
    if kind in IMAGE_TYPES:
        from PIL import Image

        stream = io.BytesIO()
        with Image.new("RGB", (4, 3), color="green") as image:
            image.save(stream, format=IMAGE_TYPES[kind])
        return stream.getvalue()
    if kind in ODF:
        return odf(kind)
    return {"md": b"# Documentation\nUTF-8 text", "rtf": b"{\\rtf1\\ansi Synthetic text}",
            "log": b"INFO synthetic log", "tsv": b"name\tvalue\nrow\t1", "json": b'{"key":1}',
            "yaml": b"key: value\n", "xml": b"<record><value>1</value></record>"}[kind]


NEW_TYPES = ["webp", "gif", "tiff", "odt", "ods", "odp", "md", "rtf", "log", "tsv",
             "json", "yaml", "xml"]


@pytest.mark.parametrize("kind", NEW_TYPES)
@pytest.mark.parametrize("mime", ["", "text/plain", "application/octet-stream"])
def test_new_formats_validate_content_and_normalize_windows_mime(kind, mime):
    content = new_content(kind)
    extension = CATALOG[kind][2][0]
    actual = validate_content(content, "file" + extension, mime, MAX_BYTES, [kind])
    assert actual == CATALOG[kind][1]
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file" + extension, mime, MAX_BYTES)


@pytest.mark.parametrize("kind", NEW_TYPES)
@pytest.mark.parametrize("content", [b"\x00disguised", b"\xffinvalid"])
def test_new_formats_reject_disguised_or_invalid_content(kind, content):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file" + CATALOG[kind][2][0], "text/plain", MAX_BYTES, [kind])


@pytest.mark.parametrize("kind", list(ODF))
@pytest.mark.parametrize("extra", [{"Basic/module.xml": b"macro"}, {"Scripts/script.py": b"script"},
                                   {"../escape": b"x"}, {"bad/zipbomb": b"x" * 1000000}])
def test_odf_macros_scripts_and_dangerous_paths_are_rejected(kind, extra):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(odf(kind, extra), "file." + kind, "", MAX_BYTES, [kind])


def test_odf_wrong_type_and_inline_script_are_rejected():
    for content, kind in ((odf("odt"), "ods"),
                          (odf("odt", scripts='<office:script>macro</office:script>'), "odt")):
        with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
            validate_content(content, "file." + kind, "", MAX_BYTES, [kind])


@pytest.mark.parametrize("mime", ["application/vnd.sun.star.basic", "application/x-python"])
def test_odf_manifest_scripts_are_rejected_with_generic_payload_name(mime):
    entry = '<manifest:file-entry manifest:full-path="assets/payload.bin" manifest:media-type="'
    content = odf("odt", {"assets/payload.bin": b"script"}, manifest_entries=entry + mime + '"/>')
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file.odt", "", MAX_BYTES, ["odt"])


@pytest.mark.parametrize("kind,content", [
    ("json", b'{"broken":}'), ("json", b'{"value":NaN}'), ("xml", b"<unclosed>"),
    ("xml", b'<!DOCTYPE x [<!ENTITY external SYSTEM "file:///forbidden">]><x>&external;</x>'),
    ("rtf", b"not RTF"),
])
def test_structured_data_rejects_malformed_json_rtf_and_xml_entities(kind, content):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(content, "file." + kind, "text/plain", MAX_BYTES, [kind])


@pytest.mark.parametrize("kind", list(IMAGE_TYPES))
def test_images_reject_correct_magic_with_damaged_structure(kind):
    content = new_content(kind)
    damaged = content[:16] + (b";" if kind == "gif" else b"")
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(damaged, "file" + CATALOG[kind][2][0], "", MAX_BYTES, [kind])


def test_image_dimensions_are_bounded():
    from PIL import Image

    stream = io.BytesIO()
    with Image.new("RGB", (4097, 1)) as image:
        image.save(stream, format="TIFF")
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(stream.getvalue(), "file.tiff", "", MAX_BYTES, ["tiff"])


def test_all_21_policy_codes_are_unique_and_schema_accepts_no_arbitrary_type():
    from pydantic import ValidationError

    from app.schemas.enterprise import EvidencePolicyWrite

    body = {"allowed_types": list(CATALOG), "evidence_max_bytes": MAX_BYTES,
            "expected_version": 1, "expected_size_version": 1,
            "current_password": "synthetic", "reason": "Synthetic full catalog policy"}
    result = EvidencePolicyWrite(**body)
    assert len(result.allowed_types) == len(set(result.allowed_types)) == 21
    assert BASE_TYPES == ("pdf", "png", "jpeg")
    with pytest.raises(ValidationError):
        EvidencePolicyWrite(**(body | {"allowed_types": list(CATALOG) + ["exe"]}))


@pytest.mark.parametrize("kind,suffix", [("tiff", ".tiff"), ("yaml", ".yml")])
def test_alternate_curated_extensions_normalize_to_same_mime(kind, suffix):
    assert validate_content(new_content(kind), "file" + suffix, "text/plain", MAX_BYTES,
                            [kind]) == CATALOG[kind][1]


def test_rtf_active_objects_are_rejected():
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(b"{\\rtf1{\\object\\objdata 0123}}", "file.rtf", "text/plain",
                         MAX_BYTES, ["rtf"])


@pytest.mark.parametrize("suffix", [".doc", ".xls", ".ppt", ".docm", ".xlsm", ".pptm",
                                    ".exe", ".js", ".html", ".svg", ".zip", ".rar", ".7z"])
def test_permanently_forbidden_extensions_never_enter_the_curated_catalog(suffix):
    with pytest.raises(CommandError, match="INVALID_EVIDENCE_TYPE"):
        validate_content(b"synthetic", "file" + suffix, "text/plain", MAX_BYTES, list(CATALOG))


@pytest.mark.parametrize("remote", [False, True])
@pytest.mark.parametrize("kind", ["md", "xml", "json"])
def test_downloads_are_attachments_and_nosniff_for_local_and_remote_data(
    monkeypatch, tmp_path, remote, kind,
):
    from types import SimpleNamespace
    from uuid import uuid4

    from app.routers import execution

    path = tmp_path / ("file." + kind)
    path.write_bytes(new_content(kind))
    record = SimpleNamespace(id=uuid4(), task_id=uuid4(), media_type=CATALOG[kind][1],
                             original_name="file." + kind)
    monkeypatch.setattr(execution.evidence, "available", lambda *_args:
                        (record, path.read_bytes() if remote else path))
    monkeypatch.setattr(execution, "audit", MagicMock())
    response = execution.download(record.id, None, SimpleNamespace(id=uuid4()), MagicMock())
    assert response.headers["content-disposition"].startswith("attachment;")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["content-type"].startswith(CATALOG[kind][1])