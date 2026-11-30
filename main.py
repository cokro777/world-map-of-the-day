#!/usr/bin/env python3
"""World Map of the Day — Sunday 29 November 2026.

Entry program for the make.fun bounty "Sum up 29 November's world news in
one image". The image itself (entry.png, beside this file) is the entry: a
world map with numbered pins for the day's stories and a legend. This program
only copies it to the grader's output directory, so the run is deterministic:
no network, no randomness, no clock — the same bytes every time.

Run outside the grader with MAKEFUN_OUTPUT_DIR set, e.g.:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Inside the grader the output directory is /output.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """(width, height) of a PNG or JPEG from its header, or None."""
    with open(path, "rb") as fh:
        data = fh.read()
    head = data[:33]
    if head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 24:
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if head[:2] == b"\xff\xd8":
        # Walk JPEG segments to the first frame header (SOF).
        pos = 2
        while pos + 9 < len(data) and data[pos] == 0xFF:
            marker = data[pos + 1]
            if marker in (0x01, *range(0xD0, 0xD9)):
                pos += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height = struct.unpack(">H", data[pos + 5:pos + 7])[0]
                width = struct.unpack(">H", data[pos + 7:pos + 9])[0]
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
                pos += 2 + seg_len
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)

    # Report gate limits on stderr, like the kit starter does, so a local run
    # shows a problem before submission. The copy above happens either way.
    size = os.path.getsize(source)
    dims = picture_size(source)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            "picture cap: entry.png is %s bytes (max %s)"
            % (f"{size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        problems.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size can be read"
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            "picture cap: entry.png is %dx%d pixels (max %dx%d)"
            % (dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT)
        )
    if problems:
        print("main.py: copied entry.png, but the gate refuses it:", file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
