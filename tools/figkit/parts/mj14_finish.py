"""A carta, as sedes e o fecho do currículo.

Cada rumo pode ser traçado na carta. No atlas, bandeiras vazadas marcam
propostas, um anel interrompido marca o curso que não abriu e pontos cheios
marcam os cursos criados. No tear, o fio liga as disciplinas ao quinto ano.
"""
from . import svg as S
from .mj14 import COAST, CITIES, atlas_city, atlas_position, caption, carta, italic, paper_path, port, route


ROUTES = [
    ("formacao", "Traçar a formação universitária",
     "Coimbra recebeu uma tradição de Bolonha e formou os juristas que organizaram o ensino no Império.", S.INK, None),
    ("cursos", "Traçar os cursos criados em 1827",
     "A Lei de 1827 criou os cursos jurídicos em São Paulo e Olinda.", S.DIF, None),
    ("rio", "Traçar o curso decretado para o Rio",
     "O curso do Rio não abriu. Seus Estatutos serviram às academias de São Paulo e Olinda.", S.CONC, "4 5"),
]


def carta_compacta(variant):
    bologna, coimbra = (791, 55), (659, 78)
    olinda, rio, paulo = (214, 99), (165, 152), (114, 182)
    marks = [bologna, coimbra, olinda, rio, paulo]
    out = [
        paper_path("M883 20l-28 8-32-5-29 10-35 2-18 10-26-1-12 9-17 3-11 11-18 3-8 14 8 13 22 4 15 11", color=S.GRID),
        paper_path("M42 74l34-12 30 8 22-3 22 8 23-4 25 14 16 14-3 14-25 19-19 18-30 12-23 20-12 23", color=S.GRID),
    ]
    if variant == "v3":
        paths = ("M791 55Q738 67 659 78", "M659 78Q382 43 214 99M659 78Q382 105 114 182",
                 "M659 78Q401 81 165 152")
    else:
        paths = ("M791 55Q721 68 659 78C575 81 513 87 446 116",
                 "M446 116Q325 77 214 99M446 116Q292 121 114 182",
                 "M446 116Q294 114 165 152")
        out.extend([
            S.line(446, 116, 358, 48, stroke=S.GRID, stroke_width=.7, stroke_dasharray="2 4"),
            S.line(446, 116, 412, 188, stroke=S.GRID, stroke_width=.7, stroke_dasharray="2 4"),
            port(446, 116),
        ])
    for (key, name, note, ink, dash), path in zip(ROUTES, paths):
        out.append(route(key, name, note, path, ink, dash))
    labels = [
        (791, 40, "Bolonha", S.INK), (659, 62, "Coimbra", S.INK),
        (214, 80, "Olinda", S.DIF), (180, 181, "Rio de Janeiro", S.CONC),
        (114, 209, "São Paulo", S.DIF),
    ]
    for (x, y), (lx, ly, name, ink) in zip(marks, labels):
        anchor = "start" if name == "Rio de Janeiro" else "middle"
        out.extend([port(x, y, ink, ink == S.DIF), caption(lx, ly, name, anchor=anchor, size=12)])
    out.extend([
        italic(184, 107, "1827", anchor="end", size=12, fill=S.DIF),
        italic(180, 198, "curso sem instalação", size=12, fill=S.CONC),
    ])
    return S.svg(900, 225, "De Bolonha e Coimbra às academias de São Paulo e Olinda", out)


ATLAS_STAGES = (
    ("1823 · Constituinte", ("universidade", "", "universidade e curso")),
    ("1823 · Projeto de Cairu", ("", "universidade proposta", "")),
    ("1825–1827 · Decreto e lei", ("curso criado", "curso sem instalação", "curso criado")),
)


def sedes(state):
    title, notes = ATLAS_STAGES[state - 1]

    def inset(x, y):
        return 23 + x * .66, 12 + y * .79

    coast = [inset(*atlas_position(*point)) for point in COAST]
    coast_path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in coast)
    out = [paper_path(coast_path, color=S.MUTED), caption(18, 25, title, size=17)]
    for lat in (-10, -15, -20, -25):
        _, y = inset(*atlas_city(-45, lat))
        out.append(S.line(25, y, 188, y, stroke=S.GRID, stroke_width=.65, stroke_dasharray="2 4"))
    for index, ((name, lon, lat, _, _), note) in enumerate(zip(CITIES, notes)):
        x, y = inset(*atlas_city(lon, lat))
        baseline = (93, 185, 267)[index]
        accent = S.CONC if index == 1 else S.DIF
        ink = accent if state == 3 else S.INK
        out.append(paper_path(f"M{x:.1f} {y:.1f}L190 {baseline - 5}H202", color=S.MUTED, weight=.8))
        if note and state == 3 and index == 1:
            out.append(S.circle(x, y, 5, fill=S.PAPER, stroke=ink, stroke_width=1.8, stroke_dasharray="3 2"))
        else:
            out.append(port(x, y, ink if note else S.MUTED, state == 3 and bool(note)))
        if note and state < 3:
            out.append(paper_path(f"M{x:.1f} {y - 5:.1f}v-17l12 4-12 4", color=ink, weight=1.4))
        out.append(caption(211, baseline, name, size=17))
        if note:
            out.append(italic(211, baseline + 21, note, size=17, fill=ink))
    return S.svg(370, 305, title, out)


def quinto():
    rows = (
        ("Coimbra", "Leis pátrias · interpretação e aplicação"),
        ("Cachoeira", "Hermenêutica · prática forense e extrajudicial"),
        ("Lei de 1827", "Economia Política · Teoria e Prática do Processo"),
    )
    out = [caption(22, 25, "Quinto ano", size=17)]
    for index, (name, work) in enumerate(rows):
        y = 67 + 63 * index
        ink = S.DIF if index == 2 else S.INK
        out.extend([
            S.line(30, y + 2, 30, y + 29, stroke=ink, stroke_width=1.5),
            S.line(30, y + 29, 352, y + 29, stroke=S.GRID, stroke_width=.8),
            port(30, y + 2, ink, index == 2),
            caption(46, y + 6, name, size=15),
            italic(46, y + 25, work, size=15),
        ])
    return S.svg(370, 233, "O quinto ano nos três programas", out)


def build(params):
    mode = params["mode"]
    if mode == "sedes":
        return sedes(params["state"]), []
    if mode == "quinto":
        return quinto(), []
    variant = params.get("variant", "v2")
    if params.get("portrait") or variant == "v1":
        return carta(params.get("portrait", False)), []
    return carta_compacta(variant), []
