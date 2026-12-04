"""Aula 07 hero: the coast of the written law and the water of custom.

Object: a plan-view sea chart. Land is the written law; the sea is custom. Four bays cut into the land
(Lima, Don, Beruti, Salta) with a port at each head. Under the reader's hand (a three-stop dial) the code
lays a ruled orange line across the coast, the bays drown into dotted ghosts, and two blue channels
(Gény, Altamira) breach the wall again. Layers: a0 = before the code, a1 = code and after, a2 = return.
Coordinates are (u along the coast, v seaward of it; negative v is land); `project` places them."""
import math

from . import svg as S

CASES = (  # key, name, date, tone, u, bay depth
    ("lima", "Lima", "1685", S.CONC, 170, 100),
    ("don", "Don", "1777", S.INK, 440, 108),
    ("beruti", "Beruti", "1790", S.DIF, 600, 94),
    ("salta", "Salta", "1806", S.DIF, 850, 104),
)
CHANNELS = (("geny", "Gény", "direito vigente", 305), ("altamira", "Altamira", "direito vivido", 722))
WALL_V = -6
BAY_W = 46


def bay(u, k=1.0):
    return sum(k * d * math.exp(-((u - cu) / BAY_W) ** 4) for _, _, _, _, cu, d in CASES)


def wig(u):
    return 8 * math.sin(u / 70) + 5 * math.sin(u / 31 + 1)


def coast_v(u):
    return wig(u) - bay(u)


def thread(key, name):
    return (f'<g class="mj07-thread" data-thread="{key}" data-fio="{key}" data-lk="{key}" '
            f'tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(name)}">')


def pen(d, tone=S.INK, w=1, **kw):
    return S.path(d, fill="none", stroke=tone, stroke_width=w, **kw)


def poly(points):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)


def layer(cls):
    return f'<g class="mj07-lay {cls}">'


def txt(x, y, s, size=12, italic=False, anchor=None, tone=S.INK, halo=False):
    fam = S.SERIF if italic else S.SANS
    kw = {"stroke": S.PAPER, "stroke_width": 4, "paint_order": "stroke"} if halo else {}
    return S.text(x, y, s, size=size, family=fam, font_style="italic" if italic else None,
                  anchor=anchor, fill=tone, **kw)


def case_label(x, y, name, date, size, anchor):
    label = txt(x, y, name, size, anchor=anchor)
    return label.replace("</text>", f' <tspan {S.attrs(font_family=S.MONO)}>{S.esc(date)}</tspan></text>')


def rose(cx, cy, r):
    """Compass rose with two poles; the needle sits toward caso."""
    return [S.circle(cx, cy, r, fill="none", stroke=S.MUTED, stroke_width=1),
            pen(f"M{cx-r-6},{cy} H{cx+r+6} M{cx},{cy-r-6} V{cy+r+6}", S.MUTED),
            S.path(f"M{cx-r-2},{cy} L{cx},{cy-5} L{cx+4},{cy} L{cx},{cy+5} Z", fill=S.INK),
            pen(f"M{cx},{cy} L{cx+r-3},{cy}", S.INK, 1)]


def land_hatch(project, vfun, cls, step=11.0):
    """Shore hatching: ticks leave the coast on the land side, evenly spaced along its length."""
    out = [layer(cls)]
    acc, prev = step, None
    for u in range(4, 1000, 2):
        x, y = project(u, vfun(u))
        if prev is not None:
            acc += math.hypot(x - prev[0], y - prev[1])
        prev = (x, y)
        if acc < step:
            continue
        acc = 0
        lx, ly = project(u, vfun(u) - 1)
        nx, ny = lx - x, ly - y
        k = 9 / (math.hypot(nx, ny) or 1)
        out.append(S.line(x, y, x + nx * k, y + ny * k, stroke=S.MUTED, stroke_width=1, opacity=.6))
    out.append("</g>")
    return out


def land(project, vfun, cls):
    """The written law as land: a wash of the darker paper between the coast and the far edge."""
    top = [project(u, vfun(u)) for u in range(0, 1001, 5)]
    far = [project(1000, -150), project(0, -150)]
    return [layer(cls), S.path(poly(top + far) + " Z", fill=S.GRID, stroke="none", opacity=.3), "</g>"]


def survey(project, portrait):
    out = []
    # sea: contours under the coast, then the nested depth lines inside each bay
    out += land(project, coast_v, "a0")
    out += land(project, lambda u: WALL_V, "a1")
    out.append(layer("all"))
    for d in (70, 116, 166, 218):
        pts = [project(u, d + 6 * math.sin(u / 53 + d)) for u in range(0, 1001, 14)]
        out.append(pen(poly(pts), S.MUTED, .8, opacity=.55))
    out.append("</g>")
    out.append(layer("a0"))
    out.append(pen(poly([project(u, coast_v(u)) for u in range(0, 1001, 5)]), S.INK, 2))
    for _, _, _, _, cu, d in CASES:  # waterlines inside each bay: the sea reaches into the land
        for k in (.62, .3):
            pts = [project(cu + t, wig(cu) - k * d + 2 * math.sin(t / 5 + k * 9)) for t in range(-26, 27, 4)]
            out.append(pen(poly(pts), S.MUTED, .8, opacity=.75))
    out.append("</g>")
    out += land_hatch(project, coast_v, "a0")
    # after the code: the old coast stays as a dotted ghost, the ruled wall takes its place
    out.append(layer("a1"))
    out.append(pen(poly([project(u, coast_v(u)) for u in range(0, 1001, 5)]), S.MUTED, 1,
                   stroke_dasharray="2 4", opacity=.9))
    out.append("</g>")
    out += land_hatch(project, lambda u: WALL_V, "a1")
    out.append(layer("a1"))
    gaps = [(g - 14, g + 14) for *_, g in CHANNELS]
    span = [(0, gaps[0][0]), (gaps[0][1], gaps[1][0]), (gaps[1][1], 1000)]
    out.append(thread("codigo", "Código; Gény e Altamira"))
    for a, b in span:
        out.append(pen(poly([project(a, WALL_V), project(b, WALL_V)]), S.CONC, 2))
    for u in range(14, 1000, 32):
        if any(a - 6 < u < b + 6 for a, b in gaps):
            continue
        out.append(S.line(*project(u, WALL_V - 2), *project(u, WALL_V + 7), stroke=S.CONC, stroke_width=1))
    out.append(S.circle(*project(500, WALL_V + 10), 40, fill="transparent", stroke="none"))
    out.append("</g></g>")
    # return: two blue channels breach the wall
    out.append(layer("a2"))
    out.append(thread("codigo", "Código; Gény e Altamira"))
    for key, name, gloss, cu in CHANNELS:
        side = [(-16, .55), (16, .55)]
        for off, op in side:
            pts = [project(cu + off + 2 * math.sin(v / 17), v) for v in range(-30, 176, 8)]
            out.append(pen(poly(pts), S.MUTED, .8, opacity=.7))
        pts = [project(cu + 3 * math.sin(v / 17), v) for v in range(-56, 176, 6)]
        out.append(pen(poly(pts), S.DIF, 2))
        out.append(S.circle(*project(cu, -56), 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.5))
        out.append(S.circle(*project(cu, 60), 36, fill="transparent", stroke="none"))
    out.append("</g></g>")
    # the four ports, always present
    for key, name, date, tone, u, depth in CASES:
        out.append(layer("all"))
        out.append(thread(key, f"{name} {date}"))
        hx, hy = project(u, wig(u) - depth)
        out.append(S.circle(hx, hy, 5, fill=S.PAPER, stroke=tone, stroke_width=1.8))
        out.append(S.circle(hx, hy, 24, fill="transparent", stroke="none"))
        out.append("</g></g>")
    return out


def hero():
    W, H = 1000, 440

    def project(u, v):
        return 40 + u * .92, 180 + v

    out = survey(project, False)
    for key, name, date, tone, u, depth in CASES:
        hx, hy = project(u, wig(u) - depth)
        out.append(layer("all"))
        out.append(S.line(hx, hy - 8, hx, hy - 30, stroke=tone, stroke_width=1))
        out.append(case_label(hx, hy - 38, name, date, 12, "middle"))
        out.append("</g>")
    out.append(txt(40, 40, "LEI ESCRITA", 12))
    out.append(S.line(40, 48, 40, 78, stroke=S.MUTED, stroke_width=1))
    out.append(txt(40, 410, "costume", 12, italic=True))
    out.append(S.line(40, 366, 40, 394, stroke=S.MUTED, stroke_width=1))
    out.append(layer("a1"))
    x, y = project(978, -52)
    out.append(txt(x, y, "codificação", 12, italic=True, anchor="end", tone=S.CONC))
    out.append(S.line(x - 6, y + 6, x - 6, y + 30, stroke=S.CONC, stroke_width=1))
    out.append("</g>")
    out.append(layer("a2"))
    for key, name, gloss, cu in CHANNELS:
        x, y = project(cu, 190)
        out.append(txt(x, y, name, 12, anchor="middle", halo=True))
        out.append(txt(x, y + 17, gloss, 12, italic=True, anchor="middle", tone=S.DIF, halo=True))
    out.append("</g>")
    out += rose(900, 372, 22)
    out.append(txt(900, 418, "caso ↔ sistema", 12, italic=True, anchor="middle"))
    return S.svg(W, H, "Carta: a costa da lei escrita e a água do costume", out).replace('role="img"', 'role="group"')


def phone():
    W, H = 340, 600

    def project(u, v):
        return 196 + v * .62, 28 + u * .55

    out = survey(project, True)
    for key, name, date, tone, u, depth in CASES:
        hx, hy = project(u, wig(u) - depth)
        out.append(layer("all"))
        out.append(S.line(hx - 8, hy, 108, hy, stroke=tone, stroke_width=1))
        out.append(case_label(104, hy - 6, name, date, 13, "end"))
        out.append("</g>")
    out.append(txt(14, 18, "LEI ESCRITA", 12))
    out.append(txt(326, 18, "costume", 13, italic=True, anchor="end"))
    out.append(layer("a1"))
    x, y = project(978, -30)
    out.append(txt(x - 20, y + 4, "codificação", 13, italic=True, anchor="end", tone=S.CONC))
    out.append("</g>")
    out.append(layer("a2"))
    for key, name, gloss, cu in CHANNELS:
        y = project(cu, 0)[1]
        out.append(txt(332, y - 25, name, 13, anchor="end", halo=True))
        out.append(txt(332, y - 10, gloss, 13, italic=True, anchor="end", tone=S.DIF, halo=True))
    out.append("</g>")
    out += rose(286, 556, 20)
    out.append(txt(286, 592, "caso ↔ sistema", 13, italic=True, anchor="middle"))
    return S.svg(W, H, "Carta: a costa da lei escrita e a água do costume", out).replace('role="img"', 'role="group"')


def build(params):
    return (phone() if params.get("portrait") else hero()), []
