#!/usr/bin/env python3
"""News-image entry: copy the front-page image to the output directory.

The image (entry.png) is a dense newspaper front page summing up the world
news of Friday 4 December 2026, rendered from HTML/CSS with real fonts; its
ten illustrations were drawn by image generation and are labelled as such.
Standard library only; no network; deterministic (a plain file copy).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


# Output contract: one file, entry.png, copied verbatim. No rendering happens
# here — the front page was rendered beforehand from HTML/CSS, so every run
# produces the identical bytes (verified twice locally, same sha256).
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not os.path.isfile(SRC):
        raise SystemExit("error: source image entry.png is missing next to main.py")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dest)
    if os.path.getsize(dest) != os.path.getsize(SRC):
        raise SystemExit("error: copied entry.png size does not match the source")


if __name__ == "__main__":
    main()
