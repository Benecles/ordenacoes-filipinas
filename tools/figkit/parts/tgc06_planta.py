"""Aula 06 planta, in the course hand (DIRECTION.md): the sinalagma as one cord passing through a lock.

Comprador (preço) and empreendedora (loja) are hollow key-bows; the two-strand cord is the bond between them and runs
through one lock, so neither prestação turns alone. Facts (CC 476-477; Pereira pp.61-62, 143-144): each party owes the
other (pay for the promised loja / deliver under the promised conditions); a relevant default (476) blocks the demand
(orange cut: the cord stays, the exigência stops); a supervening risk (477) lets the creditor suspend until
cumprimento or garantia. Nothing is boxed. Params: mobile (bool).
"""
from . import svg as S
from . import tgc01_hand as H


def _bow(x, y):
    return S.circle(x, y, 27, fill=S.PAPER, stroke=S.DIF, stroke_width=2) + S.circle(x, y, 11, fill=S.PAPER, stroke=S.DIF, stroke_width=1.2)


def _lock(x, y):
    return (S.circle(x, y, 60, fill=S.PAPER, stroke=S.INK, stroke_width=2) + S.circle(x, y, 45, fill='none', stroke=S.INK, stroke_width=1)
            + S.rect(x - 10, y - 10, 20, 20, fill=S.PAPER, stroke=S.INK, stroke_width=1.4))


def build(p):
    if p.get('mobile'):
        return _mobile(), []
    cy, xa, xb, xl, xc = 168, 110, 970, 410, 700
    o = []
    o.append(H.wire('preco', 'Rastrear o dever do comprador: pagar pela loja prometida', [
        H.cord(xa + 27, xl - 60, cy, amp=10, half=28), _bow(xa, cy),
        H.name(xa, cy - 62, 'Comprador', anchor='middle'),
        H.rule(f'M{xa + 14},{cy + 44} V{cy + 50} H{xl - 60} V{cy + 44}', S.DIF, 1.0),
        H.gloss((xa + xl - 60) / 2 + 7, cy + 78, 'deve pagar pela loja prometida', S.INK2, anchor='middle')]))
    o.append(H.wire('loja', 'Rastrear o dever da empreendedora: entregar a loja nas condições prometidas', [
        H.cord(xl + 60, xb - 27, cy, amp=10, half=28), _bow(xb, cy),
        H.name(xb, cy - 62, 'Empreendedora', anchor='middle'),
        H.rule(f'M{xl + 60},{cy + 44} V{cy + 50} H{xb - 14} V{cy + 44}', S.DIF, 1.0),
        H.gloss((xl + 60 + xb) / 2, cy + 78, 'deve entregar nas condições prometidas', S.INK2, anchor='middle')]))
    o.append(H.wire('sinalagma', 'Rastrear a reciprocidade: uma prestação é a razão da outra', [
        _lock(xl, cy),
        H.name(xl, cy - 100, 'Sinalagma', anchor='middle'),
        H.gloss(xl, cy - 80, 'reciprocidade das prestações', S.INK2, anchor='middle')]))
    o.append(H.wire('476', 'Rastrear o art. 476: a falta relevante obsta a exigência', [
        H.rule(f'M{xc},{cy - 54} V{cy + 54}', S.CONC, 2.0),
        H.rule(f'M{xc - 6},{cy - 54} H{xc + 6} M{xc - 6},{cy + 54} H{xc + 6}', S.CONC, 1.0),
        H.art(xc, cy - 84, '476', S.CONC, anchor='middle'),
        H.gloss(xc, cy - 66, 'falta relevante obsta a exigência', S.CONC, anchor='middle')]))
    ys = cy + 150
    o.append(H.wire('477', 'Rastrear o art. 477: o risco superveniente permite suspender', [
        H.rule(f'M{xl},{cy + 62} V{ys - 8}', S.INK, 1.0),
        H.mark(xl, ys, S.INK, r=6),
        H.art(xl + 18, ys + 4, '477', S.INK2),
        H.gloss(xl + 56, ys + 4, 'risco superveniente: suspender até cumprimento ou garantia', S.INK2)]))
    return S.svg(1080, 350, 'Sinalagma: o cordão de duas fitas entre comprador e empreendedora passa por uma só fechadura; a falta relevante (476) detém a exigência e o risco superveniente (477) permite suspender até cumprimento ou garantia', o), []


def _mobile():
    o = []
    cx, y0, y1, yl = 60, 60, 330, 195
    rot = lambda a, b: f'<g transform="translate({cx} 0) rotate(90)">' + H.cord(a, b, 0) + '</g>'
    o.append(H.wire('preco', 'Rastrear o dever do comprador', [rot(y0 + 22, yl - 50), _bow(cx, y0),
        H.name(cx + 40, y0 - 4, 'Comprador'), H.gloss(cx + 40, y0 + 18, 'deve pagar pela loja prometida', size=14)]))
    o.append(H.wire('loja', 'Rastrear o dever da empreendedora', [rot(yl + 50, y1 - 22), _bow(cx, y1),
        H.name(cx + 40, y1 - 4, 'Empreendedora'), H.gloss(cx + 40, y1 + 18, 'deve entregar nas condições prometidas', size=14)]))
    o.append(H.wire('sinalagma', 'Rastrear a reciprocidade das prestações', [_lock(cx, yl),
        H.name(cx + 70, yl - 8, 'Sinalagma'), H.gloss(cx + 70, yl + 12, 'reciprocidade das prestações', size=14)]))
    o.append(H.wire('476', 'Rastrear o art. 476', [H.rule(f'M{cx - 12},{yl - 118} H{cx + 12}', S.CONC, 2.0),
        H.art(cx + 30, yl - 114, '476', S.CONC), H.gloss(cx + 66, yl - 114, 'falta relevante obsta a exigência', S.CONC, size=13)]))
    o.append(H.wire('477', 'Rastrear o art. 477', [H.art(cx + 30, yl + 100, '477', S.INK2),
        H.gloss(cx + 66, yl + 100, 'risco superveniente:', S.INK2, size=13),
        H.gloss(cx + 66, yl + 118, 'suspender até cumprimento', S.INK2, size=13), H.gloss(cx + 66, yl + 136, 'ou garantia', S.INK2, size=13)]))
    return S.svg(360, 380, 'Sinalagma: comprador e empreendedora ligados por um cordão que passa por uma fechadura', o)
