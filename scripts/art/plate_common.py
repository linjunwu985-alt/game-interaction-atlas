"""Shared layout helpers for the seven core explainer plates (1600x1000)."""
from common import *


def card(x, y, w, h, stroke="#8fb7ff", fill="#0b1830", rx=24, opacity=0.92, sw=1.8, glow=False):
    ex = ' filter="url(#shadow)"' if glow else ""
    return (
        rect(x, y, w, h, rx=rx, fill=fill, stroke=stroke, sw=sw, opacity=opacity, extra=ex)
        + path(f"M{x+rx} {y+1.5} H{x+w-rx}", stroke="#ffffff", sw=1.5, opacity=0.14)
    )


def badge(x, y, label, color, size=22, r=22, filled=False):
    fill = color if filled else "#0b1830"
    txt = "#06122c" if filled else color
    return (
        circle(x, y, r, fill=fill, stroke=color, sw=2.4)
        + T(x, y + size * 0.35, str(label), size=size, weight=800, fill=txt, anchor="middle", family=FONT_LATIN)
    )


def pill(x, y, w, h, label, color="#8fb7ff", size=23, fill="#0d1d3a", weight=600, text_fill=None):
    return (
        rect(x, y, w, h, rx=h / 2, fill=fill, stroke=color, sw=1.8, opacity=0.95)
        + T(x + w / 2, y + h / 2 + size * 0.35, label, size=size, weight=weight, fill=text_fill or color, anchor="middle")
    )


def plate_shell(kicker, title, subtitle, num, accent, extra_defs="", footer="原创图解 · Game Interaction Atlas", right_footer=""):
    defs = glow_defs(f"""
    <linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#050a16"/><stop offset=".55" stop-color="#081428"/><stop offset="1" stop-color="#0d1f3c"/>
    </linearGradient>
    <radialGradient id="pglowA" cx=".5" cy=".5" r=".5">
      <stop stop-color="{accent}" stop-opacity=".28"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="pglowB" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffb45a" stop-opacity=".2"/><stop offset="1" stop-color="#ffb45a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pbar" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="{accent}"/><stop offset="1" stop-color="#ffd166"/>
    </linearGradient>
    <linearGradient id="psun" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff3c4"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#ff9b4a"/>
    </linearGradient>
    <linearGradient id="pgold" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#ffe7a8"/><stop offset="1" stop-color="#ffb45a"/>
    </linearGradient>
    <linearGradient id="pcool" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="{accent}"/><stop offset="1" stop-color="#9fe8ff"/>
    </linearGradient>
    {extra_defs}
    """)
    p = []
    p.append(rect(0, 0, W, H, fill="url(#pbg)"))
    p.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.55))
    p.append(circle(1360, 180, 520, fill="url(#pglowA)", opacity=0.85))
    p.append(circle(140, 860, 480, fill="url(#pglowB)", opacity=0.75))
    p.append(starfield(seed=17 + num, count=55, y1=900, color="#bcd3ff", max_r=1.9, opacity=0.5))
    # giant outline number
    p.append(T(1532, 146, f"{num:02d}", size=150, weight=900, fill="none", anchor="end", family=FONT_LATIN, opacity=0.16,
               extra=f'stroke="{accent}" stroke-width="2.5"'))
    # header
    p.append(circle(84, 66, 8, fill=accent))
    p.append(T(104, 74, kicker, size=22, weight=700, fill=accent, family=FONT_LATIN, ls=3.2))
    p.append(T(80, 144, title, size=48, weight=800, fill="#f4f7ff", ls=-0.6))
    if subtitle:
        p.append(T(82, 190, subtitle, size=24, weight=500, fill="#9fb2d4"))
    # header hairline
    p.append(line(80, 212, 1520, 212, stroke="#8fb7ff", sw=1.5, opacity=0.18))
    # footer
    p.append(line(80, 950, 1520, 950, stroke="#8fb7ff", sw=1.5, opacity=0.16))
    p.append(T(80, 978, footer, size=20, weight=600, fill="#8ea3c8", opacity=0.85))
    if right_footer:
        p.append(T(1520, 978, right_footer, size=20, weight=600, fill="#8ea3c8", anchor="end", opacity=0.85))
    return defs, "".join(p)


def wrap_plate(defs, body, title, desc):
    return wrap_svg(defs, body, title, desc)


def arrow(x1, y1, x2, y2, color="#8fb7ff", sw=4, opacity=0.9, bend=0, dash="", head=12):
    if bend:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        cx, cy = mx + nx * bend, my + ny * bend
        out = path(f"M{x1} {y1} Q{cx} {cy} {x2} {y2}", stroke=color, sw=sw, opacity=opacity, dash=dash)
        tx, ty = x2 - cx, y2 - cy
    else:
        out = line(x1, y1, x2, y2, stroke=color, sw=sw, opacity=opacity, dash=dash)
        tx, ty = x2 - x1, y2 - y1
    if head:
        l = math.hypot(tx, ty) or 1
        tx, ty = tx / l, ty / l
        px, py = -ty, tx
        out += path(f"M{x2} {y2} L{x2 - tx*head + px*head*0.55:.1f} {y2 - ty*head + py*head*0.55:.1f} L{x2 - tx*head - px*head*0.55:.1f} {y2 - ty*head - py*head*0.55:.1f} Z", fill=color, opacity=opacity)
    return out


NO_LINE_START = "，。；：、！？）》」』】·…"


def _char_w(ch, size):
    if ch == " ":
        return size * 0.3
    if ch == "·":
        return size * 0.5
    return size * (1.0 if ord(ch) > 255 else 0.56)


def wrap_text(text, max_width, size):
    """Greedy wrap that works for mixed CJK / Latin text."""
    lines, cur, width = [], "", 0.0
    for ch in text:
        if ch == "\n":
            lines.append(cur)
            cur, width = "", 0.0
            continue
        cw = _char_w(ch, size)
        if width + cw > max_width and cur and ch not in NO_LINE_START:
            lines.append(cur)
            cur, width = "", 0.0
            if ch == " ":
                continue
        cur += ch
        width += cw
    if cur:
        lines.append(cur)
    return lines


def paragraph(x, y, text, size=23, max_width=330, fill="#c7d5ee", weight=500, lh=None, opacity=1.0, family=FONT, anchor="start"):
    """Multi-line text block. Returns (svg, bottom_y)."""
    lh = lh or int(size * 1.45)
    lines = wrap_text(text, max_width, size)
    out = []
    yy = y
    for ln in lines:
        out.append(T(x, yy, ln, size=size, weight=weight, fill=fill, opacity=opacity, family=family, anchor=anchor))
        yy += lh
    return "".join(out), yy - lh
