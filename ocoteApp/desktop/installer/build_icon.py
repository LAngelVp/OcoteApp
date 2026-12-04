import argparse
from pathlib import Path


def build(source, destination):
    from PIL import Image

    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image.convert("RGBA").save(
            destination, format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (256, 256)]
        )


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(
        description="Derivar icono de escritorio del logo OCOTE existente"
    )
    parser.add_argument("--source", type=Path, default=root / "public/logos/ocote-icon.png")
    parser.add_argument("--output", type=Path, default=root / "desktop/assets/ocote.ico")
    arguments = parser.parse_args()
    build(arguments.source, arguments.output)
