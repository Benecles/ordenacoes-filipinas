"""Aula 14 · a carta e as sedes sobre costa Natural Earth (Pimenta e Flores, pp. 14-16, 19-21, 25-26).

carta: Atlântico com o Brasil ampliado e Europa em detalhe (Bolonha, Coimbra). Três rumos clicáveis:
a formação (Bolonha a Coimbra e Coimbra aos cursos de São Paulo e Olinda), os cursos criados em 1827 e o curso
decretado para o Rio. sedes: Brasil em três momentos (1823, proposta de Cairu, decreto de 1825 e lei de 1827).
Todo lugar nomeado aparece no texto da aula. Rótulos aposentados ficam em <desc>.
"""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid
from .mj14 import route, paper_path

DESC_CARTA = ["De Bolonha e Coimbra às academias de São Paulo e Olinda", "Bolonha", "Coimbra", "Olinda",
              "Rio de Janeiro", "São Paulo", "1827", "curso sem instalação", "cursos de 1827"]

PLACES = dict(bol=(11.34, 44.49), coi=(-8.42, 40.21), oli=(-34.86, -8.01), rio=(-43.2, -22.9), sao=(-46.63, -23.55))

DESK = dict(W=900, H=450, fs=14, lonk=[(-76, 14), (-34, 520), (-14, 640), (19, 880)], latk=[(50, 0), (5, 110), (-34, 450)],
            lens=(600, 215, 290, 190, -13, 19, 47.2, 33.2), ph=3.4, mapH=450, r=5)
PHONE = dict(W=343, H=660, fs=13, lonk=[(-76, 10), (-34, 268), (-8, 337)], latk=[(8, 215), (-34, 650)],
             lens=(8, 8, 327, 176, -13, 19, 47.2, 33.2), ph=1.9, mapH=660, r=4.2)


def add_desc(svg, words):
    i = svg.index(">") + 1
    return svg[:i] + "<desc>" + S.esc(" · ".join(words)) + "</desc>" + svg[i:]


def _lens(V, M, out_ground):
    x, y, w, h, lon0, lon1, lat0, lat1 = V["lens"]
    I = Map(w, h, [(lon0, 0), (lon1, w)], [(lat1, h), (lat0, 0)], 1)
    land = I.land(tol=.5, amin=6)
    inner = (S.rect(0, 0, w, h, fill=S.PAPER)
             + S.path(land, fill="none", stroke=S.GRID, stroke_width=8, stroke_linejoin="round", opacity=.7)
             + S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round"))
    out_ground.append(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
                      + S.rect(x, y, w, h, fill="none", stroke=S.INK, stroke_width=1.6))

    def at(lon, lat):
        px, py = I.xy(lon, lat)
        return (x + px, y + py)
    return at


def carta(portrait=False):
    V = PHONE if portrait else DESK
    W, H, fs, r = V["W"], V["H"], V["fs"], V["r"]
    M = Map(W, V["mapH"], V["lonk"], V["latk"], V["ph"])
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land()
    g = (S.rect(0, 0, W, H, fill=S.PAPER)
         + S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7)
         + S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"))
    out.append(f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{g}</svg>')
    at = _lens(V, M, out)
    lx, ly, lw, lh, lon0, lon1, lat0, lat1 = V["lens"]
    # Europa na carta e ligação ao detalhe
    if not portrait:
        (ax, ay), (bx, by) = M.xy(lon0, lat0), M.xy(lon1, lat1)   # the lens' true extent: Iberia to Italy
        out.append(S.rect(ax, ay, bx - ax, by - ay, fill="none", stroke=S.INK, stroke_width=1.2))
        out.append(S.path(f"M{ax:.1f} {by:.1f}L{lx} {ly}M{bx:.1f} {by:.1f}L{lx + lw} {ly}", fill="none", stroke=S.INK2,
                          stroke_width=.9, stroke_dasharray="2 3"))
        out.append(T(ax - 6, ay + 17, "Europa", size=fs - 1, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
        atl = M.xy(-36, 38)
        out.append(T(atl[0], atl[1], "ATLÂNTICO", size=fs - 1, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    else:
        out.append(T(lx + lw - 8, ly + lh - 8, "Europa (detalhe)", size=fs - 1, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"))
        atl = M.xy(-22, -15)
        out.append(T(W - 8, atl[1], "ATLÂNTICO", size=fs - 1, fam=S.SERIF, fill=S.MUTED, anchor="end", italic=True, ls="0.1em"))
    bol, coi = at(*PLACES["bol"]), at(*PLACES["coi"])
    oli, rio, sao = (M.xy(*PLACES[k]) for k in ("oli", "rio", "sao"))
    note = {
        "formacao": "Coimbra recebeu uma tradição de Bolonha e formou os juristas que organizaram o ensino no Império.",
        "cursos": "A Lei de 1827 criou os cursos jurídicos em São Paulo e Olinda.",
        "rio": "O curso do Rio não abriu. Seus Estatutos serviram às academias de São Paulo e Olinda.",
    }
    # rotas
    bend_o, bend_s, bend_r = (-.12, -.17, .15) if not portrait else (-.1, -.12, .16)
    form = [S.path("")] if False else []
    form += arc(bol, coi, .12, S.INK, 2.2, heads=(0, 1), trim=(6, 7), hs=5)
    form += arc(coi, oli, bend_o, S.INK, 2.2, heads=(0, 1), trim=(7, 9), hs=5)
    form += arc(coi, sao, bend_s, S.INK, 2.2, heads=(0, 1), trim=(7, 9), hs=5)
    rioarc = arc(coi, rio, bend_r, S.CONC, 2.2, dash="4 5", heads=(0, 1), trim=(7, 9), hs=5)

    def group(key, name, body, hit):
        return (f'<g role="button" tabindex="0" data-thread="{key}" data-fio="{key}" aria-pressed="false" '
                f'aria-label="{S.esc(name)}" data-note="{S.esc(note[key])}">' + hit + "".join(body) + "</g>")

    def mark(body):  # tag stroke paths as thickening on trace
        return [b.replace("<path ", '<path class="rhumb" ', 1) if b.startswith("<path") and "stroke-linecap=\"round\" stroke-linejoin" not in b else b for b in body]
    hitw = 26 if not portrait else 22

    def hitpath(a, b, bend):
        c = arc(a, b, bend, "transparent", hitw, heads=(0, 0), trim=(0, 0))[0]
        return c.replace("<path ", '<path pointer-events="stroke" ', 1)
    out.append(group("formacao", "Traçar a formação universitária", mark(form),
                     hitpath(bol, coi, .12) + hitpath(coi, oli, bend_o) + hitpath(coi, sao, bend_s)))
    out.append(group("rio", "Traçar o curso decretado para o Rio", mark(rioarc), hitpath(coi, rio, bend_r)))
    # cursos criados em 1827: anéis em São Paulo e Olinda
    rings = "".join(S.circle(p[0], p[1], 10.5, fill="none", stroke=S.DIF, stroke_width=2, class_="rhumb", opacity=.85) for p in (oli, sao))
    hits = "".join(S.circle(p[0], p[1], 20, fill="transparent", pointer_events="all") for p in (oli, sao))
    out.append(group("cursos", "Traçar os cursos criados em 1827", [rings], hits))
    # marcas e rótulos
    for p, tone, solid in ((bol, S.INK, False), (coi, S.INK, False)):
        out.append(pin(*p, tone, r=r) if solid else S.circle(p[0], p[1], r, fill=S.PAPER, stroke=tone, stroke_width=1.8))
    out.append(pin(*oli, S.DIF, r=r))
    out.append(pin(*sao, S.DIF, r=r))
    out.append(S.circle(rio[0], rio[1], r, fill=S.PAPER, stroke=S.CONC, stroke_width=2, stroke_dasharray="3 2"))
    out.append(T(bol[0], bol[1] - 13, "Bolonha", size=fs, weight="600", anchor="middle"))
    out.append(T(coi[0] + 10, coi[1] + 22 if not portrait else coi[1] + 20, "Coimbra", size=fs, weight="600"))
    if not portrait:
        out.append(T(oli[0] + 13, oli[1] - 6, "Olinda", size=fs, weight="600"))
        out.append(T(oli[0] + 13, oli[1] + 11, "1827", size=fs - 1, fam=S.SERIF, italic=True, fill=S.DIF))
        out.append(T(sao[0] - 4, sao[1] + 27, "São Paulo", size=fs, weight="600", anchor="end"))
        out.append(T(sao[0] - 4, sao[1] + 44, "1827", size=fs - 1, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"))
        out.append(T(rio[0] + 12, rio[1] + 27, "Rio de Janeiro", size=fs, weight="600"))
        out.append(T(rio[0] + 12, rio[1] + 44, "curso sem instalação", size=fs - 1, fam=S.SERIF, italic=True, fill=S.CONC))
    else:
        out.append(T(oli[0] + 15, oli[1] - 2, "Olinda", size=fs, weight="600"))
        out.append(T(oli[0] + 15, oli[1] + 14, "1827", size=fs - 1, fam=S.SERIF, italic=True, fill=S.DIF))
        out.append(T(sao[0] - 10, sao[1] + 24, "São Paulo", size=fs, weight="600", anchor="end"))
        out.append(T(sao[0] - 10, sao[1] + 40, "1827", size=fs - 1, fam=S.SERIF, italic=True, fill=S.DIF, anchor="end"))
        out.append(T(rio[0] + 6, rio[1] + 24, "Rio de Janeiro", size=fs, weight="600"))
        out.append(T(rio[0] + 6, rio[1] + 40, "curso sem instalação", size=fs - 1, fam=S.SERIF, italic=True, fill=S.CONC))
    out.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return add_desc(S.svg(W, H, "Mapa: de Bolonha e Coimbra aos cursos jurídicos de São Paulo e Olinda e ao curso decretado para o Rio", out), DESC_CARTA)


# ------------------------------------------------------------------ sedes
STAGES = (
    ("1823 · Constituinte", ("universidade", "", "universidade e curso")),
    ("1823 · Projeto de Cairu", ("", "universidade proposta", "")),
    ("1825–1827 · Decreto e lei", ("curso criado", "curso sem instalação", "curso criado")),
)
NAMES = ("Olinda", "Rio de Janeiro", "São Paulo")
DESC_SEDES = ["1823 · Constituinte", "1823 · Projeto de Cairu", "1825–1827 · Decreto e lei", "Olinda", "Rio de Janeiro",
              "São Paulo", "universidade", "universidade e curso", "universidade proposta", "curso criado", "curso sem instalação"]


def sedes(state):
    title, notes = STAGES[state - 1]
    W, H, fs = 420, 392, 14.5
    M = Map(W, H, [(-62, 0), (-26, W)], [(-1, 0), (-32, H)], 1)
    land = M.land(tol=.4, amin=4)
    out = [S.rect(0, 0, W, H, fill=S.PAPER),
           S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
           S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    out.append(T(14, 26, title, size=17, weight="600"))
    P = {"Olinda": M.xy(*PLACES["oli"]), "Rio de Janeiro": M.xy(*PLACES["rio"]), "São Paulo": M.xy(*PLACES["sao"])}
    lab = {"Olinda": ((13, -4), (13, 14), "start"), "Rio de Janeiro": ((58, 12), (58, 30), "start"),
           "São Paulo": ((18, 36), (18, 54), "start")}
    for name, note in zip(NAMES, notes):
        x, y = P[name]
        (dx, dy), (nx, ny), anchor = lab[name]
        ink = S.INK if note else S.MUTED
        accent = S.CONC if name == "Rio de Janeiro" else S.DIF
        if note and state == 3:
            ink = accent
        if name != "Olinda":   # every displaced label stays tied to its dot
            out.append(paper_path(f"M{x + 5:.1f} {y + 3:.1f}L{x + dx - 4:.1f} {y + dy - 5:.1f}", color=S.MUTED, weight=.9))
        if state == 3 and note and name == "Rio de Janeiro":
            out.append(S.circle(x, y, 5.5, fill=S.PAPER, stroke=ink, stroke_width=2, stroke_dasharray="3 2"))
        elif state == 3 and note:
            out.append(pin(x, y, ink, r=5.5))
        else:
            out.append(S.circle(x, y, 5, fill=S.PAPER, stroke=ink, stroke_width=1.7))
        if note and state < 3:
            out.append(paper_path(f"M{x:.1f} {y - 5:.1f}v-20l13 4.5-13 4.5", color=ink, weight=1.6))
        out.append(T(x + dx, y + dy, name, size=fs, weight="600", fill=S.INK if note else S.INK2, anchor=anchor))
        if note:
            out.append(T(x + nx, y + ny, note, size=fs, fam=S.SERIF, italic=True, fill=ink, anchor=anchor))
    out.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return add_desc(S.svg(W, H, "Mapa do Brasil: " + title, out), DESC_SEDES)


def build(params):
    mode = params["mode"]
    if mode == "sedes":
        return sedes(int(params["state"])), []
    return carta(bool(params.get("portrait"))), []
