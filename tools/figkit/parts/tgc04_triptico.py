"""Aula 04, chapter 4: the three kinds of preliminar as small multiples of one frame (CRAFT item 5).
bilateral = both ends held; unilateral = one end held, one free; opcao = one end held, the other waits inside a window of prazo."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y, PW = 1083, 150, 50, 330


def build(p):
    o = []
    for i, (nm, gl, art) in enumerate([('Bilateral', 'obriga ambas as partes', ''),
                                      ('Unilateral', 'obriga apenas uma delas', ''),
                                      ('Opção', 'exercer a faculdade no prazo', 'art. 466')]):
        x0 = 6 + i * (PW + 31)
        x1 = x0 + PW - 20
        o += [H.cord(x0 + 10, x1 - 10, Y, taper=22)]
        o += [H.mark(x0 + 10, Y, S.DIF, solid=True), H.mark(x1 - 10, Y, S.DIF, solid=(i == 0))]
        if i == 1:
            o.append(H.rule(f'M{x1 - 10},{Y - 14} V{Y + 14}', S.CONC, 2.0))
        if i == 2:
            o += [H.bracket(x0 + 90, x1 - 60, Y - 22, up=True)]
            o.append(H.art(x0 + 90, Y - 36, art))
        o += [H.name(x0, 104, nm), H.gloss(x0, 128, gl)]
    return S.svg(W, HT, 'Preliminar bilateral, unilateral e opção: quem fica preso', o), []
