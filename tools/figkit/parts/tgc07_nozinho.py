"""Aula 07 closing knot: the cord of the reading tied to Aula 08 (o vinculo). No params.
The strand that interpretation read is handed through a ring to a new holder."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 07 · Interpretação', 'o sentido do que foi prometido', 'Aula 08 · Cessão da posição', 'a posição contratual passa a terceiro →', 'aula-08.html#circulacao')
    ring = lambda cx, op: S.circle(cx, Y, 24, fill='none', stroke=S.DIF, stroke_width=2, opacity=op)
    o = [H.cord(0, 440, Y, amp=7, half=16, taper=20), H.mark(450, Y, solid=True),
         H.rule(f'M456,{Y} H{W - 330}', S.DIF, 2.0),
         ring(W - 300, None), ring(W - 262, '0.55'),
         S.path(f'M{W - 238},{Y} H{W}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.55'),
         H.rule(f'M{W - 3},{Y - 6} V{Y + 6}', S.DIF, 2.0)]
    o += [H.name(6, 118, 'Aula 07 · Interpretação dos contratos', size=14.5),
          H.gloss(6, 140, 'o sentido do que foi prometido', size=13.5),
          '<a href="aula-08.html#circulacao">'
          + H.name(W - 470, 118, 'Aula 08 · Cessão da posição contratual', col=S.DIF, anchor=None, size=14.5)
          + H.gloss(W - 470, 140, 'a posição contratual passa a um terceiro →', size=13.5)
          + H.rule(f'M{W - 470},147 H{W - 100}', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 07 passada pelo anel à Aula 08', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
