"""Aula 06 hero variant 2: the tug. Two strands from each party pull into one knot (sinalagma); one strand is held back on an orange peg (476, the cord stays);
a slack tail with a hollow end is the 477 pause. Craft items: 1 weights, 2 leaders, 4 annotation layer, 7 real object (cord, peg), 8 space, 9 surprise (held-back strand)."""
from . import svg as S
from . import tgc01_hand as H


def _bow(x, y, r=22):
    return S.circle(x, y, r, fill=S.PAPER, stroke=S.DIF, stroke_width=2) + S.circle(x, y, r * .42, fill=S.PAPER, stroke=S.DIF, stroke_width=1.2)


def _s(d, col=S.DIF, w=2.0, op=None, dash=None):
    return S.path(d, fill='none', stroke=col, stroke_width=w, stroke_linecap='round', opacity=op, stroke_dasharray=dash)


def build(p):
    cy, xa, xb, xk = 150, 80, 1000, 540
    o = []
    o += [H.wire('preco', 'Rastrear o dever do comprador', [
        _bow(xa, cy), _s(f'M{xa + 22},{cy - 6} C{xa + 200},{cy - 36} {xk - 160},{cy - 4} {xk},{cy}'),
        _s(f'M{xa + 22},{cy + 6} C{xa + 200},{cy + 36} {xk - 160},{cy + 4} {xk}, {cy}', op='0.5'),
        H.name(xa, cy - 44, 'Comprador', anchor='middle'), H.gloss(xa - 40, cy + 52, 'deve pagar pela loja prometida')])]
    o += [H.wire('loja', 'Rastrear o dever da empreendedora', [
        _bow(xb, cy), _s(f'M{xb - 22},{cy - 6} C{xb - 200},{cy - 36} {xk + 160},{cy - 4} {xk},{cy}'),
        H.name(xb, cy - 44, 'Empreendedora', anchor='middle'), H.gloss(xb + 40, cy + 52, 'deve entregar nas condições prometidas', anchor='end')])]
    # strand held back: runs from the right bow down round the orange peg, slackens
    o += [H.wire('476', 'Rastrear o art. 476', [
        _s(f'M{xb - 22},{cy + 6} C{xb - 200},{cy + 36} {xk + 200},{cy + 84} {xk + 110},{cy + 96}', op='0.5'),
        S.circle(xk + 96, cy + 100, 7, fill=S.CONC, stroke='none'),
        _s(f'M{xk + 96},{cy + 108} C{xk + 60},{cy + 140} {xk + 10},{cy + 120} {xk - 6},{cy + 22}', S.DIF, 1.0, op='0.5', dash='2 6'),
        H.art(xk + 118, cy + 130, 'art. 476', S.INK), H.gloss(xk + 118, cy + 152, 'a falta relevante obsta a exigência', S.CONC)])]
    o += [H.wire('sinalagma', 'Rastrear a reciprocidade das prestações', [
        H.mark(xk, cy, S.INK, r=8, solid=True), S.circle(xk, cy, 20, fill='none', stroke=S.INK, stroke_width=1.2),
        H.name(xk, cy - 64, 'Sinalagma', anchor='middle'), H.gloss(xk, cy - 44, 'reciprocidade das prestações', anchor='middle')])]
    o += [H.wire('477', 'Rastrear o art. 477', [
        H.rule(f'M{xk - 40},{cy + 30} V{cy + 104}', S.INK, 0.5), _s(f'M{xk - 40},{cy + 104} C{xk - 120},{cy + 126} {xk - 200},{cy + 100} {xk - 270},{cy + 128}', S.INK2, 1.0, dash='2 7'),
        H.mark(xk - 276, cy + 128, S.INK, r=6), H.art(xk - 290, cy + 156, 'art. 477', S.INK, anchor='end'),
        H.gloss(xk - 290, cy + 176, 'suspender até cumprimento ou garantia', anchor='end')])]
    return S.svg(1080, 340, 'Sinalagma: duas fitas de cada parte puxam para um só nó; uma fita fica presa no art. 476 e o art. 477 solta uma ponta em suspenso', o), []
