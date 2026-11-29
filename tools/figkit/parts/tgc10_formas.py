"""Aula 10, chapter 3: the form of the distrato as three small multiples of one frame (CRAFT item 5).
Top cord = the contract, lower cord = its distrato; a seal marks a form. Forma livre: no seal either way; escritura
adopted voluntarily: the seal does not pass down; form required (arts. 108-109): the seal passes and binds."""
from . import svg as S
from . import tgc01_hand as H

W, HT, PW = 1083, 214, 330
Y1, Y2 = 40, 104


def seal(x, y, col=S.INK):
    return S.path(f'M{x - 6},{y - 6} h12 v12 h-12 Z', fill=S.PAPER, stroke=col, stroke_width=1.8)


def build(p):
    o = []
    frames = [('Forma livre', 'devolver mercadorias ou chaves já exprime o acordo', ''),
              ('Escritura voluntária', 'adotada na venda de um móvel, não obriga a distratar por escritura', ''),
              ('Forma exigida', 'o instrumento particular não basta', 'art. 108')]
    for i, (nm, gl, art) in enumerate(frames):
        x0 = 6 + i * (PW + 31)
        xa, xb, xs = x0 + 10, x0 + PW - 20, x0 + 160
        o += [H.cord(xa, xb, Y1, taper=22), H.cord(xa, xb, Y2, taper=22),
              H.mark(xa, Y1, S.DIF, solid=True), H.mark(xa, Y2, S.DIF, solid=True),
              H.gloss(xa, Y1 - 16, 'contrato', size=12.5), H.gloss(xa, Y2 - 16, 'distrato', size=12.5)]
        if i >= 1:
            o.append(seal(xs, Y1))
        if i == 2:
            o += [seal(xs, Y2), H.rule(f'M{xs},{Y1 + 8} V{Y2 - 8}', S.DIF, 2.0), H.art(xs + 12, 76, art)]
        if i == 1:
            o += [H.rule(f'M{xs},{Y1 + 8} V{Y1 + 22}', S.INK2, 1.0, '3 5'), H.rule(f'M{xs - 8},{Y1 + 30} H{xs + 8}', S.CONC, 2.2)]
        o += [H.name(x0, 152, nm), H.gloss(x0, 176, gl, size=13)] if i != 1 else \
              [H.name(x0, 152, nm), H.gloss(x0, 176, 'adotada na venda de um móvel,', size=13), H.gloss(x0, 196, 'não obriga a distratar por escritura', size=13)]
    return S.svg(W, HT, 'A forma do distrato segue a do contrato apenas quando a forma é exigida', o), []
