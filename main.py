"""News-image entry for Wednesday 25 November 2026.

The broadsheet (entry.png, sitting next to this file) is already baked.
This program only copies it into the output directory, byte for byte,
so every run produces exactly the same file. Standard library only;
no network access, no randomness, no model calls.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(SRC) != os.path.getsize(DST):
        raise SystemExit("copied image size differs from source")
    return 0


if __name__ == "__main__":
    sys.exit(main())
