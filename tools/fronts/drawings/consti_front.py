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
from controle_front import does_lines, Marks, CSS as BASE  # noqa: E402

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


def ring(cx, cy, R, wob=1.0):
    pts = []
    for i in range(0, 361, 4):
        a = math.radians(i)
        r = R * (1 + wob * (.012 * math.sin(5 * a + R) + .008 * math.sin(3 * a + R / 7)))
        pts.append(f'{num(cx + r * math.cos(a))} {num(cy + r * math.sin(a))}')
    return 'M' + 'L'.join(pts) + 'Z'


def build_desktop(rows):
    """The Constitution as the cross-section of a trunk: every Brazilian charter is a ring, the oldest inside, 1988 the
    living outer layer; what keeps it working sits on that layer; the rights grow out of it to the right."""
    W, H = 1300, 620
    CX, CY, RV = 330, 322, 211
    m, o = Marks(rows), []
    YEARS = [(64, '1824'), (88, '1891'), (110, '1934'), (128, '1937'), (149, '1946'), (172, '1967')]
    o.append(f'<path class="core" d="{ring(CX, CY, 42)}"/>')
    for R, _ in YEARS:
        o.append(f'<path class="tree" d="{ring(CX, CY, R)}"/>')
    o.append(f'<path class="live-band" d="{ring(CX, CY, RV)}"/><path class="live" d="{ring(CX, CY, RV - 11, .6)}"/><path class="live" d="{ring(CX, CY, RV + 11, .6)}"/>')
    # the years, read along one radius
    ang = math.radians(236)
    for R, yr in YEARS + [(RV, '1988')]:
        x, y = CX + R * math.cos(ang), CY + R * math.sin(ang)
        o.append(t(x, y + 4, yr, 11 if yr != '1988' else 13, MONO, 600 if yr == '1988' else 500, 'middle',
                   'var(--dif)' if yr == '1988' else 'var(--ink-2)', cls='yr'))
    o.append(t(CX, 26, 'A CONSTITUIÇÃO DE 1988', 13, SANS, 700, 'middle', 'var(--dif)', track=.14)
             + t(CX, 46, 'a camada viva; as cartas de antes ficam dentro', 15.5, SERIF, 400, 'middle', 'var(--ink-2)', italic=True))
    # the history, from the heartwood out
    ha = math.radians(-78)
    for k, R in ((1, 0), (2, 54), (3, 86), (4, 130)):
        x, y = CX + R * math.cos(ha), CY + R * math.sin(ha)
        m.add(k, x, y, SHORT[k], 'start')
    # what keeps it standing, on the living layer
    ON = {5: -48, 6: -84, 7: -138, 11: 180, 12: 152, 8: 124, 9: 92, 10: 58}
    for k, deg in ON.items():
        a = math.radians(deg)
        x, y = CX + RV * math.cos(a), CY + RV * math.sin(a)
        c = math.cos(a)
        out = 44 if k == 7 else (28 if k == 12 else 22)
        lx, ly = CX + (RV + out) * math.cos(a), CY + (RV + out) * math.sin(a)
        anchor = 'start' if c > .25 else 'end' if c < -.25 else 'middle'
        dy = 5 if anchor != 'middle' else (-6 if math.sin(a) < 0 else 16)
        m.add(k, x, y, blue=True)
        o.append(t(lx, ly + dy, SHORT[k], 15.5, SERIF, 400, anchor, 'var(--ink)', italic=True, cls='sl'))
    a7 = math.radians(-138)
    lx, ly = CX + (RV + 30) * math.cos(a7) + 4, CY + (RV + 30) * math.sin(a7) + 2
    o.append(f'<path class="lock" d="M{num(lx - 7)} {num(ly - 2)}h14v11h-14z M{num(lx - 4)} {num(ly - 2)}v-4a4 4 0 0 1 8 0v4"/>')
    a12 = math.radians(152)
    p0 = (CX + 315 * math.cos(a12) + 30, CY + 315 * math.sin(a12) + 46)
    p1 = (CX + (RV + 22) * math.cos(a12), CY + (RV + 22) * math.sin(a12) + 28)
    o.append(f'<path class="fromout" d="M{num(p0[0])} {num(p0[1])}Q{num(p0[0] + 34)} {num(p1[1] + 18)} {num(p1[0])} {num(p1[1])}"/>'
             + t(p0[0] + 4, p0[1] + 20, 'de fora', 14, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # the rights grow out of the living layer
    SX = CX + RV + 11
    o.append(f'<path class="branch" d="M{SX} {CY}H820"/>')
    for i, k in enumerate(range(13, 18)):
        x = 600 + 44 * i
        m.add(k, x, CY, blue=True)
        o.append(f'<text class="sl" transform="translate({x + 8} {CY - 18}) rotate(-38)" style="font-family:{SERIF};font-size:15.5px;font-style:italic;fill:var(--ink)">{esc(SHORT[k])}</text>')
    o.append(t(600, CY + 38, 'DIREITOS FUNDAMENTAIS', 12.5, SANS, 700, 'start', 'var(--dif)', track=.12)
             + t(600, CY + 58, 'a teoria, depois cada um', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    FX, EX = 820, 990
    ys = [CY - 196 + 49 * i for i in range(9)]
    for k, y in zip(range(18, 27), ys):
        o.append(f'<path class="ray" d="M{FX} {CY}C{FX + 70} {CY} {EX - 80} {num(y)} {EX - 12} {num(y)}"/>')
        m.add(k, EX, y, SHORT[k], 'start', blue=True)
    o.append(t(EX - 10, CY - 222, 'EM ESPÉCIE', 12.5, SANS, 700, 'start', 'var(--dif)', track=.12))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 10, 'Passe o cursor em qualquer número para ver a aula; a lista completa está abaixo.', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg carta-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O tronco: cada constituição brasileira é um anel, '
            f'a mais antiga no centro, a de 1988 a camada viva de fora; sobre ela, supremacia, poder constituinte, reforma, eficácia, regras e '
            f'princípios, proporcionalidade, recepção e tratados; dela crescem os direitos fundamentais. Cada aula é um número.">'
            + ''.join(o) + ''.join(m.svg) + idle + does_lines(rows, 40, H - 34) + ''.join(m.hz) + '</svg>')


def build_phone(rows):
    """Keep the growth rings and root them in two branches on a narrow sheet."""
    width, height = 360, 742
    cx, cy, radius = 180, 177, 118
    marks = Stops(rows, R=26)
    drawing = [
        t(12, 21, 'ORIGENS E HISTÓRIA', 12, SANS, 700, 'start', 'var(--ink)', track=.10),
        f'<path class="core" d="{ring(cx, cy, 18)}"/>',
    ]
    rings = [(31, '1824'), (47, '1891'), (62, '1934'), (77, '1937'), (92, '1946'), (106, '1967')]
    for index, (age, year) in enumerate(rings):
        drawing.append(f'<path class="tree" d="{ring(cx, cy, age)}"/>')
        offset = -5 if index % 2 == 0 else 31
        y = cy + math.sqrt(age * age - offset * offset)
        drawing.append(t(cx + offset, y + 4, year, 11.5, MONO, 500, 'middle', 'var(--ink-2)', cls='yr'))
    drawing.append(f'<path class="live-band" d="{ring(cx, cy, radius)}"/>')
    drawing.append(f'<path class="live" d="{ring(cx, cy, radius + 8)}"/>')
    drawing.append(t(cx, cy + radius + 25, '1988 · CONSTITUIÇÃO EM VIGOR', 12, SANS, 700, 'middle', 'var(--dif)', track=.07))

    for k, x, y, side in [(1, 144, 163, 'left'), (2, 188, 117, 'right'),
                          (3, 223, 161, 'right'), (4, 138, 226, 'left')]:
        marks.add(k, x, y, side)
    angles = {5: -60, 6: -90, 7: -121, 8: -151, 9: 178, 10: 146, 11: -25, 12: 9}
    for k, degree in angles.items():
        theta = math.radians(degree)
        x, y = cx + radius * math.cos(theta), cy + radius * math.sin(theta)
        side = 'left' if x < cx - 10 else 'right'
        marks.add(k, x, y, side, 'blue')

    drawing.extend([
        '<path class="branch" d="M180 307v37C180 363 168 363 159 383s14 38 21 50 7 34 7 59"/>',
        t(12, 359, 'TEORIA DOS DIREITOS', 12, SANS, 700, 'start', 'var(--dif)', track=.08),
        t(12, 485, 'DIREITOS EM ESPÉCIE', 12, SANS, 700, 'start', 'var(--dif)', track=.08),
    ])
    for k, x, y in [(13, 42, 394), (14, 109, 427), (15, 174, 406), (16, 241, 430), (17, 313, 397)]:
        elbow = 159 + (x - 159) * .42
        drawing.append(f'<path class="ray" d="M159 383Q{num(elbow)} {y + 11} {x} {y}"/>')
        marks.add(k, x, y, 'above', 'blue')

    for branch, x in enumerate((58, 180, 302)):
        tip = x + (-16 if branch == 0 else 16 if branch == 2 else 9)
        direction = 1 if branch == 0 else -1 if branch == 2 else 0
        drawing.append(f'<path class="branch" d="M187 492C187 514 {x} 509 {x} 568S{tip} 667 {tip} 711"/>')
        for leaf, y in enumerate((546, 608, 670)):
            k = 18 + branch * 3 + leaf
            lx = x + (18 if leaf % 2 == 0 else -14) * (direction or 1)
            outline = f'M{x} {y + 20}Q{lx - 20} {y + 8} {lx} {y}Q{lx + 17} {y + 25} {x} {y + 20}Z'
            drawing.append(f'<path class="frond" d="{outline}"/>')
            marks.add(k, lx, y, 'left' if branch == 2 else 'right', 'blue')

    return (
        f'<svg class="vias-svg carta-phone" viewBox="0 0 {width} {height}" role="group" '
        'aria-label="As constituições brasileiras formam os anéis de uma árvore. Da Constituição de 1988 crescem a teoria dos direitos e os direitos em espécie. Os números abrem as aulas.">'
        + ''.join(drawing) + ''.join(marks.svg) + ''.join(marks.hz) + '</svg>'
    )


CSS_EXTRA = """
.vias-fig .core { fill: var(--paper-2); stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .tree { fill: none; stroke: var(--ink-2); stroke-width: 1; opacity: .7; }
.vias-fig .live-band { fill: none; stroke: var(--dif-wash); stroke-width: 22; }
.vias-fig .live { fill: none; stroke: var(--dif); stroke-width: 1.6; }
.vias-fig .yr { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.vias-fig .lock { fill: none; stroke: var(--conc); stroke-width: 1.6; stroke-linejoin: round; }
.vias-fig .fromout { fill: none; stroke: var(--ink-2); stroke-width: 1.3; stroke-dasharray: 4 4; }
.vias-fig .branch { fill: none; stroke: var(--dif); stroke-width: 2.2; }
.vias-fig .ray { fill: none; stroke: var(--dif); stroke-width: 1.3; }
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
.vias-fig .carta-phone .frond { fill: var(--dif-wash); stroke: var(--dif); stroke-width: 1; }
.vias-fig .carta-phone .sn { paint-order: stroke; stroke: var(--paper); stroke-width: 3px; stroke-linejoin: round; }
.vias-fig .carta-phone .live-band { stroke-width: 15; }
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
