// Generates 1200×630 Open Graph cards for the home page and all 7 skills.
// Usage: node scripts/make-og.mjs  (Playwright must be installed locally or globally.)
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { readFile, writeFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { SITE, SKILLS } from "../src/data.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const require = createRequire(import.meta.url);
async function loadPlaywright() {
  try { return require("playwright"); } catch (e) {}
  try {
    const globalRoot = execSync("npm root -g", { encoding: "utf8" }).trim();
    return require(join(globalRoot, "playwright"));
  } catch (e) {
    throw new Error("Playwright not found. Install it with `npm i -D playwright` or globally.");
  }
}
const { chromium } = await loadPlaywright();

const fontB64 = (await readFile(join(ROOT, "assets/fonts/roboto-latin-wght-normal.woff2"))).toString("base64");
const esc = (s = "") => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const dataUri = async (rel) => `data:image/svg+xml;base64,${(await readFile(join(ROOT, rel))).toString("base64")}`;

const baseCss = `
@font-face{font-family:"Roboto";font-style:normal;font-weight:100 900;src:url(data:font/woff2;base64,${fontB64}) format("woff2");}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:630px;overflow:hidden}
body{font-family:"Roboto","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;background:#070910;color:#f3f5fa;-webkit-font-smoothing:antialiased}
.card{position:relative;width:1200px;height:630px;overflow:hidden;background:
 radial-gradient(ellipse 55% 85% at 86% 40%, var(--soft), transparent 68%),
 radial-gradient(ellipse 40% 70% at 6% 92%, rgba(64,96,255,.2), transparent 70%),
 linear-gradient(135deg,#060810 0%,#0a1020 52%,#0b1530 100%);}
.card::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(160,190,255,.2) 1px, transparent 1px);background-size:26px 26px;opacity:.35;-webkit-mask-image:linear-gradient(110deg, transparent 10%, #000 95%);mask-image:linear-gradient(110deg, transparent 10%, #000 95%)}
.card::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(2,4,10,.55) 100%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(140,170,255,.06) 1px, transparent 1px),linear-gradient(90deg, rgba(140,170,255,.06) 1px, transparent 1px);background-size:60px 60px}
.content{position:relative;z-index:2;height:100%;display:grid;grid-template-columns:0.92fr 1.08fr;gap:36px;padding:54px 56px 48px 60px;align-items:center}
.brand{display:flex;align-items:center;gap:12px;margin-bottom:36px}
.brand svg{display:block;border-radius:10px;box-shadow:0 8px 24px rgba(35,56,201,.4)}
.brand b{display:block;font-size:14px;font-weight:800;letter-spacing:.16em;line-height:1.2}
.brand span{display:block;font-size:11px;color:#8993ab;letter-spacing:.1em;margin-top:4px}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:14px;font-weight:800;letter-spacing:.16em;color:var(--accent);text-transform:uppercase}
.eyebrow i{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 16px var(--accent)}
h1{margin-top:18px;font-size:64px;line-height:1.14;font-weight:800;letter-spacing:-.035em;color:#f6f8ff;text-wrap:balance}
h1 .grad{background:linear-gradient(100deg,#fff 0%,#bcdcff 42%,var(--accent) 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.tagline{margin-top:20px;font-size:23px;line-height:1.55;font-weight:600;color:#eaf0ff;max-width:470px}
.sub{margin-top:12px;font-size:17px;line-height:1.7;color:#9aa7c2;max-width:455px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.tags span{padding:6px 12px;border-radius:999px;border:1px solid rgba(160,185,255,.22);background:rgba(12,22,46,.6);font-size:13px;font-weight:600;color:#c8d6f2}
.foot{display:flex;align-items:center;gap:16px;margin-top:30px;font-size:13px;font-weight:600;letter-spacing:.06em;color:#7c89a6}
.foot b{color:#dbe6ff;font-weight:700}
.art{position:relative;display:flex;align-items:center;justify-content:center}
.hero-frame{position:relative;width:570px;border-radius:26px;padding:8px;background:linear-gradient(145deg, rgba(255,255,255,.2), rgba(255,255,255,.03));box-shadow:0 40px 90px rgba(0,0,0,.6), 0 0 90px var(--soft);transform:rotate(-1.2deg)}
.hero-frame img{display:block;width:100%;height:auto;border-radius:19px;background:#081326}
.pill{position:absolute;left:18px;top:18px;display:inline-flex;align-items:center;gap:8px;padding:9px 14px;border-radius:999px;background:rgba(6,11,24,.72);border:1px solid rgba(255,255,255,.18);font-size:13px;font-weight:700;color:#f2f6ff;backdrop-filter:blur(10px)}
.pill i{width:7px;height:7px;border-radius:50%;background:var(--accent);box-shadow:0 0 10px var(--accent)}
.big-number{position:absolute;right:22px;bottom:4px;font-size:220px;font-weight:900;line-height:1;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:2px var(--accent);opacity:.24;pointer-events:none}
.side-card{position:absolute;width:210px;border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,.18);box-shadow:0 24px 50px rgba(0,0,0,.55)}
.side-card img{display:block;width:100%;height:auto}
.side-a{right:-18px;top:-26px;transform:rotate(5deg)}
.side-b{left:-28px;bottom:-30px;transform:rotate(-6deg)}
.badge-row{display:flex;align-items:center;gap:10px;margin-top:26px;flex-wrap:wrap}
.badge-row span{padding:7px 13px;border-radius:999px;font-size:13.5px;font-weight:700;background:rgba(10,20,42,.75);border:1px solid rgba(150,180,255,.25);color:#dce8ff}
.badge-row span b{color:var(--accent);font-weight:800;margin-right:4px}
`;

function skillHtml(s, heroUri) {
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>${baseCss}</style></head><body>
  <div class="card" style="--accent:${s.accent};--soft:${s.accentSoft}">
    <div class="grid"></div>
    <div class="content">
      <div>
        <div class="brand">
          <svg width="38" height="38" viewBox="0 0 36 36"><rect width="36" height="36" rx="10" fill="#2338c9"/><circle cx="18" cy="42" r="25" fill="none" stroke="#8fd8ff" stroke-width="1.5" stroke-dasharray="1.5 4.2"/><path d="M4.5 24.5c4.5-3.6 9-5.4 13.5-5.4s9 1.8 13.5 5.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><path d="M18 7.2l1.7 4.3 4.3 1.7-4.3 1.7-1.7 4.3-1.7-4.3-4.3-1.7 4.3-1.7L18 7.2Z" fill="#fff"/></svg>
          <div><b>GAME INTERACTION ATLAS</b><span>游戏交互 · 技能图鉴</span></div>
        </div>
        <div class="eyebrow"><i></i>SKILL ${s.num} / ${esc(s.en)}</div>
        <h1>${esc(s.title)}</h1>
        <p class="tagline">${esc(s.tagline)}</p>
        <p class="sub">${esc(s.short)} · 每页只讲一个重点：一张原创主视觉、一张核心图解、三步动作与一张验收清单。</p>
        <div class="tags">${s.focusTags.slice(0, 4).map((t) => `<span>${esc(t)}</span>`).join("")}</div>
        <div class="foot"><b>linjunwu985-alt.github.io/game-interaction-atlas</b><span>·</span><span>一页一张图</span></div>
      </div>
      <div class="art">
        <div class="hero-frame">
          <img src="${heroUri}" alt="">
          <span class="pill"><i></i>原创主视觉 · 图 ${s.num} / 07</span>
        </div>
        <div class="big-number">${s.num}</div>
      </div>
    </div>
  </div></body></html>`;
}

function homeHtml(heroes) {
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>${baseCss}
  .home-content{grid-template-columns:1.02fr .98fr;padding-right:40px}
  .home-content h1{font-size:74px}
  .home-art{position:relative;height:520px}
  .home-art .hero-frame{position:absolute;right:6px;top:44px;width:500px;transform:rotate(1.5deg)}
  .home-art .side-card{width:186px}
  .home-art .side-a{right:2px;top:-16px}
  .home-art .side-b{left:20px;bottom:-8px}
  .home-art .big-number{right:-6px;bottom:-6px;font-size:190px}
  </style></head><body>
  <div class="card" style="--accent:#8ba5ff;--soft:rgba(108,139,255,.22)">
    <div class="grid"></div>
    <div class="content home-content">
      <div>
        <div class="brand">
          <svg width="38" height="38" viewBox="0 0 36 36"><rect width="36" height="36" rx="10" fill="#2338c9"/><circle cx="18" cy="42" r="25" fill="none" stroke="#8fd8ff" stroke-width="1.5" stroke-dasharray="1.5 4.2"/><path d="M4.5 24.5c4.5-3.6 9-5.4 13.5-5.4s9 1.8 13.5 5.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><path d="M18 7.2l1.7 4.3 4.3 1.7-4.3 1.7-1.7 4.3-1.7-4.3-4.3-1.7 4.3-1.7L18 7.2Z" fill="#fff"/></svg>
          <div><b>GAME INTERACTION ATLAS</b><span>游戏交互 · 技能图鉴</span></div>
        </div>
        <div class="eyebrow"><i></i>VISUAL ATLAS / 2026</div>
        <h1>把游戏交互<br><span class="grad">用图解讲清楚</span></h1>
        <p class="tagline">七门游戏设计手艺，七张原创主视觉，七套能带走的图解与清单。</p>
        <div class="badge-row"><span><b>07</b>门手艺</span><span><b>14</b>张原创图解</span><span><b>21</b>份精选参考</span></div>
        <div class="foot"><b>linjunwu985-alt.github.io/game-interaction-atlas</b><span>·</span><span>一页一张图</span></div>
      </div>
      <div class="art home-art">
        <div class="side-card side-a"><img src="${heroes.dialogue}" alt=""></div>
        <div class="side-card side-b"><img src="${heroes.level}" alt=""></div>
        <div class="hero-frame"><img src="${heroes.feel}" alt=""><span class="pill"><i></i>原创图解 · 每页一个重点</span></div>
        <div class="big-number">07</div>
      </div>
    </div>
  </div></body></html>`;
}

await mkdir(join(ROOT, "assets/img/og"), { recursive: true });
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 2 });
async function render(html, out) {
  await page.setContent(html, { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(350);
  await page.screenshot({ path: out, type: "jpeg", quality: 86, scale: "css" });
  console.log("og", out.replace(ROOT + "/", ""));
}
for (const s of SKILLS) {
  const heroUri = await dataUri(s.hero.src);
  await render(skillHtml(s, heroUri), join(ROOT, `assets/img/og/${s.slug}.jpg`));
}
const heroes = {
  feel: await dataUri("assets/art/game-feel-hero.svg"),
  dialogue: await dataUri("assets/art/dialogue-systems-hero.svg"),
  level: await dataUri("assets/art/level-design-hero.svg"),
};
await render(homeHtml(heroes), join(ROOT, "assets/img/og/home.jpg"));
await browser.close();
