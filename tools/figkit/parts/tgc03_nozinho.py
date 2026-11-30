"""Aula 03 closing knot: the cord leaves this lesson with one strand taken on and one left open, into Aula 04."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 03 · Boa-fé e formação', 'o acordo se forma entre oferta e aceitação', 'Aula 04 · Incidentes da formação', 'celebrar depois outro contrato →', 'aula-04.html#c1')
    o = [H.cord(0, 470, Y, amp=7, half=16, taper=20)]
    # the cord splits: one strand goes on to Aula 04, the other makes a bight and ends open (the point left open)
    o += [S.path(f'M470,{Y} C560,{Y} 640,{Y - 10} {W},{Y - 14}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          S.path(f'M470,{Y} C530,{Y} 560,{Y + 30} 610,{Y + 30} C660,{Y + 30} 676,{Y + 12} 650,{Y + 6}', fill='none', stroke=S.DIF,
                 stroke_width=2, stroke_linecap='round', opacity='0.55'),
          H.mark(650, Y + 6, r=5), H.mark(470, Y, solid=True, r=5)]
    o += [H.name(6, 118, 'Aula 03 · Boa-fé objetiva e formação', size=14.5),
          H.gloss(6, 140, 'o acordo se forma entre oferta e aceitação', size=13.5),
          '<a href="aula-04.html#c1">'
          + H.name(700, 118, 'Aula 04 · Incidentes da formação', col=S.DIF, size=14.5)
          + H.gloss(700, 140, 'a obrigação de celebrar depois outro contrato →', size=13.5)
          + H.rule('M700,147 H1010', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 03 segue para a Aula 04 com um ponto deixado em aberto', o).replace(
        f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
