"""Aula 04 portrait hero (MOBILE.md §3): The Ilha Plaza lease sheet folded to fit a phone hand (350px)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 496


def build(p):
    sx, sw, sy, sh = 24, 302, 78, 326
    # Hairline lease text lines
    lines = [H.rule(f'M{sx + 18},{sy + 28 + i * 22} H{sx + sw - 18}', S.GRID, 0.9) for i in range(9)]
    # Torn zigzag counterfoil at bottom of the lease sheet
    pts = ' '.join(f'L{sx + i * 15},{sy + sh - 34 + (6 if i % 2 else 0)}' for i in range(1, 21))
    zig = f'M{sx},{sy + sh - 34} ' + pts

    o = [
        # Preliminar cord stitched into top of the sheet
        H.cord(14, sy + 18, 76, amp=5.5, half=18, taper=14, portrait=True),
        H.mark(76, 14, S.INK, portrait=True),
        H.name(96, 18, 'Preliminar', portrait=True),
        H.gloss(96, 36, 'dever de celebrar o definitivo', portrait=True),

        # Flat lease sheet outline
        H.rule(f'M{sx},{sy + sh} V{sy} H{sx + sw} V{sy + sh}', S.INK, 1.2),
        *lines,

        # Beneficiário rising at top-right of the sheet (label cleanly to the left of the circle)
        H.rule(f'M{sx + sw - 22},{sy} V{sy - 20}', S.DIF, 1.6),
        H.mark(sx + sw - 22, sy - 20, S.DIF, r=5.5),
        H.name(sx + sw - 34, sy - 16, 'Beneficiário', col=S.DIF, anchor='end', portrait=True),

        # Clause title inside sheet
        H.gloss(sx + 18, sy + 52, 'locação da loja · Ilha Plaza', col=S.INK, portrait=True),

        # Blue blank for Pessoa a declarar
        H.rule(f'M{sx + 18},{sy + 146} H{sx + 178}', S.DIF, 2.2),
        H.name(sx + 18, sy + 168, 'Pessoa a declarar', col=S.DIF, portrait=True),
        H.gloss(sx + 18, sy + 186, 'assume desde a celebração', portrait=True),

        # Fato de terceiro dashed line with orange cut
        H.rule(f'M{sx + 18},{sy + 220} H{sx + 170}', S.INK, 1.3, dash='4 4'),
        H.rule(f'M{sx + 102},{sy + 208} V{sy + 232}', S.CONC, 2.2),
        H.mark(sx + 170, sy + 220, S.INK, r=5.5),
        H.name(sx + 18, sy + 246, 'Fato de terceiro', portrait=True),
        H.gloss(sx + 18, sy + 266, 'recusa: responde quem prometeu', col=S.CONC, portrait=True),

        # Torn counterfoil for Arras (clean air below Fato de terceiro)
        H.rule(zig, S.INK2, 1.0),
        H.rule(f'M{sx + 74},{sy + sh - 22} V{sy + sh + 16}', S.INK, 1.2),
        H.name(sx + 86, sy + sh + 4, 'Arras', portrait=True),
        H.gloss(sx + 86, sy + sh + 22, 'entrega do sinal (arts. 417–420)', portrait=True),
    ]
    return S.svg(W, HT, 'Folha da locação Ilha Plaza com os cinco institutos da Aula 04 (versão vertical)', o), []
