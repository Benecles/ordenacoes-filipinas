#!/usr/bin/env python3
"""Teoria Geral dos Contratos front: the course as one cord, "o vínculo".

  object   one cord of two strands (proposta in house blue, aceitação in ink) that comes in loose, is twisted into one,
           runs the whole course and ends three ways (distrato, resolução, resilição).
  facts    each lesson is a stretch of the cord as long as its reading time; its tag (number, title, articles) stands on
           a stem at its stretch and is the link. P1 | P2 is one orange cut mark at the half (270 of 540 minutes).
           Hover or focus lights the stretch and writes what the lesson trains you to do on the line below the cord.
  hand     ink, hairlines (1px) and the cord (2px); blue where the bond governs, orange only at limits and breaks;
           no boxes, no shadows. Marks (boa-fé band, loop and arras, anchor, loupe, handover, turnbuckle) are drawn in
           the cord's own frame: u along the cord, v across it, so the phone draws the same cord standing up.
usage: contratos_front.py   (rewrites the drawing in tools/fronts/data/teoria-geral-dos-contratos.json; then run front.py)
"""
import html
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import front  # noqa: E402  (reading time: the register's own clock)

SLUG = 'teoria-geral-dos-contratos'
DATA = HERE.parent / 'data' / f'{SLUG}.json'

ARTICLES = {
    'aula-01.html': 'CC 104 · CDC 2º–4º',
    'aula-02.html': 'CC 421 e 421-A',
    'aula-03.html': 'CC 422 · 427–435',
    'aula-04.html': 'CC 417–440 · 462–471',
    'aula-05.html': 'CC 107–109 · 441–461',
    'aula-06.html': 'CC 476–477 · CDC 54',
    'aula-07.html': 'CC 112–114 · 423',
    'aula-08.html': 'CC 299',
    'aula-09.html': 'CC 157 · 317 · 478–480',
    'aula-10.html': 'CC 472–475',
}

AMP = 8          # half-width of the twist
LOOSE = 120        # length of the loose strands before the twist, in px
SANS, SERIF, MONO = 'var(--sans)', 'var(--serif)', 'var(--mono)'


def esc(s):
    return html.escape(str(s), quote=True)


def num(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def wrap(text, width):
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f'{cur} {w}'.strip()
    return lines + ([cur] if cur else [])


def t(x, y, s, size, fam, weight=400, anchor='start', fill='var(--ink)', italic=False, track=0, cls=''):
    st = f'font-family:{fam};font-size:{size}px;font-weight:{weight};fill:{fill}'
    if italic:
        st += ';font-style:italic'
    if track:
        st += f';letter-spacing:{track}em'
    c = f' class="{cls}"' if cls else ''
    return f'<text{c} x="{num(x)}" y="{num(y)}" text-anchor="{anchor}" style="{st}">{esc(s)}</text>'


def smooth(f, a, b, step=2.0):
    n = max(2, int((b - a) / step))
    return [f(a + (b - a) * i / n) for i in range(n + 1)]


def path_of(pts):
    return 'M' + 'L'.join(f'{num(x)} {num(y)}' for x, y in pts)


def cord(centre, off, wl, over_from=0, over_first='B', halo_w=6):
    """Two strands along `centre` (list of (u, v) points). off(s, i) is strand B's signed offset (A mirrors it);
    crossings (off changes sign, past over_from) alternate which strand passes over. Returns svg pieces."""
    pts, s = [], 0.0
    for i, p in enumerate(centre):
        if i:
            s += math.hypot(p[0] - centre[i - 1][0], p[1] - centre[i - 1][1])
        pts.append(s)
    n = len(centre)
    def normal(i):
        a, b = centre[max(i - 1, 0)], centre[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        return -dy / d, dx / d
    A_, B_ = [], []
    for i, (u, v) in enumerate(centre):
        nx, ny = normal(i)
        o = off(pts[i], i)
        B_.append((u + nx * o, v + ny * o))
        A_.append((u - nx * o, v - ny * o))
    # crossings: windows of ±3 samples around a sign change
    cross, prev = [], None
    for i in range(n):
        if pts[i] < over_from:
            prev = None
            continue
        o = off(pts[i], i)
        if prev is not None and (o > 0) != (prev > 0) and abs(o) + abs(prev) > 0.4:
            cross.append(i)
        prev = o
    out = [f'<path class="sa" d="{path_of(A_)}"/>', f'<path class="sb" d="{path_of(B_)}"/>']
    order = [over_first, 'A' if over_first == 'B' else 'B']
    for k, i in enumerate(cross):
        who = order[k % 2]
        if who == 'B':
            continue          # B is already on top: only A needs lifting at its crossings
        lo, hi = max(i - 2, 0), min(i + 3, n)
        seg = path_of(A_[lo:hi])
        out.append(f'<path class="halo" d="{seg}"/><path class="sa" d="{seg}"/>')
    return out, A_, B_, cross


# ------------------------------------------------------------------ the cord scene in its own frame (u along, v across)

HALF = 24      # same lay as the Aula 01 hero rope (tools/figkit/parts/tgc01_hand.py): half-wave 24, amp 8, 2px, paper gap


def rope(u0, u1, amp_at, spans=None, y=0.0):
    """Laid two-strand rope along the u axis: S-curve strand segments that trade places at every crossing; the strand
    that goes under leaves a paper gap. Strand A full blue, strand B lighter blue. Segments carry their lesson (data-n)."""
    n = max(1, round((u1 - u0) / HALF))
    step = (u1 - u0) / n
    out = []
    for k in range(n):
        xa, xb = u0 + k * step, u0 + (k + 1) * step
        xm = (xa + xb) / 2
        sgn = 1 if k % 2 == 0 else -1
        a0, a1 = y - sgn * amp_at(xa), y + sgn * amp_at(xb)
        b0, b1 = y + sgn * amp_at(xa), y - sgn * amp_at(xb)
        def seg(y0, y1):
            return f'M{num(xa)} {num(y0)}C{num(xm)} {num(y0)} {num(xm)} {num(y1)} {num(xb)} {num(y1)}'
        A, B = seg(a0, a1), seg(b0, b1)
        if k % 2 == 0:
            body = f'<path class="rb" d="{B}"/><path class="halo" d="{A}"/><path class="ra" d="{A}"/>'
        else:
            body = f'<path class="ra" d="{A}"/><path class="halo" d="{B}"/><path class="rb" d="{B}"/>'
        n_les = ''
        if spans:
            mid_ = (xa + xb) / 2
            for i, (a, b) in enumerate(spans):
                if a <= mid_ < b:
                    n_les = f' data-n="{i + 1:02d}"'
            if not n_les and mid_ >= spans[-1][1]:
                n_les = f' data-n="{len(spans):02d}"'
        out.append(f'<g class="seg it"{n_les}>{body}</g>')
    return ''.join(out)


def scene(k, spans, ext):
    """k px per minute. spans: [(u0, u1)] per lesson; ext: extra rope after the last lesson (to the cut)."""
    L = spans[-1][1]
    knot0, knot1 = spans[3][0], spans[3][1]

    def amp_at(u):
        if knot0 < u < knot1:        # the knot left open: the twist slackens
            return AMP + 4 * math.sin(math.pi * (u - knot0) / (knot1 - knot0))
        return AMP

    out = []
    # --- the loose strands that come in (proposta, aceitação) and join the twist
    for sgn, cls in ((-1, 'ra'), (1, 'rb')):
        y0 = sgn * (AMP + 24)
        out.append(f'<path class="{cls} loose it" data-n="01" d="M{-LOOSE} {y0}C{-LOOSE * .45} {y0} {-LOOSE * .4} {sgn * AMP} 0 {sgn * AMP}"/>')
    # --- boa-fé: a hairline band along the formation, 03 and 04
    bf0, bf1 = spans[2][0] - 10, spans[3][1] + 10
    out.append(f'<path class="band it" data-n="03 04" d="M{num(bf0)} -22H{num(bf1)}M{num(bf0)} 22H{num(bf1)}M{num(bf0)} -26V-18M{num(bf1)} -26V-18M{num(bf0)} 18V26M{num(bf1)} 18V26"/>')
    out.append(f'<g class="cord">{rope(0, L + ext, amp_at, spans)}</g>')
    out.extend(f'<path class="stitch it" data-n="{i + 1:02d}" d="M{num(s[0])} -12V12"/>' for i, s in enumerate(spans) if i)
    # --- P1 | P2: one fine orange cut at the half
    cut = spans[5][0]
    out.append(f'<path class="cut it" data-n="06" d="M{num(cut)} -34V34"/>')
    # --- loose ends: hollow dots
    for sgn, nm in ((-1, 'a'), (1, 'b')):
        out.append(f'<circle class="dot {nm} it" data-n="01" cx="{-LOOSE}" cy="{sgn * (AMP + 24)}" r="4.6"/>')
    return '', ''.join(out), None, L


def marks(spans, side):
    """Small marks beside the cord. side(i) = -1 above / +1 below (the side without the tag)."""
    m = []
    mid = lambda i: (spans[i][0] + spans[i][1]) / 2

    # 02 · liberdade e função social: an orange bracket, the limit on the strand
    u, s = mid(1), side(1)
    a, b = spans[1][0] + 12, spans[1][1] - 12
    m.append(('02', f'<path class="lim" d="M{num(a)} {s * 24}V{s * 31}H{num(b)}V{s * 24}"/>',
              (u, s * 31 + s * 4)))
    # 04 · knots left open: an open loop with the arras tied on as a token
    u, s = mid(3), side(3)
    m.append(('04', f'<path class="loop" d="M{num(u - 20)} {s * 14}C{num(u - 40)} {s * 48} {num(u + 40)} {s * 48} {num(u + 20)} {s * 14}"/>'
                    f'<path class="hair" d="M{num(u)} {s * 37}V{s * 30}"/><circle class="tok" cx="{num(u)}" cy="{s * 26}" r="4.4"/>',
              (u, s * 44)))
    # 05 · what the cord is made of: evicção as the anchor
    u, s = mid(4) - 14, side(4)
    m.append(('05', f'<path class="hair" d="M{num(u)} {s * 14}V{s * 44}M{num(u - 8)} {s * 22}H{num(u + 8)}'
                    f'M{num(u - 13)} {s * 36}Q{num(u - 13)} {s * 48} {num(u)} {s * 48}Q{num(u + 13)} {s * 48} {num(u + 13)} {s * 36}"/>'
                    f'<circle class="ring" cx="{num(u)}" cy="{s * 17}" r="2.6"/>', (u, s * 48)))
    # 06 · two strands pulling together; the exception holds one back
    u, s = mid(5), side(5)
    y = s * 26
    m.append(('06', f'<path class="pull" d="M{num(u - 26)} {y}H{num(u - 5)}M{num(u - 11)} {y - 4}L{num(u - 5)} {y}L{num(u - 11)} {y + 4}'
                    f'M{num(u + 26)} {y}H{num(u + 5)}M{num(u + 11)} {y - 4}L{num(u + 5)} {y}L{num(u + 11)} {y + 4}"/>'
                    f'<path class="lim" d="M{num(u + 26)} {y - 6}V{y + 6}"/>', (u, s * 41)))
    # 07 · reading the knot: a loupe over a crossing
    u, s = mid(6), side(6)
    m.append(('07', f'<circle class="hair" cx="{num(u)}" cy="0" r="15" style="fill:none"/>'
                    f'<path class="hair" d="M{num(u + 10.6)} {s * 10.6}L{num(u + 21)} {s * 21}" style="stroke-width:2"/>', None))
    # 08 · one end handed to a new holder
    u, s = mid(7), side(7)
    m.append(('08', f'<path class="hair" d="M{num(u - 14)} -10Q{num(u - 18)} 0 {num(u - 14)} 10M{num(u + 14)} -10Q{num(u + 18)} 0 {num(u + 14)} 10"/>'
                    f'<circle class="ring" cx="{num(u - 25)}" cy="{s * 24}" r="4.4"/><circle class="solid" cx="{num(u + 25)}" cy="{s * 24}" r="4.4"/>'
                    f'<path class="pull" d="M{num(u - 18)} {s * 28}Q{num(u)} {s * 40} {num(u + 18)} {s * 28}M{num(u + 13)} {s * 29}L{num(u + 18)} {s * 28}L{num(u + 17)} {s * 33}"/>',
              (u, s * 46)))
    # 09 · the cord re-tensioned: a turnbuckle
    u = mid(8)
    m.append(('09', f'<path class="turn" d="M{num(u - 25)} 0L{num(u - 16)} -9H{num(u + 16)}L{num(u + 25)} 0L{num(u + 16)} 9H{num(u - 16)}z"/>'
                    f'<path class="hair" d="M{num(u)} -9V9M{num(u - 36)} 0H{num(u - 29)}M{num(u + 29)} 0H{num(u + 36)}"/>'
                    f'<path class="pull" d="M{num(u - 38)} 0H{num(u - 46)}M{num(u - 43)} -3.5L{num(u - 46)} 0L{num(u - 43)} 3.5'
                    f'M{num(u + 38)} 0H{num(u + 46)}M{num(u + 43)} -3.5L{num(u + 46)} 0L{num(u + 43)} 3.5"/>', None))
    return m


def fan(L, mode, ext):
    """The three ends. Rope runs on to `ext` and is cut (resolução); above it the two strands part and lie loose
    (distrato); below it one strand is released while the other goes on briefly and stops (resilição)."""
    cfg = {'desk': dict(d=100, s=74, dv=(-52, 58)), 'phone': dict(d=66, s=306, dv=(-54, 58))}[mode]
    R = L + ext
    out = []
    # distrato: two loose strands parting from the top of the cord, no knots
    d, dv = cfg['d'], cfg['dv'][0]
    out.append(f'<path class="ra" d="M{num(L - 6)} {-AMP}C{num(L + 30)} {-AMP} {num(L + 40)} {dv - 10} {num(L + d)} {dv - 10}"/>'
               f'<path class="rb" d="M{num(L - 6)} {-AMP + 3}C{num(L + 36)} {-AMP + 3} {num(L + 44)} {dv + 8} {num(L + d - 6)} {dv + 8}"/>')
    ends = [('Distrato', 'desatado', (L + d, dv))]
    # resolução: a clean cut through the cord
    out.append(f'<path class="cutline" d="M{num(R + 3)} -15L{num(R + 9)} 15"/>')
    ends.append(('Resolução', 'cortado', (R + 9, 0)))
    # resilição: one strand released, the other goes on briefly and stops
    s, dv2 = cfg['s'], cfg['dv'][1]
    out.append(f'<path class="ra" d="M{num(L - 6)} {AMP}C{num(L + 12)} {AMP} {num(L + 26)} {AMP + 12} {num(L + 48)} {AMP + 14}"/>'
               f'<path class="rb" d="M{num(L - 6)} {AMP - 3}C{num(L + 24)} {AMP - 3} {num(L + 28)} {dv2 - 22} {num(L + s * .62)} {dv2}"/>')
    ends.append(('Resilição', 'solto', (L + s * .62, dv2)))
    return ''.join(out), ends


def lesson_rows(data):
    lessons = [l for u in data['units'] for l in u['lessons']]
    rows = []
    for i, l in enumerate(lessons, 1):
        m = front._minutes(SLUG, l['href']) or 50
        rows.append({'n': i, 'href': l['href'], 'title': l['title'], 'does': l['reg']['does'], 'min': m,
                     'arts': ARTICLES[l['href']]})
    return rows


def aria(r):
    return f'Aula {r["n"]:02d}: {r["title"]}. {r["does"]} {r["min"]} min de leitura. {r["arts"]}.'


def spans_for(rows, k):
    out, u = [], 0.0
    for r in rows:
        out.append((u, u + r['min'] * k))
        u += r['min'] * k
    return out


def build_desktop(rows):
    H, X0, CY = 500, 162, 212
    k, PITCH = 1.36, 19
    VX, VW = X0 - LOOSE - 6, 1040          # the drawing is cropped to its own content: its left edge is PROPOSTA's
    BAND, HB = 66, 446                      # the cord band (every lesson's own stretch) and the bottom of the tag zone
    spans = spans_for(rows, k)
    lights, body, wl, L = scene(k, spans, 84)
    side = lambda i: 1 if i % 2 == 0 else -1          # side of the MARK; the tag takes the other
    mk = marks(spans, side)
    fan_svg, ends = fan(L, 'desk', 84)
    g = lambda u, v: (X0 + u, CY + v)
    it = lambda n, inner, cls='': f'<g class="it {cls}" data-n="{n}">{inner}</g>'
    mark_svg = ''.join(it(m[0], m[1]) for m in mk)
    o = [f'<g class="scene" transform="translate({X0} {CY})">{lights}{body}{it("10", fan_svg)}{mark_svg}</g>']
    # words on the marks and loose ends
    words = [it('01', t(VX + 5, CY - 24 - AMP - 14, 'PROPOSTA', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1)
                + t(VX + 5, CY + 24 + AMP + 22, 'ACEITAÇÃO', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))]
    gl = {'02': 'função social', '04': 'arras', '05': 'evicção', '06': 'exceção', '08': 'cedente → cessionário'}
    for nn, _svg, anchor in mk:
        if nn in gl and anchor:
            u, v = anchor
            sg = 1 if v > 0 else -1
            words.append(it(nn, t(X0 + u, CY + v + (13 if sg > 0 else -5), gl[nn], 12.5, SERIF, 400, 'middle', 'var(--ink-2)', italic=True)))
    words.append(it('03 04', t(X0 + (spans[2][0] - 10), CY + 40, 'BOA-FÉ', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1)))
    words.append(it('06', t(X0 + spans[5][0], CY + 50, 'P1 | P2', 11.5, MONO, 600, 'middle', 'var(--conc)')))
    o.append(''.join(words))
    # ends
    end_words = []
    ex = max(g(eu, ev)[0] for _n, _g, (eu, ev) in ends)
    for nm, gloss, (eu, ev) in ends:
        x, y = g(eu, ev)
        end_words.append(t(ex, y - 1, nm.upper(), 11.5, SANS, 700, 'start', 'var(--conc)' if nm == 'Resolução' else 'var(--ink)', track=.08))
        end_words.append(t(ex, y + 14, gloss, 13, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    o.append(it('10', ''.join(end_words)))
    # tags (visual only) and the hit zones (one link per lesson, drawn last and on top)
    tags, does, cxs = [], [], []
    for i, r in enumerate(rows):
        a, b = spans[i]
        x = X0 + (a + b) / 2
        cxs.append(x)
        sd = -side(i)               # tag side: -1 above
        STEM = 74 if (i // 2) % 2 == 0 else 134
        title = wrap(r['title'], 21)
        lines = [('AULA ' + f'{r["n"]:02d}', 12, SANS, 700, 'lab-n', .1)] + [(ln, 17, SERIF, 500, 'lab-t', 0) for ln in title] \
            + [(r['arts'], 12, MONO, 400, 'lab-a', 0)]
        txt = []
        if sd < 0:
            y = CY - STEM
            for kline in reversed(lines):
                txt.append((kline, y))
                y -= PITCH
            txt = txt[::-1]
            stem = f'M{num(x)} {CY - 16}V{CY - STEM + 6}'
        else:
            y = CY + STEM + 12
            for kline in lines:
                txt.append((kline, y))
                y += PITCH
            stem = f'M{num(x)} {CY + 16}V{CY + STEM - 2}'
        svg_t = ''.join(t(x, yy, ln[0], ln[1], ln[2], ln[3], 'middle', 'var(--ink-2)' if ln[4] != 'lab-t' else 'var(--ink)', track=ln[5], cls=ln[4])
                        for ln, yy in txt)
        tags.append(it(f'{r["n"]:02d}', f'<path class="stem" d="{stem}"/>{svg_t}', 'tg'))
        does.append(
            f'<g class="does" data-n="{r["n"]:02d}" aria-hidden="true">'
            + t(VX, H - 44, f'AULA {r["n"]:02d} · {r["title"]} · {r["min"]} MIN', 12, SANS, 700, 'start', 'var(--dif)', track=.06)
            + t(VX, H - 20, r['does'], 16, SERIF, 400, 'start', 'var(--ink)', italic=True) + '</g>')
    idle = ('<g class="idle" aria-hidden="true">' + t(VX, H - 24, 'Obligatio est iuris vinculum', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
            + t(VX + 236, H - 24, 'Inst. 3.13', 11.5, MONO, 400, 'start', 'var(--ink-2)') + '</g>')
    # zones: the band by each lesson's own stretch; above and below it, by the nearest tag on that side. No overlap, no gap.
    zones = [[] for _ in rows]
    for i in range(len(rows)):
        x0 = VX if i == 0 else X0 + spans[i][0]
        x1 = VX + VW if i == len(rows) - 1 else X0 + spans[i][1]
        zones[i].append((x0, CY - BAND, x1 - x0, 2 * BAND))
    for sgn in (-1, 1):
        idx = [i for i in range(len(rows)) if -side(i) == sgn]
        y0, y1 = (0, CY - BAND) if sgn < 0 else (CY + BAND, HB)
        for j, i in enumerate(idx):
            x0 = cxs[i] - 90 if j == 0 else (cxs[idx[j - 1]] + cxs[i]) / 2
            x1 = cxs[i] + 90 if j == len(idx) - 1 else (cxs[i] + cxs[idx[j + 1]]) / 2
            zones[i].append((x0, y0, x1 - x0, y1 - y0))
    hz = ''.join(
        f'<a class="hz" href="{r["href"]}" data-n="{r["n"]:02d}" aria-label="{esc(aria(r))}"><desc>Aula {r["n"]:02d} · {esc(r["title"])}</desc>'
        + ''.join(f'<rect class="hit" x="{num(z[0])}" y="{num(z[1])}" width="{num(z[2])}" height="{num(z[3])}"/>' for z in zones[i]) + '</a>'
        for i, r in enumerate(rows))
    return (f'<svg class="cord-svg" viewBox="{VX} 0 {VW} {H}" role="group" aria-label="O vínculo: um cordão de duas fios, proposta e aceitação, '
            f'torcidos em um só; as dez aulas são os trechos do cordão, cada um do tamanho do seu tempo de leitura, e o cordão termina em distrato, '
            f'resolução ou resilição.">' + ''.join(o) + ''.join(tags) + idle + ''.join(does) + hz + '</svg>')


def build_phone(rows):
    W, OX, OY, k, PITCH = 360, 104, 168, 1.7, 17
    spans = spans_for(rows, k)
    lights, body, wl, L = scene(k, spans, 120)
    mk = marks(spans, lambda i: 1)
    fan_svg, ends = fan(L, 'phone', 120)
    H = int(OY + L + 190)
    # in rotate(90) the local (u, v) lands at (OX - v, OY + u): v>0 is to the left
    o = []
    mark_svg = ''.join(m[1] for m in mk if m[0] not in ('09',)) + ''.join(m[1] for m in mk if m[0] == '09')
    o.append(f'<g class="scene" transform="translate({OX} {OY}) rotate(90)">{lights}{body}{fan_svg}{mark_svg}</g>')
    G = lambda u, v: (OX - v, OY + u)
    words = []
    px, py = G(-LOOSE, -(AMP + 24))
    words.append(t(px + 8, py - 12, 'PROPOSTA', 11.5, SANS, 700, 'start', 'var(--dif)', track=.1))
    px, py = G(-LOOSE, AMP + 24)
    words.append(t(px - 30, py - 12, 'ACEITAÇÃO', 11.5, SANS, 700, 'start', 'var(--ink)', track=.1))
    gl = {'02': 'função social', '04': 'arras', '05': 'evicção', '06': 'exceção', '08': 'cedente'}
    for nn, _s, anchor in mk:
        if nn in gl and anchor:
            u, v = anchor
            x, y = G(u, v)
            words.append(t(x - 6, y + 4, gl[nn], 12.5, SERIF, 400, 'end', 'var(--ink-2)', italic=True))
    bx, by = G(spans[2][0] + 8, 0)
    words.append(t(bx - 30, by + 18, 'BOA-FÉ', 11.5, SANS, 700, 'end', 'var(--dif)', track=.1))
    cx, cy = G(spans[5][0], 0)
    words.append(t(cx - 40, cy + 4, 'P1 | P2', 11.5, MONO, 600, 'end', 'var(--conc)'))
    o.append(''.join(words))
    tags, end_words = [], []
    for nm, gloss, (eu, ev) in ends:
        x, y = G(eu, ev)
        end_words.append(t(x + 14, y + 1, nm.upper(), 11.5, SANS, 700, 'start', 'var(--conc)' if nm == 'Resolução' else 'var(--ink)', track=.08))
        end_words.append(t(x + 14, y + 16, gloss, 13, SERIF, 400, 'start', 'var(--ink-2)', italic=True))
    TX = OX + 44
    for i, r in enumerate(rows):
        a, b = spans[i]
        yc = OY + (a + b) / 2
        title = wrap(r['title'], 27)
        lines = [(f'AULA {r["n"]:02d} · {r["min"]} MIN', 11.5, SANS, 700, 'lab-n', .1)] + [(ln, 15, SERIF, 500, 'lab-t', 0) for ln in title] \
            + [(r['arts'], 11.5, MONO, 400, 'lab-a', 0)]
        y = yc - (len(lines) - 1) * PITCH / 2 + 4
        svg_t = ''
        for ln in lines:
            svg_t += t(TX, y, ln[0], ln[1], ln[2], ln[3], 'start', 'var(--ink-2)' if ln[4] != 'lab-t' else 'var(--ink)', track=ln[5], cls=ln[4])
            y += PITCH
        h = len(lines) * PITCH + 6
        tags.append(
            f'<a class="tag" href="{r["href"]}" data-n="{r["n"]:02d}" aria-label="{esc(aria(r))}">'
            f'<rect class="hit" x="{OX + 14}" y="{num(yc - h / 2)}" width="{W - OX - 14}" height="{num(h)}"/>'
            f'<path class="stem" d="M{OX + 16} {num(yc)}H{TX - 8}"/>{svg_t}</a>')
    tags[-1] = tags[-1].replace('</a>', f'<g class="tag-ends">{"".join(end_words)}</g></a>')
    return (f'<svg class="cord-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O vínculo: um cordão de duas fios, proposta e aceitação, '
            f'torcidos em um só; as dez aulas são os trechos do cordão, e ele termina em distrato, resolução ou resilição.">'
            + ''.join(o) + ''.join(tags) + '</svg>')


CSS = """
/* one grid: title, cord and everything below share the same edges (the cord's left edge is PROPOSTA's) */
header.front-title, .front-main > section, .endnote { width: min(100%, 1680px); padding-inline: clamp(16px, 4vw, 64px); }
header.front-title { padding-block: clamp(20px, 3.2vh, 36px) 0; }
header.front-title h1 { max-width: none; font-size: clamp(34px, 4.4vw, 82px); margin-block: 8px 6px; }
header.front-title .front-deck { max-width: 80ch; font-size: clamp(17px, 1.3vw, 23px); }
.front-drawing { padding-top: 0; padding-bottom: 8px; }
.cord-fig { margin: 0; padding: clamp(6px, 1.2vh, 14px) 0 0; border: 0; box-shadow: none; }
.cord-svg { display: block; width: 100%; height: auto; overflow: visible; }
.cord-fig .ra, .cord-fig .rb { fill: none; stroke: var(--dif); stroke-width: 2; stroke-linecap: round; }
.cord-fig .rb { opacity: .5; }
.cord-fig .halo { fill: none; stroke: var(--paper); stroke-width: 5; stroke-linecap: butt; }
.cord-fig .hair, .cord-fig .ring, .cord-fig .turn, .cord-fig .stem, .cord-fig .stitch { fill: none; stroke: var(--ink); stroke-width: 1; }
.cord-fig .stitch { stroke: var(--ink-2); opacity: .55; }
.cord-fig .ring { fill: var(--paper); }
.cord-fig .turn { fill: var(--paper); stroke-width: 1.4; }
.cord-fig .solid { fill: var(--dif); stroke: var(--dif); stroke-width: 1.4; }
.cord-fig .tie { fill: var(--dif); stroke: var(--paper); stroke-width: 2; }
.cord-fig .dot { fill: var(--paper); stroke-width: 2; }
.cord-fig .dot.a { stroke: var(--dif); }
.cord-fig .dot.b { stroke: var(--dif); stroke-opacity: .5; }
.cord-fig .tok { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; }
.cord-fig .loop { fill: none; stroke: var(--dif); stroke-width: 1; }
.cord-fig .pull { fill: none; stroke: var(--dif); stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.cord-fig .lim, .cord-fig .cutline { fill: none; stroke: var(--conc); stroke-width: 1.4; stroke-linecap: round; }
.cord-fig .cutline { stroke-width: 2; }
.cord-fig .cut { fill: none; stroke: var(--conc); stroke-width: 1; }
.cord-fig .band { fill: none; stroke: var(--dif); stroke-width: 1; opacity: .7; }
.cord-fig .it, .cord-fig .does, .cord-fig .idle { transition: opacity .15s ease; }
.cord-fig .ra, .cord-fig .rb, .cord-fig .stem, .cord-fig .tag text { transition: stroke .15s ease, stroke-width .15s ease, opacity .15s ease, fill .15s ease; }
.cord-fig .stem { stroke: var(--ink-2); }
/* hit zones: desktop owns one link per lesson, drawn on top; nothing else takes the pointer */
.cord-fig:not(.phone-fig) .cord-svg { pointer-events: none; }
.cord-fig .hz { cursor: pointer; outline: none; }
.cord-fig .hz .hit { fill: transparent; stroke: none; pointer-events: all; }
.cord-fig .does { opacity: 0; pointer-events: none; }
/* phone: the old tag links */
.cord-fig .tag { cursor: pointer; outline: none; }
.cord-fig .tag .hit { fill: transparent; stroke: none; pointer-events: all; }
.cord-fig .tag:is(:hover, :focus-visible) .stem { stroke: var(--dif); stroke-width: 1.6; }
.cord-fig .tag:is(:hover, :focus-visible) :is(.lab-n, .lab-t, .lab-a) { fill: var(--dif) !important; }
/* below the drawing: hairline rules on the same grid, no boxes, no shadows */
.front-exam { display: block; padding-top: 18px; padding-bottom: 52px; }
.front-exam-content { display: block; }
.front-exam-card, .front-exam .exam-card { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: clamp(24px, 3vw, 48px); align-items: start; border: 0 !important; box-shadow: none !important; background: transparent !important; padding: 18px 0 0 !important; border-top: 1px solid var(--ink) !important; width: 100% !important; max-width: none !important; }
.front-exam-card h2 { grid-column: 1; font: 700 clamp(21px, 1.7vw, 28px)/1.15 var(--sans); margin: 0; }
.vida-review { grid-column: 2 / -1; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 clamp(24px, 3vw, 48px); }
.vida-review .front-review { grid-column: span 1; font-size: 16px; }
.vida-resume { grid-column: 2 / -1; margin-top: 12px; }
.front-bibliografia { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: clamp(24px, 3vw, 48px); align-items: start; padding-top: 18px; padding-bottom: 36px; border-top: 0; background: linear-gradient(var(--ink), var(--ink)) no-repeat; background-size: calc(100% - 2 * clamp(16px, 4vw, 64px)) 1px; background-position: clamp(16px, 4vw, 64px) 0; }
.front-bibliografia > h2 { grid-column: 1; margin: 0; font-size: clamp(21px, 1.7vw, 28px); }
.front-bibliografia > .front-bib-group { margin-top: 0; }
.front-bibliografia > .front-bib-group:nth-of-type(1) { grid-column: 2; }
.front-bibliografia > .front-bib-group:nth-of-type(2) { grid-column: 3 / -1; }
.front-bibliografia > .front-bib-group:nth-of-type(2) ul { columns: 2; column-gap: clamp(24px, 3vw, 48px); }
.front-bibliografia > .front-bib-group li { break-inside: avoid; max-width: none; }
@media (max-width: 900px) and (orientation:portrait) {
  .front-exam-card, .front-exam .exam-card, .front-bibliografia { grid-template-columns: minmax(0, 1fr); row-gap: 12px; }
  .front-exam-card h2, .vida-review, .vida-resume, .front-bibliografia > h2, .front-bibliografia > .front-bib-group { grid-column: 1 !important; }
  .vida-review { grid-template-columns: minmax(0, 1fr); }
  .front-bibliografia > .front-bib-group:nth-of-type(2) ul { columns: 1; }
}
@media (prefers-reduced-motion: reduce) { .cord-fig * { transition: none !important; } }
""" + ''.join(
    (lambda S, n: (
        f'{S} .it:not([data-n~="{n}"]){{opacity:.24}}\n'
        f'{S} .it[data-n~="{n}"] :is(.ra,.rb),{S} .it.ra[data-n~="{n}"],{S} .it.rb[data-n~="{n}"]{{stroke:var(--dif);stroke-width:3.2;opacity:1}}\n'
        f'{S} .tg[data-n="{n}"] .stem{{stroke:var(--ink);stroke-width:1.6}}\n'
        f'{S} .tg[data-n="{n}"] :is(.lab-n,.lab-a){{fill:var(--ink)}}\n'
        f'{S} .tg[data-n="{n}"] .lab-t{{fill:var(--dif)}}\n'
        f'{S} .does[data-n="{n}"]{{opacity:1}}\n'
        f'{S} .idle{{opacity:0}}\n'))(f'.cord-fig[data-on="{n:02d}"]', f'{n:02d}') for n in range(1, 11))


def build_bridge(rows):
    """Desktop: the contract as a suspension bridge between two wills. The banks are the parties; below the deck, a
    loose rope across the water is the negotiation, still without a bond; the towers are proposta and aceitação; the
    cable is the bond itself, anchored in the principles; the deck carries the exchange; the cable can be read
    (interpretação), retensioned (revisão), handed to someone else (cessão) and, at the far anchorage, let go."""
    import controle_front as cf
    W, H = 1300, 600
    R = {r['n']: r for r in rows}
    m, o = cf.Marks(R), []
    DECK, TL, TR, TOP, LOW = 330, 360, 940, 110, 270
    cab = lambda x: TOP + (LOW - TOP) * (1 - ((x - 650) / (TR - 650)) ** 2)
    def lab(x, y, s_, anchor='start', fill='var(--ink)', size=15.5, cls='sl halo'):
        return t(x, y, s_, size, SERIF, 400, anchor, fill, italic=True, cls=cls)
    # water and the negotiation rope
    for k, yy in enumerate((462, 492, 522)):
        o.append('<path class="wave" d="M' + 'L'.join(f'{x} {num(yy + 3 * math.sin(x / 17 + k))}' for x in range(262, 1040, 6)) + '"/>')
    o.append('<path class="rope" d="M250 404Q650 446 1050 404"/>' + lab(650, 446, 'tratativas: ainda sem vínculo', 'middle', 'var(--ink-2)', 14.5))
    # the banks: the two parties
    lip_l = 'M24 380H250L258 404L252 430L270 462L266 496L284 530L292 570'
    lip_r = 'M1276 380H1050L1042 404L1048 430L1030 462L1034 496L1016 530L1008 570'
    o.append(f'<path class="bank-f" d="{lip_l}H24Z"/><path class="bank-f" d="{lip_r}H1276Z"/>'
             f'<path class="bank" d="{lip_l}"/><path class="bank" d="{lip_r}"/>'
             '<path class="strata" d="' + ''.join(f'M{24 + 10 * (i % 3)} {410 + 26 * i}h{180 + 14 * (i % 2)}M{1276 - 10 * (i % 3)} {410 + 26 * i}h-{180 + 14 * (i % 2)}' for i in range(6)) + '"/>')
    o.append(t(40, 366, 'QUEM PROPÕE', 12, SANS, 700, 'start', 'var(--dif)', track=.14)
             + t(1260, 366, 'QUEM ACEITA', 12, SANS, 700, 'end', 'var(--ink)', track=.14))
    # towers, deck, cable, hangers
    for x in (TL, TR):
        o.append(f'<path class="tower" d="M{x - 7} 560V{TOP - 8}M{x + 7} 560V{TOP - 8}M{x - 7} {TOP + 30}h14M{x - 7} {DECK + 10}h14"/>'
                 f'<path class="pier" d="M{x - 18} 540h36v20h-36z"/>')
    o.append(f'<path class="deck" d="M250 {DECK}H1050"/><path class="rail" d="M250 {DECK - 10}H1050"/>')
    o.append(''.join(f'<path class="hanger" d="M{x} {num(cab(x))}V{DECK - 10}"/>' for x in range(TL + 20, TR, 20)))
    curve = 'M' + 'L'.join(f'{x} {num(cab(x))}' for x in range(TL, TR + 1, 6))
    o.append(f'<path class="cable" d="M150 380L{TL} {TOP}"/><path class="cable" d="{curve}"/><path class="cable" d="M{TR} {TOP}L1150 380"/>'
             '<path class="anchor" d="M136 380h28v14h-28zM1136 380h28v14h-28z"/>')
    o.append(t(650, 52, 'DUAS VONTADES, UM VÍNCULO', 12.5, SANS, 700, 'middle', 'var(--dif)', track=.2))
    # formação: the towers
    m.add(3, TL, TOP - 26, blue=True)
    o.append(lab(TL - 18, TOP - 21, 'proposta', 'end') + lab(TR + 18, TOP - 21, 'aceitação')
             + lab(650, 140, 'a boa-fé acompanha a formação', 'middle', 'var(--ink-2)', 14.5))
    # what the bond carries
    m.add(1, 650, 362, 'acordo de vontades', 'middle')
    m.add(5, 490, 362); m.add(6, 810, 362)
    o.append(lab(474, 367, 'classificar', 'end') + lab(826, 367, 'exceção'))
    o.append(f'<path class="plaque" d="M634 {DECK - 34}h30v20h-30z"/>'
             f'<circle class="loupe" cx="679" cy="{DECK - 28}" r="7.5"/><path class="loupe" d="M684.3 {DECK - 22.7}l6 6"/>')
    m.add(7, 618, DECK - 23)
    o.append(lab(602, DECK - 18, 'interpretação', 'end'))
    m.add(4, 470, 272)
    o.append(lab(486, 277, 'incidentes'))
    o.append(f'<path class="buckle" d="M820 {num(cab(820) + 18)}l5 8l-5 8l-5 -8z"/>')
    m.add(9, 820, 272)
    o.append(lab(836, 277, 'revisão'))
    # the principles anchor it
    m.add(2, 128, 432)
    o.append(lab(128, 464, 'princípios', 'middle', cls='sl halo-bank') + lab(128, 486, 'o que ancora', 'middle', 'var(--ink-2)', 14, cls='sl halo-bank'))
    # cessão: someone else takes one side
    o.append('<circle class="who out" cx="1074" cy="366" r="6"/><circle class="who" cx="1106" cy="366" r="6"/><path class="hand" d="M1081 366h16"/>')
    m.add(8, 1090, 410)
    o.append(lab(1090, 440, 'cessão', 'middle', cls='sl halo-bank'))
    # extinção: at the far anchorage the bond is let go; the orange cut is resolução
    o.append('<path class="cut" d="M1128 340l10 -14"/>')
    m.add(10, 1196, 420)
    o.append(lab(1196, 452, 'extinção', 'middle', cls='sl halo-bank') + lab(1262, 490, 'distrato · resolução · resilição', 'end', 'var(--ink-2)', 14, cls='sl halo-bank'))
    o.append(t(1260, 40, 'P1 · aulas 01 a 05', 12, MONO, 500, 'end', 'var(--conc)') + t(1260, 60, 'P2 · aulas 06 a 10', 12, MONO, 500, 'end', 'var(--conc)'))
    idle = ('<g class="idle" aria-hidden="true">' + t(40, H - 10, 'Obligatio est iuris vinculum', 16, SERIF, 400, 'start', 'var(--ink-2)', italic=True)
            + t(260, H - 10, 'Inst. 3.13', 11.5, MONO, 400, 'start', 'var(--ink-2)') + '</g>')
    return (f'<svg class="vias-svg ponte-svg" viewBox="0 0 {W} {H}" role="group" aria-label="O contrato como ponte entre duas vontades: as margens são as partes; '
            f'as tratativas, uma corda solta sobre a água; as torres, proposta e aceitação; o cabo, o vínculo, ancorado nos princípios; o tabuleiro leva a troca. '
            f'O cabo pode ser lido, retensionado, cedido e, na outra margem, solto. Cada aula é um número.">'
            + ''.join(o) + ''.join(m.svg) + idle + cf.does_lines(R, 40, H - 34) + ''.join(m.hz) + '</svg>')


BRIDGE_CSS = """
.vias-fig .wave { fill: none; stroke: var(--dif); stroke-width: .9; opacity: .45; }
.vias-fig .rope { fill: none; stroke: var(--ink-2); stroke-width: 1.3; stroke-dasharray: 2 5; stroke-linecap: round; }
.vias-fig .bank { fill: none; stroke: var(--ink); stroke-width: 1.8; stroke-linejoin: round; }
.vias-fig .bank-f { fill: var(--paper-2); }
.vias-fig .strata { fill: none; stroke: var(--ink-2); stroke-width: .7; stroke-dasharray: 10 6; opacity: .5; }
.vias-fig .tower { fill: none; stroke: var(--ink); stroke-width: 2.2; }
.vias-fig .pier, .vias-fig .anchor { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; }
.vias-fig .deck { fill: none; stroke: var(--ink); stroke-width: 3.2; }
.vias-fig .rail { fill: none; stroke: var(--ink-2); stroke-width: 1; }
.vias-fig .hanger { fill: none; stroke: var(--dif); stroke-width: .9; opacity: .7; }
.vias-fig .cable { fill: none; stroke: var(--dif); stroke-width: 2.6; stroke-linejoin: round; }
.vias-fig .plaque { fill: var(--paper); stroke: var(--ink); stroke-width: 1.2; }
.vias-fig .loupe, .vias-fig .buckle { fill: none; stroke: var(--ink); stroke-width: 1.6; }
.vias-fig .who { fill: var(--paper); stroke: var(--ink); stroke-width: 1.6; }
.vias-fig .who.out { stroke-dasharray: 2 3; stroke: var(--ink-2); }
.vias-fig .hand { fill: none; stroke: var(--ink-2); stroke-width: 1.2; }
.vias-fig .cut { fill: none; stroke: var(--conc); stroke-width: 2.4; stroke-linecap: round; }
.vias-fig .halo { paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.vias-fig .halo-bank { paint-order: stroke; stroke: var(--paper-2); stroke-width: 5px; stroke-linejoin: round; }
"""


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    rows = lesson_rows(data)
    assert [r['href'] for r in rows] == [f'aula-{i:02d}.html' for i in range(1, 11)]
    desk = ('<figure id="aulas" class="vias-fig" aria-label="Mapa do curso">' + build_bridge(rows) + '</figure>'
            '<script>(function(){var f=document.getElementById("aulas");if(!f)return;'
            'function on(n){if(n)f.setAttribute("data-on",n);else f.removeAttribute("data-on");}'
            'function z(e){var a=e.target.closest&&e.target.closest("a.hz");return a?a.getAttribute("data-n"):"";}'
            'f.addEventListener("pointerover",function(e){on(z(e));});f.addEventListener("pointerleave",function(){on("");});'
            'f.addEventListener("focusin",function(e){on(z(e));});f.addEventListener("focusout",function(){on("");});})();</script>')
    phone = '<figure class="cord-fig phone-fig" aria-label="Índice das aulas">' + build_phone(rows) + '</figure>'
    import controle_front as cf
    data['drawing'] = {'html': desk, 'phone_html': phone, 'css': CSS + cf.CSS + BRIDGE_CSS, 'map': True}
    data.pop('index', None)          # the register stays below the drawing (map template, 01/12)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated the contract cord in {DATA.name}')


if __name__ == '__main__':
    main()
