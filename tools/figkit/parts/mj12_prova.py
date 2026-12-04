"""Prova de revisão do argumento de Hespanha. A palavra glosada recebe
rasura e a expressão ampliada entra na entrelinha.

Params: state (1: observação; 2: inferência; 3: revisão).
"""
from . import svg as S


def build(params):
    state = params["state"]
    body = []
    for y in (57, 113, 169, 225):
        body.append(S.line(24, y, 312, y, stroke=S.GRID, stroke_width=.7))
    body.append(S.line(36, 22, 36, 225, stroke=S.MUTED, stroke_width=.65))
    body.append(S.text(48, 49, "Trigo de Loureiro", size=18, family=S.SERIF))
    body.append(S.text(48, 78, "Ordenações e tradição romanística", size=16, family=S.SERIF,
                       font_style="italic"))
    if state >= 2:
        body.append(S.text(48, 157, "Recusa", size=21, family=S.SERIF))
        body.append(S.text(122, 157, "do programa pombalino", size=18, family=S.SERIF))
    if state == 3:
        body.append(S.path("M45 151 l68 -4 M55 133 l8 -8 l8 8", fill="none",
                           stroke=S.CONC, stroke_width=1.6))
        body.append(S.text(48, 108, "Inadequação ao contexto", size=20, family=S.SERIF,
                           fill=S.CONC, font_style="italic"))
        body.append(S.text(48, 210, "Lei citada no foro", size=18, family=S.SERIF, fill=S.DIF))
    return S.svg(336, 244, "Revisão da hipótese sobre a recepção brasileira", body), []
