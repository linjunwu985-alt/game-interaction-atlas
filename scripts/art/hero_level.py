from common import *
import math

S = 64.0
Z = 60.0
OX, OY = 760.0, 430.0
CX, SY = math.cos(math.radians(30)), 0.5


def P(x, y, z=0.0):
    return (OX + (x - y) * S * CX, OY + (x + y) * S * SY - z * Z)


def pts(points):
    return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)


def iso_box(x0, y0, x1, y1, z0, z1, top="#5b74aa", left="#33487e", right="#22325b", edge="#a9c4ff", eo=0.55, extra=""):
    """Draw an isometric box; (x0,y0) far-left, (x1,y1) near-right corners. Returns SVG."""
    a, b_, c, d = P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)
    d0, c0, b0 = P(x0, y1, z0), P(x1, y1, z0), P(x1, y0, z0)
    faces = []
    # left (y1) face
    faces.append(path(f"M{pts([d,c,c0,d0])} Z", fill=left, opacity=0.98))
    # right (x1) face
    faces.append(path(f"M{pts([c,b_,b0,c0])} Z", fill=right, opacity=0.98))
    # top face
    faces.append(path(f"M{pts([a,b_,c,d])} Z", fill=top, opacity=0.99))
    # edges
    faces.append(path(f"M{pts([a,b_,c,d])} Z M{pts([c,d,d0])} M{pts([c,b_,b0])}", stroke=edge, sw=1.8, opacity=eo))
    # top highlight
    faces.append(line(a[0] + 4, a[1] + 3, b_[0] - 10, b_[1] + 1, stroke="#ffffff", sw=2, opacity=0.32))
    return g("".join(faces), extra=extra)


def underside(x0, y0, x1, y1, z0, depth):
    """Tapered rock underside for a floating platform."""
    a = P(x0, y1, z0)
    c = P(x1, y1, z0)
    b = P(x1, y0, z0)
    apex = P((x0 + x1) / 2, (y0 + y1) / 2, z0 - depth)
    return (
        path(f"M{pts([a, c, apex])} Z", fill="#0a1930", opacity=0.98)
        + path(f"M{pts([c, b, apex])} Z", fill="#071224", opacity=0.98)
        + path(f"M{pts([a, apex, b])}", stroke="#1f3d6b", sw=2, opacity=0.55)
        + path(f"M{pts([a, c, b])}", stroke="#3d5f9e", sw=2, opacity=0.55)
    )


def jump_arc(p1, p2, lift, color="#ffe7a8", sw=4.5, dash="2 12", opacity=0.95, head=True):
    x1, y1 = p1
    x2, y2 = p2
    cx, cy = (x1 + x2) / 2, min(y1, y2) - lift
    out = path(f"M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}", stroke=color, sw=sw, opacity=opacity, dash=dash)
    if head:
        out += path(f"M{x2:.1f} {y2:.1f} l-14 -3 l8 12 Z", fill=color, opacity=opacity)
    return out


def hero_level():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#040b18"/><stop offset=".5" stop-color="#081c33"/><stop offset="1" stop-color="#0d2c44"/>
    </linearGradient>
    <radialGradient id="teal" cx=".5" cy=".5" r=".5">
      <stop stop-color="#2dd4bf" stop-opacity=".45"/><stop offset=".55" stop-color="#2dd4bf" stop-opacity=".13"/><stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="mint" cx=".45" cy=".4" r=".68">
      <stop stop-color="#fffbe6"/><stop offset=".4" stop-color="#ffe6a8"/><stop offset=".78" stop-color="#ffb86b"/><stop offset="1" stop-color="#ff8a5c"/>
    </radialGradient>
    <radialGradient id="warm" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffc46b" stop-opacity=".45"/><stop offset="1" stop-color="#ffc46b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mist" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#0f3048"/><stop offset="1" stop-color="#04101d"/>
    </linearGradient>
    <linearGradient id="pace" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#5eead4"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#ff8a5c"/>
    </linearGradient>
    <linearGradient id="portal" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#fff9d9"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#ff8a4c"/>
    </linearGradient>
    <linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="116" y1="0" x2="494" y2="0">
      <stop stop-color="#5eead4"/><stop offset=".7" stop-color="#5eead4"/><stop offset=".72" stop-color="#ffd166"/><stop offset="1" stop-color="#ff8a5c"/>
    </linearGradient>
    <filter id="noise-soft" x="0" y="0" width="100%" height="100%">
      <feGaussianBlur stdDeviation="0.2"/>
    </filter>
    """)

    b = []
    # ---------- background ----------
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid)", opacity=0.65))
    b.append(circle(760, 540, 640, fill="url(#teal)", opacity=0.86))
    b.append(circle(1210, 300, 520, fill="url(#warm)", opacity=0.85))
    b.append(starfield(seed=47, count=100, y1=760, opacity=0.75))
    # orbit arcs
    for r, o, dash in [(420, .12, ""), (560, .1, "3 18"), (720, .07, "2 24")]:
        b.append(circle(820, 540, r, stroke="#8fe6ff", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))

    # moon/sun
    b.append(circle(1235, 290, 196, fill="url(#mint)", opacity=0.95))
    b.append(circle(1235, 290, 196, stroke="#fff6d6", sw=3, opacity=0.5))
    b.append(circle(1235, 290, 222, stroke="#ffe2a1", sw=2, opacity=0.35, extra='stroke-dasharray="2 12"'))
    for i, yy in enumerate([200, 250, 304, 356, 402]):
        b.append(path(f"M1030 {yy} Q1235 {yy-16} 1440 {yy}", stroke="#fff9e6", sw=12, opacity=0.05))

    # distant floating rock silhouettes
    b.append(path("M120 420 Q200 372 290 396 Q350 412 384 448 Q300 462 220 454 Q158 446 120 420 Z", fill="#102c46", opacity=0.7))
    b.append(path("M1370 500 Q1430 466 1510 484 Q1552 494 1580 520 Q1500 534 1440 526 Q1398 518 1370 500 Z", fill="#123350", opacity=0.62))

    # ---------- pacing panel (top-left) ----------
    panel = []
    panel.append(rect(84, 104, 530, 236, rx=26, fill="#07182e", stroke="#5eead4", sw=2, opacity=0.82))
    panel.append(T(116, 150, "PACING CURVE", size=20, weight=700, fill="#7ff3e2", family=FONT_LATIN, ls=3.4))
    panel.append(T(584, 150, "张力 × 休息", size=20, weight=500, fill="#a8c8df", anchor="end", opacity=0.8))
    # baseline
    panel.append(line(122, 298, 580, 298, stroke="#7aa2ff", sw=1.5, opacity=0.25))
    pace_pts = [(126, 284), (186, 252), (252, 274), (322, 206), (390, 250), (456, 182), (512, 276), (574, 188)]
    # area fill
    area = f"M126 286 L" + " L".join(f"{x} {y}" for x, y in pace_pts[1:]) + " L574 300 L126 300 Z"
    panel.append(path(area, fill="url(#pace)", opacity=0.14))
    panel.append(path("M" + " L".join(f"{x} {y}" for x, y in pace_pts), stroke="url(#pace)", sw=4.5))
    for i, (x, y) in enumerate(pace_pts):
        col = "#ffd166" if i in (1, 3, 5, 7) else "#5eead4"
        panel.append(circle(x, y, 9 if i in (1, 3, 5, 7) else 7, fill=col, stroke="#06172b", sw=3))
    # labels under beats
    for x, lab in [(186, "教"), (322, "练"), (456, "变"), (574, "考")]:
        panel.append(T(x, 328, lab, size=18, weight=600, fill="#cfe6f7", anchor="middle", opacity=0.72))
    panel.append(path("M108 198 H94 M108 250 H94 M108 298 H94", stroke="#5eead4", sw=2, opacity=0.5))
    b.append(g("".join(panel), extra='filter="url(#shadow)"'))

    # ---------- level geometry ----------
    boxes = []
    # back decor towers
    boxes.append(dict(x0=1.1, y0=1.0, x1=2.1, y1=2.0, z0=0, z1=3.6, top="#3c568c", left="#223761", right="#172849"))
    boxes.append(dict(x0=3.1, y0=0.4, x1=4.0, y1=1.3, z0=0, z1=4.8, top="#3f5c94", left="#243b68", right="#182b4e"))
    boxes.append(dict(x0=5.0, y0=0.2, x1=5.9, y1=1.0, z0=0, z1=2.6, top="#365184", left="#20345c", right="#162645"))
    # main platforms
    boxes.append(dict(x0=0.0, y0=5.2, x1=2.0, y1=7.2, z0=0.0, z1=1.0, top="#5d78b0", left="#30477d", right="#20325a"))
    boxes.append(dict(x0=3.0, y0=4.0, x1=5.0, y1=6.0, z0=0.0, z1=2.0, top="#6481bc", left="#344c86", right="#233663"))
    boxes.append(dict(x0=6.0, y0=2.0, x1=8.0, y1=4.0, z0=0.0, z1=3.0, top="#6b89c6", left="#38528f", right="#253a6b"))
    boxes.append(dict(x0=9.0, y0=0.2, x1=11.0, y1=2.2, z0=0.0, z1=4.0, top="#7392d2", left="#3c5896", right="#283e72"))
    # optional side platform
    boxes.append(dict(x0=6.6, y0=5.6, x1=8.4, y1=7.4, z0=0.0, z1=1.8, top="#50709f", left="#2c4574", right="#1e3256"))
    # small steps/blocks
    boxes.append(dict(x0=2.0, y0=5.0, x1=2.7, y1=5.9, z0=0.0, z1=0.55, top="#50699c", left="#2c416f", right="#1e3054"))
    boxes.append(dict(x0=2.3, y0=4.4, x1=3.0, y1=5.2, z0=0.0, z1=1.25, top="#5772a8", left="#30477a", right="#20345b"))
    # crates on platforms
    boxes.append(dict(x0=0.25, y0=5.45, x1=0.8, y1=6.0, z0=1.0, z1=1.45, top="#7c98ce", left="#425d96", right="#2d4476"))
    boxes.append(dict(x0=6.25, y0=2.2, x1=6.85, y1=2.8, z0=3.0, z1=3.45, top="#8aa6d8", left="#48639c", right="#314a7c"))
    boxes.append(dict(x0=7.25, y0=3.15, x1=7.8, y1=3.7, z0=3.0, z1=3.32, top="#8aa6d8", left="#48639c", right="#314a7c"))
    # stacks / pillars on goal (gate posts)
    boxes.append(dict(x0=9.25, y0=0.45, x1=9.65, y1=0.85, z0=4.0, z1=6.1, top="#8faee4", left="#4a66a3", right="#324b80"))
    boxes.append(dict(x0=10.35, y0=0.45, x1=10.75, y1=0.85, z0=4.0, z1=6.1, top="#8faee4", left="#4a66a3", right="#324b80"))
    boxes.append(dict(x0=9.25, y0=0.45, x1=10.75, y1=0.85, z0=6.1, z1=6.55, top="#9dbaea", left="#506dab", right="#365087"))

    # sort back to front
    boxes.sort(key=lambda bx: bx["x0"] + bx["y0"] + bx["x1"] + bx["y1"])
    # soft ground shadow under floating island
    iso_layer = []
    # bottom underside silhouettes
    for bx in boxes:
        dh = bx["z1"] - bx["z0"]
        dep = 0.75 + min(2.0, dh * 0.42)
        iso_layer.append(underside(bx["x0"], bx["y0"], bx["x1"], bx["y1"], bx["z0"], dep))
        iso_layer.append(iso_box(**bx))

    # portal in gate (draw after gate top? gate is part of boxes; portal plane in front slightly)
    gp1, gp2 = P(9.62, 0.72, 4.0), P(10.38, 0.72, 4.0)
    gtop_l, gtop_r = P(9.62, 0.72, 6.05), P(10.38, 0.72, 6.05)
    portal_path = f"M{gp1[0]:.1f} {gp1[1]:.1f} L{gp2[0]:.1f} {gp2[1]:.1f} L{gtop_r[0]:.1f} {gtop_r[1]:.1f} Q{(gtop_l[0]+gtop_r[0])/2:.1f} {min(gtop_l[1], gtop_r[1])-38:.1f} {gtop_l[0]:.1f} {gtop_l[1]:.1f} Z"
    portal = path(portal_path, fill="url(#portal)", opacity=0.94, extra='filter="url(#glow)"') + path(portal_path, stroke="#fff6d6", sw=3, opacity=0.85)
    portal += star4((gp1[0] + gp2[0]) / 2 + 32, (gp1[1] + gp2[1]) / 2 - 24, 20, fill="#fffdf0", opacity=0.95)
    iso_layer.append(portal)

    # floating gem above optional platform
    ox, oy = P(7.5, 6.5, 3.2)
    gem = path(f"M{ox} {oy-42} L{ox+30} {oy-8} L{ox} {oy+38} L{ox-30} {oy-8} Z", fill="#ffd166", stroke="#fff6da", sw=3, extra='filter="url(#glow-sm)"')
    gem += path(f"M{ox} {oy-42} L{ox-8} {oy-8} L{ox} {oy+38} L{ox+8} {oy-8} Z", fill="#fff6da", opacity=0.5)
    gem += circle(ox, oy, 70, stroke="#ffd166", sw=2, opacity=0.35, extra='stroke-dasharray="2 10"')
    iso_layer.append(gem)

    # start beacon
    sx, sy = P(1.0, 6.2, 1.0)
    beacon = ellipse(sx, sy, 46, 20, fill="#5eead4", opacity=0.22)
    beacon += ellipse(sx, sy, 46, 20, stroke="#7ff3e2", sw=3, opacity=0.8)
    beacon += path(f"M{sx} {sy} V{sy-86}", stroke="#b9fff3", sw=4, opacity=0.9)
    beacon += path(f"M{sx} {sy-86} L{sx+52} {sy-70} L{sx} {sy-54} Z", fill="#5eead4", opacity=0.95)
    beacon += star4(sx, sy - 92, 13, fill="#ffffff", opacity=0.9)
    iso_layer.append(beacon)

    # critical path arcs
    path_layer = []
    n1, n2, n3, n4 = P(1.4, 6.0, 1.0), P(4.0, 5.0, 2.0), P(7.0, 3.0, 3.0), P(10.0, 1.2, 4.0)
    path_layer.append(ellipse(n1[0], n1[1], 30, 13, fill="#ffe7a8", opacity=0.35, extra='filter="url(#glow-sm)"'))
    path_layer.append(ellipse(n2[0], n2[1], 34, 15, fill="#ffe7a8", opacity=0.35, extra='filter="url(#glow-sm)"'))
    path_layer.append(ellipse(n3[0], n3[1], 36, 16, fill="#ffe7a8", opacity=0.35, extra='filter="url(#glow-sm)"'))
    # arcs
    path_layer.append(jump_arc(n1, n2, 92, color="#ffd166", sw=10, dash="", opacity=0.22, head=False))
    path_layer.append(jump_arc(n1, n2, 92, color="#fff0b8", sw=4.5, dash="3 12"))
    path_layer.append(jump_arc(n2, n3, 108, color="#ffd166", sw=10, dash="", opacity=0.22, head=False))
    path_layer.append(jump_arc(n2, n3, 108, color="#fff0b8", sw=4.5, dash="3 12"))
    path_layer.append(jump_arc(n3, n4, 100, color="#ffd166", sw=10, dash="", opacity=0.22, head=False))
    path_layer.append(jump_arc(n3, n4, 100, color="#fff0b8", sw=4.5, dash="3 12"))
    # optional side path (dotted teal)
    side_a = P(7.0, 3.4, 3.0)
    side_b = P(7.5, 6.4, 1.8)
    path_layer.append(path(f"M{side_a[0]:.1f} {side_a[1]:.1f} Q{(side_a[0]+side_b[0])/2-60:.1f} {(side_a[1]+side_b[1])/2-40:.1f} {side_b[0]:.1f} {side_b[1]:.1f}", stroke="#5eead4", sw=3.5, opacity=0.75, dash="2 11"))
    # nodes on platforms
    for i, (nx, ny) in enumerate([n1, n2, n3, n4]):
        path_layer.append(circle(nx, ny, 12, fill="#fff6d6", stroke="#ffb23e", sw=4))
    # small measurement ticks at gaps
    for (gx, gy) in [((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2), ((n2[0] + n3[0]) / 2, (n2[1] + n3[1]) / 2), ((n3[0] + n4[0]) / 2, (n3[1] + n4[1]) / 2)]:
        path_layer.append(line(gx - 16, gy + 36, gx + 16, gy + 36, stroke="#cfe6ff", sw=2.5, opacity=0.65))
        path_layer.append(line(gx - 16, gy + 29, gx - 16, gy + 43, stroke="#cfe6ff", sw=2.5, opacity=0.65))
        path_layer.append(line(gx + 16, gy + 29, gx + 16, gy + 43, stroke="#cfe6ff", sw=2.5, opacity=0.65))

    # combine level with a grounded shadow glow
    b.append(ellipse(860, 880, 500, 70, fill="#020812", opacity=0.5, extra='filter="url(#soft)"'))
    b.append(g("".join(iso_layer), extra='filter="url(#shadow)"'))
    b.append(g("".join(path_layer), extra='filter="url(#glow-sm)"'))

    # ---------- floating annotation chips ----------
    chip_svg, _ = chip(594, 404, "0.7× 舒适跳距", color="#7ff3e2", size=22, pad_x=18, h=46, fill="#06182c")
    b.append(g(chip_svg, extra='filter="url(#shadow-sm)"'))
    c2, _ = chip(1110, 388, "0.95× 极限跳", color="#ffd166", size=22, pad_x=18, h=46, fill="#06182c")
    b.append(g(c2, extra='filter="url(#shadow-sm)"'))
    c3, _ = chip(1000, 824, "可选支路 · 奖励", color="#8fe6ff", size=21, pad_x=18, h=44, fill="#06182c")
    b.append(g(c3, extra='filter="url(#shadow-sm)"'))
    # small key icon near optional path? add lock/key on gate
    kx, ky = 1074, 494
    b.append(circle(kx, ky, 22, fill="#06182c", stroke="#ffd166", sw=2.5))
    b.append(circle(kx - 7, ky, 7, fill="none", stroke="#ffd166", sw=3.5))
    b.append(rect(kx - 1, ky - 3, 17, 6, rx=3, fill="#ffd166"))
    b.append(rect(kx + 9, ky + 2, 4, 8, rx=1.5, fill="#ffd166"))

    # ---------- ruler / metrics panel (bottom-left) ----------
    rp = []
    rp.append(rect(84, 424, 440, 138, rx=24, fill="#07182e", stroke="#8fb7ff", sw=2, opacity=0.86))
    rp.append(T(112, 464, "PLAYER METRICS", size=19, weight=700, fill="#9fc3ff", family=FONT_LATIN, ls=3))
    rp.append(T(498, 464, "以角色实测为准", size=18, weight=500, fill="#a8c8df", anchor="end", opacity=0.72))
    rp.append(rect(116, 501, 378, 14, rx=7, fill="url(#rule)"))
    for xx in [116, 180, 244, 308, 372, 436, 494]:
        rp.append(line(xx, 500, xx, 520, stroke="#06182e", sw=2.5, opacity=0.7))
    rp.append(T(116, 544, "0", size=17, weight=500, fill="#9fb9d6", family=FONT_LATIN))
    rp.append(T(352, 544, "0.7× 必经", size=18, weight=600, fill="#7ff3e2", anchor="middle"))
    rp.append(T(494, 544, "0.95× 极限", size=17, weight=600, fill="#ffd166", anchor="end"))
    b.append(g("".join(rp), extra='filter="url(#shadow)"'))

    # ---------- clouds / foreground ----------
    # stylized cloud banks around island
    b.append(path("M0 850 C120 812 220 822 330 848 C440 874 540 862 640 880 C760 902 860 886 970 890 C1090 894 1210 858 1330 862 C1440 866 1520 842 1600 826 L1600 1000 L0 1000 Z", fill="#071a2c", opacity=0.88))
    b.append(path("M0 902 C170 864 310 888 470 914 C630 940 790 914 950 918 C1110 922 1270 900 1420 912 C1500 918 1550 912 1600 900 L1600 1000 L0 1000 Z", fill="#04101c", opacity=0.96))
    # tiny floating rocks
    for (rx, ry, s) in [(260, 660, 16), (1440, 640, 20), (420, 220, 12), (940, 750, 11)]:
        b.append(path(f"M{rx} {ry-s} L{rx+s} {ry} L{rx+s*0.4} {ry+s} L{rx-s*0.8} {ry+s*0.3} Z", fill="#1a3c5c", opacity=0.75))
    for (sx, sy, sr) in [(680, 150, 14), (1460, 450, 16), (160, 590, 13), (880, 250, 10), (1360, 760, 12)]:
        b.append(star4(sx, sy, sr, fill="#e6fbff", opacity=0.8))

    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "关卡与空间：一座白盒浮岛、一条金色关键路径与一条节奏曲线",
                    "原创主视觉：青蓝色夜空下漂浮着一座等距白盒关卡，平台、台阶、高塔与门由几何体搭成；一条发光的金色关键路径以三段跳跃弧线从起点旗帜通向终点光门，可选支路通向宝石，左下是角色度量尺，左上悬浮着一条有起伏的教学、练习、变化、考核节奏曲线。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/level-design-hero.svg"
    out.write_text(hero_level(), encoding="utf-8")
    print(out)
