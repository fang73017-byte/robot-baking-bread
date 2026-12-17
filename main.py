"""Entry for: One Image: A Friendly Robot Trying to Bake Bread.

Copies the bundled artwork next to this file to /output/entry.png.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "robot-baking-bread.png"
    if not source.is_file():
        raise FileNotFoundError(f"Artwork not found: {source}")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
