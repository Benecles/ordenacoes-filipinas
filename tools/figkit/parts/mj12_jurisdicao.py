"""Carta jurisdicional dos recursos. Linhas firmes unem os percursos
americanos às Relações, e o traço interrompido situa a remessa a Lisboa.

Params: none. Diagrammatic routes, without a geographic distance scale.
"""
from . import svg as S


def build(_):
    body = []
    for d in ("M30 82 Q58 63 114 81", "M29 110 Q71 90 114 81",
              "M30 139 Q65 127 114 150", "M29 170 Q68 169 114 150"):
        body.append(S.path(d, fill="none", stroke=S.INK, stroke_width=1.2))
    for d in ("M114 81 Q198 57 306 60", "M114 150 Q224 162 306 60"):
        body.append(S.path(d, fill="none", stroke=S.CONC, stroke_width=1.4, stroke_dasharray="4 5"))
    for x, y in ((30, 82), (29, 110), (30, 139), (29, 170), (114, 81), (114, 150), (306, 60)):
        body.append(S.circle(x, y, 4 if x > 100 else 2.4, fill=S.PAPER, stroke=S.INK, stroke_width=1.2))
    for x, y, title in ((22, 54, "Comarcas"), (107, 108, "Relação da Bahia"),
                        (108, 179, "Relação do Rio"), (313, 26, "Casa da Suplicação")):
        body.append(S.text(x, y, title, size=16, family=S.SANS,
                           anchor="end" if x == 313 else None))
    body.append(S.text(247, 121, "Atlântico", size=17, family=S.SERIF,
                       fill=S.INK2, font_style="italic"))
    return S.svg(336, 204, "Circuito de recursos e remessa transatlântica", body), []
