"""Carta da travessia de 1769. O leitor segue o rumo firme até o foro ou
o rumo interrompido até o limite do programa pombalino.
"""
from . import svg as S
from .mj12_marear import inset, label, rose


def routes(origin, fork, ends, variant):
    ox, oy = origin
    fx, fy = fork
    (ax, ay), (bx, by) = ends
    if variant == 2:
        return "", (
            f"M{ox} {oy} Q{ax} {oy} {ax} {ay}",
            f"M{ox} {oy} Q{bx} {oy} {bx} {by}",
        )
    if variant == 3:
        return f"M{ox} {oy} L{fx} {fy}", (
            f"M{fx} {fy} H{ax} V{ay}",
            f"M{fx} {fy} V{by} H{bx}",
        )
    return f"M{ox} {oy} L{fx} {fy}", (
        f"M{fx} {fy} L{ax} {ay}",
        f"M{fx} {fy} L{bx} {by}",
    )


def build(params):
    variant = params.get("variant", 1)
    portrait = params.get("portrait", False)
    label_size = 16 if portrait else 12
    if portrait:
        w, h = 320, 303
        art = [inset(234, 5, 84, 80, "651 38 84 80"),
               inset(0, 188, 68, 55, "448 389 68 55")]
        origin, fork = (239, 61), (123, 132)
        ends = ((85, 191), (177, 262))
        local_labels = ((71, 73, "Lisboa · 1769"), (20, 175, "Brasil"))
        compass = (268, 151, 16)
    else:
        w, h = 1000, 252
        art = []
        origin, fork = (852, 93), (504, 136)
        ends = ((317, 90), (352, 209))
        local_labels = ((756, 73, "Lisboa · 1769"), (169, 61, "Brasil"))
        compass = (602, 183, 21)

    trunk, branches = routes(origin, fork, ends, variant)
    if trunk:
        art.append(S.path(trunk, fill="none", stroke=S.INK, stroke_width=1))
        art.append(S.circle(*fork, 3, fill=S.PAPER, stroke=S.INK))
    art.extend(rose(*compass))
    x, y, radius = compass
    art.extend((
        label(x, y - radius - 8, "SISTEMA", anchor="middle", size=label_size),
        label(x, y + radius + 18, "CASO", anchor="middle", size=label_size),
        S.circle(*origin, 5, fill=S.PAPER, stroke=S.INK, stroke_width=1.5),
    ))
    art.extend(label(x, y, value, size=label_size) for x, y, value in local_labels)

    destinations = (
        ("lei", "c4", "Lei no foro", "fontes já usadas", S.DIF),
        ("programa", "c2", "Programa de Pombal", "alcance limitado", S.CONC),
    )
    for (x, y), path, (key, target, title, gloss, tone) in zip(ends, branches, destinations):
        anchor = "start" if portrait and key == "lei" else "end"
        label_x = x + 12 if anchor == "start" else x - 12
        art.append(f'<a href="#{target}" tabindex="0" data-thread="{key}" aria-label="{title} · {gloss}">')
        art.append(S.circle(x, y, 23, fill=S.PAPER, fill_opacity=0, pointer_events="all"))
        art.append(S.path(path, fill="none", stroke=tone, stroke_width=14,
                          stroke_opacity=0, pointer_events="stroke"))
        art.append(S.path(path, fill="none", stroke=tone, stroke_width=2,
                          stroke_dasharray="5 5" if key == "programa" else None,
                          class_="rota12-rumo"))
        art.append(S.circle(x, y, 5, fill=S.PAPER, stroke=tone, stroke_width=1.5))
        art.append(label(label_x, y - 7, title, anchor=anchor, size=label_size))
        art.append(label(label_x, y + 16, gloss, italic=True, anchor=anchor,
                         fill=tone, size=label_size))
        art.append("</a>")

    if not portrait:
        # These clipped coastlines occupy the margins outside the routes and labels.
        art.extend((inset(5, 39, 152, 208, "376 328 171 234"),
                    inset(855, 6, 143, 165, "639 1 143 165")))

    chart = S.svg(w, h, "Travessia da Lei da Boa Razão", art)
    return chart.replace('role="img"', 'role="group"', 1), []
