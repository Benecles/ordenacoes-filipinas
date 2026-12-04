"""Prancha dos travões ao Humanismo jurídico em Portugal (§16).

mode: travoes — três vetores humanistas encontram três travões estruturais
portugueses e desviam para o compromisso dos "comentadores iluminados".
"""
from . import svg as S


def line(x1, y1, x2, y2, tone=S.INK, weight=1, **kw):
    return S.line(x1, y1, x2, y2, stroke=tone, stroke_width=weight, **kw)


def path(d, tone=S.INK, weight=1, **kw):
    return S.path(d, fill="none", stroke=tone, stroke_width=weight, **kw)


def label(x, y, value, *, kind="place", tone=S.INK, anchor=None, size=14.5):
    family = {"place": S.SANS, "gloss": S.SERIF, "date": S.MONO}[kind]
    return S.text(
        x, y, value, size=size, family=family, fill=tone, anchor=anchor,
        font_style="italic" if kind == "gloss" else None,
        weight="600" if kind == "place" and size >= 15 else None,
    )


def port(x, y, tone=S.INK, radius=4.5):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=tone, stroke_width=1.6)


ROWS = [
    (
        "1. Depuração histórico-filológica",
        "ius quo utebantur Romani",
        "Direito romano vigente",
        "Caldeira: não mudar sílaba",
        "Textualismo (Regimento 1539)",
    ),
    (
        "2. Repúdio à opinio communis",
        "Pinhel: contar vs ponderar",
        "Sem freio substituto",
        "insegurança no foro",
        "Divórcio escola / foro",
    ),
    (
        "3. Livre exame sola ratione",
        "H. Rodrigues · libere philosophari",
        "Falta de dialética",
        "Morais · Elescano (dialética)",
        "Comentadores iluminados",
    ),
]


def _desktop():
    w, h = 820, 308
    out = [
        label(24, 26, "PROPOSTA HUMANISTA", kind="date", size=13, tone=S.DIF),
        label(332, 26, "TRAVÃO LOCAL", kind="date", size=13, tone=S.CONC),
        label(796, 26, "COMPROMISSO PORTUGUÊS", kind="date", anchor="end", size=13, tone=S.INK2),
        line(24, 38, 796, 38, S.GRID, 1),
    ]
    for idx, (prop, sub, brake, cite, comp) in enumerate(ROWS):
        y = 82 + idx * 82
        out.append(f'<g data-hrow="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(prop)}">')
        # Horizontal blue proposal hits vertical orange barrier at x=318 and deflects
        out += [
            port(36, y, S.DIF, 4.5),
            line(41, y, 314, y, S.DIF, 2),
            label(46, y - 10, prop, size=14.5, tone=S.DIF),
            label(46, y + 18, sub, kind="gloss", size=13, tone=S.INK2),
            # Vertical orange constraint bar
            line(318, y - 24, 318, y + 28, S.CONC, 2.6),
            label(332, y - 10, brake, size=14.5, tone=S.CONC),
            label(332, y + 18, cite, kind="gloss", size=13, tone=S.INK2),
            # Deflected downward compromise path to right endpoint
            path(f"M318,{y+24} Q430,{y+38} 568,{y+26} H788", S.INK, 1.8),
            port(792, y + 26, S.INK, 4.5),
            label(796, y + 12, comp, anchor="end", size=14.5, tone=S.INK),
            S.rect(18, y - 34, 788, 82, fill=S.PAPER, opacity=0),
            "</g>",
        ]
    return S.svg(w, h, "Propostas humanistas, travões locais e compromisso português", out)


def _portrait():
    w, h = 350, 405
    short_rows = [
        ("1. Depuração filológica", "Romano vigente", "Caldeira · Digesto", "Textualismo (1539)"),
        ("2. Repúdio à opinio communis", "Sem freio substituto", "insegurança no foro", "Divórcio escola / foro"),
        ("3. Livre exame sola ratione", "Falta de dialética", "Morais · Elescano", "Comentadores iluminados"),
    ]
    out = []
    for idx, (prop, brake, cite, comp) in enumerate(short_rows):
        y0 = 34 + idx * 126
        out.append(f'<g data-hrow="{idx}" tabindex="0" role="button" aria-pressed="false" aria-label="{S.esc(prop)}">')
        out += [
            port(24, y0, S.DIF, 4),
            line(28, y0, 326, y0, S.DIF, 1.8),
            label(36, y0 - 8, prop, size=14, tone=S.DIF),
            # Barrier notch shifted left for roomy labels
            line(120, y0 + 8, 120, y0 + 54, S.CONC, 2.4),
            label(132, y0 + 26, brake, size=13.5, tone=S.CONC),
            label(132, y0 + 46, cite, kind="gloss", size=13, tone=S.INK2),
            # Deflection
            path(f"M120,{y0+54} Q120,{y0+78} 175,{y0+78} H326", S.INK, 1.8),
            port(326, y0 + 78, S.INK, 4),
            label(24, y0 + 82, comp, size=13.5, tone=S.INK),
            S.rect(12, y0 - 26, 330, 118, fill=S.PAPER, opacity=0),
            "</g>",
        ]
    return S.svg(w, h, "Propostas humanistas e travões locais", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
