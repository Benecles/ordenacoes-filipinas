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
    return f'Aula {r.get("num") or format(r["n"], "02d")}: {r["title"]}. {r["does"]} {r["min"]} min de leitura.'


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


class Marks:
    """Numbered medallions: a ring with the lesson number inside, an optional italic name, a link."""
    def __init__(self, rows):
        self.rows, self.svg, self.hz = rows, [], []

    def add(self, n, x, y, label=None, anchor='start', blue=False, r=10.5):
        row = self.rows[n]
        lab = ''
        if label:
            lx = x + r + 6 if anchor == 'start' else x - r - 6 if anchor == 'end' else x
            ly = y + 5 if anchor != 'middle' else y + r + 18
            lab = t(lx, ly, label, 15.5, SERIF, 400, anchor, 'var(--ink)', italic=True, cls='sl')
        self.svg.append(f'<g class="st{" blue" if blue else ""}" data-n="{n:02d}"><circle class="stop mk" cx="{num(x)}" cy="{num(y)}" r="{r}"/>'
                        + t(x, y + 3.8, row.get('num') or f'{n:02d}', 10.5, MONO, 600, 'middle', 'var(--dif)' if blue else 'var(--ink)', cls='sn') + lab + '</g>')
        w = (len(label) * 7.6 + r + 10) if label else 0
        hx = x - r - 3 - (w if anchor == 'end' else 0)
        self.hz.append(f'<a class="hz" href="{row["href"]}" data-n="{n:02d}" aria-label="{esc(aria(row))}"><desc>Aula {row.get("num") or format(n, "02d")} · {esc(row["title"])}</desc>'
                       f'<rect class="hit" x="{num(hx)}" y="{num(y - r - 3)}" width="{num(2 * r + 6 + w)}" height="{num(2 * r + 6)}"/></a>')


ADI = ['cabimento', 'a petição', 'legitimados', 'pertinência', 'o rito', 'a cautelar', 'o que volta', 'plenário virtual',
       'desde quando', 'eficácia']
OTHER = [(30, 'ADC'), (31, 'ADO · MI'), (32, 'ADPF'), (33, 'intervenção')]


def build_desktop(rows):
    """The court as a building: the Constitution is the bedrock, the direct actions are the colonnade the law walks
    straight into, today's techniques are the frieze, the decision sits in the pediment; the diffuse road is the long
    stair a single case climbs from a judge to the Supreme Court; the states have their own small temple."""
    W, H = 1300, 600
    m, o = Marks(rows), []
    PB, AX, AY, X0, X1 = 190, 705, 84, 420, 990          # pediment base, apex, temple width
    # bedrock: the Constitution, with the foundations in it
    o.append(f'<path class="ground" d="M40 492H1270"/><path class="rock" d="'
             + ''.join(f'M{x} 500l14 22' for x in range(44, 1222, 22)) + '"/>')
    o.append(t(40, 554, 'A CONSTITUIÇÃO', 12.5, SANS, 700, 'start', 'var(--ink)', track=.12)
             + t(178, 554, 'a rocha: tudo se mede por ela', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append(t(430, 554, 'I · FUNDAMENTOS', 12, SANS, 700, 'start', 'var(--ink-2)', track=.1))
    for i, n in enumerate(range(1, 8)):
        m.add(n, 572 + 36 * i, 549)
    # steps, columns, frieze, pediment
    o.append(''.join(f'<path class="step" d="M{X0 - 10 - 14 * k} {444 + 16 * k}h{X1 - X0 + 20 + 28 * k}v16h-{X1 - X0 + 20 + 28 * k}z"/>' for k in range(3)))
    cols = [462 + 36 * i for i in range(10)] + [846 + 38 * k for k in range(4)]
    for k, x in enumerate(cols):
        n = 20 + k
        name = ADI[k] if k < 10 else OTHER[k - 10][1]
        conc = ' adi' if k < 10 else ' act'
        o.append(f'<g class="col{conc}"><path d="M{x - 13} 228h26v8h-26z"/><path d="M{x - 9} 236V436"/><path d="M{x + 9} 236V436"/>'
                 f'<path d="M{x - 12} 436h24v8h-24z"/></g>'
                 f'<text class="shaft" transform="translate({x + 4.5} 428) rotate(-90)" style="font-family:{SERIF};font-size:12.5px;font-style:italic;fill:var(--ink-2)">{esc(name)}</text>')
        m.add(n, x, 254, blue=True, r=9.5)
    o.append(f'<path class="frieze" d="M{X0} {PB}H{X1}V228H{X0}Z"/>'
             f'<path class="pediment" d="M{X0 - 14} {PB}L{AX} {AY}L{X1 + 14} {PB}Z"/>')
    for i, n in enumerate(range(13, 20)):
        m.add(n, 470 + 78 * i, 209)
    o.append(t(AX, 170, 'SUPREMO TRIBUNAL FEDERAL', 13, SANS, 700, 'middle', 'var(--dif)', track=.22))
    m.add(34, AX, 130)
    o.append(t(AX + 18, 135, 'VII · a decisão', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append(t(X0 - 26, 204, 'V · TÉCNICAS ATUAIS', 12, SANS, 700, 'end', 'var(--ink)', track=.1)
             + t(X0 - 26, 222, 'o que o tribunal faz hoje', 15.5, SERIF, 400, 'end', 'var(--ink-2)', italic=True)
)
    # the law, and how it reaches the colonnade
    o.append('<path class="doc draft" d="M60 300h34l10 10v46h-44z"/><path class="doc" d="M176 300h34l10 10v46h-44z"/>'
             '<path class="doc-l" d="M184 318h26M184 328h26M184 338h18"/>'
             '<path class="stopbar" d="M136 292V364"/><path class="draftline" d="M110 330H130"/>')
    m.add(9, 136, 384)
    o.append(t(96, 268, 'PREVENTIVO', 12, SANS, 700, 'middle', 'var(--conc)', track=.1)
             + t(96, 287, 'a lei ainda não existe', 15.5, SERIF, 400, 'middle', 'var(--ink-2)', italic=True))
    m.add(10, 198, 384)
    m.add(8, 198, 420, 'nula desde o começo?', 'start')
    o.append(t(232, 296, 'A LEI', 12, SANS, 700, 'start', 'var(--ink)', track=.12)
             + t(232, 314, 'já existe: quem a controla?', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append(f'<path class="road conc" d="M226 340H{cols[0] - 16}"/><path class="tip" d="M{cols[0] - 24} 334l8 6l-8 6"/>'
             + t(258, 364, 'CONCENTRADO', 12, SANS, 700, 'start', 'var(--dif)', track=.1)
             + t(258, 382, 'VI · ações diretas', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # where the two systems came from
    for (cx, yr, who, how) in ((96, '1803', 'Marbury, EUA', 'difuso'), (286, '1920', 'Kelsen, Áustria', 'concentrado')):
        o.append(f'<circle class="medal" cx="{cx}" cy="110" r="30"/><circle class="medal in" cx="{cx}" cy="110" r="25"/>'
                 + t(cx, 116, yr, 16, SERIF, 500, 'middle', 'var(--ink)')
                 + t(cx, 162, who, 12, MONO, 500, 'middle', 'var(--ink-2)')
                 + t(cx, 180, how, 15, SERIF, 400, 'middle', 'var(--dif)' if how == 'concentrado' else 'var(--ink)', italic=True))
    o.append(t(191, 58, 'IV · SISTEMAS', 12, SANS, 700, 'middle', 'var(--ink)', track=.1)
             + '<path class="lead" d="M130 110H252"/>')
    m.add(11, 191, 110)
    m.add(12, 152, 208, 'o Brasil cumula os dois', 'middle')
    # the states' own temple, which answers to the Supreme Court by RE
    sx = 1172
    o.append(f'<path class="small" d="M{sx - 62} 124L{sx} 92L{sx + 62} 124Z M{sx - 56} 124h112v8h-112z M{sx - 62} 176h124v8h-124z'
             + ''.join(f'M{sx + dx - 5} 132V176M{sx + dx + 5} 132V176' for dx in (-36, 0, 36)) + '"/>')
    m.add(35, sx - 18, 154)
    o.append(t(sx, 206, 'VIII · NOS ESTADOS', 12, SANS, 700, 'middle', 'var(--ink)', track=.1)
             + t(sx, 224, 'o TJ e a Constituição estadual', 15, SERIF, 400, 'middle', 'var(--ink-2)', italic=True)
             + f'<path class="re" d="M{sx - 70} 150C1060 150 1030 160 {X1 + 16} 178"/>'
             + t(1066, 142, 'RE', 12, MONO, 600, 'middle', 'var(--conc)'))
    # the diffuse stair: one case climbs, judge by judge
    st = 'M1270 492' + ''.join('h-28v-24' for _ in range(8))
    o.append(f'<path class="stair" d="{st}"/><path class="re" d="M1046 300C1030 300 1012 288 {X1 + 8} 276"/>'
             + t(1032, 276, 'RE', 12, MONO, 600, 'middle', 'var(--conc)'))
    o.append('<circle class="case" cx="1270" cy="484" r="5"/>' + t(1270, 516, 'um caso', 15, SERIF, 400, 'end', 'var(--ink)', italic=True))
    o.append('<circle class="landing" cx="1200" cy="420" r="3.5"/>' + t(1210, 412, 'juiz', 15, SERIF, 400, 'start', 'var(--ink)', italic=True))
    o.append('<circle class="landing" cx="1144" cy="372" r="3.5"/>' + t(1154, 364, 'tribunal', 15, SERIF, 400, 'start', 'var(--ink)', italic=True))
    m.add(36, 1088, 324)
    o.append(t(1040, 424, 'IX · DIFUSO', 12, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(1040, 442, 'um caso de cada vez', 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 10, 'Passe o cursor em qualquer número para ver a aula; a lista completa está abaixo.', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O tribunal: a Constituição é a rocha; as ações diretas são a colunata '
            f'por onde a lei entra direto no Supremo; as técnicas atuais são o friso; a decisão fica no frontão. O controle difuso é a escada '
            f'que um caso sobe, de juiz em juiz, até o STF; os estados têm seu próprio templo. Cada aula é um número.">'
            + ''.join(o) + ''.join(m.svg) + idle + does_lines(rows, 40, H - 34) + ''.join(m.hz) + '</svg>')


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
.vias-fig .ground { fill: none; stroke: var(--ink); stroke-width: 2; }
.vias-fig .rock { fill: none; stroke: var(--ink-2); stroke-width: .8; opacity: .55; }
.vias-fig .step, .vias-fig .frieze, .vias-fig .pediment, .vias-fig .col path, .vias-fig .small, .vias-fig .doc { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; stroke-linejoin: round; }
.vias-fig .col.adi path, .vias-fig .col.act path { stroke: var(--dif); }
.vias-fig .col.act path { stroke-width: 2; }
.vias-fig .pediment { stroke-width: 2; }
.vias-fig .doc.draft { stroke-dasharray: 3 3; stroke: var(--ink-2); }
.vias-fig .doc-l, .vias-fig .lead, .vias-fig .draftline { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .lead { stroke-dasharray: 1 4; }
.vias-fig .tip { fill: none; stroke: var(--dif); stroke-width: 2; stroke-linejoin: round; }
.vias-fig .medal { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .medal.in { stroke-width: .8; stroke: var(--ink-2); }
.vias-fig .stair { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linejoin: round; }
.vias-fig .case { fill: var(--ink); }
.vias-fig .landing { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; }
.vias-fig .stop.mk { stroke-width: 1.3; }
.vias-fig .st.blue .stop.mk { stroke: var(--dif); }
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
    f'.vias-fig[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop.mk+.sn{{fill:var(--paper)}}\n'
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
