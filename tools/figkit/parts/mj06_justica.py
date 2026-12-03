"""Escala aninhada dos três sentidos de justiça em Solórzano segundo Tau Anzoátegui (Cap. 3).

Object: three nested graduated arcs rising from a common baseline ([data-jmark="0..2"]) representing
the three layers of Solórzano's justice vocabulary (virtue/social order, distributive/commutative,
and pragmatic legal decision), separated by an orange limit bar from rejected liberal anachronism.
Under the reader's hand: hover/focus/click each arc to inspect its role in Book I.
"""
from . import svg as S
from .mj02_portulano import line, path, label, port


def _jmark_group(idx, title, items):
    return [
        f'<g data-jmark="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(title)}">',
        *items,
        "</g>",
    ]


def _desktop():
    w, h = 840, 310
    cx, cy = 196, 240
    out = [
        line(36, cy, 808, cy, S.GRID, 1.0),
        # Right-hand orange limit line at x=608, well clear of middle labels (max x <= 562)
        line(608, 56, 608, cy, S.CONC, 2.2),
        line(598, 56, 618, 56, S.CONC, 1.8),
        label(624, 78, "ANACRONISMO RECUSADO", size=12.5, tone=S.CONC),
        label(624, 102, "Estado Liberal", kind="gloss", size=13, tone=S.CONC),
        label(624, 126, "não cabe na obra:", size=12.5, tone=S.INK2),
        label(624, 148, "mescla escolástica", kind="gloss", size=12.5, tone=S.INK2),
        label(624, 170, "e humanista", kind="gloss", size=12.5, tone=S.INK2),
    ]

    # 0: Outer arc — virtude e fundamento da ordem social
    r0 = 152
    out += _jmark_group(0, "Sentido 1: justiça como virtude e ordem social", [
        path(f"M{cx-r0},{cy} A{r0},{r0} 0 0 1 {cx+r0},{cy}", S.INK, 1.8),
        path(f"M{cx-r0},{cy} A{r0},{r0} 0 0 1 {cx+r0},{cy}", "transparent", 22),
        port(cx, cy - r0, S.INK, 4.2),
        line(cx, cy - r0, 372, 66, S.MUTED, 0.9),
        label(380, 66, "1 · VIRTUDE E ORDEM SOCIAL", size=12.5, tone=S.INK),
        label(380, 86, "fundamento geral (não pessoal)", kind="gloss", size=12.5, tone=S.INK2),
    ])

    # 1: Middle arc — distributiva e comutativa (aristotélico-tomista)
    r1 = 104
    out += _jmark_group(1, "Sentido 2: justiça distributiva e comutativa", [
        path(f"M{cx-r1},{cy} A{r1},{r1} 0 0 1 {cx+r1},{cy}", S.INK2, 2.0),
        path(f"M{cx-r1},{cy} A{r1},{r1} 0 0 1 {cx+r1},{cy}", "transparent", 22),
        port(cx, cy - r1, S.INK2, 4.2),
        line(cx, cy - r1, 372, 118, S.MUTED, 0.9),
        label(380, 118, "2 · DISTRIBUTIVA / COMUTATIVA", size=12.5, tone=S.INK),
        label(380, 138, "matriz aristotélico-tomista", kind="gloss", size=12.5, tone=S.INK2),
    ])

    # 2: Inner blue core arc — sentido pragmático (o justo estabelecido pelo direito)
    r2 = 58
    out += _jmark_group(2, "Sentido 3: sentido pragmático nas controvérsias", [
        path(f"M{cx-r2},{cy} A{r2},{r2} 0 0 1 {cx+r2},{cy}", S.DIF, 2.6),
        path(f"M{cx-r2},{cy} A{r2},{r2} 0 0 1 {cx+r2},{cy}", "transparent", 24),
        port(cx, cy - r2, S.DIF, 4.5),
        line(cx, cy - r2, 372, 170, S.DIF, 1.0),
        label(380, 170, "3 · SENTIDO PRAGMÁTICO", size=12.5, tone=S.DIF),
        label(380, 190, "solução material pelo direito", kind="gloss", size=12.5, tone=S.DIF),
    ])

    out.append(label(cx, 278, "três camadas · do fundamento ao caso", kind="gloss", anchor="middle", size=12.5, tone=S.MUTED))
    return S.svg(w, h, "Escala aninhada dos três sentidos de justiça em Solórzano", out).replace('role="img"', 'role="group"')


def _portrait():
    w, h = 350, 395
    cx, cy = 175, 196
    out = [line(24, cy, 326, cy, S.GRID, 1.0)]

    arcs = [
        (0, 132, S.INK, "1 · Virtude e ordem social"),
        (1, 92, S.INK2, "2 · Distributiva e comutativa"),
        (2, 54, S.DIF, "3 · Sentido pragmático (decisão)"),
    ]
    label_ys = [238, 272, 306]
    for (idx, rad, tone, txt), ly in zip(arcs, label_ys):
        out += _jmark_group(idx, txt, [
            path(f"M{cx-rad},{cy} A{rad},{rad} 0 0 1 {cx+rad},{cy}", tone, 2.2 if idx == 2 else 1.8),
            path(f"M{cx-rad},{cy} A{rad},{rad} 0 0 1 {cx+rad},{cy}", "transparent", 22),
            port(cx, cy - rad, tone, 4.0),
            port(36, ly - 4, tone, 4.0),
            label(50, ly, txt, size=12.5, tone=tone),
        ])

    out += [
        line(28, 340, 322, 340, S.CONC, 2.0),
        label(175, 368, "Limite: sem Estado Liberal anacrônico", kind="gloss", anchor="middle", size=12.5, tone=S.CONC),
    ]
    return S.svg(w, h, "Três sentidos de justiça em Solórzano (telefone)", out).replace('role="img"', 'role="group"')


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
