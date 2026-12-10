"""Aula 14 · a carta e as sedes sobre costa Natural Earth (Pimenta e Flores, pp. 14-16, 19-21, 25-26).

carta: Atlântico com Europa em detalhe (Bolonha, Coimbra), cada carta com uma única escala. Três rumos clicáveis:
a formação (Bolonha a Coimbra e Coimbra aos cursos de São Paulo e Olinda), os cursos criados em 1827 e o curso
decretado para o Rio. sedes: Brasil em três momentos (1823, proposta de Cairu, decreto de 1825 e lei de 1827).
Todo lugar nomeado aparece no texto da aula. Rótulos aposentados ficam em <desc>.
"""
from ..mj_atlas import Frame, graticule
from . import svg as S
from .mj05_circuito import T, pin, arc
from .mj14 import paper_path

DESC_CARTA = ["De Bolonha e Coimbra às academias de São Paulo e Olinda", "Bolonha", "Coimbra", "Olinda",
              "Rio de Janeiro", "São Paulo", "1827", "curso sem instalação", "cursos de 1827"]

PLACES = dict(bol=(11.34, 44.49), coi=(-8.42, 40.21), oli=(-34.86, -8.01), rio=(-43.2, -22.9), sao=(-46.63, -23.55))

DESK = dict(W=900, H=452, fs=14, map_width=655, map_height=452, map_top=0, scale=5.05,
            inset=(666, 38, 224, 150), inset_scale=10, r=5)
PHONE = dict(W=343, H=532, fs=13, map_width=343, map_height=372, map_top=160, scale=3.8,
             inset=(8, 8, 327, 142), inset_scale=12, r=4.2)


def add_desc(svg, words):
    i = svg.index(">") + 1
    return svg[:i] + "<desc>" + S.esc(" · ".join(words)) + "</desc>" + svg[i:]


def ground(chart, *, x=0, y=0, lats=(), lons=()):
    land = list(chart.land(tol=.45).values())
    shapes = [S.rect(0, 0, chart.W, chart.H, fill=S.PAPER), graticule(chart, lats, lons)]
    shapes += [S.path(d, fill="none", stroke=S.INK2, opacity=.72, stroke_width=1.4) for d in land]
    shapes += [S.path(d, fill=S.PAPER2) for d in land]
    return (f'<svg x="{x}" y="{y}" width="{chart.W}" height="{chart.H}" '
            f'viewBox="0 0 {chart.W} {chart.H}" aria-hidden="true">' + "".join(shapes) + '</svg>')


def carta(portrait=False):
    V = PHONE if portrait else DESK
    W, H, fs, r = V["W"], V["H"], V["fs"], V["r"]
    top = V["map_top"]
    chart = Frame(V["map_width"], V["map_height"], -42, 9, V["scale"])
    inset_x, inset_y, inset_w, inset_h = V["inset"]
    detail = Frame(inset_w, inset_h, 2.6, 42.5, V["inset_scale"])
    out = [
        S.rect(0, 0, W, H, fill=S.PAPER),
        ground(chart, y=top, lats=(-20, 0, 20, 40), lons=(-80, -60, -40, -20, 0)),
        ground(detail, x=inset_x, y=inset_y, lats=(40, 45), lons=(-10, 0, 10)),
        S.rect(inset_x, inset_y, inset_w, inset_h, fill="none", stroke=S.INK2, stroke_width=.8),
    ]

    def project(place, frame=chart, x=0, y=top):
        px, py = frame.xy(*PLACES[place])
        return px + x, py + y

    bol = project("bol", detail, inset_x, inset_y)
    inset_coi = project("coi", detail, inset_x, inset_y)
    coi, oli, rio, sao = (project(key) for key in ("coi", "oli", "rio", "sao"))
    atlantic_x, atlantic_y = chart.xy(-46, 26)
    out.append(T(atlantic_x, top + atlantic_y, "ATLÂNTICO", size=fs - 1, fam=S.SERIF,
                 fill=S.INK2, italic=True, anchor="middle", ls=".14em"))
    if portrait:
        out.append(T(inset_x + inset_w - 7, inset_y + inset_h - 8, "Europa · detalhe",
                     size=11, fam=S.MONO, fill=S.INK2, anchor="end"))
    else:
        out += [
            S.line(chart.W, 0, chart.W, H, stroke=S.INK2, stroke_width=.8),
            S.text(inset_x, 24, "EUROPA · DETALHE", size=12, family=S.MONO, fill=S.INK2, letter_spacing=".07em"),
        ]
    note = {
        "formacao": "Coimbra recebeu uma tradição de Bolonha e formou os juristas que organizaram o ensino no Império.",
        "cursos": "A Lei de 1827 criou os cursos jurídicos em São Paulo e Olinda.",
        "rio": "O curso do Rio não abriu. Seus Estatutos serviram às academias de São Paulo e Olinda.",
    }
    # rotas
    bend_o, bend_s, bend_r = (-.12, -.17, .15) if not portrait else (-.1, -.12, .16)
    form = arc(bol, inset_coi, .12, S.INK, 2.2, heads=(0, 1), trim=(6, 7), hs=5)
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
                     hitpath(bol, inset_coi, .12) + hitpath(coi, oli, bend_o) + hitpath(coi, sao, bend_s)))
    out.append(group("rio", "Traçar o curso decretado para o Rio", mark(rioarc), hitpath(coi, rio, bend_r)))
    # cursos criados em 1827: anéis em São Paulo e Olinda
    rings = "".join(S.circle(p[0], p[1], 10.5, fill="none", stroke=S.DIF, stroke_width=2, class_="rhumb", opacity=.85) for p in (oli, sao))
    hits = "".join(S.circle(p[0], p[1], 20, fill="transparent", pointer_events="all") for p in (oli, sao))
    out.append(group("cursos", "Traçar os cursos criados em 1827", [rings], hits))
    # marcas e rótulos
    for x, y in (bol, inset_coi, coi):
        out.append(S.circle(x, y, r, fill=S.PAPER, stroke=S.INK, stroke_width=1.8))
    out.append(pin(*oli, S.DIF, r=r))
    out.append(pin(*sao, S.DIF, r=r))
    out.append(S.circle(rio[0], rio[1], r, fill=S.PAPER, stroke=S.CONC, stroke_width=2, stroke_dasharray="3 2"))
    out.append(T(bol[0], bol[1] - 13, "Bolonha", size=fs, weight="600", anchor="middle"))
    out.append(T(inset_coi[0] + 10, inset_coi[1] + 19, "Coimbra", size=fs, weight="600"))
    out.append(T(coi[0] - 11, coi[1] - 7, "Coimbra", size=fs, weight="600", anchor="end"))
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
    if not portrait:
        for index, (key, label, tone, dash) in enumerate((
            ("formacao", "Formação universitária", S.INK, None),
            ("cursos", "Cursos criados em 1827", S.DIF, None),
            ("rio", "Curso decretado para o Rio", S.CONC, "4 5"),
        )):
            y = 223 + index * 54
            out.append(group(key, label, [
                S.line(inset_x + 4, y, inset_x + 26, y, class_="rhumb", stroke=tone,
                       stroke_width=2, stroke_dasharray=dash),
                S.text(inset_x + 34, y + 5, label, family=S.SANS, size=13, weight="600"),
            ], S.rect(inset_x, y - 18, inset_w, 40, fill=S.PAPER, opacity=0)))
    out.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4, pointer_events="none"))
    svg = S.svg(W, H, "Mapa: de Bolonha e Coimbra aos cursos jurídicos de São Paulo e Olinda e ao curso decretado para o Rio", out)
    return add_desc(svg.replace('role="img"', 'role="group"', 1), DESC_CARTA)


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
    M = Frame(W, H, -44, -16, 12.1)
    out = [ground(M, lats=(-10, -20, -30), lons=(-55, -45, -35))]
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
