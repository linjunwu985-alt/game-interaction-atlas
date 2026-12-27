from common import *
from plate_common import *


def plate_designer():
    accent = "#8ba5ff"
    defs, p = plate_shell(
        "CORE PLATE · 01 / RULES & INTENT",
        "一条规则，走完四站才算成立",
        "从玩家意图出发，把「想法」写成可观察、可复现、可验收的闭环。",
        1, accent,
        footer="原创图解 · 对应旧版 Atlas：玩家意图 / 规则与代价 / 评估与验证",
        right_footer="GAME DESIGNER · 游戏系统设计",
    )
    b = [p]

    # central hub
    hx, hy = 800, 558
    b.append(circle(hx, hy, 190, fill="url(#pglowA)", opacity=0.9))
    b.append(circle(hx, hy, 150, stroke=accent, sw=2, opacity=0.35, extra='stroke-dasharray="3 12"'))
    b.append(circle(hx, hy, 134, fill="#0c1c3c", stroke=accent, sw=3.5))
    b.append(circle(hx, hy, 134, stroke="#cfe0ff", sw=1.5, opacity=0.35))
    # door icon
    b.append(path("M772 576 L772 522 A28 28 0 0 1 828 522 L828 576 Z", fill=accent, opacity=0.92))
    b.append(path("M786 576 L786 530 A14 14 0 0 1 814 530 L814 576 Z", fill="#0c1c3c"))
    b.append(circle(800, 550, 5, fill="#ffe7a8"))
    b.append(T(800, 618, "可验证的规则", size=27, weight=800, fill="#f4f7ff", anchor="middle"))
    b.append(T(800, 648, "INTENT → RULE → STATE → EVIDENCE", size=13.5, weight=700, fill=accent, anchor="middle", family=FONT_LATIN, ls=0.8))
    b.append(T(800, 676, "意图 · 规则 · 状态 · 证据", size=19, weight=600, fill="#9fb2d4", anchor="middle"))

    # orbit arrows
    b.append(arrow(486, 300, 1114, 300, color="#7f9bff", sw=4, bend=-46, opacity=0.55, head=12))
    b.append(arrow(1332, 448, 1332, 700, color="#7f9bff", sw=4, bend=-46, opacity=0.55, head=12))
    b.append(arrow(1114, 818, 486, 818, color="#7f9bff", sw=4, bend=-46, opacity=0.55, head=12))
    b.append(arrow(286, 700, 286, 448, color="#7f9bff", sw=4, bend=-46, opacity=0.55, head=12))

    cards = [
        (88, 232, "01", "意图", "INTENT", "玩家此刻想完成什么？", "写出目标、代价与风险；先问「他在权衡什么」，再问「界面放什么」。", "#8ba5ff"),
        (1122, 232, "02", "规则", "RULE", "什么可做、需要什么、改变什么？", "每条规则写清前置条件、代价、影响范围、例外与不可逆点。", "#38bdf8"),
        (1122, 714, "03", "状态", "STATE", "合法转换与权威来源是什么？", "把收到、处理中、失败、未知与完成分开；异常也要有去处。", "#ffd166"),
        (88, 714, "04", "证据", "EVIDENCE", "我们怎么知道它真的成立？", "每条规则配正常与异常场景；记录任务、分母、错误与恢复路径。", "#5eead4"),
    ]
    for (x, y, n, title, en, q, desc, col) in cards:
        b.append(card(x, y, 390, 208, stroke=col, fill="#0b1830", opacity=0.94, glow=True))
        b.append(circle(x + 50, y + 50, 27, fill=col, opacity=0.15, stroke=col, sw=2))
        b.append(T(x + 50, y + 59, n, size=23, weight=800, fill=col, anchor="middle", family=FONT_LATIN))
        b.append(T(x + 90, y + 50, title, size=31, weight=800, fill="#f4f7ff"))
        b.append(T(x + 90 + len(title) * 31 + 12, y + 50, en, size=17, weight=700, fill=col, family=FONT_LATIN, ls=2.2, opacity=0.85))
        b.append(T(x + 28, y + 100, q, size=23, weight=700, fill=col))
        para, _ = paragraph(x + 28, y + 138, desc, size=21, max_width=334, fill="#c7d5ee", weight=500, lh=30)
        b.append(para)

    return wrap_plate(defs, "".join(b),
                      "核心图解 01：一条规则，走完四站才算成立",
                      "四张卡片按顺时针围绕中央的「可验证的规则」闭环排列：01 意图写出目标、代价与风险；02 规则写清前置条件、代价、影响范围与例外；03 状态分开收到、处理中、失败、未知与完成；04 证据用正常与异常场景、任务与分母验收。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/game-designer-plate.svg"
    out.write_text(plate_designer(), encoding="utf-8")
    print(out)
