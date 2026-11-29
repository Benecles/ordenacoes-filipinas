"""Aula 10 hero variant 3: the wheel. The satisfied cord runs straight through, tied off at the right; at one node on it,
the six ends that do not satisfy spoke out around it, each as what happens to the strands. Language: rose / radial."""
import math
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import ends, LEAVES, square

W, H, CX, CY = 1084, 400, 372, 200
ANG = [-132, -90, -48, 48, 90, 132]


def build(p):
    o = [cord(30, CX - 8, CY, taper=34), mark(CX, CY, S.INK, r=6.5),
         cord(CX + 10, 1000, CY, taper=34), square(1012, CY, S.DIF),
         name(30, CY - 28, 'Extinção'), gloss(30, CY + 36, 'fim do vínculo'),
         name(1012, CY - 26, 'Satisfativa', col=S.DIF, anchor='end'), gloss(1012, CY + 36, 'cumprimento do programa', anchor='end')]
    for a, (k, nm, gl, _) in zip(ANG, LEAVES):
        r0, r1 = 24, 124
        o.append(f'<g transform="rotate({a} {CX} {CY})">' + ends(k, CX + r0, CX + r1, CY) + '</g>')
        t = math.radians(a)
        tx, ty = CX + math.cos(t) * (r1 + 20), CY + math.sin(t) * (r1 + 20)
        anc = 'end' if math.cos(t) < -0.3 else ('start' if math.cos(t) > 0.3 else 'middle')
        dy = -16 if math.sin(t) < 0 else 22
        o += [name(tx, ty + dy - 2, nm, anchor=anc, col=S.CONC if k == 'resolucao' else S.INK),
              gloss(tx, ty + dy + 16, gl, anchor=anc, size=12.5)]
    return S.svg(W, H, 'Extinção: o cumprimento atravessa o nó e seis fins irradiam dele', o), []
