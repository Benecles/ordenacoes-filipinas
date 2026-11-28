"""Planta da extinção (hero of Aula 10), in the course hand (DIRECTION.md, o vínculo).

One cord, two strands, runs in from the left and reaches its ends: the life of the bond is over. The cord forks once
(satisfativa: tied off, the programme fulfilled; não satisfativa: the end is not reached) and the not-satisfied
branch fans into six ends, each drawn as what happens to the strands: impossibilidade (the cord stops short of a
wall), distrato (both strands untied, lying loose), revogação (one strand drawn back), denúncia (one strand
released, the other held), resolução (a clean orange cut), morte (the strand ends in a cross). Same ending as the
course front. Facts on the marks: Tânia (REsp 1.040.606) and Santiago (REsp 1.112.796) are the two assigned decisions.

Params: narrow (bool); mode ('fundamentos' for the companion: the two sources of the resolução).
Sources: roteiro pp.3-24; REsp 1.040.606 p.3; REsp 1.112.796 pp.4,30.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, wire

LEAVES = [
    ('impossibilidade', 'Impossibilidade', 'resultado inviável', '#c2'),
    ('distrato', 'Distrato', 'Tânia · acordo extintivo', '#c3'),
    ('revogacao', 'Revogação', 'retirada permitida pelo tipo', '#c3'),
    ('denuncia', 'Denúncia', 'Santiago · fim da continuidade', '#c4'),
    ('resolucao', 'Resolução', 'falta e interesse útil', '#c5'),
    ('morte', 'Morte', 'pessoa insubstituível', '#c6'),
]


def strand(d, light=False, w=2.0):
    return S.path(d, fill='none', stroke=S.DIF, stroke_width=w, stroke_linecap='round', opacity='0.5' if light else None)


def square(x, y, col=S.INK):
    return S.rect(x - 5, y - 5, 10, 10, fill=S.PAPER, stroke=col, stroke_width=1.8)


def ends(kind, x0, x1, y):
    """The cord arrives at x0 as a single line and meets its end by x1."""
    w = x1 - x0
    c = x0 + 0.42 * w
    o = []
    if kind == 'cumprimento':
        o.append(cord(x0, x1 - 8, y, amp=6, half=14, taper=16))
        o.append(square(x1, y))
    elif kind == 'impossibilidade':
        o.append(cord(x0, x0 + 0.6 * w, y, amp=6, half=14, taper=16))
        o.append(rule(f'M{x1},{y - 15} V{y + 15}', S.CONC, 2.2))
    elif kind == 'distrato':
        o.append(cord(x0, c, y, amp=6, half=14, taper=16))
        o.append(strand(f'M{c},{y} C{c + 0.35 * w},{y} {x1 - 0.3 * w},{y - 13} {x1 - 6},{y - 13}'))
        o.append(strand(f'M{c},{y} C{c + 0.35 * w},{y} {x1 - 0.3 * w},{y + 14} {x1 - 14},{y + 14}', light=True))
        o.append(mark(x1 - 2, y - 13, S.DIF, r=4))
        o.append(mark(x1 - 10, y + 14, S.DIF, r=4))
    elif kind == 'revogacao':
        o.append(cord(x0, c, y, amp=6, half=14, taper=16))
        o.append(strand(f'M{c},{y} H{x1 - 6}'))
        o.append(mark(x1, y, S.DIF, r=4))
        o.append(strand(f'M{c},{y} C{c + 0.3 * w},{y + 2} {c + 0.34 * w},{y + 16} {c + 0.08 * w},{y + 16}', light=True))
        o.append(rule(f'M{c + 0.17 * w},{y + 11} L{c + 0.08 * w},{y + 16} L{c + 0.17 * w},{y + 21}', S.DIF, 1.4))
    elif kind == 'denuncia':
        o.append(cord(x0, c, y, amp=6, half=14, taper=16))
        o.append(strand(f'M{c},{y} H{x1 - 8}'))
        o.append(square(x1, y))
        o.append(strand(f'M{c},{y} C{c + 0.3 * w},{y} {c + 0.4 * w},{y + 4} {c + 0.62 * w},{y + 17}', light=True))
        o.append(mark(c + 0.65 * w, y + 18, S.DIF, r=4))
    elif kind == 'resolucao':
        o.append(cord(x0, x1 - 4, y, amp=6, half=14, taper=16))
        o.append(rule(f'M{x1 - 4},{y - 14} L{x1 + 5},{y + 14}', S.CONC, 2.4))
    elif kind == 'morte':
        o.append(cord(x0, x1 - 12, y, amp=6, half=14, taper=16))
        o.append(rule(f'M{x1 - 6},{y - 7} L{x1 + 6},{y + 7} M{x1 - 6},{y + 7} L{x1 + 6},{y - 7}', S.INK, 1.6))
    return ''.join(o)


def label(x, y, nm, gl, href=None):
    t = name(x, y - 3, nm) + gloss(x, y + 14, gl)
    return f'<a href="{href}">{t}</a>' if href else t


def fundamentos(narrow):
    rows = [('legal', 'Resolução legal', 'Constituição judicial', 'a falta atinge o interesse útil'),
            ('negocial', 'Cláusula expressa', 'Declaração do credor', 'o pacto individualiza o risco')]
    out = []
    if narrow:
        W, H = 360, 330
        out.append(cord(16, 100, 160, amp=6, half=14, taper=16))
        out.append(mark(112, 160, S.INK, r=5))
        out.append(name(16, 128, 'Interdependência'))
        out.append(gloss(16, 196, 'a troca frustrada'))
        for i, (k, nm, act, sub) in enumerate(rows):
            y = 70 + i * 190
            b = [strand(f'M117,160 C150,160 130,{y} 160,{y}'),
                 cord(160, 300, y, amp=6, half=14, taper=16),
                 rule(f'M300,{y - 14} L309,{y + 14}', S.CONC, 2.4),
                 name(160, y - 24, nm), gloss(160, y + 28, sub), name(160, y + 52, act, size=11.5)]
            out.append(wire(k, nm, b))
        return S.svg(W, H, 'Fontes legal e negocial da resolução', out), []
    W, H = 1080, 300
    out.append(cord(40, 250, 150, amp=7, half=24, taper=34))
    out.append(mark(268, 150, S.INK, r=6))
    out.append(name(40, 112, 'Interdependência'))
    out.append(gloss(40, 188, 'a troca frustrada'))
    for k, nm, act, sub in rows:
        y = 64 if k == 'legal' else 236
        b = [strand(f'M274,150 C370,150 370,{y} 470,{y}'),
             cord(470, 700, y, amp=7, half=24, taper=34),
             rule(f'M700,{y - 15} L710,{y + 15}', S.CONC, 2.4),
             name(470, y - 24, nm), gloss(470, y + 34, sub), name(734, y + 5, act)]
        out.append(wire(k, nm, b))
    return S.svg(W, H, 'Resolução legal e direito negocial de resolver', out), []


def build(p):
    narrow = p.get('narrow', False)
    if p.get('mode') == 'fundamentos':
        return fundamentos(narrow)
    out = []
    if narrow:
        W, H = 360, 560
        out.append(cord(16, 100, 30, amp=6, half=14, taper=16))
        out.append(name(16, 14, 'Extinção'))
        out.append(mark(112, 30, S.INK, r=5))
        # satisfativa
        y = 96
        b = [strand(f'M117,30 C150,30 120,{y + 22} 150,{y + 22}'), ends('cumprimento', 150, 320, y + 22),
             label(150, y - 6, 'Satisfativa', 'cumprimento do programa', '#c1')]
        out.append(wire('cumprimento', 'Cumprimento', b))
        out.append(name(16, 150, 'Não satisfativa', size=12.5))
        out.append(gloss(16, 166, 'o fim não se realiza'))
        out.append(mark(60, 178, S.INK, r=5))
        for i, (k, nm, gl, href) in enumerate(LEAVES):
            y = 220 + i * 56
            b = [strand(f'M62,184 C70,{y + 22} 110,{y + 22} 150,{y + 22}'), ends(k, 150, 320, y + 22),
                 label(150, y - 6, nm, gl, href)]
            out.append(wire(k, nm, b))
        return S.svg(W, H, 'Extinção: o cumprimento e as causas de extinção não satisfativa', out), []
    W, H = 1080, 352
    yt = 176
    out.append(name(40, yt - 40, 'Extinção'))
    out.append(gloss(40, yt - 18, 'fim do vínculo'))
    out.append(cord(48, 262, yt, amp=7, half=24, taper=34))
    out.append(mark(278, yt, S.INK, r=6))
    # satisfativa: the cord reaches its end whole
    ys = 32
    b = [strand(f'M284,{yt} C380,{yt} 440,{ys} 560,{ys}'), ends('cumprimento', 560, 724, ys),
         label(780, ys, 'Satisfativa', 'cumprimento do programa', '#c1')]
    out.append(wire('cumprimento', 'Cumprimento', b))
    # nao satisfativa: one node, six ends
    nx, ny = 392, yt + 26
    out.append(strand(f'M284,{yt} C330,{yt} 340,{ny} {nx - 6},{ny}'))
    out.append(mark(nx, ny, S.INK, r=6))
    out.append(name(nx - 12, ny + 40, 'Não satisfativa', anchor='end'))
    out.append(gloss(nx - 12, ny + 58, 'o fim não se realiza', anchor='end'))
    for i, (k, nm, gl, href) in enumerate(LEAVES):
        y = 96 + i * 46
        b = [strand(f'M{nx + 6},{ny} C{nx + 90},{ny} {nx + 90},{y} 560,{y}'), ends(k, 560, 724, y),
             label(780, y, nm, gl, href)]
        out.append(wire(k, nm, b))
    return S.svg(W, H, 'Extinção: o cumprimento e as causas de extinção não satisfativa', out), []
