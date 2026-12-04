"""A rosa de marear aponta do caso ao sistema. Dois rumos chegam ao mesmo polo,
enquanto o traço antigo segue aberto. Focar um porto destaca seu rumo e abre a passagem.

Params: portrait (bool) recompõe em pé. No desktop, a carta é um leque (muitos
rumos finos do caso que não se fecham, dois rumos grossos ao sistema); a versão
em pé mantém a rosa entre dois rumos curvos.
"""
from math import cos, pi, sin

from . import svg as S


def _face(out, cx, cy, radius):
    for scale in (1, .76):
        out.append(S.circle(cx, cy, radius * scale, fill="none", stroke=S.GRID, stroke_width=.75))
    for index in range(32):
        angle = index * pi / 16
        inner = radius - (9 if index % 4 == 0 else 4)
        out.append(S.line(cx + inner*cos(angle), cy + inner*sin(angle),
                          cx + radius*cos(angle), cy + radius*sin(angle),
                          stroke=S.MUTED, stroke_width=.65))


def _needle(out, cx, cy, radius, deg, weight=2, ghost=False):
    a = deg * pi / 180
    tx, ty = cx + radius*cos(a), cy + radius*sin(a)
    if ghost:
        out.append(S.line(cx, cy, tx, ty, stroke=S.INK2, stroke_width=1.1, stroke_dasharray="3 3"))
        return
    out.append(S.line(cx - radius*.3*cos(a), cy - radius*.3*sin(a), tx, ty, stroke=S.INK, stroke_width=weight))
    hx, hy = 10*cos(a), 10*sin(a)
    out.append(S.path(f"M{tx:.1f} {ty:.1f} L{tx-hx-5*sin(a):.1f} {ty-hy+5*cos(a):.1f} "
                      f"L{tx-hx+5*sin(a):.1f} {ty-hy-5*cos(a):.1f}Z", fill=S.INK))


def _fan():
    """Leque: a carta aberta. Do caso saem muitos rumos finos que não se fecham
    (a prática segue as circunstâncias); dois rumos grossos, crítica e proposta,
    sobem juntos ao polo do sistema. A rosa fica no canto e mostra a agulha."""
    w, h = 1024, 332
    case, system = (84, 262), (930, 60)
    out = []
    _face(out, 150, 90, 62)
    _needle(out, 150, 90, 62, 180, ghost=True)
    _needle(out, 150, 90, 62, -12)
    out.append(S.circle(150, 90, 4, fill=S.PAPER, stroke=S.INK, stroke_width=1.4))
    for i in range(11):
        t = i / 10
        y = 150 + 170 * t
        out.append(S.path(f"M{case[0]} {case[1]} C300 {262 - 30*(1-t)} 620 {y:.0f} 986 {y + 4*(1-t):.0f}",
                          fill="none", stroke=S.MUTED, stroke_width=.6))
    out.append(S.text(988, 318, "o caso permanece", size=13, family=S.SERIF, anchor="end", font_style="italic"))
    routes = [("critica", "Crítica", "c2", "M84 262 C250 240 360 110 520 104 S800 70 930 60", (520, 104), S.CONC),
              ("proposta", "Proposta", "c3", "M84 262 C300 276 520 236 650 190 S870 100 930 60", (650, 190), S.DIF)]
    for key, label, target, d, (x, y), ink in routes:
        out.append(f'<a href="#{target}" tabindex="0" data-thread="{key}" aria-label="{label} da ordem jurídica">')
        out.append(S.path(d, fill="none", stroke=ink, stroke_width=2.2, data_fio=key))
        out.append(S.circle(x, y, 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.4, data_fio=key))
        out.append(S.circle(x, y, 23, fill="transparent", stroke="none"))
        if key == "proposta":
            out.append(S.line(x, y - 23, x, y - 7, stroke=S.INK2, stroke_width=.7))
        out.append(S.text(x, y - 14 if key == "critica" else y - 28, label, size=13, family=S.SANS,
                          anchor="middle", weight=650))
        out.append("</a>")
    for (x, y), word, dy, anc in ((case, "CASO", 24, "middle"), (system, "SISTEMA", -16, "end")):
        out.append(S.circle(x, y, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
        out.append(S.text(x + (14 if anc == "end" else 0), y + dy, word, size=13, family=S.SANS,
                          anchor=anc, weight=700, letter_spacing=".09em"))
    return S.svg(w, h, "Carta aberta em leque: muitos rumos do caso, dois rumos ao sistema", out), []


def build(params):
    portrait = params.get("portrait", False)
    if not portrait:
        return _fan()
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
    # A agulha anterior permanece como fio de referência e a atual tem ponta cheia.
    previous = -pi/2 if portrait else pi
    px = cx + radius * .63 * cos(previous)
    py = cy + radius * .63 * sin(previous)
    out.append(S.line(cx, cy, px, py, stroke=S.INK2, stroke_width=1.25, stroke_dasharray="3 3"))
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
        out.append(S.path(path, fill="none", stroke=S.CONC if key == "critica" else S.DIF, stroke_width=2, data_fio=key))
        out.append(S.circle(x, y, 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.4, data_fio=key))
        out.append(S.circle(x, y, 23, fill="transparent", stroke="none"))
        out.append(S.text(x, y - 16, label, size=15 if portrait else 17, family=S.SANS,
                          anchor="middle", weight=650))
        out.append("</a>")
    for (x, y), word, offset in ((case, "CASO", -17), (system, "SISTEMA", 28 if not portrait else 22)):
        out.append(S.circle(x, y, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
        out.append(S.text(x, y+offset, word, size=17, family=S.SANS, anchor="middle", weight=700,
                          letter_spacing=".09em"))
    if portrait:
        out.append(S.text(82, 225, "o caso permanece", size=13, family=S.SERIF,
                          anchor="middle", font_style="italic"))
    else:
        out.append(S.text(965, 257, "o caso permanece", size=16, family=S.SERIF, anchor="end",
                          font_style="italic"))
        for x, label in ((125, "séc. XVI"), (512, "séc. XVII"), (900, "séc. XVIII")):
            out.append(S.line(x, 301, x, 307, stroke=S.MUTED, stroke_width=.8))
            out.append(S.text(x, 324, label, size=15, fill=S.INK2, anchor="middle"))
    return S.svg(width, height, "Rosa entre caso e sistema, com rumos de crítica e proposta", out), []
