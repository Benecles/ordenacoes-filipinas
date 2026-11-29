"""Aula 09 hero variant 3 · INSTRUMENT FACE: a tension gauge on the cord, an arc with the álea normal as the stippled zone.
Craft items: 1 weights, 2 leaders, 3 type, 4 gloss, 6 texture with meaning (stipple = álea normal), 7 real object (a dial), 8 air, 9 surprise = the ghost needle that already sat off zero at the signing (lesão)."""
import math
from . import svg as S
from . import tgc01_hand as H

W, HT = 1000, 340
CX, CY, R = 520, 300, 220


def pt(a, r):
    t = math.radians(a)
    return CX + r * math.cos(t), CY - r * math.sin(t)


def arc(a0, a1, r, col, w, op=None, dash=None):
    x0, y0 = pt(a0, r)
    x1, y1 = pt(a1, r)
    return S.path(f'M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}', fill='none', stroke=col, stroke_width=w, stroke_linecap='round', opacity=op, stroke_dasharray=dash)


def gl(x, y, s, **k):
    return H.gloss(x, y, s, **{'size': 12, **k})


def grp(key, label, body):
    return (f'<g data-thread="{key}" data-fio="{key}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(label)}">'
            + ''.join(body) + '</g>')


def build(p):
    o = [arc(180, 0, R, S.INK2, 1.0)]
    for a in range(0, 181, 10):                                       # reference ticks, 0.5 weight
        x0, y0 = pt(a, R - 8)
        x1, y1 = pt(a, R)
        o.append(H.rule(f'M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}', S.INK2, 0.5))
    # álea normal: the stippled zone (thread 'ordinario')
    zx, zy = pt(90, R + 10)
    z = [arc(102, 78, R + 10, S.INK, 1.4)]
    for a in range(78, 103, 3):
        for r in (R - 22, R - 36, R - 50):
            x, y = pt(a, r)
            z.append(S.circle(round(x, 1), round(y, 1), 1.1, fill=S.INK2, stroke='none'))
    z += [H.rule(f'M{zx:.1f},{zy:.1f} V{zy - 26:.1f}', S.INK2, 0.5), H.name(zx, zy - 36, 'álea normal', anchor='middle', size=11.5),
          H.art(zx, zy - 54, 'art. 421-A, III', anchor='middle', size=11.5), H.hit(zx - 90, zy - 66, 180, 120)]
    o.append(grp('ordinario', 'Álea normal: oscilações incluídas no negócio', z))
    # lesão: the ghost needle already off zero at the signing
    gx, gy = pt(150, R - 14)
    g = [H.rule(f'M{CX},{CY} L{gx:.1f},{gy:.1f}', S.INK2, 0.5, '2 4'), H.rule(f'M{gx:.1f},{gy:.1f} L{gx - 40:.1f},{gy - 36:.1f}', S.INK2, 0.5),
         H.name(gx - 44, gy - 44, 'lesão', anchor='end', size=11.5), H.art(gx - 44, gy - 62, 'art. 157', anchor='end'),
         gl(gx - 44, gy - 28, 'já na assinatura', anchor='end'), H.hit(gx - 150, gy - 70, 170, 110)]
    o.append(grp('lesao', 'Lesão: desproporção já na assinatura', g))
    # fato posterior: the live needle, the orange arc and the two remedies at its outer end
    nx, ny = pt(42, R - 18)
    ex, ey = pt(10, R + 10)
    lx, ly = pt(35, R + 50)
    f = [arc(60, 10, R + 10, S.CONC, 2.0), H.rule(f'M{CX},{CY} L{nx:.1f},{ny:.1f}', S.DIF, 2.0),
         H.rule(f'M{pt(35, R + 10)[0]:.1f},{pt(35, R + 10)[1]:.1f} L{pt(35, R + 44)[0]:.1f},{pt(35, R + 44)[1]:.1f}', S.CONC, 0.5),
         H.name(lx + 6, ly - 2, 'fato posterior', col=S.CONC, size=11.5), H.art(lx + 6, ly - 20, 'arts. 317, 478'),
         H.rule(f'M{ex + 4:.1f},{ey:.1f} L{ex + 22:.1f},{ey + 6:.1f}', S.INK2, 0.5),
         gl(ex + 26, ey + 4, 'resolução · art. 478'), gl(ex + 26, ey + 24, 'modificação equitativa · art. 479'),
         gl(CX + 36, CY - 6, 'excesso fora do risco assumido'), H.hit(CX + 20, CY - 240, 440, 250)]
    o.append(grp('posterior', 'Fato posterior: excesso fora do risco, com resolução ou modificação equitativa', f))
    o += [S.circle(CX, CY, 7, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
          H.cord(60, CX - 14, CY, amp=5, half=22, taper=24), H.mark(60, CY, solid=True, r=5)]
    return S.svg(W, HT, 'Medidor de tensão da corda: álea normal, fato posterior e lesão, com resolução ou modificação equitativa', o), []
