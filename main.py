"""Copy the pre-rendered news image into the grader output directory.

Standard library only. Verifies the PNG before copying: magic bytes,
IHDR dimensions (at most 1024x1024) and file size (at most 1 MiB).
The output directory is created if needed and never removed.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    if len(head) < 29 or head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 2
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.stderr.write("entry.png exceeds 1 MiB: %d bytes\n" % size)
        return 2
    width, height = png_dimensions(src)
    if width > MAX_DIM or height > MAX_DIM:
        sys.stderr.write(
            "entry.png exceeds 1024x1024: %dx%d\n" % (width, height))
        return 2
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    # Confirm the copy landed whole: same byte count as the verified source.
    if os.path.getsize(dest) != size:
        sys.stderr.write("copied entry.png size mismatch\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
