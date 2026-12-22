import json
from contextlib import contextmanager, nullcontext
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import UUID, uuid4

import pytest

from app.core.errors import CommandError
from app.services.installation import HEAD, canonical
from tools import delivery_recovery as recovery
from tools import delivery_support, delivery_upgrade


class CatalogConnection:
    def __init__(self, failure=None):
        self.name = None
        self.failure = failure

    def execute(self, query, values=()):
        if isinstance(query, str) and query.startswith("SELECT i.indisunique"):
            self.name = values[0]
            result = (self.failure != "shape", False, True, True, False, "0", "1", "0", "0",
                      1, 1, "btree", "integration_configs",
                      "true" if self.name == "uq_active_file_validator" else None, "predicate")
        elif isinstance(query, str) and query.startswith("SELECT i.indimmediate"):
            result = (True, False, True, False, False, None, 0, None)
        elif values:
            kind, active = values
            kinds = (("clamav", "windows_defender", "structural_only")
                     if self.name == "uq_active_file_validator"
                     else ("windows_defender", "structural_only"))
            result = (self.failure != "predicate" and kind in kinds
                      and (active or self.name == "uq_file_validator_kind"),)
        else:
            result = None
        return SimpleNamespace(fetchone=lambda: result)

    def transaction(self, **_options):
        return nullcontext()


def catalogs():
    pairs = [("uq_active_file_validator", ("clamav", "windows_defender", "structural_only")),
             ("uq_file_validator_kind", ("windows_defender", "structural_only"))]
    indexes, restored_indexes = [], []
    for name, kinds in pairs:
        prefix = "CREATE UNIQUE INDEX " + name + " ON public.integration_configs WHERE "
        array = "(ARRAY[" + ", ".join("'" + kind + "'::character varying" for kind in kinds)
        elements = "ARRAY[" + ", ".join(
            "('" + kind + "'::character varying)::text" for kind in kinds
        )
        indexes.append((name, prefix + "((kind)::text = ANY (" + array + "])::text[]))"))
        restored_indexes.append((name, prefix + "((kind)::text = ANY (" + elements + "]))"))
    baseline = {"tables": [], "rows": {}, "columns": [], "constraints": [],
                "functions": [], "triggers": []}
    return baseline | {"indexes": indexes}, baseline | {"indexes": restored_indexes}


@pytest.mark.parametrize("value", [False, True, None, "false", "missing"])
def test_task_evidence_preservation_accepts_only_false_addition(value):
    before = {"rows": {"tasks": [json.dumps({"id": "synthetic", "title": "Previous"})]},
              "columns": []}
    record = {"id": "synthetic", "title": "Previous"}
    if value != "missing":
        record["requires_evidence"] = value
    after = {"rows": {"tasks": [json.dumps(record)]}, "columns": [
        ("tasks", "requires_evidence", "boolean", "NO", "false", None, None, None),
    ]}
    comparator = delivery_support.load_support()
    if value is False:
        comparator.preserved(before, after)
        after["rows"]["tasks"] = [json.dumps(record | {"title": "Changed"})]
        with pytest.raises(RuntimeError, match="Historical value changed"):
            comparator.preserved(before, after)
    else:
        with pytest.raises(RuntimeError, match="Unexpected task evidence initialization"):
            comparator.preserved(before, after)


def test_task_evidence_preservation_keeps_existing_true_and_rejects_column_change():
    column = ("tasks", "requires_evidence", "boolean", "NO", "false", None, None, None)
    snapshot = {"rows": {"tasks": [json.dumps({"id": "synthetic", "requires_evidence": True})]},
                "columns": [column]}
    comparator = delivery_support.load_support()
    comparator.preserved(snapshot, snapshot)
    with pytest.raises(RuntimeError, match="Unexpected task evidence column"):
        comparator.preserved({"rows": {"tasks": []}, "columns": []},
                              snapshot | {"columns": [column[:4] + ("true",) + column[5:]]})


@pytest.mark.parametrize("revision_id,parent,ddl", [
    ("20261221_0016", "20261221_0015", [
        "ALTER TABLE tasks ADD COLUMN requires_evidence BOOLEAN DEFAULT false NOT NULL;",
    ]),
    ("20261221_0017", "20261221_0016", [
        "ALTER TABLE subtasks ADD COLUMN description TEXT DEFAULT '' NOT NULL;",
        "ALTER TABLE subtasks ADD CONSTRAINT ck_subtasks_description_length"
        " CHECK (length(description) <= 10000);",
    ]),
])
def test_revision_chain_and_postgresql_ddl(revision_id, parent, ddl):
    from io import StringIO

    from alembic.config import Config
    from alembic.migration import MigrationContext
    from alembic.operations import Operations
    from alembic.script import ScriptDirectory

    config = Config("backend/alembic.ini")
    config.set_main_option("script_location", "backend/alembic")
    directory = ScriptDirectory.from_config(config)
    assert directory.get_heads() == [HEAD] == ["20261221_0017"]
    assert len(list(directory.walk_revisions())) == 17
    revision = directory.get_revision(revision_id)
    assert revision.down_revision == parent
    output = StringIO()
    context = MigrationContext.configure(dialect_name="postgresql", opts={
        "as_sql": True, "output_buffer": output,
    })
    with Operations.context(context):
        revision.module.upgrade()
    assert output.getvalue().strip().split("\n\n") == ddl
    with pytest.raises(RuntimeError):
        revision.module.downgrade()


@pytest.mark.parametrize("step", ["0015-0016", "0016-0017"])
def test_pg1_selector_is_isolated_and_clears_synthetic_credentials(monkeypatch, step):
    import sys
    from unittest.mock import create_autospec

    monkeypatch.setenv("OCOTE_RUN_PG_TESTS", "1")
    monkeypatch.setattr(sys, "argv", ["delivery_recovery", "pg1", "--schema-step", step,
                                    "--pg-bin", "database/postgres/bin"])
    monkeypatch.setattr(recovery, "read_password", lambda prompt: "synthetic test double")
    driver = create_autospec(pytest.main, return_value=0)
    monkeypatch.setattr(pytest, "main", driver)
    assert recovery.main() == 0
    assert driver.call_args.args[0][-1].endswith(
        f"test_delivery_postgres.py::test_real_{step.replace('-', '_to_')}_encrypted_restore")
    assert not recovery.PG1_CREDENTIALS


def test_subtask_description_snapshot_preserves_rows_and_noop_values():
    comparator = delivery_support.load_support()
    original = {"id": "previous", "version": 2, "title": "Previous"}
    before = {"columns": [], "rows": {"subtasks": [json.dumps(original)]}}
    column = ("subtasks", "description", "text", "NO", "''::text", None, None, None)

    def snapshot(row):
        return {"columns": [column], "rows": {"subtasks": [json.dumps(row)]}}

    comparator.preserved(before, snapshot(original | {"description": ""}))
    for row in [original, original | {"description": None}, original | {"description": "new"},
                original | {"description": "", "version": 3}]:
        with pytest.raises(RuntimeError):
            comparator.preserved(before, snapshot(row))
    existing = snapshot(original | {"description": "Previous steps"})
    comparator.preserved(existing, existing)
    with pytest.raises(RuntimeError):
        comparator.preserved(existing, snapshot(original | {"description": ""}))


@pytest.mark.parametrize("failure", [None, "upgrade", "connect"])
def test_schema_rehearsal_closes_connections_before_migrations_and_disposes(failure):
    import ast

    from sqlalchemy.pool import NullPool

    path = Path(__file__).with_name("test_delivery_postgres.py")
    tree = ast.parse(path.read_text(encoding="utf-8"))
    schema = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == "schema_restore_rehearsal")

    class ConnectionScopes(ast.NodeVisitor):
        connections = 0
        migrations = 0
        engines = 0

        def visit_With(self, node):
            opened = sum(isinstance(item.context_expr, ast.Call)
                         and isinstance(item.context_expr.func, ast.Attribute)
                         and isinstance(item.context_expr.func.value, ast.Name)
                         and item.context_expr.func.value.id == "psycopg"
                         and item.context_expr.func.attr == "connect" for item in node.items)
            self.connections += opened
            assert self.connections <= 2
            self.generic_visit(node)
            self.connections -= opened

        def visit_Call(self, node):
            if isinstance(node.func, ast.Name) and node.func.id == "migrate_database":
                assert self.connections == 0
                self.migrations += 1
            if isinstance(node.func, ast.Name) and node.func.id == "create_engine":
                pool = next(value.value for value in node.keywords if value.arg == "poolclass")
                assert isinstance(pool, ast.Name) and pool.id == "NullPool"
                self.engines += 1
            if isinstance(node.func, ast.Attribute) and node.func.attr == "pg_run":
                assert self.connections == 0
            self.generic_visit(node)

    scopes = ConnectionScopes()
    scopes.visit(schema)
    assert scopes.migrations == 6 and scopes.engines == 1 and scopes.connections == 0
    helper = next(node for node in ast.walk(schema) if isinstance(node, ast.FunctionDef)
                  and node.name == "migrate_database")
    engine = MagicMock()
    constructor, command = MagicMock(return_value=engine), MagicMock()
    if failure == "upgrade":
        command.upgrade.side_effect = RuntimeError("Synthetic upgrade failure")
    if failure == "connect":
        engine.connect.side_effect = RuntimeError("Synthetic connect failure")
    namespace = {"create_engine": constructor, "NullPool": NullPool, "psycopg": MagicMock(),
                 "migration": {"user": "synthetic"}, "Config": MagicMock(), "Path": Path,
                 "__file__": str(path), "command": command}
    exec(compile(ast.Module(body=[helper], type_ignores=[]), str(path), "exec"), namespace)
    if failure:
        with pytest.raises(RuntimeError, match="Synthetic"):
            namespace["migrate_database"]("synthetic_uuid", "synthetic_head")
    else:
        namespace["migrate_database"]("synthetic_uuid", "synthetic_head")
    assert constructor.call_args.kwargs["poolclass"] is NullPool
    engine.dispose.assert_called_once_with()
    if failure != "connect":
        engine.connect.return_value.__exit__.assert_called_once()


@pytest.mark.parametrize("head", [recovery.SOURCE, HEAD])
def test_inherited_file_validator_casts_pass_strict_catalog_comparison(head):
    before, after = catalogs()
    delivery_upgrade.compare_release_snapshot(delivery_support.load_support(), before, after,
                                               CatalogConnection(), CatalogConnection(), head)


@pytest.mark.parametrize("failure", ["shape", "predicate"])
def test_inherited_file_validator_real_changes_fail_with_safe_details(failure):
    before, after = catalogs()
    before["rows"] = after["rows"] = {"private": ["never-log-secret"]}
    with pytest.raises(CommandError) as error:
        delivery_upgrade.compare_release_snapshot(delivery_support.load_support(), before, after,
            CatalogConnection(), CatalogConnection(failure), HEAD)
    assert error.value.code == "DELIVERY_RESTORE_INDEX_" + (
        "SHAPE_REJECTED" if failure == "shape" else "PREDICATE_REJECTED"
    )
    details = error.value.delivery_diagnostic
    assert details["sections"] == ["indexes"]
    assert len(details["expected_sha256"]) == len(details["actual_sha256"]) == 64
    assert "never-log-secret" not in json.dumps(details)


def test_validator_rule_follows_revision_ancestry_not_identifier_order(monkeypatch):
    revisions = {
        "next": SimpleNamespace(revision="next", down_revision=HEAD),
        HEAD: SimpleNamespace(revision=HEAD, down_revision=recovery.SOURCE),
        recovery.SOURCE: SimpleNamespace(revision=recovery.SOURCE, down_revision=None),
    }
    monkeypatch.setattr(delivery_upgrade.ScriptDirectory, "from_config", lambda _config:
                        SimpleNamespace(get_revision=lambda head: revisions[head]))
    assert delivery_upgrade.file_validator_revision("next")


def test_comparator_and_host_keep_delivery_code_without_private_details():
    bootstrap, _, host, _ = recovery.desktop_modules()
    error = RuntimeError("never-log-secret")
    error.code = "RESTORED_SNAPSHOT_DIFFERS"
    error.delivery_diagnostic = {"substage": "target_catalog", "sections": ["indexes"],
        "indexes": ["uq_file_validator_kind"], "expected_sha256": "a" * 64,
        "actual_sha256": "b" * 64, "password": "never-log-secret", "sql": "never-log-secret"}
    result = host.update_failure(error)
    assert result["code"] == "DELIVERY_RESTORED_SNAPSHOT_DIFFERS"
    assert result["diagnostic"] == bootstrap.safe_update_details(error.delivery_diagnostic)
    assert "never-log-secret" not in json.dumps(result)


def recovery_plan(tmp_path):
    base = tmp_path / "profile"
    home, state = base / "desktop-installation", base / "desktop-installation/state"
    state.mkdir(parents=True)
    evidence = home / recovery.EVIDENCE
    evidence.mkdir()
    marked = {"head": HEAD, "release": recovery.RELEASE, "instance": str(uuid4()),
              "request_id": str(uuid4()), "state": "maintenance"}
    marker = canonical(marked)
    (state / "maintenance.json").write_bytes(marker)
    original = evidence / "before-manifest.json"
    original.write_text('{"synthetic":"unchanged"}')
    pending = {"version": recovery.VERSION, "evidence": str(evidence),
               "config": str(home / "upgrade-config-test.json")}
    pending_path = home / "desktop-update.pending.json"
    pending_path.write_bytes(canonical(pending))
    return {"base": base, "home": home, "state": state, "evidence": evidence,
        "candidate_path": Path(pending["config"]), "pending_path": pending_path,
        "pending": pending, "metadata": {"port": 5432}, "root": tmp_path / "release",
        "marker": marker, "marked": marked, "key": b"k" * 32,
        "sealed": {"instance": marked["instance"], "connection": {"mode": "local",
            "host": "127.0.0.1", "approved_address": "127.0.0.1", "port": 5432,
            "database": "ocoteAppDatabase", "runtime_role": "ocote_runtime",
            "migrator_role": "ocote_migrador", "runtime_password": "synthetic",
            "sslmode": "disable"}}, "backup": {"head": recovery.SOURCE},
        "trusted": {"zip_sha256": "a" * 64, "manifest_sha256": "b" * 64},
        "hashes": {str(original): delivery_upgrade.file_sha(original)}}


def test_inventory_hash_change_rejected_before_start(tmp_path):
    plan = recovery_plan(tmp_path)
    original = plan["evidence"] / "before-manifest.json"
    original.write_text("tampered")
    with pytest.raises(CommandError, match="DELIVERY_RECOVERY_INPUT_CHANGED"):
        recovery.preserve_inputs(plan)
    assert (plan["state"] / "maintenance.json").read_bytes() == plan["marker"]


def test_complete_receipt_authenticates_original_artifact_and_never_overwrites(tmp_path):
    import hmac

    plan = recovery_plan(tmp_path)
    path = recovery.complete_receipt(plan)
    value = json.loads(path.read_text())
    mac = value.pop("receipt_mac")
    assert mac == hmac.digest(plan["key"], canonical(value), "sha256").hex()
    assert value["release"] == recovery.RELEASE and value["head"] == HEAD
    assert value["maintenance_sha256"] == delivery_upgrade.sha(plan["marker"])
    path.write_text('{"receipt_mac":"altered"}')
    with pytest.raises(CommandError, match="DELIVERY_RECOVERY_RECEIPT_CHANGED"):
        recovery.complete_receipt(plan)
    assert path.read_text() == '{"receipt_mac":"altered"}'


@pytest.mark.parametrize("failure", [None, "validation", "reopen", "stop"])
def test_recovery_orchestration_preserves_maintenance_and_original_evidence(
    tmp_path, monkeypatch, failure,
):
    from app.services import portable_postgres

    plan = recovery_plan(tmp_path)
    bootstrap, _, host, _ = recovery.desktop_modules()
    owner = MagicMock()
    if failure == "stop":
        owner.close.side_effect = [RuntimeError("synthetic stop failure"), None]
    source = MagicMock()
    monkeypatch.setattr(recovery, "load_plan", lambda _base: plan)
    monkeypatch.setattr(recovery, "desktop_modules", lambda: (bootstrap,
        SimpleNamespace(port_open=lambda _port: False),
        SimpleNamespace(OwnedPostgres=lambda: owner, update_failure=host.update_failure),
        SimpleNamespace(resume_reopening=lambda *args, **options: reopening(*args, **options))))
    monkeypatch.setattr(portable_postgres, "desktop_profile", nullcontext)
    monkeypatch.setattr(recovery, "connection_options", lambda _body: nullcontext({}))
    monkeypatch.setattr(recovery.psycopg, "connect", lambda **_options: nullcontext(source))
    monkeypatch.setattr(recovery, "check_administrator", lambda *_args: None)

    def validation(_plan, _credentials):
        if failure == "validation":
            raise RuntimeError("synthetic validation failure")

    def reopening(_plan, _operator, *, before_commit):
        (plan["state"] / "maintenance.json").unlink()
        if failure == "reopen":
            plan["pending_path"].unlink()
            raise RuntimeError("synthetic reopen failure")
        before_commit()
        return plan["evidence"] / "reopen.json"

    monkeypatch.setattr(recovery, "validate_sql", validation)
    credentials = {"migrator_password": "synthetic-migrator",
                   "restore_admin_password": "synthetic-administrator"}
    if failure:
        with pytest.raises(RuntimeError):
            recovery.recover(plan["base"], credentials, "Synthetic operator")
        assert (plan["state"] / "maintenance.json").read_bytes() == plan["marker"]
        assert plan["pending_path"].is_file()
    else:
        result = recovery.recover(plan["base"], credentials, "Synthetic operator")
        assert result.name == "reopen.json"
    assert (plan["evidence"] / "before-manifest.json").read_text() == '{"synthetic":"unchanged"}'
    assert list(plan["home"].glob("recovery-*/original-hashes.json"))
    assert credentials == {} and owner.close.called


def test_close_attempt_uses_existing_id_and_version_cas(tmp_path, monkeypatch):
    plan = recovery_plan(tmp_path)
    source = MagicMock()
    monkeypatch.setattr(recovery, "attempt_row", lambda *_args: (None, None, 1, "running"))
    source.execute.return_value.rowcount = 1
    recovery.close_attempt(source, plan)
    statement, values = source.execute.call_args.args
    assert "version=1" in statement and "phase='validation'" in statement
    assert "INSERT" not in statement and values[2] == UUID(recovery.RELEASE)
    source.execute.return_value.rowcount = 0
    with pytest.raises(CommandError, match="DELIVERY_RECOVERY_LEDGER_CAS_FAILED"):
        recovery.close_attempt(source, plan)


def test_pg1_command_requires_opt_in_before_password_capture(monkeypatch):
    monkeypatch.setenv("OCOTE_RUN_PG_TESTS", "0")
    monkeypatch.setattr(recovery.sys, "argv", ["recovery", "pg1", "--pg-bin", "synthetic"])
    prompt = MagicMock()
    monkeypatch.setattr(recovery, "read_password", prompt)
    assert recovery.main() == 1
    prompt.assert_not_called()


def test_pg1_uuid_cleanup_runs_even_when_schema_preparation_fails(monkeypatch):
    statements = []

    def execute(statement, _values=()):
        statements.append(str(statement))
        if str(statement).startswith("SELECT host"):
            value = ("127.0.0.1", 5432, "180004", "postgres", True)
        elif str(statement).startswith("SELECT oid"):
            value = (1234, "ocote_migrador")
        elif str(statement).startswith("SELECT count"):
            value = (0,)
        elif str(statement) == "CREATE EXTENSION btree_gist":
            raise RuntimeError("synthetic schema preparation failure")
        else:
            value = None
        return SimpleNamespace(fetchone=lambda: value)

    monkeypatch.setattr(recovery.psycopg, "connect", lambda **_options:
                        nullcontext(SimpleNamespace(execute=execute)))
    with pytest.raises(RuntimeError, match="synthetic schema"):
        with recovery.uuid_database({"port": 5432, "dbname": "postgres"}):
            pytest.fail("Preparation must fail first")
    assert any("DROP DATABASE" in statement for statement in statements)
    assert all("ocoteAppDatabase" not in statement for statement in statements)


@pytest.mark.parametrize("failure", [False, True])
def test_sql_recovery_compares_outside_cas_transaction_and_never_cas_on_failure(
    tmp_path, monkeypatch, failure,
):
    plan = recovery_plan(tmp_path)
    dump = tmp_path / "authenticated.dump"
    dump.write_bytes(b"synthetic authenticated dump")
    plan["backup"].update(sha256=delivery_upgrade.file_sha(dump), bytes=dump.stat().st_size)

    class Database:
        inside = False

        @contextmanager
        def transaction(self, **_options):
            self.inside = True
            try:
                yield
            finally:
                self.inside = False

        def execute(self, query, _values=()):
            result = True if "pg_try_advisory_lock" in query else None
            return SimpleNamespace(fetchone=lambda: (result,),
                                   fetchall=lambda: [(recovery.SOURCE,)])

    source, destination = Database(), Database()
    comparator = SimpleNamespace(snapshot=lambda _db: {"rows": {}},
                                 security_catalog=lambda _db: {}, preserved=lambda *_args: None)
    monkeypatch.setattr(delivery_support, "load_support", lambda: comparator)
    monkeypatch.setattr(recovery, "connection_options", lambda _body: nullcontext({}))
    monkeypatch.setattr(recovery, "role_options", lambda *_args: {"dbname": "ocoteAppDatabase"})
    monkeypatch.setattr(recovery, "preflight_credentials", lambda *_args: None)
    monkeypatch.setattr(recovery.psycopg, "connect", lambda **options:
        nullcontext(destination if options["dbname"] == "synthetic_uuid" else source))
    monkeypatch.setattr(recovery, "isolated_restore", lambda *_args: nullcontext("synthetic_uuid"))
    monkeypatch.setattr(delivery_upgrade, "restore_payload", lambda *_args: nullcontext(dump))
    monkeypatch.setattr(delivery_upgrade, "pg_run", lambda *_args: None)
    monkeypatch.setattr(delivery_upgrade, "verify_vault", lambda *_args: None)
    monkeypatch.setattr(delivery_upgrade, "quiet", lambda *_args: None)
    monkeypatch.setattr(delivery_upgrade, "migrate", lambda *_args: None)
    monkeypatch.setattr(recovery, "attempt_row", lambda *_args: None)

    def check(*_args):
        assert not source.inside
        if failure:
            raise CommandError(409, "DELIVERY_RECOVERY_SECURITY_CHANGED")
        return {"rows": {}}

    closed = []

    def close(*_args):
        assert source.inside
        closed.append(recovery.RELEASE)

    monkeypatch.setattr(recovery, "check_source", check)
    monkeypatch.setattr(recovery, "close_attempt", close)
    monkeypatch.setattr(recovery, "complete_receipt", lambda _plan: Path("verified-complete"))
    credentials = {"migrator_password": "synthetic-migrator",
                   "restore_admin_password": "synthetic-administrator"}
    if failure:
        with pytest.raises(CommandError, match="DELIVERY_RECOVERY_SECURITY_CHANGED"):
            recovery.validate_sql(plan, credentials)
        assert closed == []
    else:
        assert recovery.validate_sql(plan, credentials) == Path("verified-complete")
        assert closed == [recovery.RELEASE]
    assert (plan["state"] / "maintenance.json").read_bytes() == plan["marker"]