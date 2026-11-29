"""Aula 04 hero (v3, chosen by the CEO 28/11): the lease of the Ilha Plaza store as a ruled sheet seen flat.
Text drawn as hairline strokes with two real clause phrases from the page; a blue underline where the person to be
declared will be written; a torn counterfoil at the foot; the cord stitched through the binding and leaving dashed to
the definitive; a hairline to the beneficiary; an orange cut on the third party's dashed line. Craft 7 (real object)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = 1084, 330


def build(p):
    X0, X1, T, B = 250, 760, 28, 296
    o = [H.rule(f'M{X0},{T} H{X1 - 150}', S.INK, 1.0), H.rule(f'M{X0},{T} V{B - 36}', S.INK2, 0.5),
         H.rule(f'M{X1},{T + 24} V{B - 36}', S.INK2, 0.5)]
    zz = ''.join(f' L{X1 - 20 - i * 20},{B - 36 + (8 if i % 2 == 0 else 0)}' for i in range(1, 26))
    o.append(H.rule(f'M{X1},{B - 36}' + zz[:zz.rfind(' L')] + f' L{X0},{B - 36}', S.INK2, 0.8))
    # ruled text: hairlines, two of them carrying real words of the lease
    for k, y in enumerate(range(60, 190, 20)):
        end = X1 - 40 - (70 if k % 3 == 2 else 0)
        if k == 1:
            o += [H.gloss(X0 + 30, y - 2, 'instalação de lojas de grande porte', size=13), H.rule(f'M{X0 + 262},{y} H{end}', S.INK2, 0.5)]
        elif k == 4:
            o += [H.gloss(X0 + 30, y - 2, 'locação da loja, ajustada hoje', size=13), H.rule(f'M{X0 + 230},{y} H{end}', S.INK2, 0.5)]
        else:
            o.append(H.rule(f'M{X0 + 30},{y} H{end}', S.INK2, 0.5))
    # the blank: who will occupy the position is not yet written
    o += [H.rule(f'M{X0 + 30},232 H{X0 + 180}', S.INK2, 0.5), H.rule(f'M{X0 + 190},234 H{X0 + 340}', S.DIF, 2.0),
          H.rule(f'M{X0 + 350},232 H{X1 - 40}', S.INK2, 0.5),
          H.rule(f'M{X0 + 340},236 L{X1 + 14},226', S.DIF, 0.5),
          H.name(X1 + 20, 228, 'pessoa a declarar', col=S.DIF), H.gloss(X1 + 20, 248, 'assume desde a celebração')]
    # the cord stitched through the binding, leaving dashed toward the definitive
    o += [H.cord(60, X0 + 40, 120, taper=30), H.mark(60, 120, S.DIF), H.rule(f'M{X0 + 40},120 H{X0 + 130}', S.INK, 2.0),
          H.rule(f'M{X0 + 130},120 H{X0 + 190}', S.INK, 1.4, '3 5'),
          H.name(60, 150, 'preliminar'), H.gloss(60, 170, 'dever de celebrar o definitivo')]
    # the beneficiary: a hairline leaves the sheet upward to a third who stands outside
    o += [H.rule(f'M{X1 - 120},{T} V12', S.DIF, 2.0), H.mark(X1 - 120, 8, S.DIF), H.name(X1 - 104, 12, 'beneficiário', col=S.DIF)]
    # arras: the counterfoil
    o += [H.rule(f'M{X0 + 120},{B - 28} V{B - 4}', S.INK, 1.2), H.name(X0 + 136, B - 8, 'arras'),
          H.gloss(X0 + 190, B - 8, 'entrega do sinal')]
    # fato de terceiro: dashed line leaving the right margin, cut in orange
    o += [H.rule(f'M{X1},90 H{X1 + 190}', S.INK, 1.4, '3 5'), H.mark(X1 + 200, 90), H.rule(f'M{X1 + 100},78 v24', S.CONC, 2.4),
          H.name(X1 + 20, 74, 'fato de terceiro'), H.gloss(X1 + 20, 124, 'recusa: responde quem prometeu', S.CONC)]
    return S.svg(W, HT, 'A folha da locação com os espaços que os incidentes deixam abertos', o), []
