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
from controle_front import Stops, does_lines, CSS as BASE  # noqa: E402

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


def build_desktop(rows):
    W, H, CY = 1330, 540, 236
    X0, X1, Y0, Y1 = 70, 1270, 1100, 2000
    KNOTS = [(1100, 70), (1400, 250), (1500, 400), (1550, 500), (1600, 640), (1650, 780), (1700, 900), (1800, 1040), (1850, 1120), (2000, 1270)]

    def X(yr):        # time is stretched where the course lingers (the sixteenth to eighteenth centuries)
        for (a, xa), (b, xb) in zip(KNOTS, KNOTS[1:]):
            if a <= yr <= b:
                return xa + (yr - a) / (b - a) * (xb - xa)
        return X1
    EU, AM = CY - 92, CY + 92
    Y = {'E': EU, 'A': AM, 'M': CY}
    s, o = Stops(rows), []
    # the ocean
    wave = 'M' + 'L'.join(f'{num(x)} {num(CY + 5 * math.sin(x / 22))}' for x in range(X0, X1 + 1, 4))
    o.append(f'<path class="wave" d="{wave}"/>')
    o.append(t(X0, EU - 74, 'EUROPA', 12, SANS, 700, 'start', 'var(--ink)', track=.12)
             + t(X0, AM + 4, 'AMÉRICAS', 12, SANS, 700, 'start', 'var(--ink)', track=.12)
             + t(X1, CY - 12, 'o Atlântico', 15, SERIF, 400, 'end', 'var(--ink-2)', italic=True))
    # the time axis
    ay = AM + 128
    o.append(f'<path class="axis" d="M{X0} {ay}H{X1}' + ''.join(f'M{num(X(c * 100))} {ay - 5}V{ay + 5}' for c in range(11, 21)) + '"/>')
    roman = {11: 'XII', 12: 'XIII', 13: 'XIV', 14: 'XV', 15: 'XVI', 16: 'XVII', 17: 'XVIII', 18: 'XIX', 19: 'XX', 20: ''}
    for c in range(11, 20):
        o.append(t(X(c * 100 + 50), ay + 22, roman[c], 12, MONO, 500, 'middle', 'var(--ink-2)'))
    o.append(t(X0 - 8, ay + 4, 'séc.', 12, MONO, 500, 'end', 'var(--ink-2)'))
    # the tradition: one line through the stops of Europe and the Americas, in time order
    path = [n for n in sorted(WHERE, key=lambda k: WHERE[k][0]) if WHERE[n][1] != 'M']
    pts = [(X(WHERE[n][0]), Y[WHERE[n][1]]) for n in path]
    d = f'M{num(X0)} {EU}L{num(pts[0][0])} {pts[0][1]}'
    for (ax, ay_), (bx, by) in zip(pts, pts[1:]):
        mx = (ax + bx) / 2
        d += f'C{num(mx)} {ay_} {num(mx)} {by} {num(bx)} {by}'
    o.append(f'<path class="trad" d="{d}"/>')
    # casuísmo e sistema: the rising thread
    th = [(X(WHERE[n][0]), Y[WHERE[n][1]]) for n in (3, 8, 9)]
    o.append(f'<path class="thread" d="M{num(th[0][0] - 60)} {AM - 10}Q{num(th[0][0])} {th[0][1] + 30} {num(th[0][0])} {th[0][1]}'
             f'C{num(th[0][0] + 80)} {th[0][1] - 20} {num(th[1][0] - 80)} {th[1][1] + 20} {num(th[1][0])} {th[1][1]}'
             f'C{num(th[1][0] + 30)} {th[1][1] - 30} {num(th[2][0] - 40)} {th[2][1] + 30} {num(th[2][0])} {th[2][1]}"/>')
    o.append(t(th[0][0] - 64, AM - 18, 'caso', 15, SERIF, 400, 'end', 'var(--ink-2)', italic=True)
             + t(th[2][0] + 24, EU - 40, 'sistema', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # stops and their names
    for n, (yr, pl, short) in WHERE.items():
        x, y = X(yr), Y[pl]
        if pl == 'E':
            s.add(n, x, y, 'below')
            o.append(t(x, y - (40 if n == 2 else 18), short, 16, SERIF, 500, 'middle', 'var(--ink)', cls='nm'))
        elif pl == 'A':
            s.add(n, x, y, 'above')
            dy = 28 if n not in (5, 7) else 50
            o.append(t(x, y + dy, short, 16, SERIF, 500, 'middle', 'var(--ink)', cls='nm'))
        else:
            s.add(n, x, y, 'below', 'ring')
            o.append(t(x + 12, y - 14, short, 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True, cls='nm'))
    cx = (X(WHERE[CUT_BETWEEN[0]][0]) + X(WHERE[CUT_BETWEEN[1]][0])) / 2
    o.append(f'<path class="cut" d="M{num(cx - 8)} {AM + 16}L{num(cx + 8)} {AM - 16}"/>' + t(cx, AM - 24, 'P1 | P2', 12, MONO, 600, 'middle', 'var(--conc)'))
    idle = ('<g class="idle" aria-hidden="true">' + t(X0, H - 30, 'Glosa, comentário, caso, sistema: como os juristas leram o direito, de Bolonha a Porto Alegre.', 16.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A travessia: a tradição jurídica do século XII ao XX, da Europa às Américas, '
            f'e o fio que vai do caso ao sistema. Cada aula é uma parada no seu século e no seu lado do oceano.">'
            + ''.join(o) + ''.join(s.svg) + idle + does_lines(rows, X0, H - 48) + ''.join(s.hz) + '</svg>')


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
