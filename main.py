# main.py — entry point for news-image-20261204.
# The broadsheet is drawn at build time by page.py + scenes.py +
# stories.py (see README.md) and shipped as entry.png beside this
# file. The grader runs Python 3.13 stdlib-only with no network from
# a working directory that is not the repository, so this program
# locates its files by its own path and copies entry.png to
# $MAKEFUN_OUTPUT_DIR (or /output), byte for byte, after checking
# the gate limits (PNG, at most 1 MiB, at most 1024x1024).
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024


def _picture_refusals(path):
    size = os.path.getsize(path)
    found = []
    if size > MAX_BYTES:
        found.append("picture cap: entry.png is %d bytes (max %d)"
                     % (size, MAX_BYTES))
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" \
            or head[12:16] != b"IHDR":
        found.append("picture: entry.png is not a PNG")
        return found
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        found.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                     % (width, height, MAX_SIDE, MAX_SIDE))
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    for line in _picture_refusals(dst):
        print("main.py: " + line, file=sys.stderr)
    print("wrote %s %d bytes" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
