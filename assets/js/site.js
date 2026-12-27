/* Site interactions: theme, navigation, search, lightbox, checklists, reveal. */
(() => {
  const doc = document.documentElement;
  doc.classList.add("js");
  const root = doc.dataset.root || "";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const $ = (sel, scope = document) => scope.querySelector(sel);
  const $$ = (sel, scope = document) => Array.from(scope.querySelectorAll(sel));

  /* ---------------- toast ---------------- */
  const toastEl = $("#toast");
  let toastTimer = 0;
  function toast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.classList.add("is-visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toastEl.classList.remove("is-visible"), 2300);
  }

  /* ---------------- theme ---------------- */
  const themeMeta = $('meta[name="theme-color"]');
  function syncThemeMeta() {
    if (themeMeta) themeMeta.setAttribute("content", doc.dataset.theme === "light" ? "#fafaf9" : "#090a0e");
  }
  syncThemeMeta();
  $$("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = doc.dataset.theme === "light" ? "dark" : "light";
      doc.dataset.theme = next;
      try { localStorage.setItem("gia-theme", next); } catch (e) { /* ignore */ }
      syncThemeMeta();
      btn.setAttribute("aria-label", next === "light" ? "切换到深色主题" : "切换到浅色主题");
    });
  });

  /* ---------------- header scrolled ---------------- */
  const header = $("#site-header");
  const onHeaderScroll = () => {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 12);
  };
  onHeaderScroll();
  window.addEventListener("scroll", onHeaderScroll, { passive: true });

  /* ---------------- mobile menu ---------------- */
  const menuToggle = $("[data-menu-toggle]");
  const mobileNav = $("#mobile-nav");
  function setMenu(open) {
    if (!menuToggle || !mobileNav) return;
    menuToggle.setAttribute("aria-expanded", String(open));
    mobileNav.hidden = !open;
    document.body.classList.toggle("no-scroll", open);
    if (header) header.classList.toggle("menu-open", open);
    menuToggle.setAttribute("aria-label", open ? "关闭菜单" : "打开菜单");
    if (open) {
      const first = mobileNav.querySelector("a, button");
      if (first) first.focus({ preventScroll: true });
    }
  }
  if (menuToggle && mobileNav) {
    menuToggle.addEventListener("click", () => setMenu(mobileNav.hidden));
    const closeBtn = $("[data-menu-close]", mobileNav);
    if (closeBtn) closeBtn.addEventListener("click", () => { setMenu(false); menuToggle.focus(); });
    $$("a", mobileNav).forEach((a) => a.addEventListener("click", () => setMenu(false)));
    window.addEventListener("resize", () => { if (window.innerWidth > 960 && !mobileNav.hidden) setMenu(false); }, { passive: true });
  }

  /* ---------------- scroll ruler, read progress, to-top ---------------- */
  const ruler = $("#scroll-ruler");
  const rulerTicks = ruler ? $$("span", ruler) : [];
  const readProgress = $("#read-progress");
  const toTop = $("#to-top");
  let scrollRaf = 0;
  function onScrollFrame() {
    scrollRaf = 0;
    const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const p = Math.max(0, Math.min(1, window.scrollY / max));
    if (ruler) {
      const on = Math.round(p * (rulerTicks.length - 1));
      rulerTicks.forEach((tick, i) => tick.classList.toggle("is-on", i <= on && window.scrollY > 4));
    }
    if (readProgress) readProgress.style.setProperty("--progress", p.toFixed(4));
    if (toTop) toTop.classList.toggle("is-visible", window.scrollY > 560);
  }
  const scheduleScroll = () => { if (!scrollRaf) scrollRaf = requestAnimationFrame(onScrollFrame); };
  onScrollFrame();
  window.addEventListener("scroll", scheduleScroll, { passive: true });
  window.addEventListener("resize", scheduleScroll, { passive: true });
  if (toTop) toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: reduceMotion.matches ? "auto" : "smooth" }));

  /* ---------------- reveal on scroll ---------------- */
  const revealEls = $$(".reveal");
  if (revealEls.length) {
    if (!("IntersectionObserver" in window) || reduceMotion.matches) {
      revealEls.forEach((el) => el.classList.add("is-visible"));
    } else {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08, rootMargin: "0px 0px -6% 0px" });
      revealEls.forEach((el) => io.observe(el));
    }
  }

  /* ---------------- hero rotating keyword ---------------- */
  const keyword = $("#hero-keyword");
  if (keyword) {
    const words = $$("span", keyword);
    let index = 0, timer = 0, paused = false, inView = true;
    const setIndex = (next) => {
      index = (next + words.length) % words.length;
      words.forEach((w, i) => {
        w.dataset.position = i === index ? "current" : i === (index + words.length - 1) % words.length ? "out" : "next";
        if (i === index) w.removeAttribute("aria-hidden"); else w.setAttribute("aria-hidden", "true");
      });
      keyword.setAttribute("aria-label", `切换关键词，当前为${words[index].textContent}`);
    };
    const stop = () => { window.clearTimeout(timer); timer = 0; };
    const schedule = () => {
      stop();
      if (paused || reduceMotion.matches || document.hidden || !inView) return;
      timer = window.setTimeout(() => { setIndex(index + 1); schedule(); }, 2700);
    };
    keyword.addEventListener("click", () => { setIndex(index + 1); schedule(); });
    keyword.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") { paused = true; stop(); } });
    keyword.addEventListener("pointerleave", () => { paused = false; schedule(); });
    keyword.addEventListener("focus", () => { paused = true; stop(); });
    keyword.addEventListener("blur", () => { paused = false; schedule(); });
    document.addEventListener("visibilitychange", schedule);
    if (reduceMotion.addEventListener) reduceMotion.addEventListener("change", schedule);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver((entries) => { inView = entries.some((e) => e.isIntersecting); schedule(); }, { threshold: 0.15 }).observe(keyword);
    }
    schedule();
  }

  /* ---------------- search dialog ---------------- */
  const searchDialog = $("#search-dialog");
  const searchInput = $("#search-input");
  const searchResults = $("#search-results");
  const searchMeta = $("#search-meta");
  const searchEmpty = $("#search-empty");
  const searchData = Array.isArray(window.__SEARCH_INDEX__) ? window.__SEARCH_INDEX__ : [];
  let searchActive = -1, searchItems = [], lastSearchTrigger = null;

  const escapeHtml = (value = "") => String(value).replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
  const norm = (s = "") => String(s).toLowerCase().normalize("NFKC");

  function renderSearch(raw = "") {
    const q = norm(raw.trim());
    if (!searchResults) return;
    if (!q) {
      searchItems = searchData.filter((item) => item.href.startsWith("skills/") && !String(item.tag).includes("参考"));
      if (searchData[0]) searchItems = [searchData[0], ...searchItems, ...searchData.filter((i) => i.href === "about/index.html" || i.href.startsWith("legacy/"))];
    } else {
      const tokens = q.split(/\s+/).filter(Boolean);
      searchItems = searchData.filter((item) => {
        const hay = norm(item.hay + " " + item.title + " " + item.tag);
        return tokens.every((t) => hay.includes(t));
      }).sort((a, b) => {
        const at = norm(a.title), bt = norm(b.title);
        const as = at.includes(q) ? 2 : 0, bs = bt.includes(q) ? 2 : 0;
        return bs - as;
      });
    }
    searchItems = searchItems.slice(0, 14);
    searchActive = searchItems.length ? 0 : -1;
    if (searchMeta) searchMeta.textContent = q ? `找到 ${searchItems.length} 条结果` : "推荐入口 · 输入关键词搜索 7 门手艺与 21 份参考";
    if (searchEmpty) searchEmpty.hidden = searchItems.length > 0;
    searchResults.innerHTML = searchItems.map((item, i) => `
      <li class="search-result${i === 0 ? " is-active" : ""}" role="option" id="search-option-${i}" aria-selected="${i === 0}">
        <a href="${escapeHtml(root + item.href)}">
          <span class="search-result__tag">${escapeHtml(item.tag)}</span>
          <span class="search-result__body">
            <span class="search-result__title">${escapeHtml(item.title)}</span>
            <span class="search-result__desc">${escapeHtml(item.desc || "")}</span>
          </span>
          <svg class="icon search-result__arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
        </a>
      </li>`).join("");
  }
  function setSearchActive(next) {
    const nodes = searchResults ? $$(".search-result", searchResults) : [];
    if (!nodes.length) { searchActive = -1; return; }
    searchActive = (next + nodes.length) % nodes.length;
    nodes.forEach((node, i) => {
      const on = i === searchActive;
      node.classList.toggle("is-active", on);
      node.setAttribute("aria-selected", String(on));
      if (on) {
        searchInput && searchInput.setAttribute("aria-activedescendant", `search-option-${i}`);
        node.scrollIntoView({ block: "nearest" });
      }
    });
  }
  function openSearch(trigger) {
    if (!searchDialog) return;
    lastSearchTrigger = trigger || document.activeElement;
    if (!searchDialog.open) searchDialog.showModal();
    document.body.classList.add("no-scroll");
    if (searchInput) { searchInput.value = ""; }
    renderSearch("");
    if (searchInput) searchInput.focus({ preventScroll: true });
  }
  function closeSearch() {
    if (searchDialog && searchDialog.open) searchDialog.close();
  }
  if (searchDialog && searchInput && searchResults) {
    $$("[data-search-open]").forEach((btn) => btn.addEventListener("click", () => openSearch(btn)));
    $$("[data-search-close]", searchDialog).forEach((btn) => btn.addEventListener("click", closeSearch));
    searchInput.addEventListener("input", () => { renderSearch(searchInput.value); });
    searchInput.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown") { e.preventDefault(); setSearchActive(searchActive + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); setSearchActive(searchActive - 1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        const link = searchResults.querySelectorAll(".search-result a")[searchActive < 0 ? 0 : searchActive];
        if (link) link.click();
      }
    });
    searchResults.addEventListener("mousemove", (e) => {
      const li = e.target.closest(".search-result");
      if (!li) return;
      const nodes = $$(".search-result", searchResults);
      const idx = nodes.indexOf(li);
      if (idx >= 0 && idx !== searchActive) {
        searchActive = idx;
        nodes.forEach((node, i) => {
          const on = i === searchActive;
          node.classList.toggle("is-active", on);
          node.setAttribute("aria-selected", String(on));
        });
      }
    });
    searchDialog.addEventListener("click", (e) => { if (e.target === searchDialog) closeSearch(); });
    searchDialog.addEventListener("close", () => {
      document.body.classList.remove("no-scroll");
      searchInput.removeAttribute("aria-activedescendant");
      if (lastSearchTrigger && document.contains(lastSearchTrigger)) lastSearchTrigger.focus({ preventScroll: true });
    });
  }
  document.addEventListener("keydown", (e) => {
    const target = e.target;
    const typing = target && (target.tagName === "INPUT" || target.tagName === "TEXTAREA" || target.isContentEditable);
    if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
      e.preventDefault();
      if (searchDialog && searchDialog.open) closeSearch(); else openSearch(document.activeElement);
      return;
    }
    if (e.key === "/" && !typing && !e.metaKey && !e.ctrlKey && !e.altKey) {
      if (searchDialog && !searchDialog.open) { e.preventDefault(); openSearch(document.activeElement); }
      return;
    }
    if (e.key === "Escape") {
      if (mobileNav && !mobileNav.hidden) { setMenu(false); if (menuToggle) menuToggle.focus(); }
    }
  });

  /* ---------------- lightbox ---------------- */
  const lightbox = $("#lightbox");
  const lightboxImg = $("#lightbox-img");
  const lightboxCaption = $("#lightbox-caption");
  let lastZoomTrigger = null;
  if (lightbox && lightboxImg) {
    $$("[data-zoom]").forEach((trigger) => {
      trigger.addEventListener("click", () => {
        lastZoomTrigger = trigger;
        lightboxImg.src = trigger.dataset.zoomSrc || "";
        lightboxImg.alt = trigger.dataset.zoomAlt || "";
        if (lightboxCaption) lightboxCaption.textContent = trigger.dataset.zoomCaption || "";
        if (!lightbox.open) lightbox.showModal();
        document.body.classList.add("no-scroll");
      });
    });
    const closeLightbox = () => { if (lightbox.open) lightbox.close(); };
    $$("[data-lightbox-close]", lightbox).forEach((btn) => btn.addEventListener("click", closeLightbox));
    lightbox.addEventListener("click", (e) => { if (e.target === lightbox) closeLightbox(); });
    lightbox.addEventListener("close", () => {
      document.body.classList.remove("no-scroll");
      if (lastZoomTrigger && document.contains(lastZoomTrigger)) lastZoomTrigger.focus({ preventScroll: true });
    });
  }

  /* ---------------- checklist ---------------- */
  const checkList = $("#check-list");
  if (checkList) {
    const slug = checkList.dataset.checklist || "skill";
    const total = Number(checkList.dataset.count || 0);
    const storageKey = `gia-checklist:${slug}`;
    const boxes = $$('input[type="checkbox"]', checkList);
    const countEl = $("#checklist-count");
    const barEl = $("#checklist-bar");
    const barFill = barEl ? barEl.querySelector("span") : null;
    const doneEl = $("#checklist-done");
    const title = ($("#skill-title")?.textContent || "验收清单").trim();
    let toastId = 0;

    const readState = () => {
      try {
        const raw = JSON.parse(localStorage.getItem(storageKey) || "[]");
        return Array.isArray(raw) ? raw : [];
      } catch (e) { return []; }
    };
    const saveState = () => {
      try {
        const checked = boxes.map((b, i) => (b.checked ? i : -1)).filter((i) => i >= 0);
        localStorage.setItem(storageKey, JSON.stringify(checked));
      } catch (e) { /* storage unavailable — checklist still works in-memory */ }
    };
    const update = () => {
      const done = boxes.filter((b) => b.checked).length;
      const pct = total ? Math.round((done / total) * 100) : 0;
      if (countEl) countEl.textContent = `${done} / ${total}`;
      if (barFill) barFill.style.width = pct + "%";
      if (barEl) barEl.setAttribute("aria-valuenow", String(done));
      if (doneEl) doneEl.hidden = !(total > 0 && done === total);
    };
    const initial = new Set(readState());
    boxes.forEach((b, i) => { b.checked = initial.has(i); });
    boxes.forEach((b) => b.addEventListener("change", () => { saveState(); update(); }));
    update();

    const resetBtn = $("#checklist-reset");
    if (resetBtn) resetBtn.addEventListener("click", () => {
      boxes.forEach((b) => { b.checked = false; });
      saveState(); update();
      toast("已重置勾选");
    });

    const copyBtn = $("#checklist-copy");
    if (copyBtn) copyBtn.addEventListener("click", async () => {
      const lines = boxes.map((b, i) => `- [${b.checked ? "x" : " "}] ${b.closest("label")?.querySelector(".check-text")?.textContent?.trim() || ""}`);
      const md = `## 验收清单 · ${title}\n\n${lines.join("\n")}\n`;
      let ok = false;
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(md);
          ok = true;
        }
      } catch (e) { ok = false; }
      if (!ok) {
        const ta = document.createElement("textarea");
        ta.value = md;
        ta.setAttribute("readonly", "");
        ta.style.cssText = "position:fixed;left:-9999px;top:0;opacity:0;";
        document.body.appendChild(ta);
        ta.select();
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        ta.remove();
      }
      toast(ok ? "已复制 Markdown 清单" : "复制失败，请手动选择文本复制");
    });
  }
})();
