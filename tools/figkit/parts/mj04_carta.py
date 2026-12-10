"""Aula 04 · hero: the lesson's four threads on a real Natural Earth map of the Atlantic.

Trento and Castile (Europe, right) and Lima, Paraguay and Buenos Aires (South America, left) share one sheet through a
piecewise-linear warp of longitude and latitude (the ocean is compressed, Europe is spread so that Trento and Castile can
be told apart). Four routes, each a clickable thread (data-thread) that the page script lights up with its chapter:
magisterio (Trento to Lima), padroado (Castela to Lima), missoes (Lima, doctrinas de Huarochiri, reduções do Paraguai),
conflito (Lima to Buenos Aires, 1655). Every place and date is named in the lesson text; no arrowheads, only relations.
"""
from . import svg as S
from .mj04_mapa import Map, T, pin, qd, _bez, ground

PLACES = dict(tre=(11.12, 46.07), cas=(-3.70, 40.42), lim=(-77.04, -12.05), par=(-58.0, -23.4), bue=(-58.38, -34.60))

DESK = dict(W=1000, H=440, fs=14, fs2=13, r=5,
            lonk=[(-95, 8), (-34, 430), (-12, 690), (21, 975)], latk=[(52, 20), (36, 132), (-40, 424)])
PHONE = dict(W=343, H=580, fs=12.5, fs2=12, r=4.6,
             lonk=[(-140, 8), (-94, 40), (-34, 196), (-12, 220), (21, 337)], latk=[(52, 26), (36, 150), (-5, 336), (-40, 556)])


def _thread(key, title, items):
    return [f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" role="button" aria-pressed="false" '
            f'aria-label="{S.esc(title)}">', *items, "</g>"]


def _route(d, tone, w, dash=None):
    kw = dict(fill="none", stroke=tone, stroke_width=w, class_="mj04-rhumb", stroke_linecap="round")
    if dash:
        kw["stroke_dasharray"] = dash
    return [S.path(d, **kw), S.path(d, fill="none", stroke="transparent", stroke_width=26)]


def build(params):
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, r = V["W"], V["H"], V["fs"], V["fs2"], V["r"]
    M = Map(W, H, V["lonk"], V["latk"], 1)
    P = {k: M.xy(*v) for k, v in PLACES.items()}
    tre, cas, lim, par, bue = (P[k] for k in ("tre", "cas", "lim", "par", "bue"))
    out = [ground(M, W, H)]
    if not ph:
        a = M.xy(-30, 8)
        out.append(T(a[0] + 20, a[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    else:
        a = M.xy(-46, 25)
        out.append(T(a[0], a[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.2em"))

    if not ph:
        d_mag, c_mag = qd(tre, lim, .20, (7, 7))
        d_pad, c_pad = qd(cas, lim, .085, (7, 7))
        d_mis, c_mis = qd(lim, par, -.10, (7, 7))
        d_con, c_con = qd(lim, bue, -.16, (7, 7))
        m = _bez(tre, c_mag, lim, .5)
        out += _thread("magisterio", "Magistério conciliar regional: Trento a Lima", _route(d_mag, S.DIF, 2.4) + [
            T(m[0] - 10, m[1] - 18, "Magistério conciliar regional · Mogrovejo", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle")])
        m = _bez(cas, c_pad, lim, .5)
        out += _thread("padroado", "Padroado Real e Conselho das Índias", _route(d_pad, S.DIF, 2.4) + [
            T(m[0] + 12, m[1] + 36, "Padroado · Conselho das Índias · Toledo", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle")])
        out += _thread("missoes", "Doctrinas, línguas gerais e reduções do Paraguai", _route(d_mis, S.DIF, 2.4, "6 5") + [
            T(lim[0] - 14, lim[1] + 24, "Doctrinas ·", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"),
            T(lim[0] - 14, lim[1] + 41, "Huarochirí", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"),
            pin(*par, S.DIF, r=r), T(par[0] + 12, par[1] + 4, "Paraguai · Reduções", size=fs, weight="600")])
        out += _thread("conflito", "Conflito jurisdicional no Sínodo de Buenos Aires", _route(d_con, S.CONC, 2.4) + [
            pin(*bue, S.CONC, r=r), T(bue[0] + 14, bue[1] + 4, "Buenos Aires · 1655", size=fs, weight="600"),
            T(bue[0] + 12, bue[1] + 21, "Sínodo · disputa", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC)])
        for p, tone in ((tre, S.DIF), (cas, S.DIF), (lim, S.DIF)):
            out.append(pin(*p, tone, r=r + .4))
        out.append(T(tre[0] + 6, tre[1] + 26, "Trento · 1545–63", size=fs, weight="600", anchor="middle"))
        out.append(T(cas[0] + 6, cas[1] - 14, "Castela · Índias", size=fs, weight="600", anchor="end"))
        out.append(T(lim[0] - 12, lim[1] + 4, "Lima · 1582–83", size=fs, weight="600", anchor="end"))
    else:
        d_mag, c_mag = qd(tre, lim, -.22, (7, 7))
        mg = (_bez(tre, c_mag, lim, .62)[0] + 20, _bez(tre, c_mag, lim, .62)[1])
        d_pad, c_pad = qd(cas, lim, -.10, (7, 7))
        d_mis, c_mis = qd(lim, par, -.12, (7, 7))
        d_con, c_con = qd(lim, bue, -.12, (7, 7))
        out += _thread("magisterio", "Magistério conciliar regional: Trento a Lima", _route(d_mag, S.DIF, 2.4) + [
            T(tre[0] + 8, tre[1] - 12, "Trento · 1545–63", size=fs, weight="600", anchor="end"),
            T(mg[0], mg[1] - 16, "Magistério", size=fs, fam=S.SERIF, italic=True, fill=S.DIF),
            T(mg[0], mg[1], "conciliar regional", size=fs, fam=S.SERIF, italic=True, fill=S.DIF),
            T(mg[0], mg[1] + 16, "Mogrovejo", size=fs, fam=S.SERIF, italic=True, fill=S.DIF)])
        out += _thread("padroado", "Padroado Real e Conselho das Índias", _route(d_pad, S.DIF, 2.4) + [
            T(cas[0] - 12, cas[1] + 4, "Castela · Índias", size=fs, weight="600", anchor="end"),
            T(cas[0] - 20, cas[1] + 20, "Padroado · Toledo", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end")])
        out += _thread("missoes", "Doctrinas, línguas gerais e reduções do Paraguai", _route(d_mis, S.DIF, 2.4, "6 5") + [
            pin(*par, S.DIF, r=r), T(par[0] + 12, par[1] + 4, "Paraguai", size=fs, weight="600"),
            T(par[0] + 12, par[1] + 20, "Reduções", size=fs, fam=S.SERIF, italic=True, fill=S.DIF)])
        out += _thread("conflito", "Conflito jurisdicional no Sínodo de Buenos Aires", _route(d_con, S.CONC, 2.4) + [
            pin(*bue, S.CONC, r=r), T(bue[0] + 14, bue[1] + 4, "Buenos Aires · 1655", size=fs, weight="600"),
            T(bue[0] + 12, bue[1] + 20, "Sínodo · disputa", size=fs, fam=S.SERIF, italic=True, fill=S.CONC)])
        for p, tone in ((tre, S.DIF), (cas, S.DIF), (lim, S.DIF)):
            out.append(pin(*p, tone, r=r + .4))
        out.append(T(lim[0] - 12, lim[1] - 6, "Lima", size=fs, weight="600", anchor="end"))
        out.append(T(lim[0] - 12, lim[1] + 10, "1582–83", size=fs, weight="600", anchor="end"))
        out.append(T(lim[0] - 12, lim[1] + 34, "Doctrinas ·", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"))
        out.append(T(lim[0] - 12, lim[1] + 50, "Huarochirí", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"))
    out.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    out.insert(0, "<desc>" + "\n".join(("Sistema", "Sínodo de 1655 · disputa", "Magistério · 1582", "Sínodo · 1655")) + "</desc>")
    return S.svg(W, H, "Mapa da prática jurídica na América colonial: Trento e Castela, Lima, Paraguai e Buenos Aires", out).replace('role="img"', 'role="group"'), []
