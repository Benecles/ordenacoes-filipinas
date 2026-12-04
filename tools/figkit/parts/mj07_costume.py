"""Carta e pranchas do costume no Direito indiano."""
from . import svg as S


def label(x, y, value, *, italic=False, anchor=None, tone=S.INK, size=14):
    return S.text(x, y, value, size=size, family=S.SERIF if italic else S.SANS,
                  font_style="italic" if italic else None, anchor=anchor, fill=tone)


def stroke(d, tone=S.INK, weight=1, **kwargs):
    return S.path(d, fill="none", stroke=tone, stroke_width=weight, **kwargs)


def port(x, y, tone=S.INK, radius=4):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=tone, stroke_width=1.5)


def compass(x, y):
    return [
        stroke(f"M{x-15},{y} H{x+15} M{x},{y-16} V{y+16}", S.MUTED),
        S.path(f"M{x-18},{y} L{x},{y-4} L{x},{y+4} Z", fill=S.INK),
        label(x-23, y+4, "caso", italic=True, anchor="end"),
        label(x+23, y+4, "sistema", italic=True),
    ]


def coast(portrait, variant):
    """An oblique survey or one of its two study compositions."""
    marks = (
        ("lima", "Lima · 1685", S.CONC),
        ("don", "Don · 1777", S.INK),
        ("beruti", "Beruti · 1790", S.DIF),
        ("salta", "Salta · 1806", S.DIF),
    )
    if portrait:
        width, height = 340, 365
        coast_line = "M48,48 C64,73 48,117 56,138 S69,182 57,208 S50,237 63,267 L63,337"
        top = [(56, 91), (56, 138), (57, 208), (63, 267)]
        bottom = [(167, 91), (208, 138), (171, 208), (218, 267)]
        code_start, code_end = (63, 267), (63, 337)
        sea = [(152, 57), (180, 296)]
        out = [label(15, 31, "lei escrita"), label(165, 31, "costume", italic=True),
               *compass(234, 332)]
    else:
        width, height = 860, 266
        if variant == "transect":
            coast_line = "M24,96 H624 L661,96 H835"
            top = [(116, 96), (275, 96), (448, 96), (624, 96)]
            bottom = [(116, 187), (275, 203), (448, 166), (624, 200)]
        elif variant == "embayment":
            coast_line = "M24,125 Q91,72 145,92 T285,114 T440,78 T616,116 L672,116 H835"
            top = [(145, 92), (285, 114), (440, 78), (616, 116)]
            bottom = [(119, 163), (262, 183), (463, 180), (642, 201)]
        else:
            coast_line = "M24,103 Q76,85 118,96 T282,100 T442,78 T608,99 L655,94 H835"
            top = [(118, 96), (282, 100), (442, 78), (608, 99)]
            bottom = [(118, 159), (282, 190), (442, 173), (608, 204)]
        code_start, code_end = (686, top[-1][1] if variant == "embayment" else (96 if variant == "transect" else 94)), (835, 0)
        code_end = (code_end[0], code_start[1])
        sea = [(28, 206), (825, 156)]
        out = [label(24, 40, "lei escrita"), label(24, 244, "costume", italic=True),
               *compass(757, 32)]
    out.append(stroke(coast_line))
    for offset in (0, 13, 26):
        (x1, y1), (x2, y2) = sea
        if portrait:
            contour = f"M{x1+offset},{y1} C{x1+85+offset},120 {x1-42+offset},204 {x2+offset},{y2}"
        else:
            contour = f"M{x1},{y1+offset} C245,{138+offset} 366,{235+offset} 565,{175+offset} S750,{147+offset} {x2},{y2+offset}"
        out.append(stroke(contour, S.MUTED, .65, opacity=.63))
    for (key, name, tone), (x, y), (ex, ey) in zip(marks, top, bottom):
        out.append(thread(key, name))
        out.extend((stroke(f"M{x},{y} L{ex},{ey}", tone, 2), port(x, y, tone), port(ex, ey, tone, 5)))
        place, date = name.split(" · ")
        if portrait:
            out.extend((label(80, y-10, place, size=15), S.text(148, y-10, date, size=14),
                        leader_target(x, y, ex, ey)))
        else:
            out.extend((label(x-9, y-14, place, anchor="end", size=15),
                        S.text(x+2, y-14, date, size=14), leader_target(x, y, ex, ey)))
        out.append("</g>")
    x, y = code_start
    ex, ey = code_end
    out.append(thread("codigo", "Código; Gény e Altamira"))
    out.append(stroke(f"M{x},{y} L{ex},{ey}", S.CONC, 2))
    if portrait:
        out.extend((stroke("M63,299 H111", S.CONC), stroke("M111,299 Q180,299 213,278", S.DIF, 2),
                    label(16, 354, "código", size=15), label(116, 314, "Gény / Altamira", italic=True, size=15),
                    leader_target(63, 299, 213, 299)))
    else:
        out.extend((stroke(f"M{x+50},{y} V{y+26}", S.CONC), stroke(f"M{x+50},{y+26} Q{ex-52},171 {ex},181", S.DIF, 2),
                    label(ex, y-13, "código", anchor="end", size=15),
                    label(ex, 211, "Gény / Altamira", italic=True, anchor="end", size=15),
                    leader_target(x, y, ex, ey)))
    out.append("</g>")
    return S.svg(width, height, "Carta de sondagem: quatro casos e a ruptura do código", out).replace('role="img"', 'role="group"')


def leader_target(x, y, ex, ey):
    return S.line(x, y, ex, ey, stroke="transparent", stroke_width=26)


def thread(key, name):
    return (f'<g class="mj07-thread" data-thread="{key}" data-fio="{key}" data-lk="{key}" '
            f'tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(name)}">')


def branches():
    return [
        label(190, 34, "força jurídica do costume", italic=True, anchor="middle"),
        port(190, 53),
        stroke("M190,58 C190,92 77,74 77,111 V163 M190,58 C190,92 302,74 302,111 V163", weight=1.4),
        port(77, 114), port(302, 114),
        label(66, 108, "Gény", anchor="end", size=15), label(309, 99, "Altamira", size=15),
        stroke("M77,163 V189", S.DIF, 2), stroke("M302,163 V189", weight=2),
        port(77, 191, S.DIF), port(302, 191),
        label(77, 216, "direito vigente", anchor="middle", italic=True, size=16),
        label(302, 216, "direito vivido", anchor="middle", italic=True, size=16),
        label(77, 236, "reconhecimento judicial", anchor="middle", italic=True),
        label(302, 236, "práticas observadas", anchor="middle", italic=True),
    ]


def displacement():
    return [
        label(24, 53, "costume", italic=True, size=16),
        stroke("M25,72 H100 Q131,72 148,95 T214,123 H273", weight=2),
        stroke("M100,72 Q131,72 148,50 T215,22 H344", S.MUTED),
        port(100, 72), port(344, 22),
        label(344, 52, "Escola Histórica", anchor="end", size=16),
        stroke("M24,161 H344", weight=2),
        stroke("M273,114 V132", S.CONC, 2),
        S.line(281, 128, 304, 181, stroke=S.MUTED, stroke_width=1),
        label(356, 203, "código", anchor="end", size=16),
        label(24, 205, "fonte reconhecida só por remissão", italic=True, size=15),
    ]


def seabed():
    return [
        label(24, 48, "normas gerais", size=16),
        stroke("M24,65 C94,65 108,82 168,72 S272,61 354,67", weight=2),
        stroke("M24,143 C69,120 98,124 135,159 S211,140 236,126 S308,141 354,136", S.DIF, 2),
        stroke("M24,159 C79,132 99,145 135,176 S211,155 236,143 S308,161 354,152", S.MUTED),
        stroke("M24,177 C84,149 99,162 135,194 S210,173 236,160 S313,181 354,169", S.MUTED),
        S.line(135, 77, 135, 146, stroke=S.MUTED, stroke_width=1),
        S.line(236, 66, 236, 113, stroke=S.MUTED, stroke_width=1),
        port(135, 159, S.DIF), port(236, 126, S.DIF),
        label(354, 211, "usos e poderes locais", italic=True, anchor="end", size=16),
    ]


def don(state):
    origins = (72, 125, 178)
    out = [label(24, 42, "usos do título Don", italic=True, size=16)]
    for y in origins:
        out.append(port(34, y))
        if state == 1:
            out.append(stroke(f"M39,{y} C119,{y} 181,125 260,125", S.CONC, 2))
        else:
            out.append(stroke(f"M39,{y} Q127,{y-28} 213,{y} T345,{y}", S.DIF, 2))
            out.append(port(345, y, S.DIF))
    if state < 3:
        if state == 2:
            out.append(stroke("M178,202 L207,219 M178,219 L207,202", S.CONC, 2))
        out.extend((port(270, 125, S.CONC), label(350, 218, "cobrança única", anchor="end",
                                                 italic=True, tone=S.CONC, size=16)))
        if state == 1:
            out.append(S.line(278, 130, 326, 201, stroke=S.MUTED, stroke_width=1))
    else:
        out.append(label(350, 218, "usos preservados", anchor="end", italic=True, size=16))
    return out


def tide(state):
    top = (164, 116, 69)[state - 1]
    tone = (S.INK, S.DIF, S.CONC)[state - 1]
    border = "M24,116 H133" if state == 1 else "M24,116 H238"
    out = [stroke(border, weight=2),
           S.path(f"M135,{top} Q156,{top-8} 178,{top} T224,{top} L224,212 H135 Z",
                  fill=tone, opacity=.13),
           stroke(f"M135,{top} Q156,{top-8} 178,{top} T224,{top}", tone, 2),
           stroke("M224,48 V214", S.MUTED), label(26, 104, "lei escrita"),
           label(23, 195, "uso local", italic=True)]
    for y in range(62, 215, 13):
        out.append(S.line(224, y, 237 if y % 26 == 10 else 232, y, stroke=S.MUTED, stroke_width=1))
    for i, (y, name) in enumerate(((73, "contra legem"), (121, "secundum legem"), (168, "praeter legem")), 1):
        out.append(label(249, y, name, italic=True, size=15, tone=tone if i == 4-state else S.MUTED))
    return out


def route(key, name):
    return (f'<g class="mj07-route" data-route="{key}" tabindex="0" role="button" '
            f'aria-pressed="false" aria-label="{S.esc(name)}">')


def beruti():
    """Route map of the Beruti case; the reader lights one of two routes (mercantile use, or the Council's decision)."""
    fat = "M270,69 Q228,158 157,156 M152,147 Q125,131 110,115"
    fat2 = "M155,146 Q193,60 288,45 M285,49 Q238,65 159,148"
    return [
        stroke("M82,20 Q76,44 84,63 T115,105 Q124,126 145,137 L156,154 Q144,174 132,192 L126,213", S.MUTED),
        stroke("M271,20 Q290,26 284,42 Q305,48 300,63 Q290,67 277,59 L267,71 Q262,84 250,84", S.MUTED),
        stroke("M107,27 L249,196 M144,26 L268,164 M116,190 L280,45", S.MUTED, .55, opacity=.44),
        route("praca", "Uso mercantil: Charcas e Buenos Aires"),
        stroke(fat, "transparent", 22),
        stroke("M270,69 Q228,158 157,156 M152,147 Q125,131 110,115", S.DIF, 2),
        label(290, 233, "uso mercantil", italic=True, size=15),
        S.line(284, 221, 211, 139, stroke=S.MUTED, stroke_width=1),
        label(18, 142, "Charcas", size=15),
        stroke("M63,137 L101,115", S.MUTED), port(107, 114, S.DIF),
        "</g>",
        route("conselho", "Consulta e restituição: o Conselho"),
        stroke(fat2, "transparent", 22),
        stroke("M155,146 Q193,60 288,45", S.CONC, 2, stroke_dasharray="5 4"),
        stroke("M285,49 Q238,65 159,148 M159,148 l3,-9 M159,148 l10,-4", S.DIF, 2),
        label(170, 31, "consulta", italic=True, size=15),
        S.line(196, 36, 218, 61, stroke=S.MUTED, stroke_width=1),
        label(25, 233, "restituição", italic=True, size=15),
        S.line(99, 221, 180, 126, stroke=S.MUTED, stroke_width=1),
        label(320, 44, "Madri", size=15),
        S.line(313, 42, 294, 44, stroke=S.MUTED, stroke_width=1), port(290, 44),
        "</g>",
        label(153, 193, "Buenos Aires", size=15),
        stroke("M153,180 V158", S.MUTED), port(153, 151, S.CONC),
        label(317, 98, "Cádiz", size=15),
        S.line(311, 87, 273, 73, stroke=S.MUTED, stroke_width=1), port(270, 69, S.DIF),
    ]


def territories():
    """Map of three orders against the Crown's jurisdiction line; the reader lights one (integrated, parallel, marginal)."""
    A = "M56,87 Q87,60 125,89 T116,138 Q67,154 56,87"
    B = "M221,79 Q246,48 283,65 T310,111 Q294,151 253,139 T221,79"
    C = "M286,177 Q318,153 349,167 T348,211 Q307,232 286,177"
    return [
        stroke("M24,43 Q156,27 234,59 Q271,74 275,107 T238,185 Q148,220 24,206", weight=1.3),
        label(29, 29, "jurisdição da Coroa", italic=True, size=15),
        route("integrada", "Ordem integrada à jurisdição da Coroa"),
        stroke(A, "transparent", 18), stroke(A, weight=1.6),
        label(44, 179, "integrada", size=15), stroke("M83,164 L88,144", S.MUTED),
        "</g>",
        route("paralela", "Ordem paralela à jurisdição da Coroa"),
        stroke(B, "transparent", 18), stroke(B, weight=1.6),
        label(311, 138, "paralela", size=15), stroke("M299,127 L309,132", S.MUTED),
        "</g>",
        route("marginal", "Ordem marginal à jurisdição da Coroa"),
        stroke(C, "transparent", 18), stroke(C, weight=1.6),
        label(317, 240, "marginal", anchor="middle", size=15), stroke("M317,226 V218", S.MUTED),
        "</g>",
    ]


def build(params):
    mode = params["mode"]
    if mode == "coast":
        return coast(params.get("portrait", False), params.get("variant", "shoal")), []
    plates = {
        "branches": ("Genealogia da volta do costume", branches),
        "displacement": ("O código e a resistência da Escola Histórica", displacement),
        "seabed": ("Normas gerais e fundo consuetudinário local", seabed),
        "don": ("Percursos do expediente sobre o título Don", lambda: don(params["state"])),
        "tide": ("Marégrafo da relação entre costume e lei", lambda: tide(params.get("state", 1))),
        "beruti": ("Percursos documentados no caso Beruti", beruti),
        "territories": ("Relações entre ordens indígenas e jurisdição da Coroa", territories),
    }
    title, draw = plates[mode]
    out = S.svg(380, 250, title, draw())
    if mode in ("beruti", "territories"):
        out = out.replace('role="img"', 'role="group"')
    return out, []
