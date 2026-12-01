#!/usr/bin/env python3
"""Controle de Constitucionalidade front: the course as two roads to one court, "as duas vias".

  object   a trunk (fundamentos, teorias) runs to the first fork, where a short spur leaves for preventive control and
           the trunk goes on as repressive control; at the second fork (sistemas) it splits into the concentrated road
           (above: the direct actions, ADI station by station, then ADC, ADO/MI, ADPF and the intervention spurs) and
           the diffuse road (below: judges and courts). Both roads meet at the STF; the decision leaves it. Between the
           roads lie the court's current techniques; under the diffuse road, the states' own concentrated control,
           which reaches the STF by RE.
  facts    36 lessons, grouped by the syllabus's nine units; each lesson is a numbered stop on its road, a link; hover
           or focus writes its title and what it trains you to do under the drawing.
  hand     ink hairlines, roads at 2px; blue for the concentrated road and the court, orange only for the spur that
           stops before a law exists (preventive) and for RE; no boxes.
usage: controle_front.py   (rewrites the drawing in tools/fronts/data/controle-de-constitucionalidade.json; then front.py)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, esc, num  # noqa: E402

SLUG = 'controle-de-constitucionalidade'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'


def lesson_rows(data):
    rows = {}
    for u in data['units']:
        for l in u['lessons']:
            n = int(l['href'][5:7])
            rows[n] = {'n': n, 'href': l['href'], 'title': l['title'], 'does': l['reg']['does'],
                       'min': front._minutes(SLUG, l['href']) or 15}
    assert sorted(rows) == list(range(1, 37)), sorted(rows)
    return rows


def aria(r):
    return f'Aula {r["n"]:02d}: {r["title"]}. {r["does"]} {r["min"]} min de leitura.'


class Stops:
    """Numbered lesson stops: a dot, its number, a link."""
    def __init__(self, rows, phone=False):
        self.rows, self.phone, self.svg, self.hz = rows, phone, [], []

    def add(self, n, x, y, side='below', cls=''):
        r = self.rows[n]
        dx, dy, anchor = {'below': (0, 19, 'middle'), 'above': (0, -10, 'middle'),
                          'right': (11, 4.5, 'start'), 'left': (-11, 4.5, 'end')}[side]
        self.svg.append(f'<g class="st {cls}" data-n="{n:02d}"><circle class="stop" cx="{num(x)}" cy="{num(y)}" r="4.2"/>'
                        + t(x + dx, y + dy, f'{n:02d}', 12, MONO, 500, anchor, 'var(--ink-2)', cls='sn') + '</g>')
        R = 15 if not self.phone else 17
        self.hz.append(f'<a class="hz" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}"><desc>Aula {n:02d} · {esc(r["title"])}</desc>'
                       f'<circle class="hit" cx="{num(x)}" cy="{num(y)}" r="{R}"/></a>')


def does_lines(rows, x, y, size=16.5):
    out = []
    for n, r in rows.items():
        out.append(f'<g class="does" data-n="{n:02d}" aria-hidden="true">'
                   + t(x, y, f'AULA {n:02d} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, 'start', 'var(--dif)', track=.06)
                   + t(x, y + 24, r['does'], size, SERIF, 400, 'start', 'var(--ink)', italic=True) + '</g>')
    return ''.join(out)


def U(x, y, label, gloss, anchor='start', fill='var(--ink)'):
    return (t(x, y, label, 12, SANS, 700, anchor, fill, track=.1)
            + (t(x, y + 18, gloss, 15, SERIF, 400, anchor, 'var(--ink-2)', italic=True) if gloss else ''))


def build_desktop(rows):
    W, H, CY = 1330, 540, 262
    s, o = Stops(rows), []
    up, lo = CY - 112, CY + 112                # the two roads
    FB, L0, L1, STF = 600, 670, 1110, 1190      # fork, straight stretch, the court
    # trunk, fundamentos and teorias
    o.append(f'<path class="road" d="M40 {CY}H{FB}"/><path class="ruler" d="M40 {CY - 20}V{CY + 20}'
             + ''.join(f'M{40 + 6 * k} {CY - (8 if k % 5 else 14)}V{CY}' for k in range(1, 9)) + '"/>')
    o.append(U(40, CY - 56, 'A CONSTITUIÇÃO', 'a régua de todo o curso'))
    for i, n in enumerate(range(1, 8)):
        s.add(n, 112 + 38 * i, CY)
    o.append(U(112, CY + 54, 'I · FUNDAMENTOS', 'objeto, parâmetro, vício'))
    s.add(8, 388, CY, cls='ring')
    o.append(U(388, CY - 34, 'II · TEORIAS', None, 'middle'))
    # momentos: the preventive spur stops before the law exists
    o.append(f'<path class="spur" d="M424 {CY}C450 {CY} 452 {CY - 70} 480 {CY - 78}"/><path class="stopbar" d="M486 {CY - 90}V{CY - 66}"/>')
    s.add(9, 466, CY - 70, 'left')
    o.append(t(496, CY - 84, 'PREVENTIVO', 12, SANS, 700, 'start', 'var(--conc)', track=.1)
             + t(496, CY - 66, 'a lei ainda não existe', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    s.add(10, 470, CY)
    o.append(U(470, CY + 54, 'III · REPRESSIVO', 'a lei já existe', 'middle'))
    s.add(11, 528, CY, 'above')
    s.add(12, 566, CY, 'above')
    o.append(U(547, CY - 48, 'IV · SISTEMAS', None, 'middle'))
    # the two roads, meeting at the court
    o.append(f'<path class="road conc" d="M{FB} {CY}C{FB + 40} {CY} {L0 - 40} {up} {L0} {up}H{L1}C{L1 + 40} {up} {STF - 30} {CY} {STF - 14} {CY}"/>')
    o.append(f'<path class="road" d="M{FB} {CY}C{FB + 40} {CY} {L0 - 40} {lo} {L0} {lo}H{L1}C{L1 + 40} {lo} {STF - 30} {CY} {STF - 14} {CY}"/>')
    o.append(U(L0 - 52, up - 30, 'CONCENTRADO', 'a lei diante da Constituição', 'end', 'var(--dif)'))
    o.append(U(L0 - 30, lo + 38, 'DIFUSO', 'a lei no caminho de um caso', 'start'))
    # ADI, station by station
    xs = [L0 + 22 + 36 * i for i in range(10)]
    for n, x in zip(range(20, 30), xs):
        s.add(n, x, up)
    o.append(f'<path class="brace" d="M{xs[0] - 6} {up - 26}V{up - 32}H{xs[-1] + 6}V{up - 26}"/>'
             + t((xs[0] + xs[-1]) / 2, up - 40, 'VI · ADI, do cabimento à eficácia', 12, SANS, 700, 'middle', 'var(--dif)', track=.08))
    # the other direct actions leave the road as spurs
    root = xs[-1] + 30
    spurs = [(30, 'ADC'), (31, 'ADO · MI'), (32, 'ADPF'), (33, 'INTERVENÇÃO')]
    for k, (n, lab) in enumerate(spurs):
        ex, ey = root + 30 + 52 * k, up - 70 - 26 * k
        o.append(f'<path class="spur conc" d="M{root} {up}C{root + 10} {up - 30} {ex - 20} {ey + 8} {ex} {ey}"/>')
        s.add(n, ex, ey, 'right')
        o.append(t(ex + 30, ey + 4.5, lab, 11.5, SANS, 700, 'start', 'var(--dif)', track=.08))
    # techniques between the roads
    o.append(f'<path class="band" d="M{L0 + 10} {CY}H{L1 - 10}"/>')
    tx = [L0 + 40 + 58 * i for i in range(7)]
    for n, x in zip(range(13, 20), tx):
        s.add(n, x, CY)
    o.append(U(L0 + 40, CY - 30, 'V · TÉCNICAS ATUAIS', None, 'start'))
    o.append(t(L0 + 40, CY + 44, 'o que a jurisdição constitucional faz hoje', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # diffuse road: judges and courts; under it, the states
    s.add(36, 890, lo, 'below')
    o.append(t(908, lo - 12, 'IX · NOS TRIBUNAIS', 12, SANS, 700, 'start', 'var(--ink)', track=.1))
    sy = lo + 82
    o.append(f'<path class="road thin" d="M760 {sy}H1000"/><path class="re" d="M1000 {sy}C1080 {sy} {STF - 20} {CY + 60} {STF - 6} {CY + 12}"/>')
    s.add(35, 880, sy, 'below')
    o.append(t(760, sy - 12, 'VIII · NOS ESTADOS', 12, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(1084, sy - 6, 'RE', 12, MONO, 600, 'start', 'var(--conc)')
             + t(1150, lo + 6, 'RE', 12, MONO, 600, 'start', 'var(--conc)'))
    # the court and the decision
    o.append(f'<circle class="court" cx="{STF}" cy="{CY}" r="14"/><circle class="court-in" cx="{STF}" cy="{CY}" r="5"/>'
             + t(STF - 4, CY - 24, 'STF', 13, SANS, 700, 'end', 'var(--dif)', track=.14)
             + f'<path class="road conc" d="M{STF + 14} {CY}H{W - 24}"/>')
    s.add(34, STF + 62, CY, 'below')
    o.append(t(STF + 30, CY - 24, 'VII · A DECISÃO', 12, SANS, 700, 'start', 'var(--dif)', track=.1))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 30, 'Clique em qualquer parada para abrir a aula; a lista completa está abaixo.', 16.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="As duas vias: do tronco dos fundamentos, o controle se divide '
            f'em preventivo e repressivo, e o repressivo em concentrado e difuso; as duas vias se encontram no STF. Cada aula é uma parada numerada.">'
            + ''.join(o) + ''.join(s.svg) + idle + does_lines(rows, 40, H - 48) + ''.join(s.hz) + '</svg>')


def build_phone(rows):
    W, CX = 360, 180
    s, o = Stops(rows, phone=True), []
    y = 30
    o.append(U(CX + 16, y, 'A CONSTITUIÇÃO', 'a régua de todo o curso'))
    o.append(f'<path class="ruler" d="M{CX - 18} {y - 8}H{CX + 18}"/>')
    y0 = y - 8
    y += 40
    for n in range(1, 8):
        s.add(n, CX, y, 'right' if n % 2 else 'left')
        y += 30
    o.append(t(CX - 26, y0 + 70, 'I · FUNDAMENTOS', 11.5, SANS, 700, 'end', 'var(--ink)', track=.1))
    s.add(8, CX, y, 'right', 'ring')
    o.append(t(CX - 16, y + 4, 'II · TEORIAS', 11.5, SANS, 700, 'end', 'var(--ink)', track=.1))
    y += 40
    o.append(f'<path class="spur" d="M{CX} {y - 16}C{CX} {y} {CX + 40} {y} {CX + 70} {y + 2}"/><path class="stopbar" d="M{CX + 76} {y - 10}V{y + 14}"/>')
    s.add(9, CX + 52, y + 1, 'above')
    o.append(t(CX + 86, y + 6, 'PREVENTIVO', 11.5, SANS, 700, 'start', 'var(--conc)', track=.1))
    y += 34
    s.add(10, CX, y, 'left')
    o.append(t(CX + 14, y + 4, 'III · REPRESSIVO', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    y += 32
    s.add(11, CX, y, 'left')
    y += 30
    s.add(12, CX, y, 'left')
    o.append(t(CX + 14, y - 11, 'IV · SISTEMAS', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    o.append(f'<path class="road" d="M{CX} {y0}V{y + 10}"/>')
    fork = y + 10
    LX, RX = 50, 310
    top = fork + 60
    # three lanes: concentrated (left), techniques (middle), diffuse (right)
    o.append(t(LX - 10, top - 14, 'CONCENTRADO', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1)
             + t(RX + 10, top - 14, 'DIFUSO', 11.5, SANS, 700, 'end', 'var(--ink)', track=.1))
    yy = top + 26
    o.append(t(LX + 14, yy - 14, 'VI · ADI', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    for n in range(20, 30):
        yy += 32
        s.add(n, LX, yy, 'right')
    for n, lab in ((30, 'ADC'), (31, 'ADO · MI'), (32, 'ADPF'), (33, 'INTERVENÇÃO')):
        yy += 32
        s.add(n, LX, yy, 'right')
        o.append(t(LX + 38, yy + 4.5, lab, 11, SANS, 700, 'start', 'var(--dif)', track=.08))
    bottom = yy + 40
    my = top + 56
    o.append(t(CX - 20, my - 18, 'V · TÉCNICAS', 11.5, SANS, 700, 'middle', 'var(--ink)', track=.1))
    o.append(f'<path class="band" d="M{CX - 20} {my - 6}V{my + 6 * 42 + 6}"/>')
    for k, n in enumerate(range(13, 20)):
        s.add(n, CX - 20, my + k * 42, 'right')
    o.append(t(RX - 14, top + 130, 'IX · TRIBUNAIS', 11.5, SANS, 700, 'end', 'var(--ink)', track=.1))
    s.add(36, RX, top + 150, 'left')
    o.append(f'<path class="road thin" d="M{RX - 50} {top + 250}V{top + 330}"/>'
             f'<path class="re" d="M{RX - 50} {top + 330}C{RX - 50} {bottom - 20} {CX + 20} {bottom} {CX + 8} {bottom + 22}"/>')
    s.add(35, RX - 50, top + 290, 'left')
    o.append(t(RX - 62, top + 254, 'VIII · ESTADOS', 11, SANS, 700, 'end', 'var(--ink)', track=.08))
    stf = bottom + 30
    o.append(f'<path class="road conc" d="M{CX} {fork}C{CX} {fork + 40} {LX} {top - 40} {LX} {top}V{bottom}C{LX} {stf - 20} {CX - 30} {stf} {CX - 14} {stf}"/>'
             f'<path class="road" d="M{CX} {fork}C{CX} {fork + 40} {RX} {top - 40} {RX} {top}V{bottom}C{RX} {stf - 20} {CX + 30} {stf} {CX + 14} {stf}"/>'
             f'<circle class="court" cx="{CX}" cy="{stf}" r="14"/><circle class="court-in" cx="{CX}" cy="{stf}" r="5"/>'
             + t(CX + 22, stf - 16, 'STF', 13, SANS, 700, 'start', 'var(--dif)', track=.14)
             + f'<path class="road conc" d="M{CX} {stf + 14}V{stf + 80}"/>')
    s.add(34, CX, stf + 56, 'right')
    o.append(t(CX - 14, stf + 60, 'VII · DECISÃO', 11.5, SANS, 700, 'end', 'var(--dif)', track=.1))
    H = stf + 96
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="As duas vias do controle de constitucionalidade; cada aula é uma parada numerada.">'
            + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>')


CSS = """
.vias-svg { display: block; width: 100%; height: auto; overflow: visible; }
.vias-fig { margin: 0; }
.vias-fig .road { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linecap: round; }
.vias-fig .road.conc { stroke: var(--dif); }
.vias-fig .road.thin { stroke-width: 1.3; }
.vias-fig .ruler, .vias-fig .brace, .vias-fig .stopbar { fill: none; stroke: var(--ink); stroke-width: 1; }
.vias-fig .brace { stroke: var(--dif); }
.vias-fig .stopbar { stroke: var(--conc); stroke-width: 1.8; }
.vias-fig .spur { fill: none; stroke: var(--conc); stroke-width: 1.5; }
.vias-fig .spur.conc { stroke: var(--dif); stroke-width: 1.3; }
.vias-fig .band { fill: none; stroke: var(--ink-2); stroke-width: 1.2; stroke-dasharray: 2 5; stroke-linecap: round; }
.vias-fig .re { fill: none; stroke: var(--conc); stroke-width: 1.2; stroke-dasharray: 4 4; }
.vias-fig .court { fill: var(--paper); stroke: var(--dif); stroke-width: 2; }
.vias-fig .court-in { fill: var(--dif); }
.vias-fig .stop { fill: var(--paper); stroke: var(--ink); stroke-width: 1.6; transition: fill .15s ease, stroke .15s ease; }
.vias-fig .ring .stop { stroke-width: 2.6; }
.vias-fig .sn { transition: fill .15s ease; }
.vias-fig .hit { fill: transparent; }
.vias-fig a.hz { cursor: pointer; }
.vias-fig a.hz:focus { outline: none; }
.vias-fig a.hz:focus-visible .hit { stroke: var(--dif); stroke-width: 1.5; }
.vias-fig .does, .vias-fig .idle { transition: opacity .16s ease; }
.vias-fig .does { opacity: 0; }
.vias-fig[data-on] .idle { opacity: 0; }
@media (prefers-reduced-motion: reduce) { .vias-fig * { transition: none !important; } }
""" + ''.join(
    f'.vias-fig[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop{{fill:var(--dif);stroke:var(--dif)}}\n'
    f'.vias-fig[data-on="{n:02d}"] .st[data-n="{n:02d}"] .sn{{fill:var(--dif);font-weight:700}}\n'
    f'.vias-fig[data-on="{n:02d}"] .does[data-n="{n:02d}"]{{opacity:1}}\n' for n in range(1, 37))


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
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CSS, 'map': True}
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the two roads in {DATA.name}')


if __name__ == '__main__':
    main()
