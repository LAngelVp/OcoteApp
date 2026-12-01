import argparse
import sys
import zipfile
from pathlib import Path


def prepare(artifact, signature, public_key, output):
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "backend"))
    from tools.delivery_security import verify_signature

    verify_signature(artifact, signature, public_key)
    if output.exists():
        raise ValueError("El directorio de payload debe ser nuevo")
    output.mkdir(parents=True)
    try:
        with zipfile.ZipFile(artifact) as archive:
            archive.extractall(output)
    except Exception:
        raise ValueError(
            "La extraccion fallo; conservar el intento y usar una salida nueva"
        ) from None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preparar el mismo ZIP firmado para Inno Setup")
    for field in ("artifact", "signature", "public-key", "output"):
        parser.add_argument("--" + field, type=Path, required=True)
    arguments = parser.parse_args()
    prepare(arguments.artifact, arguments.signature, arguments.public_key, arguments.output)
