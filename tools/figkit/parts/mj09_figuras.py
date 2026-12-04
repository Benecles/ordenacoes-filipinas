"""Régua de séculos, provas, registro de competências, espécime e genealogia. O traço pesado distingue a operação jurídica."""
from . import svg as S


def label(x, y, value, *, size=16, anchor="start", italic=False):
    return S.text(x, y, value, size=size, anchor=anchor, family=S.SERIF if italic else S.SANS,
                  font_style="italic" if italic else None, weight=None if italic else 620)


def rule(x1, y1, x2, y2, ink=S.INK, weight=1, dash=None):
    return S.line(x1, y1, x2, y2, stroke=ink, stroke_width=weight, stroke_dasharray=dash)


def curve(d, ink=S.INK, weight=1, dash=None):
    return S.path(d, fill="none", stroke=ink, stroke_width=weight, stroke_dasharray=dash)


def dot(x, y, r=4, ink=S.INK):
    return S.circle(x, y, r, fill=S.PAPER, stroke=ink, stroke_width=1.25)



def grp(key, *items, open_hit=False):
    # Marca focável: o leitor aponta uma linha e as outras recuam (CSS da página).
    hit = ' pointer-events="bounding-box"' if open_hit else ''
    return f'<g tabindex="0" data-lk="{key}" class="mj09-hv"{hit}>' + "".join(items) + "</g>"


def tempo(portrait):
    # Os mesmos séculos marcam a mesma distância; o peso distingue articulação de ensaio.
    dates = ("XVI", "XVII", "XVIII", "XIX")
    positions = (37, 117, 197, 277) if portrait else (46, 266, 486, 706)
    phrases = ("Ensaios de ordem", "Articulação ilustrada", "Consolidação")
    if portrait:
        ys = positions
        out = [rule(82, ys[0], 82, ys[-1], S.MUTED)]
        out.extend(rule(82, start, 82, end, S.INK, weight)
                   for start, end, weight in ((ys[0], ys[2], 1), (ys[2], ys[3], 2)))
        for y, date in zip(ys, dates):
            out.extend((S.text(54, y+5, date, size=15, anchor="end"), dot(82, y)))
        for y, phrase in zip((73, 197, 277), phrases):
            out.extend((rule(89, y, 105, y, S.MUTED), label(115, y+5, phrase, italic=True)))
        return 350, 307, "Ensaios de ordem, articulação ilustrada e consolidação", out
    xs = positions
    out = []
    segs = ((xs[0], xs[1]), (xs[1], xs[2]), (xs[2], xs[3]))
    for n, ((a, b), x, phrase) in enumerate(zip(segs, (156, xs[2], xs[3]), phrases)):
        out.append(grp(f"t{n}", S.circle((a+b)/2, 82, 22, fill="transparent", stroke="none"),
                       rule(a, 82, b, 82, S.INK, 2 if n == 2 else 1),
                       rule(x, 68, x, 76, S.MUTED), label(x, 56, phrase, anchor="middle", italic=True)))
    for x, date in zip(xs, dates):
        out.extend((dot(x, 82), S.text(x, 114, date, size=16, anchor="middle")))
    return 776, 136, "Ensaios de ordem, articulação ilustrada e consolidação", out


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
    out.extend((rule(42, 172, 332, 172, S.MUTED),))
    details = ("equidade na decisão", "código de leis claras", "Estado igualitário")
    out.append(label(187, 202, details[state-1], anchor="middle", italic=True))
    return 380, 219, details[state-1], out


def tipos(portrait):
    # Espécime aberto: o foco percorre nexos, sequência, pauta e traço comum.
    out = []
    words = ("sistema", "método", "arte", "regra")
    notes = ("ligação das partes", "ordem do trabalho", "preceitos do ofício", "enunciado geral")
    for i, (word, note) in enumerate(zip(words, notes)):
        if portrait:
            x, y = 22, 38 + i * 72
            mark_x, mark_y = 211, y + 1
            note_y = y + 23
        else:
            x, y = 24 + 198 * i, 43
            mark_x, mark_y = x + 4, y + 41
            note_y = y + 77
        marks = []
        if i == 0:
            marks = [rule(mark_x, mark_y, mark_x + 47, mark_y - 12),
                     rule(mark_x + 47, mark_y - 12, mark_x + 91, mark_y),
                     rule(mark_x, mark_y, mark_x + 91, mark_y),
                     dot(mark_x, mark_y), dot(mark_x + 47, mark_y - 12), dot(mark_x + 91, mark_y)]
        elif i == 1:
            marks = [curve(f"M{mark_x} {mark_y + 12} h29 v-10 h29 v-10 h29", weight=1.4)]
        elif i == 2:
            marks = [rule(mark_x, mark_y + 12, mark_x + 94, mark_y + 12, weight=1.5)]
            marks.extend(rule(mark_x + 14 + j * 31, mark_y - 12, mark_x + 14 + j * 31, mark_y + 7)
                         for j in range(3))
        else:
            marks = [rule(mark_x, mark_y, mark_x + 94, mark_y, weight=2)]
        out.append(grp(f"w{i}", S.text(x, y, word, size=21 if portrait else 32, family=S.SERIF),
                       *marks, label(x, note_y, note, italic=True), open_hit=True))
    return (350, 297, "Espécime de quatro termos de ordem", out) if portrait else (803, 143, "Espécime de quatro termos de ordem", out)


def roma(portrait):
    # Genealogia aberta: o traço comum marca a sanção. Só dois ramos prosseguem.
    width, height = (350, 354) if portrait else (880, 334)
    if portrait:
        left, right = 57, 269
        joins = ((57, 76), (166, 76), (269, 76))
        headings = ((57, 49, "Fixações"), (166, 49, "Juristas"), (269, 49, "Gaio"))
        texts = ((57, 169, "Código"), (166, 169, "Digesto"), (269, 169, "Institutas"))
        ends = ((57, 318, "Compilações"), (269, 318, "Humanismo"))
        line_y, bridge, end_y = 145, 243, 294
    else:
        left, right = 123, 702
        joins = ((123, 69), (429, 69), (702, 69))
        headings = ((123, 44, "Fixações legais"), (429, 44, "Jurisprudência clássica"), (702, 44, "Instituições de Gaio"))
        texts = ((123, 152, "Código"), (429, 152, "Digesto"), (702, 152, "Institutas"))
        ends = ((123, 296, "Compilações legislativas"), (702, 296, "Elaboração humanista"))
        line_y, bridge, end_y = 129, 221, 275
    cols = {0: [], 1: [], 2: []}
    for i, (x, y, t) in enumerate(headings):
        cols[i].append(label(x, y, t, anchor="middle"))
    for i, (x, y) in enumerate(joins):
        cols[i].extend((dot(x, y), rule(x, y+5, x, line_y), dot(x, line_y)))
    for i, (x, y, t) in enumerate(texts):
        cols[i].append(label(x, y, t, anchor="middle"))
    left_end = left - (4 if portrait else 12)
    right_end = right + 14
    cols[0].extend((curve(f"M{left} {line_y + 42} C{left} {bridge} {left_end} {bridge} {left_end} {end_y}", weight=2),
                    dot(left_end, end_y)))
    cols[2].extend((rule(right, line_y+42, right, bridge-12),
                    rule(right, bridge-12, right, bridge+5, S.MUTED, dash="2 4"),
                    curve(f"M{right} {bridge + 5} C{right} {bridge + 28} {right_end} {end_y - 23} {right_end} {end_y}", weight=2),
                    dot(right_end, end_y)))
    reception_x, reception_anchor = (right - 15, "end") if portrait else (right + 14, "start")
    cols[2].append(label(reception_x, bridge, "recepção", anchor=reception_anchor, italic=True))
    cols[0].append(label(left_end, ends[0][1], ends[0][2], anchor="middle"))
    cols[2].append(label(right_end, ends[1][1], ends[1][2], anchor="middle"))
    out = [rule(left+8, line_y, right-8, line_y, S.GRID),
           label(248 if portrait else width - 17, line_y-15, "Justiniano", anchor="end", italic=True)]
    for i, branch in cols.items():
        out.append(grp(f"r{i}", *branch, open_hit=True))
    return width, height, "Código, Digesto e Institutas e duas linhagens de aproveitamento moderno", out


def build(params):
    mode = params["mode"]
    portrait = params.get("portrait", False)
    if mode in ("critica", "utopia"):
        width, height, title, out = {"critica": critica, "utopia": utopia}[mode](params["state"])
    else:
        width, height, title, out = {"tempo": tempo, "tipos": tipos, "roma": roma}[mode](portrait)
    return S.svg(width, height, title, out), []
