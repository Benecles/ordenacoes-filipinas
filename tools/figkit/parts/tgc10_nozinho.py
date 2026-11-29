"""Aula 10 closing knot: the cord's released ends (untied, cut, let go) return to the course front (o vinculo). No params.
The last lesson ties back, not forward: a hairline carries the ends round to the two loose strands where the course began."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 190, 52


def _s(d, light=False):
    return S.path(d, fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5' if light else None)


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 10 · Extinção dos contratos', 'desatado, cortado ou solto, chega ao fim', 'Teoria Geral dos Contratos', 'voltar ao início do curso →', '../../courses/teoria-geral-dos-contratos/index.html')
    o = [_s(f'M0,{Y - 24} C60,{Y - 24} 60,{Y} 110,{Y}'), _s(f'M0,{Y + 24} C60,{Y + 24} 60,{Y} 110,{Y}', True),
         H.cord(110, 560, Y, amp=7, half=16, taper=20)]
    # three ends: untied (distrato), cut (resolucao), let go (resilicao)
    o += [_s(f'M560,{Y} C640,{Y} 680,{Y - 30} 780,{Y - 30}'), _s(f'M560,{Y} C640,{Y} 680,{Y - 22} 770,{Y - 8}', True),
          H.mark(786, Y - 30, S.DIF, r=4.5), H.mark(776, Y - 8, S.DIF, r=4.5), H.name(806, Y - 26, 'Distrato')]
    o += [_s(f'M560,{Y} H700'), H.rule(f'M704,{Y - 12} L714,{Y + 12}', S.CONC, 2.4), H.name(806, Y + 8, 'Resolução', col=S.CONC)]
    o += [_s(f'M560,{Y} C610,{Y + 6} 650,{Y + 40} 700,{Y + 60}'), H.mark(706, Y + 62, S.DIF, r=4.5), H.name(806, Y + 66, 'Resilição')]
    # the return: a hairline round the whole drawing, into the strands where the course began
    o += [H.rule(f'M950,{Y + 4} C1050,{Y + 4} 1060,128 960,128 H120 C60,128 30,100 30,{Y + 34}', S.INK2, 1.0),
          H.rule(f'M24,{Y + 44} L30,{Y + 34} L36,{Y + 44}', S.INK2, 1.0)]
    o += [H.name(6, 160, 'Aula 10 · Extinção dos contratos'),
          H.gloss(6, 182, 'desatado, cortado ou solto, o vínculo chega ao fim', size=13.5),
          '<a href="../../courses/teoria-geral-dos-contratos/index.html">'
          + H.name(700, 160, 'Teoria Geral dos Contratos', col=S.DIF)
          + H.gloss(700, 182, 'as pontas soltas voltam ao início do curso →', size=13.5)
          + H.rule('M700,189 H945', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'As pontas soltas do cordão da Aula 10 voltam ao início do curso', o).replace(
        f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
