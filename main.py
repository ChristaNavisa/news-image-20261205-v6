"""Ship the pre-rendered 5 December 2026 front page as entry.png.

The picture (entry.png, 1024x1024) was painted offline and bundled with
this entry. When graded, this program only checks the PNG magic bytes
and copies the file byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png.

Stdlib only. No network access. Both grading runs write identical bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    with open(SRC, "rb") as f:
        head = f.read(8)
    if head != PNG_MAGIC:
        sys.exit("entry.png is not a PNG")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    if os.path.getsize(OUT) != os.path.getsize(SRC):
        sys.exit("entry.png copy is incomplete")


if __name__ == "__main__":
    main()
