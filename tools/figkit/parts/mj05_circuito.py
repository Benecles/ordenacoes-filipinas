"""Aula 05 · o circuito de Duve como mapa (Duve 2020, pp. 9-10).

A stylised Atlantic-Pacific map in the house atlas manner (Natural Earth 1:50m via tools/figkit/geo, engraved ring,
paper-2 land). The projection is a piecewise-linear warp of longitude and latitude (Europe enlarged, the Pacific
compressed) so that Salamanca, Madrid and Rome can be told apart while Lima, Mexico and Manila stay on the same sheet.
Three states, one map: 1 the European loop, 2 routes across the Atlantic and the Pacific, 3 distinct centres.
Elements that are new in a state carry class mj05-draw (stroke draws in) or mj05-in (fades in); the page CSS plays them
when the panel becomes active. Every place named here is named in the lesson text.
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
def T(x, y, s, size=13, fam=S.SANS, fill=S.INK, anchor=None, weight=None, italic=False, ls=None):
    kw = dict(paint_order="stroke", stroke=S.PAPER, stroke_width=3.6, stroke_linejoin="round")
    if italic:
        kw["font_style"] = "italic"
    if ls:
        kw["letter_spacing"] = ls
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
    elif cls and "mj05-draw" in cls:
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


# ---------------------------------------------------------------- variants
# Main map: the Atlantic world only (Africa's interior and the far north are cropped); Europe is one marked area that
# opens into the inset (a lens in the manner of mj_atlas.inset). inset = (x, y, w, h, lon0, lon1, lat_top, lat_bottom).
DESK = dict(
    W=640, H=372, fs=13, fs2=12.5, ph=3.4, r=4.4,
    lonk=[(-250, 16), (-125, 100), (-35, 330), (19, 622)], latk=[(57, 0), (-38, 372)],
    inset=(330, 152, 298, 208, -17, 19, 46.6, 32.6),
    mapH=372, ir=4.6, ifs=13, ifs2=12.5,
)
PHONE = dict(
    W=343, H=546, fs=12.5, fs2=12, ph=1.9, r=3.6,
    lonk=[(-250, 8), (-125, 38), (-35, 186), (19, 322)], latk=[(57, 0), (-38, 300)],
    inset=(8, 338, 327, 200, -15, 19, 46.6, 33.4),
    mapH=300, ir=4.6, ifs=12.5, ifs2=12,
)

TITLE = {1: "1 · CIRCUITO EUROPEU", 2: "2 · CIRCUITO EXPANDIDO", 3: "3 · DIFERENCIAÇÃO"}
ARIA = {
    1: "Mapa: o circuito europeu, em laço, entre universidades (Salamanca), aparatos de governo (Madrid), Cúria Romana (Roma) e ordens religiosas, ampliado num detalhe de Europa",
    2: "Mapa: o circuito estendido por rotas atlânticas a Lima e México e pelo Pacífico a Manila",
    3: "Mapa: a rede em muitos centros, com Dominicanos diferentes de Jesuítas e as Igrejas do Peru diferentes das do México, e a aprovação curial de Roma",
}

PLACES = dict(sal=(-5.66, 40.97), mad=(-3.70, 40.42), rom=(12.50, 41.90), ord=(0.5, 37.4),
              lim=(-77.04, -12.05), mex=(-99.13, 19.43), man=(120.98, 14.60))


def _inset(V, state, M, rect):
    """The enlarged Iberia+Italy lens: returns (svg string of the framed inset, dict of local pin positions)."""
    x, y, w, h, lon0, lon1, lat0, lat1 = V["inset"]
    I = Map(w, h, [(lon0, 0), (lon1, w)], [(lat1, h), (lat0, 0)], 1)
    fs, fs2, r = V["ifs"], V["ifs2"], V["ir"]
    P = {k: I.xy(*PLACES[k]) for k in ("sal", "mad", "rom", "ord")}
    sal, mad, rom, ordn = P["sal"], P["mad"], P["rom"], P["ord"]
    o = [S.rect(0, 0, w, h, fill=S.PAPER)]
    land = I.land(tol=.5, amin=6)
    o.append(S.path(land, fill="none", stroke=S.GRID, stroke_width=9, stroke_linejoin="round", opacity=.7))
    o.append(S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round"))
    tone = S.DIF if state < 3 else S.INK2
    op = None if state < 3 else .55
    lp = []
    lp += arc(sal, mad, 0, tone, 2.2, heads=(0, 1), trim=(4, 4), hs=4, opacity=op)
    lp += arc(mad, rom, .16, tone, 2.2, trim=(5, 6), cls="mj05-draw" if state == 1 else "", opacity=op)
    lp += arc(rom, ordn, -.12, tone, 2.2, trim=(6, 7), cls="mj05-draw mj05-d1" if state == 1 else "", opacity=op)
    lp += arc(ordn, sal, -.2, tone, 2.2, trim=(7, 5), cls="mj05-draw mj05-d2" if state == 1 else "", opacity=op)
    if state == 3:
        lp = [e.replace('stroke-width="2.2"', 'stroke-width="1.6" stroke-dasharray="4 3"') if e.startswith("<path") and "pathLength" not in e and "Q" in e else e for e in lp]
    o += lp
    for k in ("sal", "mad", "rom"):
        o.append(pin(*P[k], S.INK if state < 3 else S.INK2, r=r))
    if state < 3:
        o.append(S.circle(*ordn, r + 1.4, fill=S.PAPER, stroke=S.DIF, stroke_width=2))
    # labels: each beside its own dot
    o.append(T(sal[0] + 2, sal[1] - 26, "Universidades", size=fs, weight="600", anchor="end"))
    o.append(T(sal[0] + 2, sal[1] - 12, "Salamanca", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
    o.append(T(mad[0] - 2, mad[1] - 22, "Aparatos de governo", size=fs, weight="600"))
    o.append(T(mad[0] - 2, mad[1] - 8, "Madrid", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
    o.append(T(rom[0] + 4, rom[1] - 26, "Cúria Romana", size=fs, weight="600", anchor="end"))
    o.append(T(rom[0] + 4, rom[1] - 12, "Roma", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
    if state < 3:
        o.append(T(ordn[0], ordn[1] + 24, "Ordens religiosas", size=fs, weight="600", anchor="middle"))
    else:
        d1, d2 = (ordn[0] - 17, ordn[1]), (ordn[0] + 17, ordn[1])
        o.append(pin(*d1, S.CONC, r=r + .6))
        o.append(pin(*d2, S.CONC, r=r + .6))
        o.append(T(ordn[0], ordn[1] + 4, "≠", size=fs + 3, fam=S.SERIF, fill=S.CONC, anchor="middle"))
        o.append(T(ordn[0] - 8, ordn[1] + 24, "Dominicanos", size=fs, weight="600", anchor="end"))
        o.append(T(ordn[0] + 8, ordn[1] + 24, "Jesuítas", size=fs, weight="600", anchor="start"))
        o.append(T(ordn[0], ordn[1] + 39, "usura e restituição", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="middle"))
    o.append(T(10, h - 10, "Europa (detalhe)", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
    inner = "".join(o)
    box = (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
           + S.rect(x, y, w, h, fill="none", stroke=S.INK, stroke_width=1.6))
    return box


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    M = Map(V["W"], V["mapH"], V["lonk"], V["latk"], V["ph"])
    W, H, fs, fs2, r = V["W"], V["H"], V["fs"], V["fs2"], V["r"]
    P = {k: M.xy(*v) for k, v in PLACES.items()}
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    # main ground in its own clipped nested svg (the sheet is taller than the map on the phone)
    g = []
    land = M.land()
    phil = M.philippines(V["ph"])
    g.append(S.rect(0, 0, W, V["mapH"], fill=S.PAPER))
    g.append(S.path(land + phil, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7))
    g.append(S.path(land + phil, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"))
    if state == 3:
        for iso in ("MEX", "PER"):
            g.append(S.path(M.land(only=(iso,), tol=.3, amin=4), fill="var(--conc-wash)", stroke=S.CONC,
                            stroke_width=1.2, stroke_linejoin="round", class_="mj05-in mj05-d1"))
    out.append(f'<svg x="0" y="0" width="{W}" height="{V["mapH"]}" viewBox="0 0 {W} {V["mapH"]}">' + "".join(g) + "</svg>")
    out.append(T(12, 20, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    atl = M.xy(-60, 41) if not ph else M.xy(-17, -22)
    out.append(T(atl[0], atl[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    if not ph:
        pac = M.xy(-170, 6)
        out.append(T(pac[0], pac[1], "PACÍFICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    # ---- Europe as one marked area, tied to the lens
    ix, iy, iw, ih, lon0, lon1, lat0, lat1 = V["inset"]
    (ax, ay), (bx, by) = M.xy(lon0, lat0), M.xy(lon1, lat1)
    out.append(S.rect(ax, ay, bx - ax, by - ay, fill="none", stroke=S.INK, stroke_width=1.2))
    tl, tr = (ix, ix + iw) if not ph else (min(max(ax, ix), ix + iw), min(max(bx, ix), ix + iw))
    out.append(S.path(f"M{ax:.1f} {by:.1f}L{tl:.1f} {iy}M{bx:.1f} {by:.1f}L{tr:.1f} {iy}", fill="none", stroke=S.INK2,
                      stroke_width=.9, stroke_dasharray="2 3"))
    out.append(T(ax, ay - 7, "Europa", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
    out.append(_inset(V, state, M, None))

    # Iberian anchor on the main map: the left edge of the Europe area, at the latitude of Salamanca
    eu = (ax, P["sal"][1])
    lim, mex, man = P["lim"], P["mex"], P["man"]
    if state == 1:
        for p, nm, dx, dy in ((lim, "Lima", 10, 4), (mex, "México", 10, -8), (man, "Manila", 8, -9)):
            out.append(pin(*p, S.INK2, r=r, ghost=True))
            out.append(T(p[0] + dx, p[1] + dy, nm, size=fs2, fill=S.INK2, weight="600"))
    if state >= 2:
        tone = S.DIF if state == 2 else S.INK2
        op = None if state == 2 else .6
        wd = 2.4 if state == 2 else 1.6
        cl = (lambda n: f"mj05-draw mj05-d{n}") if state == 2 else (lambda n: "")
        out += arc(eu, mex, -.18, tone, wd, heads=(0, 1), trim=(0, 8), cls=cl(1), hcls="mj05-in mj05-d3" if state == 2 else "", opacity=op)
        out += arc(eu, lim, .2, tone, wd, heads=(0, 1), trim=(0, 8), cls=cl(2), hcls="mj05-in mj05-d3" if state == 2 else "", opacity=op)
        out += arc(mex, man, -.22, tone, wd, heads=(1, 1), trim=(8, 8), cls=cl(3), hcls="mj05-in mj05-d4" if state == 2 else "", opacity=op)
        for p in (lim, mex, man):
            out.append(pin(*p, tone if state == 2 else S.INK2, r=r))
        if state == 2:
            for p, nm, dx, dy in ((lim, "Lima", 10, 14), (mex, "México", 10 if not ph else -8, -10 if not ph else -16), (man, "Manila", 12 if not ph else 4, 4 if not ph else -14)):
                out.append(T(p[0] + dx, p[1] + dy, nm, size=fs2, weight="600"))
    if state == 3:
        # curial approval of synodal decrees: from Rome to both provincial churches, equal weight, no city singled out
        rm = (P["rom"][0], ay)
        out.append(pin(*P["rom"], S.CONC, r=r - .6))
        for tgt in (lim, mex):
            out += arc(P["rom"], tgt, .17, S.CONC, 1.6, dash="5 4", heads=(0, 1), trim=(5, 9), cls="mj05-in mj05-d2")
        mp = _mid(P["rom"], mex, .17, .5)
        lx, ly = (M.xy(-36, 52) if not ph else (mp[0] - 26, mp[1] - 26))
        out.append(T(lx, ly, "aprovação curial", size=fs2, fam=S.SERIF, fill=S.CONC, italic=True, anchor="middle"))
        out.append(T(lx, ly + 14, "dos decretos sinodais", size=fs2, fam=S.SERIF, fill=S.CONC, italic=True, anchor="middle"))
        out.append(pin(*lim, S.CONC, r=r + .6))
        out.append(pin(*mex, S.CONC, r=r + .6))
        out.append(pin(*man, S.DIF, r=r))
        mx = ((lim[0] + mex[0]) / 2, (lim[1] + mex[1]) / 2)
        out.append(S.path(f"M{mex[0]:.1f} {mex[1]:.1f}L{lim[0]:.1f} {lim[1]:.1f}", fill="none", stroke=S.CONC, stroke_width=1.4))
        out.append(T(mx[0], mx[1] + 6, "≠", size=fs + 5, fam=S.SERIF, fill=S.CONC, anchor="middle"))
        out.append(T(lim[0] + 9, lim[1] + 16, "Peru", size=fs, weight="600"))
        out.append(T(mex[0] - 8, mex[1] - 10, "México", size=fs, weight="600", anchor="end"))
        out.append(T(man[0] + (12 if not ph else 4), man[1] + (4 if not ph else 17), "Manila", size=fs2, weight="600"))

    out.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], out), []
