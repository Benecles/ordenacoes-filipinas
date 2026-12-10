"""Aula 04 · da crise das doctrinas às reduções, as a stepped map (Tineo 1990; Flores 2017).

One map, four states (the page pins it and steps it with the scroll). The main sheet is the Atlantic of the lesson (Castela
at the top right, Lima and Paraguai at the left) with a lens on Lima and Huarochiri; a year strip underneath marks the
dates the text gives. Everything drawn is stated in the lesson: 1 the Instrucciones of 28/12/1568 reach Toledo (Castela to
Lima, Toledo in Peru 1569-81); 2 the eight doctrinas in Huarochiri and Santiago del Cercado; 3 Toledo reports to Felipe II,
Ovando censures before the Conselho das Indias (1573), Acosta at the Congregação of 1576; 4 after the III Concílio de Lima
(1582-83) the doctrinas of Peru are the base for the reductions of Paraguay.
New elements carry mj04-draw (stroke draws) or mj04-in (fades); the page CSS plays them when the panel becomes active.
"""
from . import svg as S
from .mj04_mapa import Map, T, pin, arc, _mid

PLACES = dict(cas=(-3.70, 40.42), lim=(-77.04, -12.05), huar=(-76.20, -11.95), par=(-58.0, -23.4))

DESK = dict(W=700, H=520, mapH=396, fs=14, fs2=13, r=5, lens=(330, 214, 360, 176), lens_ll=(-77.65, -75.35, -11.45, -12.62),
            lonk=[(-140, 4), (-95, 14), (-34, 300), (-12, 470), (21, 690)], latk=[(52, 16), (36, 100), (-40, 390)],
            strip=(36, 664, 440), xs=1567.5, xe=1584.5, lens_always=True)
PHONE = dict(W=343, H=500, mapH=410, fs=12.5, fs2=12, r=4.6, lens=(8, 0, 327, 140), lens_ll=(-77.65, -75.35, -11.5, -12.55),
             lonk=[(-140, 8), (-94, 40), (-34, 196), (-12, 220), (21, 337)], latk=[(52, 26), (36, 140), (-5, 290), (-40, 400)],
             strip=(22, 321, 0), xs=1567.5, xe=1584.5, lens_always=False)

ARIA = {
    1: "Mapa: as Instrucciones de 28 de dezembro de 1568 vão de Castela a Lima, onde Toledo governa de 1569 a 1581",
    2: "Mapa: oito doctrinas jesuíticas em Huarochirí e Santiago del Cercado, perto de Lima",
    3: "Mapa: Toledo relata a Felipe II; Ovando censura em 1573 perante o Conselho das Índias; Acosta na Congregação de Lima em 1576",
    4: "Mapa: depois do III Concílio de Lima (1582-83), as doctrinas peruanas são a base das reduções do Paraguai",
}
# Text alternative of the stepped timeline this map replaces (same wording as the earlier timeline figure; read by screen readers).
DESC = {
    1: ["28/12/1568 · Instrucciones", "Felipe II ao vice-rei Toledo", "Loayza · bispo 1541 · metropolitano 1545",
        "Instrução (1545): pregação como título", "Concílios de 1551 e 1567 · Junta"],
    2: ["Toledo · Huarochirí", "8 doctrinas ofertadas", "Constituições vedam", "4 condições de Borja:", "1. probatæ virtutis",
        "2. perto da residência", "3. sem tempo fixo", "4. sem estipêndio"],
    3: ["1573 · Juan de Ovando", "crítica à recusa de", "pároco (Plaza → Mercuriano)", "1576 · 1ª Congregação em Lima",
        "José de Acosta vira a diretriz", "superação das missões volantes"],
    4: ["III Concílio de Lima · 1582–1583", "Catecismos em quechua e aimará", "Francisco Falcón: defesa dos naturais",
        "Acosta influi na redação das Atas", "União das Coroas (1580–1640):", "gramáticas na América e no Japão"],
}
EVENTS = [(1568, "1568", "Instrucciones", 1), (1573, "1573", "Ovando", 3), (1576, "1576", "Acosta", 3), (1582.5, "1582–83", "III Concílio", 4)]


def _lens(V, state, M, lp):
    x, y, w, h = V["lens"]
    lon0, lon1, lat0, lat1 = V["lens_ll"]
    L = Map(w, h, [(lon0, 0), (lon1, w)], [(lat0, 0), (lat1, h)], 1)
    lim, hua = L.xy(*PLACES["lim"]), L.xy(*PLACES["huar"])
    fs, fs2, r = V["fs"], V["fs2"], V["r"]
    land = L.land(tol=.4, amin=4)
    o = [S.rect(0, 0, w, h, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=8, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round")]
    a = {1: S.INK2, 2: S.DIF, 3: S.DIF, 4: S.DIF}[state]
    if state >= 2:
        o.append(pin(*hua, S.CONC if state == 3 else S.DIF, r=r + .6, ghost=False))
    o.append(pin(*lim, S.INK if state == 1 else S.DIF, r=r + .6))
    if state == 1:
        o.append(T(lim[0] + 12, lim[1] + 5, "Lima", size=fs, weight="600"))
    else:
        o.append(T(lim[0] + 12, lim[1] - 6, "Lima", size=fs, weight="600"))
        o.append(T(lim[0] + 12, lim[1] + 12, "Santiago del Cercado", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
        o.append(T(hua[0] + 12, hua[1] + 4, "Huarochirí", size=fs, weight="600"))
        if state == 2:
            o.append(T(hua[0] + 12, hua[1] + 21, "8 doctrinas", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, class_="mj04-in"))
        if state == 3:
            o.append(T(hua[0] + 12, hua[1] + 21, "sobrecarga", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, class_="mj04-in"))
    o.append(T(10, h - 10, "Lima e Huarochirí (detalhe)", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
    inner = "".join(o)
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
            + S.rect(x, y, w, h, fill="none", stroke=S.INK, stroke_width=1.6))


def _strip(V, state, y0):
    x0, x1, _ = V["strip"]
    xs, xe = V["xs"], V["xe"]
    X = lambda yr: x0 + (yr - xs) / (xe - xs) * (x1 - x0)
    fs, fs2 = V["fs"], V["fs2"]
    o = []
    # Toledo's term in Peru (1569-81), a band above the axis
    bx0, bx1 = X(1569), X(1581)
    on = state in (1, 2, 3)
    o.append(S.rect(bx0, y0 - 34, bx1 - bx0, 24, fill="var(--dif-wash)" if on else S.PAPER2, stroke=S.DIF if on else S.INK2, stroke_width=1.2))
    o.append(T((bx0 + bx1) / 2, y0 - 17, "Toledo no Peru · 1569–81", size=fs2, fam=S.SERIF, italic=True, anchor="middle", fill=S.INK))
    o.append(S.line(x0 - 8, y0, x1 + 8, y0, stroke=S.INK2, stroke_width=1.4))
    for yr, lab, cap, st in EVENTS:
        x = X(yr)
        act = state == st or (st == 3 and state == 3)
        past = state >= st
        o.append(S.circle(x, y0, V["r"] + .6, fill=S.DIF if act else S.PAPER, stroke=S.DIF if past else S.INK2, stroke_width=1.8))
        anc = "start" if x < x0 + 30 else "middle"
        tx = max(x, 8) if anc == "start" else x
        o.append(T(tx, y0 + 20, lab, size=fs2, fam=S.MONO, anchor=anc, fill=S.INK if past else S.MUTED))
        dy = 54 if (yr == 1573 and V["W"] < 400) else 37
        o.append(T(tx, y0 + dy, cap, size=fs2, fam=S.SERIF, italic=True, anchor=anc, fill=S.INK if past else S.MUTED))
    return "".join(o)


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, mapH, fs, fs2, r = V["W"], V["H"], V["mapH"], V["fs"], V["fs2"], V["r"]
    show_lens = V["lens_always"] or state == 2
    if ph:
        lx, ly, lw, lh = V["lens"]
        if show_lens:
            H = mapH + 12 + lh + 112
            V = dict(V, lens=(lx, mapH + 12, lw, lh))
            sy = mapH + 12 + lh + 36
        else:
            H = mapH + 112
            sy = mapH + 36
    else:
        sy = V["strip"][2]
    M = Map(W, mapH, V["lonk"], V["latk"], 1)
    P = {k: M.xy(*v) for k, v in PLACES.items()}
    cas, lim, par = P["cas"], P["lim"], P["par"]
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land()
    out.append(f'<svg x="0" y="0" width="{W}" height="{mapH}" viewBox="0 0 {W} {mapH}">'
               + S.rect(0, 0, W, mapH, fill=S.PAPER)
               + S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7)
               + S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round") + "</svg>")
    at = M.xy(-42, 47) if not ph else M.xy(-20, 4)
    out.append(T(at[0] + (0 if ph else (-24 if state == 3 else 20)), at[1] + (24 if state == 3 and not ph else 0), "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em" if not ph else "0.15em"))
    tone = S.DIF
    # --- routes of the state
    if state == 1:
        out += arc(cas, lim, .10, tone, 2.6, heads=(0, 1), trim=(8, 9), cls="mj04-draw", hcls="mj04-in mj04-d3", hs=7)
    if state == 3:
        out += arc(lim, cas, -.10, tone, 2.6, heads=(0, 1), trim=(9, 8), cls="mj04-draw", hcls="mj04-in mj04-d3", hs=7)
    if state == 4:
        out += arc(lim, par, -.12, tone, 2.6, dash="6 5", heads=(0, 1), trim=(9, 9), hs=7, hcls="mj04-in mj04-d3")
    # --- pins and labels (main map)
    out.append(pin(*cas, S.INK if state in (2, 4) else tone, r=r + .4))
    out.append(pin(*lim, tone if state != 2 else S.INK, r=r + .6))
    if state == 4:
        out.append(pin(*par, tone, r=r))
    # Castela
    cx = cas[0] + (12 if not ph else -12)
    anc = None if not ph else "end"
    if True:
        out.append(T(cx, cas[1] + 4, "Castela", size=fs, weight="600", anchor=anc))
    if state == 1:
        out.append(T(cx, cas[1] + 21, "Rei · Junta", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor=anc))
        mp = _mid(cas, lim, .10, .5)
        out.append(T(mp[0] + (6 if not ph else 4), mp[1] - 18 if not ph else mp[1] - 20, "Instrucciones", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle", class_="mj04-in mj04-d2"))
        out.append(T(mp[0] + (6 if not ph else 4), mp[1] + (2 if not ph else -4), "28/12/1568", size=fs, fam=S.SERIF, italic=True, fill=S.INK2, anchor="middle", class_="mj04-in mj04-d2"))
    if state == 3 and ph:
        # compact stack in the free sea west of the coast; full wording lives in <desc>
        for i, (t_, c_) in enumerate((("Ovando · 1573", S.CONC), ("Conselho das", S.CONC), ("Índias", S.CONC), ("Felipe II", S.INK2))):
            out.append(T(142, 74 + 16 * i, t_, size=fs2, fam=S.SERIF, italic=True, fill=c_, anchor="start", class_="mj04-in mj04-d3"))
        out.append("<desc>Ovando · 1573 · censura; Conselho das Índias; Felipe II</desc>")
    elif state == 3:
        # the stack sits in the open Atlantic above the arc, tied to the Castela dot by a leader; label stays on the right
        rx = cas[0] - 60
        for i, (t_, c_) in enumerate((("Ovando · 1573 · censura", S.CONC), ("Conselho das Índias", S.CONC), ("Felipe II", S.INK2))):
            out.append(T(rx, cas[1] - 43 + 16 * i, t_, size=fs2 + 1, fam=S.SERIF, italic=True, fill=c_, anchor="end", class_="mj04-in mj04-d3"))
        out.append(S.line(rx + 4, cas[1] - 15, cas[0] - 8, cas[1] - 6, stroke=S.INK2, stroke_width=1))
        mp = _mid(lim, cas, -.10, .5)
        out.append(T(mp[0] + 4, mp[1] + (28 if not ph else 30), "Toledo relata", size=fs, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle", class_="mj04-in mj04-d2"))
    # Lima
    if not ph:
        lxl, anc2 = 12, "start"
        ly0 = lim[1] + 26
    else:
        lxl, anc2 = lim[0] + 10, "start"
        ly0 = lim[1] + 22 if state != 4 else lim[1] - 68
    out.append(T(lxl if not ph else lxl, ly0, "Lima", size=fs, weight="600", anchor=anc2))
    sub = {1: ["Toledo · 1569–81"], 2: ["Toledo · 8 doctrinas"], 3: ["Acosta · 1576", "Congregação"], 4: ["III Concílio", "1582–83"]}[state]
    for i, s in enumerate(sub):
        out.append(T(lxl, ly0 + 16 * (i + 1), s, size=fs2, fam=S.SERIF, italic=True, fill=S.DIF if state in (3, 4) else S.INK2, anchor=anc2))
    if state == 4:
        out.append(T(par[0], par[1] + 20, "Paraguai", size=fs, weight="600", anchor="middle"))
        out.append(T(par[0], par[1] + 37, "reduções", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle"))
        mp = _mid(lim, par, -.12, .5)
        out.append(T(mp[0] + (62 if not ph else 30), mp[1] - 26, "base: doctrinas", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle", class_="mj04-in mj04-d3"))
    # Lima area box + leader to the lens
    if show_lens:
        lx, ly, lw, lh = V["lens"]
        lon0, lon1, lat0, lat1 = V["lens_ll"]
        (ax, ay), (bx, by) = M.xy(lon0, lat0), M.xy(lon1, lat1)
        out.append(S.rect(min(ax, bx), min(ay, by), abs(bx - ax), abs(by - ay), fill="none", stroke=S.INK, stroke_width=1.2))
        if not ph:
            out.append(S.path(f"M{bx:.1f} {by:.1f}L{lx} {ly}", fill="none", stroke=S.INK2, stroke_width=.9, stroke_dasharray="2 3"))
        else:
            out.append(S.path(f"M{ax:.1f} {by:.1f}L{lx} {ly}M{bx:.1f} {by:.1f}L{lx + lw} {ly}", fill="none", stroke=S.INK2, stroke_width=.9, stroke_dasharray="2 3"))
        out.append(_lens(V, state, M, None))
    out.append(_strip(V, state, sy))
    out.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    out.insert(0, "<desc>" + "\n".join(S.esc(t) for t in DESC[state]) + "</desc>")
    return S.svg(W, H, ARIA[state], out), []
