"""Aula 06 portrait hero (MOBILE.md §3): Time lanes turned vertical (Comprador & Empreendedora, arts. 476 & 477)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470
X1, X2 = 56, 156


def build(p):
    # Hatched blocked-demand band below art. 476 cut (y=196..304)
    hatch = [H.rule(f'M{X1 - 16},{yy} L{X2 + 16},{yy + 14}', S.CONC, 0.55) for yy in range(202, 296, 16)]
    o = [
        H.name(16, 18, 'Sinalagma · reciprocidade', col=S.INK, portrait=True),
        H.name(16, 46, 'Comprador', portrait=True),
        H.name(136, 46, 'Empreendedora', portrait=True),

        # Active vertical cord lanes down to art. 476 cut
        H.cord(62, 196, X1, amp=5.5, half=20, taper=16, portrait=True),
        H.cord(62, 196, X2, amp=5.5, half=20, taper=16, portrait=True),
        H.mark(X1, 62, S.INK, r=5.5),
        H.mark(X2, 62, S.INK, r=5.5),

        # Pale surviving cords inside blocked-demand zone
        '<g opacity="0.32">'
        + H.cord(196, 320, X1, amp=5.5, half=20, taper=16, portrait=True)
        + H.cord(196, 320, X2, amp=5.5, half=20, taper=16, portrait=True)
        + '</g>',
        '<g opacity="0.45">' + ''.join(hatch) + '</g>',

        # Horizontal orange art. 476 cut
        H.rule(f'M20,196 H{W - 16}', S.CONC, 2.2),
        H.art(196, 186, 'art. 476', col=S.CONC, portrait=True),
        H.gloss(196, 224, 'falta relevante', col=S.CONC, portrait=True),
        H.gloss(196, 242, 'obsta a exigência;', col=S.CONC, portrait=True),
        H.gloss(196, 260, 'a dívida permanece', col=S.INK2, portrait=True),

        # Art. 477 post-conclusion risk gate
        H.rule(f'M20,350 H{W - 16}', S.INK, 1.4),
        H.mark(X1, 350, S.INK, r=6.0),
        H.art(196, 340, 'art. 477', col=S.INK, portrait=True),
        H.gloss(16, 382, 'depois de concluído o contrato, risco', portrait=True),
        H.gloss(16, 400, 'superveniente permite suspender até', portrait=True),
        H.gloss(16, 418, 'cumprimento ou garantia suficiente', portrait=True),

        H.rule(f'M16,440 H{W - 16}', S.GRID, 0.9),
        H.gloss(W - 16, 458, 'sem escala de tempo', anchor='end', portrait=True),
    ]
    return S.svg(W, HT, 'Duas pistas contratuais sob os arts. 476 e 477 (versão vertical)', o), []
