"""Aula 15 · onde o costume e a lei aparecem no capítulo "A vigência da lei e a prática do costume" (Cirne Lima, "Lei e costume", §§ 1-3).

A stylised Atlantic map in the house atlas manner (same Natural Earth ground and halo labels as mj05_circuito), four
cumulative states that follow the reading: 1 Roma (a experiência romana), 2 Alemanha (a Escola Histórica alemã),
3 Portugal and Brasil (the legislador português ou brasileiro, Lei da Boa Razão), 4 São Paulo (a Junta de 1907, o alvará de
1793 no Brasil, o Decreto 5.571 de 1928). Only places the lesson names are pinned; people, texts and acts that have no named place
(canonical tradition, Cabedo, the 1928 decree) are carried by a note box on the frame edge, never pinned to a place.
Elements that are new in a state carry class mj15-in (the page CSS fades them in when the panel becomes active).
"""
from . import svg as S
from .mj05_circuito import Map, T, pin

PLACES = dict(rom=(12.5, 41.9), deu=(10.4, 51.0), prt=(-8.0, 39.5), sp=(-46.6, -23.5))

DESK = dict(
    W=640, H=400, mapH=400, fs=13, fs2=12.5, ph=3.4, r=4.8,
    lonk=[(-110, -90), (-62, 22), (-30, 150), (-10, 300), (30, 616), (70, 760)], latk=[(-70, 520), (-30, 400), (30, 150), (58, 0), (85, -60)],
    # label anchors: key -> (dx, dy, anchor)
    lab=dict(rom=(11, 30, "start"), deu=(28, -2, "start"), prt=(-27, 4, "end"), bra=(0, 0, "middle"), sp=(11, 5, "start")),
    brapos=(-45.5, -9.0), note=(318, 0, 308, 0), notefs=12.5,
)
PHONE = dict(
    W=343, H=526, mapH=446, fs=12.5, fs2=12, ph=1.9, r=4.2,
    lonk=[(-110, -90), (-62, 8), (-30, 112), (-10, 186), (30, 333), (70, 480)], latk=[(-70, 520), (-30, 440), (30, 170), (58, 0), (85, -60)],
    lab=dict(rom=(0, 26, "middle"), deu=(-28, 4, "end"), prt=(-16, 20, "end"), bra=(0, 0, "start"), sp=(10, 5, "start")),
    brapos=(-60.5, -9.0), note=(8, 456, 327, 88), notefs=12,
)

ARIA = {
    1: "Mapa do Atlântico com Roma marcada: a experiência romana, do ius gentium, do ius civile e dos mores maiorum",
    2: "Mapa: além de Roma, a Alemanha, onde a Escola Histórica admite a força revogatória do costume",
    3: "Mapa: além de Roma e da Alemanha, Portugal e Brasil, onde o legislador português ou brasileiro reconheceu práticas contrárias à lei anterior",
    4: "Mapa: em São Paulo, a Junta Comercial atesta o uso em 1907; no Brasil, o alvará de 1793 e o Decreto 5.571 de 1928, que desvincula as vantagens dos prepostos da nomeação escrita do art. 74",
}
TITLE = {1: "1 · ROMA", 2: "2 · ALEMANHA", 3: "3 · O LEGISLADOR", 4: "4 · SÃO PAULO"}
NOTES = {
    1: ["ius gentium · ius civile", "mores maiorum, os costumes dos antepassados"],
    2: ["Escola Histórica: o costume revoga a lei", "Tradição canônica: ab-rogação indireta", "Cabedo: lei do reino e efeito material"],
    3: ["Lei da Boa Razão, 1769: costume conforme", "à razão, com mais de cem anos"],
    4: ["1928: Decreto 5.571 desvincula as vantagens", "dos prepostos da nomeação escrita (art. 74)"],
}


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, mh, fs, fs2, r = V["W"], V["H"], V["mapH"], V["fs"], V["fs2"], V["r"]
    M = Map(W, mh, V["lonk"], V["latk"], V["ph"])
    P = {k: M.xy(*v) for k, v in PLACES.items()}
    bra = M.xy(*V["brapos"])
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    g = [S.rect(0, 0, W, mh, fill=S.PAPER)]
    land = M.land()
    g.append(S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7))
    g.append(S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"))
    shade = {"DEU": 2, "PRT": 3, "BRA": 3}
    for iso, s in shade.items():
        if state >= s:
            g.append(S.path(M.land(only=(iso,), tol=.3, amin=3), fill="var(--dif-wash)", stroke=S.DIF, stroke_width=1.1,
                            stroke_linejoin="round", class_="mj15-in" if state == s else ""))
    out.append(f'<svg x="0" y="0" width="{W}" height="{mh}" viewBox="0 0 {W} {mh}">' + "".join(g) + "</svg>")
    out.append(T(12, 20, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    at = M.xy(-20, 10)
    out.append(T(at[0], at[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    def lab(k, title, sub, new, tone=S.INK, third=None):
        dx, dy, an = V["lab"][k]
        x, y = bra if k == "bra" else (P[k][0] + dx, P[k][1] + dy)
        cl = "mj15-in" if new else ""
        ls = [T(x, y, title, size=fs, weight="600", anchor=an), T(x, y + 14.5, sub, size=fs2, fam=S.SERIF, italic=True, fill=S.INK2, anchor=an)]
        if third:
            ls.append('<g class="mj15-in">' + T(x, y + 29, third[0], size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor=an) + "</g>")
        out.append(f'<g class="{cl}">' + "".join(ls) + "</g>" if cl else "".join(ls))

    def pn(k, tone, new):
        p = pin(*P[k], tone, r=r)
        out.append(f'<g class="mj15-in">{p}</g>' if new else p)

    pn("rom", S.INK, state == 1)
    lab("rom", "Roma", "experiência romana", state == 1)
    if state >= 2:
        pn("deu", S.DIF, state == 2)
        lab("deu", "Alemanha", "Escola Histórica", state == 2)
    if state >= 3:
        pn("prt", S.DIF, state == 3)
        lab("prt", "Portugal", "legislador português", state == 3)
        lab("bra", "Brasil", "legislador brasileiro", state == 3,
            third=("alvará de 1793", True) if state == 4 else None)
    if state >= 4:
        pn("sp", S.CONC, True)
        dx, dy, an = V["lab"]["sp"]
        out.append('<g class="mj15-in">' + T(P["sp"][0] + dx, P["sp"][1] + dy - 8, "São Paulo", size=fs, weight="600", anchor=an)
                   + T(P["sp"][0] + dx, P["sp"][1] + dy + 7, "Junta Comercial, 1907", size=fs2, fam=S.SERIF, italic=True, fill=S.CONC, anchor=an) + "</g>")
    nx, ny, nw, nh = V["note"]
    lines = NOTES[state]
    nh = 18 + 16 * len(lines) + 4
    ny = ny if ph else H - 14 - nh
    out.append(f'<g class="mj15-in">' + S.rect(nx, ny, nw, nh, fill=S.PAPER, stroke=S.INK, stroke_width=1.2)
               + "".join(T(nx + 12, ny + 22 + i * 16, s, size=V["notefs"], fam=S.SERIF, italic=(i > 0 and state != 3), fill=S.INK if i == 0 else S.INK2) for i, s in enumerate(lines))
               + "</g>")
    out.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], out), []
