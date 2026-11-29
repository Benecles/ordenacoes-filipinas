"""Aula 08 hero variant 3: key and lock. The contract is the lock and stays; the position is a key whose shaft is the cord
and whose three teeth are direitos, deveres, exceções. The cedente's key lies withdrawn (dashed); the cessionário's is
turned in the lock by the orange cut. Craft items 1,2,3,7,8,9; surprise: the lock's profile is the shape of the position.
Threads: the three teeth."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss


def build(p):
    o = []
    Y, YG = 190, 64
    TX = (600, 632, 664)              # teeth x
    TH = (24, 42, 32)                 # teeth depth
    LX = 706                          # the lock's wall
    for key, y, col, dash, w in (('g', YG, S.MUTED, '4 4', 1.0), ('k', Y, S.DIF, None, 2.0)):
        if key == 'g':
            o += [rule(f'M{110 + 10},{y} H592', col, 1.0, dash), mark(110, y, col)]
            for x, h in zip(TX, TH):
                o.append(rule(f'M{x - 7},{y} V{y + h} H{x + 7} V{y}', col, 1.0, dash))
        else:
            o += [cord(110 + 8, 592, y, amp=7, half=24, taper=30), mark(110, y, col, 8.5, solid=True)]
            o.append(S.path(f'M110,{y} m-16,0 a16,16 0 1 0 32,0 a16,16 0 1 0 -32,0', fill='none', stroke=col, stroke_width=1.0, opacity='0.6'))
            for x, h in zip(TX, TH):
                o.append(rule(f'M{x - 7},{y} V{y + h} H{x + 7} V{y}', col, 2.0))
    # the lock: a profile that follows the teeth, then the wall and the cedido at its top
    prof = f'M{TX[0] - 14},{Y - 2} V{Y + TH[0] + 7} H{TX[0] + 16} V{Y + TH[1] + 7} H{TX[1] + 16} V{Y + TH[2] + 7} H{LX} V{Y - 2}'
    o += [rule(prof, S.INK, 1.0), rule(f'M{LX},46 V{Y - 2}', S.INK, 1.0), rule(f'M{LX},{Y + TH[2] + 7} V262', S.INK, 1.0),
          mark(LX, 46, S.INK, 5, solid=True), name(LX + 14, 50, 'cedido', S.INK, size=11), gloss(LX + 14, 70, 'o mesmo contrato', S.INK2, size=13),
          rule(f'M{LX - 12},{Y - 14} V{Y + 12}', S.CONC, 2.0), gloss(LX + 14, Y + 4, 'anuência de quem permanece', S.CONC, size=13)]
    o += [name(110, YG - 30, 'cedente · sai', S.MUTED, anchor='middle', size=11), name(110, Y - 34, 'cessionário · entra', S.DIF, anchor='middle', size=11),
          gloss(340, YG - 14, 'a posição retirada', S.MUTED, anchor='middle', size=13), gloss(340, Y - 18, 'a mesma posição, inteira', S.DIF, anchor='middle', size=13)]
    # teeth are the threads: leaders stepping down and away, labels to the left of each leader
    for (w, x, h, yl) in (('direitos', TX[0], TH[0], 232), ('deveres', TX[1], TH[1], 252), ('exceções', TX[2], TH[2], 272)):
        o.append(f'<g data-thread="{w}" data-fio="{w}" tabindex="0" role="button" aria-pressed="false" aria-label="Traçar {w}">'
                 + rule(f'M{x},{Y + h + 2} V{yl}', S.DIF, 1.0) + mark(x, yl, S.DIF, 3.5, solid=True) + name(x - 8, yl + 4, w, S.INK, anchor='end', size=11)
                 + S.rect(x - 90, yl - 12, 100, 24, fill='none', stroke='none', pointer_events='all') + '</g>')
    return S.svg(1000, 290, 'Chave e fechadura: a posição é uma chave de três dentes; o contrato é a fechadura, que não muda', o), []
