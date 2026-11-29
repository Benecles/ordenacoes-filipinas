"""Aula 07 hero, variant 2: triptych, the same frame three times (letra, atos, solução). No params."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 250, 150


def build(p):
    o = []
    cols = [(0, 'Letra', 'art. 112 · intenção declarada'), (386, 'Atos', 'art. 113 · conjunto e execução'),
            (772, 'Solução', 'TJSP · AC 1000680')]
    for i, (x0, nm, art) in enumerate(cols):
        xa, xb = x0 + 56, x0 + 280
        o += [H.name(x0, 22, nm, col=S.INK), H.art(x0, 44, art),
              H.rule(f'M{x0},56 H{x0 + 310}', S.INK2, 0.5),
              H.name(xa, Y - 24, 'Renovação', col=S.INK2, anchor='middle'), H.name(xb, Y - 24, 'Preço', col=S.INK2, anchor='middle')]
        if i == 0:
            o += [H.rule(f'M{xa + 10},{Y} H{xb - 10}', S.INK2, 1.0, '2 5'), H.mark(xa, Y), H.mark(xb, Y),
                  H.gloss(x0, Y + 52, 'preço ligado à renovação')]
        elif i == 1:
            o += [H.cord(xa + 10, xb - 10, Y, taper=24), H.mark(xa, Y), H.mark(xb, Y)]
            for k, t in enumerate(['gestão', 'passivo', 'parcela', 'receitas']):
                tx = xa + 40 + k * 48
                o += [H.rule(f'M{tx},{Y + 14} V{Y + 26}', S.INK2, 0.5), H.gloss(tx, Y + 42, t, anchor='middle', size=12)]
            o += [H.gloss(x0, Y + 76, 'André já administra e recebe')]
        else:
            o += [H.rule(f'M{xa + 34},{Y - 12} V{Y + 12}', S.CONC, 2.0), H.cord(xa + 46, xb - 10, Y, taper=24),
                  H.mark(xa, Y), H.mark(xb, Y, solid=True), H.gloss(x0, Y + 52, 'efeito imediato, renovação não condiciona')]
    o += [H.rule(f'M{386 - 38},70 V{HT - 20}', S.INK2, 0.5), H.rule(f'M{772 - 38},70 V{HT - 20}', S.INK2, 0.5)]
    return S.svg(W, HT, 'Três quadros da mesma cláusula: a letra, os atos e a solução', o), []
