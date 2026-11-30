"""Aula 03 portrait hero (MOBILE.md §3): The good-faith band folded vertically for 350px phone width."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470
CX = 62


def build(p):
    # Vertical boa-fé band (hatched parallel hairlines) running the full height
    band = [H.rule(f'M{CX - 26},24 V{HT - 20}', S.DIF, 0.8),
            H.rule(f'M{CX + 26},24 V{HT - 20}', S.DIF, 0.8)]
    for yy in range(32, HT - 24, 18):
        band.append(H.rule(f'M{CX - 24},{yy} L{CX + 24},{yy + 10}', S.DIF, 0.45))

    stages = [
        (64, 'Tratativas', 'Asti / CBD · ruptura injusta', S.CONC, False),
        (152, 'Proposta', 'sem termos essenciais, não vincula', S.INK, False),
        (240, 'Aceitação', 'o vínculo contratual se forma', S.DIF, True),
        (328, 'Execução', 'deveres anexos de lealdade', S.INK, False),
        (416, 'Após cumprir', 'pós-eficácia · a faixa continua', S.DIF, False),
    ]
    o = [
        H.name(16, 16, 'Faixa de boa-fé objetiva', col=S.DIF, portrait=True),
        '<g opacity="0.35">' + ''.join(band) + '</g>',
        H.cord(64, 416, CX, amp=6.5, half=22, taper=24, portrait=True),
    ]
    for y, title, sub, col, solid in stages:
        o += [
            H.mark(CX, y, col, solid=solid, portrait=True),
            H.leader(CX + 10, y, CX + 34, y, col=col),
            H.name(CX + 40, y - 3, title, col=col, portrait=True),
            H.gloss(CX + 40, y + 16, sub, portrait=True),
        ]
    return S.svg(W, HT, 'A faixa de boa-fé objetiva nas etapas da formação (versão vertical)', o), []
