#!/usr/bin/env python3
"""Home cards: one emblem per course, drawn for the card (400 x 180), not the front shrunk to fit.

Each emblem is the course's front scene redrawn at card size: few, large forms that fill the panel edge to edge and
a handful of words that make the course obvious at a glance (chairman 02/12: the scaled-down fronts were "tiny", "so
abstract", "cluttered"; the cards before the overhaul set the bar for using the space). Rewrites only the <svg> inside
each card and the <style data-home-emblems> block:  python3 tools/fronts/home_emblems.py
"""
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
HOME = R / 'index.html'
W, H = 400, 180


def n(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def txt(x, y, s, cls='', anchor='start'):
    c = f' class="{cls}"' if cls else ''
    return f'<text{c} x="{n(x)}" y="{n(y)}" text-anchor="{anchor}">{s}</text>'


def controle():
    o = ['<path class="ground" d="M0 150H400"/><path class="rock" d="' + ''.join(f'M{x} 154l8 12' for x in range(4, 400, 12)) + '"/>']
    # the temple
    X0, X1 = 128, 292
    o.append(f'<path class="solid" d="M{X0 - 14} 150h{X1 - X0 + 28}v-7h-{X1 - X0 + 28}zM{X0 - 8} 143h{X1 - X0 + 16}v-7h-{X1 - X0 + 16}z"/>')
    cols = [X0 + 10 + 18 * i for i in range(9)]
    o.append('<path class="col" d="' + ''.join(f'M{x - 4} 136V74M{x + 4} 136V74' for x in cols) + '"/>')
    o.append(f'<path class="solid" d="M{X0} 62h{X1 - X0}v12h-{X1 - X0}z"/><path class="ped" d="M{X0 - 10} 62L210 20L{X1 + 10} 62Z"/>')
    o.append(txt(210, 54, 'STF', 'k b', 'middle'))
    # the law walks straight in: concentrado
    o.append('<path class="doc" d="M26 88h20l6 6v28h-26z"/><path class="thin" d="M31 100h16M31 107h16M31 114h11"/>')
    o.append(f'<path class="ln bl" d="M58 106H{X0 - 4}"/><path class="tip bl" d="M{X0 - 11} 101l7 5l-7 5"/>')
    o.append(txt(20, 78, 'A LEI', 'k') + txt(18, 138, 'CONCENTRADO', 'k bl'))
    # one case climbs: difuso
    st = 'M394 150' + ''.join('h-13v-11' for _ in range(6))
    o.append(f'<path class="ln" d="{st}"/><path class="re" d="M316 84C308 80 304 78 {X1 + 10} 76"/>'
             '<circle class="dot" cx="394" cy="144" r="3.5"/>')
    o.append(txt(388, 172, 'DIFUSO', 'k', 'end'))
    o.append(txt(20, 172, 'A CONSTITUIÇÃO', 'k m'))
    return ''.join(o)


def delito():
    TOP, BOT = 30, 138
    L0, R0, L1, R1 = 30, 370, 166, 234
    xl = lambda y: L0 + (L1 - L0) * (y - TOP) / (BOT - TOP)
    xr = lambda y: R0 - (R0 - R1) * (y - TOP) / (BOT - TOP)
    o = ['<g class="grains">' + ''.join(f'<circle cx="{x}" cy="{y}" r="1.8"/>' for x, y in
         ((60, 14), (92, 22), (124, 10), (150, 20), (182, 8), (214, 18), (246, 9), (276, 22), (306, 12), (338, 20), (198, 24), (110, 6), (290, 4))) + '</g>']
    o.append(f'<path class="wall" d="M{L0} {TOP}L{L1} {BOT}L192 152V160M{R0} {TOP}L{R1} {BOT}L208 152V160"/><path class="rim" d="M{L0 - 8} {TOP}H{R0 + 8}"/>')
    screens = [(57, 'CONDUTA'), (84, 'TIPICIDADE'), (111, 'ILICITUDE'), (BOT, 'CULPABILIDADE')]
    prev = TOP
    for y, name in screens:
        a, b = xl(y), xr(y)
        o.append(f'<path class="screen" d="M{n(a)} {y}H{n(b)}"/><path class="mesh" d="' + ''.join(f'M{n(x)} {y}v4' for x in [a + 5 + 7 * i for i in range(int((b - a - 5) // 7))]) + '"/>')
        o.append(f'<path class="exit" d="M{n(b + 2)} {y - 1}q14 2 22 12"/>')
        o.append(txt(200, (prev + y) / 2 + 4, name, 'k bl hl', 'middle'))
        prev = y
    o.append('<circle class="crime" cx="200" cy="168" r="5"/>' + txt(212, 172, 'CRIME', 'k b bl'))
    return ''.join(o)


def contratos():
    TL, TR, TOP, LOW, DECK = 108, 292, 26, 100, 118
    cab = lambda x: TOP + (LOW - TOP) * (1 - ((x - 200) / (TR - 200)) ** 2)
    o = []
    for k, yy in enumerate((140, 152, 164)):
        o.append('<path class="wave" d="M' + 'L'.join(f'{x} {n(yy + 2 * math.sin(x / 9 + k))}' for x in range(50, 351, 4)) + '"/>')
    o.append('<path class="bank" d="M0 126H52L56 140L52 156L60 180H0Z"/><path class="bank" d="M400 126H348L344 140L348 156L340 180H400Z"/>')
    for x in (TL, TR):
        o.append(f'<path class="tower" d="M{x - 4} 172V{TOP - 4}M{x + 4} 172V{TOP - 4}M{x - 4} {TOP + 12}h8"/>')
    o.append(f'<path class="deck" d="M40 {DECK}H360"/>')
    o.append('<path class="hanger" d="' + ''.join(f'M{x} {n(cab(x))}V{DECK}' for x in range(TL + 12, TR, 12)) + '"/>')
    curve = 'M' + 'L'.join(f'{x} {n(cab(x))}' for x in range(TL, TR + 1, 4))
    o.append(f'<path class="cable" d="M30 126L{TL} {TOP}"/><path class="cable" d="{curve}"/><path class="cable" d="M{TR} {TOP}L370 126"/>')
    o.append(txt(TL - 10, 20, 'PROPOSTA', 'k bl', 'end') + txt(TR + 10, 20, 'ACEITAÇÃO', 'k'))
    o.append(txt(200, 136, 'o vínculo', 'g hl', 'middle'))
    return ''.join(o)


def latino():
    geo = json.loads((HERE / 'home_latam.json').read_text(encoding='utf-8'))
    VX, VY, VW, VH = 70, 95, 430, 505
    s = 176 / VH
    MX, MY = 200 - VW * s / 2, 2
    P = lambda x, y: (MX + (x - VX) * s, MY + (y - VY) * s)
    tr = f'transform="translate({n(MX)} {n(MY)}) scale({s:.4f}) translate({-VX} {-VY})"'
    o = [f'<g {tr}>']
    for k, cls in (('BRA', 'mix'), ('COL', 'dif'), ('BOL', 'dif'), ('URY', 'dif'), ('CRI', 'conc')):
        o.append(f'<path class="cty {cls}" d="{geo[k]}"/>')
    o.append(f'<path class="coast" d="{geo["coast"]}"/></g>')
    C = {'SJ': (104.6, 136.3), 'BOG': (201.5, 187.4), 'BSB': (454.8, 388.1), 'SUC': (286.8, 419.9), 'MVD': (374.5, 575.0)}
    Q = {k: P(*v) for k, v in C.items()}
    def arc(a, b, bend, cls):
        (x0, y0), (x1, y1) = Q[a], Q[b]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        return f'<path class="arc {cls}" d="M{n(x0)} {n(y0)}Q{n(mx - (y1 - y0) * bend)} {n(my + (x1 - x0) * bend)} {n(x1)} {n(y1)}"/>'
    o.append(arc('SJ', 'BSB', .16, 'conc') + arc('SJ', 'SUC', .12, 'conc') + arc('SJ', 'MVD', .1, 'conc') + arc('BOG', 'BSB', .2, 'dif'))
    for k, (x, y) in Q.items():
        o.append(f'<circle class="court" cx="{n(x)}" cy="{n(y)}" r="3.6"/>')
    lab = {'SJ': ('CORTE IDH', -8, -6, 'end'), 'BOG': ('BOGOTÁ', -8, -6, 'end'), 'BSB': ('STF', 10, 4, 'start'),
           'SUC': ('SUCRE', -8, 4, 'end'), 'MVD': ('MONTEVIDÉU', 10, 4, 'start')}
    for k, (s_, dx, dy, a) in lab.items():
        x, y = Q[k]
        o.append(txt(x + dx, y + dy, s_, 'k hl', a))
    o.append(txt(392, 20, 'quem respondeu', 'g', 'end') + txt(392, 36, 'a quem', 'g', 'end'))
    return ''.join(o)


def consti():
    CX, CY = 104, 92
    YEARS = [(14, '1824'), (24, '1891'), (34, '1934'), (44, '1937'), (54, '1946'), (64, '1967')]
    o = [f'<circle class="core" cx="{CX}" cy="{CY}" r="7"/>']
    for r, _ in YEARS:
        o.append(f'<circle class="ring" cx="{CX}" cy="{CY}" r="{r}"/>')
    o.append(f'<circle class="live-band" cx="{CX}" cy="{CY}" r="76"/><circle class="live" cx="{CX}" cy="{CY}" r="70"/><circle class="live" cx="{CX}" cy="{CY}" r="82"/>')
    for r, yr in YEARS:
        o.append(txt(CX, CY - r + 3.5, yr, 'yr hl', 'middle'))
    o.append(txt(CX, CY + 80, '1988', 'yr b bl hl', 'middle'))
    # rights grow out of the living layer: art. 5º, caput
    SX = CX + 82
    o.append(f'<path class="ln bl" d="M{SX} {CY}H246"/>')
    words = ['vida', 'liberdade', 'igualdade', 'segurança', 'propriedade']
    ys = [CY - 60 + 30 * i for i in range(5)]
    for w_, y in zip(words, ys):
        o.append(f'<path class="ray" d="M246 {CY}C276 {CY} 286 {y} 312 {y}"/><circle class="tipd" cx="312" cy="{y}" r="2.4"/>' + txt(320, y + 4, w_, 'g'))
    o.append(txt(SX + 6, CY - 8, 'DIREITOS', 'k bl') + txt(SX + 6, CY + 16, 'art. 5º', 'g'))
    return ''.join(o)


def processo():
    L, Rr, T, B = 70, 330, 8, 172
    o = [f'<path class="wall" d="M{L} {T}H{Rr}V96M{Rr} 116V{B}H218M182 {B}H{L}V116M{L} 96V{T}"/>']
    o.append(f'<path class="dais" d="M130 {T}V44H270V{T}"/><path class="solid-p" d="M160 22h80v14h-80z"/>' + txt(200, 33, 'JUIZ', 'k b', 'middle'))
    o.append('<circle class="evid" cx="200" cy="82" r="24"/><path class="scale" d="M200 66V94M188 96h24M186 70h28M186 70l-6 11h12zM214 70l-6 11h12z"/>')
    o.append(txt(240, 86, 'PROVA', 'k bl'))
    o.append(f'<path class="bar" d="M{L} 120H186M214 120H{Rr}"/><circle class="san" cx="200" cy="120" r="8"/>')
    o.append(txt(214, 116, 'SANEAMENTO', 'k m'))
    o.append('<path class="solid-p" d="M92 136h70v16h-70zM238 136h70v16h-70z"/>' + txt(127, 148, 'AUTORA', 'k', 'middle') + txt(273, 148, 'RÉ', 'k', 'middle'))
    o.append(f'<path class="enter" d="M20 106H{L + 10}M380 106H{Rr - 10}"/>' + txt(14, 98, 'terceiros', 'g') + txt(386, 98, 'terceiros', 'g', 'end'))
    o.append('<path class="short" d="M200 172V132"/>')
    return ''.join(o)


def metodologia():
    geo = json.loads((HERE / 'home_atlantic.json').read_text(encoding='utf-8'))
    LON0, LON1, LAT0, LAT1, K = geo['proj']
    P = lambda lon, lat: ((lon - LON0) * K, (LAT1 - lat) * K - 2)
    o = ['<path class="rhumb" d="' + ''.join(f'M240 140L{n(240 + 500 * math.cos(math.radians(a)))} {n(140 + 500 * math.sin(math.radians(a)))}' for a in range(0, 360, 15)) + '"/>']
    o.append(f'<path class="land" d="{geo["d"]}" transform="translate(0 -2)"/>')
    pl = {'BOLONHA': (11.34, 44.49), 'COIMBRA': (-8.43, 40.2), 'SEVILHA': (-5.98, 37.39), 'MÉXICO': (-99.13, 19.43),
          'LIMA': (-77.04, -12.05), 'OLINDA': (-34.85, -8.0), 'SÃO PAULO': (-46.63, -23.55)}
    Q = {k: P(*v) for k, v in pl.items()}
    def arc(a, b, bend, cls='trad'):
        (x0, y0), (x1, y1) = Q[a], Q[b]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        return f'<path class="{cls}" d="M{n(x0)} {n(y0)}Q{n(mx - (y1 - y0) * bend)} {n(my + (x1 - x0) * bend)} {n(x1)} {n(y1)}"/>'
    o.append(arc('BOLONHA', 'COIMBRA', -.3, 'trad solid') + arc('SEVILHA', 'MÉXICO', .16) + arc('SEVILHA', 'LIMA', .24) + arc('COIMBRA', 'OLINDA', .14) + arc('OLINDA', 'SÃO PAULO', .3))
    for k, (x, y) in Q.items():
        o.append(f'<circle class="city" cx="{n(x)}" cy="{n(y)}" r="2.6"/>')
    for k, dx, dy, a in (('BOLONHA', 6, 12, 'start'), ('MÉXICO', -4, 13, 'middle'), ('LIMA', -7, 4, 'end'), ('SÃO PAULO', 7, 10, 'start')):
        x, y = Q[k]
        o.append(txt(x + dx, y + dy, k, 'k hl', a))
    o.append('<circle class="rose" cx="240" cy="140" r="11"/><path class="rose" d="M240 126l3 11l-3 3l-3 -3zM240 154l3 -11l-3 -3l-3 3z"/>')
    return ''.join(o)


EMBLEMS = {'controle-de-constitucionalidade': controle, 'teoria-do-delito': delito, 'teoria-geral-dos-contratos': contratos,
           'direito-latino-americano': latino, 'direito-constitucional-i': consti, 'processo-civil-i': processo,
           'metodologia-juridica': metodologia}

CSS = """<style data-home-emblems>
.prancha svg.emb{display:block;width:100%;height:auto;border-bottom:1.5px solid var(--ink)}
.emb text{font-family:var(--mono);font-size:10px;letter-spacing:.1em;fill:var(--ink)}
.emb text.b{font-weight:700}.emb text.bl{fill:var(--dif)}.emb text.m{fill:var(--ink-2)}
.emb text.g{font-family:var(--serif);font-style:italic;font-size:13px;letter-spacing:0;fill:var(--ink-2)}
.emb text.yr{font-size:8.5px;letter-spacing:.04em;fill:var(--ink-2)}.emb text.yr.b{font-size:11px;fill:var(--dif)}
.emb .hl{paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round}
.emb path,.emb circle{fill:none;stroke:var(--ink);stroke-width:1.4;stroke-linejoin:round;stroke-linecap:round}
.emb .ln{stroke-width:2}.emb .bl{stroke:var(--dif)}.emb .thin{stroke:var(--ink-2);stroke-width:1}
.emb .ground{stroke-width:2}.emb .rock{stroke:var(--ink-2);stroke-width:.7;opacity:.6}
.emb .solid,.emb .solid-p,.emb .doc,.emb .ped{fill:var(--paper);stroke-width:1.5}.emb .ped{stroke-width:2}
.emb .col{stroke:var(--dif);stroke-width:1.3}.emb .tip{stroke-width:2}.emb .re{stroke:var(--conc);stroke-dasharray:3 3}
.emb .dot,.emb .crime,.emb .city{fill:var(--ink);stroke:none}.emb .crime{fill:var(--dif)}
.emb .grains circle{fill:var(--ink-2);stroke:none}.emb .wall{stroke-width:2.2}.emb .rim{stroke-width:2.8}
.emb .screen{stroke-width:1.3}.emb .mesh{stroke:var(--ink-2);stroke-width:.8}.emb .exit{stroke:var(--conc);stroke-dasharray:2 3}
.emb .wave{stroke:var(--dif);stroke-width:.9;opacity:.5}.emb .bank{fill:var(--paper-2);stroke-width:1.5}
.emb .tower{stroke-width:2}.emb .deck{stroke-width:3}.emb .hanger{stroke:var(--dif);stroke-width:.8;opacity:.75}
.emb .cable{stroke:var(--dif);stroke-width:2.2}
.emb .cty{stroke-width:.8;vector-effect:non-scaling-stroke}.emb .cty.mix{fill:var(--mix-wash);stroke:var(--mix)}
.emb .cty.dif{fill:var(--dif-wash);stroke:var(--dif)}.emb .cty.conc{fill:var(--conc-wash);stroke:var(--conc)}
.emb .coast{stroke:var(--ink-2);stroke-width:.9;vector-effect:non-scaling-stroke}
.emb .arc{stroke-width:2}.emb .arc.conc{stroke:var(--conc)}.emb .arc.dif{stroke:var(--dif)}
.emb .court{fill:var(--paper);stroke:var(--ink);stroke-width:1.8}
.emb .core{fill:var(--paper-2);stroke:var(--ink-2);stroke-width:1}.emb .ring{stroke:var(--ink-2);stroke-width:.9;opacity:.8}
.emb .live-band{stroke:var(--dif-wash);stroke-width:12}.emb .live{stroke:var(--dif);stroke-width:1.4}
.emb .ray{stroke:var(--dif);stroke-width:1.3}.emb .tipd{fill:var(--dif);stroke:none}
.emb .dais{fill:var(--paper-2);stroke-width:1.2}.emb .evid{fill:var(--dif-wash);stroke:var(--dif);stroke-dasharray:3 3}
.emb .scale{stroke:var(--dif);stroke-width:1.5}.emb .bar{stroke-width:2}.emb .san{fill:var(--dif-wash);stroke:var(--dif);stroke-width:1.6}
.emb .enter,.emb .short{stroke:var(--ink-2);stroke-dasharray:2 4}
.emb .rhumb{stroke:var(--ink-2);stroke-width:.5;opacity:.35}.emb .land{fill:var(--paper-2);stroke:var(--ink-2);stroke-width:.8}
.emb .trad{stroke:var(--dif);stroke-width:1.8;stroke-dasharray:5 4}.emb .trad.solid{stroke-dasharray:none}
.emb .rose{fill:var(--paper);stroke:var(--ink);stroke-width:1.1}
</style>"""


def main():
    home = HOME.read_text(encoding='utf-8')
    for slug, fn in EMBLEMS.items():
        art = f'<svg class="fig emb" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">{fn()}</svg>'
        card = re.compile(r'(<a class="prancha" href="courses/' + re.escape(slug) + r'/">\s*)<svg\b.*?</svg>', re.S)
        home, k = card.subn(lambda m: m.group(1) + art, home, count=1)
        print(('emblem ' if k else 'MISSING ') + slug)
    home = re.sub(r'<style data-home-(?:thumbs|emblems)>.*?</style>\n?', '', home, flags=re.S)
    home = home.replace('</head>', CSS + '\n</head>', 1)
    HOME.write_text(home, encoding='utf-8')


if __name__ == '__main__':
    main()
