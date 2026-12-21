import hashlib
import json
import os
from pathlib import Path
from uuid import uuid4

import bootstrap
from launcher import Configuration, DesktopError, port_open


def managed_root():
    return Path(os.environ["LOCALAPPDATA"]) / "Programs/OCOTE Desktop"


def managed_version(bundle):
    from packaging.version import InvalidVersion, Version

    bundle = Path(bundle).absolute()
    root = managed_root().absolute()
    bootstrap.plain_path(bundle)
    if bundle == root:
        import zipfile

        artifact = bundle / "delivery/release.zip"
        if not artifact.is_file():
            return None
        with zipfile.ZipFile(artifact) as archive:
            value = json.loads(archive.read("manifest.json")).get("application_version")
        if not isinstance(value, str):
            raise DesktopError("VERSION_UNVERIFIED", "Falta version en el paquete firmado.")
        return Version(value)
    if bundle.parent != root:
        return None
    try:
        return Version(bundle.name)
    except InvalidVersion:
        raise DesktopError("MANAGED_PATH_REJECTED", "La carpeta de version no es valida.") from None


def signer(public):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    bootstrap.plain_path(Path(public).absolute())
    content = Path(public).read_bytes()
    try:
        key = serialization.load_pem_public_key(content)
    except (ValueError, TypeError):
        raise DesktopError("SIGNER_MISMATCH", "La clave autorizada no es valida.") from None
    if not isinstance(key, Ed25519PublicKey):
        raise DesktopError("SIGNER_MISMATCH", "Se requiere la clave Ed25519 autorizada.")
    return {
        "key_id": hashlib.sha256(key.public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )).hexdigest(),
        "pem_sha256": hashlib.sha256(content).hexdigest(),
    }


def remember_binding(bundle, base, config):
    from packaging.version import Version

    version = managed_version(bundle)
    if version is None:
        return
    home = Path(base) / "desktop-installation"
    public = Path(bundle) / "delivery/public.pem"
    manifest, _identity = bootstrap.verify_artifact(
        Path(bundle) / "delivery/release.zip", Path(bundle) / "delivery/release.zip.sig", public
    )
    declared = manifest.get("application_version")
    if not isinstance(declared, str) or Version(declared) != version:
        raise DesktopError("VERSION_UNVERIFIED", "Version gestionada no declarada en la firma.")
    anchor = home / "signing-public.pem"
    if anchor.exists():
        if signer(anchor) != signer(public):
            raise DesktopError("SIGNER_MISMATCH", "La firma no coincide con la clave del equipo.")
    else:
        with anchor.open("xb") as stream:
            stream.write(public.read_bytes())
    bootstrap.atomic_json(home / "desktop-binding.json", {
        "format": "ocote-desktop-binding-v1", "version": str(version),
        "bundle": str(Path(bundle).absolute()), "signer": signer(anchor),
        "config_sha256": bootstrap.digest(config),
        "artifact_sha256": bootstrap.digest(Path(bundle) / "delivery/release.zip"),
    })


def plan_transition(bundle, base, config, *, opening=None):
    bundle, base, config = (Path(value).absolute() for value in (bundle, base, config))
    version = managed_version(bundle)
    if version is None or not config.exists():
        return None
    bootstrap.plain_path(config)
    old = json.loads(config.read_text(encoding="utf-8"))
    values = Configuration.parse(old)
    if values.mode == "remote":
        return None
    previous_bundle = Path(values.local["python_executable"]).parent.parent
    if previous_bundle != managed_root() and previous_bundle.parent != managed_root():
        return None
    previous_version = managed_version(previous_bundle)
    home = base / "desktop-installation"
    binding = home / "desktop-binding.json"
    saved = json.loads(binding.read_text(encoding="utf-8")) if binding.is_file() else None
    if saved is not None:
        from packaging.version import Version

        previous_version = Version(saved["version"])
    if previous_version is None:
        return None
    state, tls = home / "state", home / "tls"
    expected = {
        "state_directory": state, "ca_file": tls / "ca.crt",
        "tls_certificate": tls / "server.crt", "tls_key": tls / "server.key",
        "artifact": previous_bundle / "delivery/release.zip",
        "signature": previous_bundle / "delivery/release.zip.sig",
        "public_key": previous_bundle / "delivery/public.pem",
    }
    if any(Path(values.local[name]) != path for name, path in expected.items()):
        raise DesktopError("MANAGED_PATH_REJECTED", "Las rutas gestionadas no son coherentes.")
    release = Path(values.local["release_directory"])
    if release.parent.parent != base / "versions" or release.name != "release":
        raise DesktopError("MANAGED_PATH_REJECTED", "La ruta de aplicacion no es gestionada.")
    for path in (*expected.values(), release, home):
        bootstrap.plain_path(path)
    anchor = home / "signing-public.pem"
    if binding.exists():
        saved = json.loads(binding.read_text(encoding="utf-8"))
        if (saved.get("format") != "ocote-desktop-binding-v1"
                or saved.get("config_sha256") != bootstrap.digest(config)
                or saved.get("version") != str(previous_version)
                or saved.get("bundle") != str(previous_bundle)
                or not anchor.is_file() or saved.get("signer") != signer(anchor)):
            raise DesktopError("MANAGED_PATH_REJECTED", "El registro privado no coincide.")
    elif Path(values.local["public_key"]).is_file():
        anchor = Path(values.local["public_key"])
    else:
        raise DesktopError(
            "SIGNER_ANCHOR_MISSING", "Falta la clave previamente autorizada; requiere recuperacion."
        )
    if signer(bundle / "delivery/public.pem") != signer(anchor):
        raise DesktopError("SIGNER_MISMATCH", "La firma no coincide con la clave del equipo.")
    if version < previous_version:
        raise DesktopError("DOWNGRADE_REJECTED", "No se puede abrir una version anterior.")
    artifact_hash = (
        opening.manifest["files"]["delivery/release.zip"]["sha256"]
        if opening is not None and opening.cached
        else bootstrap.digest(bundle / "delivery/release.zip")
    )
    if (binding.exists() and version == previous_version
            and saved.get("artifact_sha256") != artifact_hash):
        raise DesktopError("SAME_VERSION_REJECTED", "Misma version con artefacto diferente.")
    bundle_manifest = (
        opening.bundle(bundle) if opening is not None else bootstrap.verify_bundle(bundle)
    )
    if bundle_manifest.get("python_version") != "3.13.12":
        raise DesktopError("MANAGED_RUNTIME_REJECTED", "El runtime del bundle no es Python3.13.12.")
    verify = opening.artifact if opening is not None else bootstrap.verify_artifact
    manifest, identity = verify(
        bundle / "delivery/release.zip", bundle / "delivery/release.zip.sig", anchor
    )
    if manifest.get("python") != "3.13.12":
        raise DesktopError("MANAGED_RUNTIME_REJECTED", "El paquete no es Python3.13.12.")
    from packaging.version import Version

    signed_version = manifest.get("application_version")
    legacy_unchanged = (
        not binding.exists() and previous_bundle == bundle and identity == release.parent.name
        and (release.parent / "ready.json").is_file()
    )
    if legacy_unchanged:
        expected_files = {**manifest["files"], "manifest.json": {
            "bytes": len(bootstrap.canonical(manifest)),
            "sha256": hashlib.sha256(bootstrap.canonical(manifest)).hexdigest(),
        }}
        bootstrap.verified_tree(release, expected_files, None)
    if not legacy_unchanged and (
        not isinstance(signed_version, str) or Version(signed_version) != version
    ):
        raise DesktopError("VERSION_UNVERIFIED", "La version no coincide con la firma.")
    if any((home / name).exists() for name in (
        "bootstrap.pending.json", "desktop-update.pending.json", "desktop-rebind.pending.json",
    )):
        raise DesktopError("PARTIAL_INSTALL_BLOCKED", "La actualizacion anterior quedo inconclusa.")
    if any((state / name).exists() for name in (
        "maintenance.json", "local-failure.json",
    )):
        raise DesktopError("PARTIAL_INSTALL_BLOCKED", "Instalacion inconclusa o en mantenimiento.")
    if (state / "installing.json").exists():
        try:
            bootstrap.installation_state(state)
        except (ValueError, OSError):
            raise DesktopError(
                "PARTIAL_INSTALL_BLOCKED", "El checkpoint de instalacion no esta sellado."
            ) from None
    bootstrap.validate_tls(tls)
    sealed = (state / "sealed.json").exists()
    if sealed:
        if bootstrap.installation_state(state) != "SEALED":
            raise DesktopError("PARTIAL_INSTALL_BLOCKED", "La instalacion sellada no es valida.")
    elif state.exists():
        try:
            bootstrap.installation_state(state)
        except (ValueError, OSError):
            raise DesktopError(
                "PARTIAL_INSTALL_BLOCKED", "El intento contiene datos o marcas."
            ) from None
    if previous_bundle == bundle and version == previous_version and (
        binding.exists() or legacy_unchanged
    ):
        return None
    if port_open(values.port):
        raise DesktopError("PORT_OCCUPIED", "Cierra OCOTE antes de cambiar de version.")
    return {
        "bundle": bundle, "base": base, "config": config, "old": old,
        "anchor": anchor, "version": str(version), "sealed": sealed,
        "manifest": manifest, "identity": identity,
    }


def commit_transition(plan):
    config, base, bundle = plan["config"], plan["base"], plan["bundle"]
    if plan["sealed"]:
        receipt = plan.get("verified_reopening")
        state = base / "desktop-installation/state"
        if receipt is None or (state / "maintenance.json").exists():
            raise DesktopError("UPGRADE_REQUIRED_FAILED", "Falta reapertura verificada.")
        receipt = bootstrap.plain_path(Path(receipt).absolute())
        if not receipt.is_relative_to(base / "desktop-installation"):
            raise DesktopError("UPGRADE_REQUIRED_FAILED", "Recibo fuera de la instalacion.")
        result = json.loads(receipt.read_text(encoding="utf-8"))
        sealed = json.loads((state / "sealed.json").read_text(encoding="utf-8"))
        artifact_hash = bootstrap.digest(bundle / "delivery/release.zip")
        if (result.get("state") != "reopened" or result.get("instance") != sealed.get("instance")
            or result.get("artifact_sha256") != artifact_hash):
            raise DesktopError("UPGRADE_REQUIRED_FAILED", "Recibo de otra version o instancia.")
    if json.loads(config.read_text(encoding="utf-8")) != plan["old"]:
        raise DesktopError("MANAGED_PATH_REJECTED", "La configuracion cambio durante la operacion.")
    home = base / "desktop-installation"
    backup = base / ("desktop-config-before-" + uuid4().hex + ".json")
    bootstrap.atomic_json(backup, plan["old"])
    pending = home / "desktop-rebind.pending.json"
    if pending.exists():
        raise DesktopError("PARTIAL_INSTALL_BLOCKED", "Existe una revinculacion pendiente.")
    bootstrap.atomic_json(pending, {"backup": str(backup), "version": plan["version"]})
    release = bootstrap.prepare_release(
        bundle / "delivery/release.zip", bundle / "delivery/release.zip.sig", plan["anchor"],
        base / "versions",
    )
    state = home / "state"
    if not plan["sealed"] and state.exists():
        if bootstrap.installation_state(state) != "PREPARED":
            raise DesktopError("PARTIAL_INSTALL_BLOCKED", "El estado cambio; no se elimino nada.")
        archive = home / ("setup-before-" + uuid4().hex)
        state.rename(archive)
    values = {**plan["old"]["local"], "release_directory": str(release),
              "python_executable": str(bundle / "python/python.exe"),
              "artifact": str(bundle / "delivery/release.zip"),
              "signature": str(bundle / "delivery/release.zip.sig"),
              "public_key": str(bundle / "delivery/public.pem")}
    bootstrap.atomic_json(config, {**plan["old"], "local": values})
    remember_binding(bundle, base, config)
    pending.unlink()
    return config


def candidate_configuration(plan):
    bundle, base = plan["bundle"], plan["base"]
    release = bootstrap.prepare_release(
        bundle / "delivery/release.zip", bundle / "delivery/release.zip.sig", plan["anchor"],
        base / "versions",
    )
    values = {**plan["old"]["local"], "release_directory": str(release),
              "python_executable": str(bundle / "python/python.exe"),
              "artifact": str(bundle / "delivery/release.zip"),
              "signature": str(bundle / "delivery/release.zip.sig"),
              "public_key": str(plan["anchor"])}
    return Configuration.parse({**plan["old"], "local": values})


UPDATE_MESSAGES = {
    "DESKTOP_VERIFICATION_PATH": "La recepcion no corresponde a la configuracion temporal.",
    "DESKTOP_REOPEN_RUNTIME_TIMEOUT": "El runtime de reapertura no quedo listo a tiempo.",
    "DESKTOP_REOPEN_RUNTIME_EXITED": "El runtime de reapertura termino antes de quedar listo.",
    "DESKTOP_REOPEN_STOP_FAILED": "El cierre del runtime de reapertura termino con error.",
    "DESKTOP_REOPEN_STOP_PENDING": "El cierre seguro del runtime de reapertura sigue pendiente.",
    "DESKTOP_REOPEN_RECEIPT_AUTH_REJECTED": "El recibo no paso la autenticacion de la instancia.",
    "DESKTOP_REOPEN_HEALTH_REJECTED": "El runtime no confirma salud e identidad para reabrir.",
    "DESKTOP_RUNTIME_AUTH_REJECTED": "Contrasena SQL de ocote_runtime incorrecta.",
    "DESKTOP_MIGRATOR_AUTH_REJECTED": "Contrasena SQL de ocote_migrador incorrecta.",
    "DESKTOP_RESTORE_ADMIN_AUTH_REJECTED": "Contrasena del administrador SQL incorrecta.",
    "DESKTOP_SQL_AUTH_REJECTED": "PostgreSQL rechazo una credencial SQL.",
    "DESKTOP_RESTORE_ADMIN_REQUIRED": "Falta el administrador SQL para la base temporal.",
    "DESKTOP_RESTORE_ADMIN_PERMISSIONS": "El administrador SQL no puede preparar la restauracion.",
    "DESKTOP_RESTORE_CLEANUP_REQUIRED": "La base temporal requiere limpieza verificada, sin FORCE.",
    "DESKTOP_DATABASE_IDENTITY_REJECTED": "PostgreSQL no coincide con la instancia.",
    "DESKTOP_SQL_CONNECTION_UNAVAILABLE": "No se pudo conectar a PostgreSQL.",
    "DELIVERY_EXISTING_ATTEMPT": "La evidencia o el mantenimiento ya pertenecen a otro intento.",
    "DESKTOP_UPDATE_PROCESS_UNAVAILABLE": "No se pudo iniciar el host de actualizacion.",
    "DESKTOP_UPDATE_RECEIPT_MISSING": "El host no produjo el recibo verificado requerido.",
    "PARTIAL_INSTALL_BLOCKED": "Existe otro intento pendiente que requiere revision.",
}


def subprocess_cause(completed):
    for line in reversed((completed.stdout or "").splitlines()):
        try:
            value = json.loads(line)
        except ValueError:
            continue
        if isinstance(value, dict) and value.get("event") == "error":
            code = value.get("code")
            if (isinstance(code, str) and len(code) <= 80 and code.isascii()
                    and code.startswith(("DESKTOP_", "DELIVERY_", "SETUP_", "POSTGRES_"))
                    and all(character == "_" or "A" <= character <= "Z" for character in code)):
                return code
    return "UPGRADE_REQUIRED_FAILED"


def update_code(error):
    code = getattr(error, "code", None)
    if code is None:
        code = str(error)
    runtime_codes = {
        "START_TIMEOUT": "DESKTOP_REOPEN_RUNTIME_TIMEOUT",
        "RUNTIME_FAILED": "DESKTOP_REOPEN_RUNTIME_EXITED",
        "STOP_FAILED": "DESKTOP_REOPEN_STOP_FAILED",
        "STOP_PENDING": "DESKTOP_REOPEN_STOP_PENDING",
        "PORT_OCCUPIED": "DESKTOP_REOPEN_PORT_OCCUPIED",
        "PACKAGE_REQUIRED": "DESKTOP_REOPEN_PACKAGE_MISSING",
        "START_CANCELLED": "DESKTOP_REOPEN_CANCELLED",
    }
    if isinstance(code, str) and code in runtime_codes:
        return runtime_codes[code]
    if (isinstance(code, str) and len(code) <= 80 and code.isascii()
            and code.startswith(("DESKTOP_", "DELIVERY_", "SETUP_", "POSTGRES_"))
            and all(character == "_" or "A" <= character <= "Z" for character in code)):
        return code
    return "DESKTOP_UPDATE_FAILED"


def perform_upgrade(plan, credentials):
    import subprocess

    from launcher import RuntimeSession, runtime_environment

    home = plan["base"] / "desktop-installation"
    evidence = home / ("upgrade-" + uuid4().hex)
    path = home / ("upgrade-config-" + uuid4().hex + ".json")
    pending = home / "desktop-update.pending.json"
    document = {"version": plan["version"], "config": str(path), "evidence": str(evidence)}
    phase, owned_marker = "prepare", False
    completed = None
    cleanup_error = None
    try:
        if pending.exists():
            raise DesktopError("PARTIAL_INSTALL_BLOCKED", "Existe otra actualizacion pendiente.")
        config = candidate_configuration(plan)
        bootstrap.atomic_json(path, config.document())
        bootstrap.atomic_json(pending, document)
        owned_marker = True
        phase = "upgrade"
        command = [config.local["python_executable"], "-I", "-B",
                   str(Path(__file__).with_name("runtime_host.py")), "--config", str(path),
                   "--upgrade", "--evidence", str(evidence)]
        completed = subprocess.run(
            command, input=json.dumps(credentials), text=True, capture_output=True,
            env=runtime_environment(), creationflags=subprocess.CREATE_NO_WINDOW,
        )
        if completed.returncode:
            code = subprocess_cause(completed)
            raise DesktopError(code, UPDATE_MESSAGES.get(code, "Actualizacion rechazada."))
        receipt = evidence / "complete.json"
        if not receipt.is_file():
            raise DesktopError(
                "DESKTOP_UPDATE_RECEIPT_MISSING", "Falta el recibo de actualizacion."
            )
        phase = "reopen"
        session = RuntimeSession(config, path, home / "desktop-upgrade.log")
        reopen_error = None
        try:
            session.start(allow_maintenance=True)
            completed = subprocess.run(
                [config.local["python_executable"], "-I", "-B",
                 str(Path(__file__).with_name("runtime_host.py")), "--config", str(path),
                 "--reopen", "--evidence", str(evidence)],
                input=json.dumps({"operator": credentials["operator"]}), text=True,
                capture_output=True, env=runtime_environment(),
                creationflags=subprocess.CREATE_NO_WINDOW,
                timeout=120,
            )
            if completed.returncode:
                code = subprocess_cause(completed)
                raise DesktopError(code, UPDATE_MESSAGES.get(code, "Reapertura rechazada."))
        except Exception as error:
            reopen_error = error
            raise
        finally:
            try:
                session.close()
            except Exception as error:
                if reopen_error is None:
                    raise
                cleanup_error = error
        reopened = evidence / "reopen.json"
        if not reopened.is_file():
            raise DesktopError("DESKTOP_UPDATE_RECEIPT_MISSING", "Falta el recibo de reapertura.")
        pending.rename(evidence / "desktop-update.completed.json")
        return reopened
    except Exception as error:
        code = update_code(error)
        if isinstance(error, OSError):
            code = "DESKTOP_UPDATE_PROCESS_UNAVAILABLE"
        if phase == "reopen" and code == "DESKTOP_UPDATE_FAILED":
            code = "DESKTOP_REOPEN_FAILED"
        early_causes = {
            "DESKTOP_RUNTIME_AUTH_REJECTED", "DESKTOP_MIGRATOR_AUTH_REJECTED",
            "DESKTOP_RESTORE_ADMIN_AUTH_REJECTED", "DESKTOP_SQL_AUTH_REJECTED",
            "DESKTOP_RESTORE_ADMIN_REQUIRED", "DESKTOP_RESTORE_ADMIN_PERMISSIONS",
            "DESKTOP_SQL_CONNECTION_UNAVAILABLE", "DESKTOP_UPDATE_PROCESS_UNAVAILABLE",
        }
        untouched = (owned_marker and phase in {"prepare", "upgrade"} and code in early_causes
                     and not (home / "state/maintenance.json").exists()
                     and not (evidence / "complete.json").exists())
        retryable = untouched
        bootstrap.plain_path(evidence.absolute())
        bootstrap.private_directory(evidence)
        diagnostic = {
            "format": "ocote-desktop-update-failure-v1", "state": "failed", "phase": phase,
            "code": code, "message": UPDATE_MESSAGES.get(code, "Actualizacion detenida."),
            "version": plan["version"], "source_untouched": untouched, "retryable": retryable,
            "exception_type": type(error).__name__,
        }
        if cleanup_error is not None:
            diagnostic["cleanup_code"] = update_code(cleanup_error)
        log_stage = "DESKTOP_REOPEN" if phase == "reopen" else "DESKTOP_UPGRADE"
        try:
            log_path = bootstrap.private_directory(plan["base"] / "desktop") / "launcher.log"
            if log_path.exists():
                bootstrap.ensure_private(log_path)
            with log_path.open("a", encoding="utf-8") as log:
                bootstrap.normalize_private(log_path)
                log.write("DESKTOP_UNAVAILABLE:" + log_stage + ":" + code + "\n")
        except (OSError, ValueError):
            diagnostic["launcher_log_unavailable"] = True
        if completed is not None:
            for line in (completed.stdout or "").splitlines():
                try:
                    value = json.loads(line)
                except ValueError:
                    continue
                if (isinstance(value, dict) and value.get("event") == "error"
                        and value.get("code") == code):
                    safe = bootstrap.safe_update_details(value.get("diagnostic"))
                    if safe:
                        diagnostic["diagnostic"] = safe
                database = value.get("restore_database") if isinstance(value, dict) else None
                if (isinstance(database, str) and database.startswith("ocote_f2_restore_")
                        and len(database) == 49
                        and all(char in "0123456789abcdef" for char in database[17:])):
                    diagnostic["restore_database"] = database
        bootstrap.atomic_json(evidence / "failure.json", diagnostic)
        if (retryable and owned_marker and pending.is_file()
                and json.loads(pending.read_text(encoding="utf-8")) == document):
            pending.rename(evidence / "desktop-update.failed.json")
        message = UPDATE_MESSAGES.get(
            code, "Etapa " + phase + " rechazada: " + code + " (" + type(error).__name__ + ").",
        )
        message += (" No se actualizo el origen; corrige el dato y vuelve a intentarlo. "
                    if retryable else " Conserva el estado; requiere recuperacion verificada. ")
        failure = DesktopError(code, message + "Recibo: " + str(evidence / "failure.json"))
        failure.stage = "DESKTOP_UPGRADE" if phase != "reopen" else "DESKTOP_REOPEN"
        raise failure from None
    finally:
        credentials.clear()


def pending_reopening(base):
    base = bootstrap.plain_path(Path(base).absolute())
    home = base / "desktop-installation"
    pending = home / "desktop-update.pending.json"
    if not pending.is_file():
        return None
    bootstrap.plain_path(pending)
    if pending.stat().st_size > 32768:
        raise DesktopError("DESKTOP_RESUME_INVALID", "El pendiente excede el limite permitido.")
    value = json.loads(pending.read_text())
    if set(value) != {"config", "evidence", "version"}:
        raise DesktopError("DESKTOP_RESUME_INVALID", "El pendiente no tiene un formato valido.")
    config_path, evidence = (bootstrap.plain_path(Path(value[name]).absolute())
                             for name in ("config", "evidence"))
    if (config_path.parent != home or evidence.parent != home
            or not config_path.name.startswith("upgrade-config-")
            or not evidence.name.startswith("upgrade-")
            or not (evidence / "complete.json").is_file()):
        raise DesktopError("DESKTOP_RESUME_DIAGNOSIS_REQUIRED",
                           "El intento no tiene un recibo completo; conserva el estado.")
    return {"resume": True, "base": base, "version": value["version"],
            "candidate_path": config_path, "evidence": evidence, "pending": value}


def resume_reopening(plan, operator, *, before_commit=None):
    import subprocess

    from launcher import RuntimeSession, runtime_environment

    base, evidence, path = plan["base"], plan["evidence"], plan["candidate_path"]
    pending = base / "desktop-installation/desktop-update.pending.json"
    if json.loads(pending.read_text()) != plan["pending"]:
        raise DesktopError("DESKTOP_RESUME_CHANGED", "El pendiente cambio; no se reabrio.")
    config = Configuration.parse(json.loads(path.read_text()))
    bundle = Path(config.local["python_executable"]).parent.parent
    home = base / "desktop-installation"
    if (bundle != managed_root() and bundle.parent != managed_root()
            or Path(config.local["state_directory"]) != home / "state"
            or signer(config.local["public_key"]) != signer(home / "signing-public.pem")):
        raise DesktopError("DESKTOP_RESUME_ROUTES_REJECTED", "Las rutas del intento no coinciden.")
    bootstrap.verify_bundle(bundle)
    arguments = [config.local["python_executable"], "-I", "-B",
                 str(Path(__file__).with_name("runtime_host.py")), "--config", str(path),
                 "--evidence", str(evidence)]
    options = {"input": json.dumps({"operator": operator}), "text": True,
               "capture_output": True, "env": runtime_environment(),
               "creationflags": getattr(subprocess, "CREATE_NO_WINDOW", 0)}
    verified = subprocess.run([*arguments, "--validate-reopen"], timeout=120, **options)
    if verified.returncode:
        code = subprocess_cause(verified)
        raise DesktopError(code, "No se autentico el intento original: " + code)
    session = RuntimeSession(config, path, base / "desktop-installation/desktop-upgrade.log")
    primary = None
    try:
        session.start(allow_maintenance=True)
        reopened = subprocess.run([*arguments, "--reopen"], timeout=120, **options)
        if reopened.returncode:
            code = subprocess_cause(reopened)
            raise DesktopError(code, "No se verifico la reapertura: " + code)
    except Exception as error:
        primary = error
        raise
    finally:
        try:
            session.close()
        except Exception:
            if primary is None:
                raise
    if json.loads(pending.read_text()) != plan["pending"]:
        raise DesktopError("DESKTOP_RESUME_CHANGED", "El pendiente cambio tras reabrir.")
    receipt = evidence / "reopen.json"
    if not receipt.is_file():
        raise DesktopError("DESKTOP_RESUME_RECEIPT_MISSING", "Falta el recibo de reapertura.")
    if before_commit is not None:
        before_commit()
    pending.rename(evidence / "desktop-update.completed.json")
    bundle = Path(config.local["python_executable"]).parent.parent
    transition = plan_transition(bundle, base, base / "desktop-config.json")
    if transition is not None:
        transition["verified_reopening"] = receipt
        commit_transition(transition)
    return receipt


def guided_upgrade(root, plan):
    import tkinter as tk
    from tkinter import messagebox, ttk

    window = tk.Toplevel(root)
    window.title("Actualizacion de OCOTE a " + plan["version"])
    ttk.Label(window, text=(
        "Se comprobara un respaldo cifrado en un destino aislado antes de actualizar. "
        "El administrador SQL prepara solo la base temporal, sin cambiar roles. "
        "No cierres esta ventana. Un fallo previo al origen permite corregir credenciales."
    ), wraplength=520).pack(padx=16, pady=12)
    operator, runtime, migrator = tk.StringVar(), tk.StringVar(), tk.StringVar()
    portable = (plan["base"] / "desktop-installation/state/portable-postgres.json").is_file()
    administrative_role = tk.StringVar(value="postgres" if portable else "")
    administrative_password = tk.StringVar()
    fields = [("Operador responsable", operator, False)]
    if not plan.get("resume"):
        fields.extend([
            ("Contrasena runtime", runtime, True), ("Contrasena migrador", migrator, True),
            ("Rol administrador SQL para restauracion", administrative_role, False),
            ("Contrasena administrador SQL (postgres en Local)", administrative_password, True),
        ])
    for label, variable, hidden in fields:
        ttk.Label(window, text=label).pack(anchor="w", padx=16)
        ttk.Entry(window, textvariable=variable, show="*" if hidden else "", width=60).pack(
            padx=16, pady=4
        )
    result = []
    error = []
    status = tk.StringVar(value="Confirma el operador y las dos credenciales SQL.")
    ttk.Label(window, textvariable=status, wraplength=520).pack(padx=16, pady=10)
    running = False

    def start():
        nonlocal running
        if plan.get("resume"):
            if running or not operator.get().strip():
                return
            running = True
            button.configure(state="disabled")
            resume_operator = operator.get().strip()
            def resume():
                try:
                    result.append(resume_reopening(plan, resume_operator))
                except Exception as failure:
                    error.append(failure)
            import threading

            threading.Thread(target=resume, daemon=True).start()
            return
        if (running or not operator.get().strip() or not runtime.get() or not migrator.get()
                or not administrative_role.get().strip() or not administrative_password.get()):
            return
        credentials = {"operator": operator.get(), "runtime_password": runtime.get(),
                       "migrator_password": migrator.get(),
                       "restore_admin_role": administrative_role.get().strip(),
                       "restore_admin_password": administrative_password.get()}
        runtime.set("")
        migrator.set("")
        administrative_password.set("")
        running = True
        button.configure(state="disabled")
        status.set("Verificando respaldo, restauracion y actualizacion...")

        def work():
            try:
                result.append(perform_upgrade(plan, credentials))
            except Exception as failure:
                error.append(failure)
            finally:
                credentials.clear()

        import threading

        threading.Thread(target=work, daemon=True).start()

    def poll():
        if result or error:
            window.destroy()
            return
        window.after(150, poll)

    button = ttk.Button(window, text="Respaldar, actualizar y verificar", command=start)
    button.pack(pady=12)
    window.protocol("WM_DELETE_WINDOW", lambda: None if running else window.destroy())
    window.after(150, poll)
    root.wait_window(window)
    if error:
        messagebox.showerror("OCOTE - Actualizacion detenida", str(error[0]), parent=root)
        raise error[0]
    if not result:
        raise DesktopError("UPGRADE_REQUIRED", "Actualizacion cancelada; configuracion conservada.")
    return result[0]