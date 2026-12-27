from common import *
import math


def hero_designer():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#05081a"/><stop offset=".5" stop-color="#0a1638"/><stop offset="1" stop-color="#1b1a4a"/>
    </linearGradient>
    <radialGradient id="sun" cx=".42" cy=".38" r=".7">
      <stop stop-color="#fff6d8"/><stop offset=".42" stop-color="#ffd57a"/><stop offset=".82" stop-color="#ff9c4d"/><stop offset="1" stop-color="#f0653f"/>
    </radialGradient>
    <radialGradient id="warm" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffb45a" stop-opacity=".5"/><stop offset=".55" stop-color="#ff8a4c" stop-opacity=".16"/><stop offset="1" stop-color="#ff8a4c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cool" cx=".5" cy=".5" r=".5">
      <stop stop-color="#4f7cff" stop-opacity=".5"/><stop offset="1" stop-color="#4f7cff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="door" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#7f9bff"/><stop offset=".4" stop-color="#3f5cf0"/><stop offset="1" stop-color="#1c2ca6"/>
    </linearGradient>
    <linearGradient id="doorEdge" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#dfe9ff" stop-opacity=".85"/><stop offset=".5" stop-color="#9bb6ff" stop-opacity=".2"/><stop offset="1" stop-color="#ffd57a" stop-opacity=".75"/>
    </linearGradient>
    <radialGradient id="portal" cx=".5" cy=".36" r=".8">
      <stop stop-color="#ffffff"/><stop offset=".28" stop-color="#b9f0ff"/><stop offset=".62" stop-color="#5a86ff"/><stop offset="1" stop-color="#1b2a8a"/>
    </radialGradient>
    <linearGradient id="islandTop" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#2a458c"/><stop offset=".55" stop-color="#172c60"/><stop offset="1" stop-color="#0e1c42"/>
    </linearGradient>
    <linearGradient id="islandSide" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#0e1c42"/><stop offset="1" stop-color="#050a1a"/>
    </linearGradient>
    <linearGradient id="card" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff6e0"/><stop offset="1" stop-color="#ffd99a"/>
    </linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff5c8"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#f2993f"/>
    </linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#bfe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#6c8bff" stop-opacity="0"/>
    </linearGradient>
    """)

    b = []
    # background
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid)" , opacity=0.8))
    b.append(circle(650, 620, 560, fill="url(#cool)", opacity=0.7))
    b.append(circle(1000, 420, 620, fill="url(#warm)"))
    b.append(starfield(seed=11, count=110, y1=760, opacity=0.78))

    # orbit lines
    for r, o, dash in [(360, .16, ""), (470, .14, "3 18"), (610, .1, "2 24"), (760, .07, "")]:
        b.append(circle(870, 450, r, stroke="#a9c4ff", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))
    b.append(path(arc_path(870, 450, 520, -160, -20), stroke="#ffd98a", sw=3, opacity=0.4))
    b.append(path(arc_path(870, 450, 640, -145, -55), stroke="#8fb7ff", sw=2, opacity=0.32))

    # sun
    b.append(circle(1010, 396, 246, fill="url(#sun)"))
    b.append(circle(1010, 396, 246, stroke="#fff2c8", sw=3, opacity=0.5))
    b.append(circle(1010, 396, 272, stroke="#ffcf7a", sw=2, opacity=0.34, extra='stroke-dasharray="2 14"'))
    for i, yy in enumerate([300, 356, 420, 484, 544]):
        b.append(path(f"M790 {yy} Q1010 {yy-18} 1230 {yy}", stroke="#fff8e0", sw=14, opacity=0.055))

    # far floating rocks / islands
    b.append(path("M130 720 Q210 660 320 686 Q400 704 450 750 Q350 780 236 772 Q170 764 130 720 Z", fill="#13265a", opacity=0.75))
    b.append(path("M1260 250 Q1340 212 1420 240 Q1470 258 1500 292 Q1400 302 1330 290 Q1280 278 1260 250 Z", fill="#1a2f6a", opacity=0.7))

    # ---------- floating main island ----------
    # top face
    b.append(path("M816 688 L1230 746 L852 856 L438 782 Z", fill="url(#islandTop)", stroke="#7e9cff", sw=2.5, opacity=0.98, extra='filter="url(#shadow)"'))
    # side cliffs
    b.append(path("M438 782 L852 856 L852 930 Q800 948 760 922 Q700 934 660 892 Q600 902 566 862 Q500 862 476 824 Z", fill="url(#islandSide)", stroke="#3858b0", sw=2))
    b.append(path("M852 856 L1230 746 L1230 818 Q1180 852 1124 830 Q1070 866 1012 842 Q962 892 900 878 Q876 916 852 930 Z", fill="#081228", stroke="#2a4794", sw=2))
    # cliff edge light
    b.append(path("M438 782 L852 856 L1230 746", stroke="#a9c4ff", sw=3, opacity=0.6))
    b.append(path("M852 856 L852 928", stroke="#4e70cc", sw=2.5, opacity=0.7))
    # strata lines
    for d in ["M512 816 Q560 840 630 838", "M590 858 Q630 878 700 868", "M912 880 Q960 870 1000 842", "M1010 846 Q1060 852 1100 828", "M1120 830 Q1160 826 1192 804"]:
        b.append(path(d, stroke="#5476c8", sw=2, opacity=0.35))
    # glowing path across top face (golden route to door)
    b.append(path("M560 792 C620 780 676 762 728 736 L752 724", stroke="#ffd166", sw=12, opacity=0.26), )
    b.append(path("M560 792 C620 780 676 762 728 736 L752 724", stroke="#ffe7a8", sw=4, opacity=0.95, dash="2 14"))
    b.append(path("M980 772 C930 748 890 728 860 706", stroke="#9fe8ff", sw=3, opacity=0.7, dash="2 12"))
    for (px, py) in [(560, 792), (640, 776), (700, 754), (752, 724)]:
        b.append(circle(px, py, 8, fill="#fff3c4", stroke="#ffb23e", sw=3))
    # signpost of two arrows on right side of island: subtle branch
    b.append(path("M982 760 L1010 742 M1010 742 L998 742 M1010 742 L1006 754", stroke="#9fe8ff", sw=3.5, opacity=0.75))
    b.append(circle(982, 760, 7, fill="#9fe8ff"))

    # ---------- door ----------
    # back glow beam
    b.append(path("M650 740 L630 240 Q790 120 950 240 L930 740 Z", fill="url(#beam)", opacity=0.35, extra='filter="url(#soft)"'))
    # outer frame
    arch_outer = "M614 742 L614 446 A176 176 0 0 1 966 446 L966 742 Z"
    arch_inner = "M674 742 L674 470 A116 116 0 0 1 906 470 L906 742 Z"
    b.append(rect(596, 728, 388, 36, rx=12, fill="#1a2f68", stroke="#6c8bff", sw=2.5))
    b.append(rect(618, 744, 344, 30, rx=10, fill="#0e1d48", stroke="#3c5cc0", sw=2))
    b.append(g(
        path(arch_outer, fill="url(#door)", stroke="url(#doorEdge)", sw=6) +
        path(arch_outer, stroke="#0b1540", sw=2, opacity=0.5),
        extra='filter="url(#shadow)"'
    ))
    # inner portal
    b.append(g(path(arch_inner, fill="url(#portal)") + path(arch_inner, stroke="#dff6ff", sw=3, opacity=0.85), extra='filter="url(#glow-sm)"'))
    # portal horizon inside
    b.append(path("M684 640 Q790 600 896 640 L896 736 L684 736 Z", fill="#6fd3ff", opacity=0.5))
    b.append(path("M684 660 Q790 624 896 660", stroke="#ffffff", sw=3, opacity=0.65))
    # portal ripple arcs
    for r in [44, 76, 108]:
        b.append(path(arc_path(790, 560, r, 200, 340), stroke="#ffffff", sw=2, opacity=0.34))
    b.append(star4(790, 560, 30, fill="#ffffff", opacity=0.95, extra='filter="url(#glow-sm)"'))
    b.append(circle(790, 560, 12, fill="#fff6d8"))
    # door frame trims and keystone
    b.append(path(arch_outer, stroke="#cfe0ff", sw=2, opacity=0.4, extra='stroke-dasharray="2 10"'))
    # keystone diamond
    b.append(path("M790 222 L828 266 L790 310 L752 266 Z", fill="url(#gold)", stroke="#fff6da", sw=3))
    b.append(star4(790, 266, 18, fill="#1c2ca6", opacity=0.8))
    # frame side circuit ticks
    for yy in range(500, 700, 34):
        b.append(line(632, yy, 656, yy, stroke="#cfe0ff", sw=4, opacity=0.45))
        b.append(line(924, yy, 948, yy, stroke="#ffe2a1", sw=4, opacity=0.6))
    # small lights up the arch
    for ang in [210, 225, 240, 255, 270, 285, 300, 315, 330]:
        a = math.radians(ang)
        px, py = 790 + 146 * math.cos(a), 496 + 146 * math.sin(a)
        b.append(circle(round(px, 1), round(py, 1), 5, fill="#fff3c4", opacity=0.85))
    # threshold glow spilling onto island
    b.append(ellipse(790, 746, 190, 26, fill="#ffe2a1", opacity=0.44, extra='filter="url(#soft)"'))
    b.append(path("M612 742 H968", stroke="#fff3d1", sw=4, opacity=0.85))

    # ---------- player pawn ----------
    pawn = []
    pawn.append(ellipse(0, 22, 38, 12, fill="#0a1430", opacity=0.55))
    pawn.append(path("M-26 18 Q-22 -23 -12 -30 L12 -30 Q22 -23 26 18 Z", fill="url(#card)", stroke="#ffffff", sw=2.5))
    pawn.append(circle(0, -52, 24, fill="url(#card)", stroke="#ffffff", sw=2.5))
    pawn.append(path("M-9 -56 Q0 -47 9 -56", stroke="#e2993e", sw=4, opacity=0.65))
    b.append(g("".join(pawn), transform="translate(660 748) scale(1.2)", extra='filter="url(#shadow-sm)"'))
    # dotted intent arrow from pawn to door
    b.append(path("M700 734 C726 718 746 706 760 696", stroke="#fff3c4", sw=4, opacity=0.9, dash="3 10"))
    b.append(path("M746 690 L764 694 L752 710", stroke="#fff3c4", sw=4, opacity=0.9))

    # ---------- floating cards ----------
    # card 1: checklist / rule card (left)
    c1 = []
    c1.append(rect(-74, -96, 148, 192, rx=18, fill="url(#card)", stroke="#ffffff", sw=2.5))
    c1.append(rect(-48, -64, 58, 12, rx=6, fill="#2338c9", opacity=0.85))
    c1.append(rect(-48, -34, 96, 8, rx=4, fill="#2338c9", opacity=0.28))
    c1.append(rect(-48, -12, 76, 8, rx=4, fill="#2338c9", opacity=0.28))
    c1.append(circle(-30, 34, 15, fill="#2338c9"))
    c1.append(path("M-38 34 l6 6 l12 -14", stroke="#fff7e0", sw=4))
    c1.append(rect(-6, 27, 54, 8, rx=4, fill="#2338c9", opacity=0.4))
    c1.append(circle(-30, 66, 15, fill="none", stroke="#2338c9", sw=3.5, opacity=0.5))
    c1.append(rect(-6, 59, 42, 8, rx=4, fill="#2338c9", opacity=0.25))
    b.append(g("".join(c1), transform="translate(392 516) rotate(-13)", extra='filter="url(#shadow)"'))
    # tiny connector
    b.append(circle(482, 590, 5, fill="#ffd166", opacity=0.8))

    # card 2: branch diagram (top-left)
    c2 = []
    c2.append(rect(-82, -58, 164, 116, rx=16, fill="#132760", stroke="#7f9bff", sw=2.5, opacity=0.95))
    c2.append(circle(-46, 0, 13, fill="#ffd166"))
    c2.append(path("M-33 0 H-10 M-10 0 C4 0 6 -28 24 -28 M-10 0 C4 0 6 28 24 28", stroke="#a9c4ff", sw=4))
    c2.append(circle(33, -28, 10, fill="#9fe8ff"))
    c2.append(circle(33, 28, 10, fill="#ff9a7a"))
    b.append(g("".join(c2), transform="translate(300 306) rotate(7)", extra='filter="url(#shadow)"'))

    # card 3: state boxes (right upper)
    c3 = []
    c3.append(rect(-88, -52, 176, 104, rx=16, fill="#101f4f", stroke="#ffd57a", sw=2, opacity=0.92))
    for i, (xx, col) in enumerate([(-52, "#9fe8ff"), (0, "#ffd166"), (52, "#ff9a7a")]):
        c3.append(rect(xx - 20, -20, 40, 40, rx=11, fill=col, opacity=0.95))
        if i < 2:
            c3.append(path(f"M{xx+24} 0 H{xx+28}", stroke="#fff3d1", sw=4))
    b.append(g("".join(c3), transform="translate(1278 318) rotate(-6)", extra='filter="url(#shadow)"'))

    # floating dice (top-center-left)
    dice = []
    dice.append(path("M0 -46 L48 -18 L0 10 L-48 -18 Z", fill="#fff6e0", stroke="#ffffff", sw=2.5))
    dice.append(path("M-48 -18 L0 10 L0 62 L-48 34 Z", fill="#e9c07a", stroke="#fff6e0", sw=2))
    dice.append(path("M48 -18 L0 10 L0 62 L48 34 Z", fill="#c98d4c", stroke="#fde6b8", sw=2))
    for (px, py) in [(-18, -18), (0, -18), (18, -18), (-22, 12), (20, 26), (0, 44)]:
        dice.append(circle(px - 6, py + 12, 5, fill="#2338c9", opacity=0.85))
    b.append(g("".join(dice), transform="translate(548 296) rotate(-10)", extra='filter="url(#shadow)"'))

    # floating key (right-lower)
    key = []
    key.append(circle(-66, 0, 34, fill="none", stroke="url(#gold)", sw=16))
    key.append(circle(-66, 0, 34, fill="none", stroke="#fff6da", sw=4, opacity=0.5))
    key.append(rect(-34, -9, 150, 18, rx=9, fill="url(#gold)"))
    key.append(rect(76, 6, 16, 32, rx=5, fill="url(#gold)"))
    key.append(rect(48, 6, 14, 24, rx=5, fill="url(#gold)"))
    key.append(circle(-66, 0, 12, fill="#1a2a78"))
    b.append(g("".join(key), transform="translate(1286 620) rotate(-19)", extra='filter="url(#shadow)"'))
    # dashed orbit around key
    b.append(ellipse(1260, 606, 150, 76, stroke="#ffd57a", sw=2, opacity=0.35, extra='stroke-dasharray="3 12" transform="rotate(-19 1260 606)"'))

    # little coin/star tokens
    for (cx, cy, r, col) in [(1196, 520, 14, "#ffd166"), (1330, 760, 10, "#9fe8ff"), (452, 330, 8, "#ffd166"), (1128, 214, 9, "#ffd166")]:
        b.append(circle(cx, cy, r, fill=col, opacity=0.9, extra='filter="url(#glow-sm)"'))

    # sparkles
    for (sx, sy, sr) in [(240, 220, 16), (560, 470, 12), (1420, 520, 18), (980, 170, 12), (1430, 170, 11), (330, 650, 10)]:
        b.append(star4(sx, sy, sr, fill="#fff6da", opacity=0.8))

    # cloud sea foreground
    b.append(path("M0 878 C130 828 250 842 370 880 C470 912 560 880 660 906 C760 932 880 920 1000 902 C1140 882 1260 904 1380 880 C1470 862 1540 870 1600 858 L1600 1000 L0 1000 Z", fill="#050916", opacity=0.92))
    b.append(path("M0 924 C170 890 300 902 460 932 C620 962 760 944 920 934 C1100 922 1280 940 1600 908 L1600 1000 L0 1000 Z", fill="#04070f"))
    b.append(circle(820, 610, 330, fill="#6c8bff", opacity=0.12, extra='filter="url(#soft)"'))
    # vignette
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "规则与意图：立在分岔路径尽头的规则之门",
                    "原创主视觉：深蓝星空与金色落日之间，一座悬浮岛托起发光的拱门；一道金色虚线路径从小棋子通向门前的台阶，周围漂浮着规则卡、分支图、骰子与钥匙。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-designer-hero.svg"
    out.write_text(hero_designer(), encoding="utf-8")
    print(out)
