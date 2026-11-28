"""The notice in REsp 1.112.796: 3 Jun 1998 to 25 Jan 1999, against the 60 days of clause 13.

Measured picture; one calendar scale, day by day (1 Jun 1998 to 31 Jan 1999), computed by script.
Sources: REsp 1.112.796/PR, relatório (notification 03.06.98, cessation 25.01.99) and cláusula 13ª (60 days).
Params: narrow (bool).
"""
from datetime import date, timedelta

from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket
from .tgc10_arvore import strand

MONTHS = ['jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.', 'jan.']


def build(p):
    narrow = p.get('narrow', False)
    W = 360 if narrow else 700
    x0, wb = 18, W - 36
    d0, d1 = date(1998, 6, 1), date(1999, 1, 31)
    span = (d1 - d0).days + 1
    X = lambda d: x0 + wb * (d - d0).days / span
    notif, cess = date(1998, 6, 3), date(1999, 1, 25)
    mini = cess - timedelta(days=60)
    aviso = (cess - notif).days
    ay = 120
    out = []
    starts = [date(1998, 6, 1), date(1998, 7, 1), date(1998, 8, 1), date(1998, 9, 1), date(1998, 10, 1),
              date(1998, 11, 1), date(1998, 12, 1), date(1999, 1, 1), date(1999, 2, 1)]
    xn, xc = X(notif), X(cess)
    out.append(rule(f'M{x0},{ay} H{x0 + wb}', S.MUTED, 1))
    out.append(rule(' '.join(f'M{X(starts[i]):.1f},{ay - 5} V{ay + 5}' for i in range(8)), S.MUTED, 1))
    out.append(cord(xn + 4, xc - 14, ay, amp=6, half=18, taper=22))
    out.append(strand(f'M{xc - 14:.1f},{ay} C{xc - 6:.1f},{ay} {xc - 2:.1f},{ay - 7} {xc + 6:.1f},{ay - 8}'))
    out.append(strand(f'M{xc - 14:.1f},{ay} C{xc - 6:.1f},{ay} {xc - 2:.1f},{ay + 7} {xc + 4:.1f},{ay + 8}', light=True))
    out.append(mark(xn, ay, S.INK, r=5))
    for i in range(8):
        a, b = X(starts[i]), (X(starts[i + 1]) if i < 7 else x0 + wb)
        out.append(gloss((a + b) / 2, ay + 24, MONTHS[i], size=14, anchor='middle'))
    out.append(gloss(x0, ay + 44, '1998', size=14, col=S.MUTED))
    out.append(gloss(X(starts[7]), ay + 44, '1999', size=14, col=S.MUTED))
    out.append(name(xn - 2, 18, 'notificação', size=12))
    out.append(gloss(xn - 2, 36, '3 de junho' if narrow else '3 de junho de 1998', size=14))
    out.append(name(xc + 2, 18, 'cessa a vigência', size=12, anchor='end'))
    out.append(gloss(xc + 2, 36, '25 de janeiro' if narrow else '25 de janeiro de 1999', size=14, anchor='end'))
    out.append(rule(f'M{xn:.1f},48 V{ay - 8}', S.INK2, 1))
    out.append(rule(f'M{xc:.1f},48 V{ay - 8}', S.INK2, 1))
    out.append(bracket(xn, xc, 70, up=True))
    out.append(name((xn + xc) / 2, 62, f'{aviso} dias de aviso', size=13, anchor='middle'))
    my = ay + 84
    xm = X(mini)
    out.append(rule(f'M{xm:.1f},{my} H{xc:.1f}', S.CONC, 2))
    out.append(rule(f'M{xm:.1f},{my - 6} v12 M{xc:.1f},{my - 6} v12', S.CONC, 1.4))
    if narrow:
        out.append(gloss(xc, my + 26, '60 dias, mínimo', size=14, col=S.CONC, anchor='end'))
        out.append(gloss(xc, my + 44, 'da cláusula 13ª', size=14, col=S.CONC, anchor='end'))
        H = my + 58
    else:
        out.append(gloss(xm - 10, my + 5, '60 dias, mínimo da cláusula 13ª', size=15, col=S.CONC, anchor='end'))
        H = my + 26
    return S.svg(W, H, 'O aviso de 236 dias dado pela Antarctica, contra os 60 dias mínimos da cláusula 13ª', out), []
