#!/usr/bin/env python3
"""Direito Latino-americano front: unboxed continental court atlas & reading panel.

  object   an open copperplate cartographic atlas spanning from Mexico and Haiti down to
           Buenos Aires and Montevideo using real Natural Earth vector paths (ne50_atlantic.json),
           paired with an interactive thematic scope switcher and hairline editorial reading panel:
           - I · Transição e soberania (01–06): Haiti/Cádiz, cortes comparadas, ADPF 153 × Gomes Lund,
             Colômbia JEP, Gelman vs. Uruguai, Bolívia × OC-28
           - II · Litígio estrutural e saúde (07–09): T-153 × ADPF 347, T-025 deslocados, STA 175 × Tema 1234
           - III · P2: Convencionalidade, última palavra e mandatos (10–12): Brasil × Colômbia (bloco e
             convencionalidade), Argentina × México (Fontevecchia · CT 293/2011), Colômbia × Brasil
             (Petro Urrego · C-030 · ADI 5.526 · fulanização)
  hand     unboxed open drafting sheet (no frame, no drop shadow), warm paper country washes, crisp 0.85–1.05px
           borders, half-shaded compass rose, sweeping curved routes, circular numbered medallions.
usage: latino_front.py   (rewrites drawing in tools/fronts/data/direito-latino-americano.json; then run front.py)
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

import front  # noqa: E402
from contratos_front import t, esc, num  # noqa: E402
from controle_front import Stops, CSS as CTRL_CSS  # noqa: E402

SLUG = 'direito-latino-americano'
DATA = HERE.parent / 'data' / f'{SLUG}.json'
GEO = R / 'tools' / 'figkit' / 'geo' / 'ne50_atlantic.json'
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'

# Isotropic equirectangular projection fitted to all of Latin America (-118..-33, +32..-56)
LON0, LAT1, LATC, SC = -118.0, 32.0, -10.0, 6.45
COSC = math.cos(math.radians(LATC))
OX, OY = 82.0, 26.0


def xy(lon, lat):
    return OX + (lon - LON0) * COSC * SC, OY + (LAT1 - lat) * SC


def _dp(pts, tol):
    """Douglas-Peucker polyline simplification in projected pixels."""
    if len(pts) <= 3:
        return pts
    x0, y0 = pts[0]
    x1, y1 = pts[-1]
    dx, dy = x1 - x0, y1 - y0
    dlen = math.hypot(dx, dy)
    best_i, best_d = 0, -1.0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = math.hypot(px - x0, py - y0) if dlen == 0 else abs(dy * px - dx * py + x1 * y0 - y1 * x0) / dlen
        if d > best_d:
            best_i, best_d = i, d
    if best_d > tol:
        return _dp(pts[:best_i + 1], tol)[:-1] + _dp(pts[best_i:], tol)
    return [pts[0], pts[-1]]


def build_land_svg():
    ne = json.loads(GEO.read_text(encoding='utf-8'))
    court_codes = ['MEX', 'COL', 'BOL', 'BRA', 'ARG', 'URY']
    hub_codes = ['CRI']
    ctx_codes = [
        'GTM', 'BLZ', 'HND', 'SLV', 'NIC', 'PAN',
        'CUB', 'HTI', 'DOM', 'JAM', 'PRI',
        'VEN', 'GUY', 'SUR', 'ECU', 'PER', 'PRY', 'CHL',
    ]
    fade_codes = ['USA']

    def rings_path(codes, tol=0.95):
        parts = []
        for code in codes:
            for ring in ne.get(code, []):
                pts = [xy(lon, lat) for lon, lat in ring]
                simp = _dp(pts, tol)
                if len(simp) < 3:
                    continue
                if sum(abs(simp[i][0] - simp[0][0]) + abs(simp[i][1] - simp[0][1]) for i in range(len(simp))) < 3.5:
                    continue
                d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in simp) + 'Z'
                parts.append(d)
        return ''.join(parts)

    # Feather top US boundary + extreme ocean edges so land melts seamlessly into paper
    defs = (
        '<defs>'
        '<linearGradient id="lat-gy" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#000"/><stop offset="9%" stop-color="#fff"/><stop offset="100%" stop-color="#fff"/>'
        '</linearGradient>'
        '<mask id="lat-top-fade"><rect x="0" y="0" width="760" height="620" fill="url(#lat-gy)"/></mask>'
        '<marker id="lat-arr-ink" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--ink)" stroke-width="1.3"/></marker>'
        '<marker id="lat-arr-dif" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--dif)" stroke-width="1.3"/></marker>'
        '<marker id="lat-arr-conc" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M1 1.5L7 4L1 6.5" fill="none" stroke="var(--conc)" stroke-width="1.3"/></marker>'
        '</defs>'
    )
    return (
        defs
        + '<g class="land-layer" shape-rendering="geometricPrecision" mask="url(#lat-top-fade)">'
        + f'<path class="land-fade" d="{rings_path(fade_codes, tol=1.1)}"/>'
        + f'<path class="land-ctx" d="{rings_path(ctx_codes, tol=0.95)}"/>'
        + f'<path class="land-court" d="{rings_path(court_codes, tol=0.9)}"/>'
        + f'<path class="land-hub" d="{rings_path(hub_codes, tol=0.75)}"/>'
        + '</g>'
    )


SCOPES = {
    1: ('scope-1', 'I · Transição e soberania (01–06)', 'I · Origens, anistia e regra da maioria',
        'Do constitucionalismo fundacional e autonomia judicial (01–02) aos choques entre anistias, reeleição e a Corte IDH (03–06).', 'ink'),
    2: ('scope-2', 'II · Litígio estrutural e saúde (07–09)', 'II · O juiz dentro das políticas públicas',
        'Do estado de coisas inconstitucional nas prisões e no deslocamento forçado (07–08) à governança judicial da saúde no SUS (09).', 'dif'),
    3: ('scope-3', 'III · P2 · Convencionalidade, última palavra e mandatos (10–12)', 'III · Hierarquia, autoridade e fulanização',
        'Bloco constitucional vs. convencionalidade (10), disputas pela última palavra em Argentina e México (11) e mandatos eletivos (12).', 'conc'),
}

# 7 court cities: (name, court_sub, lon, lat, lx_off, ly_off, anchor)
COURTS = [
    ('Cidade do México', 'SCJN', -99.13, 19.43, -10, 14, 'end'),
    ('San José', 'Corte IDH', -84.09, 9.93, -10, 14, 'end'),
    ('Bogotá', 'Corte Const. · C. Estado', -74.07, 4.71, 10, -8, 'start'),
    ('Brasília', 'STF · STJ', -47.88, -15.79, 10, -8, 'start'),
    ('Sucre', 'TCP', -65.26, -19.03, -10, 4, 'end'),
    ('Buenos Aires', 'CSJN', -58.38, -34.60, -10, 4, 'end'),
    ('Montevidéu', 'SCJ', -56.16, -34.90, 10, 8, 'start'),
]

# 12 lessons placed along dialogue arcs / hubs (verified mathematically & visually for zero overlaps):
# (scope, tone, when, who, cases, x, y, leader_geo_or_None, label, anchor)
LESSON_META = {
    1:  (1, 'ink', 'Haiti · Cádiz · 1791–1812', 'Fundações constitucionais', 'Haiti × Cádiz · projetos',
         428, 84, (-72.34, 18.54), 'Haiti · Cádiz', 'start'),
    2:  (1, 'ink', '1990–2015 · 5 cortes', 'Engelmann & Bandeira', 'Autonomia e recrutamento',
         388, 502, None, 'cortes · 1990–2015', 'end'),
    3:  (1, 'ink', 'STF × Corte IDH · 2010', 'STF × Corte IDH', 'ADPF 153 × Gomes Lund',
         462, 143, None, 'ADPF 153 × Gomes Lund', 'start'),
    4:  (1, 'ink', '2013–2017 · Colômbia', 'Corte Constitucional', 'C-579 · C-694 · C-674 (JEP)',
         394, 240, (-74.07, 4.71), 'transição · JEP', 'start'),
    5:  (1, 'ink', 'Corte IDH × Uruguai · 2011–2013', 'Corte IDH × SCJ Uruguai', 'Gelman × Sentencia 20/2013',
         289, 352, None, 'Gelman · Uruguai', 'end'),
    6:  (1, 'ink', 'TCP Bolívia × Corte IDH · 2017–2021', 'TCP Bolívia × Corte IDH', 'SCP 0084/2017 × OC-28/21',
         317, 259, None, 'Bolívia · OC-28', 'end'),
    7:  (2, 'dif', 'Colômbia ↔ Brasil · 1998–2023', 'Corte Const. ↔ STF', 'T-153/1998 × ADPF 347',
         464, 261, None, 'T-153 · ADPF 347', 'start'),
    8:  (2, 'dif', '2004–2009 · Colômbia', 'Corte Constitucional', 'T-025/2004 · Auto 008/2009',
         342, 302, (-74.07, 4.71), 'T-025 · deslocados', 'end'),
    9:  (2, 'dif', '2009–2024 · Brasil', 'STF · Saúde', 'STA 175 · Tema 6 · Tema 1234',
         570, 412, (-47.88, -15.79), 'Saúde · Tema 1234', 'start'),
    10: (3, 'conc', '1977–2025 · Brasil ↔ Colômbia', 'STF/STJ ↔ Corte Const./CE', 'RE 466.343 · IAC 20 × C-146/2021',
         553, 196, None, 'bloco · convencionalidade', 'start'),
    11: (3, 'conc', '2011–2025 · Corte IDH ↔ AR & MX', 'CSJN Argentina ↔ SCJN México', 'Fontevecchia · CT 293/2011',
         206, 224, None, 'Argentina · México', 'end'),
    12: (3, 'conc', '2013–2024 · Colômbia ↔ Brasil', 'Petro · C-030 · SU-381 ↔ STF', 'Art. 23.2 · ADI 5.526 · fulanização',
         466, 404, None, 'mandatos · fulanização', 'end'),
}


def lesson_rows(data):
    rows = {}
    for l in data['lessons']:
        n = int(l['href'][5:7])
        rows[n] = {
            'n': n,
            'href': l['href'],
            'title': l['title'],
            'does': l['reg']['does'],
            'min': front._minutes(SLUG, l['href']) or 20,
        }
    assert sorted(rows) == list(range(1, 13)), sorted(rows)
    return rows


def build_desktop(rows):
    W, H = 740, 610
    o, med, hz = [], [], []

    # Coordinates of the 7 court capitals
    p_mex = xy(-99.13, 19.43)
    p_sjo = xy(-84.09, 9.93)
    p_bog = xy(-74.07, 4.71)
    p_bsb = xy(-47.88, -15.79)
    p_suc = xy(-65.26, -19.03)
    p_bue = xy(-58.38, -34.60)
    p_mvd = xy(-56.16, -34.90)

    # 1. Whisper-quiet unboxed graticules (Equador, Capricórnio, two meridians)
    eq_y = xy(0, 0)[1]
    cap_y = xy(0, -23.44)[1]
    mer_w = xy(-90, 0)[0]
    mer_e = xy(-45, 0)[0]
    o.append(
        '<g class="grat" aria-hidden="true">'
        f'<path d="M32 {num(eq_y)}H706M32 {num(cap_y)}H706M{num(mer_w)} 24V585M{num(mer_e)} 24V585"/>'
        + t(704, eq_y - 5, 'Equador', 9.5, MONO, 400, 'end', 'var(--ink-2)')
        + t(704, cap_y - 5, 'Trópico de Capricórnio', 9.5, MONO, 400, 'end', 'var(--ink-2)')
        + '</g>'
    )

    # 2. Classic copperplate half-shaded compass rose in open southwest Pacific ocean
    cx, cy = 96, 496
    o.append(
        '<g class="rose" aria-hidden="true">'
        f'<circle class="rose-ring" cx="{cx}" cy="{cy}" r="18"/>'
        f'<circle class="rose-ring-in" cx="{cx}" cy="{cy}" r="13"/>'
        f'<path class="rose-diag" d="M{cx - 8} {cy - 8}L{cx + 8} {cy + 8}M{cx + 8} {cy - 8}L{cx - 8} {cy + 8}"/>'
        f'<path class="rose-lit" d="M{cx} {cy}L{cx - 3.3} {cy - 3.3}L{cx} {cy - 18}Z'
        f'M{cx} {cy}L{cx + 3.3} {cy - 3.3}L{cx + 18} {cy}Z'
        f'M{cx} {cy}L{cx + 3.3} {cy + 3.3}L{cx} {cy + 18}Z'
        f'M{cx} {cy}L{cx - 3.3} {cy + 3.3}L{cx - 18} {cy}Z"/>'
        f'<path class="rose-dark-n" d="M{cx} {cy}L{cx + 3.3} {cy - 3.3}L{cx} {cy - 18}Z"/>'
        f'<path class="rose-dark" d="M{cx} {cy}L{cx + 3.3} {cy + 3.3}L{cx + 18} {cy}Z'
        f'M{cx} {cy}L{cx - 3.3} {cy + 3.3}L{cx} {cy + 18}Z'
        f'M{cx} {cy}L{cx - 3.3} {cy - 3.3}L{cx - 18} {cy}Z"/>'
        f'<circle class="rose-pin" cx="{cx}" cy="{cy}" r="1.8"/>'
        + t(cx, cy - 23, 'N', 9.5, MONO, 600, 'middle', 'var(--ink)')
        + '</g>'
    )

    # 3. Full Latin America coastlines + subtle ocean labels
    o.append(build_land_svg())
    o.append(
        '<g class="sea-labels" aria-hidden="true">'
        + t(304, 66, 'MAR DO CARIBE', 9.5, SERIF, 400, 'middle', 'var(--muted)', italic=True, track=.22)
        + t(136, 326, 'OCEANO PACÍFICO', 9.5, SERIF, 400, 'middle', 'var(--muted)', italic=True, track=.24)
        + t(626, 476, 'OCEANO ATLÂNTICO', 9.5, SERIF, 400, 'middle', 'var(--muted)', italic=True, track=.22)
        + '</g>'
    )

    # 4. Dialogue routes across the three thematic groups (passing cleanly through medallions!)
    r1 = [
        f'M{num(p_bog[0])} {num(p_bog[1])}C368 296 402 420 {num(p_bue[0])} {num(p_bue[1])}',
        f'M{num(p_sjo[0])} {num(p_sjo[1])}C428 86 528 128 {num(p_bsb[0])} {num(p_bsb[1])}',
        f'M{num(p_sjo[0])} {num(p_sjo[1])}C242 306 272 424 {num(p_mvd[0])} {num(p_mvd[1])}',
        f'M{num(p_sjo[0])} {num(p_sjo[1])}C286 240 338 302 {num(p_suc[0])} {num(p_suc[1])}',
    ]
    o.append('<g class="scope-g" data-scope="1">' + ''.join(f'<path class="route r1" d="{d}" marker-end="url(#lat-arr-ink)"/>' for d in r1) + '</g>')

    r2 = [
        f'M{num(p_bog[0])} {num(p_bog[1])}C458 246 484 272 {num(p_bsb[0])} {num(p_bsb[1])}',
    ]
    o.append('<g class="scope-g" data-scope="2">' + ''.join(f'<path class="route r2 flow" d="{d}" marker-end="url(#lat-arr-dif)"/>' for d in r2) + '</g>')

    r3 = [
        f'M{num(p_bog[0])} {num(p_bog[1])}C558 120 620 224 {num(p_bsb[0])} {num(p_bsb[1])}',
        f'M{num(p_sjo[0])} {num(p_sjo[1])}C248 164 218 142 {num(p_mex[0])} {num(p_mex[1])}',
        f'M{num(p_sjo[0])} {num(p_sjo[1])}C144 218 188 372 {num(p_bue[0])} {num(p_bue[1])}',
        f'M{num(p_bog[0])} {num(p_bog[1])}C418 378 474 456 {num(p_bsb[0])} {num(p_bsb[1])}',
    ]
    o.append('<g class="scope-g" data-scope="3">' + ''.join(f'<path class="route r3 flow" d="{d}" marker-end="url(#lat-arr-conc)"/>' for d in r3) + '</g>')

    # 5. All 7 court pins (under medallions, haloed serif typography)
    court_g = ['<g class="courts-pins">']
    for cname, csub, lon, lat, lx_off, ly_off, anchor in COURTS:
        cx_p, cy_p = xy(lon, lat)
        court_g.append(
            f'<circle cx="{num(cx_p)}" cy="{num(cy_p)}" r="6" class="court-ring"/>'
            f'<circle cx="{num(cx_p)}" cy="{num(cy_p)}" r="2.7" class="court-dot"/>'
            + t(cx_p + lx_off, cy_p + ly_off, cname, 12.5, SANS, 700, anchor, 'var(--ink)', cls='halo')
            + t(cx_p + lx_off, cy_p + ly_off + 12, csub, 9.5, MONO, 500, anchor, 'var(--ink-2)', cls='halo')
        )
    court_g.append('</g>')
    o.append(''.join(court_g))

    # 6. Medallions 01..12 + generous invisible hit targets
    R_MED = 10.5
    for n, (scope, tone, _when, _who, _cases, x, y, geo, label, anchor) in LESSON_META.items():
        row = rows[n]
        leader = ''
        if geo is not None:
            gx, gy = xy(*geo)
            leader = f'<circle class="city-dot {tone}" cx="{num(gx)}" cy="{num(gy)}" r="3.1"/><path class="leader {tone}" d="M{num(x)} {num(y)}L{num(gx)} {num(gy)}"/>'
        lx = x + R_MED + 6 if anchor == 'start' else x - R_MED - 6
        ly = y + 4.5
        col_txt = f'var(--{tone})' if tone != 'ink' else 'var(--ink)'
        med.append(
            f'<g class="st scope-g {tone}" data-scope="{scope}" data-n="{n:02d}">'
            + leader
            + f'<circle class="stop mk" cx="{num(x)}" cy="{num(y)}" r="{R_MED}"/>'
            + t(x, y + 3.8, f'{n:02d}', 10.5, MONO, 600, 'middle', col_txt, cls='sn')
            + t(lx, ly, label, 13.5, SERIF, 400, anchor, 'var(--ink)', italic=True, cls='sl halo')
            + '</g>'
        )
        w = len(label) * 7.0 + R_MED + 14
        hx = x - R_MED - 4 - (w if anchor == 'end' else 0)
        hz.append(
            f'<a class="hz" href="{row["href"]}" data-n="{n:02d}" data-scope="{scope}" '
            f'aria-label="{esc(f"Aula {n:02d}: {row["title"]}. {row["does"]}")}">'
            f'<desc>Aula {n:02d} · {esc(row["title"])}</desc>'
            f'<rect class="hit" x="{num(hx)}" y="{num(y - R_MED - 4)}" width="{num(2 * R_MED + 8 + w)}" height="{num(2 * R_MED + 8)}"/></a>'
        )

    return (
        f'<svg class="vias-svg lat-atlas" viewBox="0 0 {W} {H}" role="group" '
        'aria-label="Mapa das sete cortes e das doze aulas de Direito Latino-americano.">'
        + ''.join(o) + ''.join(med) + ''.join(hz) + '</svg>'
    )


def build_reading_panel(rows):
    rest = [
        '<div class="lat-rd" data-rest="all">'
        '<p class="rd-k">DIR03057 · Atlas das cortes</p>'
        '<p class="rd-q">Sete cortes, uma conversa que atravessa o continente.</p>'
        '<p class="rd-s">Escolha uma unidade acima para destacar as decisões no mapa, ou passe o cursor em qualquer número para ler o diálogo entre os tribunais.</p>'
        '<p class="rd-exams"><span>Atividade · aulas 01 a 09</span><span>Prova · aulas 10 a 12</span></p>'
        '</div>'
    ]
    for sc, (_sid, when, heading, summary, tone) in SCOPES.items():
        rest.append(
            f'<div class="lat-rd {tone}" data-rest="{sc}">'
            f'<p class="rd-k">{esc(when)}</p>'
            f'<p class="rd-q">{esc(heading)}</p>'
            f'<p class="rd-s">{esc(summary)}</p>'
            '</div>'
        )
    lessons = []
    for n in range(1, 13):
        r = rows[n]
        scope, tone, when, who, cases, *_ = LESSON_META[n]
        lessons.append(
            f'<div class="lat-rd {tone}" data-n="{n:02d}" aria-hidden="true">'
            f'<span class="rd-n">{n:02d}</span>'
            f'<p class="rd-k">{esc(when)}</p>'
            f'<p class="rd-who">{esc(who)}</p>'
            f'<p class="rd-cases">{esc(r["title"])}</p>'
            f'<p class="rd-yr">{esc(cases)} · {r["min"]} min de leitura</p>'
            f'<p class="rd-does">{esc(r["does"])}</p>'
            '</div>'
        )
    return '<div class="lat-read">' + ''.join(rest) + ''.join(lessons) + '</div>'


def build_phone(rows):
    W, X = 380, 44
    s, o, y = Stops(rows, phone=True), [], 28
    units = [
        ('I · TRANSIÇÃO E SOBERANIA', 'var(--ink)', range(1, 7), False),
        ('II · LITÍGIO ESTRUTURAL E SAÚDE', 'var(--dif)', range(7, 10), True),
        ('III · P2 · CONVENCIONALIDADE E MANDATOS', 'var(--conc)', range(10, 13), False),
    ]
    y_start = None
    for idx, (label, col, ns, cut_after) in enumerate(units):
        if idx:
            y += 38
        o.append(t(X - 18, y, label, 11.5, SANS, 700, 'start', col, track=.08))
        y += 14
        if y_start is None:
            y_start = y
        for n in ns:
            y += 34
            s.add(n, X, y, 'left')
            o.append(t(X + 18, y + 4.5, rows[n]['title'], 13.0, SERIF, 400, 'start', 'var(--ink)', italic=True))
        if cut_after:
            y += 24
            o.append(f'<path class="stopbar" d="M{X - 14} {y}H{X + 14}"/>'
                     + t(W - 8, y + 4, 'ATIVIDADE | PROVA', 11.0, MONO, 600, 'end', 'var(--conc)'))
    o.append(f'<path class="road" d="M{X} {y_start + 10}V{y}"/>')
    H = y + 36
    return (
        f'<svg class="vias-svg" viewBox="0 0 {W} {H}" role="group" '
        'aria-label="Programa de Direito Latino-americano em três partes; cada aula é um número.">'
        + ''.join(o) + ''.join(s.svg) + ''.join(s.hz) + '</svg>'
    )


LAT_CSS = """
header.front-title, .front-main > section, .endnote { width: min(100%, 1680px); padding-inline: clamp(16px, 4vw, 64px); }
header.front-title { padding-block: clamp(20px, 3.2vh, 36px) 0; }
header.front-title h1 { max-width: none; font-size: clamp(34px, 4.4vw, 82px); margin-block: 8px 6px; }
header.front-title .front-deck { max-width: 80ch; font-size: clamp(17px, 1.3vw, 23px); }
.front-drawing { padding-top: 6px; padding-bottom: 12px; }
.lat-own { border: 0; box-shadow: none; }

.scope-bar {
  display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: baseline;
  margin: 6px 0 10px; padding: 10px 0 12px; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule);
}
.scope-bar button {
  all: unset; cursor: pointer; font: 500 13px/1.4 var(--sans); color: var(--ink-2);
  padding: 4px 0; border-bottom: 2px solid transparent; transition: color .15s ease, border-color .15s ease;
}
.scope-bar button:hover, .scope-bar button:focus-visible { color: var(--ink); }
.scope-bar button[aria-selected="true"] { color: var(--ink); font-weight: 700; border-bottom-color: var(--ink); }
.scope-bar button[data-pick="2"][aria-selected="true"] { color: var(--dif); border-bottom-color: var(--dif); }
.scope-bar button[data-pick="3"][aria-selected="true"] { color: var(--conc); border-bottom-color: var(--conc); }

.lat-stage {
  display: grid; grid-template-columns: minmax(0, min(65%, calc((100vh - 220px) * 740 / 610))) minmax(270px, 1fr);
  gap: clamp(24px, 3.6vw, 56px); align-items: center;
}
.lat-map-wrap { width: 100%; }
.lat-atlas { display: block; width: 100%; height: auto; overflow: visible; }

.lat-atlas .grat path { fill: none; stroke: var(--grid-major); stroke-width: .7; stroke-dasharray: 2 5; }
.lat-atlas .grat text { opacity: .65; }
.lat-atlas .rose-ring { fill: none; stroke: var(--ink-2); stroke-width: .7; opacity: .7; }
.lat-atlas .rose-ring-in { fill: none; stroke: var(--ink-2); stroke-width: .45; opacity: .45; }
.lat-atlas .rose-diag { fill: none; stroke: var(--ink-2); stroke-width: .6; opacity: .55; }
.lat-atlas .rose-lit { fill: var(--paper); stroke: var(--ink-2); stroke-width: .7; stroke-linejoin: round; }
.lat-atlas .rose-dark-n { fill: var(--ink); stroke: var(--ink); stroke-width: .7; stroke-linejoin: round; }
.lat-atlas .rose-dark { fill: var(--ink-2); stroke: var(--ink-2); stroke-width: .7; stroke-linejoin: round; opacity: .85; }
.lat-atlas .rose-pin { fill: var(--paper); stroke: var(--ink); stroke-width: .7; }
.lat-atlas .land-fade { fill: var(--paper-2); fill-opacity: .22; stroke: var(--ink-2); stroke-width: .65; stroke-linejoin: round; opacity: .6; }
.lat-atlas .land-ctx { fill: var(--paper-2); fill-opacity: .42; stroke: var(--ink-2); stroke-width: .75; stroke-linejoin: round; }
.lat-atlas .land-court { fill: var(--paper-2); fill-opacity: .85; stroke: var(--ink); stroke-width: 1.0; stroke-linejoin: round; }
.lat-atlas .land-hub { fill: var(--dif-wash); fill-opacity: .6; stroke: var(--dif); stroke-width: 1.05; stroke-linejoin: round; }
.lat-atlas .court-ring { fill: var(--paper); stroke: var(--ink); stroke-width: 1.1; }
.lat-atlas .court-dot { fill: var(--ink); }

@keyframes lat-march { to { stroke-dashoffset: -24; } }
.lat-atlas .route { fill: none; stroke-linecap: round; transition: opacity .22s ease; }
.lat-atlas .route.r1 { stroke: var(--ink); stroke-width: 1.5; }
.lat-atlas .route.r2 { stroke: var(--dif); stroke-width: 1.7; stroke-dasharray: 6 6; }
.lat-atlas .route.r3 { stroke: var(--conc); stroke-width: 1.75; stroke-dasharray: 7 5; }
.lat-atlas .route.flow { animation: lat-march 2.4s linear infinite; }
.lat-atlas .leader { fill: none; stroke-width: .9; opacity: .65; }
.lat-atlas .leader.ink { stroke: var(--ink); }
.lat-atlas .leader.dif { stroke: var(--dif); }
.lat-atlas .leader.conc { stroke: var(--conc); }
.lat-atlas .city-dot.ink { fill: var(--ink); }
.lat-atlas .city-dot.dif { fill: var(--dif); }
.lat-atlas .city-dot.conc { fill: var(--conc); }
.lat-atlas .stop { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; transition: fill .15s ease, stroke .15s ease; }
.lat-atlas .st.ink .stop.mk { stroke: var(--ink); }
.lat-atlas .st.dif .stop.mk { stroke: var(--dif); }
.lat-atlas .st.conc .stop.mk { stroke: var(--conc); }
.lat-atlas .hit { fill: transparent; stroke: none; }
.lat-atlas a.hz { cursor: pointer; outline: none; }
.lat-atlas a.hz:focus-visible .hit { stroke: var(--dif); stroke-width: 1.5; }
.lat-atlas .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.lat-atlas .scope-g { transition: opacity .22s ease; }

.lat-stage[data-scope="1"] .scope-g:not([data-scope="1"]),
.lat-stage[data-scope="2"] .scope-g:not([data-scope="2"]),
.lat-stage[data-scope="3"] .scope-g:not([data-scope="3"]) { opacity: .15; }
.lat-stage[data-scope="1"] .route:not(.r1),
.lat-stage[data-scope="2"] .route:not(.r2),
.lat-stage[data-scope="3"] .route:not(.r3) { animation: none; }
.lat-stage[data-on] .st[data-n] { opacity: .28; }
""" + ''.join(
    f'.lat-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"]{{opacity:1}}\n'
    f'.lat-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop{{fill:var(--conc);stroke:var(--conc)}}\n'
    f'.lat-stage[data-on="{n:02d}"] .st[data-n="{n:02d}"] .stop+.sn{{fill:var(--paper)}}\n'
    f'.lat-stage[data-on="{n:02d}"] .lat-rd[data-n="{n:02d}"]{{opacity:1;pointer-events:auto}}\n' for n in range(1, 13)
) + """
.lat-read {
  position: relative; min-height: 250px; border-left: 1.5px solid var(--ink);
  padding: 6px 0 6px clamp(20px, 2.4vw, 34px);
}
.lat-rd {
  position: absolute; inset: 6px 0 auto clamp(20px, 2.4vw, 34px);
  opacity: 0; transition: opacity .18s ease; pointer-events: none;
}
.lat-stage[data-scope="all"] .lat-rd[data-rest="all"],
.lat-stage[data-scope="1"] .lat-rd[data-rest="1"],
.lat-stage[data-scope="2"] .lat-rd[data-rest="2"],
.lat-stage[data-scope="3"] .lat-rd[data-rest="3"] { position: static; opacity: 1; }
.lat-stage[data-on] .lat-rd[data-rest] { opacity: 0; position: absolute; }
.rd-k { font: 12px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin: 0 0 12px; }
.rd-who { font: 12px var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-2); margin: 0 0 6px; }
.rd-q { font: 500 clamp(22px, 2.1vw, 30px)/1.22 var(--serif); color: var(--ink); margin: 0 0 14px; max-width: 24ch; }
.rd-s { font: 16px/1.55 var(--serif); color: var(--ink-2); margin: 0 0 18px; max-width: 38ch; }
.rd-exams { display: flex; flex-wrap: wrap; gap: 14px; font: 500 12px var(--mono); color: var(--conc); margin: 0; }
.rd-n { display: inline-block; font: 700 15px var(--mono); border: 1.6px solid currentColor; padding: 2px 7px; margin-bottom: 12px; }
.lat-rd.conc .rd-n { color: var(--conc); } .lat-rd.dif .rd-n { color: var(--dif); } .lat-rd.ink .rd-n { color: var(--ink); }
.rd-cases { font: 700 clamp(20px, 1.9vw, 26px)/1.2 var(--sans); color: var(--ink); margin: 0 0 6px; }
.rd-yr { font: 13.5px var(--mono); color: var(--muted); margin: 0 0 14px; }
.rd-does { font: italic 18px/1.45 var(--serif); color: var(--ink); margin: 0; max-width: 34ch; }

.front-exam { display: block; padding-top: 18px; padding-bottom: 52px; }
.front-exam-content { display: block; }
.front-exam .exam-card {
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
.front-bibliografia > .front-bib-group li { break-inside: avoid; max-width: none; }

@media (prefers-reduced-motion: reduce) { .lat-atlas .route.flow, .lat-rd, .lat-atlas .scope-g { animation: none !important; transition: none !important; } }
@media (max-width: 960px) and (orientation:portrait) {
  .lat-stage { grid-template-columns: 1fr; }
  .lat-read { display: none; }
  .front-exam .exam-card, .front-bibliografia { grid-template-columns: minmax(0, 1fr); row-gap: 12px; }
  .front-exam .exam-card > h2, .front-exam .exam-card > p, .front-exam .exam-card > a,
  .front-bibliografia > h2, .front-bibliografia > .front-bib-group { grid-column: 1 !important; grid-row: auto !important; }
}
"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    scope_bar = (
        '<div class="scope-bar" role="tablist" aria-label="Unidades do curso">'
        '<button type="button" role="tab" aria-selected="true" data-pick="all">Todo o percurso (12)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="1">I · Transição e soberania (01–06)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="2">II · Litígio estrutural e saúde (07–09)</button>'
        '<button type="button" role="tab" aria-selected="false" data-pick="3">III · P2 · Convencionalidade, última palavra e mandatos (10–12)</button>'
        '</div>'
    )
    desk = (
        '<div id="lat-mapa" class="lat-own">'
        + scope_bar
        + '<div class="lat-stage" data-scope="all">'
        + '<div class="lat-map-wrap">' + build_desktop(rows) + '</div>'
        + build_reading_panel(rows)
        + '</div></div>'
        '<script>(function(){var wrap=document.getElementById("lat-mapa");if(!wrap)return;'
        'var st=wrap.querySelector(".lat-stage");var btns=[].slice.call(wrap.querySelectorAll(".scope-bar button"));'
        'function pick(s){st.setAttribute("data-scope",s);btns.forEach(function(b){b.setAttribute("aria-selected",String(b.getAttribute("data-pick")===s));});}'
        'btns.forEach(function(b){b.addEventListener("click",function(){pick(b.getAttribute("data-pick"));});});'
        'function on(n){if(n)st.setAttribute("data-on",n);else st.removeAttribute("data-on");}'
        'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
        'var map=wrap.querySelector(".lat-map-wrap");'
        'map.addEventListener("pointerover",function(e){on(z(e));});'
        'map.addEventListener("pointerleave",function(){on("");});'
        'map.addEventListener("focusin",function(e){on(z(e));});'
        'map.addEventListener("focusout",function(){on("");});})();</script>'
    )
    phone = '<figure class="vias-fig phone-fig lat-own" aria-label="Programa do curso">' + build_phone(rows) + '</figure>'
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CTRL_CSS + LAT_CSS, 'map': True}
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the continental court atlas in {DATA.name}')


if __name__ == '__main__':
    main()
