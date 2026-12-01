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
from controle_front import Stops, does_lines, U  # noqa: E402  (shared stop/hover kit)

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
    W, H, CY = 1330, 540, 250
    s, o = Stops(rows), []
    FK = 930                                      # the fork at "julgamento conforme o estado do processo"
    o.append(f'<path class="line" d="M52 {CY}H{FK}"/>')
    # the file itself at the start
    o.append(f'<path class="folder" d="M24 {CY - 22}h16l4 5h20v34h-40z"/>')
    o.append(U(24, CY - 40, 'PETIÇÃO INICIAL', None))
    s.add(1, 92, CY)
    # improcedência liminar: the early exit
    o.append(f'<path class="exit" d="M140 {CY + 6}C140 {CY + 40} 150 {CY + 62} 172 {CY + 70}"/><path class="cut" d="M168 {CY + 62}l8 8l-8 8"/>')
    s.add(2, 140, CY, 'above')
    o.append(t(182, CY + 74, 'improcedência liminar', 15, SERIF, 400, 'start', 'var(--conc)', italic=True))
    # partes: the line runs as parallel strands (litisconsórcio)
    o.append(f'<path class="strand" d="M196 {CY}C210 {CY} 210 {CY - 9} 226 {CY - 9}H276C292 {CY - 9} 292 {CY} 306 {CY}'
             f'M196 {CY}C210 {CY} 210 {CY + 9} 226 {CY + 9}H276C292 {CY + 9} 292 {CY} 306 {CY}"/>')
    s.add(3, 250, CY - 9, 'above')
    o.append(U(214, CY - 58, 'PARTES', 'quem é parte'))
    # terceiros: curves joining and leaving
    o.append(f'<path class="third" d="M330 {CY - 110}C330 {CY - 40} 350 {CY - 6} 372 {CY - 2}"/>'
             f'<path class="third" d="M398 {CY + 2}C420 {CY + 10} 430 {CY + 50} 432 {CY + 110}"/>'
             f'<path class="third" d="M470 {CY - 110}C470 {CY - 40} 486 {CY - 6} 506 {CY - 2}"/>')
    s.add(4, 330, CY - 110, 'right')
    s.add(5, 432, CY + 110, 'right')
    s.add(6, 470, CY - 110, 'right')
    o.append(t(330, CY - 150, 'TERCEIROS', 12, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(330, CY - 132, 'entram e saem do processo', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
             + t(446, CY + 132, 'regresso', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # atos, comunicação, prazos: ticks along the line
    o.append('<path class="tick" d="' + ''.join(f'M{x} {CY - 6}V{CY + 6}' for x in range(540, 680, 10)) + '"/>')
    s.add(7, 556, CY, 'below')
    s.add(8, 600, CY, 'below')
    s.add(9, 644, CY, 'below')
    o.append(U(540, CY - 40, 'ATOS E PRAZOS', 'citar, intimar, contar'))
    # resposta do réu: climbs in from below; reconvenção turns back
    o.append(f'<path class="reu" d="M690 {CY + 130}C690 {CY + 60} 700 {CY + 8} 724 {CY + 2}"/>'
             f'<path class="recon" d="M744 {CY + 4}C760 {CY + 40} 740 {CY + 70} 700 {CY + 74}H620"/><path class="recon-tip" d="M628 {CY + 68}l-8 6l8 6"/>')
    s.add(10, 690, CY + 130, 'left')
    s.add(11, 744, CY, 'above')
    o.append(t(704, CY + 160, 'RESPOSTA DO RÉU', 12, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(616, CY + 94, 'reconvenção', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # nulidades, estabilização, then the cut
    s.add(12, 790, CY, 'below')
    s.add(13, 826, CY, 'below')
    o.append(U(774, CY - 40, 'NULIDADES', 'e estabilização'))
    o.append(f'<path class="cut" d="M{849} {CY + 16}L{861} {CY - 16}"/>' + t(855, CY + 46, 'P1 | P2', 12, MONO, 600, 'middle', 'var(--conc)'))
    # saneamento: the ring; julgamento conforme o estado: the fork
    o.append(f'<circle class="ring" cx="890" cy="{CY}" r="9"/><path class="stem" d="M890 {CY - 60}V{CY - 12}"/>')
    s.add(14, 890, CY, 'below')
    o.append(t(890, CY - 66, 'SANEAMENTO', 12, SANS, 700, 'middle', 'var(--dif)', track=.1))
    s.add(15, FK, CY, 'below')
    up, lo = CY - 120, CY + 90
    o.append(f'<path class="line" d="M{FK} {CY}C{FK + 40} {CY} {FK + 40} {up} {FK + 90} {up}H1060"/>'
             f'<path class="line" d="M{FK} {CY}C{FK + 40} {CY} {FK + 40} {lo} {FK + 90} {lo}H{W - 70}"/>')
    o.append(t(FK + 10, up - 60, 'JULGAR JÁ', 12, SANS, 700, 'start', 'var(--ink)', track=.1)
             + t(FK + 10, up - 42, 'conforme o estado do processo', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    # julgar já: two ends
    o.append(f'<path class="exit" d="M1060 {up}C1090 {up} 1100 {up + 30} 1130 {up + 30}"/>'
             f'<path class="line conc" d="M1060 {up}C1090 {up} 1100 {up - 30} 1130 {up - 30}H1150"/>')
    s.add(16, 1130, up + 30, 'right')
    s.add(17, 1150, up - 30, 'right')
    o.append(t(1180, up + 35, 'sem mérito', 15, SERIF, 400, 'start', 'var(--conc)', italic=True)
             + t(1180, up - 25, 'mérito, também em parte', 15, SERIF, 400, 'start', 'var(--dif)', italic=True))
    # prova: the long way
    px = [FK + 130 + 52 * i for i in range(5)]
    for n, x in zip(range(18, 23), px):
        s.add(n, x, lo)
    o.append(U(px[0], lo + 44, 'PROVA', 'reconstruir os fatos'))
    o.append(t(W - 60, lo + 5, '→ sentença', 15, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    idle = ('<g class="idle" aria-hidden="true">' + t(24, H - 30, 'Da mihi factum, dabo tibi ius', 16.5, SERIF, 400, 'start', 'var(--ink-2)', italic=True) + '</g>')
    return (f'<svg class="autos-svg vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O caminho dos autos: da petição inicial, '
            f'passando pelas partes, terceiros, atos e prazos, resposta do réu e saneamento, até a bifurcação entre julgar já e produzir prova. '
            f'Cada aula é uma parada numerada.">' + ''.join(o) + ''.join(s.svg) + idle + does_lines(rows, 24, H - 48) + ''.join(s.hz) + '</svg>')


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
    css = BASE.split('""" + ')[0] if '""" + ' in BASE else BASE
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': css + CSS_EXTRA, 'map': True}
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the path of the case file in {DATA.name}')


if __name__ == '__main__':
    main()
