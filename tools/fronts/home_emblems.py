#!/usr/bin/env python3
"""Home cards (400 x 180).

Six cards are the pre-overhaul drawings, restored verbatim from 1ab6c0d7^ into tools/fronts/home_cards_old/<slug>.svg
(chairman 02/12: four rounds of new cards rejected; "the old cards were already the right proportion").
Metodologia's old card (five bars, "séc. XII -> séc. XIX") was abstract, and its compass dial did not read as law
(chairman 03/12: "Speed dial doesn't quite scream law"); its new one is drawn here in the same language:
the judicial syllogism, NORMA + FATO joined by an orange brace and an arrow down to DECISÃO.
Rewrites the <svg> inside each card and drops the retired <style data-home-emblems|thumbs> blocks:
    python3 tools/fronts/home_emblems.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = HERE.parents[1] / 'index.html'
OLD = HERE / 'home_cards_old'


def n(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def metodologia():
    """The judicial syllogism: norma + fato, joined by an orange brace, arrive at the decisão."""
    brace = 'stroke:var(--conc);fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round'
    lab = 'font:600 13px var(--mono);letter-spacing:.14em'
    sub = 'font:500 9px var(--mono);letter-spacing:.06em'
    o = []
    for text, small, y in (('§ NORMA', 'premissa maior', 16), ('FATO', 'premissa menor', 64)):
        o.append(f'<rect x="30" y="{y}" width="270" height="32" style="fill:var(--paper);stroke:var(--ink);stroke-width:1.5"/>')
        o.append(f'<text x="44" y="{y + 21}" style="{lab};fill:var(--ink)">{text}</text>')
        o.append(f'<text x="288" y="{y + 20}" text-anchor="end" style="{sub};fill:var(--ink-2)">{small}</text>')
    o.append('<circle cx="165" cy="56" r="9" style="fill:var(--conc)"/>'
             '<path d="M160 56H170M165 51V61" style="stroke:var(--paper);stroke-width:2.2;stroke-linecap:round;fill:none"/>')
    o.append(f'<path d="M312 16Q324 16 324 28V44Q324 56 336 56Q324 56 324 68V82Q324 96 312 96" style="{brace}"/>')
    o.append(f'<path d="M336 56H368V108" style="{brace}"/><path d="M360 100L368 110L376 100" style="{brace}"/>')
    o.append('<rect x="30" y="122" width="350" height="36" style="fill:var(--ink)"/>')
    o.append(f'<text x="46" y="145" style="{lab};fill:var(--paper)">DECISÃO</text>')
    o.append(f'<text x="368" y="144" text-anchor="end" style="{sub};fill:var(--paper)">conclusão</text>')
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
