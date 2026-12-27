from common import *
import math


def anchor_pin(x, y, color="#5eead4", r=10):
    """Small anchor/crosshair marker."""
    return (
        circle(x, y, r, fill="#07142e", stroke=color, sw=2.5)
        + line(x - r - 7, y, x - r + 2, y, stroke=color, sw=2.5)
        + line(x + r - 2, y, x + r + 7, y, stroke=color, sw=2.5)
        + line(x, y - r - 7, x, y - r + 2, stroke=color, sw=2.5)
        + line(x, y + r - 2, x, y + r + 7, stroke=color, sw=2.5)
        + circle(x, y, r * 0.34, fill=color)
    )


def heart(x, y, s, fill="#ff7a7a"):
    return path(f"M{x} {y+s*0.32} C{x-s*0.9} {y-s*0.3} {x-s*0.45} {y-s*0.95} {x} {y-s*0.4} C{x+s*0.45} {y-s*0.95} {x+s*0.9} {y-s*0.3} {x} {y+s*0.32} Z", fill=fill)


def hero_ui():
    defs = glow_defs("""
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#04091a"/><stop offset=".5" stop-color="#08183a"/><stop offset="1" stop-color="#0d2a55"/>
    </linearGradient>
    <radialGradient id="cyan" cx=".5" cy=".5" r=".5">
      <stop stop-color="#38bdf8" stop-opacity=".45"/><stop offset=".6" stop-color="#38bdf8" stop-opacity=".12"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="violet" cx=".5" cy=".5" r=".5">
      <stop stop-color="#6c8bff" stop-opacity=".45"/><stop offset="1" stop-color="#6c8bff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="frame" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#3c5fc4"/><stop offset=".5" stop-color="#162a63"/><stop offset="1" stop-color="#0a1433"/>
    </linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#0c2250"/><stop offset=".55" stop-color="#14356f"/><stop offset="1" stop-color="#0b1a44"/>
    </linearGradient>
    <linearGradient id="phoneScreen" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#122b68"/><stop offset="1" stop-color="#0b1840"/>
    </linearGradient>
    <linearGradient id="tvScreen" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#10265c"/><stop offset="1" stop-color="#081433"/>
    </linearGradient>
    <linearGradient id="pad" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#2a3e7e"/><stop offset=".5" stop-color="#16244f"/><stop offset="1" stop-color="#0b1534"/>
    </linearGradient>
    <linearGradient id="padEdge" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#a9c4ff" stop-opacity=".85"/><stop offset="1" stop-color="#4f70d8" stop-opacity=".2"/>
    </linearGradient>
    <linearGradient id="pill" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#8fd8ff"/><stop offset="1" stop-color="#3b82f6"/>
    </linearGradient>
    <clipPath id="clipMain"><rect x="524" y="334" width="632" height="356" rx="18"/></clipPath>
    <clipPath id="clipPhone"><rect x="-100" y="-212" width="200" height="424" rx="28"/></clipPath>
    <clipPath id="clipTV"><rect x="-157" y="-86" width="314" height="172" rx="10"/></clipPath>
    """)

    b = []
    # background
    b.append(rect(0, 0, W, H, fill="url(#bg)"))
    b.append(rect(0, 0, W, H, fill="url(#grid-sm)", opacity=0.8))
    b.append(circle(700, 520, 650, fill="url(#cyan)", opacity=0.85))
    b.append(circle(1240, 400, 470, fill="url(#violet)", opacity=0.7))
    b.append(starfield(seed=31, count=95, y1=840, opacity=0.72))
    # horizon dot arcs
    for r, o, dash in [(360, .15, ""), (480, .14, "3 16"), (620, .1, "2 24")]:
        b.append(circle(820, 510, r, stroke="#8fd8ff", sw=2, opacity=o, extra=(f'stroke-dasharray="{dash}"' if dash else "")))
    # perspective grid floor
    for i in range(9):
        yy = 860 + i * i * 2.4
        b.append(line(80, yy, 1520, yy, stroke="#7aa2ff", sw=1.5, opacity=0.12))
    for xx in range(-300, 1901, 140):
        b.append(line(800 + (xx - 800) * 0.34, 862, xx, 1000, stroke="#7aa2ff", sw=1.5, opacity=0.1))

    # ---------- TV (back right) ----------
    tv = []
    tv.append(rect(-182, -110, 364, 220, rx=20, fill="url(#frame)", stroke="#9db8ff", sw=3, opacity=0.98))
    tv.append(rect(-168, -98, 336, 190, rx=12, fill="#091433", stroke="#3f63c9", sw=1.5))
    tv.append(g(
        rect(-220, -160, 440, 320, fill="url(#tvScreen)") +
        # HUD bars
        rect(-140, -76, 118, 12, rx=6, fill="#9fe8ff", opacity=0.85) +
        rect(-140, -56, 76, 8, rx=4, fill="#ffffff", opacity=0.35) +
        rect(58, -80, 82, 28, rx=14, fill="#ffd166", opacity=0.95) +
        circle(128, 66, 22, fill="#2338c9", stroke="#9fe8ff", sw=2.5) +
        rect(120, 57, 5, 18, rx=2, fill="#ffffff") + rect(129, 57, 5, 18, rx=2, fill="#ffffff") +
        # safe area
        rect(-140, -72, 280, 144, rx=8, stroke="#5eead4", sw=1.5, opacity=0.7, extra='stroke-dasharray="5 7"') +
        anchor_pin(-140, -72) + anchor_pin(140, -72) + anchor_pin(-140, 72) + anchor_pin(140, 72),
        transform="translate(0 0)", extra='clip-path="url(#clipTV)"'
    ))
    tv.append(rect(-200, 122, 400, 24, rx=8, fill="#0e1c44", stroke="#5476c8", sw=2, opacity=0.9))
    b.append(g("".join(tv), transform="translate(1336 286) rotate(5)", extra='filter="url(#shadow)"'))

    # ---------- Phone (back left) ----------
    ph = []
    ph.append(rect(-124, -232, 248, 464, rx=42, fill="url(#frame)", stroke="#9db8ff", sw=3))
    ph.append(rect(-110, -220, 220, 440, rx=32, fill="#0a1638", stroke="#3f63c9", sw=1.5))
    ph.append(g(
        rect(-130, -240, 260, 480, fill="url(#phoneScreen)") +
        circle(0, -198, 9, fill="#07122c") +
        # hearts row
        heart(-72, -160, 15, "#ff7a7a") + heart(-44, -160, 15, "#ff7a7a") + heart(-16, -160, 15, "#ff7a7a") +
        rect(-72, -132, 144, 9, rx=4.5, fill="#ffffff", opacity=0.25) +
        rect(-72, -132, 102, 9, rx=4.5, fill="#5eead4", opacity=0.9) +
        # text size card
        rect(-76, -98, 152, 66, rx=16, fill="#0d2050", stroke="#5c7fd6", sw=1.5) +
        T(-58, -54, "Aa", size=30, weight=700, fill="#9fe8ff", family=FONT_LATIN) +
        rect(-6, -72, 66, 10, rx=5, fill="#ffffff", opacity=0.3) +
        # menu rows
        rect(-76, -14, 152, 42, rx=14, fill="#2338c9", stroke="#9fe8ff", sw=2.5) +
        circle(-54, 7, 8, fill="#ffffff") + T(-34, 15, "PLAY", size=19, weight=700, fill="#ffffff", family=FONT_LATIN, ls=1.5) +
        rect(-76, 40, 152, 42, rx=14, fill="#0d2050", stroke="#3f63c9", sw=1.5) +
        circle(-54, 61, 8, fill="none", stroke="#8fb7ff", sw=2.5) + rect(-34, 56, 68, 10, rx=5, fill="#8fb7ff", opacity=0.5) +
        rect(-76, 94, 152, 42, rx=14, fill="#0d2050", stroke="#3f63c9", sw=1.5) +
        circle(-54, 115, 8, fill="none", stroke="#8fb7ff", sw=2.5) + rect(-34, 110, 50, 10, rx=5, fill="#8fb7ff", opacity=0.5) +
        # safe area & anchors
        rect(-80, -170, 160, 316, rx=10, stroke="#5eead4", sw=1.5, opacity=0.65, extra='stroke-dasharray="5 7"') +
        anchor_pin(-80, -170, r=7) + anchor_pin(80, -170, r=7) + anchor_pin(-80, 146, r=7) + anchor_pin(80, 146, r=7),
        extra='clip-path="url(#clipPhone)"'
    ))
    b.append(g("".join(ph), transform="translate(320 566) rotate(-8)", extra='filter="url(#shadow)"'))

    # ---------- Monitor (center front) ----------
    mon = []
    abilities = ""
    for i, col in enumerate(["#9fe8ff", "#ffd166", "#ff9a7a"]):
        cx = 1052 + i * 38
        abilities += circle(cx, 642, 15, fill=col, opacity=0.92) + circle(cx, 642, 19, stroke=col, sw=1.5, opacity=0.4) + circle(cx, 642, 5, fill="#081430", opacity=0.7)
    # stand
    mon.append(rect(772, 704, 56, 86, rx=12, fill="#11214d", stroke="#5476c8", sw=2))
    mon.append(ellipse(800, 800, 158, 24, fill="#0a1736", stroke="#6c8bff", sw=2.5, opacity=0.95))
    mon.append(ellipse(800, 796, 100, 12, fill="#1c3374", opacity=0.8))
    mon.append(rect(488, 300, 624, 420, rx=30, fill="url(#frame)", stroke="#a9c4ff", sw=3.5))
    mon.append(rect(504, 316, 592, 388, rx=22, fill="#081430", stroke="#3f63c9", sw=1.5))
    mon.append(g(
        rect(520, 330, 640, 364, fill="url(#screen)") +
        # soft background arcs
        circle(800, 510, 230, fill="#38bdf8", opacity=0.08) +
        circle(800, 510, 160, stroke="#8fd8ff", sw=1.5, opacity=0.14) +
        # top-left HUD: hearts + bar
        heart(562, 374, 15, "#ff7a7a") + heart(590, 374, 15, "#ff7a7a") + heart(618, 374, 15, "#ff7a7a") +
        rect(644, 364, 110, 10, rx=5, fill="#ffffff", opacity=0.22) + rect(644, 364, 74, 10, rx=5, fill="#5eead4", opacity=0.9) +
        # top-right HUD: score + ammo
        T(1112, 386, "1,280", size=26, weight=700, fill="#ffe7a8", anchor="end", family=FONT_LATIN, ls=1) +
        rect(1010, 398, 102, 6, rx=3, fill="#ffd166", opacity=0.65) +
        # mini map bottom-left
        circle(604, 636, 46, fill="#091a3d", stroke="#8fb7ff", sw=2.5) +
        circle(604, 636, 32, stroke="#4f70d8", sw=1.5, opacity=0.7, extra='stroke-dasharray="3 6"') +
        path("M582 650 L598 630 L610 642 L626 618", stroke="#5eead4", sw=3) +
        circle(626, 618, 5, fill="#ffe7a8") + circle(598, 630, 4, fill="#9fe8ff") +
        # menu list center
        rect(650, 432, 300, 190, rx=24, fill="#081a40", stroke="#5c7fd6", sw=1.8, opacity=0.9) +
        # PLAY focused row
        rect(668, 450, 264, 50, rx=16, fill="url(#pill)", opacity=0.95) +
        path("M702 464 l18 11 l-18 11 Z", fill="#07142e") +
        T(732, 483, "PLAY", size=24, weight=700, fill="#06122c", family=FONT_LATIN, ls=2.2) +
        rect(910, 470, 6, 10, rx=2, fill="#06122c", opacity=0.55) +
        # settings row with icons
        rect(668, 512, 264, 42, rx=14, fill="#102759", stroke="#3f63c9", sw=1.5) +
        circle(696, 533, 8, fill="none", stroke="#8fb7ff", sw=2.5) + circle(696, 533, 3, fill="#8fb7ff") +
        rect(722, 528, 96, 9, rx=4.5, fill="#cfe0ff", opacity=0.6) +
        rect(668, 562, 264, 42, rx=14, fill="#102759", stroke="#3f63c9", sw=1.5) +
        path("M696 573 l-10 10 l10 10", stroke="#8fb7ff", sw=2.5) + rect(722, 578, 70, 9, rx=4.5, fill="#cfe0ff", opacity=0.6) +
        # bottom right ability icons
        abilities +
        # safe area dashed inset
        rect(548, 352, 584, 320, rx=14, stroke="#5eead4", sw=2, opacity=0.78, extra='stroke-dasharray="7 9"') +
        # anchors
        anchor_pin(548, 352, r=9) + anchor_pin(1132, 352, r=9) + anchor_pin(548, 672, r=9) + anchor_pin(1132, 672, r=9),
        extra='clip-path="url(#clipMain)"'
    ))
    # screen glass diagonal sheen (clipped)
    mon.append(g(path("M560 330 L760 330 L560 700 Z", fill="#ffffff", opacity=0.045), extra='clip-path="url(#clipMain)"'))
    # bezel light
    mon.append(path("M512 318 H1088", stroke="#dff1ff", sw=2, opacity=0.45))
    b.append(g("".join(mon), extra='filter="url(#shadow)"'))

    # ---------- focus reticle around PLAY button ----------
    fx, fy = 800, 475
    b.append(circle(fx, fy, 78, stroke="#5eead4", sw=3, opacity=0.5, extra='stroke-dasharray="2 10"'))
    b.append(circle(fx, fy, 68, stroke="#ffffff", sw=4.5, extra='filter="url(#glow-sm)"'))
    b.append(circle(fx, fy, 62, stroke="#5eead4", sw=2, opacity=0.9))
    for ang in [0, 90, 180, 270]:
        a = math.radians(ang)
        x1, y1 = fx + 74 * math.cos(a), fy + 74 * math.sin(a) * 1.5
        x2, y2 = fx + 92 * math.cos(a), fy + 92 * math.sin(a) * 1.5
        b.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), stroke="#b9f7ff", sw=3.5))
    # little focus cursor arrow near ring
    b.append(g(path("M0 0 L0 34 L9 26 L15 40 L21 37 L15 24 L27 24 Z", fill="#ffffff", stroke="#0a1736", sw=2), transform="translate(862 512) rotate(-16)"))

    # ---------- gamepad (foreground bottom-left) ----------
    pad = []
    # body
    pad.append(path("M-170 -70 C-120 -110 -60 -106 0 -102 C60 -106 120 -110 170 -70 C222 -28 252 56 208 96 C168 132 124 84 86 56 C58 36 28 40 0 42 C-28 40 -58 36 -86 56 C-124 84 -168 132 -208 96 C-252 56 -222 -28 -170 -70 Z",
                    fill="url(#pad)", stroke="url(#padEdge)", sw=4))
    # inner outline
    pad.append(path("M-148 -52 C-100 -82 -50 -80 0 -78 C50 -80 100 -82 148 -52 C182 -22 204 44 174 72 C148 94 115 60 82 36 C54 16 26 20 0 22 C-26 20 -54 16 -82 36 C-115 60 -148 94 -174 72 C-204 44 -182 -22 -148 -52 Z",
                    stroke="#8fb7ff", sw=1.5, opacity=0.3))
    # d-pad
    dp_x, dp_y = -108, -8
    pad.append(rect(dp_x - 18, dp_y - 58, 36, 116, rx=10, fill="#0b1736", stroke="#4f70d8", sw=2.5))
    pad.append(rect(dp_x - 58, dp_y - 18, 116, 36, rx=10, fill="#0b1736", stroke="#4f70d8", sw=2.5))
    # highlighted up arrow
    pad.append(rect(dp_x - 15, dp_y - 55, 30, 50, rx=8, fill="#5eead4", opacity=0.95, extra='filter="url(#glow-sm)"'))
    pad.append(path(f"M{dp_x} {dp_y-42} l-10 15 h20 Z", fill="#062033"))
    # left stick
    pad.append(circle(-36, 50, 36, fill="#0b1736", stroke="#5476c8", sw=3))
    pad.append(circle(-36, 50, 22, fill="url(#padEdge)", opacity=0.85))
    pad.append(circle(-36, 50, 10, fill="#0c1a40"))
    # abxy buttons
    for (dx, dy, col, lab) in [(86, -34, "#ffd166", "Y"), (122, -2, "#ff7a7a", "B"), (50, -2, "#9fe8ff", "X"), (86, 30, "#5eead4", "A")]:
        pad.append(circle(dx, dy, 18, fill="#0b1736", stroke=col, sw=2.5))
        pad.append(circle(dx, dy, 11, fill=col, opacity=0.95))
    # right stick
    pad.append(circle(44, 58, 30, fill="#0b1736", stroke="#5476c8", sw=3))
    pad.append(circle(44, 58, 18, fill="url(#padEdge)", opacity=0.85))
    # center buttons
    pad.append(circle(-10, -42, 9, fill="#1b3378", stroke="#6c8bff", sw=2))
    pad.append(circle(24, -42, 9, fill="#1b3378", stroke="#6c8bff", sw=2))
    pad.append(heart(7, -40, 7, "#ff8a8a"))
    b.append(g("".join(pad), transform="translate(356 808) rotate(-12) scale(0.98)", extra='filter="url(#shadow)"'))

    # focus path from dpad up to screen focus ring
    b.append(path("M330 716 C350 640 450 620 560 600 C640 586 700 560 742 512", stroke="#5eead4", sw=3.5, opacity=0.72, dash="3 12"))
    b.append(circle(330, 716, 8, fill="#5eead4", extra='filter="url(#glow-sm)"'))
    b.append(path("M742 512 l-20 6 M742 512 l-8 19", stroke="#5eead4", sw=3.5, opacity=0.85))

    # ---------- floating labels / cards ----------
    labels = [
        (244, 280, "ANCHORS", "#8fb7ff"),
        (640, 236, "SAFE AREA", "#5eead4"),
        (1240, 472, "FOCUS", "#9fe8ff"),
    ]
    for (x, y, lab, col) in labels:
        b.append(circle(x - (len(lab) * 6.6) - 8, y - 7, 5, fill=col))
        b.append(T(x - (len(lab) * 6.6) + 6, y, lab, size=21, weight=700, fill=col, opacity=0.9, family=FONT_LATIN, ls=3))

    # screen stack card (right bottom)
    stack = []
    stack.append(rect(-86, -64, 172, 124, rx=18, fill="#0c1c44", stroke="#6c8bff", sw=2, opacity=0.9, extra='transform="translate(22 22)"'))
    stack.append(rect(-86, -64, 172, 124, rx=18, fill="#102557", stroke="#8fb7ff", sw=2, opacity=0.94, extra='transform="translate(11 11)"'))
    stack.append(rect(-86, -64, 172, 124, rx=18, fill="#15306c", stroke="#dff1ff", sw=2.5))
    stack.append(rect(-62, -38, 74, 10, rx=5, fill="#9fe8ff", opacity=0.85))
    stack.append(rect(-62, -18, 110, 8, rx=4, fill="#ffffff", opacity=0.28))
    stack.append(rect(-62, 0, 92, 8, rx=4, fill="#ffffff", opacity=0.22))
    stack.append(circle(-50, 34, 12, fill="#5eead4", opacity=0.9))
    stack.append(rect(-28, 29, 56, 10, rx=5, fill="#ffffff", opacity=0.45))
    stack.append(path("M62 12 l18 14 l-18 14", stroke="#ffd166", sw=4))
    b.append(g("".join(stack), transform="translate(1348 634) rotate(4)", extra='filter="url(#shadow)"'))
    b.append(T(1348, 752, "SCREEN STACK", size=20, weight=700, fill="#ffd166", anchor="middle", opacity=0.85, family=FONT_LATIN, ls=3))

    # anchor callouts around monitor corners
    for (cx, cy, lx, ly) in [(548, 352, 446, 286), (1132, 352, 1218, 284), (548, 672, 428, 700), (1132, 672, 1250, 720)]:
        b.append(line(cx, cy, lx, ly, stroke="#5eead4", sw=1.8, opacity=0.45, dash="2 6"))
        b.append(circle(lx, ly, 5, fill="#5eead4", opacity=0.75))

    # floating glass chips
    chips = []
    # chip 1: caption / accessibility slider near phone
    chips.append(rect(0, 0, 186, 56, rx=18, fill="#0a1734", stroke="#8fb7ff", sw=2, opacity=0.9))
    chips.append(T(20, 36, "Aa", size=22, weight=700, fill="#9fe8ff", family=FONT_LATIN))
    chips.append(rect(62, 24, 90, 10, rx=5, fill="#ffffff", opacity=0.2))
    chips.append(rect(62, 24, 58, 10, rx=5, fill="#5eead4"))
    chips.append(circle(120, 29, 9, fill="#ffffff"))
    b.append(g("".join(chips), transform="translate(96 690) rotate(-5)"))
    # chip 2: viewport aspect chip
    c2 = []
    c2.append(rect(0, 0, 208, 56, rx=18, fill="#0a1734", stroke="#ffd166", sw=2, opacity=0.9))
    c2.append(rect(18, 16, 38, 24, rx=5, fill="none", stroke="#ffd166", sw=2.5))
    c2.append(T(70, 37, "16:9 → 21:9", size=20, weight=700, fill="#ffe7a8", family=FONT_LATIN, ls=1))
    b.append(g("".join(c2), transform="translate(1188 158) rotate(3)"))

    # sparkles
    for (sx, sy, sr) in [(170, 200, 16), (1030, 152, 13), (1510, 540, 16), (860, 880, 11), (1440, 862, 12), (90, 470, 11)]:
        b.append(star4(sx, sy, sr, fill="#dff1ff", opacity=0.8))

    # bottom haze + vignette
    b.append(path("M0 900 C180 870 400 890 620 920 C840 950 1040 918 1240 908 C1400 900 1520 916 1600 900 L1600 1000 L0 1000 Z", fill="#040812", opacity=0.82))
    b.append(rect(0, 0, W, H, fill="url(#vignette)"))

    return wrap_svg(defs, "".join(b),
                    "界面与焦点：一台手机、一块超宽屏与一台电视共享同一套 HUD",
                    "原创主视觉：手机、超宽显示器与电视悬浮在深蓝网格空间里，三块屏幕都标出四角锚点与安全区虚线；超宽屏上的 PLAY 按钮被青白色焦点环圈住，前景的手柄十字键通过一条虚线连到焦点环，旁边是界面栈卡片。")


if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-ui-ux-hero.svg"
    out.write_text(hero_ui(), encoding="utf-8")
    print(out)
