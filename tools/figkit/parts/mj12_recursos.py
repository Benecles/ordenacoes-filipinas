"""Traçado dos recursos. Quatro percursos esquemáticos convergem nas duas
Relações. As linhas interrompidas marcam a remessa até Lisboa.
"""
from . import svg as S


def build(_):
    art = []
    for end in (100, 180):
        art.append(f'<g tabindex="0" class="rec12-g" aria-label="Relação, recursos até Lisboa">')
        for start in (end - 15, end + 15):
            art.append(S.circle(29, start, 2.5, fill=S.INK))
            art.append(S.path(f"M29 {start} Q63 {start} 118 {end}",
                              fill="none", stroke=S.INK, stroke_width=1))
        art.append(S.path(f"M118 {end} Q201 {end} 300 140",
                          fill="none", stroke=S.CONC, stroke_width=2, stroke_dasharray="4 5"))
        art.append(S.circle(118, end, 4, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))
        art.append(S.circle(118, end, 23, fill=S.PAPER, fill_opacity=0, pointer_events="all"))
        art.append("</g>")
    art.append(S.circle(300, 140, 5, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))
    for x, y, value, anchor in (
        (19, 53, "Comarcas", "start"),
        (130, 76, "Relação da Bahia", "start"),
        (147, 206, "Relação do Rio", "start"),
        (314, 39, "Casa da Suplicação", "end"),
    ):
        art.append(S.text(x, y, value, size=16, family=S.SANS, anchor=anchor))
    art.append(S.text(233, 144, "Atlântico", size=16, family=S.SERIF,
                      font_style="italic", anchor="end"))
    art.append(S.line(300, 47, 300, 131, stroke=S.MUTED, stroke_width=.7))
    return S.svg(326, 225, "Convergência de recursos e travessia até Lisboa", art), []
