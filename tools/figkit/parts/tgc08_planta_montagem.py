"""Aula 08 in the course hand (DIRECTION.md, o vínculo): ink on paper, nothing boxed.

Params: mode = planta | encaixes | pelicula. No case quantities are encoded.
planta (hero): the cord is the one contract between cessionário and cedido; below it the position as three rails
  (direitos, deveres, exceções) that leave the ghost cedente together, as one unit (bracket), and arrive at the
  cessionário's post; the orange cut is the cedido's anuência. Three focusable threads: direitos, deveres, exceções.
encaixes: crédito alone is one mark, dívida alone another, the posição is all three joined by the cord;
  the subcontrato shares one mark with its base. No frames.
pelicula: the sheet (arrendadora and the original arrendatária, hairline) and a film (the sucessora, 2px blue)
  toggled by the page's range via [data-film]; [data-gone] is the original arrendatária.
Sources: Luis Renato pp.397-408; Venosa pp.27,46-47; REsp 356.383/SP as transcribed in Luis Renato pp.395-396.
"""
from . import svg as S
from . import tgc01_hand as H


def _ghost(x, y, r=6.5):
    return S.circle(x, y, r, fill=S.PAPER, stroke=S.MUTED, stroke_width=1.6, stroke_dasharray='3 3')


def _tick(x, y1, y2, col):
    return (H.rule(f'M{x},{y1} V{y2}', col, 2.0) + H.rule(f'M{x - 6},{y1} H{x + 6} M{x - 6},{y2} H{x + 6}', col, 1.0))


def _planta():
    o = []
    cy, xs, xc, xd = 125, 110, 400, 900
    rails = (('direitos', 205), ('deveres', 240), ('exceções', 275))
    # the contract: one cord from cessionário to cedido; the cedente's end is only a ghost
    o.append(H.rule(f'M{xs + 10},{cy} H{xc - 10}', S.MUTED, 1.0, '4 5'))
    o.append(H.cord(xc + 8, xd - 8, cy))
    o.append(_ghost(xs, cy))
    o.append(H.mark(xc, cy, S.DIF))
    o.append(H.mark(xd, cy, S.INK))
    o.append(H.rule(f'M{xs},{cy + 10} V290', S.MUTED, 1.0, '3 4'))
    o.append(H.rule(f'M{xc},{cy + 10} V290', S.DIF, 1.0))
    o.append(H.rule(f'M{xd},{cy + 10} V290', S.INK, 1.0))
    o.append(H.name(xs, 92, 'cedente · sai', S.INK2, anchor='middle', size=11))
    o.append(H.name(xc, 92, 'cessionário · entra', S.DIF, anchor='middle', size=11))
    o.append(H.name(xd, 92, 'cedido', S.INK, anchor='middle', size=11))
    o.append(H.gloss(770, 106, 'o mesmo contrato', S.INK2, anchor='middle', size=12.5))
    for k, (word, y) in enumerate(rails):
        body = [
            H.rule(f'M{xs + 8},{y} H{xc - 8}', S.MUTED, 1.0, '4 5'),
            H.rule(f'M{xc - 22},{y - 4} L{xc - 14},{y} L{xc - 22},{y + 4}', S.MUTED, 1.0),
            S.circle(xs, y, 4, fill=S.PAPER, stroke=S.MUTED, stroke_width=1.2),
            H.rule(f'M{xc + 5},{y} H{xd - 5}', S.DIF, 2.0),
            S.circle(xc, y, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.circle(xd, y, 4.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.8),
            H.name(xc + 20, y - 8, word, S.INK, size=11),
            H.hit(xs - 20, y - 14, xd - xs + 40, 28),
        ]
        o.append(f'<g data-thread="{word}" data-fio="{word}" tabindex="0" role="button" aria-pressed="false" '
                 f'aria-label="Traçar {S.esc(word)}">' + ''.join(body) + '</g>')
    # the position travels as one unit
    o.append(H.bracket(xs + 20, xc - 20, 302, up=False, col=S.DIF))
    o.append(H.gloss((xs + xc) / 2, 322, 'posição · unidade', S.DIF, anchor='middle', size=12.5))
    # the cedido's anuência: the orange cut across everything the position carries
    o.append(_tick(640, 100, 292, S.CONC))
    o.append(H.gloss(640, 322, 'anuência de quem permanece', S.CONC, anchor='middle', size=12.5))
    svg = S.svg(1000, 340, 'Posição contratual: direitos, deveres e exceções saem juntos do cedente, passam pela anuência do cedido e chegam ao cessionário; o contrato é o mesmo', o)
    return svg.replace('viewBox="0 0 1000 340"', 'viewBox="60 70 900 270"', 1)


def _encaixes():
    o = []
    cols = (340, 530, 720)
    for x, w in zip(cols, ('direitos', 'deveres', 'exceções')):
        o.append(H.name(x, 24, w, S.INK2, anchor='middle', size=12.5))
    rows = (('crédito', 82), ('dívida', 162), ('posição contratual', 242))
    for name, y in rows:
        o.append(H.name(22, y + 5, name, S.INK, size=13))
        o.append(H.rule(f'M{cols[0] - 40},{y} H{cols[2] + 40}', S.MUTED, 1.0))
    for i, (name, y) in enumerate(rows[:2]):
        for j, x in enumerate(cols):
            o.append(H.mark(x, y, S.INK if i == j else S.MUTED, r=6.5, solid=(i == j)))
    y = rows[2][1]
    o.append(H.cord(cols[0] + 8, cols[2] - 8, y, col=S.DIF))
    for x in cols:
        o.append(H.mark(x, y, S.DIF, r=6.5, solid=True))
    # the subcontrato: a second relation that shares one party with its base
    y = 336
    o.append(H.name(22, y + 5, 'subcontrato', S.INK, size=13))
    o.append(H.rule(f'M{cols[0]},{y} H{cols[1]}', S.INK2, 2.0))
    o.append(H.rule(f'M{cols[1]},{y} H{cols[2]}', S.MUTED, 1.5, '5 4'))
    for x, c in zip(cols, (S.INK2, S.INK2, S.MUTED)):
        o.append(H.mark(x, y, c, r=6.5))
    o.append(H.rule(f'M{cols[1]},{y + 12} V{y + 34}', S.CONC, 1.4, '3 4'))
    o.append(H.gloss((cols[0] + cols[1]) / 2, y + 28, 'base preservada', S.INK2, anchor='middle', size=13))
    o.append(H.gloss((cols[1] + cols[2]) / 2, y + 28, 'vínculo derivado', S.INK2, anchor='middle', size=13))
    return S.svg(900, 396, 'Crédito e dívida isolados, posição inteira e contrato derivado', o)


def _pelicula():
    o = []
    xa, xo, ys = 150, 700, (100, 170, 240)
    fan = lambda y, dx=0: f'M{xa + 40},170 H{xa + 80} V{y} H{xo}'
    o.append(H.name(450, 24, 'REsp 356.383/SP · posição transmitida', S.INK2, anchor='middle', size=12.5))
    o.append(H.mark(xa, 170, S.INK))
    o.append(H.rule(f'M{xa + 8},170 H{xa + 80}', S.INK, 1.0))
    o.append(H.name(222, 214, 'arrendadora · cedida', S.INK, anchor='end', size=12))  # ends left of the film's vertical at x=230
    for y, w in zip(ys, ('créditos', 'débitos', 'defesas')):
        o.append(H.rule(f'M{xa + 80},170 V{y} H{xo}', S.MUTED, 1.0))
        o.append(H.gloss(430, y - 9, w, S.INK2, anchor='middle', size=13))
    o.append('<g data-gone="true">')
    o.append(H.rule(f'M{xo},{ys[0] - 14} V{ys[2] + 14}', S.MUTED, 1.0, '4 4'))
    for y in ys:
        o.append(S.circle(xo, y, 5, fill=S.PAPER, stroke=S.MUTED, stroke_width=1.4))
    o.append(H.gloss(xo, 288, 'arrendatária original', S.MUTED, anchor='middle', size=13))
    o.append('</g>')
    o.append('<g data-film="true" data-dx="110">')
    for y in ys:
        o.append(H.rule(f'M{xa + 80},170 V{y} H{xo}', S.DIF, 2.0))
        o.append(S.circle(xo, y, 6, fill=S.PAPER, stroke=S.DIF, stroke_width=2))
    o.append(H.rule(f'M{xo + 10},{ys[0] - 20} V{ys[2] + 20}', S.DIF, 1.0))
    o.append(H.name(xa + 80, 318, 'película da sucessora · cessionária', S.DIF, size=12))
    o.append('</g>')
    return S.svg(900, 340, 'Arrendadora permanece e sucessora recebe a posição da arrendatária original', o)


def build(p):
    mode = p.get('mode', 'planta')
    fn = {'planta': _planta, 'encaixes': _encaixes, 'pelicula': _pelicula}.get(mode)
    if fn is None:
        raise ValueError(f'unknown Aula 08 assembly mode: {mode}')
    return fn(), []
