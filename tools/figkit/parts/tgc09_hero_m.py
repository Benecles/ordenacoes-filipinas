"""Aula 09 portrait hero (MOBILE.md §3): Tension gauge on the cord folded cleanly for 350px phone width."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 430
CX = 175


def build(p):
    # Stippled/hatched álea normal zone in the middle band (y=142..262)
    hatch = [H.rule(f'M28,{yy} H{W - 28}', S.DIF, 0.45, dash='3 5') for yy in range(152, 258, 16)]
    o = [
        # Lesão: starts off-axis from birth (top)
        H.name(16, 22, 'Lesão · já na assinatura', col=S.CONC, portrait=True),
        H.art(16, 40, 'art. 157', col=S.CONC, portrait=True),
        H.gloss(16, 60, 'desequilíbrio nasce com o contrato', col=S.CONC, portrait=True),
        H.rule(f'M{CX - 84},82 C{CX - 60},106 {CX - 22},116 {CX},130', S.CONC, 2.0, dash='4 4'),
        H.mark(CX - 84, 82, S.CONC, solid=True, r=6.0),

        # Álea normal band
        H.rule(f'M20,142 H{W - 20}', S.DIF, 1.2),
        H.rule(f'M20,262 H{W - 20}', S.DIF, 1.2),
        '<g opacity="0.5">' + ''.join(hatch) + '</g>',
        H.cord(142, 262, 68, amp=6.5, half=20, taper=16, portrait=True),
        H.name(108, 186, 'Álea normal', col=S.DIF, portrait=True),
        H.art(108, 204, 'art. 421-A, III', col=S.DIF, portrait=True),
        H.gloss(108, 226, 'oscilações incluídas', portrait=True),
        H.gloss(108, 244, 'no programa do negócio', portrait=True),

        # Imprevisão / Onerosidade excessiva leaving the band (bottom)
        H.rule('M68,262 C68,312 132,334 218,348', S.CONC, 2.2),
        H.mark(218, 348, S.CONC, solid=True, r=6.0),
        H.name(16, 376, 'Onerosidade excessiva', col=S.CONC, portrait=True),
        H.art(16, 394, 'arts. 478–480 · art. 317', col=S.CONC, portrait=True),
        H.gloss(16, 414, 'evento superveniente rompe a faixa', col=S.CONC, portrait=True),
    ]
    return S.svg(W, HT, 'Faixa da álea normal, lesão e onerosidade excessiva (versão vertical)', o), []
