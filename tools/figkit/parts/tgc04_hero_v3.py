"""Aula 04 hero variant 3: the real object, the lease of the Ilha Plaza store as a ruled sheet seen flat.
Text drawn as hairline strokes; a gap where the person to be declared will be written; a torn counterfoil at the foot;
the cord stitched through the binding and leaving dashed to the definitive. Language: real object (craft 7)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = 1084, 320


def build(p):
    X0, X1, T, B = 250, 760, 28, 292
    o = [H.rule(f'M{X0},{T} H{X1}', S.INK, 1.0), H.rule(f'M{X0},{T} V{B}', S.INK2, 0.5), H.rule(f'M{X1},{T} V{B - 36}', S.INK2, 0.5)]
    # torn foot: zigzag lower edge
    zz = ''.join(f' L{X1 - 20 - i * 20},{B - 36 + (8 if i % 2 == 0 else 0)}' for i in range(0, 25))
    o.append(H.rule(f'M{X1},{B - 36}' + zz.replace(f' L{X0 - 10},', f' L{X0},'), S.INK2, 0.8))
    # lines of text as hairlines
    for k, y in enumerate(range(62, 190, 18)):
        end = X1 - 40 - (60 if k % 3 == 2 else 0)
        o.append(H.rule(f'M{X0 + 30},{y} H{end}', S.INK2, 0.5))
    # the blank: a gap in a line filled by a thicker underline = who will occupy the position
    o += [H.rule(f'M{X0 + 30},218 H{X0 + 190}', S.INK2, 0.5), H.rule(f'M{X0 + 200},220 H{X0 + 340}', S.DIF, 2.0),
          H.rule(f'M{X0 + 350},218 H{X1 - 40}', S.INK2, 0.5)]
    o += [H.name(X1 + 20, 214, 'pessoa a declarar', col=S.DIF), H.gloss(X1 + 20, 234, 'assume desde a celebração'),
          H.rule(f'M{X0 + 340},222 L{X1 + 12},212', S.DIF, 0.5)]
    # the cord stitched through the binding on the left, leaving dashed to the definitivo
    o += [H.cord(60, X0 + 40, 120, taper=30), H.mark(60, 120, S.DIF), H.rule(f'M{X0 + 40},120 H{X0 + 120}', S.INK, 2.0),
          H.name(60, 150, 'preliminar'), H.gloss(60, 170, 'dever de celebrar o definitivo')]
    # beneficiario: a hairline leaves the sheet upward, to a third outside
    o += [H.rule(f'M{X1 - 120},{T}  V8', S.DIF, 2.0), H.mark(X1 - 120, 6, S.DIF),
          H.name(X1 - 104, 10, 'beneficiário', col=S.DIF), H.gloss(X1 - 104, 28, '') if False else '']
    # arras: the counterfoil
    o += [H.rule(f'M{X0 + 120},{B - 28} V{B - 4}', S.INK, 1.2),
          H.name(X0 + 136, B - 8, 'arras'), H.gloss(X0 + 190, B - 8, 'entrega do sinal')]
    # fato de terceiro: orange cut in a dashed hairline running off the right margin
    o += [H.rule(f'M{X1},90 H{X1 + 190}', S.INK, 1.4, '3 5'), H.mark(X1 + 200, 90), H.rule(f'M{X1 + 100},78 v24', S.CONC, 2.4),
          H.name(X1 + 20, 74, 'fato de terceiro'), H.gloss(X1 + 20, 124, 'recusa: responde quem prometeu', S.CONC)]
    return S.svg(W, HT, 'A folha da locação com os espaços que os incidentes deixam abertos', o), []
