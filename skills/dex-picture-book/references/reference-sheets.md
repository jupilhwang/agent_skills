# Reference sheets: one look for every picture

Pictures drift when each prompt describes things in new words. Fix it once, then reuse the same files and the same words.

## What exists

| Reference | File | Made when | Attached to |
|---|---|---|---|
| Characters (Dex, Finn, Pip) | `_assets/dex/characters_ref.png` | done (book 1) | every request |
| Art style example | `_assets/dex2/page_07.png` | done | every request |
| Props sheet | `_assets/dexN/props_sheet.png` | before any scene (item `props`) | every request after it |
| Places sheet | `_assets/dexN/places_sheet.png` | before any scene (item `places`) | every request after it |
| Previous approved spread | `_assets/dexN/spread_<k-1>.png` | automatic | the first request of each new chat |
| Time-of-day light | `bible.time` text in the story JSON | when writing the story | the prompt text |

## The bible (in `dexN_story.json`)

- `bible.props[]`: `{id, name, desc}` for every object that appears in more than one spread (a lantern, a map, a basket). `desc` is ONE fixed description, copied word for word into every prompt that uses the object. Draw each prop once on the props sheet (same size, plain cream background, no characters).
- `bible.places[]`: `{id, name, desc}` for every location (Dex's cave home, Willow Hill, the meadow, Whistle Rock). The places sheet is a grid of small establishing pictures, one per place, no characters.
- `bible.time{}`: the light and sky for `morning | day | evening | night`; use the same words for the same time of day in every spread. Plan a gentle color script: warm morning, bright day, golden evening, deep-blue night.
- Each spread names its `place`, `time` and `props`; the generator turns them into the prompt text.
- Keep at most 5 props and 6 places per book. A new design for a known prop or place is never allowed; change the sheet instead and regenerate the pictures that use it.

## Order of work

1. Write the story JSON including the bible.
2. Generate `props`, then `places` (items in `/tmp/dex_gen_cfg.json`), look at them, regenerate until they are simple and right (children's-book style, bold shapes, few details). Ask the user to approve the props sheet when a prop design is new.
3. Generate `meet`, `cover`, then spreads 1-12 with `chatgpt_spread_gen.js`. The script attaches characters + style + props + places + previous spread, rotates the chat every 4 pictures, retries a stalled item once.
4. Review (see spread-layout.md gates): characters on-model, props and places identical to the sheets, light matches `time`, text areas calm, fold band calm.

## Rules from earlier books

- Only Dex, Finn and Pip recur; other animals are unnamed extras (lesson 1). Extras and crowds are kept small and simple, otherwise the style gets busy (lesson 13).
- Props that were changed by the user stay as the user chose (book 4 lanterns: gold leaf star + red bow, blue fox-face lantern without a tail, white dandelion ball + yellow bow).
- When a prop is torn, lit or mended in the story, say so in the `scene`; the sheet shows the intact version.
