from pathlib import Path
from uuid import UUID, uuid4

from app.schemas.installation import Connection
from tools.delivery import sha, verify_directory
from tools.delivery_operations import reopen
from tools.delivery_runtime import read_bootstrap
from tools.delivery_security import verify_signature
from tools.delivery_upgrade import upgrade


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
        connection = dict(sealed["connection"])
        connection.update(
            runtime_password=credentials.get("runtime_password", ""),
            migrator_password=credentials.get("migrator_password", ""),
        )
        body = Connection(**connection)
        if "portable_postgres" in sealed:
            from app.services.portable_postgres import ensure_started

            owner.observe(ensure_started, state, sealed["portable_postgres"], root / "postgres")
        result = upgrade(
            body, artifact=local["artifact"], trusted_sha256=trusted["zip_sha256"],
            restore_database="ocote_f2_restore_" + uuid4().hex, pg_bin=root / "postgres/bin",
            evidence=evidence, maintenance=state / "maintenance.json", operator=operator,
        )
        if result.get("state") != "verified_pending_reopening":
            raise ValueError("Upgrade did not produce verified receipt")
        if sha(Path(local["artifact"]).read_bytes()) != trusted["zip_sha256"]:
            raise ValueError("Artifact changed during upgrade")
        return result
    finally:
        sealed.clear()