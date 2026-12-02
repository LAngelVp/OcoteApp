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
    if (binding.exists() and version == previous_version
            and saved.get("artifact_sha256") != bootstrap.digest(bundle / "delivery/release.zip")):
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
        if bootstrap.tree_files(release) != expected_files:
            raise DesktopError("MANAGED_PATH_REJECTED", "El release anterior no esta intacto.")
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


def guided_upgrade(root, plan):
    import tkinter as tk
    from tkinter import messagebox, ttk

    from launcher import RuntimeSession

    window = tk.Toplevel(root)
    window.title("Actualizacion de OCOTE a " + plan["version"])
    ttk.Label(window, text=(
        "Se comprobara un respaldo cifrado en un destino aislado antes de actualizar. "
        "No cierres esta ventana. Un fallo conserva mantenimiento y evidencia."
    ), wraplength=520).pack(padx=16, pady=12)
    operator, runtime, migrator = tk.StringVar(), tk.StringVar(), tk.StringVar()
    for label, variable, hidden in (
        ("Operador responsable", operator, False), ("Contrasena runtime", runtime, True),
        ("Contrasena migrador", migrator, True),
    ):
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
        if running or not operator.get().strip() or not runtime.get() or not migrator.get():
            return
        credentials = {"operator": operator.get(), "runtime_password": runtime.get(),
                       "migrator_password": migrator.get()}
        runtime.set("")
        migrator.set("")
        running = True
        button.configure(state="disabled")
        status.set("Verificando respaldo, restauracion y actualizacion...")

        def work():
            import subprocess

            from launcher import runtime_environment

            try:
                config = candidate_configuration(plan)
                home = plan["base"] / "desktop-installation"
                evidence = home / ("upgrade-" + uuid4().hex)
                path = home / ("upgrade-config-" + uuid4().hex + ".json")
                bootstrap.atomic_json(path, config.document())
                bootstrap.atomic_json(home / "desktop-update.pending.json", {
                    "version": plan["version"], "config": str(path), "evidence": str(evidence),
                })
                command = [config.local["python_executable"], "-I", "-B",
                           str(Path(__file__).with_name("runtime_host.py")), "--config", str(path),
                           "--upgrade", "--evidence", str(evidence)]
                completed = subprocess.run(
                    command, input=json.dumps(credentials), text=True, capture_output=True,
                    env=runtime_environment(), creationflags=subprocess.CREATE_NO_WINDOW,
                )
                if completed.returncode:
                    raise DesktopError("UPGRADE_REQUIRED_FAILED", "Fallo la actualizacion. "
                                       "Conserva el estado y revisa: " + str(evidence))
                receipt = evidence / "complete.json"
                if not receipt.is_file():
                    raise DesktopError("UPGRADE_REQUIRED_FAILED", "Sin recibo: " + str(evidence))
                session = RuntimeSession(config, path, home / "desktop-upgrade.log")
                try:
                    session.start(allow_maintenance=True)
                    reopened = subprocess.run(
                        [config.local["python_executable"], "-I", "-B",
                         str(Path(__file__).with_name("runtime_host.py")), "--config", str(path),
                         "--reopen", "--evidence", str(evidence)],
                        input=json.dumps({"operator": credentials["operator"]}), text=True,
                        capture_output=True, env=runtime_environment(),
                        creationflags=subprocess.CREATE_NO_WINDOW,
                    )
                    if reopened.returncode:
                        raise DesktopError("UPGRADE_REQUIRED_FAILED", "Reapertura rechazada: "
                                           + str(evidence))
                finally:
                    session.close()
                if not (evidence / "reopen.json").is_file():
                    raise DesktopError("UPGRADE_REQUIRED_FAILED", "Falta recibo de reapertura.")
                (home / "desktop-update.pending.json").rename(
                    evidence / "desktop-update.completed.json"
                )
                result.append(evidence / "reopen.json")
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