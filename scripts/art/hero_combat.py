from common import *
import math


def badge(x, y, color, kind, label):
    out = []
    out.append(circle(x, y, 68, stroke=color, sw=2, opacity=0.3, extra='stroke-dasharray="2 10"'))
    out.append(circle(x, y, 54, fill="#081226", stroke=color, sw=4, extra='filter="url(#glow-sm)"'))
    out.append(circle(x, y, 45, fill="#0d1b3d", stroke="#ffffff", sw=1.2, opacity=0.55))
    c = color
    if kind == "dodge":
        out.append(rect(x - 6, y - 25, 12, 32, rx=6, fill=c))
        out.append(circle(x, y + 19, 7, fill=c))
        out.append(path(f"M{x-30} {y-14} l12 -10 M{x-30} {y+14} l12 10 M{x+30} {y-14} l-12 -10 M{x+30} {y+14} l-12 10", stroke=c, sw=3.5, opacity=0.8))
    elif kind == "parry":
        out.append(path(f"M{x} {y-30} L{x+24} {y-20} V{y+2} Q{x+24} {y+20} {x} {y+30} Q{x-24} {y+20} {x-24} {y+2} V{y-20} Z", fill="none", stroke=c, sw=4.5))
        out.append(path(f"M{x-10} {y} l8 9 l15 -17", stroke=c, sw=4.5))
    elif kind == "jump":
        out.append(path(f"M{x} {y-28} l-22 24 h14 v20 h16 v-20 h14 Z", fill=c))
        out.append(path(f"M{x-24} {y+20} H{x+24}", stroke=c, sw=4, opacity=0.65))
    elif kind == "move":
        out.append(path(f"M{x} {y-28} L{x+26} {y} L{x} {y+28} L{x-26} {y} Z", fill="none", stroke=c, sw=4.5))
        out.append(path(f"M{x-10} {y} H{x+10} M{x} {y-10} V{y+10}", stroke=c, sw=4))
    out.append(T(x, y + 94, label, size=19, weight=700, fill=color, anchor="middle", family=FONT_LATIN, ls=3))
    return "".join(out)


def hero_combat():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#080616"/><stop offset=".5" stop-color="#150e2e"/><stop offset="1" stop-color="#24123a"/>
    </linearGradient>
    <radialGradient id="crimson" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ff5c6c" stop-opacity=".5"/><stop offset=".55" stop-color="#ff5c6c" stop-opacity=".15"/><stop offset="1" stop-color="#ff5c6c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="violet" cx=".5" cy=".5" r=".5">
      <stop stop-color="#7c5cff" stop-opacity=".5"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="eclipse" cx=".5" cy=".42" r=".62">
      <stop stop-color="#1c1240"/><stop offset=".72" stop-color="#0e0a26"/><stop offset="1" stop-color="#080616"/>
    </radialGradient>
    <linearGradient id="sunRim" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff3c4"/><stop offset=".3" stop-color="#ffd166"/><stop offset=".62" stop-color="#ff7a59"/><stop offset="1" stop-color="#a78bfa"/>
    </linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff7d6"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#f08b3e"/>
    </linearGradient>
    <linearGradient id="blade" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#6c8bff" stop-opacity=".8"/><stop offset=".45" stop-color="#bff3ff"/><stop offset="1" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="bossBlade" x1="1" y1="1" x2="0" y2="0">
      <stop stop-color="#3c1b5c"/><stop offset=".55" stop-color="#6d3ec2"/><stop offset=".9" stop-color="#ff7a59"/><stop offset="1" stop-color="#fff3c4"/>
    </linearGradient>
    <linearGradient id="mask" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#3a2a7a"/><stop offset=".5" stop-color="#1c1548"/><stop offset="1" stop-color="#0b0822"/>
    </linearGradient>
    <linearGradient id="horn" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#fff3c4"/><stop offset=".45" stop-color="#ffc15a"/><stop offset="1" stop-color="#ff6b5e"/>
    </linearGradient>
    <linearGradient id="bodyBlue" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#2c4b9c"/><stop offset="1" stop-color="#0f1c46"/>
    </linearGradient>
    <linearGradient id="scarf" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#ffd166"/><stop offset=".5" stop-color="#ff7a59"/><stop offset="1" stop-color="#e0446a"/>
    </linearGradient>
    <linearGradient id="wave" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#38bdf8"/><stop offset=".5" stop-color="#ffd166"/><stop offset="1" stop-color="#ff5c6c"/>
    </linearGradient>
    """)

    b = []
    # background
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.7))
    b.append(circle(880, 480, 620, fill="url(#crimson)", opacity=0.86))
    b.append(circle(1220, 470, 520, fill="url(#violet)", opacity=0.75))
    b.append(starfield(seed=53, count=110, y1=760, opacity=0.72))
    for r, o, dash in [(330, .16, ""), (430, .13, "3 18"), (560, .1, "2 24"), (710, .06, "")]:
        b.append(circle(890, 480, r, stroke="#ffb27a", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))

    # eclipse disc
    b.append(circle(890, 478, 250, fill="url(#eclipse)"))
    b.append(circle(890, 478, 250, stroke="url(#sunRim)", sw=10))
    b.append(circle(890, 478, 250, stroke="#fff3c4", sw=2, opacity=0.6))
    b.append(circle(890, 478, 282, stroke="#ff9a6a", sw=2, opacity=0.35, extra='stroke-dasharray="2 14"'))
    # corona rays
    for i in range(24):
        ang = math.radians(i * 15 + 7)
        r1 = 262 if i % 2 == 0 else 274
        r2 = 308 if i % 2 == 0 else 292
        col = "#ff7a59" if i % 3 else "#ffd166"
        b.append(line(890 + r1 * math.cos(ang), 478 + r1 * math.sin(ang), 890 + r2 * math.cos(ang), 478 + r2 * math.sin(ang), stroke=col, sw=3, opacity=0.45))

    # ---------- slash crescent (behind samurai) ----------
    b.append(path("M150 760 C330 470 640 318 930 430 C690 402 450 520 300 800 Z", fill="#6c8bff", opacity=0.28, extra='filter="url(#soft)"'))
    b.append(path("M210 780 C380 520 660 380 900 446 C680 430 470 540 330 800 Z", fill="url(#blade)", opacity=0.5))
    b.append(path("M230 762 C400 510 660 386 890 448", stroke="#dff6ff", sw=4, opacity=0.8))

    # ---------- samurai (player) ----------
    sp = []
    # scarf ribbons flowing back-left
    sp.append(path("M446 512 C330 470 220 498 96 430 C172 476 210 512 122 544 C250 552 338 530 444 548 Z", fill="url(#scarf)", opacity=0.95, extra='filter="url(#shadow-sm)"'))
    sp.append(path("M430 520 C320 506 236 506 160 468", stroke="#ffe7a8", sw=6, opacity=0.5))
    # back leg
    sp.append(path("M438 636 L352 694 L304 756", stroke="#0d1a40", sw=46))
    sp.append(path("M438 636 L352 694 L304 756", stroke="#3858b0", sw=8, opacity=0.75))
    sp.append(path("M276 752 Q300 736 334 752 L344 772 Q304 782 270 770 Z", fill="#1b2f68", stroke="#9db8ff", sw=3))
    # front leg
    sp.append(path("M462 640 L512 706 L574 762", stroke="#10204c", sw=50))
    sp.append(path("M462 640 L512 706 L574 762", stroke="#5c7fd6", sw=8, opacity=0.6))
    sp.append(path("M552 758 Q590 744 626 764 L630 784 Q590 792 548 778 Z", fill="#223a7c", stroke="#cfe0ff", sw=3))
    # torso armor
    sp.append(path("M432 528 C458 510 496 514 512 540 L500 624 L478 662 L436 652 L420 584 Z", fill="url(#bodyBlue)", stroke="#9db8ff", sw=3.5))
    sp.append(path("M458 544 L492 560 L482 602 L452 590 Z", fill="#9fe8ff", opacity=0.75))
    sp.append(path("M458 544 L492 560 L482 602 L452 590 Z", stroke="#ffffff", sw=2, opacity=0.8))
    sp.append(star4(470, 568, 11, fill="#07142e", opacity=0.8))
    # waist sash
    sp.append(path("M426 618 Q462 634 498 620", stroke="#ff7a59", sw=12, opacity=0.92))
    sp.append(circle(462, 628, 11, fill="#ffd166", stroke="#fff6da", sw=2))
    # back arm
    sp.append(path("M438 544 L486 578 L548 586", stroke="#132452", sw=32))
    sp.append(path("M438 544 L486 578 L548 586", stroke="#6c8bff", sw=7, opacity=0.5))
    # head + hair
    sp.append(circle(478, 486, 36, fill="#152a5e", stroke="#cfe0ff", sw=3.5))
    sp.append(path("M446 478 C440 444 470 430 498 444 C484 446 470 456 464 474 Z", fill="#0c1838", stroke="#8fb7ff", sw=2.5))
    sp.append(path("M456 442 C430 420 404 424 380 404 C408 412 434 406 452 424 Z", fill="#0c1838", stroke="#8fb7ff", sw=2.5))
    sp.append(path("M470 486 L504 480", stroke="#9fe8ff", sw=6, extra='filter="url(#glow-sm)"'))
    sp.append(circle(504, 480, 6, fill="#ffffff"))
    # front arm & sword grip
    sp.append(path("M492 548 L552 562 L598 556", stroke="#1c3570", sw=34))
    sp.append(path("M492 548 L552 562 L598 556", stroke="#9db8ff", sw=7, opacity=0.6))
    sp.append(circle(598, 556, 15, fill="#0f1c46", stroke="#ffd166", sw=3))
    # blade
    sp.append(path("M584 548 L874 480 L908 490 L620 588 Z", fill="url(#blade)", stroke="#ffffff", sw=2, extra='filter="url(#glow-sm)"'))
    sp.append(path("M606 562 L888 486", stroke="#ffffff", sw=4, opacity=0.95))
    sp.append(path("M598 554 L580 540", stroke="#ffd166", sw=12))
    sp.append(rect(560, 562, 44, 12, rx=6, fill="url(#gold)", extra='transform="rotate(-14 582 568)"'))
    b.append(g("".join(sp), extra='filter="url(#shadow)"'))

    # ---------- boss mask (right) ----------
    bm = []
    # giant boss blade from right
    bm.append(path("M1560 840 L946 512 L902 486 L920 464 L1600 742 Z", fill="url(#bossBlade)", stroke="#ffb27a", sw=2.5, opacity=0.96))
    bm.append(path("M1530 796 L916 488", stroke="#ffe7a8", sw=4, opacity=0.8))
    # shoulders / armor chunks
    bm.append(path("M1010 690 Q980 730 1004 786 L1110 760 L1128 690 Z", fill="#141038", stroke="#6a4fc4", sw=3))
    bm.append(path("M1350 690 Q1384 726 1360 782 L1258 760 L1240 688 Z", fill="#120e34", stroke="#6a4fc4", sw=3))
    # horns
    bm.append(path("M1106 340 C1030 296 990 214 1008 126 C1052 198 1112 252 1178 292 Z", fill="url(#horn)", stroke="#fff6da", sw=3))
    bm.append(path("M1274 340 C1350 296 1390 214 1372 126 C1328 198 1268 252 1202 292 Z", fill="url(#horn)", stroke="#fff6da", sw=3))
    bm.append(path("M1040 172 C1054 220 1088 258 1124 286", stroke="#fff6da", sw=3, opacity=0.6))
    bm.append(path("M1340 172 C1326 220 1292 258 1256 286", stroke="#fff6da", sw=3, opacity=0.6))
    # mask face
    face = "M1190 292 C1090 300 1040 392 1048 502 C1056 612 1120 696 1190 706 C1260 696 1324 612 1332 502 C1340 392 1290 300 1190 292 Z"
    bm.append(path(face, fill="url(#mask)", stroke="#a78bfa", sw=4.5))
    # plates
    bm.append(path("M1068 470 C1082 430 1120 414 1150 420 L1130 500 L1082 540 Z", fill="#2a1e62", stroke="#7c5cff", sw=2, opacity=0.85))
    bm.append(path("M1312 470 C1298 430 1260 414 1230 420 L1250 500 L1298 540 Z", fill="#2a1e62", stroke="#7c5cff", sw=2, opacity=0.85))
    # brow ridge
    bm.append(path("M1076 446 L1170 468 L1190 450 L1210 468 L1304 446", stroke="#c4b5fd", sw=7, opacity=0.85))
    # eyes
    bm.append(path("M1092 480 Q1130 450 1176 482 Q1132 510 1092 480 Z", fill="#fff3c4", stroke="#ffb23e", sw=4, extra='filter="url(#glow-sm)"'))
    bm.append(path("M1288 480 Q1250 450 1204 482 Q1248 510 1288 480 Z", fill="#fff3c4", stroke="#ffb23e", sw=4, extra='filter="url(#glow-sm)"'))
    bm.append(ellipse(1138, 481, 7, 18, fill="#ff5c6c"))
    bm.append(ellipse(1242, 481, 7, 18, fill="#ff5c6c"))
    # forehead crest + third eye
    bm.append(path("M1190 322 L1236 370 L1190 424 L1144 370 Z", fill="url(#gold)", stroke="#fff6da", sw=3))
    bm.append(path("M1190 346 L1212 370 L1190 398 L1168 370 Z", fill="#24123a"))
    bm.append(circle(1190, 370, 9, fill="#ff7a59", extra='filter="url(#glow-sm)"'))
    # cheek marks
    bm.append(path("M1090 550 L1120 574 M1290 550 L1260 574 M1102 600 L1124 612 M1278 600 L1256 612", stroke="#8b6cf0", sw=4, opacity=0.75))
    # jaw / teeth
    bm.append(path("M1112 618 Q1190 648 1268 618 Q1250 674 1190 684 Q1130 674 1112 618 Z", fill="#0d0a24", stroke="#6a4fc4", sw=3))
    for i, tx in enumerate([1140, 1166, 1190, 1214, 1240]):
        bm.append(path(f"M{tx-11} 630 L{tx} {648 if i % 2 else 654} L{tx+11} 630 Z", fill="#ffe7c4", opacity=0.95))
    # side floating plates / orbs
    for (px, py, rr) in [(1002, 420, 17), (1378, 420, 17), (1030, 610, 11), (1350, 610, 11)]:
        bm.append(path(f"M{px} {py-rr} L{px+rr} {py} L{px} {py+rr} L{px-rr} {py} Z", fill="#a78bfa", opacity=0.75, extra='filter="url(#glow-sm)"'))
    b.append(g("".join(bm), extra='filter="url(#shadow)"'))

    # ---------- clash burst ----------
    fx, fy = 900, 486
    b.append(circle(fx, fy, 160, stroke="#ffe7a8", sw=4, opacity=0.6, extra='stroke-dasharray="6 16"'))
    b.append(circle(fx, fy, 222, stroke="#ffb27a", sw=2.5, opacity=0.4, extra='stroke-dasharray="2 18"'))
    b.append(circle(fx, fy, 300, stroke="#a78bfa", sw=2, opacity=0.24, extra='stroke-dasharray="2 24"'))
    rays = []
    for i in range(18):
        ang = math.radians(i * 20 + 10)
        r1 = 150 if i % 2 == 0 else 125
        r2 = 330 if i % 2 == 0 else 245
        rays.append(line(fx + r1 * math.cos(ang), fy + r1 * math.sin(ang), fx + r2 * math.cos(ang), fy + r2 * math.sin(ang), stroke="#ffe7a8" if i % 2 == 0 else "#c4b5fd", sw=4 if i % 2 == 0 else 2.5, opacity=0.55 if i % 2 == 0 else 0.34))
    b.append(g("".join(rays), extra='filter="url(#glow-sm)"'))
    b.append(g(star_n(fx, fy, 160, 38, 16, -82, fill="url(#gold)", opacity=0.98) + star_n(fx, fy, 104, 30, 12, -70, fill="#ffffff", opacity=0.98), extra='filter="url(#glow)"'))
    b.append(circle(fx, fy, 38, fill="#ffffff", extra='filter="url(#glow)"'))
    b.append(star4(fx, fy, 18, fill="#ff7a59", opacity=0.8))
    # flying sparks
    for (dx, dy, s, rot, col) in [(-180, -170, 16, 20, "#ffe7a8"), (150, -210, 14, 40, "#c4b5fd"), (260, -60, 18, 15, "#ffb27a"), (230, 140, 14, 30, "#ffe7a8"), (90, 220, 16, 50, "#ff7a59"), (-220, 160, 13, 24, "#9fe8ff"), (-320, -40, 12, 36, "#c4b5fd")]:
        xx, yy = fx + dx, fy + dy
        b.append(rect(xx - s / 2, yy - s / 2, s, s, rx=4, fill=col, opacity=0.82, extra=f'transform="rotate({rot} {xx} {yy})"'))
    for (sx, sy, sr) in [(fx - 270, fy + 60, 20), (fx + 250, fy - 160, 22), (fx + 300, fy + 110, 16), (fx - 140, fy - 230, 15)]:
        b.append(star4(sx, sy, sr, fill="#fff3c4", opacity=0.85))

    # hit-stop badge near clash
    hx, hy = 700, 342
    b.append(line(hx + 28, hy + 28, fx - 110, fy - 82, stroke="#ffd166", sw=2, opacity=0.4, dash="3 10"))
    b.append(circle(hx, hy, 40, fill="#0b1130", stroke="#ffd166", sw=3, extra='filter="url(#glow-sm)"'))
    b.append(circle(hx, hy, 50, stroke="#ffd166", sw=1.5, opacity=0.4, extra='stroke-dasharray="2 9"'))
    b.append(rect(hx - 13, hy - 17, 9, 34, rx=3.5, fill="#ffe7a8"))
    b.append(rect(hx + 4, hy - 17, 9, 34, rx=3.5, fill="#ffe7a8"))

    # telegraph badges
    b.append(badge(450, 250, "#ff5c6c", "dodge", "DODGE"))
    b.append(badge(606, 150, "#ffd166", "parry", "PARRY"))
    b.append(badge(862, 112, "#38bdf8", "jump", "JUMP"))
    b.append(badge(246, 290, "#a78bfa", "move", "MOVE"))
    # dotted arcs connecting badges to eclipse
    b.append(path(arc_path(890, 478, 366, -146, -118), stroke="#ff5c6c", sw=2, opacity=0.35, dash="3 10"))
    b.append(path(arc_path(890, 478, 352, -104, -86), stroke="#ffd166", sw=2, opacity=0.35, dash="3 10"))
    b.append(path(arc_path(890, 478, 350, -70, -48), stroke="#38bdf8", sw=2, opacity=0.35, dash="3 10"))
    b.append(path(arc_path(890, 478, 420, 166, 150), stroke="#a78bfa", sw=2, opacity=0.35, dash="3 10"))

    # ---------- foreground / rhythm strip ----------
    b.append(path("M0 842 C160 800 310 820 470 852 C640 886 790 856 960 860 C1130 864 1300 822 1600 840 L1600 1000 L0 1000 Z", fill="#070512", opacity=0.82))
    b.append(path("M0 948 C200 920 360 930 540 952 C720 974 900 952 1080 944 C1280 936 1450 956 1600 936 L1600 1000 L0 1000 Z", fill="#04030c", opacity=0.95))
    # rhythm waveform
    wave_pts = []
    for i in range(81):
        x = 360 + i * 11
        # baseline y=930, amplitude peaks
        env = math.exp(-((i - 12) / 7) ** 2) * 0.5 + math.exp(-((i - 34) / 8) ** 2) * 0.75 + math.exp(-((i - 58) / 9) ** 2) * 1.0 + math.exp(-((i - 75) / 5) ** 2) * 0.55
        y = 926 - env * (34 + 18 * math.sin(i * 1.9)) * (1 if i % 2 == 0 else -1) * 0.5 - 6
        wave_pts.append((x, y))
    b.append(path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in wave_pts), stroke="url(#wave)", sw=4, opacity=0.88, extra='filter="url(#glow-sm)"'))
    b.append(line(360, 926, 1240, 926, stroke="#b7a8ff", sw=1.5, opacity=0.22))
    for (xx, lab, col) in [(492, "P1", "#38bdf8"), (734, "P2", "#ffd166"), (998, "P3", "#ff5c6c")]:
        b.append(circle(xx, 926, 9, fill=col, stroke="#0b0820", sw=3))
        b.append(T(xx, 974, lab, size=20, weight=700, fill=col, anchor="middle", family=FONT_LATIN, ls=2))
    b.append(T(1300, 934, "压迫 ⇄ 缓冲", size=21, weight=600, fill="#e8d9ff", opacity=0.7, anchor="end"))
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "战斗与节奏：光刃与 Boss 巨刃相撞，四周是四色预警与阶段波形",
                    "原创主视觉：左侧蓝白武士挥出光刃，右侧紫金恶鬼面具的 Boss 以巨刃迎击，撞击点迸发金白星芒与紫色冲击波；上方悬浮着红、黄、蓝、紫四枚预警徽章，分别标示闪避、弹反、跳跃与走位，下方是带有 P1、P2、P3 节点的战斗节奏波形。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/act-combat-design-hero.svg"
    out.write_text(hero_combat(), encoding="utf-8")
    print(out)
