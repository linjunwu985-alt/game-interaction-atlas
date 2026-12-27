import { mkdir, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { SITE, SKILLS, SKILL_BY_SLUG, REFS, HERO_WORDS, START_HERE, HOME_PRINCIPLES, HOME_STATS, ABOUT } from "./data.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const OUT = (p, data) => writeFile(join(ROOT, p), data, "utf8");

const esc = (s = "") => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const abs = (p = "") => new URL(p.replace(/^\//, ""), SITE.url).href;

const ICONS = {
  arrowRight: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  arrowDown: '<path d="M12 5v14M6 13l6 6 6-6"/>',
  arrowUp: '<path d="M12 19V5M6 11l6-6 6 6"/>',
  arrowUpRight: '<path d="M7 17 17 7M8 7h9v9"/>',
  arrowLeft: '<path d="M19 12H5M11 6l-6 6 6 6"/>',
  chevronRight: '<path d="m9 6 6 6-6 6"/>',
  chevronLeft: '<path d="m15 6-6 6 6 6"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77"/>',
  moon: '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.8 6.8 0 0 0 10.5 10.5Z"/>',
  menu: '<path d="M4 8h16M4 16h16"/>',
  close: '<path d="M6 6l12 12M18 6 6 18"/>',
  check: '<path d="m5 12 4.5 4.5L19 7"/>',
  copy: '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
  reset: '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5"/>',
  zoom: '<path d="M9 3H3v6M15 3h6v6M9 21H3v-6M21 15v6h-6"/>',
  image: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="m21 15-5-5L5 20"/>',
  layers: '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 12 9 5 9-5M3 16l9 5 9-5"/>',
  book: '<path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 0-2 2V5Z"/><path d="M8 7h7M8 11h5"/>',
  compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
  external: '<path d="M10 13a5 5 0 0 0 7.5.5l2-2a5 5 0 0 0-7-7l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7.5-.5l-2 2a5 5 0 0 0 7 7l1.2-1.2"/>',
  sparkle: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  list: '<path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor" stroke="none"/>',
  github: '<path fill="currentColor" stroke="none" d="M12 2C6.48 2 2 6.58 2 12.26c0 4.54 2.87 8.39 6.84 9.75.5.09.68-.22.68-.49 0-.24-.01-.88-.01-1.72-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.63.07-.63 1 .07 1.53 1.06 1.53 1.06.89 1.56 2.34 1.11 2.91.85.09-.66.35-1.11.63-1.37-2.22-.26-4.55-1.14-4.55-5.08 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.38 9.38 0 0 1 12 6.84c.85 0 1.71.12 2.51.35 1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.64 1.03 2.76 0 3.95-2.34 4.82-4.57 5.07.36.32.68.94.68 1.9 0 1.37-.01 2.48-.01 2.82 0 .27.18.59.69.49A10.02 10.02 0 0 0 22 12.26C22 6.58 17.52 2 12 2Z"/>',
};

function icon(name, size = 18, cls = "") {
  return `<svg class="icon ${cls}" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[name] || ""}</svg>`;
}

function logoMark(size = 34) {
  return `<svg class="logo-mark" width="${size}" height="${size}" viewBox="0 0 36 36" aria-hidden="true">
    <rect width="36" height="36" rx="10" fill="#2338c9"/>
    <rect x="0.6" y="0.6" width="34.8" height="34.8" rx="9.4" fill="none" stroke="#8fb7ff" stroke-opacity=".5" stroke-width="1.2"/>
    <circle cx="18" cy="42" r="25" fill="none" stroke="#8fd8ff" stroke-width="1.5" stroke-dasharray="1.5 4.2"/>
    <path d="M4.5 24.5c4.5-3.6 9-5.4 13.5-5.4s9 1.8 13.5 5.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M18 7.2l1.7 4.3 4.3 1.7-4.3 1.7-1.7 4.3-1.7-4.3-4.3-1.7 4.3-1.7L18 7.2Z" fill="#fff"/>
  </svg>`;
}

function header(root, active) {
  const link = (href, label, key) => `<a href="${href}" class="site-nav__link${active === key ? " is-active" : ""}"${active === key ? ' aria-current="page"' : ""}>${label}</a>`;
  const skillLinks = SKILLS.map((s) => `<a href="${root}skills/${s.slug}/index.html"><span class="mobile-nav__num">${s.num}</span><span>${esc(s.title)}</span>${icon("chevronRight", 15)}</a>`).join("");
  return `
<a class="skip-link" href="#main">跳到正文</a>
<header class="site-header" id="site-header">
  <div class="site-header__inner">
    <a class="brand" href="${root}index.html" aria-label="${esc(SITE.name)} 首页">
      ${logoMark(34)}
      <span class="brand__text"><span class="brand__name">GAME INTERACTION ATLAS</span><span class="brand__sub">游戏交互 · 技能图鉴</span></span>
    </a>
    <nav class="site-nav" aria-label="主导航">
      ${link(`${root}index.html`, "首页", "home")}
      ${link(`${root}index.html#skills`, "七种手艺", "skills")}
      ${link(`${root}about/index.html`, "图源与方法", "about")}
    </nav>
    <div class="header-actions">
      <button class="header-btn search-trigger" type="button" data-search-open aria-label="搜索图鉴（Command K）" title="搜索 ⌘K">${icon("search", 18)}<kbd>⌘K</kbd></button>
      <button class="header-btn theme-toggle" type="button" data-theme-toggle aria-label="切换浅色或深色主题" title="切换主题">
        <span class="theme-toggle__sun">${icon("sun", 17)}</span><span class="theme-toggle__moon">${icon("moon", 17)}</span>
      </button>
      <a class="header-btn header-github" href="${SITE.repo}" target="_blank" rel="noopener noreferrer" aria-label="GitHub 源码" title="GitHub 源码">${icon("github", 18)}</a>
      <button class="header-btn menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-nav" aria-label="打开菜单"><span class="menu-toggle__bars"><i></i><i></i></span></button>
    </div>
  </div>
</header>
<div class="mobile-nav" id="mobile-nav" hidden>
    <div class="mobile-nav__inner">
      <div class="mobile-nav__top">
        <span class="kicker">MENU</span>
        <span class="mobile-nav__hint">按右上角 × 关闭</span>
      </div>
      <nav class="mobile-nav__main" aria-label="移动端导航">
        <a href="${root}index.html">首页 ${icon("arrowRight", 16)}</a>
        <a href="${root}index.html#skills">七种手艺 ${icon("arrowRight", 16)}</a>
        <a href="${root}about/index.html">图源与方法 ${icon("arrowRight", 16)}</a>
        <a href="${root}legacy/index.html">旧版知识库 ${icon("arrowUpRight", 16)}</a>
      </nav>
      <div class="mobile-nav__skills"><p class="kicker">七种手艺</p>${skillLinks}</div>
      <div class="mobile-nav__foot"><button class="btn btn--ghost btn--sm" type="button" data-search-open>${icon("search", 16)} 搜索图鉴</button><a class="btn btn--ghost btn--sm" href="${SITE.repo}" target="_blank" rel="noopener noreferrer">${icon("github", 16)} GitHub</a></div>
    </div>
  </div>
</div>`;
}

function footer(root) {
  const skillLinks = SKILLS.map((s) => `<li><a href="${root}skills/${s.slug}/index.html"><span class="footer__num">${s.num}</span>${esc(s.title)}</a></li>`).join("");
  return `
<footer class="site-footer">
  <div class="wrap footer__top">
    <div class="footer__brand">
      <a class="brand brand--footer" href="${root}index.html" aria-label="${esc(SITE.name)} 首页">
        ${logoMark(40)}
        <span class="brand__text"><span class="brand__name">GAME INTERACTION ATLAS</span><span class="brand__sub">游戏交互 · 技能图鉴</span></span>
      </a>
      <p class="footer__tagline">一屏一门手艺，一页一张图。</p>
      <p class="footer__note">依据旧版 Game Interaction Atlas 与 7 个游戏设计 skill 重新编排。原创图解 + 精选参考，每页只讲一个重点。</p>
    </div>
    <div class="footer__cols">
      <div class="footer__col footer__col--skills">
        <h2>七种手艺</h2>
        <ul>${skillLinks}</ul>
      </div>
      <div class="footer__col">
        <h2>图鉴</h2>
        <ul>
          <li><a href="${root}index.html">首页</a></li>
          <li><a href="${root}index.html#skills">全部手艺</a></li>
          <li><a href="${root}about/index.html">图源与方法</a></li>
          <li><a href="${root}legacy/index.html">旧版知识库 ${icon("arrowUpRight", 13)}</a></li>
          <li><a href="${SITE.repo}" target="_blank" rel="noopener noreferrer">GitHub 源码 ${icon("arrowUpRight", 13)}</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <span>© 2026 ${esc(SITE.name)} · ${esc(SITE.zhName)}</span>
    <span>Roboto Variable &amp; 系统中文字体 · 无第三方脚本与追踪</span>
    <span>更新于 ${SITE.updated}</span>
  </div>
  <div class="footer__wordmark" aria-hidden="true">
    <svg viewBox="0 0 1200 200" preserveAspectRatio="xMidYMid meet">
      <text class="footer__wordmark-text" x="600" y="158" text-anchor="middle">GIA · ATLAS</text>
      <circle class="footer__wordmark-dot" cx="1168" cy="58" r="9"/>
    </svg>
  </div>
</footer>`;
}

function overlays(root) {
  return `
<div class="scroll-ruler" id="scroll-ruler" aria-hidden="true">${Array.from({ length: 15 }, (_, i) => `<span style="--i:${i}"></span>`).join("")}</div>
<div class="read-progress" id="read-progress" aria-hidden="true"><span></span></div>
<button class="to-top" id="to-top" type="button" aria-label="回到顶部" title="回到顶部">${icon("arrowUp", 18)}</button>
<button class="fab-search" type="button" data-search-open aria-label="打开搜索" title="搜索 ⌘K">${icon("search", 18)}</button>
<dialog class="search-dialog" id="search-dialog" aria-labelledby="search-title">
  <div class="search-dialog__head">
    ${icon("search", 19)}
    <label class="sr-only" id="search-title" for="search-input">搜索图鉴</label>
    <input id="search-input" type="search" placeholder="搜索技能、图解或参考：顿帧、焦点、白盒…" autocomplete="off" spellcheck="false">
    <button class="search-dialog__close" type="button" data-search-close aria-label="关闭搜索">${icon("close", 17)}<kbd>Esc</kbd></button>
  </div>
  <div class="search-dialog__body">
    <p class="search-dialog__meta" id="search-meta" role="status"></p>
    <ul class="search-results" id="search-results"></ul>
    <p class="search-dialog__empty" id="search-empty" hidden>没有找到匹配内容。试试「反馈」「焦点」「白盒」「原型」。</p>
  </div>
  <div class="search-dialog__foot"><span><kbd>↑</kbd><kbd>↓</kbd> 选择</span><span><kbd>Enter</kbd> 打开</span><span><kbd>Esc</kbd> 关闭</span></div>
</dialog>
<dialog class="lightbox" id="lightbox" aria-label="图片放大查看">
  <button class="lightbox__close" type="button" data-lightbox-close aria-label="关闭放大图">${icon("close", 20)}</button>
  <figure class="lightbox__figure"><img id="lightbox-img" alt=""><figcaption id="lightbox-caption"></figcaption></figure>
</dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>`;
}

function layout({ title, description, canonical, ogImage, root = "", active = "", skill = null, main, isSkill = false, jsonLd = "" }) {
  const fullTitle = title === SITE.name ? `${SITE.name} · ${SITE.zhName}` : `${title} · ${SITE.name}`;
  const og = abs(ogImage || "assets/img/og/home.jpg");
  return `<!doctype html>
<html lang="zh-CN" data-theme="dark"${skill ? ` data-skill="${skill.slug}"` : ""} data-root="${root}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>${esc(fullTitle)}</title>
  <meta name="description" content="${esc(description)}">
  <meta name="theme-color" content="#090a0e">
  <meta name="color-scheme" content="dark light">
  <link rel="canonical" href="${esc(canonical)}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="zh_CN">
  <meta property="og:site_name" content="${esc(SITE.name)}">
  <meta property="og:title" content="${esc(fullTitle)}">
  <meta property="og:description" content="${esc(description)}">
  <meta property="og:url" content="${esc(canonical)}">
  <meta property="og:image" content="${esc(og)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="${esc(fullTitle)}">
  <meta name="twitter:description" content="${esc(description)}">
  <meta name="twitter:image" content="${esc(og)}">
  <link rel="icon" href="${root}favicon.svg" type="image/svg+xml">
  <link rel="preload" href="${root}assets/fonts/roboto-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="${root}assets/css/site.css">
  <script>(function(){try{var t=localStorage.getItem("gia-theme");if(t==="light"||t==="dark"){document.documentElement.dataset.theme=t;}}catch(e){}})();</script>
  ${skill ? `<script defer src="${root}assets/js/hero.js"></script>` : (active === "home" ? `<script defer src="${root}assets/js/hero.js"></script>` : "")}
  <script defer src="${root}assets/js/search-index.js"></script>
  <script defer src="${root}assets/js/site.js"></script>
  ${jsonLd}
</head>
<body class="${isSkill ? "page-skill" : ""}${active === "home" ? " page-home" : ""}">
  ${header(root, active)}
  ${main}
  ${footer(root)}
  ${overlays(root)}
</body>
</html>
`;
}

/* ------------------------------------------------------------------ */
/* HOME                                                                */
/* ------------------------------------------------------------------ */
function renderHome() {
  const words = HERO_WORDS.map((w, i) => `<span data-position="${i === 0 ? "current" : "next"}"${i === 0 ? "" : ' aria-hidden="true"'}>${w}</span>`).join("");
  const showcases = SKILLS.map((s) => `
    <a class="showcase reveal" href="skills/${s.slug}/index.html" style="--skill:${s.accent};--skill-soft:${s.accentSoft}">
      <figure class="showcase__media">
        <img src="${s.hero.src}" alt="${esc(s.hero.alt)}" width="1600" height="1000" loading="lazy" decoding="async">
        <figcaption class="showcase__badge"><span class="showcase__badge-num">${s.num}</span><span>${esc(s.short)}</span></figcaption>
      </figure>
      <div class="showcase__body">
        <div class="showcase__meta"><span class="showcase__num">${s.num}</span><span class="showcase__en">${esc(s.en)}</span><span class="showcase__group">${esc(s.group)}</span></div>
        <h3 class="showcase__title">${esc(s.title)}</h3>
        <p class="showcase__tagline">${esc(s.tagline)}</p>
        <p class="showcase__desc">${esc(s.desc)}</p>
        <ul class="tag-list" aria-label="关键词">${s.focusTags.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>
        <span class="showcase__cta"><span>打开第 ${s.num} 张图</span>${icon("arrowRight", 18)}</span>
      </div>
    </a>`).join("");

  const principles = HOME_PRINCIPLES.map((p, i) => `
    <article class="principle reveal" style="--delay:${i * 70}ms">
      <div class="principle__top"><span class="principle__num">${p.n}</span>${icon(["sparkle", "image", "list"][i], 20)}</div>
      <h3>${esc(p.title)}</h3>
      <p>${esc(p.text)}</p>
    </article>`).join("");

  const starts = START_HERE.map((item, i) => {
    const s = SKILL_BY_SLUG[item.slug];
    return `<a class="start-card reveal" href="skills/${s.slug}/index.html" style="--skill:${s.accent};--skill-soft:${s.accentSoft};--delay:${i * 70}ms">
      <span class="start-card__idx">0${i + 1}</span>
      <p class="start-card__prompt">「${esc(item.prompt)}」</p>
      <span class="start-card__label">${esc(item.label)} ${icon("arrowRight", 17)}</span>
      <span class="start-card__meta">${s.num} · ${esc(s.title)}</span>
    </a>`;
  }).join("");

  const main = `
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero__backdrop" aria-hidden="true"><canvas id="hero-canvas"></canvas></div>
    <div class="hero__content">
      <p class="hero__eyebrow"><span class="pulse-dot" aria-hidden="true"></span>GAME INTERACTION ATLAS <span class="sep">/</span> 技能图鉴 <span class="sep">/</span> 2026</p>
      <h1 id="hero-title" class="hero__title">
        <span class="hero__line">把游戏交互</span>
        <span class="hero__line">用 <button type="button" class="hero-keyword" id="hero-keyword" aria-label="切换关键词，当前为图解">${words}</button> 讲清楚</span>
      </h1>
      <p class="hero__desc">${esc(SITE.description)}</p>
      <div class="hero__actions">
        <a class="btn btn--primary btn--lg" href="#skills"><span>开始看第一张图</span>${icon("arrowDown", 18)}</a>
        <a class="btn btn--ghost btn--lg" href="about/index.html"><span>图源与方法</span>${icon("arrowRight", 18)}</a>
      </div>
      <ul class="hero__stats" aria-label="内容概览">${HOME_STATS.map((st) => `<li><strong>${st.value}</strong><span>${esc(st.label)}</span></li>`).join("")}</ul>
    </div>
    <a class="hero__cue" href="#why" aria-label="向下浏览"><span class="hero__cue-line" aria-hidden="true"></span><span>向下浏览</span></a>
  </section>

  <section class="section manifesto" id="why" aria-labelledby="manifesto-title">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">WHY A VISUAL ATLAS</p>
        <h2 id="manifesto-title" class="display">每页只讲一门手艺，<br><span class="muted">每张图只回答一个问题。</span></h2>
        <p class="lead">旧版知识库适合查阅，却容易把第一次来的人淹没。这一版把内容拆成七页：先看图建立直觉，再带走三步动作和一张验收清单。</p>
      </div>
      <div class="manifesto__stats reveal" role="list">
        ${HOME_STATS.map((st) => `<div class="stat" role="listitem"><strong>${st.value}</strong><span>${esc(st.label)}</span></div>`).join("")}
      </div>
      <div class="manifesto__principles">${principles}</div>
    </div>
  </section>

  <section class="section gallery" id="skills" aria-labelledby="skills-title">
    <div class="wrap">
      <div class="gallery__head reveal">
        <div>
          <p class="kicker">THE SEVEN CRAFT</p>
          <h2 id="skills-title" class="display">七种手艺，<span class="muted">一屏一个。</span></h2>
        </div>
        <p class="gallery__note">点击任意一张进入独立页面。每页只有一张主视觉、一张核心图解、三步动作、一张可以带走的清单。</p>
      </div>
      <div class="showcases">${showcases}</div>
    </div>
  </section>

  <section class="section start-here" aria-labelledby="start-title">
    <div class="wrap">
      <div class="start-panel reveal">
        <div class="start-panel__head">
          <p class="kicker">START HERE</p>
          <h2 id="start-title" class="display">不知道从哪张开始？</h2>
          <p class="lead">选一个你正卡住的问题。</p>
        </div>
        <div class="start-grid">${starts}</div>
        <div class="start-panel__foot"><span>或者回到完整知识库：</span><a href="legacy/index.html">打开旧版 Atlas ${icon("arrowRight", 16)}</a></div>
      </div>
    </div>
  </section>
</main>`;

  const jsonLd = `<script type="application/ld+json">${JSON.stringify({
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: SITE.name,
    alternateName: SITE.zhName,
    url: SITE.url,
    description: SITE.description,
    inLanguage: "zh-CN",
    author: { "@type": "Person", name: SITE.author },
    hasPart: SKILLS.map((s) => ({ "@type": "WebPage", name: s.title, url: abs(`skills/${s.slug}/`), description: s.metaDescription })),
  })}</script>`;

  return layout({
    title: SITE.name,
    description: SITE.description,
    canonical: SITE.url,
    ogImage: "assets/img/og/home.jpg",
    root: "",
    active: "home",
    main,
    jsonLd,
  });
}

/* ------------------------------------------------------------------ */
/* SKILL PAGES                                                         */
/* ------------------------------------------------------------------ */
function renderSkill(s, index) {
  const root = "../../";
  const prev = SKILLS[(index + SKILLS.length - 1) % SKILLS.length];
  const next = SKILLS[(index + 1) % SKILLS.length];
  const notes = s.plate.notes.map((n, i) => `
    <article class="note reveal" style="--delay:${i * 60}ms">
      <span class="note__num">${n.n}</span>
      <h3>${esc(n.title)}</h3>
      <p>${esc(n.text)}</p>
    </article>`).join("");
  const steps = s.steps.map((st, i) => `
    <article class="step-card reveal" style="--delay:${i * 70}ms">
      <div class="step-card__head"><span class="step-card__num">0${i + 1}</span>${icon(["compass", "target", "check"][i], 22)}</div>
      <h3>${esc(st.title)}</h3>
      <p>${esc(st.text)}</p>
    </article>`).join("");
  const checks = s.checklist.map((c, i) => `
    <li class="check-item">
      <label>
        <input type="checkbox" data-check="${i}">
        <span class="check-box" aria-hidden="true">${icon("check", 14)}</span>
        <span class="check-text">${esc(c)}</span>
      </label>
    </li>`).join("");
  const refs = s.refs.map((rItem, i) => {
    const r = REFS[rItem.id];
    return `<a class="ref-card reveal" href="${esc(r.url)}" target="_blank" rel="noopener noreferrer" style="--delay:${i * 70}ms">
      <figure class="ref-card__media">
        <img src="${root}${r.cover}" alt="${esc(r.title)} 的参考封面" width="800" height="500" loading="lazy" decoding="async">
        <span class="ref-card__tag">${esc(r.tag)}</span>
        <span class="ref-card__open" aria-hidden="true">${icon("arrowUpRight", 18)}</span>
      </figure>
      <div class="ref-card__body">
        <p class="ref-card__source">${esc(r.source)}</p>
        <h3 class="ref-card__title">${esc(r.title)}</h3>
        <p class="ref-card__why">${esc(rItem.why)}</p>
        <span class="ref-card__cta"><span>前往原站</span>${icon("external", 16)}<span class="ref-card__host">${esc(new URL(r.url).hostname.replace(/^www\./, ""))}</span></span>
      </div>
    </a>`;
  }).join("");

  const main = `
<main id="main" class="skill-page">
  <section class="skill-hero" aria-labelledby="skill-title">
    <div class="wrap">
      <nav class="crumbs" aria-label="当前位置"><a href="${root}index.html">图鉴</a>${icon("chevronRight", 13)}<a href="${root}index.html#skills">七种手艺</a>${icon("chevronRight", 13)}<span aria-current="page">${esc(s.short)}</span></nav>
      <div class="skill-hero__grid">
        <div class="skill-hero__copy">
          <p class="skill-hero__kicker"><span class="skill-pill">SKILL ${s.num}</span><span class="dot-sep"></span><span>${esc(s.group)}</span><span class="dot-sep"></span><span>${esc(s.readTime)}</span></p>
          <h1 id="skill-title">${esc(s.title)}</h1>
          <p class="skill-hero__en">${esc(s.en)}</p>
          <p class="skill-hero__tagline">${esc(s.tagline)}</p>
          <p class="skill-hero__desc">${esc(s.desc)}</p>
          <blockquote class="skill-question"><span class="skill-question__label">这一页只回答</span><p>${esc(s.question)}</p></blockquote>
          <div class="skill-hero__actions">
            <a class="btn btn--primary btn--lg" href="#plate"><span>先看核心图解</span>${icon("arrowDown", 18)}</a>
            <a class="btn btn--ghost btn--lg" href="${root}skills/${next.slug}/index.html"><span>下一种手艺</span>${icon("arrowRight", 18)}</a>
          </div>
          <div class="skill-hero__pager" aria-label="技能翻页">
            <a href="${root}skills/${prev.slug}/index.html" class="pager-link">${icon("arrowLeft", 15)}<span><small>上一张</small>${prev.num} ${esc(prev.short)}</span></a>
            <span class="pager-count"><strong>${s.num}</strong> / 07</span>
            <a href="${root}skills/${next.slug}/index.html" class="pager-link pager-link--right"><span><small>下一张</small>${next.num} ${esc(next.short)}</span>${icon("arrowRight", 15)}</a>
          </div>
        </div>
        <figure class="skill-hero__art reveal">
          <button class="art-frame" type="button" data-zoom data-zoom-src="${root}${s.hero.src}" data-zoom-alt="${esc(s.hero.alt)}" data-zoom-caption="原创主视觉 · ${esc(s.title)}" aria-label="放大查看${esc(s.title)}主视觉">
            <img src="${root}${s.hero.src}" alt="${esc(s.hero.alt)}" width="1600" height="1000" fetchpriority="high" decoding="async">
            <span class="art-frame__tag"><span class="art-frame__dot"></span>原创主视觉 · 图 ${s.num} / 07</span>
            <span class="art-frame__zoom">${icon("zoom", 15)} 点击放大</span>
          </button>
          <figcaption>${esc(s.hero.alt)}</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="section skill-plate" id="plate" aria-labelledby="plate-title">
    <div class="wrap">
      <div class="section-head section-head--row reveal">
        <div>
          <p class="kicker">CORE PLATE <span class="sep">/</span> 核心图解</p>
          <h2 id="plate-title" class="display">${esc(s.plate.title)}</h2>
        </div>
        <p class="section-aside">原创矢量图解 · 点击图片放大<br><span>${esc(s.legacy)}</span></p>
      </div>
      <figure class="plate-figure reveal">
        <button class="art-frame art-frame--plate" type="button" data-zoom data-zoom-src="${root}${s.plate.src}" data-zoom-alt="${esc(s.plate.alt)}" data-zoom-caption="${esc(s.plate.caption)} · ${esc(s.plate.title)}" aria-label="放大查看核心图解：${esc(s.plate.title)}">
          <img src="${root}${s.plate.src}" alt="${esc(s.plate.alt)}" width="1600" height="1000" loading="lazy" decoding="async">
        </button>
        <figcaption class="plate-caption"><span>${esc(s.plate.caption)}</span><span>点击图片放大 · 手写 SVG 可无损缩放</span></figcaption>
      </figure>
      <div class="note-grid">${notes}</div>
    </div>
  </section>

  <section class="section skill-steps" id="steps" aria-labelledby="steps-title">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">HOW TO USE <span class="sep">/</span> 三步上手</p>
        <h2 id="steps-title" class="display">把这张图，<span class="muted">变成手上的动作。</span></h2>
      </div>
      <div class="step-grid">${steps}</div>
    </div>
  </section>

  <section class="section skill-checklist" id="checklist" aria-labelledby="checklist-title">
    <div class="wrap">
      <div class="checklist-panel reveal">
        <div class="checklist-panel__head">
          <div>
            <p class="kicker">CHECKLIST <span class="sep">/</span> 验收清单</p>
            <h2 id="checklist-title" class="display">带走这张清单。</h2>
            <p class="lead">勾选进度只保存在当前浏览器。可以复制为 Markdown，贴进设计稿或评审单。</p>
          </div>
          <div class="checklist-progress" aria-live="polite">
            <div class="checklist-progress__top"><span>完成度</span><strong id="checklist-count">0 / ${s.checklist.length}</strong></div>
            <div class="checklist-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${s.checklist.length}" aria-valuenow="0" id="checklist-bar"><span></span></div>
            <p class="checklist-done" id="checklist-done" hidden>全部核对完毕，这张清单可以带走了。</p>
          </div>
        </div>
        <div class="checklist-panel__body">
          <ul class="check-list" id="check-list" data-checklist="${s.slug}" data-count="${s.checklist.length}">${checks}</ul>
          <div class="checklist-actions">
            <button class="btn btn--primary" type="button" id="checklist-copy">${icon("copy", 17)}<span>复制清单</span></button>
            <button class="btn btn--ghost" type="button" id="checklist-reset">${icon("reset", 17)}<span>重置勾选</span></button>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section skill-refs" id="refs" aria-labelledby="refs-title">
    <div class="wrap">
      <div class="section-head section-head--row reveal">
        <div>
          <p class="kicker">KEEP EXPLORING <span class="sep">/</span> 继续看</p>
          <h2 id="refs-title" class="display">三份延伸参考，<span class="muted">指回原处。</span></h2>
        </div>
        <p class="section-aside">外部封面来自原站截图、视频缩略图或导读封面，仅作评论与导读引用；版权归原作者，点击卡片前往原始出处。</p>
      </div>
      <div class="ref-grid">${refs}</div>
    </div>
  </section>

  <section class="section skill-next" aria-labelledby="next-title">
    <div class="wrap">
      <a class="next-banner reveal" href="${root}skills/${next.slug}/index.html" style="--next-skill:${next.accent};--next-soft:${next.accentSoft}">
        <div class="next-banner__copy">
          <p class="kicker">NEXT PLATE <span class="sep">/</span> 下一张图</p>
          <h2 id="next-title">${next.num} · ${esc(next.title)}</h2>
          <p>${esc(next.tagline)}</p>
          <span class="next-banner__cta"><span>继续看 ${esc(next.short)}</span>${icon("arrowRight", 18)}</span>
        </div>
        <figure class="next-banner__art"><img src="${root}${next.hero.src}" alt="${esc(next.hero.alt)}" width="1600" height="1000" loading="lazy" decoding="async"></figure>
      </a>
      <div class="skill-next__foot"><a href="${root}index.html#skills">${icon("arrowLeft", 15)} 回到七种手艺</a><a href="${root}about/index.html">图源与方法 ${icon("arrowRight", 15)}</a></div>
    </div>
  </section>
</main>`;

  const jsonLd = `<script type="application/ld+json">${JSON.stringify({
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${s.title} · ${s.short}`,
    description: s.metaDescription,
    inLanguage: "zh-CN",
    educationalLevel: "intermediate",
    learningResourceType: "视觉图解与检查清单",
    url: abs(`skills/${s.slug}/`),
    image: abs(s.hero.src),
    isPartOf: { "@type": "WebSite", name: SITE.name, url: SITE.url },
    author: { "@type": "Person", name: SITE.author },
  })}</script>`;

  return layout({
    title: `${s.title} · ${s.short}`,
    description: s.metaDescription,
    canonical: abs(`skills/${s.slug}/`),
    ogImage: `assets/img/og/${s.slug}.jpg`,
    root,
    active: "skills",
    skill: s,
    isSkill: true,
    main,
    jsonLd,
  });
}

/* ------------------------------------------------------------------ */
/* ABOUT                                                               */
/* ------------------------------------------------------------------ */
function renderAbout() {
  const root = "../";
  const thumbs = SKILLS.map((s) => `<a class="about-thumb" href="${root}skills/${s.slug}/index.html" style="--skill:${s.accent}" title="${esc(s.title)}"><img src="${root}${s.hero.src}" alt="${esc(s.title)}主视觉缩略图" width="1600" height="1000" loading="lazy" decoding="async"><span>${s.num}</span></a>`).join("");
  const imageCards = ABOUT.images.map((c, i) => `<article class="about-card reveal" style="--delay:${i * 70}ms"><span class="about-card__num">0${i + 1}</span><h3>${esc(c.title)}</h3><p>${esc(c.text)}</p></article>`).join("");
  const main = `
<main id="main" class="about-page">
  <section class="page-hero" aria-labelledby="about-title">
    <div class="wrap">
      <nav class="crumbs" aria-label="当前位置"><a href="${root}index.html">图鉴</a>${icon("chevronRight", 13)}<span aria-current="page">图源与方法</span></nav>
      <p class="kicker">ABOUT THIS ATLAS <span class="sep">/</span> 图源与方法</p>
      <h1 id="about-title" class="display page-hero__title">这本图鉴，<span class="muted">是怎么做出来的。</span></h1>
      <p class="page-hero__lead">原创图解，精选参考，每页只讲一个重点。这里说明内容从哪来、图片怎么画、哪些是编辑框架，以及哪些东西没有被放进来。</p>
      <div class="about-thumbs" aria-label="七张主视觉">${thumbs}</div>
    </div>
  </section>

  <section class="section about-why">
    <div class="wrap about-split">
      <div class="about-split__label"><p class="kicker">01 <span class="sep">/</span> 为什么重做</p><h2 class="display">从「能查」<br>到「一眼看懂」。</h2></div>
      <div class="about-split__copy reveal">${ABOUT.why.map((p) => `<p class="about-p">${esc(p)}</p>`).join("")}
        <div class="about-callout"><strong>旧版 Atlas 没有消失。</strong><span>10 个知识层、12 个设计模式、8 个案例、21 份资料与 20 个工作流仍在：</span><a class="btn btn--ghost btn--sm" href="${root}legacy/index.html">打开旧版知识库 ${icon("arrowUpRight", 15)}</a></div>
      </div>
    </div>
  </section>

  <section class="section about-images">
    <div class="wrap">
      <div class="section-head reveal"><p class="kicker">02 <span class="sep">/</span> 两类图片</p><h2 class="display">原创图解，<span class="muted">真实参考。</span></h2></div>
      <div class="about-cards">${imageCards}</div>
    </div>
  </section>

  <section class="section about-limits">
    <div class="wrap about-split">
      <div class="about-split__label"><p class="kicker">03 <span class="sep">/</span> 边界与限制</p><h2 class="display">先说清楚<br>不包含什么。</h2></div>
      <div class="about-split__copy reveal">
        <ol class="about-list">${ABOUT.limits.map((p) => `<li>${esc(p)}</li>`).join("")}</ol>
      </div>
    </div>
  </section>

  <section class="section about-tech">
    <div class="wrap about-split">
      <div class="about-split__label"><p class="kicker">04 <span class="sep">/</span> 技术与复现</p><h2 class="display">纯静态，<br>可复现。</h2></div>
      <div class="about-split__copy reveal">
        <ul class="about-list about-list--plain">${ABOUT.tech.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
        <div class="about-links">
          <a class="about-link" href="${SITE.repo}/blob/main/src/data.mjs" target="_blank" rel="noopener noreferrer"><span class="about-link__k">内容源</span><span class="about-link__v">src/data.mjs ${icon("arrowUpRight", 15)}</span></a>
          <a class="about-link" href="${SITE.repo}/tree/main/scripts/art" target="_blank" rel="noopener noreferrer"><span class="about-link__k">图解生成</span><span class="about-link__v">scripts/art/ ${icon("arrowUpRight", 15)}</span></a>
          <a class="about-link" href="${SITE.repo}" target="_blank" rel="noopener noreferrer"><span class="about-link__k">源码</span><span class="about-link__v">game-interaction-atlas ${icon("arrowUpRight", 15)}</span></a>
        </div>
        <p class="about-updated">最后更新：${SITE.updated} · 参考链接已逐条访问核对 · 文字与原创图解为编辑整理，不构成行业标准或实验结论。</p>
      </div>
    </div>
  </section>
</main>`;
  return layout({
    title: "图源与方法",
    description: "Game Interaction Atlas 的内容依据、原创图解制作方式、21 份外部参考的版权说明、边界限制与技术实现。",
    canonical: abs("about/"),
    ogImage: "assets/img/og/home.jpg",
    root,
    active: "about",
    main,
  });
}

/* ------------------------------------------------------------------ */
/* 404, SEARCH INDEX, SITEMAP, ROBOTS, LLMS                            */
/* ------------------------------------------------------------------ */
function render404() {
  const root = "/game-interaction-atlas/";
  const main = `<main id="main" class="notfound"><div class="wrap"><p class="kicker">404 <span class="sep">/</span> LOST PLATE</p><h1 class="display">这张图，<span class="muted">不在图鉴里。</span></h1><p class="lead">链接可能已经变更，或者这一页还没有画出来。</p><div class="hero__actions"><a class="btn btn--primary btn--lg" href="${root}">回到图鉴首页 ${icon("arrowRight", 18)}</a><a class="btn btn--ghost btn--lg" href="${root}#skills">查看七种手艺 ${icon("arrowDown", 18)}</a></div></div></main>`;
  return layout({ title: "找不到页面", description: "这张图不在图鉴里。", canonical: abs("404.html"), root, main });
}

function searchIndex() {
  const items = [];
  items.push({ title: "首页 · 把游戏交互讲清楚", tag: "图鉴", desc: SITE.description, href: "index.html", hay: "首页 图鉴 游戏交互 技能 图解 反馈 空间 节奏 叙事 原型" });
  items.push({ title: "图源与方法", tag: "关于", desc: "原创图解、真实参考、边界限制与技术实现。", href: "about/index.html", hay: "图源 方法 版权 原创 参考 旧版 atlas legacy" });
  items.push({ title: "旧版 Game Interaction Atlas", tag: "旧版", desc: "10 个知识层、12 个模式、8 个案例、21 份资料与 20 个工作流。", href: "legacy/index.html", hay: "旧版 知识库 知识层 模式 案例 资料 工作流 评审 清单 实验" });
  for (const s of SKILLS) {
    items.push({
      title: `${s.num} · ${s.title}`,
      tag: s.short,
      desc: s.tagline,
      href: `skills/${s.slug}/index.html`,
      hay: [s.title, s.en, s.short, s.group, s.tagline, s.desc, s.question, ...s.focusTags, ...s.plate.notes.map((n) => n.title + " " + n.text), ...s.steps.map((x) => x.title + " " + x.text), ...s.checklist].join(" "),
    });
    for (const r of s.refs) {
      const ref = REFS[r.id];
      items.push({
        title: ref.title,
        tag: `${s.short} · 参考`,
        desc: r.why,
        href: `skills/${s.slug}/index.html#refs`,
        hay: [ref.title, ref.source, ref.tag, r.why, s.title].join(" "),
      });
    }
  }
  return `window.__SEARCH_INDEX__ = ${JSON.stringify(items)};\n`;
}

function sitemap() {
  const urls = [SITE.url, abs("about/"), ...SKILLS.map((s) => abs(`skills/${s.slug}/`))];
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `  <url><loc>${u}</loc><lastmod>${SITE.updated}</lastmod></url>`).join("\n")}\n</urlset>\n`;
}

function llms() {
  const lines = [
    `# ${SITE.name} · ${SITE.zhName}`,
    "",
    `> ${SITE.description}`,
    "",
    `URL: ${SITE.url}`,
    `Repo: ${SITE.repo}`,
    `Updated: ${SITE.updated}`,
    "",
    "## 页面",
    "",
    "- 首页：七种手艺的视觉索引。",
    "- 关于：图源、原创图解制作方式、边界限制与版权说明。",
    "- 旧版知识库：legacy/index.html（完整保留旧版结构）。",
    "",
    "## 七种手艺",
    "",
    ...SKILLS.map((s) => `- ${s.num} ${s.title}（${s.en}）：${s.tagline} ${abs(`skills/${s.slug}/`)}\n  - 核心图解：${s.plate.title}\n  - 清单：${s.checklist.length} 条；参考：${s.refs.map((r) => REFS[r.id].title).join("；")}`),
    "",
    "## 使用约定",
    "",
    "- 原创图解与文字为编辑整理，是思考框架，不是行业标准或实验结论。",
    "- 外部参考封面仅作导读引用，版权归原作者；请通过原站链接访问。",
    "- 站点无追踪、无外部字体请求；内容源见 src/data.mjs，图解生成脚本见 scripts/art/。",
    "",
  ];
  return lines.join("\n");
}

/* ------------------------------------------------------------------ */
await OUT("index.html", renderHome());
for (let i = 0; i < SKILLS.length; i++) {
  const s = SKILLS[i];
  await mkdir(join(ROOT, "skills", s.slug), { recursive: true });
  await OUT(`skills/${s.slug}/index.html`, renderSkill(s, i));
}
await mkdir(join(ROOT, "about"), { recursive: true });
await OUT("about/index.html", renderAbout());
await OUT("404.html", render404());
await OUT("assets/js/search-index.js", searchIndex());
await OUT("sitemap.xml", sitemap());
await OUT("robots.txt", `User-agent: *\nAllow: /\nSitemap: ${abs("sitemap.xml")}\n`);
await OUT("llms.txt", llms());
console.log("Built home, 7 skill pages, about, 404, search index, sitemap, robots, llms.");
