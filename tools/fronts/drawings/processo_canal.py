#!/usr/bin/env python3
"""The front of Processo Civil I-a: one canal with locks.

Every gate that shuts behind the boat is preclusion; evidence is the water that lifts it; the drain leaves without merits.
The earlier diagram (kept as plan B) is processo_front.py: run that file to bring it back.

    python3 tools/fronts/drawings/processo_canal.py      # writes the data JSON, then renders the front
"""
from __future__ import annotations

import json
import math
import random
import subprocess
import sys

from contratos_front import ROOT, Line, label, num, rope, t
from objeto import WOOD_CSS, dim, page, poly, rope_css
from processo_front import VIEWS as OLD_VIEWS, load_lessons

DATA = ROOT / 'tools/fronts/data/processo-civil-i.json'
# reach: x0, x1, water, bed, coping
REACH = {'pedir': (44, 212, 322, 372, 288), 'responder': (226, 402, 286, 372, 252), 'provar': (416, 644, 236, 338, 202), 'decidir': (658, 862, 190, 292, 158)}
GATES = {'g1': (219, 372, 240), 'g2': (409, 372, 190), 'g3': (651, 338, 146)}


def g(name, body):
    return f'<g data-g="{name}">{body}</g>'


def masonry(name):
    """Far wall above the water, dressed stone under the bed, earth beneath."""
    x0, x1, water, bed, cop = REACH[name]
    rng = random.Random(x0)
    d = ''
    rows = [cop + 7 + 9 * i for i in range(20) if cop + 7 + 9 * i < water - 1]
    for i, y in enumerate(rows):
        d += f'M{x0} {y}H{x1}'
    for i, y in enumerate([cop + 7, *[r + 9 for r in rows[:-1]]][:len(rows)]):
        x = x0 + (8 if i % 2 else 20)
        while x < x1:
            if rng.random() < .82:
                d += f'M{num(x)} {num(y)}V{num(min(y + 9, water))}'
            x += 24
    low = ''
    for k in range(2):
        y = bed + 9 * k
        low += f'M{x0 - 7} {y + 9}H{x1 + 7}'
        x = x0 - 7 + (4 if k else 16)
        while x < x1 + 7:
            low += f'M{num(x)} {y}v9'
            x += 24
    earth = ''
    for _ in range(int((x1 - x0) * .5)):
        x = rng.uniform(x0 - 6, x1 + 4)
        y = bed + 22 + 22 * rng.random() ** 1.9
        earth += f'M{num(x)} {num(y)}l{num(rng.uniform(4, 11))} {num(rng.uniform(-.8, .8))}'
    cope = f'<path d="M{x0} {cop}H{x1}V{cop + 7}H{x0}Z" class="o-face"/>'
    turf = ''
    for _ in range(int((x1 - x0) / 7)):
        x = rng.uniform(x0 + 3, x1 - 3)
        for k in (-2, 0, 2):
            turf += f'M{num(x + k * .5)} {cop}q{num(k * .4)} -3 {num(k * 1.4)} -{num(rng.uniform(4, 7.5))}'
    return (f'<path d="{d}" class="o-hatch c-stone"/>' + cope + f'<path d="{turf}" class="o-thin"/>'
            f'<path d="M{x0 - 7} {bed}H{x1 + 7}" class="o-line"/><path d="{low}" class="o-thin"/><path d="{earth}" class="o-hatch"/>')


def water(name, only_surface=False):
    x0, x1, y, bed, _ = REACH[name]
    rng = random.Random(x1)
    surf, x = [], x0
    while x <= x1:
        surf.append((x, y + 1.3 * math.sin(x * .21)))
        x += 3
    d = ''
    depth = bed - y
    yy, gap = y + 5, 4.0
    while yy < bed - 2:
        x = x0 + rng.uniform(0, 16)
        fade = (yy - y) / depth
        while x < x1 - 4:
            run = rng.uniform(10, 34) * (1.15 - fade)
            e = min(x1 - 1, x + run)
            d += poly([(a, yy + .9 * math.sin(a * .19 + yy)) for a in (x + (e - x) * k / 5 for k in range(6))], False)
            x = e + rng.uniform(5, 13) * (1 + 3.2 * fade)
        gap *= 1.16
        yy += gap
    body = f'<path d="{poly(surf + [(x1, bed), (x0, bed)])}" class="c-pool"/>'
    return body + f'<path d="{d}" class="c-water"/><path d="{poly(surf, False)}" class="o-line"/>'


def gate(key, crack=False):
    """A planked lock gate with its balance beam. Shut: what lies behind it cannot be redone."""
    x, bed, top = GATES[key]
    w = 7
    s = f'<path d="M{x - w} {top}H{x + w}V{bed}H{x - w}Z" class="o-face c-gate"/>'
    d = ''.join(f'M{num(x - w + 14 * k / 4)} {top + 2}V{bed - 1}' for k in (1, 2, 3))
    d += ''.join(f'M{x - w} {num(y)}H{x + w}M{x - w} {num(y + 5)}H{x + w}' for y in (top + (bed - top) * k for k in (.12, .4, .68, .9)))
    hat = ''.join(f'M{x + w - 3.4} {num(top + 3 * k)}H{x + w}' for k in range(1, int((bed - top) / 3)))
    beam = (f'<path d="M{x - 62} {top - 9}L{x + 11} {top - 12}V{top}L{x - 62} {top - 1}Z" class="o-face"/>'
            f'<path d="M{x - 60} {top - 3.5}L{x + 10} {top - 3}M{x - 52} {top - 6}L{x - 18} {top - 7}M{x - 30} {top - 4.6}L{x + 4} {top - 5.4}M{x - 56} {top - 2.4}L{x - 8} {top - 1.6}" class="o-thin"/>'
            f'<path d="M{x - 7} {top - 13}V{top + 3}M{x + 7} {top - 13}V{top + 3}" class="o-line"/>')
    leak = ''
    if crack:
        y = top + 92
        leak = (f'<path d="M{x + 5} {y - 15}L{x + 1} {y - 7}L{x + 4} {y - 3}L{x - 3} {y + 3}L{x} {y + 8}L{x - 5} {y + 14}" class="o-line conc"/>'
                + ''.join(f'<path d="M{x - 7} {num(y - 4 + 4 * k)}q{num(-9 - 2 * k)} {num(-2 + 2 * k)} {num(-15 - 3 * k)} {num(9 + 5 * k)}" class="o-thin conc"/>' for k in range(4)))
    return s + f'<path d="{d}" class="o-thin"/><path d="{hat}" class="o-hatch"/>' + beam + leak


def barge(cx, wl, L=104, face=1, cls='', load=True, flag='dif'):
    """A working barge: strakes, washboard, and its load under a tarpaulin."""
    X = lambda u: num(cx + face * u * L)
    Y = lambda v: num(wl + v)
    top = lambda u: -11 - 13 * max(0, abs(u) - .22) ** 1.7 * 4.2 - (3 if u > 0 else 0) * max(0, u - .2) * 3
    us = [-.5 + k / 24 for k in range(25)]
    low = lambda u: 9.5 - 30 * max(0, abs(u) - .33) ** 1.5 * 4
    up = [(cx + face * u * L, wl + top(u)) for u in us]
    dn = [(cx + face * u * L * .965, wl + max(top(u) + 4, low(u))) for u in reversed(us)]
    hull = f'<path d="{poly(up + dn)}" class="o-face {cls}"/>'
    lines = ''
    for k in (.16, .3, .5, .7, .86):
        lines += poly([(cx + face * u * L * .985, wl + top(u) + (max(top(u) + 4, low(u)) - top(u)) * k) for u in us[1:-1]], False)
    hat = ''
    for i in range(44):
        u = -.44 + .88 * i / 43
        a, b = top(u), max(top(u) + 4, low(u))
        hat += f'M{X(u)} {num(wl + a + (b - a) * .72)}L{X(u - .012)} {num(wl + b)}'
    cargo = ''
    if load:
        sacks = [(-.2, 0), (-.06, 0), (.08, 0), (-.13, -10), (.01, -10)]
        for u, dy in sacks:
            x, y = cx + face * u * L, wl - 12 + dy
            cargo += (f'<path d="M{num(x - 8)} {num(y)}C{num(x - 10)} {num(y - 8)} {num(x - 6)} {num(y - 12)} {num(x - 1.5)} {num(y - 11)}L{num(x - 2.4)} {num(y - 14)}L{num(x + 2.4)} {num(y - 14)}'
                      f'L{num(x + 1.5)} {num(y - 11)}C{num(x + 6)} {num(y - 12)} {num(x + 10)} {num(y - 8)} {num(x + 8)} {num(y)}Z" class="o-face {cls}"/>'
                      f'<path d="M{num(x + 3)} {num(y - 9)}q3 4 1.5 8M{num(x + 5.4)} {num(y - 8)}q2 4 .8 7.4M{num(x - 4)} {num(y - 8)}q-1 3 0 5M{num(x - 2)} {num(y - 11)}h4" class="o-thin {cls}"/>')
    else:
        x = cx + face * -.1 * L
        cargo = (f'<path d="M{num(x - 17)} {Y(-11)}V{Y(-25)}H{num(x + 17)}V{Y(-11)}Z" class="o-face {cls}"/><path d="M{num(x - 20)} {Y(-25)}Q{num(x)} {Y(-32)} {num(x + 20)} {Y(-25)}Z" class="o-face {cls}"/>'
                 f'<path d="M{num(x - 11)} {Y(-21)}h7v6h-7zM{num(x + 3)} {Y(-21)}h7v6h-7z" class="o-thin {cls}"/>')
    mast = ''
    if flag:
        mx = cx + face * .29 * L
        f = face
        mast = (f'<path d="M{num(mx)} {Y(-14)}V{Y(-54)}" class="o-line"/><path d="M{num(mx)} {Y(-54)}C{num(mx - f * 9)} {Y(-59)} {num(mx - f * 16)} {Y(-49)} {num(mx - f * 27)} {Y(-54)}L{num(mx - f * 24)} {Y(-47)}L{num(mx - f * 27)} {Y(-40)}'
                f'C{num(mx - f * 16)} {Y(-35)} {num(mx - f * 9)} {Y(-45)} {num(mx)} {Y(-40)}Z" class="o-face {flag}"/>'
                f'<path d="M{num(mx - f * 4)} {Y(-50)}C{num(mx - f * 11)} {Y(-53)} {num(mx - f * 16)} {Y(-45)} {num(mx - f * 23)} {Y(-49)}M{num(mx - f * 4)} {Y(-45)}C{num(mx - f * 11)} {Y(-48)} {num(mx - f * 16)} {Y(-40)} {num(mx - f * 23)} {Y(-44)}" class="o-thin {flag}"/>')
    tiller = f'<path d="M{X(-.5)} {num(wl + top(-.5) - 2)}L{X(-.36)} {num(wl + top(-.4) - 8)}M{X(-.49)} {num(wl + top(-.5))}L{X(-.53)} {Y(8)}" class="o-line {cls}"/>'
    rip = ''.join(f'M{X(.5 + .03 * k)} {num(wl + 2 + 2.4 * k)}h{num(face * (9 - 2 * k))}' for k in range(3))
    return mast + cargo + hull + f'<path d="{lines}" class="o-thin {cls}"/><path d="{hat}" class="o-hatch {cls}"/>' + tiller + f'<path d="{rip}" class="o-thin"/>'


def skiff(cx, wl):
    return (f'<path d="M{cx - 23} {wl - 8}Q{cx} {wl - 3} {cx + 24} {wl - 10}Q{cx + 17} {wl + 5} {cx + 8} {wl + 5}H{cx - 12}Q{cx - 19} {wl + 4} {cx - 23} {wl - 8}Z" class="o-face dif"/>'
            f'<path d="M{cx - 21} {wl - 4}Q{cx} {wl + 1} {cx + 21} {wl - 5}M{cx - 18} {wl}Q{cx} {wl + 4} {cx + 17} {wl}" class="o-thin dif"/>'
            f'<path d="M{cx - 6} {wl - 8}L{cx - 26} {wl + 9}M{cx + 8} {wl - 9}L{cx + 25} {wl + 8}" class="o-line dif"/>')


def chute(x, top, wl, seed):
    """A spout in the wall: each means of proof raises the level."""
    rng = random.Random(seed)
    fall = ''
    for k in range(6):
        a = x + 9 + k * 1.8
        fall += f'M{num(a)} {top + 5}C{num(a + 7)} {top + 7} {num(a + 9)} {top + 18} {num(a + 9 + rng.uniform(-.8, .8))} {num(wl - rng.uniform(0, 3))}'
    foam = ''.join(f'M{num(x + 12 + 4.2 * k)} {wl - 1}q2 -{num(rng.uniform(2, 5))} 4 0' for k in range(5))
    return (f'<path d="M{x - 9} {top}H{x + 12}L{x + 10} {top + 6}H{x - 9}Z" class="o-face"/><path d="M{x - 11} {top - 4}V{top + 11}H{x - 5}V{top - 4}Z" class="o-face"/>'
            f'<path d="{fall}" class="o-thin dif"/><path d="{foam}" class="o-line dif"/>')


def gauge():
    x = 627
    d = ''.join(f'M{x} {y}h{7 if i % 5 else 11}' for i, y in enumerate(range(226, 336, 5)))
    return (f'<path d="M{x - 2} 220H{x + 2}V336H{x - 2}Z" class="o-face"/><path d="{d}" class="o-thin"/>'
            f'<path d="M{x - 14} 236H{x + 16}" class="o-line dif"/><path d="M{x - 9} 300H{x + 13}" class="o-line conc"/>')


def drain():
    """Out through the floor: the case ends and the claim was never judged."""
    return (f'<path d="M352 372C352 398 338 402 314 402H226V416H318C350 416 372 404 372 372Z" class="c-cut"/>'
            '<path d="M352 372C352 398 338 402 314 402H226M226 416H318C350 416 372 404 372 372" class="o-line conc"/>'
            '<path d="M357 368C358 398 342 407 316 407H236M364 362C366 402 346 411 318 411H232M368 356C368 364 368 368 367 374" class="o-thin conc"/>'
            '<path d="M221 409L232 404V414Z" class="c-head"/>')


def quay():
    x = 838
    line = Line([(790, 172), (806, 181), (824, 170), (x, 150)])
    return (rope(line, 1.9, 7, shade=0) + f'<path d="M{x - 6} 158V148Q{x - 9} 143 {x - 6} 140H{x + 6}Q{x + 9} 143 {x + 6} 148V158Z" class="o-face"/>'
            f'<path d="M{x + 1} 142V157M{x + 3} 142V157M{x + 5} 143V157" class="o-thin"/>')


def strip():
    cuts = ((44, 352, 'POSTULAR'), (352, 472, 'ORGANIZAR'), (472, 644, 'INSTRUIR'), (644, 862, 'DECIDIR'))
    hat = ''.join(f'M{x} 441L{x + 6} 434' for x in range(46, 856, 6))
    marks = 'M44 434H862M44 441H862' + ''.join(f'M{x} 430V447' for x in (44, 352, 472, 644, 862))
    return f'<path class="st-hatch" d="{hat}"/><path class="st-rule" d="{marks}"/>' + ''.join(t((a + b) / 2, 462, s, 'st', 'middle') for a, b, s in cuts)


W_PEDIR = lambda: (label(100, 252, 'petição inicial', '01', 'strong') + label(184, 222, 'citação', '10'))
W_RESP = lambda: (label(330, 226, 'contestação', '12') + label(262, 270, 'terceiros', '06', 'dif') + label(158, 356, 'nulidade', '14', 'conc'))
W_ORG = lambda: (label(392, 168, 'saneamento', '17', anchor='end') + label(214, 414, 'sem mérito · art. 485', '15', 'conc', anchor='end')
                 + label(548, 84, 'julgamento antecipado', '16', 'dif'))
W_PROVA = lambda: (label(466, 180, 'documentos', '23') + label(508, 158, 'testemunhas', '24') + label(560, 180, 'perícia', '24')
                   + label(612, 258, 'basta?', '20', 'dif', anchor='end') + label(612, 305, 'ônus da prova', '21', 'conc', anchor='end'))
W_DEC = lambda: label(764, 112, 'sentença', None, 'strong')


def art(only=None, speak=None):
    w = lambda k, f: f() if not speak or k in speak else ''
    arc = '<path d="M424 166C470 84 610 70 686 128" class="o-move"/><path class="fix-head" d="M694 134L682 131L688 123Z"/>'
    layers = [('base', ''.join(masonry(k) for k in REACH)),
              ('provar', chute(436, 190, 236, 1) + chute(482, 190, 236, 2) + chute(528, 190, 236, 3)),
              ('postular', barge(124, 322) + skiff(262, 284) + barge(345, 286, 92, -1, load=False, flag='conc')),
              ('provar', barge(576, 236, 84)), ('decidir', barge(746, 190, 104) + quay()), ('organizar', drain()),
              ('base', ''.join(water(k) for k in REACH)), ('provar', gauge()),
              ('postular', gate('g1', True)), ('organizar', gate('g2') + arc), ('decidir', gate('g3')), ('base', strip() if not speak else ''),
              ('postular', w('postular', lambda: W_PEDIR() + W_RESP())), ('organizar', w('organizar', W_ORG)), ('provar', w('provar', W_PROVA)), ('decidir', w('decidir', W_DEC))]
    return ''.join(g(n, b) for n, b in layers if b)


BOX = '0 44 900 428'


def desktop_svg():
    return (f'<svg class="vin-svg" viewBox="{BOX}" role="group" aria-label="Um canal com eclusas conta o processo: o barco entra com o pedido, '
            'cada comporta se fecha atrás dele, as provas elevam a água e a última comporta abre para a sentença. Um dreno no fundo é a saída sem mérito.">' + art() + '</svg>')


def vignette(name, box):
    return f'<svg class="vin-svg vin-{name}" viewBox="{box}" aria-hidden="true">{art(speak=(name,))}</svg>'


VIEWS = (
    ('tudo', 'O processo inteiro', 'Como uma queixa vira sentença?',
     'O pedido de Cecília entra no canal. Cada comporta que se fecha impede a volta, as provas elevam a água, e a última se abre para a sentença.', (1, 12, 17, 20)),
    ('postular', 'Postular', 'Quem pede, quem responde e quem entra?',
     'A citação traz o réu ao processo, e a contestação vem ao encontro do pedido. Terceiros ainda podem entrar. Uma nulidade é defeito na comporta: o ato precisa ser refeito.', (1, 2, 3, 4, 6, 10, 12, 13, 14)),
    ('organizar', 'Organizar', 'Seguir, sair ou ir direto?',
     'Um defeito grave escoa o caso sem julgar o pedido. Se não há fato a provar, o juiz julga logo. Fora disso, o saneamento fixa o que falta provar e a disputa se estabiliza.', (14, 15, 16, 17)),
    ('provar', 'Instruir', 'A prova basta?',
     'Documentos, testemunhas e perícia elevam o nível. Se ele chega à marca, o fato está provado. Se não chega, decide a regra do ônus da prova.', (18, 19, 20, 21, 22, 23, 24)),
    ('decidir', 'Decidir', 'O que a sentença alcança?', OLD_VIEWS[4][3], (5, 15, 16, 20, 21)),
)
PHONE = (('postular', 'Postular', '30 196 390 196', (1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13)), ('organizar', 'Organizar', '30 60 640 372', (14, 15, 16, 17)),
         ('provar', 'Instruir', '390 130 280 232', (18, 19, 20, 21, 22, 23, 24)), ('decidir', 'Decidir', '620 84 260 226', (5, 15, 16, 20, 21)))

CSS = rope_css() + WOOD_CSS + dim({k: (k, 'base') for k in ('postular', 'organizar', 'provar', 'decidir')}) + """
.vin-svg .c-stone { stroke-width: .45; opacity: .75; }
.vin-svg .c-pool { fill: var(--paper); fill-opacity: .8; stroke: none; }
.vin-svg .c-water { fill: none; stroke: var(--ink); stroke-width: .6; stroke-linecap: round; }
.vin-svg .c-cut { fill: var(--paper); stroke: none; }
.vin-svg .c-head { fill: var(--conc); }
@media (max-width: 959px) and (orientation:portrait) {
  .vin-phone .vin-postular, .vin-phone .vin-organizar, .vin-phone .vin-provar, .vin-phone .vin-decidir { max-width: 560px; }
  .vin-phone .lb { font-size: 14px; } .vin-phone .vin-organizar .lb { font-size: 21px; } .vin-phone .vin-provar .lb, .vin-phone .vin-decidir .lb { font-size: 11px; }
}
"""


def main():
    lessons = load_lessons()
    titles = {n: (v[1], v[2], '') for n, v in lessons.items()}
    data = json.loads(DATA.read_text(encoding='utf-8'))
    data['drawing'] = {'html': page(titles, VIEWS, PHONE, desktop_svg(), vignette, hrefs={n: v[0] for n, v in lessons.items()}), 'css': CSS, 'map': True}
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    subprocess.run([sys.executable, str(ROOT / 'tools/fronts/front.py'), 'processo-civil-i'], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
