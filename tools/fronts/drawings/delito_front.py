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
    CY, H = 296, 500
    STEP, GAP, X0 = 68, 96, 128
    xs, gates, crime = layout(STEP, GAP, X0)
    fan_end = xs[15] + 70
    W = fan_end + 96
    split_a, split_b = xs[3] - 40, gates[1][0]
    o = []
    # the line: the fact enters, splits through tipicidade, meets again, splits into the people at the end
    o.append(f'<path class="line" d="M24 {CY}H{num(split_a)}"/>')
    o.append(f'<path class="line" d="M{num(gates[1][0])} {CY}H{num(crime)}"/>')
    sa, sb = split_a, split_b
    o.append(f'<path class="line" d="M{num(sa)} {CY}C{num(sa + 22)} {CY} {num(sa + 18)} {CY - 12} {num(sa + 40)} {CY - 12}'
             f'H{num(sb - 40)}C{num(sb - 18)} {CY - 12} {num(sb - 22)} {CY} {num(sb)} {CY}"/>')
    o.append(f'<path class="line subj" d="M{num(sa)} {CY}C{num(sa + 22)} {CY} {num(sa + 18)} {CY + 12} {num(sa + 40)} {CY + 12}'
             f'H{num(sb - 40)}C{num(sb - 18)} {CY + 12} {num(sb - 22)} {CY} {num(sb)} {CY}"/>')
    mid = (sa + sb) / 2
    o.append(t(mid - 8, CY + 36, 'tipo objetivo', 15, SERIF, 400, 'end', 'var(--ink)', italic=True)
             + t(mid, CY + 36, '·', 13.5, SERIF, 400, 'middle', 'var(--ink-2)')
             + t(mid + 8, CY + 36, 'tipo subjetivo', 15, SERIF, 400, 'start', 'var(--dif)', italic=True))
    o.append(t(24, CY - 16, 'O FATO', 12.5, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(24, CY + 28, 'o que aconteceu?', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append('<circle class="dot" cx="24" cy="%d" r="4"/>' % CY)
    # the gates and their exits
    for k, (gx, name, out, last) in enumerate(gates):
        first = GATES[k - 1][2] + 1 if k else 1
        g = (f'<path class="gate" d="M{num(gx - 4)} {CY - 26}V{CY + 26}M{num(gx + 4)} {CY - 26}V{CY + 26}"/>'
             f'<path class="exit" d="M{num(gx)} {CY + 34}V{CY + 74}"/><path class="exit-tip" d="M{num(gx - 4)} {CY + 69}L{num(gx)} {CY + 75}L{num(gx + 4)} {CY + 69}"/>'
             + t(gx, CY + 50, name, 12.5, SANS, 700, 'middle', 'var(--dif)', track=.1)
             + t(gx, CY + 98, out, 16, SERIF, 400, 'middle', 'var(--conc)', italic=True))
        o.append(it(' '.join(f'{n:02d}' for n in range(first, last + 1)), g))
    # P1 | P2
    cx = (xs[CUT_AFTER] + xs[CUT_AFTER + 1]) / 2
    o.append(f'<path class="cut" d="M{num(cx - 7)} {CY + 18}L{num(cx + 7)} {CY - 18}"/>'
             + t(cx, CY + 58, 'P1 | P2', 12.5, MONO, 600, 'middle', 'var(--conc)'))
    # the crime and the people who answer for it
    o.append(f'<circle class="dot solid" cx="{num(crime)}" cy="{CY}" r="5"/>'
             + t(crime, CY + 34, 'CRIME', 13.5, SANS, 700, 'middle', 'var(--dif)', track=.14)
             + t(crime - 22, CY + 56, 'típico, ilícito, culpável', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    fan = []
    for i, (who, dv) in enumerate(PEOPLE):
        cls = 'line' + (' acc' if who == 'partícipe' else '')
        fan.append(f'<path class="{cls}" d="M{num(crime)} {CY}C{num(crime + 60)} {CY} {num(fan_end - 90)} {CY + dv} {num(fan_end)} {CY + dv}"/>'
                   f'<circle class="dot" cx="{num(fan_end)}" cy="{CY + dv}" r="3.2"/>'
                   + t(fan_end + 10, CY + dv + 5, who, 16, SERIF, 400, 'start', 'var(--ink)', italic=True))
    o.append(it('14 15', ''.join(fan)))
    # the lessons: three tiers of tags on stems, each stem ending on the strand its lesson studies
    tags, does, hz = [], [], []
    TIER = [48, 122, 196]
    for r in rows:
        n, x = r['n'], xs[r['n']]
        stem_h = TIER[(n - 1) % 3]
        if n in OBJ:
            end, dot = CY - 15, f'<circle class="dot" cx="{num(x)}" cy="{CY - 12}" r="3"/>'
        elif n in SUBJ:
            end, dot = CY + 9, f'<circle class="dot subj" cx="{num(x)}" cy="{CY + 12}" r="3"/>'
        elif n >= 14:
            yy = CY - 7 if n == 14 else CY - 20
            end, dot = yy - 3, f'<circle class="dot" cx="{num(x)}" cy="{num(yy)}" r="3"/>'
        else:
            end, dot = CY - 3, f'<circle class="dot" cx="{num(x)}" cy="{CY}" r="3"/>'
        top = CY - stem_h
        lines = wrap(r['short'], 13)
        y = top - 4
        txt = []
        for ln in reversed(lines):
            txt.append(t(x, y, ln, 18, SERIF, 500, 'middle', 'var(--ink)', cls='lab-t'))
            y -= 20
        txt.append(t(x, y - 1, f'AULA {n:02d}', 12, SANS, 700, 'middle', 'var(--ink-2)', track=.1, cls='lab-n'))
        tags.append(it(f'{n:02d}', f'<path class="stem" d="M{num(x)} {top + 4}V{num(end)}"/>{dot}{"".join(txt)}', 'tg'))
        does.append(f'<g class="does" data-n="{n:02d}" aria-hidden="true">'
                    + t(24, H - 40, f'AULA {n:02d} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, 'start', 'var(--dif)', track=.06)
                    + t(24, H - 16, r['does'], 16.5, SERIF, 400, 'start', 'var(--ink)', italic=True) + '</g>')
        hz.append(f'<a class="hz" href="{r["href"]}" data-n="{n:02d}" aria-label="{esc(aria(r))}"><desc>Aula {n:02d} · {esc(r["title"])}</desc>'
                  f'<rect class="hit" x="{num(x - STEP / 2)}" y="0" width="{STEP}" height="{CY + 20}"/></a>')
    idle = ('<g class="idle" aria-hidden="true">' + t(24, H - 18, 'Nullum crimen, nulla poena sine praevia lege', 16.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
            + t(350, H - 18, 'CP, art. 1º', 11.5, MONO, 400, 'start', 'var(--ink-2)') + '</g>')
    return (f'<svg class="crivo-svg" viewBox="0 0 {num(W)} {H}" role="group" aria-label="O crivo: o fato passa por quatro filtros, '
            f'conduta, tipicidade, ilicitude e culpabilidade; cada filtro pode pará-lo; o que passa por todos é crime e se reparte entre '
            f'autor, coautor e partícipe. As quinze aulas ficam sobre o filtro que estudam.">'
            + ''.join(o) + ''.join(tags) + idle + ''.join(does) + ''.join(hz) + '</svg>')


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
        f'{S} .tg[data-n="{n}"] .stem{{stroke-width:1.8}}\n'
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
