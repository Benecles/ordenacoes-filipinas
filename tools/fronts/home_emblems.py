#!/usr/bin/env python3
"""Home cards (400 x 180).

Six cards are the pre-overhaul drawings, restored verbatim from 1ab6c0d7^ into tools/fronts/home_cards_old/<slug>.svg
(chairman 02/12: four rounds of new cards rejected; "the old cards were already the right proportion").
Metodologia's old card (five bars, "séc. XII -> séc. XIX") was abstract; its new one is drawn here in the same language:
a half compass dial, a black needle with an orange tip swinging from CASO to SISTEMA.
Rewrites the <svg> inside each card and drops the retired <style data-home-emblems|thumbs> blocks:
    python3 tools/fronts/home_emblems.py
"""
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = HERE.parents[1] / 'index.html'
OLD = HERE / 'home_cards_old'


def n(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def metodologia():
    cx, cy, R = 200, 150, 122
    pt = lambda r, a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    ink = 'stroke:var(--ink);fill:none;stroke-linecap:round'
    o = []
    x0, y0 = pt(R, 180)
    x1, y1 = pt(R, 0)
    o.append(f'<path d="M{n(x0)} {n(y0)}A{R} {R} 0 0 1 {n(x1)} {n(y1)}" style="{ink};stroke-width:5"/>')
    a0, b0 = pt(R - 26, 180)
    a1, b1 = pt(R - 26, 0)
    o.append(f'<path d="M{n(a0)} {n(b0)}A{R - 26} {R - 26} 0 0 1 {n(a1)} {n(b1)}" style="{ink};stroke-width:1.5"/>')
    o.append(f'<path d="M{n(x0 - 10)} {cy}H{n(x1 + 10)}" style="{ink};stroke-width:3"/>')
    for a in (180, 135, 90, 45, 0):
        p, q = pt(R + 2, a), pt(R - 26, a)
        o.append(f'<path d="M{n(p[0])} {n(p[1])}L{n(q[0])} {n(q[1])}" style="{ink};stroke-width:{5 if a in (180, 0, 90) else 3}"/>')
    # the swing: orange arc with its head, left to right
    s0, s1 = pt(76, 158), pt(76, 66)
    o.append(f'<path d="M{n(s0[0])} {n(s0[1])}A76 76 0 0 1 {n(s1[0])} {n(s1[1])}" style="stroke:var(--conc);fill:none;stroke-width:2.5;stroke-dasharray:2 7;stroke-linecap:round"/>')
    # the needle: black shaft, orange tip
    ang = 58
    m, t = pt(70, ang), pt(112, ang)
    b = pt(-18, ang)
    o.append(f'<path d="M{n(b[0])} {n(b[1])}L{n(m[0])} {n(m[1])}" style="{ink};stroke-width:6"/>')
    o.append(f'<path d="M{n(m[0])} {n(m[1])}L{n(t[0])} {n(t[1])}" style="stroke:var(--conc);fill:none;stroke-width:6;stroke-linecap:round"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:var(--ink)"/><circle cx="{cx}" cy="{cy}" r="4" style="fill:var(--paper)"/>')
    big = 'font-size:21px;font-weight:700;letter-spacing:.08em;fill:var(--ink)'
    o.append(f'<text x="{n(x0 + 6)}" y="174" text-anchor="middle" style="{big}">CASO</text>')
    o.append(f'<text x="{n(x1 - 6)}" y="174" text-anchor="middle" style="{big}">SISTEMA</text>')
    return '<svg class="fig" viewBox="0 0 400 180" aria-hidden="true">' + ''.join(o) + '</svg>'


def main():
    home = HOME.read_text(encoding='utf-8')
    arts = {p.stem: p.read_text(encoding='utf-8').strip() for p in OLD.glob('*.svg')}
    arts['metodologia-juridica'] = metodologia()
    for slug, art in arts.items():
        card = re.compile(r'(<a class="prancha" href="courses/' + re.escape(slug) + r'/">\s*)<svg\b.*?</svg>', re.S)
        home, k = card.subn(lambda m: m.group(1) + art, home, count=1)
        print(('card ' if k else 'MISSING ') + slug)
    home = re.sub(r'<style data-home-(?:thumbs|emblems)>.*?</style>\n?', '', home, flags=re.S)
    HOME.write_text(home, encoding='utf-8')


if __name__ == '__main__':
    main()
