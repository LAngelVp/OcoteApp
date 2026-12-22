import importlib
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
from sqlalchemy.engine import make_url

from app.core.config import MigrationSettings, Settings
from app.core.errors import CommandError
from app.schemas.installation import Connection, Install, secret_values

pytestmark = pytest.mark.skipif(
    os.environ.get("OCOTE_RUN_PG_TESTS") != "1",
    reason="Fresh explicit F7 delivery UUID authorization required",
)


def packaged_rehearsal():
    import psycopg

    from app.core.vault import OSSealedFile
    from app.services.installation import HEAD, Setup, connection_options, role_options
    from app.services.platform import seal_path
    from tools import delivery_support as support
    from tools.delivery import ROOT, sha, verify_directory
    from tools.delivery_upgrade import upgrade

    importlib.import_module("app.main")
    payload = json.load(sys.stdin)
    setup = None
    stage = "package-integrity"
    status = 1
    try:
        assert "PGPASSWORD" not in os.environ
        verify_directory(ROOT)
        state, evidence = Path(payload["state"]), Path(payload["evidence"])
        for field in ("database", "restore_database"):
            assert re.fullmatch(r"ocote_f2_(test|restore)_[0-9a-f]{32}", payload[field])
        body = Connection(**payload["connection"]).model_copy(
            update={"database": payload["database"]}
        )
        stage = "first-run-pairing"
        setup = Setup(state, "https://localhost:8443")
        initial = setup.code
        paired = setup.pair()["session_code"]
        with pytest.raises(CommandError, match="SETUP_CAPABILITY_INVALID"):
            setup.authorize(initial, setup.origin)
        setup.authorize(paired, setup.origin, require_pair=True)
        stage = "connection-tests"
        tested = setup.test(body)
        request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
        command = Install(
            connection=body,
            test_id=tested["test_id"],
            organization_timezone="America/Mexico_City",
            admin={
                "email": "synthetic-install@example.invalid",
                "role": "admin",
                "display_name": "Synthetic UUID installation",
                "password": "Synthetic-install-password-2026!",
                "reason": "Explicit UUID-only first administrator",
            },
        )
        stage = "schema-admin-seal"
        setup.install(command, request)
        assert setup.closed and setup.code == ""
        with pytest.raises(CommandError, match="SETUP_SEALED"):
            setup.authorize(paired, setup.origin)
        with pytest.raises(CommandError, match="SETUP_SEALED"):
            setup.install(command, request)
        with pytest.raises(CommandError, match="SETUP_EXISTING_STATE"):
            Setup(state, setup.origin)
        bootstrap = json.loads(OSSealedFile(state / "bootstrap.dpapi", setup.identity).read())
        assert "migrator_password" not in bootstrap["connection"]
        root_hash = sha(seal_path(setup.identity).read_bytes())
        bootstrap_hash = sha((state / "bootstrap.dpapi").read_bytes())
        with connection_options(body) as options:
            with psycopg.connect(
                **role_options(options, body, "ocote_migrador"), autocommit=True
            ) as db:
                before = support.snapshot(db)
                assert len(before["tables"]) == 72
                assert db.execute("SELECT version_num FROM alembic_version").fetchall() == [(HEAD,)]
                assert db.execute("SELECT count(*) FROM users").fetchone()[0] == 1
        stage = "encrypted-upgrade-and-restore"
        outcome = upgrade(
            body,
            artifact=Path(payload["artifact"]),
            trusted_sha256=payload["artifact_sha256"],
            restore_database=payload["restore_database"],
            pg_bin=Path(payload["pg_bin"]),
            evidence=evidence,
            maintenance=Path(payload["maintenance"]),
            operator="Synthetic UUID-only operator",
        )
        assert outcome["maintenance_retained"]
        receipt = json.loads((evidence / "before-manifest.json").read_text())
        assert receipt["restore_input"] == "authenticated-decryption-of-encrypted-backup"
        assert (evidence / "before.dump.enc").is_file()
        assert not list(evidence.glob("*.dump"))
        assert root_hash == sha(seal_path(setup.identity).read_bytes())
        assert bootstrap_hash == sha((state / "bootstrap.dpapi").read_bytes())
        with connection_options(body) as options:
            with psycopg.connect(
                **role_options(options, body, "ocote_migrador"), autocommit=True
            ) as db:
                support.preserved(before, support.snapshot(db), ledger=True)
                assert db.execute("SELECT count(*) FROM users").fetchone()[0] == 1
        print(
            json.dumps(
                {
                    "stage": "complete",
                    "installed_head": HEAD,
                    "no_op_verified": True,
                    "sealed_irreversibly": True,
                    "post_seal_blocked": True,
                    "package_backend_executed": True,
                    "encrypted_backup_restored": True,
                    "root_bootstrap_preserved": True,
                    "history_preserved": True,
                    "no_admin_environment": True,
                }
            ),
            flush=True,
        )
        status = 0
    except (Exception, pytest.fail.Exception) as error:
        diagnostic = getattr(error, "diag", None)
        details = {
            "stage": stage,
            "error_type": type(error).__name__,
            "code": getattr(error, "code", None),
            "sqlstate": getattr(error, "sqlstate", None),
        }
        for field in ("constraint_name", "table_name", "column_name"):
            value = getattr(diagnostic, field, None)
            details[field] = (
                value
                if isinstance(value, str) and re.fullmatch(r"[a-z][a-z0-9_]*", value)
                else None
            )
        print(json.dumps(details), flush=True)
    finally:
        if setup is not None:
            path = seal_path(setup.identity)
            path.unlink(missing_ok=True)
            if path.parent.exists():
                path.parent.rmdir()
    return status


def test_clean_setup_and_preserving_upgrade_uuid_only(tmp_path):
    from tools import f1_local as local
    from tools.delivery import sha, verify, verify_directory
    from tools.delivery_cut2 import validate_approval
    from tools.f2_local import isolated_database

    selected = os.environ.get("OCOTE_DELIVERY_APPROVAL")
    if not selected:
        pytest.skip("The F7 driver must supply its own approved distribution")
    approval_path = Path(selected)
    validate_approval(approval_path)
    approval = json.loads(approval_path.read_text())
    artifact = approval_path.parent / "ocote-windows-cut1.zip"
    assert sha(artifact.read_bytes()) == approval["package"]["sha256"]
    verify(artifact)
    unpacked = tmp_path / "distribution"
    unpacked.mkdir()
    with zipfile.ZipFile(artifact) as archive:
        archive.extractall(unpacked)
    verify_directory(unpacked)
    runtime = make_url(Settings().database_url.get_secret_value())
    migration = make_url(MigrationSettings().migration_database_url.get_secret_value())
    body = Connection(
        mode="local",
        host="127.0.0.1",
        approved_address="127.0.0.1",
        port=5432,
        database="ocoteAppDatabase",
        runtime_role="ocote_runtime",
        migrator_role="ocote_migrador",
        runtime_password=runtime.password,
        migrator_password=migration.password,
        sslmode="disable",
    )
    with isolated_database() as name, isolated_database("restore") as restored:
        with local.admin_connection(name) as administrator:
            administrator.execute("ALTER SCHEMA public OWNER TO ocote_migrador")
            administrator.execute("GRANT USAGE ON SCHEMA public TO ocote_runtime")
            administrator.execute("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
            administrator.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")
        payload = {
            "connection": secret_values(body),
            "database": name,
            "restore_database": restored,
            "state": str(tmp_path / "setup"),
            "evidence": str(tmp_path / "upgrade"),
            "maintenance": str(tmp_path / "maintenance"),
            "artifact": str(artifact),
            "artifact_sha256": approval["package"]["sha256"],
            "pg_bin": str(local.PG_BIN),
        }
        environment = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith("PG")
            and key
            not in {
                "DATABASE_URL",
                "MIGRATION_DATABASE_URL",
            }
        }
        environment["PYTHONPATH"] = str(unpacked / "backend")
        result = subprocess.run(
            [sys.executable, "-u", str(Path(__file__).resolve())],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            cwd=unpacked / "backend",
            env=environment,
            timeout=600,
        )
        reports = [
            json.loads(line)
            for line in result.stdout.splitlines()
            if line.startswith("{") and line.endswith("}")
        ]
        assert result.returncode == 0, reports or {"stage": "child-import-or-startup-failed"}
        assert reports[-1]["stage"] == "complete"


def test_real_0012_to_0013_encrypted_restore(tmp_path):
    schema_restore_rehearsal(tmp_path, "20261130_0012", "20261221_0013")


def test_real_0013_to_0014_encrypted_restore(tmp_path):
    schema_restore_rehearsal(tmp_path, "20261221_0013", "20261221_0014")


def test_real_0014_to_0015_encrypted_restore(tmp_path):
    schema_restore_rehearsal(tmp_path, "20261221_0014", "20261221_0015")


def test_real_0015_to_0016_encrypted_restore(tmp_path):
    schema_restore_rehearsal(tmp_path, "20261221_0015", "20261221_0016")


def test_real_0016_to_0017_encrypted_restore(tmp_path):
    schema_restore_rehearsal(tmp_path, "20261221_0016", "20261221_0017")


def seed_restore_task(source, department):
    from argon2 import PasswordHasher

    actor, horizon, priority, stage, plan, objective, task = [uuid4() for _index in range(7)]
    source.execute("INSERT INTO system_settings(id,key,value) VALUES(%s,'organization_timezone',"
                   "%s::jsonb)", (uuid4(), json.dumps("UTC")))
    source.execute("INSERT INTO users(id,department_id,email,display_name,password_hash,role)"
                   " VALUES(%s,%s,%s,%s,%s,'admin')", (actor, department,
                   "restore@example.invalid", "Synthetic restore actor",
                   PasswordHasher().hash("Synthetic restore fixture only")))
    source.execute("INSERT INTO horizon_types(id,code,name,position) VALUES(%s,'custom',%s,0)",
                   (horizon, "Synthetic custom horizon"))
    source.execute("INSERT INTO priorities(id,code,name,position) VALUES(%s,'normal',%s,0)",
                   (priority, "Synthetic normal priority"))
    source.execute("INSERT INTO workflow_stages(id,code,name,position,kind,is_initial)"
                   " VALUES(%s,'synthetic_open',%s,0,'open',true)",
                   (stage, "Synthetic open stage"))
    source.execute("INSERT INTO annual_plans(id,title,horizon_type,start_date,due_date,status,"
                   "created_by,activated_at) VALUES(%s,%s,'custom','2027-01-01','2027-12-31',"
                   "'active',%s,clock_timestamp())", (plan, "Synthetic restore plan", actor))
    source.execute("INSERT INTO objectives(id,annual_plan_id,department_id,title,horizon_type,"
                   "start_date,due_date,created_by) VALUES(%s,%s,%s,%s,'custom','2027-01-01',"
                   "'2027-12-31',%s)", (objective, plan, department, "Synthetic objective", actor))
    source.execute("INSERT INTO tasks(id,objective_id,assignee_id,created_by,stage_id,priority_id,"
                   "title,start_date,original_due_date,due_date) VALUES(%s,%s,%s,%s,%s,%s,%s,"
                   "'2027-01-01','2027-12-31','2027-12-31')",
                   (task, objective, actor, actor, stage, priority, "Synthetic previous task"))
    source.execute("INSERT INTO task_history(task_id,actor_id,event_type,before_data,after_data,"
                   "request_id) VALUES(%s,%s,'task_created','{}','{}',%s)", (task, actor, uuid4()))
    return task


def schema_restore_rehearsal(tmp_path, source_head, target_head):
    import psycopg
    from alembic.config import Config
    from sqlalchemy import create_engine
    from sqlalchemy.pool import NullPool

    from alembic import command
    from tools import delivery_support, delivery_upgrade
    from tools.delivery_recovery import PG1_CREDENTIALS, uuid_database

    if not PG1_CREDENTIALS:
        pytest.fail("Run tools.delivery_recovery pg1 for private password capture; "
                    "never use CLI DSNs")
    importlib.import_module("app.main")
    binaries = Path(PG1_CREDENTIALS["pg_bin"])
    for name in ("pg_dump.exe", "pg_restore.exe"):
        assert (binaries / name).is_file()
    admin = {"host": "127.0.0.1", "hostaddr": "127.0.0.1", "port": PG1_CREDENTIALS["port"],
             "dbname": "postgres", "user": "postgres",
             "password": PG1_CREDENTIALS["admin_password"],
             "sslmode": "disable", "connect_timeout": 5, "options": "-c timezone=UTC"}
    migration = admin | {"user": "ocote_migrador",
                         "password": PG1_CREDENTIALS["migrator_password"]}
    comparator = delivery_support.load_support()
    with uuid_database(admin) as source_name, uuid_database(admin) as destination_name:
        assert source_name != destination_name and "ocoteAppDatabase" not in {
            source_name, destination_name,
        }
        def migrate_database(name, target):
            engine = create_engine("postgresql+psycopg://", hide_parameters=True,
                poolclass=NullPool,
                creator=lambda: psycopg.connect(**(migration | {"dbname": name})))
            try:
                with engine.connect() as connection:
                    config = Config(str(Path(__file__).parents[1] / "alembic.ini"))
                    config.set_main_option("script_location",
                                           str(Path(__file__).parents[1] / "alembic"))
                    config.attributes.update(connection=connection, expected_database=name)
                    command.upgrade(config, target)
            finally:
                engine.dispose()

        migrate_database(source_name, source_head)
        with psycopg.connect(**(migration | {"dbname": source_name}), autocommit=True) as source:
            department = uuid4()
            source.execute("INSERT INTO departments(id,code,name) VALUES(%s,%s,%s)",
                           (department, "pg1_delivery", "Synthetic encrypted restore regression"))
            source.execute("INSERT INTO system_settings(id,key,value) VALUES(%s,%s,%s::jsonb)",
                           (uuid4(), "evidence_max_bytes", "4096"))
            task = child = None
            if target_head in {"20261221_0016", "20261221_0017"}:
                task = seed_restore_task(source, department)
            if target_head == "20261221_0017":
                child = uuid4()
                source.execute("INSERT INTO subtasks(id,task_id,created_by,title,start_date,"
                               "original_due_date,due_date) SELECT %s,id,created_by,%s,"
                               "start_date,original_due_date,due_date FROM tasks WHERE id=%s",
                               (child, "Previous subtask", task))
                source.execute("INSERT INTO task_history(task_id,subtask_id,actor_id,event_type,"
                               "before_data,after_data,request_id) SELECT id,%s,created_by,"
                               "'subtask_created','{}','{}',%s FROM tasks WHERE id=%s",
                               (child, uuid4(), task))
            baseline = comparator.snapshot(source)
        dump = tmp_path / "before.dump"
        delivery_upgrade.pg_run(binaries / "pg_dump.exe", migration, source_name,
                                ["--format=custom", "--file=" + str(dump)])
        root_key, instance = os.urandom(32), uuid4()
        encrypted = delivery_upgrade.encrypt_backup(dump, root_key, instance, head=source_head)
        dump.unlink()
        with delivery_upgrade.restore_payload(encrypted, root_key, instance) as authenticated:
            delivery_upgrade.pg_run(binaries / "pg_restore.exe", admin, destination_name,
                                    ["--exit-on-error", str(authenticated)])
        assert encrypted.is_file() and not list(tmp_path.glob("*.dump"))
        with (
            psycopg.connect(**(migration | {"dbname": source_name}), autocommit=True) as source,
            psycopg.connect(**(migration | {"dbname": destination_name}),
                            autocommit=True) as restored,
        ):
            assert restored.execute("SELECT version_num FROM alembic_version").fetchall() == [
                (source_head,),
            ]
            delivered = comparator.snapshot(restored)
            delivery_upgrade.compare_release_snapshot(comparator, baseline, delivered,
                source, restored, source_head)
            assert comparator.security_catalog(source) == comparator.security_catalog(restored)
        migrate_database(destination_name, target_head)
        with psycopg.connect(**(migration | {"dbname": destination_name}),
                     autocommit=True) as restored:
            expected = comparator.snapshot(restored)
            security = comparator.security_catalog(restored)
            comparator.preserved(baseline, expected)
        migrate_database(destination_name, target_head)
        with psycopg.connect(**(migration | {"dbname": destination_name}),
                     autocommit=True) as restored:
            assert comparator.snapshot(restored) == expected
            assert comparator.security_catalog(restored) == security
        migrate_database(source_name, target_head)
        with (
            psycopg.connect(**(migration | {"dbname": source_name}), autocommit=True) as source,
            psycopg.connect(**(migration | {"dbname": destination_name}),
                            autocommit=True) as restored,
        ):
            current = comparator.snapshot(source)
            comparator.preserved(baseline, current)
            delivery_upgrade.compare_release_snapshot(comparator,
                expected | {"rows": current["rows"]}, current, restored, source, target_head)
            assert comparator.security_catalog(source) == security
        migrate_database(source_name, target_head)
        with psycopg.connect(**(migration | {"dbname": source_name}), autocommit=True) as source:
            assert comparator.snapshot(source) == current
            assert comparator.security_catalog(source) == security
            assert source.execute("SELECT version_num FROM alembic_version").fetchall() == [
                (target_head,),
            ]
            assert source.execute("SELECT count(*) FROM departments").fetchone() == (1,)
            assert source.execute("SELECT value FROM system_settings WHERE key=%s",
                                  ("evidence_max_bytes",)).fetchone() == (4096,)
            if target_head in {"20261221_0014", "20261221_0015", "20261221_0016", "20261221_0017"}:
                assert source.execute("SELECT value FROM system_settings WHERE key=%s",
                    ("evidence_allowed_types",)).fetchone() == (["pdf", "png", "jpeg"],)
            assert not source.execute(
                "SELECT has_table_privilege('ocote_runtime','tasks','DELETE')",
            ).fetchone()[0]
        if task is not None:
            for name in (source_name, destination_name):
                with psycopg.connect(**(migration | {"dbname": name}),
                                     autocommit=True) as connection:
                    assert connection.execute("SELECT requires_evidence,version FROM tasks"
                                              " WHERE id=%s", (task,)).fetchone() == (False, 1)
                    count = connection.execute("SELECT count(*) FROM task_history WHERE task_id=%s",
                                               (task,)).fetchone()[0]
                    assert count == (2 if child else 1)
                    if child:
                        assert connection.execute("SELECT description,version FROM subtasks"
                                                  " WHERE id=%s", (child,)).fetchone() == ("", 1)
            final_dump = tmp_path / "target.dump"
            delivery_upgrade.pg_run(binaries / "pg_dump.exe", migration, source_name,
                ["--format=custom", "--file=" + str(final_dump)])
            final_encrypted = delivery_upgrade.encrypt_backup(final_dump, root_key,
                instance, head=target_head)
            final_dump.unlink()
            with uuid_database(admin) as target_name:
                assert target_name not in {source_name, destination_name, "ocoteAppDatabase"}
                with delivery_upgrade.restore_payload(
                    final_encrypted, root_key, instance,
                ) as authenticated:
                    delivery_upgrade.pg_run(binaries / "pg_restore.exe", admin, target_name,
                        ["--exit-on-error", str(authenticated)])
                with (
                    psycopg.connect(**(migration | {"dbname": source_name}),
                                    autocommit=True) as source,
                    psycopg.connect(**(migration | {"dbname": target_name}),
                                    autocommit=True) as target,
                ):
                    final_snapshot = comparator.snapshot(target)
                    delivery_upgrade.compare_release_snapshot(comparator, current,
                        final_snapshot, source, target, target_head)
                    comparator.preserved(baseline, final_snapshot)
                    assert comparator.security_catalog(target) == security
                migrate_database(target_name, target_head)
                with psycopg.connect(**(migration | {"dbname": target_name}),
                                     autocommit=True) as target:
                    assert comparator.snapshot(target) == final_snapshot
                    assert comparator.security_catalog(target) == security
                    assert target.execute("SELECT requires_evidence FROM tasks WHERE id=%s",
                                          (task,)).fetchone() == (False,)
                    if child:
                        assert target.execute(
                            "SELECT description,version FROM subtasks WHERE id=%s", (child,),
                        ).fetchone() == ("", 1)
                        assert target.execute("SELECT convalidated FROM pg_constraint WHERE"
                            " conrelid='public.subtasks'::regclass AND conname=%s",
                            ("ck_subtasks_description_length",)).fetchone() == (True,)


if __name__ == "__main__":
    raise SystemExit(packaged_rehearsal())
