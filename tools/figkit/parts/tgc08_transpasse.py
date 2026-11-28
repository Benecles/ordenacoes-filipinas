"""Three-party assembly for cessão da posição contratual, in the course hand (nothing boxed).

Luis Renato Ferreira da Silva, PDF pp. 3-4 and 6-7: the cedente and cessionário agree, while the cedido's
consent completes the substitution. The same contract (the cord) continues with the cessionário in the
cedente's place. Params: state = 1 | 2 | 3.
"""
from . import svg as S
from . import tgc01_hand as H


def _ghost(x, y, r=6.5):
    return S.circle(x, y, r, fill=S.PAPER, stroke=S.MUTED, stroke_width=1.6, stroke_dasharray='3 3')


def build(p):
    state = int(p.get('state', 1))
    if state not in (1, 2, 3):
        raise ValueError('state must be 1, 2 or 3')
    label = p.get('label', 'Cedente, cessionário e cedido')
    xl, xr, cy = 90, 510, 200
    o = [H.gloss(300, 30, 'o mesmo contrato-base', S.INK2, anchor='middle', size=15)]
    left_name, left_col = ('cedente', S.INK) if state < 3 else ('cessionário', S.DIF)
    o.append(H.cord(xl + 8, xr - 8, cy))
    o.append(H.mark(xl, cy, left_col))
    o.append(H.mark(xr, cy, S.INK))
    o.append(H.name(xl, cy + 38, left_name, left_col, anchor='middle', size=14))
    o.append(H.name(xr, cy + 38, 'cedido · permanece', S.INK, anchor='middle', size=14))
    if state == 1:
        o.append(_ghost(300, 100))
        o.append(H.name(300, 76, 'cessionário · fora', S.INK2, anchor='middle', size=14))
        o.append(H.rule(f'M300,112 V{cy - 20}', S.MUTED, 1.2, '4 5'))
        o.append(H.gloss(300, 306, 'dois contratantes na relação de origem', S.INK2, anchor='middle', size=15))
    elif state == 2:
        o.append(H.rule(f'M{xl + 8},100 H292', S.INK2, 1.8))
        o.append(H.mark(xl, 100, S.INK2, r=5.5))
        o.append(H.mark(300, 100, S.DIF, r=5.5))
        o.append(H.rule(f'M{xl},{cy - 100 + 12} V{cy - 12}', S.MUTED, 1.2, '3 4'))
        o.append(H.name(xl, 76, 'cedente', S.INK2, anchor='middle', size=14))
        o.append(H.name(300, 76, 'cessionário', S.DIF, anchor='middle', size=14))
        o.append(H.gloss(195, 126, 'ajuste da transferência', S.INK2, anchor='middle', size=14))
        o.append(H.rule(f'M{xr},{cy - 100 + 6} V{cy - 56}', S.CONC, 1.4, '3 4'))
        o.append(H.rule(f'M{xr},{cy - 40} V{cy - 14}', S.CONC, 2.0))
        o.append(H.rule(f'M{xr - 8},{cy - 40} H{xr + 8}', S.CONC, 2.0))
        o.append(H.gloss(xr, 100, 'anuência pendente', S.CONC, anchor='middle', size=14))
        o.append(H.gloss(300, 306, 'o ajuste entre dois ainda aguarda quem permanece', S.INK2, anchor='middle', size=15))
    else:
        o.append(H.rule(f'M{xl},{cy + 56} V{cy + 100}', S.MUTED, 1.2, '3 4'))
        o.append(_ghost(xl, cy + 112))
        o.append(H.name(xl, cy + 142, 'cedente · sai', S.INK2, anchor='middle', size=14))
        o.append(H.rule(f'M{xr},{cy - 60} V{cy - 14}', S.CONC, 2.0))
        o.append(H.rule(f'M{xr - 8},{cy - 60} H{xr + 8}', S.CONC, 2.0))
        o.append(H.gloss(xr, cy - 74, 'consente', S.CONC, anchor='middle', size=14))
        o.append(H.gloss(300, 330, 'cessionário ocupa a posição · o contrato continua', S.DIF, anchor='middle', size=15))
    return S.svg(600, 350, label, o), []
