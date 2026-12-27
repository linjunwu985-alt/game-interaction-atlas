from common import *
import math

def hero_feel():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#050813"/><stop offset=".52" stop-color="#0a1733"/><stop offset="1" stop-color="#1d1838"/>
    </linearGradient>
    <radialGradient id="warm" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ffb347" stop-opacity=".55"/><stop offset=".55" stop-color="#ff7a45" stop-opacity=".2"/><stop offset="1" stop-color="#ff7a45" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sun" cx=".42" cy=".36" r=".72">
      <stop stop-color="#fff7d6"/><stop offset=".45" stop-color="#ffd166"/><stop offset=".8" stop-color="#ff8b4d"/><stop offset="1" stop-color="#f0563f"/>
    </radialGradient>
    <radialGradient id="cool" cx=".5" cy=".5" r=".5">
      <stop stop-color="#58b9ff" stop-opacity=".5"/><stop offset="1" stop-color="#58b9ff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#122a55"/><stop offset="1" stop-color="#050914"/>
    </linearGradient>
    <linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#0d1b3b"/><stop offset="1" stop-color="#04070f"/>
    </linearGradient>
    <linearGradient id="slash" x1="0" y1="1" x2="1" y2="0">
      <stop stop-color="#2338c9" stop-opacity=".1"/><stop offset=".38" stop-color="#3b6df2"/><stop offset=".8" stop-color="#8fdcff"/><stop offset="1" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="slash2" x1="0" y1="1" x2="1" y2="0">
      <stop stop-color="#5eead4" stop-opacity="0"/><stop offset=".6" stop-color="#67e8f9"/><stop offset="1" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="burst" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#ffffff"/><stop offset=".45" stop-color="#fff3b0"/><stop offset="1" stop-color="#ffb23e"/>
    </linearGradient>
    <linearGradient id="dummy" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#ffb46a"/><stop offset=".55" stop-color="#ff7a59"/><stop offset="1" stop-color="#d64458"/>
    </linearGradient>
    <linearGradient id="dummyhead" x1=".2" y1="0" x2=".8" y2="1">
      <stop stop-color="#fff1c9"/><stop offset=".55" stop-color="#ffd27a"/><stop offset="1" stop-color="#ff9f58"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#fff3b0"/><stop offset=".45" stop-color="#ffb23e"/><stop offset="1" stop-color="#ff6b5e"/>
    </linearGradient>
    <linearGradient id="chipglow" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#a8c4ff"/><stop offset="1" stop-color="#6c8bff"/>
    </linearGradient>
    """)

    b = []
    # ---------- background ----------
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.75))
    b.append(circle(900, 480, 620, fill="url(#warm)"))
    b.append(circle(460, 640, 500, fill="url(#cool)", opacity=0.55))
    b.append(starfield(seed=23, count=96, y1=720, opacity=0.7))

    # big quiet rings
    for r, o, dash in [(330, .14, ""), (430, .12, "3 16"), (560, .09, "2 22"), (700, .06, "")]:
        b.append(circle(905, 486, r, stroke="#ffd98a", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))

    # sun disc behind the impact
    b.append(circle(905, 486, 252, fill="url(#sun)", opacity=0.96))
    b.append(circle(905, 486, 252, stroke="#fff2c6", sw=3, opacity=0.55))
    b.append(circle(905, 486, 278, stroke="#ffcf7c", sw=1.5, opacity=0.32, extra='stroke-dasharray="2 12"'))
    # sun horizontal light bands
    for i, y in enumerate([380, 432, 492, 552, 610]):
        b.append(path(f"M690 {y} Q905 {y-18} 1120 {y}", stroke="#fff8df", sw=10 + i * 2, opacity=0.06))

    # distant hills
    b.append(path("M0 806 C130 742 250 760 372 800 C500 842 610 786 730 798 C860 812 985 752 1110 772 C1250 794 1380 742 1600 790 L1600 1000 L0 1000 Z", fill="url(#hill2)"))
    b.append(path("M0 878 C180 820 330 850 500 884 C670 918 830 856 1010 858 C1190 860 1380 820 1600 852 L1600 1000 L0 1000 Z", fill="url(#hill)", opacity=0.96))

    # ---------- slash trails (behind burst & dummy) ----------
    slash_trails = (
        path("M76 890 C310 800 570 676 900 486 L942 552 C622 724 380 842 168 940 Z", fill="url(#slash)", opacity=0.92)
        + path("M256 844 C450 754 668 640 900 504 L925 542 C700 674 490 784 322 884 Z", fill="url(#slash2)", opacity=0.75)
        + path("M452 770 C602 690 750 608 900 512 L914 544 C766 640 616 722 486 802 Z", fill="#f2fbff", opacity=0.9)
        + path("M110 862 C360 768 600 660 890 492", stroke="#b8e9ff", sw=3, opacity=0.7)
        + path("M330 900 C520 812 716 704 930 566", stroke="#6c8bff", sw=8, opacity=0.35)
    )
    b.append(g(slash_trails, extra='filter="url(#glow-sm)"'))
    # speed streaks
    for (x1, y1, x2, y2, o) in [(140, 690, 360, 610, .5), (100, 742, 250, 684, .35), (230, 610, 400, 548, .3), (520, 900, 760, 804, .3)]:
        b.append(line(x1, y1, x2, y2, stroke="#9bd9ff", sw=3, opacity=o))

    # ---------- target dummy ----------
    dummy = []
    # stand
    dummy.append(ellipse(0, 470, 132, 30, fill="#0c1730", stroke="#3a5aa8", sw=2, opacity=0.95))
    dummy.append(ellipse(0, 462, 96, 20, fill="#16294f", stroke="#5c7fd6", sw=1.5, opacity=0.9))
    dummy.append(rect(-16, 250, 32, 215, rx=14, fill="#22386b", stroke="#5476c8", sw=2))
    dummy.append(rect(-7, 270, 6, 170, rx=3, fill="#8fb7ff", opacity=0.35))
    # arms
    dummy.append(rect(-150, 88, 62, 46, rx=23, fill="url(#dummy)", stroke="#ffd3a1", sw=2, opacity=0.98))
    dummy.append(rect(88, 92, 62, 46, rx=23, fill="url(#dummy)", stroke="#ffd3a1", sw=2, opacity=0.98))
    # body
    dummy.append(path("M-102 34 C-122 92 -120 246 -86 300 C-54 344 56 344 88 300 C122 246 122 92 102 34 C72 -4 -72 -4 -102 34 Z",
                      fill="url(#dummy)", stroke="#ffd7ad", sw=3))
    # side highlight
    dummy.append(path("M-84 54 C-100 110 -98 230 -72 284", stroke="#ffe2bb", sw=10, opacity=0.45))
    dummy.append(path("M72 66 C96 120 96 230 68 282", stroke="#b52d4f", sw=14, opacity=0.25))
    # belly target
    dummy.append(circle(0, 186, 70, fill="#fff3da", opacity=0.96))
    dummy.append(circle(0, 186, 52, fill="none", stroke="#ff6b59", sw=12))
    dummy.append(circle(0, 186, 31, fill="#ffcf6a"))
    dummy.append(circle(0, 186, 12, fill="#fff7de"))
    # patches / stitches
    dummy.append(rect(-66, 268, 44, 26, rx=6, fill="#ffe9c4", opacity=0.75, extra='transform="rotate(-10 -44 281)"'))
    dummy.append(path("M-86 102 L-68 108 M-88 116 L-70 122 M-90 130 L-72 136", stroke="#fff0d0", sw=4, opacity=0.8))
    # head
    dummy.append(circle(0, -36, 70, fill="url(#dummyhead)", stroke="#fff4d8", sw=3))
    dummy.append(circle(-22, -44, 9, fill="#1a2346"))
    dummy.append(circle(24, -44, 9, fill="#1a2346"))
    dummy.append(path("M-26 -46 L-18 -42 M-18 -46 L-26 -42 M20 -46 L28 -42 M28 -46 L20 -42", stroke="#fff3da", sw=3, opacity=0.8))
    dummy.append(path("M-13 -12 Q0 -2 14 -12", stroke="#1a2346", sw=5, opacity=0.85))
    # antenna
    dummy.append(path("M0 -104 C2 -136 22 -142 22 -166", stroke="#ffe2a6", sw=5, opacity=0.9))
    dummy.append(circle(22, -174, 10, fill="#fff6d5", extra='filter="url(#glow-sm)"'))
    # motion lines behind dummy
    dummy.append(path("M120 60 L176 36 M132 94 L196 76 M128 250 L182 268", stroke="#ffd9a1", sw=4, opacity=0.45))
    b.append(g("".join(dummy), transform="translate(1112 332) rotate(11 0 220)", extra='filter="url(#shadow)"'))

    # ---------- impact burst ----------
    fx, fy = 912, 492
    # shockwaves
    b.append(circle(fx, fy, 214, stroke="#fff0bd", sw=4, opacity=0.72, extra='stroke-dasharray="6 18"'))
    b.append(circle(fx, fy, 286, stroke="#ffd07a", sw=2.5, opacity=0.46, extra='stroke-dasharray="2 20"'))
    b.append(circle(fx, fy, 372, stroke="#ffb36a", sw=2, opacity=0.26, extra='stroke-dasharray="2 26"'))
    # radial rays
    rays = []
    for i in range(20):
        ang = math.radians(i * 18 + 4)
        r1 = 210 if i % 2 == 0 else 180
        r2 = 392 if i % 2 == 0 else 300
        rays.append(line(fx + r1 * math.cos(ang), fy + r1 * math.sin(ang), fx + r2 * math.cos(ang), fy + r2 * math.sin(ang),
                         stroke="#ffe7a8", sw=4 if i % 2 == 0 else 2.5, opacity=0.55 if i % 2 == 0 else 0.34))
    b.append(g("".join(rays), extra='filter="url(#glow-sm)"'))
    # star burst
    b.append(g(star_n(fx, fy, 176, 46, 16, -84, fill="url(#burst)", opacity=0.98) + star_n(fx, fy, 122, 40, 12, -76, fill="#fffbe8", opacity=0.98),
               extra='filter="url(#glow)"'))
    b.append(circle(fx, fy, 46, fill="#ffffff", extra='filter="url(#glow)"'))
    b.append(star4(fx, fy, 22, fill="#ffcf6a", opacity=0.9))
    # crisp arc accents
    b.append(path(arc_path(fx, fy, 238, -150, -28), stroke="#fff6da", sw=5, opacity=0.75))
    b.append(path(arc_path(fx, fy, 326, -132, -62), stroke="#ffcf7c", sw=3, opacity=0.5))

    # shards / debris
    debris = []
    for (dx, dy, s, rot, col, o) in [(-250, -190, 20, 18, "#ffe3a1", .9), (160, -245, 16, 40, "#fff6da", .85), (275, -110, 22, 12, "#ffb84d", .8),
                                     (310, 100, 14, 30, "#ffe3a1", .75), (150, 245, 18, 55, "#ff8b5e", .8), (-190, 235, 15, 22, "#9fe8ff", .8),
                                     (-330, 40, 12, 45, "#ffd27a", .7), (60, -310, 12, 10, "#9fe8ff", .7), (-100, -288, 10, 35, "#ffd27a", .8),
                                     (340, -15, 10, 20, "#ffffff", .7)]:
        px, py = fx + dx, fy + dy
        debris.append(rect(px - s / 2, py - s / 2, s, s, rx=4, fill=col, opacity=o, extra=f'transform="rotate({rot} {px} {py})"'))
    for _ in range(22):
        ang = math.radians((_ * 53) % 360)
        rr = 200 + ((_ * 71) % 190)
        debris.append(circle(fx + rr * math.cos(ang), fy + rr * math.sin(ang), 3 + (_ % 3), fill="#fff0c2", opacity=0.75))
    debris.append(star4(fx - 290, fy + 150, 22, fill="#ffe7a8", opacity=0.9))
    debris.append(star4(fx + 250, fy - 190, 18, fill="#ffffff", opacity=0.85))
    debris.append(star4(fx + 322, fy + 168, 15, fill="#ffd27a", opacity=0.8))
    b.append(g("".join(debris), extra='filter="url(#shadow-sm)"'))

    # ---------- feedback chips (glass badges) ----------
    chips_def = [
        # x, y, accent, icon-builder
        (520, 252, "#ffd166", "pause"),
        (1270, 236, "#9fe8ff", "camera"),
        (474, 592, "#8fb7ff", "sound"),
        (1318, 642, "#ff9a7a", "spark"),
        (748, 156, "#ffe7a8", "flash"),
    ]
    chip_svg = []
    for (cx, cy, col, kind) in chips_def:
        # connector toward burst
        tx = fx + (cx - fx) * 0.44
        ty = fy + (cy - fy) * 0.44
        chip_svg.append(line(cx, cy, tx, ty, stroke=col, sw=2, opacity=0.28, dash="3 10"))
        chip_svg.append(circle(tx, ty, 5, fill=col, opacity=0.6))
        chip_svg.append(circle(cx, cy, 50, fill="#0a1731", stroke=col, sw=2.4, opacity=0.92))
        chip_svg.append(circle(cx, cy, 58, stroke=col, sw=1.5, opacity=0.3, extra='stroke-dasharray="2 9"'))
        if kind == "pause":
            chip_svg.append(rect(cx - 17, cy - 21, 12, 42, rx=4, fill=col))
            chip_svg.append(rect(cx + 5, cy - 21, 12, 42, rx=4, fill=col))
        elif kind == "camera":
            chip_svg.append(rect(cx - 25, cy - 17, 42, 34, rx=9, fill="none", stroke=col, sw=4))
            chip_svg.append(path(f"M{cx+17} {cy-8} L{cx+29} {cy-15} L{cx+29} {cy+15} L{cx+17} {cy+8} Z", fill=col))
            chip_svg.append(path(f"M{cx-12} {cy-32} l8 6 l-8 6 M{cx+2} {cy-32} l8 6 l-8 6", stroke=col, sw=3.5, opacity=0.85))
        elif kind == "sound":
            chip_svg.append(path(f"M{cx-26} {cy-10} L{cx-12} {cy-10} L{cx+2} {cy-24} L{cx+2} {cy+24} L{cx-12} {cy+10} L{cx-26} {cy+10} Z", fill=col))
            chip_svg.append(path(f"M{cx+12} {cy-14} Q{cx+22} {cy} {cx+12} {cy+14} M{cx+20} {cy-24} Q{cx+37} {cy} {cx+20} {cy+24}", stroke=col, sw=4, opacity=0.9))
        elif kind == "spark":
            chip_svg.append(star4(cx - 13, cy + 4, 17, fill=col))
            chip_svg.append(star4(cx + 17, cy - 10, 12, fill=col, opacity=0.9))
            chip_svg.append(circle(cx + 10, cy + 20, 5, fill=col))
        elif kind == "flash":
            chip_svg.append(star_n(cx, cy, 25, 12, 8, -90, fill=col))
            chip_svg.append(circle(cx, cy, 7, fill="#0a1731"))
    b.append(g("".join(chip_svg)))

    # ---------- foreground & vignette ----------
    b.append(path("M0 946 C150 922 290 924 430 940 C590 960 700 966 860 954 C1030 942 1160 938 1310 950 C1430 960 1520 954 1600 940 L1600 1000 L0 1000 Z", fill="#04070f", opacity=0.95))
    b.append(circle(1080, 760, 260, fill="url(#warm)", opacity=0.28))
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    # ---------- soft timeline strip ----------
    ty = 900
    b.append(rect(520, 864, 560, 112, rx=28, fill="#071021", opacity=0.62, stroke="#334f8a", sw=1.5))
    b.append(line(560, ty, 1040, ty, stroke="#b7ccff", sw=2, opacity=0.22))
    b.append(path("M560 900 H1040", stroke="url(#bar)", sw=4, opacity=0.95))
    for xx, lab in [(560, "0 ms"), (720, "40"), (880, "80"), (1040, "100 ms")]:
        b.append(circle(xx, ty, 5, fill="#fff3c4" if xx in (560, 1040) else "#a9c4ff", opacity=0.9))
        b.append(T(xx, ty + 32, lab, size=20, weight=500, fill="#e3ecff", anchor="middle", opacity=0.84, family=FONT_LATIN, ls=0.4))
    b.append(T(800, ty - 16, "5–8 层反馈 · 约 100 ms · 回到静止", size=20, weight=600, fill="#ffe7b0", anchor="middle", opacity=0.9))

    return wrap_svg(defs, "".join(b),
                    "手感与反馈：100 毫秒内的多层冲击",
                    "原创主视觉：一道蓝白色斩击击中橙色训练假人，中心爆出金色星芒、冲击波与碎片；周围悬浮着顿帧、屏震、音波、粒子与闪白五个反馈通道的图标，底部是一条 0 到 100 毫秒的时间刻度。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-feel-hero.svg"
    out.write_text(hero_feel(), encoding="utf-8")
    print(out)
