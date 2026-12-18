#!/usr/bin/env python3
"""Spread-layout builder for the Dex picture-book series (8.5 x 11 in, 32 pages, premium color).
Every story double-page spread is ONE wide picture; the text sits on the picture in calm areas.

Usage:  dex_spread_gen.py <book> [--assets-suffix SUFFIX] [--out-prefix PREFIX]
Reads   KDP_Books/_src/dex<book>_story.json   (schema: references/spread-layout.md)
Writes  KDP_Books/_build/dex<book>_interior.html and dex<book>_cover.html  (file:// assets, no web server)
Art     KDP_Books/_assets/dex<book>/spread_NN_print.jpg (NN=01..12), meet_spread_print.jpg, cover_art_2625.jpg
        (made by upscale_spread.py from the generated PNGs)

Page map (pages 1 and 32 are single pages, the rest are facing pairs left=even, right=odd):
  1 title | 2 copyright, 3 belongs-to | 4-5 meet the friends | 6-29 twelve story spreads
  30 talk about it, 31 draw | 32 The End
Geometry (pt, page box 621 x 810 incl. bleed 9 pt on the outer side, top and bottom):
  text keeps >= 36 pt from the outer trim edge, top and bottom, and >= 43 pt (0.6 in) from the fold.
"""
import json, pathlib, sys

SRC = pathlib.Path("/Users/jupil.hwang/works/KDP_Books/_src")
sys.path.insert(0, str(SRC))
import dex_series_gen as g  # reuse CSS fonts, stars(), cover()

ROOT = g.ROOT
W, H = g.W, g.H
SPREAD_W = 2 * W
OUTER, TOP, BOTTOM, INNER = 36, 44, 36, 43   # pt

CSS = g.CSS + """
.sp{position:absolute;top:0;width:%dpt;height:%dpt;object-fit:cover;display:block}
.tp{position:absolute;box-sizing:border-box;padding:18pt 26pt;border-radius:22pt;background:rgba(255,250,238,.80);
  box-shadow:0 2pt 12pt rgba(60,40,10,.16);font-family:'Andika',sans-serif;font-weight:700;font-size:28pt;line-height:1.36;
  color:#2b2b3a;text-align:center;text-wrap:balance;hyphens:manual}
.tp.halo{background:none;box-shadow:none;text-shadow:0 0 4pt #fff,0 0 9pt #fff,0 0 14pt #fff,0 0 2pt #fff}
.tp .snd{font-weight:700}
.card{position:absolute;box-sizing:border-box;padding:10pt 12pt;border-radius:14pt;background:rgba(255,250,238,.9);text-align:center;box-shadow:0 2pt 8pt rgba(60,40,10,.14)}
""" % (SPREAD_W, H)


def panel(side, zone, text, w=500, halo=False):
    """side 'L' (even page) or 'R' (odd page); zone '<top|mid|bottom>-<outer|inner>'."""
    v, e = zone.split("-")
    st = [f"width:{w}pt"]
    if v == "top":
        st.append(f"top:{TOP}pt")
    elif v == "bottom":
        st.append(f"bottom:{BOTTOM}pt")
    else:
        st.append("top:50%;transform:translateY(-50%)")
    outer_is_left = side == "L"
    if (e == "outer") == outer_is_left:      # anchored to the left edge of the page box
        st.append(f"left:{OUTER if e == 'outer' else INNER}pt")
    else:                                    # anchored to the right edge
        st.append(f"right:{OUTER if e == 'outer' else INNER}pt")
    return f'<div class="tp{" halo" if halo else ""}" data-side="{side}" data-zone="{zone}" style="{";".join(st)}">{text}</div>'


def spread_pages(d, k):
    """pages for story spread k (1..12): two .page divs sharing one wide picture.
    Text: ONE block per spread ("text": {text, side, zone, w}) or the older two blocks ("left", "right")."""
    s = d["spreads"][k - 1]
    img = f"{g.BASE}/{d['assets']}/spread_{k:02d}_print.jpg"
    if s.get("text"):
        b = s["text"]
        blocks = {"L": {}, "R": {}}
        blocks[b.get("side", "L")] = b
    else:
        blocks = {"L": s.get("left") or {}, "R": s.get("right") or {}}
    out = []
    for side, off in (("L", 0), ("R", -W)):
        blk = blocks[side]
        txt = blk.get("text", "")
        pn = panel(side, blk.get("zone", "top-outer"), txt, blk.get("w", 500), blk.get("halo", False)) if txt else ""
        out.append(f'<div class="page pg{side}" data-spread="{k}" style="background:#fbf4e6"><img class="sp" style="left:{off}pt" src="{img}">{pn}</div>')
    return out


def interior(d):
    A = d["assets"]
    p = []
    p.append(f'''<div class="page" style="background:#fbf4e6">{g.stars('#ecd9a0')}<div class="abs" style="left:0;width:{W}pt;top:123pt;text-align:center">
      <div class="fd" style="font-size:44pt;font-weight:700;color:#2f6b3a;line-height:1.05">{d["title_main"]}</div>
      <div class="fd" style="font-size:24pt;font-weight:600;color:#e0662f;margin-top:10pt">{d["title_sub"]}</div>
      <div style="font-size:15pt;margin-top:16pt;color:#5a5446">{d["subtitle"]}</div></div>
      <div class="abs" style="left:{W/2-150}pt;top:321pt;width:300pt;height:300pt;border-radius:50%;overflow:hidden;border:5pt solid #fff;box-shadow:0 6pt 16pt rgba(0,0,0,.12)"><img class="full" src="{g.BASE}/{A}/cover_art_2625.jpg"></div>
      <div class="abs fd" style="left:0;width:{W}pt;top:739pt;text-align:center;font-size:10pt;letter-spacing:.3em;color:#7a6f58">MOSSY HOLLOW BOOKS</div></div>''')
    full = f'{d["title_main"]} {d["title_sub"]}'
    p.append(f'''<div class="page pgL" style="background:#fff"><div class="abs" style="left:66pt;top:180pt;width:489pt;text-align:center"><div class="fd" style="font-size:20pt;color:#2f6b3a">{d["dedication"]}</div></div>
      <div class="abs" style="left:66pt;top:604pt;width:489pt;font-size:9pt;line-height:1.6;color:#6a6458;text-align:center">{full}<br>Copyright &copy; 2026 Mossy Hollow Books. All rights reserved.<br>No part of this book may be reproduced without permission.</div></div>''')
    cp = d.get("belongs_spread", 6)
    p.append(f'''<div class="page pgR" style="background:#fbf4e6">{g.stars('#ecd9a0')}<div class="abs fd" style="left:0;width:{W}pt;top:193pt;text-align:center;font-size:32pt;font-weight:600;color:#2f6b3a">This book belongs to</div>
      <div class="abs" style="left:120pt;width:381pt;top:347pt;border-bottom:2pt dashed #c9b98e;height:50pt"></div>
      <div class="abs" style="left:{W/2-80}pt;top:463pt;width:160pt;height:160pt;border-radius:50%;overflow:hidden;border:4pt solid #fff"><img class="full" style="object-position:25% 50%" src="{g.BASE}/{A}/spread_{cp:02d}_print.jpg"></div></div>''')
    # pages 4-5: meet the friends, one wide picture, name cards on top of it
    mimg = f"{g.BASE}/{A}/meet_spread_print.jpg"
    cards = {"L": [], "R": []}
    for c in d["meet"]["cards"]:
        nm, t, col = c["name"], c["text"], c["color"]
        w = c.get("w", 190)
        cards[c["side"]].append(f'<div class="card" data-side="{c["side"]}" data-zone="{c["zone"]}" style="{_zone_css(c["side"], c["zone"], w)}"><div class="fd" style="font-size:22pt;font-weight:700;color:{col}">{nm}</div><div style="font-size:15pt;line-height:1.3;margin-top:4pt">{t}</div></div>')
    head = f'<div class="tp halo fd" data-side="L" data-zone="top-outer" style="width:420pt;left:{OUTER}pt;top:{TOP}pt;font-family:Fredoka;font-size:34pt;color:#2f6b3a">Meet the Friends</div>'
    p.append(f'<div class="page pgL" style="background:#fdf7ea"><img class="sp" style="left:0" src="{mimg}">{head}{"".join(cards["L"])}</div>')
    p.append(f'<div class="page pgR" style="background:#fdf7ea"><img class="sp" style="left:-{W}pt" src="{mimg}">{"".join(cards["R"])}</div>')
    for k in range(1, 13):
        p += spread_pages(d, k)
    qs = "".join(f'<div style="margin-bottom:18pt;display:flex;gap:12pt"><span class="fd" style="color:#e0662f;font-weight:700">{i+1}.</span><span>{q}</span></div>' for i, q in enumerate(d["talk"]))
    p.append(f'''<div class="page pgL" style="background:#fbf4e6">{g.stars('#ecd9a0')}<div class="abs fd" style="left:66pt;top:98pt;font-size:30pt;font-weight:700;color:#2f6b3a">Let&rsquo;s Talk About It</div>
      <div class="abs" style="left:66pt;top:180pt;width:489pt;font-size:20pt;line-height:1.45">{qs}</div></div>''')
    p.append(f'''<div class="page pgR" style="background:#fff"><div class="abs fd" style="left:0;width:{W}pt;top:90pt;text-align:center;font-size:30pt;font-weight:700;color:#2f6b3a">{d["draw_title"]}</div>
      <div class="abs" style="left:66pt;top:167pt;width:489pt;height:540pt;border:3pt dashed #c9b98e;border-radius:22pt"></div>
      <div class="abs" style="left:66pt;top:723pt;width:489pt;font-size:17pt;text-align:center">{d["draw_prompt"]}</div></div>''')
    p.append(f'''<div class="page pgL" style="background:#1f2c4d">{g.stars('#f3d77c')}<div class="abs fd" style="left:0;width:{W}pt;top:270pt;text-align:center;font-size:54pt;font-weight:700;color:#f6e3a4">The End</div>
      <div class="abs" style="left:0;width:{W}pt;top:386pt;text-align:center;font-size:17pt;color:#dfe4f2">{d["end_line"]}</div></div>''')
    assert len(p) == 32, len(p)
    return f'<!doctype html><html><head><meta charset="utf-8">{g.FONTS}<style>{CSS}</style></head><body>{"".join(p)}</body></html>'


def _zone_css(side, zone, w):
    v, e = zone.split("-")
    st = [f"width:{w}pt"]
    st.append(f"top:{TOP}pt" if v == "top" else f"bottom:{BOTTOM}pt" if v == "bottom" else "top:50%;transform:translateY(-50%)")
    left = (e == "outer") == (side == "L")
    st.append(f"{'left' if left else 'right'}:{OUTER if e == 'outer' else INNER}pt")
    return ";".join(st)


def cover(d):
    """reuse the series cover; the small circle shows the left half of a chosen spread."""
    sp = d.get("cover_circle_spread", 8)
    d = {**d, "cover_circle_page": sp}      # dex_series_gen.cover() expects this key
    orig_img = g.img
    g.img = lambda dd, n: f"{g.BASE}/{dd['assets']}/spread_{sp:02d}_print.jpg"
    try:
        html = g.cover(d)
    finally:
        g.img = orig_img
    marker = f'<img style="width:100%;height:100%;object-fit:cover" src="{g.BASE}/{d["assets"]}/spread_{sp:02d}_print.jpg">'
    assert marker in html, "cover circle image marker not found"
    return html.replace(marker, marker.replace("object-fit:cover", "object-fit:cover;object-position:25% 50%"))


def prompts(d, num):
    from_sheet = d.get("bible", {})
    out = [f"# Dex book {num} spread prompts (generated by chatgpt_spread_gen.js from the story JSON)", ""]
    for k, s in enumerate(d["spreads"], 1):
        out += [f"## spread_{k:02d}  place={s.get('place')} time={s.get('time')} props={s.get('props')}", s["scene"], ""]
    return "\n".join(out)


if __name__ == "__main__":
    num = int(sys.argv[1])
    d = json.load(open(ROOT / f"_src/dex{num}_story.json"))
    assert d.get("layout") == "spread", "story JSON must have \"layout\": \"spread\""
    assert len(d["spreads"]) == 12, f"need 12 spreads, got {len(d['spreads'])}"
    (ROOT / f"_build/dex{num}_interior.html").write_text(interior(d))
    (ROOT / f"_build/dex{num}_cover.html").write_text(cover(d))
    (ROOT / f"_assets/dex{num}").mkdir(exist_ok=True)
    (ROOT / f"_assets/dex{num}/PROMPTS.md").write_text(prompts(d, num))
    print("built dex", num, "spread layout: 32 pages, 12 story spreads")
