"""Carta da travessia de 1769 como mapa real (Natural Earth). O leitor segue o rumo firme até o foro (lei) ou o rumo
interrompido até o limite do programa pombalino. Lisboa, Brasil e Portugal são nomeados na aula; nenhum ponto do
Brasil é fixado: as setas chegam à costa brasileira vindas do mar. Os rótulos SISTEMA / CASO da rosa antiga seguem
como <desc>."""
import math
from . import svg as S
from .mj12_mapa import BAH, RIO, DESK, PHONE, LIS, Map, T, arc, frame, lens, pin


def _ctrl(a, b, bend):
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1) or 1
    return ((x1 + x2) / 2 - (y2 - y1) / d * bend * d, (y1 + y2) / 2 + (x2 - x1) / d * bend * d)


def build(params):
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2 = V["W"], V["H"], V["fs"], V["fs2"]
    M = Map(W, H, V["lonk"], V["latk"], 1)
    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    o.append("<desc>Rosa dos rumos: SISTEMA (acima) e CASO (abaixo). Lisboa · 1769. Brasil.</desc>")
    land = M.land(tol=.7, amin=10)
    g = [S.rect(0, 0, W, H, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"),
         S.path(M.land(only=("BRA",), tol=.4, amin=4), fill="none", stroke=S.INK2, stroke_width=1.1,
                stroke_linejoin="round")]
    o.append(f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(g) + "</svg>")
    lis = M.xy(*LIS)
    if not ph:
        fork, ta, tb = M.xy(-25, 21), M.xy(*BAH), M.xy(*RIO)
        lens_box = (748, 142, 244, 148)
        la = (-13.5, -3.2, 43.6, 36.4)
        blab = M.xy(-60, -12)
        atl = M.xy(-50, 25)
        lisl = (lis[0] - 14, lis[1] + 5, "end")
        offs = dict(a=(110, -40), b=(62, -30))
        anch = "start"
    else:
        fork, ta, tb = M.xy(-27, 20), M.xy(*BAH), M.xy(*RIO)
        lens_box = (8, 372, 327, 180)
        la = (-13.5, -3.2, 43.6, 35.4)
        blab = M.xy(-62, -10)
        atl = M.xy(-52, 31)
        lisl = (lis[0] - 14, lis[1] + 5, "end")
        offs = dict(a=(10, 4), b=(10, 4))
        anch = "start"
    # Iberia window tied to the lens
    lx, ly, lw, lh = lens_box
    lon0, lon1, lat0, lat1 = la
    I, li = lens(lx, ly, lw, lh, lon0, lon1, lat0, lat1, only=("PRT",))
    p = I.xy(*LIS)
    li.append(pin(*p, S.INK, r=5))
    li.append(T(p[0] - 11, p[1] + 5, "Lisboa · 1769", size=fs, weight="600", anchor="end"))
    li.append(T(10, lh - 10, "Portugal (detalhe)", size=fs2, fam=S.SERIF, italic=True, fill=S.INK2))
    (ax, ay), (bx, by) = M.xy(lon0, lat0), M.xy(lon1, lat1)
    o.append(S.rect(ax, ay, bx - ax, by - ay, fill="none", stroke=S.INK, stroke_width=1.1))
    o.append(S.path(f"M{ax:.1f} {by:.1f}L{lx} {ly}M{bx:.1f} {by:.1f}L{lx + lw} {ly}", fill="none", stroke=S.INK2,
                    stroke_width=.9, stroke_dasharray="2 3"))
    o.append(frame(lx, ly, lw, lh, li))
    o.append(T(*atl, "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    o.append(T(*blab, "Brasil", size=fs + 1, fam=S.SERIF, italic=True, fill=S.INK2, anchor="middle"))
    # trunk (firm) and the two routes (anchors)
    o += arc(lis, fork, .1, S.INK, 1.6, heads=(0, 0), trim=(6, 3))
    o.append(S.circle(*fork, 3.2, fill=S.PAPER, stroke=S.INK, stroke_width=1.4))
    o.append(pin(*lis, S.INK, r=5))
    dest = (("lei", "c4", "Lei no foro", "fontes já usadas", S.DIF, ta, -.12, None),
            ("programa", "c2", "Programa de Pombal", "alcance limitado", S.CONC, tb, .14, "5 5"))
    for key, tgt, title, gloss, tone, tip, bend, dash in dest:
        c = _ctrl(fork, tip, bend)
        hit = f"M{fork[0]:.1f} {fork[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {tip[0]:.1f} {tip[1]:.1f}"
        o.append(f'<a href="#{tgt}" tabindex="0" data-thread="{key}" aria-label="{title} · {gloss}">')
        o.append(S.path(hit, fill="none", stroke=tone, stroke_width=16, stroke_opacity=0, pointer_events="stroke"))
        o += arc(fork, tip, bend, tone, 2.4, dash=dash, heads=(0, 1), trim=(4, 3), cls="rota12-rumo", hs=7)
        dx, dy = offs["a" if key == "lei" else "b"]
        o.append(S.circle(tip[0] + dx + 40, tip[1] + 22, 30, fill=S.PAPER, fill_opacity=0, pointer_events="all"))
        o.append(T(tip[0] + dx, tip[1] + dy + 14, title, size=fs, weight="600", anchor=anch))
        o.append(T(tip[0] + dx, tip[1] + dy + 31, gloss, size=fs2, fam=S.SERIF, italic=True, fill=tone, anchor=anch))
        o.append("</a>")
    o.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    chart = S.svg(W, H, "Travessia da Lei da Boa Razão: de Lisboa ao Brasil", o)
    return chart.replace('role="img"', 'role="group"', 1), []
