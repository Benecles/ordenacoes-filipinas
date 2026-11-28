"""Aula 09: cause families and successive powers under CC 478-480, in the course's hand (DIRECTION.md).
Causes: Venosa pp. 68-70, 73 and Luis Renato pp. 13, 29-30. Powers: CC 478-480. Categorical; no scale.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, art

T = S.text


def build(p):
    o = []
    if p.get('mode') == 'causas':
        # the cord of the programa contratual forks into the two moments; four causes hang from them
        o += [cord(40, 250, 170, amp=7, half=24), mark(40, 170, S.INK),
              name(40, 212, 'programa contratual', size=11.5),
              rule('M250,170 C300,170 300,90 360,90 H520 M250,170 C300,170 300,250 360,250 H520', S.INK, 1.0),
              name(372, 74, 'na formação', size=11.5), name(372, 234, 'na execução', size=11.5)]
        for y0, ends in [(90, (46, 134)), (250, (206, 294))]:
            for e in ends:
                o.append(rule(f'M520,{y0} C570,{y0} 570,{e} 620,{e} H650', S.INK, 1.0))
        for y, lab in [(46, 'cláusula abusiva'), (134, 'lesão'), (206, 'imprevisão'), (294, 'quebra da base')]:
            o += [mark(650, y, S.INK, r=6), T(668, y + 5, lab, size=16, family=S.SERIF)]
        return S.svg(900, 340, 'Famílias de causas: vícios da formação e alterações na execução', o), []
    state = int(p.get('state', 1))
    cols = [(150, 'resolver', 'art. 478'), (265, 'modificar', 'art. 479'), (380, 'reduzir', 'art. 480')]
    for x, lab, a in cols:
        o += [name(x, 34, lab, anchor='middle', size=11.5), art(x, 54, a, anchor='middle', size=11.5), rule(f'M{x},76 V256', S.GRID)]
    for y, lab in [(140, 'devedor'), (230, 'réu')]:
        o += [name(10, y + 4, lab, size=11.5), rule(f'M100,{y} H430', S.GRID)]
    for i, (x, y) in enumerate([(150, 140), (265, 230), (380, 140)], 1):
        on = i == state
        o.append(S.circle(x, y, 11, fill=S.DIF if on else S.PAPER, stroke=S.DIF if on else S.MUTED, stroke_width=2 if on else 1.4))
    labels = {1: ['O devedor pede', 'a resolução.'], 2: ['O réu oferece a mudança', 'para conservar o contrato.'],
              3: ['Só uma parte deve: redução', 'ou novo modo de execução.']}
    for i, line in enumerate(labels[state]):
        o.append(T(235, 292 + i * 24, line, size=16, family=S.SERIF, anchor='middle', fill=S.DIF, font_style='italic'))
    return S.svg(470, 340, 'Titular do remédio: ' + ' '.join(labels[state]), o), []
