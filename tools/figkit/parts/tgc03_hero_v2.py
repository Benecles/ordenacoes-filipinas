"""Aula 03 hero (studio v2, CEO pick 28/11): one continuous plate. The boa-fé band is a zone the cord runs through:
light parallel hairlines inside it (texture with meaning), named once in blue at its left mouth; it swells around the
formation and outlasts the cord. Hand: tgc01_hand, tgc03_mao."""
from . import svg as S
from . import tgc01_hand as H
from . import tgc03_mao as M

W, HT, Y = 1000, 300, 150
X0, X1 = 150, 985


def _ribbon(sign, f=1.0):
    """One edge of the band (f scales its half-width): starts before the strands meet, widest at the formation,
    tapers after the cord ends."""
    pts = [(X0, Y), (X0 + 60, Y + sign * 34 * f), (400, Y + sign * 58 * f), (560, Y + sign * 64 * f),
           (780, Y + sign * 46 * f), (950, Y + sign * 26 * f), (X1, Y)]
    d = f'M{pts[0][0]},{pts[0][1]} '
    for a, b in zip(pts, pts[1:]):
        xm = (a[0] + b[0]) / 2
        d += f'C{xm},{a[1]} {xm},{b[1]:.1f} {b[0]},{b[1]:.1f} '
    return d


def build(p):
    o = [H.rule(_ribbon(-1), S.INK2, 0.8), H.rule(_ribbon(1), S.INK2, 0.8)]
    for sg in (-1, 1):                                   # the zone's grain: reference weight, very light
        for f in (0.7, 0.4):
            o.append(S.path(_ribbon(sg, f), fill='none', stroke=S.INK2, stroke_width=0.5, opacity='0.35', stroke_linecap='round'))
    o.append(H.name(X0 - 12, Y + 4, 'Boa-fé objetiva', col=S.DIF, anchor='end'))
    # tratativas: loose strands, the orange cut (the one surprise); proposta; join; laid cord; free end
    o.append(H.wire('b0', 'Tratativas', M.strands(190, 340, Y, gap=30, w=2.0)
                    + [H.name(190, 62, 'Tratativas'), H.gloss(190, 82, 'Asti / CBD · ruptura', size=13)]))
    o += M.cut(364, Y, h=42)
    o.append(H.wire('b1', 'Proposta', [H.rule(f'M440,{Y} H560', S.DIF, 2.0), H.mark(440, Y),
                    S.path(f'M470,{Y + 36} C520,{Y + 36} 520,{Y} 560,{Y}', fill='none', stroke=S.DIF, stroke_width=2, opacity='0.5'),
                    H.name(440, 62, 'Proposta'), H.gloss(440, 82, 'sem termos essenciais, não há proposta', size=13)]))
    o.append(H.wire('b2', 'Aceitação', [H.mark(560, Y, solid=True), H.cord(560, 870, Y, taper=22),
                    H.name(560, 224, 'Aceitação', anchor='middle', col=S.DIF), H.gloss(560, 244, 'o vínculo se forma', anchor='middle', col=S.DIF)]))
    o.append(H.wire('b3', 'Execução', [H.mark(700, Y, r=5), H.mark(870, Y, r=5.5),
                    H.rule(f'M870,{Y} C900,{Y} 915,{Y - 8} 935,{Y - 8}', S.DIF, 2.0, '3 4'),
                    H.name(700, 62, 'Execução'), H.gloss(700, 82, 'Consórcio · confiança · art. 187', size=13),
                    H.name(960, 224, 'Após cumprir', anchor='end'), H.gloss(960, 244, 'a faixa continua', anchor='end', size=13)]))
    return S.svg(W, HT, 'A faixa da boa-fé envolve o cordão antes, durante e depois do contrato', o), []
