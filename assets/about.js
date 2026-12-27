(() => {
  "use strict";
  const $ = (sel, root = document) => root.querySelector(sel);
  const data = globalThis.ATLAS_VISUAL;
  const listEl = $("#credit-list");

  if (listEl && data) {
    listEl.innerHTML = data.gallery.map(item => {
      const c = item.credit;
      const credit = c.source === "Wikimedia Commons"
        ? `摄影：${c.author} · <a href="${c.licenseUrl}" target="_blank" rel="noopener noreferrer">${c.license}</a> · <a href="${c.url}" target="_blank" rel="noopener noreferrer">Wikimedia Commons</a>（已裁切缩放）`
        : `图片：Unsplash · <a href="${c.licenseUrl}" target="_blank" rel="noopener noreferrer">Unsplash License</a>`;
      return `<div class="credit-row">
        <img src="assets/img/${item.file}" alt="" loading="lazy" decoding="async" width="58" height="44">
        <div><strong>${item.title} <span style="color:var(--text-4);font-weight:450">· ${item.cat}</span></strong><small>${credit}</small></div>
      </div>`;
    }).join("");
  }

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
})();
