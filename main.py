"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png: a 1024x1024 PNG of a tiny,
earnest kitchen robot dusted in flour, proudly holding a hilariously
lopsided sourdough loaf above its head.
"""

import os
import shutil
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ASSET_NAME = "robot_baker.png"
OUTPUT_PATH = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def read_png_size(path: str) -> tuple:
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET_NAME)
    out_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, os.path.basename(OUTPUT_PATH))
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

    width, height = read_png_size(target)
    size = os.path.getsize(target)
    if (width, height) != (1024, 1024) or size > MAX_BYTES:
        raise ValueError(f"entry picture is {width}x{height}, {size} bytes")


if __name__ == "__main__":
    main()
