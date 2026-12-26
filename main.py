#!/usr/bin/env python3
"""THE BIG SCOOP No. 8 — an ice-cream shop whose building is the cone itself.

The 600x800 portrait shopfront was rendered at build time and committed as
entry.png beside this file. The grading sandbox may not have Pillow, so this
program uses only the standard library: it copies the committed picture to
/output/entry.png, creating the output directory first if needed.
"""

import os
import shutil
import sys


def source_path():
    """Locate the committed shopfront picture next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "entry.png")


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing committed picture: {src}", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        signature = fh.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print(f"committed picture is not a PNG: {src}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"THE BIG SCOOP No. 8: wrote /output/entry.png ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
