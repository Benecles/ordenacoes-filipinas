"""Aula 10, chapter 3: the mandate and what its principal's revocation does. An instrument.

The reader picks the kind of mandate; a procuração folio answers: the strike of revocation lands (the line
of the mandate ends at the tick), or it fails against the seal (the line runs through).
Sources: CC arts. 683, 684, 685 (cláusula de irrevogabilidade: perdas e danos; condição de negócio bilateral ou
interesse exclusivo do mandatário: revogação ineficaz; em causa própria: ineficaz, não se extingue pela morte,
mandatário dispensado de prestar contas). Params: none. Positions ordinal, not a time scale.
"""
from . import svg as S
W, H = 1080, 456
CH = [
    ('a', 'sem cláusula de irrevogabilidade', 155),
    ('b', 'com cláusula de irrevogabilidade', 417),
    ('c', 'cláusula no interesse do mandatário', 679),
    ('d', 'mandato em causa própria', 941),
]
ANS = {
    'a': ('A revogação produz efeito', 'O mandato repousa na confiança: retirada a voz do mandante, o vínculo termina no ato.', True),
    'b': ('A revogação vale, mas custa', 'O mandante que revoga o mandato com cláusula de irrevogabilidade pagará perdas e danos (art. 683).', True),
    'c': ('A revogação é ineficaz', 'Cláusula que condiciona um negócio bilateral ou foi estipulada no exclusivo interesse do mandatário (art. 684).', False),
    'd': ('A revogação é ineficaz, e a morte não extingue', 'Na cláusula em causa própria o mandatário fica dispensado de prestar contas e pode transferir para si os bens (art. 685).', False),
}


from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import strand
from .tgc10_hand import options


def _folio(o, sealed, struck):
    x, y, w = 60, 128, 230
    o.append(name(x, y + 10, 'Procuração', size=12))
    for i in range(6):
        o.append(rule(f'M{x},{y + 40 + i * 24} H{x + w}', S.GRID, 1.2))
    o.append(rule(f'M{x},{y + 220} H{x + 100}', S.INK, 1))
    o.append(gloss(x, y + 240, 'mandante', size=13, col=S.MUTED))
    if sealed:
        cx, cy = x + w - 40, y + 196
        o.append(S.circle(cx, cy, 26, fill=S.PAPER, stroke=S.CONC, stroke_width=2))
        o.append(S.circle(cx, cy, 18, fill='none', stroke=S.CONC, stroke_width=1))
        o.append(S.rect(cx - 8, cy - 2, 16, 12, fill='none', stroke=S.CONC, stroke_width=1.6))
        o.append(rule(f'M{cx - 5},{cy - 2} v-5 a5,5 0 0 1 10,0 v5', S.CONC, 1.6))
    if struck == 'full':
        o.append(rule(f'M{x - 14},{y + 24} L{x + w + 14},{y + 230}', S.DIF, 2))
    elif struck == 'bounce':
        o.append(rule(f'M{x - 14},{y + 24} L{x + 70},{y + 100}', S.CONC, 2))
        o.append(rule(f'M{x + 70},{y + 100} l16,-6 m-16,6 l4,-17', S.CONC, 1.6))


def _line(o, ends, death, cost):
    y = 232
    x0, xr, xd = 360, 600, 800
    o.append(gloss(x0, 158, 'o mandato', size=14))
    o.append(mark(x0, y, S.INK, r=6))
    if ends:
        o.append(cord(x0 + 6, xr - 10, y, amp=7, half=24, taper=30))
        o.append(strand(f'M{xr - 10},{y} C{xr},{y} {xr + 14},{y - 10} {xr + 40},{y - 11}'))
        o.append(strand(f'M{xr - 10},{y} C{xr},{y} {xr + 14},{y + 10} {xr + 34},{y + 12}', light=True))
        o.append(mark(xr + 44, y - 11, S.DIF, r=4)); o.append(mark(xr + 38, y + 12, S.DIF, r=4))
    else:
        o.append(cord(x0 + 6, 1000, y, amp=7, half=24, taper=30))
        o.append(S.rect(1000, y - 5, 10, 10, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
    o.append(rule(f'M{xr},{y - 24} V{y + 24}', S.CONC if not ends else S.INK, 1.6))
    o.append(name(xr, y - 34, 'revogação', anchor='middle', size=12))
    if death:
        o.append(rule(f'M{xd - 7},{y - 7} l14,14 m-14,0 l14,-14', S.INK, 1.6))
        o.append(name(xd, y - 34, 'morte', anchor='middle', size=12))
    if cost:
        o.append(rule(f'M{xr},{y + 50} H{xr + 230}', S.CONC, 1.6))
        o.append(gloss(xr + 115, y + 72, 'perdas e danos', size=14, col=S.CONC, anchor='middle'))


def build(p):
    o = [S.text(24, 30, 'Mandato · o que a revogação alcança', size=13, family=S.MONO)]
    o += options(CH)
    spec = {'a': (False, 'full', True, False, False), 'b': (False, 'full', True, False, True),
            'c': (True, 'bounce', False, False, False), 'd': (True, 'bounce', False, True, False)}
    for k, lab, cx in CH:
        sealed, struck, ends, death, cost = spec[k]
        head, why, ok = ANS[k]
        col = S.DIF if ok else S.CONC
        o.append(f'<g data-ans="{k}"' + ('' if k == 'a' else ' display="none"') + '>')
        _folio(o, sealed, struck)
        _line(o, ends, death, cost)
        o.append(name(360, 368, head, col=col, size=14))
        for i, ln in enumerate(S.wrap(why, 78)):
            o.append(S.text(360, 398 + i * 24, ln, size=16, family=S.SERIF))
        o.append('</g>')
    return S.svg(W, H, 'Mandato: o efeito da revogação conforme a cláusula', o), []
