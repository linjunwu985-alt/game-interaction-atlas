"""Shared SVG helpers for the original editorial illustrations in Game Interaction Atlas."""
from __future__ import annotations
import math
from html import escape

W, H = 1600, 1000
FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC',sans-serif"
FONT_LATIN = "'Roboto','PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif"
FONT_MONO = "'SFMono-Regular',ui-monospace,Menlo,Consolas,monospace"


def esc(s) -> str:
    return escape(str(s), quote=True)


def T(x, y, s, size=28, weight=600, fill="#eef4ff", anchor="start", opacity=1.0,
      ls=0, family=FONT, extra=""):
    """Text element. `extra` lets callers add stroke/paint attributes."""
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" opacity="{opacity}" letter-spacing="{ls}" {extra}>{esc(s)}</text>'
    )


def rect(x, y, w, h, rx=0, fill="none", stroke="none", sw=1, opacity=1, extra=""):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}" {extra}/>'
    )


def circle(cx, cy, r, fill="none", stroke="none", sw=1, opacity=1, extra=""):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" opacity="{opacity}" {extra}/>'
    )


def ellipse(cx, cy, rx, ry, fill="none", stroke="none", sw=1, opacity=1, extra=""):
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" opacity="{opacity}" {extra}/>'
    )


def line(x1, y1, x2, y2, stroke="#9db8ff", sw=2, opacity=1, dash="", extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" '
        f'opacity="{opacity}" stroke-linecap="round"{d} {extra}/>'
    )


def path(d, fill="none", stroke="none", sw=1, opacity=1, dash="", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}" '
        f'stroke-linecap="round" stroke-linejoin="round"{da} {extra}/>'
    )


def g(content, transform="", opacity=1, extra=""):
    tr = f' transform="{transform}"' if transform else ""
    return f'<g{tr} opacity="{opacity}" {extra}>{content}</g>'


def star4(cx, cy, r, fill="#ffffff", opacity=1.0, ratio=0.22, extra=""):
    """Four-point sparkle."""
    k = r * ratio
    d = (
        f"M{cx} {cy-r} Q{cx+k} {cy-k} {cx+r} {cy} Q{cx+k} {cy+k} {cx} {cy+r} "
        f"Q{cx-k} {cy+k} {cx-r} {cy} Q{cx-k} {cy-k} {cx} {cy-r} Z"
    )
    return path(d, fill=fill, opacity=opacity, extra=extra)


def star_n(cx, cy, r_out, r_in, n=8, rot=-90, fill="#ffffff", opacity=1.0, stroke="none", sw=0):
    pts = []
    for i in range(n * 2):
        ang = math.radians(rot + i * 180 / n)
        r = r_out if i % 2 == 0 else r_in
        pts.append(f"{cx + r*math.cos(ang):.2f},{cy + r*math.sin(ang):.2f}")
    return path("M" + " L".join(pts) + " Z", fill=fill, opacity=opacity, stroke=stroke, sw=sw)


def starfield(seed=7, count=90, x0=0, y0=0, x1=W, y1=H, color="#cfe0ff", max_r=2.2, opacity=0.75):
    """Deterministic scattered stars + a few sparkles."""
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(count):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        r = rnd.choice([0.9, 1.1, 1.3, 1.6, 2.0, max_r])
        o = rnd.uniform(0.18, opacity)
        out.append(circle(round(x, 1), round(y, 1), round(r, 2), fill=color, opacity=round(o, 2)))
    for _ in range(max(2, count // 18)):
        x = rnd.uniform(x0 + 60, x1 - 60)
        y = rnd.uniform(y0 + 40, y0 + (y1 - y0) * 0.62)
        r = rnd.uniform(9, 18)
        out.append(star4(round(x, 1), round(y, 1), round(r, 1), fill="#ffffff", opacity=round(rnd.uniform(0.45, 0.85), 2)))
    return "".join(out)


def dot_ring(cx, cy, r, n=36, dot=2.4, color="#9db8ff", opacity=0.5, start=0, end=360):
    out = []
    for i in range(n):
        a = math.radians(start + (end - start) * i / n)
        out.append(circle(round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2), dot, fill=color, opacity=opacity))
    return "".join(out)


def arc_path(cx, cy, r, start_deg, end_deg):
    a0, a1 = math.radians(start_deg), math.radians(end_deg)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    large = 1 if abs(end_deg - start_deg) > 180 else 0
    sweep = 1 if end_deg > start_deg else 0
    return f"M{x0:.2f} {y0:.2f} A{r} {r} 0 {large} {sweep} {x1:.2f} {y1:.2f}"


def glow_defs(extra=""):
    """Common filters; IDs are global within one SVG."""
    return f"""
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="16" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="glow-sm" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="30"/>
    </filter>
    <filter id="shadow" x="-40%" y="-40%" width="180%" height="180%">
      <feDropShadow dx="0" dy="18" stdDeviation="20" flood-color="#020617" flood-opacity=".45"/>
    </filter>
    <filter id="shadow-sm" x="-40%" y="-40%" width="180%" height="180%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#020617" flood-opacity=".4"/>
    </filter>
    <pattern id="grid" width="80" height="80" patternUnits="userSpaceOnUse">
      <path d="M80 0H0V80" fill="none" stroke="#7aa2ff" stroke-opacity=".085" stroke-width="1"/>
    </pattern>
    <pattern id="grid-sm" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#7aa2ff" stroke-opacity=".07" stroke-width="1"/>
    </pattern>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="1.4" fill="#8fb0ff" fill-opacity=".16"/>
    </pattern>
    <radialGradient id="vignette" cx=".5" cy=".46" r=".72">
      <stop offset=".55" stop-color="#000" stop-opacity="0"/>
      <stop offset="1" stop-color="#02040c" stop-opacity=".62"/>
    </radialGradient>
    {extra}
    """


def wrap_svg(defs, body, title, desc, w=W, h=H):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-labelledby="art-title art-desc">'
        f'<title id="art-title">{esc(title)}</title>'
        f'<desc id="art-desc">{esc(desc)}</desc>'
        f'<defs>{defs}</defs>{body}</svg>\n'
    )


def chip(x, y, label, color="#8fb0ff", size=22, pad_x=18, h=42, fill="none", anchor="start", text_fill=None, weight=600):
    """Pill label; width estimated from CJK / latin chars. Returns (svg, width)."""
    units = sum(1.0 if ord(ch) > 255 else 0.58 for ch in label)
    w = int(units * size + pad_x * 2)
    x0 = x if anchor == "start" else (x - w if anchor == "end" else x - w / 2)
    tx = x0 + w / 2
    svg = (
        rect(x0, y - h / 2, w, h, rx=h / 2, fill=fill if fill != "none" else "rgba(12,24,52,.72)",
             stroke=color, sw=1.6, opacity=0.96)
        + T(tx, y + size * 0.36, label, size=size, weight=weight,
            fill=text_fill or color, anchor="middle", family=FONT)
    )
    return svg, w


def arrow_curve(x1, y1, x2, y2, color="#8fb0ff", sw=3, bend=40, opacity=1, dash="", head=True):
    """Quadratic curved arrow; bend is perpendicular offset at midpoint."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    cx, cy = mx + nx * bend, my + ny * bend
    out = path(f"M{x1} {y1} Q{cx} {cy} {x2} {y2}", stroke=color, sw=sw, opacity=opacity, dash=dash)
    if head:
        # tangent at end
        tx, ty = x2 - cx, y2 - cy
        tl = math.hypot(tx, ty) or 1
        tx, ty = tx / tl, ty / tl
        px, py = -ty, tx
        hs = 13
        out += path(
            f"M{x2} {y2} L{x2 - tx*hs + px*hs*0.55:.1f} {y2 - ty*hs + py*hs*0.55:.1f} "
            f"L{x2 - tx*hs - px*hs*0.55:.1f} {y2 - ty*hs - py*hs*0.55:.1f} Z",
            fill=color, opacity=opacity)
    return out
