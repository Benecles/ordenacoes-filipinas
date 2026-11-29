"""Aula 09 closing knot: the re-tensioned cord tied to Aula 10, where its ends are untied, cut or let go. No params."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 160, 62


def build(p):
    if p.get("portrait"):
        return H.nozinho_portrait('Aula 09 · Revisão dos contratos', 'a revisão modifica ou resolve o vínculo', 'Aula 10 · Extinção dos contratos', 'como o vínculo termina →', 'aula-10.html#c3')
    bx = 420
    o = [H.cord(0, bx - 30, Y, amp=6, half=16, taper=20),
         H.rule(f'M{bx - 30},{Y - 12} V{Y + 12}', S.INK, 1.2), H.rule(f'M{bx - 16},{Y - 12} V{Y + 12}', S.INK, 1.2),
         H.rule(f'M{bx - 30},{Y - 8} H{bx - 16} M{bx - 30},{Y + 8} H{bx - 16}', S.INK, 1.0),
         H.rule(f'M{bx - 16},{Y} H{bx + 20}', S.DIF, 2.0),
         H.cord(bx + 20, 700, Y, amp=3, half=22, taper=20), H.mark(700, Y, solid=True)]
    for k, (dy, op) in enumerate([(0, None), (26, '0.7'), (-26, '0.7')]):
        o.append(S.path(f'M700,{Y} C760,{Y} 780,{Y + dy} 840,{Y + dy} H{W - 40 - k * 20}', fill='none', stroke=S.DIF if dy >= 0 else S.CONC,
                        stroke_width=2, stroke_linecap='round', opacity=op))
    o += [H.rule(f'M{W - 80},{Y - 40} V{Y - 12}', S.CONC, 2.0)]
    o += [H.name(6, 118, 'Aula 09 · Revisão dos contratos'), H.gloss(6, 140, 'a revisão modifica ou resolve o vínculo', size=13.5),
          '<a href="aula-10.html#c3">' + H.name(700, 118, 'Aula 10 · Extinção dos contratos', col=S.DIF)
          + H.gloss(700, 140, 'como o vínculo termina e o que subsiste →', size=13.5) + H.rule('M700,147 H940', S.DIF, 1.0) + '</a>']
    return S.svg(W, HT, 'A corda da Aula 09 atada à abertura da Aula 10', o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -8 {W} {HT + 20}"', 1), []
