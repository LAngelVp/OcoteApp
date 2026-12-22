import getpass
import hashlib
import hmac
import importlib
import json
import os
import re
import shutil
import subprocess
import time
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

import psycopg
from alembic.config import Config
from alembic.script import ScriptDirectory
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from psycopg import sql
from sqlalchemy import create_engine

from alembic import command
from app.core.config import BACKEND_DIR
from app.core.errors import CommandError
from app.core.security import CONFIG_LOCK
from app.core.vault import EncryptedValue, OSSealedFile, Vault, WrappedKey
from app.schemas.installation import Connection
from app.services.installation import (
    COMPATIBLE_SOURCES,
    HEAD,
    LOCK_KEY,
    canonical,
    connection_options,
    inspect_role,
    private_directory,
    role_options,
    write_private,
)
from app.services.platform import seal_path
from tools.delivery import sha, verify

_operation_deadline = ContextVar("ocote_upgrade_deadline", default=None)


@contextmanager
def operation_budget(seconds):
    if type(seconds) is not int or not 1 <= seconds <= 3600:
        raise CommandError(422, "DELIVERY_OPERATION_BUDGET_INVALID")
    token = _operation_deadline.set(time.monotonic() + seconds)
    try:
        yield
    finally:
        _operation_deadline.reset(token)


def budget_checkpoint():
    deadline = _operation_deadline.get()
    if deadline is not None and time.monotonic() >= deadline:
        raise CommandError(503, "DELIVERY_OPERATION_BUDGET_EXCEEDED")


def quiet(connection):
    budget_checkpoint()
    if connection.execute(
        "SELECT count(*) FROM pg_stat_activity WHERE datname=current_database()"
        " AND pid<>pg_backend_pid() AND backend_type='client backend'",
    ).fetchone()[0]:
        raise CommandError(409, "DELIVERY_WRITERS_PRESENT")


def verify_vault(connection, root, instance):
    vault = Vault(root, instance, "windows-dpapi-v1")
    for row in connection.execute(
        "SELECT k.id,k.instance_id,k.purpose,k.epoch,k.root_key_ref,k.nonce,k.wrapped_dek,"
        "e.owner_id,e.secret_version,e.nonce,e.ciphertext,e.key_id FROM encrypted_secrets e"
        " JOIN secret_key_versions k ON k.id=e.key_id"
    ).fetchall():
        vault.decrypt(WrappedKey(*row[:7]), EncryptedValue(row[11], *row[7:11]))


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def migrate(options):
    config = Config(str(BACKEND_DIR / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND_DIR / "alembic"))
    if ScriptDirectory.from_config(config).get_heads() != [HEAD]:
        raise CommandError(409, "DELIVERY_TARGET_UNSUPPORTED")
    engine = create_engine("postgresql+psycopg://", hide_parameters=True,
                           creator=lambda: psycopg.connect(**options))
    try:
        with engine.connect() as connection:
            config.attributes.update(connection=connection, expected_database=options["dbname"])
            command.upgrade(config, HEAD)
    finally:
        engine.dispose()


def supported_source(rows):
    if len(rows) != 1 or rows[0][0] not in COMPATIBLE_SOURCES:
        raise CommandError(409, "DELIVERY_SOURCE_UNSUPPORTED")
    return rows[0][0]


@contextmanager
def restore_payload(encrypted, root, instance):
    target = encrypted.parent / (uuid4().hex + ".restore.dump")
    created = False
    try:
        try:
            metadata = json.loads(encrypted.with_suffix(".json").read_text())
            context = metadata["context"].encode("ascii")
            values = json.loads(context)
            if (
                metadata["algorithm"] != "AES-256-GCM"
                or values["instance"] != str(instance)
                or values["head"] not in COMPATIBLE_SOURCES
                or values["sha256"] != metadata["plaintext_sha256"]
            ):
                raise ValueError("Invalid backup context")
            key = AESGCM(root).decrypt(
                bytes.fromhex(metadata["wrap_nonce"]),
                bytes.fromhex(metadata["wrapped_dek"]),
                context,
            )
            decryptor = Cipher(
                algorithms.AES(key),
                modes.GCM(
                    bytes.fromhex(metadata["nonce"]),
                    bytes.fromhex(metadata["tag"]),
                ),
            ).decryptor()
            decryptor.authenticate_additional_data(context)
            write_private(target, b"")
            created = True
            with encrypted.open("rb") as source, target.open("wb") as destination:
                while chunk := source.read(1048576):
                    destination.write(decryptor.update(chunk))
                destination.write(decryptor.finalize())
                destination.flush()
                os.fsync(destination.fileno())
            if file_sha(target) != metadata["plaintext_sha256"]:
                raise ValueError("Backup digest differs")
        except (InvalidTag, ValueError, TypeError, KeyError, OSError):
            raise CommandError(503, "DELIVERY_BACKUP_AUTHENTICATION_FAILED") from None
        yield target
    finally:
        if created:
            target.unlink(missing_ok=True)


def encrypt_backup(dump, root, instance, *, head=HEAD):
    if head not in COMPATIBLE_SOURCES:
        raise CommandError(409, "DELIVERY_SOURCE_UNSUPPORTED")
    with dump.open("rb") as source:
        original_hash = hashlib.file_digest(source, "sha256").hexdigest()
    context = canonical({"instance": str(instance), "head": head, "sha256": original_hash})
    data_key = AESGCM.generate_key(bit_length=256)
    nonce, wrap_nonce = os.urandom(12), os.urandom(12)
    wrapped = AESGCM(root).encrypt(wrap_nonce, data_key, context)
    encryptor = Cipher(algorithms.AES(data_key), modes.GCM(nonce)).encryptor()
    encryptor.authenticate_additional_data(context)
    encrypted = dump.with_suffix(".dump.enc")
    write_private(encrypted, b"")
    with dump.open("rb") as source, encrypted.open("wb") as target:
        while chunk := source.read(1048576):
            target.write(encryptor.update(chunk))
        target.write(encryptor.finalize())
        target.flush()
        os.fsync(target.fileno())
    recovered_key = AESGCM(root).decrypt(wrap_nonce, wrapped, context)
    decryptor = Cipher(algorithms.AES(recovered_key), modes.GCM(nonce, encryptor.tag)).decryptor()
    decryptor.authenticate_additional_data(context)
    recovered = hashlib.sha256()
    with encrypted.open("rb") as source:
        while chunk := source.read(1048576):
            recovered.update(decryptor.update(chunk))
        recovered.update(decryptor.finalize())
    if recovered.hexdigest() != original_hash:
        raise CommandError(503, "DELIVERY_BACKUP_ENCRYPTION_FAILED")
    metadata = {
        "algorithm": "AES-256-GCM",
        "nonce": nonce.hex(),
        "tag": encryptor.tag.hex(),
        "wrapped_dek": wrapped.hex(),
        "wrap_nonce": wrap_nonce.hex(),
        "context": context.decode("ascii"),
        "plaintext_sha256": original_hash,
    }
    write_private(encrypted.with_suffix(".json"), canonical(metadata))
    return encrypted


def pg_run(executable, options, database, extra):
    budget_checkpoint()
    environment = {name: value for name, value in os.environ.items() if not name.startswith("PG")}
    environment.update(
        PGPASSWORD=options["password"],
        PGHOSTADDR=options["hostaddr"],
        PGSSLMODE=options["sslmode"],
        PGOPTIONS="-c timezone=UTC",
    )
    if options.get("sslrootcert"):
        environment["PGSSLROOTCERT"] = options["sslrootcert"]
    result = subprocess.run(
        [
            str(executable),
            "-w",
            "-h",
            options["host"],
            "-p",
            str(options["port"]),
            "-U",
            options["user"],
            "-d",
            database,
            *extra,
        ],
        env=environment,
        capture_output=True,
        timeout=600,
    )
    if result.returncode:
        operation = "RESTORE" if Path(executable).name.lower() == "pg_restore.exe" else "BACKUP"
        diagnostic = result.stderr.decode("utf-8", errors="replace").lower()
        if "password authentication failed" in diagnostic:
            code = "DELIVERY_" + operation + "_AUTH_REJECTED"
        elif "must be owner of extension" in diagnostic:
            code = "DELIVERY_RESTORE_EXTENSION_OWNER_REJECTED"
        else:
            code = "DELIVERY_" + operation + "_FAILED"
        raise CommandError(503, code)


def file_validator_revision(head):
    config = Config(str(BACKEND_DIR / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND_DIR / "alembic"))
    directory = ScriptDirectory.from_config(config)
    revision = directory.get_revision(head)
    while revision is not None:
        if revision.revision == "20261130_0012":
            return True
        if isinstance(revision.down_revision, tuple):
            raise CommandError(409, "DELIVERY_TARGET_UNSUPPORTED")
        revision = (directory.get_revision(revision.down_revision)
                if revision.down_revision else None)
    return False


def compare_release_snapshot(comparator, before, recovered, source, destination, head):
    try:
        return compare_release_catalog(comparator, before, recovered, source, destination, head)
    except Exception as error:
        code = getattr(error, "code", "SNAPSHOT_COMPARE_FAILED")
        if not isinstance(code, str) or not re.fullmatch(r"[A-Z][A-Z_]{1,79}", code):
            code = "SNAPSHOT_COMPARE_FAILED"
        if not code.startswith("DELIVERY_"):
            code = "DELIVERY_" + code
        failure = error if isinstance(error, CommandError) else CommandError(409, code)
        affected = sorted(name for name in set(dict(before.get("indexes", [])))
                          | set(dict(recovered.get("indexes", [])))
                          if dict(before.get("indexes", [])).get(name)
                          != dict(recovered.get("indexes", [])).get(name))
        failure.delivery_diagnostic = {
            "substage": "schema_snapshot_comparison",
            "comparison_code": code,
            "sections": sorted(key for key in before if before[key] != recovered.get(key)),
            "indexes": [name for name in affected if re.fullmatch(r"[a-z][a-z0-9_]{0,62}", name)],
            "expected_sha256": sha(canonical(before)),
            "actual_sha256": sha(canonical(recovered)),
        }
        raise failure from None


def compare_release_catalog(comparator, before, recovered, source, destination, head):
    if not file_validator_revision(head):
        return comparator.compare_restored(before, recovered, source, destination)
    validators = {
        "uq_active_file_validator": ("clamav", "windows_defender", "structural_only"),
        "uq_file_validator_kind": ("windows_defender", "structural_only"),
    }
    normalized = []
    candidates = ("local_storage", "clamav", "object_storage", "sso", "devops",
                  "outgoing_webhook", "windows_defender", "structural_only", "unknown")
    for snapshot, connection in ((before, source), (recovered, destination)):
        indexes = dict(snapshot["indexes"])
        for name, kinds in validators.items():
            if name not in indexes:
                raise CommandError(409, "DELIVERY_RESTORE_INDEX_MISSING")
            indexes[name] = comparator.canonical_kind_predicate(indexes[name], kinds,
                                                                element_casts=True)
            shape = connection.execute(
                "SELECT i.indisunique,i.indisprimary,i.indisvalid,i.indisready,"
                "i.indnullsnotdistinct,i.indkey::text,i.indclass::text,i.indcollation::text,"
                "i.indoption::text,i.indnatts,i.indnkeyatts,am.amname,t.relname,"
                "pg_get_expr(i.indexprs,i.indrelid),pg_get_expr(i.indpred,i.indrelid) "
                "FROM pg_index i JOIN pg_class c ON c.oid=i.indexrelid "
                "JOIN pg_class t ON t.oid=i.indrelid JOIN pg_am am ON am.oid=c.relam "
                "JOIN pg_namespace n ON n.oid=c.relnamespace "
                "WHERE n.nspname='public' AND c.relname=%s", (name,),
            ).fetchone()
            expected_expression = "true" if name == "uq_active_file_validator" else None
            if (shape is None or shape[:5] != (True, False, True, True, False)
                    or shape[9:14] != (1, 1, "btree", "integration_configs", expected_expression)):
                raise CommandError(409, "DELIVERY_RESTORE_INDEX_SHAPE_REJECTED")
            predicate = shape[-1]
            with connection.transaction(force_rollback=True):
                connection.execute("SET TRANSACTION READ ONLY")
                truth = tuple(connection.execute(sql.SQL(
                    "SELECT {} FROM (SELECT %s::varchar(20) kind,%s::boolean is_active) candidate"
                ).format(sql.SQL(predicate)), (kind, active)).fetchone()[0]
                              for kind in candidates for active in (False, True))
            expected = tuple(kind in kinds and (active or name == "uq_file_validator_kind")
                             for kind in candidates for active in (False, True))
            if truth != expected:
                raise CommandError(409, "DELIVERY_RESTORE_INDEX_PREDICATE_REJECTED")
            properties = (shape[:-1], comparator.index_properties(connection, name))
            if snapshot is before:
                normalized.append((name, properties))
            elif properties != dict(normalized).get(name):
                raise CommandError(409, "DELIVERY_RESTORE_INDEX_CATALOG_DIFFERS")
        snapshot_copy = {**snapshot, "indexes": sorted(indexes.items())}
        if snapshot is before:
            original = snapshot_copy
        else:
            restored = snapshot_copy
    return comparator.compare_restored(original, restored, source, destination)


def upgrade(
    body, *, artifact, trusted_sha256, restore_database, pg_bin, evidence, maintenance, operator,
    restore_options=None,
):
    if (
        not re.fullmatch(r"[a-f0-9]{64}", trusted_sha256)
        or sha(
            Path(artifact).read_bytes(),
        )
        != trusted_sha256
    ):
        raise CommandError(409, "DELIVERY_ARTIFACT_UNTRUSTED")
    manifest = verify(artifact)
    if not re.fullmatch(r"ocote_f2_restore_[a-f0-9]{32}", restore_database):
        raise CommandError(409, "DELIVERY_ISOLATED_RESTORE_REQUIRED")
    if not operator.strip() or len(operator) > 160:
        raise CommandError(422, "DELIVERY_OPERATOR_REQUIRED")
    pg_bin, evidence, maintenance = Path(pg_bin), Path(evidence), Path(maintenance)
    if evidence.exists() or maintenance.exists():
        raise CommandError(409, "DELIVERY_EXISTING_ATTEMPT")
    for binary in ("pg_dump.exe", "pg_restore.exe"):
        if not (pg_bin / binary).is_file():
            raise CommandError(503, "DELIVERY_POSTGRES_BINARIES_REQUIRED")
    private_directory(evidence)
    private_directory(maintenance.parent)
    importlib.import_module("app.main")
    from tools import delivery_support

    comparator = (
        delivery_support.load_support()
        if hasattr(delivery_support, "load_support")
        else delivery_support
    )
    snapshotter = comparator

    with connection_options(body) as options:
        migration = role_options(options, body, "ocote_migrador")
        restoration = dict(restore_options) if restore_options is not None else migration
        if any(restoration.get(name) != migration.get(name) for name in (
            "host", "hostaddr", "port", "sslmode", "sslrootcert",
        )):
            raise CommandError(409, "DELIVERY_ISOLATED_RESTORE_REQUIRED")
        with psycopg.connect(**migration, autocommit=True) as source:
            for key in (LOCK_KEY, CONFIG_LOCK):
                if not source.execute("SELECT pg_try_advisory_lock(%s)", (key,)).fetchone()[0]:
                    raise CommandError(409, "DELIVERY_RELEASE_LOCKED")
            quiet(source)
            inspect_role(source, body, "ocote_migrador", virgin=False)
            source_head = supported_source(
                source.execute("SELECT version_num FROM alembic_version").fetchall()
            )
            if source.execute(
                "SELECT count(*) FROM release_history WHERE status='running'",
            ).fetchone()[0]:
                raise CommandError(409, "DELIVERY_INCOMPLETE_RELEASE")
            instance = source.execute("SELECT id FROM deployment_instances").fetchone()[0]
            root_path = seal_path(instance)
            root = OSSealedFile(root_path, instance).read()
            verify_vault(source, root, instance)
            root_digest = sha(root_path.read_bytes())
            request_id, attempt = uuid4(), uuid4()
            marker = canonical(
                {
                    "state": "maintenance",
                    "head": HEAD,
                    "instance": str(instance),
                    "request_id": str(request_id),
                    "release": str(attempt),
                }
            )
            write_private(maintenance, marker)
            write_private(evidence / "master.dpapi", root_path.read_bytes())
            original = snapshotter.snapshot(source)
            security = comparator.security_catalog(source)
            expected_target = {}
            expected_security = None

            def backup(label):
                nonlocal expected_security
                quiet(source)
                baseline = snapshotter.snapshot(source)
                dump = evidence / f"{label}.dump"
                write_private(dump, b"")
                pg_run(
                    pg_bin / "pg_dump.exe",
                    migration,
                    body.database,
                    ["--format=custom", "--file=" + str(dump)],
                )
                encrypted = encrypt_backup(dump, root, instance, head=source_head)
                original_sha, original_size = file_sha(dump), dump.stat().st_size
                dump.unlink()
                with psycopg.connect(
                    **(migration | {"dbname": restore_database}), autocommit=True
                ) as destination:
                    existing = destination.execute(
                        "SELECT count(*) FROM pg_tables WHERE schemaname='public'",
                    ).fetchone()[0]
                    if existing:
                        raise CommandError(409, "DELIVERY_RESTORE_NOT_EMPTY")
                with restore_payload(encrypted, root, instance) as restored_dump:
                    pg_run(
                        pg_bin / "pg_restore.exe",
                        restoration,
                        restore_database,
                        ["--exit-on-error", str(restored_dump)],
                    )
                with psycopg.connect(
                    **(migration | {"dbname": restore_database}), autocommit=True
                ) as destination:
                    recovered = snapshotter.snapshot(destination)
                    try:
                        comparison_head = supported_source(source.execute(
                            "SELECT version_num FROM alembic_version",
                        ).fetchall())
                        compare_release_snapshot(comparator, baseline, recovered, source,
                                                 destination, comparison_head)
                    except Exception as error:
                        sections = sorted(
                            key for key in baseline if recovered.get(key) != baseline[key]
                        )
                        order_only = [key for key in sections if isinstance(baseline[key], list)
                                      and isinstance(recovered.get(key), list)
                                      and sorted(baseline[key], key=canonical)
                                      == sorted(recovered[key], key=canonical)]
                        write_private(evidence / "restore-comparison-failure.json", canonical({
                            "sections": sections, "order_only_sections": order_only,
                            "indexes": sorted({entry[0] for entry in baseline["indexes"]
                                               if entry not in recovered["indexes"]}),
                            "trigger_tables": sorted({entry[0] for entry in baseline["triggers"]
                                                      if entry not in recovered["triggers"]}),
                            "comparison_code": getattr(error, "code", None),
                            "source_timezone": source.execute("SHOW TimeZone").fetchone()[0],
                            "restored_timezone": destination.execute("SHOW TimeZone").fetchone()[0],
                            "source_sha256": sha(canonical(baseline)),
                            "restored_sha256": sha(canonical(recovered)),
                            "exception_type": type(error).__name__,
                        }))
                        failure = error if isinstance(error, CommandError) else CommandError(
                            409, "DELIVERY_RESTORED_SNAPSHOT_DIFFERS",
                        )
                        details = getattr(error, "delivery_diagnostic", {})
                        failure.delivery_diagnostic = {
                            **details, "substage": "before_restore_comparison",
                        }
                        raise failure from None
                    verify_vault(destination, root, instance)
                    if comparator.security_catalog(destination) != security:
                        raise CommandError(409, "DELIVERY_RESTORED_SECURITY_DIFFERS")
                    migrate(migration | {"dbname": restore_database})
                    expected_target.update(snapshotter.snapshot(destination))
                    comparator.preserved(baseline, expected_target)
                    expected_security = comparator.security_catalog(destination)
                    migrate(migration | {"dbname": restore_database})
                    if (snapshotter.snapshot(destination) != expected_target
                            or comparator.security_catalog(destination) != expected_security):
                        raise CommandError(409, "DELIVERY_MIGRATION_NOT_NOOP")
                    if source.execute(
                        "SELECT count(*) FROM pg_constraint WHERE NOT convalidated",
                    ).fetchone()[0]:
                        raise CommandError(409, "DELIVERY_CONSTRAINT_INVALID")
                receipt = {
                    "sha256": original_sha,
                    "encrypted_sha256": file_sha(encrypted),
                    "bytes": original_size,
                    "restore_input": "authenticated-decryption-of-encrypted-backup",
                    "verified_at": datetime.now(UTC).isoformat(),
                    "head": source_head,
                    "target_head": HEAD,
                    "source_revision": source_head,
                    "isolated_target_verified": True,
                }
                write_private(evidence / f"{label}-manifest.json", canonical(receipt))
                return receipt

            verified = backup("before")
            if (
                snapshotter.snapshot(source) != original
                or comparator.security_catalog(
                    source,
                )
                != security
                or sha(root_path.read_bytes()) != root_digest
            ):
                raise CommandError(409, "DELIVERY_SOURCE_CHANGED")
            timestamp = datetime.now(UTC)
            source.execute(
                "INSERT INTO release_history(id,created_at,updated_at,application_version,"
                "artifact_sha256,manifest_sha256,source_revision,target_revision,operator_ref,"
                "deployment_mode,phase,status,backup_manifest_sha256,backup_verified_at,request_id)"
                " VALUES(%s,%s,%s,'1.2.0',%s,%s,%s,%s,%s,%s,'validation','running',%s,%s,%s)",
                (
                    attempt,
                    timestamp,
                    timestamp,
                    trusted_sha256,
                    sha(canonical(manifest)),
                    source_head,
                    HEAD,
                    operator,
                    body.mode,
                    sha(canonical(verified)),
                    timestamp,
                    request_id,
                ),
            )
            migrate(migration)
            first = snapshotter.snapshot(source)
            comparator.preserved(original, first, ledger=True)
            with psycopg.connect(**(migration | {"dbname": restore_database}),
                                 autocommit=True) as destination:
                try:
                    compare_release_snapshot(comparator, expected_target | {"rows": first["rows"]},
                                             first, destination, source, HEAD)
                except CommandError as error:
                    error.delivery_diagnostic["substage"] = "target_catalog_comparison"
                    raise
            if comparator.security_catalog(source) != expected_security:
                raise CommandError(409, "DELIVERY_TARGET_SECURITY_DIFFERS")
            migrate(migration)
            if (snapshotter.snapshot(source) != first
                    or comparator.security_catalog(source) != expected_security
                    or sha(root_path.read_bytes()) != root_digest):
                raise CommandError(409, "DELIVERY_MIGRATION_NOT_NOOP")
            if source.execute("SELECT version_num FROM alembic_version").fetchall() != [(HEAD,)]:
                raise CommandError(409, "DELIVERY_TARGET_UNSUPPORTED")
            verify_vault(source, root, instance)
            comparator.preserved(original, snapshotter.snapshot(source), ledger=True)
            if (
                source.execute(
                    "UPDATE release_history SET version=version+1,updated_at=%s,finished_at=%s,"
                    "status='succeeded',phase='complete',result_code='DELIVERY_LOCAL_VERIFIED'"
                    " WHERE id=%s AND request_id=%s AND version=1 AND status='running'",
                    (timestamp, timestamp, attempt, request_id),
                ).rowcount
                != 1
            ):
                raise CommandError(409, "DELIVERY_LEDGER_CAS_FAILED")
            comparator.preserved(original, snapshotter.snapshot(source), ledger=True)
            if comparator.security_catalog(source) != expected_security:
                raise CommandError(409, "DELIVERY_SECURITY_CHANGED")
            completed = {
                "state": "verified_pending_reopening",
                "release": str(attempt),
                "request_id": str(request_id),
                "head": HEAD,
                "instance": str(instance),
                "backup": verified,
                "schema_change": source_head != HEAD,
                "source_revision": source_head,
                "bootstrap_changed": False,
                "artifact_sha256": trusted_sha256,
                "manifest_sha256": sha(canonical(manifest)),
                "maintenance_sha256": sha(marker),
            }
            completed["receipt_mac"] = hmac.digest(root, canonical(completed), "sha256").hex()
            write_private(evidence / "complete.json", canonical(completed))
            shutil.copyfile(artifact, evidence / "verified-artifact.zip")
            return {
                "head": HEAD,
                "state": "verified_pending_reopening",
                "maintenance_retained": True,
            }


def interactive_upgrade(arguments):
    body = Connection(
        mode=input("PostgreSQL mode (local/managed): "),
        host=input("Approved hostname: "),
        approved_address=input("Approved IP: "),
        port=int(input("Port: ")),
        database="ocoteAppDatabase",
        runtime_role="ocote_runtime",
        migrator_role="ocote_migrador",
        runtime_password=getpass.getpass("Runtime password (not saved): "),
        migrator_password=getpass.getpass("Migrator password (not saved): "),
        sslmode=input("Transport (disable/verify-full): "),
        ca_pem=Path(input("Public CA path: ")).read_text()
        if input("Managed TLS? (yes/no): ") == "yes"
        else "",
    )
    print(
        json.dumps(
            upgrade(
                body,
                artifact=arguments.artifact,
                trusted_sha256=arguments.trusted_sha256,
                restore_database=arguments.restore_database,
                pg_bin=arguments.pg_bin,
                evidence=arguments.evidence,
                maintenance=arguments.maintenance,
                operator=arguments.operator,
            )
        )
    )
