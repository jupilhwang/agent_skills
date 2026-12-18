# KDP A+ Content for Dex books (create, apply, update)

Needs the book to be Live (ASIN exists; usually about 1 day after publish). Four "Standard Image Header With Text" modules per book.
A+ reaches the product page 1 day after approval (review up to 7 business days). General rules: `kdp-low-content-publishing/references/aplus-guide.md`.

## 1. Content in the spec (`KDP_remaining_titles_spec.json` -> `books.dexN.aplus`)

```
{"content_name": "Dex the Little Dragon and the ... A+ v1",
 "images": ["APLUS_dexN_1_1940x1200.jpg", ... 4 files in the folder root],
 "modules": [{"headline": "<=150 chars, same words as in the picture", "sub": "<=150 chars",
              "body": "about 200-300 chars, plain text, no price, no review quotes, no 'new' or 'free'",
              "alt": "<=100 chars, what the picture shows"} x4]}
```
Module order: 1 cover + 4 reasons, 2-4 story highlights (one per act). Do not repeat the main description word for word.

## 2. The 4 images (1940 x 1200 JPG)

Add `aplus_art` (4 items, see the template) to the story JSON, build the interior first, then:
`python3 ~/.agents/skills/dex-picture-book/scripts/make_aplus_images.py N` (add `--out /tmp/x` to preview without touching the folder root).
Item kinds: `cover` (headline + 4 checks + front cover), `pages` (two single pages, books 1-4 layout), `spread` (one story spread, spread layout).
It refuses forbidden words (free, bestseller, #1, $, % off, new!). Look at all four before upload: text readable at thumbnail size, no cut-off page, the headline matches `modules[i].headline`.
Name files `APLUS_dexN_<n>_1940x1200.jpg` (folder root).

## 3. Create and apply (verified 12/2 and 12/11 2026)

`echo '{"book":N,"asin":"B0...","submit":false}' > /tmp/dex_aplus_cfg.json && ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/kdp_aplus.js`
(run in the background with a long timeout, or foreground about 5 minutes). It: creates Basic A+, 4 modules, fills text, saves a draft, uploads and crops 4 images (alt text typed, Tab, Add, Add), checks the Preview iframe (4 distinct images, alt text in order), applies the ASIN, opens "Review & submit", and stops there (`submit:false`).
Then show the user the result (preview screenshot) and ask. **Only with the user's explicit yes in this conversation** run `{"book":N,"asin":"B0...","mode":"submit_only","submit":true}`: it opens the saved draft by content name, goes to "Review & submit", presses "Submit for approval" and confirms the dialog (button inside the dialog, found by snapshot ref). The page then shows "successfully submitted for approval" and Status "Submitted". (`submit_only` is not yet run end to end; on 12/2 and 12/11 the same last steps were done in the same session as the build. Check each step with a snapshot.)
If the permission classifier blocks the final click, stop and tell the user; do not work around it.

## 4. Update an existing A+ (changed text, images or ASINs)

Status of this procedure: NOT yet run on KDP. Do it step by step with snapshots, and tell the user it is the first run.
1. Content Manager list > open the content by its name. Approved content is read-only at first; look for "Edit" (the page shows breadcrumb "Edit"), which opens a new revision.
2. Change the text or replace a module image (open the image, "Remove", add the new one as in section 3, fix alt text). Save as draft.
3. Preview tab check again (distinct images, order, alt).
4. "Next: Apply ASINs" (ASIN stays applied; check "Applied ASINs (1)"), "Next: Review & submit", "Submit for approval" (explicit yes first).
5. The old version stays live until the new one is approved (review up to 7 business days).
Record in `HANDOFF.md`: content name, ASIN, status, date.

## 5. Series cross-sell (optional)

Each book's A+ may end with a Standard Comparison Chart of the series books (own ASINs only). Add it after at least two books of the series are Live.

## Lessons

- `kat-button` clicks: `page.evaluate` + `setTimeout(click)`; plain buttons by snapshot ref. Never fixed x,y (lesson 6).
- The editor hides placed images; verify order in the Preview iframe (`about:srcdoc`).
- Alt text must be typed and followed by Tab or the dialog's "Add" stays disabled.
- Apply ASIN: search the ASIN, click the result, focus the row checkbox, press Space, "Apply content".
