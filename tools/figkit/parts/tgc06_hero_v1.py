"""Aula 06 hero variant 1: triptych (small multiples). Same cord, three frames: taut (sinalagma), cut (476), paused (477).
Craft items: 1 weights, 2 leaders, 3 type, 5 small multiples, 8 space, 9 surprise (the cord survives the cut)."""
from . import svg as S
from . import tgc01_hand as H


def _bow(x, y, r=15):
    return S.circle(x, y, r, fill=S.PAPER, stroke=S.DIF, stroke_width=2) + S.circle(x, y, r * .4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.2)


def build(p):
    cy, o = 150, []
    fx = (0, 372, 744)          # frame left edges, 336 wide
    for x in fx[1:]:
        o.append(H.rule(f'M{x - 18},40 V300', S.INK2, 0.5))
    # frame 1: taut
    a, b = fx[0] + 52, fx[0] + 290
    o += [H.wire('sinalagma', 'Rastrear a reciprocidade das prestações', [
        H.cord(a + 15, b - 15, cy, amp=9, half=26), _bow(a, cy), _bow(b, cy),
        S.circle((a + b) / 2, cy, 17, fill='none', stroke=S.INK, stroke_width=1.6),
        H.name(a, cy - 40, 'Comprador', anchor='middle', size=11.5), H.name(b, cy - 40, 'Empreendedora', anchor='middle', size=11.5),
        H.name((a + b) / 2, 66, 'Sinalagma', anchor='middle'),
        H.gloss((a + b) / 2, 232, 'reciprocidade das prestações', anchor='middle')])]
    # frame 2: cut
    a, b = fx[1] + 20, fx[1] + 316
    c = (a + b) / 2
    o += [H.wire('476', 'Rastrear o art. 476', [
        H.cord(a + 15, c - 4, cy, amp=9, half=26), '<g opacity="0.35">' + H.cord(c + 4, b - 15, cy, amp=9, half=26) + '</g>',
        _bow(a, cy), _bow(b, cy),
        H.rule(f'M{c},{cy - 46} V{cy + 46}', S.CONC, 2.0), H.rule(f'M{c - 6},{cy - 46} H{c + 6} M{c - 6},{cy + 46} H{c + 6}', S.CONC, 1.0),
        H.art(c, 66, 'art. 476', S.INK, anchor='middle'),
        H.gloss(c, 232, 'a falta relevante obsta a exigência', S.CONC, anchor='middle'),
        H.gloss(c, 254, 'a dívida permanece', S.INK2, anchor='middle')])]
    # frame 3: paused
    a, b = fx[2] + 20, fx[2] + 316
    m1, m2 = a + 110, a + 200
    o += [H.wire('477', 'Rastrear o art. 477', [
        H.cord(a + 15, m1 - 6, cy, amp=9, half=26), _bow(a, cy), _bow(b, cy),
        H.mark(m1, cy), H.rule(f'M{m1 + 12},{cy} H{m2 - 12}', S.INK2, 1.0, dash='2 7'), H.mark(m2, cy, solid=True),
        H.cord(m2 + 6, b - 15, cy, amp=9, half=26),
        H.art((m1 + m2) / 2, 66, 'art. 477', S.INK, anchor='middle'),
        H.gloss((m1 + m2) / 2, 232, 'risco superveniente: suspender', anchor='middle'),
        H.gloss((m1 + m2) / 2, 254, 'até cumprimento ou garantia', anchor='middle')])]
    return S.svg(1080, 300, 'Sinalagma em três quadros do mesmo cordão: tenso, cortado pelo art. 476 e suspenso pelo art. 477', o), []
