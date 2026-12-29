#!/usr/bin/env python3
"""Direito Latino-americano front: a map in Metodologia's hand.

Each number is a lesson, placed where its content is about. An arc exists only where a court
answered another or an idea travelled; arrowheads give the direction; dashed = consultive.
Colour = theme. The tabs filter; pointing at a lesson fills the reading panel.
usage: latino_front.py   (rewrites "drawing" in data/direito-latino-americano.json; then run front.py)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data' / 'direito-latino-americano.json'
LAND = HERE / 'atlantic_land.json'

SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'
# theme: (tab label, colour class)
THEMES = {
    '1': ('Constituições e cortes', 't1'),
    '2': ('Justiça de transição', 't2'),
    '3': ('Democracia e reeleição', 't3'),
    '4': ('Direitos sociais', 't4'),
}
# n: theme, map label, place, cases, years, what the map shows
L = {
    1: ('1', 'Haiti · constituições', 'Haiti · Cádiz · Lima', 'Constituições e Cádiz', '1801 · 1805 · 1812 · 1823',
        'O Haiti escreve as suas constituições; a de Cádiz deixa marca na peruana de 1823.'),
    2: ('1', 'Cinco cortes', 'Buenos Aires · Brasília · Santiago · Bogotá · Caracas', 'Cortes e autonomia', '1990–2015',
        'Comparação de cortes superiores de cinco países: aqui nenhuma responde à outra.'),
    3: ('2', 'Anistia', 'San José → Brasília', 'ADPF 153 · Gomes Lund', '2010',
        'A Corte IDH disse que o STF manteve a anistia sem considerar as obrigações internacionais do Brasil.'),
    4: ('2', 'Transição e JEP', 'Bogotá · Corte Constitucional', 'C-579/13 · C-694/15', '2013 · 2015',
        'Seleção e priorização de casos, julgadas em Bogotá.'),
    5: ('3', 'Montevidéu · Suprema Corte', 'San José ↔ Montevidéu', 'Gelman vs. Uruguai', '2011 · 2013',
        'San José condena; a Suprema Corte uruguaia barra parte da lei de cumprimento; San José replica na supervisão.'),
    6: ('3', 'Sucre · Tribunal Plurinacional', 'San José → Sucre', 'SCP 0084/2017 · OC-28/21', '2017 · 2021',
        'A opinião consultiva não anula a sentença boliviana, mas lê o mesmo art. 23 em sentido oposto.'),
    7: ('4', 'Cárceres e ECI', 'Bogotá → Brasília', 'T-153/98 · ADPF 347', '1998–2023',
        'O estado de coisas inconstitucional nasce na Corte colombiana e é recebido pelo STF.'),
    8: ('4', 'T-025, deslocados', 'Bogotá · Corte Constitucional', 'T-025/2004', '2004',
        'Ordens, monitoramento e participação no caso das pessoas deslocadas.'),
    9: ('4', 'Saúde no SUS', 'Brasília · STF', 'STA 175 · Temas 6 e 1234', '2010 em diante',
        'Pedidos de medicamentos ao SUS e os parâmetros fixados pelo STF.'),
}
REST = {
    'all': ('Nove aulas no mapa', 'Onde cada debate foi decidido',
            'A seta vai de quem decidiu ou formulou para quem recebeu ou respondeu. A cor indica o tema.'),
    '1': ('Aulas 01 e 02', 'Quem escreve a constituição, quem a guarda',
          'Do Haiti e de Cádiz às cortes superiores de cinco países.'),
    '2': ('Aulas 03 e 04', 'Anistia, seleção e dever de investigar',
          'O Brasil recebe resposta de San José; a Colômbia julga o seu desenho em Bogotá.'),
    '3': ('Aulas 05 e 06', 'Até onde decide a maioria',
          'Anistia confirmada no voto, no Uruguai; reeleição recusada no voto, na Bolívia. A linha tracejada é opinião consultiva.'),
    '4': ('Aulas 07, 08 e 09', 'Ordens para problemas estruturais',
          'Uma ideia sai de Bogotá e chega a Brasília; saúde e deslocados pedem ordens ao longo do tempo.'),
}


def t(x, y, s, size=13.5, font=SERIF, anchor='start', fill='var(--ink)', italic=True, weight=400, cls='halo'):
    st = 'italic' if italic else 'normal'
    return (f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}" '
            f'style="font:{st} {weight} {size}px {font};fill:{fill}">{s}</text>')


def lands(tx, ty, sc):
    """Atlantic land in the new projection; tinted only for the countries the course visits."""
    d = json.loads(LAND.read_text(encoding='utf-8'))['d']
    key = {1, 8, 16, 37, 56, 59, 60, 70, 74, 79, 0}   # URY ESP PER HTI CRI COL CHL BRA BOL ARG VEN
    subs = [s for s in re.split(r'(?=M)', d) if s]
    base = ''.join(s for i, s in enumerate(subs) if i not in key)
    lit = ''.join(s for i, s in enumerate(subs) if i in key)
    return (f'<g transform="translate({tx:g} {ty:g}) scale({sc:.5f})">'
            f'<path class="coast" vector-effect="non-scaling-stroke" d="{base}"/>'
            f'<path class="coast lit" vector-effect="non-scaling-stroke" d="{lit}"/></g>')


def fade(name, x, y, w, h, fx, fy):
    """Mask that lets the coastlines dissolve into the page instead of ending on a straight cut."""
    def grad(i, x2, y2, a):
        return (f'<linearGradient id="{name}-{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
                f'<stop offset="0" stop-color="#000"/><stop offset="{a:.3f}" stop-color="#000" stop-opacity="0"/>'
                f'<stop offset="{1 - a:.3f}" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/>'
                '</linearGradient>')
    box = f'x="{x}" y="{y}" width="{w}" height="{h}"'
    return ('<defs>' + grad('h', 1, 0, fx / w) + grad('v', 0, 1, fy / h)
            + f'<mask id="{name}" maskUnits="userSpaceOnUse" {box}><rect {box} fill="#fff"/>'
            f'<rect {box} fill="url(#{name}-h)"/><rect {box} fill="url(#{name}-v)"/></mask></defs>')


def num(x, y, n, r=13):
    cls = THEMES[L[n][0]][1]
    return (f'<circle class="stop {cls}" cx="{x}" cy="{y}" r="{r}"/>'
            + t(x, y + 4.3, f'{n:02d}', 12, MONO, 'middle', italic=False, weight=700, cls='sn'))


def lesson(n, href, inner, title):
    era = L[n][0]
    return (f'<a class="hz" href="{href}" data-n="{n:02d}" aria-label="Aula {n:02d}: {title}">'
            f'<g class="era-g" data-era="{era}"><g class="st" data-n="{n:02d}">{inner}</g></g></a>')


def arc(n, d, both=False, dash=False, pre='d'):
    era, cls = L[n][0], THEMES[L[n][0]][1]
    ends = f' marker-end="url(#{pre}-{cls})"' + (f' marker-start="url(#{pre}-{cls})"' if both else '')
    return (f'<g class="era-g" data-era="{era}"><g class="st" data-n="{n:02d}">'
            f'<path class="arc {cls}{" dash" if dash else ""}" d="{d}"{ends}/></g></g>')


def defs(pre):
    return '<defs>' + ''.join(
        f'<marker id="{pre}-{c}" viewBox="0 0 8 8" refX="6.4" refY="4" markerWidth="9" markerHeight="9" '
        f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="head {c}" d="M1 1.2L7 4L1 6.8"/></marker>'
        for c in ('t1', 't2', 't3', 't4')) + '</defs>'


def dot(x, y, r=3.2):
    return f'<circle class="city" cx="{x}" cy="{y}" r="{r}"/>'


def leader(d):
    return f'<path class="lead" d="{d}"/>'


def hit(x, y, w, h=28):
    return f'<rect class="hit" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'


def desktop(rows):
    o = ['<svg class="met-atlas lat-atlas" viewBox="0 -8 720 462" role="group" '
         'aria-label="Mapa do curso: onde cada aula se passa">', defs('d')]
    # atlantic coords bx=(lon+108)*6.8 -> x=(lon+113)*5.7, y=(40-lat)*5.7
    o.append(fade('lat-mask', 0, -8, 720, 462, 70, 44))
    o.append('<g mask="url(#lat-mask)">' + lands(28.5, -45.6, 5.7 / 6.8) + '</g>')
    for lat, name in ((23.44, 'Trópico de Câncer'), (0, 'Equador'), (-23.44, 'Trópico de Capricórnio')):
        y = round((40 - lat) * 5.7, 1)
        o.append(f'<path class="par" d="M0 {y}H720"/>')
        o.append(t(718, y - 5, name, 12, anchor='end', fill='var(--muted)'))

    o.append(arc(1, 'M601 22 C480 95 330 235 209 293'))
    o.append(arc(3, 'M169 171 Q322 178 367 312'))
    o.append(arc(7, 'M227 203 Q300 250 365 315'))
    o.append(arc(6, 'M166 177 Q214 268 268 332', dash=True))
    o.append(arc(5, 'M159 176 C30 240 125 405 318 428', both=True))

    # leaders from each city heading to its dot
    o.append(leader('M386 189Q300 176 227 199') + leader('M455 268Q410 280 376 314'))
    o.append(dot(165, 172, 4) + t(153, 169, 'San José · Corte IDH', 13.5, SANS, 'end', italic=False, weight=700))
    o.append(dot(222, 201, 4) + t(393, 193, 'Bogotá · Corte Constitucional', 13.5, SANS, 'start', italic=False, weight=700))
    o.append(dot(371, 318, 4) + t(457, 272, 'Brasília · STF', 13.5, SANS, italic=False, weight=700))

    href = lambda n: rows[n - 1]['href']
    title = lambda n: rows[n - 1]['title']

    def put(n, inner):
        o.append(lesson(n, href(n), inner, title(n)))

    put(1, hit(274, 57, 176, 30) + leader('M279 77L236 116') + dot(232, 120) + num(290, 72, 1)
        + t(309, 76.5, L[1][1]) + dot(608, 20) + t(597, 18, 'Cádiz · Cortes, 1812', anchor='end')
        + dot(205, 296) + t(196, 300, 'Lima · 1823', anchor='end'))
    rings = ''.join(f'<circle class="ring" cx="{x}" cy="{y}" r="7"/>'
                    for x, y in ((311, 425), (371, 318), (241, 418), (222, 201), (263, 168)))
    put(2, hit(-4, 395, 172) + rings + leader('M183 409L237 418') + dot(241, 418) + num(170, 408, 2)
        + t(150, 412.5, 'Santiago · cinco cortes', anchor='end'))
    put(4, hit(392, 202, 150, 29) + num(406, 217, 4) + t(426, 221.5, L[4][1]))
    put(8, hit(392, 233, 160, 29) + num(406, 248, 8) + t(426, 252.5, L[8][1]))
    put(3, hit(456, 281, 130, 30) + num(470, 296, 3) + t(490, 300.5, L[3][1]))
    put(7, hit(456, 313, 150, 30) + num(470, 328, 7) + t(490, 332.5, L[7][1]))
    put(9, hit(456, 345, 140, 30) + num(470, 360, 9) + t(490, 364.5, L[9][1]))
    put(5, hit(378, 413, 215, 30) + leader('M379 429L329 427') + dot(324, 427) + num(392, 429, 5) + t(411, 433.5, L[5][1]))
    put(6, hit(426, 382, 240) + leader('M278 338L427 393') + dot(272, 336) + num(440, 397, 6) + t(459, 401.5, L[6][1]))
    o.append('</svg>')
    return ''.join(o)


def panel(rows):
    o = ['<div class="met-read" aria-live="polite">']
    for k, (kk, q, s) in REST.items():
        o.append(f'<div class="met-rd" data-rest="{k}"><p class="rd-k">{kk}</p><p class="rd-q">{q}</p>'
                 f'<p class="rd-s">{s}</p></div>')
    for n, (era, _, place, cases, years, shows) in L.items():
        r = rows[n - 1]
        o.append(f'<div class="met-rd {THEMES[era][1]}" data-n="{n:02d}"><span class="rd-n">{n:02d}</span>'
                 f'<p class="rd-k">{place}</p><p class="rd-cases">{cases}</p><p class="rd-yr">{years}</p>'
                 f'<p class="rd-s">{shows}</p><p class="rd-does">{r["reg"]["does"]}</p></div>')
    o.append('</div>')
    return ''.join(o)


def phone(rows):
    # px=(lon+90)*4.2, py=(39-lat)*4.2+6
    map_h = 338
    o = [defs('p'), fade('lat-pmask', 0, 0, 360, map_h, 34, 26),
         '<g mask="url(#lat-pmask)">' + lands(-18 * 4.2, 6 - 9 * 4.2, 4.2 / 6.8) + '</g>',
         leader('M158 108Q110 112 70 147'), leader('M63 311H77'), dot(81, 311)]
    o.append(arc(1, 'M345 19 C270 70 160 175 60 217', pre='p'))
    o.append(arc(3, 'M28 128 Q140 135 174 231', pre='p'))
    o.append(arc(7, 'M71 152 Q125 180 172 233', pre='p'))
    o.append(arc(6, 'M27 132 Q55 205 101 246', dash=True, pre='p'))
    o.append(arc(5, 'M22 131 C-6 215 55 300 137 311', both=True, pre='p'))
    for x, y in ((25, 128), (67, 150), (177, 236), (104, 249), (142, 311), (74, 90), (351, 17), (55, 220)):
        o.append(dot(x, y, 3.2))
    for x, y, s, a in ((8, 114, 'San José', 'start'), (74, 145, 'Bogotá', 'start'), (188, 231, 'Brasília', 'start'),
                       (109, 263, 'Sucre', 'start'), (149, 316, 'Montevidéu', 'start'), (68, 84, 'Haiti', 'end'),
                       (343, 36, 'Cádiz', 'end'), (48, 224, 'Lima', 'end')):
        o.append(t(x, y, s, 13, anchor=a))
    nums = {1: (96, 70), 4: (172, 106), 8: (200, 106), 3: (212, 255), 7: (240, 255), 9: (268, 255),
            6: (76, 262), 5: (234, 311), 2: (50, 311)}
    for n, (x, y) in nums.items():
        o.append(lesson(n, rows[n - 1]['href'], num(x, y, n, 12), rows[n - 1]['title']))
    y = map_h + 14
    for k, (name, cls) in THEMES.items():
        o.append(f'<path class="arc {cls}" d="M2 {y + 9}H26"/>')
        o.append(t(34, y + 14, name, 14, SANS, italic=False, weight=700))
        y += 26
        for n in (n for n in L if L[n][0] == k):
            r = rows[n - 1]
            place = L[n][2]
            if n == 2:
                place = 'Cinco capitais'
            o.append(lesson(n, r['href'], hit(0, y, 360, 48) + num(15, y + 24, n, 12)
                            + t(36, y + 20, r['title'], 14.5, italic=False, cls='')
                            + t(36, y + 39, f'{place} · {L[n][3]}', 12.5, SANS, fill='var(--ink-2)', italic=False, cls=''),
                            r['title']))
            y += 52
        y += 10
    return (f'<svg class="met-atlas lat-atlas" viewBox="0 0 360 {y}" role="group" '
            'aria-label="Mapa e lista das aulas">' + ''.join(o) + '</svg>')


CSS = """
header.front-title, .front-main > section, .endnote { width: min(100%, 1680px); padding-inline: clamp(16px, 4vw, 64px); }
header.front-title { padding-block: clamp(20px, 3.2vh, 36px) 0; }
header.front-title h1 { max-width: none; font-size: clamp(34px, 4.4vw, 82px); margin-block: 8px 6px; }
header.front-title .front-deck { max-width: 80ch; font-size: clamp(17px, 1.3vw, 23px); }
.front-drawing { padding-top: 6px; padding-bottom: 12px; }
.era-bar { display: flex; flex-wrap: wrap; gap: 8px 22px; align-items: baseline; margin: 6px 0 10px; padding: 10px 0 12px;
  border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); }
.era-bar button { all: unset; cursor: pointer; font: 500 13px/1.4 var(--sans); color: var(--ink-2); padding: 4px 0;
  border-bottom: 2px solid transparent; }
.era-bar button:hover { color: var(--ink); }
.era-bar button:focus-visible { outline: 2px solid var(--dif); outline-offset: 3px; }
.era-bar button[aria-selected="true"] { font-weight: 700; }
.met-stage { display: grid; grid-template-columns: minmax(0, 1.85fr) minmax(260px, 1fr); gap: clamp(24px, 3.5vw, 56px); align-items: center; }
.met-atlas { display: block; width: 100%; height: auto; overflow: visible; }
.met-atlas a.hz { cursor: pointer; outline: none; }
.met-atlas .hit { fill: transparent; stroke: none; }
.met-atlas a.hz:focus-visible .hit { stroke: var(--dif); stroke-width: 1.5; }
.met-atlas .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4.5px; stroke-linejoin: round; }
.met-atlas .stop { fill: var(--paper); stroke-width: 1.5; }
.met-atlas .era-g, .met-atlas .st { transition: opacity .2s ease; }
.met-stage[data-era="1"] .era-g:not([data-era="1"]), .met-stage[data-era="2"] .era-g:not([data-era="2"]),
.met-stage[data-era="3"] .era-g:not([data-era="3"]) { opacity: .16; }
.met-stage[data-on] .st[data-n] { opacity: .26; }
.met-read { position: relative; border-left: 1.5px solid var(--ink); padding: 6px 0 6px clamp(20px, 2.4vw, 34px); }
.met-rd { position: absolute; inset: 6px 0 auto clamp(20px, 2.4vw, 34px); opacity: 0; transition: opacity .18s ease; pointer-events: none; }
.met-stage[data-era="all"] .met-rd[data-rest="all"], .met-stage[data-era="1"] .met-rd[data-rest="1"],
.met-stage[data-era="2"] .met-rd[data-rest="2"], .met-stage[data-era="3"] .met-rd[data-rest="3"] { position: static; opacity: 1; }
.rd-k { font: 12px var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-2); margin: 0 0 12px; }
.rd-q { font: 500 clamp(22px, 2.1vw, 30px)/1.22 var(--serif); color: var(--ink); margin: 0 0 14px; max-width: 24ch; }
.rd-s { font: 16px/1.55 var(--serif); color: var(--ink-2); margin: 0 0 18px; max-width: 38ch; }
.rd-n { font: 700 14px var(--mono); border: 1.6px solid currentColor; margin-bottom: 12px; }
.rd-cases { font: 700 clamp(19px, 1.7vw, 24px)/1.2 var(--sans); color: var(--ink); margin: 0 0 6px; }
.rd-yr { font: 13.5px var(--mono); color: var(--muted); margin: 0 0 12px; }
.rd-does { font: italic 17px/1.45 var(--serif); color: var(--ink); margin: 0; max-width: 34ch; }
@media (prefers-reduced-motion: reduce) { .met-rd, .met-atlas .era-g, .met-atlas .st { transition: none !important; } }
@media (max-width: 960px) and (orientation: portrait) { .met-stage { grid-template-columns: 1fr; } .met-read { display: none; } }
.lat-own { --pur: color-mix(in srgb, var(--dif) 50%, var(--conc)); border: 0; box-shadow: none; }
.lat-atlas .coast { fill: none; stroke: var(--ink-2); stroke-width: .7; stroke-linejoin: round; opacity: .6; }
.lat-atlas .coast.lit { fill: var(--paper-2); fill-opacity: .9; opacity: .85; }
.lat-atlas .par { fill: none; stroke: var(--grid-major); stroke-width: .7; stroke-dasharray: 2 5; }
.lat-atlas .arc { fill: none; stroke-width: 1.7; stroke-linecap: round; }
.lat-atlas .arc.dash { stroke-dasharray: 5 5; }
.lat-atlas .head { fill: none; stroke-width: 1.4; stroke-linejoin: round; }
.lat-atlas .t1:is(.arc, .head, .stop) { stroke: var(--ink); }
.lat-atlas .t2:is(.arc, .head, .stop) { stroke: var(--conc); }
.lat-atlas .t3:is(.arc, .head, .stop) { stroke: var(--pur); }
.lat-atlas .t4:is(.arc, .head, .stop) { stroke: var(--dif); }
.lat-atlas .city { fill: var(--ink); }
.lat-atlas .ring { fill: none; stroke: var(--ink); stroke-width: 1.2; opacity: 0; transition: opacity .2s ease; }
.lat-own .met-stage[data-era="1"] .ring, .lat-own .met-stage[data-on="02"] .ring { opacity: .8; }
.lat-own .era-bar button:not([data-pick="all"])::before { content: ""; display: inline-block; width: 16px; height: 2px; margin: 0 7px 0 0; vertical-align: middle; background: var(--ink); }
.lat-own .era-bar button[data-pick="2"]::before { background: var(--conc); }
.lat-own .era-bar button[data-pick="3"]::before { background: var(--pur); }
.lat-own .era-bar button[data-pick="4"]::before { background: var(--dif); }
.lat-atlas .lead { fill: none; stroke: var(--ink-2); stroke-width: .8; opacity: .7; }
.lat-atlas .sn { fill: var(--ink); }
.lat-own .era-bar button[data-pick][aria-selected="true"] { color: var(--ink); border-bottom-color: var(--ink); }
.lat-own .era-bar button[data-pick="2"][aria-selected="true"] { color: var(--conc); border-bottom-color: var(--conc); }
.lat-own .era-bar button[data-pick="3"][aria-selected="true"] { color: var(--pur); border-bottom-color: var(--pur); }
.lat-own .era-bar button[data-pick="4"][aria-selected="true"] { color: var(--dif); border-bottom-color: var(--dif); }
.lat-own .met-stage[data-era="4"] .era-g:not([data-era="4"]) { opacity: .16; }
.lat-own .met-stage[data-era="4"] .met-rd[data-rest="4"] { position: static; opacity: 1; }
.lat-own .met-stage[data-on] .met-rd[data-rest] { position: absolute; opacity: 0; }
.lat-own .met-stage[data-on] .met-rd[data-n] { position: absolute; }
.lat-own .met-read { min-height: 320px; }
.lat-own .met-rd.t1 .rd-n { color: var(--ink); } .lat-own .met-rd.t2 .rd-n { color: var(--conc); }
.lat-own .met-rd.t3 .rd-n { color: var(--pur); } .lat-own .met-rd.t4 .rd-n { color: var(--dif); }
.lat-own .met-rd .rd-n { border-radius: 50%; width: 32px; height: 32px; padding: 0; display: grid; place-items: center; }
.lat-own .met-rd .rd-s { margin-bottom: 12px; }
""" + ''.join(
    f'.lat-own .met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop.{THEMES[v[0]][1]}'
    f'{{fill:{c};stroke:{c}}}\n'
    f'.met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"]{{opacity:1}}\n'
    f'.met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop+.sn{{fill:var(--paper)}}\n'
    f'.lat-own .met-stage[data-on="{n:02d}"] .met-rd[data-n="{n:02d}"]{{opacity:1;position:static;pointer-events:auto}}\n'
    for n, v in L.items() for c in [{'1': 'var(--ink)', '2': 'var(--conc)', '3': 'var(--pur)', '4': 'var(--dif)'}[v[0]]])


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = data['lessons']
    bar = ('<div class="era-bar" role="tablist" aria-label="Temas do curso">'
           '<button type="button" role="tab" aria-selected="true" data-pick="all">Todo o percurso (9)</button>'
           + ''.join(f'<button type="button" role="tab" aria-selected="false" data-pick="{k}">{v[0]}</button>'
                     for k, v in THEMES.items()) + '</div>')
    desk = ('<div id="lat-mapa" class="met-own lat-own">' + bar + '<div class="met-stage" data-era="all">'
            '<div class="met-map-wrap">' + desktop(rows) + '</div>' + panel(rows) + '</div></div>'
            '<script>(function(){var w=document.getElementById("lat-mapa");if(!w)return;'
            'var st=w.querySelector(".met-stage"),btns=[].slice.call(w.querySelectorAll(".era-bar button"));'
            'btns.forEach(function(b){b.addEventListener("click",function(){var e=b.getAttribute("data-pick");'
            'st.setAttribute("data-era",e);btns.forEach(function(x){x.setAttribute("aria-selected",String(x===b));});});});'
            'function on(e){var a=e&&e.target.closest&&e.target.closest("a.hz");'
            'if(a)st.setAttribute("data-on",a.getAttribute("data-n"));else st.removeAttribute("data-on");}'
            'var m=w.querySelector(".met-map-wrap");m.addEventListener("pointerover",on);'
            'm.addEventListener("pointerleave",function(){on();});m.addEventListener("focusin",on);'
            'm.addEventListener("focusout",function(){on();});})();</script>')
    ph = '<figure class="vias-fig phone-fig met-own lat-own" aria-label="Programa do curso">' + phone(rows) + '</figure>'
    data['drawing'] = {'html': desk, 'phone_html': ph, 'css': CSS, 'map': True}
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the map in {DATA.name}')


if __name__ == '__main__':
    main()
