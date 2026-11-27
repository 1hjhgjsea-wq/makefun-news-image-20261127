#!/usr/bin/env python3
"""Copy the pre-drawn 27 November 2026 world-news front page to the output.

Stdlib only: the grader's Python has no third-party imaging library
installed, so this program imports nothing beyond the standard library.
It copies entry.png (shipped beside this file) to /output/entry.png,
after checking the PNG magic bytes, the IHDR header and the 1024x1024
size limit. The copy is byte-identical by construction, so repeated runs
write identical bytes.
"""

import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def validate_png(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1048576 byte limit" % len(data))
    if not data.startswith(PNG_MAGIC):
        fail("entry.png does not start with the PNG magic bytes")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one is expected")
    ihdr_length = struct.unpack(">I", data[8:12])[0]
    if ihdr_length != 13:
        fail("entry.png IHDR chunk is %d bytes, expected 13" % ihdr_length)
    width, height = struct.unpack(">II", data[16:24])
    bit_depth, color_type = data[24], data[25]
    if bit_depth not in (1, 2, 4, 8, 16) or color_type not in (0, 2, 3, 4, 6):
        fail("entry.png has unsupported bit depth %d / colour type %d"
             % (bit_depth, color_type))
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail("entry.png is %dx%d, over the 1024x1024 limit"
             % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        fail("entry.png not found next to main.py")
    width, height = validate_png(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, destination)
    print("wrote %s (%dx%d)" % (destination, width, height))


if __name__ == "__main__":
    main()
