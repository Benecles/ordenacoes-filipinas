"""Aula 08 hero variant 1: triptych (small multiples). One frame, three moments: the cedido's post stands still, the
cord leaves the cedente's lane for the cessionário's. Craft items 1,2,3,5,6,9; surprise: the orange cut is crossed by the
cord only in the last frame, and the cedente's lane stays as a ghost. Threads: origem, ajuste, entrada."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss


def _g(key, label, body):
    return (f'<g data-thread="{key}" data-fio="{key}" tabindex="0" role="button" aria-label="Traçar {label}" aria-pressed="false">'
            + ''.join(body) + '</g>')


def build(p):
    o = []
    xs = (10, 355, 700)
    Y1, Y2 = 112, 196
    heads = (('Origem', 'as partes no contrato de origem'), ('Ajuste', 'o ajuste aguarda a anuência do cedido'),
             ('Entrada', 'o cessionário entra e o cedente sai'))
    for x, (h, g) in zip(xs, heads):
        o += [name(x, 26, h, size=12), rule(f'M{x},38 H{x + 296}', S.INK, 1.0), gloss(x, 262, g, size=14.5),
              rule(f'M{x + 284},{Y1 - 24} V{Y2 + 24}', S.INK, 1.0), name(x + 296, Y1 - 36, 'cedido', S.INK, anchor='end', size=11)]
    # frame 1: cord on the cedente's lane
    x = xs[0]
    o.append(_g('origem', 'o contrato de origem', [
        cord(x + 30, x + 276, Y1, amp=6.5, half=22, taper=26), mark(x + 30, Y1, S.INK2), mark(x + 284, Y1, S.INK, 5, solid=True),
        name(x + 30, Y1 - 20, 'cedente', S.INK2, size=11)]))
    # frame 2: the agreement is a hairline between lanes; the cord has not moved; the cut waits
    x = xs[1]
    o.append(_g('ajuste', 'o ajuste', [
        cord(x + 30, x + 276, Y1, amp=6.5, half=22, taper=26), mark(x + 30, Y1, S.INK2), mark(x + 284, Y1, S.INK, 5, solid=True),
        rule(f'M{x + 30},{Y1 + 9} V{Y2 - 9}', S.INK2, 1.0, '3 4'), mark(x + 30, Y2, S.DIF),
        rule(f'M{x + 38},{Y2} H{x + 270}', S.MUTED, 1.0, '3 5'), rule(f'M{x + 210},{Y2 - 12} V{Y2 + 12}', S.CONC, 2.0),
        name(x + 30, Y1 - 20, 'cedente', S.INK2, size=11), name(x + 44, Y2 + 28, 'cessionário', S.DIF, size=11)]))
    # frame 3: the cord now runs the cessionário's lane through the cut; the cedente's lane stays as a ghost
    x = xs[2]
    o.append(_g('entrada', 'a entrada do cessionário', [
        rule(f'M{x + 38},{Y1} H{x + 276}', S.MUTED, 1.0, '3 5'), mark(x + 30, Y1, S.MUTED, 6.5),
        mark(x + 30, Y2, S.DIF, solid=True), cord(x + 38, x + 276, Y2, amp=6.5, half=22, taper=26),
        rule(f'M{x + 210},{Y2 - 12} V{Y2 + 12}', S.CONC, 2.0), mark(x + 284, Y2, S.INK, 5, solid=True),
        name(x + 30, Y1 - 20, 'cedente · sai', S.MUTED, size=11), name(x + 44, Y2 + 28, 'cessionário · entra', S.DIF, size=11)]))
    return S.svg(1010, 280, 'Três momentos do mesmo contrato: o cedido fica, a corda passa da pista do cedente à do cessionário', o), []
