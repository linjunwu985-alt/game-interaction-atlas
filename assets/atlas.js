(() => {
  "use strict";
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const D = globalThis.ATLAS;
  const V = globalThis.ATLAS_VISUAL;
  if (!D || !V) return;

  const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const topicById = new Map(D.topics.map(x => [x.id, x]));
  const patternById = new Map(D.patterns.map(x => [x.id, x]));
  const sourceById = new Map(D.sources.map(x => [x.id, x]));
  const tagClass = { "研究": "blue", "官方规范": "green", "行业方法": "violet", "开源文档": "amber", "开发者原文": "cyan", "设备官方说明": "neutral" };

  const tabMeta = {
    layers: { label: "知识层", count: D.topics.length, panel: "panel-layers", tab: "tab-layers" },
    patterns: { label: "设计模式", count: D.patterns.length, panel: "panel-patterns", tab: "tab-patterns" },
    cases: { label: "团队案例", count: D.cases.length, panel: "panel-cases", tab: "tab-cases" },
    sources: { label: "原始资料", count: D.sources.length, panel: "panel-sources", tab: "tab-sources" }
  };
  const typeToTab = { layer: "layers", pattern: "patterns", case: "cases" };
  const typeToHash = { layer: "layer", pattern: "pattern", case: "case" };
  const typeToName = { layer: "知识层", pattern: "设计模式", case: "团队案例" };
  const typeToArray = { layer: D.topics, pattern: D.patterns, case: D.cases };

  /* Header + progress */
  const header = $("[data-header]");
  const progress = $(".scroll-progress");
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const y = window.scrollY || 0;
      const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      header?.classList.toggle("is-scrolled", y > 8);
      if (progress) progress.style.width = `${Math.min(100, (y / max) * 100)}%`;
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Render grids ---------- */
  const goIcon = `<span class="lib-go" aria-hidden="true"><svg class="icon"><use href="#i-ne"/></svg></span>`;
  $("#layers-grid").innerHTML = D.topics.map(t => `<a class="lib-card" href="atlas.html#layer-${t.id}" data-open="layer" data-id="${t.id}" aria-haspopup="dialog">
      <span class="lib-thumb"><img src="assets/img/${V.layerImages[t.id]}" alt="" loading="lazy" width="1800" height="1200"></span>
      <span class="lib-body"><span class="lib-kicker">${esc(t.no)}<i>· 知识层</i></span><h3>${esc(t.title)}</h3><p>${esc(t.desc)}</p></span>
      ${goIcon}
    </a>`).join("");

  $("#patterns-grid").innerHTML = D.patterns.map((p, i) => `<a class="lib-card" href="atlas.html#pattern-${p.id}" data-open="pattern" data-id="${p.id}" aria-haspopup="dialog">
      <span class="lib-top"><span class="tag-chip blue">${esc(p.tag)}</span><span class="kicker">${String(i + 1).padStart(2, "0")} / ${D.patterns.length}</span></span>
      <span class="lib-body"><h3>${esc(p.title)}</h3><p>${esc(p.desc)}</p><span class="lib-when"><b>适用</b>${esc(p.when)}</span></span>
    </a>`).join("");

  $("#cases-grid").innerHTML = D.cases.map(c => `<a class="lib-card" href="atlas.html#case-${c.id}" data-open="case" data-id="${c.id}" aria-haspopup="dialog">
      <span class="lib-thumb"><img src="assets/img/${V.caseImages[c.id]}" alt="" loading="lazy" width="1800" height="1200"></span>
      <span class="lib-body"><span class="lib-kicker">${esc(c.tag)}<i>· ${esc(c.org.split(" · ")[0])}</i></span><h3>${esc(c.title)}</h3><p>${esc(c.desc)}</p></span>
      ${goIcon}
    </a>`).join("");

  $("#sources-list").innerHTML = D.sources.map(s => `<a class="source-row" href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">
      <span class="source-main">
        <span class="source-meta"><span class="tag-chip ${tagClass[s.tag] || "neutral"}">${esc(s.tag)}</span><span>${esc(s.org)}</span></span>
        <h3>${esc(s.title)}</h3>
        <p>${esc(s.desc)}</p>
      </span>
      <span class="source-out">原文 <svg class="icon" aria-hidden="true"><use href="#i-ne"/></svg></span>
    </a>`).join("");

  /* ---------- Tabs ---------- */
  const tabsEl = $("#atlas-tabs");
  const tabButtons = $$("[role='tab']", tabsEl);
  const countEl = $("#atlas-count");
  let state = { tab: "layers", trigger: null, openType: null, openId: null };

  function setTab(tab, { hash = false } = {}) {
    if (!tabMeta[tab]) tab = "layers";
    state.tab = tab;
    tabButtons.forEach(btn => {
      const selected = btn.dataset.tab === tab;
      btn.setAttribute("aria-selected", String(selected));
      btn.tabIndex = selected ? 0 : -1;
    });
    Object.entries(tabMeta).forEach(([key, meta]) => {
      const panel = document.getElementById(meta.panel);
      if (panel) panel.hidden = key !== tab;
    });
    countEl.textContent = `${tabMeta[tab].count} 个${tabMeta[tab].label}`;
    if (hash) history.replaceState(null, "", `#${tab}`);
  }
  tabsEl.addEventListener("click", event => {
    const btn = event.target.closest("[role='tab']");
    if (!btn) return;
    setTab(btn.dataset.tab, { hash: true });
  });
  tabsEl.addEventListener("keydown", event => {
    const current = event.target.closest("[role='tab']");
    if (!current) return;
    const idx = tabButtons.indexOf(current);
    let next = null;
    if (event.key === "ArrowRight") next = (idx + 1) % tabButtons.length;
    if (event.key === "ArrowLeft") next = (idx - 1 + tabButtons.length) % tabButtons.length;
    if (event.key === "Home") next = 0;
    if (event.key === "End") next = tabButtons.length - 1;
    if (next === null) return;
    event.preventDefault();
    tabButtons[next].focus();
    setTab(tabButtons[next].dataset.tab, { hash: true });
  });

  /* ---------- Item dialog ---------- */
  const dialog = $("#item-dialog");
  const contentEl = $("#item-content");
  const imageEl = $("#item-image");
  const mediaCapEl = $("#item-media-cap");

  const refsHtml = ids => `<div class="d-refs">${ids.map(id => {
    const s = sourceById.get(id);
    if (!s) return "";
    return `<a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer"><small>${esc(s.tag)} · ${esc(s.org)}</small><span>${esc(s.title)}</span><svg class="icon" aria-hidden="true"><use href="#i-ne"/></svg></a>`;
  }).join("")}</div>`;
  const block = (label, html, cls = "") => `<div class="d-block ${cls}"><div class="d-label">${label}</div>${html}</div>`;
  const para = text => `<p>${esc(text)}</p>`;
  const chip = (type, item) => `<a class="d-chip" href="atlas.html#${typeToHash[type]}-${item.id}" data-open="${type}" data-id="${item.id}">${esc(item.title)}<svg class="icon" aria-hidden="true"><use href="#i-ne"/></svg></a>`;
  const chipsBlock = (label, type, items) => items.length ? block(label, `<div class="d-chips">${items.map(t => chip(type, t)).join("")}</div>`) : "";

  function renderItem(type, id) {
    const list = typeToArray[type];
    const item = list.find(x => x.id === id);
    if (!item) return false;
    const idx = list.indexOf(item);
    const prev = list[(idx - 1 + list.length) % list.length];
    const next = list[(idx + 1) % list.length];
    let body = "";
    let mediaCap = "";
    if (type === "layer") {
      imageEl.src = `assets/img/${V.layerImages[item.id]}`;
      imageEl.alt = `${item.title} 概念摄影`;
      mediaCap = `<b>知识层 ${esc(item.no)} · 概念摄影</b>氛围示意，非游戏截图`;
      const relatedPatterns = D.patterns.filter(p => p.topics.includes(item.id));
      const relatedCases = D.cases.filter(c => c.topics.includes(item.id));
      body = `
        <div class="kicker">知识层 ${esc(item.no)} / ${D.topics.length}</div>
        <h2 id="item-title">${esc(item.title)}</h2>
        <p class="item-intro">${esc(item.desc)}</p>
        ${block("设计判断", para(item.call), "lead")}
        ${block("工作示例", para(item.example), "good")}
        ${block("常见反例", para(item.trap), "warn")}
        ${block("如何验证", para(item.test), "info")}
        ${block("可复用要点", `<ul class="d-points">${item.keys.map((k, i) => `<li><span>${String(i + 1).padStart(2, "0")}</span>${esc(k)}</li>`).join("")}</ul>`)}
        ${chipsBlock("相关模式", "pattern", relatedPatterns)}
        ${chipsBlock("相关案例", "case", relatedCases)}
        ${block("原始资料", refsHtml(item.refs))}`;
    } else if (type === "pattern") {
      const firstTopic = topicById.get(item.topics[0]);
      imageEl.src = `assets/img/${V.layerImages[firstTopic.id]}`;
      imageEl.alt = `${firstTopic.title} 概念摄影`;
      mediaCap = `<b>对应知识层 · ${esc(firstTopic.title)}</b>概念摄影，氛围示意`;
      const relatedTopics = item.topics.map(tid => topicById.get(tid)).filter(Boolean);
      const relatedCases = D.cases.filter(c => c.patterns.includes(item.id));
      body = `
        <div class="kicker">设计模式 ${String(idx + 1).padStart(2, "0")} / ${D.patterns.length} · ${esc(item.tag)}</div>
        <h2 id="item-title">${esc(item.title)}</h2>
        <p class="item-intro">${esc(item.desc)}</p>
        ${block("适用情境", para(item.when), "lead")}
        ${block("怎样设计", para(item.how), "good")}
        ${block("避免误用", para(item.trap), "warn")}
        ${block("验收方式", para(item.test), "info")}
        ${chipsBlock("相关知识", "layer", relatedTopics)}
        ${chipsBlock("相关案例", "case", relatedCases)}
        ${block("原始资料", refsHtml(item.refs))}`;
    } else {
      imageEl.src = `assets/img/${V.caseImages[item.id]}`;
      imageEl.alt = item.id === "c-access" ? "Xbox Adaptive Controller 展示照片" : `${item.title} 概念摄影`;
      mediaCap = item.id === "c-access"
        ? `<b>示意图片 · Xbox Adaptive Controller</b>Geni · CC BY-SA 4.0 · Wikimedia Commons`
        : `<b>${esc(item.title)} · 概念摄影</b>氛围示意，非游戏截图`;
      const relatedTopics = item.topics.map(tid => topicById.get(tid)).filter(Boolean);
      const relatedPatterns = item.patterns.map(pid => patternById.get(pid)).filter(Boolean);
      body = `
        <div class="kicker">团队案例 · ${esc(item.tag)}</div>
        <h2 id="item-title">${esc(item.title)}</h2>
        <p class="item-feature">${esc(item.desc)}</p>
        <p class="item-intro">${esc(item.org)}</p>
        ${block("公开事实", para(item.fact), "lead")}
        ${block("可迁移判断", para(item.insight), "good")}
        ${block("建议验证", para(item.test), "info")}
        ${block("证据边界", para(item.limit), "limit")}
        ${chipsBlock("相关知识", "layer", relatedTopics)}
        ${chipsBlock("相关模式", "pattern", relatedPatterns)}
        ${block("原始资料", refsHtml([item.ref]))}`;
    }
    mediaCapEl.innerHTML = mediaCap;
    contentEl.innerHTML = `${body}
      <div class="item-foot">
        <span>${typeToName[type]} · ${String(idx + 1).padStart(2, "0")} / ${String(list.length).padStart(2, "0")}</span>
        <div class="item-nav">
          <button class="btn btn-ghost btn-sm" type="button" data-item-nav="prev" data-type="${type}" data-id="${prev.id}">上一个</button>
          <button class="btn btn-ghost btn-sm" type="button" data-item-nav="next" data-type="${type}" data-id="${next.id}">下一个</button>
        </div>
      </div>`;
    return true;
  }

  function openItem(type, id, { hash = true, rememberTrigger = false } = {}) {
    if (!typeToArray[type]) return;
    if (!typeToArray[type].some(x => x.id === id)) return;
    if (rememberTrigger) state.trigger = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    const tab = typeToTab[type];
    if (state.tab !== tab) setTab(tab, { hash: false });
    if (!renderItem(type, id)) return;
    state.openType = type;
    state.openId = id;
    contentEl.scrollTop = 0;
    const titleEl = $("#item-title", contentEl);
    titleEl?.setAttribute("tabindex", "-1");
    const wasOpen = dialog.open;
    if (!wasOpen) dialog.showModal();
    else titleEl?.focus({ preventScroll: true });
    if (hash) history.replaceState(null, "", `#${typeToHash[type]}-${id}`);
  }

  function closeItem() {
    if (dialog.open) dialog.close();
  }

  document.addEventListener("click", event => {
    const opener = event.target.closest("[data-open]");
    if (opener) {
      event.preventDefault();
      const inDialog = !!opener.closest("#item-dialog");
      openItem(opener.dataset.open, opener.dataset.id, { hash: true, rememberTrigger: !inDialog && !dialog.open });
      return;
    }
    const navBtn = event.target.closest("[data-item-nav]");
    if (navBtn) {
      openItem(navBtn.dataset.type, navBtn.dataset.id, { hash: true });
      return;
    }
    if (event.target.closest("[data-item-close]")) closeItem();
    if (event.target === dialog) closeItem();
  });

  dialog.addEventListener("close", () => {
    const wasOpen = state.openType !== null;
    state.openType = null;
    state.openId = null;
    if (location.hash.startsWith("#layer-") || location.hash.startsWith("#pattern-") || location.hash.startsWith("#case-")) {
      history.replaceState(null, "", `#${state.tab}`);
    }
    if (wasOpen && state.trigger && document.contains(state.trigger)) {
      const target = state.trigger;
      state.trigger = null;
      if (!target.closest("[hidden]")) target.focus({ preventScroll: true });
    } else {
      state.trigger = null;
    }
  });

  /* ---------- Hash sync ---------- */
  function readHash() {
    const h = decodeURIComponent(location.hash.replace(/^#/, ""));
    if (Object.hasOwn(tabMeta, h)) return { tab: h, type: null, id: null };
    for (const type of ["layer", "pattern", "case"]) {
      const prefix = `${type}-`;
      if (h.startsWith(prefix)) return { tab: typeToTab[type], type, id: h.slice(prefix.length) };
    }
    return { tab: "layers", type: null, id: null };
  }
  let syncing = false;
  function syncFromHash() {
    syncing = true;
    const r = readHash();
    if (r.type) {
      setTab(r.tab, { hash: false });
      if (!openItem(r.type, r.id, { hash: false, rememberTrigger: false })) setTab("layers", { hash: false });
    } else {
      if (dialog.open) dialog.close();
      setTab(r.tab, { hash: false });
    }
    syncing = false;
  }
  window.addEventListener("hashchange", () => {
    if (syncing) return;
    syncFromHash();
  });

  setTab("layers", { hash: false });
  syncFromHash();
  if (location.hash.startsWith("#credits")) {
    const target = document.getElementById("credits");
    if (target) target.scrollIntoView();
  }
})();
