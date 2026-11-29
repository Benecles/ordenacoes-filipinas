"""Aula 05 turned passages (CRAFT Part 1): same facts as the prose, new form. params: mode = remedios | exame.
remedios: triptych of the three remedies for a vício redibitório (CM p. 113; art. 443).
exame: ledger, vício redibitório x evicção (what is examined, when, what stays outside). Hand: tgc01_hand."""
from . import svg as S
from . import tgc01_hand as H


def _remedios():
    o = []
    xs = [0, 372, 744]
    W = 320
    for x, nm, g in [(xs[0], 'Redibir', 'desfaz o contrato'), (xs[1], 'Quanti minoris', 'conserva a coisa'),
                     (xs[2], 'Perdas e danos', 'se conhecia o defeito')]:
        o += [H.name(x + 6, 24, nm, size=14.5), H.gloss(x + 6, 46, g), H.rule(f'M{x + 6},58 H{x + W}', S.INK, 1.0)]
    # redibir: the cord goes out and comes back (coisa e preço restituídos)
    a, b, y = 12, 300, 112
    o += [H.cord(a, b, y, taper=24), H.mark(a, y), H.mark(b, y),
          H.rule(f'M{b},{y + 12} C{b - 40},{y + 62} {a + 40},{y + 62} {a + 12},{y + 12}', S.INK2, 1.0),
          H.rule(f'M{a + 22},{y + 24} l-9,-7 M{a + 22},{y + 24} l-2,-11', S.INK2, 1.0),
          H.gloss(156, 206, 'restitui a coisa e o preço', anchor='middle')]
    # quanti minoris: the cord stays tied; a proportional share comes off
    a, b = xs[1] + 12, xs[1] + 300
    o += [H.cord(a, b, y, taper=24), H.mark(a, y), H.mark(b, y, solid=True), H.rule(f'M{b - 90},{y - 15} V{y + 15}', S.CONC, 2.0),
          H.bracket(b - 90, b, y + 34, up=False, col=S.CONC), H.gloss(b - 45, y + 62, 'abatimento proporcional', anchor='middle', col=S.CONC)]
    # perdas e danos: the same cord, an orange bracket over its end, art. 443
    a, b = xs[2] + 12, xs[2] + 300
    o += [H.cord(a, b, y, taper=24), H.mark(a, y), H.mark(b, y, solid=True),
          H.bracket(b - 120, b, y - 34, up=True, col=S.CONC), H.art(b - 60, y - 44, 'art. 443', col=S.CONC, anchor='middle', size=14.5),
          H.gloss(b - 60, y + 40, 'só quando o alienante conhecia', anchor='middle')]
    return S.svg(1083, 224, 'Três remédios do vício redibitório: redibir, abater e indenizar', o)


def _exame():
    o = []
    X0, X1, X2 = 250, 320, 660
    o += [H.name(X1, 26, 'Vício redibitório', size=14.5), H.name(X2, 26, 'Evicção', size=14.5),
          H.cord(X1, X1 + 260, 46, amp=5, half=22, taper=20), H.cord(X2, X2 + 260, 46, amp=5, half=22, taper=20)]
    rows = [('o que se examina', 'o defeito material da coisa', 'o vício do título, causa jurídica anterior'),
            ('quando', 'na tradição', 'na formalização do negócio')]
    for i, (lab, a, b) in enumerate(rows):
        y = 100 + i * 64
        o += [H.rule(f'M20,{y - 28} H1063', S.GRID, 1.0), H.gloss(24, y + 4, lab, col=S.INK2),
              H.mark(X1, y - 3, r=4, solid=True), H.gloss(X1 + 14, y + 2, a, col=S.INK, size=15.5),
              H.mark(X2, y - 3, r=4, solid=True), H.gloss(X2 + 14, y + 2, b, col=S.INK, size=15.5)]
    y = 228
    o += [H.rule(f'M20,{y - 28} H1063', S.GRID, 1.0), H.gloss(24, y + 4, 'fora da garantia', col=S.CONC),
          H.rule(f'M{X1},{y} H{X1 + 40}', S.GRID, 1.0),
          H.rule(f'M{X2 - 5},{y + 8} L{X2 + 5},{y - 10}', S.CONC, 2.0),
          H.gloss(X2 + 14, y + 2, 'a turbação de fato: invasores, furto posterior', col=S.CONC, size=15.5),
          H.rule('M20,256 H1063', S.GRID, 1.0)]
    return S.svg(1083, 270, 'Vício redibitório e evicção: o que se examina, quando e o que fica fora', o)


def build(p):
    return (_remedios() if p.get('mode') == 'remedios' else _exame()), []
