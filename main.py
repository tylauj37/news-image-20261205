#!/usr/bin/env python3
"""Copy the Dec 5 news image into the output directory.

The repository ships entry.png (a 1024x1024 front-page infographic drawn
with PIL while the entry was built) and this program, which needs no
network: it checks the picture against the competition's limits, copies
it to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when that
variable is unset), and confirms the copy landed whole. Every run copies
the same bytes.
"""
import os
import shutil
import sys

IMAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
BYTE_LIMIT = 1048576
SIDE_LIMIT = 1024


def u32be(data, offset):
    return int.from_bytes(data[offset:offset + 4], "big")


def png_dimensions(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return u32be(head, 16), u32be(head, 20)


def limit_problems(path):
    found = []
    size = os.path.getsize(path)
    if size > BYTE_LIMIT:
        found.append("entry.png is %d bytes, over the %d-byte cap"
                     % (size, BYTE_LIMIT))
    dims = png_dimensions(path)
    if dims is None:
        found.append("entry.png is not a PNG file")
    elif dims[0] > SIDE_LIMIT or dims[1] > SIDE_LIMIT:
        found.append("entry.png is %dx%d, over the %d-pixel cap"
                     % (dims[0], dims[1], SIDE_LIMIT))
    return found


def run():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for problem in limit_problems(IMAGE):
        print("entry:", problem, file=sys.stderr)
    target = os.path.join(out, "entry.png")
    shutil.copyfile(IMAGE, target)
    copied = os.path.getsize(target)
    if copied != os.path.getsize(IMAGE):
        print("entry: copy is %d bytes, expected %d"
              % (copied, os.path.getsize(IMAGE)), file=sys.stderr)
    print("wrote %s (%d bytes)" % (target, copied))


if __name__ == "__main__":
    run()
