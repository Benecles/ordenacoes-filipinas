"""Aula 01 chapter openers: the stretch of the cord this chapter is about, with one mark naming its move.
params: mode = negocio | historia | operacao | norma | consumo | destino. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def _strands(x0, x1, y_top, y_bot, y):
    """Two loose strands converging on the cord's first lay at x1."""
    a = f'M{x0},{y_top} C{(x0 + x1) / 2},{y_top} {(x0 + x1) / 2},{y} {x1},{y}'
    b = f'M{x0},{y_bot} C{(x0 + x1) / 2},{y_bot} {(x0 + x1) / 2},{y} {x1},{y}'
    return [S.path(a, fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
            S.path(b, fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round', opacity='0.5')]


def build(p):
    m = p.get('mode', 'negocio')
    o = []
    if m == 'negocio':
        o += _strands(0, 250, 20, 72, Y)
        o += [H.cord(250, W, Y, taper=24), H.mark(250, Y),
              H.name(262, 24, 'Negócio jurídico'), H.gloss(262, 82, 'acordo de vontades com efeitos jurídicos'),
              H.name(6, 90, 'vontade', col=S.INK2, size=12.5)]
        t = 'Negócio jurídico: duas vontades convergem num acordo'
    elif m == 'historia':
        o += [H.cord(0, W, Y, taper=24)]
        for x in range(70, 440, 74):
            o.append(H.mark(x, Y, r=4.5, solid=True))
        o += [H.name(70, 24, 'Forma · XII Tábuas'), H.gloss(70, 82, 'cada nó é uma palavra solene'),
              H.rule(f'M560,{Y - 17} V{Y + 17}', S.INK, 1.4), H.art(572, 30, '1804', size=12.5),
              H.name(572, 82, 'Consentimento'), H.gloss(700, 82, 'a obrigação nasce do acordo')]
        t = 'Da cordas com nós de forma ao cordão liso do consentimento'
    elif m == 'operacao':
        o += [H.cord(120, 760, Y - 8, taper=24), H.mark(120, Y - 8), H.mark(760, Y - 8, solid=True),
              H.rule(f'M760,{Y - 2} C700,{HT + 4} 180,{HT + 4} 120,{Y - 2}', S.INK2, 1.0),
              H.rule(f'M133,{Y + 14} l-9,-8 M133,{Y + 14} l-1,-11', S.INK2, 1.0),
              H.bracket(120, 760, 16, up=True),
              H.name(440, 10, 'Operação econômica', size=12.5, anchor='middle'),
              H.gloss(790, Y - 4, 'a riqueza circula entre as partes')]
        t = 'Operação econômica: o vínculo leva riqueza de uma parte à outra e volta'
    elif m == 'norma':
        o += [H.rule(f'M0,16 H{W}', S.INK, 1.0), H.rule(f'M0,{HT - 14} H{W}', S.INK, 1.0),
              H.cord(0, W, 46, amp=7, taper=24),
              H.name(6, 10, 'Ordem jurídica', col=S.INK2, size=12.5),
              H.rule(f'M660,{HT - 14} V{HT - 28}', S.CONC, 2.0),
              H.name(672, HT - 2, 'Limite', col=S.CONC), H.gloss(752, HT - 2, 'o acordo corre entre limites')]
        t = 'Ordem jurídica: o acordo corre entre limites'
    elif m == 'consumo':
        o += [H.cord(100, 700, Y, taper=24), H.mark(100, Y), H.mark(700, Y, solid=True),
              H.bracket(100, 700, 16, up=True),
              H.name(100, 82, 'Fornecedor'), H.art(100 + 120, 82, 'art. 3º', size=12.5),
              H.name(700, 82, 'Consumidor', anchor='end', col=S.DIF), H.art(712, 82, 'art. 2º', size=12.5),
              H.gloss(400, 12, 'relação de consumo', anchor='middle')]
        t = 'Relação de consumo: fornecedor e consumidor'
    else:
        o += [H.cord(0, 640, Y, taper=24), H.mark(640, Y, solid=True),
              H.rule(f'M500,{Y - 15} V{Y + 15}', S.CONC, 2.0),
              H.name(500, 82, 'Cobertura', col=S.CONC, anchor='middle'),
              H.name(656, 28, 'Destinatária final'), H.gloss(656, 82, 'consumidora, dentro dos limites da cobertura')]
        t = 'Destinatária final: o vínculo termina na consumidora, com limite de cobertura'
    # 28/11 CEO: 12px of air above and below so top/bottom labels stay inside the drawing (edges.cjs)
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
