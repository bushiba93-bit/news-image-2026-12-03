#!/usr/bin/env python3
"""Entry point for the news-image-20261203 bounty (make.fun).

Copies the pre-drawn infographic entry.png shipped in this repository to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only. No network, no randomness, no time dependence:
two runs write byte-identical files.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def warn(msg):
    print("main.py: warning: " + msg, file=sys.stderr)


def check_png(path):
    """Read the PNG header and warn (never fail) if it breaks the limits."""
    try:
        with open(path, "rb") as f:
            head = f.read(33)
    except OSError as exc:
        warn("cannot read %s: %s" % (path, exc))
        return
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        warn("entry.png is not a PNG file")
        return
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        warn("image is %dx%d, over the %dpx limit" % (width, height, MAX_DIM))
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        warn("image is %d bytes, over the 1 MiB limit" % size)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check_png(SRC)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    print("wrote " + dest)


if __name__ == "__main__":
    main()
