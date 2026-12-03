#!/usr/bin/env python3
"""make.fun bounty: Sum up 3 December's world news in one image.

The image itself (entry.png, 1024x1024 PNG, 653,872 bytes) was drawn
by the program in the earlier version of this entry, from the seven
verified 3 December 2026 stories listed in README.md, with real
public-domain photographs from assets/. That drawing program needed
Pillow and wrote its output next to itself, so it cannot run in the
grader: the grader runs standard library only, with a read-only
repository and a writable /output, from a working directory outside
the repository.

This program is therefore the simplest entry the competition's own
rules describe: a repository holding the image, and a program that
copies it to the output directory. It uses only the standard library,
reads the image by its own location (never the working directory),
and writes to MAKEFUN_OUTPUT_DIR (or /output when that is unset).

It writes exactly the bytes of entry.png, so two runs are identical.
"""

import hashlib
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    with open(dst, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    size = os.path.getsize(dst)
    print(f"wrote {dst} (1024x1024, {size} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
