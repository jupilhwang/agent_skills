#!/usr/bin/env python3
"""Set exact page boxes after Chrome printing (Chrome rounds page size to pixels: 621.12 / 1248 pt).
Books 1-2 are 621 x 810 pt (interior) and 1247.407 x 810 pt (cover). Needs pypdf:
  python3 -m venv /tmp/pyvenv && /tmp/pyvenv/bin/pip install -q pypdf   then   /tmp/pyvenv/bin/python fix_pdf_boxes.py <book>"""
import sys, json, pypdf
from pypdf.generic import RectangleObject
root = "/Users/jupil.hwang/works/KDP_Books/"
slug = json.load(open(f"{root}_src/dex{sys.argv[1]}_story.json"))["slug"]
for f, w in ((f"{slug}_8.5x11_32p.pdf", 621.0), (f"{slug}_COVER_8.5x11_32p.pdf", 1247.407)):
    r = pypdf.PdfReader(root + f); wr = pypdf.PdfWriter()
    for p in r.pages:
        h = float(p.mediabox.height)
        box = RectangleObject([0, h - 810, w, h])
        p.mediabox = p.cropbox = p.trimbox = p.bleedbox = p.artbox = box
        wr.add_page(p)
    wr.write(root + f)
    print(f, len(pypdf.PdfReader(root + f).pages), "pages", w, "x 810")
