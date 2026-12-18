#!/usr/bin/env python3
"""Final visual gate for the spread layout: render every story spread WITH its text (Chrome screenshot of the built interior)
and tile them into contact sheets (4 spreads per sheet) for a human/eye check that no text hides a character or object.
Usage: preview_spreads.py <book>      (run dex_spread_gen.py <book> first)   Output: /tmp/dex<book>_spreads_<n>.jpg"""
import pathlib, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw

ROOT = pathlib.Path("/Users/jupil.hwang/works/KDP_Books")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
book = sys.argv[1]
h = (ROOT / f"_build/dex{book}_interior.html").read_text()
pages = [p for p in re.split(r'(?=<div class="page)', h) if p.startswith('<div class="page')]
head = h[:h.index("<body>") + 6].replace("break-after:page", "break-after:auto")
tmp = pathlib.Path(tempfile.mkdtemp(prefix="spreads_"))
tiles = []
for k in range(1, 13):
    a = 6 + 2 * (k - 1)                                   # story spread k = pages a, a+1 (1-based)
    f = tmp / f"s{k}.html"
    f.write_text(head + '<div style="display:flex;width:1242pt">' + pages[a - 1] + pages[a] + "</div></body></html>")
    png = tmp / f"s{k}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=20000",
                    "--window-size=1656,1080", f"--screenshot={png}", f"file://{f}"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tiles.append(Image.open(png).convert("RGB").crop((0, 0, 1656, 1080)).resize((828, 540)))
for n in range(0, 12, 4):
    sheet = Image.new("RGB", (828 * 2 + 8, 540 * 2 + 8 + 2), "white")
    d = ImageDraw.Draw(sheet)
    for j, t in enumerate(tiles[n:n + 4]):
        x, y = (j % 2) * 836, (j // 2) * 548
        sheet.paste(t, (x, y))
        d.rectangle((x, y, x + 150, y + 22), fill="black")
        d.text((x + 6, y + 5), f"spread {n + j + 1}  p{6 + 2 * (n + j)}-{7 + 2 * (n + j)}", fill="white")
    out = f"/tmp/dex{book}_spreads_{n // 4 + 1}.jpg"
    sheet.save(out, quality=90)
    print(out)
