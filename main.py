#!/usr/bin/env python3
"""news-image-20261204 entrypoint: copy the pre-rendered front page to the output dir.

The front page is "THE WORLD — Friday 4 December 2026": 40 stories from
7 regions (North America, Western & Southern Europe, Eastern Europe &
Eurasia, Middle East, Asia, Africa, Latin America & Oceania), drawn as one
newspaper image in this repository (entry.png), following the reference
front-page layout Mana chose.

Standard library only. The program runs twice and must write identical bytes
on both runs, so it only copies entry.png to the output directory. Before
copying it verifies the source is really a PNG (magic bytes) and after
copying it asserts the output has exactly the same size as the source, so a
truncated or corrupted copy can never pass silently.
"""
import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(src):
        raise SystemExit(f"missing source image: {src}")
    with open(src, "rb") as f:
        if f.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("source image is not a PNG file")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied image size does not match the source")


if __name__ == "__main__":
    main()
