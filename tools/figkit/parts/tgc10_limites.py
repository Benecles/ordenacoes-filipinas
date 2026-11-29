"""Aula 10, chapter 5: four limits on the legal resolução as a hairline ledger (one cord-glyph, a name, its consequence).
Facts from the page: mora com prestação ainda útil (art. 395); adimplemento substancial (Enunciado 361); inadimplemento
do próprio autor (FGTS); contrato unilateral (sem reciprocidade)."""
from . import svg as S
from . import tgc01_hand as H

W, RH, TOP = 1083, 66, 6
ROWS = [('Mora ainda útil', 'art. 395', 'o atraso que ainda serve ao fim admite cumprimento tardio'),
        ('Adimplemento substancial', 'Enunciado 361', 'quase tudo cumprido: resta a ação de cobrança, e a parcela faltante continua devida'),
        ('Falta do próprio autor', 'FGTS', 'a vendedora não podia retirar-se enquanto a compradora mantinha a promessa'),
        ('Contrato unilateral', '', 'falta a reciprocidade da resolução legal: execução coativa ou perdas e danos')]


def glyph(i, x, y):
    if i == 0:   # the cord runs late past a mark and still arrives
        return [H.cord(x, x + 180, y, taper=22), H.rule(f'M{x + 96},{y - 14} V{y + 14}', S.INK2, 1.0),
                H.mark(x, y, S.DIF), H.mark(x + 180, y, S.DIF, solid=True)]
    if i == 1:   # nearly all laid; the last stretch is only a hairline
        return [H.cord(x, x + 150, y, taper=22), H.rule(f'M{x + 150},{y} H{x + 180}', S.DIF, 1.0, '3 5'),
                H.mark(x, y, S.DIF), H.mark(x + 180, y, S.DIF)]
    if i == 2:   # two prestações; the author's own stops short
        return [H.cord(x, x + 180, y - 10, amp=5, taper=22), H.rule(f'M{x},{y + 12} H{x + 100}', S.DIF, 2.0),
                H.rule(f'M{x + 100},{y + 12} H{x + 180}', S.INK2, 1.0, '3 5'), H.rule(f'M{x + 108},{y + 4} V{y + 20}', S.CONC, 2.0),
                H.mark(x, y - 10, S.DIF, solid=True), H.mark(x, y + 12, S.DIF, solid=True)]
    return [H.rule(f'M{x},{y} H{x + 180}', S.DIF, 2.0), H.mark(x, y, S.DIF, solid=True), H.mark(x + 180, y, S.DIF)]


def build(p):
    o = []
    for i, (nm, art, gl) in enumerate(ROWS):
        y = TOP + i * RH + RH / 2
        o.append(H.rule(f'M0,{TOP + i * RH} H{W}', S.INK2, 0.5))
        o += glyph(i, 14, y)
        o.append(H.name(250, y - 4, nm))
        if art:
            o.append(H.art(250, y + 17, art))
        o.append(H.gloss(500, y + 4, gl, size=14))
    o.append(H.rule(f'M0,{TOP + len(ROWS) * RH} H{W}', S.INK2, 0.5))
    return S.svg(W, TOP * 2 + len(ROWS) * RH, 'Quatro limites à resolução legal', o), []
