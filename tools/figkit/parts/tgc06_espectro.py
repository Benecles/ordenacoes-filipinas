"""Aula 06, chapter 4: who writes the content, from the paritário to the contrato coativo, in the course hand.

Five rows, each a rule of twelve marks. A filled dot is a clause fixed by one side (the predisponente), a hollow dot a
clause the other side can still discuss, a short upright bar a clause imposed by law or State (ink only: colour is
kept for the limit and the answer). The count of each kind carries the classification. Facts: Venosa p.16
(contrato-tipo: cláusulas predispostas, mas da vontade paritária de ambas; adesão: elaboração unilateral), p.17
(contrato coativo: cláusulas totalmente predispostas, ambas as partes forçadas a contratar), Zanini p.9 (espaço
estreito de negociação: preço, dados pessoais, objeto), Pereira p.69 (contrato-tipo: cláusulas alteráveis ou
canceláveis por outras substitutivas). The dirigido row follows the lesson's text (o Estado impõe parte do
conteúdo). Params: mobile (bool). Geometry is schematic: the twelve marks are a ruler, not a statistic.
"""
from . import svg as S
from . import tgc01_hand as H

N = 12
ROWS = (  # (label, [ink, open, law])
    ('Paritário', (0, 12, 0)),
    ('Contrato-tipo', (8, 4, 0)),
    ('Adesão', (11, 1, 0)),
    ('Dirigido', (0, 7, 5)),
    ('Coativo', (0, 0, 12)),
)


def _kinds(c):
    return ['ink'] * c[0] + ['open'] * c[1] + ['law'] * c[2]


def _mk(x, y, kind, r=8):
    if kind == 'ink':
        return S.circle(x, y, r, fill=S.INK, stroke=S.INK, stroke_width=1.5)
    if kind == 'open':
        return S.circle(x, y, r, fill=S.PAPER, stroke=S.INK, stroke_width=1.8)
    return S.path(f'M{x},{y - r - 3} V{y + r + 3}', fill='none', stroke=S.INK, stroke_width=3.0, stroke_linecap='round')


def build(p):
    if p.get('mobile', False):
        w, gap, x0, rowh = 340, 26, 22, 62
        o = []
        for i, (lab, c) in enumerate(ROWS):
            y = 10 + i * rowh
            o.append(H.name(x0 - 8, y + 14, lab, anchor='start', size=12.5))
            o.append(H.rule(f'M{x0},{y + 38} H{x0 + 11 * gap}', S.INK2, 1.0))
            for j, k in enumerate(_kinds(c)):
                o.append(_mk(x0 + j * gap, y + 38, k, 7))
        ly = 10 + 5 * rowh + 10
        for i, (k, t) in enumerate((('ink', 'fixada por um dos lados'), ('open', 'aberta à discussão'), ('law', 'imposta pela lei ou pelo Estado'))):
            o.append(_mk(x0 + 6, ly + i * 26, k, 6))
            o.append(H.gloss(x0 + 24, ly + i * 26 + 4, t, size=13))
        return S.svg(w, ly + 3 * 26 + 6, 'Quem escreve as cláusulas em cada modo de contratar', o), []
    w, gap, x0, rowh = 900, 50, 220, 54
    o = []
    for i, (lab, c) in enumerate(ROWS):
        y = 30 + i * rowh
        o.append(H.name(24, y + 5, lab, anchor='start', size=13))
        o.append(H.rule(f'M{x0 - 14},{y} H{x0 + 11 * gap + 14}', S.INK2, 1.0))
        for j, k in enumerate(_kinds(c)):
            o.append(_mk(x0 + j * gap, y, k))
    ly = 30 + 5 * rowh + 6
    for k, t, dx in (('ink', 'cláusula fixada por um dos lados', 0), ('open', 'aberta à discussão', 290), ('law', 'imposta pela lei ou pelo Estado', 490)):
        o.append(_mk(x0 + dx, ly - 4, k, 6))
        o.append(H.gloss(x0 + dx + 18, ly, t, size=13))
    return S.svg(w, ly + 18, 'Quem escreve as cláusulas em cada modo de contratar', o), []
