#!/usr/bin/env python3
"""Teoria do Delito front: the course as one sieve, "o crivo".

  object   the fact runs left to right through four gates (conduta, tipicidade, ilicitude, culpabilidade). Each gate
           can stop it: an orange drop under the gate says what the fact becomes there (no action, atypical, justified,
           not culpable). What passes all four is a crime, and the line then splits into the people who answer for it
           (autor, coautor, partícipe). Through tipicidade the line runs as two strands, objective (ink) and subjective
           (blue), which meet again at the gate.
  facts    each lesson stands on a stem at the gate it studies, in syllabus order; P1 | P2 is an orange cut where the
           syllabus splits the exams (after Aula 07). Hover or focus lights the lesson and writes what it trains you to
           do on the line below the drawing.
  hand     ink hairlines, the line at 2px; blue for what qualifies the fact, orange only where it stops; no boxes.
usage: delito_front.py   (rewrites the drawing in tools/fronts/data/teoria-do-delito.json; then run front.py)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, esc, num, wrap  # noqa: E402  (one hand for every front)

SLUG = 'teoria-do-delito'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'

SHORT = {1: 'Arquitetura do delito', 2: 'Conduta', 3: 'Tipicidade objetiva', 4: 'Dolo', 5: 'Erro de tipo',
         6: 'Culpa e preterdolo', 7: 'Nexo causal', 8: 'Tentativa', 9: 'Antijuridicidade',
         10: 'Limites das justificantes', 11: 'Culpabilidade', 12: 'Imputabilidade', 13: 'Exigibilidade',
         14: 'Autoria e domínio do fato', 15: 'Participação'}
OBJ, SUBJ = {3, 7, 8}, {4, 5, 6}          # which strand of the tipicidade stretch each lesson studies
# gate: (name, exit, last lesson before it)
GATES = [('CONDUTA', 'não há ação', 2), ('TIPICIDADE', 'fato atípico', 8),
         ('ILICITUDE', 'fato justificado', 10), ('CULPABILIDADE', 'sem culpabilidade', 13)]
CUT_AFTER = 7                              # P1 covers Aulas 01–07
PEOPLE = [('autor', -34), ('coautor', 0), ('partícipe', 34)]


def lesson_rows(data):
    rows = []
    for u in data['units']:
        for l in u['lessons']:
            if l.get('complementary'):
                continue
            n = len(rows) + 1
            rows.append({'n': n, 'href': l['href'], 'title': l['title'], 'short': SHORT[n],
                         'does': l['reg']['does'], 'min': front._minutes(SLUG, l['href']) or 50})
    assert len(rows) == 15, len(rows)
    return rows


def aria(r):
    return f'Aula {r["n"]:02d}: {r["title"]}. {r["does"]} {r["min"]} min de leitura.'


def it(n, inner, cls=''):
    return f'<g class="it {cls}" data-n="{n}">{inner}</g>'


def layout(step, gate_gap, x0):
    """x of every lesson, every gate and the crime point."""
    xs, gates, x = {}, [], x0
    ends = {g[2]: g for g in GATES}
    for n in range(1, 16):
        xs[n] = x
        if n in ends:
            gates.append((x + gate_gap / 2, *ends[n]))
            x += gate_gap
            if n == 13:
                crime = x + gate_gap * .45
                x += gate_gap * 1.1
        else:
            x += step
    return xs, gates, crime


def build_desktop(rows):
    """The sieve itself: a funnel of four screens, the fact poured in at the top, what each screen holds back sliding
    out to the right, and the crime falling from the spout into the people who answer for it."""
    W, H = 1100, 590
    TOP, BOT = 74, 404                       # rim and last screen
    L0, R0, L1, R1 = 270, 830, 430, 670      # funnel walls at the rim and at the last screen
    xl = lambda y: L0 + (L1 - L0) * (y - TOP) / (BOT - TOP)
    xr = lambda y: R0 - (R0 - R1) * (y - TOP) / (BOT - TOP)
    BANDS = [(TOP, 144), (144, 266), (266, 336), (336, BOT)]   # one band per screen, tipicidade the deepest
    R = {r['n']: r for r in rows}
    o, marks, hz = [], [], []
    # the grains of the fact, poured in
    grains = [(330, 30), (372, 50), (408, 22), (446, 44), (488, 28), (520, 56), (556, 36), (596, 20), (630, 48),
              (668, 30), (704, 52), (742, 26), (770, 46), (452, 62), (612, 64)]
    o.append(''.join(f'<circle class="grain" cx="{x}" cy="{y}" r="3"/>' for x, y in grains))
    o.append(t(L0 - 24, 40, 'O FATO', 13, SANS, 700, 'end', 'var(--ink)', track=.12)
             + t(L0 - 24, 62, 'o que aconteceu?', 16, SERIF, 400, 'end', 'var(--ink-2)', italic=True))
    # the funnel walls and spout
    o.append(f'<path class="wall" d="M{L0} {TOP}L{L1} {BOT}L{530} {BOT + 30}V{BOT + 40}M{R0} {TOP}L{R1} {BOT}L{570} {BOT + 30}V{BOT + 40}"/>')
    o.append(f'<path class="rim" d="M{L0 - 14} {TOP}H{R0 + 14}"/>')
    for k, ((y0, y1), (name, out, last)) in enumerate(zip(BANDS, GATES)):
        first = GATES[k - 1][2] + 1 if k else 1
        ns = ' '.join(f'{n:02d}' for n in range(first, last + 1))
        a, b = xl(y1), xr(y1)
        mesh = ''.join(f'M{num(x)} {y1}v6' for x in [a + 6 + 9 * i for i in range(int((b - a - 6) // 9))])
        caught = ''.join(f'<circle class="grain held" cx="{num(b - 22 - 13 * i)}" cy="{y1 - 4}" r="3"/>' for i in range(3 - k // 2))
        ex, ey = b + 92, y1 + 22
        g = (f'<path class="screen" d="M{num(a)} {y1}H{num(b)}"/><path class="mesh" d="{mesh}"/>{caught}'
             + t(xl((y0 + y1) / 2) - 26, (y0 + y1) / 2 + 5, name, 14, SANS, 700, 'end', 'var(--dif)', track=.12)
             + f'<path class="exit" d="M{num(b + 4)} {y1 - 2}Q{num(b + 50)} {y1} {num(ex)} {ey}"/>'
             f'<circle class="grain out" cx="{num(b + 46)}" cy="{y1 + 3}" r="3"/>'
             + t(ex + 10, ey + 6, out, 17, SERIF, 400, 'start', 'var(--conc)', italic=True))
        o.append(it(ns, g))
    # tipicidade holds two halves: what happened outside, and what the agent knew and wanted
    mid = 556
    o.append(f'<path class="divide" d="M{mid} {BANDS[1][0] + 8}V{BANDS[1][1] - 6}"/>'
             + t(mid - 12, BANDS[1][0] + 20, 'tipo objetivo', 14, SERIF, 400, 'end', 'var(--ink-2)', italic=True)
             + t(mid + 12, BANDS[1][0] + 20, 'tipo subjetivo', 14, SERIF, 400, 'start', 'var(--dif)', italic=True))
    # each lesson sits in the screen it studies
    POS = {1: (314, 112), 2: (560, 112),
           3: (374, 190), 7: (374, 218), 8: (374, 246),
           4: (580, 190), 5: (580, 218), 6: (580, 246),
           9: (414, 288), 10: (414, 316),
           11: (434, 358), 12: (434, 386), 13: (574, 358)}
    def mark(n, x, y, anchor='start', blue=False):
        r = R[n]
        nx = x + 16 if anchor == 'start' else x - 16
        marks.append(it(f'{n:02d}', f'<circle class="mk{" subj" if blue else ""}" cx="{x}" cy="{y}" r="10.5"/>'
                        + t(x, y + 4, f'{n:02d}', 10.5, MONO, 600, 'middle', 'var(--dif)' if blue else 'var(--ink)', cls='lab-n')
                        + t(nx, y + 5, r['short'].lower() if n != 1 else 'arquitetura do delito', 16, SERIF, 400, anchor, 'var(--ink)', cls='lab-t'), 'tg'))
        w = len(r['short']) * 8 + 30
        hx = x - 14 if anchor == 'start' else x - w + 14
        hz.append(f'<a class="hz" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}"><desc>Aula {n:02d} · {esc(r["title"])}</desc>'
                  f'<rect class="hit" x="{num(hx)}" y="{y - 14}" width="{w}" height="28"/></a>')
    for n, (x, y) in POS.items():
        mark(n, x, y, blue=n in SUBJ)
    # the crime falls from the spout, and splits into the people who answer for it
    cy = BOT + 58
    o.append(f'<path class="neck" d="M550 {BOT + 40}V{cy - 7}"/><circle class="crime" cx="550" cy="{cy}" r="7"/>'
             + t(572, cy + 5, 'CRIME', 14, SANS, 700, 'start', 'var(--dif)', track=.14)
             + t(640, cy + 5, 'típico, ilícito, culpável', 17, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    fy = cy + 62
    fan = []
    for who, fx in (('autor', 470), ('coautor', 550), ('partícipe', 630)):
        cls = 'line' + (' acc' if who == 'partícipe' else '')
        fan.append(f'<path class="{cls}" d="M550 {cy + 7}C550 {cy + 34} {fx} {fy - 30} {fx} {fy}"/><circle class="person" cx="{fx}" cy="{fy}" r="4"/>'
                   + t(fx, fy + 24, who, 17, SERIF, 400, 'middle', 'var(--ink)', italic=True))
    o.append(it('14 15', ''.join(fan)))
    mark(14, 420, fy - 26, 'end')
    mark(15, 680, fy - 26)
    o.append(t(W - 24, 40, 'P1 · aulas 01 a 07', 12, MONO, 500, 'end', 'var(--conc)')
             + t(W - 24, 60, 'P2 · aulas 08 a 15', 12, MONO, 500, 'end', 'var(--conc)'))
    does = []
    for r in rows:
        n = r['n']
        does.append(f'<g class="does" data-n="{n:02d}" aria-hidden="true">'
                    + t(24, H - 34, f'AULA {n:02d} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, 'start', 'var(--dif)', track=.06)
                    + t(24, H - 10, r['does'], 16.5, SERIF, 400, 'start', 'var(--ink)', italic=True) + '</g>')
    idle = ('<g class="idle" aria-hidden="true">' + t(24, H - 10, 'Nullum crimen, nulla poena sine praevia lege', 16.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
            + t(352, H - 10, 'CP, art. 1º', 11.5, MONO, 400, 'start', 'var(--ink-2)') + '</g>')
    return (f'<svg class="crivo-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O crivo: o fato cai por quatro telas, '
            f'conduta, tipicidade, ilicitude e culpabilidade; cada tela pode retê-lo; o que passa por todas é crime e se reparte entre '
            f'autor, coautor e partícipe. As quinze aulas ficam na tela que estudam.">'
            + ''.join(o) + ''.join(marks) + idle + ''.join(does) + ''.join(hz) + '</svg>')


def build_phone(rows):
    W, LX, TX = 360, 34, 64
    o, y = [], 40
    o.append(t(LX - 12, 22, 'O FATO', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(LX + 46, 22, 'o que aconteceu?', 14, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append(f'<circle class="dot" cx="{LX}" cy="{y}" r="4"/>')
    seg_start, rows_svg = y, []
    ends = {g[2]: g for g in GATES}
    split = None
    for r in rows[:13]:
        n = r['n']
        if n == 3:
            split = y - 10
        if n == CUT_AFTER + 1:
            o.append(f'<path class="cut" d="M{LX - 14} {y - 4}L{LX + 14} {y - 16}"/>'
                     + t(W - 4, y - 6, 'P1 | P2', 11.5, MONO, 600, 'end', 'var(--conc)'))
            y += 14
        y += 30
        cx = LX + (-6 if n in OBJ else 6 if n in SUBJ else 0)
        rows_svg.append(it(f'{n:02d}', f'<circle class="dot{" subj" if n in SUBJ else ""}" cx="{cx}" cy="{y - 5}" r="3"/>'
                           f'<path class="stem" d="M{cx + 5} {y - 5}H{TX - 6}"/>'
                           + t(TX, y - 12, f'AULA {n:02d}', 11, SANS, 700, 'start', 'var(--ink-2)', track=.1, cls='lab-n')
                           + t(TX, y + 7, r['short'], 17, SERIF, 500, 'start', 'var(--ink)', cls='lab-t'), 'tg')
                        + f'<a class="hz" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}">'
                          f'<rect class="hit" x="0" y="{y - 30}" width="{W}" height="44"/></a>')
        y += 14
        if n in ends:
            gname, out, _ = ends[n]
            y += 22
            if n == 8:
                o.append(f'<path class="line" d="M{LX} {split}C{LX} {split + 14} {LX - 6} {split + 10} {LX - 6} {split + 24}V{y - 34}C{LX - 6} {y - 20} {LX} {y - 24} {LX} {y - 10}"/>'
                         f'<path class="line subj" d="M{LX} {split}C{LX} {split + 14} {LX + 6} {split + 10} {LX + 6} {split + 24}V{y - 34}C{LX + 6} {y - 20} {LX} {y - 24} {LX} {y - 10}"/>')
                o.append(f'<path class="line" d="M{LX} {seg_start}V{split}"/>')
                o.append(t(W - 4, split + 112, 'tipo objetivo', 14, SERIF, 400, 'end', 'var(--ink)', italic=True)
                         + t(W - 4, split + 130, 'tipo subjetivo', 14, SERIF, 400, 'end', 'var(--dif)', italic=True))
            else:
                o.append(f'<path class="line" d="M{LX} {seg_start}V{y}"/>')
            o.append(f'<path class="gate" d="M{LX - 22} {y - 4}H{LX + 22}M{LX - 22} {y + 4}H{LX + 22}"/>'
                     + t(TX, y + 4, gname, 11.5, SANS, 700, 'start', 'var(--dif)', track=.1)
                     + t(TX + len(gname) * 9 + 14, y + 4, f'ou: {out}', 15, SERIF, 400, 'start', 'var(--conc)', italic=True))
            seg_start = y
            y += 6
            if n == 3:
                pass
    # crime, then the two lessons on who answers for it, then the split into the people
    y += 26
    o.append(f'<path class="line" d="M{LX} {seg_start}V{y}"/><circle class="dot solid" cx="{LX}" cy="{y}" r="5"/>'
             + t(TX, y + 5, 'CRIME', 12.5, SANS, 700, 'start', 'var(--dif)', track=.14)
             + t(TX + 62, y + 5, 'típico, ilícito, culpável', 14, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    seg_start = y
    y += 6
    for r in rows[13:]:
        n = r['n']
        y += 44
        rows_svg.append(it(f'{n:02d}', f'<circle class="dot" cx="{LX}" cy="{y - 5}" r="3"/><path class="stem" d="M{LX + 5} {y - 5}H{TX - 6}"/>'
                           + t(TX, y - 12, f'AULA {n:02d}', 11, SANS, 700, 'start', 'var(--ink-2)', track=.1, cls='lab-n')
                           + t(TX, y + 7, r['short'], 17, SERIF, 500, 'start', 'var(--ink)', cls='lab-t'), 'tg')
                        + f'<a class="hz" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}">'
                          f'<rect class="hit" x="0" y="{y - 30}" width="{W}" height="44"/></a>')
    y += 16
    o.append(f'<path class="line" d="M{LX} {seg_start}V{y}"/>')
    end_y = y + 70
    fan = []
    for who, ex in (('autor', LX), ('coautor', 170), ('partícipe', 300)):
        cls = 'line' + (' acc' if who == 'partícipe' else '')
        fan.append(f'<path class="{cls}" d="M{LX} {y}C{LX} {y + 40} {ex} {end_y - 40} {ex} {end_y}"/>'
                   f'<circle class="dot" cx="{ex}" cy="{end_y}" r="3"/>'
                   + t(ex, end_y + 22, who, 15, SERIF, 400, 'middle' if ex != LX else 'start', 'var(--ink)', italic=True))
    o.append(it('14 15', ''.join(fan)))
    H = end_y + 34
    return (f'<svg class="crivo-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O crivo: o fato desce por quatro filtros; o que passa por todos é crime.">'
            + ''.join(o) + ''.join(rows_svg) + '</svg>')


CSS = """
.crivo-svg { display: block; width: 100%; height: auto; overflow: visible; }
.crivo-fig { margin: 0; }
.crivo-fig .line { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linecap: round; }
.crivo-fig .line.subj { stroke: var(--dif); }
.crivo-fig .line.acc { stroke-dasharray: 2 5; }
.crivo-fig .gate { fill: none; stroke: var(--ink); stroke-width: 1.3; }
.crivo-fig .exit { fill: none; stroke: var(--conc); stroke-width: 1.4; stroke-dasharray: 3 3; }
.crivo-fig .exit-tip, .crivo-fig .cut { fill: none; stroke: var(--conc); stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.crivo-fig .stem { fill: none; stroke: var(--ink); stroke-width: 1; }
.crivo-fig .dot { fill: var(--paper); stroke: var(--ink); stroke-width: 1.6; }
.crivo-fig .dot.subj { stroke: var(--dif); }
.crivo-fig .dot.solid { fill: var(--dif); stroke: var(--dif); }
.crivo-fig .wall { fill: none; stroke: var(--ink); stroke-width: 2.2; stroke-linejoin: round; }
.crivo-fig .rim { fill: none; stroke: var(--ink); stroke-width: 3; stroke-linecap: round; }
.crivo-fig .screen { fill: none; stroke: var(--ink); stroke-width: 1.4; }
.crivo-fig .mesh { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.crivo-fig .divide { fill: none; stroke: var(--ink-2); stroke-width: 1; stroke-dasharray: 2 4; }
.crivo-fig .grain { fill: var(--ink-2); }
.crivo-fig .grain.held { fill: var(--ink); }
.crivo-fig .grain.out { fill: var(--conc); }
.crivo-fig .neck { fill: none; stroke: var(--dif); stroke-width: 2; }
.crivo-fig .crime { fill: var(--dif); }
.crivo-fig .person { fill: var(--paper); stroke: var(--ink); stroke-width: 1.6; }
.crivo-fig .mk { fill: var(--paper); stroke: var(--ink); stroke-width: 1.3; }
.crivo-fig .mk.subj { stroke: var(--dif); }
.crivo-fig .hit { fill: transparent; }
.crivo-fig a.hz { cursor: pointer; }
.crivo-fig a.hz:focus { outline: none; }
.crivo-fig a.hz:focus-visible .hit { stroke: var(--dif); stroke-width: 1.5; }
.crivo-fig .it, .crivo-fig .does, .crivo-fig .idle { transition: opacity .16s ease; }
.crivo-fig .does { opacity: 0; }
.crivo-fig .lab-t, .crivo-fig .lab-n { transition: fill .16s ease; }
.phone-fig .tg:hover .lab-t { fill: var(--dif); }
@media (prefers-reduced-motion: reduce) { .crivo-fig * { transition: none !important; } }
""" + ''.join(
    (lambda S, n: (
        f'{S} .it:not([data-n~="{n}"]){{opacity:.22}}\n'
        f'{S} .tg[data-n="{n}"] .mk{{stroke-width:2.4}}\n'
        f'{S} .tg[data-n="{n}"] .lab-t{{fill:var(--dif)}}\n'
        f'{S} .tg[data-n="{n}"] .lab-n{{fill:var(--ink)}}\n'
        f'{S} .does[data-n="{n}"]{{opacity:1}}\n'
        f'{S} .idle{{opacity:0}}\n'))(f'.crivo-fig[data-on="{n:02d}"]', f'{n:02d}') for n in range(1, 16))


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    desk = ('<figure id="crivo" class="crivo-fig" aria-label="Mapa do curso">' + build_desktop(rows) + '</figure>'
            '<script>(function(){var f=document.getElementById("crivo");if(!f)return;'
            'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
            'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
            'f.addEventListener("pointerover",function(e){on(z(e));});f.addEventListener("pointerleave",function(){on("");});'
            'f.addEventListener("focusin",function(e){on(z(e));});f.addEventListener("focusout",function(){on("");});})();</script>')
    phone = '<figure class="crivo-fig phone-fig" aria-label="Mapa do curso">' + build_phone(rows) + '</figure>'
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CSS, 'map': True}
    data.pop('index', None)          # the register stays below the drawing
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the sieve in {DATA.name}')


if __name__ == '__main__':
    main()
