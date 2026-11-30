"""Shared hand for Aula 01 drawings (DIRECTION.md, o vínculo): ink on paper, nothing boxed.
Helpers only (no build): the two-strand cord, named marks, engraver's labels, hairline brackets."""
from __future__ import annotations
import math
from . import svg as S

T = S.text


PORTRAIT_W = 350


def cord(a0, a1, axis, amp=8.0, half=24, taper=34, col=S.DIF, w=2.0, portrait=False, **_):
    """A laid two-strand rope: diagonal strand segments that trade places at every crossing; the strand that goes
    under leaves a paper gap at the crossing. Strand A in full blue, strand B in a lighter blue. Ends tie into the marks.
    With portrait=True (MOBILE.md §3), runs vertically from y=a0 to y=a1 along x=axis."""
    out = []
    n = max(1, int(abs(a1 - a0) // half))
    step = (a1 - a0) / n
    lo, hi = min(a0, a1), max(a0, a1)
    def amp_at(t):
        return amp * max(0.0, min(1.0, (t - lo) / taper, (hi - t) / taper))
    for k in range(n):
        t0, t1 = a0 + k * step, a0 + (k + 1) * step
        sgn = 1 if k % 2 == 0 else -1
        p0a, p1a = axis - sgn * amp_at(t0), axis + sgn * amp_at(t1)
        p0b, p1b = axis + sgn * amp_at(t0), axis - sgn * amp_at(t1)
        tm = (t0 + t1) / 2
        def seg(c, u0, u1, ww, op=None):
            if portrait:
                d = f'M{u0:.1f},{t0:.1f} C{u0:.1f},{tm:.1f} {u1:.1f},{tm:.1f} {u1:.1f},{t1:.1f}'
            else:
                d = f'M{t0:.1f},{u0:.1f} C{tm:.1f},{u0:.1f} {tm:.1f},{u1:.1f} {t1:.1f},{u1:.1f}'
            return S.path(d, fill='none', stroke=c, stroke_width=ww, stroke_linecap='round', opacity=op)
        # over strand alternates: A over on even segments, B over on odd
        under = (seg(col, p0b, p1b, w, '0.5') if k % 2 == 0 else seg(col, p0a, p1a, w))
        over = (seg(col, p0a, p1a, w) if k % 2 == 0 else seg(col, p0b, p1b, w, '0.5'))
        halo = (seg(S.PAPER, p0a, p1a, w + 3.5) if k % 2 == 0 else seg(S.PAPER, p0b, p1b, w + 3.5))
        out += [under, halo, over]
    return ''.join(out)


def rule(d, col=S.INK, w=1.0, dash=None):
    return S.path(d, fill='none', stroke=col, stroke_width=w, stroke_dasharray=dash,
                  stroke_linecap='round', stroke_linejoin='round')


def leader(x0, y0, x1, y1, col=S.INK2, w=0.9, dash=None):
    """Hairline leader from a mark to its label in open paper (CRAFT #2, portrait-friendly)."""
    return rule(f'M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}', col=col, w=w, dash=dash)


def mark(x, y, col=S.INK, r=6.5, solid=False, portrait=False):
    rr = max(r, 7.0) if portrait else r
    return S.circle(x, y, rr, fill=col if solid else S.PAPER, stroke=col, stroke_width=1.8)


def name(x, y, s, col=S.INK, anchor=None, size=None, portrait=False):
    """Sans small-caps name of a party or stage. Portrait default 13px (>=11px rendered at 360px)."""
    sz = size if size is not None else (13.0 if portrait else 12.5)
    return T(x, y, s.upper(), size=sz, family=S.SANS, weight=600, fill=col, anchor=anchor, letter_spacing='0.07em' if portrait else '0.08em')


def gloss(x, y, s, col=S.INK2, anchor=None, size=None, portrait=False):
    """Serif italic gloss. Portrait default 13.5px (>=11px rendered at 360px)."""
    sz = size if size is not None else (13.5 if portrait else 13.0)
    return T(x, y, s, size=sz, family=S.SERIF, fill=col, anchor=anchor, font_style='italic')


def art(x, y, s, col=S.INK2, anchor=None, size=None, portrait=False):
    sz = size if size is not None else (12.5)
    return T(x, y, s, size=sz, family=S.MONO, fill=col, anchor=anchor)


def bracket(a1, a2, axis, up=True, col=S.INK2, portrait=False):
    d = 5 if up else -5
    if portrait:
        return rule(f'M{axis + d},{a1} H{axis} V{a2} H{axis + d}', col, 1.0)
    return rule(f'M{a1},{axis + d} V{axis} H{a2} V{axis + d}', col, 1.0)


def wire(key, label, body):
    return (f'<g data-thread="{key}" tabindex="0" role="button" aria-label="{S.esc(label)}" aria-pressed="false">'
            + ''.join(body) + '</g>')


def hit(x, y, w, h):
    """Invisible click target (fill=none + pointer-events=all so boxes.cjs skips it)."""
    return S.rect(x, y, w, h, fill='none', stroke='none', pointer_events='all')


def nozinho_portrait(cur, cur_sub, nxt, nxt_sub, href, title=None):
    """Portrait closing knot (350x194): folds any horizontal nozinho cleanly to column width (MOBILE.md §3)."""
    W, HT, CX = PORTRAIT_W, 194, 28
    o = [
        cord(22, 88, CX, amp=5.0, half=18, taper=14, portrait=True),
        S.circle(CX, 98, 10, fill=S.PAPER, stroke=S.DIF, stroke_width=2.0),
        S.circle(CX, 98, 4, fill=S.DIF, stroke='none'),
        cord(108, 170, CX, amp=5.0, half=18, taper=14, portrait=True),
        mark(CX, 22, S.INK, r=5.0),
        name(52, 28, cur, size=15.5, portrait=True),
        gloss(52, 50, cur_sub, size=15.5, portrait=True),
        f'<g data-go="{href}" style="cursor:pointer">'
        + mark(CX, 170, S.DIF, r=5.0, solid=True)
        + name(52, 144, nxt, col=S.DIF, size=15.5, portrait=True)
        + gloss(52, 166, nxt_sub, col=S.DIF, size=15.5, portrait=True)
        + '</g>',
    ]
    return S.svg(W, HT, title or f'{cur} → {nxt}', o), []


def _wrap(s, width=36):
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
    """Drafting-table portrait plate (350px wide, MOBILE.md §3): vertical cord or hairline rows, zero boxes.
    rows: list of dicts {title, sub?, art?, col? ('ink'|'dif'|'conc'), solid?} using strictly verbatim desktop words."""
    W = PORTRAIT_W
    COL = {'ink': S.INK, 'dif': S.DIF, 'conc': S.CONC}
    x_txt = 44 if spine else 12
    wrap_w = 34 if spine else 38
    y = 22
    o = []
    if head:
        for ln in _wrap(head, 34):
            o.append(name(12, y, ln, col=S.INK2, size=14.5, portrait=True))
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
                o.append(name(x_txt, y, ln, col=col, size=14.5, portrait=True))
                y += 19
        if r.get('art'):
            o.append(art(x_txt, y, r['art'], col=S.INK2, size=14.0, portrait=True))  # article numbers and dates stay ink (colored-svg-text)
            y += 19
        if r.get('sub'):
            sub_col = S.CONC if r.get('sub_col') == 'conc' else (S.DIF if r.get('sub_col') == 'dif' else S.INK2)
            for ln in _wrap(r['sub'], wrap_w):
                o.append(gloss(x_txt, y, ln, col=sub_col, size=14.5, portrait=True))
                y += 19
        y += 14
    if spine and len(ys) >= 2:
        y0, y1 = ys[0][0], ys[-1][0]
        o.insert(0, cord(y0, y1, 22, amp=4.5, half=20, taper=16, portrait=True))
    if spine:
        for yy, col, solid in ys:
            o.append(mark(22, yy, col, r=5.0, solid=solid))
    if footer:
        o.append(rule(f'M12,{y - 8} H{W - 12}', S.GRID, 0.9))
        y += 10
        for ln in _wrap(footer, 38):
            o.append(gloss(12, y, ln, col=S.INK2, size=14.5, portrait=True))
            y += 19
    return S.svg(W, y + 6, aria_title, o), []
