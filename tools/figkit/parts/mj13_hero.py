"""Hero for Aula 13 (winner of three studies; v1 section, v3 extent rules were dropped).
Object: a portolan close-up of the German lands. Three ports (Áustria, Prússia, territórios do novo código).
Under the reader's hand: hover/focus a rhumb and it thickens; each links to the passage it carries.
Forms: blue 2px = the science (shared sources) that reaches every port; orange 2px = the code, which reaches one
territory and stops at a T-mark; hairlines = coast, soundings, grid."""
from . import svg as S

W = 1000


def trace(key, target, route, label, ink, parts):
    return "".join([
        f'<a href="#{target}" data-thread="{key}" tabindex="0" aria-label="{label}">',
        S.path(route, fill="none", stroke=S.PAPER, stroke_width=40, opacity=0, pointer_events="stroke"),
        S.path(route, fill="none", stroke=ink, stroke_width=2, class_="rhumb"),
        *parts, '</a>'])


def lab(x, y, s, size=13, anchor="middle", ital=False, fill=S.INK, w=None):
    return S.text(x, y, s, size=size, family=S.SERIF if ital else S.SANS, font_style="italic" if ital else None,
                  fill=fill, anchor=anchor, weight=w)


def port(x, y, name, dy=-18):
    return [S.circle(x, y, 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6, pointer_events="none"),
            lab(x, y + dy, name.upper(), 12.25, w="600")]


def rose(x, y, r=34):
    return [S.circle(x, y, r, fill="none", stroke=S.GRID),
            S.circle(x, y, r * .55, fill="none", stroke=S.GRID, stroke_width=.55),
            S.path(f"M{x} {y-r-9} l5 {r+2} {r-2} 5 -{r-2} 5 -5 {r+2} -5 -{r+2} -{r-2} -5 {r-2} -5 Z",
                   fill=S.PAPER, stroke=S.INK2, stroke_width=1),
            S.path(f"M{x} {y-r-9} l5 {r+2} -5 5 Z", fill=S.INK),
            lab(x, y - r - 17, "SISTEMA", 12.25), lab(x, y + r + 24, "CASO", 12.25)]


def coast(d):
    return S.path(d, fill="none", stroke=S.INK2, stroke_width=1)


def grid(h):
    return [S.line(0, 0, W, h, stroke=S.GRID, stroke_width=.55), S.line(0, h, W, 0, stroke=S.GRID, stroke_width=.55)]


def v2():
    """Fan: one origin of sources, a blue rhumb to every port on the coast; the code's one orange rhumb reaches
    a single territory. Hover or focus a rhumb: it thickens and links to the passage it carries."""
    H = 400
    o = (170, 170)
    a, p, n = (700, 90), (730, 200), (700, 320)
    out = grid(H) + [
        coast("M690 12 Q660 50 700 90 T730 200 T700 320 T720 392"),
        *rose(920, 90, 30)]
    for t in (a, p, n):
        out.append(S.path(f"M{t[0]+8} {t[1]} L{t[0]+170} {t[1]+10}", fill="none", stroke=S.GRID, stroke_width=.55))
    fan = " ".join(f"M{o[0]} {o[1]} L{t[0]} {t[1]}" for t in (a, p, n))
    out.append(trace("ciencia", "elemento-comum", fan, "Ciência · Savigny", S.DIF,
                     [lab(330, 118, "Ciência · Savigny", 14, ital=True, fill=S.DIF)]))
    c = (230, 350)
    out.append(trace("codigo", "vocacao", f"M{c[0]} {c[1]} L{n[0]} {n[1]}", "Código · Thibaut", S.CONC,
                     [lab(c[0] - 12, c[1] + 28, "Código · Thibaut", 14, ital=True, fill=S.CONC, anchor="start")]))
    out.append(S.circle(*o, 6, fill=S.PAPER, stroke=S.DIF, stroke_width=2, pointer_events="none"))
    out.append(lab(o[0], o[1] - 20, "FONTES COMUNS", 12.25, w="600"))
    out.append(S.circle(*c, 5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8, pointer_events="none"))
    for pt, nm in ((a, "Áustria"), (p, "Prússia"), (n, "Territórios do novo código")):
        out += [S.circle(pt[0], pt[1], 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6, pointer_events="none"),
                lab(pt[0] + 16, pt[1] + 4, nm.upper(), 12.25, anchor="start", w="600")]
    return H, out


def build(params):
    H, out = v2()
    return S.svg(W, H, "A extensão da ciência e do código nos territórios alemães", out).replace(
        'role="img"', 'role="group"', 1), []
