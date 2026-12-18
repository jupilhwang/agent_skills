---
name: "kdp-low-content-publishing"
description: "End-to-end workflow for making and publishing paperback books on Amazon KDP (Kindle Direct Publishing), especially low-content books such as log books, journals, trackers, planners and notebooks: niche research, interior and cover PDF generation, listing copy, KDP Bookshelf registration, pricing, AI disclosure, review, post-publish updates, A+ Content (From the Publisher), Look Inside, series and Author Central. Use whenever the user wants to publish a book on Amazon or KDP (아마존 책 출판, KDP 퍼블리시), create a new KDP book, register or update a title on kdp.amazon.com, or add A+ content."
---

# KDP Low-Content Paperback Workflow

Reply to the user in Korean.

## 0. Start of a new publishing job

- Work folder: `~/works/KDP_Books` (existing Paw & Page Press titles). For a new series, ask once whether to use the same folder or a new `~/works/KDP_<series>` folder; always read its `HANDOFF.md` first, or create one.
- Confirm in one question, with defaults: book type/niche, trim (default 6x9), page count (default 110), author name (default first `Paw & Page`, last `Press`), number of titles. Everything else follows the defaults below.
- Check account readiness on KDP (signed in, tax interview done, bank verified). If something is missing, tell the user; do not enter tax or bank data yourself.
- This skill covers paperbacks. For Kindle eBook or hardcover, reuse the copy/A+ steps but check KDP's file and pricing rules for that format first.
- Use write_todos for the steps below and work through them without waiting, stopping only at the approval points.

Detailed references (read the matching one before each phase):
- `references/registration-fields.md`: every KDP field (Details / Content / Pricing) with required flags and input rules, pre-publish checklist, what can change after publishing, and where each Amazon page item comes from (Product details, Read sample/Look Inside, From the Publisher, Author Central).
- `references/design-principles.md`: interior specs (bleed, gutter by page count, line weights), interior structure for the Look Inside sample, cover specs and design principles, and how to describe the interior in the description.
- `references/aplus-guide.md`: A+ modules and image sizes, 3-module layout, forbidden content, submit flow.

Hard rules:
- Never click Publish, Submit for approval, or change prices without the user's explicit OK in this conversation. Default for new titles is **Save as Draft**.
- KDP account ID, bank and tax data are sensitive: never copy them into files, messages or skills.
- Every book must have BOTH a title and a subtitle (user rule, 11/27). Never save a draft with an empty Subtitle field; the spec must have a non-empty `subtitle` for each book. Pattern that worked: short title (what it is) + subtitle (who/what it tracks + count), e.g. "Golf Round Log" / "Pocket Golf Scorebook and Stats Tracker for 30 Rounds". Title + subtitle under 200 characters, no keyword stuffing.
- Title and subtitle are locked after publishing. Publisher shows "Independently published" unless the user buys an ISBN.

## 1. Plan the book (one row per title)

Add the title to `KDP_remaining_titles_spec.json` (template: `references/spec-template.json`): slug, trim, pages, title, subtitle, story description, 7 keywords, 3 categories, prices, AI disclosure. Check bestsellers for the niche first (cover style, page types, title keywords).

## 2. Interior PDF

- Build pages as HTML, print with `page.pdf()` at exact page size. Bleed size = trim + 0.125 in width, + 0.25 in height (6x9 → 6.125 x 9.25 in; 4x6 → 4.125 x 6.25 in). Keep text 0.375 in inside trim, gutter margin larger on the binding side (alternate odd/even).
- Page count must be even, 24-828. Embed fonts (Pretendard, DM Serif Display, both OFL).
- Structure that worked: 4-6 guide pages up front (how to use, reference info, keepsake "Meet my ..." page), then the repeating record pages, then a few Notes. If you add pages later, remove Notes pages to keep the count (so the cover/spine stays valid) and renumber page footers.
- File name: `<slug>_<trim>_<pages>p.pdf`. Keep only current upload files in the work folder root. Before replacing a file, move the old one to `_archive/<date>_<slug>_<version>/` (see `_archive/README.md`); generator scripts go in `_src/`, source art in `_assets/`.

## 3. Cover PDF (single PDF: back + spine + front)

- Spine (B&W, white paper) = pages x 0.002252 in. Cover width = 0.125 + trim W + spine + trim W + 0.125; height = trim H + 0.25.
  - 6x9 110p: 12.498 x 9.25 in (899.856 x 666 pt). 4x6 90p: 8.453 x 6.25 in (608.616 x 450 pt).
- Spine text is not allowed under 80 pages; add it only at 100+ pages. Leave a 2 x 1.2 in empty box bottom-right of the back cover for the barcode. Back cover: short "What's inside" list matching the real interior.
- Art: vector SVG keeps AI disclosure "No". AI-generated images (more realistic) require AI disclosure = Images (see step 5); use at least 1024 px, aim for 300 dpi at print size. Reusable SVG pieces (gold gradient, check icons, paw pattern): `references/cover-svg-helpers.js`.
- Render PNG previews of the front cover and show the user before uploading. Offer 2-3 options when style is uncertain.

## 4. Listing copy

- Description: HTML (`<p> <b> <i> <ul> <li> <h4>`), story style: problem hook → what's inside (grouped bullets) → benefits → specs (trim, pages, paper, "one book per pet/person"). Keep under 4000 characters (aim 1,500-2,700). Avoid medical/guarantee claims; add "general information only" if there is health content.
- 7 keywords, long-tail phrases not repeating title words. 3 categories.
- Prices used: USD 9.99, GBP 7.99, EUR 9,99 (all EU), SEK 110,00 (lower SEK can drop royalty to 35%; check the royalty column shows 60%).

## 5. KDP registration (kdp.amazon.com → Bookshelf → + Create → Paperback)

1. Details: language English, title, subtitle (required, never blank), author, description (Source/HTML), "I own the copyright", keywords, categories, Low-content book = checked, Sexually explicit = No.
2. Content: use the free KDP ISBN (without an ISBN, low-content books get no Read sample / Look Inside and no Expanded Distribution, and an ISBN cannot be added later), Black & white interior + white paper, trim, Bleed = Yes, Matte, upload interior, "Upload a cover you already have". AI content: vector art → No; AI art → Images = "One or a few AI-generated images..." , tool "Aside AI image generator", Text/Translation = None. Click Launch Previewer, check every warning, Approve.
3. Pricing: all marketplaces, prices above. Then **Save as Draft** and stop for user approval.
- Weekly limits (all accounts, since Sep/Oct 2026): per format (paperback, eBook, hardcover counted separately) max 2 new titles created and max 2 new titles submitted for publication per week (drafts count when first submitted; updates to submitted titles don't count). Reset Sunday 00:00 UTC = 09:00 KST. Plan launches 2 per format per week; if blocked, schedule a routine after the reset.
- Review: up to 72 hours (low-content can take longer). Updates to a Live book keep the old version on sale until approved.

## 6. After the book is Live

- Confirm ASIN on Bookshelf and the Amazon page. Interior/cover/description updates: "Edit paperback content", re-upload, preview, Publish (with user OK).
- Look Inside / Read sample: automatic (~9-10 business days) only for books with an ISBN; no toggle. Books published without an ISBN never get it, so show the interior through A+ images.
- Search rank: backend keywords should add words not already in title/subtitle (shot record, binder, sitter, rabies, senior, gift...). Changing keywords = edit Details → Save and Continue x2 → Publish (update review, details locked meanwhile). Measure organic rank with fetch `https://www.amazon.com/s?k=<q>&i=stripbooks&page=N` (pages 1-7), before and ~1 week after:
  - Match `<div ... data-asin="X" ... data-component-type="s-search-result">` tags; skip tags with `AdHolder` and blocks containing `puis-sponsored-label` / `>Sponsored<`; count the rest cumulatively. Results per page vary by query, so compare the cumulative # as well as the page.
  - Seen (Cat, 3 days after the keyword update): new long-tail backend phrases ranked first ("cat medical history binder" p2, "kitten shot record" p4) while broad head terms moved up/down a page. Judge keyword changes on the long-tail phrases, not the head terms.
- Series: create once (Bookshelf → "..." → Create series, e.g. "Paw & Page Pet Health Records", Un-ordered), save as draft. Linking a book is locked while any update of that book is in review: wait until Bookshelf shows plain "Live" (no "Updates in review").
  - Link flow per book: `title-setup/paperback/<ID>/details` → Series "Add to series" → "Select series" → pick the series → "Main content" → "Confirm and continue" (shows "Your series updates have been submitted"; book number = link order, e.g. Dog 1, Cat 2) → Save and Continue (Details) → Save and Continue (Content) → check prices → Publish Your Paperback Book (user OK) → "Your paperback has been submitted".
  - Then open `series-setup/series/<seriesID>` → Submit updates → series status IN REVIEW with both books listed. Shows on Amazon within ~72 h.
  - Verify prices on the Pricing page without editing: read `input[name^=price-input]` values (USD 9.99, GBP 7.99, EUR 9,99 x7, SEK 110,00).
- A+ timing seen: submitted 11/26, visible on both product pages by 11/30. Check by fetching `/dp/<ASIN>` and looking for "From the Publisher" / `#aplus_feature_div`.
- About the author: Amazon Author Central (separate site), needs user-written bio.

## 7. A+ Content ("From the Publisher")

Images: 3 per book, 1940 x 1200 JPG (min 970 x 600): (1) cover + 4 key features, (2) guide pages mockup, (3) record pages mockup. Name `APLUS_<slug>_<n>_1940x1200.jpg`.

Flow: Marketing → A+ Content Manager → Create Basic A+ → content name → Add Module "Standard Image Header With Text" x3 → Save as draft → per module: Click to add image → Upload image (or pick from library) → alt text (< 100 chars) → Add → headline, image, sub-headline, body (~250-300 chars) → Save as draft → **Preview tab: scroll and confirm all 3 images and texts** → Next: Apply ASINs → search ASIN → check row → Apply content → Next: Review & submit → Submit for approval (user OK) → confirm "successfully submitted". Review up to 7 business days, then up to 24 h to show.

Editor pitfalls (seen repeatedly):
- Files for upload must be inside the session directory (copy to `<session>/tmp/upload/`).
- Each headline input appears twice to Playwright (hidden twin at the same position): fill `getByPlaceholder('Enter headline text').nth(i*2)` via click + Meta+A + type; body editors are `main [contenteditable=true]`. Snapshots of the editor can omit fields; trust locators/DOM checks instead.
- After Upload image, wait for the alt-text box ("Describe image for customers...") before typing; sometimes the Add Image dialog needs a second Add click. Verify with the count of "Click to add image" buttons.
- (11/30) A+ Content Manager is `https://kdp.amazon.com/aplus/content-manager` (`/en_US/marketing/aplus` is a 404). Clicking `<kat-button>` with Playwright `locator.click()` can hang the tab for good (every CDP call times out); click kat-buttons via `page.evaluate` / `locator.evaluate(b => setTimeout(() => b.click(), 0))`. Images now go through the Creative Assets library: Drag image here or click to select → Upload image (one file) → details (alt text; leave "AI-generated people" unchecked) → Add → cropper → Add. Fill all text and Save as draft before images. The editor hides placed images, so check order in the Preview tab (iframe `about:srcdoc` img alt/src); fix a wrong image by removing the module, adding a new one and moving it up. In Apply ASINs, focus the result row and press Space, then Apply content. A picture-book A+ (Dex 2) went to Approved the same day.
- The tab may reload or lose its CDP context ("Cannot find context"): open a fresh tab and restart from the saved draft. The same error happens on the paperback Content page after Save and Continue from Details (every time); fix: `listBrowserTabs()` → `attachBrowserTab(id)` → `snapshot(page,{interactive:true})` → click the "Save and Continue" ref (locator-by-role retries keep failing until you reattach). A draft submitted without filled modules fails with "content is empty"; never submit without the preview check.

## Approval points (ask the user, one message, with screenshots)

1. Cover direction (2-3 preview options) before final PDFs.
2. Final listing (title, subtitle, description, keywords, prices) before Save as Draft, since title/subtitle lock after publishing.
3. Publish the draft.
4. Submit A+ content.

## 8. Close out

Update `HANDOFF.md` (status table, IDs/ASINs, decisions, next steps), list scheduled routines and their IDs, and show the user proof screenshots (preview or Bookshelf).
