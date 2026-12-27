#!/usr/bin/env python3
"""Regenerate all 14 original SVG illustrations (7 hero + 7 plates)."""
from pathlib import Path
from hero_designer import hero_designer
from hero_ui import hero_ui
from hero_feel import hero_feel
from hero_level import hero_level
from hero_combat import hero_combat
from hero_dialogue import hero_dialogue
from hero_prototype import hero_prototype
from plate_designer import plate_designer
from plate_ui import plate_ui
from plate_feel import plate_feel
from plate_level import plate_level
from plate_combat import plate_combat
from plate_dialogue import plate_dialogue
from plate_prototype import plate_prototype

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "assets" / "art"
ART.mkdir(parents=True, exist_ok=True)

FILES = {
    "game-designer-hero.svg": (hero_designer, "规则与意图：立在分岔路径尽头的规则之门"),
    "game-ui-ux-hero.svg": (hero_ui, "界面与焦点：三块屏幕共享同一套 HUD"),
    "game-feel-hero.svg": (hero_feel, "手感与反馈：100 毫秒内的多层冲击"),
    "level-design-hero.svg": (hero_level, "关卡与空间：白盒浮岛、关键路径与节奏曲线"),
    "act-combat-design-hero.svg": (hero_combat, "战斗与节奏：光刃与 Boss 巨刃相撞"),
    "dialogue-systems-hero.svg": (hero_dialogue, "对话与分支：从书页长出的对话节点树"),
    "prototype-fast-hero.svg": (hero_prototype, "原型与验证：纸板火箭飞向保留或砍掉的分岔"),
    "game-designer-plate.svg": (plate_designer, "核心图解 01：一条规则，走完四站才算成立"),
    "game-ui-ux-plate.svg": (plate_ui, "核心图解 02：同一套 HUD，穿过六道约束"),
    "game-feel-plate.svg": (plate_feel, "核心图解 03：100 毫秒里，反馈这样叠出来"),
    "level-design-plate.svg": (plate_level, "核心图解 04：白盒先回答到得了、走得顺、有起伏"),
    "act-combat-design-plate.svg": (plate_combat, "核心图解 05：看得懂、接得住、记得住"),
    "dialogue-systems-plate.svg": (plate_dialogue, "核心图解 06：一张对话图，四种节点，三类检查"),
    "prototype-fast-plate.svg": (plate_prototype, "核心图解 07：一个小时，转完一圈原型飞轮"),
}

for name, (fn, title) in FILES.items():
    svg = fn()
    (ART / name).write_text(svg, encoding="utf-8")
    print(f"wrote {name} ({len(svg)//1024} KB) — {title}")
