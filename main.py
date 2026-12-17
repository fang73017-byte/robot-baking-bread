"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun bounty. The artwork (robot-baking-bread.png) was
generated with an AI image model from the prompt:
"A friendly small kitchen robot covered in flour, proudly holding up a
freshly baked golden loaf of bread with both hands, beaming with pride,
cozy warm bakery kitchen background, soft morning light, charming
Pixar-style 3D render, highly detailed, no text"
"""

from pathlib import Path

IMAGE = Path(__file__).parent / "robot-baking-bread.png"


def main() -> None:
    print(f"Artwork: {IMAGE} ({IMAGE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
