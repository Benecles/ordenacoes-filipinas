#!/usr/bin/env python3
"""Direito Constitucional I front: the course as one constitution and what opens from it, "a Carta".

  object   a history line (origins, types, the Brazilian charters with their years) runs into one node, the 1988
           Constitution. Around it, an orbit holds what keeps it standing and working: supremacy, constituent power,
           reform with its locked clauses, efficacy, rules and principles, proportionality; time (old laws received,
           on the history line itself) and space (treaties, arriving from outside). From the node one ray carries
           the theory of fundamental rights, and at its end the catalogue opens as a fan, one ray per right.
  facts    25 lessons as numbered stops (Aula 03 has two parts); complementary readings stay in the register below.
           Hover or focus writes the lesson's title and what it trains you to do.
  hand     ink hairlines, lines at 2px; blue for the Constitution and the rights that come from it; orange only for
           the lock on the reform; no boxes.
usage: consti_front.py   (rewrites the drawing in tools/fronts/data/direito-constitucional-i.json; then front.py)
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, esc, num  # noqa: E402
from controle_front import does_lines, CSS as BASE  # noqa: E402

SLUG = 'direito-constitucional-i'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'

SHORT = {1: 'origens', 2: 'tipos', 3: 'Império e República', 4: 'de 1930 a 1988', 5: 'supremacia', 6: 'poder constituinte',
         7: 'reforma e limites', 8: 'eficácia', 9: 'regras e princípios', 10: 'proporcionalidade', 11: 'recepção',
         12: 'tratados', 13: 'humanos e fundamentais', 14: 'catálogo aberto', 15: 'funções e titulares',
         16: 'aplicação imediata', 17: 'restrições', 18: 'consciência e religião', 19: 'expressão', 20: 'informação',
         21: 'propriedade', 22: 'liberdade sexual', 23: 'direitos sociais', 24: 'moradia', 25: 'ambiente',
         26: 'povos indígenas'}


def lesson_rows(data):
    """k is the place on the drawing (1–26); the label keeps the syllabus number (Aula 03 has two parts)."""
    rows, k = {}, 0
    for l in data['lessons']:
        if l.get('complementary'):
            continue
        k += 1
        rows[k] = {'n': k, 'num': l['label'].split()[-1], 'href': l['href'], 'title': l['title'],
                   'does': (l.get('reg') or {}).get('does', ''), 'min': front._minutes(SLUG, l['href']) or 20}
    assert len(rows) == 26, len(rows)
    return rows


class Stops:
    def __init__(self, rows, R=15):
        self.rows, self.R, self.svg, self.hz = rows, R, [], []

    def add(self, k, x, y, side='below', cls=''):
        r = self.rows[k]
        dx, dy, anchor = {'below': (0, 19, 'middle'), 'above': (0, -10, 'middle'),
                          'right': (11, 4.5, 'start'), 'left': (-11, 4.5, 'end')}[side]
        self.svg.append(f'<g class="st {cls}" data-n="{k:02d}"><circle class="stop" cx="{num(x)}" cy="{num(y)}" r="4.2"/>'
                        + t(x + dx, y + dy, r['num'], 12, MONO, 500, anchor, 'var(--ink-2)', cls='sn') + '</g>')
        self.hz.append(f'<a class="hz" href="{r["href"]}" data-n="{k:02d}" aria-label="Aula {r["num"]}: {esc(r["title"])}. {esc(r["does"])}">'
                       f'<desc>Aula {r["num"]} · {esc(r["title"])}</desc><circle class="hit" cx="{num(x)}" cy="{num(y)}" r="{self.R}"/></a>')


def name(x, y, s, anchor='start', size=15.5, italic=True, fill='var(--ink)'):
    return t(x, y, s, size, SERIF, 400 if italic else 500, anchor, fill, italic=italic, cls='nm')


def build_desktop(rows):
    W, H, CY = 1330, 560, 262
    s, o = Stops(rows), []
    NX, NR, OR = 470, 30, 112                    # node, its radius, the orbit
    # history
    o.append(f'<path class="line" d="M40 {CY}H{NX - NR}"/>')
    for yr, x in ((1824, 180), (1891, 214), (1934, 252), (1946, 286), (1967, 320)):
        o.append(f'<path class="tick" d="M{x} {CY - 5}V{CY + 5}"/>' + t(x, CY + 40, str(yr), 11, MONO, 500, 'middle', 'var(--ink-2)'))
    for k, x in ((1, 64), (2, 116), (3, 197), (4, 303)):
        s.add(k, x, CY, 'below')
        o.append(name(x, CY - 18 - (22 if k == 3 else 0), SHORT[k], 'middle'))
    o.append(t(40, CY - 92, 'ORIGENS E HISTÓRIA', 12, SANS, 700, 'start', 'var(--ink)', track=.1))
    # the node and its orbit
    o.append(f'<circle class="orbit" cx="{NX}" cy="{CY}" r="{OR}"/>'
             f'<circle class="node" cx="{NX}" cy="{CY}" r="{NR}"/>'
             + t(NX, CY - 2, 'CF', 13, SANS, 700, 'middle', 'var(--dif)', track=.1)
             + t(NX, CY + 14, '1988', 12, MONO, 600, 'middle', 'var(--dif)'))
    o.append(t(NX, CY - OR - 52, 'A CONSTITUIÇÃO', 12, SANS, 700, 'middle', 'var(--dif)', track=.12)
             + t(NX, CY - OR - 34, 'o que a sustenta e como ela opera', 15, SERIF, 400, 'middle', 'var(--ink-2)', italic=True))
    orbit = {5: -90, 6: -138, 7: -42, 8: 112, 9: 82, 10: 44, 11: 180, 12: 140}
    for k, ang in orbit.items():
        a = math.radians(ang)
        x, y = NX + OR * math.cos(a), CY + OR * math.sin(a)
        c, sn = math.cos(a), math.sin(a)
        side = 'right' if c > .3 else 'left' if c < -.3 else ('above' if sn < 0 else 'below')
        num_side = {'right': 'left', 'left': 'right', 'above': 'below', 'below': 'above'}[side] if k not in (11,) else 'below'
        s.add(k, x, y, num_side if k != 11 else 'above')
        lx, ly = x + 16 * c, y + 16 * sn + 5
        anchor = 'start' if c > .3 else 'end' if c < -.3 else 'middle'
        if anchor == 'middle':
            ly = y + (-14 if sn < 0 else 26)
        if k == 11:
            continue                                  # recepção sits on the history line: its name goes under the line
        o.append(name(lx, ly, SHORT[k], anchor))
    o.append(name(NX - OR, CY + 56, 'recepção', 'middle'))
    # reform: a loop back into the node, locked; treaties: an arrow from outside
    a7 = math.radians(-42)
    rx, ry = NX + OR * math.cos(a7), CY + OR * math.sin(a7)
    o.append(f'<path class="reform" d="M{num(rx - 6)} {num(ry + 6)}Q{num(NX + 30)} {num(CY - 52)} {num(NX + 22)} {num(CY - 22)}"/>'
             f'<rect class="lock" x="{num(rx + 14)}" y="{num(ry - 34)}" width="12" height="9" rx="1"/>'
             f'<path class="lock-arc" d="M{num(rx + 16)} {num(ry - 34)}v-4a4 4 0 0 1 8 0v4"/>')
    a12 = math.radians(140)
    tx, ty = NX + OR * math.cos(a12), CY + OR * math.sin(a12)
    o.append(f'<path class="arrive" d="M{num(tx - 90)} {num(ty + 34)}L{num(tx - 8)} {num(ty + 3)}"/>'
             + t(tx - 94, ty + 40, 'de fora', 14, SERIF, 400, 'end', 'var(--ink-2)', italic=True))
    # the ray of rights
    RX0, RX1 = NX + OR + 30, 1010
    o.append(f'<path class="line conc" d="M{NX + NR} {CY}H{RX1}"/>')
    xs = [RX0 + 50 + 80 * i for i in range(5)]
    for k, x in zip(range(13, 18), xs):
        s.add(k, x, CY, 'below')
        o.append(name(x, CY - 16 - (22 if k % 2 == 0 else 0), SHORT[k], 'middle', 15))
    o.append(t(xs[0] + 30, CY - 104, 'DIREITOS FUNDAMENTAIS', 12, SANS, 700, 'start', 'var(--dif)', track=.1)
             + t(xs[0] + 30, CY - 86, 'o que são, de quem, contra quem, até onde', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # the fan
    FX = 1100
    ys = [CY - 196 + 49 * i for i in range(9)]
    for k, y in zip(range(18, 27), ys):
        o.append(f'<path class="ray" d="M{RX1} {CY}C{RX1 + 50} {CY} {FX - 50} {y} {FX} {y}"/>')
        s.add(k, FX, y, 'right')
        o.append(name(FX + 34, y + 5, SHORT[k], 'start', 16, False))
    o.append(t(FX, ys[0] - 28, 'EM ESPÉCIE', 12, SANS, 700, 'start', 'var(--dif)', track=.1))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 30, 'Toda sociedade na qual a garantia dos direitos não é assegurada, nem a separação dos poderes determinada, não tem Constituição.', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
            + t(1000, H - 30, '', 11, MONO, 400, 'start', 'var(--ink-2)') + '</g>')
    does = []
    for k, r in rows.items():
        does.append(f'<g class="does" data-n="{k:02d}" aria-hidden="true">'
                    + t(40, H - 48, f'AULA {r["num"]} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, 'start', 'var(--dif)', track=.06)
                    + t(40, H - 24, r['does'], 16.5, SERIF, 400, 'start', 'var(--ink)', italic=True) + '</g>')
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A Carta: a história das constituições chega à de 1988; '
            f'em volta dela, o que a sustenta e como opera; dela parte a teoria dos direitos fundamentais, que se abre em leque nos direitos em espécie.">'
            + ''.join(o) + ''.join(s.svg) + idle + ''.join(does) + ''.join(s.hz) + '</svg>')


def build_phone(rows):
    W, X, LX = 360, 46, 120
    s, o, y = Stops(rows, R=17), [], 24
    o.append(t(X - 18, y, 'ORIGENS E HISTÓRIA', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    y0 = y + 10
    for k, yr in ((1, ''), (2, ''), (3, '1824 · 1891'), (4, '1934 – 1967')):
        y += 36
        s.add(k, X, y, 'left')
        o.append(name(X + 22, y + 5, SHORT[k], 'start', 16, False) + (t(W - 4, y + 5, yr, 11, MONO, 500, 'end', 'var(--ink-2)') if yr else ''))
    y += 50
    ny = y
    o.append(f'<path class="line" d="M{X} {y0}V{ny - 26}"/><circle class="node" cx="{X}" cy="{ny}" r="26"/>'
             + t(X, ny - 2, 'CF', 12, SANS, 700, 'middle', 'var(--dif)') + t(X, ny + 13, '1988', 11, MONO, 600, 'middle', 'var(--dif)')
             + t(X + 40, ny + 4, 'A CONSTITUIÇÃO', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    # the orbit as a loop to the right
    top = ny + 30
    yy = top
    for k in range(5, 13):
        yy += 34
        s.add(k, LX - 30, yy, 'left')
        o.append(name(LX - 8, yy + 5, SHORT[k], 'start', 15.5))
    o.append(f'<path class="orbit" d="M{X + 20} {ny + 16}C{LX - 30} {ny + 30} {LX - 30} {top} {LX - 30} {top + 20}V{yy + 10}C{LX - 30} {yy + 40} {X} {yy + 30} {X} {yy + 60}"/>')
    o.append(f'<path class="line conc" d="M{X} {ny + 26}V{yy + 60}"/>')
    y = yy + 70
    o.append(t(X + 22, y + 4, 'DIREITOS FUNDAMENTAIS', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    for k in range(13, 18):
        y += 34
        s.add(k, X, y, 'left')
        o.append(name(X + 22, y + 5, SHORT[k], 'start', 15.5))
    o.append(f'<path class="line conc" d="M{X} {yy + 60}V{y + 30}"/>')
    fy = y + 30
    y += 40
    o.append(t(X + 22, y + 4, 'EM ESPÉCIE', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    for k in range(18, 27):
        y += 34
        o.append(f'<path class="ray" d="M{X} {fy}C{X} {fy + 20} {X + 40} {y} {X + 70} {y}"/>')
        s.add(k, X + 70, y, 'left')
        o.append(name(X + 92, y + 5, SHORT[k], 'start', 16, False))
    H = y + 30
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A Carta; cada aula é uma parada numerada.">'
            + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>')


CSS_EXTRA = """
.vias-fig .line { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linecap: round; }
.vias-fig .line.conc { stroke: var(--dif); }
.vias-fig .tick { fill: none; stroke: var(--ink); stroke-width: 1; }
.vias-fig .orbit { fill: none; stroke: var(--ink-2); stroke-width: 1.1; stroke-dasharray: 2 5; }
.vias-fig .node { fill: var(--paper); stroke: var(--dif); stroke-width: 2.2; }
.vias-fig .reform { fill: none; stroke: var(--ink); stroke-width: 1.2; }
.vias-fig .lock { fill: var(--conc); }
.vias-fig .lock-arc { fill: none; stroke: var(--conc); stroke-width: 1.5; }
.vias-fig .arrive { fill: none; stroke: var(--ink); stroke-width: 1.2; stroke-dasharray: 4 4; }
.vias-fig .ray { fill: none; stroke: var(--dif); stroke-width: 1.3; }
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
    print(f'Updated the charter in {DATA.name}')


if __name__ == '__main__':
    main()
