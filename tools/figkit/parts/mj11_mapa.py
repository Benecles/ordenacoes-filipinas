"""Aula 11 hero: where the law came from, on a real map (Natural Earth via tools/figkit/geo, as in mj05_circuito).

Main sheet: Western Europe. Blue arrows enter Portugal from the places the lesson names (Alemanha, Prússia, Áustria,
França, Sardenha). An inset lens enlarges Portugal: Coimbra, Lisboa, the case without national law, the Lei da Boa Razão
of 18·08·1769, and the orange dashed old law (direito comum) that gives way. Three threads can be selected:
doutrina (direito natural), codigos, antigo. Everything named here is named in the lesson text.
"""
import re
from . import svg as S
from .mj05_circuito import Map, T, pin, arc, _mid

SANS, SERIF, MONO = S.SANS, S.SERIF, S.MONO

PL = dict(
    ale=(10.0, 51.0), pru=(15.5, 53.0), aus=(14.3, 47.6), fra=(2.4, 47.2), sar=(9.0, 40.1),
    coi=(-8.43, 40.21), lis=(-9.14, 38.72), caso=(-7.9, 39.55),
)

DESK = dict(W=1000, H=560, fs=13, fs2=12.5, lonk=[(-24, 0), (22, 1000)], latk=[(55, 0), (33.5, 560)],
            inset=(16, 16, 380, 300, -14.9, -6.4, 42.4, 36.9), phone=False)
PHONE = dict(W=343, H=700, fs=12, fs2=12, lonk=[(-13, 0), (27, 343)], latk=[(55, 0), (34, 286)], mapH=286,
             inset=(8, 300, 327, 392, -12.6, -5.2, 42.4, 36.9), phone=True)


def cap(x, y, s, size=12, anchor=None, fill=S.INK):
    return T(x, y, s.upper(), size=size, weight="600", anchor=anchor, fill=fill, ls=".07em")


def it(x, y, s, size=12.5, anchor=None, fill=S.INK2):
    return T(x, y, s, size=size, fam=S.SERIF, italic=True, fill=fill, anchor=anchor)


def thread(key, label, parts):
    return (f'<g data-thread="{key}" role="button" tabindex="0" aria-pressed="false" aria-label="{S.esc(label)}">'
            + "".join(parts) + "</g>")


def route(a, b, bend, tone, w=2, dash=None, trim=(6, 8), hs=6.5):
    """arc with the page's .rhumb class and a fat transparent hit path"""
    els = arc(a, b, bend, tone, w, dash=dash, heads=(0, 1), trim=trim, cls="rhumb", hs=hs)
    d = re.search(r' d="([^"]+)"', els[0]).group(1)
    return [S.path(d, fill="none", stroke="transparent", stroke_width=30)] + els


def build(params):
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2 = V["W"], V["H"], V["fs"], V["fs2"]
    mapH = V.get("mapH", H)
    M = Map(W, mapH, V["lonk"], V["latk"], 1)
    P = {k: M.xy(*v) for k, v in PL.items()}
    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    land = M.land(tol=.5 if not ph else .35, amin=4)
    g = [S.rect(0, 0, W, mapH, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=7, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round")]
    o.append(f'<svg x="0" y="0" width="{W}" height="{mapH}" viewBox="0 0 {W} {mapH}">' + "".join(g) + "</svg>")

    ix, iy, iw, ih, lon0, lon1, lat0, lat1 = V["inset"]
    I = Map(iw, ih, [(lon0, 0), (lon1, iw)], [(lat0, 0), (lat1, ih)], 1)
    Q = {k: I.xy(*PL[k]) for k in ("coi", "lis", "caso")}

    # ---- lens: Portugal on the main sheet, tied to the inset
    (ax, ay), (bx, by) = M.xy(-9.9, 42.2), M.xy(-6.0, 36.9)
    o.append(S.rect(ax, ay, bx - ax, by - ay, fill="none", stroke=S.INK, stroke_width=1.2))
    if ph:
        o.append(S.path(f"M{ax:.1f} {by:.1f}L{ix} {iy}M{bx:.1f} {by:.1f}L{ix + iw} {iy}", fill="none", stroke=S.INK2,
                        stroke_width=.9, stroke_dasharray="2 3"))
    else:
        o.append(S.path(f"M{ax:.1f} {ay:.1f}L{ix + iw} {iy + ih}M{ax:.1f} {by:.1f}L{ix + iw} {iy + ih}", fill="none",
                        stroke=S.INK2, stroke_width=.9, stroke_dasharray="2 3"))

    # ---- main sheet places and threads
    case = P["caso"]
    ale, pru, aus, fra, sar = P["ale"], P["pru"], P["aus"], P["fra"], P["sar"]
    # codes: four arrows, one thread
    codes = []
    codes += route(pru, case, -.12, S.DIF, trim=(6, 9))
    codes += route(aus, case, .12, S.DIF, trim=(6, 9))
    codes += route(fra, case, .08, S.DIF, trim=(6, 9))
    codes += route(sar, case, -.1, S.DIF, trim=(6, 9))
    for p in (pru, aus, fra, sar):
        codes.append(pin(*p, S.DIF, r=4.4))
    doutrina = route(ale, case, -.14, S.DIF, trim=(6, 9)) + [pin(*ale, S.DIF, r=4.4)]
    if not ph:
        codes += [cap(pru[0] + 10, pru[1] + 4, "Prússia", fs2), cap(aus[0] + 10, aus[1] + 4, "Áustria", fs2),
                  cap(fra[0] - 10, fra[1] - 8, "França", fs2, anchor="end"), cap(sar[0] + 10, sar[1] + 4, "Sardenha", fs2)]
        codes += [cap(500, 462, "Códigos europeus", fs), it(500, 480, "Prússia · França · Code Napoléon", fs2)]
        doutrina += [cap(ale[0], ale[1] - 52, "Alemanha", fs2, anchor="middle"),
                     cap(ale[0], ale[1] - 34, "Direito natural", fs, anchor="middle"), it(ale[0], ale[1] - 18, "Heinécio · uso moderno", fs2, anchor="middle")]
    else:
        codes += [cap(pru[0], pru[1] - 10, "Prússia", fs2, anchor="middle"), cap(aus[0], aus[1] - 10, "Áustria", fs2, anchor="middle"),
                  cap(fra[0] - 8, fra[1] + 16, "França", fs2, anchor="end"), cap(sar[0] + 8, sar[1] + 4, "Sardenha", fs2)]
        doutrina += [cap(ale[0] - 8, ale[1] - 8, "Alemanha", fs2, anchor="end")]
    o.append(thread("codigos", "Códigos europeus · Prússia, França, Áustria, Sardenha", codes))
    o.append(thread("doutrina", "Direito natural · Heinécio", doutrina))
    o.append(pin(*case, S.INK, r=4.6))
    o.append(S.circle(*case, 8.5, fill="none", stroke=S.INK, stroke_width=1.3))
    if not ph:
        o.append(cap(case[0] - 10, case[1] + 56, "Portugal", fs2, anchor="end", fill=S.INK2))
    else:
        o.append(cap(10, mapH - 18, "Portugal", fs2, fill=S.INK2))
    if not ph:
        atl = M.xy(-19.5, 46)
        o.append(T(atl[0], atl[1] + 150, "ATLÂNTICO", size=fs2, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.3em"))

    # ---- inset
    iv = [S.rect(0, 0, iw, ih, fill=S.PAPER)]
    iland = I.land(tol=.4, amin=4)
    iv.append(S.path(iland, fill="none", stroke=S.GRID, stroke_width=9, stroke_linejoin="round", opacity=.7))
    iv.append(S.path(iland, fill=S.PAPER2, stroke=S.INK2, stroke_width=.7, stroke_linejoin="round"))
    coi, lis, cs = Q["coi"], Q["lis"], Q["caso"]
    r = 4.6
    # incoming arrows from the inset's east edge
    iv_in = []
    e1, e2 = (iw + 6, cs[1] - 70), (iw + 6, cs[1] + 20)
    d_in = route(e1, cs, .08, S.DIF, trim=(0, 10)) + route(e2, cs, -.08, S.DIF, trim=(0, 10))
    # old law leaves Lisboa towards the Atlantic
    old_end = (70, 236) if not ph else (14, lis[1] + 60)
    old = route(lis, old_end, .12, S.CONC, w=2, dash="6 5", trim=(8, 2))
    old += [pin(*lis, S.CONC, r=r)]
    iv.append(thread("doutrina_i", "Direito natural", []).replace("</g>", "") .replace('data-thread="doutrina_i"', 'data-thread="doutrina"') + "".join(d_in[:len(d_in) // 2]) + "</g>")
    iv.append(thread("codigos_i", "Códigos europeus", []).replace("</g>", "").replace('data-thread="codigos_i"', 'data-thread="codigos"') + "".join(d_in[len(d_in) // 2:]) + "</g>")
    # Estatutos of 1772: Coimbra teaches
    iv.append(S.path(f"M{coi[0]:.1f} {coi[1]:.1f}Q{(coi[0] + cs[0]) / 2 + 30:.1f} {(coi[1] + cs[1]) / 2 - 10:.1f} {cs[0]:.1f} {cs[1]:.1f}",
                     fill="none", stroke=S.DIF, stroke_width=1.4, stroke_dasharray="2 4"))
    iv.append(pin(*coi, S.INK, r=r))
    iv.append(S.circle(*cs, 8.5, fill="none", stroke=S.INK, stroke_width=1.3))
    iv.append(pin(*cs, S.INK, r=3.6))
    iv.append(thread("antigo", "Desuso · erro de direito", [S.path(S.esc("") or "M0 0", fill="none")]).replace('<path d="M0 0" fill="none"/>', "").replace("</g>", "") + "".join(old) + "</g>")
    # labels (open space, halo)
    if not ph:
        iv += [cap(coi[0] - 28, coi[1] - 12, "Coimbra", fs, anchor="end"),
               it(coi[0] - 28, coi[1] + 4, "Estatutos de 1772 · ordenar por princípios", fs2, anchor="end"),
               cap(lis[0] - 22, lis[1] - 12, "Lisboa", fs, anchor="end"),
               cap(14, cs[1] + 4, "Caso sem lei pátria", fs2),
               S.path(f"M184 {cs[1]:.1f}L{cs[0] - 10:.1f} {cs[1]:.1f}", fill="none", stroke=S.INK2, stroke_width=.8),
               T(16, 66, "18·08·1769", size=fs2, fam=S.MONO, fill=S.INK2), it(16, 84, "Lei da Boa Razão", fs2, fill=S.INK)]
    else:
        iv += [T(coi[0] - 10, coi[1] - 8, "Coimbra · Estatutos de 1772", size=fs2, weight="600", anchor="end"), cap(lis[0] + 12, lis[1] + 26, "Lisboa", fs),
               cap(cs[0] + 6, cs[1] + 34, "Caso sem lei pátria", fs2, anchor="middle"),
               T(16, 36, "18·08·1769", size=fs2, fam=S.MONO, fill=S.INK2), it(16, 54, "Lei da Boa Razão", fs2, fill=S.INK)]
    if not ph:
        iv += [cap(16, 262, "Direito comum", fs), it(16, 280, "desuso · erro de direito", fs2)]
    else:
        iv += [cap(16, 94, "Direito comum", fs), it(16, 110, "desuso · erro de direito", fs2)]
    iv.append(T(iw - 10, ih - 12, "Portugal (detalhe)", size=fs2, fam=S.SERIF, fill=S.INK2, italic=True, anchor="end"))
    inner = "".join(iv)
    o.append(f'<svg x="{ix}" y="{iy}" width="{iw}" height="{ih}" viewBox="0 0 {iw} {ih}">{inner}</svg>')
    o.append(S.rect(ix, iy, iw, ih, fill="none", stroke=S.INK, stroke_width=1.6))
    o.append(S.rect(.7, .7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, "Mapa: o direito que entra em Portugal depois de 1769", o).replace('role="img"', 'role="group"', 1), []
