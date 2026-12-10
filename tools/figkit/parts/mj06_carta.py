"""Carta da Aula 06: trajetória de Solórzano e sonda do justo título (Flores & Risso 2022), sobre geografia real.

Object: a map in the house atlas manner (Natural Earth 1:50m via tools/figkit/geo, as in mj05_circuito) with a
piecewise-linear warp (Europe enlarged, Pacific compressed) so that Salamanca and Madrid can be told apart while Lima
stays on the same sheet. Separate routes: Solórzano's career (Salamanca -> Lima -> Madrid), the Política Indiana
revision (Lima -> Madrid), and Grotius's challenge (1609). A sounding line off the Peruvian coast gives the four
arguments of Book I. Under the reader's hand: hover/focus/click one of the four threads (carreira, metodo, titulo,
critica) to highlight it and trace the matching chapter (page JS, data-thread).
"""
from . import svg as S
from .mj05_circuito import Map, T, pin, arc

PLACES = dict(sal=(-5.66, 40.97), mad=(-3.70, 40.42), lim=(-77.04, -12.05), nor=(4.4, 52.3))

DESK = dict(W=900, H=380, mapH=380, fs=12, fs2=12,
            lonk=[(-110, 20), (-84, 190), (-70, 300), (-25, 500), (-12, 585), (8, 880)],
            latk=[(56, 0), (36, 150), (-12, 300), (-40, 372)])
PHONE = dict(W=343, H=520, mapH=330, fs=12, fs2=12,
             lonk=[(-100, 6), (-80, 36), (-25, 150), (-12, 188), (8, 330)],
             latk=[(58, 0), (36, 104), (-12, 262), (-40, 326)])

STOPS = [("1º Tempo e posse civil", S.DIF), ("2º Providência (dúbia)", S.CONC),
         ("3º Ocupação e guerra justa", S.DIF), ("4º Intenção pública", S.DIF)]


def _group(key, title, items):
    return [f'<g data-thread="{key}" data-fio="{key}" data-lk="{key}" tabindex="0" role="button" '
            f'aria-pressed="false" aria-label="{S.esc(title)}">', *items, "</g>"]


def _hit(a, b, bend):
    return arc(a, b, bend, "transparent", 22, heads=(0, 0), trim=(0, 0))


def _compass(x, y, fs):
    r = 18
    return [S.line(x - r, y, x + r, y, stroke=S.MUTED, stroke_width=.9),
            S.line(x, y - r * .72, x, y + r * .72, stroke=S.MUTED, stroke_width=.9),
            S.circle(x, y, r * .34, fill=S.PAPER, stroke=S.INK2, stroke_width=.9),
            S.path(f"M{x - r - 6},{y} L{x - 3},{y - 4.2} L{x - 3},{y + 4.2} Z", fill=S.INK),
            T(x - r - 10, y + 4, "Caso", size=fs, fam=S.SERIF, italic=True, fill=S.INK2, anchor="end"),
            T(x + r + 8, y + 4, "Sistema", size=fs, fam=S.SERIF, italic=True, fill=S.INK2)]


def build(params):
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs = V["W"], V["H"], V["fs"]
    M = Map(W, V["mapH"], V["lonk"], V["latk"], 1)
    P = {k: M.xy(*v) for k, v in PLACES.items()}
    sal, mad, lim, nor = P["sal"], P["mad"], P["lim"], P["nor"]
    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land(tol=.6, amin=10)
    g = [S.rect(0, 0, W, V["mapH"], fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    o.append(f'<svg x="0" y="0" width="{W}" height="{V["mapH"]}" viewBox="0 0 {W} {V["mapH"]}">' + "".join(g) + "</svg>")
    at = M.xy(-45, 30) if not ph else M.xy(-45, 24)
    o.append(T(at[0], at[1], "ATLÂNTICO", size=fs, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    pc = M.xy(-104, -26) if not ph else M.xy(-92, -22)
    if not ph:
        o.append(T(pc[0], pc[1] - 30, "PACÍFICO", size=fs, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    # 1. carreira: Salamanca -> Lima -> Madri
    bend = (.2, .12) if not ph else (.18, .12)
    car = (arc(sal, lim, bend[0], S.DIF, 2.4, heads=(0, 1), trim=(6, 8), cls="mj06-rhumb", hs=5.5)
           + arc(lim, mad, bend[1], S.DIF, 2.4, heads=(0, 1), trim=(8, 6), cls="mj06-rhumb", hs=5.5)
           + _hit(sal, lim, bend[0]) + _hit(lim, mad, bend[1]))
    o += _group("carreira", "Carreira de Solórzano: Salamanca, Lima e Conselho das Índias em Madri", car)
    # 2. método e Política Indiana (1647): Lima -> Madri, dashed, below
    mb = .3 if not ph else .26
    met = (arc(lim, mad, mb, S.DIF, 2.1, dash="6 4", heads=(0, 1), trim=(8, 7), cls="mj06-rhumb", hs=5)
           + _hit(lim, mad, mb))
    o += _group("metodo", "Método heurístico e Política Indiana (1647)", met)
    # 4. crítica externa (Grotius, 1609)
    cb = .3 if not ph else .34
    ent = (nor[0], 1.4)  # entra pela borda do quadro: a lição não situa Grotius em lugar algum
    crt = (arc(ent, lim, cb, S.CONC, 2.0, heads=(0, 1), trim=(0, 8), cls="mj06-rhumb", hs=5.5) + _hit(ent, lim, cb))
    o += _group("critica", "Contestação do domínio por Hugo Grotius (1609)", crt)

    # 3. sonda do justo título (Livro I)
    if not ph:
        bx, by, bw, bh = 16, 214, 214, 148
        sx, sy0, dy = bx + 22, by + 46, 30
    else:
        bx, by, bw, bh = 8, 346, 327, 150
        sx, sy0, dy = bx + 22, by + 40, 28
    ts = [S.rect(bx, by, bw, bh, fill=S.PAPER, stroke=S.INK2, stroke_width=.9),
          T(bx + 12, by + 20, "SONDA · JUSTO TÍTULO", size=11, fam=S.MONO, fill=S.INK2, ls="0.04em"),
          S.path(f"M{sx} {sy0}V{sy0 + 3 * dy}", fill="none", stroke=S.DIF, stroke_width=2.2, class_="mj06-rhumb"),
          S.path(f"M{sx} {sy0}V{sy0 + 3 * dy}", fill="none", stroke="transparent", stroke_width=24)]
    for i, (txt, tone) in enumerate(STOPS):
        yy = sy0 + i * dy
        ts.append(pin(sx, yy, tone, r=4.2))
        ts.append(T(sx + 14, yy + 4, txt if ph else txt.replace(" e guerra", " / guerra"), size=fs, fill=tone))
    o += _group("titulo", "Sonda do justo título no Livro I", ts)

    # places (static labels, drawn over the threads)
    if not ph:
        o += [pin(*sal, S.INK, r=4.6), pin(*mad, S.INK, r=4.4), pin(*lim, S.INK, r=5)]
        o.append(S.line(*sal, sal[0] - 30, sal[1] - 28, stroke=S.MUTED, stroke_width=.8))
        o.append(T(sal[0] - 34, sal[1] - 28, "Salamanca · 1599–1608", size=fs, anchor="end"))
        o.append(S.line(*mad, mad[0] + 18, mad[1] + 34, stroke=S.MUTED, stroke_width=.8))
        o.append(T(mad[0] + 22, mad[1] + 38, "Madri · Política Indiana (1647)", size=fs, anchor="start"))
        o.append(S.line(*lim, lim[0] + 22, lim[1] + 40, stroke=S.MUTED, stroke_width=.8))
        o.append(T(lim[0] + 26, lim[1] + 44, "Lima · 1610–1626", size=fs, anchor="start"))
        o.append(T(nor[0] - 8, 30, "Crítica externa · Grotius · 1609", size=fs, fill=S.CONC, anchor="end"))
        o += _compass(W - 110, H - 24, fs)
    else:
        o += [pin(*sal, S.INK, r=4), pin(*mad, S.INK, r=4), pin(*lim, S.INK, r=4.4)]
        o.append(T(sal[0] - 8, sal[1] - 10, "Salamanca", size=fs, anchor="end"))
        o.append(T(mad[0] + 8, mad[1] + 22, "Madri 1647", size=fs, anchor="start"))
        o.append(T(lim[0] + 9, lim[1] + 14, "Lima 1610", size=fs))
        o.append(T(nor[0] - 8, 28, "Grotius 1609", size=fs, fill=S.CONC, anchor="end"))
        o += _compass(W / 2 + 20, H - 12, fs)
    o.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, "Mapa: a carreira de Solórzano entre Salamanca, Lima e Madri, a Política Indiana, a crítica de Grotius e a sonda do justo título",
                 o).replace('role="img"', 'role="group"'), []
