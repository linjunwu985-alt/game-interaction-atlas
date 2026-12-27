(() => {
  "use strict";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  /* ---------- Header, scroll progress, reveal ---------- */
  const header = $("[data-header]");
  const progress = $(".scroll-progress");
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const y = window.scrollY || 0;
      const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      header?.classList.toggle("is-scrolled", y > 12);
      if (progress) progress.style.width = `${Math.min(100, (y / max) * 100)}%`;
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  document.documentElement.classList.toggle("has-snap", !reduceMotion.matches);

  const revealEls = $$(".reveal");
  if (reduceMotion.matches || !("IntersectionObserver" in window)) {
    revealEls.forEach(el => el.classList.add("is-visible"));
  } else {
    const revealObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(el => revealObserver.observe(el));
  }

  /* ---------- Scene index ---------- */
  const scenes = $$(".scene[id]");
  const sceneLinks = $$("[data-scene-link]");
  if (scenes.length && sceneLinks.length && "IntersectionObserver" in window) {
    const sceneObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const id = entry.target.id;
        sceneLinks.forEach(link => {
          if (link.dataset.sceneLink === id) link.setAttribute("aria-current", "true");
          else link.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px", threshold: 0 });
    scenes.forEach(scene => sceneObserver.observe(scene));
  }

  $$("a[data-scroll]").forEach(link => {
    link.addEventListener("click", event => {
      const id = link.getAttribute("href");
      if (!id || !id.startsWith("#")) return;
      const target = document.getElementById(id.slice(1));
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({ behavior: reduceMotion.matches ? "auto" : "smooth", block: "start" });
      history.replaceState(null, "", id);
    });
  });

  /* ---------- Hero dot field (echoes linjun-blog's cobalt kinetic field) ---------- */
  const canvas = $("#hero-field");
  const hero = $(".hero-scene");
  if (canvas && hero) {
    const ctx = canvas.getContext("2d");
    if (ctx) {
      let width = 0, height = 0, dpr = 1, dots = [], raf = 0, running = false;
      const pointer = { x: .5, y: .5, tx: .5, ty: .5 };
      function setup() {
        const rect = hero.getBoundingClientRect();
        width = Math.max(1, rect.width);
        height = Math.max(1, rect.height);
        dpr = Math.min(window.devicePixelRatio || 1, 1.6);
        canvas.width = Math.round(width * dpr);
        canvas.height = Math.round(height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const count = Math.max(34, Math.min(84, Math.round(width / 20)));
        dots = Array.from({ length: count }, (_, i) => {
          const seed = (i * 9301 + 49297) % 233280;
          const r1 = seed / 233280;
          const r2 = ((i * 4177 + 12345) % 100000) / 100000;
          const r3 = ((i * 7919 + 104729) % 9973) / 9973;
          return {
            x: r1 * width,
            y: r2 * height,
            r: .7 + r3 * 1.7,
            vx: (r3 - .5) * .12,
            vy: (r1 - .5) * .09,
            a: .14 + r3 * .42,
            hue: i % 7 === 0 ? "190, 230, 255" : "139, 165, 255"
          };
        });
        if (reduceMotion.matches) draw(0);
      }
      function draw(time) {
        ctx.clearRect(0, 0, width, height);
        pointer.x += (pointer.tx - pointer.x) * .035;
        pointer.y += (pointer.ty - pointer.y) * .035;
        const ox = (pointer.x - .5) * 26;
        const oy = (pointer.y - .5) * 18;
        const t = time * .00006;
        for (let i = 0; i < dots.length; i++) {
          const d = dots[i];
          if (!reduceMotion.matches) {
            d.x += d.vx;
            d.y += d.vy;
            if (d.x < -10) d.x = width + 10;
            if (d.x > width + 10) d.x = -10;
            if (d.y < -10) d.y = height + 10;
            if (d.y > height + 10) d.y = -10;
          }
          const px = d.x + Math.sin(t + i) * 7 + ox * (0.3 + d.r * .25);
          const py = d.y + Math.cos(t * .8 + i * 1.3) * 6 + oy * (0.3 + d.r * .25);
          const twinkle = reduceMotion.matches ? 1 : .72 + Math.sin(t * 6 + i * .9) * .28;
          ctx.beginPath();
          ctx.fillStyle = `rgba(${d.hue}, ${(d.a * twinkle).toFixed(3)})`;
          ctx.arc(px, py, d.r, 0, Math.PI * 2);
          ctx.fill();
          for (let j = i + 1; j < dots.length; j++) {
            const e = dots[j];
            const ex = e.x + Math.sin(t + j) * 7 + ox * (0.3 + e.r * .25);
            const ey = e.y + Math.cos(t * .8 + j * 1.3) * 6 + oy * (0.3 + e.r * .25);
            const dx = px - ex, dy = py - ey;
            const dist = dx * dx + dy * dy;
            if (dist < 15000) {
              const alpha = (1 - dist / 15000) * .16;
              ctx.beginPath();
              ctx.strokeStyle = `rgba(139, 165, 255, ${alpha.toFixed(3)})`;
              ctx.lineWidth = .7;
              ctx.moveTo(px, py);
              ctx.lineTo(ex, ey);
              ctx.stroke();
            }
          }
        }
      }
      function frame(time) {
        if (!running) return;
        draw(time);
        raf = requestAnimationFrame(frame);
      }
      function start() {
        if (running || reduceMotion.matches) return;
        running = true;
        raf = requestAnimationFrame(frame);
      }
      function stop() {
        running = false;
        cancelAnimationFrame(raf);
      }
      setup();
      if (!reduceMotion.matches) {
        start();
        if ("IntersectionObserver" in window) {
          new IntersectionObserver(entries => {
            entries.forEach(entry => entry.isIntersecting ? start() : stop());
          }, { threshold: 0.02 }).observe(hero);
        }
        document.addEventListener("visibilitychange", () => {
          if (document.hidden) stop();
          else if (hero.getBoundingClientRect().bottom > 0) start();
        });
        hero.addEventListener("pointermove", event => {
          const rect = hero.getBoundingClientRect();
          pointer.tx = Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width));
          pointer.ty = Math.max(0, Math.min(1, (event.clientY - rect.top) / rect.height));
        }, { passive: true });
      }
      window.addEventListener("resize", () => {
        setup();
        if (reduceMotion.matches) draw(0);
      }, { passive: true });
      reduceMotion.addEventListener?.("change", () => {
        setup();
        if (reduceMotion.matches) { stop(); draw(0); }
        else start();
      });
    }
  }

  /* ---------- Loop interaction ---------- */
  const loopData = globalThis.ATLAS?.loop || [];
  const loopImages = globalThis.ATLAS_VISUAL?.loopImages || [];
  const loopImage = $("#loop-image");
  const stepButtons = $$(".loop-step");
  const loopEls = {
    num: $("#loop-num"), side: $("#loop-side"), title: $("#loop-title-text"), desc: $("#loop-desc"),
    caption: $("#loop-caption"), tag: $("#loop-step-tag"), media: $(".loop-media")
  };
  if (loopData.length) {
    loopImages.forEach(item => { const img = new Image(); img.src = `assets/img/${item.file}`; });
    let activeStep = 0;
    function setLoopStep(index, focusBtn = false) {
      const data = loopData[index];
      const img = loopImages[index] || loopImages[0];
      if (!data || !img) return;
      activeStep = index;
      stepButtons.forEach((btn, i) => btn.setAttribute("aria-pressed", String(i === index)));
      if (focusBtn) stepButtons[index]?.focus();
      loopEls.num.textContent = String(index + 1).padStart(2, "0");
      loopEls.tag.textContent = `${String(index + 1).padStart(2, "0")} / 07`;
      loopEls.side.textContent = index < 4 ? "玩家" : "系统";
      loopEls.title.textContent = `${data[1]} · ${data[2]}`;
      loopEls.desc.textContent = data[3];
      loopEls.caption.textContent = img.caption || data[3];
      if (loopImage) {
        const src = `assets/img/${img.file}`;
        if (!loopImage.src.endsWith(img.file)) {
          loopImage.classList.add("is-swapping");
          const swap = () => {
            loopImage.src = src;
            loopImage.alt = img.alt;
            requestAnimationFrame(() => loopImage.classList.remove("is-swapping"));
          };
          const pre = new Image();
          pre.onload = swap;
          pre.onerror = swap;
          pre.src = src;
          if (pre.complete) swap();
        }
      }
    }
    stepButtons.forEach((btn, i) => btn.addEventListener("click", () => setLoopStep(i)));
    setLoopStep(0);
  }

  /* ---------- Supply pod lab ---------- */
  const stateCopy = {
    ready: ["可尝试开启", "开启补给舱需要 1 张通行证。"],
    pending: ["正在检查通行证", "系统已收到请求，还没确认补给是否到账。"],
    denied: ["缺少通行证", "没有扣除通行证，也没有发放补给。"],
    unknown: ["没收到回执", "用「查询原请求」确认结果，不用重新申请。"],
    done: ["补给已入账", "已确认获得 1 份补给。"]
  };
  const scenarioNames = { success: "成功", denied: "条件不足", unknown: "回执丢失" };
  const lab = {
    scenario: "success", status: "ready", supplies: 0, commits: 0, timer: 0,
    log: [["就绪", "补给舱已扫描，开启需要 1 张通行证。"]]
  };
  const labEls = {
    pill: $("#lab-pill"), status: $("#lab-status"), title: $("#lab-state-title"), desc: $("#lab-state-desc"),
    pass: $("#lab-pass"), supply: $("#lab-supply"), commit: $("#lab-commit"), log: $("#lab-log"),
    request: $('[data-lab-action="request"]'), check: $('[data-lab-action="check"]'), reset: $('[data-lab-action="reset"]'),
    chips: $$("[data-scenario]")
  };
  function renderLab() {
    if (!labEls.pill) return;
    const [label, why] = stateCopy[lab.status];
    const pass = lab.scenario === "denied" || lab.supplies > 0 ? 0 : 1;
    labEls.pill.textContent = label;
    labEls.pill.dataset.state = lab.status;
    labEls.status.dataset.state = lab.status;
    labEls.title.textContent = label;
    labEls.desc.textContent = why;
    labEls.pass.textContent = String(pass);
    labEls.supply.textContent = String(lab.supplies);
    labEls.commit.textContent = String(lab.commits);
    labEls.request.disabled = lab.status !== "ready";
    labEls.check.disabled = lab.status !== "unknown";
    labEls.chips.forEach(chip => chip.setAttribute("aria-pressed", String(chip.dataset.scenario === lab.scenario)));
    const frag = document.createDocumentFragment();
    lab.log.forEach(([title, text], i) => {
      const li = document.createElement("li");
      if (i === lab.log.length - 1) li.className = "is-latest";
      const num = document.createElement("span");
      num.textContent = String(i + 1).padStart(2, "0");
      const p = document.createElement("p");
      p.textContent = `${title}：${text}`;
      li.append(num, p);
      frag.append(li);
    });
    labEls.log.replaceChildren(frag);
  }
  function resetLab(keepScenario = true) {
    window.clearTimeout(lab.timer);
    if (!keepScenario) lab.scenario = "success";
    lab.status = "ready";
    lab.supplies = 0;
    lab.commits = 0;
    lab.log = [["就绪", "补给舱已扫描，开启需要 1 张通行证。"]];
    renderLab();
  }
  function requestLab() {
    if (lab.status !== "ready") return;
    lab.status = "pending";
    lab.log.push(["请求已接收", "同一请求进入校验，暂未显示到账。"]);
    renderLab();
    window.clearTimeout(lab.timer);
    lab.timer = window.setTimeout(() => {
      if (lab.scenario === "denied") {
        lab.status = "denied";
        lab.log.push(["明确拒绝", "缺少通行证，模拟系统未写入补给。"]);
      } else {
        lab.commits = 1;
        if (lab.scenario === "unknown") {
          lab.status = "unknown";
          lab.log.push(["结果未知", "模拟系统已提交，但客户端没有得到回执。"]);
        } else {
          lab.status = "done";
          lab.supplies = 1;
          lab.log.push(["确认到账", "扣除通行证，可见补给增加 1。"]);
        }
      }
      renderLab();
    }, 640);
  }
  function checkLab() {
    if (lab.status !== "unknown") return;
    lab.status = "done";
    lab.supplies = 1;
    lab.log.push(["查到原结果", "原请求已提交，对齐补给显示，不再提交。"]);
    renderLab();
  }
  labEls.chips.forEach(chip => {
    chip.addEventListener("click", () => {
      lab.scenario = chip.dataset.scenario;
      resetLab(true);
    });
  });
  labEls.request?.addEventListener("click", requestLab);
  labEls.check?.addEventListener("click", checkLab);
  labEls.reset?.addEventListener("click", () => resetLab(true));
  renderLab();
})();
