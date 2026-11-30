"""Shared portrait hand helper for Metodologia Jurídica (MOBILE.md §3): archival folio rail,
hairline dividers, 15.5px portrait labels, dates/articles strictly in ink."""
from __future__ import annotations
import re
from . import svg as S

PORTRAIT_W = 350


def rule(d, col=S.INK, w=1.0, dash=None):
    return S.path(d, fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash,
                  stroke_linecap='round', stroke_linejoin='round')


def spine_line(a0, a1, axis, col=S.DIF, w=1.8, portrait=True):
    return rule(f'M{axis},{a0} V{a1}' if portrait else f'M{a0},{axis} H{a1}', col=col, w=w)


def mark(x, y, col=S.INK, r=5.0, solid=False, portrait=True):
    return S.circle(x, y, r, fill=col if solid else S.PAPER, stroke=col, stroke_width=1.8)


def name(x, y, s, col=S.INK, anchor=None, size=15.5, portrait=True):
    return S.text(x, y, s.upper(), size=size, family=S.SANS, weight=600, fill=col,
                  anchor=anchor, letter_spacing='0.06em')


def gloss(x, y, s, col=S.INK2, anchor=None, size=15.5, portrait=True):
    return S.text(x, y, s, size=size, family=S.SERIF, fill=col, anchor=anchor, font_style='italic')


def art(x, y, s, col=S.INK2, anchor=None, size=15.0, portrait=True):
    """Dates and citations stay in ink."""
    return S.text(x, y, s, size=size, family=S.MONO, fill=S.INK2, anchor=anchor)


def _wrap(s, width=32):
    words, lines, cur = str(s).split(), [], []
    for w in words:
        if cur and len(' '.join(cur + [w])) > width:
            lines.append(' '.join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(' '.join(cur))
    return lines or ['']


def portrait_plate(aria_title, rows, head=None, footer=None, spine=True):
    W = PORTRAIT_W
    COL = {'ink': S.INK, 'dif': S.DIF, 'conc': S.CONC}
    x_txt = 40 if spine else 12
    wrap_w = 31 if spine else 35
    y = 22
    o = []
    if head:
        for ln in _wrap(head, 32):
            o.append(name(12, y, ln, col=S.INK2, size=15.5))
            y += 20
        o.append(rule(f'M12,{y - 6} H{W - 12}', S.INK, 1.2))
        y += 18
    ys = []
    for idx, r in enumerate(rows):
        if idx > 0:
            o.append(rule(f'M{x_txt},{y - 14} H{W - 12}', S.GRID, 0.9))
        col = COL.get(r.get('col', 'ink'), S.INK)
        ys.append((y - 4, col, bool(r.get('solid'))))
        if r.get('title'):
            for ln in _wrap(r['title'], wrap_w - 2):
                tcol = S.INK if re.search(r"\b(séc|art|\d{3,4}|lei|código|digesto)", ln, re.I) else col
                o.append(name(x_txt, y, ln, col=tcol, size=15.5))
                y += 20
        if r.get('art'):
            o.append(art(x_txt, y, r['art'], size=15.0))
            y += 20
        if r.get('sub'):
            for ln in _wrap(r['sub'], wrap_w):
                o.append(gloss(x_txt, y, ln, col=S.INK2, size=15.5))
                y += 20
        y += 12
    if spine and len(ys) >= 2:
        o.insert(0, spine_line(ys[0][0], ys[-1][0], 20, col=S.DIF, w=1.8, portrait=True))
    if spine:
        for yy, col, solid in ys:
            o.append(mark(20, yy, col, r=5.0, solid=solid))
    if footer:
        o.append(rule(f'M12,{y - 8} H{W - 12}', S.GRID, 0.9))
        y += 10
        for ln in _wrap(footer, 35):
            o.append(gloss(12, y, ln, col=S.INK2, size=15.5))
            y += 20
    return S.svg(W, y + 6, aria_title, o), []
