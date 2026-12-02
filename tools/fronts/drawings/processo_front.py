#!/usr/bin/env python3
"""Processo Civil I front: the course as the path of the case file, "o caminho dos autos".

  object   one line, the procedure, from the petição inicial to the sentence. Early on, an orange drop where the judge
           can end it at once (improcedência liminar). People join it: the parties run as parallel strands
           (litisconsórcio), third parties come in on curves (assistência from above; denunciação and chamamento
           leave the defendant's side). Ticks mark acts and deadlines; the defendant's answer climbs in from below, and
           the reconvenção turns back against the author. After nulidades and estabilização, the saneamento is a ring;
           there the line forks: judge now (without or with the merits, also in part) or go on to the evidence, which
           leads to the sentence, the next semester's ground.
  facts    22 lessons as numbered stops, grouped by the syllabus's weeks; P1 | P2 cut after Aula 13; hover or focus
           writes the lesson's title and what it trains you to do.
  hand     ink hairlines, the line at 2px; blue for the author's line of the case and for decisions on the merits,
           orange only where the case ends without them; no boxes.
usage: processo_front.py   (rewrites the drawing in tools/fronts/data/processo-civil-i.json; then front.py)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, num  # noqa: E402
from controle_front import Stops, Marks, does_lines, U  # noqa: E402  (shared stop/hover kit)

SLUG = 'processo-civil-i'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'


def lesson_rows(data):
    rows = {}
    for u in data['units']:
        for l in u['lessons']:
            if l.get('complementary'):
                continue
            n = int(l['label'].split()[-1])     # file names drifted (aula-06-citacao.html is Aula 07); the label is the syllabus order
            rows[n] = {'n': n, 'href': l['href'], 'title': l['title'], 'does': (l.get('reg') or {}).get('does', ''),
                       'min': front._minutes(SLUG, l['href']) or 20}
    assert sorted(rows) == list(range(1, 23)), sorted(rows)
    return rows


def build_desktop(rows):
    """The courtroom, seen from above. The case walks in at the door and moves up the room through the four stages
    the course names: postulação at the parties' tables (Cecília against the workshop, the running case of Aula 01),
    organização at the bar where the judge sanitises the case, instrução at the evidence table in the middle, with the
    scale of who bears the doubt, and decisão at the bench. Third parties come in by the side doors; the cartório
    keeps acts and deadlines; two shortcuts reach the bench early (improcedência liminar, julgar já)."""
    W, H = 1300, 620
    m, o = Marks(rows), []
    L, R, T, B = 340, 960, 50, 570
    def lab(x, y, s, anchor='start', fill='var(--ink)', size=15.5):
        return t(x, y, s, size, SERIF, 400, anchor, fill, italic=True, cls='sl halo')
    # the room: walls, the entrance, two side doors
    o.append(f'<path class="wall" d="M{L} {T}H{R}V430M{R} 486V{B}H680M620 {B}H{L}V486M{L} 430V{T}"/>')
    o.append(t(650, B + 22, 'a causa entra', 14, SERIF, 400, 'middle', 'var(--ink-2)', italic=True))
    # the bench
    o.append(f'<path class="dais" d="M430 {T}V140H870V{T}"/><path class="desk" d="M540 96h220v28h-220z"/><circle class="seat" cx="650" cy="78" r="9"/>'
             + t(650, 115, 'JUIZ', 12, SANS, 700, 'middle', 'var(--ink)', track=.2))
    m.add(16, 400, 172, blue=False)
    m.add(17, 520, 172, blue=True)
    m.add(15, 690, 172)
    o.append(lab(416, 177, 'sem mérito', fill='var(--conc)') + lab(536, 177, 'mérito e parciais') + lab(706, 177, 'julgar conforme o estado'))
    # the evidence table and the scale
    o.append('<circle class="table-r" cx="650" cy="285" r="64"/>'
             '<path class="scale" d="M650 248V300M622 300h56M626 256h48M626 256l-10 20h20zM674 256l-10 20h20z"/>'
             '<path class="pan" d="M616 276a10 5 0 0 0 20 0M664 276a10 5 0 0 0 20 0"/>')
    m.add(21, 650, 322, blue=True)
    o.append(lab(650, 346, 'ônus', 'middle', 'var(--dif)', 13))
    m.add(18, 566, 252); m.add(19, 566, 316); m.add(20, 734, 252); m.add(22, 734, 316)
    o.append(lab(550, 257, 'teoria da prova', 'end') + lab(550, 321, 'objeto da prova', 'end')
             + lab(750, 257, 'valoração') + lab(750, 321, 'máximas de experiência'))
    # the bar: organização
    o.append(f'<path class="bar" d="M{L} 400H616M684 400H{R}"/><path class="posts" d="'
             + ''.join(f'M{x} 394v12' for x in list(range(352, 616, 16)) + list(range(692, 960, 16))) + '"/>')
    m.add(12, 430, 400); m.add(13, 540, 400)
    o.append(f'<circle class="san" cx="650" cy="400" r="17"/>')
    m.add(14, 650, 400, blue=True)
    o.append(lab(430, 384, 'nulidades', 'middle') + lab(540, 384, 'estabilização', 'middle')
             + t(650, 440, 'SANEAMENTO', 11.5, SANS, 700, 'middle', 'var(--dif)', track=.14))
    # julgar já: from the bar to the bench, around the evidence
    o.append('<path class="short blue" d="M668 400C800 400 930 400 930 330V230C930 196 912 186 880 180"/><path class="tipb" d="M888 174l-9 6l9 6"/>'
             + lab(922, 290, 'julgar já', 'end', 'var(--dif)', 14.5))
    # the parties
    o.append('<path class="table" d="M380 452h160v36h-160z"/><path class="table" d="M760 452h160v36h-160z"/>'
             + t(460, 468, 'AUTORA', 11.5, SANS, 700, 'middle', 'var(--ink)', track=.14) + t(460, 483, 'Cecília', 13, SERIF, 400, 'middle', 'var(--ink-2)', italic=True)
             + t(840, 468, 'RÉ', 11.5, SANS, 700, 'middle', 'var(--ink)', track=.14) + t(840, 483, 'Oficina Horizonte', 13, SERIF, 400, 'middle', 'var(--ink-2)', italic=True)
             + '<circle class="chair" cx="450" cy="508" r="8"/><circle class="chair" cx="490" cy="508" r="8"/>'
             + '<circle class="chair" cx="820" cy="508" r="8"/><circle class="chair empty" cx="860" cy="508" r="8"/>'
             + lab(876, 513, 'revelia?', 'start', 'var(--ink-2)', 13.5))
    m.add(1, 410, 432); m.add(10, 790, 432)
    o.append(lab(426, 437, 'petição inicial') + lab(806, 437, 'contestação'))
    m.add(3, 410, 508)
    o.append(lab(394, 513, 'partes', 'end'))
    o.append('<path class="short" d="M760 486C716 548 584 548 540 486"/><path class="tip" d="M548 494l-9 -9l-2 12"/>')
    m.add(11, 650, 532)
    o.append(lab(666, 553, 'reconvenção'))
    # improcedência liminar: the judge can end it before the defendant is even called
    o.append('<path class="short conc" d="M400 440C364 400 372 260 392 196"/>')
    m.add(2, 374, 300)
    o.append(lab(358, 305, 'improcedência liminar', 'end', 'var(--conc)'))
    # third parties, at the side doors
    o.append(f'<path class="enter" d="M282 458H{L + 18}"/><path class="enter" d="M1018 458H{R - 18}"/>')
    m.add(4, 268, 458)
    o.append(lab(252, 463, 'assistência', 'end'))
    m.add(5, 1032, 440); m.add(6, 1032, 478)
    o.append(lab(1048, 445, 'denunciação da lide') + lab(1048, 483, 'chamamento, amicus'))
    o.append(t(1032, 410, 'TERCEIROS', 11.5, SANS, 700, 'start', 'var(--ink-2)', track=.14)
             + t(268, 428, 'TERCEIROS', 11.5, SANS, 700, 'end', 'var(--ink-2)', track=.14))
    # the cartório: acts, communications, deadlines
    o.append('<path class="desk" d="M60 96h170v26h-170z"/>' + t(145, 114, 'CARTÓRIO', 11.5, SANS, 700, 'middle', 'var(--ink)', track=.14))
    for n, y, s_ in ((7, 152, 'citação e intimação'), (8, 186, 'atos e cooperação'), (9, 220, 'prazos e preclusão')):
        m.add(n, 74, y)
        o.append(lab(90, y + 5, s_))
    o.append('<circle class="clock" cx="246" cy="215" r="9"/><path class="clock" d="M246 209v6l4 3"/>')
    # the four stages, read up the room
    for y, s_ in ((112, 'DECISÃO'), (290, 'INSTRUÇÃO'), (404, 'ORGANIZAÇÃO'), (535, 'POSTULAÇÃO')):
        o.append(t(1270, y, s_, 11.5, MONO, 600, 'end', 'var(--ink-2)', track=.16))
    o.append('<path class="stage" d="M1278 70V560"/>' + ''.join(f'<path class="stage" d="M1272 {y}h12"/>' for y in (70, 200, 350, 440, 560)))
    o.append(t(1032, 40, 'P1 · aulas 01 a 13', 12, MONO, 500, 'start', 'var(--conc)')
             + t(1032, 60, 'P2 · aulas 14 a 22', 12, MONO, 500, 'start', 'var(--conc)'))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 10, '“É do confronto das duas versões que o juiz decide.”', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="vias-svg sala-svg" viewBox="0 0 {W} {H}" role="group" aria-label="A sala de audiências vista de cima: a causa entra pela porta e sobe '
            f'pela sala em quatro estágios, postulação nas mesas das partes, organização na barra do saneamento, instrução na mesa da prova '
            f'com a balança do ônus, decisão na bancada do juiz. Terceiros entram pelas portas laterais; o cartório cuida de atos e prazos. Cada aula é um número.">'
            + ''.join(o) + ''.join(m.svg) + idle + does_lines(rows, 40, H - 34) + ''.join(m.hz) + '</svg>')


def build_phone(rows):
    W, X = 360, 70
    s, o, y = Stops(rows, phone=True), [], 30
    o.append(f'<path class="folder" d="M{X - 20} {y - 18}h16l4 5h20v30h-40z"/>' + t(X + 34, y + 2, 'PETIÇÃO INICIAL', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    y0 = y + 14
    y += 44
    s.add(1, X, y, 'left')
    y += 34
    s.add(2, X, y, 'left')
    o.append(f'<path class="exit" d="M{X + 6} {y}C{X + 30} {y} {X + 40} {y + 4} {X + 56} {y + 10}"/>'
             + t(X + 64, y + 15, 'improcedência liminar', 15, SERIF, 400, 'start', 'var(--conc)', italic=True))
    groups = [('PARTES', [3]), ('TERCEIROS', [4, 5, 6]), ('ATOS E PRAZOS', [7, 8, 9]), ('RESPOSTA DO RÉU', [10, 11]),
              ('NULIDADES', [12, 13])]
    for label, ns in groups:
        y += 44
        o.append(t(X + 24, y + 4, label, 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
        for n in ns:
            y += 30
            s.add(n, X, y, 'left')
            o.append(t(X + 24, y + 5, SHORT[n], 15.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
        if label == 'NULIDADES':
            y += 18
            o.append(f'<path class="cut" d="M{X - 14} {y + 6}L{X + 14} {y - 6}"/>' + t(W - 4, y + 4, 'P1 | P2', 12, MONO, 600, 'end', 'var(--conc)'))
    y += 40
    o.append(f'<circle class="ring" cx="{X}" cy="{y}" r="9"/>')
    s.add(14, X, y, 'left')
    o.append(t(X + 24, y + 4, 'SANEAMENTO', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    y += 34
    s.add(15, X, y, 'left')
    o.append(t(X + 24, y + 4, 'JULGAR JÁ, OU PROVAR', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    o.append(f'<path class="line" d="M{X} {y0}V{y + 20}"/>')
    fy = y + 20
    RX = 250
    o.append(f'<path class="line" d="M{X} {fy}C{X} {fy + 30} {RX} {fy + 10} {RX} {fy + 50}V{fy + 90}"/>')
    o.append(f'<path class="exit" d="M{RX} {fy + 90}C{RX} {fy + 110} {RX - 30} {fy + 120} {RX - 40} {fy + 140}"/>'
             f'<path class="line conc" d="M{RX} {fy + 90}C{RX} {fy + 110} {RX + 30} {fy + 120} {RX + 40} {fy + 140}"/>')
    s.add(16, RX - 40, fy + 140, 'left')
    s.add(17, RX + 40, fy + 140, 'right')
    o.append(t(RX - 40, fy + 166, 'sem mérito', 14, SERIF, 400, 'middle', 'var(--conc)', italic=True)
             + t(RX + 40, fy + 166, 'mérito', 14, SERIF, 400, 'middle', 'var(--dif)', italic=True))
    y = fy + 40
    o.append(t(X + 24, y + 30, 'PROVA', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    for n in range(18, 23):
        y += 34
        s.add(n, X, y + 20, 'left')
    o.append(f'<path class="line" d="M{X} {fy}V{y + 60}"/>' + t(X + 12, y + 80, '→ sentença', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    H = y + 100
    return (f'<svg class="autos-svg vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O caminho dos autos; cada aula é uma parada numerada.">'
            + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>')


SHORT = {3: 'litisconsórcio', 4: 'assistência', 5: 'denunciação da lide', 6: 'chamamento e amicus', 7: 'citação e intimação',
         8: 'atos e cooperação', 9: 'prazos e preclusão', 10: 'contestação', 11: 'revelia e reconvenção',
         12: 'nulidades', 13: 'estabilização'}

CSS_EXTRA = """
.vias-fig .wall { fill: none; stroke: var(--ink); stroke-width: 4; stroke-linejoin: miter; }
.vias-fig .dais { fill: var(--paper-2); stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .desk, .vias-fig .table { fill: var(--paper); stroke: var(--ink); stroke-width: 1.6; }
.vias-fig .seat, .vias-fig .chair { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .chair.empty { stroke-dasharray: 2 3; stroke: var(--ink-2); }
.vias-fig .table-r { fill: var(--dif-wash); stroke: var(--dif); stroke-width: 1.2; stroke-dasharray: 3 4; }
.vias-fig .scale, .vias-fig .pan { fill: none; stroke: var(--dif); stroke-width: 1.6; stroke-linejoin: round; }
.vias-fig .bar { fill: none; stroke: var(--ink); stroke-width: 2.2; }
.vias-fig .posts { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .san { fill: var(--dif-wash); stroke: var(--dif); stroke-width: 1.6; }
.vias-fig .short { fill: none; stroke: var(--ink-2); stroke-width: 1.4; stroke-dasharray: 4 4; }
.vias-fig .short.blue { stroke: var(--dif); }
.vias-fig .short.conc { stroke: var(--conc); }
.vias-fig .tip { fill: none; stroke: var(--ink-2); stroke-width: 1.4; }
.vias-fig .tipb { fill: none; stroke: var(--dif); stroke-width: 1.6; }
.vias-fig .enter { fill: none; stroke: var(--ink-2); stroke-width: 1.2; stroke-dasharray: 2 4; }
.vias-fig .clock { fill: none; stroke: var(--ink-2); stroke-width: 1.3; }
.vias-fig .stage { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.vias-fig .line { fill: none; stroke: var(--ink); stroke-width: 2; stroke-linecap: round; }
.vias-fig .line.conc { stroke: var(--dif); }
.vias-fig .strand { fill: none; stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .third, .vias-fig .reu { fill: none; stroke: var(--ink); stroke-width: 1.3; }
.vias-fig .reu { stroke-width: 1.8; }
.vias-fig .recon { fill: none; stroke: var(--ink-2); stroke-width: 1.2; stroke-dasharray: 4 4; }
.vias-fig .recon-tip { fill: none; stroke: var(--ink-2); stroke-width: 1.2; }
.vias-fig .tick { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .exit { fill: none; stroke: var(--conc); stroke-width: 1.5; stroke-dasharray: 3 3; }
.vias-fig .cut { fill: none; stroke: var(--conc); stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.vias-fig .ring { fill: none; stroke: var(--dif); stroke-width: 1.6; }
.vias-fig .stem { fill: none; stroke: var(--dif); stroke-width: 1; }
.vias-fig .folder { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; stroke-linejoin: round; }
"""


def main():
    from controle_front import CSS as BASE
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    desk = ('<figure id="vias" class="vias-fig" aria-label="Mapa do curso">' + build_desktop(rows) + '</figure>'
            '<script>(function(){var f=document.getElementById("vias");if(!f)return;'
            'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
            'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
            'f.addEventListener("pointerover",function(e){on(z(e));});f.addEventListener("pointerleave",function(){on("");});'
            'f.addEventListener("focusin",function(e){on(z(e));});f.addEventListener("focusout",function(){on("");});})();</script>')
    phone = '<figure class="vias-fig phone-fig" aria-label="Mapa do curso">' + build_phone(rows) + '</figure>'
    css = BASE
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': css + CSS_EXTRA, 'map': True}
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the path of the case file in {DATA.name}')


if __name__ == '__main__':
    main()
