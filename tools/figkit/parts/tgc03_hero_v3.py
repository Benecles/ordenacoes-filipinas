"""Aula 03 hero studio v3: two cases on one stage axis. Asti/CBD lives before the contract (strands that never knot);
the consórcio lives in the performance (36 laid ticks, one orange extra charge). Each case sits where it happens."""
from . import svg as S
from . import tgc01_hand as H
from . import tgc03_mao as M

W, HT = 1000, 300
Y1, Y2 = 96, 214
ST = [(90, 'Tratativas'), (290, 'Proposta'), (490, 'Aceitação'), (690, 'Execução'), (890, 'Após cumprir')]


def build(p):
    o = []
    for x, n in ST:
        o += [H.rule(f'M{x},36 V{HT - 30}', S.INK2, 0.5), H.name(x, 24, n, anchor='middle', size=12)]
    # Asti / CBD: strands approach, one proposal never formed, the cut
    o += M.strands(90, 270, Y1, gap=34, w=2.0) + [H.rule(f'M290,{Y1} H340', S.DIF, 2.0, None)] + M.cut(372, Y1, h=44)
    o += [H.name(420, Y1 - 4, 'Asti / CBD', size=12.5), H.gloss(420, Y1 + 18, 'preparativos documentados, ruptura das tratativas', size=13)]
    # Consórcio: the cord laid from the aceitação, 36 payments as ticks, an extra charge cut in orange
    o += [H.cord(490, 890, Y2, taper=22), H.mark(490, Y2, solid=True), H.mark(890, Y2, r=5.5)]
    for k in range(36):
        x = 520 + k * (350 / 35)
        o.append(H.rule(f'M{x:.1f},{Y2 + 14} v7', S.INK2, 0.6))
    o += M.cut(905, Y2, h=36)
    o += [H.name(490, Y2 - 34, 'Consórcio', size=12.5), H.gloss(600, Y2 - 34, 'trinta e seis parcelas pagas · cobrança adicional', size=13),
          H.art(520, Y2 + 40, '36 parcelas'), H.gloss(930, Y2 + 4, 'art. 187', col=S.CONC, size=13)]
    return S.svg(W, HT, 'Dois casos no mesmo eixo: Asti antes do contrato, o consórcio na execução', o), []
