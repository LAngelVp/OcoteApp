import argparse
import getpass
import hmac
import importlib
import json
import os
import re
import sys
import warnings
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID, uuid4

import psycopg
from psycopg import sql

from app.core.errors import CommandError
from app.core.security import CONFIG_LOCK
from app.core.vault import OSSealedFile
from app.schemas.installation import Connection
from app.services.installation import (
    HEAD,
    LOCK_KEY,
    canonical,
    connection_options,
    role_options,
    write_private,
)
from app.services.platform import seal_path
from tools import delivery_upgrade as upgrade
from tools.delivery import verify_directory
from tools.delivery_desktop import check_administrator, isolated_restore, preflight_credentials
from tools.delivery_runtime import read_bootstrap
from tools.delivery_security import verify_signature

RELEASE = "d963a21d-2bce-4d1a-9b29-37c6008d7590"
EVIDENCE = "upgrade-aa8cee4fe36443c7a079c591d1491796"
SOURCE = "20261130_0012"
VERSION = "1.2.0rc28"
PG1_CREDENTIALS = {}


def reject(code):
    raise CommandError(409, "DELIVERY_RECOVERY_" + code)


def desktop_modules():
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "desktop"))
    return tuple(importlib.import_module(name) for name in (
        "bootstrap", "launcher", "runtime_host", "managed_update",
    ))


def plain(path):
    path = Path(path).absolute()
    if any(part.is_symlink() or part.is_junction() for part in (path, *path.parents)):
        reject("LINKED_PATH")
    return path


def load_plan(base):
    bootstrap, launcher, _, _ = desktop_modules()
    base = plain(base)
    home = base / "desktop-installation"
    pending_path = plain(home / "desktop-update.pending.json")
    pending = json.loads(pending_path.read_text())
    if (set(pending) != {"config", "evidence", "version"}
            or pending["version"] != VERSION):
        reject("PENDING_REJECTED")
    evidence, config_path = (plain(pending[name]) for name in ("evidence", "config"))
    if (evidence != home / EVIDENCE or config_path.parent != home
            or not config_path.name.startswith("upgrade-config-")):
        reject("ATTEMPT_REJECTED")
    config = launcher.load_config(config_path)
    state = plain(config.local["state_directory"])
    root = plain(config.local["release_directory"])
    if state != home / "state" or not root.is_relative_to(base / "versions"):
        reject("ROUTES_REJECTED")
    bundle = plain(Path(config.local["python_executable"]).parent.parent)
    bootstrap.verify_bundle(bundle)
    if plain(config.local["public_key"]).read_bytes() != (home / "signing-public.pem").read_bytes():
        reject("TRUST_ANCHOR_REJECTED")
    trusted = verify_signature(config.local["artifact"], config.local["signature"],
                               config.local["public_key"])
    verify_directory(root)
    manifest = json.loads((root / "manifest.json").read_text())
    if (upgrade.sha(canonical(manifest)) != trusted["manifest_sha256"]
            or manifest.get("head") != HEAD or manifest.get("application_version") not in {
        VERSION, "1.2.0-rc28",
    }):
        reject("ARTIFACT_REJECTED")
    marker_path = plain(state / "maintenance.json")
    marker = marker_path.read_bytes()
    marked = json.loads(marker)
    if marked.get("release") != RELEASE or marked.get("head") != HEAD:
        reject("MAINTENANCE_REJECTED")
    sealed = read_bootstrap(state)
    if sealed["instance"] != marked.get("instance") or sealed["auth_origin"] != config.origin:
        sealed.clear()
        reject("INSTANCE_REJECTED")
    metadata = sealed.get("portable_postgres")
    if (not isinstance(metadata, dict) or metadata.get("host") != "127.0.0.1"
            or plain(metadata["data_directory"]) != state / "postgres-data"):
        sealed.clear()
        reject("POSTGRES_REJECTED")
    root_path = plain(seal_path(UUID(sealed["instance"])))
    if upgrade.file_sha(root_path) != upgrade.file_sha(plain(evidence / "master.dpapi")):
        sealed.clear()
        reject("ROOT_CHANGED")
    key = OSSealedFile(root_path, UUID(sealed["instance"])).read()
    backup = json.loads(plain(evidence / "before-manifest.json").read_text())
    if (backup.get("head") != SOURCE or backup.get("target_head") != HEAD
            or backup.get("isolated_target_verified") is not True
            or backup.get("restore_input") != "authenticated-decryption-of-encrypted-backup"
            or upgrade.file_sha(plain(evidence / "before.dump.enc")) != backup["encrypted_sha256"]):
        sealed.clear()
        reject("BACKUP_REJECTED")
    paths = [base / "desktop-config.json", pending_path, config_path,
             home / "desktop-binding.json", home / "signing-public.pem", root_path,
             root / "manifest.json", Path(config.local["artifact"]),
             Path(config.local["signature"]), Path(__file__), Path(upgrade.__file__)]
    paths.extend(root / name for name in manifest["files"])
    paths.extend(path for path in state.iterdir() if path.is_file() and path.suffix != ".log")
    paths.extend(path for path in evidence.rglob("*") if path.is_file())
    hashes = {str(plain(path)): upgrade.file_sha(path) for path in paths}
    return {"base": base, "home": home, "config": config, "candidate_path": config_path,
            "pending": pending, "pending_path": pending_path, "evidence": evidence,
            "state": state, "root": root, "bundle": bundle, "marker": marker,
            "marked": marked, "sealed": sealed, "metadata": metadata, "key": key,
            "root_path": root_path, "backup": backup, "trusted": trusted, "hashes": hashes}


def unchanged(plan):
    for name, digest in plan["hashes"].items():
        if not Path(name).is_file() or upgrade.file_sha(Path(name)) != digest:
            reject("INPUT_CHANGED")


def preserve_inputs(plan):
    bootstrap = desktop_modules()[0]
    unchanged(plan)
    archive = bootstrap.private_directory(plan["home"] / ("recovery-" + uuid4().hex))
    for number, (name, digest) in enumerate(plan["hashes"].items()):
        copied = archive / (str(number) + ".original")
        write_private(copied, Path(name).read_bytes())
        if upgrade.file_sha(copied) != digest:
            reject("BACKUP_COPY_CHANGED")
    bootstrap.atomic_json(archive / "original-hashes.json", plan["hashes"])
    unchanged(plan)
    return archive


def attempt_row(source, plan):
    row = source.execute(
        "SELECT id,request_id,version,status,phase,source_revision,target_revision,"
        "artifact_sha256,manifest_sha256,backup_manifest_sha256,finished_at,result_code "
        "FROM release_history WHERE id=%s", (UUID(RELEASE),),
    ).fetchone()
    if (row is None or str(row[1]) != plan["marked"]["request_id"]
            or row[5:7] != (SOURCE, HEAD)
            or row[7:10] != (plan["trusted"]["zip_sha256"],
                            plan["trusted"]["manifest_sha256"],
                            upgrade.sha(canonical(plan["backup"])))
            or not ((row[2:5] == (1, "running", "validation") and row[10:] == (None, None))
                    or (row[2:5] == (2, "succeeded", "complete") and row[10] is not None
                        and row[11] == "DELIVERY_LOCAL_VERIFIED"))):
        reject("LEDGER_REJECTED")
    if source.execute("SELECT id FROM release_history WHERE status='running' AND id<>%s",
                      (UUID(RELEASE),)).fetchall():
        reject("OTHER_ATTEMPT")
    if source.execute("SELECT version_num FROM alembic_version").fetchall() != [(HEAD,)]:
        reject("HEAD_REJECTED")
    if source.execute("SELECT id FROM deployment_instances").fetchall() != [
        (UUID(plan["sealed"]["instance"]),),
    ]:
        reject("INSTANCE_REJECTED")
    return row


def without_attempt(snapshot):
    rows = {**snapshot["rows"]}
    rows["release_history"] = [row for row in rows["release_history"]
                               if json.loads(row)["id"] != RELEASE]
    return {**snapshot, "rows": rows}


def check_source(source, destination, comparator, baseline, target, security, plan):
    attempt_row(source, plan)
    current = comparator.snapshot(source)
    filtered = without_attempt(current)
    comparator.preserved(baseline, filtered)
    upgrade.compare_release_snapshot(comparator, target, filtered, destination, source, HEAD)
    if comparator.security_catalog(source) != security:
        reject("SECURITY_CHANGED")
    if source.execute("SELECT count(*) FROM pg_constraint WHERE NOT convalidated").fetchone()[0]:
        reject("CONSTRAINT_INVALID")
    upgrade.verify_vault(source, plan["key"], UUID(plan["sealed"]["instance"]))
    unchanged(plan)
    return current


def close_attempt(source, plan):
    row = attempt_row(source, plan)
    if row[3] == "succeeded":
        return
    timestamp = datetime.now(UTC)
    if source.execute(
        "UPDATE release_history SET version=version+1,updated_at=%s,finished_at=%s,"
        "status='succeeded',phase='complete',result_code='DELIVERY_LOCAL_VERIFIED' "
        "WHERE id=%s AND request_id=%s AND version=1 AND status='running' AND phase='validation'",
        (timestamp, timestamp, UUID(RELEASE), UUID(plan["marked"]["request_id"])),
    ).rowcount != 1:
        reject("LEDGER_CAS_FAILED")


def complete_receipt(plan):
    bootstrap = desktop_modules()[0]
    value = {"state": "verified_pending_reopening", "release": RELEASE,
             "request_id": plan["marked"]["request_id"], "head": HEAD,
             "instance": plan["sealed"]["instance"], "backup": plan["backup"],
             "schema_change": True, "source_revision": SOURCE, "bootstrap_changed": False,
             "artifact_sha256": plan["trusted"]["zip_sha256"],
             "manifest_sha256": plan["trusted"]["manifest_sha256"],
             "maintenance_sha256": upgrade.sha(plan["marker"])}
    value["receipt_mac"] = hmac.digest(plan["key"], canonical(value), "sha256").hex()
    path = plan["evidence"] / "complete.json"
    if path.exists():
        if json.loads(path.read_text()) != value:
            reject("RECEIPT_CHANGED")
    else:
        bootstrap.atomic_json(path, value)
    return path


def validate_sql(plan, credentials):
    importlib.import_module("app.main")
    from tools import delivery_support

    comparator = delivery_support.load_support()
    connection = {**plan["sealed"]["connection"],
                  "migrator_password": credentials["migrator_password"]}
    body = Connection(**connection)
    with connection_options(body) as options:
        preflight_credentials(body, options, plan["sealed"]["instance"])
        migration = role_options(options, body, "ocote_migrador")
        with psycopg.connect(**migration, autocommit=True) as source:
            with source.transaction(force_rollback=True):
                source.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
                attempt_row(source, plan)
            for lock in (LOCK_KEY, CONFIG_LOCK):
                if not source.execute("SELECT pg_try_advisory_lock(%s)", (lock,)).fetchone()[0]:
                    reject("RELEASE_LOCKED")
            upgrade.quiet(source)
            with isolated_restore(body, options, credentials, plan["metadata"]) as name:
                admin = {**options, "user": "postgres",
                         "password": credentials["restore_admin_password"]}
                with upgrade.restore_payload(plan["evidence"] / "before.dump.enc", plan["key"],
                                             UUID(plan["sealed"]["instance"])) as dump:
                    if (upgrade.file_sha(dump) != plan["backup"]["sha256"]
                            or dump.stat().st_size != plan["backup"]["bytes"]):
                        reject("PLAINTEXT_REJECTED")
                    upgrade.pg_run(plan["root"] / "postgres/bin/pg_restore.exe", admin, name,
                                   ["--exit-on-error", str(dump)])
                with psycopg.connect(**(migration | {"dbname": name}),
                                     autocommit=True) as destination:
                    heads = destination.execute(
                        "SELECT version_num FROM alembic_version",
                    ).fetchall()
                    if heads != [
                        (SOURCE,),
                    ]:
                        reject("BACKUP_HEAD_REJECTED")
                    baseline = comparator.snapshot(destination)
                    upgrade.verify_vault(destination, plan["key"], UUID(plan["sealed"]["instance"]))
                    upgrade.migrate(migration | {"dbname": name})
                    target, security = (comparator.snapshot(destination),
                                        comparator.security_catalog(destination))
                    comparator.preserved(baseline, target)
                    upgrade.migrate(migration | {"dbname": name})
                    if (comparator.snapshot(destination) != target
                            or comparator.security_catalog(destination) != security):
                        reject("RESTORE_NOT_NOOP")
                    first = check_source(source, destination, comparator, baseline, target,
                                         security, plan)
                    upgrade.migrate(migration)
                    if comparator.snapshot(source) != first:
                        reject("SOURCE_NOT_NOOP")
                    upgrade.quiet(source)
                    check_source(source, destination, comparator, baseline, target,
                                 security, plan)
                    with source.transaction():
                        close_attempt(source, plan)
                    check_source(source, destination, comparator, baseline, target,
                                 security, plan)
    return complete_receipt(plan)


def recover(base, credentials, operator):
    bootstrap, launcher, host, managed = desktop_modules()
    plan = load_plan(base)
    if not plan["sealed"]["connection"].get("runtime_password"):
        plan["sealed"]["connection"]["runtime_password"] = read_password(
            "PostgreSQL ocote_runtime: ",
        )
    archive = preserve_inputs(plan)
    owner = host.OwnedPostgres()
    success = False
    try:
        if launcher.port_open(plan["metadata"]["port"]):
            reject("POSTGRES_ALREADY_RUNNING")
        from app.services import portable_postgres

        with portable_postgres.desktop_profile(), upgrade.operation_budget(1800):
            owner.observe(portable_postgres.ensure_started, plan["state"], plan["metadata"],
                          plan["root"] / "postgres")
            with connection_options(Connection(**(plan["sealed"]["connection"] | {
                "migrator_password": credentials["migrator_password"],
            }))) as options:
                with psycopg.connect(**(options | {"user": "postgres",
                    "password": credentials["restore_admin_password"]}), autocommit=True) as admin:
                    check_administrator(admin, Connection(**(plan["sealed"]["connection"] | {
                        "migrator_password": credentials["migrator_password"],
                    })), "postgres", plan["metadata"])
            validate_sql(plan, credentials)
            bootstrap.atomic_json(archive / "validated.json", {
                "release": RELEASE, "request_id": plan["marked"]["request_id"],
                "artifact_sha256": plan["trusted"]["zip_sha256"], "head": HEAD,
            })
            result = managed.resume_reopening({
                "base": plan["base"], "version": VERSION,
                "candidate_path": plan["candidate_path"], "evidence": plan["evidence"],
                "pending": plan["pending"],
            }, operator, before_commit=lambda: owner.close(timeout=60))
            success = True
            return result
    except Exception as error:
        diagnostic = host.update_failure(error)
        bootstrap.atomic_json(archive / "failure.json", {
            "release": RELEASE, "state": "blocked", "maintenance_retained": True,
            "code": diagnostic["code"], "diagnostic": diagnostic.get("diagnostic", {}),
        })
        raise
    finally:
        if not success:
            marker = plan["state"] / "maintenance.json"
            if not marker.exists():
                write_private(marker, plan["marker"])
            if not plan["pending_path"].exists():
                bootstrap.atomic_json(plan["pending_path"], plan["pending"])
        try:
            owner.close(timeout=60)
        finally:
            plan["sealed"].clear()
            credentials.clear()


@contextmanager
def uuid_database(administrative):
    name, identity = "ocote_f2_test_" + uuid4().hex, None
    created = False
    try:
        with psycopg.connect(**administrative, autocommit=True) as admin:
            actual = admin.execute("SELECT host(inet_server_addr()),inet_server_port(),"
                "current_setting('server_version_num'),current_user,"
                "(SELECT rolsuper FROM pg_roles WHERE rolname=current_user)").fetchone()
            if actual != ("127.0.0.1", administrative["port"], "180004", "postgres", True):
                reject("PG1_IDENTITY_REJECTED")
            statement = sql.SQL("CREATE DATABASE {} OWNER ocote_migrador TEMPLATE template0")
            admin.execute(statement.format(sql.Identifier(name)))
            created = True
            identity = admin.execute("SELECT oid,pg_get_userbyid(datdba) FROM pg_database "
                                     "WHERE datname=%s", (name,)).fetchone()
        with psycopg.connect(**(administrative | {"dbname": name}), autocommit=True) as target:
            target.execute("ALTER SCHEMA public OWNER TO ocote_migrador")
            target.execute("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
            target.execute("CREATE EXTENSION btree_gist")
        yield name
    finally:
        if created:
            with psycopg.connect(**administrative, autocommit=True) as admin:
                current = admin.execute("SELECT oid,pg_get_userbyid(datdba) FROM pg_database "
                                        "WHERE datname=%s", (name,)).fetchone()
                count = admin.execute("SELECT count(*) FROM pg_stat_activity WHERE datname=%s",
                                      (name,)).fetchone()[0]
                if (identity is None or current != identity
                    or identity[1] != "ocote_migrador" or count):
                    reject("PG1_CLEANUP_REQUIRED")
                admin.execute(sql.SQL("DROP DATABASE {}").format(sql.Identifier(name)))


def read_password(prompt):
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        return getpass.getpass(prompt)


def main():
    parser = argparse.ArgumentParser(description="Verificacion PG1 y recuperacion Desktop cercada")
    commands = parser.add_subparsers(dest="action", required=True)
    pg1 = commands.add_parser("pg1")
    pg1.add_argument("--pg-bin", type=Path, required=True)
    pg1.add_argument("--port", type=int, default=5432)
    pg1.add_argument("--schema-step", choices=[
        "0012-0013", "0013-0014", "0014-0015", "0015-0016", "0016-0017",
    ], default="0016-0017")
    recovery = commands.add_parser("recover")
    recovery.add_argument("--base", type=Path,
                          default=Path(os.environ["LOCALAPPDATA"]) / "OCOTE")
    arguments = parser.parse_args()
    credentials = {}
    try:
        if arguments.action == "pg1":
            if os.environ.get("OCOTE_RUN_PG_TESTS") != "1":
                reject("PG1_OPT_IN_REQUIRED")
            PG1_CREDENTIALS.update({"admin_password": read_password("PostgreSQL postgres: "),
                "migrator_password": read_password("PostgreSQL ocote_migrador: "),
                "pg_bin": str(arguments.pg_bin.absolute()), "port": arguments.port})
            import pytest

            test = str(Path(__file__).resolve().parents[1] / "tests/test_delivery_postgres.py")
            name = {"0012-0013": "test_real_0012_to_0013_encrypted_restore",
                    "0013-0014": "test_real_0013_to_0014_encrypted_restore",
                    "0014-0015": "test_real_0014_to_0015_encrypted_restore",
                    "0015-0016": "test_real_0015_to_0016_encrypted_restore",
                    "0016-0017": "test_real_0016_to_0017_encrypted_restore"}[arguments.schema_step]
            return pytest.main(["-q", "--tb=short", "-s",
                        test + "::" + name])
        operator = input("Operador responsable: ").strip()
        if not operator or len(operator) > 160:
            reject("OPERATOR_REQUIRED")
        credentials.update({"restore_admin_role": "postgres",
            "restore_admin_password": read_password("PostgreSQL postgres: "),
            "migrator_password": read_password("PostgreSQL ocote_migrador: ")})
        result = recover(arguments.base, credentials, operator)
        print(json.dumps({"state": "reopened", "release": RELEASE, "receipt": str(result)}))
        return 0
    except Exception as error:
        code = getattr(error, "code", "DELIVERY_RECOVERY_FAILED")
        if not isinstance(code, str) or not re.fullmatch(r"DELIVERY_[A-Z_]{1,100}", code):
            code = "DELIVERY_RECOVERY_FAILED"
        print(json.dumps({"state": "blocked", "code": code, "maintenance_retained": True}))
        return 1
    finally:
        credentials.clear()
        PG1_CREDENTIALS.clear()


if __name__ == "__main__":
    sys.modules["tools.delivery_recovery"] = sys.modules[__name__]
    raise SystemExit(main())