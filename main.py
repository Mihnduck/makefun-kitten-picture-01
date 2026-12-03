"""Cutest Kitten Picture Showdown — entry program.

Writes our original AI-generated kitten picture to /output/entry.png.

The picture (kitten.jpg, shipped beside this script) is an original image
generated in the building session: a tiny orange tabby kitten with huge amber
eyes and a ladybug on its nose, in warm golden light on a knitted blanket.
No network, no dependencies, fully deterministic: the same bytes are written
on every run.

Gate: /output/entry.png must be a whole PNG or JPEG, at most 1 MiB and at
most 1024 by 1024 pixels. kitten.jpg is a 1024x1024 JPEG of 175,308 bytes.
The RULES explicitly allow a JPEG for that path ("a whole PNG or JPEG"), so
the JPEG bytes are written to the fixed entry.png name as-is.
"""

import os
import shutil
import sys

IMAGE_NAME = "kitten.jpg"
OUTPUT_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    if not os.path.isfile(src):
        print(f"missing image file: {src}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
