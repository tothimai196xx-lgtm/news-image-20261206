#!/usr/bin/env python3
"""news-image-20261206 entrypoint.

Copies the pre-rendered front page (entry.png, drawn at build time by
draw.py from the real news of Sunday 6 December 2026) into the output
directory the grader provides. Standard library only: no network, no
drawing at run time, so both grader runs write byte-identical output.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    with open(target, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png does not start with the PNG signature",
              file=sys.stderr)
        return 1
    if size > 1048576:
        print("entry.png is %d bytes, over the 1 MiB limit" % size,
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
