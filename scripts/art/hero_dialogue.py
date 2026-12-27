from common import *
import math


def bez(p0, p1, p2, p3):
    return f"M{p0[0]} {p0[1]} C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}"


def speech_card(x, y, angle, scale=1.0, dark=False):
    fill = "#13204e" if dark else "#fff4dd"
    stroke = "#8f7bff" if dark else "#ffffff"
    line = "#c4b5fd" if dark else "#5a57c8"
    out = rect(-88, -56, 176, 96, rx=20, fill=fill, stroke=stroke, sw=2.5)
    out += path("M-48 40 L-62 68 L-16 40 Z", fill=fill, stroke=stroke, sw=2.5)
    out += line_fix(-48, 40, -16, 40, fill)
    out += circle(-62, -28, 8, fill="#ffd166" if not dark else "#c4b5fd")
    out += rect(-44, -35, 86, 10, rx=5, fill=line, opacity=0.8)
    out += rect(-62, -6, 118, 8, rx=4, fill=line, opacity=0.42)
    out += rect(-62, 14, 82, 8, rx=4, fill=line, opacity=0.32)
    return g(out, transform=f"translate({x} {y}) rotate({angle}) scale({scale})", extra='filter="url(#shadow-sm)"')


def line_fix(x1, y1, x2, y2, fill):
    return line(x1, y1, x2, y2, stroke=fill, sw=4)


def hero_dialogue():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#070817"/><stop offset=".5" stop-color="#120f36"/><stop offset="1" stop-color="#26154e"/>
    </linearGradient>
    <radialGradient id="moon" cx=".4" cy=".36" r=".7">
      <stop stop-color="#fff7e8"/><stop offset=".38" stop-color="#ffd9c2"/><stop offset=".75" stop-color="#e9a8e8"/><stop offset="1" stop-color="#a879f2"/>
    </radialGradient>
    <radialGradient id="halo" cx=".5" cy=".5" r=".5">
      <stop stop-color="#a879ff" stop-opacity=".55"/><stop offset=".55" stop-color="#a879ff" stop-opacity=".15"/><stop offset="1" stop-color="#a879ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="haloGold" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffd166" stop-opacity=".65"/><stop offset=".55" stop-color="#ffb45a" stop-opacity=".2"/><stop offset="1" stop-color="#ffb45a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff7d6"/><stop offset=".45" stop-color="#ffd166"/><stop offset="1" stop-color="#ff9f4a"/>
    </linearGradient>
    <linearGradient id="lantern" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#fffbe6"/><stop offset=".45" stop-color="#ffd875"/><stop offset="1" stop-color="#ff9b52"/>
    </linearGradient>
    <linearGradient id="page" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fffaf0"/><stop offset=".6" stop-color="#ffeecf"/><stop offset="1" stop-color="#f3cfa2"/>
    </linearGradient>
    <linearGradient id="pageShade" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#f8e3c2"/><stop offset="1" stop-color="#d8b48e"/>
    </linearGradient>
    <linearGradient id="cover" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#4259e0"/><stop offset=".6" stop-color="#2434a8"/><stop offset="1" stop-color="#141c66"/>
    </linearGradient>
    <linearGradient id="beam" x1="0" y1="1" x2="0" y2="0">
      <stop stop-color="#ffe7a8" stop-opacity=".55"/><stop offset=".5" stop-color="#c4a2ff" stop-opacity=".18"/><stop offset="1" stop-color="#c4a2ff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="feather" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#ffffff"/><stop offset=".5" stop-color="#e5d8ff"/><stop offset="1" stop-color="#a78bfa"/>
    </linearGradient>
    <linearGradient id="activeEdge" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#8f7bff"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#fff3c4"/>
    </linearGradient>
    <linearGradient id="edgeCool" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#c4b5fd"/><stop offset="1" stop-color="#67e8f9"/>
    </linearGradient>
    """)

    b = []
    # background
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.55))
    b.append(circle(1040, 350, 620, fill="url(#halo)", opacity=0.86))
    b.append(circle(520, 520, 460, fill="#38bdf8", opacity=0.08, extra='filter="url(#soft)"'))
    b.append(starfield(seed=67, count=120, y1=760, opacity=0.8))

    # orbit arcs
    for r, o, dash in [(360, .12, ""), (480, .1, "3 18"), (630, .07, "2 24")]:
        b.append(circle(850, 470, r, stroke="#c4b5fd", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))

    # moon
    b.append(circle(1066, 296, 188, fill="url(#moon)", opacity=0.96))
    b.append(circle(1066, 296, 188, stroke="#fff6e6", sw=3, opacity=0.55))
    b.append(circle(1066, 296, 214, stroke="#ffd9c2", sw=2, opacity=0.35, extra='stroke-dasharray="2 12"'))
    for i, yy in enumerate([214, 262, 312, 360, 404]):
        b.append(path(f"M880 {yy} Q1066 {yy-16} 1252 {yy}", stroke="#fff8ec", sw=12, opacity=0.06))

    # distant hills / paper mountains
    b.append(path("M0 790 C140 730 250 752 370 792 C480 830 580 790 700 808 C850 832 960 780 1100 792 C1250 806 1400 756 1600 800 L1600 1000 L0 1000 Z", fill="#0d0b2b", opacity=0.85))
    b.append(path("M0 880 C220 826 400 856 580 886 C760 916 920 868 1100 872 C1300 876 1460 842 1600 868 L1600 1000 L0 1000 Z", fill="#070718", opacity=0.94))

    # ---------- light rays from book ----------
    b.append(path("M520 820 L300 200 L720 120 L800 800 Z", fill="url(#beam)", opacity=0.28, extra='filter="url(#soft)"'))
    b.append(path("M1080 820 L1320 190 L940 140 L800 800 Z", fill="url(#beam)", opacity=0.24, extra='filter="url(#soft)"'))

    # ---------- floating speech-bubble cards (behind tree) ----------
    b.append(speech_card(250, 398, -9, 1.0))
    b.append(speech_card(1332, 548, 7, 0.94))
    b.append(speech_card(760, 124, -2, 0.8, dark=True))

    # ---------- dialogue tree ----------
    nodes = {
        "root": (800, 650, "line", "#c4b5fd"),
        "L1": (628, 498, "line", "#a5b4fc"),
        "R1": (978, 502, "line", "#c4b5fd"),
        "C1": (534, 394, "choice", "#67e8f9"),
        "C2": (1060, 394, "choice", "#ffd166"),
        "A1": (404, 296, "locked", "#6f6a8f"),
        "A2": (596, 278, "line", "#8fd8ff"),
        "A3": (468, 170, "end", "#67e8f9"),
        "B1": (1206, 286, "line", "#ffe7a8"),
        "B2": (1004, 270, "locked", "#7b6f9c"),
        "END": (1342, 198, "bigend", "#ffd166"),
    }
    edges = [
        ("root", "L1", "cool", (740, 610, 680, 560)),
        ("root", "R1", "gold", (860, 610, 920, 560)),
        ("L1", "C1", "cool", (600, 470, 566, 436)),
        ("R1", "C2", "gold", (1006, 470, 1038, 436)),
        ("C1", "A1", "locked", (500, 362, 452, 336)),
        ("C1", "A2", "cool", (562, 356, 580, 322)),
        ("A2", "A3", "cool", (570, 246, 526, 214)),
        ("C2", "B1", "gold", (1090, 354, 1140, 326)),
        ("C2", "B2", "locked", (1034, 356, 1018, 318)),
        ("B1", "END", "gold", (1248, 254, 1296, 228)),
    ]
    # edge layers
    edge_layer = []
    for a, bnode, kind, ctrl in edges:
        x1, y1 = nodes[a][0], nodes[a][1]
        x2, y2 = nodes[bnode][0], nodes[bnode][1]
        c1x, c1y, c2x, c2y = ctrl
        d = f"M{x1} {y1} C{c1x} {c1y} {c2x} {c2y} {x2} {y2}"
        if kind == "locked":
            edge_layer.append(path(d, stroke="#6b6590", sw=3.5, opacity=0.5, dash="4 10"))
        elif kind == "gold":
            edge_layer.append(path(d, stroke="#ffb84d", sw=14, opacity=0.18, extra='filter="url(#glow-sm)"'))
            edge_layer.append(path(d, stroke="url(#activeEdge)", sw=5.5, opacity=0.98, extra='filter="url(#glow-sm)"'))
            edge_layer.append(path(d, stroke="#fffbe8", sw=2, opacity=0.85, dash="1 14"))
        else:
            edge_layer.append(path(d, stroke="#7c7cff", sw=12, opacity=0.16, extra='filter="url(#glow-sm)"'))
            edge_layer.append(path(d, stroke="url(#edgeCool)", sw=4.5, opacity=0.95))
            edge_layer.append(path(d, stroke="#f0fbff", sw=1.8, opacity=0.8, dash="1 13"))

    # node halo glows first
    for k, (x, y, typ, col) in nodes.items():
        if typ == "bigend":
            edge_layer.append(circle(x, y, 130, fill="url(#haloGold)"))
        elif typ == "end":
            edge_layer.append(circle(x, y, 70, fill="url(#halo)", opacity=0.75))
        elif typ != "locked":
            edge_layer.append(circle(x, y, 58, fill="url(#halo)", opacity=0.62))

    # draw nodes
    for k, (x, y, typ, col) in nodes.items():
        if typ == "line":
            edge_layer.append(circle(x, y, 44, stroke=col, sw=1.8, opacity=0.42, extra='stroke-dasharray="2 8"'))
            edge_layer.append(circle(x, y, 32, fill="#0d1134", stroke=col, sw=4, extra='filter="url(#glow-sm)"'))
            edge_layer.append(circle(x, y, 22, fill=col, opacity=0.22))
            # speech bubble icon
            edge_layer.append(rect(x - 14, y - 11, 28, 19, rx=6, fill="none", stroke=col, sw=2.8))
            edge_layer.append(path(f"M{x-6} {y+8} l-4 8 l11 -8 Z", fill=col, opacity=0.95))
            edge_layer.append(circle(x - 6, y - 1.5, 2.2, fill=col) + circle(x, y - 1.5, 2.2, fill=col) + circle(x + 6, y - 1.5, 2.2, fill=col))
        elif typ == "choice":
            edge_layer.append(g(rect(-36, -36, 72, 72, rx=14, fill="#0d1134", stroke=col, sw=4, extra='filter="url(#glow-sm)"') + rect(-26, -26, 52, 52, rx=10, fill=col, opacity=0.18), transform=f"translate({x} {y}) rotate(45)"))
            # branching icon
            edge_layer.append(circle(x - 14, y, 5, fill=col))
            edge_layer.append(path(f"M{x-9} {y} H{x+2} M{x+2} {y} C{x+10} {y} {x+10} {y-12} {x+18} {y-12} M{x+2} {y} C{x+10} {y} {x+10} {y+12} {x+18} {y+12}", stroke=col, sw=3.2))
            edge_layer.append(circle(x + 21, y - 12, 4, fill=col) + circle(x + 21, y + 12, 4, fill=col))
            # small condition badge (key/coin)
            edge_layer.append(circle(x + 38, y - 38, 17, fill="#0b1030", stroke=col, sw=2.5))
            edge_layer.append(circle(x + 34, y - 38, 5, fill="none", stroke=col, sw=2.5) + rect(x + 38, y - 40.5, 10, 5, rx=2, fill=col))
        elif typ == "locked":
            edge_layer.append(circle(x, y, 32, fill="#0b0d22", stroke="#6b6590", sw=3, opacity=0.85, extra='stroke-dasharray="4 6"'))
            edge_layer.append(rect(x - 11, y - 3, 22, 18, rx=5, fill="none", stroke="#9a93bb", sw=3))
            edge_layer.append(path(f"M{x-6} {y-3} V{y-10} A6 6 0 0 1 {x+6} {y-10} V{y-3}", stroke="#9a93bb", sw=3))
            edge_layer.append(circle(x, y + 5, 2.6, fill="#9a93bb"))
        elif typ == "end":
            edge_layer.append(circle(x, y, 34, fill="#0d1134", stroke=col, sw=4, extra='filter="url(#glow-sm)"'))
            edge_layer.append(star_n(x, y, 20, 8, 8, -90, fill=col, opacity=0.95))
            edge_layer.append(star4(x, y, 10, fill="#ffffff", opacity=0.95))
        elif typ == "bigend":
            # lantern ribs & caps
            edge_layer.append(ellipse(x, y, 34, 64, fill="none", stroke="#fff6d6", sw=3, opacity=0.7))
            edge_layer.append(ellipse(x, y, 62, 64, fill="none", stroke="#fff6d6", sw=3, opacity=0.6))
            edge_layer.append(circle(x, y, 62, fill="url(#lantern)", stroke="#fffbe8", sw=4, extra='filter="url(#glow)"'))
            edge_layer.append(circle(x, y, 76, stroke="#ffe7a8", sw=2, opacity=0.5, extra='stroke-dasharray="3 10"'))
            edge_layer.append(rect(x - 28, y - 78, 56, 16, rx=7, fill="url(#gold)", stroke="#fff6d6", sw=2))
            edge_layer.append(rect(x - 24, y + 64, 48, 15, rx=7, fill="url(#gold)", stroke="#fff6d6", sw=2))
            edge_layer.append(line(x, y + 79, x, y + 118, stroke="#ffd166", sw=4, opacity=0.85))
            edge_layer.append(star_n(x, y + 126, 12, 5, 6, -90, fill="#ffd166", opacity=0.9))
            edge_layer.append(star4(x, y, 28, fill="#ffffff", opacity=0.95))
            edge_layer.append(path(f"M{x-18} {y} h36 M{x} {y-18} v36", stroke="#ffb84d", sw=4, opacity=0.7))
    b.append(g("".join(edge_layer)))

    # ---------- floating tokens around tree ----------
    # key token near C2, flag near A2
    b.append(g(circle(-17, 0, 12, fill="none", stroke="#ffd166", sw=5) + rect(1, -4, 40, 8, rx=4, fill="#ffd166") + rect(28, 2, 7, 14, rx=2, fill="#ffd166") + rect(16, 2, 6, 11, rx=2, fill="#ffd166"), transform="translate(1188 168) rotate(24)", extra='filter="url(#shadow-sm)"'))
    b.append(g(path("M0 32 V-28", stroke="#8fd8ff", sw=4) + path("M0 -28 L38 -16 L0 -4 Z", fill="#67e8f9") + circle(0, 34, 8, fill="#8fd8ff"), transform="translate(702 306) rotate(8)"))

    # fireflies around tree
    for (fx, fy, col, rr) in [(356, 436, "#ffd166", 5), (702, 402, "#c4b5fd", 4), (902, 384, "#ffd166", 5), (1128, 520, "#67e8f9", 4), (770, 246, "#c4b5fd", 4), (1372, 318, "#ffd166", 5), (520, 226, "#ffd166", 4), (1230, 430, "#ffd166", 4), (332, 236, "#c4b5fd", 4), (930, 188, "#8fd8ff", 4)]:
        b.append(circle(fx, fy, rr + 5, fill=col, opacity=0.22, extra='filter="url(#glow-sm)"'))
        b.append(circle(fx, fy, rr, fill=col, opacity=0.95))

    # ---------- open book ----------
    bk = []
    # glow under book
    bk.append(ellipse(800, 852, 430, 66, fill="#8f7bff", opacity=0.4, extra='filter="url(#soft)"'))
    bk.append(ellipse(800, 842, 330, 52, fill="#ffd166", opacity=0.25, extra='filter="url(#soft)"'))
    # cover bottom
    bk.append(path("M800 888 L392 848 L328 904 L800 962 L1272 904 L1208 848 Z", fill="url(#cover)", stroke="#9db8ff", sw=3))
    # page edges stack
    bk.append(path("M800 884 C650 846 500 842 374 858 L354 880 C510 864 660 878 800 914 C940 878 1090 864 1246 880 L1226 858 C1100 842 950 846 800 884 Z", fill="#e7c99c", stroke="#fff3d9", sw=2))
    # left page
    bk.append(path("M800 798 C680 764 544 758 424 778 L390 856 C530 838 676 852 800 890 Z", fill="url(#page)", stroke="#fffaf0", sw=3))
    # right page
    bk.append(path("M800 798 C920 764 1056 758 1176 778 L1210 856 C1070 838 924 852 800 890 Z", fill="url(#pageShade)", stroke="#fffaf0", sw=3))
    # page curvature highlight
    bk.append(path("M794 800 C680 770 548 764 432 782", stroke="#ffffff", sw=4, opacity=0.55))
    bk.append(path("M806 800 C920 770 1052 764 1168 782", stroke="#ffffff", sw=4, opacity=0.45))
    # spine shadow
    bk.append(path("M800 798 L800 890", stroke="#b58d65", sw=5, opacity=0.55))
    bk.append(path("M792 802 C788 830 788 860 794 888", stroke="#ffffff", sw=4, opacity=0.4))
    # page text lines
    for i in range(5):
        yy = 800 + i * 14
        bk.append(path(f"M{756 - i * 4} {yy + 6} C{668 - i * 2} {yy - 8} {566 - i * 2} {yy - 8} {482 - i * 2} {yy + 6}", stroke="#6b62b8", sw=3, opacity=0.4))
    for i in range(4):
        yy = 810 + i * 14
        bk.append(path(f"M{850 + i * 4} {yy + 4} C924 {yy - 10} 1012 {yy - 10} 1096 {yy + 4}", stroke="#5a5797", sw=3, opacity=0.35))
        bk.append(path(f"M{850 + i * 4} {yy + 4} C924 {yy - 10} 1012 {yy - 10} 1096 {yy + 4}", stroke="#ffffff", sw=1.2, opacity=0.35))
    # small icons on pages: branch diagram left, lines right
    bk.append(circle(500, 818, 8, fill="#2338c9", opacity=0.7) + path("M508 818 H540 M540 818 L556 808 M540 818 L556 828", stroke="#2338c9", sw=3, opacity=0.6) + circle(560, 806, 5, fill="#2338c9", opacity=0.6) + circle(560, 830, 5, fill="#2338c9", opacity=0.6))
    # ribbon bookmark
    bk.append(path("M818 890 C816 930 834 946 828 978 L858 960 L886 978 C876 946 868 920 862 888 Z", fill="url(#gold)", stroke="#fff6da", sw=2.5))
    # radiating light sparkles on spine
    bk.append(star4(800, 804, 26, fill="#fff6d6", opacity=0.9))
    bk.append(circle(800, 804, 16, fill="#ffd166", opacity=0.6, extra='filter="url(#glow-sm)"'))
    b.append(g("".join(bk), extra='filter="url(#shadow)"'))

    # trunk from book to root
    b.append(path("M800 796 C792 752 790 706 800 656", stroke="#ffd166", sw=16, opacity=0.22, extra='filter="url(#glow-sm)"'))
    b.append(path("M800 796 C792 752 790 706 800 656", stroke="url(#activeEdge)", sw=5, opacity=0.95))
    b.append(path("M800 796 C792 752 790 706 800 656", stroke="#fffbe8", sw=2, opacity=0.8, dash="2 14"))
    # small branches/leaves from trunk
    b.append(path("M796 738 C760 720 744 706 724 688 M804 724 C836 706 852 692 870 676", stroke="#c4b5fd", sw=3.5, opacity=0.75))
    b.append(star4(720, 684, 12, fill="#ffd166", opacity=0.9) + star4(874, 672, 10, fill="#8fd8ff", opacity=0.85))

    # ---------- quill pen (left) ----------
    q = []
    q.append(path("M0 0 C36 -78 120 -144 208 -150 C160 -92 96 -28 22 18 Z", fill="url(#feather)", stroke="#fff6ea", sw=2.5))
    q.append(path("M0 0 C44 -60 114 -118 190 -142", stroke="#5a57c8", sw=4))
    for i in range(7):
        t = i / 7
        bx = 38 + t * 130
        by = -46 - t * 86
        q.append(path(f"M{bx:.0f} {by:.0f} l{22 - i * 2} {26 - i * 2}", stroke="#8f7bff", sw=2.4, opacity=0.55))
    q.append(path("M0 0 L-28 34 L-10 26 L-4 44 L8 12 Z", fill="#ffd166", stroke="#fff6d6", sw=2))
    q.append(path("M-10 26 C-40 44 -78 38 -106 66", stroke="#8f7bff", sw=3, opacity=0.7, dash="3 8"))
    b.append(g("".join(q), transform="translate(190 590) rotate(-10)", extra='filter="url(#shadow)"'))

    # flying paper pages / small birds
    for (px, py, sc, rot) in [(1480, 380, 0.8, 14), (160, 230, 0.72, -18), (330, 640, 0.62, 8)]:
        pg = rect(-22, -28, 44, 56, rx=5, fill="#fff4dd", stroke="#ffffff", sw=2)
        pg += line(-12, -10, 12, -10, stroke="#8f7bff", sw=2.5, opacity=0.6) + line(-12, 2, 8, 2, stroke="#8f7bff", sw=2.5, opacity=0.4)
        b.append(g(pg, transform=f"translate({px} {py}) rotate({rot}) scale({sc})", opacity=0.9, extra='filter="url(#shadow-sm)"'))

    # sparkles
    for (sx, sy, sr) in [(250, 170, 14), (960, 140, 11), (1460, 260, 15), (650, 600, 10), (1400, 680, 11), (120, 740, 12), (720, 90, 9)]:
        b.append(star4(sx, sy, sr, fill="#fff3d1", opacity=0.82))

    # foreground mists
    b.append(path("M0 940 C160 910 330 918 500 940 C680 964 860 946 1040 934 C1220 922 1400 938 1600 916 L1600 1000 L0 1000 Z", fill="#050514", opacity=0.92))
    b.append(circle(800, 820, 420, fill="#8f7bff", opacity=0.13, extra='filter="url(#soft)"'))
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "对话与分支：从摊开的书页上长出一棵发光的对话节点树",
                    "原创主视觉：紫色月夜下，一本摊开的书浮在中央，书页发出金光；一棵由对话节点、菱形选择节点、上锁分支与纸灯笼结局组成的光之树从书脊向上生长，一条金色高亮路径穿过条件节点通向大灯笼，周围漂浮着对话气泡卡片、羽毛笔与纸页。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/dialogue-systems-hero.svg"
    out.write_text(hero_dialogue(), encoding="utf-8")
    print(out)
