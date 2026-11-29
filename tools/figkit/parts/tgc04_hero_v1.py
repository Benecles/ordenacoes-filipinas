"""Aula 04 hero variant 1: a surveyor's ruler of the cord. One agreed cord runs across; each incident is a stretch
marked above or below it with a leader. Language: timeline/ruler. Static studio variant (no threads yet)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1084, 300, 150


def build(p):
    o = [H.cord(40, 1000, Y, taper=40), H.mark(40, Y, S.DIF), H.mark(1000, Y, S.DIF)]
    # ruler ticks (reference weight)
    o += [H.rule(f'M{x},{Y + 52} v6', S.INK2, 0.5) for x in range(60, 1000, 20)]
    o.append(H.rule(f'M40,{Y + 58} H1000', S.INK2, 0.5))
    # 1 estipulação: a hairline leaves the cord upward to a third outside
    o += [H.rule(f'M200,{Y - 8} V60', S.DIF, 2.0), H.mark(200, 54, S.DIF),
          H.name(216, 50, 'beneficiário', col=S.DIF), H.gloss(216, 70, 'direito próprio à prestação')]
    # 2 promessa de fato de terceiro: a dashed stretch, cut in orange
    o += [H.rule(f'M390,{Y + 8} V{Y + 36} H520', S.INK, 1.4, '3 5'), H.mark(528, Y + 36),
          H.rule(f'M450,{Y + 26} V{Y + 46}', S.CONC, 2.4),
          H.name(390, Y + 88, 'fato de terceiro · anuência'), H.gloss(390, Y + 108, 'recusa: responde quem prometeu', S.CONC)]
    # 3 pessoa a declarar: a curtain across the cord
    o += [H.rule(f'M{600 + k * 7},{Y - 30} q-6,9 0,17 t0,17 t0,17 t0,17', S.INK2, 1.0) for k in range(2)]
    o += [H.name(580, Y - 44, 'pessoa a declarar'), H.gloss(580, Y - 106 + 120, 'assume desde a celebração') if False else '',
          H.gloss(700, Y - 20, 'assume desde a celebração')]
    # 4 preliminar: the cord goes on dashed
    o += [H.rule(f'M780,{Y - 18} V{Y + 18}', S.INK, 1.4), H.name(796, Y - 22, 'preliminar'),
          H.gloss(796, Y + 30, 'dever de celebrar o definitivo')]
    # 5 arras: torn counterfoil
    o += [H.rule(f'M920,{Y + 6} V{Y + 20}', S.INK, 2.0), H.rule(f'M914,{Y + 20} H890 V{Y + 40} H914', S.INK, 1.2),
          H.rule(f'M926,{Y + 20} H950 V{Y + 40} H926', S.INK, 1.2), H.name(920, Y - 22, 'arras', anchor='middle')]
    return S.svg(W, HT, 'Régua do cordão: os incidentes da formação ao longo do acordo', o), []
