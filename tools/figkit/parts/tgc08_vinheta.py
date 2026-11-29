"""Aula 08 chapter openers: the stretch of the cord this chapter is about, one mark naming its move.
params: mode = circulacao | posicao | vontade | continuidade | saida | lei. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def _one(x0, x1, y, op=None, w=2):
    return S.path(f'M{x0},{y} H{x1}', fill='none', stroke=S.DIF, stroke_width=w, stroke_linecap='round', opacity=op)


def build(p):
    m = p.get('mode', 'circulacao')
    o = []
    if m == 'circulacao':
        # the cord is handed over: the cedente's mark lets go, the cessionário's takes the same cord
        o += [H.cord(0, 430, Y, taper=24), H.mark(430, Y, S.MUTED), H.mark(486, Y, S.DIF, solid=True),
              H.cord(486, W, Y, taper=24),
              H.rule(f'M436,{Y - 10} C450,{Y - 30} 466,{Y - 30} 480,{Y - 10}', S.INK2, 1.0),
              H.name(424, 24, 'Cedente', col=S.INK2, anchor='end'), H.name(492, 24, 'Cessionário', col=S.DIF),
              H.gloss(492, 82, 'o contrato continua com outro titular')]
        t = 'Cedente e cessionário: o mesmo contrato passa a outro titular'
    elif m == 'posicao':
        # the whole cord against one peeled-off strand
        o += [H.cord(0, 720, Y + 6, taper=24), H.mark(720, Y + 6, solid=True),
              S.path(f'M250,{Y + 6} C300,{Y + 6} 320,{Y - 24} 380,{Y - 24} H480', fill='none', stroke=S.DIF, stroke_width=1.4,
                     stroke_linecap='round', opacity='0.8'),
              H.mark(486, Y - 24, S.INK, r=4.5, solid=True),
              H.name(500, Y - 20, 'Crédito', col=S.INK2), H.gloss(588, Y - 20, 'a vertente transferida sozinha'),
              H.bracket(0, 720, 86, up=False), H.name(360, 94 + 4, 'Posição inteira', anchor='middle', size=12.5)]
        t = 'Posição inteira: o crédito sai sozinho, o contrato fica com o cedente'
    elif m == 'vontade':
        # the third will stands above the cord and ties down onto it
        o += [H.cord(0, 1083, Y + 10, taper=24), H.mark(560, 8, S.INK, solid=True),
              H.rule(f'M560,14 V{Y + 2}', S.INK, 1.0), H.rule(f'M548,{Y + 10} H572', S.CONC, 2.0),
              H.name(576, 12, 'Cedido', col=S.INK), H.gloss(576, 30, 'a vontade de quem permanece'),
              H.name(10, 88, 'Cedente', col=S.INK2), H.name(1070, 88, 'Cessionário', col=S.DIF, anchor='end')]
        t = 'Cedido: a terceira vontade completa a cessão'
    elif m == 'continuidade':
        # parcels paid and parcels pending along one unbroken cord, under a bracket
        o += [H.cord(0, W, Y + 6, taper=24)]
        for x in (230, 300, 370):
            o.append(H.mark(x, Y + 6, S.DIF, r=4.5, solid=True))
        for x in (540, 610, 680):
            o.append(H.mark(x, Y + 6, S.DIF, r=4.5))
        o += [H.bracket(200, 710, 24, up=True), H.name(455, 14, 'Execução diferida', anchor='middle', size=12.5),
              H.gloss(740, 90, 'ainda há uma posição a ocupar'),
              H.gloss(300, 90, 'parcelas satisfeitas', anchor='middle'), H.gloss(610, 90, 'parcelas pendentes', anchor='middle')]
        t = 'Execução diferida: parcelas satisfeitas e pendentes sobre o mesmo vínculo'
    elif m == 'saida':
        # the cedente's end is let go; a thin dotted line still reaches the cedido (responsabilidade subsidiária)
        o += [H.mark(120, Y - 8, S.MUTED), _one(132, 300, Y - 8, op='0.35', w=1.2),
              H.cord(420, 900, Y - 8, taper=24), H.mark(420, Y - 8, S.DIF, solid=True), H.mark(900, Y - 8, S.INK),
              H.rule(f'M120,{Y + 2} C260,{HT + 4} 760,{HT + 4} 894,{Y + 2}', S.CONC, 1.0, '2 5'),
              H.name(120, 24, 'Cedente', col=S.INK2, anchor='middle'), H.name(420, 24, 'Cessionário', col=S.DIF, anchor='middle'),
              H.name(900, 24, 'Cedido', col=S.INK, anchor='middle'),
              H.gloss(510, 70, 'responsabilidade subsidiária', col=S.CONC, anchor='middle')]
        t = 'Cedente que sai: o vínculo que lhe resta é subsidiário'
    else:
        # the holder changes at a rule the law draws, with no handing over between parties
        o += [H.cord(0, W, Y, taper=24), H.mark(380, Y, S.MUTED), H.rule(f'M520,{Y - 22} V{Y + 22}', S.CONC, 2.0),
              H.mark(660, Y, S.DIF, solid=True),
              H.name(524, 24, 'Determinação legal', col=S.CONC), H.gloss(524, 82, 'a cessão imprópria dispensa o acordo de transferir'),
              H.gloss(380, 82, 'o empregador muda', anchor='middle', col=S.INK2)]
        t = 'Determinação legal: o titular muda sem acordo de transferência'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
