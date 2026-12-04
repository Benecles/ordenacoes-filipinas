"""Coluna anotada. A linha firme conserva o direito pátrio. Marcas de
admissão e uma chave de precedência entram com a passagem correspondente.
"""
from . import svg as S


def build(params):
    state = params["state"]
    art = []

    def row(y, title, notes, tone=S.INK):
        art.append(S.text(42, y, title, size=17, family=S.SANS, fill=tone))
        for index, note in enumerate(notes, start=1):
            art.append(S.text(42, y + index * 19, note, size=15,
                              family=S.SERIF, font_style="italic", fill=S.INK2))

    height = (84, 157, 307)[state - 1]
    art.append(S.line(25, 29, 25, height - 17, stroke=S.MUTED, stroke_width=1))
    row(35, "Direito pátrio", ("Estilos por assento da Suplicação",))
    art.append(S.circle(25, 29, 4, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))
    if state >= 2:
        row(104, "Costume", ("Boa razão · mais de cem anos", "Em conformidade com a lei"))
        for y in (99, 118, 137):
            art.append(S.line(20, y, 30, y, stroke=S.CONC, stroke_width=1.5))
    if state == 3:
        row(183, "Leis modernas", ("Política e economia", "Comércio e navegação"), S.DIF)
        row(269, "Direito romano", ("Subsidiário sob a boa razão",))
        art.append(S.path("M17 177 H11 V263 H17", fill="none", stroke=S.DIF, stroke_width=2))
        art.append(S.circle(25, 263, 4, fill=S.PAPER, stroke=S.INK, stroke_width=1.5))
    return S.svg(326, height, "Entrada das fontes no regime de 1769", art), []
