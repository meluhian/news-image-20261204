#!/usr/bin/env python3
"""make.fun entry: Sum up 4 December's world news in one image.

The front page (entry.png, 1024x1024, drawn with Pillow by the
build script) is copied byte-for-byte to the output directory.
No network, no randomness, no secrets: the same input always
produces the same output bytes, so the grader's two runs agree.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(data):
    """Return (width, height) from a PNG's IHDR chunk, bytes 16-24."""
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def problems(data):
    """Return a list of gate failures for the image bytes, empty if fine."""
    found = []
    if len(data) < 24:
        found.append("entry.png is %d bytes, too short for a PNG header" % len(data))
        return found
    if len(data) > MAX_BYTES:
        found.append("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != PNG_MAGIC:
        found.append("entry.png is not a PNG file")
        return found
    width, height = png_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        found.append("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    return found


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    bad = problems(data)
    if bad:
        for line in bad:
            print(line, file=sys.stderr)
        return 1
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.read_bytes() != data:
        print("copied bytes do not match entry.png", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
