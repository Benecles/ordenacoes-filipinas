"""Aula 05 portrait hero (MOBILE.md §3): Classification ledger folded into 5 crisp phone rows (350px)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 470


def build(p):
    rows = [
        ('Doação pura', 'vantagem sem encargo', 'interpretação estrita · benefício não se amplia', True, False),
        ('Lotes de Vandir', 'preço e lotes definidos', 'vícios redibitórios · evicção', False, False),
        ('Integralização', 'imóvel por quotas', 'vícios redibitórios · evicção', False, False),
        ('Swap', 'oscilação assumida', 'oneroso com álea assumida', False, True),
        ('Projeto de loteria', 'remuneração incerta', 'oneroso com álea assumida', False, True),
    ]
    o = [H.name(16, 20, 'Classificação · regime do vínculo', col=S.INK2, portrait=True)]
    for i, (title, sub, regime, is_orange, is_alea) in enumerate(rows):
        y = 58 + i * 82
        o.append(H.rule(f'M16,{y - 22} H{W - 16}', S.GRID, 1.0))
        if is_orange:
            o += [
                H.rule(f'M22,{y + 18} H280', S.DIF, 2.0),
                H.mark(280, y + 18, S.CONC, solid=True, r=5.5),
            ]
        else:
            o += [
                H.cord(22, 280, y + 18, amp=4.5, half=20, taper=18),
                H.mark(280, y + 18, S.DIF if is_alea else S.INK, solid=True, r=5.5),
            ]
        o += [
            H.name(16, y - 2, title, portrait=True),
            H.gloss(176, y - 2, sub, portrait=True),
            H.gloss(16, y + 42, regime, col=S.CONC if is_orange else S.INK2, portrait=True),
        ]
    return S.svg(W, HT, 'Livro-razão das classificações contratuais (versão vertical)', o), []
