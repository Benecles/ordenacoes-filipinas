#!/usr/bin/env python3
"""Put each course's map on its home card, as a silhouette: the front's own desktop drawing without words or links.

The home shelf is hand-written; this rewrites only the <svg class="fig"> inside each card whose course front has a
map drawing, and the <style data-home-thumbs> block that carries those drawings' line styles. Run after any
front drawing changes:  python3 tools/fronts/home_thumbs.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
HOME = R / 'index.html'
# each map's own extent once words and links are gone (measured with getBBox at 1280px, 01/12); re-measure after
# a drawing changes shape. Latino-americano keeps its own viewBox (the map is the drawing).
CROP = {'controle-de-constitucionalidade': '32 60 1282 400', 'teoria-do-delito': '12 96 1367 283',
        'teoria-geral-dos-contratos': '29 76 765 276', 'direito-constitucional-i': '32 53 1081 417',
        'processo-civil-i': '16 87 1265 305', 'metodologia-juridica': '62 131 1216 338'}
FIG_CLASS = {'cord-svg': 'cord-fig', 'crivo-svg': 'crivo-fig', 'vias-svg': 'vias-fig'}
DROP_CSS = re.compile(r'header\.front-title|\.front-main|\.front-drawing|\.front-exam|\.front-bibliografia|\.vida-|data-on|\.endnote|\.exam-card')


def silhouette(drawing_html: str, slug: str = '') -> str | None:
    m = re.search(r'<svg\b[^>]*>.*?</svg>', drawing_html, re.S)
    if not m:
        return None
    svg = m.group(0)
    svg = re.sub(r'<a\b[^>]*>.*?</a>', '', svg, flags=re.S)
    svg = re.sub(r'<g class="(?:does|idle)"[^>]*>.*?</g>', '', svg, flags=re.S)
    svg = re.sub(r'<text\b[^>]*>.*?</text>', '', svg, flags=re.S)
    svg = re.sub(r'<desc>.*?</desc>', '', svg, flags=re.S)
    cls = re.search(r'class="([^"]+)"', svg).group(1).split()[0]
    fig = FIG_CLASS.get(cls, 'vias-fig')
    box = f'viewBox="{CROP[slug]}"' if slug in CROP else None
    svg = re.sub(r'^<svg\b[^>]*?(viewBox="[^"]+")[^>]*>', lambda k: f'<svg class="fig thumb {fig}" {box or k.group(1)} aria-hidden="true" focusable="false">', svg, count=1)
    return svg


def main():
    home = HOME.read_text(encoding='utf-8')
    css = []
    for data_path in sorted((HERE / 'data').glob('*.json')):
        if data_path.stem == 'professors':
            continue
        d = json.loads(data_path.read_text(encoding='utf-8'))
        dr = d.get('drawing') or {}
        if not dr.get('map'):
            continue
        art = silhouette(dr.get('html') or dr.get('inner_html') or '', data_path.stem)
        if not art:
            continue
        card = re.compile(r'(<a class="prancha" href="courses/' + re.escape(data_path.stem) + r'/">\s*)<svg\b[^>]*class="fig[^"]*"[^>]*>.*?</svg>', re.S)
        home, n = card.subn(lambda m: m.group(1) + art, home, count=1)
        if n:
            css.extend(line for line in (dr.get('css') or '').splitlines() if line.strip() and not DROP_CSS.search(line))
            print(f'thumb {data_path.stem}')
    block = ('<style data-home-thumbs>\n' + '\n'.join(dict.fromkeys(css))
             + '\n.prancha .fig.thumb{display:block;width:100%;height:150px;padding:14px 18px;box-sizing:border-box;overflow:visible}\n.prancha .fig.thumb :is(path,circle,line,rect,polyline){vector-effect:non-scaling-stroke}\n.prancha .fig.thumb :is(.line,.road,.trad,.ra){stroke-width:1.8}\n</style>')
    home = re.sub(r'<style data-home-thumbs>.*?</style>\n?', '', home, flags=re.S)
    home = home.replace('</head>', block + '\n</head>', 1)
    HOME.write_text(home, encoding='utf-8')


if __name__ == '__main__':
    main()
