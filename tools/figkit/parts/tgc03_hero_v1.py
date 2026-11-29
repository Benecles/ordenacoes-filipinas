"""Aula 03 hero studio v1: small multiples. The same frame four times (tratativas, proposta, aceitação, execução);
the boa-fé band is already there in frame 1, before any cord exists. Hand: tgc01_hand, tgc03_mao."""
from . import svg as S
from . import tgc01_hand as H
from . import tgc03_mao as M

W, HT = 1000, 250
FW, GAP = 226, 32
Y = 132


def build(p):
    o = []
    frames = [('b0', 'Tratativas', 'Asti / CBD · ruptura'), ('b1', 'Proposta', 'sem termos essenciais, não há proposta'),
              ('b2', 'Aceitação', 'o vínculo se forma'), ('b3', 'Execução', 'Consórcio · confiança · art. 187')]
    for i, (k, n, g) in enumerate(frames):
        x0 = 18 + i * (FW + GAP)
        x1 = x0 + FW
        b = [H.rule(f'M{x0},{Y - 52} H{x1}', S.INK2, 0.8), H.rule(f'M{x0},{Y + 52} H{x1}', S.INK2, 0.8),
             H.name(x0, 40, n, size=13), H.gloss(x0, 62, g, size=12.5)]
        if i == 0:
            b += M.strands(x0, x1 - 70, Y, gap=34, w=2.0) + M.cut(x1 - 40, Y, h=44)
        elif i == 1:
            b += [H.rule(f'M{x0},{Y} H{x1 - 40}', S.DIF, 2.0), H.mark(x0, Y), H.name(x0, Y + 30, 'Proponente', size=11.5),
                  H.rule(f'M{x1 - 34},{Y} H{x1}', S.INK2, 1.0, '2 5'), H.mark(x1, Y, r=5), H.name(x1, Y + 30, 'Oblato', anchor='end', size=11.5)]
        elif i == 2:
            b += [H.rule(f'M{x0},{Y} H{x0 + 90}', S.DIF, 2.0),
                  S.path(f'M{x0},{Y + 30} C{x0 + 50},{Y + 30} {x0 + 40},{Y} {x0 + 90},{Y}', fill='none', stroke=S.DIF, stroke_width=2, opacity='0.5'),
                  H.cord(x0 + 90, x1, Y, taper=16, half=18), H.mark(x0 + 90, Y, solid=True)]
        else:
            b += [H.cord(x0, x1 - 50, Y, taper=16, half=18), H.mark(x1 - 50, Y, r=5.5)] + M.cut(x0 + 120, Y - 40, h=0)[:0]
            b += [H.rule(f'M{x0 + 120},{Y - 52} V{Y - 40}', S.CONC, 2.0), H.art(x0 + 128, Y - 34, 'art. 187', col=S.CONC)]
        o.append(H.wire(k, n, b))
        if i < 3:
            o.append(H.rule(f'M{x1 + GAP / 2},84 V{Y + 70}', S.INK2, 0.5))
    o += [H.name(18, Y + 80, 'Boa-fé objetiva', size=11.5, col=S.INK2), H.gloss(160, Y + 80, 'a faixa corre antes, durante e depois do cordão', size=13)]
    return S.svg(W, HT, 'Quatro quadros do mesmo cordão, cada um dentro da faixa da boa-fé', o), []
