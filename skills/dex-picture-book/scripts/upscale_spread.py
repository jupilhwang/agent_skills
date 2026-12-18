#!/usr/bin/env python3
"""Print assets for the spread layout: generated PNG -> *_print.jpg (Lanczos + light sharpen).
spread_NN.png / meet_spread.png (3:2, about 1536 px wide) -> 5175 x 3450 JPG (300 dpi over 17.25 in; the builder crops to 17.25 x 11.25)
cover_art.png (1:1) -> cover_art_2625.jpg
Usage: upscale_spread.py <book> [--force]
Note: the source is about 89 dpi over the full spread, so the print is softer than the single-page books (120 dpi source). Order an author proof."""
import sys, pathlib
from PIL import Image, ImageFilter
ROOT = pathlib.Path("/Users/jupil.hwang/works/KDP_Books")
book = sys.argv[1]; force = "--force" in sys.argv
d = ROOT / f"_assets/dex{book}"
jobs = [(f"spread_{i:02d}", f"spread_{i:02d}_print.jpg", (5175, 3450)) for i in range(1, 13)]
jobs += [("meet_spread", "meet_spread_print.jpg", (5175, 3450)), ("cover_art", "cover_art_2625.jpg", (2625, 2625))]
missing = [a for a, _, _ in jobs if not (d / f"{a}.png").exists()]
if missing:
    sys.exit(f"missing source images: {missing}")
for src, out, size in jobs:
    o = d / out
    if o.exists() and not force:
        continue
    im = Image.open(d / f"{src}.png").convert("RGB")
    ratio = size[0] / size[1]
    w, h = im.size
    if abs(w / h - ratio) > 0.01:                 # center-crop to the target ratio before scaling
        if w / h > ratio:
            nw = int(h * ratio); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / ratio); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
    im.save(o, quality=92, dpi=(300, 300))
print("print assets ready in", d)
