"""Aula 03 · mapa do caso como crença (Tau Anzoátegui; legenda do herói).

Real Natural Earth coasts (geo/ne50_atlantic.json) in the house atlas manner, borrowing the warp and drawing helpers of
mj05_circuito (read-only): Europe is one marked area opened into a lens, the Atlantic crossing runs to Nova Espanha, Lima
and Cuzco. Four threads (data-thread) keep the hero interaction of the lesson: tradicao, teologia, barroco, indias.
Every place named here is named in the lesson text; routes follow the hero caption "De Roma e Bolonha a Salamanca,
Castela e as Índias" and the lesson's own passages on probabilism "na Espanha e nas Índias".
"""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid

DESK = dict(
    W=640, H=372, fs=13, fs2=12.5, ph=3.4, r=4.4, mapH=372,
    lonk=[(-250, 16), (-125, 100), (-35, 330), (19, 622)], latk=[(57, 0), (-38, 372)],
    inset=(330, 152, 298, 208, -11, 15.5, 45.8, 37.6), ifs=13, ifs2=12.5, ir=4.6,
)
PHONE = dict(
    W=343, H=560, fs=13, fs2=12.5, ph=1.9, r=3.8, mapH=306,
    lonk=[(-250, 8), (-125, 38), (-35, 186), (19, 322)], latk=[(57, 0), (-38, 300)],
    inset=(8, 330, 327, 222, -11, 15.5, 45.8, 37.0), ifs=13, ifs2=12.5, ir=4.6,
)
PL = dict(rom=(12.50, 41.90), bol=(11.34, 44.49), sal=(-5.66, 40.97), cas=(-3.7, 40.4),
          mex=(-99.13, 19.43), lim=(-77.04, -12.05), cuz=(-71.97, -13.52))


def group(key, title, items, first=True):
    a = (f'tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}"' if first
         else 'aria-hidden="true"')
    return [f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" {a}>', *items, "</g>"]


def hit(a, b, bend):
    return arc(a, b, bend, "transparent", 24, heads=(0, 0), trim=(0, 0))


def build(params):
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, r = V["W"], V["H"], V["fs"], V["fs2"], V["r"]
    M = Map(W, V["mapH"], V["lonk"], V["latk"], V["ph"])
    P = {k: M.xy(*v) for k, v in PL.items()}
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land()
    g = [S.rect(0, 0, W, V["mapH"], fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    out.append(f'<svg x="0" y="0" width="{W}" height="{V["mapH"]}" viewBox="0 0 {W} {V["mapH"]}">' + "".join(g) + "</svg>")
    atl = M.xy(-60, 41) if not ph else M.xy(-2, -18)
    out.append(T(atl[0], atl[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    # ---- Europe area and lens
    ix, iy, iw, ih, lon0, lon1, lat0, lat1 = V["inset"]
    (ax, ay), (bx, by) = M.xy(lon0, lat0), M.xy(lon1, lat1)
    out.append(S.rect(ax, ay, bx - ax, by - ay, fill="none", stroke=S.INK, stroke_width=1.2))
    tl, tr = (ix, ix + iw) if not ph else (min(max(ax, ix), ix + iw), min(max(bx, ix), ix + iw))
    out.append(S.path(f"M{ax:.1f} {by:.1f}L{tl:.1f} {iy}M{bx:.1f} {by:.1f}L{tr:.1f} {iy}", fill="none", stroke=S.INK2,
                      stroke_width=.9, stroke_dasharray="2 3"))
    out.append(T(ax, ay - 7, "Europa", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))

    # ---- Lens: Roma, Bolonha, Salamanca, Castela (thread tradicao)
    I = Map(iw, ih, [(lon0, 0), (lon1, iw)], [(lat1, ih), (lat0, 0)], 1)
    ip = {k: I.xy(*PL[k]) for k in ("rom", "bol", "sal", "cas")}
    ifs, ifs2, ir = V["ifs"], V["ifs2"], V["ir"]
    il = I.land(tol=.5, amin=6)
    o = [S.rect(0, 0, iw, ih, fill=S.PAPER),
         S.path(il, fill="none", stroke=S.GRID, stroke_width=9, stroke_linejoin="round", opacity=.7),
         S.path(il, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round")]
    rom, bol, sal, cas = ip["rom"], ip["bol"], ip["sal"], ip["cas"]
    tr_ = arc(rom, bol, 0, S.DIF, 2.2, heads=(0, 0), trim=(5, 5), cls="mj03-rhumb")
    tr_ += arc(bol, sal, .1, S.DIF, 2.2, heads=(0, 0), trim=(5, 5), cls="mj03-rhumb")
    tr_ += arc(sal, cas, 0, S.DIF, 2.2, heads=(0, 0), trim=(5, 5), cls="mj03-rhumb")
    ht = hit(rom, bol, 0) + hit(bol, sal, .1) + hit(sal, cas, 0)
    o += group("tradicao", "Tradição romano-medieval", tr_ + ht + [
        T(10, 24, ("Tradição romana" if ph else "Tradição romano-medieval"), size=ifs2, fam=S.SERIF, italic=True, fill=S.DIF)])
    for k in ("rom", "bol", "sal", "cas"):
        o.append(pin(*ip[k], S.INK, r=ir))
    o.append(T(rom[0] + 4, rom[1] + 22, "Roma · Celso", size=ifs, weight="600", anchor="end"))
    o.append(T(bol[0] - 10, bol[1] - 4, "Bolonha", size=ifs, weight="600", anchor="end"))
    o.append(T(sal[0] - 40, sal[1] - 14, "Salamanca · 1583", size=ifs, weight="600"))
    o.append(T(cas[0] + 12, cas[1] + 6, "Castela · Bermúdez", size=ifs, weight="600"))
    o.append(T(iw - 14, ih - 12, "Sistema", size=ifs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"))
    o.append(T(10, ih - 10, "Europa (detalhe)", size=ifs2, fam=S.SERIF, italic=True, fill=S.INK2))
    out.append(f'<svg x="{ix}" y="{iy}" width="{iw}" height="{ih}" viewBox="0 0 {iw} {ih}">' + "".join(o) + "</svg>"
               + S.rect(ix, iy, iw, ih, fill="none", stroke=S.INK, stroke_width=1.6))

    # ---- Atlantic crossing (threads teologia, barroco, indias)
    eu = (ax, P["sal"][1])
    mex, lim, cuz = P["mex"], P["lim"], P["cuz"]
    t1 = arc(eu, mex, -.18, S.DIF, 2.4, heads=(0, 1), trim=(0, 8), cls="mj03-rhumb")
    out += group("teologia", "Providência e casos morais", t1 + hit(eu, mex, -.18))
    t2 = arc(eu, lim, .2, S.CONC, 2.4, heads=(0, 1), trim=(0, 8), cls="mj03-rhumb")
    out += group("barroco", "Barroco, ocasião e variedade", t2 + hit(eu, lim, .2))
    t3 = arc(lim, cuz, 0, S.CONC, 2.0, dash="4 3", heads=(0, 0), trim=(5, 5), cls="mj03-rhumb")
    out += group("indias", "Experiência e particularismo", t3 + hit(lim, cuz, 0))
    for p in (mex, lim, cuz):
        out.append(pin(*p, S.INK, r=r))
    mm = _mid(eu, mex, -.18, .5)
    ml = _mid(eu, lim, .2, .5)
    def two(x, y, a_, b_, anchor, bold=False):
        return [T(x, y, a_, size=fs2, fam=S.SERIF, italic=True, fill=b_, anchor=anchor)]
    out.append(T(mex[0] + (10 if ph else -10), mex[1] + (22 if ph else -10), "Nova Espanha", size=fs, weight="600", anchor=None if ph else "end"))
    out.append(T(mm[0] + (-6 if not ph else -6), mm[1] - 14, ("Providência e moral" if ph else "Providência e casos morais"), size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle" if not ph else "start"))
    out.append(T(lim[0] - 10, lim[1] + 4, "Lima · Cuzco" if ph else "Lima · Cuzco · Solórzano", size=fs, weight="600", anchor="end"))
    out.append(T(lim[0] - 10, lim[1] + 19, "Solórzano · 1582" if ph else "1582", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
    bx, ba = (ml[0] + 22, "start") if ph else (ml[0] - 12, "end")
    out.append(T(bx, ml[1] + 34, "Barroco · ocasião", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor=ba))
    out.append(T(bx, ml[1] + 52, "e variedade", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor=ba))
    if ph:
        out.append(T(cuz[0] + 30, cuz[1] + 40, "Particularismo", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="end"))
    else:
        out.append(T(cuz[0] + 30, cuz[1] + 40, "Experiência e", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="end"))
        out.append(T(cuz[0] + 30, cuz[1] + 58, "particularismo", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="end"))
    out.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, "Mapa do caso: de Roma e Bolonha a Salamanca e Castela, e de lá às Índias (Nova Espanha, Lima e Cuzco)",
                 out).replace('role="img"', 'role="group"'), []
