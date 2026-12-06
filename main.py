#!/usr/bin/env python3
"""Today's News in One Image — Sunday 6 December 2026.

Writes the pre-rendered front page (assets/entry.png, made at build time
from verified 6 December 2026 news — see render_news.py) to /output/entry.png.

Stdlib only. No network at run time. Deterministic: the output is a byte-for-byte
copy of the bundled image, so two runs produce identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        print("missing bundled image: %s" % SRC, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
