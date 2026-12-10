#!/usr/bin/env python3
"""Metodologia Jurídica front: "do caso ao sistema", an unboxed geospatial-across-time atlas.

  object   an unboxed historical atlas across the Atlantic using the real Natural Earth vector paths
           (atlantic_land.json), paired with an HTML/CSS interactive era switcher and hairline editorial reading panel:
           - Era I (Sécs. XII–XVII · Direito Comum): Bolonha, Coimbra, Salamanca -> México, Lima, Solórzano (01-06)
           - Era II (Séc. XVIII · Sistematização): o costume & peso do caso pushing back to Madri, Sevilha/Cádiz (07-10)
           - Era III (Sécs. XIX–XX · Codificação e Brasil): Lisboa, Rio (Boa Razão), Heidelberg (Thibaut x Savigny),
             Olinda (cursos jurídicos), Porto Alegre (Cirne Lima) (11-15)
  facts    15 lessons placed on true map coordinates (with crisp North Atlantic & European rim leaders so Europe stays
           completely uncrowded and Africa remains quiet background context). Clicking an era tab highlights and
           animates that era's routes; hovering or focusing any lesson shows its full brief in the reading panel.
  hand     crisp 0.85px vector country outlines on the open drafting paper (no sea box, no blur halos), warm ink for
           direito comum, house blue for sistematização, terracotta for 19th-c. codification & Brazilian break.
usage: metodologia_front.py   (rewrites drawing in tools/fronts/data/metodologia-juridica.json; then run front.py)
"""
import json
import re
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402
from contratos_front import t, esc, num  # noqa: E402
from controle_front import Stops, CSS as CTRL_CSS  # noqa: E402

SLUG = 'metodologia-juridica'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
LAND = HERE / 'atlantic_land.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'

# Uniform map projection matching atlantic_land.json: [-108, 20, -34, 48, 6.8]
LON0, _, _, LAT1, BASE_SC = -108.0, 20.0, -34.0, 48.0, 6.8
SCALE = 0.90
OX, OY = 90.0, 54.0


def xy(lon, lat):
    """Project (lon, lat) directly into the 980x570 unboxed map SVG."""
    bx = (lon - LON0) * BASE_SC
    by = (LAT1 - lat) * BASE_SC
    return OX + bx * SCALE, OY + by * SCALE


ERAS = {
    1: ('era-1', 'Sécs. XII–XVII · Direito Comum (P1)', 'I · Da glosa ao ultramar',
        'O ius commune nasce nas universidades italianas e ibéricas (01–03) e cruza o Atlântico para governar casos nas Índias (04–06).', 'ink'),
    2: ('era-2', 'Séc. XVIII · Sistematização (P2)', 'II · O retorno do peso do caso',
        'A força do costume e da distância colonial (07–08) tensiona a metrópole, onde cresce a ideia racional de ordem e sistema (09–10).', 'dif'),
    3: ('era-3', 'Sécs. XIX–XX · Codificação e Brasil (P2)', 'III · Código, ciência e retorno ao real',
        'Do reformismo da Boa Razão ao debate alemão (11–13), o direito brasileiro constrói seus cursos e reencontra a relação jurídica (14–15).', 'conc'),
}

LESSON_META = {
    1:  (1, 'Séc. XII–XIV · Bolonha', 886, 84, (11.34, 44.49), 'Bolonha', 'start'),
    2:  (1, 'Séc. XV–XVI · Coimbra', 638, 78, (-8.43, 40.21), 'Coimbra', 'end'),
    3:  (1, 'Séc. XVI–XVII · Salamanca', 706, 32, (-5.66, 40.97), 'Salamanca · o caso', 'end'),
    4:  (1, '1582–1583 · Lima', 279, 421, (-77.04, -12.05), 'Lima', 'end'),
    5:  (1, 'Sécs. XVI–XVII · México', 144, 229, (-99.13, 19.43), 'México · livros', 'start'),
    6:  (1, 'Séc. XVII · Madri', 624, 122, (-3.70, 40.42), 'Solórzano · Madri', 'end'),
    7:  (2, 'Séc. XVIII · Buenos Aires', 393, 559, (-58.38, -34.60), 'Buenos Aires · o costume', 'start'),
    10: (2, '1560–1815 · Sevilha e Cádiz', 624, 166, (-5.98, 37.39), 'Sevilha · Cádiz', 'end'),
    11: (3, 'Séc. XIX · Lisboa e Europa', 624, 210, (-9.14, 38.72), 'Lisboa · séc. XIX', 'end'),
    12: (3, '1769 / Séc. XIX · Rio de Janeiro', 487, 488, (-43.17, -22.91), 'Rio · Boa Razão', 'start'),
    13: (3, '1814 · Heidelberg', 814, 22, (8.69, 49.41), 'Thibaut × Savigny', 'start'),
    14: (3, '1825–1827 · Olinda e São Paulo', 538, 397, (-34.85, -8.01), 'Olinda · cursos', 'start'),
    15: (3, '1958 · Porto Alegre', 437, 531, (-51.23, -30.03), 'Porto Alegre · Cirne Lima', 'start'),
}


def lesson_rows(data):
    rows = {}
    for u in data['units']:
        for l in u['lessons']:
            n = int(l['href'][5:7])
            rows[n] = {
                'n': n,
                'href': l['href'],
                'title': l['title'],
                'does': l['reg']['does'],
                'min': front._minutes(SLUG, l['href']) or 20,
            }
    assert sorted(rows) == list(range(1, 16)), sorted(rows)
    return rows


def build_land_svg():
    """Classify Natural Earth subpaths in atlantic_land.json cleanly without any bounding box."""
    raw_d = json.loads(LAND.read_text(encoding='utf-8'))['d']
    subs = [sp for sp in re.split(r'(?=M)', raw_d) if sp.startswith('M')]
    key_eur, key_ame, ctx, africa = [], [], [], []
    # Exact key country subpath indices (Portugal 15, Spain 8, Italy 32/33/34, Germany 43; Mexico 26, Peru 16, Brazil 70)
    KEY_EUR_IDX = {8, 15, 32, 33, 34, 43}
    KEY_AME_IDX = {16, 26, 70}
    for i, sp in enumerate(subs):
        nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', sp)]
        xs, ys = nums[0::2], nums[1::2]
        if i in KEY_EUR_IDX:
            key_eur.append(sp)
        elif i in KEY_AME_IDX:
            key_ame.append(sp)
        elif min(xs) >= 610.0 and min(ys) >= 70.0 and i not in KEY_EUR_IDX:
            africa.append(sp)
        else:
            ctx.append(sp)
    xform = f'translate({num(OX)} {num(OY)}) scale({num(SCALE)})'
    # Softly feather the artificial North-America/East-Europe crop boundaries so land melts unboxed into the paper
    mask = (
        '<defs>'
        '<linearGradient id="met-gx" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#000"/><stop offset="8%" stop-color="#fff"/><stop offset="93%" stop-color="#fff"/><stop offset="100%" stop-color="#000"/>'
        '</linearGradient>'
        '<linearGradient id="met-gy" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#000"/><stop offset="8%" stop-color="#fff"/><stop offset="100%" stop-color="#fff"/>'
        '</linearGradient>'
        '<mask id="met-land-fade"><rect x="-30" y="-30" width="935" height="630" fill="url(#met-gx)"/></mask>'
        '<mask id="met-land-fade-y"><rect x="-30" y="-30" width="935" height="630" fill="url(#met-gy)"/></mask>'
        '</defs>'
    )
    return (mask
            + f'<g class="land-layer" transform="{xform}" shape-rendering="geometricPrecision" mask="url(#met-land-fade)">'
            '<g mask="url(#met-land-fade-y)">'
            f'<path class="land-africa" d="{"".join(africa)}"/>'
            f'<path class="land-ctx" d="{"".join(ctx)}"/>'
            f'<path class="land-ame" d="{"".join(key_ame)}"/>'
            f'<path class="land-eur" d="{"".join(key_eur)}"/>'
            '</g></g>')


def build_desktop(rows):
    W, H = 980, 570
    o, med, hz = [], [], []

    def lab(x, y, s_, anchor='start', fill='var(--ink)', size=14.5, cls='sl halo'):
        return t(x, y, s_, size, SERIF, 400, anchor, fill, italic=True, cls=cls)

    # 1. Whisper-quiet unboxed graticules (Equator + Capricorn + West/East meridians)
    eq_y = xy(0, 0)[1]
    cap_y = xy(0, -23.44)[1]
    mer_w = xy(-60, 0)[0]
    mer_e = xy(-20, 0)[0]
    o.append(f'<g class="grat" aria-hidden="true">'
             f'<path d="M56 {num(eq_y)}H920M56 {num(cap_y)}H920M{num(mer_w)} 34V545M{num(mer_e)} 34V545"/>'
             + t(920, eq_y - 5, 'Equador', 13.4, MONO, 400, 'end', 'var(--ink-2)')
             + t(920, cap_y - 5, 'Trópico de Capricórnio', 13.4, MONO, 400, 'end', 'var(--ink-2)')
             + '</g>')

    # 2. Classic engraved cartographic compass rose in open southwest ocean
    cx, cy = 112, 488
    # Half-shaded 4-point star: each arm split cleanly into a dark inked half and open paper half
    o.append(f'<g class="rose" aria-hidden="true">'
             f'<circle class="rose-ring" cx="{cx}" cy="{cy}" r="17"/>'
             f'<circle class="rose-ring-in" cx="{cx}" cy="{cy}" r="12.5"/>'
             f'<path class="rose-diag" d="M{cx - 8} {cy - 8}L{cx + 8} {cy + 8}M{cx + 8} {cy - 8}L{cx - 8} {cy + 8}"/>'
             # Four open paper halves
             f'<path class="rose-lit" d="M{cx} {cy}L{cx - 3.2} {cy - 3.2}L{cx} {cy - 17}Z'
             f'M{cx} {cy}L{cx + 3.2} {cy - 3.2}L{cx + 17} {cy}Z'
             f'M{cx} {cy}L{cx + 3.2} {cy + 3.2}L{cx} {cy + 17}Z'
             f'M{cx} {cy}L{cx - 3.2} {cy + 3.2}L{cx - 17} {cy}Z"/>'
             # Four inked halves (North darker var(--ink), S/E/W subtle var(--ink-2))
             f'<path class="rose-dark-n" d="M{cx} {cy}L{cx + 3.2} {cy - 3.2}L{cx} {cy - 17}Z"/>'
             f'<path class="rose-dark" d="M{cx} {cy}L{cx + 3.2} {cy + 3.2}L{cx + 17} {cy}Z'
             f'M{cx} {cy}L{cx - 3.2} {cy + 3.2}L{cx} {cy + 17}Z'
             f'M{cx} {cy}L{cx - 3.2} {cy - 3.2}L{cx - 17} {cy}Z"/>'
             f'<circle class="rose-pin" cx="{cx}" cy="{cy}" r="1.8"/>'
             + t(cx, cy - 22, 'N', 13.4, MONO, 600, 'middle', 'var(--ink)') + '</g>')

    # 3. Real vector continents (unboxed, sharp 0.85-1.1px ink borders)
    o.append(build_land_svg())

    # 4. Geospatial-across-time routes, grouped by era (with arrow markers)
    o.append('<defs>'
             '<marker id="met-arr-ink" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--ink)" stroke-width="1.3"/></marker>'
             '<marker id="met-arr-dif" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--dif)" stroke-width="1.3"/></marker>'
             '<marker id="met-arr-conc" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--conc)" stroke-width="1.3"/></marker>'
             '</defs>')

    p_bol = xy(11.34, 44.49)
    p_coi = xy(-8.43, 40.21)
    p_sal = xy(-5.66, 40.97)
    p_mex = xy(-99.13, 19.43)
    p_lim = xy(-77.04, -12.05)
    p_mad = xy(-3.70, 40.42)
    p_sev = xy(-5.98, 37.39)
    p_lis = xy(-9.14, 38.72)
    p_rio = xy(-43.17, -22.91)
    p_oli = xy(-34.85, -8.01)
    p_poa = xy(-51.23, -30.03)
    p_hei = xy(8.69, 49.41)
    p_ba = xy(-58.38, -34.60)

    # Era 1 routes: Bolonha -> Coimbra/Salamanca -> Mexico & Lima -> Madri (Solórzano)
    r1 = [
        f'M{num(p_bol[0])} {num(p_bol[1])}Q765 54 {num(p_sal[0])} {num(p_sal[1])}',
        f'M{num(p_sal[0])} {num(p_sal[1])}L{num(p_coi[0])} {num(p_coi[1])}',
        f'M{num(p_sal[0])} {num(p_sal[1])}C500 105 290 135 {num(p_mex[0])} {num(p_mex[1])}',
        f'M{num(p_coi[0])} {num(p_coi[1])}C540 185 415 290 {num(p_lim[0])} {num(p_lim[1])}',
        f'M{num(p_lim[0])} {num(p_lim[1])}Q445 250 {num(p_mad[0])} {num(p_mad[1])}',
    ]
    o.append('<g class="era-g" data-era="1">' + ''.join(f'<path class="route r1" d="{d}" marker-end="url(#met-arr-ink)"/>' for d in r1) + '</g>')

    # Era 2 route: Buenos Aires (costume, aula 07) -> Sevilha/Cádiz (sistema, aula 10)
    r2 = [
        f'M{num(p_ba[0])} {num(p_ba[1])}C430 420 540 250 {num(p_sev[0])} {num(p_sev[1])}',
    ]
    o.append('<g class="era-g" data-era="2">' + ''.join(f'<path class="route r2 flow" d="{d}" marker-end="url(#met-arr-dif)"/>' for d in r2) + '</g>')

    # Era 3 routes: Lisboa -> Rio (Boa Razão), Coimbra -> Olinda (cursos), Heidelberg <-> Rio, Olinda -> Porto Alegre (Cirne Lima)
    r3 = [
        f'M{num(p_lis[0])} {num(p_lis[1])}C615 268 565 376 {num(p_rio[0])} {num(p_rio[1])}',
        f'M{num(p_coi[0])} {num(p_coi[1])}C642 238 594 316 {num(p_oli[0])} {num(p_oli[1])}',
        f'M{num(p_hei[0])} {num(p_hei[1])}C785 210 640 365 {num(p_rio[0])} {num(p_rio[1])}',
        f'M{num(p_oli[0])} {num(p_oli[1])}Q515 476 {num(p_poa[0])} {num(p_poa[1])}',
    ]
    o.append('<g class="era-g" data-era="3">' + ''.join(f'<path class="route r3 flow" d="{d}" marker-end="url(#met-arr-conc)"/>' for d in r3) + '</g>')

    # 5. Medallions 01-15 with exact city dots & crisp non-overlapping leaders
    R = 13
    for n, (era, _when, x, y, geo, label, anchor) in LESSON_META.items():
        row = rows[n]
        cls_tone = 'dif' if era == 2 else ('conc' if era == 3 else 'ink')
        leader = ''
        if geo is not None:
            gx, gy = xy(*geo)
            # Only draw a leader & city dot when medallion is offset away from the true city coordinates (Europe)
            if abs(gx - x) > 8 or abs(gy - y) > 8:
                leader = f'<circle class="city-dot {cls_tone}" cx="{num(gx)}" cy="{num(gy)}" r="3.2"/><path class="leader {cls_tone}" d="M{num(x)} {num(y)}L{num(gx)} {num(gy)}"/>'
        lx = x + R + 6 if anchor == 'start' else x - R - 6
        ly = y + 4.5
        med.append(f'<g class="st era-g {cls_tone}" data-era="{era}" data-n="{n:02d}">'
                   + leader
                   + f'<circle class="stop mk" cx="{num(x)}" cy="{num(y)}" r="{R}"/>'
                   + t(x, y + 4.6, f'{n:02d}', 13.4, MONO, 600, 'middle', f'var(--{cls_tone})' if cls_tone != 'ink' else 'var(--ink)', cls='sn')
                   + lab(lx, ly, label, anchor, 'var(--ink)', 14.5)
                   + '</g>')
        w = len(label) * 7.4 + R + 12
        hx = x - R - 3 - (w if anchor == 'end' else 0)
        hz.append(f'<a class="hz" href="{row["href"]}" data-n="{n:02d}" data-era="{era}" aria-label="{esc(f"Aula {n:02d}: {row["title"]}. {row["does"]}")}">'
                  f'<desc>Aula {n:02d} · {esc(row["title"])}</desc>'
                  f'<rect class="hit" x="{num(hx)}" y="{num(y - R - 3)}" width="{num(2 * R + 6 + w)}" height="{num(2 * R + 6)}"/></a>')

    return (f'<svg class="vias-svg met-atlas" viewBox="0 0 {W} {H}" role="group" aria-label="Atlas histórico do curso Metodologia Jurídica: '
            f'circulação do direito comum da Europa às Américas, retorno do peso do caso na sistematização e codificação no século XIX.">'
            + ''.join(o) + ''.join(med) + ''.join(hz) + '</svg>')


def build_reading_panel(rows):
    """Unboxed right-hand editorial panel (HTML/CSS): shows selected era thesis or hovered lesson card."""
    rest = ['<div class="met-rd met-rd-all" data-rest="all">'
            '<p class="rd-k">Sécs. XII–XX · Atlas do curso</p>'
            '<p class="rd-q">Do direito comum nos glosadores ao retorno ao real no século XX.</p>'
            '<p class="rd-s">Escolha uma época acima para seguir as rotas no mapa, ou passe o cursor em qualquer número para ler a aula. As aulas 08 e 09 não se prendem a um lugar: estão na lista de aulas, abaixo.</p>'
            '<p class="rd-exams"><span>P1 · aulas 01 a 06</span><span>P2 · aulas 07 a 15</span></p>'
            '<p class="rd-motto"><i>Non ex regula ius sumatur, sed ex iure quod est regula fiat</i> <span>D. 50.17.1</span></p>'
            '</div>']
    for era, (_, when, heading, summary, tone) in ERAS.items():
        rest.append(f'<div class="met-rd {tone}" data-rest="{era}">'
                    f'<p class="rd-k">{esc(when)}</p>'
                    f'<p class="rd-q">{esc(heading)}</p>'
                    f'<p class="rd-s">{esc(summary)}</p>'
                    f'</div>')
    lessons = []
    for n in LESSON_META:
        r = rows[n]
        era, when, *_ = LESSON_META[n]
        tone = 'dif' if era == 2 else ('conc' if era == 3 else 'ink')
        lessons.append(f'<div class="met-rd {tone}" data-n="{n:02d}" aria-hidden="true">'
                       f'<span class="rd-n">{n:02d}</span>'
                       f'<p class="rd-k">{esc(when)}</p>'
                       f'<p class="rd-cases">{esc(r["title"])}</p>'
                       f'<p class="rd-yr">{r["min"]} min de leitura</p>'
                       f'<p class="rd-does">{esc(r["does"])}</p>'
                       f'</div>')
    return '<div class="met-read">' + ''.join(rest) + ''.join(lessons) + '</div>'


def build_phone(rows):
    W, X = 360, 56
    s, o, y = Stops(rows, phone=True), [], 28
    units = [
        ('I · O DIREITO COMUM', 'var(--ink)', range(1, 7), True),
        ('II · A SISTEMATIZAÇÃO', 'var(--dif)', range(7, 11), False),
        ('III · TRADIÇÃO E CODIFICAÇÃO', 'var(--conc)', range(11, 16), False),
    ]
    y_start = None
    for idx, (label, col, ns, cut_after) in enumerate(units):
        if idx:
            y += 38
        o.append(t(X - 18, y, label, 12.5, SANS, 700, 'start', col, track=.1))
        y += 14
        if y_start is None:
            y_start = y
        for n in ns:
            lines = textwrap.wrap(rows[n]['title'], 36)[:2]  # two lines at most, so no title leaves the 360-wide sheet
            y += 34
            s.add(n, X, y, 'left')
            for k, line in enumerate(lines):
                o.append(t(X + 20, y + 5 + 17 * k, line, 14.5, SERIF, 400, 'start', 'var(--ink)', italic=True))
            y += 17 * (len(lines) - 1)
        if cut_after:
            y += 24
            o.append(f'<path class="stopbar" d="M{X - 14} {y}H{X + 14}"/>'
                     + t(W - 8, y + 4, 'P1 | P2', 12.5, MONO, 600, 'end', 'var(--conc)'))
    o.append(f'<path class="road" d="M{X} {y_start + 10}V{y}"/>')
    H = y + 36
    return (f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" aria-label="Programa de Metodologia Jurídica em três unidades; cada aula é um número.">'
            + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>')


MET_CSS = """
/* Open Contratos-bar drafting grid: unboxed, wide, razor sharp */
header.front-title, .front-main > section, .endnote { width: min(100%, 1680px); padding-inline: clamp(16px, 4vw, 64px); }
header.front-title { padding-block: clamp(20px, 3.2vh, 36px) 0; }
header.front-title h1 { max-width: none; font-size: clamp(34px, 4.4vw, 82px); margin-block: 8px 6px; }
header.front-title .front-deck { max-width: 80ch; font-size: clamp(17px, 1.3vw, 23px); }
.front-drawing { padding-top: 6px; padding-bottom: 12px; }
.met-own { border: 0; box-shadow: none; }

/* Interactive HTML/CSS Era filter bar */
.era-bar {
  display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: baseline;
  margin: 6px 0 10px; padding: 10px 0 12px; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule);
}
.era-bar button {
  all: unset; cursor: pointer; font: 500 13px/1.4 var(--sans); color: var(--ink-2);
  padding: 4px 0; border-bottom: 2px solid transparent; transition: color .15s ease, border-color .15s ease;
}
.era-bar button:hover, .era-bar button:focus-visible { color: var(--ink); }
.era-bar button[aria-selected="true"] { color: var(--dif); font-weight: 700; border-bottom-color: var(--dif); }
.era-bar button[data-pick="3"][aria-selected="true"] { color: var(--conc); border-bottom-color: var(--conc); }
.era-bar button[data-pick="1"][aria-selected="true"] { color: var(--ink); border-bottom-color: var(--ink); }

/* 2-column open atlas stage: unboxed map left + hairline editorial reader right */
.met-stage {
  display: grid; grid-template-columns: minmax(0, 1.85fr) minmax(260px, 1fr);
  gap: clamp(24px, 3.5vw, 56px); align-items: center;
}
.met-map-wrap { width: 100%; }
.met-atlas { display: block; width: 100%; height: auto; overflow: visible; }

/* Sharp vector land styles (NO sea box, NO stacked blur halos) */
.met-atlas .grat path { fill: none; stroke: var(--grid-major); stroke-width: .7; stroke-dasharray: 2 5; }
.met-atlas .grat text { opacity: .65; }
.met-atlas .rose-ring { fill: none; stroke: var(--ink-2); stroke-width: .7; opacity: .7; }
.met-atlas .rose-ring-in { fill: none; stroke: var(--ink-2); stroke-width: .45; opacity: .45; }
.met-atlas .rose-diag { fill: none; stroke: var(--ink-2); stroke-width: .6; opacity: .55; }
.met-atlas .rose-lit { fill: var(--paper); stroke: var(--ink-2); stroke-width: .7; stroke-linejoin: round; }
.met-atlas .rose-dark-n { fill: var(--ink); stroke: var(--ink); stroke-width: .7; stroke-linejoin: round; }
.met-atlas .rose-dark { fill: var(--ink-2); stroke: var(--ink-2); stroke-width: .7; stroke-linejoin: round; opacity: .85; }
.met-atlas .rose-pin { fill: var(--paper); stroke: var(--ink); stroke-width: .7; }
.met-atlas .land-africa { fill: var(--paper-2); fill-opacity: .22; stroke: var(--ink-2); stroke-width: .6; stroke-dasharray: 2 3; opacity: .55; }
.met-atlas .land-ctx { fill: var(--paper-2); fill-opacity: .5; stroke: var(--ink-2); stroke-width: .85; stroke-linejoin: round; }
.met-atlas .land-ame { fill: var(--paper-2); fill-opacity: .85; stroke: var(--ink); stroke-width: 1.05; stroke-linejoin: round; }
.met-atlas .land-eur { fill: var(--dif-wash); fill-opacity: .65; stroke: var(--dif); stroke-width: 1.1; stroke-linejoin: round; }

/* Geospatial routes + animations */
@keyframes met-march { to { stroke-dashoffset: -24; } }
.met-atlas .route { fill: none; stroke-linecap: round; transition: opacity .22s ease, stroke-width .18s ease; }
.met-atlas .route.r1 { stroke: var(--ink); stroke-width: 1.6; }
.met-atlas .route.r2 { stroke: var(--dif); stroke-width: 1.8; stroke-dasharray: 6 6; }
.met-atlas .route.r3 { stroke: var(--conc); stroke-width: 1.8; stroke-dasharray: 7 5; }
.met-atlas .route.flow { animation: met-march 2.4s linear infinite; }
.met-atlas .leader { fill: none; stroke-width: .9; opacity: .65; }
.met-atlas .leader.ink { stroke: var(--ink); }
.met-atlas .leader.dif { stroke: var(--dif); }
.met-atlas .leader.conc { stroke: var(--conc); }
.met-atlas .city-dot.ink { fill: var(--ink); }
.met-atlas .city-dot.dif { fill: var(--dif); }
.met-atlas .city-dot.conc { fill: var(--conc); }
.met-atlas .stop { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; transition: fill .15s ease, stroke .15s ease; }
.met-atlas .st.ink .stop.mk { stroke: var(--ink); }
.met-atlas .st.dif .stop.mk { stroke: var(--dif); }
.met-atlas .st.conc .stop.mk { stroke: var(--conc); }
.met-atlas .hit { fill: transparent; stroke: none; }
.met-atlas a.hz { cursor: pointer; outline: none; }
.met-atlas a.hz:focus-visible .hit { stroke: var(--dif); stroke-width: 1.5; }
.met-atlas .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4.5px; stroke-linejoin: round; }
.met-atlas .era-g { transition: opacity .22s ease; }

/* Era filtering & lesson hover lighting */
.met-stage[data-era="1"] .era-g:not([data-era="1"]),
.met-stage[data-era="2"] .era-g:not([data-era="2"]),
.met-stage[data-era="3"] .era-g:not([data-era="3"]) { opacity: .16; }
.met-stage[data-era="1"] .route:not(.r1),
.met-stage[data-era="2"] .route:not(.r2),
.met-stage[data-era="3"] .route:not(.r3) { animation: none; }
.met-stage[data-on] .st[data-n] { opacity: .28; }
""" + ''.join(
    f'.met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"]{{opacity:1}}\n'
    f'.met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop{{fill:var(--dif);stroke:var(--dif)}}\n'
    f'.met-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop+.sn{{fill:var(--paper)}}\n'
    f'.met-stage[data-on="{n:02d}"] .met-rd[data-n="{n:02d}"]{{opacity:1;pointer-events:auto}}\n' for n in range(1, 16)
) + """
/* Right editorial reading panel (no box) */
.met-read {
  position: relative; min-height: 250px; border-left: 1.5px solid var(--ink);
  padding: 6px 0 6px clamp(20px, 2.4vw, 34px);
}
.met-rd {
  position: absolute; inset: 6px 0 auto clamp(20px, 2.4vw, 34px);
  opacity: 0; transition: opacity .18s ease; pointer-events: none;
}
.met-stage[data-era="all"] .met-rd[data-rest="all"],
.met-stage[data-era="1"] .met-rd[data-rest="1"],
.met-stage[data-era="2"] .met-rd[data-rest="2"],
.met-stage[data-era="3"] .met-rd[data-rest="3"] { position: static; opacity: 1; }
.met-stage[data-on] .met-rd[data-rest] { opacity: 0; position: absolute; }
.rd-k { font: 12px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin: 0 0 12px; }
.rd-q { font: 500 clamp(22px, 2.1vw, 30px)/1.22 var(--serif); color: var(--ink); margin: 0 0 14px; max-width: 24ch; }
.rd-s { font: 16px/1.55 var(--serif); color: var(--ink-2); margin: 0 0 18px; max-width: 38ch; }
.rd-exams { display: flex; flex-wrap: wrap; gap: 14px; font: 500 12px var(--mono); color: var(--conc); margin: 0 0 14px; }
.rd-motto { font: 400 14.5px/1.5 var(--serif); color: var(--ink-2); margin: 0; border-top: 1px solid var(--rule); padding-top: 12px; }
.rd-motto span { font: 500 11.5px var(--mono); margin-left: 8px; color: var(--muted); }
.rd-n { display: inline-block; font: 700 15px var(--mono); border: 1.6px solid currentColor; padding: 2px 7px; margin-bottom: 12px; }
.met-rd.conc .rd-n { color: var(--conc); } .met-rd.dif .rd-n { color: var(--dif); } .met-rd.ink .rd-n { color: var(--ink); }
.rd-cases { font: 700 clamp(20px, 1.9vw, 26px)/1.2 var(--sans); color: var(--ink); margin: 0 0 6px; }
.rd-yr { font: 13.5px var(--mono); color: var(--muted); margin: 0 0 14px; }
.rd-does { font: italic 18px/1.45 var(--serif); color: var(--ink); margin: 0; max-width: 34ch; }

/* Below drawing: hairline-only exam/start strip and bibliography, matching Contratos */
.front-exam { display: block; padding-top: 18px; padding-bottom: 52px; }
.front-exam-content { display: block; }
.front-exam-card, .front-exam .exam-card {
  display: grid; grid-template-columns: 1fr 1.8fr auto; column-gap: clamp(24px, 3vw, 48px); row-gap: 10px; align-items: start;
  border: 0 !important; box-shadow: none !important; background: transparent !important;
  padding: 18px 0 0 !important; border-top: 1px solid var(--ink) !important; width: 100% !important; max-width: none !important;
}
.front-exam .exam-card > h2 { grid-column: 1; grid-row: 1 / span 2; font: 700 clamp(21px, 1.7vw, 28px)/1.15 var(--sans); margin: 0; }
.front-exam .exam-card > p { grid-column: 2; grid-row: 1 / span 2; margin: 0; font: 400 17px/1.55 var(--serif); color: var(--ink-2); }
.front-exam .exam-card > a { grid-column: 3; justify-self: start; min-width: 220px; }
.front-bibliografia {
  display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: clamp(24px, 3vw, 48px); align-items: start;
  padding-top: 18px; padding-bottom: 36px; border-top: 0;
  background: linear-gradient(var(--ink), var(--ink)) no-repeat;
  background-size: calc(100% - 2 * clamp(16px, 4vw, 64px)) 1px;
  background-position: clamp(16px, 4vw, 64px) 0;
}
.front-bibliografia > h2 { grid-column: 1; margin: 0; font-size: clamp(21px, 1.7vw, 28px); }
.front-bibliografia > .front-bib-group { margin-top: 0; }
.front-bibliografia > .front-bib-group:nth-of-type(1) { grid-column: 2; }
.front-bibliografia > .front-bib-group:nth-of-type(2) { grid-column: 3 / -1; }
.front-bibliografia > .front-bib-group:nth-of-type(2) ul { columns: 2; column-gap: clamp(24px, 3vw, 48px); }
.front-bibliografia > .front-bib-group li { break-inside: avoid; max-width: none; }

@media (prefers-reduced-motion: reduce) { .met-atlas .route.flow, .met-rd, .met-atlas .era-g { animation: none !important; transition: none !important; } }
@media (max-width: 960px) and (orientation:portrait) {
  .met-stage { grid-template-columns: 1fr; }
  .met-read { display: none; }
  .front-exam .exam-card, .front-bibliografia { grid-template-columns: minmax(0, 1fr); row-gap: 12px; }
  .front-exam .exam-card > h2, .front-exam .exam-card > p, .front-exam .exam-card > a,
  .front-bibliografia > h2, .front-bibliografia > .front-bib-group { grid-column: 1 !important; grid-row: auto !important; }
  .front-bibliografia > .front-bib-group:nth-of-type(2) ul { columns: 1; }
}
"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    era_bar = (
        '<div class="era-bar" role="tablist" aria-label="Épocas históricas do curso">'
        '<button type="button" role="tab" aria-selected="true" data-pick="all">Todo o percurso (15)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="1">I · Sécs. XII–XVII · Direito Comum (P1)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="2">II · Séc. XVIII · Sistematização (P2)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="3">III · Sécs. XIX–XX · Codificação e Brasil (P2)</button>'
        '</div>'
    )
    desk = (
        '<div id="met-mapa" class="met-own">'
        + era_bar
        + '<div class="met-stage" data-era="all">'
        + '<div class="met-map-wrap">' + build_desktop(rows) + '</div>'
        + build_reading_panel(rows)
        + '</div></div>'
        '<script>(function(){var wrap=document.getElementById("met-mapa");if(!wrap)return;'
        'var st=wrap.querySelector(".met-stage");var btns=[].slice.call(wrap.querySelectorAll(".era-bar button"));'
        'function pick(e){st.setAttribute("data-era",e);btns.forEach(function(b){b.setAttribute("aria-selected",String(b.getAttribute("data-pick")===e));});}'
        'btns.forEach(function(b){b.addEventListener("click",function(){pick(b.getAttribute("data-pick"));});});'
        'function on(n){if(n)st.setAttribute("data-on",n);else st.removeAttribute("data-on");}'
        'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
        'var map=wrap.querySelector(".met-map-wrap");'
        'map.addEventListener("pointerover",function(e){on(z(e));});'
        'map.addEventListener("pointerleave",function(){on("");});'
        'map.addEventListener("focusin",function(e){on(z(e));});'
        'map.addEventListener("focusout",function(){on("");});})();</script>'
    )
    phone = '<figure class="vias-fig phone-fig met-own" aria-label="Programa do curso">' + build_phone(rows) + '</figure>'
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CTRL_CSS + MET_CSS, 'map': True}
    data.pop('scene', None)
    data.pop('index', None)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the historical atlas in {DATA.name}')


if __name__ == '__main__':
    main()
