"""Aula 07 hero, variant 1: the clause as the real object, the acts hung on a vertical cord (spread). No params."""
from . import svg as S
from . import tgc01_hand as H

W, HT = 1083, 340
CX = 790


def build(p):
    lines = ['Caso os contratos supramencionados, que estão', 'em processo de tratativas para renovação, não',
             'venham a ser renovados, não fará jus do', 'pagamento do valor combinado do preço da aquisição.']
    o = [H.name(0, 22, 'Cláusula terceira', col=S.INK2), H.art(0, 44, 'TJSP · AC 1000680 · p. 8')]
    for i, ln in enumerate(lines):
        o.append(S.text(14, 92 + i * 34, ln, size=21, family=S.SERIF, fill=S.INK, font_style='italic'))
    o += [H.rule('M2,70 H-6 V198 H2', S.INK2, 1.0),
          H.rule('M560,129 V198 H552', S.CONC, 1.5), H.gloss(572, 164, 'preço ligado à renovação', col=S.CONC),
          H.rule(f'M560,164 H566', S.CONC, 1.0),
          H.rule(f'M610,92 C690,92 720,40 {CX - 8},40', S.INK2, 0.5)]
    o += [H.name(0, 266, 'Art. 112', col=S.INK2), H.gloss(0, 286, 'intenção declarada, sentido comum das partes'),
          H.name(0, 316, 'Art. 113', col=S.INK2), H.gloss(0, 336, 'conjunto e execução, boa-fé e usos do tráfego')]
    ys = [78, 136, 194, 252]
    vc = f'<g transform="translate({CX} 40) rotate(90)">' + H.cord(0, 270, 0, taper=24) + '</g>'
    o += [vc, H.mark(CX, 40)]
    for y, nm in zip(ys, ['Administração assumida', 'Passivo assumido', 'Primeira parcela paga', 'Receitas recebidas']):
        o += [H.mark(CX, y), H.name(CX + 22, y + 4, nm)]
    o += [H.mark(CX, 316, solid=True), H.name(CX + 22, 312, 'Solução · TJSP', col=S.DIF),
          H.gloss(CX + 22, 332, 'efeito imediato, renovação não condiciona')]
    return S.svg(W, HT, 'A cláusula terceira e os atos de André, pendurados numa corda até a solução do TJSP', o).replace('viewBox="0 0', 'viewBox="-14 -4', 1).replace(f'{W} {HT}"', f'{W + 14} {HT + 8}"', 1), []
