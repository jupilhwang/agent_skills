# Spread layout (default for new Dex books, book 5 and later)

Idea: when the book is open, the two facing pages show ONE wide picture. The story text sits on the picture in calm areas
(sky, plain ground). No separate text band. Books 1-4 keep the older layout (square picture on top + cream text band).
Example of a good composition: `example_spread.jpg` (characters in the lower-left third, big open sky for text, fold area calm).

## Page map (32 pages, pages 1 and 32 stand alone; facing pairs are even-left, odd-right)

| Pages | Content |
|---|---|
| 1 | title (right page) |
| 2 / 3 | copyright + dedication / "This book belongs to" |
| 4-5 | Meet the Friends: one wide picture `meet_spread`, heading and 3 name cards on top |
| 6-29 | 12 story spreads = 12 wide pictures `spread_01..12`, **one text block per spread** (on the left or the right page) |
| 30 / 31 | Let's Talk About It / Draw page |
| 32 | The End |

Cover: same as the other books (`dex_series_gen.cover`), circle on the back cover shows the left half of `cover_circle_spread`.

## Geometry (pt, page box 621 x 810 with 9 pt bleed on the outer edge, top and bottom; spread box 1242 x 810)

- Picture: `object-fit: cover` over the spread box. ChatGPT gives 1536 x 1024 (3:2); the box is 1.533:1, so about 9 pt is cropped top and bottom (inside the bleed).
- Text and name cards keep: **36 pt from the outer trim edge**, 44 pt from the top, 36 pt from the bottom, **43 pt (0.6 in) from the fold**.
- The center 16% of the picture width must hold no faces, characters or key objects (the fold and glue swallow about 0.25 in).
- Zones per page: `top|mid|bottom` x `outer|inner` (outer = page edge, inner = fold side). Text block width `w` up to 440 pt.

## Typography (text over the picture)

- Panel: translucent cream `rgba(255,250,238,.88)`, radius 18 pt, soft shadow, padding 14 x 20 pt. Optional `"halo": true` (no panel, white glow) only on a very calm sky.
- Font Andika **700, 24 pt, line height 1.38**, color #2b2b3a, centered, balanced lines. Sound words in `<span class="snd">` (Fredoka 700, #e0662f).
- **One text block per spread** (user idea 12/12; the user's example pictures also show one block per open spread). At most **6 lines**; aim for 4-5. Two or three short sentences, **up to about 170 characters** (24 pt bold fits about 30 characters per line at w = 440). The story is about 300 words per book; the older two-block layout allowed about 560.
- The block may sit on either page; `auto_place_text.py` searches 6 zones on BOTH pages and several widths and picks the calmest place.
- Never smaller than 22 pt for story text. Names and descriptions on the Meet page: 22 pt / 15 pt.

## The text must not cover the picture (three gates)

1. **Prompt**: every spread prompt names the text areas (`left.zone`, `right.zone`) and asks for calm sky/ground there, nothing in the fold band. (`chatgpt_spread_gen.js` does this from the story JSON.)
2. **Measure**: `python3 scripts/auto_place_text.py N` measures the exact rectangle of each text block in 6 candidate zones (mean saturation, brightness spread, edge density, brightness range) and keeps the requested zone only if it is calm (index <= 1.0); otherwise it picks the calmest zone; `--write` stores it. WARN = no calm zone: regenerate that picture with more empty area, or shorten the text. Limits are calibrated on about 30 regions of Dex pictures: they catch characters, props and small bright objects such as a star, but they are a helper.
3. **Look**: `python3 scripts/dex_spread_gen.py N` then `python3 scripts/preview_spreads.py N`, then open `/tmp/dexN_spreads_1..3.jpg`. Every spread must show the text without hiding a face, a hand, a key prop or the story action. Then `ego-browser nodejs < scripts/check_spread_layout.js` (config `/tmp/dex_check_cfg.json` = `{"book":N}`) must report `violations: []` (margins, fold gap, line count, overflow).

## Story JSON (copy `dex_spread_story_template.json` to `_src/dexN_story.json`)

Keys: `layout:"spread"`, titles and texts as in the other books, `bible`, `props_scene`, `places_scene`, `meet`, `cover_scene`, `spreads[12]`.
Each spread: `place` (bible id), `time` (bible key), `props` (bible ids), `scene` (what happens and where characters stand), `text{text,side,zone,w}` (one block; the older form `left{...}` + `right{...}` still builds).
In `scene` always say where the characters are (left third, right third) and where the big empty area is.
The 24 story lines of the older books are condensed into 12 blocks, one per spread, in reading order.

## Print files

`python3 scripts/upscale_spread.py N` makes `spread_NN_print.jpg` (5175 x 3450), `meet_spread_print.jpg`, `cover_art_2625.jpg`.
The generated source is 1536 px wide over a 17.25 in spread (about 89 dpi), softer than the single-page books (about 120 dpi).
Order an author proof of the first spread book and look at sharpness before publishing.
PDF: `render_pdf.sh N`, then `fix_pdf_boxes.py N` (interior 32 pages, 621 x 810 pt; cover 1247.407 x 810 pt).
