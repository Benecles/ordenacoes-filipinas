"""Tânia's distrato on two scales: the 60-month term and the money (REsp 1.040.606). Ink on paper.

Time: a ruler of 60 months from 5 Sep 2000; the cord runs 22 whole months and at July 2002 its strands are untied.
Money: R$ 61.560,00 whole contract, R$ 41.521,30 paid, R$ 28.938,36 to be returned in six monthly instalments.
Line lengths are proportional to the sums. Params: narrow (bool).
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import strand

TOTAL, PAID, BACK = 61560.00, 41521.30, 28938.36


def brl(v):
    s = f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s


def build(p):
    narrow = p.get('narrow', False)
    W = 360 if narrow else 700
    x0, wb = 18, W - 36
    out = [gloss(x0, 26, 'Prazo de 60 meses, a contar de 5 de setembro de 2000', size=15)]
    ty = 76
    cw = wb / 60
    mx = x0 + 22 * cw
    out.append(rule(f'M{mx:.1f},{ty} H{x0 + wb}', S.MUTED, 1))
    out.append(rule(' '.join(f'M{x0 + i * cw:.1f},{ty - 4} V{ty + 4}' for i in range(0, 61)), S.MUTED, 1))
    out.append(cord(x0, mx - 14, ty, amp=7, half=16, taper=22))
    out.append(strand(f'M{mx - 14:.1f},{ty} C{mx:.1f},{ty} {mx + 8:.1f},{ty - 12} {mx + 30:.1f},{ty - 13}'))
    out.append(strand(f'M{mx - 14:.1f},{ty} C{mx:.1f},{ty} {mx + 8:.1f},{ty + 12} {mx + 24:.1f},{ty + 14}', light=True))
    out.append(mark(mx + 34, ty - 13, S.DIF, r=4))
    out.append(mark(mx + 28, ty + 14, S.DIF, r=4))
    out.append(name(mx + 12, ty + 44, 'julho de 2002', size=12))
    out.append(gloss(mx + 12, ty + 62, 'acordo de rescisão', size=14))
    out.append(gloss(x0, ty + 30, '1º mês', size=13, col=S.MUTED))
    out.append(gloss(W - x0, ty + 30, '60º mês', size=13, col=S.MUTED, anchor='end'))
    by = 212
    out.append(gloss(x0, by - 30, 'Valores em reais', size=15))
    xp, xb = x0 + wb * PAID / TOTAL, x0 + wb * BACK / TOTAL
    out.append(rule(f'M{x0},{by} H{x0 + wb}', S.MUTED, 1))
    out.append(rule(f'M{x0},{by + 14} H{xp:.1f}', S.INK, 1.2))
    out.append(rule(f'M{x0},{by + 28} H{xb:.1f}', S.DIF, 2.2))
    for x, y1 in ((x0 + wb, by + 36), (xp, by + 36), (xb, by + 36)):
        out.append(rule(f'M{x:.1f},{by - 5} V{y1}', S.INK2, 1))
    if narrow:
        out.append(gloss(x0, by + 64, brl(BACK) + ' a devolver', size=14))
        out.append(gloss(x0, by + 82, 'em seis parcelas mensais', size=14))
        out.append(gloss(xp - 6, by + 108, 'pago ' + brl(PAID), size=14, anchor='end'))
        out.append(gloss(W - x0, by + 130, 'valor total ' + brl(TOTAL), size=14, anchor='end'))
        H = by + 146
    else:
        out.append(gloss(xb - 8, by + 56, brl(BACK) + ' a devolver em seis parcelas mensais', size=14, anchor='end'))
        out.append(gloss(xp - 6, by + 76, 'pago ' + brl(PAID), size=14, anchor='end'))
        out.append(gloss(W - x0 - 6, by + 96, 'valor total ' + brl(TOTAL), size=14, anchor='end'))
        H = by + 112
    return S.svg(W, H, "O distrato de Tânia: o prazo de sessenta meses e os valores pago e a devolver", out), []
