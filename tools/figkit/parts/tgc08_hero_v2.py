"""Aula 08 hero variant 2: the sleeve. The contract is one cord from the cessionário's post to the cedido; the position
is a sleeve on it with three pendants (direitos, deveres, exceções). The sleeve slides from the cedente's ghost end across
the orange cut. Craft items 1,2,3,4,7,8,9; surprise: the cord never moves, only its sleeve. Threads: the three pendants."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket


def _sleeve(x, y, col, w, dash=None):
    return S.path(f'M{x},{y - 17} a9,17 0 1 0 0.01,0', fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash) \
        + rule(f'M{x},{y - 17} V{y + 17}', col, 1.0, dash)


def build(p):
    o = []
    Y, XG, XC, XD = 118, 120, 520, 920
    # the ghost lane (the ajuste) and the cord that stays
    o += [rule(f'M{XG + 10},{Y} H{XC - 10}', S.MUTED, 1.0, '4 5'), cord(XC + 8, XD - 8, Y, amp=7, half=24, taper=30),
          mark(XG, Y, S.MUTED), mark(XC, Y, S.DIF, solid=True), mark(XD, Y, S.INK, solid=True),
          name(XG, Y - 34, 'cedente · sai', S.INK2, anchor='middle', size=13.5), name(XC - 16, Y + 30, 'cessionário · entra', S.DIF, anchor='end', size=13.5),
          name(XD, Y - 34, 'cedido', S.INK, anchor='middle', size=13.5), gloss(720, Y - 38, 'o mesmo contrato', S.INK2, anchor='middle', size=13)]
    # ghost sleeve at the cedente, real sleeve on the cord; the arc is the passage, and the orange cut sits on it
    SX = XC + 76
    o += [_sleeve(XG + 40, Y, S.MUTED, 1.2, '3 3'), rule(f'M{XG + 50},{Y - 24} C240,{Y - 78} 420,{Y - 78} {XC + 66},{Y - 24}', S.INK2, 1.0),
          rule(f'M{XC + 58},{Y - 32} l8,8 l-2,-11', S.INK2, 1.0),
          rule('M342,40 V68', S.CONC, 2.0), gloss(342, 26, 'anuência de quem permanece', S.CONC, anchor='middle', size=13)]
    o.append(_sleeve(SX, Y, S.DIF, 2.0))
    o.append(bracket(SX - 22, SX + 22, Y + 24, up=False, col=S.DIF))
    # three leaders fan out from the sleeve to dots on one vertical; labels share one left edge in open paper
    XL = 664
    for w, sx, yl in (('direitos', SX + 16, 214), ('deveres', SX, 244), ('exceções', SX - 16, 274)):
        o.append(f'<g data-thread="{w}" data-fio="{w}" tabindex="0" role="button" aria-pressed="false" aria-label="Traçar {w}">'
                 + rule(f'M{sx},{Y + 28} L{XL},{yl}', S.DIF if w == 'deveres' else S.INK2, 1.0) + mark(XL, yl, S.DIF, 3.5, solid=True)
                 + name(XL + 14, yl + 4, w, S.INK, size=13.5) + S.rect(sx - 4, Y + 28, XL - sx + 110, yl - Y - 20, fill='none', stroke='none', pointer_events='all') + '</g>')
    o.append(gloss(SX + 150, Y + 48, 'a posição passa como unidade', S.DIF, size=13))
    return S.svg(1000, 296, 'A posição é uma luva na corda: passa do cedente ao cessionário pela anuência do cedido, e o contrato fica o mesmo', o), []
