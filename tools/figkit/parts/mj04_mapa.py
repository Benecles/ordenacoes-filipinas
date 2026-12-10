"""Aula 04 · map helpers (Natural Earth 1:50m via tools/figkit/geo, piecewise-linear lon/lat warp).

Own copy of the aula-05 pilot helpers so that mj04 parts stay self-contained.
"""
import json
import math
import os
from . import svg as S

_GEO = None


def _geo():
    global _GEO
    if _GEO is None:
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "geo", "ne50_atlantic.json")
        _GEO = json.load(open(p))
    return _GEO


def _interp(knots, v):
    knots = sorted(knots)
    if v <= knots[0][0]:
        return knots[0][1]
    for (a, pa), (b, pb) in zip(knots, knots[1:]):
        if v <= b:
            return pa + (v - a) / (b - a) * (pb - pa)
    return knots[-1][1]


def _dp(pts, tol):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1e-9
    imax, dmax = 0, -1
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + x2 * y1 - y2 * x1) / L
        if d > dmax:
            imax, dmax = i, d
    if dmax > tol:
        return _dp(pts[:imax + 1], tol)[:-1] + _dp(pts[imax:], tol)
    return [pts[0], pts[-1]]


def _area(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


class Map:
    def __init__(self, W, H, lonk, latk, ph):
        self.W, self.H, self.lonk, self.latk, self.ph = W, H, lonk, latk, ph

    def xy(self, lon, lat):
        if lon > 100:
            lon -= 360
        return (_interp(self.lonk, lon), _interp(self.latk, lat))

    def land(self, only=None, tol=.8, amin=12):
        out = []
        for iso, rings in _geo().items():
            if only and iso not in only:
                continue
            for r in rings:
                lons = [p[0] for p in r]
                if min(lons) < -150 or max(lons) > 100:
                    continue
                pts = [self.xy(lo, la) for lo, la in r]
                if not any(0 <= x <= self.W and 0 <= y <= self.H for x, y in pts):
                    continue
                pts = [(min(max(x, 0), self.W), min(max(y, 0), self.H)) for x, y in pts]
                h = len(pts) // 2
                pts = _dp(pts[:h + 1], tol)[:-1] + _dp(pts[h:], tol)
                if _area(pts) < amin:
                    continue
                out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts[:-1]) + "Z")
        return "".join(out)

    def philippines(self, k):
        mx, my = self.xy(121.0, 14.6)
        luzon = [(120.4, 18.5), (122.2, 18.4), (122.3, 17.0), (121.6, 15.9), (122.0, 14.3), (123.9, 13.9), (124.0, 12.6),
                 (122.4, 13.6), (121.1, 13.7), (120.6, 14.5), (119.8, 16.2)]
        mind = [(122.1, 7.0), (123.5, 8.6), (125.5, 9.8), (126.5, 7.5), (125.5, 5.8), (124.0, 6.8)]
        out = ""
        for poly in (luzon, mind):
            out += "M" + "L".join(f"{mx + (lo - 121.0) * k:.1f} {my - (la - 14.6) * k:.1f}" for lo, la in poly) + "Z"
        return out


# ---------------------------------------------------------------- drawing helpers
def T(x, y, s, size=13, fam=S.SANS, fill=S.INK, anchor=None, weight=None, italic=False, ls=None, class_=None):
    kw = dict(paint_order="stroke", stroke=S.PAPER, stroke_width=3.6, stroke_linejoin="round")
    if italic:
        kw["font_style"] = "italic"
    if ls:
        kw["letter_spacing"] = ls
    if class_:
        kw["class_"] = class_
    return S.text(x, y, s, size=size, family=fam, fill=fill, anchor=anchor, weight=weight, **kw)


def pin(x, y, tone, r=4.6, ghost=False):
    if ghost:
        return S.circle(x, y, r + 1, fill=S.PAPER, stroke=S.INK2, stroke_width=1.5, stroke_dasharray="2.5 2.5")
    return S.circle(x, y, r, fill=tone, stroke=S.PAPER, stroke_width=1.8)


def _bez(p, c, q, t):
    u = 1 - t
    return (u * u * p[0] + 2 * u * t * c[0] + t * t * q[0], u * u * p[1] + 2 * u * t * c[1] + t * t * q[1])


def arc(a, b, bend, tone, w=2.2, dash=None, heads=(0, 1), trim=(6, 6), cls="", hs=6.5, opacity=None, hcls=""):
    """Curved path a->b (quadratic), optional arrowheads drawn as open V paths. cls: animation class for the line."""
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1) or 1
    c = ((x1 + x2) / 2 - (y2 - y1) / d * bend * d, (y1 + y2) / 2 + (x2 - x1) / d * bend * d)

    def mv(p, q, k):
        L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1
        return (p[0] + (q[0] - p[0]) / L * k, p[1] + (q[1] - p[1]) / L * k)
    s, e = mv(a, c, trim[0]), mv(b, c, trim[1])
    kw = dict(fill="none", stroke=tone, stroke_width=w, stroke_linecap="round" if dash else None, opacity=opacity)
    if cls:
        kw["class_"] = cls
    if dash:
        kw["stroke_dasharray"] = dash
    elif cls and "mj04-draw" in cls:
        kw["pathLength"] = "1"
        kw["stroke_dasharray"] = "1"
    out = [S.path(f"M{s[0]:.1f} {s[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {e[0]:.1f} {e[1]:.1f}", **kw)]
    for end, frm, on in ((e, c, heads[1]), (s, c, heads[0])):
        if not on:
            continue
        L = math.hypot(end[0] - frm[0], end[1] - frm[1]) or 1
        ux, uy = (end[0] - frm[0]) / L, (end[1] - frm[1]) / L
        h1 = (end[0] - ux * hs * 1.6 - uy * hs, end[1] - uy * hs * 1.6 + ux * hs)
        h2 = (end[0] - ux * hs * 1.6 + uy * hs, end[1] - uy * hs * 1.6 - ux * hs)
        hk = dict(fill="none", stroke=tone, stroke_width=w, stroke_linecap="round", stroke_linejoin="round", opacity=opacity)
        if hcls:
            hk["class_"] = hcls
        out.append(S.path(f"M{h1[0]:.1f} {h1[1]:.1f}L{end[0]:.1f} {end[1]:.1f}L{h2[0]:.1f} {h2[1]:.1f}", **hk))
    return out


def _mid(a, b, bend, t=.5):
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1) or 1
    c = ((x1 + x2) / 2 - (y2 - y1) / d * bend * d, (y1 + y2) / 2 + (x2 - x1) / d * bend * d)
    return _bez(a, c, b, t)



def qd(a, b, bend, trim=(0, 0)):
    """Quadratic path string a->b with the same control rule as arc(); returns (d, control point)."""
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1) or 1
    c = ((x1 + x2) / 2 - (y2 - y1) / d * bend * d, (y1 + y2) / 2 + (x2 - x1) / d * bend * d)

    def mv(p, q, k):
        L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1
        return (p[0] + (q[0] - p[0]) / L * k, p[1] + (q[1] - p[1]) / L * k)
    s, e = mv(a, c, trim[0]), mv(b, c, trim[1])
    return f"M{s[0]:.1f} {s[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {e[0]:.1f} {e[1]:.1f}", c


def ground(M, W, H, extra_land=""):
    """Land with engraved halo, as one nested svg of the map size."""
    land = M.land()
    g = [S.rect(0, 0, W, H, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(g) + "</svg>"
