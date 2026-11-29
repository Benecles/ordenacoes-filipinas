"""Aula 10 hero variant 1: the knot plate. Eight small frames of one frame (a cord arriving at its end), laid out like a
page of a sailor's knot manual: the intro cord, the satisfied end, then the six ends that do not satisfy. Language: small multiples."""
from . import svg as S
from .tgc01_hand import cord, mark, name, gloss
from .tgc10_arvore import ends, LEAVES

W, H, CW, RH = 1084, 330, 271, 160


def build(p):
    o = []
    slots = [('intro', 'Extinção', 'fim do vínculo'), ('cumprimento', 'Satisfativa', 'cumprimento do programa')] + \
            [(k, nm, gl) for k, nm, gl, _ in LEAVES]
    for i, (k, nm, gl) in enumerate(slots):
        x, y = (i % 4) * CW + 6, 56 + (i // 4) * RH
        if k == 'intro':
            o += [cord(x, x + 200, y, taper=40), mark(x + 214, y, S.INK, r=6)]
        else:
            o.append(ends(k, x, x + 220, y))
        o += [name(x, y + 52, nm, col=S.DIF if k == 'cumprimento' else S.INK), gloss(x, y + 72, gl)]
    return S.svg(W, H, 'Extinção: o cumprimento e as seis pontas que não satisfazem, em quadros iguais', o), []
