#!/usr/bin/env python3
"""Metodologia Jurídica front: the course as one tradition crossing an ocean, "a travessia".

  object   a time axis from the twelfth century to the twentieth; above it Europe, below it the Americas, between them
           the Atlantic. The tradition (one blue line) starts with the medieval schools, passes through Portugal,
           crosses to the Indies, comes back with the Enlightenment's idea of order and crosses again to Brazil. A
           dashed thread, "casuísmo e sistema", rises from the case (low) toward the system (high) through the three
           lessons that carry that name.
  facts    each lesson is a stop at its century and on its side of the ocean, with its own short name; P1 | P2 is an
           orange cut where the syllabus splits the exams (after Aula 06). Hover or focus writes the lesson's title
           and what it trains you to do.
  hand     ink hairlines, the tradition at 2px in blue, the ocean a hairline wave; orange only at the cut; no boxes.
usage: metodologia_front.py   (rewrites the drawing in tools/fronts/data/metodologia-juridica.json; then front.py)
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, num  # noqa: E402
from controle_front import Stops, Marks, does_lines, CSS as BASE  # noqa: E402

SLUG = 'metodologia-juridica'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'

# n: (year, place, short name)   place: E Europe, A Americas, M on the thread between them
WHERE = {1: (1250, 'E', 'glosadores e comentadores'), 2: (1446, 'E', 'as Ordenações Afonsinas'),
         3: (1540, 'M', 'casuísmo I · o caso'), 4: (1582, 'A', 'a prática colonial'),
         5: (1615, 'A', 'literatura pragmática'), 6: (1647, 'A', 'Solórzano'),
         7: (1690, 'A', 'o costume indiano'), 8: (1720, 'M', 'casuísmo II · o peso do caso'),
         9: (1770, 'E', 'casuísmo III · a ordem'), 14: (1827, 'A', 'o ensino jurídico'), 15: (1950, 'A', 'Cirne Lima')}
CUT_BETWEEN = (6, 7)


def lesson_rows(data):
    rows = {}
    for u in data['units']:
        for l in u['lessons']:
            if l.get('complementary'):
                continue
            n = int(l['label'].split()[-1])
            rows[n] = {'n': n, 'href': l['href'], 'title': l['title'], 'does': (l.get('reg') or {}).get('does', ''),
                       'min': front._minutes(SLUG, l['href']) or 30}
    assert sorted(rows) == sorted(WHERE), sorted(rows)
    return rows


LAND = json.loads((HERE / 'atlantic_land.json').read_text(encoding='utf-8'))
PLACES = {'Bolonha': (11.34, 44.49), 'Coimbra': (-8.43, 40.2), 'Salamanca': (-5.66, 40.97), 'Madri': (-3.7, 40.4),
          'Sevilha': (-5.98, 37.39), 'México': (-99.13, 19.43), 'Lima': (-77.04, -12.05), 'Cuzco': (-71.97, -13.53),
          'Olinda': (-34.85, -8.0), 'São Paulo': (-46.63, -23.55), 'Porto Alegre': (-51.23, -30.03)}


def build_desktop(rows):
    """A sea chart of the Atlantic, in the manner of the portolans: the common law born in Bologna, received in
    Iberia, carried to the Indies, where the case weighed against the peninsular rule; then the nineteenth century's
    own law schools in Brazil, and Porto Alegre at the end. Every lesson sits in its own city."""
    W, H, MX, MY = 1300, 620, 24, 18
    LON0, LON1, LAT0, LAT1, K = LAND['proj']
    MW, MH = (LON1 - LON0) * K, (LAT1 - LAT0) * K
    def P(name):
        lon, lat = PLACES[name]
        return MX + (lon - LON0) * K, MY + (LAT1 - lat) * K
    m, o = Marks(rows), []
    # the chart: frame, rhumb lines from a rose, then the land
    RX, RY = 1110, 236
    o.append(f'<clipPath id="mj-clip"><rect x="{MX}" y="{MY}" width="{num(MW)}" height="{num(MH)}"/></clipPath>')
    rh = ''.join(f'M{RX} {RY}L{num(RX + 1600 * math.cos(math.radians(a)))} {num(RY + 1600 * math.sin(math.radians(a)))}' for a in range(0, 360, 15))
    o.append(f'<g clip-path="url(#mj-clip)"><path class="rhumb" d="{rh}"/>'
             f'<path class="coast" d="{LAND["d"]}" transform="translate({MX} {MY})"/><path class="land" d="{LAND["d"]}" transform="translate({MX} {MY})"/></g>')
    o.append(f'<path class="frame" d="M{MX} {MY}h{num(MW)}v{num(MH)}h-{num(MW)}z"/><path class="frame in" d="M{MX - 5} {MY - 5}h{num(MW + 10)}v{num(MH + 10)}h-{num(MW + 10)}z"/>')
    # the rose
    o.append(f'<circle class="rose-c" cx="{RX}" cy="{RY}" r="62"/><circle class="rose-c" cx="{RX}" cy="{RY}" r="54"/>')
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5 - 90)
        r = 58 if i % 4 == 0 else 36 if i % 2 == 0 else 24
        pts.append((RX + r * math.cos(a), RY + r * math.sin(a)))
        a2 = math.radians(i * 22.5 - 90 + 11.25)
        pts.append((RX + 8 * math.cos(a2), RY + 8 * math.sin(a2)))
    o.append('<path class="rose" d="M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts) + 'Z"/>'
             + t(RX, RY - 72, 'N', 13, SERIF, 500, 'middle', 'var(--ink)'))
    o.append(t(RX, 70, 'A TRAVESSIA', 13, SANS, 700, 'middle', 'var(--dif)', track=.2)
             + t(RX, 92, 'o direito comum atravessa o mar', 15.5, SERIF, 400, 'middle', 'var(--ink-2)', italic=True))
    o.append(t(RX, 356, 'P1 · aulas 01 a 06', 12, MONO, 500, 'middle', 'var(--conc)')
             + t(RX, 376, 'P2 · aulas 07 a 15', 12, MONO, 500, 'middle', 'var(--conc)'))
    o.append(f'<path class="key trad" d="M{RX - 70} 420h34"/>' + t(RX - 28, 425, 'a tradição, por terra e mar', 14, SERIF, 400, 'start', 'var(--ink)', italic=True)
             + f'<path class="key back" d="M{RX - 70} 446h34"/>' + t(RX - 28, 451, 'o caso pesa de volta', 14, SERIF, 400, 'start', 'var(--ink)', italic=True))
    # routes
    def arc(a, b, bend):
        (x0, y0), (x1, y1) = P(a), P(b)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        return f'M{num(x0)} {num(y0)}Q{num(mx - dy * bend)} {num(my + dx * bend)} {num(x1)} {num(y1)}'
    o.append(f'<path class="trad" d="{arc("Bolonha", "Salamanca", -.25)}{arc("Salamanca", "Coimbra", .3)}"/>')
    o.append(f'<path class="trad sea" d="{arc("Sevilha", "México", .18)}{arc("Sevilha", "Lima", .26)}{arc("Coimbra", "Olinda", .12)}{arc("Olinda", "São Paulo", .25)}{arc("São Paulo", "Porto Alegre", .3)}"/>')
    o.append(f'<path class="back" d="{arc("Lima", "Madri", .30)}"/>')
    for name in PLACES:
        x, y = P(name)
        o.append(f'<circle class="city" cx="{num(x)}" cy="{num(y)}" r="3"/>')
    def place(name, dx, dy, anchor='start'):
        x, y = P(name)
        return t(x + dx, y + dy, name.upper(), 10.5, MONO, 600, anchor, 'var(--ink-2)', track=.08, cls='halo')
    o.append(place('Bolonha', 0, -12, 'middle') + place('Coimbra', -8, 16, 'end') + place('Madri', 6, 16)
             + place('Sevilha', -8, 12, 'end') + place('México', -2, 16, 'middle') + place('Lima', -8, 4, 'end')
             + place('Cuzco', 8, 14) + place('Olinda', 8, 4) + place('São Paulo', 8, 14) + place('Porto Alegre', -8, 14, 'end'))
    def mk(n, x, y, label, anchor='start'):
        m.add(n, x, y)
        lx = x + 16 if anchor == 'start' else x - 16
        o.append(t(lx, y + 5, label, 15, SERIF, 400, anchor, 'var(--ink)', italic=True, cls='sl halo'))
    bx, by = P('Bolonha'); mk(1, bx + 22, by + 58, 'escolas medievais', 'end')
    cx_, cy_ = P('Coimbra'); mk(2, cx_ - 50, cy_ + 10, 'recepção em Portugal', 'end')
    sx, sy = P('Salamanca'); mk(3, sx - 50, sy - 26, 'o caso', 'end')
    mx_, my_ = P('Madri'); mk(9, mx_ + 30, my_ + 78, 'a ideia de ordem', 'end')
    xx, xy = P('México'); mk(5, xx + 6, xy - 34, 'literatura pragmática')
    lx_, ly_ = P('Lima'); mk(4, lx_ - 30, ly_ - 26, 'prática colonial', 'end'); mk(6, lx_ - 30, ly_ + 8, 'o jurista indiano', 'end')
    zx, zy = P('Cuzco'); mk(7, zx + 16, zy + 36, 'o costume indiano')
    ex, ey = P('Olinda'); mk(8, 430, 250, 'o peso do caso')
    px, py = P('São Paulo'); mk(14, px + 34, py + 2, 'cursos jurídicos, 1827')
    qx, qy = P('Porto Alegre'); mk(15, qx + 30, qy - 14, 'Cirne Lima: relação e norma')
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 10, 'Passe o cursor em qualquer número para ver a aula; a lista completa está abaixo.', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg carta-mar" viewBox="0 0 {W} {H}" role="group" aria-label="Uma carta náutica do Atlântico: o direito comum nasce em Bolonha, '
            f'é recebido na Península, atravessa para as Índias, onde o caso pesa contra a lei peninsular; no século XIX, os cursos jurídicos do Brasil, '
            f'e Porto Alegre no fim. Cada aula fica na sua cidade.">'
            + ''.join(o) + ''.join(m.svg) + idle + does_lines(rows, 40, H - 34) + ''.join(m.hz) + '</svg>')


def build_phone(rows):
    W, EX, AX, TX = 360, 58, 108, 140
    s, o = Stops(rows, phone=True), []
    o.append(t(EX, 16, 'EUROPA', 11, SANS, 700, 'middle', 'var(--ink)', track=.1)
             + t(AX - 6, 36, 'AMÉRICAS', 11, SANS, 700, 'start', 'var(--ink)', track=.1))
    y, pts = 46, []
    order = sorted(WHERE, key=lambda k: WHERE[k][0])
    last_c = None
    for n in order:
        yr, pl, short = WHERE[n]
        c = yr // 100 + 1
        if c != last_c:
            o.append(t(W - 4, y + 18, f'séc. {["", "", "", "", "", "", "", "", "", "", "", "", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"][c]}', 11, MONO, 500, 'end', 'var(--ink-2)'))
            last_c = c
        if n == CUT_BETWEEN[1]:
            o.append(f'<path class="cut" d="M{EX - 10} {y + 14}L{AX + 10} {y + 2}"/>' + t(W - 4, y + 4, 'P1 | P2', 11.5, MONO, 600, 'end', 'var(--conc)'))
            y += 14
        y += 42
        x = {'E': EX, 'A': AX, 'M': (EX + AX) / 2}[pl]
        s.add(n, x, y, 'left' if pl == 'E' else 'below' if pl == 'M' else 'right', 'ring' if pl == 'M' else '')
        o.append(t(TX, y + 5, short, 15.5, SERIF, 500 if pl != 'M' else 400, 'start', 'var(--ink)' if pl != 'M' else 'var(--ink-2)', italic=pl == 'M', cls='nm'))
        if pl != 'M':
            pts.append((x, y))
    wave = 'M' + 'L'.join(f'{num(83 + 4 * math.sin(yy / 18))} {yy}' for yy in range(36, y + 24, 4))
    d = f'M{pts[0][0]} 34V{pts[0][1]}'
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        my = (ay + by) / 2
        d += f'C{ax} {num(my)} {bx} {num(my)} {bx} {by}'
    o.insert(0, f'<path class="wave" d="{wave}"/><path class="trad" d="{d}"/>')
    H = y + 40
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A travessia; cada aula é uma parada no seu século.">'
            + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>')


CSS_EXTRA = """
.vias-fig .rhumb { fill: none; stroke: var(--ink-2); stroke-width: .6; opacity: .35; }
.vias-fig .coast { fill: none; stroke: var(--ink-2); stroke-width: 2.2; stroke-linejoin: round; }
.vias-fig .land { fill: var(--paper-2); stroke: var(--paper-2); stroke-width: .8; stroke-linejoin: round; }
.vias-fig .frame { fill: none; stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .frame.in { stroke-width: .7; }
.vias-fig .rose { fill: var(--paper); stroke: var(--ink); stroke-width: 1.2; stroke-linejoin: round; }
.vias-fig .rose-c { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.vias-fig .trad.sea { stroke-dasharray: 6 5; }
.vias-fig .back { fill: none; stroke: var(--ink-2); stroke-width: 1.4; stroke-dasharray: 2 5; stroke-linecap: round; }
.vias-fig .key.trad { stroke-dasharray: 6 5; }
.vias-fig .city { fill: var(--ink); }
.vias-fig .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.vias-fig .wave { fill: none; stroke: var(--ink-2); stroke-width: 1; opacity: .7; }
.vias-fig .axis { fill: none; stroke: var(--ink); stroke-width: 1; }
.vias-fig .trad { fill: none; stroke: var(--dif); stroke-width: 2; stroke-linecap: round; }
.vias-fig .thread { fill: none; stroke: var(--ink-2); stroke-width: 1.3; stroke-dasharray: 3 5; stroke-linecap: round; }
.vias-fig .cut { fill: none; stroke: var(--conc); stroke-width: 1.6; stroke-linecap: round; }
.vias-fig .nm { transition: fill .15s ease; }
"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    desk = ('<figure id="vias" class="vias-fig" aria-label="Mapa do curso">' + build_desktop(rows) + '</figure>'
            '<script>(function(){var f=document.getElementById("vias");if(!f)return;'
            'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
            'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
            'f.addEventListener("pointerover",function(e){on(z(e));});f.addEventListener("pointerleave",function(){on("");});'
            'f.addEventListener("focusin",function(e){on(z(e));});f.addEventListener("focusout",function(){on("");});})();</script>')
    phone = '<figure class="vias-fig phone-fig" aria-label="Mapa do curso">' + build_phone(rows) + '</figure>'
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': BASE + CSS_EXTRA, 'map': True}
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the crossing in {DATA.name}')


if __name__ == '__main__':
    main()
