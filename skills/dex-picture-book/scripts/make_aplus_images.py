#!/usr/bin/env python3
"""Make the 4 KDP A+ images (1940 x 1200 JPG) for a Dex book from its built PDFs' HTML pages.
Pattern of APLUS_dex2_*: soft tinted background, kicker (Fredoka caps, orange), big green headline (Fredoka 700),
sub line (Andika 44 px), then page thumbnails with a soft shadow.
Usage: make_aplus_images.py <book> [--out DIR]    (default DIR = KDP_Books root; file names APLUS_dex<book>_<n>_1940x1200.jpg)
Config: KDP_Books/_src/dex<book>_story.json -> "aplus_art": [ 4 items ]
  {"kind":"cover","kicker":"A PICTURE BOOK FOR AGES 3 TO 6","headline":"...","checks":["...","...","...","..."],"bg":["#fff8ea","#f6ead2"]}
  {"kind":"pages","pages":[20,21],"kicker":"...","headline":"...","sub":"...","bg":[..]}      pages = PDF page numbers (1-32, single pages)
  {"kind":"spread","spread":4,"kicker":"...","headline":"...","sub":"...","bg":[..]}         spread = story spread k (pages 6+2(k-1), 7+2(k-1))
Rules: no price, no review quotes, no "new/bestseller" words in kicker/headline/sub/checks (see kdp-low-content-publishing A+ guide)."""
import json, pathlib, subprocess, sys, tempfile
from PIL import Image

ROOT = pathlib.Path("/Users/jupil.hwang/works/KDP_Books")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Fredoka:wght@500;600;700&display=block">'
FORBID = ("free", "bestseller", "best seller", "#1", "new!", "sale", "discount", "% off", "$")


def shot(url, out, w, h):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=20000",
                    f"--window-size={w},{h}", f"--screenshot={out}", url], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def page_png(book, pageno, tmp):
    """screenshot of one interior page (828 x 1080 px = 621 x 810 pt)."""
    import re
    h = (ROOT / f"_build/dex{book}_interior.html").read_text()
    pages = [p for p in re.split(r'(?=<div class="page)', h) if p.startswith('<div class="page')]
    head = h[:h.index("<body>") + 6]
    f = tmp / f"p{pageno}.html"
    f.write_text(head + pages[pageno - 1] + "</body></html>")
    out = tmp / f"p{pageno}.png"
    shot(f"file://{f}", out, 828, 1080)
    Image.open(out).convert("RGB").crop((0, 0, 828, 1080)).save(out)
    return out


def spread_png(book, k, tmp):
    import re
    h = (ROOT / f"_build/dex{book}_interior.html").read_text()
    pages = [p for p in re.split(r'(?=<div class="page)', h) if p.startswith('<div class="page')]
    head = h[:h.index("<body>") + 6].replace("break-after:page", "break-after:auto")
    a = 6 + 2 * (k - 1)
    f = tmp / f"s{k}.html"
    f.write_text(head + '<div style="display:flex;width:1242pt">' + pages[a - 1] + pages[a] + "</div></body></html>")
    out = tmp / f"s{k}.png"
    shot(f"file://{f}", out, 1656, 1080)
    Image.open(out).convert("RGB").crop((0, 0, 1656, 1080)).save(out)
    return out


def front_cover_png(book, tmp):
    out = tmp / "cover.png"
    shot(f"file://{ROOT}/_build/dex{book}_cover.html", out, 1663, 1080)
    Image.open(out).convert("RGB").crop((830, 0, 1663, 1080)).save(out)   # right half = front cover
    return out


def compose(item, book, tmp, n):
    bg = item.get("bg", ["#fff8ea", "#f6ead2"])
    css = ("*{margin:0;padding:0;box-sizing:border-box}body{width:1940px;height:1200px;overflow:hidden;position:relative;font-family:'Andika';"
           f"background:radial-gradient(ellipse at 40% 30%,{bg[0]} 0%,{bg[1]} 70%);color:#2b2b3a}}"
           ".k{font-family:'Fredoka';font-size:36px;font-weight:600;letter-spacing:.28em;color:#d9572a}"
           ".h{font-family:'Fredoka';font-weight:700;color:#24502c;line-height:1.05}.s{font-size:44px;color:#4a4638;line-height:1.35}"
           ".pg{position:absolute;background:#fff;border-radius:14px;box-shadow:0 24px 60px rgba(60,40,10,.25);overflow:hidden}.pg img{width:100%;display:block}"
           ".ck{display:flex;align-items:center;gap:28px;font-size:50px;margin-bottom:28px}"
           ".ck i{width:58px;height:58px;border-radius:50%;background:#d9572a;display:inline-flex;align-items:center;justify-content:center;flex:none;color:#fff;font-style:normal;font-size:34px}")
    kind = item["kind"]
    if kind == "cover":
        c = front_cover_png(book, tmp)
        checks = "".join(f'<div class="ck"><i>&#10003;</i><span>{t}</span></div>' for t in item["checks"])
        body = (f'<div style="position:absolute;left:110px;top:150px;width:1000px"><div class="k">{item["kicker"]}</div>'
                f'<div class="h" style="font-size:104px;margin:26px 0 56px">{item["headline"]}</div>{checks}</div>'
                f'<div class="pg" style="left:1180px;top:110px;width:640px;border-radius:10px"><img src="file://{c}"></div>')
    elif kind == "pages":
        ims = [page_png(book, p, tmp) for p in item["pages"]]
        lefts = [425, 995] if len(ims) == 2 else [710]
        thumbs = "".join(f'<div class="pg" style="left:{l}px;top:400px;width:520px"><img src="file://{i}"></div>' for l, i in zip(lefts, ims))
        body = (f'<div style="position:absolute;left:0;top:80px;width:1940px;text-align:center"><div class="k">{item["kicker"]}</div>'
                f'<div class="h" style="font-size:96px;margin:20px 0 16px">{item["headline"]}</div><div class="s">{item["sub"]}</div></div>{thumbs}')
    else:  # spread
        i = spread_png(book, item["spread"], tmp)
        body = (f'<div style="position:absolute;left:0;top:70px;width:1940px;text-align:center"><div class="k">{item["kicker"]}</div>'
                f'<div class="h" style="font-size:92px;margin:18px 0 12px">{item["headline"]}</div><div class="s">{item["sub"]}</div></div>'
                f'<div class="pg" style="left:310px;top:380px;width:1320px"><img src="file://{i}"></div>')
    html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>{body}</body></html>'
    f = tmp / f"aplus{n}.html"
    f.write_text(html)
    png = tmp / f"aplus{n}.png"
    shot(f"file://{f}", png, 1940, 1200)
    return png


if __name__ == "__main__":
    book = int(sys.argv[1])
    outdir = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT
    d = json.load(open(ROOT / f"_src/dex{book}_story.json"))
    art = d["aplus_art"]
    assert len(art) == 4, "aplus_art needs 4 items"
    for it in art:
        txt = json.dumps(it).lower()
        bad = [w for w in FORBID if w in txt]
        assert not bad, f"forbidden A+ words {bad}"
    tmp = pathlib.Path(tempfile.mkdtemp(prefix=f"aplus{book}_"))
    outdir.mkdir(parents=True, exist_ok=True)
    for n, it in enumerate(art, 1):
        png = compose(it, book, tmp, n)
        im = Image.open(png).convert("RGB")
        assert im.size == (1940, 1200), im.size
        out = outdir / f"APLUS_dex{book}_{n}_1940x1200.jpg"
        im.save(out, quality=92)
        print(out)
