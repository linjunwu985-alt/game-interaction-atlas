from common import *
from plate_common import *

S, Z, CX, SY = 50.0, 46.0, math.cos(math.radians(30)), 0.5
OX, OY = 438.0, 496.0


def P(x, y, z=0.0):
    return (OX + (x - y) * S * CX, OY + (x + y) * S * SY - z * Z)


def pts(ps):
    return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in ps)


def ibox(x0, y0, x1, y1, z0, z1, top="#5b74aa", left="#33487e", right="#22325b", edge="#b9d4ff"):
    a, b_, c, d = P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)
    d0, c0, b0 = P(x0, y1, z0), P(x1, y1, z0), P(x1, y0, z0)
    out = ""
    # underside
    apex = P((x0 + x1) / 2, (y0 + y1) / 2, z0 - (0.7 + min(1.5, (z1 - z0) * 0.42)))
    out += path(f"M{pts([d, c, apex])} Z", fill="#0a1930")
    out += path(f"M{pts([c, b_, apex])} Z", fill="#071224")
    out += path(f"M{pts([d, c, c0, d0])} Z", fill=left)
    out += path(f"M{pts([c, b_, b0, c0])} Z", fill=right)
    out += path(f"M{pts([a, b_, c, d])} Z", fill=top)
    out += path(f"M{pts([a, b_, c, d])} Z M{pts([c, d, d0])} M{pts([c, b_, b0])}", stroke=edge, sw=1.8, opacity=0.6)
    out += line(a[0] + 4, a[1] + 3, b_[0] - 10, b_[1] + 1, stroke="#ffffff", sw=2, opacity=0.32)
    return out


def plate_level():
    accent = "#5eead4"
    defs, p = plate_shell(
        "CORE PLATE · 04 / LEVEL & SPACE",
        "白盒先回答：到得了、走得顺、有起伏",
        "先用无贴图几何体验证度量、关键路径与节奏；改布局最便宜的时候，别急着做美术。",
        4, accent,
        footer="原创图解 · 对应旧版 Atlas：镜头与空间 / 学习与引导 / 评估与验证",
        right_footer="LEVEL DESIGN · 关卡与空间设计",
    )
    b = [p]

    # ---------------- diorama card ----------------
    b.append(card(64, 232, 896, 654, stroke="#5eead4", fill="#071529", rx=28, opacity=0.9))
    b.append(T(98, 278, "白盒 / BLOCKOUT", size=23, weight=800, fill="#7ff3e2", family=FONT_LATIN, ls=2.2))
    b.append(T(98, 310, "无贴图几何体 · 先验证动线、视线与可达性", size=20, weight=500, fill="#9fb2d4"))
    # legend chips
    for i, (lab, col) in enumerate([("起点", "#5eead4"), ("关键路径", "#ffd166"), ("门", "#ff9a7a"), ("终点", "#ffe7a8")]):
        lx = 700 + i * 0  # legend placed vertically under title? Skip crowded top-right watermark
    # boxes
    boxes = [
        # back towers
        dict(x0=0.7, y0=1.2, x1=1.5, y1=2.0, z0=0, z1=2.8, top="#3c568c", left="#223761", right="#172849"),
        dict(x0=2.5, y0=0.8, x1=3.3, y1=1.6, z0=0, z1=3.8, top="#3f5c94", left="#243b68", right="#182b4e"),
        dict(x0=3.9, y0=0.2, x1=4.7, y1=1.0, z0=0, z1=2.4, top="#365184", left="#20345c", right="#162645"),
        # main platforms
        dict(x0=0.0, y0=4.5, x1=1.6, y1=6.3, z0=0, z1=1.0, top="#5d78b0", left="#30477d", right="#20325a"),
        dict(x0=2.8, y0=3.6, x1=4.4, y1=5.2, z0=0, z1=2.0, top="#6481bc", left="#344c86", right="#233663"),
        dict(x0=5.4, y0=2.0, x1=7.0, y1=3.6, z0=0, z1=3.0, top="#6b89c6", left="#38528f", right="#253a6b"),
        dict(x0=8.0, y0=0.4, x1=9.6, y1=2.0, z0=0, z1=3.6, top="#7392d2", left="#3c5896", right="#283e72"),
        # optional side platform
        dict(x0=5.4, y0=4.4, x1=6.8, y1=5.8, z0=0, z1=1.6, top="#50709f", left="#2c4574", right="#1e3256"),
        # steps & crates
        dict(x0=1.6, y0=4.4, x1=2.2, y1=5.1, z0=0, z1=0.5, top="#50699c", left="#2c416f", right="#1e3054"),
        dict(x0=1.9, y0=3.9, x1=2.5, y1=4.6, z0=0, z1=1.15, top="#5772a8", left="#30477a", right="#20345b"),
        dict(x0=0.2, y0=4.75, x1=0.68, y1=5.23, z0=1.0, z1=1.36, top="#7c98ce", left="#425d96", right="#2d4476"),
        dict(x0=5.65, y0=2.2, x1=6.1, y1=2.65, z0=3.0, z1=3.3, top="#8aa6d8", left="#48639c", right="#314a7c"),
        # gate posts & lintel
        dict(x0=8.25, y0=0.65, x1=8.6, y1=1.0, z0=3.6, z1=5.25, top="#8faee4", left="#4a66a3", right="#324b80"),
        dict(x0=9.0, y0=0.65, x1=9.35, y1=1.0, z0=3.6, z1=5.25, top="#8faee4", left="#4a66a3", right="#324b80"),
        dict(x0=8.25, y0=0.65, x1=9.35, y1=1.0, z0=5.25, z1=5.62, top="#9dbaea", left="#506dab", right="#365087"),
    ]
    boxes.sort(key=lambda q: q["x0"] + q["y0"] + q["x1"] + q["y1"])
    level = []
    for q in boxes:
        level.append(ibox(**q))
    # portal
    p1, p2 = P(8.58, 0.82, 3.62), P(9.02, 0.82, 3.62)
    t1, t2 = P(8.58, 0.82, 5.18), P(9.02, 0.82, 5.18)
    portal = f"M{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} L{t2[0]:.1f} {t2[1]:.1f} Q{(t1[0]+t2[0])/2:.1f} {min(t1[1],t2[1])-24:.1f} {t1[0]:.1f} {t1[1]:.1f} Z"
    level.append(path(portal, fill="url(#psun)", opacity=0.95, extra='filter="url(#glow-sm)"') + path(portal, stroke="#fff6d6", sw=2.5))
    level.append(star4((p1[0] + p2[0]) / 2 + 18, (p1[1] + p2[1]) / 2 - 14, 12, fill="#fffdf0"))
    # optional gem
    gx, gy = P(6.1, 5.1, 2.8)
    level.append(path(f"M{gx} {gy-28} L{gx+20} {gy-5} L{gx} {gy+26} L{gx-20} {gy-5} Z", fill="#ffd166", stroke="#fff6da", sw=2.5, extra='filter="url(#glow-sm)"'))
    level.append(circle(gx, gy, 38, stroke="#ffd166", sw=2, opacity=0.4, extra='stroke-dasharray="2 8"'))
    # start flag
    fx, fy = P(0.55, 5.2, 1.0)
    level.append(ellipse(fx, fy, 34, 14, fill="#5eead4", opacity=0.2) + ellipse(fx, fy, 34, 14, stroke="#7ff3e2", sw=2.5, opacity=0.9))
    level.append(path(f"M{fx} {fy} V{fy-64}", stroke="#b9fff3", sw=3.5))
    level.append(path(f"M{fx} {fy-64} L{fx+38} {fy-52} L{fx} {fy-40} Z", fill="#5eead4"))
    b.append(g("".join(level), extra='filter="url(#shadow)"'))

    # path
    pa = []
    n1, n2, n3, n4 = P(0.9, 5.4, 1.0), P(3.6, 4.4, 2.0), P(6.2, 2.8, 3.0), P(8.8, 1.2, 3.6)
    def arc(a, bb, lift, col="#fff0b8", sw=4):
        cx, cy = (a[0] + bb[0]) / 2, min(a[1], bb[1]) - lift
        return path(f"M{a[0]:.1f} {a[1]:.1f} Q{cx:.1f} {cy:.1f} {bb[0]:.1f} {bb[1]:.1f}", stroke=col, sw=sw, dash="3 10")
    for (a, bb, lift) in [(n1, n2, 64), (n2, n3, 78), (n3, n4, 68)]:
        pa.append(arc(a, bb, lift, "#ffd166", 10).replace('stroke-dasharray="3 10"', 'stroke-opacity=".22"'))
        pa.append(arc(a, bb, lift))
    # side path
    sa, sb = P(6.2, 3.3, 3.0), P(6.1, 5.2, 2.2)
    pa.append(path(f"M{sa[0]:.1f} {sa[1]:.1f} Q{(sa[0]+sb[0])/2-48:.1f} {(sa[1]+sb[1])/2-26:.1f} {sb[0]:.1f} {sb[1]:.1f}", stroke="#5eead4", sw=3.2, opacity=0.8, dash="2 9"))
    for (nx, ny) in [n1, n2, n3, n4]:
        pa.append(ellipse(nx, ny, 24, 10, fill="#ffe7a8", opacity=0.35, extra='filter="url(#glow-sm)"'))
        pa.append(circle(nx, ny, 9, fill="#fff6d6", stroke="#ffb23e", sw=3.2))
    # gate key badge
    kx, ky = 746, 520
    pa.append(circle(kx, ky, 19, fill="#071529", stroke="#ffd166", sw=2.5))
    pa.append(circle(kx - 6, ky, 6, fill="none", stroke="#ffd166", sw=3) + rect(kx - 1, ky - 2.5, 14, 5, rx=2.5, fill="#ffd166") + rect(kx + 8, ky + 2, 3.5, 7, rx=1.5, fill="#ffd166"))
    b.append(g("".join(pa)))

    # floating labels
    def tag(cx, cy, text, col, size=19, w=None, anchor="middle"):
        ww = w or int(sum(0.56 if ord(ch) < 256 else 1.0 for ch in text) * size + 30)
        x = cx - ww / 2 if anchor == "middle" else cx
        out = rect(x, cy - 20, ww, 40, rx=20, fill="#061426", stroke=col, sw=1.8, opacity=0.95)
        out += T(x + ww / 2, cy + size * 0.35, text, size=size, weight=700, fill=col, anchor="middle")
        return out
    b.append(tag(n1[0] + 120, n1[1] - 112, "0.7× 安全跳距", "#7ff3e2", 20))
    b.append(tag(n3[0] + 64, n3[1] - 138, "0.95× 极限跳", "#ffd166", 20))
    b.append(tag(612, 806, "可选支路 · 奖励", "#8fd8ff", 19))
    # small metric ticks
    for (tx, ty) in [((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2 + 26), ((n2[0] + n3[0]) / 2, (n2[1] + n3[1]) / 2 + 26), ((n3[0] + n4[0]) / 2, (n3[1] + n4[1]) / 2 + 26)]:
        b.append(line(tx - 13, ty, tx + 13, ty, stroke="#cfe6ff", sw=2.2, opacity=0.65))
        b.append(line(tx - 13, ty - 6, tx - 13, ty + 6, stroke="#cfe6ff", sw=2.2, opacity=0.65) + line(tx + 13, ty - 6, tx + 13, ty + 6, stroke="#cfe6ff", sw=2.2, opacity=0.65))

    # ---------------- right card A: pacing ----------------
    b.append(card(984, 232, 536, 198, stroke="#5eead4", fill="#071529", rx=24, opacity=0.92))
    b.append(T(1012, 270, "节奏曲线", size=24, weight=800, fill="#eafffb"))
    b.append(T(1492, 270, "张力 × 休息", size=18, weight=600, fill="#7ff3e2", anchor="end"))
    ppts = [(1016, 390), (1078, 358), (1140, 378), (1202, 336), (1266, 366), (1328, 322), (1392, 356), (1452, 302), (1490, 336)]
    b.append(path(f"M{ppts[0][0]} 398 L" + " L".join(f"{x} {y}" for x, y in ppts) + " L1490 398 Z", fill="url(#pbar)", opacity=0.12))
    b.append(path("M" + " L".join(f"{x} {y}" for x, y in ppts), stroke="url(#pbar)", sw=4))
    for i, (x, y) in enumerate(ppts):
        col = "#ffd166" if i in (1, 3, 5, 7) else "#5eead4"
        if i in (1, 3, 5, 7):
            b.append(circle(x, y, 7, fill=col, stroke="#071529", sw=2.5))
    for x, lab in [(1078, "教"), (1202, "练"), (1328, "变"), (1452, "考")]:
        b.append(T(x, 418, lab, size=18, weight=700, fill="#cfe6f7", anchor="middle", opacity=0.86))

    # ---------------- right card B: critical path ----------------
    b.append(card(984, 446, 536, 192, stroke="#ffd166", fill="#071529", rx=24, opacity=0.92))
    b.append(T(1012, 484, "关键路径与门", size=24, weight=800, fill="#fff7e0"))
    b.append(T(1492, 484, "可达性检查", size=18, weight=600, fill="#ffd166", anchor="end"))
    nodes = [("入口", 1012, 512, 74), ("大厅", 1108, 512, 74), ("二段跳门", 1202, 512, 112), ("终点", 1334, 512, 74)]
    for i, (lab, x, y, w) in enumerate(nodes):
        col = "#ffd166" if lab == "二段跳门" else "#8fb7ff"
        b.append(rect(x, y, w, 36, rx=12, fill="#10244e", stroke=col, sw=2))
        b.append(T(x + w / 2, y + 24, lab, size=18, weight=700, fill="#eef4ff", anchor="middle"))
        if i < 3:
            nx = nodes[i + 1][1]
            b.append(arrow(x + w + 2, y + 18, nx - 3, y + 18, color="#8fb7ff", sw=2.8, head=8))
    b.append(rect(1108, 590, 138, 34, rx=12, fill="#10244e", stroke="#5eead4", sw=2))
    b.append(T(1177, 613, "侧室 · 得二段跳", size=17, weight=700, fill="#c9fff7", anchor="middle"))
    b.append(arrow(1140, 588, 1140, 554, color="#5eead4", sw=2.8, head=8, bend=-18))
    b.append(arrow(1246, 590, 1258, 554, color="#5eead4", sw=2.8, head=8, bend=-14))
    b.append(T(1358, 594, "✓ 目标可达", size=19, weight=700, fill="#5eead4"))
    b.append(T(1358, 622, "✓ 不存在软锁", size=19, weight=700, fill="#5eead4"))

    # ---------------- right card C: metrics ----------------
    b.append(card(984, 654, 536, 232, stroke="#8fb7ff", fill="#071529", rx=24, opacity=0.92))
    b.append(T(1012, 692, "用角色度量，不拍脑袋", size=24, weight=800, fill="#eef4ff"))
    b.append(T(1490, 692, ">1.0× 跳不到", size=19, weight=700, fill="#ff9a7a", anchor="end"))
    b.append(T(1012, 730, "最大跳高 = 初速² ÷ (2 × 重力)", size=20, weight=600, fill="#c7d5ee", family=FONT_LATIN))
    b.append(T(1012, 760, "最大跳距 = 跑速 × 滞空    舒适跳距 = 最大跳距 × 0.7", size=20, weight=600, fill="#c7d5ee"))
    # ruler bar
    bx, by, bw = 1014, 790, 476
    b.append(rect(bx, by, bw * 0.7, 16, rx=8, fill="#5eead4"))
    b.append(rect(bx + bw * 0.7, by, bw * 0.25, 16, rx=0, fill="#ffd166"))
    b.append(rect(bx + bw * 0.95, by, bw * 0.05, 16, rx=0, fill="#ff7a59"))
    b.append(rect(bx + bw * 0.7, by, bw * 0.3, 16, rx=8, fill="none", stroke="#071529", sw=0))
    for k in [0, 0.7, 0.95, 1.0]:
        b.append(line(bx + bw * k, by - 6, bx + bw * k, by + 22, stroke="#eef4ff", sw=2, opacity=0.7))
    b.append(T(bx, by + 50, "0", size=18, weight=600, fill="#9fb2d4", family=FONT_LATIN))
    b.append(T(bx + bw * 0.35, by + 50, "必经 0.7×", size=19, weight=700, fill="#7ff3e2", anchor="middle"))
    b.append(T(bx + bw * 0.825, by + 50, "奖励 0.95×", size=19, weight=700, fill="#ffd166", anchor="middle"))

    return wrap_plate(defs, "".join(b),
                      "核心图解 04：白盒先回答到得了、走得顺、有起伏",
                      "左侧是等距白盒关卡：起点旗帜、三段金色关键路径跳跃、终点光门，以及通往奖励宝石的可选支路；标注了 0.7 倍安全跳距与 0.95 倍极限跳。右侧三张卡分别展示教学、练习、变化、考核的节奏曲线，入口到终点并验证无软锁的关键路径图，以及用角色实测数据推导跳高的度量尺。")

if __name__ == "__main__":
    from pathlib import Path
    out = Path(__file__).resolve().parents[2] / "assets/art/level-design-plate.svg"
    out.write_text(plate_level(), encoding="utf-8")
    print(out)
