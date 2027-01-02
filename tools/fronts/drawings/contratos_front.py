#!/usr/bin/env python3
"""The front of Teoria Geral dos Contratos: one rope (the vinculum) that tells the life of a contract.

    python3 tools/fronts/drawings/contratos_front.py   # writes the data JSON, then renders the front

Everything is static SVG computed here: a laid rope is drawn as its visible helix (separators,
shade hatching, fibres) along any centre line, so the drawing can bend, sag, part and fray.
"""
from __future__ import annotations

import html
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]
DATA = ROOT / 'tools/fronts/data/teoria-geral-dos-contratos.json'


def esc(value):
    return html.escape(str(value), quote=True)


def num(value):
    return f'{value:.1f}'.removesuffix('.0')


def t(x, y, text, cls='', anchor='start', extra=''):
    c = f' class="{cls}"' if cls else ''
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    return f'<text x="{num(x)}" y="{num(y)}"{c}{a}{extra}>{esc(text)}</text>'


# ── geometry ────────────────────────────────────────────────────────────────
class Line:
    """A smooth centre line (Catmull-Rom through the points) measured by arc length."""

    def __init__(self, points):
        p = [points[0], *points, points[-1]]
        dense = []
        for i in range(1, len(p) - 2):
            a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
            for k in range(24):
                u = k / 24
                dense.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u
                                         + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(2)))
        dense.append(points[-1])
        self.p = dense
        self.s = [0.0]
        for a, b in zip(dense, dense[1:]):
            self.s.append(self.s[-1] + math.dist(a, b))
        self.length = self.s[-1]

    def at(self, s):
        """Point and unit normal; extrapolates straight past the ends."""
        lo, hi = 0, len(self.s) - 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.s[mid] <= s:
                lo = mid
            else:
                hi = mid - 1
        a, b = self.p[lo], self.p[lo + 1]
        d = math.dist(a, b) or 1
        tx, ty = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        u = (s - self.s[lo]) / d
        return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), (-ty, tx)

    def xy(self, s, v):
        (x, y), (nx, ny) = self.at(s)
        return x + nx * v, y + ny * v


def path(points, cls, close=False, extra=''):
    d = 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in points) + ('Z' if close else '')
    return f'<path class="{cls}" d="{d}"{extra}/>'


def rope(line, r, pitch, strands=3, cls='', shade=3, phase=0.0, start=0.0, end=None):
    """A laid cord. r is a number or a function of arc length."""
    end = line.length if end is None else end
    radius = r if callable(r) else (lambda _s: r)
    step = pitch / strands
    n = max(2, int((end - start) / 2.2))
    top, bot = [], []
    for i in range(n + 1):
        s = start + (end - start) * i / n
        rr = radius(s)
        for side, off, out in ((-1, 0, top), (1, pitch / 2, bot)):
            frac = ((s - off - phase) / step) % 1
            bulge = rr * .17 * (math.sin(math.pi * frac) ** .5 - .62)
            out.append(line.xy(s, side * (rr + bulge)))
    body = [path(top + bot[::-1], 'r-body', True)]
    seps, hatch, fibre = [], [], []

    def helix(s0, v0, v1, steps=12):
        pts = []
        for i in range(steps + 1):
            v = v0 + (v1 - v0) * i / steps
            s = s0 + pitch / 2 * (math.asin(max(-1, min(1, v))) / math.pi + .5)
            if start <= s <= end:
                pts.append(line.xy(s, v * radius(s)))
        return pts

    s0 = start + phase % step - pitch
    while s0 < end:
        for bucket, offset, v0, v1 in [(seps, 0, -1, 1)] + [
                (hatch, step * (.14 + .15 * k), .05 + .24 * k, .97) for k in range(shade)] + [
                (hatch, -step * .12, .55, .97), (fibre, step * .66, -.72, .12)]:
            pts = helix(s0 + offset, v0, v1)
            if len(pts) > 1:
                bucket.append('M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts))
        s0 += step
    for d, c in ((seps, 'r-sep'), (hatch, 'r-hatch'), (fibre, 'r-fibre')):
        if d:
            body.append(f'<path class="{c}" d="{"".join(d)}"/>')
    return f'<g class="rope {cls}">{"".join(body)}</g>'


def fibres(x, y, angle, n, length, spread, cls='', seed=1, width=6):
    """Loose ends: thin curling hairs leaving a cross-section of the cord."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        v = (i / max(1, n - 1) - .5)
        a = angle + v * spread + rnd.uniform(-.18, .18)
        ln = length * rnd.uniform(.45, 1.1)
        ox, oy = x - math.sin(angle) * v * width * 2, y + math.cos(angle) * v * width * 2
        bend = rnd.uniform(-.7, .7)
        mx, my = ox + math.cos(a) * ln * .55, oy + math.sin(a) * ln * .55
        ex, ey = ox + math.cos(a + bend) * ln, oy + math.sin(a + bend) * ln
        out.append(f'M{num(ox)} {num(oy)}Q{num(mx)} {num(my)} {num(ex)} {num(ey)}')
    return f'<path class="r-hair {cls}" d="{"".join(out)}"/>'


def cap(line, s, r, cls=''):
    """A clean cut face: the cross-section of the three strands."""
    (x, y), (nx, ny) = line.at(s)
    a = math.degrees(math.atan2(ny, nx))
    dots = ''.join(f'<circle cx="{num(x + nx * r * v)}" cy="{num(y + ny * r * v)}" r="{num(r * .2)}"/>' for v in (-.55, 0, .55))
    return (f'<g class="r-cap {cls}"><ellipse cx="{num(x)}" cy="{num(y)}" rx="{num(r * 1.04)}" ry="{num(r * .42)}" '
            f'transform="rotate({num(a)} {num(x)} {num(y)})"/>{dots}</g>')


def whipping(line, s0, s1, r, cls=''):
    """Twine wound tight round a finished end."""
    out = []
    s = s0
    while s <= s1:
        out.append('M' + 'L'.join('{} {}'.format(*map(num, line.xy(s + 3.2 * v, v * (r + 1.6))))
                                  for v in (-1, -.6, 0, .6, 1)))
        s += 3.4
    return f'<path class="r-whip {cls}" d="{"".join(out)}"/>'


def weight(cx, top, w, h, cls=''):
    """A scale weight with a ring, turned in the engraver's manner."""
    x0, x1 = cx - w / 2, cx + w / 2
    neck = w * .28
    body = (f'M{num(cx - neck)} {num(top + 9)}C{num(cx - neck)} {num(top + 15)} {num(x0)} {num(top + 13)} {num(x0)} {num(top + 20)}'
            f'L{num(x0 - 2)} {num(top + h)}Q{num(cx)} {num(top + h + 7)} {num(x1 + 2)} {num(top + h)}L{num(x1)} {num(top + 20)}'
            f'C{num(x1)} {num(top + 13)} {num(cx + neck)} {num(top + 15)} {num(cx + neck)} {num(top + 9)}Z')
    lines = []
    x = cx + w * .08
    gap = 3.6
    while x < x1 - 1:
        lines.append(f'M{num(x)} {num(top + 21)}V{num(top + h - 1)}')
        gap = max(1.5, gap * .84)
        x += gap
    for y in (top + 20, top + 23.5, top + h - 7, top + h - 3.5):
        lines.append(f'M{num(x0)} {num(y)}Q{num(cx)} {num(y + 5)} {num(x1)} {num(y)}')
    return (f'<g class="weight {cls}"><circle class="ring" cx="{num(cx)}" cy="{num(top + 3)}" r="5"/>'
            f'<path class="w-body" d="{body}"/><path class="w-hatch" d="{"".join(lines)}"/>'
            f'<ellipse class="w-neck" cx="{num(cx)}" cy="{num(top + 9)}" rx="{num(neck)}" ry="2.6"/></g>')


def label(x, y, text, n=None, cls='', anchor='middle', leader=None):
    lead = ''
    if leader:
        lead = f'<path class="lead" d="M{num(leader[0])} {num(leader[1])}L{num(leader[2])} {num(leader[3])}"/>'
    words = t(x, y, text, 'lb ' + cls, anchor)
    if n is None:
        return lead + words
    width = len(text) * 7.2 + 14
    left = x - (width / 2 if anchor == 'middle' else 7 if anchor == 'start' else width - 7)
    return (f'{lead}<g class="hot" data-n="{n}" tabindex="0" role="link" aria-label="{esc(text)}: aula {n}">'
            f'<rect x="{num(left)}" y="{num(y - 16)}" width="{num(width)}" height="23"/>{words}</g>')


# ── the drawing ─────────────────────────────────────────────────────────────
AXIS = 204
R = 16
JOIN = (236, AXIS)


def lashing(x0, step, turns, ry):
    """Thin cord wound round both threads: the back of each turn goes under them, the front over, the end knotted off."""
    def cord(d):
        return f'<path class="tie-halo" d="{d}"/><path class="tie" d="{d}"/><path class="tie-light" d="{d}"/>'
    top, bot = AXIS - ry, AXIS + ry
    back, front = [], []
    for i in range(turns):
        x = x0 + i * step
        front.append(f'M{num(x)} {num(top + 1)}C{num(x + 4)} {num(top - 2)} {num(x + 8)} {num(bot - 8)} {num(x + 6)} {num(bot - 1)}')
        if i < turns - 1:
            back.append(f'M{num(x + 6)} {num(bot - 1)}C{num(x + 5)} {num(bot + 4)} {num(x + step - 2)} {num(top - 7)} {num(x + step)} {num(top + 1)}')
    ex, ey = x0 + (turns - 1) * step + 6, bot - 1
    front.append(f'M{num(ex)} {num(ey)}Q{num(ex + 1)} {num(ey + 6)} {num(ex - 3)} {num(ey + 9)}')
    front.append(f'M{num(ex)} {num(ey)}Q{num(ex + 6)} {num(ey + 4)} {num(ex + 6)} {num(ey + 12)}')
    knot = f'<ellipse class="tie-knot" cx="{num(ex)}" cy="{num(ey + 1)}" rx="3" ry="2.4"/>'
    hairs = (fibres(ex - 3, ey + 9, 2.2, 4, 6, 1.1, 'tie-end', seed=21, width=1)
             + fibres(ex + 6, ey + 12, 1.5, 4, 6, 1.1, 'tie-end', seed=22, width=1))
    return (''.join(map(cord, back)), ''.join(map(cord, front)) + knot + hairs)


def part_acordo():
    a = Line([(18, 92), (52, 82), (84, 112), (108, 150), (134, 158), (164, 154), (188, 178), (204, AXIS - 5.5), (226, AXIS - 5), (244, AXIS + 3)])
    b = Line([(18, 318), (48, 330), (78, 306), (100, 272), (130, 262), (158, 270), (184, 240), (204, AXIS + 5.5), (226, AXIS + 5), (244, AXIS - 3)])
    broken = Line([(20, 224), (50, 236), (82, 218), (112, 208), (140, 222), (162, 214)])
    # the preliminary contract: a lashing that already holds the two threads, before they are one
    under, over = lashing(199, 6.4, 4, 13)
    out = [under, rope(a, 5.2, 19, 2, shade=2), rope(b, 5.2, 19, 2, shade=2, phase=4),
           fibres(19, 92, math.pi - .1, 9, 17, 1.5, seed=3, width=4), fibres(19, 318, math.pi + .1, 9, 17, 1.5, seed=4, width=4),
           rope(broken, lambda s: 4.2 if s < broken.length - 18 else 4.2 * (.45 + (broken.length - s) / 33), 16, 2, shade=1),
           fibres(20, 224, math.pi + .3, 6, 12, 1.2, seed=5, width=3),
           fibres(*broken.at(broken.length - 1)[0], -.3, 15, 28, 2.1, 'conc', seed=11, width=3), over]
    out += [label(24, 66, 'proposta', '06', anchor='start'), label(24, 358, 'aceitação', '06', anchor='start'),
            label(212, 114, 'contrato preliminar', '09', leader=(212, 122, 212, 188)),
            label(108, 186, 'tratativas rompidas', '07', 'conc')]
    return ''.join(out)


def cord_line():
    return Line([JOIN, (300, AXIS), (370, AXIS), (432, AXIS + 1), (470, AXIS + 12), (520, AXIS + 33),
                 (558, AXIS + 45), (592, AXIS + 33), (630, AXIS + 9), (662, AXIS), (692, AXIS)])


def cord_radius(s):
    return 7.5 + (R - 7.5) * min(1, s / 46)


def part_vinculo():
    line = cord_line()
    return ''.join([rope(line, cord_radius, 62, 3), whipping(line, 1, 11, 9.2),
                    label(252, 172, 'formação', '06', 'strong', 'middle'),
                    '<path class="mark" d="M236 180V197M236 221V404"/>'])


def part_partes():
    cx, turn, x0, rr = AXIS, 44, 322, R + 4.5
    front, back = [], []
    steps = 24
    for k in range(5):  # half turns: even = front of the cord, odd = behind it
        pts = [(x0 + turn * (k + i / steps) / 2, cx - rr * math.cos(math.pi * (k + i / steps))) for i in range(steps + 1)]
        (front if k % 2 == 0 else back).append(rope(Line(pts), 3.6, 13, 2, 'dif', shade=1, phase=k * 3.0))
    entry = Line([(262, 70), (290, 66), (312, 90), (306, 126), (308, 158), (x0, cx - rr)])
    end = (x0 + turn * 2.5, cx + rr)
    tail = Line([end, (end[0] + 12, cx + rr + 8), (end[0] + 18, cx + rr + 26)])
    over = [rope(entry, 3.6, 13, 2, 'dif', shade=1), fibres(262, 70, math.pi + .15, 8, 15, 1.4, 'dif', seed=8, width=3),
            *front, rope(tail, 3.6, 13, 2, 'dif', shade=1), fibres(*tail.p[-1], 1.35, 8, 14, 1.4, 'dif', seed=9, width=3)]
    words = [label(326, 72, 'terceiro', '08', 'dif', 'start'),
             label(372, 266, 'cessão da posição', '20', 'dif', 'middle')]
    return ''.join(back), ''.join(over + words)


def part_equilibrio():
    line = cord_line()

    def under(x):
        best = min(line.p, key=lambda p: abs(p[0] - x))
        return best[1]
    y1, y2 = under(470), under(562)
    out = [f'<path class="level" d="M424 {AXIS}H668"/>',
           f'<path class="thread" d="M470 {num(y1 + R - 2)}V{num(y1 + 40)}M562 {num(y2 + R - 2)}V{num(y2 + 34)}"/>',
           f'<path class="loop" d="M463 {num(y1 - R - 1)}q7 -4 14 1M555 {num(y2 - R - 1)}q7 -4 14 1"/>',
           weight(470, y1 + 38, 30, 40), weight(562, y2 + 32, 52, 66, 'conc'),
           f'<path class="pivot" d="M518 {AXIS - 3}l-7 -13h14Z"/>',
           f'<path class="fix" d="M603 {AXIS + 44}C626 {AXIS + 36} 634 {AXIS + 26} 632 {AXIS + 14}"/>',
           f'<path class="fix-head" d="M632 {AXIS + 8}l-5 11 10 0Z"/>',
           label(470, y1 + 100, 'prestação', '10'),
           label(562, 384, 'fato superveniente', '18', 'conc'),
           label(626, AXIS + 70, 'revisão', '19', 'dif', 'middle'),
           label(518, AXIS - 26, 'equilíbrio', '05')]
    return ''.join(out)


FATES = (62, 154, 264, 362)


def part_fim():
    out = []
    for y in FATES:  # hairlines: from the living cord to each way of ending
        out.append(f'<path class="fan" d="M696 {AXIS}C722 {AXIS} 714 {y} 736 {y}"/>')
    # 1 · performance: whole, whipped and finished
    a = Line([(738, FATES[0]), (806, FATES[0]), (872, FATES[0])])
    out += [rope(a, 10.5, 46, 3), whipping(a, a.length - 34, a.length - 5, 10.5, 'dif'), cap(a, a.length, 10.5)]
    # 2 · distrato: both sides open the lay and let go
    y = FATES[1]
    for sign, x0, x1 in ((1, 738, 772), (-1, 878, 844)):
        out.append(rope(Line([(x0, y), (x1, y)]), 10.5, 46, 3, shade=2))
        yarns = (((-3, -6.5), (7, -8), (17, -17), (29, -14)), ((-3, 0), (10, 2), (19, -3), (32, 1)),
                 ((-3, 6.5), (8, 9), (16, 18), (27, 17)))
        for k, yarn in enumerate(yarns):
            line = Line([(x1 + sign * dx, y + sign * dy) for dx, dy in yarn])
            out.append(rope(line, lambda s, L=line.length: 3 * min(1, .5 + (L - s) / 34), 11, 2, 'dif', shade=0, phase=k * 4))
    # 3 · breach: one clean cut
    y = FATES[2]
    left, right = Line([(738, y), (794, y + 1)]), Line([(820, y + 9), (872, y + 3)])
    out += [rope(left, 10.5, 46, 3), rope(right, 10.5, 46, 3, phase=8), cap(left, left.length, 10.5, 'conc'), cap(right, 0, 10.5, 'conc'),
            f'<path class="cut" d="M815 {y - 24}L800 {y + 25}"/>']
    # 4 · impossibility: worn through, with no hand on it
    y = FATES[3]
    left, right = Line([(738, y), (766, y + 1), (786, y + 5)]), Line([(872, y), (848, y + 2), (826, y + 8)])
    for line, seed in ((left, 21), (right, 22)):
        L = line.length
        out.append(rope(line, lambda s, L=L: 10.5 * min(1, .3 + (L - s) / 30), 46, 3, shade=2))
    out += [fibres(784, y + 5, .2, 11, 21, 1.1, 'conc', seed=23, width=4),
            fibres(828, y + 8, math.pi - .2, 11, 21, 1.1, 'conc', seed=24, width=4)]
    out += [label(805, FATES[0] + 34, 'cumprimento', '21'), label(805, FATES[1] + 39, 'distrato', '21', 'dif'),
            label(805, FATES[2] + 41, 'inadimplemento', '22', 'conc'), label(805, FATES[3] + 41, 'impossibilidade', '23', 'conc')]
    return ''.join(out)


def bracket():
    return ('<path class="brace" d="M20 30v-8H330M470 22H690v8"/>' + label(400, 27, 'boa-fé objetiva', '04'))


def strip():
    y = 414
    hatch = ''.join(f'M{x} {y + 8}l8 -8' for x in range(18, 876, 7))
    ticks = ''.join(f'M{x} {y - 5}v23' for x in (18, 236, 696, 884))
    return (f'<g class="strip"><path class="st-hatch" d="{hatch}"/><path class="st-rule" d="M18 {y}H884M18 {y + 8}H884{ticks}"/>'
            + t(127, y + 28, 'ANTES', 'st', 'middle') + t(466, y + 28, 'ENQUANTO OBRIGA', 'st', 'middle')
            + t(790, y + 28, 'O FIM', 'st', 'middle') + '</g>')


def desktop_svg():
    back, over = part_partes()
    g = lambda name, body: f'<g data-g="{name}">{body}</g>'
    return ('<svg class="vin-svg" viewBox="0 0 900 450" role="group" aria-label="Uma corda conta a vida do contrato: dois fios '
            'se aproximam e se torcem num só, um terceiro fio entra, dois pesos puxam a corda, e ela termina de quatro modos.">'
            + g('acordo boafe', bracket()) + g('partes', back) + g('vinculo', part_vinculo()) + g('partes', over)
            + g('equilibrio', part_equilibrio()) + g('fim', part_fim()) + g('acordo', part_acordo()) + strip() + '</svg>')


def vignette(name, box):
    back, over = part_partes()
    body = {'acordo': part_acordo() + part_vinculo(),
            'partes': back + part_vinculo() + over,
            'equilibrio': part_vinculo() + part_equilibrio(),
            'fim': part_fim()}[name]
    # Mobile lesson links sit below the decorative drawing.
    body = re.sub(r'<g class="hot" [^>]+>', '<g>', body)
    return f'<svg class="vin-svg vin-{name}" viewBox="{box}" aria-hidden="true">{body}</svg>'


# ── the words ───────────────────────────────────────────────────────────────
TITLES = {  # number: (title, question, what it lets the reader do)
    1: ('O que é contrato', 'O que é um contrato, e por que é operação econômica e negócio jurídico?', 'Qualificar um acordo como contrato'),
    2: ('O contrato no Código de Defesa do Consumidor', 'Quando o contrato é de consumo e o que muda em relação ao Código Civil?', 'Reconhecer quando o contrato é de consumo'),
    3: ('Liberdade, força vinculante, relatividade e terceiro ofensor', 'Até onde vai a liberdade de contratar, por que o contrato obriga e quem ele alcança?', 'Aplicar os princípios clássicos a partes e terceiros'),
    4: ('Boa-fé objetiva', 'O que a boa-fé objetiva exige das partes em todas as fases do contrato?', 'Identificar os deveres que a boa-fé cria em cada fase'),
    5: ('Função social e equilíbrio econômico', 'Como a função social e o equilíbrio das prestações limitam e orientam o contrato?', 'Medir os limites da função social e do equilíbrio'),
    6: ('Formação: proposta, aceitação, tempo e lugar', 'Quando e onde o contrato se forma, e quando a proposta obriga?', 'Determinar quando e onde o contrato se formou'),
    7: ('Responsabilidade pré-contratual', 'Quem rompe negociações avançadas deve indenizar?', 'Decidir se a ruptura das tratativas gera indenização'),
    8: ('Pessoa a declarar, fato de terceiro e estipulação', 'Como o contrato lida com uma terceira pessoa antes ou depois de formado?', 'Distinguir as três figuras que envolvem um terceiro'),
    9: ('Contrato preliminar e arras', 'O que obriga o contrato preliminar e qual a função das arras?', 'Aplicar o contrato preliminar e as arras'),
    10: ('Bilaterais e unilaterais: as exceções', 'O que o sinalagma permite a quem ainda não recebeu, ou teme não receber?', 'Opor a exceção de contrato não cumprido ou de inseguridade'),
    11: ('Onerosos, gratuitos, comutativos e aleatórios', 'Quem assume o risco do contrato e quando a álea afasta a revisão?', 'Classificar o contrato e situar o seu risco'),
    12: ('Vícios redibitórios e evicção', 'Que garantia tem quem recebe coisa defeituosa ou a perde para outro?', 'Escolher a ação do adquirente e contar o prazo'),
    13: ('Típicos, atípicos, formais, reais e outras classes', 'Que consequências jurídicas cada classificação traz?', 'Extrair o regime de cada classificação'),
    14: ('Paritários e de adesão; mistos, coligados e conexos', 'Como a forma de contratar e a ligação entre contratos mudam o regime?', 'Reconhecer a adesão e a coligação entre contratos'),
    15: ('Interpretação: sentido e regras', 'Como se descobre o que o contrato significa?', 'Aplicar as regras de interpretação dos arts. 112 e 113'),
    16: ('Interpretação em ação', 'Como os tribunais aplicam as regras de interpretação em contratos reais?', 'Resolver casos de comportamento posterior e de distrato'),
    17: ('Revisão: cláusulas abusivas e lesão', 'Quais defeitos do contrato, desde a formação, permitem revisá-lo?', 'Identificar lesão e cláusula abusiva'),
    18: ('Revisão por fato superveniente', 'Quando uma mudança das circunstâncias autoriza revisar ou resolver o contrato?', 'Verificar os requisitos da onerosidade excessiva'),
    19: ('Revisão na prática: modificação, renegociação e crises', 'Como a revisão se opera e o que se faz quando a crise atinge o contrato?', 'Propor a modificação equitativa ou a renegociação'),
    20: ('Cessão de posição contratual', 'Como uma parte pode ser substituída sem extinguir o contrato?', 'Explicar a substituição de uma parte no contrato'),
    21: ('Extinção: panorama, distrato e denúncia', 'Como termina um contrato sem inadimplemento, e com que efeitos?', 'Distinguir distrato, denúncia e as demais extinções'),
    22: ('Resolução por inadimplemento', 'Quando o inadimplemento extingue o contrato, e como?', 'Aplicar a cláusula resolutiva expressa e a tácita'),
    23: ('Impossibilidade, inadimplemento antecipado e morte', 'Como se extingue o contrato quando a prestação se torna impossível sem culpa?', 'Resolver casos de impossibilidade e descumprimento previsível'),
}

UNITS = (('O que é o contrato', (1, 2)), ('Princípios', (3, 4, 5)), ('Formação', (6, 7)),
         ('Terceiros e contrato preliminar', (8, 9)), ('Classificações e garantias', (10, 11, 12, 13, 14)),
         ('Interpretação', (15, 16)), ('Revisão', (17, 18, 19)), ('Cessão e extinção', (20, 21, 22, 23)))

VIEWS = (  # id, tab, heading, text, lessons
    ('tudo', 'O contrato inteiro', 'O que liga duas partes?',
     'O contrato é um acordo de vontades e também uma operação econômica. A corda mostra o caminho dele: as tratativas, a formação, o tempo em que obriga e os modos de terminar.', (1, 2, 4, 5)),
    ('acordo', 'O acordo', 'Quando o acordo obriga?',
     'Negociações, proposta e aceitação levam à formação. Quem rompe tratativas avançadas pode ter de indenizar, sem ser obrigado a contratar. Formado o contrato, as regras de interpretação dizem o que ele significa.', (4, 6, 7, 9, 15, 16)),
    ('partes', 'As partes e os terceiros', 'Quem o contrato alcança?',
     'A regra é a relatividade: os efeitos ficam entre as partes, com exceções. Um terceiro pode receber um benefício, prometer-se o fato dele ou assumir a posição de uma das partes, com o consentimento do cedido.', (2, 3, 8, 14, 20)),
    ('equilibrio', 'O equilíbrio', 'E se uma prestação pesar demais?',
     'Nos contratos bilaterais, uma prestação responde à outra. O desequilíbrio pode nascer com o contrato, como na lesão, ou vir depois, com um fato superveniente. A lei permite resolver ou revisar.', (5, 10, 11, 12, 17, 18, 19)),
    ('fim', 'O fim', 'Como o vínculo termina?',
     'O contrato pode terminar pelo cumprimento, pelo distrato ou pela denúncia. Pode ser resolvido por inadimplemento ou porque a prestação se tornou impossível sem culpa.', (21, 22, 23)),
)

PHONE = (('acordo', 'O acordo', '4 40 292 346', (4, 6, 7, 9, 15, 16)),
         ('partes', 'As partes e os terceiros', '228 44 232 240', (2, 3, 8, 14, 20)),
         ('equilibrio', 'O equilíbrio', '414 156 248 240', (5, 10, 11, 12, 17, 18, 19)),
         ('fim', 'O fim', '690 34 196 376', (21, 22, 23)))

CSS = """
.vin { border: 0; box-shadow: none; margin: 0; }
.vin-tabs { display: flex; gap: 2px; border-bottom: 1px solid var(--ink); margin: 10px 0 14px; }
.vin-tabs button { font: 600 13.5px/1 var(--sans); color: var(--ink-2); background: none; border: 0; border-bottom: 3px solid transparent;
  padding: 10px 16px 9px; margin-bottom: -1px; cursor: pointer; }
.vin-tabs button:hover { color: var(--ink); }
.vin-tabs button[aria-selected="true"] { color: var(--ink); border-bottom-color: var(--dif); }
.vin-tabs button:focus-visible { outline: 2px solid var(--dif); outline-offset: -2px; }
.vin-stage { display: grid; grid-template-columns: minmax(0, 1fr) clamp(300px, 24vw, 380px); gap: clamp(24px, 2.6vw, 44px); align-items: start; }
.vin-art > svg { display: block; width: 100%; max-width: max(700px, min(1100px, calc((100svh - 328px) * 2))); height: auto; margin-inline: auto; overflow: visible; }
.vin-read { border-left: 1px solid var(--ink-2); padding-left: 24px; align-self: stretch; }
.vin-svg .r-body { fill: var(--paper); stroke: var(--ink); stroke-width: 1.15; stroke-linejoin: round; }
.vin-svg .r-sep { fill: none; stroke: var(--ink); stroke-width: 1.15; stroke-linecap: round; stroke-linejoin: round; }
.vin-svg .r-hatch { fill: none; stroke: var(--ink); stroke-width: .55; stroke-linecap: round; }
.vin-svg .r-fibre { fill: none; stroke: var(--ink); stroke-width: .45; opacity: .55; }
.vin-svg .rope.dif .r-body, .vin-svg .rope.dif .r-sep, .vin-svg .rope.dif .r-hatch, .vin-svg .rope.dif .r-fibre { stroke: var(--dif); }
.vin-svg .r-hair { fill: none; stroke: var(--ink); stroke-width: .6; stroke-linecap: round; }
.vin-svg .r-hair.conc { stroke: var(--conc); stroke-width: .8; }
.vin-svg .r-hair.dif { stroke: var(--dif); }
.vin-svg .r-whip { fill: none; stroke: var(--ink); stroke-width: 1.7; stroke-linecap: round; }
.vin-svg .r-whip.dif { stroke: var(--dif); }
.vin-svg .r-cap ellipse { fill: var(--paper-2); stroke: var(--ink); stroke-width: 1.1; }
.vin-svg .r-cap circle { fill: none; stroke: var(--ink); stroke-width: .7; }
.vin-svg .r-cap.conc ellipse, .vin-svg .r-cap.conc circle { stroke: var(--conc); }
.vin-svg .tie-halo { fill: none; stroke: var(--paper); stroke-width: 4.8; }
.vin-svg .tie { fill: none; stroke: var(--dif); stroke-width: 2.8; stroke-linecap: round; }
.vin-svg .tie-light { fill: none; stroke: var(--paper); stroke-width: .6; stroke-dasharray: 4 3; }
.vin-svg .tie-knot { fill: var(--dif); stroke: var(--paper); stroke-width: .7; }
.vin-svg .r-hair.tie-end { stroke: var(--dif); }
.vin-svg .thread { fill: none; stroke: var(--ink); stroke-width: 1.5; }
.vin-svg .loop { fill: none; stroke: var(--ink); stroke-width: 2.4; stroke-linecap: round; }
.vin-svg .weight .w-body, .vin-svg .weight .w-neck { fill: var(--paper); stroke: var(--ink); stroke-width: 1.2; }
.vin-svg .weight .w-hatch { fill: none; stroke: var(--ink); stroke-width: .65; }
.vin-svg .weight .ring { fill: none; stroke: var(--ink); stroke-width: 1.8; }
.vin-svg .weight.conc .w-body, .vin-svg .weight.conc .w-neck, .vin-svg .weight.conc .w-hatch, .vin-svg .weight.conc .ring { stroke: var(--conc); }
.vin-svg .level { fill: none; stroke: var(--dif); stroke-width: 1; stroke-dasharray: 2 4; }
.vin-svg .fix { fill: none; stroke: var(--dif); stroke-width: 1.4; }
.vin-svg .fix-head, .vin-svg .pivot { fill: var(--dif); stroke: none; }
.vin-svg .cut { fill: none; stroke: var(--conc); stroke-width: 1.2; }
.vin-svg .fan { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.vin-svg .mark, .vin-svg .lead, .vin-svg .brace { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.vin-svg .mark { stroke-dasharray: 2 3; }
.vin-svg .lb { font: italic 500 15.5px var(--serif); fill: var(--ink); paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.vin-svg .lb.conc { fill: var(--conc); }
.vin-svg .lb.dif { fill: var(--dif); }
.vin-svg .lb.strong { font-style: normal; font-weight: 700; }
.vin-svg .st-hatch { stroke: var(--ink-2); stroke-width: .6; }
.vin-svg .st-rule { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.vin-svg .st { font: 500 11.5px var(--mono); letter-spacing: .16em; fill: var(--ink-2); }
.vin-svg .hot { cursor: pointer; outline: none; }
.vin-svg .hot rect { fill: transparent; stroke: none; }
.vin-svg .hot:hover .lb, .vin-svg .hot:focus-visible .lb, .vin-svg .hot.is-on .lb { text-decoration: underline; text-underline-offset: 4px; }
.vin-svg .hot:focus-visible rect { stroke: var(--dif); stroke-width: 1.5; }
.vin-svg g[data-g] { transition: opacity .25s; }
.vin[data-view="acordo"] .vin-art g[data-g]:not([data-g~="acordo"]),
.vin[data-view="partes"] .vin-art g[data-g]:not([data-g="partes"]):not([data-g="vinculo"]),
.vin[data-view="equilibrio"] .vin-art g[data-g]:not([data-g="equilibrio"]):not([data-g="vinculo"]),
.vin[data-view="fim"] .vin-art g[data-g]:not([data-g="fim"]) { opacity: .15; }
.vin-view h2, .vin-one h2 { font: 500 clamp(21px, 1.7vw, 26px)/1.18 var(--serif); margin: 2px 0 10px; color: var(--ink); text-wrap: balance; }
.vin-view p, .vin-one p { font: 15px/1.5 var(--serif); margin: 0 0 14px; color: var(--ink); }
.vin-view ol { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }
.vin-view li > * { display: block; position: relative; padding: 5px 0 5px 32px; border-bottom: 1px solid var(--rule);
  font: 14px/1.3 var(--sans); color: var(--ink); text-decoration: none; }
.vin-view li > [aria-disabled] { color: var(--ink-2); }
.vin-view li > a:hover span { text-decoration: underline; text-underline-offset: 3px; }
.vin-view li b { position: absolute; left: 0; font: 500 11.5px/1.6 var(--mono); color: var(--ink-2); }
.vin-view[hidden], .vin-one[hidden] { display: none; }
.vin-one .k { display: block; font: 500 11.5px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin-bottom: 8px; }
.vin-phone { display: none; }
.front-map .register .reg-does { font-family: var(--serif); }
@media (max-width: 959px) and (orientation:portrait) {
  .vin-tabs, .vin-stage { display: none; }
  .vin-phone { display: block; list-style: none; margin: 0; padding: 0; }
  .vin-phone li { border-top: 1px solid var(--ink-2); padding: 14px 0 16px; }
  .vin-phone h2 { font: 500 22px/1.2 var(--serif); margin: 0 0 6px; }
  .vin-phone svg { display: block; width: 100%; height: auto; margin: 0 auto 8px; overflow: hidden; }
  .vin-phone .vin-acordo, .vin-phone .vin-partes, .vin-phone .vin-equilibrio { max-width: 420px; }
  .vin-phone .vin-fim { max-width: 232px; }
  .vin-phone .lb { font-size: 11px; stroke-width: 3px; }
  .vin-phone .vin-fim .lb { font-size: 12px; }
  .vin-phone p { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: 0; }
  .vin-phone p > span:first-child { font: 500 11.5px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin-right: 4px; }
  .vin-phone p > a, .vin-phone p > [aria-disabled] { font: 500 13px var(--mono); border: 1px solid var(--ink-2); min-width: 36px; min-height: 32px;
    display: inline-flex; align-items: center; justify-content: center; color: var(--ink); text-decoration: none; }
  .vin-phone p > [aria-disabled] { font-size: 0; border-style: dotted; color: var(--ink-2); }
  .vin-phone p > [aria-disabled] i { font: normal 500 13px var(--mono); }
}
@media (prefers-reduced-motion: reduce) { .vin-svg g[data-g] { transition: none; } }
"""

SCRIPT = """<script>(() => {
  const root = document.currentScript.parentElement;
  const tabs = [...root.querySelectorAll('[role="tab"]')];
  const views = [...root.querySelectorAll('.vin-view')];
  const one = root.querySelector('.vin-one');
  const info = JSON.parse(root.dataset.lessons);
  const hots = [...root.querySelectorAll('.vin-art .hot')];
  function pick(id, focus) {
    root.dataset.view = id;
    one.hidden = true;
    hots.forEach(h => h.classList.remove('is-on'));
    tabs.forEach(b => { const on = b.dataset.pick === id; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; if (on && focus) b.focus(); });
    views.forEach(v => { v.hidden = v.dataset.view !== id; });
  }
  tabs.forEach((b, i) => {
    b.addEventListener('click', () => pick(b.dataset.pick));
    b.addEventListener('keydown', e => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length].dataset.pick, true); }
    });
  });
  const row = n => document.querySelector('a.reg-row[href="aula-' + n + '.html"]');
  function show(hot) {
    const n = hot.dataset.n, [title, question] = info[n];
    one.querySelector('.k').textContent = 'Aula ' + n + (row(n) ? '' : ' · em breve');
    one.querySelector('h2').textContent = title;
    one.querySelector('p').textContent = question;
    views.forEach(v => { v.hidden = true; });
    one.hidden = false;
    hots.forEach(h => h.classList.toggle('is-on', h.dataset.n === n));
  }
  const open = hot => { const a = row(hot.dataset.n); if (a) location.href = a.href; };
  hots.forEach(hot => {
    hot.addEventListener('pointerenter', () => show(hot));
    hot.addEventListener('focus', () => show(hot));
    hot.addEventListener('click', () => open(hot));
    hot.addEventListener('keydown', e => { if (e.key === 'Enter') open(hot); });
  });
  root.querySelector('.vin-stage').addEventListener('pointerleave', () => pick(root.dataset.view));
  root.addEventListener('keydown', e => { if (e.key === 'Escape') pick(root.dataset.view); });
})();</script>"""


def drawing_html():
    info = {f'{n:02d}': [v[0], v[1]] for n, v in TITLES.items()}
    tabs = ''.join(f'<button type="button" role="tab" data-pick="{i}" aria-selected="{str(i == "tudo").lower()}" '
                   f'tabindex="{0 if i == "tudo" else -1}">{esc(name)}</button>' for i, name, *_ in VIEWS)
    views = ''
    for i, _name, head, text, lessons in VIEWS:
        rows = ''.join(f'<li><a href="aula-{n:02d}.html"><b>{n:02d}</b><span>{esc(TITLES[n][0])}</span></a></li>' for n in lessons)
        views += (f'<div class="vin-view" data-view="{i}"{"" if i == "tudo" else " hidden"}><h2>{esc(head)}</h2>'
                  f'<p>{esc(text)}</p><ol>{rows}</ol></div>')
    phone = ''
    for name, head, box, lessons in PHONE:
        links = ''.join(f'<a href="aula-{n:02d}.html" aria-label="Aula {n:02d}: {esc(TITLES[n][0])}"><i>{n:02d}</i></a>' for n in lessons)
        phone += f'<li><h2>{esc(head)}</h2>{vignette(name, box)}<p><span>Aulas</span>{links}</p></li>'
    return (f'<div class="vin" data-view="tudo" data-lessons="{esc(json.dumps(info, ensure_ascii=False))}">'
            f'<div class="vin-tabs" role="tablist" aria-label="Partes do desenho">{tabs}</div>'
            f'<div class="vin-stage"><div class="vin-art">{desktop_svg()}</div>'
            f'<div class="vin-read" aria-live="polite">{views}<div class="vin-one" hidden><span class="k"></span><h2></h2><p></p></div></div></div>'
            f'<ol class="vin-phone">{phone}</ol>{SCRIPT}</div>')


EXAM = """<h2>Para as provas</h2>
<div class="vida-review">
  <a class="front-review" href="revisao-p1.html"><span>Revisão da P1</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="revisao-p2.html"><span>Revisão da P2</span><span aria-hidden="true">→</span></a>
  <a class="front-review" href="cartoes.html"><span>Cartões de estudo</span><span aria-hidden="true">→</span></a>
</div>
<a class="front-resume vida-resume" hidden data-contratos-resume><span></span><span aria-hidden="true">→</span></a>
<script>
(function () {
  try {
    if (localStorage.getItem('ordenacoes-no-resume')) return;
    const saved = JSON.parse(localStorage.getItem('ordenacoes-contratos-last') || 'null');
    if (!saved || !/^(0[1-9]|1\\d|2[0-3])$/.test(saved.n)) return;
    addEventListener('DOMContentLoaded', function () {
      const lesson = document.querySelector('a.reg-row[href="aula-' + saved.n + '.html"]');
      const resume = document.querySelector('[data-contratos-resume]');
      if (!lesson || !resume) return;
      resume.href = lesson.getAttribute('href');
      resume.firstElementChild.textContent = 'Continuar na aula ' + saved.n + ' · ' + lesson.querySelector('.reg-t').textContent;
      resume.hidden = false;
    });
  } catch (_) {}
})();
</script>"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    data.update({
        'n_aulas': 23,
        'deck': 'Como um contrato nasce, o que ele obriga e como termina?',
        'drawing': {'html': drawing_html(), 'css': CSS, 'map': True},
        'exam_html': EXAM,
        'min_placeholder': True,
        'units': [{'label': f'Unidade {u:02d}', 'title': title, 'desc': '', 'lessons': [
            {'href': f'aula-{n:02d}.html', 'label': f'Aula {n:02d}', 'title': TITLES[n][0], 'complementary': False,
             'desc': TITLES[n][1], 'reg': {'does': TITLES[n][2], 'ask': TITLES[n][1]}} for n in lessons]}
            for u, (title, lessons) in enumerate(UNITS, 1)],
        'reg': {
            'rich': True, 'show_duration': True,
            'note': 'Estimativa de 200 palavras por minuto, arredondada por aula. A P2 inclui a exceção de inseguridade na aula 10. Consulte a revisão para ver os temas da prova.',
            'exams': [
                {'label': 'P1', 'date': '25/09', 'covers': []},
                {'label': 'P2', 'date': '27/11', 'covers': [f'aula-{n:02d}.html' for n in (10, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23)]},
            ],
        },
    })
    data['bibliografia']['used'] = [
        'Sílvio de Salvo Venosa. Direito civil: Contratos, 17ª ed., 2017.',
        'Caio Mário da Silva Pereira. Instituições de direito civil, v. III, 18ª ed., 2014.',
        'Orlando Gomes. Contratos, 26ª ed., 2007.',
        'As aulas também usam os slides de Giovana Benetti, artigos, julgados e legislação. As edições indicadas no plano de ensino aparecem abaixo.',
    ]
    pages = DATA.parents[3] / 'courses' / 'teoria-geral-dos-contratos'
    stub = lambda p: 'http-equiv="refresh"' in (pages / p).read_text(encoding='utf-8')[:600]
    data['excluded_pages'] = [p for p in data['excluded_pages'] if not (p['page'].startswith('aula-') and p['page'][5:7].isdigit()
                              and p['page'] == f"aula-{p['page'][5:7]}.html" and not stub(p['page']))]
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    subprocess.run([sys.executable, str(ROOT / 'tools/fronts/front.py'), 'teoria-geral-dos-contratos'], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
