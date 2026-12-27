from common import *
from plate_common import *


def node_card(x, y, w, h, title, kind, col, fill="#0c1a38", rx=18, title_size=23):
    out = rect(x, y, w, h, rx=rx, fill=fill, stroke=col, sw=2.2, opacity=0.96)
    out += path(f"M{x+rx} {y+2} H{x+w-rx}", stroke="#ffffff", sw=1.5, opacity=0.14)
    out += rect(x, y, 6, h, rx=3, fill=col, opacity=0.9)
    out += T(x + 24, y + 36, title, size=title_size, weight=800, fill="#f4f7ff", family=FONT_MONO)
    out += T(x + w - 18, y + 35, kind, size=16, weight=800, fill=col, anchor="end", family=FONT_LATIN, ls=1.8)
    out += line(x + 18, y + 50, x + w - 18, y + 50, stroke=col, sw=1.2, opacity=0.22)
    return out


def plate_dialogue():
    accent = "#c084fc"
    defs, p = plate_shell(
        "CORE PLATE · 06 / DIALOGUE & BRANCHING",
        "一张对话图，四种节点，三类检查",
        "把对话当作有契约的流程图：节点负责推进，条件负责把门，变量负责记忆。",
        6, accent,
        footer="原创图解 · 对应旧版 Atlas：状态与异常 / 规则与代价 / 界面与信息层级",
        right_footer="DIALOGUE SYSTEMS · 对话与分支叙事",
    )
    b = [p]

    # ---------------- graph card ----------------
    b.append(card(64, 232, 976, 654, stroke="#c084fc", fill="#071326", rx=28, opacity=0.92))
    b.append(rect(82, 250, 940, 618, rx=20, fill="url(#dots)", opacity=0.45))
    b.append(T(98, 280, "DIALOGUE GRAPH / 对话图", size=20, weight=800, fill="#d8b4fe", family=FONT_LATIN, ls=2.2))

    # start pill
    b.append(pill(98, 318, 86, 42, "start", color="#c084fc", size=21, fill="#1a1240", weight=800))
    b.append(arrow(188, 339, 224, 339, color="#c084fc", sw=3.2, head=10))

    # guard_intro
    b.append(node_card(232, 286, 326, 132, "guard_intro", "LINE", "#c084fc"))
    b.append(T(256, 366, "speaker", size=17, weight=600, fill="#9fb2d4"))
    b.append(pill(336, 346, 96, 30, "Guard", color="#8fb7ff", size=18, fill="#12224a", weight=700))
    b.append(T(256, 400, "line = DLG_GUARD_001", size=20, weight=700, fill="#e9d5ff", family=FONT_MONO))
    # arrow down to choices
    b.append(line(394, 420, 394, 444, stroke="#c084fc", sw=3, opacity=0.8))
    b.append(path("M394 450 l-7 -12 h14 Z", fill="#c084fc"))

    # choice A
    b.append(node_card(232, 458, 340, 92, "DLG_OPT_BRIBE", "CHOICE", "#38bdf8"))
    b.append(pill(252, 506, 138, 32, "if gold ≥ 50", color="#5eead4", size=18, fill="#0b2540", weight=700))
    b.append(pill(402, 506, 152, 32, "set gold − 50", color="#ffd166", size=18, fill="#2a2410", weight=700))
    # choice B
    b.append(node_card(232, 562, 340, 62, "DLG_OPT_LEAVE", "CHOICE", "#8fb7ff", title_size=21))

    # bribe node
    b.append(node_card(640, 286, 334, 168, "bribe", "LINE", "#ffd166"))
    b.append(T(664, 368, "line = DLG_GUARD_BRIBED", size=20, weight=700, fill="#fff3d1", family=FONT_MONO))
    b.append(pill(662, 390, 196, 34, "set gate_open = true", color="#5eead4", size=18, fill="#0b2540", weight=700))
    b.append(T(664, 444, "next → end", size=18, weight=600, fill="#9fb2d4", family=FONT_MONO))

    # end node
    b.append(rect(812, 528, 142, 58, rx=18, fill="#103b36", stroke="#5eead4", sw=2.6))
    b.append(T(883, 565, "end", size=25, weight=800, fill="#d7fff9", anchor="middle", family=FONT_MONO))

    # edges: choiceA -> bribe, choiceB -> end, bribe -> end
    b.append(arrow(574, 500, 638, 434, color="#38bdf8", sw=3.4, bend=-28, head=11))
    b.append(arrow(574, 592, 740, 592, color="#8fb7ff", sw=3.2, bend=34, head=11))
    b.append(arrow(898, 456, 888, 526, color="#ffd166", sw=3.4, bend=26, head=11))

    # dead-end counterexample card
    b.append(rect(640, 676, 334, 142, rx=18, fill="#1c0f1f", stroke="#ff6b7a", sw=2.2, extra='stroke-dasharray="8 6"'))
    b.append(circle(676, 712, 18, fill="#ff6b7a", opacity=0.2, stroke="#ff6b7a", sw=2.2))
    b.append(path("M668 704 L684 720 M684 704 L668 720", stroke="#ff6b7a", sw=3.4))
    b.append(T(704, 720, "反例：没有出口的节点", size=22, weight=800, fill="#ffd7db"))
    b.append(T(664, 758, "无 next · 无 choices · 无 end", size=19, weight=600, fill="#f3b6bf"))
    b.append(T(664, 792, "validator 报错：死路 / 不可达", size=18.5, weight=700, fill="#ff8a96"))

    # four node types legend (bottom-left)
    b.append(T(98, 674, "每个节点只做四件事之一", size=22, weight=800, fill="#f1e7ff"))
    legend = [("line", "说一句台词", "#c084fc"), ("choices", "给一组选择", "#38bdf8"), ("command", "执行副作用", "#ffd166"), ("end / jump", "结束或跳转", "#5eead4")]
    for i, (k, lab, col) in enumerate(legend):
        x = 98 + (i % 2) * 250
        y = 696 + (i // 2) * 66
        b.append(rect(x, y, 232, 52, rx=14, fill="#0c1a38", stroke=col, sw=1.8, opacity=0.95))
        b.append(circle(x + 22, y + 26, 6, fill=col))
        b.append(T(x + 40, y + 25, k, size=19, weight=800, fill=col, family=FONT_MONO))
        b.append(T(x + 40, y + 45, lab, size=16.5, weight=500, fill="#b9c9e4"))

    # ---------------- right column ----------------
    # variables
    b.append(card(1064, 232, 456, 196, stroke="#ffd166", fill="#071326", rx=24, opacity=0.92))
    b.append(T(1094, 272, "变量表 / STATE", size=22, weight=800, fill="#ffe7a8", family=FONT_LATIN, ls=1.2))
    b.append(T(1490, 272, "唯一真相", size=17, weight=700, fill="#ffd166", anchor="end"))
    for i, (name, val) in enumerate([("gold", "60 → 10"), ("gate_open", "false → true")]):
        yy = 310 + i * 44
        b.append(T(1094, yy, name, size=21, weight=700, fill="#dbe6ff", family=FONT_MONO))
        b.append(T(1490, yy, val, size=21, weight=800, fill="#ffd166", anchor="end", family=FONT_MONO))
        if i == 0:
            b.append(line(1094, yy + 15, 1490, yy + 15, stroke="#8fb7ff", sw=1, opacity=0.14))
    b.append(T(1094, 410, "与 UI 解耦，随存档持久化；重访不重复扣费。", size=17.5, weight=500, fill="#9fb2d4"))

    # string table
    b.append(card(1064, 446, 456, 196, stroke="#38bdf8", fill="#071326", rx=24, opacity=0.92))
    b.append(T(1094, 486, "文本表 / STRING TABLE", size=22, weight=800, fill="#9fe3ff", family=FONT_LATIN, ls=1.0))
    for i, (key, txt) in enumerate([("DLG_GUARD_001", "守卫：你不能通过。"), ("DLG_OPT_BRIBE", "给他 50 金币。")]):
        yy = 524 + i * 44
        b.append(T(1094, yy, key, size=17.5, weight=700, fill="#7dd3fc", family=FONT_MONO))
        b.append(T(1490, yy, txt, size=19, weight=600, fill="#eaf4ff", anchor="end"))
        if i == 0:
            b.append(line(1094, yy + 15, 1490, yy + 15, stroke="#8fb7ff", sw=1, opacity=0.14))
    b.append(T(1094, 624, "图里只存 line ID；本地化从第一天开始。", size=17.5, weight=500, fill="#9fb2d4"))

    # checks
    b.append(card(1064, 660, 456, 226, stroke="#5eead4", fill="#071326", rx=24, opacity=0.92))
    b.append(T(1094, 700, "三类检查 · 走遍每条分支", size=22, weight=800, fill="#eafffb"))
    checks = [("出口", "每节点都有 next / choices / end"), ("可达", "每个分支都能到 end，没有死路"), ("幂等", "副作用写在转移上，重访不重复")]
    for i, (tag, desc) in enumerate(checks):
        yy = 738 + i * 40
        b.append(circle(1106, yy - 6, 11, fill="#5eead4", opacity=0.92))
        b.append(path(f"M1101 {yy-6} l4 4 l7 -8", stroke="#06231f", sw=2.6))
        b.append(T(1128, yy, tag, size=20, weight=800, fill="#7ff3e2"))
        b.append(T(1178, yy, desc, size=18.5, weight=500, fill="#c2d2e9"))
    b.append(T(1094, 864, "先枚举路径，再把对话接进游戏循环。", size=17.5, weight=600, fill="#ffe7c9", opacity=0.9))

    return wrap_plate(defs, "".join(b),
                      "核心图解 06：一张对话图，四种节点，三类检查",
                      "左侧对话图从 start 到 guard_intro 台词节点，分出两条选择：满足 if gold ≥ 50 并扣除 50 金币的贿赂选择通向 bribe 节点，设置 gate_open = true 后到达 end；离开选择直接通向 end。虚线红框展示没有出口的节点反例。左下是 line、choices、command、end/jump 四种节点图例，右侧是变量表、文本表与出口、可达、幂等三类检查。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/dialogue-systems-plate.svg"
    out.write_text(plate_dialogue(), encoding="utf-8")
    print(out)
