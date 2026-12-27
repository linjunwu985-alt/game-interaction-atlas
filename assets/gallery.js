(() => {
  "use strict";
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const data = globalThis.ATLAS_VISUAL;
  const knowledge = globalThis.ATLAS || { topics: [], patterns: [], cases: [], sources: [] };
  if (!data) return;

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

  /* Related labels */
  function relatedInfo(ref) {
    if (!ref) return null;
    let list, id, prefix;
    if (ref.startsWith("layer-")) { list = knowledge.topics; id = ref.slice(6); prefix = "知识层"; }
    else if (ref.startsWith("pattern-")) { list = knowledge.patterns; id = ref.slice(8); prefix = "设计模式"; }
    else if (ref.startsWith("case-")) { list = knowledge.cases; id = ref.slice(5); prefix = "团队案例"; }
    else return null;
    const item = list.find(x => x.id === id);
    return item ? { href: `atlas.html#${ref}`, label: `${prefix} · ${item.title}` } : null;
  }

  /* Filters + grid */
  const filtersEl = $("#gallery-filters");
  const gridEl = $("#gallery-grid");
  const countEl = $("#gallery-count");
  const all = data.gallery;
  let activeFilter = "all";

  const catCounts = new Map();
  all.forEach(item => catCounts.set(item.cat, (catCounts.get(item.cat) || 0) + 1));
  const filterDefs = [{ key: "all", label: "全部", count: all.length }, ...data.galleryCats.map(cat => ({ key: cat, label: cat, count: catCounts.get(cat) || 0 }))];
  filtersEl.innerHTML = filterDefs.map(f => `<button class="seg-btn" type="button" data-filter="${f.key}" aria-pressed="${f.key === "all"}">${f.label}<small>${f.count}</small></button>`).join("");

  gridEl.innerHTML = all.map((item, i) => `<button class="g-card" type="button" data-index="${i}" data-slug="${item.slug}" data-cat="${item.cat}" title="查看大图：${item.title}">
      <img src="assets/img/${item.file}" alt="" loading="${i < 6 ? "eager" : "lazy"}" decoding="async" width="1800" height="1200" style="--ratio:${item.ratio}">
      <span class="g-card-go" aria-hidden="true"><svg class="icon"><use href="#i-ne"/></svg></span>
      <span class="g-card-meta"><small>${item.cat}</small><strong>${item.title}</strong></span>
    </button>`).join("");

  const cards = $$(".g-card", gridEl);
  function visibleGalleryIndices() {
    return all.map((item, i) => ({ item, i })).filter(({ item }) => activeFilter === "all" || item.cat === activeFilter).map(({ i }) => i);
  }
  function applyFilter(key) {
    activeFilter = key;
    $$(".seg-btn", filtersEl).forEach(btn => btn.setAttribute("aria-pressed", String(btn.dataset.filter === key)));
    cards.forEach(card => { card.hidden = !(key === "all" || card.dataset.cat === key); });
    const n = visibleGalleryIndices().length;
    countEl.textContent = key === "all" ? `${n} 张图片` : `${key} · ${n} 张`;
  }
  filtersEl.addEventListener("click", event => {
    const btn = event.target.closest("[data-filter]");
    if (!btn) return;
    applyFilter(btn.dataset.filter);
  });

  /* Lightbox */
  const dialog = $("#lightbox");
  const els = {
    image: $("#lb-image"), cat: $("#lb-cat"), title: $("#lb-title"), caption: $("#lb-caption"),
    related: $("#lb-related"), credit: $("#lb-credit"), counter: $("#lb-counter")
  };
  let lbIndex = -1;
  let lastTrigger = null;

  function renderLightbox() {
    const item = all[lbIndex];
    if (!item) return;
    const list = visibleGalleryIndices();
    const pos = Math.max(0, list.indexOf(lbIndex));
    els.image.src = `assets/img/${item.file}`;
    els.image.alt = `${item.title}：${item.caption}`;
    els.cat.textContent = item.cat;
    els.title.textContent = item.title;
    els.caption.textContent = item.caption;
    els.counter.textContent = `${pos + 1} / ${list.length}`;
    const rel = relatedInfo(item.related);
    els.related.innerHTML = rel ? `<a class="text-link" href="${rel.href}">${rel.label} <svg class="icon" aria-hidden="true"><use href="#i-ne"/></svg></a>` : "";
    const c = item.credit;
    if (c.source === "Wikimedia Commons") {
      els.credit.innerHTML = `图片：${c.author} · <a href="${c.licenseUrl}" target="_blank" rel="noopener noreferrer">${c.license}</a> · <a href="${c.url}" target="_blank" rel="noopener noreferrer">Wikimedia Commons</a>（已裁切缩放）`;
    } else {
      els.credit.innerHTML = `摄影图片：Unsplash · <a href="${c.licenseUrl}" target="_blank" rel="noopener noreferrer">Unsplash License</a> · 氛围示意，非游戏截图`;
    }
  }
  function openLightbox(index, updateHash = true) {
    if (!dialog || index < 0 || index >= all.length) return;
    lbIndex = index;
    if (!dialog.open) {
      lastTrigger = document.activeElement instanceof HTMLElement ? document.activeElement : null;
      renderLightbox();
      dialog.showModal();
    } else {
      renderLightbox();
    }
    if (updateHash) history.replaceState(null, "", `#photo-${all[lbIndex].slug}`);
  }
  function stepLightbox(delta) {
    const list = visibleGalleryIndices();
    if (!list.length) return;
    const pos = list.indexOf(lbIndex);
    const nextPos = (pos + delta + list.length) % list.length;
    openLightbox(list[nextPos]);
  }
  function closeLightbox() {
    if (!dialog?.open) return;
    dialog.close();
  }
  gridEl.addEventListener("click", event => {
    const card = event.target.closest(".g-card");
    if (!card) return;
    openLightbox(Number(card.dataset.index));
  });
  dialog?.addEventListener("click", event => {
    if (event.target === dialog) closeLightbox();
    if (event.target.closest("[data-lb-close]")) closeLightbox();
    if (event.target.closest("[data-lb-prev]")) stepLightbox(-1);
    if (event.target.closest("[data-lb-next]")) stepLightbox(1);
  });
  dialog?.addEventListener("keydown", event => {
    if (event.key === "ArrowLeft") { event.preventDefault(); stepLightbox(-1); }
    if (event.key === "ArrowRight") { event.preventDefault(); stepLightbox(1); }
  });
  dialog?.addEventListener("close", () => {
    const slug = all[lbIndex]?.slug;
    if (location.hash.startsWith("#photo-")) history.replaceState(null, "", location.pathname + location.search);
    const trigger = slug ? gridEl.querySelector(`.g-card[data-slug="${slug}"]`) : lastTrigger;
    if (trigger && !trigger.hidden) trigger.focus();
  });

  function syncFromHash() {
    const hash = location.hash;
    if (hash.startsWith("#photo-")) {
      const slug = hash.slice(7);
      const idx = all.findIndex(item => item.slug === slug);
      if (idx >= 0) {
        if (activeFilter !== "all" && !(activeFilter === all[idx].cat)) applyFilter("all");
        openLightbox(idx, false);
      }
    } else if (dialog?.open) {
      dialog.close();
    }
  }
  window.addEventListener("hashchange", syncFromHash);

  applyFilter("all");
  syncFromHash();
})();
