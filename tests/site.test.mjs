import test from "node:test";
import assert from "node:assert/strict";
import { readFile, access } from "node:fs/promises";
import { existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { SITE, SKILLS, REFS, HERO_WORDS, START_HERE } from "../src/data.mjs";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const exists = (rel) => existsSync(join(ROOT, rel));

test("data: seven skills, unique slugs, numbers and three refs each", () => {
  assert.equal(SKILLS.length, 7);
  assert.equal(new Set(SKILLS.map((s) => s.slug)).size, 7);
  assert.equal(new Set(SKILLS.map((s) => s.num)).size, 7);
  assert.deepEqual(SKILLS.map((s) => s.num), ["01", "02", "03", "04", "05", "06", "07"]);
  for (const s of SKILLS) {
    assert.equal(s.refs.length, 3, s.slug);
    for (const r of s.refs) {
      assert.ok(REFS[r.id], `unknown ref ${r.id}`);
      assert.match(REFS[r.id].url, /^https:\/\//);
    }
    assert.equal(s.plate.notes.length, 4, s.slug);
    assert.equal(s.steps.length, 3, s.slug);
    assert.ok(s.checklist.length >= 5, s.slug);
    assert.ok(s.hero.alt.length > 20 && s.plate.alt.length > 20);
  }
  assert.equal(Object.keys(REFS).length, 21);
  assert.equal(new Set(Object.values(REFS).map((r) => r.url)).size, 21);
  assert.ok(HERO_WORDS.length >= 5);
  for (const start of START_HERE) assert.ok(SKILLS.some((s) => s.slug === start.slug));
});

test("assets: all illustrations, fonts, reference covers and OG images exist", async () => {
  for (const s of SKILLS) {
    assert.ok(exists(s.hero.src), s.hero.src);
    assert.ok(exists(s.plate.src), s.plate.src);
    assert.ok(exists(`assets/img/og/${s.slug}.jpg`), `og ${s.slug}`);
    for (const r of s.refs) assert.ok(exists(REFS[r.id].cover), REFS[r.id].cover);
  }
  assert.ok(exists("assets/img/og/home.jpg"));
  for (const f of ["roboto-latin-wght-normal.woff2", "roboto-latin-ext-wght-normal.woff2", "roboto-latin-wght-italic.woff2", "OFL.txt"]) {
    assert.ok(exists(`assets/fonts/${f}`), f);
  }
  for (const f of ["favicon.svg", "assets/css/site.css", "assets/js/site.js", "assets/js/hero.js", "assets/js/search-index.js"]) assert.ok(exists(f), f);
});

test("illustrations: SVG files are well-formed enough and carry no placeholders", async () => {
  for (const s of SKILLS) {
    for (const f of [s.hero.src, s.plate.src]) {
      const svg = await readFile(join(ROOT, f), "utf8");
      assert.match(svg, /^<svg xmlns="http:\/\/www\.w3\.org\/2000\/svg"/, f);
      assert.match(svg, /<title/, f);
      assert.match(svg, /<desc/, f);
      assert.ok(!/undefined|NaN|TODO|Lorem/i.test(svg), `${f} contains placeholder/NaN text`);
      assert.ok(!/stroke-linecap="round"[^>]*stroke-linecap="round"/.test(svg), `${f} has a duplicated attribute`);
      assert.ok(!/fill="[^"]*"[^>]*fill="/.test(svg.replace(/fill="none"/g, "")), `${f} double fill`);
    }
  }
});

test("generated pages exist and carry required metadata", async () => {
  const pages = [
    { file: "index.html", canonical: SITE.url, main: 1 },
    ...SKILLS.map((s) => ({ file: `skills/${s.slug}/index.html`, canonical: `${SITE.url}skills/${s.slug}/`, main: 1 })),
    { file: "about/index.html", canonical: `${SITE.url}about/`, main: 1 },
    { file: "404.html", canonical: `${SITE.url}404.html`, main: 1 },
  ];
  for (const p of pages) {
    assert.ok(exists(p.file), p.file);
    const html = await readFile(join(ROOT, p.file), "utf8");
    assert.match(html, /<html lang="zh-CN"/, p.file);
    assert.equal((html.match(/<main\b/g) || []).length, p.main, p.file);
    assert.equal((html.match(/<h1\b/g) || []).length, 1, p.file);
    assert.ok(html.includes(`<link rel="canonical" href="${p.canonical}">`), `${p.file} canonical`);
    assert.match(html, /<meta name="description" content="[^"]+">/, p.file);
    assert.match(html, /property="og:image"/, p.file);
    assert.ok(html.includes('assets/js/search-index.js"'), p.file);
    assert.ok(!/src=""/.test(html), `${p.file} has empty src`);
    assert.ok(!/undefined|NaN/.test(html), `${p.file} has undefined/NaN`);
    // every relative href/src resolves to a file
    const baseDir = dirname(join(ROOT, p.file));
    for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
      let raw = m[1];
      if (!raw || raw.startsWith("#") || raw.startsWith("http") || raw.startsWith("mailto:") || raw.startsWith("data:")) continue;
      // 404.html is served from arbitrary depths, so it uses the absolute Pages base path.
      if (p.file === "404.html" && raw.startsWith("/game-interaction-atlas/")) raw = raw.slice("/game-interaction-atlas/".length);
      const clean = raw.split("#")[0].split("?")[0];
      if (!clean) continue;
      assert.ok(existsSync(resolve(baseDir, clean)), `${p.file} -> missing ${raw}`);
    }
  }
});

test("home page links all seven skills; each skill links prev and next", async () => {
  const home = await readFile(join(ROOT, "index.html"), "utf8");
  for (const s of SKILLS) assert.ok(home.includes(`href="skills/${s.slug}/index.html"`), `home missing ${s.slug}`);
  for (let i = 0; i < SKILLS.length; i++) {
    const html = await readFile(join(ROOT, `skills/${SKILLS[i].slug}/index.html`), "utf8");
    const prev = SKILLS[(i + SKILLS.length - 1) % SKILLS.length];
    const next = SKILLS[(i + 1) % SKILLS.length];
    assert.ok(html.includes(`href="../../skills/${prev.slug}/index.html"`), `${SKILLS[i].slug} prev`);
    assert.ok(html.includes(`href="../../skills/${next.slug}/index.html"`), `${SKILLS[i].slug} next`);
    for (const r of SKILLS[i].refs) assert.ok(html.includes(REFS[r.id].url), `${SKILLS[i].slug} ref ${r.id}`);
  }
});

test("search index, sitemap, robots, llms and legacy site are present", async () => {
  const index = await readFile(join(ROOT, "assets/js/search-index.js"), "utf8");
  assert.match(index, /^window\.__SEARCH_INDEX__ = \[/);
  const items = JSON.parse(index.replace(/^window\.__SEARCH_INDEX__ = /, "").replace(/;\s*$/, ""));
  for (const s of SKILLS) assert.ok(items.some((i) => i.href === `skills/${s.slug}/index.html`), s.slug);
  assert.ok(items.length >= 7 + 21);
  const sitemap = await readFile(join(ROOT, "sitemap.xml"), "utf8");
  for (const s of SKILLS) assert.ok(sitemap.includes(`${SITE.url}skills/${s.slug}/`), s.slug);
  assert.ok(sitemap.includes(`${SITE.url}about/`));
  const robots = await readFile(join(ROOT, "robots.txt"), "utf8");
  assert.match(robots, /Sitemap: https:\/\/linjunwu985-alt\.github\.io\/game-interaction-atlas\/sitemap\.xml/);
  const llms = await readFile(join(ROOT, "llms.txt"), "utf8");
  for (const s of SKILLS) assert.ok(llms.includes(s.title), s.slug);
  for (const f of ["legacy/index.html", "legacy/data.js", "legacy/styles.css", ".nojekyll"]) assert.ok(exists(f), f);
});

test("privacy & self-hosting: no external scripts, fonts or trackers in site shell", async () => {
  for (const f of ["index.html", "skills/game-feel/index.html", "about/index.html"]) {
    const html = await readFile(join(ROOT, f), "utf8");
    assert.ok(!/<script[^>]+src="https?:/.test(html), `${f} external script`);
    assert.ok(!/<link[^>]+rel="(?:stylesheet|preload|icon|apple-touch-icon)"[^>]+href="https?:/.test(html), `${f} external stylesheet/font`);
    assert.ok(!/google-analytics|googletagmanager|plausible|umami|segment|hotjar/i.test(html), `${f} tracker`);
  }
  const css = await readFile(join(ROOT, "assets/css/site.css"), "utf8");
  assert.ok(!/url\(["']?https?:/.test(css), "external url in CSS");
  const js = await readFile(join(ROOT, "assets/js/site.js"), "utf8");
  assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon/.test(js), "network calls in site.js");
});
