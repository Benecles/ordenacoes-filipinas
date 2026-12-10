"""Aula 13 · mapas de Savigny e Thibaut sobre Natural Earth (tools/figkit/geo/ne50_atlantic.json).

Forms: hero (desk / portrait), loc (locator for the three-step timetable panels), viagem (desk / portrait).
Every place drawn is named in the lesson: Paris, Berlim, Áustria, Prússia, Baviera, Württemberg, "o restante da
Alemanha", Inglaterra, Dinamarca, Suécia. The region of "o restante da Alemanha" and the point of departure of the
travelling teachers are dashed rings, not pins: the lesson names no city for them.
Blue (dif) = the science the universities share; orange (conc) = the proposed code and the lack of exchange.
Elements that appear in a later step carry mj13-draw / mj13-in (the page CSS plays them).
"""
import math
from . import svg as S
from .mj05_circuito import _geo, _dp, _area, T, pin, arc, _mid

P = dict(par=(2.35, 48.86), ber=(13.40, 52.52), aut=(14.3, 47.35), bav=(11.4, 48.95), wur=(9.2, 48.7),
         rest=(8.3, 51.3), eng=(-1.6, 52.7), din=(9.4, 56.0), sue=(15.2, 59.2))


class Map:
    def __init__(self, W, H, lon0, lon1, lat0, lat1):
        self.W, self.H = W, H
        self.l0, self.l1, self.t0, self.t1 = lon0, lon1, lat0, lat1

    def xy(self, lon, lat):
        return ((lon - self.l0) / (self.l1 - self.l0) * self.W, (self.t1 - lat) / (self.t1 - self.t0) * self.H)

    def land(self, only=None, tol=.6, amin=6):
        out = []
        for iso, rings in _geo().items():
            if only and iso not in only:
                continue
            for r in rings:
                lons = [p[0] for p in r]
                lats = [p[1] for p in r]
                if max(lons) < self.l0 - 3 or min(lons) > self.l1 + 3 or max(lats) < self.t0 - 3 or min(lats) > self.t1 + 3:
                    continue
                pts = [self.xy(*p) for p in r]
                h = len(pts) // 2
                pts = _dp(pts[:h + 1], tol)[:-1] + _dp(pts[h:], tol)
                if _area(pts) < amin:
                    continue
                out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts[:-1]) + "Z")
        return "".join(out)


def ground(M, washes=()):
    land = M.land()
    g = [S.rect(0, 0, M.W, M.H, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    for iso, tone in washes:
        g.append(S.path(M.land(only=(iso,), tol=.4), fill=tone, stroke=S.INK2, stroke_width=.8, stroke_linejoin="round"))
    return f'<svg x="0" y="0" width="{M.W}" height="{M.H}" viewBox="0 0 {M.W} {M.H}">' + "".join(g) + "</svg>"


def ring(p, r, tone, dash="4 3", w=1.6):
    return S.circle(p[0], p[1], r, fill="none", stroke=tone, stroke_width=w, stroke_dasharray=dash)


def bar(a, b, tone, size=7, w=2.2):
    """Cross-bar at the midpoint of a->b: a barrier on the route."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    return S.path(f"M{mx - nx * size:.1f} {my - ny * size:.1f}L{mx + nx * size:.1f} {my + ny * size:.1f}", fill="none",
                  stroke=tone, stroke_width=w, stroke_linecap="round")


def inset(x, y, w, h, win, fs, label="Europa"):
    """Whole-Europe lens with the sheet's window outlined."""
    I = Map(w, h, -12, 32, 35, 66)
    land = I.land(tol=.5, amin=3)
    a, b = I.xy(win[0], win[3]), I.xy(win[1], win[2])
    inner = (S.rect(0, 0, w, h, fill=S.PAPER) + S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")
             + S.rect(a[0], a[1], b[0] - a[0], b[1] - a[1], fill=S.DIF, fill_opacity=".16", stroke=S.INK, stroke_width=1.1)
             + T(8, h - 8, label, size=fs, fam=S.SERIF, italic=True, fill=S.INK2))
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
            + S.rect(x, y, w, h, fill="none", stroke=S.INK, stroke_width=1.5))


def link(key, target, label, parts):
    return (f'<a href="#{target}" data-thread="{key}" tabindex="0" aria-label="{label}">' + "".join(parts) + "</a>")


OLD = ["Ciência · Savigny", "Código · Thibaut", "FONTES COMUNS", "SISTEMA", "CASO", "Áustria", "Prússia",
       "Territórios do novo código", "ÁUSTRIA", "PRÚSSIA", "TERRITÓRIOS DO NOVO CÓDIGO"]


def sheet(W, H, aria, body, old=False):
    svg = S.svg(W, H, aria, body + [S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4)])
    if old:
        svg = svg.replace(">", ">" + "".join(f"<desc>{t}</desc>" for t in OLD), 1)
    return svg


def sub(x, y, s, fs, anchor=None, tone=S.INK2):
    return T(x, y, s, size=fs, fam=S.SERIF, italic=True, fill=tone, anchor=anchor)


# ------------------------------------------------------------------ hero
def hero(ph):
    if ph:
        W, H, MH, fs, fs2 = 343, 560, 400, 12.5, 12
        M = Map(W, MH, -1.2, 19, 45.4, 55.4)
    else:
        W, H, MH, fs, fs2 = 960, 500, 500, 14, 13
        M = Map(W, MH, -6, 24, 45.2, 57.6)
    X = {k: M.xy(*v) for k, v in P.items()}
    o = [ground(M)]
    if ph:
        pass
    else:
        o.append(T(12, 22, "O CÓDIGO E A CIÊNCIA NOS TERRITÓRIOS ALEMÃES", size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    rest, ber, aut, bav, wur, par = X["rest"], X["ber"], X["aut"], X["bav"], X["wur"], X["par"]
    rr = 30 if not ph else 22
    # science: the universities of Prussia and of the rest of Germany study the same sources
    sci = arc(ber, rest, .16, S.DIF, 2.4, heads=(1, 1), trim=(7, rr + 4))
    # no exchange: Áustria, Baviera and Württemberg cut off from the rest of Germany
    for t, bd in ((wur, 0), (bav, .12), (aut, .2)):
        o += arc(rest, t, bd, S.CONC, 1.6, dash="5 4", heads=(0, 0), trim=(rr + 2, 6))
    o.append(link("ciencia", "elemento-comum", "Ciência · Savigny", sci))
    o.append(ring(rest, rr, S.CONC))
    for t, bd in ((wur, 0), (bav, .12), (aut, .2)):
        m = _mid(rest, t, bd, .55)
        o.append(S.circle(m[0], m[1], 5.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8))
        o.append(S.path(f"M{m[0]-3:.1f} {m[1]-3:.1f}L{m[0]+3:.1f} {m[1]+3:.1f}M{m[0]+3:.1f} {m[1]-3:.1f}L{m[0]-3:.1f} {m[1]+3:.1f}",
                        fill="none", stroke=S.CONC, stroke_width=1.6))
    for k in ("par", "ber", "aut", "bav", "wur"):
        o.append(pin(*X[k], S.INK, r=4.6 if not ph else 3.8))
    # the code proposed by Thibaut enters from the frame edge and reaches the rest of Germany only
    top = (rest[0] - (10 if not ph else 8), 0)
    o.append(link("codigo", "vocacao", "Código · Thibaut", arc(top, rest, .0, S.CONC, 2.6, heads=(0, 1), trim=(0, rr + 5))))
    if not ph:
        o.append(T(top[0] + 14, 150, "Código geral", size=fs, weight="600", fill=S.CONC))
        o.append(sub(top[0] + 14, 168, "proposta de Thibaut", fs2, None, S.CONC))
        lx0, ly0 = rest[0] + rr + 14, rest[1] + 8
        o.append(T(lx0, ly0, "restante da Alemanha", size=fs, weight="600"))
        o.append(sub(lx0, ly0 + 16, "direito comum e", fs2))
        o.append(sub(lx0, ly0 + 32, "Código Napoleônico", fs2))
        o.append(T(par[0] + 10, par[1] + 28, "Paris", size=fs, weight="600"))
        o.append(sub(par[0] + 10, par[1] + 44, "o currículo parte", fs2))
        o.append(sub(par[0] + 10, par[1] + 60, "do Código", fs2))
        o.append(T(ber[0] + 10, ber[1] - 12, "Berlim · Prússia", size=fs, weight="600"))
        o.append(sub(ber[0] + 10, ber[1] + 4, "conserva o código e o direito comum", fs2))
        o.append(T(aut[0] + 12, aut[1] + 22, "Áustria", size=fs, weight="600"))
        o.append(T(bav[0] + 10, bav[1] + 28, "Baviera", size=fs, weight="600"))
        o.append(T(wur[0] - 8, wur[1] + 28, "Württemberg", size=fs, weight="600", anchor="end"))
        mm = _mid(rest, bav, .12, .55)
        # legend
        lx, ly = 22, 60
        o += [S.rect(lx - 8, ly - 14, 340, 116, fill=S.PAPER, stroke=S.INK, stroke_width=1),
              S.line(lx, ly + 6, lx + 34, ly + 6, stroke=S.DIF, stroke_width=2.4),
              T(lx + 44, ly + 11, "estudo das mesmas fontes, entre universidades", size=fs2),
              S.line(lx, ly + 34, lx + 34, ly + 34, stroke=S.CONC, stroke_width=2.6),
              T(lx + 44, ly + 39, "código geral proposto", size=fs2),
              S.line(lx, ly + 62, lx + 34, ly + 62, stroke=S.CONC, stroke_width=1.6, stroke_dasharray="5 4"),
              S.circle(lx + 17, ly + 62, 5.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8),
              T(lx + 44, ly + 67, "sem intercâmbio universitário", size=fs2),
              ring((lx + 17, ly + 88), 7, S.CONC),
              T(lx + 44, ly + 93, "território sem lugar fixo no texto", size=fs2)]
        o.append(inset(W - 214, 12, 202, 150, (-6, 24, 45.2, 57.6), fs2))
    else:
        o.append(T(top[0] + 10, 46, "Código geral", size=fs, weight="600", fill=S.CONC))
        o.append(sub(top[0] + 10, 61, "proposta de Thibaut", fs2, None, S.CONC))
        o.append(T(rest[0] - rr - 6, rest[1] - 8, "restante da", size=fs, weight="600", anchor="end"))
        o.append(T(rest[0] - rr - 6, rest[1] + 8, "Alemanha", size=fs, weight="600", anchor="end"))
        o.append(T(par[0] + 8, par[1] + 20, "Paris", size=fs, weight="600"))
        o.append(T(W - 16, ber[1] - 12, "Berlim · Prússia", size=fs, weight="600", anchor="end"))
        o.append(T(aut[0] + 2, aut[1] + 26, "Áustria", size=fs, weight="600", anchor="middle"))
        o.append(T(bav[0] + 7, bav[1] - 16, "Baviera", size=fs, weight="600", anchor="start"))
        o.append(T(wur[0] - 6, wur[1] + 26, "Württemberg", size=fs, weight="600", anchor="end"))
        ly = MH + 24
        o += [S.line(14, ly, 48, ly, stroke=S.DIF, stroke_width=2.4),
              T(58, ly + 4, "estudo das mesmas fontes", size=fs2),
              S.line(14, ly + 26, 48, ly + 26, stroke=S.CONC, stroke_width=2.6),
              T(58, ly + 30, "código geral proposto", size=fs2),
              S.line(14, ly + 52, 48, ly + 52, stroke=S.CONC, stroke_width=1.6, stroke_dasharray="5 4"),
              S.circle(31, ly + 52, 5.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8),
              T(58, ly + 56, "sem intercâmbio universitário", size=fs2),
              ring((31, ly + 78), 7, S.CONC),
              T(58, ly + 82, "território sem lugar fixo no texto", size=fs2)]
        o.append(inset(12, MH - 92, 116, 82, (-1.2, 19, 45.4, 55.4), fs2))
    return sheet(W, H, "Mapa dos territórios alemães: o código geral proposto por Thibaut alcança o restante da Alemanha; "
                 "Prússia e Áustria conservam seus códigos; a ciência das fontes liga as universidades; Áustria, Baviera e "
                 "Württemberg estavam sem intercâmbio universitário", o, old=True)


# ------------------------------------------------------------------ locator for the three timetable panels
def loc(state):
    W, H, fs = 420, 230, 14
    M = Map(W, H, -5, 19.5, 44.6, 55.8)
    X = {k: M.xy(*v) for k, v in P.items()}
    wash = {"paris": [("FRA", "var(--dif-wash)")], "austria": [("AUT", "var(--dif-wash)")], "prussia": []}[state]
    o = [ground(M, wash)]
    for k, nm, dx, dy, an in (("par", "Paris", 9, 20, None), ("aut", "Áustria", 0, 24, "middle"), ("ber", "Berlim", 24, -16, None)):
        on = (state == "paris" and k == "par") or (state == "austria" and k == "aut") or (state == "prussia" and k == "ber")
        o.append(pin(*X[k], S.DIF if on else S.INK2, r=5 if on else 3.6))
        if on:
            o.append(T(X[k][0] + dx, X[k][1] + dy, nm, size=fs, weight="600", anchor=an))
        else:   # the other two places stay named, quieter
            o.append(T(X[k][0] + dx, X[k][1] + dy, nm, size=14, fill=S.INK2, anchor=an))
    if state == "prussia":
        o.append(ring(X["ber"], 17, S.DIF, "none", 2))
        o.append(T(X["ber"][0] + 24, X["ber"][1] + 14, "Prússia", size=fs, fam=S.SERIF, italic=True, fill=S.INK2))
    return sheet(W, H, {"paris": "Mapa: Paris, na França", "austria": "Mapa: a Áustria", "prussia": "Mapa: Berlim, na Prússia"}[state], o)


# ------------------------------------------------------------------ travel of the teachers
def viagem(ph):
    if ph:
        W, H, MH, fs, fs2 = 343, 566, 400, 12.5, 12
        M = Map(W, MH, -4.5, 21, 49.6, 61)
    else:
        W, H, MH, fs, fs2 = 600, 340, 340, 13, 12.5
        M = Map(W, MH, -6.5, 24, 49, 61)
    X = {k: M.xy(*v) for k, v in P.items()}
    o = [ground(M)]
    org = M.xy(9.0, 51.2)
    o.append(ring(org, 10 if not ph else 8, S.DIF, "none", 2))
    for k, bd in (("eng", -.2), ("din", .0), ("sue", .1)):
        o.append(link("viagem-" + k, "comparacao-historica", {"eng": "Inglaterra", "din": "Dinamarca", "sue": "Suécia"}[k],
                      arc(org, X[k], bd, S.DIF, 2.2, heads=(0, 1), trim=(11, 8)) + [pin(*X[k], S.DIF, r=4.8)]))
    if not ph:
        o.append(T(12, 22, "O PROFESSOR VAI ESTUDAR O DIREITO PRÓXIMO", size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
        o.append(T(X["eng"][0] - 40, X["eng"][1] - 22, "Inglaterra", size=fs, weight="600"))
        o.append(T(X["din"][0] + 14, X["din"][1] - 8, "Dinamarca", size=fs, weight="600"))
        o.append(T(X["sue"][0] + 14, X["sue"][1] + 4, "Suécia", size=fs, weight="600"))
        o.append(T(org[0] - 14, org[1] + 30, "universidades alemãs", size=fs, weight="600", anchor="end").replace('stroke-width="3.6"', 'stroke-width="6"'))
        o.append(sub(org[0] - 14, org[1] + 46, "estudo das fontes e permanência no país", fs2, "end").replace('stroke-width="3.6"', 'stroke-width="6"'))
        o.append(inset(W - 152, H - 116, 140, 104, (-6.5, 24, 49, 61), fs2))
    else:
        o.append(T(X["eng"][0] + 10, X["eng"][1] - 14, "Inglaterra", size=fs, weight="600"))
        o.append(T(X["din"][0] - 10, X["din"][1] - 12, "Dinamarca", size=fs, weight="600", anchor="end"))
        o.append(T(X["sue"][0] - 12, X["sue"][1] + 18, "Suécia", size=fs, weight="600", anchor="end"))
        o.append(T(org[0] + 14, org[1] + 26, "universidades alemãs", size=fs, weight="600"))
        o.append(sub(12, MH + 26, "O professor estuda as fontes e permanece no país.", fs2))
        o.append(inset(12, MH + 40, 140, 100, (-4.5, 21, 49.6, 61), fs2))
    return sheet(W, H, "Mapa: Savigny pede professores que estudem as fontes e residam na Inglaterra, na Dinamarca ou na Suécia", o)


def build(params):
    form = params.get("form", "hero")
    ph = bool(params.get("portrait"))
    if form == "loc":
        return loc(params.get("state", "paris")), []
    if form == "viagem":
        return viagem(ph), []
    return hero(ph), []
