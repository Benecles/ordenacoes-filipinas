"""Aula 08 closing knot: the cord handed to its new holder, hooked to the opening of Aula 09 (o vinculo). No params.
A hook and an eye: the cessionário's cord ends in an eye, Aula 09's strands come through it ready to be re-tensioned."""
import math
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62
EX = 640   # the eye


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 08 · Cessão da posição', 'o contrato continua com outro titular', 'Aula 09 · Revisão dos contratos', 'se as prestações podem ser revistas →', 'aula-09.html')
    o = [H.cord(0, 330, Y, amp=7, half=16, taper=20), H.mark(330, Y, S.MUTED), H.mark(384, Y, S.DIF, solid=True),
         H.rule(f'M336,{Y - 10} C350,{Y - 30} 366,{Y - 30} 378,{Y - 10}', S.INK2, 1.0),
         H.cord(384, EX - 40, Y, amp=7, half=16, taper=20)]
    # the eye (hairline ring) and the hook of Aula 09's cord passing through it
    o += [S.path(f'M{EX - 40},{Y} H{EX - 26}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          S.path(f'M{EX},{Y} m-26,0 a26,18 0 1 0 52,0 a26,18 0 1 0 -52,0', fill='none', stroke=S.DIF, stroke_width=2),
          S.path(f'M{W},{Y + 30} C{W - 120},{Y + 30} {EX + 130},{Y + 26} {EX + 60},{Y + 8} C{EX + 22},{Y - 2} {EX + 4},{Y - 12} {EX - 6},{Y - 2}',
                 fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.6'),
          S.path(f'M{W},{Y - 4} C{W - 120},{Y - 4} {EX + 170},{Y + 4} {EX + 80},{Y + 2}', fill='none', stroke=S.DIF,
                 stroke_width=2, stroke_linecap='round', opacity='0.6')]
    o += [H.name(6, 118, 'Aula 08 · Cessão da posição contratual'),
          H.gloss(6, 140, 'o contrato continua com outro titular', size=13.5),
          '<a href="aula-09.html">'
          + H.name(700, 118, 'Aula 09 · Revisão dos contratos', col=S.DIF)
          + H.gloss(700, 140, 'se as prestações podem ser revistas →', size=13.5)
          + H.rule('M700,147 H905', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 08 atada à abertura da Aula 09', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
