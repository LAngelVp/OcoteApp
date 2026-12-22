import argparse
import ast
import base64
import hashlib
import importlib.metadata
import json
import marshal
import os
import py_compile
import shutil
import struct
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bootstrap


def compile_runtime_bytecode(runtime):
    files = {}
    for source in sorted((runtime / "Lib").rglob("*.py")):
        bootstrap.plain_path(source.absolute())
        relative = source.relative_to(runtime).as_posix()
        target = py_compile.compile(
            str(source), dfile="ocote-runtime/" + relative, doraise=True,
            invalidation_mode=py_compile.PycInvalidationMode.CHECKED_HASH,
        )
        path = Path(target)
        files[path.relative_to(runtime).as_posix()] = {
            "bytes": path.stat().st_size, "sha256": bootstrap.digest(path),
        }
    return files


def compile_backend_bytecode(artifact, desktop):
    import importlib.util

    inventory = {}
    with zipfile.ZipFile(artifact) as archive:
        for name in sorted(archive.namelist()):
            if not name.endswith(".py") or not name.startswith(("backend/app/", "backend/tools/")):
                continue
            source = archive.read(name)
            relative = name.removeprefix("backend/")
            cache = "backend-bytecode/" + relative.removesuffix(".py") + ".cpython-313.pyc"
            target = desktop / cache
            target.parent.mkdir(parents=True, exist_ok=True)
            code = compile(source, "ocote-backend/" + name, "exec", dont_inherit=True)
            content = (importlib.util.MAGIC_NUMBER + struct.pack("<I", 3)
                       + importlib.util.source_hash(source) + marshal.dumps(code))
            target.write_bytes(content)
            inventory[relative] = {"cache": cache, "sha256": bootstrap.digest(target),
                                   "source_sha256": hashlib.sha256(source).hexdigest()}
    return inventory


def package_lock(artifact):
    try:
        with zipfile.ZipFile(artifact) as archive:
            if json.loads(archive.read("manifest.json")).get("python") != "3.13.12":
                raise ValueError("missing Python3.13.12 target")
            tree = ast.parse(archive.read("backend/app/services/installation.py"))
            setup = next(
                node
                for node in tree.body
                if isinstance(node, ast.ClassDef) and node.name == "Setup"
            )
            if not any(
                isinstance(node, ast.FunctionDef) and node.name == "prepare_evidence"
                for node in setup.body
            ):
                raise ValueError("missing capability")
            return archive.read("backend/requirements.lock")
    except (KeyError, StopIteration, SyntaxError, ValueError):
        raise ValueError("Se requiere un ZIP nuevo firmado que incluya los Puntos1 y2") from None


def runtime_input(directory, inventory, expected_hash):
    if bootstrap.digest(inventory) != expected_hash:
        raise ValueError("El inventario Python no coincide con la huella aprobada")
    document = json.loads(inventory.read_text(encoding="utf-8"))
    files = bootstrap.tree_files(directory)
    required = {
        "python.exe",
        "pythonw.exe",
        "python313.dll",
        "DLLs/_tkinter.pyd",
        "DLLs/tcl86t.dll",
        "DLLs/tk86t.dll",
        "tcl/tcl8.6/init.tcl",
        "tcl/tk8.6/tk.tcl",
    }
    if (
        document.get("format") != "ocote-python313-tk-v1"
        or document.get("python_version") != "3.13.12"
        or files != document["files"]
        or not required <= files.keys()
        or (directory / "pyvenv.cfg").exists()
    ):
        raise ValueError(
            "Se requiere CPython3.13.12 x64 portable completo con Tcl/Tk e inventario exacto"
        )
    components = document["components"]
    if not {"CPython", "Tcl", "Tk"} <= {item["name"] for item in components}:
        raise ValueError("Faltan componentes/licencias CPython/Tcl/Tk")
    for component in components:
        if not component.get("license_files"):
            raise ValueError("Cada componente nativo requiere licencias")
        for name in component["license_files"]:
            bootstrap.relative_path(name)
            if name not in files:
                raise ValueError("Falta licencia del runtime: " + name)
    site = directory / "Lib/site-packages"
    if site.exists() and any(path.name != "README.txt" for path in site.iterdir()):
        raise ValueError(
            "El runtime base debe estar limpio; las dependencias vienen del wheelhouse"
        )
    return document


def wheel_inputs(directory, components):
    from packaging.tags import sys_tags
    from packaging.utils import canonicalize_name, parse_wheel_filename

    locked = {canonicalize_name(item["name"]): item for item in components}
    found = {}
    compatible = set(sys_tags())
    for path in directory.iterdir():
        bootstrap.plain_path(path.absolute())
        if not path.is_file() or path.suffix != ".whl":
            raise ValueError("El wheelhouse solo admite wheels, nunca sdists/comandos")
        name, version, _build, tags = parse_wheel_filename(path.name)
        item = locked.get(name)
        if (
            item is None
            or str(version) != item["version"]
            or not tags & compatible
            or bootstrap.digest(path) not in {entry["content"] for entry in item["hashes"]}
        ):
            raise ValueError("Wheel no aprobada/compatible: " + path.name)
        found.setdefault(name, []).append(bootstrap.digest(path))
    if set(found) != set(locked):
        raise ValueError("Wheelhouse incompleto: " + ", ".join(sorted(set(locked) - set(found))))
    return found


def license_entries(root, names):
    result = []
    for name in names:
        file = bootstrap.plain_path((root / name).absolute())
        if not file.resolve().is_relative_to(root.resolve()) or not file.is_file():
            raise ValueError("Licencia fuera del runtime")
        result.append(
            {
                "license": {
                    "name": file.name,
                    "text": {
                        "contentType": "text/plain",
                        "encoding": "base64",
                        "content": base64.b64encode(file.read_bytes()).decode("ascii"),
                    },
                }
            }
        )
    if not result:
        raise ValueError("Falta texto de licencia")
    return result


def installed_components(runtime, locked, wheel_hashes):
    from packaging.utils import canonicalize_name

    site = runtime / "Lib/site-packages"
    distributions = {
        canonicalize_name(item.metadata["Name"]): item
        for item in importlib.metadata.distributions(path=[str(site)])
    }
    if set(distributions) != {item["name"] for item in locked}:
        raise ValueError("Las dependencias instaladas no coinciden con el lock aprobado")
    result = []
    for item in locked:
        distribution = distributions[item["name"]]
        if distribution.version != item["version"]:
            raise ValueError("Version instalada diferente del lock")
        licenses = [
            str(file).replace("\\", "/")
            for file in distribution.files or ()
            if any(
                part.lower().startswith(("license", "licence", "copying", "notice"))
                for part in file.parts
            )
        ]
        result.append(
            {
                **item,
                "hashes": [
                    {"alg": "SHA-256", "content": value} for value in wheel_hashes[item["name"]]
                ],
                "licenses": license_entries(site, licenses),
            }
        )
    return result


def prepare(
    artifact,
    signature,
    public_key,
    output,
    *,
    python_runtime,
    runtime_inventory,
    runtime_inventory_sha256,
    wheelhouse,
    precompile_bytecode=True,
):
    bootstrap.verify_artifact(artifact, signature, public_key)
    lock_bytes = package_lock(artifact)
    native = runtime_input(python_runtime, runtime_inventory, runtime_inventory_sha256)
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "backend"))
    from tools.delivery import verify
    from tools.delivery_sbom import python_inventory

    manifest = verify(artifact)
    if not manifest.get("portable_postgres", {}).get("included"):
        raise ValueError("El instalador Local autosuficiente requiere PostgreSQL portable firmado")
    if output.exists():
        raise ValueError("El directorio de payload debe ser nuevo")
    bootstrap.plain_path(output.absolute())
    bootstrap.private_directory(output)
    bootstrap.atomic_json(output / "building.json", {"state": "building"})
    try:
        lock = output / "requirements.lock"
        lock.write_bytes(lock_bytes)
        components = python_inventory(lock)
        hashes = wheel_inputs(wheelhouse, components)
        runtime = output / "python"
        shutil.copytree(python_runtime, runtime)
        if bootstrap.tree_files(runtime) != native["files"]:
            raise ValueError("El runtime cambio durante la copia")
        environment = {
            name: value
            for name, value in os.environ.items()
            if not name.upper().startswith(("PG", "PYTHON", "PIP"))
        }
        subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-m",
                "pip",
                "--isolated",
                "install",
                "--no-index",
                "--find-links",
                str(wheelhouse),
                "--only-binary=:all:",
                "--require-hashes",
                "--no-compile",
                "--target",
                str(runtime / "Lib/site-packages"),
                "-r",
                str(lock),
            ],
            check=True,
            env=environment,
        )
        libraries = installed_components(runtime, components, hashes)
        executable = str(runtime / "python.exe")
        subprocess.run(
            [
                executable,
                "-I",
                "-B",
                "-c",
                "import sys,struct,tkinter,ssl,cryptography,psycopg,xmlsec; "
                "assert sys.version_info[:3]==(3,13,12) and struct.calcsize('P')==8; "
                f"assert sys.version.split()[0]=={native['python_version']!r}; "
                "assert tkinter.Tcl().eval('info patchlevel').startswith('8.6')",
            ],
            check=True,
            env=environment,
        )
        subprocess.run([executable, "-I", "-B", "-m", "pip", "check"], check=True, env=environment)
        desktop = output / "desktop"
        desktop.mkdir()
        required = {
            "bootstrap.py", "launcher.py", "runtime_host.py", "ocote_desktop.pyw",
            "managed_update.py", "installer_maintenance.py",
        }
        sources = {
            source.name: source for source in (root / "desktop").iterdir()
            if source.is_file() and source.suffix in {".py", ".pyw"}
        }
        if not required <= sources.keys():
            missing = ", ".join(sorted(required - sources.keys()))
            raise ValueError("Faltan modulos desktop: " + missing)
        for name, source in sorted(sources.items()):
            shutil.copyfile(source, desktop / name)
        shutil.copytree(root / "desktop/assets", desktop / "assets")
        delivery = output / "delivery"
        delivery.mkdir()
        for source, name in (
            (artifact, "release.zip"),
            (signature, "release.zip.sig"),
            (public_key, "public.pem"),
        ):
            shutil.copyfile(source, delivery / name)
        bootstrap.verify_artifact(
            delivery / "release.zip",
            delivery / "release.zip.sig",
            delivery / "public.pem",
        )
        bytecode = compile_runtime_bytecode(runtime) if precompile_bytecode else {}
        backend_bytecode = (
            compile_backend_bytecode(artifact, desktop) if precompile_bytecode else {}
        )
        bootstrap.atomic_json(output / "runtime-inventory.json", {
            **native, "derived_bytecode": bytecode,
            "backend_bytecode": backend_bytecode,
            "bytecode_mode": "checked-hash" if precompile_bytecode else "disabled",
        })
        for item in native["components"]:
            libraries.append(
                {
                    "type": "platform",
                    "name": item["name"],
                    "version": item["version"],
                    "bom-ref": "native:" + item["name"],
                    "licenses": license_entries(runtime, item["license_files"]),
                }
            )
        for name, item in bootstrap.tree_files(runtime).items():
            libraries.append(
                {
                    "type": "file",
                    "name": "python/" + name,
                    "bom-ref": "file:python/" + name,
                    "hashes": [{"alg": "SHA-256", "content": item["sha256"]}],
                }
            )
        bootstrap.atomic_json(
            output / "sbom.cdx.json",
            {
                "bomFormat": "CycloneDX",
                "specVersion": "1.6",
                "version": 1,
                "metadata": {"component": {"type": "application", "name": "OCOTE Desktop"}},
                "components": libraries,
            },
        )
        lock.unlink()
        (output / "building.json").unlink()
        inventory = bootstrap.tree_files(output)
        bootstrap.atomic_json(
            output / "offline-manifest.json",
            {
                "format": "ocote-desktop-offline-v1",
                "files": inventory,
                "python_version": native["python_version"],
                "runtime_input_sha256": runtime_inventory_sha256,
                "opening_policy": {
                    "format": "ocote-verified-tree-v1", "receipt": "DPAPI-CurrentUser",
                    "ordinary": "signed-manifest-and-metadata", "on_change": "deep",
                },
            },
        )
        (desktop / "offline-anchor.sha256").write_text(
            bootstrap.digest(output / "offline-manifest.json")
        )
        bootstrap.verify_bundle(output)
    except Exception:
        bootstrap.atomic_json(output / "failed.json", {"state": "failed; preserve for diagnosis"})
        raise
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Preparar instalador desktop completamente offline"
    )
    for field in (
        "artifact",
        "signature",
        "public-key",
        "output",
        "python-runtime",
        "runtime-inventory",
        "wheelhouse",
    ):
        parser.add_argument("--" + field, type=Path, required=True)
    parser.add_argument("--runtime-inventory-sha256", required=True)
    parser.add_argument(
        "--precompile-bytecode", action=argparse.BooleanOptionalAction, default=True
    )
    arguments = parser.parse_args()
    prepare(
        arguments.artifact,
        arguments.signature,
        arguments.public_key,
        arguments.output,
        python_runtime=arguments.python_runtime,
        runtime_inventory=arguments.runtime_inventory,
        runtime_inventory_sha256=arguments.runtime_inventory_sha256,
        wheelhouse=arguments.wheelhouse,
        precompile_bytecode=arguments.precompile_bytecode,
    )
