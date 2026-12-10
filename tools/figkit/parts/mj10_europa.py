"""Aula 10 · circulação de modelos jurídicos entre a Espanha, as Índias e a Europa (Tau Anzoátegui, pp. 9-15).

Four states on one Natural Earth sheet (house atlas manner, as in mj05_circuito): 1 the Hispanic legal science radiating to
the rest of Europe (XVI-XVII), 2 the eighteenth-century reversal with European models arriving, 3 what was received
(German models blocked, Domat imitable), 4 Domat in French reaching the Hispanic world. Only places the lesson names are
pinned (Espanha, Índias, Europa Central); French and German lines enter from the frame edge as arrows, never from a named
city. New elements carry mj10-draw / mj10-in (played by the page CSS when the panel turns on).
"""
import math
from . import svg as S
from .mj05_circuito import T, pin, _mid
from ..mj_atlas import Frame


def arc(a, b, bend, tone, w=2.4, dash=None, heads=(0, 1), trim=(6, 6), cls="", hs=6.5, opacity=None, hcls="", bar=False):
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1) or 1
    c = ((x1 + x2) / 2 - (y2 - y1) / d * bend * d, (y1 + y2) / 2 + (x2 - x1) / d * bend * d)

    def mv(p, q, k):
        L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1
        return (p[0] + (q[0] - p[0]) / L * k, p[1] + (q[1] - p[1]) / L * k)
    s, e = mv(a, c, trim[0]), mv(b, c, trim[1])
    kw = dict(fill="none", stroke=tone, stroke_width=w, stroke_linecap="round" if dash else None, opacity=opacity)
    if cls:
        kw["class_"] = cls
    if dash:
        kw["stroke_dasharray"] = dash
    elif cls and "mj10-draw" in cls:
        kw["pathLength"] = "1"
        kw["stroke_dasharray"] = "1"
    out = [S.path(f"M{s[0]:.1f} {s[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {e[0]:.1f} {e[1]:.1f}", **kw)]
    for end, frm, on in ((e, c, heads[1]), (s, c, heads[0])):
        if not on:
            continue
        L = math.hypot(end[0] - frm[0], end[1] - frm[1]) or 1
        ux, uy = (end[0] - frm[0]) / L, (end[1] - frm[1]) / L
        hk = dict(fill="none", stroke=tone, stroke_width=w, stroke_linecap="round", stroke_linejoin="round", opacity=opacity)
        if hcls:
            hk["class_"] = hcls
        if bar and end is e:
            p1 = (end[0] - uy * hs * 1.3, end[1] + ux * hs * 1.3)
            p2 = (end[0] + uy * hs * 1.3, end[1] - ux * hs * 1.3)
            out.append(S.path(f"M{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}", **hk))
            continue
        h1 = (end[0] - ux * hs * 1.6 - uy * hs, end[1] - uy * hs * 1.6 + ux * hs)
        h2 = (end[0] - ux * hs * 1.6 + uy * hs, end[1] - uy * hs * 1.6 - ux * hs)
        out.append(S.path(f"M{h1[0]:.1f} {h1[1]:.1f}L{end[0]:.1f} {end[1]:.1f}L{h2[0]:.1f} {h2[1]:.1f}", **hk))
    return out


DESK = dict(W=640, H=350, fs=13, fs2=12.5, r=4.6, center=8, latc=46, scale=8.0)
PHONE = dict(W=343, H=440, fs=12.5, fs2=12, r=4.2, center=8, latc=46, scale=6.0)


TITLE = {1: "1 · IRRADIAÇÃO HISPÂNICA", 2: "2 · MODELOS EUROPEUS", 3: "3 · O QUE FOI RECEBIDO", 4: "4 · DOMAT EM FRANCÊS"}
ARIA = {
    1: "Mapa: a ciência jurídica da Espanha e das Índias, nos séculos XVI e XVII, irradia-se para o resto da Europa",
    2: "Mapa: no século XVIII, modelos de Pufendorf, Leibniz e Domat chegam à Espanha vindos da Europa",
    3: "Mapa: o direito natural germânico, de Leibniz e Wolff, é barrado pela abstração; Domat, pelo francês, é imitável",
    4: "Mapa: o sistema de Domat, em traduções castelhanas e em francês, circula pelo mundo hispânico, Espanha e Índias, na segunda metade do século XVIII",
}


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, r = V["W"], V["H"], V["fs"], V["fs2"], V["r"]
    M = Frame(W, H, V["center"], V["latc"], V["scale"])
    sp = M.xy(-4, 40.2)
    ce = M.xy(10, 50.5)
    ind = (3, sp[1] - 4) if not ph else (3, sp[1] + 24)
    out = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land(tol=.45)
    landpath = "".join(land.values())
    out.append(f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="0 0 {W} {H}" overflow="hidden"><path d="{landpath}" fill="none" stroke="{S.GRID}" stroke-width="7" stroke-linejoin="round" opacity=".7"/><path d="{landpath}" fill="{S.PAPER2}" stroke="{S.INK2}" stroke-width=".6" stroke-linejoin="round"/></svg>')
    out.append(T(12, 22, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    atl = (96, 170) if not ph else (62, 410)
    out.append(T(atl[0], atl[1], "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))
    D = lambda n: f"mj10-draw mj10-d{n}"
    I = lambda n: f"mj10-in mj10-d{n}"
    if not ph:
        eu_tip = M.xy(24, 53.5)
        top1, top2, ty = (W, 175), (W, 222), 46
    else:
        eu_tip = M.xy(24, 53.5)
        top1, top2, ty = (W, 195), (W, 232), 56
    op_old = .3
    dom = (300, 0) if not ph else (190, 0)   # Domat enters from the north frame edge, over France
    L = lambda x, y, t, **k: out.append(T(x, y, t, size=k.pop("size", fs2), fam=S.SERIF, italic=True, **k))
    # Indias (a named region, drawn as a ghost pin) and Espanha
    if state in (1, 4):
        out.append(T(10, ind[1] + 20, "← Índias", size=fs, weight="600"))
    out.append(pin(*sp, S.INK, r=r))
    if ph:
        out.append(T(sp[0] - 8, sp[1] - 10, "Espanha", size=fs, weight="600", anchor="end"))
    else:
        out.append(T(sp[0] - 10, sp[1] + 22, "Espanha", size=fs, weight="600", anchor="end"))

    if state == 1:
        out += arc(sp, ind, .16, S.INK2, 1.6, dash="5 4", heads=(0, 1), trim=(9, 2))
        lab = (92, ind[1] + 40) if not ph else (88, ind[1] + 40)
        L(lab[0], lab[1], "séculos XVI e XVII", fill=S.INK2, anchor="middle")
        out += arc(sp, eu_tip, -.2, S.DIF, 2.8, heads=(0, 1), trim=(8, 4), cls=D(1), hcls=I(3))
        out.append(pin(*eu_tip, S.DIF, r=r, ghost=True))
        out.append(T(eu_tip[0] - 6, eu_tip[1] - 12, "resto da Europa", size=fs, weight="600", anchor="end"))
        L(eu_tip[0] - 6, eu_tip[1] + 22, "se irradiou", fill=S.DIF, anchor="end")
    else:
        out += arc(sp, eu_tip, -.2, S.DIF, 1.6, heads=(0, 1), trim=(8, 4), opacity=op_old)
        out.append(pin(*eu_tip, S.DIF, r=r, ghost=True))
    if state >= 2:
        out.append(pin(*ce, S.INK2, r=r, ghost=True))
        cax, can = (ce[0], "middle") if not ph else (W - 10, "end")
        out.append(T(cax, ce[1] - 30, "Europa Central", size=fs, weight="600", anchor=can))
    if state == 2:
        out += arc(ce, sp, -.2, S.INK, 2.6, trim=(8, 8), cls=D(1), hcls=I(3))
        out += arc(dom, sp, .2, S.INK, 2.6, trim=(0, 8), cls=D(2), hcls=I(3))
        L(cax, ce[1] - 15, "Pufendorf · Leibniz", fill=S.INK2, anchor=can)
        out.append(T(dom[0] + 12, dom[1] + 40, "Domat", size=fs, weight="600"))
        n = (W - 12, H - 40)
        L(n[0], n[1], "século XVIII", fill=S.INK2, anchor="end")
        L(n[0], n[1] + 16, "escassez de obras hispânicas", fill=S.INK2, anchor="end")
        L(n[0], n[1] + 32, "de plano sistemático", fill=S.INK2, anchor="end")
    if state == 3:
        stop = (sp[0] + (50 if not ph else 42), sp[1] - (46 if not ph else 56))
        out += arc(ce, stop, -.1, S.CONC, 2.4, trim=(8, 4), cls=D(1), hcls=I(3), bar=True)
        L(cax, ce[1] - 15, "Leibniz 1667 · Wolff 1748", fill=S.CONC, anchor=can)
        L(stop[0] + 10, stop[1] + 8, "abstração e", fill=S.CONC)   # east of the bar: Domat's arc comes down the west side
        L(stop[0] + 10, stop[1] + 23, "heterodoxia", fill=S.CONC)
        out += arc(top1, sp, -.12 if not ph else -.12, S.INK, 2.6, trim=(0, 8), cls=D(2), hcls=I(3))
        out += arc(dom, sp, .2, S.INK, 2.6, trim=(0, 8), cls=D(3), hcls=I(4))
        out.append(T(W - 10, top1[1] - (44 if not ph else 70), "Pufendorf", size=fs, weight="600", anchor="end"))
        L(W - 10, top1[1] - (29 if not ph else 55), "versão francesa", fill=S.INK2, anchor="end")
        L(W - 10, top1[1] - (14 if not ph else 40), "de Barbeyrac", fill=S.INK2, anchor="end")
        out.append(T(dom[0] + 12, dom[1] + 40, "Domat", size=fs, weight="600"))
        L(dom[0] + 12, dom[1] + 55, "plano imitável", fill=S.INK2)
    if state == 4:
        stop = (sp[0] + (50 if not ph else 42), sp[1] - (46 if not ph else 56))
        out += arc(ce, stop, -.1, S.CONC, 1.4, trim=(8, 4), opacity=op_old, bar=True)
        out += arc(dom, sp, .2, S.INK, 2.6, trim=(0, 8))
        out += arc(sp, ind, .16, S.DIF, 2.8, heads=(0, 1), trim=(8, 2), cls=D(1), hcls=I(3))
        out.append(T(dom[0] + 12, dom[1] + 40, "Domat", size=fs, weight="600"))
        L(dom[0] + 12, dom[1] + 55, "em francês", fill=S.INK2)
        mw = (130, ind[1] + 44) if not ph else (115, ind[1] + 44)
        L(mw[0], mw[1], "traduções castelhanas", fill=S.DIF, anchor="middle")
        L(mw[0], mw[1] + 15, "segunda metade do século XVIII", fill=S.DIF, anchor="middle")
        out.append(T(sp[0] - 14, sp[1] - (26 if not ph else 28), "mundo hispânico", size=fs, weight="600", fill=S.DIF, anchor="end"))
        n = (W - 12, H - 24)
        L(n[0], n[1], "1700 · Portocarrero: a estima", fill=S.INK2, anchor="end")
        L(n[0], n[1] + 16, "por uma fita estrangeira", fill=S.INK2, anchor="end")
    out.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], out), []
