// KDP A+ Content for a Dex book: create, fill, upload images, apply ASIN, (optionally) submit. ego-browser, no fixed coordinates.
// Run:  ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/kdp_aplus.js
// Config /tmp/dex_aplus_cfg.json: {"book":4, "asin":"B0XXXXXXXX", "submit":false}
//   Reads KDP_Books/KDP_remaining_titles_spec.json -> books.dex<book>.aplus = {content_name, images:[4 file names in the folder root], modules:[{headline,sub,body,alt} x4]}
//   submit=false (default): stops on the "Review & submit" page. submit=true ONLY after the user said yes in this conversation.
//   mode "submit_only" (UNTESTED): skips the build, opens the existing draft by content_name, goes Next > Next, and submits when "submit":true.
// Verified live on 12/2 (Dex 1) and 12/11 (Reading Log) 2026. Flow = kdp-low-content-publishing/references/aplus-guide.md.
// Rules learned: kat-buttons are clicked with page.evaluate + setTimeout(click); plain buttons by snapshot ref; the "Add" button of the
// image dialogs is found by role in the snapshot (never x,y); alt text must be typed then Tab so KDP enables "Add".
const fs = await import("node:fs");
const cfg = JSON.parse(fs.readFileSync("/tmp/dex_aplus_cfg.json", "utf8"));
const R = "/Users/jupil.hwang/works/KDP_Books/";
const spec = JSON.parse(fs.readFileSync(R + "KDP_remaining_titles_spec.json", "utf8")).books[`dex${cfg.book}`];
const ap = spec.aplus;
if (!ap || ap.modules.length !== 4 || ap.images.length !== 4) throw new Error("spec aplus needs content_name, 4 images, 4 modules");
for (const f of ap.images) if (!fs.existsSync(R + f)) throw new Error("missing image " + f);
const BAD = /(\bfree\b|bestseller|#1|\$\d|% off|\bnew!)/i;
for (const m of ap.modules) if (BAD.test(JSON.stringify(m))) throw new Error("A+ text has a forbidden word: " + JSON.stringify(m));

const task = await taskSpace(`Dex book ${cfg.book} A+`);
const page = task.page("p1");
const sleep = (ms) => page.waitForTimeout(ms);
const snap = () => page.snapshot({ scope: "full_page" });
const refOf = async (re) => { const m = (await snap()).match(re); if (!m) throw new Error("not found: " + re); return m[1]; };
const clickKat = async (src) => { await page.evaluate((s) => { const r = new RegExp(s); const b = [...document.querySelectorAll("button,kat-button")].find(e => r.test((e.getAttribute("label") || e.getAttribute("aria-label") || "") + e.textContent)); if (!b) throw new Error("no button " + s); setTimeout(() => b.click(), 0); }, src); };
const say = (m) => console.log(m);

if (cfg.mode !== "submit_only") {
// 1. new Basic A+ content
await page.goto("https://kdp.amazon.com/aplus/content-manager", { timeout: 60000 }); await sleep(4000);
await clickKat("Start creating A\\+ content"); await sleep(3000);
await page.click("loc=role:button[name='Create Basic A+']"); await sleep(3500);
await page.fill("css:input[aria-label='Content name']", ap.content_name);

// 2. four "Standard Image Header With Text" modules
for (let i = 0; i < 4; i++) {
  await page.click("loc=role:button[name='Add Module']"); await sleep(1200);
  const lines = (await page.snapshot()).split("\n");
  const idx = lines.findIndex(l => l.includes('text "Standard Image Header With Text"'));
  const ref = lines.slice(Math.max(0, idx - 3), idx).reverse().find(l => /button \[ref=\d+/.test(l)).match(/ref=(\d+)/)[1];
  await page.click("@" + ref); await sleep(2000);
}
// 3. text: per module 2 visible headline inputs (headline, sub-headline) + 1 body editor
const s = await snap();
const hs = [...s.matchAll(/textbox \[ref=(\d+)\]\n\s+text "Enter headline text"/g)].map(m => m[1]);
const bs = [...s.matchAll(/text "Enter body text"\n\s+textfield \[ref=(\d+)\]/g)].map(m => m[1]);
if (hs.length !== 8 || bs.length !== 4) throw new Error(`field refs ${hs.length}/${bs.length}, expected 8/4`);
for (let i = 0; i < 4; i++) {
  await page.fill("@" + hs[2 * i], ap.modules[i].headline);
  await page.fill("@" + hs[2 * i + 1], ap.modules[i].sub);
  await page.click("@" + bs[i]); await page.keyboard.insertText(ap.modules[i].body);
}
await clickKat("Save as draft"); await sleep(4000);
if (!(await page.evaluate(() => document.body.innerText)).includes("Your changes have been saved")) throw new Error("draft not saved");
say("text saved as draft");

// 4. images, module by module (first remaining "Click to add image" each time)
for (let n = 1; n <= 4; n++) {
  await page.click("@" + await refOf(/button \[ref=(\d+)\]\s+text "[^"]*"\s+text "970:600"\s+paragraph\s+text "Click to add image"/)); await sleep(2000);
  await page.click("@" + await refOf(/button \[ref=(\d+)\]\s+(?:text "[^"]*"\s+)?container\s+paragraph\s+text "Drag image here"/)); await sleep(2000);
  const chooser = page.waitForFileChooser({ timeout: 15000 });
  await page.click("@" + await refOf(/button \[ref=(\d+), loc=role:button\[name="Upload image"\]\]/));
  await (await chooser).setFiles(R + ap.images[n - 1]); await sleep(6000);
  await page.click("@" + await refOf(/textbox \[ref=(\d+), loc=css:input\[placeholder="Describe image/));
  await page.keyboard.type(ap.modules[n - 1].alt); await page.keyboard.press("Tab"); await sleep(800);
  for (let k = 0; k < 2; k++) {                           // details dialog "Add", then cropper "Add"
    const adds = [...(await snap()).matchAll(/button(?: "Add")? \[ref=(\d+), loc=role:button\[name="Add"\]\]/g)];
    if (!adds.length) throw new Error("no Add button");
    await page.click("@" + adds[adds.length - 1][1]); await sleep(3000);
  }
  say(`image ${n} placed`);
}
await clickKat("Save as draft"); await sleep(4000);

// 5. preview check: 4 distinct images in order with the expected alt text
await page.click("loc=role:tab[name='Preview']"); await sleep(4000);
const imgs = await page.evaluate(() => [...document.querySelectorAll("iframe")].flatMap(f => { try { return [...f.contentDocument.querySelectorAll("img")].map(i => [i.alt, i.src]); } catch (e) { return []; } }));
const alts = imgs.map(i => i[0].replace(/&#39;/g, "'"));
const srcs = new Set(imgs.map(i => i[1]));
const wantAlts = ap.modules.map(m => m.alt);
if (imgs.length !== 4 || srcs.size !== 4 || JSON.stringify(alts) !== JSON.stringify(wantAlts)) {
  console.log(JSON.stringify({ stop: "preview mismatch", alts, wantAlts, distinct: srcs.size })); await task.handOff(); throw new Error("preview mismatch");
}
say("preview ok: 4 distinct images in order");

// 6. apply the ASIN
await clickKat("Next: Apply ASINs"); await sleep(4000);
await page.click("@" + await refOf(/textbox \[ref=(\d+), loc=css:input\[placeholder="Search for ASINs"\]\]/));
await page.keyboard.type(cfg.asin); await sleep(4000);
const hit = (await snap()).match(new RegExp(`container \\[ref=(\\d+)\\]\\n\\s+text "${cfg.asin} - `));
if (!hit) throw new Error("ASIN not found in search (is the book Live?)");
await page.click("@" + hit[1]); await sleep(2500);
await page.focus("@" + await refOf(/checkbox "Press Space[^"]*" \[ref=(\d+)/)); await page.keyboard.press("Space"); await sleep(800);
await clickKat("Apply content"); await sleep(4000);
const t = await page.evaluate(() => document.body.innerText);
if (!/Applied ASINs \(1\)/.test(t) || !t.includes(cfg.asin)) throw new Error("ASIN not applied");
say("ASIN applied");

}
// 7. review page, then (only if allowed) submit
if (cfg.mode === "submit_only") {
  await page.goto("https://kdp.amazon.com/aplus/content-manager", { timeout: 60000 }); await sleep(4000);
  await page.click(`text="${ap.content_name}"`); await sleep(4000);
  await clickKat("Next: Apply ASINs"); await sleep(4000);
}
await clickKat("Next: Review"); await sleep(4000);
if (!cfg.submit) { console.log(JSON.stringify({ stopped: "before Submit for approval (submit=false)", url: await page.url() })); await task.finish({ keep: [] }); }
else {
  await clickKat("Submit for approval"); await sleep(3000);
  const btn = (await page.snapshot()).match(/dialog[\s\S]*?button \[ref=(\d+)\]\n\s+text "Submit for approval"/);
  if (!btn) throw new Error("confirm dialog not found");
  await page.click("@" + btn[1]); await sleep(5000);
  const done = (await page.evaluate(() => document.body.innerText)).includes("successfully submitted for approval");
  console.log(JSON.stringify({ submitted: done, url: await page.url() }));
  await task.finish({ keep: [] });
}
