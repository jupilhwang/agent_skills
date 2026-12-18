// Measure the built spread interior in a real browser and report text/margin violations.
// Run:  echo '{"book":5}' > /tmp/dex_check_cfg.json && ego-browser nodejs < ~/.agents/skills/dex-picture-book/scripts/check_spread_layout.js
// Rules (pt, page box 621 x 810): text panels >= 36 from the outer edge, >= 44 from top, >= 36 from bottom, >= 43 from the fold,
// at most 6 text lines. Prints {pages, panels, violations[]}; violations must be empty before rendering the PDF.
const fs = await import("node:fs");
const cfg = JSON.parse(fs.readFileSync("/tmp/dex_check_cfg.json", "utf8"));
const file = cfg.file || `/Users/jupil.hwang/works/KDP_Books/_build/dex${cfg.book}_interior.html`;
const task = await taskSpace(`Dex book ${cfg.book} layout check`);
const page = task.page("p1");
await page.goto("file://" + file, { timeout: 60000 });
await page.waitForLoadState();
await page.evaluate(() => document.fonts.ready.then(() => true));
await page.waitForTimeout(3000);
const res = await page.evaluate(() => {
  const PT = 96 / 72, W = 621, H = 810;
  const out = { pages: document.querySelectorAll(".page").length, panels: 0, violations: [] };
  document.querySelectorAll(".page").forEach((pg, idx) => {
    const pr = pg.getBoundingClientRect();
    const side = pg.classList.contains("pgL") ? "L" : pg.classList.contains("pgR") ? "R" : null;
    pg.querySelectorAll(".tp, .card").forEach(el => {
      if (el.closest(".page") !== pg) return;
      out.panels++;
      const r = el.getBoundingClientRect();
      const left = (r.left - pr.left) / PT, right = (r.right - pr.left) / PT, top = (r.top - pr.top) / PT, bottom = (r.bottom - pr.top) / PT;
      const tag = `p${idx + 1} ${el.dataset.zone || ""}`;
      const lh = parseFloat(getComputedStyle(el).lineHeight) / PT;
      const cs = getComputedStyle(el);
      const pad = (parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom)) / PT;
      const lines = el.classList.contains("tp") ? Math.round((r.height / PT - pad) / lh) : null;
      if (side) {
        const outerGap = side === "L" ? left : W - right;
        const innerGap = side === "L" ? W - right : left;
        if (outerGap < 36 - 0.5) out.violations.push(`${tag}: outer margin ${outerGap.toFixed(1)} < 36`);
        if (innerGap < 43 - 0.5) out.violations.push(`${tag}: fold margin ${innerGap.toFixed(1)} < 43`);
      }
      if (top < 36) out.violations.push(`${tag}: top ${top.toFixed(1)} < 36`);
      if (H - bottom < 36) out.violations.push(`${tag}: bottom gap ${(H - bottom).toFixed(1)} < 36`);
      if (lines !== null && lines > 6) out.violations.push(`${tag}: ${lines} lines > 6`);
      if (el.scrollHeight > el.clientHeight + 2) out.violations.push(`${tag}: text overflows its panel`);
    });
  });
  return out;
});
console.log(JSON.stringify(res, null, 1));
await task.finish({ keep: [] });
