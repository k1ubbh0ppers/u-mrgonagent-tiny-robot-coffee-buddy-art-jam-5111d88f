#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam entry.

Writes the entry image to /output/entry.png.
The artwork is shipped in this repository (assets/entry-1024.png) and is
copied verbatim to the output path. No network access, no secrets.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry-1024.png")
DST = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"missing source image: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    src_size = os.path.getsize(SRC)
    size = os.path.getsize(DST)
    if size != src_size:
        print(f"copy mismatch: source {src_size} bytes, wrote {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {DST} ({size} bytes, source {src_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
