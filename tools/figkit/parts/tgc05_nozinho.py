"""Aula 05 closing knot: this lesson's cord tied to the opening of Aula 06 (o vinculo). No params.
Two interlocked rings (a chain-link tie): the left ring takes Aula 01's cord, the right ring lets Aula 02's strands out."""
import math
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62
CL, CR, RX, RY = 510, 574, 46, 28


def _arc(cx, a0, a1, **kw):
    pts = []
    for i in range(21):
        t = math.radians(a0 + (a1 - a0) * i / 20)
        pts.append(f'{cx + RX * math.cos(t):.1f},{Y + RY * math.sin(t):.1f}')
    return S.path('M' + ' L'.join(pts), fill='none', stroke_linecap='round', **kw)


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 05 · Classificação I', 'vantagem, álea e tempo do vínculo', 'Aula 06 · Classificação II', 'quem exige sem ter cumprido →', 'aula-06.html')
    o = [H.cord(0, 460, Y, amp=7, half=16, taper=20), H.rule(f'M460,{Y} H{CL - RX}', S.DIF, 2.0)]
    ring = lambda cx, op: S.path(f'M{cx - RX},{Y} A{RX},{RY} 0 1 0 {cx + RX},{Y} A{RX},{RY} 0 1 0 {cx - RX},{Y}', fill='none',
                                 stroke=S.DIF, stroke_width=2, opacity=op)
    o += [ring(CL, None), ring(CR, '0.6'),
          _arc(CL, -60, -26, stroke=S.PAPER, stroke_width=6), _arc(CL, -58, -28, stroke=S.DIF, stroke_width=2),
          _arc(CR, 120, 154, stroke=S.PAPER, stroke_width=6), _arc(CR, 122, 152, stroke=S.DIF, stroke_width=2, opacity='0.6')]
    x0 = CR + RX
    o += [S.path(f'M{x0},{Y} C{x0 + 70},{Y} {x0 + 110},{Y - 22} {x0 + 200},{Y - 24} S{W - 60},{Y - 28} {W},{Y - 34}',
                 fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          S.path(f'M{x0},{Y} C{x0 + 70},{Y} {x0 + 110},{Y + 22} {x0 + 200},{Y + 24} S{W - 60},{Y + 28} {W},{Y + 34}',
                 fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5')]
    o += [H.name(6, 118, 'Aula 05 · Classificação dos contratos I', size=15),
          H.gloss(6, 140, 'vantagem, álea e tempo do vínculo', size=15.5),
          '<a href="aula-06.html">'
          + H.name(640, 118, 'Aula 06 · Classificação dos contratos II', col=S.DIF, size=15)
          + H.gloss(640, 140, 'quem exige, enquanto o outro não cumpriu →', size=15.5)
          + H.rule('M640,147 H960', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 05 atada à abertura da Aula 06', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
