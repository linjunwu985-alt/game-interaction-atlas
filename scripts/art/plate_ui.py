from common import *
from plate_common import *
from hero_ui import anchor_pin, heart


def plate_ui():
    accent = "#38bdf8"
    defs, p = plate_shell(
        "CORE PLATE · 02 / INTERFACE & FOCUS",
        "同一套 HUD，穿过六道约束",
        "从手机到超宽屏再到电视：锚点、缩放、安全区、焦点、界面栈与事件，一个都不能少。",
        2, accent,
        footer="原创图解 · 对应旧版 Atlas：界面与信息层级 / 输入与映射 / 响应与反馈",
        right_footer="GAME UI/UX · 游戏界面与 UX",
    )
    b = [p]

    # ---------------- left visual panel ----------------
    b.append(card(64, 232, 1012, 694, stroke="#38bdf8", fill="#071428", rx=28, opacity=0.9))
    # device labels
    b.append(T(98, 260, "9:19.5 · 手机", size=20, weight=700, fill="#8fd8ff", family=FONT_LATIN, ls=1.2))
    b.append(T(302, 256, "21:9 · 超宽屏", size=20, weight=700, fill="#8fd8ff", family=FONT_LATIN, ls=1.2))
    b.append(T(740, 286, "16:9 · 电视", size=20, weight=700, fill="#8fd8ff", family=FONT_LATIN, ls=1.2))

    # --- phone ---
    b.append(rect(96, 274, 176, 320, rx=32, fill="#162b5c", stroke="#8fb7ff", sw=3))
    b.append(rect(108, 286, 152, 296, rx=21, fill="#0c2250", stroke="#3f63c9", sw=1.5))
    b.append(rect(168, 294, 32, 6, rx=3, fill="#06122c"))
    b.append(heart(132, 334, 12, "#ff7a7a") + heart(156, 334, 12, "#ff7a7a") + heart(180, 334, 12, "#ff7a7a"))
    b.append(rect(126, 354, 116, 8, rx=4, fill="#5eead4", opacity=0.9))
    b.append(rect(126, 380, 116, 50, rx=14, fill="#15306c", stroke="#8fb7ff", sw=2.2))
    b.append(T(184, 412, "PLAY", size=20, weight=800, fill="#eaf4ff", anchor="middle", family=FONT_LATIN, ls=1.6))
    b.append(circle(184, 396, 38, stroke="#ffffff", sw=3, opacity=0.0))
    b.append(rect(126, 442, 116, 34, rx=12, fill="#0d2050", stroke="#3f63c9", sw=1.5))
    b.append(rect(126, 486, 116, 34, rx=12, fill="#0d2050", stroke="#3f63c9", sw=1.5))
    b.append(circle(140, 560, 18, fill="#091a3d", stroke="#8fb7ff", sw=2))
    b.append(path("M132 562 L140 553 L148 560", stroke="#5eead4", sw=2.5))
    b.append(rect(122, 300, 124, 268, rx=10, stroke="#5eead4", sw=1.6, opacity=0.8, extra='stroke-dasharray="5 7"'))
    b.append(anchor_pin(122, 300, r=7) + anchor_pin(246, 300, r=7) + anchor_pin(122, 568, r=7) + anchor_pin(246, 568, r=7))

    # --- ultrawide ---
    b.append(rect(298, 272, 412, 300, rx=22, fill="#162b5c", stroke="#a9c4ff", sw=3.5))
    b.append(rect(312, 286, 384, 272, rx=14, fill="#0c2250", stroke="#3f63c9", sw=1.5))
    # HUD inside
    b.append(heart(344, 320, 13, "#ff7a7a") + heart(368, 320, 13, "#ff7a7a") + heart(392, 320, 13, "#ff7a7a"))
    b.append(rect(414, 312, 84, 9, rx=4.5, fill="#5eead4", opacity=0.9))
    b.append(T(668, 330, "1,280", size=22, weight=800, fill="#ffe7a8", anchor="end", family=FONT_LATIN))
    # focus menu
    b.append(rect(420, 386, 168, 44, rx=14, fill="#38bdf8", opacity=0.95))
    b.append(T(504, 416, "PLAY", size=21, weight=800, fill="#06122c", anchor="middle", family=FONT_LATIN, ls=1.8))
    b.append(circle(504, 408, 38, stroke="#ffffff", sw=3.4, extra='filter="url(#glow-sm)"'))
    b.append(circle(504, 408, 46, stroke="#5eead4", sw=1.8, opacity=0.8, extra='stroke-dasharray="2 8"'))
    b.append(rect(434, 438, 140, 32, rx=11, fill="#0d2050", stroke="#3f63c9", sw=1.4))
    b.append(rect(434, 476, 140, 32, rx=11, fill="#0d2050", stroke="#3f63c9", sw=1.4))
    # minimap + abilities
    b.append(circle(350, 494, 32, fill="#091a3d", stroke="#8fb7ff", sw=2.2))
    b.append(path("M334 502 L346 486 L356 496 L366 478", stroke="#5eead4", sw=2.8))
    for i, col in enumerate(["#9fe8ff", "#ffd166", "#ff9a7a"]):
        b.append(circle(624 + i * 26, 502, 10, fill=col) + circle(624 + i * 26, 502, 14, stroke=col, sw=1.2, opacity=0.4))
    # safe area + anchors
    b.append(rect(334, 304, 340, 236, rx=10, stroke="#5eead4", sw=1.8, opacity=0.85, extra='stroke-dasharray="6 8"'))
    b.append(anchor_pin(334, 304, r=8) + anchor_pin(674, 304, r=8) + anchor_pin(334, 540, r=8) + anchor_pin(674, 540, r=8))
    # stand
    b.append(rect(478, 572, 52, 20, rx=6, fill="#11214d", stroke="#5476c8", sw=2))
    b.append(ellipse(504, 594, 106, 12, fill="#0a1736", stroke="#6c8bff", sw=2))

    # --- TV ---
    b.append(rect(736, 302, 300, 214, rx=18, fill="#162b5c", stroke="#a9c4ff", sw=3))
    b.append(rect(748, 314, 276, 190, rx=10, fill="#0c2250", stroke="#3f63c9", sw=1.5))
    b.append(rect(766, 336, 100, 11, rx=5.5, fill="#9fe8ff", opacity=0.9))
    b.append(rect(766, 354, 70, 8, rx=4, fill="#ffffff", opacity=0.3))
    b.append(rect(910, 330, 84, 26, rx=13, fill="#ffd166", opacity=0.95))
    b.append(circle(978, 454, 20, fill="#2338c9", stroke="#9fe8ff", sw=2.5))
    b.append(rect(971, 446, 4, 16, rx=2, fill="#ffffff") + rect(979, 446, 4, 16, rx=2, fill="#ffffff"))
    b.append(rect(766, 386, 150, 58, rx=14, fill="#15306c", stroke="#8fb7ff", sw=2))
    b.append(T(841, 422, "PAUSE", size=20, weight=800, fill="#eaf4ff", anchor="middle", family=FONT_LATIN, ls=1.8))
    b.append(rect(762, 328, 248, 162, rx=8, stroke="#5eead4", sw=1.6, opacity=0.8, extra='stroke-dasharray="5 7"'))
    b.append(anchor_pin(762, 328, r=7) + anchor_pin(1010, 328, r=7) + anchor_pin(762, 490, r=7) + anchor_pin(1010, 490, r=7))
    b.append(rect(752, 516, 268, 16, rx=7, fill="#0e1c44", stroke="#5476c8", sw=2))

    # --- focus path strip ---
    b.append(card(96, 606, 952, 126, stroke="#5eead4", fill="#0a1934", rx=22, opacity=0.94))
    b.append(T(122, 640, "焦点路径 / FOCUS PATH", size=19, weight=800, fill="#7ff3e2", family=FONT_LATIN, ls=1.6))
    # dpad key
    def dpad(cx, cy, col="#5eead4"):
        return (rect(cx - 6, cy - 20, 12, 40, rx=4, fill=col) + rect(cx - 20, cy - 6, 40, 12, rx=4, fill=col) + circle(cx, cy, 4, fill="#0a1934"))
    b.append(dpad(136, 683))
    b.append(arrow(162, 683, 196, 683, color="#5eead4", sw=3.5, head=9))
    b.append(pill(204, 657, 126, 52, "PLAY", color="#0b1c3a", size=22, fill="#5eead4", weight=800, text_fill="#06122c"))
    b.append(arrow(340, 683, 376, 683, color="#8fb7ff", sw=3, head=9))
    b.append(pill(386, 657, 176, 52, "SETTINGS", color="#8fb7ff", size=21, fill="#0d2148", weight=700))
    b.append(arrow(572, 683, 608, 683, color="#8fb7ff", sw=3, head=9))
    b.append(pill(618, 657, 122, 52, "BACK", color="#8fb7ff", size=21, fill="#0d2148", weight=700))
    b.append(arrow(750, 683, 786, 683, color="#ffd166", sw=3, head=9, dash="4 6"))
    b.append(circle(812, 683, 24, fill="#1a2f60", stroke="#ffd166", sw=2.5))
    b.append(path("M822 675 L804 683 L822 691 M804 683 H824", stroke="#ffd166", sw=3.2))
    b.append(T(848, 675, "关闭回到触发点", size=21, weight=700, fill="#ffe7a8"))
    b.append(T(848, 705, "打开即有焦点，不依赖鼠标", size=18, weight=500, fill="#9fb2d4"))

    # --- screen stack strip ---
    b.append(card(96, 746, 952, 154, stroke="#ffd166", fill="#0a1934", rx=22, opacity=0.94))
    b.append(T(122, 782, "界面栈 / SCREEN STACK", size=19, weight=800, fill="#ffe7a8", family=FONT_LATIN, ls=1.6))
    stack_cards = [(122, 808, "游戏", "#8fb7ff"), (300, 808, "暂停", "#ffd166"), (478, 808, "设置", "#5eead4")]
    for (x, y, lab, col) in stack_cards:
        b.append(rect(x, y, 132, 62, rx=16, fill="#10244e", stroke=col, sw=2.4))
        b.append(circle(x + 26, y + 31, 8, fill=col))
        b.append(T(x + 44, y + 39, lab, size=23, weight=700, fill="#eef4ff"))
    b.append(T(284, 847, "›", size=34, weight=700, fill="#8fb7ff", anchor="middle"))
    b.append(T(462, 847, "›", size=34, weight=700, fill="#8fb7ff", anchor="middle"))
    b.append(arrow(632, 839, 676, 839, color="#ffd166", sw=3, head=9, dash="4 6"))
    b.append(path("M680 835 L664 839 L680 843 M664 839 H690", stroke="#ffd166", sw=3.2))
    b.append(T(702, 830, "push 进入 · pop 返回", size=21, weight=700, fill="#ffe7a8"))
    b.append(T(702, 860, "输入与可见性只交给栈顶；", size=19, weight=500, fill="#9fb2d4"))
    b.append(T(702, 886, "返回永远有去处。", size=19, weight=500, fill="#9fb2d4"))

    # ---------------- right constraints ----------------
    b.append(T(1112, 266, "六道约束", size=27, weight=800, fill="#f4f7ff"))
    b.append(T(1520, 264, "ONE HUD · EVERY SCREEN", size=15, weight=700, fill="#38bdf8", anchor="end", family=FONT_LATIN, ls=2))
    rows = [
        ("01", "锚点布局", "贴边、贴角、贴中心，用容器排布，不写死像素。", "#8ba5ff"),
        ("02", "缩放策略", "参考分辨率 + 宽高比政策：展开或留边。", "#38bdf8"),
        ("03", "安全区", "关键 HUD 内缩，避开刘海、圆角与电视过扫描。", "#5eead4"),
        ("04", "焦点导航", "每屏一个默认焦点；方向邻接可预测，关闭回到触发点。", "#ffd166"),
        ("05", "界面栈", "push / pop 管理暂停与弹窗，返回永远有去处。", "#ff9a7a"),
        ("06", "事件驱动", "状态变化时由事件推给 HUD，不逐帧轮询游戏状态。", "#c4b5fd"),
    ]
    yy = 290
    for (n, title, desc, col) in rows:
        b.append(rect(1104, yy, 416, 102, rx=18, fill="#0a182f", stroke=col, sw=1.6, opacity=0.86))
        b.append(circle(1138, yy + 29, 20, fill=col, opacity=0.16, stroke=col, sw=2))
        b.append(T(1138, yy + 36, n, size=20, weight=800, fill=col, anchor="middle", family=FONT_LATIN))
        b.append(T(1170, yy + 37, title, size=24, weight=800, fill="#f4f7ff"))
        para, _ = paragraph(1124, yy + 64, desc, size=18.5, max_width=382, fill="#b9c9e4", lh=24)
        b.append(para)
        yy += 108

    return wrap_plate(defs, "".join(b),
                      "核心图解 02：同一套 HUD，穿过六道约束",
                      "左侧面板并排展示手机、超宽屏与电视三块屏幕：四角锚点、安全区虚线与清晰的焦点按钮；下方是 D-pad 焦点路径与游戏、暂停、设置三层界面栈。右侧列出六道约束：锚点布局、缩放策略、安全区、焦点导航、界面栈与事件驱动。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-ui-ux-plate.svg"
    out.write_text(plate_ui(), encoding="utf-8")
    print(out)
