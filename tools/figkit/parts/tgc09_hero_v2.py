"""Aula 09 hero variant 2 · SMALL MULTIPLES: the same frame three times (lesão / álea normal / fora do risco).
Craft items: 1 weights, 3 type, 4 gloss, 5 small multiples, 8 air, 9 surprise = only the third cord carries a turnbuckle and runs out of its frame."""
from . import svg as S
from . import tgc01_hand as H

W, HT = 1083, 270
PW, Y = 330, 112


def build(p):
    o = []
    for i in range(3):
        x0 = 8 + i * (PW + 31)
        x1 = x0 + PW - 16
        o += [H.rule(f'M{x0},{Y - 52} V{Y + 52}', S.INK2, 0.5)]
        if i == 0:      # lesão: both strands tied at signing, one already shorter than the other
            o += [S.path(f'M{x0 + 14},{Y} C{x0 + 90},{Y} {x0 + 110},{Y - 16} {x0 + 170},{Y - 16} H{x1 - 10}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
                  S.path(f'M{x0 + 14},{Y} C{x0 + 90},{Y} {x0 + 110},{Y + 16} {x0 + 170},{Y + 16} H{x1 - 70}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5'),
                  H.rule(f'M{x1 - 66},{Y + 16} H{x1 - 10}', S.CONC, 1.0, '2 4'),
                  H.rule(f'M{x1 - 10},{Y + 6} V{Y + 26}', S.CONC, 2.0),
                  H.mark(x0 + 14, Y, solid=True, r=5), H.name(x0 + 8, 36, 'Lesão'), H.art(x0 + 78, 36, 'art. 157'),
                  H.gloss(x0 + 8, 214, 'desproporção manifesta, medida na assinatura')]
        elif i == 1:    # álea normal: the cord oscillates inside its two guides
            o += [H.rule(f'M{x0 + 14},{Y - 26} H{x1}', S.INK2, 0.5), H.rule(f'M{x0 + 14},{Y + 26} H{x1}', S.INK2, 0.5),
                  H.cord(x0 + 22, x1 - 8, Y, amp=15, half=26, taper=26),
                  H.mark(x0 + 14, Y, solid=True, r=5), H.name(x0 + 8, 36, 'Álea normal'), H.art(x0 + 128, 36, 'art. 421-A, III'),
                  H.gloss(x0 + 8, 214, 'a margem de oscilação do ganho e da perda')]
        else:           # fora do risco: the cord leaves its guides; a turnbuckle takes it up
            o += [H.rule(f'M{x0 + 14},{Y - 26} H{x0 + 190}', S.INK2, 0.5), H.rule(f'M{x0 + 14},{Y + 26} H{x0 + 190}', S.INK2, 0.5),
                  H.cord(x0 + 22, x0 + 190, Y, amp=15, half=26, taper=26),
                  S.path(f'M{x0 + 190},{Y} C{x0 + 220},{Y} {x0 + 226},{Y - 46} {x0 + 260},{Y - 46} H{x1 + 12}', fill='none', stroke=S.CONC, stroke_width=2, stroke_linecap='round'),
                  H.rule(f'M{x0 + 190},{Y - 12} V{Y + 12}', S.CONC, 2.0),
                  H.rule(f'M{x0 + 262},{Y - 56} V{Y - 36} M{x0 + 282},{Y - 56} V{Y - 36}', S.INK, 1.2),
                  H.rule(f'M{x0 + 262},{Y - 52} H{x0 + 282} M{x0 + 262},{Y - 40} H{x0 + 282}', S.INK, 1.0),
                  H.mark(x0 + 14, Y, solid=True, r=5), H.name(x0 + 8, 36, 'Onerosidade excessiva'), H.art(x0 + 8, 56, 'arts. 478–480'),
                  H.gloss(x0 + 8, 214, 'fato extraordinário e imprevisível, fora do risco')]
    return S.svg(W, HT, 'Três momentos da mesma corda: lesão, álea normal e onerosidade excessiva', o), []
