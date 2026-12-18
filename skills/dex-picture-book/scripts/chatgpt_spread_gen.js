// Dex picture-book SPREAD generator (ChatGPT web via ego-browser). One wide 3:2 picture per double-page spread.
// Run:  ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/chatgpt_spread_gen.js
// Config /tmp/dex_gen_cfg.json: {"book":5,"items":["props","places","meet","cover",1,2,...,12],"force":[]}
//   items: "props" (props_sheet.png) | "places" (places_sheet.png) | "meet" (meet_spread.png) | "cover" (cover_art.png) | 1..12 (spread_NN.png)
// Reads  <KDP>/_src/dex{book}_story.json  (layout "spread": bible{props,places,time}, spreads[], meet, cover_scene, props_scene, places_scene)
// Every request attaches: characters_ref + style example + props_sheet + places_sheet (when they exist) + the previous approved spread.
// Same protocol as chatgpt_scene_gen.js (lessons 3,4,11,12): new chat every PER_CHAT images, one retry in a fresh chat,
// done-detection by the set of generated-image srcs, duplicates rejected, resumable (existing files skipped unless in "force").
const fs = await import("node:fs");
const cfg = JSON.parse(fs.readFileSync("/tmp/dex_gen_cfg.json", "utf8"));
const R = "/Users/jupil.hwang/works/KDP_Books/";
const PER_CHAT = cfg.per_chat || 4;
const WAIT_MS = cfg.wait_ms || 420000;
const story = JSON.parse(fs.readFileSync(R + `_src/dex${cfg.book}_story.json`, "utf8"));
if (story.layout !== "spread") throw new Error('story JSON needs "layout": "spread"');
const outDir = R + `_assets/dex${cfg.book}/`;
const bible = story.bible || { props: [], places: [], time: {} };
const STYLE = "Soft colored-pencil and watercolor children's picture-book illustration on warm cream paper, visible pencil texture, gentle pastel palette (light, not dark or heavy), round friendly shapes, big round brown eyes, exactly the same look as the attached style-reference images. No text, letters, numbers or signs anywhere in the picture.";
const CH = "Characters, keep identical to the attached character image: Dex = small round green dragon with two cream horns, yellow belly, small yellow-green wings, big round brown eyes, always a round sweet face even when grumpy or sad (his fire is only a small, gentle flame or puff); Finn = orange fox with a blue knitted scarf; Pip = small gray bunny with long pink-inside ears and a red shoulder bag. Use ONLY these three recurring characters; any other animal is an unnamed background extra.";
const WIDE = "Format: ONE WIDE PANORAMIC 3:2 LANDSCAPE picture for a double-page spread (it will be split in the middle). The vertical center band (the middle 16% of the width) must be calm background only: no faces, no character bodies, no key objects, because it becomes the book's fold. Keep the main action in the left and right thirds.";
const ZONES = { "top-outer": "the upper outer corner", "top-inner": "the upper area next to the center", "bottom-outer": "the lower outer corner", "bottom-inner": "the lower area next to the center", "mid-outer": "the middle of the outer edge" };
const FILES = {
  chars: R + "_assets/dex/characters_ref.png",
  style: R + "_assets/dex2/page_07.png",
  props: outDir + "props_sheet.png",
  places: outDir + "places_sheet.png",
};
const LOG = "/tmp/dex_gen_progress.log";
const log = (m) => fs.appendFileSync(LOG, `${new Date().toISOString()} book${cfg.book} spread-gen ${m}\n`);

const task = await taskSpace(`Dex book ${cfg.book} spread gen`);
const page = task.page("p1");
const sleep = (ms) => page.waitForTimeout(ms);
const GEN = 'main img[alt^="Generated image"]';
const imgs = () => page.evaluate((s) => [...document.querySelectorAll(s)].filter(i => i.naturalWidth > 1000).map(i => i.src), GEN);
const busy = () => page.evaluate(() => !!document.querySelector('button[aria-label="Stop streaming"], button[data-testid="stop-button"]'));

async function send(text, files) {
  if (files && files.length) {
    await page.click("css:button[aria-label='Add files and more']");
    await sleep(1200);
    const s = await page.snapshot();
    const ref = s.match(/button \[ref=(\d+), loc=role:button\[name="Add photos & files/)[1];
    const ch = page.waitForFileChooser({ timeout: 15000 });
    await page.click("@" + ref);
    await (await ch).setFiles(files);
    await sleep(5000);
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
      const last = done[done.length - 1];
      if (last && await page.evaluate((a) => { const i = [...document.querySelectorAll(a.s)].find(x => x.src === a.src); return !!i && i.naturalWidth >= 1200; }, { s: GEN, src: last })) return done;
    }
  }
  return null;
}
const dims = (p) => { const b = fs.readFileSync(p); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
const { createHash } = await import("node:crypto");
const hash = (p) => createHash("md5").update(fs.readFileSync(p)).digest("hex");

const nameOf = (it) => it === "props" ? "props_sheet.png" : it === "places" ? "places_sheet.png" : it === "meet" ? "meet_spread.png" : it === "cover" ? "cover_art.png" : `spread_${String(it).padStart(2, "0")}.png`;
const wide = (it) => typeof it === "number" || it === "meet" || it === "places";   // 3:2 landscape items (spreads, meet, places)
const sheet = (it) => it === "props";                                               // any ratio, width >= 1200 (the model returns 3:2 or 1:1)
const find = (arr, id) => (arr || []).find(x => x.id === id);

function sceneText(it) {
  if (it === "props") return `${story.props_scene}`;
  if (it === "places") return `${story.places_scene}`;
  if (it === "meet") return `${story.meet.scene}`;
  if (it === "cover") return `${story.cover_scene}`;
  const s = story.spreads[it - 1];
  const place = find(bible.places, s.place);
  const props = (s.props || []).map(id => find(bible.props, id)).filter(Boolean);
  const time = (bible.time || {})[s.time];
  let zl = s.left && s.left.text ? `Left page text area: ${ZONES[s.left.zone] || "upper outer corner"} (calm sky or ground, no details). ` : "";
  let zr = s.right && s.right.text ? `Right page text area: ${ZONES[s.right.zone] || "upper outer corner"} (calm sky or ground, no details). ` : "";
  if (s.text) {      // one text block per spread: keep BOTH upper outer corners open so the layout tool can pick the calmer page
    zl = "Text will go on ONE of the two pages: keep the upper area of BOTH pages open and calm (plain sky or plain ground, no details). ";
    zr = "";
  }
  return [
    place ? `Place (match the attached places sheet exactly): ${place.name}, ${place.desc}.` : "",
    time ? `Time and light: ${s.time}, ${time}.` : "",
    props.length ? `Props (match the attached props sheet exactly): ${props.map(p => `${p.name}: ${p.desc}`).join("; ")}.` : "",
    `Scene: ${s.scene}`,
    `Leave calm, simple areas for the story text overlay. ${zl}${zr}`,
  ].filter(Boolean).join(" ");
}
const labelOf = (it) => it === "props" ? "the PROP REFERENCE SHEET (each recurring object drawn once, same size, side by side, plain cream background, no characters)"
  : it === "places" ? "the PLACES REFERENCE SHEET (a grid of small landscape establishing pictures of the story's places, one per place, same style, no characters, thin cream gaps between them)"
  : it === "meet" ? "the MEET THE FRIENDS wide picture"
  : it === "cover" ? "the FRONT COVER illustration (square 1:1)"
  : `story spread number ${it} of 12`;

let since = PER_CHAT;
async function openChat() { await page.goto("https://chatgpt.com/", { timeout: 60000 }); await sleep(3000); since = 0; }

function refFiles(it) {
  const f = [FILES.chars, FILES.style];
  if (it !== "props" && fs.existsSync(FILES.props)) f.push(FILES.props);
  if (it !== "places" && it !== "props" && fs.existsSync(FILES.places)) f.push(FILES.places);
  if (typeof it === "number" && it > 1) { const prev = outDir + nameOf(it - 1); if (fs.existsSync(prev)) f.push(prev); }
  return f;
}
function refNote(files) {
  const names = ["the character sheet", "an example page showing the exact art style"];
  if (files.some(x => x === FILES.props)) names.push("the PROPS SHEET (every recurring object must look exactly like it)");
  if (files.some(x => x === FILES.places)) names.push("the PLACES SHEET (every location must look like it)");
  if (files.length > names.length) names.push("the PREVIOUS spread (keep the same light, colors and place details for continuity)");
  return names.map((n, i) => `image ${i + 1} is ${n}`).join("; ");
}

async function generate(it, fresh) {
  if (fresh) await openChat();
  const prev = new Set(await imgs());
  const first = since === 0;
  const files = refFiles(it);
  const fmt = it === "cover" ? "Square 1:1." : WIDE;
  const text = first
    ? `I am making a children's picture book. Attached images: ${refNote(files)}. Every image must match this art style, these characters, objects and places exactly. ${STYLE} ${CH}\n\n${fmt}\n\nNow draw ${labelOf(it)}: ${sceneText(it)}`
    : `Next: draw ${labelOf(it)}, in the exact same light colored-pencil art style, with the same characters, objects and places as the attached references of this chat. ${fmt} ${sceneText(it)} No text, letters or signs.`;
  await send(text, first ? files : null);
  const list = await waitNew(prev);
  if (!list) return false;
  const out = outDir + nameOf(it);
  const r = await page.fetch(list[list.length - 1], { saveAs: out });
  const [w, h] = r.ok ? dims(out) : [0, 0];
  const okSize = wide(it) ? (w >= 1400 && w / h >= 1.3) : sheet(it) ? (w >= 1200) : (w >= 1200 && Math.abs(w / h - 1) < 0.1);
  if (!r.ok || !okSize) { fs.rmSync(out, { force: true }); log(`${it} bad size ${w}x${h}`); return false; }
  const hh = hash(out);
  if (fs.readdirSync(outDir).filter(f => f.endsWith(".png") && f !== nameOf(it)).some(f => hash(outDir + f) === hh)) { fs.rmSync(out, { force: true }); log(`${it} duplicate rejected`); return false; }
  since++;
  return true;
}

fs.mkdirSync(outDir, { recursive: true });
const results = [];
for (const it of cfg.items) {
  const out = outDir + nameOf(it);
  if (fs.existsSync(out) && !(cfg.force || []).includes(it)) { results.push([it, "skip-exists"]); continue; }
  let ok = await generate(it, since >= PER_CHAT);
  if (!ok) { log(`${it} stalled or rejected, retry in fresh chat`); ok = await generate(it, true); }
  results.push([it, ok ? "ok" : "FAILED"]);
  log(`${it} ${ok ? "ok" : "FAILED"}`);
  if (!ok) break;
}
console.log(JSON.stringify({ book: cfg.book, results }));
await task.finish({ keep: [] });
