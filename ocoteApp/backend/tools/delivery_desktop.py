from contextlib import contextmanager
from pathlib import Path
from uuid import UUID, uuid4

import psycopg
from psycopg import sql

from app.core.errors import CommandError
from app.schemas.installation import Connection
from app.services.installation import connection_options, inspect_role, role_options
from tools.delivery import sha, verify_directory
from tools.delivery_operations import reopen
from tools.delivery_runtime import read_bootstrap
from tools.delivery_security import verify_signature
from tools.delivery_upgrade import upgrade


@contextmanager
def checked_connection(options, label):
    try:
        connection = psycopg.connect(**options, autocommit=True)
    except psycopg.Error as error:
        if (getattr(error, "sqlstate", None) == "28P01"
                or "password authentication failed" in str(error).lower()):
            raise CommandError(422, "DESKTOP_" + label + "_AUTH_REJECTED") from None
        raise CommandError(503, "DESKTOP_SQL_CONNECTION_UNAVAILABLE") from None
    try:
        yield connection
    finally:
        connection.close()


def preflight_credentials(body, options, identity):
    for role, label in (("ocote_runtime", "RUNTIME"), ("ocote_migrador", "MIGRATOR")):
        with checked_connection(role_options(options, body, role), label) as connection:
            connection.execute("BEGIN READ ONLY")
            try:
                inspect_role(connection, body, role, virgin=False)
                instance = connection.execute("SELECT id FROM deployment_instances").fetchone()
                if instance != (UUID(identity),):
                    raise CommandError(409, "DESKTOP_DATABASE_IDENTITY_REJECTED")
            finally:
                connection.execute("ROLLBACK")


def check_administrator(connection, body, role, metadata):
    actual = connection.execute(
        "SELECT current_database(),host(inet_server_addr()),inet_server_port(),"
        "current_setting('server_version_num'),current_user,"
        "(SELECT rolsuper FROM pg_roles WHERE rolname=current_user)"
    ).fetchone()
    if (actual is None or actual[:3] != (body.database, body.approved_address, body.port)
            or not 180000 <= int(actual[3]) < 190000 or actual[4] != role):
        raise CommandError(409, "DESKTOP_DATABASE_IDENTITY_REJECTED")
    if not actual[5]:
        raise CommandError(403, "DESKTOP_RESTORE_ADMIN_PERMISSIONS")
    if metadata is not None:
        data = connection.execute("SELECT current_setting('data_directory')").fetchone()
        if data is None or Path(data[0]).resolve() != Path(metadata["data_directory"]).resolve():
            raise CommandError(409, "DESKTOP_DATABASE_IDENTITY_REJECTED")


@contextmanager
def isolated_restore(body, options, credentials, metadata):
    role = credentials.get("restore_admin_role", "postgres")
    password = credentials.get("restore_admin_password", "")
    if (not isinstance(role, str) or not 1 <= len(role) <= 63
            or not isinstance(password, str) or not password or len(password) > 1024
            or (metadata is not None and role != "postgres")):
        raise CommandError(422, "DESKTOP_RESTORE_ADMIN_REQUIRED")
    administrative = {**options, "user": role, "password": password}
    name, identity = "ocote_f2_restore_" + uuid4().hex, None
    created = False
    try:
        with checked_connection(administrative, "RESTORE_ADMIN") as connection:
            check_administrator(connection, body, role, metadata)
            connection.execute(sql.SQL(
                "CREATE DATABASE {} OWNER ocote_migrador ENCODING 'UTF8' TEMPLATE template0"
            ).format(sql.Identifier(name)))
            created = True
            identity = connection.execute(
                "SELECT oid,pg_get_userbyid(datdba) FROM pg_database WHERE datname=%s", (name,)
            ).fetchone()
            connection.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(
                sql.Identifier(name)
            ))
            connection.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO ocote_runtime").format(
                sql.Identifier(name)
            ))
        with checked_connection(administrative | {"dbname": name}, "RESTORE_ADMIN") as target:
            target.execute("ALTER SCHEMA public OWNER TO ocote_migrador")
            target.execute("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
            target.execute("GRANT USAGE ON SCHEMA public TO ocote_runtime")
            target.execute("CREATE EXTENSION btree_gist")
        yield name
    finally:
        try:
            if created:
                with checked_connection(administrative, "RESTORE_ADMIN") as connection:
                    check_administrator(connection, body, role, metadata)
                    current = connection.execute(
                        "SELECT oid,pg_get_userbyid(datdba) FROM pg_database WHERE datname=%s",
                        (name,),
                    ).fetchone()
                    sessions = connection.execute(
                        "SELECT count(*) FROM pg_stat_activity WHERE datname=%s", (name,)
                    ).fetchone()
                    if (identity is None or current != identity
                            or identity[1] != "ocote_migrador" or sessions != (0,)):
                        raise CommandError(409, "DESKTOP_RESTORE_CLEANUP_REQUIRED")
                    connection.execute(sql.SQL("DROP DATABASE {}").format(sql.Identifier(name)))
        except Exception:
            failure = CommandError(409, "DESKTOP_RESTORE_CLEANUP_REQUIRED")
            failure.restore_database = name
            raise failure from None
        finally:
            administrative.clear()


def desktop_update(config, evidence, credentials, owner, *, reopening=False):
    local = config.local
    root = Path(local["release_directory"])
    trusted = verify_signature(local["artifact"], local["signature"], local["public_key"])
    verify_directory(root)
    state = Path(local["state_directory"])
    sealed = read_bootstrap(state)
    identity = str(UUID(sealed["instance"]))
    if sealed["auth_origin"] != config.origin:
        raise ValueError("Sealed origin differs")
    operator = credentials.get("operator", "")
    if not isinstance(operator, str) or not operator.strip() or len(operator) > 160:
        raise ValueError("Explicit operator required")
    try:
        if reopening:
            return reopen(
                state=state, receipt=Path(evidence) / "complete.json",
                maintenance=state / "maintenance.json", expected_instance=identity,
                origin=config.origin, ca_file=local["ca_file"], artifact=local["artifact"],
                signature=local["signature"], public_key=local["public_key"], operator=operator,
            )
        if Path(evidence).exists() or (state / "maintenance.json").exists():
            raise CommandError(409, "DELIVERY_EXISTING_ATTEMPT")
        connection = dict(sealed["connection"])
        connection.update(
            runtime_password=credentials.get("runtime_password", ""),
            migrator_password=credentials.get("migrator_password", ""),
        )
        body = Connection(**connection)
        if "portable_postgres" in sealed:
            from app.services.portable_postgres import ensure_started

            owner.observe(ensure_started, state, sealed["portable_postgres"], root / "postgres")
        with connection_options(body) as options:
            preflight_credentials(body, options, identity)
            with isolated_restore(
                body, options, credentials, sealed.get("portable_postgres")
            ) as name:
                result = upgrade(
                    body, artifact=local["artifact"], trusted_sha256=trusted["zip_sha256"],
                    restore_database=name, pg_bin=root / "postgres/bin",
                    evidence=evidence, maintenance=state / "maintenance.json", operator=operator,
                    restore_options=options | {
                        "user": credentials.get("restore_admin_role", "postgres"),
                        "password": credentials.get("restore_admin_password", ""),
                    },
                )
        if result.get("state") != "verified_pending_reopening":
            raise ValueError("Upgrade did not produce verified receipt")
        if sha(Path(local["artifact"]).read_bytes()) != trusted["zip_sha256"]:
            raise ValueError("Artifact changed during upgrade")
        return result
    finally:
        sealed.clear()