from common import *
from plate_common import *


def plan_arrow(cx, cy, r, a0, a1, color, sw=4.5, opacity=0.9):
    """Arc arrow clockwise from a0 to a1 (degrees, screen coords)."""
    out = path(arc_path(cx, cy, r, a0, a1), stroke=color, sw=sw, opacity=opacity)
    # arrowhead tangent at a1 (clockwise direction)
    ex, ey = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    tx, ty = -math.sin(math.radians(a1)), math.cos(math.radians(a1))
    px, py = -ty, tx
    hs = 15
    out += path(f"M{ex:.1f} {ey:.1f} L{ex - tx*hs + px*hs*0.62:.1f} {ey - ty*hs + py*hs*0.62:.1f} L{ex - tx*hs - px*hs*0.62:.1f} {ey - ty*hs - py*hs*0.62:.1f} Z", fill=color, opacity=opacity)
    return out


def plate_prototype():
    accent = "#a3e635"
    defs, p = plate_shell(
        "CORE PLATE · 07 / PROTOTYPE & VALIDATION",
        "一个小时，转完一圈原型飞轮",
        "原型的产出不是代码，而是一个决定：保留、砍掉，还是只调一个变量再试。",
        7, accent,
        footer="原创图解 · 对应旧版 Atlas：评估与验证 / 学习与引导 / 玩家意图",
        right_footer="PROTOTYPE FAST · 快速原型与验证",
    )
    b = [p]

    # ---------------- left: prototype brief ----------------
    b.append(card(64, 232, 480, 654, stroke="#a3e635", fill="#071426", rx=28, opacity=0.92))
    b.append(T(96, 276, "原型简报 / BRIEF", size=24, weight=800, fill="#d9f99d", family=FONT_LATIN, ls=1.2))
    b.append(T(96, 306, "写在一页纸上，贴在屏幕边再动手。", size=18.5, weight=500, fill="#9fb2d4"))
    fields = [
        ("QUESTION", "下落中抓钩好不好玩？", "#d9f99d", 23),
        ("CORE VERB", "抓 · 荡 · 松手", "#eef4ff", 23),
        ("THROWAWAY?", "yes → 硬编码，用完即弃", "#eef4ff", 22),
        ("TIMEBOX", "60 min · 计时器可见", "#ffd166", 23),
        ("KEEP IF", "30 秒内主动再玩一次", "#a3e635", 22),
        ("KILL IF", "需要解释才觉得好玩", "#ff8a7a", 22),
    ]
    yy = 356
    for i, (lab, val, col, size) in enumerate(fields):
        if i:
            b.append(line(96, yy - 36, 512, yy - 36, stroke="#8fb7ff", sw=1.2, opacity=0.15))
        b.append(T(96, yy - 8, lab, size=16.5, weight=800, fill=col, family=FONT_LATIN, ls=2.2, opacity=0.9))
        b.append(T(96, yy + 24, val, size=size, weight=700, fill=col if lab in ("KEEP IF", "KILL IF", "TIMEBOX") else "#eef4ff"))
        yy += 80
    b.append(T(96, 868, "两个问题就做两个原型；一个原型只回答一个。", size=17.5, weight=600, fill="#ffe7c9", opacity=0.9))

    # ---------------- center: flywheel ----------------
    cx, cy, R = 800, 562, 214
    b.append(circle(cx, cy, R, stroke="#a3e635", sw=2, opacity=0.28, extra='stroke-dasharray="4 12"'))
    b.append(circle(cx, cy, R - 28, stroke="#8fb7ff", sw=1.5, opacity=0.16))
    # 4 arcs between station centers at angles -135,-45,45,135
    for (a0, a1, col) in [(-116, -64, "#a3e635"), (-26, 26, "#38bdf8"), (64, 116, "#ffd166"), (154, 206, "#c4b5fd")]:
        b.append(plan_arrow(cx, cy, R - 14, a0, a1, col, sw=4.5, opacity=0.85))
    # center stopwatch
    b.append(circle(cx, cy, 132, fill="#07182c", stroke="url(#pbar)", sw=9))
    b.append(circle(cx, cy, 118, fill="#0b2036", stroke="#cfe6ff", sw=1.6, opacity=0.5))
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        r1 = 102 if k % 3 else 94
        b.append(line(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang), cx + 112 * math.cos(ang), cy + 112 * math.sin(ang), stroke="#cfe6ff", sw=4 if k % 3 == 0 else 2, opacity=0.65))
    # sweep sector
    x1, y1 = cx, cy - 90
    x2, y2 = cx + 90 * math.cos(math.radians(-38)), cy + 90 * math.sin(math.radians(-38))
    b.append(path(f"M{cx} {cy} L{x1} {y1} A90 90 0 0 1 {x2:.1f} {y2:.1f} Z", fill="#a3e635", opacity=0.18))
    b.append(path(arc_path(cx, cy, 90, -90, -38), stroke="#a3e635", sw=6, opacity=0.9))
    b.append(line(cx, cy, round(x2, 1), round(y2, 1), stroke="#eaffd0", sw=5))
    b.append(circle(cx, cy, 12, fill="#0b2036", stroke="#a3e635", sw=4))
    b.append(rect(cx - 18, cy - 152, 36, 24, rx=8, fill="#1d3a5e", stroke="#b9d4ff", sw=2.5))
    b.append(rect(cx - 26, cy - 160, 52, 12, rx=6, fill="#d9f99d", stroke="#f7fee7", sw=1.5))
    b.append(T(cx, cy + 68, "60 min", size=34, weight=800, fill="#f4ffe0", anchor="middle", family=FONT_LATIN, ls=1))
    b.append(T(cx, cy + 94, "TIMEBOX", size=16, weight=800, fill="#9fe8ff", anchor="middle", family=FONT_LATIN, ls=2.8))

    stations = [
        (-135, "1", "写问题", "一句话 · 可二选一", "#a3e635"),
        (-45, "2", "灰盒", "只做核心动词", "#38bdf8"),
        (45, "3", "立刻试玩", "不解释操作", "#ffd166"),
        (135, "4", "做决定", "Keep / Kill / Refactor", "#c4b5fd"),
    ]
    for (deg, n, title, sub, col) in stations:
        sx, sy = cx + R * math.cos(math.radians(deg)), cy + R * math.sin(math.radians(deg))
        b.append(circle(sx, sy, 38, fill="#081a2e", stroke=col, sw=3.6, extra='filter="url(#glow-sm)"'))
        b.append(circle(sx, sy, 28, fill=col, opacity=0.2))
        b.append(T(sx, sy + 9, n, size=28, weight=800, fill=col, anchor="middle", family=FONT_LATIN))
        ly = sy - 80 if deg < 0 else sy + 72
        b.append(T(sx, ly, title, size=24, weight=800, fill="#f4f7ff", anchor="middle"))
        b.append(T(sx, ly + 24, sub, size=16, weight=500, fill="#9fb2d4", anchor="middle"))

    # ---------------- right top: decisions ----------------
    b.append(card(1064, 232, 456, 386, stroke="#a3e635", fill="#071426", rx=24, opacity=0.92))
    b.append(T(1094, 272, "产出不是产品，是一个决定", size=23, weight=800, fill="#f4ffe0"))
    decisions = [
        ("KEEP", "安排重写，不直接上线", "一次性代码不进主干。", "#a3e635", "✓"),
        ("KILL", "记下教训，继续前进", "杀掉一个想法也是进展。", "#ff7a59", "✕"),
        ("REFACTOR", "只调一个变量，再试一次", "缩小问题，重新计时。", "#ffd166", "↻"),
    ]
    yy = 300
    for i, (tag, title, desc, col, sym) in enumerate(decisions):
        if i:
            b.append(line(1094, yy - 10, 1490, yy - 10, stroke="#8fb7ff", sw=1.2, opacity=0.14))
        b.append(circle(1120, yy + 28, 26, fill=col, opacity=0.95))
        b.append(T(1120, yy + 36, sym, size=24, weight=800, fill="#081426", anchor="middle", family=FONT_LATIN))
        b.append(T(1160, yy + 24, tag, size=21, weight=800, fill=col, family=FONT_LATIN, ls=2.2))
        b.append(T(1160, yy + 52, title, size=21, weight=700, fill="#eef4ff"))
        b.append(T(1160, yy + 78, desc, size=17.5, weight=500, fill="#9fb2d4"))
        yy += 100

    # ---------------- right bottom: three rules ----------------
    b.append(card(1064, 638, 456, 248, stroke="#8fb7ff", fill="#071426", rx=24, opacity=0.92))
    b.append(T(1094, 678, "三条铁律", size=23, weight=800, fill="#eef4ff"))
    rules = [
        ("01", "灰盒一切非核心", "美术、菜单、存档、音效全部打桩。"),
        ("02", "独立目录，不进主干", "保持 spike 可丢弃，不污染正式工程。"),
        ("03", "至少一位陌生玩家", "不解释操作，看他两分钟内怎么挣扎。"),
    ]
    yy = 712
    for (n, t, d) in rules:
        b.append(T(1094, yy, n, size=18, weight=800, fill="#a3e635", family=FONT_LATIN))
        b.append(T(1130, yy, t, size=20.5, weight=800, fill="#eef4ff"))
        b.append(T(1130, yy + 24, d, size=16.5, weight=500, fill="#9fb2d4"))
        yy += 48
    b.append(T(1094, 868, "Keep 授权的是重写，而不是复制粘贴。", size=17.5, weight=700, fill="#ffe7c9", opacity=0.92))

    return wrap_plate(defs, "".join(b),
                      "核心图解 07：一个小时，转完一圈原型飞轮",
                      "左侧是一页原型简报：问题、核心动词、是否一次性、60 分钟时限，以及保留与砍掉标准。中间是四站飞轮：写问题、灰盒、立刻试玩、做决定，围绕 60 分钟计时器顺时针旋转。右侧列出原型产出的三种决定 KEEP、KILL、REFACTOR，以及灰盒非核心、独立目录、至少一位陌生玩家的三条铁律。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/prototype-fast-plate.svg"
    out.write_text(plate_prototype(), encoding="utf-8")
    print(out)
