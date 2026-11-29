"""Aula 09 hero variant 1 · REAL OBJECT: the turnbuckle on the cord (o vinculo re-tensioned).
Craft items: 1 weights, 2 leaders, 3 type, 4 gloss layer, 6 thread texture (the barrel's threads), 7 real object, 8 air, 9 surprise = a lower strand cut in orange (resolução) beside the retied one."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1000, 330, 150


def build(p):
    bx0, bx1 = 410, 590
    o = [H.cord(88, bx0 - 46, Y, amp=3, half=26, taper=24),                      # taut side: the cord tightened
         H.cord(bx1 + 46, W - 88, Y, amp=9, half=26, taper=24)]                   # slack side: still loose
    # eyes
    o += [S.circle(80, Y, 8, fill=S.PAPER, stroke=S.INK, stroke_width=1.8), S.circle(W - 80, Y, 8, fill=S.PAPER, stroke=S.INK, stroke_width=1.8)]
    # rods and thread (texture with meaning: where the turn takes up the slack)
    o += [H.rule(f'M{bx0 - 46},{Y} H{bx0 + 30}', S.INK, 1.0), H.rule(f'M{bx1 - 30},{Y} H{bx1 + 46}', S.INK, 1.0)]
    for i in range(9):
        x = bx0 - 40 + i * 6
        o.append(H.rule(f'M{x},{Y - 5} l4,10', S.INK2, 0.5))
        x2 = bx1 + 8 + i * 6
        o.append(H.rule(f'M{x2},{Y - 5} l4,10', S.INK2, 0.5))
    # the barrel: two outlines and open end rings (an object, no fill)
    o += [H.rule(f'M{bx0},{Y - 15} H{bx1} M{bx0},{Y + 15} H{bx1}', S.INK, 1.0),
          H.rule(f'M{bx0},{Y - 15} Q{bx0 - 12},{Y} {bx0},{Y + 15} M{bx1},{Y - 15} Q{bx1 + 12},{Y} {bx1},{Y + 15}', S.INK, 1.0),
          S.circle((bx0 + bx1) / 2, Y, 3, fill=S.PAPER, stroke=S.INK, stroke_width=1.0)]
    # leaders and names
    o += [H.rule(f'M{(bx0 + bx1) / 2},{Y - 15} V{Y - 70}', S.INK2, 0.5),
          H.name((bx0 + bx1) / 2, Y - 82, 'revisão', anchor='middle', size=13), H.gloss((bx0 + bx1) / 2, Y - 100, 'a intervenção exige uma causa jurídica', anchor='middle'),
          H.name(80, Y + 36, 'celebração', anchor='middle', size=11.5, col=S.INK2), H.name(W - 80, Y + 36, 'execução', anchor='middle', size=11.5, col=S.INK2),
          H.gloss(250, Y - 26, 'o cumprimento se torna possível', anchor='middle', col=S.INK2)]
    # the lower lane: the cord of the cut (resolução) and the retied one (modificação equitativa), each on a leader
    ly = 262
    o += [S.path(f'M{bx0 - 120},{ly} H{bx0 + 10}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          H.rule(f'M{bx0 + 24},{ly - 12} V{ly + 12}', S.CONC, 2.0),
          H.rule(f'M{bx0 + 44},{ly} H{bx0 + 110}', S.DIF, 2.0, '2 5'),
          H.name(bx0 - 120, ly + 30, 'resolução'), H.art(bx0 - 28, ly + 30, 'art. 478'),
          S.path(f'M{bx1 - 20},{ly} H{bx1 + 70}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          H.rule(f'M{bx1 + 70},{ly - 9} V{ly + 9} M{bx1 + 78},{ly - 9} V{ly + 9}', S.INK, 1.2),
          S.path(f'M{bx1 + 78},{ly} H{bx1 + 200}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          H.name(bx1 - 20, ly + 30, 'modificação equitativa'), H.art(bx1 + 192, ly + 30, 'art. 479')]
    return S.svg(W, HT, 'Revisão como esticador na corda do contrato: a resolução corta, a modificação equitativa reata', o), []
