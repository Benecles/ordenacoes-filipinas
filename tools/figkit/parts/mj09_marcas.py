"""Instrumentos da Aula 09: régua de séculos, provas de composição de leis,
registro de competências nas utopias, espécime de tipos e genealogia de textos.

Params: mode (tempo, critica, utopia, tipos, roma); state (1–3 para critica e
utopia); portrait recompõe a régua, o espécime e a genealogia na vertical.
Linhas finas são relações existentes; linhas pesadas localizam a operação nova.
"""
from . import svg as S


def label(x, y, value, *, size=15, anchor="start", italic=False):
    return S.text(x, y, value, size=size, anchor=anchor, family=S.SERIF if italic else S.SANS,
                  font_style="italic" if italic else None, weight=None if italic else 620)


def rule(x1, y1, x2, y2, ink=S.INK, weight=1, dash=None):
    return S.line(x1, y1, x2, y2, stroke=ink, stroke_width=weight, stroke_dasharray=dash)


def curve(d, ink=S.INK, weight=1, dash=None):
    return S.path(d, fill="none", stroke=ink, stroke_width=weight, stroke_dasharray=dash)


def dot(x, y, r=4, ink=S.INK):
    return S.circle(x, y, r, fill=S.PAPER, stroke=ink, stroke_width=1.25)


def tempo(portrait):
    out = []
    if portrait:
        for i, year in enumerate(range(1500, 1901, 100)):
            y = 27 + i*57
            out.extend((S.text(17, y+4, year, size=13), rule(70, y, 87, y, S.MUTED)))
        out.extend((rule(78, 27, 78, 255), rule(101, 27, 101, 255, S.INK2, 2),
                    curve("M130 32 C130 115 144 162 164 190 S190 224 191 253", weight=2),
                    label(112, 43, "prática do caso", italic=True),
                    label(146, 117, "ensaios de ordem", italic=True),
                    label(173, 183, "afirmação ilustrada", italic=True),
                    label(204, 247, "consolidação", italic=True)))
        return 350, 275, "Sobreposição do caso e da ideia de sistema entre os séculos XVI e XIX", out
    x = lambda year: 45 + (year - 1500) * 1.88
    for year in range(1500, 1901, 100):
        px = x(year)
        out.extend((rule(px, 42, px, 154, S.GRID), rule(px, 154, px, 162), S.text(px, 180, year, size=14, anchor="middle")))
    out.extend((rule(x(1500), 154, x(1900), 154), rule(x(1500), 103, x(1900), 103, S.INK2, 2),
                curve(f"M{x(1500)} 131 C{x(1640)} 130 {x(1710)} 126 {x(1770)} 78 S{x(1840)} 54 {x(1900)} 54", weight=2),
                label(50, 94, "prática do caso", italic=True), label(110, 120, "ensaios de ordem", italic=True),
                label(469, 70, "afirmação ilustrada", italic=True), label(750, 41, "consolidação", anchor="end", italic=True)))
    return 840, 198, "Sobreposição do caso e da ideia de sistema entre os séculos XVI e XIX", out


def critica(state):
    out = []
    # Manchas de texto diagramadas sob uma régua. A largura representa o alcance,
    # sem uma escala numérica ou uma alegação sobre o número de preceitos.
    for col in range(3):
        x = 34 + 114*col
        for i, length in enumerate((66, 77, 64, 72, 49, 77)):
            y = 104 + i*15 + (col == 1)*6
            ink = S.INK2 if state == 3 or (state == 2 and col < 2) or (state == 1 and col == 0 and i in (1, 2)) else S.GRID
            out.append(rule(x, y, x + length, y, ink, 1.3))
    if state == 1:
        out.extend((curve("M22 113 h-7 v27 h7", S.CONC, 2), label(31, 227, "prazos e salários", italic=True)))
    elif state == 2:
        out.extend((curve("M34 89 v-9 h193 v9", weight=2), label(128, 66, "leis gerais", anchor="middle"),
                    label(302, 227, "casos irredutíveis", anchor="middle", italic=True)))
    else:
        for x in (72, 186, 300):
            out.extend((curve(f"M186 62 V74 H{x} V92", weight=1.4), dot(x, 93)))
        out.extend((dot(186, 61), label(186, 48, "princípios", anchor="middle"), label(186, 227, "matérias ligadas", anchor="middle", italic=True)))
    return 380, 246, ("Bobadilla e a residência", "Deza e as leis gerais", "Castro e os princípios")[state-1], out


def utopia(state):
    out = []
    names = ("Juiz", "Leis civis", "Constituição")
    xs = (64, 184, 307)
    for i, (x, name) in enumerate(zip(xs, names), 1):
        out.extend((label(x, 55, name, anchor="middle"), rule(x, 72, x, 152, S.GRID), dot(x, 107)))
        if i == state:
            out.extend((rule(x, 110, x, 171, weight=2), dot(x, 172, 7)))
    out.extend((rule(42, 172, 332, 172, S.MUTED), label(187, 203, "ordem imaginada", anchor="middle", italic=True)))
    details = ("equidade na decisão", "código de leis claras", "Estado igualitário")
    out.append(label(xs[state-1], 90, details[state-1], size=13,
                     anchor=("start", "middle", "end")[state-1], italic=True))
    return 380, 228, details[state-1], out


def tipos(portrait):
    out = []
    words = ("sistema", "método", "arte", "regra")
    notes = ("ligação das partes", "ordem do trabalho", "preceitos do ofício", "enunciado geral")
    for i, (word, note) in enumerate(zip(words, notes)):
        if portrait:
            x, y = 23, 53 + i*77
        else:
            x, y = 17 + 197*i, 66
        out.append(S.text(x, y, word, size=32, family=S.SERIF))
        out.append(rule(x, y+8, x+144, y+8, S.GRID))
        out.append(label(x, y+30, note, italic=True))
        if i == 0:
            out.extend((rule(x+151, y-18, x+173, y-18), dot(x+151, y-18), dot(x+173, y-18)))
        elif i == 1:
            out.extend(rule(x+150+j*7, y-5, x+150+j*7, y-12-j*4) for j in range(4))
        elif i == 2:
            out.extend((curve(f"M{x+151} {y-18} v15 h24", weight=1.3), rule(x+157, y-9, x+169, y-9)))
        else:
            out.append(rule(x+151, y-13, x+174, y-13, weight=2))
    return (350, 328, "Espécime de quatro termos de ordem", out) if portrait else (803, 133, "Espécime de quatro termos de ordem", out)


def roma(portrait):
    width, height = (350, 354) if portrait else (880, 334)
    if portrait:
        left, right = 47, 227
        joins = ((47, 76), (175, 76), (227, 76))
        headings = ((47, 49, "Fixações"), (175, 49, "Juristas"), (227, 27, "Gaio"))
        texts = ((47, 169, "Código"), (175, 169, "Digesto"), (227, 169, "Institutas"))
        ends = ((47, 312, "Compilações"), (227, 312, "Humanismo"))
        line_y, bridge, end_y = 145, 243, 294
    else:
        left, right = 123, 702
        joins = ((123, 69), (429, 69), (702, 69))
        headings = ((123, 44, "Fixações legais"), (429, 44, "Jurisprudência clássica"), (702, 44, "Instituições de Gaio"))
        texts = ((123, 152, "Código"), (429, 152, "Digesto"), (702, 152, "Institutas"))
        ends = ((123, 296, "Compilações legislativas"), (702, 296, "Elaboração humanista"))
        line_y, bridge, end_y = 129, 221, 275
    out = [label(x, y, t, anchor="middle") for x, y, t in headings]
    if portrait:
        out[-1] = label(227, 49, "Gaio", anchor="middle")
    for x, y in joins:
        out.extend((dot(x, y), rule(x, y+5, x, line_y), dot(x, line_y)))
    out.extend(label(x, y, t, anchor="middle") for x, y, t in texts)
    out.extend((rule(left+8, line_y, right-8, line_y, S.GRID),
                label(width-17, line_y-11, "Justiniano", anchor="end", italic=True),
                rule(left, line_y+47, left, end_y, weight=2), dot(left, end_y),
                rule(right, line_y+47, right, bridge-12),
                rule(right, bridge-12, right, bridge+5, S.MUTED, dash="2 4"),
                rule(right, bridge+5, right, end_y, weight=2), dot(right, end_y),
                label(right+14, bridge, "recepção", italic=True)))
    out.extend(label(x, y, t, anchor="middle" if not portrait or x != left else "start") for x, y, t in ends)
    return width, height, "Código, Digesto e Institutas e duas linhagens de aproveitamento moderno", out


def build(params):
    mode = params["mode"]
    portrait = params.get("portrait", False)
    if mode in ("critica", "utopia"):
        width, height, title, out = {"critica": critica, "utopia": utopia}[mode](params["state"])
    else:
        width, height, title, out = {"tempo": tempo, "tipos": tipos, "roma": roma}[mode](portrait)
    return S.svg(width, height, title, out), []
