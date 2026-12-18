---
name: dex-picture-book
description: "Make and publish the next book of the 'Dex the Little Dragon' picture-book series (Mossy Hollow Books, KDP paperback, 8.5x11, 32 pages, 3-6 years). Use when asked for a new Dex story, Dex book 3/4/5/6, more Dex illustrations, a double-page spread picture with story text over it, character/prop/place reference sheets, Dex interior or cover PDF, or Dex A+ content / series / KDP registration. Fixes the story format, the 3 recurring characters, the art style, reference sheets, the full-bleed spread layout with text on calm areas, the ChatGPT image protocol, the build commands, KDP A+ steps and the QA gates so every book matches books 1-2."
---

# Dex the Little Dragon: series pattern

Reply to the user in Korean. Work folder: `/Users/jupil.hwang/works/KDP_Books`. Read its `HANDOFF.md` first.
KDP registration, A+ and series steps live in the `kdp-low-content-publishing` skill (A+ guide) and in "Publish" below.

## 0. Canon (never change without the user's explicit OK)

- Series title "Dex the Little Dragon", ordered. Imprint/author: Mossy Hollow Books (KDP first "Mossy Hollow", last "Books"). Title and subtitle both required, locked after publishing.
- Books: 1 Fallen Star, 2 Learns to Fly (both Live). 3 "and the Grumpy Day", 4 "and the Lantern Night" (in production).
- **Recurring characters: only Dex, Finn, Pip.** No new named characters (user decision 12/11, after Momo was dropped). Other animals are unnamed background extras. Places: Willow Hill, Whistle Rock, Wishing Star. Dex's fire is a tiny, safe spark or puff.
  - Dex: small round green dragon, two cream horns, yellow belly, small yellow-green wings, big round brown eyes.
  - Finn: orange fox, blue knitted scarf. Pip: small gray bunny, long pink-inside ears, red shoulder bag.
- Art style: soft colored-pencil + watercolor on warm cream paper, pastel palette, round shapes, big round brown eyes (reference `_assets/dex/characters_ref.png` and `_assets/dex2/page_07.png`). Dex keeps his round sweet face even when grumpy or sad. No text, letters or signs in pictures.
- Format: 8.5 x 11 in portrait, premium color, 32 pages: 1 title, 2 copyright+dedication, 3 belongs-to, 4 meet the friends, 5-28 story (24 pictures + text band), 29 talk about it, 30 draw, 31 The End, 32 favorite part. Story 24 lines (about 480-590 words, each line max about 190 characters, sound words in `<span class="snd">`).
- Story pattern: gentle problem, friends help, small-spark callback to the Wishing Star, calm ending under the star. Age 3-6, read-aloud, one value per book (practice, big feelings, sharing, ...).

## Layout choice

- **Spread layout (default for new books, book 5 and later; user decision 12/12):** each open double page shows ONE wide picture over both pages (full bleed, no text band). The story text sits on the picture in calm areas and must never hide a face or an important object. Everything about it: `references/spread-layout.md`. Reference sheets (characters, props, places) keep every picture consistent: `references/reference-sheets.md`. Pipeline: section 2B.
- **Single-page layout (books 1-4, already built):** square picture on top + cream text band below, 24 pictures. Pipeline: section 2 and section 1. Do not rebuild books 1-4 in the spread layout without the user's explicit OK.
- The 12/13 draft registration of books 3 and 4 uses the single-page files.

## 1. Files for book N, single-page layout (all names fixed)

| What | Path |
|---|---|
| Story, scenes, cover scene, texts | `_src/dexN_story.json` (copy keys from `dex3_story.json`; 24 `story`, 24 `scenes`) |
| Builder (interior+cover HTML, PROMPTS.md) | `python3 _src/dex_series_gen.py N` |
| Art | `_assets/dexN/cover_art.png`, `page_01..24.png` (1254px), then `*_2625.jpg` |
| PDFs (KDP root) | `<slug>_8.5x11_32p.pdf`, `<slug>_COVER_8.5x11_32p.pdf` |
| Spec entry | `KDP_remaining_titles_spec.json` -> `books.dexN` (copy `books.dex2`) |

## 2. Pipeline (stop at each gate; report evidence, not claims)

1. **Story gate.** Write `dexN_story.json`. Run the builder. Check: 24 story lines, 24 scenes, max line length, only Dex/Finn/Pip named (`rg -i "momo|mouse"` style check for any stray name).
2. **Images.** Start with a `props` item when the story has shared objects (book 4 lanterns, `props_scene` + `lantern_rule` in the story JSON); the script attaches `props_sheet.png` to every scene after it. Confirm ChatGPT is logged in and note the account (workspace account = user's employer: ask once per book, user approved it on 12/11 for books 3-4). Write `/tmp/dex_gen_cfg.json` = `{"book":N,"items":["cover",1,...,24]}`, then run in the background:
   `ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/chatgpt_scene_gen.js` (use `run_in_background`, timeout 3000000). It rotates to a new chat every 5 images, retries a stalled item once, skips existing files, and logs to `/tmp/dex_gen_progress.log`. Details and why: `references/lessons.md`.
   If it stops with FAILED, report the item number and stop; do not loop. Re-running resumes.
3. **Image gate (visual).** Build contact sheets (6 images per sheet, PIL) and look at every image (cover + 24). Also compare the batch style with `_assets/dex2/page_07.png` (see lessons 13). Reject and regenerate (`"force":[n]`) when: Dex's face is sharp, angled or off-model; colors heavy or dark compared with `_assets/dex2/page_07.png`; a character is missing or wrong; any text appears; the scene does not match `scenes[n]`; a fire/smoke is large or scary. Report the count approved, e.g. "approved 24/24, regenerated: 1, 9".
4. **Print assets.** `python3 ~/.agents/skills/dex-picture-book/scripts/upscale.py N` (1254 -> 2625 JPG, Lanczos + sharpen).
5. **Build + PDF.** `python3 _src/dex_series_gen.py N` then `~/.agents/skills/dex-picture-book/scripts/render_pdf.sh N`. Chrome rounds page size (621.12 / 1248 pt), so run `scripts/fix_pdf_boxes.py` with pypdf from a venv (`python3 -m venv /tmp/pyvenv && /tmp/pyvenv/bin/pip install -q pypdf`) to set MediaBox exactly: interior 621 x 810 pt, cover 1247.407 x 810 pt (same as books 1-2). Gate: interior 32 pages, cover 1 page, sizes exact. Open the PDFs/PNG previews: no text overflow in the cream band (4 lines max), no single-word last lines, cover title not covered by art (top 25% of cover art is empty sky).
6. **Spec + HANDOFF.** Add `books.dexN` to the spec (copy dex2; update slug, title, subtitle, description, 7 keywords, categories, `story_words`, `assets`, aplus 4 modules + `APLUS_dexN_1..4_1940x1200.jpg`). Update `HANDOFF.md`.
7. **Publish** (only with the user's explicit OK in the conversation): see section 3.

## 2B. Pipeline, spread layout (stop at each gate; report evidence)

Scripts are in `~/.agents/skills/dex-picture-book/scripts/`; details and geometry in `references/spread-layout.md`.
1. **Story gate.** Copy `references/dex_spread_story_template.json` to `_src/dexN_story.json`. Fill the bible (props, places, time), 12 spreads x ONE text block each (up to about 170 characters, two or three short sentences, one value per book), `scene` text that says where the characters stand and where the empty area is, cover and meet scenes. Only Dex, Finn, Pip recur.
2. **Reference sheets.** `/tmp/dex_gen_cfg.json` = `{"book":N,"items":["props","places"]}`, run `chatgpt_spread_gen.js` (background, long timeout). Look at both sheets; regenerate with `"force"` until the props are simple, bold, child-friendly and the places look like the story. Ask the user to approve any new prop design.
3. **Pictures.** items `["meet","cover",1,2,...,12]` with the same script. It attaches characters + style + props + places + the previous spread, makes a new chat every 4 pictures, retries a stalled item once, resumes when run again.
4. **Picture gate.** `auto_place_text.py N` (every block must be OK; add `--write` to store the calm zone). A WARN means regenerate that spread (`"force":[k]`) with a larger empty area or shorten the text. Look at every picture: characters on-model, props and places match the sheets, light matches `time`, fold band empty.
5. **Print assets.** `upscale_spread.py N`.
6. **Build + overlay gate.** `dex_spread_gen.py N`, `check_spread_layout.js` (`violations` must be empty), `preview_spreads.py N` and open `/tmp/dexN_spreads_1..3.jpg`: the text must not cover any face, hand, prop or action.
7. **PDF.** `render_pdf.sh N`, then `/tmp/pyvenv/bin/python fix_pdf_boxes.py N` (venv with pypdf, see section 2 step 5). Interior 32 pages 621 x 810, cover 1 page 1247.407 x 810.
8. **Spec + HANDOFF + A+ images.** Spec entry as in section 2 step 6 (AI disclosure: text Claude, images ChatGPT). A+ images and texts: `references/aplus.md`.
9. **Publish:** section 3.

## 3. Publish rules (KDP)

- Weekly limit per format: 2 new titles created + 2 submitted; resets Sunday 09:00 KST. Check `HANDOFF.md` section 3 for the week's slot before creating. Save as Draft first; Publish and prices only with explicit OK.
- Fields copy book 2: USD 11.99, other marketplaces auto with 60% royalty each, premium color, white paper, glossy cover, ISBN free KDP ISBN, AI disclosure text and images "Entire work, minimal or no editing", reading age 3-6, 7 keywords, 3 categories (Dragons/Mythical; Friendship or Self-Esteem; Foxes). Previewer must show 0 issues.
- After Live (about 1 day): record ASIN, then A+ (images, spec text, `scripts/kdp_aplus.js` create + apply ASIN, submit only with the user's yes, update of an existing A+): everything in `references/aplus.md`. Then series: bookshelf > "Add to series" > Select series > "dex the little dragon" > Main content > Confirm and continue. Book number follows the order you add (add books in story order).
- Bookshelf shows the series title in lower case; this is display only.

## 4. Never

- Add a new named recurring character, change the art style, or change locked metadata without the user's OK.
- Put story text over a face, hand, prop or the story action; judge "calm area" by the measurement AND by looking at the overlay preview.
- Give a recurring prop or place a new design in a later picture; fix the sheet and regenerate instead.
- Judge images by file count; count is not quality (gate 3 needs eyes).
- Keep retrying a stalled generation in the same chat (see lessons).
- Start a local web server to render; assets use `file://` URLs.
