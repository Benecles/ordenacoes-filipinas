"""Aula 09 hero (DIRECTION.md, o vínculo): a strip chart of one cord over the life of the contract.

The cord is the prestação pactuada, drawn in the course's two-strand hand. A hairline wanders around it inside a wash
(álea normal, CC 421-A III); at the eventual change it climbs out of the wash and stays out (fato posterior,
CC 317 / 478 / CDC 6 V); a lower lane keeps the two values already apart at the signing (lesão, CC 157).
Sequence and distance are symbols: no scale of price, time or risk.
Sources: CC 157, 317, 478-480, 421-A III; CDC 6 V; Venosa 68-76; Caio Mário 145, 148.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, hit

X0, X1, XM = 130, 880, 560
CY = 160


def build(p):
    o = []
    # time marks: sequence only
    o += [name(XM, 38, 'eventual mudança', anchor='middle', size=11, col=S.INK2), rule(f'M{XM},46 V{CY - 30}', S.MUTED),
          name(X0 - 18, CY + 4, 'celebração', anchor='end', size=11, col=S.INK2),
          name(X1 + 18, CY + 4, 'execução', size=11, col=S.INK2)]

    # álea normal: the wash and the hairline that wanders inside it
    o.append(f'<g data-thread="ordinario" data-fio="ordinario" tabindex="0" role="button" aria-pressed="false" '
             f'aria-label="Álea normal: oscilações incluídas no negócio">')
    o += [S.path(f'M{X0},{CY - 36} H{X1} V{CY + 36} H{X0}', fill=S.GRID, stroke='none', opacity='.32'),
          rule(f'M{X0},{CY} C{X0 + 55},{CY - 40} {X0 + 105},{CY + 34} {X0 + 170},{CY + 10} S{X0 + 280},{CY - 34} {X0 + 340},{CY - 4} '
               f'S{XM - 40},{CY + 30} {XM},{CY}', S.INK, 1.3),
          rule(f'M{XM},{CY} H{X1}', S.INK2, 1.0, '1 4'),
          name(X0, 230, 'álea normal · CC 421-A, III', size=11.5),
          gloss(X0, 250, 'oscilações incluídas no negócio', size=12.5),
          hit(X0, CY - 34, X1 - X0, 68), '</g>']

    # fato posterior: the same hairline leaves the wash and stays out
    o.append(f'<g data-thread="posterior" data-fio="posterior" tabindex="0" role="button" aria-pressed="false" '
             f'aria-label="Fato posterior: excesso fora do risco assumido">')
    o += [rule(f'M{XM},{CY} C{XM + 40},{CY} {XM + 50},{CY - 76} {XM + 110},{CY - 76} H{X1 - 12}', S.CONC, 2.0),
          rule(f'M{XM},{CY - 12} V{CY + 12}', S.CONC, 2.0),
          rule(f'M{X1 - 22},{CY - 76} V{CY - 36} M{X1 - 27},{CY - 41} L{X1 - 22},{CY - 36} L{X1 - 17},{CY - 41}', S.CONC, 1.0),
          name(X1, 70, 'fato posterior · CC 317, 478 · CDC 6º, V', anchor='end', size=11.5),
          gloss(X1 - 36, 120, 'excesso fora do risco assumido', anchor='end', size=12.5),
          hit(XM, CY - 90, X1 - XM, 56), '</g>']

    # the cord itself: the prestação, tied at both ends
    o += [cord(X0 + 8, X1 - 8, CY, amp=5.5, half=24),
          mark(X0, CY, S.INK), S.rect(X1 - 6, CY - 6, 12, 12, fill=S.PAPER, stroke=S.INK, stroke_width=1.8)]

    # lesão: the two values already apart at the signing
    o.append(f'<g data-thread="lesao" data-fio="lesao" tabindex="0" role="button" aria-pressed="false" '
             f'aria-label="Lesão: desproporção já na assinatura">')
    o += [rule(f'M{X0},300 H{X1}', S.INK2, 1.0), rule(f'M{X0},322 H{X1}', S.INK2, 1.0),
          rule(f'M{X0},292 V330', S.CONC, 2.0),
          name(X0, 284, 'lesão · CC 157', size=11.5),
          gloss(X1, 284, 'desproporção já na assinatura', anchor='end', size=12.5),
          hit(X0 - 6, 270, X1 - X0 + 12, 56), '</g>']
    return S.svg(1000, 346, 'Prestação, faixa da álea normal e fatos posteriores ao longo do contrato: lesão, álea normal e alteração posterior', o), []
