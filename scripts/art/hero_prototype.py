from common import *
import math


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def decision_orb(x, y, color, kind, label, r=50):
    out = []
    out.append(circle(x, y, r + 14, stroke=color, sw=2, opacity=0.34, extra='stroke-dasharray="2 10"'))
    out.append(circle(x, y, r, fill=color, stroke="#ffffff", sw=3, opacity=0.96, extra='filter="url(#glow-sm)"'))
    out.append(circle(x, y, r - 10, fill="none", stroke="#07142a", sw=2, opacity=0.25))
    if kind == "keep":
        out.append(path(f"M{x-22} {y+2} l15 16 l28 -32", stroke="#082314", sw=10))
    elif kind == "kill":
        out.append(path(f"M{x-20} {y-20} l40 40 M{x+20} {y-20} l-40 40", stroke="#3b0b16", sw=10))
    else:
        out.append(path(arc_path(x, y, 22, -50, 230), stroke="#3a2205", sw=9))
        ax, ay = polar(x, y, 22, -50)
        out.append(path(f"M{ax} {ay} l-4 -17 l17 3 Z", fill="#3a2205"))
    out.append(T(x, y + r + 34, label, size=21, weight=800, fill=color, anchor="middle", family=FONT_LATIN, ls=3))
    return "".join(out)


def hero_prototype():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#050a14"/><stop offset=".5" stop-color="#091a2c"/><stop offset="1" stop-color="#10283a"/>
    </linearGradient>
    <radialGradient id="lime" cx=".5" cy=".5" r=".5">
      <stop stop-color="#a3e635" stop-opacity=".38"/><stop offset=".55" stop-color="#a3e635" stop-opacity=".1"/><stop offset="1" stop-color="#a3e635" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="amber" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffb85a" stop-opacity=".45"/><stop offset="1" stop-color="#ffb85a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bezel" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#8fb7ff"/><stop offset=".5" stop-color="#3f5cf0"/><stop offset="1" stop-color="#a3e635"/>
    </linearGradient>
    <radialGradient id="dial" cx=".45" cy=".4" r=".68">
      <stop stop-color="#143552"/><stop offset=".6" stop-color="#0b1e36"/><stop offset="1" stop-color="#06101f"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff7d6"/><stop offset=".45" stop-color="#ffd166"/><stop offset="1" stop-color="#ff9b4a"/>
    </linearGradient>
    <linearGradient id="limeGrad" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#ecfccb"/><stop offset=".45" stop-color="#a3e635"/><stop offset="1" stop-color="#4d9a22"/>
    </linearGradient>
    <linearGradient id="coralGrad" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#ffd0c2"/><stop offset=".45" stop-color="#ff7a59"/><stop offset="1" stop-color="#d24a55"/>
    </linearGradient>
    <linearGradient id="amberGrad" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff0b8"/><stop offset=".5" stop-color="#ffc04d"/><stop offset="1" stop-color="#e58a2e"/>
    </linearGradient>
    <linearGradient id="paper" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#fff8e8"/><stop offset=".55" stop-color="#f4dfbd"/><stop offset="1" stop-color="#d7b788"/>
    </linearGradient>
    <linearGradient id="cardboard" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#e8bd85"/><stop offset=".55" stop-color="#c2905f"/><stop offset="1" stop-color="#8f613c"/>
    </linearGradient>
    <linearGradient id="flame" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#f7fee7"/><stop offset=".35" stop-color="#bef264"/><stop offset=".7" stop-color="#ffd166"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="padTop" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#31507f"/><stop offset="1" stop-color="#142a4d"/>
    </linearGradient>
    <linearGradient id="note" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff3b0"/><stop offset="1" stop-color="#ffd166"/>
    </linearGradient>
    <radialGradient id="glass" cx=".4" cy=".35" r=".7">
      <stop stop-color="#bff3ff"/><stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#1d4ed8"/>
    </radialGradient>
    """)

    b = []
    # background
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.75))
    b.append(circle(360, 760, 560, fill="url(#lime)", opacity=0.8))
    b.append(circle(1180, 280, 560, fill="url(#amber)", opacity=0.8))
    b.append(starfield(seed=71, count=110, y1=780, opacity=0.78))
    for r, o, dash in [(420, .13, ""), (540, .1, "3 18"), (690, .07, "2 24")]:
        b.append(circle(1020, 392, r, stroke="#9bd6ff", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))

    # ---------- big stopwatch ----------
    wx, wy, wr = 1024, 392, 242
    sw = []
    # crown & side button
    sw.append(rect(wx - 26, wy - wr - 58, 52, 44, rx=12, fill="#20396e", stroke="#b9d4ff", sw=3))
    sw.append(rect(wx - 40, wy - wr - 70, 80, 20, rx=10, fill="url(#gold)", stroke="#fff6da", sw=2))
    sw.append(line(wx, wy - wr + 10, wx, wy - wr - 16, stroke="#b9d4ff", sw=12))
    sw.append(g(rect(-10, -20, 20, 40, rx=7, fill="#20396e", stroke="#b9d4ff", sw=3), transform=f"translate({wx + wr + 6} {wy - 128}) rotate(38)"))
    # body
    sw.append(circle(wx, wy, wr, fill="#0a162c", stroke="url(#bezel)", sw=16, extra='filter="url(#shadow)"'))
    sw.append(circle(wx, wy, wr - 14, fill="url(#dial)", stroke="#cfe6ff", sw=2, opacity=0.65))
    sw.append(circle(wx, wy, wr - 26, stroke="#6f95d8", sw=1.5, opacity=0.45))
    # highlight 60-minute sector (12 o'clock clockwise 55 degrees)
    x1, y1 = polar(wx, wy, wr - 64, -90)
    x2, y2 = polar(wx, wy, wr - 64, -30)
    sw.append(path(f"M{wx} {wy} L{x1:.1f} {y1:.1f} A{wr-64} {wr-64} 0 0 1 {x2:.1f} {y2:.1f} Z", fill="#a3e635", opacity=0.16))
    sw.append(path(arc_path(wx, wy, wr - 64, -90, -30), stroke="#a3e635", sw=12, opacity=0.85, extra='filter="url(#glow-sm)"'))
    sw.append(circle(x2, y2, 11, fill="#f7fee7", stroke="#65a30d", sw=3))
    # ticks
    for i in range(60):
        deg = i * 6 - 90
        major = i % 5 == 0
        r1 = wr - 34 if major else wr - 26
        r2 = wr - 18
        a = polar(wx, wy, r1, deg)
        c = polar(wx, wy, r2, deg)
        sw.append(line(round(a[0], 1), round(a[1], 1), round(c[0], 1), round(c[1], 1), stroke="#dff1ff" if major else "#7ea4e0", sw=5 if major else 2, opacity=0.9 if major else 0.55))
    # numerals
    for deg, txt in [(-90, "60"), (0, "15"), (90, "30"), (180, "45")]:
        px, py = polar(wx, wy, wr - 54, deg)
        sw.append(T(round(px, 1), round(py + 9, 1), txt, size=24, weight=700, fill="#cfe6ff", anchor="middle", family=FONT_LATIN, opacity=0.8))
    # hand
    hx, hy = polar(wx, wy, wr - 78, -42)
    sw.append(line(wx, wy, round(hx, 1), round(hy, 1), stroke="#f7fee7", sw=6, extra='filter="url(#glow-sm)"'))
    sw.append(line(wx, wy, round(hx, 1), round(hy, 1), stroke="#a3e635", sw=3))
    sw.append(circle(wx, wy, 20, fill="#0a162c", stroke="#a3e635", sw=5))
    sw.append(circle(wx, wy, 7, fill="#f7fee7"))
    b.append(g("".join(sw)))

    # ---------- floating cardboard cube (top-left) ----------
    cb = []
    cb.append(path("M0 -54 L62 -22 L0 10 L-62 -22 Z", fill="#e8bd85", stroke="#fff1d6", sw=2.5))
    cb.append(path("M-62 -22 L0 10 L0 78 L-62 46 Z", fill="url(#cardboard)", stroke="#ffe7c2", sw=2))
    cb.append(path("M62 -22 L0 10 L0 78 L62 46 Z", fill="#9e6d43", stroke="#f2d0a4", sw=2))
    cb.append(path("M-31 -38 L31 -6 L31 10 L-31 -22 Z", fill="#ffe3b8", opacity=0.6))
    cb.append(path("M-10 -66 L42 -40 L32 -34 L-20 -60 Z", fill="#cbd5e1", opacity=0.8))
    cb.append(path("M-62 0 L0 32", stroke="#ffd9a3", sw=2, opacity=0.45))
    cb.append(path("M62 2 L0 36", stroke="#6b4428", sw=2, opacity=0.4))
    cb.append(star4(-26, 30, 11, fill="#0b1b2f", opacity=0.4))
    b.append(g("".join(cb), transform="translate(304 238) rotate(-8)", extra='filter="url(#shadow)"'))

    # sticky note left
    nt = []
    nt.append(path("M-92 -72 H80 L96 -56 V74 H-92 Z", fill="url(#note)", stroke="#fff8d8", sw=2.5))
    nt.append(path("M80 -72 L96 -56 H80 Z", fill="#e8b84b"))
    nt.append(T(-24, 32, "?", size=98, weight=800, fill="#132452", anchor="middle", family=FONT_LATIN))
    nt.append(path("M-56 52 Q-28 62 4 52", stroke="#132452", sw=6, opacity=0.55))
    nt.append(rect(-58, -48, 62, 9, rx=4.5, fill="#132452", opacity=0.32))
    nt.append(rect(-58, -30, 98, 9, rx=4.5, fill="#132452", opacity=0.2))
    b.append(g("".join(nt), transform="translate(190 500) rotate(-7)", extra='filter="url(#shadow)"'))

    # ---------- launchpad (bottom-left) ----------
    pad = []
    # underside
    pad.append(path("M238 806 L830 862 L760 934 L300 886 Z", fill="#071527", stroke="#254873", sw=2))
    # top
    pad.append(path("M252 774 L636 730 L794 794 L414 848 Z", fill="url(#padTop)", stroke="#8fb7ff", sw=3))
    pad.append(path("M414 848 L794 794 L794 822 L414 878 Z", fill="#122544", stroke="#456ca6", sw=2))
    pad.append(path("M252 774 L414 848 L414 878 L252 804 Z", fill="#0c1b35", stroke="#3a5d96", sw=2))
    # checker front edge
    for i in range(12):
        t0 = i / 12
        x0 = 414 + (794 - 414) * t0
        y0 = 848 + (794 - 848) * t0
        x1 = 414 + (794 - 414) * ((i + 1) / 12)
        y1 = 848 + (794 - 848) * ((i + 1) / 12)
        col = "#a3e635" if i % 2 == 0 else "#122544"
        pad.append(path(f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f} L{x1:.1f} {y1+18:.1f} L{x0:.1f} {y0+18:.1f} Z", fill=col, opacity=0.85 if i % 2 == 0 else 0.5))
    # launch mark
    pad.append(ellipse(520, 782, 86, 30, fill="none", stroke="#a3e635", sw=3, opacity=0.8, extra='stroke-dasharray="6 8"'))
    pad.append(ellipse(520, 782, 48, 17, fill="#a3e635", opacity=0.25))
    # small greybox blocks on pad
    pad.append(path("M610 760 L668 750 L706 770 L706 802 L646 816 L610 792 Z", fill="#3b5a8c", stroke="#b9d4ff", sw=2.5))
    pad.append(path("M610 760 L646 784 L706 770 L668 750 Z", fill="#6989c2", stroke="#dff1ff", sw=2))
    pad.append(path("M610 760 L646 784 L646 816 L610 792 Z", fill="#223c67", stroke="#8fb7ff", sw=2))
    # support tower
    for (l, r) in [((334, 756), (370, 582)), ((388, 752), (356, 582))]:
        pad.append(line(l[0], l[1], r[0], r[1], stroke="#7ea4e0", sw=5))
    for yy in [720, 672, 624, 586]:
        pad.append(line(336, yy, 384, yy - 6, stroke="#7ea4e0", sw=4))
    pad.append(circle(362, 568, 12, fill="#ffd166", stroke="#fff6da", sw=3, extra='filter="url(#glow-sm)"'))
    pad.append(circle(362, 568, 24, stroke="#ffd166", sw=2, opacity=0.4, extra='stroke-dasharray="2 8"'))
    # tape roll + ruler near bottom-left
    pad.append(circle(286, 818, 32, fill="#f4dfbd", stroke="#fff8e8", sw=4))
    pad.append(circle(286, 818, 16, fill="#16294d", stroke="#c2905f", sw=4))
    pad.append(g(rect(-10, -88, 20, 176, rx=6, fill="#8fb7ff", stroke="#dff1ff", sw=2, opacity=0.85) + "".join(line(-10, yy, 2 if i % 2 else 10, yy, stroke="#07142a", sw=2.5, opacity=0.7) for i, yy in enumerate(range(-76, 80, 20))), transform="translate(770 888) rotate(74)"))
    b.append(g("".join(pad), extra='filter="url(#shadow)"'))

    # ---------- trajectory & fork ----------
    # dotted flight path
    b.append(path("M516 770 C650 690 760 590 880 470 C980 378 1070 330 1160 304", stroke="#a3e635", sw=16, opacity=0.16, extra='filter="url(#glow-sm)"'))
    b.append(path("M516 770 C650 690 760 590 880 470 C980 378 1070 330 1160 304", stroke="#d9f99d", sw=5, opacity=0.95, dash="2 16"))
    for i, (t, x, y) in enumerate([(0.1, 588, 726), (0.28, 690, 636), (0.72, 1054, 358), (0.86, 1116, 322)]):
        b.append(circle(x, y, 6, fill="#ecfccb", opacity=0.9))
    # fork node
    fx, fy = 1160, 304
    b.append(circle(fx, fy, 16, fill="#ecfccb", stroke="#65a30d", sw=5, extra='filter="url(#glow-sm)"'))
    b.append(circle(fx, fy, 32, stroke="#d9f99d", sw=2, opacity=0.5, extra='stroke-dasharray="2 8"'))
    # branches to decisions
    b.append(path(f"M{fx} {fy} C1240 250 1290 208 1318 202", stroke="#a3e635", sw=6, opacity=0.95, dash="2 12"))
    b.append(path(f"M{fx} {fy} C1240 350 1300 418 1342 426", stroke="#ff9a7a", sw=4.5, opacity=0.8, dash="2 12"))
    b.append(path(f"M{fx} {fy} C1180 392 1188 462 1190 500", stroke="#ffd166", sw=4, opacity=0.72, dash="2 12"))

    # ---------- rocket ----------
    rk = []
    # flame below (local +y)
    rk.append(path("M-42 126 C-58 172 -24 204 0 252 C24 204 58 172 42 126 Z", fill="url(#flame)", opacity=0.95, extra='filter="url(#glow-sm)"'))
    rk.append(path("M-22 126 C-28 160 -12 182 0 212 C12 182 28 160 22 126 Z", fill="#f7fee7", opacity=0.95))
    rk.append(path("M-34 136 C-48 170 -24 192 -4 232", stroke="#ffd166", sw=4, opacity=0.7))
    # fins
    rk.append(path("M-58 42 L-118 132 L-64 112 Z", fill="url(#limeGrad)", stroke="#f7fee7", sw=3))
    rk.append(path("M58 42 L118 132 L64 112 Z", fill="url(#limeGrad)", stroke="#f7fee7", sw=3))
    rk.append(path("M-58 42 L-118 132 L-82 124 Z", fill="#4d9a22", opacity=0.5))
    # thruster
    rk.append(path("M-42 104 L42 104 L30 134 L-30 134 Z", fill="#2d4270", stroke="#b9d4ff", sw=3))
    # body
    rk.append(rect(-60, -86, 120, 196, rx=44, fill="url(#paper)", stroke="#fffaf0", sw=3.5))
    # cardboard bands
    rk.append(path("M-59 26 Q0 44 59 26 L59 52 Q0 68 -59 52 Z", fill="#c2905f", opacity=0.78))
    rk.append(path("M-52 112 Q0 126 52 112 L48 132 Q0 144 -48 132 Z", fill="#b9865a", opacity=0.82))
    # corrugation lines
    for yy in [44, 58, 70]:
        rk.append(path(f"M-49 {yy} Q0 {yy+13} 49 {yy}", stroke="#6b4428", sw=2, opacity=0.35))
    # tape strips
    rk.append(rect(-26, -86, 52, 22, rx=4, fill="#fff8dc", opacity=0.75, extra='transform="rotate(-4 0 -76)"'))
    rk.append(rect(-60, 84, 34, 16, rx=3, fill="#fef3c7", opacity=0.8, extra='transform="rotate(12 -43 92)"'))
    # nose cone
    rk.append(path("M-60 -86 C-46 -136 -22 -164 0 -186 C22 -164 46 -136 60 -86 Q0 -104 -60 -86 Z", fill="url(#coralGrad)", stroke="#fff6ea", sw=3.5))
    rk.append(path("M0 -186 C-10 -154 -16 -122 -18 -92 L0 -96 Z", fill="#fff3e0", opacity=0.35))
    rk.append(circle(0, -188, 8, fill="#ffd166", stroke="#fff6da", sw=2))
    # porthole
    rk.append(circle(0, -18, 35, fill="#0b1b36", stroke="#fffaf0", sw=7))
    rk.append(circle(0, -18, 25, fill="url(#glass)"))
    rk.append(star4(-7, -24, 10, fill="#ffffff", opacity=0.9) + circle(9, -10, 3, fill="#ffffff", opacity=0.8))
    # rivets
    for (rx, ry) in [(-46, -66), (46, -66), (-46, 0), (46, 0), (-42, 78), (42, 78)]:
        rk.append(circle(rx, ry, 4, fill="#8a6a48", opacity=0.8))
    # patch with "01"
    rk.append(rect(-30, 6, 60, 34, rx=8, fill="#132452", stroke="#8fb7ff", sw=2))
    rk.append(T(0, 32, "01", size=24, weight=800, fill="#d9f99d", anchor="middle", family=FONT_LATIN, ls=1.5))
    # smoke trail puffs
    b.append(g("".join(rk), transform="translate(886 470) rotate(-38)", extra='filter="url(#shadow)"'))
    for (px, py, pr, o) in [(760, 594, 40, .3), (690, 650, 28, .24), (632, 692, 20, .18)]:
        b.append(circle(px, py, pr, fill="#dff1ff", opacity=o))

    # ---------- decision orbs ----------
    b.append(decision_orb(1372, 196, "#a3e635", "keep", "KEEP", 52))
    b.append(decision_orb(1392, 446, "#ff7a59", "kill", "KILL", 48))
    b.append(decision_orb(1188, 566, "#ffc04d", "refactor", "REFACTOR", 40))

    # ---------- checklist sticky note (bottom right) ----------
    nt2 = []
    nt2.append(path("M-100 -76 H80 L100 -56 V80 H-100 Z", fill="url(#note)", stroke="#fff8d8", sw=2.5))
    nt2.append(path("M80 -76 L100 -56 H80 Z", fill="#e8b84b"))
    nt2.append(T(-76, -34, "ONE QUESTION", size=19, weight=800, fill="#132452", family=FONT_LATIN, ls=2.2, opacity=0.82))
    items = [("KEEP IF", "lime", True), ("KILL IF", "coral", True), ("TIMEBOX", "blue", False)]
    for i, (lab, kind, checked) in enumerate(items):
        yy = -4 + i * 28
        col = {"lime": "#3f7a16", "coral": "#c2474f", "blue": "#1d4ed8"}[kind]
        nt2.append(rect(-78, yy - 13, 18, 18, rx=5, fill=col if checked else "none", stroke="#132452", sw=2.5))
        if checked:
            nt2.append(path(f"M-74 {yy-4} l5 5 l10 -11", stroke="#fefce8", sw=3.2))
        nt2.append(T(-50, yy + 3, lab, size=18, weight=700, fill="#132452", family=FONT_LATIN, ls=1.4, opacity=0.86))
    b.append(g("".join(nt2), transform="translate(1384 700) rotate(5)", extra='filter="url(#shadow)"'))

    # small sparkles & tokens
    for (sx, sy, sr) in [(520, 200, 15), (760, 120, 11), (1500, 330, 13), (860, 862, 12), (1560, 640, 15), (80, 300, 11), (640, 420, 9)]:
        b.append(star4(sx, sy, sr, fill="#f7fee7", opacity=0.8))
    # little plus icons
    for (px, py, s, col) in [(450, 332, 12, "#a3e635"), (880, 216, 10, "#ffd166"), (1480, 542, 12, "#8fe6ff"), (116, 650, 9, "#a3e635")]:
        b.append(path(f"M{px-s} {py} H{px+s} M{px} {py-s} V{py+s}", stroke=col, sw=4, opacity=0.7))

    # foreground clouds / smoke
    b.append(path("M0 900 C150 866 300 882 450 910 C610 940 760 916 920 914 C1100 912 1280 892 1440 906 C1520 912 1560 906 1600 894 L1600 1000 L0 1000 Z", fill="#06121f", opacity=0.9))
    b.append(path("M0 950 C200 926 370 940 560 958 C740 974 920 956 1100 950 C1290 944 1470 956 1600 938 L1600 1000 L0 1000 Z", fill="#040a12", opacity=0.95))
    # launch smoke puffs foreground
    for (px, py, pr, o) in [(388, 902, 56, .14), (460, 916, 40, .11), (320, 922, 34, .1)]:
        b.append(circle(px, py, pr, fill="#d9f99d", opacity=o))
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "原型与验证：一只纸板火箭从灰盒发射台起飞，穿过 60 分钟秒表飞向保留或砍掉的分岔",
                    "原创主视觉：深蓝夜空下，一只用纸板、胶带和折纸做成的 01 号小火箭从灰盒发射台升空，尾部喷出青绿与金色火焰；后方是巨大的 60:00 秒表表盘，虚线飞行轨迹通向一个分岔节点，分别连向带对勾的 KEEP、带叉号的 KILL 与 REFACTOR 三枚发光圆章，右下角贴着一张写有 ONE QUESTION 的黄色便签。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/prototype-fast-hero.svg"
    out.write_text(hero_prototype(), encoding="utf-8")
    print(out)
