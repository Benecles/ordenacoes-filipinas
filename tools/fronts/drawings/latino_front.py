#!/usr/bin/env python3
"""Direito Latino-americano front: the map of the courts that answered one another, and a reading panel beside it.

  object   the five courts on the continent's map, joined by the decisions that answered each other. The panel beside
           the map holds nothing at rest but the course's question; pointing at a number on the map tells that one
           dialogue there (who answered whom, the cases, the years, what changed). The register below stays the
           course's only index (chairman 02/12: one index per front, the same everywhere).
  fit      the map is sized to the screen's height, so the whole scene is in view when the page opens.
usage: latino_front.py   (rewrites the drawing in tools/fronts/data/direito-latino-americano.json; then front.py)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data' / 'direito-latino-americano.json'

CSS = """.atlas.courts{display:grid;grid-template-columns:minmax(0,min(62%,calc((100vh - 290px) * 656 / 633))) minmax(0,1fr);gap:clamp(28px,4vw,64px);align-items:center}
.courts-sheet{width:100%}
.courts-sheet svg{display:block;width:100%;height:auto}
.courts-map a{cursor:pointer}.courts-map a rect{transition:fill .15s ease}
.courts-map a:hover rect,.courts-map a:focus-visible rect{fill:var(--paper-2)}
.courts-read{position:relative;min-height:220px;border-left:1.5px solid var(--ink);padding:6px 0 6px clamp(20px,2.4vw,34px)}
.courts-read .rd{position:absolute;inset:6px 0 auto clamp(20px,2.4vw,34px);opacity:0;transition:opacity .18s ease;pointer-events:none}
.courts-read .rd-idle{position:static;opacity:1}
.atlas.courts[data-on] .rd-idle{opacity:0}
.rd-k{font:12px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-2);margin:0 0 14px}
.rd-q{font:500 clamp(22px,2.2vw,30px)/1.2 var(--serif);color:var(--ink);margin:0 0 14px;max-width:24ch}
.rd-s{font:16px/1.5 var(--serif);color:var(--ink-2);margin:0;max-width:40ch}
.rd-n{display:inline-block;font:700 15px var(--mono);border:1.6px solid currentColor;padding:2px 7px;margin-bottom:14px}
.rd.conc .rd-n{color:var(--conc)}.rd.dif .rd-n{color:var(--dif)}.rd.ink .rd-n{color:var(--ink)}
.rd-who{font:12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-2);margin:0 0 6px}
.rd-cases{font:700 clamp(20px,2vw,26px)/1.2 var(--sans);color:var(--ink);margin:0 0 6px}
.rd-cases i{font-style:normal;color:var(--muted);padding:0 .12em}
.rd-yr{font:14px var(--mono);color:var(--muted);margin:0 0 14px}
.rd-does{font:italic 18px/1.45 var(--serif);color:var(--ink);margin:0;max-width:34ch}
@media (prefers-reduced-motion:reduce){.courts-read .rd{transition:none}}
@media (max-width:860px) and (orientation:portrait){.atlas.courts{grid-template-columns:1fr}.courts-sheet{width:100%}.courts-read{display:none}}
""" + ''.join(f'.atlas.courts[data-on="{n}"] .rd[data-n="{n}"]{{opacity:1}}\n' for n in ('03', '04', '05', '06', '07', '09'))

JS = ('<script>(function(){var f=document.querySelector(".atlas.courts");if(!f)return;'
      'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
      'function z(e){var a=e.target.closest&&e.target.closest(".courts-map a");if(!a)return"";var m=(a.getAttribute("href")||"").match(/aula-(\\d\\d)/);return m?m[1]:"";}'
      'var s=f.querySelector(".courts-sheet");s.addEventListener("pointerover",function(e){on(z(e));});s.addEventListener("pointerleave",function(){on("");});'
      's.addEventListener("focusin",function(e){on(z(e));});s.addEventListener("focusout",function(){on("");});})();</script>')


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    h = data['drawing']['inner_html']
    ol = re.search(r'<ol class="dialogues".*?</ol>', h, re.S)
    reads = []
    if ol:
        for li in re.finditer(r'<li class="dlg dlg-(\w+)"><a href="aula-(\d\d)\.html">(.*?)</a></li>', ol.group(0), re.S):
            tone, n, body = li.groups()
            g = lambda c: (re.search(rf'<span class="{c}">(.*?)</span>(?=<span class="dlg-|$)', body, re.S) or re.search(rf'<span class="{c}">(.*?)</span>', body, re.S)).group(1)
            cases = re.search(r'<span class="dlg-cases">(.*?) <span class="dlg-yr">(.*?)</span></span>', body, re.S)
            reads.append(f'<div class="rd {tone}" data-n="{n}" aria-hidden="true"><span class="rd-n">{n}</span>'
                         f'<p class="rd-who">{g("dlg-who")}</p><p class="rd-cases">{cases.group(1)}</p><p class="rd-yr">{cases.group(2)}</p>'
                         f'<p class="rd-does">{g("dlg-does")}</p></div>')
        h = h.replace(ol.group(0), '')
        h = re.sub(r'<div class="courts-read">.*', '', h, flags=re.S)
    else:
        reads = re.findall(r'<div class="rd \w+" data-n="\d\d".*?</div>', h, re.S)
        h = re.sub(r'<div class="courts-read">.*', '', h, flags=re.S) + '</div>'
    h = re.sub(r'<text x="628" y="20"[^>]*>QUEM RESPONDEU A QUEM</text>', '', h)
    # Sharpen coastlines: replace the 5 stacked fuzzy water-halo strokes with one crisp coastal stroke
    h = re.sub(
        r'(?:<use href="#fcourts-coast"[^>]*/>\s*){2,6}',
        '<use href="#fcourts-coast" style="fill:none;stroke:var(--ink-2);stroke-width:1.1;stroke-linejoin:round;opacity:.82"/>',
        h,
    )
    h = h.replace('stroke-width:.6;stroke-opacity:.55', 'stroke-width:.85;stroke-opacity:.78')
    idle = ('<div class="rd rd-idle"><p class="rd-k">Quem respondeu a quem</p>'
            '<p class="rd-q">Cinco cortes, uma conversa que atravessa o continente.</p>'
            '<p class="rd-s">Cada número no mapa é uma aula: uma decisão que respondeu a outra. Passe o cursor para ler o diálogo; a lista completa está abaixo.</p></div>')
    h = h.rstrip()
    if h.endswith('</div>'):
        h = h[:-6]
    h = h + '<div class="courts-read">' + idle + ''.join(reads) + '</div></div>' + JS
    data['drawing']['inner_html'] = h
    data['drawing']['css'] = CSS
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the courts in {DATA.name}: {len(reads)} dialogues in the reading panel')


if __name__ == '__main__':
    main()
