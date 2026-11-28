"""Utility lines, not a rent scale: Martins-Costa pp.38-39. Full / partial / impeded are the source's
distinctions; partial has no quantity (a broken end, never a fraction of the rent)."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import strand


def build(p):
    out = []
    for i, (label, kind) in enumerate([('Vestuário', 'impedida'), ('Banco', 'parcial'), ('Farmácia', 'integral')]):
        y = 48 + i * 112
        out.append(name(20, y, label, size=13))
        out.append(rule(f'M20,{y+22} H330', S.MUTED, 1))
        out.append(mark(20, y + 22, S.INK, r=4))
        if kind == 'integral':
            out.append(cord(20, 326, y + 46, amp=6, half=22, taper=28))
        elif kind == 'parcial':
            out.append(cord(20, 150, y + 46, amp=6, half=22, taper=28))
            out.append(strand(f'M150,{y+46} C162,{y+46} 166,{y+38} 180,{y+40}', light=True))
        else:
            out.append(rule(f'M20,{y+46} H330', S.CONC, 1.2, '2 6'))
        out.append(gloss(20, y + 76, 'Fruição ' + kind, size=17))
    out.append(gloss(20, 398, 'A posse subsiste nas três lojas.', size=17))
    return S.svg(360, 420, 'Posse e fruição: vestuário, banco e farmácia; sem escala quantitativa', out), []
