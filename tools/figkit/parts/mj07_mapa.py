"""Aula 07 · o caso Beruti como mapa em quatro passos (Tau Anzoátegui 2023, pp. 336-340).

Natural Earth coastlines through the Aula 05 projection helpers (Europe enlarged by a piecewise-linear warp so that
Cádiz and the Council can be told apart from Buenos Aires and Charcas on one sheet). States are cumulative: places and
routes from earlier steps stay in muted ink, the ones the current paragraph introduces are drawn in colour.
Every place and relation is stated in the lesson paragraph that drives the step.
"""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid

DESK = dict(W=640, H=420, fs=13.5, fs2=12.5, ph=3, r=4.8, mapH=420,
            lonk=[(-90, 0), (-78, 70), (-50, 250), (-14, 405), (4, 612)], latk=[(-42, 392), (20, 190), (34, 135), (45, 22)],
            pos=dict(ba=(-58.4, -34.6), ch=(-65.3, -19.0), ca=(-6.3, 36.5), co=(-3.7, 40.4)))
PHONE = dict(W=343, H=524, fs=13, fs2=12, ph=2, r=4.2, mapH=524,
             lonk=[(-100, 0), (-78, 95), (-50, 190), (-14, 262), (4, 322)], latk=[(-42, 486), (20, 290), (34, 150), (45, 24)],
             pos=dict(ba=(-58.4, -34.6), ch=(-65.3, -19.0), ca=(-6.3, 36.5), co=(-3.7, 40.4)))

TITLE = {1: "1 · A LEI E A ESCRITURA", 2: "2 · O COSTUME ALEGADO", 3: "3 · O RECURSO AO CONSELHO", 4: "4 · A DECISÃO E O SILÊNCIO"}
ARIA = {
    1: "Mapa: Buenos Aires aplica a lei indiana de 1609 ao empréstimo de Beruti",
    2: "Mapa: Buenos Aires confisca; Charcas já autorizara a prática e os documentos de Beruti vão de Charcas a Buenos Aires",
    3: "Mapa: o caso sobe de Buenos Aires ao Conselho das Índias; os oidores de Charcas haviam convalidado o costume",
    4: "Mapa: o Conselho manda restituir, pede informações a Charcas, que não responde, e a Buenos Aires, que responde dez anos depois; a prática vinha das praças, especialmente Cádiz",
}


def build(params):
    st = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, r = V["W"], V["H"], V["fs"], V["fs2"], V["r"]
    M = Map(W, V["mapH"], V["lonk"], V["latk"], V["ph"])
    P = {k: M.xy(*v) for k, v in V["pos"].items()}
    ba, ch, ca, co = P["ba"], P["ch"], P["ca"], P["co"]
    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land()
    o.append(S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7))
    o.append(S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"))
    o.append(T(12, 20, TITLE[st], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    at = (282, 66) if not ph else (176, 92)   # open North Atlantic, clear of the arcs of every step
    o.append(T(at[0], at[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    def tone(n, c):
        return c if st == n else S.INK2

    def op(n):
        return None if st == n else .6

    def RT(key, name):
        return (f'<g class="mj07-route" data-route="{key}" tabindex="0" role="button" '
                f'aria-pressed="false" aria-label="{S.esc(name)}">')

    # --- routes (cumulative)
    if st >= 2:  # Charcas -> Buenos Aires: the documents of Beruti
        o += arc(ch, ba, -.18, tone(2, S.CONC), 2.4, trim=(7, 7), opacity=op(2))
    if st >= 3:  # Buenos Aires -> Conselho: the appeal
        o += arc(ba, co, -.2, tone(3, S.DIF), 2.4, dash="6 4", trim=(7, 8), opacity=op(3))
    if st >= 4:
        o.append(RT("conselho", "Rota da decisão do Conselho"))
        o += arc(co, ba, -.1, S.DIF, 2.4, trim=(8, 8))            # restituição
        o += arc(co, ch, .12, S.DIF, 1.8, dash="2 4", trim=(8, 8))  # informações (sem resposta)
        o += arc(ba, co, -.2, S.CONC, 1.8, dash="6 4", trim=(8, 9))  # resposta do Consulado
        o.append("</g>")
        o.append(RT("praca", "Rota do uso mercantil das praças"))
        o += arc(ca, ba, -.28, S.CONC, 2.4, trim=(7, 7))             # uso mercantil das praças
        o.append("</g>")
    # --- pins
    o.append(pin(*ba, S.INK, r=r))
    if st >= 2:
        o.append(pin(*ch, S.INK, r=r))
    if st >= 3:
        o.append(pin(*co, S.INK, r=r))
    if st >= 4:
        o.append(pin(*ca, S.INK, r=r))

    # --- labels
    L = []

    def sub(x, y, text, fill, anchor=None):
        parts = [text]
        if ph and len(text) > 16:
            words = text.split(" ")
            k = max(range(1, len(words)), key=lambda i: -abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
            parts = [" ".join(words[:k]), " ".join(words[k:])]
        for i, t in enumerate(parts):
            L.append(T(x, y + i * 14, t, size=fs2, fam=S.SERIF, italic=True, fill=fill, anchor=anchor))

    right = not ph
    # Buenos Aires
    L.append(T(ba[0] - 10, ba[1] + 4, "Buenos Aires", size=fs, weight="600", anchor="end"))
    if st == 1:
        sub(ba[0] - 10, ba[1] + 20, "lei de 1609: perda da quantia", S.DIF, anchor="end")
    if st == 2:
        sub(ba[0] - 10, ba[1] + 20, "confisco", S.DIF, anchor="end")
    if st >= 2:
        L.append(T(ch[0] - 10, ch[1] + 4, "Charcas", size=fs, weight="600", anchor="end"))
        if st == 2:
            sub(ch[0] - 10, ch[1] + 20, "autorizara a prática", S.CONC, anchor="end")
        if st == 3:
            sub(ch[0] - 10, ch[1] + 20, "convalidou o costume", S.CONC, anchor="end")
        if st == 4:
            L.append(RT("conselho", "Rota da decisão do Conselho"))
            sub(ch[0] - 10, ch[1] + 20, "não respondeu", S.DIF, anchor="end")
            L.append("</g>")
    if st >= 3:
        L.append(T(co[0] + (22 if ph else 40), co[1] - 14, "Conselho das Índias", size=fs, weight="600", anchor="end"))
        mid = _mid(ba, co, -.2, .5)
        if st == 3:
            sub(mid[0] - 12, mid[1] - 4, "consulta", S.DIF, anchor="end")
    if st >= 4:
        L.append(RT("praca", "Rota do uso mercantil das praças"))
        L.append(T(ca[0] + 10, ca[1] + 5, "Cádiz", size=fs, weight="600"))
        m2 = _mid(ca, ba, -.28, .5)
        sub(m2[0] + (0 if ph else 12), m2[1] + (-30 if ph else 18), "uso mercantil", S.CONC, anchor="middle" if ph else None)
        L.append("</g>")
        L.append(RT("conselho", "Rota da decisão do Conselho"))
        m1 = _mid(co, ba, -.1, .55)
        sub(m1[0] - 12, m1[1] + 4, "restituição", S.DIF, anchor="end")
        m3 = _mid(ba, co, -.2, .5)
        sub(m3[0] - 12, m3[1] - 4, "Consulado, dez anos depois", S.CONC, anchor="end")
        L.append("</g>")
    o += L
    body = "".join(o)
    return S.svg(W, H, ARIA[st], body).replace(">", "><desc>Madri, sede do Conselho das Índias.</desc>", 1), []
