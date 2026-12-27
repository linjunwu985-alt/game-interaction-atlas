from common import *
from plate_common import *


def plate_feel():
    accent = "#fbbf24"
    extra = """
    <linearGradient id="bShake" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#ff7a59"/><stop offset=".55" stop-color="#ffb45a" stop-opacity=".7"/><stop offset="1" stop-color="#ffb45a" stop-opacity=".15"/>
    </linearGradient>
    <linearGradient id="bSound" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="#5eead4"/><stop offset="1" stop-color="#5eead4" stop-opacity=".4"/>
    </linearGradient>
    <pattern id="dotsTeal" width="14" height="14" patternUnits="userSpaceOnUse">
      <circle cx="4" cy="4" r="2" fill="#38bdf8" fill-opacity=".8"/>
    </pattern>
    """
    defs, p = plate_shell(
        "CORE PLATE · 03 / FEEL & FEEDBACK",
        "100 毫秒里，反馈这样叠出来",
        "一次命中的「打中感」不是某个特效，而是 5–8 层短反馈同时到位，又迅速回到静止。",
        3, accent, extra,
        footer="原创图解 · 对应旧版 Atlas：响应与反馈 / 时序与节奏 / 评估与验证",
        right_footer="GAME FEEL · 游戏手感与反馈",
    )
    b = [p]

    # ---------------- timeline card ----------------
    b.append(card(64, 232, 1092, 504, stroke="#ffd166", fill="#071326", rx=28, opacity=0.92))
    x0, x1 = 330, 1100
    ms = lambda t: x0 + (t / 100.0) * (x1 - x0)
    # vertical grid + time labels
    for t in [0, 20, 40, 60, 80, 100]:
        xx = ms(t)
        b.append(line(xx, 300, xx, 690, stroke="#8fb7ff", sw=1.5, opacity=0.22 if t in (0, 100) else 0.11, dash="3 8" if t not in (0, 100) else ""))
        b.append(T(xx, 286, f"{t} ms" if t in (0, 100) else f"{t}", size=21, weight=700, fill="#9fb7dc" if t not in (0, 100) else "#eef4ff", anchor="middle", family=FONT_LATIN, ls=0.4))
    b.append(T(96, 286, "时间轴 →", size=21, weight=700, fill="#9fb7dc"))
    # 100ms boundary highlight
    b.append(line(x1, 300, x1, 690, stroke="#ffe7a8", sw=3, opacity=0.65))
    b.append(T(x1 - 8, 712, "≈ 100 ms · 回到静止", size=19, weight=700, fill="#ffe7a8", anchor="end"))

    rows = [
        ("顿帧", "HIT-STOP", "#ffd166", [(0, 45, "solid")], "0–45 ms"),
        ("闪白", "FLASH", "#ffffff", [(0, 32, "solid")], "0–32 ms"),
        ("屏震", "SHAKE", "#ff7a59", [(0, 100, "shake")], "trauma² 衰减"),
        ("粒子", "PARTICLES", "#38bdf8", [(10, 85, "dots")], "10–85 ms"),
        ("击退", "KNOCKBACK", "#c084fc", [(4, 72, "solid")], "4–72 ms"),
        ("音效", "SOUND", "#5eead4", [(0, 96, "sound")], "0–96 ms"),
    ]
    for i, (zh, en, col, segs, note) in enumerate(rows):
        cy = 340 + i * 59
        # label
        b.append(circle(118, cy, 23, fill=col, opacity=0.15, stroke=col, sw=2))
        b.append(circle(118, cy, 8, fill=col))
        b.append(T(156, cy + 8, zh, size=25, weight=800, fill="#f4f7ff"))
        b.append(T(156 + len(zh) * 25 + 12, cy + 8, en, size=15, weight=700, fill=col, family=FONT_LATIN, ls=1.8, opacity=0.8))
        # baseline
        b.append(line(x0, cy + 24, x1, cy + 24, stroke="#8fb7ff", sw=1, opacity=0.1))
        # bars
        for (a, c, kind) in segs:
            bx, bw = ms(a), ms(c) - ms(a)
            if kind == "shake":
                b.append(rect(bx, cy - 15, bw, 30, rx=15, fill="url(#bShake)", opacity=0.95))
                # tremor waveform overlay
                pts = []
                for k in range(31):
                    tt = a + (c - a) * k / 30
                    amp = 13 * (1 - k / 30) ** 1.6
                    yy = cy + math.sin(k * 1.75) * amp
                    pts.append(f"{ms(tt):.1f} {yy:.1f}")
                b.append(path("M" + " L".join(pts), stroke="#fff3d1", sw=2.8, opacity=0.9))
            elif kind == "dots":
                b.append(rect(bx, cy - 15, bw, 30, rx=15, fill="#0f2c52", stroke="#38bdf8", sw=1.8, opacity=0.95))
                b.append(rect(bx + 4, cy - 11, bw - 8, 22, rx=11, fill="url(#dotsTeal)", opacity=0.95))
                for k in range(7):
                    px = bx + 18 + k * (bw - 36) / 6
                    py = cy + (-6 if k % 2 == 0 else 6)
                    b.append(circle(round(px, 1), py, 4.5, fill="#9fe8ff"))
            elif kind == "sound":
                b.append(rect(bx, cy - 15, bw, 30, rx=15, fill="url(#bSound)", opacity=0.9))
                pts = []
                for k in range(40):
                    tt = a + (c - a) * k / 39
                    amp = 8 * (1 - k / 44)
                    pts.append(f"{ms(tt):.1f} {cy + math.sin(k * 2.2) * amp:.1f}")
                b.append(path("M" + " L".join(pts), stroke="#053b36", sw=2.4, opacity=0.7))
            else:
                b.append(rect(bx, cy - 15, bw, 30, rx=15, fill=col, opacity=0.95))
                b.append(rect(bx + 4, cy - 11, max(bw - 8, 4), 7, rx=3.5, fill="#ffffff", opacity=0.28))
        # note after the bar when it fits, otherwise inside the bar's right end
        bar_end = ms(segs[-1][1])
        approx_w = sum(0.56 if ord(ch) < 256 else 1.0 for ch in note) * 19
        if bar_end + 16 + approx_w <= x1 - 4:
            b.append(T(bar_end + 14, cy + 7, note, size=19, weight=700, fill=col))
        else:
            b.append(T(min(bar_end, x1) - 20, cy + 7, note, size=19, weight=800, fill="#fff3d1" if col == "#ff7a59" else "#081326", anchor="end"))

    # ---------------- trauma² card ----------------
    b.append(card(1180, 232, 356, 264, stroke="#ff9a7a", fill="#071326", rx=24, opacity=0.92))
    b.append(T(1210, 276, "屏震 = trauma²", size=25, weight=800, fill="#ffe7a8", family=FONT_LATIN))
    b.append(T(1210, 308, "大击更重，小击几乎不动", size=19, weight=500, fill="#9fb2d4"))
    gx0, gy0, gx1, gy1 = 1218, 344, 1502, 458
    for k in range(4):
        yy = gy0 + k * (gy1 - gy0) / 3
        b.append(line(gx0, yy, gx1, yy, stroke="#8fb7ff", sw=1, opacity=0.16))
    b.append(line(gx0, gy1, gx1, gy1, stroke="#8fb7ff", sw=1.6, opacity=0.4))
    b.append(line(gx0, gy0, gx0, gy1, stroke="#8fb7ff", sw=1.6, opacity=0.4))
    curve = []
    for k in range(41):
        t = k / 40
        v = (1 - t) ** 2
        curve.append((gx0 + 8 + t * (gx1 - gx0 - 16), gy1 - 6 - v * (gy1 - gy0 - 18)))
    b.append(path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in curve), stroke="#ff9a7a", sw=4.5, extra='filter="url(#glow-sm)"'))
    b.append(path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in [(gx0 + 8, gy1 - 6)] + curve + [(gx1 - 8, gy1 - 6)]), fill="#ff9a7a", opacity=0.12))
    b.append(T(gx1, gy1 + 24, "时间 →", size=17, weight=600, fill="#9fb2d4", anchor="end"))
    b.append(T(gx0, gy0 - 8, "强度 1.0", size=17, weight=600, fill="#9fb2d4"))
    b.append(circle(gx0 + 8, gy1 - 6 - (gy1 - gy0 - 18), 6, fill="#fff3d1"))

    # ---------------- bottom tiers ----------------
    tiers = [
        (64, "小", "SMALL", "环境 · 脚步 · 轻碰", "1–2 层", "不加或只加 0.15 trauma", "#8fb7ff"),
        (440, "中", "MEDIUM", "普通命中 · 落地 · 拾取", "3–4 层", "0.4 trauma + 50 ms 顿帧", "#ffd166"),
        (816, "大", "LARGE", "暴击 · 破盾 · Boss 击杀", "5–8 层", "0.8 trauma + 120 ms 顿帧 + 闪白", "#ff7a59"),
    ]
    for (x, zh, en, where, layers, note, col) in tiers:
        b.append(card(x, 760, 338, 154, stroke=col, fill="#0b1830", rx=22, opacity=0.94))
        b.append(circle(x + 42, 800, 22, fill=col, opacity=0.18, stroke=col, sw=2))
        b.append(T(x + 42, 807, zh, size=22, weight=800, fill=col, anchor="middle"))
        b.append(T(x + 78, 799, en, size=19, weight=800, fill=col, family=FONT_LATIN, ls=2))
        b.append(T(x + 78, 832, where, size=21, weight=700, fill="#eef4ff"))
        b.append(T(x + 26, 870, layers, size=22, weight=800, fill=col))
        b.append(T(x + 26, 898, note, size=19, weight=500, fill="#b9c9e4"))

    # ---------------- four rules card ----------------
    b.append(card(1180, 516, 356, 398, stroke="#5eead4", fill="#071326", rx=24, opacity=0.92))
    b.append(T(1210, 560, "四条底线", size=25, weight=800, fill="#eafffb"))
    rules = [
        ("只晃相机", "屏震驱动相机偏移/旋转，绝不移动碰撞体与瞄准。"),
        ("真实时间恢复", "顿帧用不受 time_scale 影响的计时器；最新命中拥有恢复权。"),
        ("瞬时并分级", "夸张只持续一瞬；小、中、大预设按重要度分配。"),
        ("不挡输入", "反馈不吞操作；提供「减少动态效果」选项。"),
    ]
    yy = 594
    for i, (t, d) in enumerate(rules):
        b.append(circle(1214, yy + 2, 10, fill="#5eead4", opacity=0.9))
        b.append(T(1214, yy + 7, str(i + 1), size=13, weight=800, fill="#06231f", anchor="middle", family=FONT_LATIN))
        b.append(T(1238, yy + 8, t, size=22, weight=800, fill="#eafffb"))
        para, _ = paragraph(1238, yy + 36, d, size=18.5, max_width=276, fill="#b9c9e4", lh=24)
        b.append(para)
        yy += 82

    return wrap_plate(defs, "".join(b),
                      "核心图解 03：100 毫秒里，反馈这样叠出来",
                      "左侧时间轴列出一次命中后 0 到 100 毫秒内六条反馈通道的时序：顿帧 0 到 45 毫秒、闪白 0 到 32 毫秒、屏震 trauma² 衰减 0 到 100 毫秒、粒子 10 到 85 毫秒、击退 4 到 72 毫秒、音效 0 到 96 毫秒；右上是 trauma² 衰减曲线与四条底线，下方是小、中、大三档反馈强度预设。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-feel-plate.svg"
    out.write_text(plate_feel(), encoding="utf-8")
    print(out)
