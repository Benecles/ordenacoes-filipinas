"""Aula 12 opening chart: Lisbon and Brazil at one scale per viewport.

Natural Earth coastlines are clipped at the frame after projection. The
two arrows compare the effects discussed in the lesson, rather than voyages.
"""
from ..mj_atlas import Frame
from . import svg as S
from .mj05_circuito import T, arc, pin
from .mj12_mapa import LIS, ground


def build(params):
    portrait = bool(params.get("portrait"))
    width, height = (343, 500) if portrait else (1000, 430)
    map_width, map_height = (width, 343) if portrait else (720, height)
    chart = Frame(map_width, map_height, -44 if portrait else -40,
                  8 if portrait else 9, 3.83 if portrait else 5.05)
    out = [
        '<desc>Mapa com o norte no alto. Dois traços de Lisboa à costa brasileira comparam o alcance da reforma e o uso da lei no foro.</desc>',
        S.rect(0, 0, width, height, fill=S.PAPER),
        ground(chart),
    ]
    label_size = 13 if portrait else 16
    out += [
        T(*chart.xy(-59, -9), "Brasil", size=label_size + 1, anchor="middle", fam=S.SERIF, italic=True),
        T(*chart.xy(-44, 34), "ATLÂNTICO", size=label_size - 1, anchor="middle", fam=S.MONO, fill=S.INK2, ls=".16em"),
        T(11, chart.xy(0, 0)[1] - 6, "Equador", size=label_size - 3, fam=S.MONO, fill=S.INK2),
        S.path("M30 50V28M25 34L30 28L35 34", fill="none", stroke=S.INK, stroke_width=1.15),
        T(30, 21, "N", size=10, fam=S.MONO, anchor="middle"),
    ]

    lisbon = chart.xy(*LIS)
    out += [
        pin(*lisbon, S.INK, r=5),
        T(lisbon[0] - 10, lisbon[1] - 8, "Lisboa · 1769", size=label_size, anchor="end", weight="650"),
    ]
    x, y = (16, map_height + 11) if portrait else (750, 35)
    out += [
        S.line(0, map_height, width, map_height, stroke=S.INK2, stroke_width=.8) if portrait
        else S.line(map_width, 0, map_width, height, stroke=S.INK2, stroke_width=.8),
        S.text(x, y + 14, "A LEI DA BOA RAZÃO", family=S.MONO, size=11 if portrait else 13,
               fill=S.INK2, letter_spacing=".08em"),
    ]
    routes = [
        ("programa", "c2", "Programa de Pombal", "Alcance limitado no Brasil",
         S.CONC, (-42, -21), .12, "6 5"),
        ("lei", "c4", "Lei no foro", "Respaldo para fontes já usadas",
         S.DIF, (-36, -10), -.16, None),
    ]
    for index, (key, target, title, gloss, tone, destination, bend, dash) in enumerate(routes):
        row = y + (25 + 57 * index if portrait else 58 + 108 * index)
        tip = chart.xy(*destination)
        out.append(f'<a href="#{target}" tabindex="0" data-thread="{key}" aria-label="{title} · {gloss}">')
        out += arc(lisbon, tip, bend, tone, 18, heads=(0, 0), opacity=0)
        out += arc(lisbon, tip, bend, tone, 2.4, dash=dash, trim=(6, 2), cls="rota12-rumo", hs=6)
        out += [
            S.rect(x - 4, row, width - x if portrait else 233, 49 if portrait else 72,
                   fill=S.PAPER, opacity=0),
            S.line(x, row + 15, x + 30, row + 15, stroke=tone, stroke_width=2.5,
                   stroke_dasharray=dash, stroke_linecap="round"),
            S.text(x + 41, row + 20, title, family=S.SANS, size=14 if portrait else 16, weight="650"),
            S.text(x + 41, row + 40, gloss, family=S.SERIF, size=13 if portrait else 14, fill=S.INK2),
            "</a>",
        ]
    if not portrait:
        out += [
            S.line(x, 326, width - 25, 326, stroke=S.GRID, stroke_width=1),
            S.text(x, 352, "Os traços comparam efeitos da lei", family=S.SERIF, size=14, fill=S.INK2),
            S.text(x, 371, "em Portugal e no Brasil.", family=S.SERIF, size=14, fill=S.INK2),
        ]
    out.append(S.rect(.7, .7, width - 1.4, height - 1.4, fill="none", stroke=S.INK, stroke_width=1.4,
                      pointer_events="none"))
    return S.svg(width, height, "A Lei da Boa Razão entre Lisboa e o Brasil", out).replace(
        'role="img"', 'role="group"', 1
    ), []
