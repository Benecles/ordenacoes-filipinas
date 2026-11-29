"""Aula 07 ledger: each of Pothier's rules the Code took up, followed along a cord to the article where it reappears. No params.
A turned passage: the paragraph that maps the rules to arts. 112 and 113, drawn as a hairline ledger."""
from . import svg as S
from . import tgc01_hand as H

W, RH, Y0 = 1083, 62, 44


def build(p):
    rows = [('1ª regra', 'a intenção comum das partes', 'art. 112', 'a intenção declarada', False),
            ('4ª e 5ª regras', 'o uso do país e as cláusulas de uso', 'art. 113, § 1º, II', 'usos e práticas do mercado', False),
            ('7ª regra', 'a dúvida contra quem estipulou', 'art. 113, § 1º, IV', 'a favor de quem não redigiu', False),
            ('Lei de 2019', 'sem regra de Pothier', 'art. 113, § 1º, I e § 2º', 'comportamento posterior e regras pactuadas', True)]
    xa, xb = 330, 700
    o = [H.name(6, 18, 'Regra de Pothier', col=S.INK2, size=14.5), H.name(xb + 28, 18, 'Onde reaparece', col=S.INK2, size=14.5),
         H.rule(f'M0,28 H{W}', S.INK, 1.0)]
    for i, (a, g, art, gl, new) in enumerate(rows):
        y = Y0 + i * RH + 22
        o += [H.name(6, y - 4, a, size=14.5), H.gloss(6, y + 16, g)]
        if new:
            o += [H.rule(f'M{xa - 40},{y - 12} V{y + 12}', S.CONC, 2.0), H.cord(xa - 24, xb, y, taper=24), H.mark(xb + 8, y, solid=True)]
        else:
            o += [H.mark(xa, y), H.cord(xa + 14, xb - 8, y, taper=24), H.mark(xb + 8, y, solid=True)]
        o += [H.art(xb + 28, y - 4, art, col=S.INK, size=14.5), H.gloss(xb + 28, y + 16, gl),
              H.rule(f'M0,{y + 34} H{W}', S.INK2, 0.5)]
    h = Y0 + len(rows) * RH + 14
    return S.svg(W, h, 'Regras de Pothier e os artigos em que reaparecem', o), []
