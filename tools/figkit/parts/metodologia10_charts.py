"""Soundings distinguish how rules are found. A tide chart sets both sets of
dates on one scale. Across the mirror, a common axis tests who directs the
offices. The town plan keeps its plaza when streets have to bend."""
from . import svg as S
from .metodologia10 import label, pen, perspective


def dot(x, y, tone=S.INK, weight=1):
    return S.circle(x, y, 4, fill=S.PAPER, stroke=tone, stroke_width=weight)


def soundings(state):
    out = [pen("M24 67 H360", S.MUTED)]
    names = ("Partidas", "Domat", "Código projetado")
    shapes = (
        "M-27 100 V156 M0 100 V156 M27 100 V156",
        "M0 73 V100 M0 100 L-27 156 M0 100 V156",
        "M0 73 V91 M0 91 L-19 117 M0 91 L19 117 M-19 117 L-28 156 M-19 117 L-8 156 M19 117 L8 156 M19 117 L28 156",
    )
    for index, (x, name, shape) in enumerate(zip((63, 185, 308), names, shapes), 1):
        active = index == state
        tone, weight = (S.INK, 2) if active else (S.MUTED, 1)
        out += [label(x, 42, name, size=16, anchor="middle"), dot(x, 67, tone, weight),
                f'<g transform="translate({x} 0)">', pen(shape, tone, weight)]
        terminals = (-28, -8, 8, 28) if index == 3 else (-27, 0, 27)
        out.extend(pen(f"M{end-6} 156 h12", tone, 1) for end in terminals)
        if index == 2:
            out.append(pen("M0 100 Q27 117 27 156", S.CONC if active else S.MUTED, 1.3,
                           stroke_dasharray="3 4"))
        out.append("</g>")
    terms = ("Matérias reunidas", "Abertura à equidade", "Regras derivadas")
    out.append(S.text(185, 196, terms[state-1], size=17, family=S.SERIF, anchor="middle", font_style="italic"))
    return S.svg(382, 210, "Três sondagens da ordem jurídica", out)


def tide():
    dates = ((1563, "Cano", False), (1597, "Suárez", False), (1628, "Descartes escreve", True),
             (1659, "Izquierdo", False), (1701, "Regras publicadas", True))
    centre = 195
    y_end = 269
    out = [label(91, 25, "Continental", size=17, anchor="middle", weight=600),
           label(303, 25, "Hispânica", size=17, anchor="middle", weight=600),
           pen(f"M{centre} 40 V{y_end+12}", S.MUTED)]
    for year, name, west in dates:
        y = 57 + (year - 1563) * 1.5
        edge = 29 if west else 359
        anchor = "end" if west else "start"
        out += ['<g class="mj10-tick" tabindex="0" role="button">',
                S.line(centre, y-3, edge, y-3, stroke=S.INK, stroke_opacity=0,
                       stroke_width=46, pointer_events="stroke"),
                pen(f"M{centre} {y} H{edge}", S.MUTED, .8, class_="mj10-tick-line"),
                dot(edge, y, weight=1.5), dot(centre, y, S.MUTED),
                label(centre + (-19 if west else 19), y-8, name, size=16, anchor=anchor),
                S.text(centre + (12 if west else -12), y+5, year, size=15,
                       anchor="start" if west else "end"), "</g>"]
    return S.svg(388, 286, "Dois ritmos de elaboração e circulação de obras", out)


def mirror(state):
    out = [pen("M193 46 V203", S.MUTED),
           label(93, 26, "Ofícios", size=17, anchor="middle", weight=600),
           label(293, 26, "Oficinas", size=17, anchor="middle", weight=600)]
    left = (S.INK, 2) if state in (1, 3) else (S.MUTED, 1)
    right = (S.INK, 2) if state in (2, 3) else (S.MUTED, 1)
    out += [pen("M43 176 Q40 100 93 104 Q146 100 143 176 Q93 200 43 176 M43 176 Q93 138 143 176 M93 104 V153", *left),
            pen("M293 63 V110 M243 176 V110 H343 V176 M293 110 V176", *right)]
    out.extend(dot(x, y, *left) for x, y in ((43, 176), (93, 104), (93, 153), (143, 176)))
    out.extend(dot(x, y, *right) for x, y in ((243, 176), (293, 63), (293, 176), (343, 176)))
    out += [label(93, 218, "Porlier", size=16, anchor="middle"),
            label(293, 218, "Intendências", size=16, anchor="middle")]
    return S.svg(386, 236, "Porlier distribui competências e as Intendências ligam oficinas ao centro", out)


def build(p):
    mode = p["mode"]
    if mode == "tide":
        return tide(), []
    state = p["state"]
    if mode == "perspective":
        drawing = perspective(state).replace("Traçado condicionado pelo relevo", "Ruas e relevo")
    else:
        drawing = {"soundings": soundings, "mirror": mirror}[mode](state)
    return drawing, []
