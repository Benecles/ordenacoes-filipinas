"""Aula 06, chapter 1: how many lines of duty a contract draws, in the course hand (DIRECTION.md).

Three small constructions side by side (stacked on phones): doação pura, compra e venda, sociedade. A hollow dot is a
party. One blue strand with an arrowhead is one duty (it points to its creditor); two strands twisted into the cord
are two duties tied to each other (bilateral); the dashed hairline is an acceptance that creates no duty. The count
of strands and who holds the ends carry the classification. Facts: Pereira pp.61-62 (duas manifestações de vontade,
só o doador obrigado; venda: ambas credoras e devedoras); Venosa pp.24, 27 (plurilateral: centros autônomos de
interesses; constituição de sociedade). Params: none. Geometry is schematic.
"""
from . import svg as S
from . import tgc01_hand as H

PW, PH = 290, 250


def _arrow(x1, x2, y, col=S.DIF, w=2.0, dash=None):
    s = 1 if x2 > x1 else -1
    return (S.path(f'M{x1},{y} H{x2}', fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash, stroke_linecap='round')
            + S.path(f'M{x2 - s * 11},{y - 6} L{x2},{y} L{x2 - s * 11},{y + 6}', fill='none', stroke=col, stroke_width=w,
                     stroke_linecap='round', stroke_linejoin='round'))


def _panel(ox, oy, kind):
    o = []
    cx = ox + 145
    if kind == 'doacao':
        o.append(H.name(ox + 20, oy + 30, 'Doação pura', anchor='start'))
        y, x1, x2 = oy + 118, ox + 44, ox + 246
        o.append(H.mark(x1, y)); o.append(H.mark(x2, y))
        o.append(_arrow(x1 + 12, x2 - 14, y))
        o.append(_arrow(x2 - 14, x1 + 12, y + 40, S.INK2, 1.0, '4 5'))
        o.append(H.gloss(x1, y - 22, 'doador', anchor='middle', size=14))
        o.append(H.gloss(x2, y - 22, 'donatário', anchor='middle', size=14))
        o.append(H.gloss(cx, y + 66, 'aceitação · sem dever', S.INK2, anchor='middle', size=13))
        o.append(H.gloss(cx, oy + 226, 'um dever · unilateral', anchor='middle', size=14))
    elif kind == 'venda':
        o.append(H.name(ox + 20, oy + 30, 'Compra e venda', anchor='start'))
        y, x1, x2 = oy + 118, ox + 44, ox + 246
        o.append(H.cord(x1 + 10, x2 - 10, y, amp=9, half=26))
        o.append(H.mark(x1, y)); o.append(H.mark(x2, y))
        o.append(_arrow(x1 + 22, x2 - 22, y - 28, S.INK2, 1.0))
        o.append(_arrow(x2 - 22, x1 + 22, y + 28, S.INK2, 1.0))
        o.append(H.gloss(cx, y - 38, 'entrega', anchor='middle', size=14))
        o.append(H.gloss(cx, y + 52, 'preço', anchor='middle', size=14))
        o.append(H.gloss(x1, y + 76, 'vendedor', anchor='middle', size=14))
        o.append(H.gloss(x2, y + 76, 'comprador', anchor='middle', size=14))
        o.append(H.gloss(cx, oy + 226, 'dois deveres ligados · bilateral', anchor='middle', size=14))
    else:
        o.append(H.name(ox + 20, oy + 30, 'Sociedade', anchor='start'))
        cy = oy + 124
        pts = [(cx - 88, cy - 40), (cx + 88, cy - 40), (cx - 88, cy + 48), (cx + 88, cy + 48), (cx, cy - 78)]
        for (x, y) in pts:
            vx, vy = cx - x, cy - y
            n = (vx * vx + vy * vy) ** .5
            o.append(S.path(f'M{x + vx / n * 10:.1f},{y + vy / n * 10:.1f} L{cx - vx / n * 14:.1f},{cy - vy / n * 14:.1f}',
                            fill='none', stroke=S.DIF, stroke_width=2.0, stroke_linecap='round'))
            o.append(H.mark(x, y))
        o.append(S.circle(cx, cy, 7, fill=S.PAPER, stroke=S.INK, stroke_width=1.2))
        o.append(H.gloss(cx, cy + 82, 'fim comum', S.INK2, anchor='middle', size=13))
        o.append(H.gloss(cx, oy + 226, 'centros autônomos · plurilateral', anchor='middle', size=14))
    return ''.join(o)


def build(p):
    kinds = ('doacao', 'venda', 'sociedade')
    d = [_panel(i * PW + 5, 0, k) for i, k in enumerate(kinds)]
    for i in (1, 2):
        d.append(S.line(i * PW, 30, i * PW, PH - 24, stroke=S.INK2, stroke_width=.8, opacity='0.5'))
    desktop = S.svg(PW * 3 + 10, PH, 'Quantos deveres cada contrato cria: doação pura, compra e venda, sociedade', d)
    m = [_panel(25, i * PH, k) for i, k in enumerate(kinds)]
    for i in (1, 2):
        m.append(S.line(30, i * PH, 330, i * PH, stroke=S.INK2, stroke_width=.8, opacity='0.5'))
    mobile = S.svg(340, PH * 3, 'Quantos deveres cada contrato cria', m)
    return '<div class="drawing-desktop">' + desktop + '</div><div class="drawing-mobile">' + mobile + '</div>', []
