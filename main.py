#!/usr/bin/env python3
"""Today's News in One Image — Sunday 6 December 2026.

Writes the pre-rendered front page (assets/entry.png, made at build time
from verified 6 December 2026 news — see render_news.py) to /output/entry.png.

Stdlib only. No network at run time. Deterministic: the output is a byte-for-byte
copy of the bundled image, so two runs produce identical bytes.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"

# Bounty gate for the entry image: 1024x1024 PNG, at most 1 MiB.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_W, EXPECTED_H = 1024, 1024
MAX_BYTES = 1 << 20


def validate_image(path):
    """Fail closed: the bundled image must be a 1024x1024 PNG of <=1 MiB.

    Catches a corrupt or wrong-sized render before it can be submitted;
    raises loudly instead of silently copying a bad entry.
    """
    if not os.path.isfile(path):
        raise SystemExit("missing bundled image: %s" % path)
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("bundled image too large: %d bytes (> %d)" % (size, MAX_BYTES))
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("bundled image is not a PNG: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (EXPECTED_W, EXPECTED_H):
        raise SystemExit(
            "bundled image is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_W, EXPECTED_H))


def main():
    validate_image(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
