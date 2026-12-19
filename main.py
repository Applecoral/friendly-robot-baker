"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png: a 1024x1024 PNG of a tiny,
earnest kitchen robot dusted in flour, proudly holding a hilariously
lopsided sourdough loaf above its head.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ASSET_NAME = "robot_baker.png"
OUTPUT_PATH = "/output/entry.png"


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


if __name__ == "__main__":
    main()
