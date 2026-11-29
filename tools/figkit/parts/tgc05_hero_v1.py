"""Aula 05 hero variant 1: triptych (small multiples). Three frames of one cord: one strand (gratuito), two strands
(oneroso, vantagem certa), two strands through a hatched band (álea). Items 1,2,3,5,6,9 of the craft sheet."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket
from .tgc05_campo import tr


def _g(ident, label, body):
    return (f'<g data-thread="{ident}" data-fio="{ident}" tabindex="0" role="button" aria-label="Traçar {label}" aria-pressed="false">'
            + ''.join(body) + '</g>')


def build(p):
    o = []
    cols = [12, 384, 756]
    heads = [('Gratuito', 'sem álea'), ('Oneroso', 'sem álea'), ('Oneroso', 'com álea')]
    for x, (a, b) in zip(cols, heads):
        o += [name(x, 24, a, size=12), gloss(x + 100, 24, b, size=13.5), rule(f'M{x},34 H{x + 330}', S.INK, 1.0)]
    # A: one strand, the other let go
    o.append(_g('doacao', 'Doação pura', [
        S.path('M12,150 H312', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
        S.path('M90,150 C130,134 170,124 210,118', fill='none', stroke=S.DIF, stroke_width=1.2, opacity='0.45', stroke_linecap='round'),
        mark(12, 150), mark(312, 150, S.CONC, 5), name(12, 128, 'Doação pura', size=12.5), gloss(12, 178, 'vantagem sem encargo'),
        name(312, 178, 'Interpretação estrita', col=S.CONC, anchor='end', size=11.5), gloss(312, 196, 'o benefício não se amplia', anchor='end')]))
    # B: lotes and integralização on one twisted cord, branching to two regimes
    o.append(_g('lotes', 'Lotes de Vandir', [
        cord(384, 652, 120, amp=6.5, half=24, taper=30), mark(384, 120), name(384, 98, 'Lotes de Vandir', size=12.5),
        rule('M652,120 H712', S.DIF, 2.0), mark(712, 120, S.INK, 4.5),
        gloss(384, 148, 'preço e lotes definidos')]))
    o.append(_g('capital', 'Integralização', [
        cord(384, 652, 220, amp=6.5, half=24, taper=30), mark(384, 220), name(384, 198, 'Integralização', size=12.5),
        rule('M652,220 H712', S.DIF, 2.0), mark(712, 220, S.INK, 4.5), gloss(384, 248, 'imóvel por quotas')]))
    o += [name(652, 262, 'Vícios · evicção', anchor='end', size=11.5), gloss(652, 282, 'a utilidade e o direito transmitidos', anchor='end'),
          tr('M712,120 V220', S.INK2, 1.0)]
    # C: swap and loteria through a hatched band
    o += S.hatch(756, 90, 318, 150, step=10, stroke=S.INK2, stroke_width=0.5, opacity='0.5')
    o += [name(756, 262, 'Álea assumida', col=S.INK, size=12), gloss(756, 282, 'o resultado oscila e é suportado')]
    o.append(_g('swap', 'Swap', [cord(756, 1042, 130, amp=6.5, half=24, taper=30), mark(756, 130), name(758, 118, 'Swap', size=12.5, col=S.INK)]))
    o.append(_g('loteria', 'Projeto de loteria', [cord(756, 1042, 200, amp=6.5, half=24, taper=30), mark(756, 200),
                                                    name(758, 188, 'Projeto de loteria', size=12.5)]))
    return S.svg(1080, 300, 'Três quadros da mesma corda: gratuito, oneroso com vantagem certa, oneroso com álea', o), []
