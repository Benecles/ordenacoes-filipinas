"""Shared portrait hand helper for Processo Civil I (MOBILE.md §3): architectural autos rail, ruled sheets,
hairline markers. Dates and article numbers stay in ink (colored-svg-text)."""
from __future__ import annotations
from . import svg as S

PORTRAIT_W = 350


def rule(d, col=S.INK, w=1.0, dash=None):
    return S.path(d, fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash,
                  stroke_linecap='round', stroke_linejoin='round')


def rail(a0, a1, axis, col=S.DIF, w=2.0, portrait=True):
    """Architectural procedural rail (vertical with portrait=True, horizontal otherwise)."""
    if portrait:
        return rule(f'M{axis},{a0} V{a1}', col=col, w=w)
    return rule(f'M{a0},{axis} H{a1}', col=col, w=w)


def node(x, y, col=S.INK, r=5.5, solid=False, portrait=True):
    rr = max(r, 5.5) if portrait else r
    return S.circle(x, y, rr, fill=col if solid else S.PAPER, stroke=col, stroke_width=1.8)


def name(x, y, s, col=S.INK, anchor=None, size=15.5, portrait=True):
    return S.text(x, y, s.upper(), size=size, family=S.SANS, weight=600, fill=col,
                  anchor=anchor, letter_spacing='0.07em')


def gloss(x, y, s, col=S.INK2, anchor=None, size=15.5, portrait=True):
    return S.text(x, y, s, size=size, family=S.SERIF, fill=col, anchor=anchor, font_style='italic')


def art(x, y, s, col=S.INK2, anchor=None, size=15.0, portrait=True):
    """Article numbers and dates always stay in ink (colored-svg-text house rule)."""
    return S.text(x, y, s, size=size, family=S.MONO, fill=S.INK2, anchor=anchor)


def _wrap(s, width=35):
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
    """Drafting-table portrait plate for Processo Civil I (350px wide, zero boxes, ink dates/articles)."""
    W = PORTRAIT_W
    COL = {'ink': S.INK, 'dif': S.DIF, 'conc': S.CONC}
    x_txt = 40 if spine else 12
    wrap_w = 34 if spine else 38
    y = 22
    o = []
    if head:
        for ln in _wrap(head, 34):
            o.append(name(12, y, ln, col=S.INK2, size=14.5))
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
                o.append(name(x_txt, y, ln, col=col, size=14.5))
                y += 19
        if r.get('art'):
            o.append(art(x_txt, y, r['art'], size=14.0))
            y += 19
        if r.get('sub'):
            sub_col = S.CONC if r.get('sub_col') == 'conc' else (S.DIF if r.get('sub_col') == 'dif' else S.INK2)
            for ln in _wrap(r['sub'], wrap_w):
                o.append(gloss(x_txt, y, ln, col=sub_col, size=14.5))
                y += 19
        y += 14
    if spine and len(ys) >= 2:
        o.insert(0, rail(ys[0][0], ys[-1][0], 20, col=S.DIF, w=2.0, portrait=True))
    if spine:
        for yy, col, solid in ys:
            o.append(node(20, yy, col, r=5.0, solid=solid))
    if footer:
        o.append(rule(f'M12,{y - 8} H{W - 12}', S.GRID, 0.9))
        y += 10
        for ln in _wrap(footer, 38):
            o.append(gloss(12, y, ln, col=S.INK2, size=14.5))
            y += 19
    return S.svg(W, y + 6, aria_title, o), []
