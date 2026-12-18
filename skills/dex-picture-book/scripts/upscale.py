#!/usr/bin/env python3
"""Upscale generated art to print size: page_NN.png / cover_art.png -> *_2625.jpg (Lanczos + light sharpen).
Same recipe as books 1-2 (1024px -> 2625px). Usage: upscale.py <book 3|4> [--force]"""
import sys, pathlib
from PIL import Image, ImageFilter
ROOT = pathlib.Path("/Users/jupil.hwang/works/KDP_Books")
book = sys.argv[1]; force = "--force" in sys.argv
d = ROOT / f"_assets/dex{book}"
names = ["cover_art"] + [f"page_{i:02d}" for i in range(1, 25)]
missing = [n for n in names if not (d / f"{n}.png").exists()]
if missing:
    sys.exit(f"missing source images: {missing}")
for n in names:
    out = d / f"{n}_2625.jpg"
    if out.exists() and not force:
        continue
    im = Image.open(d / f"{n}.png").convert("RGB")
    im = im.resize((2625, 2625), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    im.save(out, quality=95, dpi=(300, 300))
print("upscaled", len(names), "images in", d)
