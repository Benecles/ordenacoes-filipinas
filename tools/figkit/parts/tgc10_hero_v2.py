"""Aula 10 hero (adopted variant 2): the fringe. One long cord is the rail; the satisfied end is the rail itself, tied off at
the right, and the six ends that do not satisfy hang from it, each as what happens to the strands. Labels sit on two
baselines (alternating), clear of every strand end; orange only on the two cuts. Language: elevation / plumb.
Craft: 1 weights, 2 leaders to the low labels, 3 type, 4 glosses, 6 bracket, 8 space, 9 the rail is the satisfied end, 10 night."""
import re
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket, wire
from .tgc10_arvore import ends, LEAVES, square

W, H, Y, L = 1084, 306, 74, 118
LOW, HIGH = 30, 78   # label baselines below the strand ends


def build(p):
    sat = [square(1040, Y, S.DIF), name(1044, 40, 'Satisfativa', col=S.DIF, anchor='end'),
           gloss(1044, 126, 'cumprimento do programa', anchor='end')]
    o = [cord(40, 1030, Y, taper=40), mark(40, Y, S.INK, r=6), name(40, 30, 'Extinção'), gloss(40, 52, 'fim do vínculo'),
         bracket(150, 840, 50, up=True), name(495, 40, 'Não satisfativa', anchor='middle'),
         wire('cumprimento', 'Cumprimento', ['<a href="#c1">' + ''.join(sat) + '</a>'])]
    for i, (k, nm, gl, href) in enumerate(LEAVES):
        x, e = 150 + i * 138, Y + L
        g = re.sub(r'(<circle[^>]*?)var\(--dif\)', r'\1var(--ink)', ends(k, x, x + L, Y).replace('stroke="var(--dif)"', 'stroke="var(--dif)"'))
        b = [f'<g transform="rotate(90 {x} {Y})">' + g + '</g>']
        yl = e + (LOW if i % 2 == 0 else HIGH)
        if i % 2:
            b.append(rule(f'M{x},{e + 14} V{yl - 16}', S.INK2, 0.5))
        b.append(f'<a href="{href}">' + name(x, yl, nm, anchor='middle') + gloss(x, yl + 18, gl, anchor='middle', size=12.5) + '</a>')
        o.append(wire(k, nm, b))
    return S.svg(W, H, 'Extinção: o cumprimento amarra a ponta do cordão e seis fins pendem dele', o), []
