"""Timetables show required study. Sections draw the paths to shared sources and the fit of a code."""

from . import svg as S
from .savigny_formas import label


def dot(x, y, ink=S.INK):
    return S.circle(x, y, 5, fill=S.PAPER, stroke=ink, stroke_width=1.5)


def rule(left, right, y, ink=S.INK2, weight=1):
    return S.line(left, y, right, y, stroke=ink, stroke_width=weight)


def timetable(state):
    titles = {"paris": "Paris", "austria": "Áustria · 1810", "prussia": "Prússia"}
    out = [label(22, 32, titles[state], size=17)]
    if state == "paris":
        out.append(rule(22, 388, 96))
        for year, (degree, requirement) in enumerate(
            [("Bacharelado", "obrigatório"), ("Licenciatura", "facultativo"),
             ("Doutorado", "obrigatório")], 2
        ):
            x = 170 + (year - 2) * 92
            out.extend([
                dot(x, 96), label(x, 75, f"{year}º ano", size=15, anchor="middle"),
                label(x, 125, degree, size=14, anchor="middle"),
                label(x, 159, requirement, size=14, anchor="middle", italic=True),
            ])
        out.append(label(22, 159, "Direito Romano", size=15))
    elif state == "austria":
        left, right = 22, 366
        out.extend([label(left, 73, "Curso · 4 anos", size=16), rule(left, right, 95)])
        for year in range(5):
            x = left + (right - left) * year / 4
            out.append(S.line(x, 89, x, 101, stroke=S.INK2))
        roman_end = left + (right - left) / 8
        out.extend([
            rule(left, roman_end, 148, S.CONC, 2),
            S.line(roman_end, 142, roman_end, 154, stroke=S.CONC),
            label(roman_end + 14, 153, "Direito Romano · 6 meses", size=16),
        ])
    else:
        first, second, third = 123, 250, 363
        out.extend([
            rule(22, first, 96, S.DIF, 2), rule(first, 386, 96),
            label(22, 74, "Universidade", size=15),
            label(213, 74, "Formação prática", size=15),
        ])
        for number, x in enumerate((first, second, third), 1):
            out.extend([dot(x, 96), label(x, 123, f"{number}ª prova", size=15, anchor="middle")])
        out.extend([
            label(first, 159, "Direito comum", size=15, anchor="middle", italic=True),
            label(395, 159, "Direito comum e territorial", size=15, anchor="end", italic=True),
        ])
    return S.svg(420, 182, f"Formação jurídica em {titles[state]}", out)


def votes():
    out = [label(22, 34, "Votos de um colegiado", size=17)]
    out.extend(dot(x, 83) for x in (52, 121, 190, 259))
    out.extend([
        label(329, 88, "…", size=16),
        S.path("M44 103 v18 H366 v-18 M205 121 v13", fill="none", stroke=S.INK2),
        label(205, 162, "Apuração da sentença", size=16, anchor="middle", italic=True),
    ])
    return S.svg(420, 204, "Os votos individuais são contados para decidir uma sentença", out)


def section():
    out = [
        S.line(22, 177, 398, 177, stroke=S.INK2, stroke_width=1),
        label(22, 201, "Fontes históricas", size=16, italic=True),
        S.path("M22 127 H398", fill="none", stroke=S.DIF, stroke_width=2),
        label(22, 113, "Ciência comum", size=16, ink=S.DIF, italic=True),
    ]
    for left, right, name in [(22, 134, "Áustria"), (154, 266, "Prússia"), (286, 398, "Novo código")]:
        mid = (left + right) / 2
        out.extend([
            label(mid, 28, name, size=15, anchor="middle"),
            S.path(f"M{left} 48 H{right} M{left+4} 54 H{right-4}", fill="none", stroke=S.INK, stroke_width=1),
            S.line(mid, 54, mid, 177, stroke=S.GRID),
            dot(mid, 127, S.DIF),
        ])
    return S.svg(420, 219, "A ciência comum atravessa territórios com códigos distintos", out)


def composition(compatible):
    title = "Juristas da época de Papiniano" if compatible else "Redatores alemães"
    out = [label(22, 34, title, size=17)]
    left = "M30 112 H91 Q108 112 120 94 L136 112"
    middle = "M136 112 H195 Q210 112 220 130 L238 112"
    right = "M238 112 H295 Q310 112 320 95 L336 112 H389"
    offsets = (0, 0, 0) if compatible else (0, -25, 34)
    inks = (S.DIF, S.DIF, S.DIF) if compatible else (S.INK, S.CONC, S.INK)
    for path, offset, ink in zip((left, middle, right), offsets, inks):
        out.append(S.path(path, transform=f"translate(0 {offset})", fill="none", stroke=ink, stroke_width=2))
    out.extend([
        dot(136, 112, inks[0]),
        dot(238, 112 + offsets[1], inks[1]),
        label(22, 182, "Redações que podem se fundir" if compatible else "Falta unidade à redação",
              size=16, ink=S.DIF if compatible else S.CONC, italic=True),
    ])
    return S.svg(420, 204, title, out)


def organic():
    """A tally can settle separate votes; a code's provisions constrain one another."""
    out = [
        label(22, 34, "Apuração", size=19, italic=True),
        label(238, 34, "Composição", size=19, italic=True),
        rule(22, 144, 70),
        rule(238, 398, 70),
    ]
    out.extend(dot(x, 70) for x in (42, 82, 122))
    nodes = [(268, 66), (322, 52), (370, 82), (285, 117), (345, 126)]
    edges = [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4)]
    for a, b in edges:
        x1, y1 = nodes[a]; x2, y2 = nodes[b]
        out.append(S.line(x1, y1, x2, y2, stroke=S.DIF, stroke_width=2))
    out.extend(dot(x, y, S.DIF) for x, y in nodes)
    return S.svg(420, 155, "Votos individuais podem ser contados; as disposições do código formam um conjunto interdependente", out)


def formation():
    out = [
        label(24, 38, "Instituição em vigor", size=16),
        S.path("M24 58 H396", fill="none", stroke=S.INK, stroke_width=2),
        S.path("M93 175 Q146 150 177 118 T221 58 M302 175 Q268 143 248 110 T221 58",
               fill="none", stroke=S.DIF, stroke_width=2),
        S.path("M24 175 H396", fill="none", stroke=S.INK2, stroke_width=1),
        label(24, 201, "Fontes da sua formação", size=16, italic=True),
        label(221, 163, "História do direito", size=16, anchor="middle", ink=S.DIF, italic=True),
    ]
    out.extend(dot(x, y, S.DIF) for x, y in [(221, 58), (93, 175), (302, 175)])
    return S.svg(420, 219, "As fontes históricas permitem compreender a instituição que vigora", out)


def build(params):
    form = params["form"]
    state = params.get("state")
    if form == "horarios":
        return timetable(state), []
    if form == "corte":
        return section(), []
    if form == "formacao":
        return formation(), []
    if form == "organico":
        return organic(), []
    if state == "votos":
        return votes(), []
    return composition(state == "roma"), []
