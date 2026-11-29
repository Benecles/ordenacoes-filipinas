"""Aula 02 closing knot: this lesson's cord tied to the opening of Aula 03 (o vinculo). No params."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 02 · Princípios contratuais', 'liberdade, força obrigatória e terceiros', 'Aula 03 · Boa-fé e formação', 'a confiança passa a exigir condutas →', 'aula-03.html')
    o = [H.cord(0, 470, Y, amp=7, half=16, taper=20), H.mark(490, Y, S.DIF), H.mark(520, Y, S.DIF, solid=True)]
    x0 = 530
    o += [S.path(f'M{x0},{Y} C{x0 + 80},{Y} {x0 + 120},{Y - 22} {x0 + 220},{Y - 24} S{W - 60},{Y - 28} {W},{Y - 34}',
                 fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
          S.path(f'M{x0},{Y} C{x0 + 80},{Y} {x0 + 120},{Y + 22} {x0 + 220},{Y + 24} S{W - 60},{Y + 28} {W},{Y + 34}',
                 fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5')]
    o += [H.name(6, 118, 'Aula 02 · Princípios contratuais'),
          H.gloss(6, 140, 'liberdade, força obrigatória e respeito dos terceiros', size=13.5),
          '<a href="aula-03.html">' + H.name(600, 118, 'Aula 03 · Boa-fé objetiva e formação do contrato', col=S.DIF)
          + H.gloss(600, 140, 'a confiança passa a exigir condutas →', size=13.5) + H.rule('M600,147 H820', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 02 atada à abertura da Aula 03', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
