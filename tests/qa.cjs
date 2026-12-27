const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");
const { chromium } = require("playwright");
const { AxeBuilder } = require("@axe-core/playwright");

const root = path.resolve(__dirname, "..");
const types = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".webp": "image/webp", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".txt": "text/plain" };

async function run() {
  const server = http.createServer(async (req, res) => {
    const pathname = new URL(req.url, "http://127.0.0.1").pathname;
    const file = path.join(root, pathname === "/" ? "index.html" : decodeURIComponent(pathname.slice(1)));
    try {
      if (!file.startsWith(root) || !types[path.extname(file)]) throw new Error("Not found");
      res.writeHead(200, { "Content-Type": types[path.extname(file)] }).end(await fs.readFile(file));
    } catch { res.writeHead(404).end(); }
  });
  await new Promise(r => server.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch();
  const problems = [];
  try {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const page = await ctx.newPage();
    page.on("pageerror", e => problems.push(e.message));
    page.on("console", m => { if (m.type() === "error") problems.push(m.text()); });
    page.on("response", r => { if (r.status() >= 400) problems.push(`${r.status()} ${r.url()}`); });

    // Home: eight scenes, loop, lab
    await page.goto(base, { waitUntil: "load" });
    await page.waitForTimeout(700);
    assert.equal(await page.locator(".scene").count(), 8);
    assert.equal(await page.locator(".layer-tile").count(), 10);
    await page.locator(".loop-step[data-step='2']").click();
    await page.waitForTimeout(350);
    assert.match(await page.locator("#loop-title-text").textContent(), /^决策/);
    assert.equal(await page.locator(".loop-step[data-step='2']").getAttribute("aria-pressed"), "true");

    const req = page.locator("[data-lab-action='request']");
    const chk = page.locator("[data-lab-action='check']");
    const vals = async () => [await page.locator("#lab-supply").textContent(), await page.locator("#lab-commit").textContent(), await page.locator("#lab-pass").textContent()].join("/");
    await req.click();
    assert.equal(await req.isDisabled(), true);
    await page.waitForTimeout(800);
    assert.equal(await vals(), "1/1/0");
    await page.locator("[data-scenario='denied']").click(); await req.click(); await page.waitForTimeout(800);
    assert.equal(await vals(), "0/0/0");
    await page.locator("[data-scenario='unknown']").click(); await req.click(); await page.waitForTimeout(800);
    assert.equal(await vals(), "0/1/1");
    assert.equal(await chk.isDisabled(), false);
    await chk.click();
    assert.equal(await vals(), "1/1/0");
    assert.equal(await page.locator("#lab-log li").count(), 4);
    await page.locator("[data-lab-action='reset']").click();
    assert.equal(await vals(), "0/0/1");

    // Gallery: filter + lightbox + deep link
    await page.goto(base + "gallery.html", { waitUntil: "load" });
    await page.waitForTimeout(500);
    assert.equal(await page.locator(".g-card").count(), 30);
    await page.locator("[data-filter='空间']").click();
    assert.equal(await page.locator(".g-card:visible").count(), 5);
    await page.locator(".g-card:visible").first().click();
    assert.equal(await page.locator("#lightbox").evaluate(d => d.open), true);
    const first = await page.locator("#lb-title").textContent();
    await page.locator("[data-lb-next]").click();
    assert.notEqual(await page.locator("#lb-title").textContent(), first);
    await page.keyboard.press("ArrowLeft");
    assert.equal(await page.locator("#lb-title").textContent(), first);
    await page.keyboard.press("Escape");
    assert.equal(await page.locator("#lightbox").evaluate(d => d.open), false);
    await page.goto(base + "gallery.html#photo-adaptive", { waitUntil: "load" });
    await page.waitForTimeout(500);
    assert.equal(await page.locator("#lb-title").textContent(), "为更多人设计");
    assert.match(await page.locator("#lb-credit").textContent(), /CC BY-SA 4\.0/);
    await page.keyboard.press("Escape");

    // Atlas: tabs, modal, related nav, deep link
    await page.goto(base + "atlas.html", { waitUntil: "load" });
    await page.waitForTimeout(500);
    assert.equal(await page.locator("#layers-grid .lib-card").count(), 10);
    await page.locator("#layers-grid .lib-card").first().click();
    assert.equal(await page.locator("#item-dialog").evaluate(d => d.open), true);
    assert.equal(await page.evaluate(() => location.hash), "#layer-intent");
    await page.locator("#item-dialog .d-chip[data-open='pattern']").first().click();
    await page.waitForTimeout(200);
    assert.equal(await page.locator("[role='tab'][aria-selected='true']").getAttribute("data-tab"), "patterns");
    assert.equal(await page.locator("#item-content").evaluate(e => e.scrollHeight > e.clientHeight), true);
    await page.keyboard.press("Escape");
    await page.waitForTimeout(200);
    assert.equal(await page.locator("#item-dialog").evaluate(d => d.open), false);
    assert.equal(await page.evaluate(() => location.hash), "#patterns");
    await page.locator("[data-tab='cases']").click();
    assert.equal(await page.locator("#cases-grid .lib-card").count(), 8);
    await page.locator("[data-tab='sources']").click();
    assert.equal(await page.locator("#sources-list .source-row").count(), 21);
    await page.goto(base + "atlas.html#case-c-access", { waitUntil: "load" });
    await page.waitForTimeout(500);
    assert.equal(await page.locator("#item-dialog").evaluate(d => d.open), true);
    assert.equal(await page.locator("#item-title").textContent(), "PlayStation Access");
    await page.keyboard.press("Escape");

    // About: credits
    await page.goto(base + "about.html", { waitUntil: "load" });
    await page.waitForTimeout(400);
    assert.equal(await page.locator("#credit-list .credit-row").count(), 30);
    await ctx.close();

    // Accessibility audits (reduced motion so reveals are fully visible)
    const auditCtx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: "reduce" });
    const ap = await auditCtx.newPage();
    const routes = ["index.html", "gallery.html", "atlas.html#layer-intent", "atlas.html#pattern-p-reconcile", "atlas.html#case-c-genshin", "atlas.html#sources", "about.html", "gallery.html#photo-controller-dark"];
    for (const route of routes) {
      await ap.goto(base + route, { waitUntil: "load" });
      await ap.waitForTimeout(400);
      const result = await new AxeBuilder({ page: ap }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();
      assert.equal(result.violations.length, 0, `${route}: ${result.violations.map(v => v.id).join(", ")}`);
    }
    await auditCtx.close();

    // Responsive overflow sweep
    for (const width of [320, 390, 768, 1024, 1440, 1920]) {
      const c = await browser.newContext({ viewport: { width, height: 844 }, isMobile: width < 600, hasTouch: width < 600 });
      const mp = await c.newPage();
      for (const route of ["index.html", "gallery.html", "atlas.html", "atlas.html#pattern-p-reconcile", "about.html"]) {
        await mp.goto(base + route, { waitUntil: "load" });
        await mp.waitForTimeout(300);
        assert(await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `overflow ${width} ${route}`);
      }
      await c.close();
    }
    assert.deepEqual(problems, []);
    console.log("PASS: 8 home scenes, loop, supply-pod lab, 30-image gallery, lightbox, atlas library, deep links, credits");
    console.log("PASS: axe AA audits on 8 states; no overflow at 6 widths; no page errors");
  } finally {
    await browser.close();
    server.close();
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; });
