"""Aula 05 hero variant 3: one field with a hatched band. The cord enters from the left; the further down, the more
the outcome is left to chance. Hatching means one thing: álea. Items 1,2,6,8,9; surprise: the gratuito cord has one
strand, the other left hanging loose."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss


def _g(ident, lab, body):
    return (f'<g data-thread="{ident}" data-fio="{ident}" tabindex="0" role="button" aria-label="Traçar {lab}" aria-pressed="false">'
            + ''.join(body) + '</g>')


def build(p):
    o = S.hatch(200, 214, 870, 118, step=11, stroke=S.INK2, stroke_width=0.5, opacity='0.55')
    o += [rule('M200,214 H1070', S.INK2, 0.6), gloss(24, 238, 'com álea', size=14), gloss(24, 98, 'sem álea', size=14),
          name(1070, 346, 'Álea assumida', anchor='end', size=12)]
    o.append(_g('doacao', 'Doação pura', [
        S.path('M130,60 H760', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
        S.path('M560,60 C610,60 630,38 690,26', fill='none', stroke=S.DIF, stroke_width=1.2, opacity='0.4', stroke_linecap='round'),
        mark(130, 60), name(130, 38, 'Doação pura', size=12.5), gloss(300, 42, 'vantagem sem encargo'), mark(760, 60, S.CONC, 5),
        name(776, 56, 'Interpretação estrita', col=S.CONC, size=11.5), gloss(776, 74, 'o benefício não se amplia')]))
    for ident, y, lab, note in [('lotes', 130, 'Lotes de Vandir', 'preço e lotes definidos'),
                                ('capital', 180, 'Integralização', 'imóvel por quotas')]:
        o.append(_g(ident, lab, [cord(130, 760, y, amp=6.5, half=24, taper=30), mark(130, y), name(130, y - 20, lab, size=12.5),
                                 gloss(300, y - 18, note), mark(760, y, solid=True)]))
    o += [name(776, 146, 'Vícios · evicção', size=11.5), gloss(776, 164, 'utilidade e direito transmitidos')]
    for ident, y, lab, note in [('swap', 256, 'Swap', 'oscilação assumida'), ('loteria', 306, 'Projeto de loteria', 'remuneração incerta')]:
        o.append(_g(ident, lab, [cord(130, 760, y, amp=6.5, half=24, taper=30), mark(130, y), name(130, y - 20, lab, size=12.5),
                                 gloss(300, y - 18, note), mark(760, y, solid=True)]))
    o.append(gloss(776, 282, 'resultado suportado'))
    return S.svg(1080, 360, 'Campo com faixa de álea: quanto mais abaixo, mais o resultado fica ao acaso', o), []
