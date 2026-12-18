// Dex picture-book scene generator (ChatGPT web via ego-browser).
// Run:  ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/chatgpt_scene_gen.js
// Config: /tmp/dex_gen_cfg.json  {"book":4,"items":["cover",1,2,...], "force":[]}   (force = items to overwrite)
// Reads  <KDP>/_src/dex{book}_story.json (scenes[], cover_scene). Writes <KDP>/_assets/dex{book}/page_NN.png | cover_art.png
// Protocol learned on book 3 (see references/lessons.md):
//  - ChatGPT stalls after ~6 images in one chat  -> open a NEW chat every PER_CHAT images and re-attach the references.
//  - A stalled item is retried once in a fresh chat; a second failure stops the run (report, do not loop).
//  - Done-detection uses the SET of blob srcs (the DOM virtualizes old messages, counts are unreliable).
//  - Existing output files are skipped unless listed in "force". The run is resumable: just run it again.
const fs = await import("node:fs");
const cfg = JSON.parse(fs.readFileSync("/tmp/dex_gen_cfg.json", "utf8"));
const R = "/Users/jupil.hwang/works/KDP_Books/";
const PER_CHAT = cfg.per_chat || 5;
const WAIT_MS = cfg.wait_ms || 360000;
const story = JSON.parse(fs.readFileSync(R + `_src/dex${cfg.book}_story.json`, "utf8"));
const outDir = R + `_assets/dex${cfg.book}/`;
const STYLE = "Soft colored-pencil and watercolor children's picture-book illustration on warm cream paper, visible pencil texture, gentle pastel palette, round friendly shapes, big round brown eyes, exactly the same look as the attached style-reference images. Square 1:1 composition. No text, letters, numbers or signs anywhere in the picture.";
const CH = "Characters, keep identical to the attached character images: Dex = small round green dragon with two cream horns, yellow belly, small yellow-green wings, big brown eyes (his fire is only a small, gentle flame or puff); Finn = orange fox with a blue knitted scarf; Pip = small gray bunny with long pink-inside ears and a red shoulder bag. Use ONLY these three recurring characters; any other animal is an unnamed background extra.";
const REFS = [R + "_assets/dex/characters_ref.png", R + "_assets/dex2/page_07.png"];
const PROPS = R + `_assets/dex${cfg.book}/props_sheet.png`;
const LOG = "/tmp/dex_gen_progress.log";
const log = (m) => fs.appendFileSync(LOG, `${new Date().toISOString()} book${cfg.book} ${m}\n`);

const task = await taskSpace(`Dex book ${cfg.book} scene gen`);
const page = task.page("p1");
const sleep = (ms) => page.waitForTimeout(ms);
// Only ChatGPT's generated images (alt "Generated image ...") count; uploaded reference images must not.
const imgs = () => page.evaluate(() => [...document.querySelectorAll('main img[alt^="Generated image"]')].filter(i => i.naturalWidth > 1000).map(i => i.src));
const busy = () => page.evaluate(() => !!document.querySelector('button[aria-label="Stop streaming"], button[data-testid="stop-button"]'));

async function send(text, files) {
  if (files) {
    await page.click("css:button[aria-label='Add files and more']");
    await sleep(1200);
    const s = await page.snapshot();
    const ref = s.match(/button \[ref=(\d+), loc=role:button\[name="Add photos & files/)[1];
    const ch = page.waitForFileChooser({ timeout: 15000 });
    await page.click("@" + ref);
    await (await ch).setFiles(files);
    await sleep(4000);
  }
  await page.click("css:[contenteditable=true]");
  await page.keyboard.press("ControlOrMeta+A");
  await page.keyboard.press("Backspace");
  await page.keyboard.insertText(text);
  await sleep(600);
  await page.keyboard.press("Enter");
}
async function waitNew(prev) {
  const t0 = Date.now();
  while (Date.now() - t0 < WAIT_MS) {
    await sleep(4000);
    const fresh = (await imgs()).filter(s => !prev.has(s));
    if (fresh.length && !(await busy())) {
      await sleep(5000);
      const done = (await imgs()).filter(s => !prev.has(s));
      if (done.length && (await page.evaluate((src) => { const i = [...document.querySelectorAll('main img[alt^="Generated image"]')].find(x => x.src === src); return !!i && i.naturalWidth >= 1200; }, done[done.length - 1]))) return done;
    }
  }
  return null;
}
const pngWidth = (p) => { const b = fs.readFileSync(p); return b.readUInt32BE(16); };
const { createHash } = await import("node:crypto");
const fileHash = (p) => createHash("md5").update(fs.readFileSync(p)).digest("hex");
const nameOf = (item) => item === "props" ? "props_sheet.png" : item === "cover" ? "cover_art.png" : `page_${String(item).padStart(2, "0")}.png`;
const sceneOf = (item) => item === "props" ? story.props_scene : item === "cover" ? story.cover_scene : story.scenes[item - 1];
const labelOf = (item) => item === "props" ? "the LANTERN PROP REFERENCE SHEET" : item === "cover" ? "the FRONT COVER illustration" : `story illustration number ${item} of 24`;
const LANTERN = story.lantern_rule ? " " + story.lantern_rule : "";

let sinceNewChat = PER_CHAT; // force a new chat at the first item
const results = [];
async function openChat() { await page.goto("https://chatgpt.com/", { timeout: 60000 }); await sleep(3000); sinceNewChat = 0; }

async function generate(item, fresh) {
  if (fresh) await openChat();
  const prev = new Set(await imgs());
  const scene = sceneOf(item);
  const first = sinceNewChat === 0;
  const useProps = item !== "props" && fs.existsSync(PROPS);
  const refFiles = [...REFS, ...(useProps ? [PROPS] : [])];
  const propNote = useProps ? " The third image is the LANTERN PROP SHEET: the three lanterns must look exactly like it in every picture." : "";
  const text = first
    ? `I am making a children's picture book. Use the attached images as references: the first is the character sheet of Dex, Finn and Pip, the second is an example page showing the exact art style.${propNote} I will ask for several illustrations one after another; every image must match this art style and these characters exactly. ${STYLE} ${CH}${LANTERN}\n\nNow draw ${labelOf(item)}: ${scene}`
    : `Next: draw ${labelOf(item)}, in the exact same light colored-pencil art style as the reference pages and the cover (soft pastel palette, light cream paper, not heavy or dark), with the same characters.${propNote} Dex always keeps his round sweet face and big round brown eyes, even when grumpy or sad.${LANTERN} ${scene} Square 1:1, no text, letters or signs.`;
  await send(text, first ? refFiles : null);
  const list = await waitNew(prev);
  if (!list) return false;
  const out = outDir + nameOf(item);
  const r = await page.fetch(list[list.length - 1], { saveAs: out });
  if (!r.ok || pngWidth(out) < 1200) { fs.rmSync(out, { force: true }); return false; }
  const h = fileHash(out);
  const dup = fs.readdirSync(outDir).filter(f => f.endsWith(".png") && f !== nameOf(item)).some(f => fileHash(outDir + f) === h);
  if (dup) { fs.rmSync(out, { force: true }); log(`item ${item} duplicate of an existing image, rejected`); return false; }
  sinceNewChat++;
  return true;
}

for (const item of cfg.items) {
  const out = outDir + nameOf(item);
  if (fs.existsSync(out) && !(cfg.force || []).includes(item)) { results.push([item, "skip-exists"]); continue; }
  let ok = await generate(item, sinceNewChat >= PER_CHAT);
  if (!ok) { log(`item ${item} stalled, retry in fresh chat`); ok = await generate(item, true); }
  results.push([item, ok ? "ok" : "FAILED"]);
  log(`item ${item} ${ok ? "ok" : "FAILED"}`);
  if (!ok) break;
}
console.log(JSON.stringify({ book: cfg.book, results }));
await task.finish({ keep: [] });
