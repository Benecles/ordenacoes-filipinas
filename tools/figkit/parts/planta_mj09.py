"""A rosa de marear aponta do caso ao sistema. Dois rumos chegam ao mesmo polo,
enquanto o traço antigo segue aberto. Focar um porto destaca seu rumo e abre a passagem.

Params: portrait (bool) recompõe em pé; variant (1, 2, 3) ensaia a geometria
dos rumos. A lição usa a variante 1, com a rosa entre duas rotas curvas.
"""
from math import cos, pi, sin

from . import svg as S


def build(params):
    portrait = params.get("portrait", False)
    variant = params.get("variant", 1)
    if portrait:
        width, height = 350, 306
        cx, cy, radius = 175, 154, 69
        case, system = (175, 49), (175, 266)
        marks = [(44, 175), (306, 175)]
        routes = [
            "M175 49 C110 55 62 106 44 175 S73 249 175 266",
            "M175 49 C240 55 288 106 306 175 S277 249 175 266",
        ]
        trace = "M175 49 C142 102 146 220 175 299"
    else:
        width, height = 1024, 332
        cx, cy, radius = 512, 161, 106
        case, system = (122, 167), (902, 167)
        marks = [(348, 52), (676, 269)]
        routes = {
            1: [
                "M122 167 C190 154 222 52 348 52 S505 51 612 90 S820 157 902 167",
                "M122 167 C208 177 300 253 410 265 S570 269 676 269 S835 215 902 167",
            ],
            2: ["M122 167 L348 52 H680 L902 167", "M122 167 L344 269 H676 L902 167"],
            3: ["M122 167 Q248 21 348 52 Q648 54 902 167", "M122 167 Q412 320 676 269 Q800 252 902 167"],
        }[variant]
        trace = "M122 167 C265 187 382 221 512 228 S785 228 963 222"
    out = []
    for scale in (1, .76):
        out.append(S.circle(cx, cy, radius * scale, fill="none", stroke=S.GRID, stroke_width=.75))
    for index in range(32):
        angle = index * pi / 16
        inner = radius - (9 if index % 4 == 0 else 4)
        out.append(S.line(cx + inner*cos(angle), cy + inner*sin(angle),
                          cx + radius*cos(angle), cy + radius*sin(angle),
                          stroke=S.MUTED, stroke_width=.65))
    for index in range(8):
        angle = index * pi / 4
        length = radius * (.66 if index % 2 == 0 else .51)
        tip = (cx + length*cos(angle), cy + length*sin(angle))
        edge = (cx + 7*cos(angle + pi/2), cy + 7*sin(angle + pi/2))
        out.append(S.path(f"M{cx} {cy} L{tip[0]:.2f} {tip[1]:.2f} L{edge[0]:.2f} {edge[1]:.2f}Z",
                          fill=S.GRID, stroke=S.MUTED, stroke_width=.55))
    bearing = pi/2 if portrait else 0
    tx, ty = cx + radius*.73*cos(bearing), cy + radius*.73*sin(bearing)
    bx, by = cx - radius*.53*cos(bearing), cy - radius*.53*sin(bearing)
    out.append(S.line(bx, by, tx, ty, stroke=S.INK, stroke_width=2))
    out.append(S.path(f"M{tx} {ty} l{(-11 if not portrait else -5)} {(-5 if not portrait else -11)} "
                      f"l{(0 if not portrait else 10)} {(10 if not portrait else 0)}Z", fill=S.INK))
    out.append(S.circle(cx, cy, 4.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))

    out.append(S.path(trace, fill="none", stroke=S.INK2, stroke_width=1.2, stroke_dasharray="3 5"))
    for path, (x, y), key, label, target in zip(
        routes, marks, ("critica", "proposta"), ("Crítica", "Proposta"), ("c2", "c3")
    ):
        out.append(f'<a href="#{target}" tabindex="0" data-thread="{key}" aria-label="{label} da ordem jurídica">')
        out.append(S.path(path, fill="none", stroke=S.INK, stroke_width=1.55, data_fio=key))
        out.append(S.circle(x, y, 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.4, data_fio=key))
        out.append(S.circle(x, y, 23, fill="transparent", stroke="none"))
        out.append(S.text(x, y - 16, label, size=15 if portrait else 17, family=S.SANS,
                          anchor="middle", weight=650))
        out.append("</a>")
    for (x, y), word, offset in ((case, "CASO", -17), (system, "SISTEMA", 28 if not portrait else 22)):
        out.append(S.circle(x, y, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
        out.append(S.text(x, y+offset, word, size=17, family=S.SANS, anchor="middle", weight=700,
                          letter_spacing=".09em"))
    if not portrait:
        out.append(S.text(944, 249, "o caso permanece", size=16, family=S.SERIF, anchor="end",
                          font_style="italic"))
        for x, label in ((125, "séc. XVI"), (512, "séc. XVII"), (900, "séc. XVIII")):
            out.append(S.line(x, 301, x, 307, stroke=S.MUTED, stroke_width=.8))
            out.append(S.text(x, 324, label, size=13, fill=S.INK2, anchor="middle"))
    return S.svg(width, height, "Rosa entre caso e sistema, com rumos de crítica e proposta", out), []
