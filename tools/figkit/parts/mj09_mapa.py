"""Aula 09 · o mapa de onde o texto situa a ideia de sistema (Tau 2025b, PDF pp. 3-6).

Four states, one sheet (Natural Earth 1:50m through the mj05 Map class, same stylised warp as Aula 05):
 1 ponto de partida: Castela (Partidas, séc. XIII) e as Índias (direito indiano), sem seta (o texto só os soma);
 2 mão dupla: debates sobre a América -> direito natural moderno; modelo universitário castelhano -> Europa;
 3 o destaque unilateral: França, Alemanha, Inglaterra realçadas; Castela com características próprias; as
   influências desses países continuam a ser consideradas (tracejado);
 4 Cappellini: estudos concentrados na Alemanha desde a 2a metade do séc. XVIII.
States 1-2 use the Atlantic sheet, states 3-4 the European sheet. Every place is named in the lesson text; Beccaria and
others are not drawn because the lesson places them nowhere. Elements new in a state carry mj05-draw / mj05-in, which the
page CSS animates when the panel becomes active.

Params: state (1-4), portrait (bool) stacks the notes under the map.
"""
from . import svg as S
from .mj05_circuito import Map, T, arc, pin

HISP = ("MEX", "GTM", "SLV", "HND", "NIC", "CRI", "PAN", "CUB", "DOM", "VEN", "COL", "ECU", "PER", "BOL", "CHL",
        "ARG", "PRY", "URY")

ATL = {
    False: dict(W=640, H=372, mapH=372, lonk=[(-105, 24), (-35, 290), (30, 616)], latk=[(60, 0), (45, 130), (-14, 372)], fs=15, fs2=14.5, ph=1),
    True: dict(W=343, H=494, mapH=300, lonk=[(-100, 8), (-35, 175), (12, 318)], latk=[(56, 0), (-8, 300)], fs=12.5, fs2=12.5, ph=1),
}
EUR = {
    False: dict(W=640, H=372, mapH=372, lonk=[(-13, 0), (31, 640)], latk=[(60, 0), (34, 372)], fs=14.5, fs2=14, ph=1),
    True: dict(W=343, H=494, mapH=300, lonk=[(-11, 0), (26, 343)], latk=[(58.5, 0), (36, 300)], fs=12.5, fs2=12.5, ph=1),
}
PL = dict(cas=(-4.0, 40.5), ind=(-72.0, 3.0), eur=(9.0, 48.5), fra=(2.4, 47.0), ale=(10.5, 51.2), ing=(-1.5, 52.6))
TITLE = {1: "1 · PONTO DE PARTIDA", 2: "2 · MÃO DUPLA", 3: "3 · DESTAQUE UNILATERAL", 4: "4 · ONDE SE ESTUDOU O SISTEMA"}
ARIA = {
    1: "Mapa: Castela, com as Partidas do século XIII, e as Índias, onde o direito indiano acrescentava problemas e ritmos próprios",
    2: "Mapa: os debates sobre a América estimulam o direito natural moderno e o modelo universitário castelhano projeta-se na Europa",
    3: "Mapa: França, Alemanha e Inglaterra em destaque; Castela, com teologia e moral casuística próprias, fica encoberta",
    4: "Mapa: os estudos de Cappellini concentrados na Alemanha desde a segunda metade do século XVIII",
}


def _ground(M, V, hl=(), wash="var(--dif-wash)", edge=None, only_extra=None):
    W, mh = V["W"], V["mapH"]
    land = M.land(tol=.5 if mh == 372 else .6, amin=6)
    g = [S.rect(0, 0, W, mh, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    for iso_set, tone, w in hl:
        g.append(S.path(M.land(only=iso_set, tol=.4, amin=4), fill=w, stroke=tone, stroke_width=1.2, stroke_linejoin="round",
                        class_="mj05-in"))
    return f'<svg x="0" y="0" width="{W}" height="{mh}" viewBox="0 0 {W} {mh}">' + "".join(g) + "</svg>"


def _notes(out, V, rows, y0):
    """Phone: notes stacked under the map. rows = (tone, bold line, [serif lines])."""
    y = y0
    for tone, head, lines in rows:
        out.append(S.rect(12, y - 10, 9, 9, fill=tone))
        out.append(S.text(30, y, head, size=12.5, family=S.SANS, weight=600))
        for ln in lines:
            y += 16
            out.append(S.text(30, y, ln, size=12, family=S.SERIF, fill=S.INK2, font_style="italic"))
        y += 26
    return y


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = (ATL if state <= 2 else EUR)[ph]
    M = Map(V["W"], V["mapH"], V["lonk"], V["latk"], V["ph"])
    W, H, fs, fs2 = V["W"], V["H"], V["fs"], V["fs2"]
    P = {k: M.xy(*v) for k, v in PL.items()}
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    hl = []
    if state == 1:
        hl = [(HISP, S.DIF, "var(--dif-wash)")]
    elif state == 3:
        hl = [(("FRA", "DEU", "GBR"), S.CONC, "var(--conc-wash)")]
    elif state == 4:
        hl = [(("DEU",), S.CONC, "var(--conc-wash)")]
    out.append(_ground(M, V, hl))
    out.append(T(12, 20, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    cas = P["cas"]
    notes = []

    if state == 1:
        out.append(pin(*cas, S.INK, r=4.8))
        if not ph:
            out.append(T(cas[0] - 12, cas[1] - 4, "Castela", size=fs, weight="600", anchor="end"))
            out.append(T(cas[0] - 12, cas[1] + 12, "Partidas, séc. XIII", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
            ix, iy = M.xy(-45, 21)
            out.append(T(ix, iy - 16, "Índias", size=fs, weight="600", anchor="middle"))
            out.append(T(ix, iy, "direito indiano", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="middle"))
            out.append(T(ix, iy + 16, "problemas e ritmos próprios", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="middle"))
        else:
            out.append(T(cas[0] - 10, cas[1] - 6, "Castela", size=fs, weight="600", anchor="end"))
            ix, iy = M.xy(-46, 17)   # open Atlantic, off the blue shading
            out.append(T(ix, iy, "Índias", size=fs, weight="600", anchor="middle"))
            notes = [(S.INK, "Castela", ["as Partidas, compilação do século XIII, atribuída a", "Afonso X; teologia renovada e moral das circunstâncias"]),
                     (S.DIF, "Índias", ["o direito indiano, hispano-colonial,", "acrescentava problemas e ritmos próprios"])]
    elif state == 2:
        ind, eur = P["ind"], ((326, 36) if ph else P["eur"])
        hs = 5 if ph else 6.5
        out += arc(ind, cas, -.22, S.DIF, 2.2, heads=(0, 1), trim=(6, 13 if ph else 9), cls="mj05-draw", hcls="mj05-in mj05-d3", hs=hs)
        out += arc(cas, eur, .2 if ph else .3, S.CONC, 2.2, heads=(0, 1), trim=(9, 3 if ph else 7), cls="mj05-draw mj05-d1", hcls="mj05-in mj05-d3", hs=hs)
        out.append(pin(*ind, S.DIF, r=4.6))
        out.append(pin(*cas, S.INK, r=4.8))
        if not ph:
            out.append(pin(*eur, S.CONC, r=4.4))
        if not ph:
            out.append(T(ind[0] - 10, ind[1] + 22, "América", size=fs, weight="600", anchor="end"))
            out.append(T(cas[0] - 12, cas[1] + 2, "Castela", size=fs, weight="600", anchor="end"))
            out.append(T(eur[0] + 2, eur[1] - 12, "Europa", size=fs, weight="600", anchor="middle"))
            mx = (ind[0] + cas[0]) / 2
            out.append(T(mx - 10, ind[1] - 52, "debates sobre a América:", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle"))
            out.append(T(mx - 10, ind[1] - 35, "direito natural moderno", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="middle"))
            out.append(T(622, cas[1] + 44, "modelo universitário castelhano", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="end"))
            out.append(T(622, cas[1] + 61, "e filosofia de Suárez", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor="end"))
        else:
            out.append(T(ind[0] + 10, ind[1] + 17, "América", size=fs, weight="600", anchor="start"))
            out.append(T(cas[0] - 8, cas[1] - 9, "Castela", size=fs, weight="600", anchor="end"))
            out.append(T(eur[0] + 10, eur[1] + 34, "Europa", size=fs, weight="600", anchor="end"))
            notes = [(S.DIF, "América para Castela", ["os debates sobre a América estimularam", "uma concepção moderna do direito natural"]),
                     (S.CONC, "Castela para a Europa", ["a projeção do modelo universitário castelhano", "e a filosofia de Francisco Suárez"])]
    elif state == 3:
        fra, ale, ing = P["fra"], P["ale"], P["ing"]
        for src in (fra, ale, ing):
            out += arc(src, cas, .12, S.INK2, 1.5, dash="5 4", heads=(0, 1), trim=(7, 9), cls="mj05-in mj05-d2", hs=5)
        out.append(pin(*cas, S.INK, r=4.8))
        for p in (fra, ale, ing):
            out.append(pin(*p, S.CONC, r=4.4))
        if not ph:
            out.append(T(ing[0] - 10, ing[1] - 8, "Inglaterra", size=fs, weight="600", anchor="end"))
            out.append(T(fra[0] + 12, fra[1] + 2, "França", size=fs, weight="600", anchor="start"))
            out.append(T(ale[0] + 10, ale[1] - 8, "Alemanha", size=fs, weight="600", anchor="start"))
            out.append(T(cas[0] + 12, cas[1] + 6, "Castela", size=fs, weight="600", anchor="start"))
            out.append(T(cas[0] + 12, cas[1] + 24, "teologia e moral casuística:", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="start"))
            out.append(T(cas[0] + 12, cas[1] + 41, "características próprias", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="start"))
            out.append(T(622, 350, "tracejado: eventuais influências, a considerar", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
        else:
            out.append(T(ing[0] - 9, ing[1] - 7, "Inglaterra", size=fs, weight="600", anchor="end"))
            out.append(T(fra[0] + 12, fra[1] + 12, "França", size=fs, weight="600", anchor="start"))
            out.append(T(ale[0] + 9, ale[1] - 8, "Alemanha", size=fs, weight="600", anchor="start"))
            out.append(T(cas[0] - 6, cas[1] + 18, "Castela", size=fs, weight="600", anchor="start"))
            notes = [(S.CONC, "o destaque unilateral", ["de França, Alemanha e Inglaterra encobre", "o papel do pensamento hispânico"]),
                     (S.INK, "Castela", ["teologia e moral casuística deram à ordem", "jurídica características próprias"]),
                     (S.INK2, "tracejado", ["eventuais influências, a considerar"])]
    else:
        ale = P["ale"]
        out.append(pin(*ale, S.CONC, r=5))
        if not ph:
            out.append(T(ale[0] + 90, ale[1] - 22, "Alemanha", size=fs, weight="600", anchor="start"))
            out.append(T(ale[0] + 90, ale[1] - 5, "estudos de Cappellini,", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="start"))
            out.append(T(ale[0] + 90, ale[1] + 12, "da 2ª metade do séc. XVIII", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="start"))
            out.append(T(622, 350, "pouca atenção às obras com Systema no título, no séc. XVII", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
        else:
            out.append(T(ale[0] + 10, ale[1] - 8, "Alemanha", size=fs, weight="600", anchor="start"))
            notes = [(S.CONC, "Cappellini", ["concentra seus estudos na Alemanha,", "a partir da segunda metade do século XVIII"]),
                     (S.INK2, "pouca atenção", ["às obras de jurisprudência com Systema", "no título, no século XVII"])]
    if ph:
        H = int(_notes(out, V, notes, V["mapH"] + 28)) - 8
        out[0] = S.rect(0, 0, W, H, fill=S.PAPER)
    out.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], out), []
