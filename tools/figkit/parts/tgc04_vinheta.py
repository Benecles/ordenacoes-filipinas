"""Aula 04 chapter openers (o vinculo): the stretch of cord each chapter is about, one mark naming its move.
params: mode = estipulacao | promessa | nomeacao | preliminar | arras. Hand: tgc01_hand."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 52


def build(p):
    m = p.get('mode', 'estipulacao')
    o = []
    if m == 'estipulacao':      # the cord runs between two parties; one hairline leaves it toward a third who stands outside
        o += [H.cord(60, 640, Y, taper=24), H.mark(60, Y, S.DIF), H.mark(640, Y, S.DIF),
              H.rule(f'M350,{Y - 8} C350,{Y - 34} 350,{Y - 40} 470,{Y - 40} H820', S.DIF, 2.0),
              H.mark(830, Y - 40, S.DIF), H.name(60, 84, 'Estipulante'), H.name(640, 84, 'Promitente', anchor='end'),
              H.name(846, Y - 36, 'Beneficiário', col=S.DIF), H.gloss(846, Y - 14, 'direito próprio à prestação')]
        t = 'Estipulação: o cordão entre duas partes envia um fio ao beneficiário'
    elif m == 'promessa':       # the cord reaches a door held by a third: the third may accept or refuse
        o += [H.cord(60, 520, Y, taper=24), H.mark(60, Y), H.rule(f'M520,{Y} H600', S.INK, 2.0),
              H.rule(f'M600,{Y} H830', S.INK, 1.4, '3 5'), H.mark(840, Y),
              H.rule(f'M690,{Y - 14} V{Y + 14}', S.CONC, 2.4),
              H.name(60, 90, 'Promitente'), H.name(840, 90, 'Terceiro', anchor='middle'),
              H.name(690, Y - 22, 'Recusa', col=S.CONC, anchor='middle'),
              H.gloss(862, Y + 4, 'liberdade de aceitar')]
        t = 'Promessa de fato de terceiro: o cordão do promitente termina na porta do terceiro'
    elif m == 'nomeacao':       # the cord is already tied; its far end is a curtain behind which a named person steps in
        o += [H.cord(60, 700, Y, taper=24), H.mark(60, Y, S.DIF)]
        for k in range(3):
            o.append(H.rule(f'M{706 + k * 7},{Y - 24} q-6,9 0,17 t0,17 t0,17 t0,15', S.INK2, 1.0))
        o += [H.mark(790, Y, S.DIF, solid=True), H.rule(f'M726,{Y} H782', S.DIF, 2.0),
              H.name(60, 90, 'Lojista'), H.name(790, 90, 'Pessoa a declarar', anchor='middle', col=S.DIF),
              H.gloss(820, Y + 4, 'assume desde a celebração')]
        t = 'Pessoa a declarar: o cordão já formado passa à nomeada atrás da cortina'
    elif m == 'preliminar':     # solid cord, a ruled stile, then the dashed stretch of the contract still to be made
        o += [H.cord(60, 460, Y, taper=24), H.mark(60, Y), H.rule(f'M460,{Y} H520', S.INK, 2.0),
              H.rule(f'M520,{Y - 16} V{Y + 16}', S.INK, 1.4),
              H.rule(f'M520,{Y} H860', S.INK, 1.4, '3 5'), H.mark(870, Y),
              H.name(60, 90, 'Preliminar'), H.name(870, 90, 'Definitivo', anchor='middle'),
              H.gloss(540, Y - 14, 'dever de celebrar o definitivo'), H.art(60, 20, 'art. 462', anchor=None)]
        t = 'Contrato preliminar: o cordão obriga a contratar e segue tracejado até o definitivo'
    else:                       # arras: a torn counterfoil tied onto the cord
        jx = 480
        zig = lambda x, d: ''.join(f' L{x + (d if i % 2 == 0 else 0)},{Y + 20 + (i + 1) * 4}' for i in range(6))
        o += [H.cord(60, 900, Y, taper=24), H.mark(60, Y, S.DIF), H.mark(900, Y, S.DIF),
              H.rule(f'M{jx},{Y + 6} V{Y + 20}', S.INK, 2.0),
              H.rule(f'M{jx - 6},{Y + 20} H{jx - 40} V{Y + 44} H{jx - 6}', S.INK, 1.2),
              H.rule(f'M{jx + 6},{Y + 20} H{jx + 40} V{Y + 44} H{jx + 6}', S.INK, 1.2),
              H.name(jx + 56, Y + 40, 'Arras'), H.gloss(jx + 120, Y + 40, 'entrega do sinal'),
              H.art(jx + 56, Y - 22, 'arts. 417–420')]
        t = 'Arras: o sinal entregue fica atado ao cordão como canhoto rasgado'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
