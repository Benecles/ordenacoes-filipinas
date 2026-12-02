"""Carta atlântica e desenhos de Casuísmo e sistema II.

mode: hero (carta de marear), alcance (alcances normativos), eclusa
(perfil do canal), rumos (efeitos na travessia), vista (campo visual),
expediente (duas escrivanias), pauta (três épocas na mesma escala).
portrait: recomposes the hero for a phone. state: 1–3 for eclusa
and rumos. The map routes are schematic. Dates mark documents and
events in Tau 2025a, not durations or sailing records.
"""
from . import svg as S


def line(x1, y1, x2, y2, tone=S.INK, weight=1):
    return S.line(x1, y1, x2, y2, stroke=tone, stroke_width=weight)


def path(d, tone=S.INK, weight=1, **kwargs):
    return S.path(d, fill="none", stroke=tone, stroke_width=weight, **kwargs)


def label(x, y, value, *, kind="place", tone=S.INK, anchor=None, size=16):
    family = {"place": S.SANS, "gloss": S.SERIF, "date": S.MONO}[kind]
    return S.text(x, y, value, size=size, family=family, fill=tone, anchor=anchor,
                  font_style="italic" if kind == "gloss" else None)


def port(x, y, tone=S.INK, radius=4):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=tone, stroke_width=1.5)


def compass(x, y):
    return [
        line(x - 19, y, x + 19, y, S.MUTED),
        line(x, y - 14, x, y + 14, S.MUTED),
        S.path(f"M{x-22},{y} L{x+2},{y-4} L{x+2},{y+4} Z", fill=S.INK),
        label(x-28, y+5, "Caso", kind="gloss", anchor="end"),
        label(x+25, y+5, "Sistema", kind="gloss"),
    ]


def route(key, name, d, mark, origin, label_y, end, tone):
    x, y = mark
    x0, y0 = origin
    x1, y1 = end
    title = name[0].upper() + name[1:]
    return [
        f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" role="button" '
        f'aria-pressed="false" aria-label="{title}">',
        path(d, tone, 2, class_="mj08-rhumb"),
        path(d, "transparent", 20),
        port(x0, y0, S.INK), port(x1, y1, tone),
        line(x, y, x, label_y - 9, S.MUTED),
        port(x, y, tone, 3),
        label(x+6, label_y, name, kind="gloss", size=18),
        S.rect(x-2, label_y-24, 110, 44, fill=S.PAPER, opacity=0),
        "</g>",
    ]


def hero(portrait):
    if portrait:
        w, h = 350, 385
        coast = [
            path("M338,2 L317,22 324,47 303,53 310,80 331,91 349,78", S.MUTED),
            path("M1,111 L14,121 28,122 42,141 24,153 9,151 M0,159 L14,168 25,187 37,196 61,198 76,211 "
                 "92,218 130,226 165,248 147,283 123,294 94,321 87,347 75,370 59,367 58,337 49,310 50,277 32,252 32,229 47,210", S.MUTED),
            path("M51,147 l33,2 10,6 M98,158 l23,3 14,-4", S.MUTED),
        ]
        marks = [
            ("div", "Diversidade", "M305,59 L230,90 L121,160", (226,93), (305,59), 82, (121,160), S.DIF),
            ("mut", "Mutabilidade", "M305,59 L252,125 L34,171", (180,140), (305,59), 130, (34,171), S.CONC),
            ("dis", "Distância", "M305,59 L285,174 L109,281 L52,276", (221,213), (305,59), 206, (52,276), S.CONC),
        ]
        names = [
            label(301, 43, "Madrid", anchor="end"),
            label(132, 173, "Santo Domingo"),
            label(18, 110, "Nova Espanha"),
            label(42, 128, "1524", kind="date", size=14),
            label(23, 268, "Lima"),
            label(119, 294, "Serra"),
            *compass(218, 343),
        ]
    else:
        w, h = 790, 305
        coast = [
            path("M680,0 L654,14 668,28 645,45 646,61 636,69 641,89 658,99 678,95 692,80 720,78 749,45 755,37 779,30 790,19", S.MUTED),
            path("M0,57 L45,75 58,93 89,95 103,110 83,120 70,119 54,135 69,158 79,164 "
                 "109,159 119,175 140,179 162,174 183,185 197,177 228,179 255,172 284,188 318,188 "
                 "373,213 387,227 361,250 336,250 289,280 280,305 M222,305 L223,279 205,257 201,236 177,222 "
                 "171,204 179,189 M136,128 l29,-3 37,10 10,6 M221,140 l17,2 9,-5", S.MUTED),
        ]
        marks = [
            ("div", "Diversidade", "M666,72 L555,77 L237,142", (470,94), (666,72), 84, (237,142), S.DIF),
            ("mut", "Mutabilidade", "M666,72 L539,135 L66,143", (343,138), (666,72), 129, (66,143), S.CONC),
            ("dis", "Distância", "M666,72 L553,184 L253,258 L207,245", (454,208), (666,72), 197, (207,245), S.CONC),
        ]
        names = [
            label(669, 55, "Madrid"),
            label(250, 158, "Santo Domingo"),
            label(13, 110, "Nova Espanha"),
            label(13, 128, "1524", kind="date", size=14),
            label(189, 254, "Lima", anchor="end"),
            label(263, 273, "Serra"),
            *compass(668, 247),
        ]
    out = coast + names
    for x in range(40, w, 75):
        out.append(line(x, h-17, x, h-12, S.MUTED))
    for mark in marks:
        out.extend(route(*mark))
    return S.svg(w, h, "Carta atlântica do Direito indiano", out).replace('role="img"', 'role="group"')


def alcance():
    out = [
        line(29, 60, 352, 60, S.DIF, 2),
        label(29, 43, "Lei comum aos reinos", kind="gloss"),
    ]
    for index, (name, start, stop) in enumerate((
        ("Sevilha", 35, 130), ("Vizcaya", 146, 222), ("Galícia", 242, 345),
    )):
        y = 102 + index * 37
        out += [
            path(f"M{start},{y-7} v7 H{stop} v-7", S.INK, 1.5),
            line(start, 64, start, y-7, S.MUTED),
            label(start, y+21, name),
        ]
    return S.svg(380, 228, "Alcance esquemático da lei e das ordenanças", out)


def eclusa(state):
    left, right = (63, 143) if state != 3 else (90, 120)
    chamber = (63, 143, 120)[state-1]
    out = [
        path("M17,121 H110 L131,174 H249 L270,189 H363", S.INK, 2),
        path(f"M18,{left} H121 M121,{chamber} H257 M257,{right} H362", S.DIF, 2),
        line(121, 174, 121, 46 if state != 3 else 100, S.CONC if state == 2 else S.INK, 2),
        line(257, 189, 257, 119 if state < 3 else 133, S.INK, 2),
        label(18, 44, "Lei peninsular"),
        label(357, 104 if state == 3 else 129, "Fato indiano", anchor="end"),
    ]
    for x, y1, y2 in ((80, left, 114), (191, chamber, 171), (298, right, 182)):
        for y in range(y1+9, y2, 9):
            out.append(line(x-10, y, x+10, y, S.MUTED))
    notes = ("O desnível", "A ordem encontra um impedimento", "A decisão ajusta a passagem")
    out.append(label(190, 219, notes[state-1], kind="gloss", anchor="middle"))
    return S.svg(380, 240, notes[state-1], out)


def rumos(state):
    out = [
        path("M0,67 Q45,66 57,104 Q92,109 101,149 L141,180 L150,222", S.MUTED),
        path("M343,0 L320,42 336,57 321,88 357,103 380,92", S.MUTED),
        port(346, 72), label(343, 51, "Madrid", anchor="middle"),
        path("M346,72 L109,128", S.MUTED, 1),
        port(109, 128),
    ]
    if state == 1:
        out += [path("M346,72 L135,171 M346,72 L61,106", S.DIF, 2),
                port(135,171,S.DIF), port(61,106,S.DIF),
                label(29, 88, "Uma província"), label(146, 191, "Outra província")]
    elif state == 2:
        out += [port(109,128,S.INK,12), port(109,128,S.CONC,25),
                label(110,169,"Mesma província",anchor="middle"),
                label(110,193,"A situação já mudou",kind="gloss",anchor="middle")]
    else:
        out += [path("M109,128 Q228,196 346,72 M346,72 Q282,15 109,128", S.CONC, 2),
                label(174, 165,"Pedido",kind="gloss"), label(200, 68,"Resposta", kind="gloss")]
    return S.svg(380, 226, ("Diferença entre lugares", "Mudança no mesmo lugar", "Espera pelo remédio")[state-1], out)


def vista():
    out = [
        port(37, 82), port(37, 161),
        path("M37,161 L149,144 V178 Z", S.DIF, 1.5),
        path("M37,82 L337,34 V130 Z", S.MUTED, 1.2),
        path("M149,174 q9,-16 18,-9 l12,-15 10,13 12,-3 17,13 M307,83 q8,-13 17,-6 l11,-13 17,13 9,3", S.INK),
        label(35, 58, "Ministro", kind="gloss"), label(35, 198, "Visitador", kind="gloss"),
        label(358, 154, "Relato", kind="gloss", anchor="end"),
        label(139, 200, "A terra observada", kind="gloss"),
    ]
    return S.svg(380, 222, "Campos de observação de perto e à distância", out)


def expediente():
    out = []
    for x, title in ((22,"Governo"), (212,"Justiça")):
        out += [
            label(x, 39, title),
            path(f"M{x},55 H{x+120} L{x+146},81 V181 H{x} Z M{x+120},55 V81 H{x+146}", S.MUTED),
        ]
    for i, height in enumerate((103, 111, 129, 159)):
        out.append(line(38+i*3, height, 102 + (i % 2)*35, height, S.INK))
    for y in range(101, 166, 19):
        out.extend([port(229,y,S.MUTED,2.5), line(241,y,326,y,S.INK)])
    out += [label(22, 208, "Providência particular", kind="gloss"),
            label(212, 208, "Rito entre partes", kind="gloss")]
    return S.svg(380, 232, "Expedientes de governo e de justiça", out)


def pauta():
    w, h = 390, 242
    def at(year):
        return round(24 + (year-1500) * (w-48) / 320, 1)

    out = [line(at(1500), 52, at(1820), 52, S.MUTED)]
    for year, anchor in ((1526, "middle"), (1570, "middle"), (1614, "middle"), (1750, "middle")):
        x = at(year)
        out += [line(x, 45, x, 58, S.MUTED),
                label(x, 34, str(year), anchor=anchor, kind="date", size=14)]
    for start, stop, y, words, tone in (
        (1526,1570,89,"Fundação",S.INK),
        (1560,1700,142,"Consolidação",S.DIF),
        (1750,1809,195,"Uniformização",S.CONC),
    ):
        x0, x1 = at(start), at(stop)
        out += [line(x0, 60, x0, y, S.MUTED),
                line(x0,y,x1,y,tone,2), port(x0,y,tone), port(x1,y,tone),
                label((x0+x1)/2, y+26, words, kind="gloss", anchor="middle")]
    return S.svg(w, h, "Três momentos da progressão do casuísmo", out)


def build(params):
    mode = params["mode"]
    if mode == "hero":
        return hero(params.get("portrait", False)), []
    if mode == "eclusa":
        return eclusa(params["state"]), []
    if mode == "rumos":
        return rumos(params["state"]), []
    return {"alcance": alcance, "vista": vista, "expediente": expediente, "pauta": pauta}[mode](), []
