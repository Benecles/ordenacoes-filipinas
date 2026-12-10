"""Aula 02 · mapas da recepção (Natural Earth 1:50m via tools/figkit/geo, na maneira do atlas da Aula 01 e do piloto da Aula 05).

modes: hero (canais de recepção + sonda das Ordenações; desk | portrait), fases (1ª fase hispanizada e 2ª fase direta,
estados 1-3; desk | portrait), gouveia (percurso de Gouveia: Paris, Bordéus, Toulouse, Avignon, Lyon).
Every place, date and relation drawn here is stated in the lesson: canonical channel 1211; the universities of
Salamanca, Bolonha and Toulouse in exchange with Coimbra (1290, 1309); the Partidas from Alcalá de Henares (1348);
Coimbra and the Cortes de Elvas (1361). Elements new in a step carry mj02-draw / mj02-in (page CSS plays them).
"""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid, _geo, _dp, _area
from .mj02_portulano import thread_group, line, path

HERO_D = dict(W=1000, H=350,
              lonk=[(-14, 0), (-9.5, 250), (-6, 450), (-3, 540), (3, 700), (11.5, 950), (14, 1000)],
              latk=[(36, 340), (47, 10)])
HERO_P = dict(W=360, H=330,
              lonk=[(-13, 0), (-9.5, 90), (-6, 170), (-3, 230), (3, 322), (4.5, 360)],
              latk=[(36.5, 322), (44.5, 14)])
GEO = dict(W=1000, H=350, lonk=[(-14, 0), (-7, 330), (0, 620), (8, 900), (11, 1000)], latk=[(37, 340), (50, 10)])

STOPS = [("1º Direito pátrio", S.DIF), ("2º Romano · canônico", S.INK), ("3º Acúrsio · Bártolo", S.INK),
         ("4º Opinio communis", S.CONC), ("5º Rei", S.INK2)]

PL = dict(lisboa=(-9.14, 38.72), coimbra=(-8.43, 40.21), elvas=(-7.17, 38.88), alcala=(-3.37, 40.48),
          salamanca=(-5.66, 40.97), toulouse=(1.44, 43.6), bolonha=(11.34, 44.49),
          paris=(2.35, 48.86), bordeus=(-.58, 44.84), avinhao=(4.81, 43.95), lyon=(4.84, 45.76))


def _ring(M, only=None, tol=.6, amin=6):
    """Natural Earth rings projected without clamping; the nested svg in _wrapsvg clips them at the frame."""
    out = []
    for iso, rings in _geo().items():
        if only and iso not in only:
            continue
        for r in rings:
            lons = [p[0] for p in r]
            if min(lons) < -150 or max(lons) > 100:
                continue
            pts = [M.xy(lo, la) for lo, la in r]
            if not any(-20 <= x <= M.W + 20 and -20 <= y <= M.H + 20 for x, y in pts):
                continue
            h = len(pts) // 2
            pts = _dp(pts[:h + 1], tol)[:-1] + _dp(pts[h:], tol)
            if _area(pts) < amin:
                continue
            out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts[:-1]) + "Z")
    return "".join(out)


def _land(M, wash=None):
    d = _ring(M)
    out = ['<svg x="0" y="0" width="%d" height="%d" viewBox="0 0 %d %d" overflow="hidden">' % (M.W, M.H, M.W, M.H),
           S.path(d, fill="none", stroke=S.GRID, stroke_width=8, stroke_linejoin="round", opacity=.7),
           S.path(d, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round")]
    if wash:
        out.append(S.path(_ring(M, wash), fill=S.CONC, opacity=.14, stroke=S.CONC, stroke_width=.8,
                          stroke_linejoin="round"))
    out.append(S.path(_ring(M, ["PRT"], .5, 1), fill="none", stroke=S.INK, stroke_width=1.2, stroke_linejoin="round"))
    out.append("</svg>")
    return out


def _frame(M):
    return [S.rect(.5, .5, M.W - 1, M.H - 1, fill="none", stroke=S.INK2, stroke_width=.8)]


def _ext(k):
    k = sorted(k)
    (a, pa), (b, pb) = k[0], k[1]
    (c, pc), (d, pd) = k[-2], k[-1]
    return [(a - 40, pa - 40 * (pb - pa) / (b - a))] + k + [(d + 40, pd + 40 * (pd - pc) / (d - c))]


class Map2(Map):
    """Map whose knots extrapolate linearly (Map clamps), so land beyond the crop keeps its true shape."""
    def __init__(self, W, H, lonk, latk, ph):
        super().__init__(W, H, _ext(lonk), _ext(latk), ph)


def _pt(M, k):
    return M.xy(*PL[k])


def _flat(x):
    for i in x:
        if isinstance(i, (list, tuple)):
            yield from _flat(i)
        else:
            yield i


OLD_FASES = ("Caso", "Sistema", "2ª fase · textos diretos", "Coimbra · Salamanca", "D. Pedro e Cortes de Elvas",
             "Tribunal da Corte (letrados)", "Foros locais (costume)")


def _wrapsvg(M, body, title, extra_h=0, cls=""):
    out = f'<svg viewBox="0 0 {M.W} {M.H + extra_h}" role="group" aria-label="{S.esc(title)}"'
    out += f' class="{cls}">' if cls else ">"
    return out + "".join(_flat(body)) + "</svg>"


def _route(key, title, items, hit):
    return thread_group(key, title, list(_flat(items)), hit)


# ---------------------------------------------------------------- hero
def _hero(portrait):
    P = HERO_P if portrait else HERO_D
    M = Map2(P["W"], P["H"], P["lonk"], P["latk"], 3)
    fs = 13.5 if portrait else 12.5
    out = _land(M) + _frame(M)
    co, li, al, sa = (_pt(M, k) for k in ("coimbra", "lisboa", "alcala", "salamanca"))
    to, bo = _pt(M, "toulouse"), _pt(M, "bolonha")
    DIF, CONC = S.DIF, S.CONC

    if portrait:
        bo = (352, 36)
        src = (344, 70)
        out.append(pin(*co, S.INK, 4.4))
        out.append(pin(*li, S.INK, 4.6))
        out.append(T(co[0] - 10, co[1] + 4, "Coimbra", fs, anchor="end"))
        out.append(T(li[0] - 10, li[1] + 14, "Lisboa", fs, anchor="end"))
        # canonico, from outside the sheet
        out.append(_route("canonico", "Canal canônico (1211)", [
            *arc(src, co, .12, DIF, 2.2, heads=(0, 1), trim=(0, 8), cls="mj02-rhumb"),
            T(14, 24, "Canônico · 1211", fs, fill=DIF)], (140, 70, 220, 50)))
        out.append(_route("universidade", "Estudo universitário (1290 · 1309)", [
            *arc(bo, co, .1, DIF, 2.2, heads=(0, 1), trim=(4, 8), cls="mj02-rhumb"),
            *arc(to, co, .08, DIF, 2.2, heads=(0, 1), trim=(4, 8), cls="mj02-rhumb"),
            *arc(sa, co, .1, DIF, 2.2, heads=(0, 1), trim=(4, 8), cls="mj02-rhumb"),
            pin(*to, DIF, 4), pin(*sa, DIF, 4),
            T(to[0] + 14, to[1] - 9, "Toulouse", fs, fill=DIF, anchor="end"),
            T(sa[0] + 8, sa[1] + 4, "Salamanca", fs, fill=DIF),
            T(350, 22, "Bolonha →", fs, fill=DIF, anchor="end"),
            T(14, 43, "Universidade · 1309", fs, fill=DIF)], (130, 14, 230, 120)))
        out.append(_route("castela", "Via hispanizada · Siete Partidas (1348–1361)", [
            *arc(al, li, .12, CONC, 2.2, heads=(0, 1), trim=(5, 8), cls="mj02-rhumb"),
            pin(*al, CONC, 4),
            T(al[0] + 8, al[1] + 18, "Alcalá de Henares", fs, fill=CONC),
            T(344, 296, "Castela · 1361", fs, fill=CONC, anchor="end")], (120, 190, 240, 130)))
        out.append(T(14, 22, "Direito comum chega a Coimbra e Lisboa", 1, fill=S.PAPER, anchor="start") if False else "")
        sonda = _sonda(M.W, 14, 346, 40, li, portrait=True)
        return _wrapsvg(M, out + sonda, "Mapa da recepção em Portugal e a sonda das Ordenações", 250, "mj02-map")

    src = (968, 60)
    out.append(pin(*co, S.INK, 4.8))
    out.append(pin(*li, S.INK, 5))
    out.append(T(co[0] - 12, co[1] - 8, "Coimbra", fs + .5, anchor="end"))
    out.append(T(li[0] - 12, li[1] + 16, "Lisboa", fs + .5, anchor="end"))
    out.append(_route("canonico", "Canal canônico (1211)", [
        *arc(src, co, .16, DIF, 2.4, heads=(0, 1), trim=(0, 8), cls="mj02-rhumb"),
        T(src[0], src[1] - 26, "Direito canônico · 1211", fs, fill=DIF, anchor="end")], (480, 10, 500, 120)))
    out.append(_route("universidade", "Estudo universitário (1290 · 1309)", [
        *arc(bo, co, .12, DIF, 2.4, heads=(0, 1), trim=(5, 8), cls="mj02-rhumb"),
        *arc(to, co, .1, DIF, 2.4, heads=(0, 1), trim=(5, 8), cls="mj02-rhumb"),
        *arc(sa, co, .14, DIF, 2.4, heads=(0, 1), trim=(5, 8), cls="mj02-rhumb"),
        pin(*bo, DIF, 4.4), pin(*to, DIF, 4.4), pin(*sa, DIF, 4.4),
        T(bo[0] - 10, bo[1] - 10, "Bolonha", fs, fill=DIF, anchor="end"),
        T(to[0] + 6, to[1] + 20, "Toulouse", fs, fill=DIF),
        T(sa[0] - 10, sa[1] + 18, "Salamanca", fs, fill=DIF, anchor="end"),
        T(480, 40, "Universidade · 1290 · 1309", fs, fill=DIF)], (440, 40, 560, 170)))
    out.append(_route("castela", "Via hispanizada · Siete Partidas (1348–1361)", [
        *arc(al, li, -.1, CONC, 2.4, heads=(0, 1), trim=(5, 8), cls="mj02-rhumb"),
        pin(*al, CONC, 4.4),
        T(al[0] + 10, al[1] + 8, "Alcalá de Henares", fs, fill=CONC),
        T(al[0] + 10, al[1] + 24, "Castela · Partidas · 1348 · 1361", fs, fill=CONC)], (330, 190, 330, 100)))
    sonda = _sonda(M.W, 40, 52, 68, li, portrait=False)
    return _wrapsvg(M, out + sonda, "Mapa da recepção em Portugal e a sonda das Ordenações", 0, "mj02-map")


def _sonda(W, x, y0, step, li, portrait):
    """Lead line from Lisboa down the five degrees. desk: in the Atlantic at left; phone: below the map."""
    ys = [y0 + i * (step if not portrait else 40) for i in range(5)]
    if portrait:
        y0, ys = 356, [388 + i * 42 for i in range(5)]
        top = ys[0] - 22
        items = [line(*li, x + 12, top, S.MUTED, 1, stroke_dasharray="3 3"),
                 line(x + 12, ys[0], x + 12, ys[-1], S.DIF, 2.2, class_="mj02-rhumb"),
                 line(x + 12, ys[0], x + 12, ys[-1], "transparent", 26),
                 T(x, top + 2, "Sonda das Ordenações · 1446–1603", 13, S.SERIF, S.INK2, italic=True)]
        xx = x + 12
    else:
        xx = 90
        items = [line(*li, xx, ys[-1], S.MUTED, 1, stroke_dasharray="3 3"),
                 line(xx, ys[0], xx, ys[-1], S.DIF, 2.2, class_="mj02-rhumb"),
                 line(xx, ys[0], xx, ys[-1], "transparent", 24),
                 T(xx - 70, ys[0] - 14, "Sonda das Ordenações · 1446–1603", 12.5, S.SERIF, S.INK2, italic=True)]
    for yy, (t, tone) in zip(ys, STOPS):
        items.append(pin(xx, yy, tone, 4.5))
        items.append(T(xx + 12, yy + 4, t, 13 if portrait else 12.5, tone=None, fill=tone) if False else
                     T(xx + 12, yy + 4, t, 13 if portrait else 12.5, S.SERIF if "Opinio" in t else S.SANS, tone,
                       italic="Opinio" in t))
    hit = (x - 4, ys[0] - 30, 250, ys[-1] - ys[0] + 50) if portrait else (30, ys[0] - 30, 250, ys[-1] - ys[0] + 50)
    return thread_group("sonda", "Ordem subsidiária das Ordenações", list(_flat(items)), hit)


# ---------------------------------------------------------------- fases (3 states)
def _fases(state, portrait):
    P = dict(W=640, H=420, lonk=[(-11, 0), (-9.5, 70), (-6, 190), (-3, 270), (3, 420), (11.5, 610), (13, 640)],
             latk=[(36, 410), (44.7, 20)])
    if portrait:
        P = dict(W=360, H=380, lonk=[(-12, 0), (-9.5, 60), (-6, 150), (-3, 215), (3, 310), (4.5, 360)],
                 latk=[(36.5, 372), (44.5, 16)])
    M = Map2(P["W"], P["H"], P["lonk"], P["latk"], 3)
    fs = 13.5 if portrait else 13
    out = _land(M, wash=["ESP"]) + _frame(M)
    co, li, al, sa, el = (_pt(M, k) for k in ("coimbra", "lisboa", "alcala", "salamanca", "elvas"))
    to, bo = _pt(M, "toulouse"), _pt(M, "bolonha")
    DIF, CONC = S.DIF, S.CONC
    mid = (M.xy(-4.2, 40.3)[0], M.xy(-4.2, 40.3)[1])
    faded = .32 if state == 3 else None
    out.append(T(*M.xy(-4.0, 39.1), "Castela", fs + 1, S.SERIF, CONC, anchor="middle", italic=True))
    out.append(T(*M.xy(-8.0, 39.7), "Portugal", fs, fill=S.INK, anchor="end") if False else "")
    # state 1: the Castilian literature enters (works named in the lesson)
    g1 = [*arc(M.xy(-4.4, 39.7), M.xy(-8.2, 39.9), .12, CONC, 2.6, heads=(0, 1), trim=(0, 4),
               cls="mj02-draw", opacity=faded)]
    out += g1
    if state == 1:
        out.append(T(14, 24 if not portrait else 22, "1ª fase · versão hispanizada", fs, S.SERIF, CONC, italic=True))
        if portrait:
            for i, t in enumerate(("Jácome Ruiz", "Fuero Real", "Siete Partidas")):
                out.append(T(*M.xy(-5.6, 41.9 + 0), t, 1, fill=S.PAPER) if False else "")
            lx, ly = 346, 300
            for i, t in enumerate(("Jácome Ruiz", "Fuero Real", "Siete Partidas")):
                out.append(T(lx, ly + i * 18, t, fs, S.SERIF, CONC, anchor="end", italic=True))
        else:
            for i, t in enumerate(("Jácome Ruiz", "Fuero Real", "Siete Partidas")):
                out.append(T(300, 290 + i * 20, t, fs, S.SERIF, CONC, italic=True))
    if state >= 2:
        out.append(pin(*al, CONC, 4.6))
        out += arc(al, li, .1, CONC, 2.6, heads=(0, 1), trim=(5, 8), cls="mj02-draw mj02-d1", opacity=faded)
        if portrait:
            out.append(T(al[0] + 44, al[1] - 12, "Alcalá de Henares", fs, fill=CONC, anchor="middle"))
            out.append(T(al[0] + 44, al[1] + 22, "1348", fs, fill=CONC, anchor="middle"))
        else:
            out.append(T(al[0] + 10, al[1] + 6, "Alcalá de Henares · 1348", fs, fill=CONC))
        if state == 2:
            out.append(T(14, 24, "Partidas · direito subsidiário", fs, S.SERIF, CONC, italic=True))
    if state >= 3:
        out.append(T(14, 24, "2ª fase · textos romano-canônicos diretos", fs, S.SERIF, DIF, italic=True))
        for p, nm, ax, anc in ((bo, "Bolonha", (-10, -10), "end"), (to, "Toulouse", (-8, -10), "end"),
                               (sa, "Salamanca", (0, 19), "middle")):
            if portrait and nm == "Bolonha":
                p = (352, 36)
                out += arc(p, co, .1, DIF, 2.6, heads=(0, 1), trim=(0, 8), cls="mj02-draw mj02-d2")
                out.append(T(350, 22, "Bolonha →", fs, fill=DIF, anchor="end"))
                continue
            out += arc(p, co, .12, DIF, 2.6, heads=(0, 1), trim=(5, 8), cls="mj02-draw mj02-d2")
            out.append(pin(*p, DIF, 4.4))
            out.append(T(p[0] + ax[0], p[1] + ax[1], nm, fs, fill=DIF, anchor=anc))
        out.append(pin(*co, S.INK, 5))
        if portrait:
            out.append(T(14, co[1] + 4, "Coimbra", fs, anchor="start"))
            out.append(T(14, co[1] + 20, "1361", fs, anchor="start"))
        else:
            out.append(T(co[0] - 12, co[1] - 8, "Coimbra · 1361", fs, anchor="end"))
        out.append(pin(*el, S.INK, 5))
        out.append(T(el[0] + 10, el[1] + 18, "Cortes de Elvas · 1361", fs))
        out.append(T(14, 46, "juízes reais ↔ Partidas", 1, fill=S.PAPER) if False else "")
    if state < 3:
        out.append(pin(*co, S.INK, 4.4))
        out.append(T(co[0] - 10, co[1] - 8, "Coimbra", fs, anchor="end"))
    out.append(pin(*li, S.INK, 4.6))
    out.append(T(li[0] - 10, li[1] + 16, "Lisboa", fs, anchor="end"))
    return out, M


def _gouveia(portrait):
    if portrait:
        M = Map2(360, 440, [(-11, 0), (-7, 60), (0, 170), (5, 290), (7, 360)], [(37, 432), (49.8, 12)], 3)
    else:
        M = Map2(1000, 380, [(-11, 0), (-7, 160), (0, 450), (5, 800), (7, 1000)], [(37, 372), (49.8, 8)], 3)
    fs = 13.5 if portrait else 13
    out = _land(M) + _frame(M)
    li = _pt(M, "lisboa")
    pa, bx, tl, av, ly = (_pt(M, k) for k in ("paris", "bordeus", "toulouse", "avinhao", "lyon"))
    DIF, CONC = S.DIF, S.CONC
    # studied in Paris; taught in Bordéus, Toulouse, Avignon and Lyon
    out += arc(li, pa, .12, DIF, 2.6, heads=(0, 1), trim=(6, 8), cls="mj02-draw")
    out.append(T(*(_mid(li, pa, .12, .5)), "", 1) if False else "")
    for p in (bx, tl, av, ly):
        out += arc(pa, p, .1, CONC, 2.2, heads=(0, 1), trim=(6, 8), dash="5 4") if False else []
    out += arc(pa, bx, .1, CONC, 2.2, heads=(0, 1), trim=(6, 8))
    out += arc(bx, tl, .1, CONC, 2.2, heads=(0, 1), trim=(6, 8))
    out += arc(tl, av, .1, CONC, 2.2, heads=(0, 1), trim=(6, 8))
    out += arc(av, ly, .1, CONC, 2.2, heads=(0, 1), trim=(6, 8))
    for p, c in ((li, S.INK), (pa, DIF), (bx, CONC), (tl, CONC), (av, CONC), (ly, CONC)):
        out.append(pin(*p, c, 4.8))
    if portrait:
        out += [T(li[0] + 10, li[1] + 22, "Portugal · Lisboa", fs), T(pa[0] + 10, pa[1] + 4, "Paris", fs, fill=DIF),
                T(bx[0] - 10, bx[1] + 4, "Bordéus", fs, fill=CONC, anchor="end"),
                T(tl[0] - 10, tl[1] + 18, "Toulouse", fs, fill=CONC, anchor="end"),
                T(av[0] - 4, av[1] + 20, "Avignon", fs, fill=CONC, anchor="middle"),
                T(ly[0] + 10, ly[1] - 6, "Lyon", fs, fill=CONC),
                T(346, 372, "estudou em Paris", fs, S.SERIF, DIF, anchor="end", italic=True),
                T(346, 394, "ensinou em Bordéus,", fs, S.SERIF, CONC, anchor="end", italic=True),
                T(346, 412, "Toulouse, Avignon e Lyon", fs, S.SERIF, CONC, anchor="end", italic=True)]
    else:
        out += [T(li[0] + 14, li[1] + 24, "Portugal · Lisboa", fs), T(pa[0] + 10, pa[1] - 8, "Paris · estudou", fs, fill=DIF),
                T(bx[0] - 10, bx[1] + 4, "Bordéus", fs, fill=CONC, anchor="end"),
                T(tl[0] - 10, tl[1] + 18, "Toulouse", fs, fill=CONC, anchor="end"),
                T(av[0] + 10, av[1] + 16, "Avignon", fs, fill=CONC),
                T(ly[0] + 10, ly[1] - 8, "Lyon · ensinou", fs, fill=CONC)]
    return _wrapsvg(M, out, "Percurso de Gouveia: Paris, Bordéus, Toulouse, Avignon e Lyon", 0, "mj02-map")


def build(params):
    mode = params.get("mode", "hero")
    portrait = bool(params.get("portrait"))
    if mode == "hero":
        return _hero(portrait), []
    if mode == "fases":
        out, M = _fases(int(params.get("state", 1)), portrait)
        svg = _wrapsvg(M, out, "Mapa das duas fases da recepção do direito comum", 0, "mj02-map")
        if int(params.get("state", 1)) == 1 and not portrait:
            desc = "".join(f"<desc>{S.esc(t)}</desc>" for t in OLD_FASES)
            svg = svg.replace(">", ">" + desc, 1)
        return svg, []
    if mode == "gouveia":
        return _gouveia(portrait), []
    raise ValueError(mode)
