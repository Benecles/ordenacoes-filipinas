#!/usr/bin/env python3
"""Metodologia Jurídica front: the course as a ship's compass, "a agulha".

  object   a compass card drawn as a dial: its needle starts at CASO and is carried round to SISTEMA. The fifteen
           lessons are numbered marks on the dial's limb, each at the bearing the needle takes for it, each with a
           rhumb line to the hub that carries its short name. The four stops of the course (tradição, caso, sistema,
           dogmática) are lettered along the limb; the sea chart of the Atlantic lies faint under the card. Eight
           lessons crowd the caso side of the dial, then the needle turns fast: that is the course's argument.
  facts    01-02 tradição, 03-08 caso (the needle lingers), 09-13 sistema (it turns), 14-15 dogmática; P1 | P2 is an
           orange cut on the limb where the syllabus splits the exams (after Aula 06). Hover or focus on a lesson
           swings the needle to it and writes its title and what it trains you to do under the dial.
  hand     ink hairlines for the card, rays and limb ticks; the needle and the lit ray in blue (law that travels);
           orange only at the exam cut; names in serif italic, stops in letter-spaced sans, numbers in mono; no boxes.
usage: metodologia_front.py [variant]   (rewrites the drawing in tools/fronts/data/metodologia-juridica.json; then
       python3 tools/fronts/front.py metodologia-juridica). A variant is a module in _front-variants/ (variant_b,
       variant_c) exposing build_desktop(rows), build_phone(rows), CSS_EXTRA.
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, esc, num  # noqa: E402

SLUG = 'metodologia-juridica'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'
LAND = json.loads((HERE / 'atlantic_land.json').read_text(encoding='utf-8'))

# the four stops of the course (BLUEPRINT 1)
STOPS = {'tradição': (1, 2), 'caso': (3, 8), 'sistema': (9, 13), 'dogmática': (14, 15)}
# short names, as written on the chart
NAMES = {1: 'escolas medievais', 2: 'ordem das fontes', 3: 'o caso', 4: 'Concílio de Lima', 5: 'pequenos livros',
         6: 'Solórzano', 7: 'o costume', 8: 'o peso do caso', 9: 'a ideia de ordem', 10: 'a ordem na sociedade',
         11: 'o jurista faz a lei', 12: 'Boa Razão no Brasil', 13: 'Savigny e Thibaut', 14: 'cursos jurídicos',
         15: 'Cirne Lima'}


def lesson_rows(data):
    rows = {}
    for u in data['units']:
        for l in u['lessons']:
            if l.get('complementary'):
                continue
            n = int(l['label'].split()[-1])
            rows[n] = {'n': n, 'href': l['href'], 'title': l['title'], 'does': (l.get('reg') or {}).get('does', ''),
                       'min': front._minutes(SLUG, l['href']) or 40, 'live': front._lesson_page_exists(SLUG, l['href'])}
    assert sorted(rows) == list(range(1, 16)), sorted(rows)
    return rows


def aria(r):
    return f'Aula {r["n"]:02d}: {r["title"]}. {r["does"]}'


def hz(r, hit, cls='hz'):
    """The lesson's link (a link when its page exists; a plain focusable-free group while it is still being written;
    front.py would otherwise turn an <a> inside an svg into an html span and break the drawing)."""
    n = r['n']
    inner = f'<desc>Aula {n:02d} · {esc(r["title"])}</desc>{hit}'
    if r['live']:
        return f'<a class="{cls}" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}">{inner}</a>'
    return f'<g class="{cls} soon" data-n="{n:02d}" aria-label="{esc(aria(r))} (em breve)">{inner}</g>'


def does_block(rows, x, y, anchor='middle', size=16.5, gap=24):
    out = []
    for n, r in rows.items():
        out.append(f'<g class="does" data-n="{n:02d}" aria-hidden="true">'
                   + t(x, y, f'AULA {n:02d} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, anchor, 'var(--dif)', track=.06)
                   + t(x, y + gap, r['does'], size, SERIF, 400, anchor, 'var(--ink)', italic=True) + '</g>')
    return ''.join(out)


JS = ('<script>(function(){var f=document.getElementById("vias");if(!f)return;'
      'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
      'function z(e){var a=e.target.closest&&e.target.closest(".hz");return a?a.getAttribute("data-n"):"";}'
      'f.addEventListener("pointerover",function(e){on(z(e));});f.addEventListener("pointerleave",function(){on("");});'
      'f.addEventListener("focusin",function(e){on(z(e));});f.addEventListener("focusout",function(){on("");});})();</script>')

CSS_BASE = """
.vias-svg { display: block; width: 100%; height: auto; overflow: visible; }
.vias-fig { margin: 0; }
.vias-fig .hit { fill: transparent; stroke: transparent; }
.vias-fig .hz { cursor: pointer; }
.vias-fig .hz.soon { cursor: default; }
.vias-fig a.hz:focus { outline: none; }
.vias-fig a.hz:focus-visible .hit.dot { stroke: var(--dif); stroke-width: 1.5; }
.vias-fig .does, .vias-fig .idle { transition: opacity .18s ease; }
.vias-fig .does { opacity: 0; }
.vias-fig[data-on] .idle { opacity: 0; }
.vias-fig .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
@media (prefers-reduced-motion: reduce) { .vias-fig * { transition: none !important; } }
"""


# ── variant A: the compass card ────────────────────────────────────────────────────────────────
# bearing of each lesson on the card, in degrees counter-clockwise from east: eight crowd the caso side, then the turn
ANG = {1: 218, 2: 207, 3: 196, 4: 185, 5: 174, 6: 163, 7: 152, 8: 141,
       9: 118, 10: 97, 11: 76, 12: 55, 13: 34, 14: 14, 15: -4}
HX, HY, RL = 650, 324, 245          # hub, limb radius


def P(a, r):
    return HX + r * math.cos(math.radians(a)), HY - r * math.sin(math.radians(a))


def arc(a0, a1, r):
    (x0, y0), (x1, y1) = P(a0, r), P(a1, r)
    sweep = 1 if a1 < a0 else 0          # decreasing math angle = clockwise on screen
    large = 1 if abs(a1 - a0) > 180 else 0
    return f'M{num(x0)} {num(y0)}A{r} {r} 0 {large} {sweep} {num(x1)} {num(y1)}'


def build_desktop(rows):
    W, H = 1300, 650
    o = []
    # the chart under the card: the Atlantic, faint, clipped to the card's disc
    LON0, LON1, LAT0, LAT1, K = LAND['proj']
    s = 0.9
    tx, ty = HX - RL - (-72 - LON0) * K * s, HY - RL - 4
    o.append(f'<clipPath id="mj-disc"><circle cx="{HX}" cy="{HY}" r="{RL - 8}"/></clipPath>'
             f'<g clip-path="url(#mj-disc)" class="chart"><g transform="translate({num(tx)} {num(ty)}) scale({s})">'
             f'<path class="land" d="{LAND["d"]}"/><path class="coast" d="{LAND["d"]}"/></g></g>')
    # the limb: two arcs and its ticks, only where the lessons stand
    A0, A1 = 224, -10
    o.append(f'<path class="limb" d="{arc(A0, A1, RL)}"/><path class="limb thin" d="{arc(A0, A1, RL - 7)}"/>')
    ticks = []
    for a in range(A1 + 4, A0, 2):
        long_ = a % 10 == 0
        (x0, y0), (x1, y1) = P(a, RL + 1), P(a, RL + (11 if long_ else 5))
        ticks.append(f'M{num(x0)} {num(y0)}L{num(x1)} {num(y1)}')
    o.append(f'<path class="tick" d="{"".join(ticks)}"/>')
    # the stops, lettered along the limb
    def word(name, a_mid, size, track, span, r=RL + 24, lead=None):
        a_s, a_e = a_mid + span / 2, a_mid - span / 2
        pid = f'mj-{name}'
        return (f'<path id="{pid}" d="{arc(a_s, a_e, r)}" fill="none"/>'
                f'<text class="stop-word" style="font-family:{SANS};font-size:{size}px;font-weight:700;letter-spacing:{track}em;fill:var(--ink)">'
                f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{esc(name.upper())}</textPath></text>')
    o.append(word('caso', 177, 38, .22, 40))
    o.append(word('sistema', 76, 38, .3, 92))
    for name, (a, b) in STOPS.items():
        lo, hi = ANG[b] - 4, ANG[a] + 4          # bracket just outside the ticks
        o.append(f'<path class="brk" d="{arc(hi, lo, RL + 18)}"/>')
    # the two end stops are written flat
    x, y = P(212, RL + 30)
    o.append(t(x + 10, y + 14, 'TRADIÇÃO', 15, SANS, 700, 'end', 'var(--ink)', track=.2)
             + t(x + 10, y + 34, 'o direito comum, recebido', 15, SERIF, 400, 'end', 'var(--ink-2)', italic=True))
    x, y = P(0, RL + 34)
    o.append(t(x, y - 8, 'DOGMÁTICA', 15, SANS, 700, 'start', 'var(--ink)', track=.2)
             + t(x, y + 12, 'a ordem que o jurista pensa', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # the exam cut
    ac = (ANG[6] + ANG[7]) / 2
    (x0, y0), (x1, y1) = P(ac, 92), P(ac, RL + 52)
    o.append(f'<path class="cut" d="M{num(x0)} {num(y0)}L{num(x1)} {num(y1)}"/>')
    x, y = P(ac, RL + 56)
    o.append(t(x - 8, y - 12, 'P2 · aulas 07 a 15', 12, MONO, 600, 'end', 'var(--conc)')
             + t(x - 8, y + 8, 'P1 · aulas 01 a 06', 12, MONO, 600, 'end', 'var(--conc)'))
    # rays and names, then marks
    rays, names, marks, hits = [], [], [], []
    for n, a in ANG.items():
        r = rows[n]
        (x0, y0), (x1, y1) = P(a, 92), P(a, RL - 13)
        rays.append(f'<path class="ray" data-n="{n:02d}" d="M{num(x0)} {num(y0)}L{num(x1)} {num(y1)}"/>')
        left = a > 90
        if left:
            x, y = P(a, RL - 20)
            rot, anchor = -a + 180, 'start'
        else:
            x, y = P(a, 104)
            rot, anchor = -a, 'start'
        names.append(f'<g class="nm" data-n="{n:02d}" transform="translate({num(x)} {num(y)}) rotate({num(rot)})">'
                     + t(0, -5, NAMES[n], 14, SERIF, 400, anchor, 'var(--ink)', italic=True, cls='halo') + '</g>')
        mx, my = P(a, RL)
        marks.append(f'<g class="st" data-n="{n:02d}"><circle class="stop" cx="{num(mx)}" cy="{num(my)}" r="11.5"/>'
                     + t(mx, my + 3.8, f'{n:02d}', 10.5, MONO, 600, 'middle', 'var(--ink)', cls='sn') + '</g>')
        (hx0, hy0) = P(a, 100)
        hits.append(hz(r, f'<path class="hit" d="M{num(hx0)} {num(hy0)}L{num(mx)} {num(my)}" style="stroke-width:18"/>'
                          f'<circle class="hit dot" cx="{num(mx)}" cy="{num(my)}" r="15"/>'))
    o.append(''.join(rays) + ''.join(names) + ''.join(marks))
    # the hub: a small compass card with the needle on it
    o.append(f'<circle class="hub" cx="{HX}" cy="{HY}" r="86"/><circle class="hub thin" cx="{HX}" cy="{HY}" r="79"/>')
    pts = []
    for i in range(16):
        a = i * 22.5
        rr = 76 if i % 4 == 0 else 50 if i % 2 == 0 else 32
        pts.append(P(a, rr))
        pts.append(P(a + 11.25, 9))
    o.append('<path class="star" d="M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts) + 'Z"/>')
    o.append(f'<g class="needle"><path class="n-n" d="M{HX + 72} {HY}L{HX} {HY - 7}L{HX} {HY + 7}Z"/>'
             f'<path class="n-s" d="M{HX - 42} {HY}L{HX} {HY - 7}L{HX} {HY + 7}Z"/><circle class="pin" cx="{HX}" cy="{HY}" r="2.6"/></g>')
    # the one question, in the margin
    o.append(t(40, 70, 'A PERGUNTA DO CURSO', 12, SANS, 700, 'start', 'var(--dif)', track=.16)
             + t(40, 104, 'Onde o jurista procura', 24, SERIF, 400, 'start', 'var(--ink)', italic=True)
             + t(40, 134, 'o direito, e por que ali?', 24, SERIF, 400, 'start', 'var(--ink)', italic=True))
    idle = ('<g class="idle" aria-hidden="true">' + t(HX, H - 34, 'Passe o cursor em qualquer número: a agulha gira até a aula.', 16, SERIF, 400, 'middle', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg carta-mar" viewBox="0 0 {W} {H}" role="group" aria-label="Uma rosa dos ventos: a agulha vai do caso ao sistema; '
            f'as quinze aulas estão no limbo da rosa, na ordem do curso, agrupadas em quatro paradas: tradição, caso, sistema e dogmática.">'
            + ''.join(o) + idle + does_block(rows, HX, H - 34) + ''.join(hits) + '</svg>')


def build_phone(rows):
    """The same card recomposed upright: a bigger dial of numbers on the limb, no radial names (the register below
    has them), the four stops in a key under it."""
    W, H = 360, 540
    cx, cy, rl = 180, 196, 128

    def p(a, r):
        return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))

    def parc(a0, a1, r):
        (x0, y0), (x1, y1) = p(a0, r), p(a1, r)
        return f'M{num(x0)} {num(y0)}A{r} {r} 0 {1 if abs(a1 - a0) > 180 else 0} {1 if a1 < a0 else 0} {num(x1)} {num(y1)}'
    o = []
    LON0, LON1, LAT0, LAT1, K = LAND['proj']
    sc = 0.5
    tx, ty = cx - rl + 8 - (-72 - LON0) * K * sc, cy - rl - 2
    o.append(f'<clipPath id="mj-disc-m"><circle cx="{cx}" cy="{cy}" r="{rl - 8}"/></clipPath>'
             f'<g clip-path="url(#mj-disc-m)"><g transform="translate({num(tx)} {num(ty)}) scale({sc})"><path class="land" d="{LAND["d"]}"/><path class="coast" d="{LAND["d"]}"/></g></g>')
    A0, A1 = 224, -10
    o.append(f'<path class="limb" d="{parc(A0, A1, rl)}"/><path class="limb thin" d="{parc(A0, A1, rl - 6)}"/>')
    o.append('<path class="tick" d="' + ''.join(f'M{num(p(a, rl + 1)[0])} {num(p(a, rl + 1)[1])}L{num(p(a, rl + (9 if a % 10 == 0 else 4))[0])} {num(p(a, rl + (9 if a % 10 == 0 else 4))[1])}'
                                                for a in range(A1 + 4, A0, 2)) + '"/>')
    def word(name, a_mid, size, track, span, r):
        pid = f'mjm-{name}'
        return (f'<path id="{pid}" d="{parc(a_mid + span / 2, a_mid - span / 2, r)}" fill="none"/>'
                f'<text style="font-family:{SANS};font-size:{size}px;font-weight:700;letter-spacing:{track}em;fill:var(--ink)">'
                f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{name.upper()}</textPath></text>')
    o.append(word('caso', 178, 21, .22, 60, rl + 18) + word('sistema', 76, 21, .26, 100, rl + 18))
    for name, (a, b) in STOPS.items():
        o.append(f'<path class="brk" d="{parc(ANG[a] + 4, ANG[b] - 4, rl + 13)}"/>')
    ac = (ANG[6] + ANG[7]) / 2
    o.append(f'<path class="cut" d="M{num(p(ac, 48)[0])} {num(p(ac, 48)[1])}L{num(p(ac, rl + 8)[0])} {num(p(ac, rl + 8)[1])}"/>')
    rays, marks, hits = [], [], []
    for n, a in ANG.items():
        (x0, y0), (x1, y1) = p(a, 46), p(a, rl - 11)
        rays.append(f'<path class="ray" data-n="{n:02d}" d="M{num(x0)} {num(y0)}L{num(x1)} {num(y1)}"/>')
        mx, my = p(a, rl)
        marks.append(f'<g class="st" data-n="{n:02d}"><circle class="stop" cx="{num(mx)}" cy="{num(my)}" r="9.5"/>'
                     + t(mx, my + 3.4, f'{n:02d}', 9.5, MONO, 600, 'middle', 'var(--ink)', cls='sn') + '</g>')
        hits.append(hz(rows[n], f'<circle class="hit dot" cx="{num(mx)}" cy="{num(my)}" r="12.5"/>'))
    o.append(''.join(rays) + ''.join(marks))
    o.append(f'<circle class="hub" cx="{cx}" cy="{cy}" r="44"/><circle class="hub thin" cx="{cx}" cy="{cy}" r="40"/>')
    pts = []
    for i in range(16):
        a = i * 22.5
        rr = 40 if i % 4 == 0 else 27 if i % 2 == 0 else 18
        pts.append(p(a, rr))
        pts.append(p(a + 11.25, 5))
    o.append('<path class="star" d="M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts) + 'Z"/>')
    o.append(f'<g class="needle"><path class="n-n" d="M{cx + 38} {cy}L{cx} {cy - 5}L{cx} {cy + 5}Z"/>'
             f'<path class="n-s" d="M{cx - 22} {cy}L{cx} {cy - 5}L{cx} {cy + 5}Z"/><circle class="pin" cx="{cx}" cy="{cy}" r="2.2"/></g>')
    # the key: the four stops, one line each
    y = 352
    key = [('01–02', 'TRADIÇÃO', 'o direito comum, recebido'), ('03–08', 'CASO', 'o direito se acha no caso'),
           ('09–13', 'SISTEMA', 'a ideia de ordem cresce'), ('14–15', 'DOGMÁTICA', 'a ordem que o jurista pensa')]
    for rng, name, gl in key:
        o.append(f'<path class="rule" d="M20 {y - 22}H340"/>' + t(20, y, rng, 12, MONO, 500, 'start', 'var(--ink-2)')
                 + t(74, y, name, 13, SANS, 700, 'start', 'var(--ink)', track=.14) + t(74, y + 20, gl, 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
        y += 54
    o.append(f'<path class="rule" d="M20 {y - 22}H340"/>' + t(20, y, 'P1', 12, MONO, 600, 'start', 'var(--conc)') + t(74, y, 'aulas 01 a 06', 12, MONO, 600, 'start', 'var(--conc)')
             + t(20, y + 22, 'P2', 12, MONO, 600, 'start', 'var(--conc)') + t(74, y + 22, 'aulas 07 a 15', 12, MONO, 600, 'start', 'var(--conc)'))
    H = y + 44
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A rosa do curso: a agulha vai do caso ao sistema; as quinze aulas estão no limbo, em quatro paradas.">'
            + ''.join(o) + ''.join(hits) + '</svg>')


CSS_EXTRA = """
.vias-fig .land { fill: var(--paper-2); opacity: .7; }
.vias-fig .coast { fill: none; stroke: var(--ink-2); stroke-width: 1.2; opacity: .55; stroke-linejoin: round; }
.vias-fig .limb { fill: none; stroke: var(--ink); stroke-width: 1.3; }
.vias-fig .limb.thin { stroke-width: .7; }
.vias-fig .tick { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.vias-fig .brk { fill: none; stroke: var(--ink); stroke-width: 1; }
.vias-fig .cut { fill: none; stroke: var(--conc); stroke-width: 1.6; stroke-linecap: round; }
.vias-fig .ray { fill: none; stroke: var(--ink-2); stroke-width: .8; opacity: .6; transition: stroke .2s ease, opacity .2s ease; }
.vias-fig .hub { fill: var(--paper); stroke: var(--ink); stroke-width: 1.2; }
.vias-fig .hub.thin { fill: none; stroke-width: .6; stroke: var(--ink-2); }
.vias-fig .star { fill: none; stroke: var(--ink-2); stroke-width: .9; stroke-linejoin: round; }
.vias-fig .needle { transform-origin: 650px 324px; transform: rotate(-174deg); transition: transform .7s cubic-bezier(.3,.7,.2,1); }
.vias-fig .n-n { fill: var(--dif); stroke: var(--dif); stroke-width: 1; stroke-linejoin: round; }
.vias-fig .n-s { fill: var(--paper); stroke: var(--ink); stroke-width: 1; stroke-linejoin: round; }
.vias-fig .pin { fill: var(--paper); stroke: var(--ink); stroke-width: 1; }
.vias-fig .stop { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; transition: fill .15s ease, stroke .15s ease; }
.vias-fig .sn { transition: fill .15s ease; }
.vias-fig .nm text { transition: fill .15s ease; }
.vias-fig .rule { fill: none; stroke: var(--ink); stroke-width: .6; opacity: .5; }
.vias-fig.phone-fig .needle { transform-origin: 180px 196px; }
""" + ''.join(
    f'.vias-fig[data-on="{n:02d}"] .needle{{transform:rotate({-a}deg)}}\n'
    f'.vias-fig[data-on="{n:02d}"] .ray[data-n="{n:02d}"]{{stroke:var(--dif);stroke-width:2;opacity:1}}\n'
    f'.vias-fig[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop{{fill:var(--dif);stroke:var(--dif)}}\n'
    f'.vias-fig[data-on="{n:02d}"] .st[data-n="{n:02d}"] .sn{{fill:var(--paper)}}\n'
    f'.vias-fig[data-on="{n:02d}"] .nm[data-n="{n:02d}"] text{{fill:var(--dif);font-weight:600}}\n'
    f'.vias-fig[data-on="{n:02d}"] .does[data-n="{n:02d}"]{{opacity:1}}\n' for n, a in ANG.items())


def load_variant(name):
    path = HERE.parents[2] / '_front-variants' / f'variant_{name}.py'
    spec = importlib.util.spec_from_file_location(f'variant_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(variant=None):
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    v = load_variant(variant) if variant else sys.modules[__name__]
    desk = '<figure id="vias" class="vias-fig" aria-label="Mapa do curso">' + v.build_desktop(rows) + '</figure>' + JS
    phone = '<figure id="vias-m" class="vias-fig phone-fig" aria-label="Mapa do curso">' + v.build_phone(rows) + '</figure>' + JS.replace('"vias"', '"vias-m"')
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CSS_BASE + v.CSS_EXTRA, 'map': True}
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the drawing in {DATA.name}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
