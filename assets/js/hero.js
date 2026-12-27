/* Home hero: cobalt horizon dot field (hand-written canvas, no libraries). */
(() => {
  const hero = document.querySelector(".hero");
  const canvas = document.getElementById("hero-canvas");
  if (!hero || !canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const TAU = Math.PI * 2;
  const reduceQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  const content = hero.querySelector(".hero__content");
  const state = {
    w: 0, h: 0, dpr: 1, R: 0, cx: 0, apexY: 0, squash: 0.25,
    dots: [], stars: [], ripples: [], scroll: 0,
    ptr: { x: 0, y: 0, tx: 0, ty: 0 },
    visible: true, raf: 0, start: performance.now(), pulseAt: -9999, ready: false,
  };

  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const isDark = () => document.documentElement.dataset.theme !== "light";

  function palette() {
    const dark = isDark();
    return dark
      ? {
          dark: true,
          star: [196, 218, 255],
          dotNear: [222, 238, 255],
          dotFar: [88, 122, 255],
          glowRGB: "92, 144, 255",
          rimSoft: "rgba(130, 186, 255, 0.55)",
          rimBright: "rgba(238, 248, 255, 0.98)",
          orbit: "rgba(132, 172, 255,",
          dotAlpha: 1,
          starAlpha: 1,
          contentGlow: "rgba(170, 214, 255, 0.72)",
        }
      : {
          dark: false,
          star: [32, 62, 172],
          dotNear: [35, 56, 201],
          dotFar: [102, 134, 234],
          glowRGB: "64, 116, 255",
          rimSoft: "rgba(62, 108, 230, 0.45)",
          rimBright: "rgba(35, 56, 201, 0.9)",
          orbit: "rgba(35, 56, 201,",
          dotAlpha: 0.62,
          starAlpha: 0.55,
          contentGlow: "rgba(35, 56, 201, 0.55)",
        };
  }

  function resize() {
    const w = Math.max(hero.clientWidth, 320);
    const h = Math.max(hero.clientHeight, 480);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    state.w = w; state.h = h; state.dpr = dpr;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas.style.width = w + "px";
    canvas.style.height = h + "px";
    const mobile = w < 640;
    state.R = Math.max(w * (mobile ? 0.72 : 0.6), h * 0.74);
    state.cx = w * 0.5;
    state.apexY = h * (mobile ? 0.615 : 0.575);
    state.squash = mobile ? 0.23 : 0.25;
    build();
    if (reduceQuery.matches) drawStatic();
  }

  function build() {
    const { w, h, R, squash } = state;
    const rnd = mulberry32(20261227);
    const dots = [];
    const stepT = w < 640 ? 0.058 : 0.047;
    const gap = w < 640 ? 21 : 25;
    for (let theta = stepT * 1.1; theta < 1.52; theta += stepT) {
      const r = R * Math.sin(theta);
      const n = Math.max(7, Math.round((Math.PI * r) / gap));
      for (let j = 0; j < n; j++) {
        const phi = ((j + 0.5) / n) * Math.PI;
        const dx = r * Math.cos(phi);
        const dy = -R * Math.cos(theta) + r * Math.sin(phi) * squash;
        dots.push({
          dx, dy, theta, phi,
          near: Math.max(0, Math.cos(theta)),
          phase: rnd() * TAU,
          size: 0.85 + 0.75 * Math.pow(Math.sin(theta), 1.3) + rnd() * 0.35,
          edge: 1 - 0.22 * Math.pow(Math.abs(Math.cos(phi)), 1.6),
        });
      }
    }
    state.dots = dots;

    const stars = [];
    const count = Math.min(180, Math.round((w * h) / 11000));
    for (let i = 0; i < count; i++) {
      const sparkle = i < (w < 640 ? 5 : 9);
      const yy = sparkle ? rnd() * h * 0.52 + 20 : rnd() * h * 0.8;
      // keep the central headline area a bit calmer
      const xx = rnd() * w;
      const cxNorm = Math.abs(xx - w / 2) / (w / 2);
      const yNorm = yy / h;
      if (!sparkle && cxNorm < 0.42 && yNorm > 0.18 && yNorm < 0.62 && rnd() < 0.72) {
        i--; continue;
      }
      stars.push({
        x: xx, y: yy,
        r: sparkle ? 1.5 + rnd() * 0.9 : 0.55 + rnd() * 1.35,
        base: sparkle ? 0.75 + rnd() * 0.25 : 0.18 + rnd() * 0.5,
        phase: rnd() * TAU,
        speed: 0.5 + rnd() * 1.1,
        sparkle,
      });
    }
    state.stars = stars;
  }

  function ellipsePoint(ox, oy, rx, ry, rot, a) {
    const c = Math.cos(rot), s = Math.sin(rot);
    const ex = rx * Math.cos(a), ey = ry * Math.sin(a);
    return [ox + ex * c - ey * s, oy + ex * s + ey * c];
  }

  function draw(now, staticFrame = false) {
    const pal = palette();
    const { w, h, dpr, R, dots, stars, scroll } = state;
    const t = staticFrame ? 8.6 : (now - state.start) / 1000;
    if (!staticFrame) {
      state.ptr.x += (state.ptr.tx - state.ptr.x) * 0.055;
      state.ptr.y += (state.ptr.ty - state.ptr.y) * 0.055;
    }
    const px = state.ptr.x, py = state.ptr.y;
    const cxNow = state.cx + px * 26;
    const apexNow = state.apexY - scroll * 64 + py * 13;
    const cyNow = apexNow + R;

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    // ---------- stars ----------
    for (const s of stars) {
      const tw = 0.62 + 0.38 * Math.sin(t * s.speed + s.phase);
      const a = clamp(s.base * tw * pal.starAlpha, 0, 1);
      if (a < 0.03) continue;
      const sx = s.x + px * (s.sparkle ? 4 : 2.4);
      const sy = s.y + py * (s.sparkle ? 3 : 2) - scroll * 26;
      ctx.fillStyle = `rgba(${pal.star[0]},${pal.star[1]},${pal.star[2]},${a})`;
      if (s.sparkle) {
        const r = s.r * (5.2 + 1.2 * Math.sin(t * 1.5 + s.phase));
        ctx.strokeStyle = `rgba(${pal.star[0]},${pal.star[1]},${pal.star[2]},${a})`;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(sx - r, sy); ctx.lineTo(sx + r, sy);
        ctx.moveTo(sx, sy - r); ctx.lineTo(sx, sy + r);
        ctx.stroke();
        ctx.beginPath(); ctx.arc(sx, sy, s.r * 0.9, 0, TAU); ctx.fill();
      } else {
        ctx.beginPath(); ctx.arc(sx, sy, s.r, 0, TAU); ctx.fill();
      }
    }

    // ---------- orbit arcs ----------
    const oy = apexNow + h * 0.2;
    const orbits = [
      { rx: R * 0.98, ry: R * 0.36, rot: -0.11, a0: 1.06, a1: 1.94, speed: 0.16, ph: 0.3, alpha: 0.2 },
      { rx: R * 1.22, ry: R * 0.48, rot: 0.08, a0: 1.1, a1: 1.9, speed: -0.11, ph: 1.8, alpha: 0.13 },
    ];
    for (const o of orbits) {
      ctx.save();
      ctx.strokeStyle = pal.orbit + (o.alpha * (pal.dark ? 1 : 0.8)) + ")";
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.ellipse(cxNow, oy + py * 6, o.rx, o.ry, o.rot, Math.PI * o.a0, Math.PI * o.a1);
      ctx.stroke();
      // travelling light on the orbit
      const a = Math.PI * (o.a0 + (((t * o.speed + o.ph) % 1.6 + 1.6) % 1.6) / 1.6 * (o.a1 - o.a0));
      const [gx, gy] = ellipsePoint(cxNow, oy + py * 6, o.rx, o.ry, o.rot, a);
      const ga = 0.55 + 0.3 * Math.sin(t * 2 + o.ph);
      const grad = ctx.createRadialGradient(gx, gy, 0, gx, gy, 20);
      grad.addColorStop(0, `rgba(${pal.glowRGB},${0.65 * ga})`);
      grad.addColorStop(1, `rgba(${pal.glowRGB},0)`);
      ctx.fillStyle = grad;
      ctx.beginPath(); ctx.arc(gx, gy, 20, 0, TAU); ctx.fill();
      ctx.fillStyle = pal.dark ? "rgba(230,245,255,.95)" : "rgba(35,56,201,.9)";
      ctx.beginPath(); ctx.arc(gx, gy, 2.1, 0, TAU); ctx.fill();
      ctx.restore();
    }

    // ---------- dome atmosphere glow ----------
    ctx.save();
    if (pal.dark) ctx.globalCompositeOperation = "lighter";
    const halo = ctx.createRadialGradient(cxNow, apexNow + R * 0.1, 20, cxNow, apexNow + R * 0.16, R * 0.82);
    halo.addColorStop(0, `rgba(${pal.glowRGB},${pal.dark ? 0.34 : 0.15})`);
    halo.addColorStop(0.45, `rgba(${pal.glowRGB},${pal.dark ? 0.14 : 0.07})`);
    halo.addColorStop(1, `rgba(${pal.glowRGB},0)`);
    ctx.fillStyle = halo;
    ctx.fillRect(0, 0, w, h);
    ctx.restore();

    // ---------- dot-matrix dome ----------
    const waveBase = (t * 0.115) % 1.25;
    const waveTheta = waveBase * 1.12;
    const burst = Math.max(0, 1 - (now - state.pulseAt) / 1300);
    const waveBoostAmt = 0.52 + burst * 0.5;
    const fade = 1 - scroll * 0.52;
    for (const d of dots) {
      const x = cxNow + d.dx;
      const y = cyNow + d.dy;
      if (x < -12 || x > w + 12 || y < -12 || y > h + 14) continue;
      const wave = Math.exp(-Math.pow((d.theta - waveTheta) / 0.07, 2)) * waveBoostAmt;
      const tw = 0.8 + 0.2 * Math.sin(t * 1.35 + d.phase);
      const alpha = clamp((0.12 + 0.6 * Math.pow(d.near, 1.25) + wave + 0.12 * d.near * Math.sin(t * 0.7 + d.phi * 3)) * tw * d.edge * fade * pal.dotAlpha, 0, 1);
      if (alpha < 0.02) continue;
      const mix = Math.pow(d.near, 1.35);
      const cr = Math.round(pal.dotFar[0] + (pal.dotNear[0] - pal.dotFar[0]) * mix);
      const cg = Math.round(pal.dotFar[1] + (pal.dotNear[1] - pal.dotFar[1]) * mix);
      const cb = Math.round(pal.dotFar[2] + (pal.dotNear[2] - pal.dotFar[2]) * mix);
      const rr = d.size * (1 + wave * 0.55);
      ctx.fillStyle = `rgba(${cr},${cg},${cb},${alpha})`;
      ctx.beginPath();
      ctx.arc(x, y, rr, 0, TAU);
      ctx.fill();
      if (wave > 0.34 && pal.dark) {
        ctx.fillStyle = `rgba(190,232,255,${Math.min(0.55, wave * 0.55)})`;
        ctx.beginPath();
        ctx.arc(x, y, rr + 1.5, 0, TAU);
        ctx.fill();
      }
    }

    // ---------- bright horizon rim ----------
    ctx.save();
    if (pal.dark) ctx.globalCompositeOperation = "lighter";
    const a0 = Math.PI * 1.125, a1 = Math.PI * 1.875;
    const rimGrad = ctx.createLinearGradient(cxNow - R, 0, cxNow + R, 0);
    rimGrad.addColorStop(0, `rgba(${pal.glowRGB},0)`);
    rimGrad.addColorStop(0.2, pal.rimSoft);
    rimGrad.addColorStop(0.5, pal.rimBright);
    rimGrad.addColorStop(0.8, pal.rimSoft);
    rimGrad.addColorStop(1, `rgba(${pal.glowRGB},0)`);
    ctx.strokeStyle = rimGrad;
    ctx.shadowColor = `rgba(${pal.glowRGB},0.9)`;
    ctx.shadowBlur = pal.dark ? 26 : 14;
    ctx.lineWidth = pal.dark ? 2.4 : 2;
    ctx.beginPath();
    ctx.arc(cxNow, cyNow, R, a0, a1);
    ctx.stroke();
    ctx.shadowBlur = pal.dark ? 10 : 5;
    ctx.globalAlpha = 0.52;
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.arc(cxNow, cyNow, R - 11, a0 + 0.045, a1 - 0.045);
    ctx.stroke();
    // travelling glint on rim
    ctx.globalAlpha = 1;
    const glint = a0 + 0.12 + ((t * 0.045) % 1) * (a1 - a0 - 0.24);
    const gx = cxNow + Math.cos(glint) * R, gy = cyNow + Math.sin(glint) * R;
    const gg = ctx.createRadialGradient(gx, gy, 0, gx, gy, 26);
    gg.addColorStop(0, `rgba(235,248,255,${pal.dark ? 0.95 : 0.65})`);
    gg.addColorStop(1, "rgba(235,248,255,0)");
    ctx.fillStyle = gg;
    ctx.beginPath(); ctx.arc(gx, gy, 26, 0, TAU); ctx.fill();
    ctx.restore();

    // ---------- apex flare ----------
    ctx.save();
    if (pal.dark) ctx.globalCompositeOperation = "lighter";
    const ax = cxNow, ay = apexNow;
    const ag = ctx.createRadialGradient(ax, ay, 0, ax, ay, Math.min(Math.max(w * 0.34, 220), 420));
    ag.addColorStop(0, pal.dark ? "rgba(208,238,255,0.68)" : "rgba(64,116,255,0.28)");
    ag.addColorStop(0.22, pal.dark ? "rgba(96,152,255,0.26)" : "rgba(64,116,255,0.11)");
    ag.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = ag;
    ctx.fillRect(ax - 440, ay - 260, 880, 600);
    const flare = (0.62 + 0.38 * Math.sin(t * 1.6)) * (1 - scroll * 0.4);
    ctx.strokeStyle = pal.contentGlow;
    ctx.lineWidth = 1.1;
    ctx.globalAlpha = flare;
    ctx.beginPath();
    ctx.moveTo(ax - 16, ay); ctx.lineTo(ax + 16, ay);
    ctx.moveTo(ax, ay - 13); ctx.lineTo(ax, ay + 13);
    ctx.stroke();
    ctx.fillStyle = pal.dark ? "rgba(244,251,255,.98)" : "rgba(35,56,201,.9)";
    ctx.globalAlpha = 0.9;
    ctx.beginPath(); ctx.arc(ax, ay, 2.6, 0, TAU); ctx.fill();
    ctx.restore();

    // ---------- click ripples ----------
    for (let i = state.ripples.length - 1; i >= 0; i--) {
      const rp = state.ripples[i];
      const age = (now - rp.t0) / 1000;
      if (age > 1.15) { state.ripples.splice(i, 1); continue; }
      const e = 1 - Math.pow(1 - age / 1.15, 2.4);
      const alpha = (1 - age / 1.15) * 0.55;
      ctx.strokeStyle = pal.dark ? `rgba(168,214,255,${alpha})` : `rgba(35,56,201,${alpha * 0.8})`;
      ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.arc(rp.x, rp.y, 8 + e * 96, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.arc(rp.x, rp.y, 3 + e * 48, 0, TAU);
      ctx.strokeStyle = pal.dark ? `rgba(255,255,255,${alpha * 0.55})` : `rgba(35,56,201,${alpha * 0.4})`;
      ctx.stroke();
    }
  }

  function drawStatic() { draw(performance.now(), true); }

  function tick(now) {
    state.raf = requestAnimationFrame(tick);
    if (document.hidden || !state.visible) return;
    draw(now, reduceQuery.matches);
  }

  function start() {
    if (state.raf) return;
    state.raf = requestAnimationFrame(tick);
  }
  function stop() {
    if (state.raf) cancelAnimationFrame(state.raf);
    state.raf = 0;
  }

  function onScroll() {
    const rect = hero.getBoundingClientRect();
    const span = Math.max(rect.height * 0.82, 1);
    const p = clamp(-rect.top / span, 0, 1);
    state.scroll = p;
    if (!reduceQuery.matches && content) {
      content.style.transform = `translate3d(0, ${(-p * 64).toFixed(1)}px, 0)`;
      content.style.opacity = String(Math.max(0.08, 1 - p * 1.04).toFixed(3));
    }
  }

  // pointer parallax + click ripple (never blocks navigation or text selection)
  hero.addEventListener("pointermove", (e) => {
    if (e.pointerType !== "mouse" || reduceQuery.matches) return;
    const rect = hero.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    state.ptr.tx = clamp(((e.clientX - rect.left) / rect.width - 0.5) * 2, -1, 1);
    state.ptr.ty = clamp(((e.clientY - rect.top) / rect.height - 0.5) * 2, -1, 1);
  }, { passive: true });
  hero.addEventListener("pointerleave", () => { state.ptr.tx = 0; state.ptr.ty = 0; }, { passive: true });
  hero.addEventListener("pointerdown", (e) => {
    if (e.target.closest("a, button, input, textarea, select, [role='button']")) return;
    if (e.pointerType === "mouse" && e.button !== 0) return;
    const rect = hero.getBoundingClientRect();
    const x = e.clientX - rect.left, y = e.clientY - rect.top;
    state.ripples.push({ x, y, t0: performance.now() });
    state.pulseAt = performance.now();
    if (reduceQuery.matches) drawStatic();
  }, { passive: true });

  // resize
  let resizeRaf = 0;
  const scheduleResize = () => {
    if (resizeRaf) return;
    resizeRaf = requestAnimationFrame(() => { resizeRaf = 0; resize(); });
  };
  if ("ResizeObserver" in window) new ResizeObserver(scheduleResize).observe(hero);
  window.addEventListener("resize", scheduleResize, { passive: true });

  // visibility
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entries) => {
      state.visible = entries.some((en) => en.isIntersecting);
    }, { threshold: 0.02 }).observe(hero);
  }

  // theme changes
  new MutationObserver(() => {
    if (reduceQuery.matches) drawStatic();
  }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  reduceQuery.addEventListener && reduceQuery.addEventListener("change", () => {
    if (reduceQuery.matches) { if (content) { content.style.transform = ""; content.style.opacity = ""; } drawStatic(); }
  });

  window.addEventListener("scroll", onScroll, { passive: true });
  resize();
  onScroll();
  canvas.dataset.ready = "true";
  start();
})();
