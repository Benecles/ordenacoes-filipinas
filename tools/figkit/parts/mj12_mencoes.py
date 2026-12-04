"""Menções contadas nos manuais. Cada ponto é uma referência à lei,
e o interior cheio identifica as ligadas ao costume.

Params: none. Moraes Carvalho 3/4 e Ribas 5/9, Flores e Sliwka, p. 549.
"""
from . import svg as S


def build(_):
    art = []
    for name, total, usos, y in (("Moraes Carvalho", 4, 3, 69), ("Ribas", 9, 5, 138)):
        art.append(f'<g tabindex="0" class="men12-g" aria-label="{name}: {usos} de {total} menções ao costume">')
        art.append(S.text(20, y - 21, name, size=17, family=S.SANS))
        for order in range(total):
            art.append(S.circle(26 + order * 30, y, 6, stroke=S.INK, stroke_width=1.3,
                                fill=S.INK if order < usos else S.PAPER))
        art.append(S.text(314, y + 5, f"{usos}/{total}", size=15, family=S.MONO, anchor="end"))
        art.append(S.rect(12, y - 38, 312, 58, fill=S.PAPER, opacity=0))
        art.append("</g>")
    art.append(S.line(20, 169, 315, 169, stroke=S.GRID, stroke_width=.8))
    art.append(S.circle(26, 190, 4.5, fill=S.INK))
    art.append(S.text(40, 195, "menção ao costume", size=16, family=S.SERIF, font_style="italic"))
    return S.svg(336, 216, "Proporção de menções dedicadas ao costume", art), []
