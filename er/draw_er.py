# -*- coding: utf-8 -*-
# 生成 Chen 记号 E-R 图（SVG）。矩形=实体，椭圆=属性，菱形=联系；下划线=主码，双线=弱实体/标识性联系。
import math, sys

W, H = 2000, 1350
FONT = "PingFang SC, Heiti SC, STHeiti, Hiragino Sans GB, sans-serif"

ents = {
    "group":  ("课题组", 350, 170, False),
    "user":   ("用户", 350, 650, False),
    "res":    ("预约", 950, 650, False),
    "server": ("服务器", 1550, 200, False),
    "gpu":    ("GPU卡", 1550, 800, False),
    "model":  ("GPU型号", 1550, 1150, False),
    "usage":  ("使用记录", 950, 1130, True),
}
rels = {
    "belong": ("属于", 350, 400, False),
    "make":   ("发起", 650, 650, False),
    "at":     ("预约于", 1150, 330, False),
    "has":    ("配有", 1550, 500, False),
    "occupy": ("占用", 1250, 800, False),
    "gen":    ("产生", 950, 900, True),
    "ofmodel": ("属于型号", 1550, 980, False),
}
# (实体, 属性名, 是否主码, 绝对坐标)
attrs = [
    ("group", "组编号", True, (150, 110)), ("group", "组名", False, (350, 55)), ("group", "周配额(卡时)", False, (580, 110)),
    ("user", "用户编号", True, (140, 590)), ("user", "姓名", False, (140, 710)), ("user", "角色", False, (230, 790)), ("user", "联系方式", False, (470, 790)),
    ("res", "预约编号", True, (720, 530)), ("res", "开始时间", False, (830, 450)), ("res", "结束时间", False, (1000, 430)),
    ("res", "状态", False, (740, 760)), ("res", "创建时间", False, (810, 860)),
    ("server", "服务器编号", True, (1390, 80)), ("server", "主机名", False, (1620, 70)), ("server", "机房位置", False, (1770, 200)),
    ("gpu", "GPU编号", True, (1770, 710)), ("gpu", "卡序号", False, (1790, 800)), ("gpu", "状态", False, (1770, 890)),
    ("model", "型号编号", True, (1750, 1090)), ("model", "型号名称", False, (1770, 1180)), ("model", "显存(GB)", False, (1550, 1275)),
    ("usage", "实际开始时间", False, (700, 1170)), ("usage", "实际结束时间", False, (1200, 1170)), ("usage", "平均利用率(%)", False, (950, 1285)),
]
# (实体, 联系, 实体侧基数, 联系对端实体 -> 另一侧基数)
links = [
    ("group", "belong", "1"), ("user", "belong", "N"),
    ("user", "make", "1"), ("res", "make", "N"),
    ("res", "at", "N"), ("server", "at", "1"),
    ("server", "has", "1"), ("gpu", "has", "N"),
    ("res", "occupy", "M"), ("gpu", "occupy", "N"),
    ("res", "gen", "1"), ("usage", "gen", "1"),
    ("gpu", "ofmodel", "N"), ("model", "ofmodel", "1"),
]
# 用法：python draw_er.py 输出.svg [属性字号，默认16] [crop]。第三个参数存在时裁掉四周空白并去掉标题，供放进报告。
AF = float(sys.argv[2]) if len(sys.argv) > 2 else 16.0
K = AF / 16.0
CROP = len(sys.argv) > 3
EW, EH = 150 * K, 56 * K
DW, DH = 62 * K, 36 * K

def tw(s, size):
    return sum(size * (1.0 if ord(c) > 255 else 0.58) for c in s)

out = []
a = out.append
VX, VY, VW, VH = (60, 15, 1830, 1310) if CROP else (0, 0, W, H)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VX} {VY} {VW} {VH}" font-family="{FONT}">')
a(f'<rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" fill="#ffffff"/>')

def center(k):
    if k in ents: return ents[k][1], ents[k][2]
    return rels[k][1], rels[k][2]

# 线先画，图形后画并用白底覆盖线段内部
for e, k, _ in links:
    x1, y1 = center(e); x2, y2 = center(k)
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#333" stroke-width="2"/>')
for e, name, pk, (x, y) in attrs:
    ex, ey = center(e)
    a(f'<line x1="{ex}" y1="{ey}" x2="{x}" y2="{y}" stroke="#666" stroke-width="1.5"/>')

for e, (name, x, y, weak) in ents.items():
    a(f'<rect x="{x-EW/2}" y="{y-EH/2}" width="{EW}" height="{EH}" fill="#fff" stroke="#111" stroke-width="2.5"/>')
    if weak:
        a(f'<rect x="{x-EW/2+6}" y="{y-EH/2+6}" width="{EW-12}" height="{EH-12}" fill="none" stroke="#111" stroke-width="2"/>')
    a(f'<text x="{x}" y="{y+7*K:.1f}" font-size="{22*K:.1f}" font-weight="bold" text-anchor="middle">{name}</text>')

for k, (name, x, y, dbl) in rels.items():
    def dia(dw, dh, sw):
        return f'<polygon points="{x},{y-dh} {x+dw},{y} {x},{y+dh} {x-dw},{y}" fill="#fff" stroke="#111" stroke-width="{sw}"/>'
    a(dia(DW, DH, 2.5))
    if dbl: a(dia(DW-9, DH-6, 2))
    a(f'<text x="{x}" y="{y+6*K:.1f}" font-size="{17*K:.1f}" text-anchor="middle">{name}</text>')

for e, name, pk, (x, y) in attrs:
    rx = max(40 * K, tw(name, AF) / 2 + 16 * K); ry = 22 * K
    a(f'<ellipse cx="{x}" cy="{y}" rx="{rx:.0f}" ry="{ry:.1f}" fill="#fff" stroke="#444" stroke-width="1.8"/>')
    deco = ' text-decoration="underline"' if pk else ''
    a(f'<text x="{x}" y="{y+6*K:.1f}" font-size="{AF:.1f}" text-anchor="middle"{deco}>{name}</text>')

def clip_rect(c, o, hw, hh):
    dx, dy = o[0]-c[0], o[1]-c[1]; L = math.hypot(dx, dy); ux, uy = dx/L, dy/L
    t = min(hw/abs(ux) if ux else 1e9, hh/abs(uy) if uy else 1e9)
    return ux, uy, t
for e, k, card in links:
    c, o = center(e), center(k)
    ux, uy, t = clip_rect(c, o, EW/2, EH/2)
    d = t + 30
    px, py = -uy * 18, ux * 18
    a(f'<text x="{c[0]+ux*d+px:.0f}" y="{c[1]+uy*d+py+6:.0f}" font-size="{20*K:.1f}" font-weight="bold" fill="#c0392b" text-anchor="middle">{card}</text>')

if not CROP:
    a(f'<text x="{W/2}" y="40" font-size="26" font-weight="bold" text-anchor="middle">实验室 GPU 算力预约与使用管理 E-R 图</text>')
a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write("\n".join(out))
print("ok", sys.argv[1])
