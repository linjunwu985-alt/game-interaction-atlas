from common import *
from plate_common import *


def ring_icon(x, y, color, kind):
    out = [circle(x, y, 25, fill=color, opacity=0.16, stroke=color, sw=3)]
    if kind == "dodge":
        out.append(path(f"M{x} {y-12} l14 12 l-14 12 l-14 -12 Z", fill=color))
    elif kind == "parry":
        out.append(path(f"M{x} {y-14} L{x+12} {y-9} V{y+1} Q{x+12} {y+10} {x} {y+14} Q{x-12} {y+10} {x-12} {y+1} V{y-9} Z", fill="none", stroke=color, sw=3.2))
        out.append(path(f"M{x-5} {y} l4 5 l8 -9", stroke=color, sw=3.2))
    elif kind == "jump":
        out.append(path(f"M{x} {y-13} l-11 12 h7 v11 h8 v-11 h7 Z", fill=color))
    else:
        out.append(path(f"M{x-12} {y} H{x+12} M{x} {y-12} V{y+12} M{x-12} {y} l6 -5 M{x-12} {y} l6 5 M{x+12} {y} l-6 -5 M{x+12} {y} l-6 5", stroke=color, sw=3))
    return "".join(out)


def plate_combat():
    accent = "#ff7a59"
    defs, p = plate_shell(
        "CORE PLATE · 05 / COMBAT & RHYTHM",
        "看得懂、接得住、记得住",
        "从操作动词出发：用颜色语义化的预警、可读的招式与阶段化节奏，做出能被玩家记住的战斗。",
        5, accent,
        footer="原创图解 · 对应旧版 Atlas：输入与映射 / 响应与反馈 / 时序与节奏 / 评估与验证",
        right_footer="ACT COMBAT DESIGN · 二次元 ACT 战斗设计",
    )
    b = [p]

    # ---------------- left top: telegraph code ----------------
    b.append(card(64, 232, 568, 388, stroke="#ff9a7a", fill="#0a1228", rx=26, opacity=0.92))
    b.append(T(96, 276, "四色预警 → 通用解法", size=26, weight=800, fill="#fff3ec"))
    b.append(T(96, 306, "颜色不是装饰，而是一套玩家能学会的语言", size=18.5, weight=500, fill="#a9b7d4"))
    rows = [
        ("红", "高威胁直击", "闪避 · 翻滚 / 拉开 / 无敌帧", "#ff5c6c", "dodge"),
        ("黄", "可格挡攻击", "弹反 · 举盾 / 招架 / 精准格挡", "#ffd166", "parry"),
        ("蓝", "垂直或范围", "跳跃 · 起跳 / 位移 / 绕背", "#38bdf8", "jump"),
        ("紫", "特殊机制", "走位 · 拆解 / 拉位 / 转火", "#a78bfa", "move"),
    ]
    yy = 334
    for (col_zh, name, sol, col, kind) in rows:
        b.append(rect(92, yy, 512, 60, rx=16, fill="#0d1c38", stroke=col, sw=1.6, opacity=0.85))
        b.append(ring_icon(130, yy + 30, col, kind))
        b.append(T(168, yy + 28, f"{col_zh} · {name}", size=22, weight=800, fill=col))
        b.append(T(168, yy + 52, sol, size=18.5, weight=500, fill="#c7d5ee"))
        yy += 67

    # ---------------- left bottom: boss phases ----------------
    b.append(card(64, 638, 568, 248, stroke="#c4b5fd", fill="#0a1228", rx=26, opacity=0.92))
    b.append(T(96, 678, "Boss 三阶段：压迫要有呼吸", size=24, weight=800, fill="#f1edff"))
    phases = [
        ("P1", "试探 · 教学", "单招清晰，给足反应窗口", "#38bdf8"),
        ("P2", "叠加 · 变招", "连招与场地开始联动", "#ffd166"),
        ("P3", "高压 · 终结", "残血提速，仍留输出窗口", "#ff5c6c"),
    ]
    for i, (tag, name, desc, col) in enumerate(phases):
        x = 90 + i * 176
        b.append(rect(x, 700, 160, 160, rx=18, fill="#0e1e3d", stroke=col, sw=2))
        b.append(rect(x, 700, 160, 42, rx=18, fill=col, opacity=0.22))
        b.append(T(x + 18, 729, tag, size=21, weight=800, fill=col, family=FONT_LATIN, ls=1.5))
        b.append(T(x + 18, 776, name, size=21, weight=800, fill="#eef4ff"))
        para, _ = paragraph(x + 18, 808, desc, size=18.5, max_width=126, fill="#b9c9e4", lh=25)
        b.append(para)
    b.append(T(96, 872, "阶段不是「变肉」：每一阶段引入新的决策，而不是只加血。", size=17.5, weight=600, fill="#ffe7c9", opacity=0.9))

    # ---------------- right top: rhythm curve ----------------
    b.append(card(656, 232, 864, 316, stroke="#ffd166", fill="#0a1228", rx=26, opacity=0.92))
    b.append(T(688, 276, "战斗节奏：压迫与缓冲交替", size=26, weight=800, fill="#fff7e0"))
    b.append(T(688, 306, "纯压迫会累，纯缓冲会困；心流来自有意的起伏。", size=18.5, weight=500, fill="#a9b7d4"))
    gx0, gx1, gy_top, gy_bot = 700, 1484, 338, 486
    for k in range(4):
        yy = gy_top + k * (gy_bot - gy_top) / 3
        b.append(line(gx0, yy, gx1, yy, stroke="#8fb7ff", sw=1, opacity=0.13))
    b.append(line(gx0, gy_bot, gx1, gy_bot, stroke="#8fb7ff", sw=1.6, opacity=0.35))
    b.append(T(gx1, gy_top - 10, "压迫 ↑", size=17, weight=700, fill="#ff9a7a", anchor="end"))
    b.append(T(gx1, gy_bot + 28, "缓冲 ↓", size=17, weight=700, fill="#5eead4", anchor="end"))
    # beats: x position across 700..1484, intensity 0..1
    beats = [(0.06, 0.28, "开战", "#38bdf8"), (0.22, 0.62, "小高潮", "#ffd166"), (0.36, 0.28, "缓冲", "#5eead4"), (0.51, 0.78, "中高潮", "#ffd166"), (0.66, 0.34, "长缓冲", "#5eead4"), (0.82, 0.98, "顶点", "#ff5c6c"), (0.95, 0.18, "KO", "#8fb7ff")]
    pts = []
    for (t, v, lab, col) in beats:
        pts.append((gx0 + t * (gx1 - gx0), gy_bot - 8 - v * (gy_bot - gy_top - 18)))
    # smooth-ish path using straight segments with rounded corners via Q? Use catmull-like smoothing.
    def smooth_path(ps):
        d = f"M{ps[0][0]:.1f} {ps[0][1]:.1f}"
        for i in range(1, len(ps) - 1):
            x0, y0 = ps[i]
            x1, y1 = ps[i + 1]
            d += f" Q{x0:.1f} {y0:.1f} {(x0 + x1) / 2:.1f} {(y0 + y1) / 2:.1f}"
        d += f" T{ps[-1][0]:.1f} {ps[-1][1]:.1f}"
        return d
    b.append(path(smooth_path(pts) + f" L{gx1} {gy_bot} L{gx0} {gy_bot} Z", fill="url(#pbar)", opacity=0.13))
    b.append(path(smooth_path(pts), stroke="url(#pbar)", sw=4.5, extra='filter="url(#glow-sm)"'))
    for i, ((x, y), (t, v, lab, col)) in enumerate(zip(pts, beats)):
        b.append(circle(x, y, 8, fill=col, stroke="#0a1228", sw=3))
        ly = y - 20 if lab not in ("长缓冲", "缓冲") else y + 30
        if lab == "开战":
            ly = y + 30
        if lab == "KO":
            ly = y + 30
        b.append(T(x, ly, lab, size=18.5, weight=700, fill=col, anchor="middle"))

    # ---------------- right bottom: five-dimension bars ----------------
    b.append(card(656, 566, 864, 320, stroke="#8fb7ff", fill="#0a1228", rx=26, opacity=0.92))
    b.append(T(688, 606, "五维质量标尺 · 每维 1–5 分", size=24, weight=800, fill="#eef4ff"))
    b.append(T(1488, 606, "自评，不是测试数据", size=18, weight=600, fill="#9fb2d4", anchor="end"))
    dims = [("可读性", "看前摇知解法", 4.5, "#38bdf8"), ("正反馈", "关音效仍有感", 4.5, "#ffd166"), ("决策密度", "每分钟选几次", 4.0, "#ff9a7a"), ("记忆点", "能复述的机制", 5.0, "#c4b5fd"), ("耐玩度", "一年后还在玩", 4.0, "#5eead4")]
    yy = 648
    for (name, hint, score, col) in dims:
        b.append(T(688, yy + 24, name, size=22, weight=800, fill="#eef4ff"))
        b.append(T(796, yy + 23, hint, size=16.5, weight=500, fill="#93a6c8"))
        bx = 956
        for k in range(5):
            on = k < int(score)
            half = (k == int(score) and score % 1 > 0)
            fill = col if on else "#13284a"
            b.append(rect(bx + k * 75, yy + 4, 69, 28, rx=8, fill=fill, opacity=0.95 if on else 0.85))
            if half:
                b.append(path(f"M{bx + k * 75 + 34.5} {yy + 4} H{bx + k * 75 + 69} V{yy + 32} H{bx + k * 75 + 34.5} Z", fill="#0a1228", opacity=0.45))
        b.append(T(1374, yy + 27, f"{score:g}", size=24, weight=800, fill=col, family=FONT_LATIN, anchor="end"))
        yy += 40
    # total badge
    b.append(circle(1444, 742, 50, fill="#101f3e", stroke="#ffd166", sw=3))
    b.append(circle(1444, 742, 60, stroke="#ffd166", sw=1.5, opacity=0.35, extra='stroke-dasharray="2 8"'))
    b.append(T(1444, 742, "22", size=40, weight=800, fill="#fff7e0", anchor="middle", family=FONT_LATIN))
    b.append(T(1444, 768, "/ 25 自评", size=17, weight=700, fill="#ffd166", anchor="middle"))
    b.append(T(1444, 822, "低于 18 分重做", size=17, weight=700, fill="#ff9a7a", anchor="middle"))
    b.append(T(688, 874, "让没玩过的人看前摇说出应对；答不上，就回到可读性。", size=18, weight=600, fill="#ffe7c9", opacity=0.9))

    return wrap_plate(defs, "".join(b),
                      "核心图解 05：看得懂、接得住、记得住",
                      "左上卡片把红、黄、蓝、紫四色预警映射到闪避、弹反、跳跃与走位等通用动词；左下是 Boss 的 P1 试探、P2 叠加、P3 高压三阶段。右上是压迫与缓冲交替的战斗节奏曲线，右下是五维质量标尺：可读性 4.5、正反馈 4.5、决策密度 4、记忆点 5、耐玩度 4，总分 22/25。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/act-combat-design-plate.svg"
    out.write_text(plate_combat(), encoding="utf-8")
    print(out)
