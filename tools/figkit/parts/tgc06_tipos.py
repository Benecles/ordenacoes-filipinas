"""Aula 06, chapter 5: how a contract relates to the legal model and to other contracts, in the course hand.

A contract is a short cord; a bead on it is a piece. A filled bead is a piece that comes from the legal type, a hollow
bead is a piece the parties made up. Típico: every bead is the law's; atípico: every bead is the parties' (art. 425),
with the nearest type lending principles by analogy (dashed, below); misto: one hollow bead grafted among the law's;
coligados: two cords that stay separate, tied by a thread of dependence; derivado: a shorter cord hanging within the
extent of the base. Facts: Pereira pp.56-57 (típico, atípico, misto; contratos sob medida; contrato típico mais
próximo), p.70 (coligados: conexão funcional, um só tem executividade se o outro tiver; não se confundem com mistos);
Venosa pp.46-47 (derivado: limite no contrato-base, nemo plus iuris). Params: mobile (bool). Geometry is schematic.
"""
from . import svg as S
from . import tgc01_hand as H

PW, PH = 200, 250


def _bead(x, y, own=False, r=8):
    return S.circle(x, y, r, fill=S.PAPER if own else S.INK, stroke=S.INK, stroke_width=1.8)


def _panel(ox, oy, kind):
    o = []
    titles = {'tipico': 'Típico', 'atipico': 'Atípico', 'misto': 'Misto', 'coligados': 'Coligados', 'derivado': 'Derivado'}
    caps = {'tipico': 'todas as peças vêm da lei', 'atipico': 'peças feitas pelas partes',
            'misto': 'peças da lei e das partes', 'coligados': 'dois contratos, um fim',
            'derivado': 'preso ao limite da base'}
    o.append(H.name(ox + 14, oy + 28, titles[kind], anchor='start', size=12.5))
    y = oy + 118
    if kind == 'tipico':
        o.append(H.cord(ox + 20, ox + 180, y, amp=5, half=22))
        for i in range(4):
            o.append(_bead(ox + 44 + i * 37, y))
    elif kind == 'atipico':
        o.append(H.cord(ox + 20, ox + 180, y - 14, amp=5, half=22))
        for i in range(4):
            o.append(_bead(ox + 44 + i * 37, y - 14, own=True))
        o.append(H.rule(f'M{ox + 100},{y + 6} V{y + 40}', S.INK2, 1.0, '3 5'))
        o.append(H.cord(ox + 56, ox + 144, y + 56, amp=5, half=16, col=S.INK2))
        o.append(_bead(ox + 78, y + 56, r=6)); o.append(_bead(ox + 122, y + 56, r=6))
    elif kind == 'misto':
        o.append(H.cord(ox + 20, ox + 180, y, amp=5, half=22))
        for i in range(3):
            o.append(_bead(ox + 44 + i * 37, y))
        o.append(_bead(ox + 155, y, own=True))
    elif kind == 'coligados':
        o.append(H.cord(ox + 8, ox + 84, y, amp=5, half=19))
        o.append(H.cord(ox + 116, ox + 192, y, amp=5, half=19))
        for x in (ox + 30, ox + 62, ox + 138, ox + 170):
            o.append(_bead(x, y, r=7))
        o.append(S.line(ox + 84, y, ox + 116, y, stroke=S.INK, stroke_width=1.4))
        o.append(S.circle(ox + 84, y, 4, fill=S.INK, stroke=S.INK)); o.append(S.circle(ox + 116, y, 4, fill=S.INK, stroke=S.INK))
    else:
        o.append(H.cord(ox + 20, ox + 180, y - 22, amp=5, half=22))
        for x in (44, 81, 118, 155):
            o.append(_bead(ox + x, y - 22))
        o.append(H.cord(ox + 90, ox + 180, y + 34, amp=4, half=18))
        o.append(_bead(ox + 112, y + 34, r=7)); o.append(_bead(ox + 158, y + 34, r=7))
        for x in (ox + 100, ox + 140):
            o.append(S.line(x, y - 14, x, y + 26, stroke=S.INK, stroke_width=1.0))
        o.append(H.rule(f'M{ox + 186},{y - 44} V{y + 58}', S.CONC, 1.6, '4 4'))
    o.append(H.gloss(ox + 100, oy + 226, caps[kind], anchor='middle', size=13.5))
    return ''.join(o)


def _key(x, y, gap=190):
    return ''.join([S.circle(x + 6, y - 5, 6, fill=S.INK, stroke=S.INK, stroke_width=1.5),
                    H.gloss(x + 20, y, 'peça do modelo legal', size=13),
                    S.circle(x + gap + 6, y - 5, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.8),
                    H.gloss(x + gap + 20, y, 'peça criada pelas partes', size=13)])


KINDS = ('tipico', 'atipico', 'misto', 'coligados', 'derivado')
TITLE = 'Típico, atípico, misto, coligados e derivado'


def build(p):
    if p.get('mobile', False):
        parts = []
        for i, k in enumerate(KINDS):
            parts.append(_panel(70, i * PH, k))
            if i:
                parts.append(S.line(30, i * PH, 310, i * PH, stroke=S.INK2, stroke_width=.8, opacity='0.5'))
        parts.append(S.circle(46, PH * 5 + 17, 6, fill=S.INK, stroke=S.INK, stroke_width=1.5))
        parts.append(H.gloss(60, PH * 5 + 22, 'peça do modelo legal', size=13))
        parts.append(S.circle(46, PH * 5 + 41, 6, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
        parts.append(H.gloss(60, PH * 5 + 46, 'peça criada pelas partes', size=13))
        return S.svg(340, PH * 5 + 60, TITLE, parts), []
    parts = [_panel(i * PW + 5, 0, k) for i, k in enumerate(KINDS)]
    for i in range(1, 5):
        parts.append(S.line(i * PW, 30, i * PW, PH - 24, stroke=S.INK2, stroke_width=.8, opacity='0.5'))
    parts.append(_key(300, PH + 22))
    return S.svg(PW * 5 + 10, PH + 40, TITLE, parts), []
