#!/usr/bin/env python3
"""Put every story text block where it does NOT cover the picture.
For each spread picture it measures the picture detail (edges + color/brightness variation) inside the exact rectangle the
text panel would occupy, for the 6 candidate zones of the page, and picks the calmest zone. A block whose best zone is still
busy is reported as WARN: regenerate that picture with a bigger empty area (or shorten the text).

A block may carry "approved": true after a person looked at the picture (plain grass is calm to the eye but saturated for the measure).
Usage: auto_place_text.py <book> [--write] [--max-ratio 1.0] [--assets DIR] [--story FILE]
  <book>      reads KDP_Books/_src/dex<book>_story.json and _assets/dex<book>/spread_NN.png (generated source, any size)
  --write     store the chosen zone back into the story JSON (spreads[k].left/right.zone) and the meet cards untouched
  --max-ratio a zone is "calm" when its busy index <= this (default 1.0; see score())
Geometry = dex_spread_gen.py (pt): text >= 36 from the outer edge/bottom, 44 from the top, 43 from the fold; spread box 1242 x 810.
Panel size is estimated from the text (Andika bold 28 pt, 1.36 line height, 52 pt horizontal padding, 36 pt vertical padding)."""
import json, math, pathlib, re, sys
from PIL import Image, ImageFilter, ImageStat

ROOT = pathlib.Path("/Users/jupil.hwang/works/KDP_Books")
W, H = 621, 810
OUTER, TOP, BOTTOM, INNER = 36, 44, 36, 43
ZONES = ["top-outer", "top-inner", "mid-outer", "bottom-outer", "bottom-inner", "mid-inner"]
CHAR_W, LINE_H, PADX, PADY = 15.7, 38.1, 52, 36
LIM_SAT, LIM_SD, LIM_EDGE, LIM_RANGE = 75.0, 20.0, 3.9, 80.0


def panel_size(text, w):
    plain = re.sub(r"<[^>]+>|&[a-z]+;", "x", text)
    per = max(8, int((w - PADX) / CHAR_W))
    words, lines, cur = plain.split(), 1, 0
    for wd in words:
        if cur + len(wd) + (1 if cur else 0) > per:
            lines += 1; cur = len(wd)
        else:
            cur += len(wd) + (1 if cur else 0)
    return w, lines * LINE_H + PADY, lines


def rect(side, zone, w, h):
    """panel rectangle in SPREAD coordinates (pt): (x0, y0, x1, y1)."""
    v, e = zone.split("-")
    left_anchored = (e == "outer") == (side == "L")
    x0 = (OUTER if e == "outer" else INNER) if left_anchored else W - (OUTER if e == "outer" else INNER) - w
    x0 += 0 if side == "L" else W
    y0 = TOP if v == "top" else H - BOTTOM - h if v == "bottom" else (H - h) / 2
    return (x0, y0, x0 + w, y0 + h)


def prepare(path):
    """cover-fit the picture into the 1242 x 810 spread box, 1 px = 1 pt, return (gray, edges)."""
    im = Image.open(path).convert("RGB")
    sw, sh = 2 * W, H
    sc = max(sw / im.width, sh / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x, y = (im.width - sw) // 2, (im.height - sh) // 2
    im = im.crop((x, y, x + sw, y + sh))
    gray = im.convert("L")
    edges = gray.filter(ImageFilter.GaussianBlur(1.2)).filter(ImageFilter.FIND_EDGES)
    hsv = im.convert("HSV").split()[1]          # mean saturation separates characters/props (110+) from sky/plain ground (~55)
    return gray, edges, hsv


def score(gray, edges, hsv, r):
    """busy index of a rectangle: <= 1.0 means calm (sky / plain ground), > 1.0 means a character, object or texture is there.
    Absolute limits calibrated on the Dex pictures: sky/plain area has mean saturation ~55, edge ~3.4, gray stddev ~15;
    characters and props have mean saturation 110-150, gray stddev 22-35, edge 4.3-6.7; a small star in a sky corner had a
    brightness range of 88 against 46-76 for plain sky. Calibrated on about 30 regions only: always look at the overlay preview."""
    b = tuple(int(round(v)) for v in r)
    e = ImageStat.Stat(edges.crop(b)).mean[0]
    g = ImageStat.Stat(gray.crop(b)).stddev[0]
    sat = ImageStat.Stat(hsv.crop(b)).mean[0]
    lo, hi = gray.crop(b).getextrema()          # a small bright/dark object (a star, a ribbon) shows up as a wide brightness range
    return max(sat / LIM_SAT, g / LIM_SD, e / LIM_EDGE, (hi - lo) / LIM_RANGE)


def median_score(gray, edges, hsv, size=(380, 140)):
    return 1.0                       # absolute scale, kept for call compatibility


def main():
    argv = sys.argv[1:]
    book = argv[0]
    mr = float(argv[argv.index("--max-ratio") + 1]) if "--max-ratio" in argv else 1.0
    story_p = pathlib.Path(argv[argv.index("--story") + 1]) if "--story" in argv else ROOT / f"_src/dex{book}_story.json"
    assets = pathlib.Path(argv[argv.index("--assets") + 1]) if "--assets" in argv else ROOT / f"_assets/dex{book}"
    d = json.load(open(story_p))
    warn = 0
    print(f"{'spread':<7}{'side':<5}{'chars':<6}{'lines':<6}{'asked':<14}{'picked':<22}{'index':<7}status")
    for k, sp in enumerate(d["spreads"], 1):
        pic = assets / f"spread_{k:02d}.png"
        if not pic.exists():
            print(f"{k:<7}missing picture {pic.name}"); warn += 1; continue
        gray, edges, hsv = prepare(pic)
        med = median_score(gray, edges, hsv) or 1.0
        blocks = []                                            # (label, block dict, sides to search)
        if sp.get("text"):
            blocks.append(("T", sp["text"], ("L", "R")))        # one block per spread: free to use either page
        else:
            blocks += [("L", sp.get("left") or {}, ("L",)), ("R", sp.get("right") or {}, ("R",))]
        for label, blk, sides in blocks:
            txt = blk.get("text", "")
            if not txt:
                continue
            w0 = blk.get("w", 500)
            asked_side = blk.get("side", sides[0]) if len(sides) > 1 else sides[0]
            asked = blk.get("zone", "top-outer")
            if blk.get("approved"):                                   # checked by eye (e.g. plain grass is calm but saturated)
                w, h, lines = panel_size(txt, w0)
                print(f"{k:<7}{label:<5}{len(txt):<6}{lines:<6}{asked_side+' '+asked:<14}{asked_side+' '+asked:<22}{'-':<7}APPROVED by eye")
                continue
            cands = []                                                # (side, zone, width, h, lines, index)
            for sd in sides:
                for z in ZONES:
                    for w in dict.fromkeys([w0, 480, 440, 400, 360, 320]):
                        if w > w0:
                            continue
                        pw, ph, ln = panel_size(txt, w)
                        if ln > 6:
                            continue
                        cands.append((sd, z, pw, ph, ln, score(gray, edges, hsv, rect(sd, z, pw, ph))))
            ok_c = [c for c in cands if c[5] <= mr]
            if ok_c:                                                  # prefer the asked side+zone, then the widest panel, then the calmest
                ok_c.sort(key=lambda c: ((c[0], c[1]) != (asked_side, asked), -c[2], c[5]))
                pick = ok_c[0]
            else:
                pick = min(cands, key=lambda c: c[5]) if cands else (asked_side, asked, w0, 0, 0, 9.9)
            sd, z, w, h, lines, idx = pick
            ok = idx <= mr and bool(ok_c)
            warn += 0 if ok else 1
            print(f"{k:<7}{label:<5}{len(txt):<6}{lines:<6}{asked_side+' '+asked:<14}{sd+' '+z+' w'+str(w):<22}{idx:<7.2f}{'OK' if ok else 'WARN: no calm zone, regenerate this picture or shorten the text'}")
            if "--write" in argv and ok:
                blk["zone"] = z; blk["w"] = w
                if label == "T":
                    blk["side"] = sd
    if "--write" in argv:
        json.dump(d, open(story_p, "w"), indent=2, ensure_ascii=False)
        print("zones written to", story_p)
    print("WARN count:", warn)
    sys.exit(1 if warn else 0)


if __name__ == "__main__":
    main()
