"""Aula 04 closing knot: the cord, its open ends all resolved, tied toward Aula 05 (o vinculo). No params.
The cord passes once through a hollow ring and goes on as a single plain line toward the next lesson."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 150, 56


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 04 · Incidentes da formação', 'cada abertura se resolve no contrato', 'Aula 05 · Classificação I', 'a forma exigida pelo art. 108 →', 'aula-05.html#forma')
    cx, r = 540, 30
    o = [H.cord(0, cx - r - 4, Y, amp=7, half=16, taper=20),
         S.path(f'M{cx - r},{Y} A{r},{r} 0 1 1 {cx + r},{Y} A{r},{r} 0 1 1 {cx - r},{Y}', fill='none', stroke=S.DIF, stroke_width=2),
         S.path(f'M{cx - r + 6},{Y - 18} C{cx - 10},{Y - 2} {cx + 10},{Y + 2} {cx + r + 4},{Y} H{W}', fill='none',
                stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
         S.path(f'M{cx - r - 4},{Y} H{cx - r + 6}', fill='none', stroke=S.PAPER, stroke_width=6),
         H.rule(f'M{cx - r - 4},{Y} H{cx - r + 2}', S.DIF, 2.0),
         H.mark(W - 6, Y, S.DIF),
         H.name(6, 112, 'Aula 04 · Incidentes da formação'),
         H.gloss(6, 134, 'cada abertura se resolve no contrato formado', size=13.5),
         '<a href="aula-05.html#forma">' + H.name(700, 112, 'Aula 05 · Classificação dos contratos I', col=S.DIF)
         + H.gloss(700, 134, 'a forma exigida pelo art. 108 →', size=13.5) + H.rule('M700,141 H905', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 04 atada à Aula 05', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
