"""Aula 07 portrait hero (MOBILE.md §3): The strand let go folded vertically for 350px phone width."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470
CX = 60


def build(p):
    # Main interpretive cord descending through 4 stages; loose literal strand peels off cleanly in the gap between Art. 112 and Art. 113
    loose = f'M{CX},96 C{CX + 18},118 {CX + 50},126 {CX + 86},134'
    stages = [
        (46, 'Art. 112', 'intenção declarada, sentido comum', S.INK, False),
        (194, 'Art. 113', 'boa-fé, usos e conjunto contratual', S.DIF, False),
        (294, 'Atos de André', 'gestão, passivo, parcela e receitas', S.INK, False),
        (392, 'Solução · TJSP', 'efeito imediato (sem condição)', S.DIF, True),
    ]
    o = [
        H.cord(46, 392, CX, amp=6.5, half=22, taper=24, portrait=True),
        '<g opacity="0.45">'
        + H.rule(loose, S.DIF, 1.8, dash='4 4')
        + '</g>',
        H.gloss(CX + 92, 130, 'letra solta:', col=S.CONC, portrait=True),
        H.gloss(CX + 92, 148, 'não condiciona', col=S.CONC, portrait=True),
    ]
    for y, title, sub, col, solid in stages:
        o += [
            H.mark(CX, y, col, solid=solid, portrait=True),
            H.leader(CX + 10, y, CX + 30, y, col=col),
            H.name(CX + 36, y - 4, title, col=col, portrait=True),
            H.gloss(CX + 36, y + 16, sub, portrait=True),
        ]
    o += [
        H.rule(f'M16,422 H{W - 16}', S.GRID, 0.9),
        H.gloss(16, 442, 'a conduta das partes conduz a leitura do texto', portrait=True),
    ]
    return S.svg(W, HT, 'O fio solto da interpretação contratual (versão vertical)', o), []
