"""Espinha temporal da carreira de Solórzano e maturação da Política Indiana (Cap. 1).

Object: a proportional timeline spine (1575–1680) marking Salamanca chairs (1599–1608), Lima oidoría
(1610–1626), Council of the Indies (1626–1641), Latin De Indiarum iure (1629/1639), Castilian
Política Indiana (1647) with Roman Index / Pase Regio mark, and influence on the 1680 Recopilación.
"""
from . import svg as S
from .mj02_portulano import line, path, label, port


def _desktop():
    w, h = 820, 324
    y_ax = 166
    x0, x1 = 54, 766

    def x_of(yr):
        return x0 + (yr - 1575) / (1680 - 1575) * (x1 - x0)

    out = [
        line(x0, y_ax, x1, y_ax, S.INK, 1.6),
        # Service spans along the axis
        line(x_of(1599), y_ax, x_of(1608), y_ax, S.INK2, 4.0),
        line(x_of(1610), y_ax, x_of(1626), y_ax, S.DIF, 4.2),
        line(x_of(1626), y_ax, x_of(1641), y_ax, S.DIF, 4.2),
        # Influence arc from 1647 to 1680 Recopilación
        path(f"M{x_of(1647):.1f},{y_ax} Q{(x_of(1647)+x_of(1680))/2:.1f},{y_ax-34} {x_of(1680):.1f},{y_ax}", S.DIF, 1.6, stroke_dasharray="5 3"),
    ]

    events = [
        # (year, dir_up, stem_len, x_off, anchor, year_txt, title_txt, sub_txt, tone)
        (1575, True, 44, 0, "start", "1575", "Madri", "nascimento", S.INK),
        (1608, False, 48, 0, "middle", "1599–1608", "Salamanca", "Vísperas · Doutor", S.INK),
        (1610, True, 84, 0, "middle", "1610–1626", "Oidor em Lima", "encargo de Felipe III", S.DIF),
        (1629, False, 86, -6, "middle", "1629 · 1639", "De Indiarum iure", "2 tomos em latim", S.INK2),
        (1641, True, 40, -10, "end", "1626–1641", "Conselho das Índias", "Felipe IV · jubilação", S.DIF),
        (1647, False, 48, 12, "start", "1647", "Política Indiana", "6 livros em castelhano", S.DIF),
        (1680, True, 54, 0, "end", "1680", "Recopilación", "Carlos II · influência", S.INK2),
    ]

    for yr, up, slen, xoff, anc, ytxt, ttxt, stxt, tone in events:
        px = x_of(yr)
        lx = px + xoff
        py = y_ax - slen if up else y_ax + slen
        out.append(line(px, y_ax, px, py, S.MUTED, 1.0))
        out.append(port(px, y_ax, tone, 4.2))
        if up:
            # All 3 label lines stay strictly above py so no label crosses its stem
            out.append(label(lx, py - 42, ytxt, kind="date", anchor=anc, size=12.5, tone=tone))
            out.append(label(lx, py - 25, ttxt, anchor=anc, size=13, tone=tone))
            out.append(label(lx, py - 9, stxt, kind="gloss", anchor=anc, size=12.5, tone=S.INK2))
        else:
            out.append(label(lx, py + 16, ytxt, kind="date", anchor=anc, size=12.5, tone=tone))
            out.append(label(lx, py + 33, ttxt, anchor=anc, size=13, tone=tone))
            out.append(label(lx, py + 50, stxt, kind="gloss", anchor=anc, size=12.5, tone=S.INK2))

    # Orange T-mark at 1647 above axis: Roman Index / Pase Regio (25/11/1647)
    x47 = x_of(1647)
    out += [
        line(x47, y_ax, x47, y_ax - 102, S.CONC, 1.5),
        line(x47 - 7, y_ax - 102, x47 + 7, y_ax - 102, S.CONC, 1.8),
        label(x47 + 4, y_ax - 130, "Índice Romano · nov. 1647", kind="date", anchor="middle", size=12.5, tone=S.CONC),
        label(x47 + 4, y_ax - 112, "retido pelo Pase Regio", kind="gloss", anchor="middle", size=12.5, tone=S.CONC),
    ]

    return S.svg(w, h, "Linha do tempo da carreira e obras de Juan de Solórzano Pereira", out)


def _portrait():
    w, h = 350, 445
    x_ax = 68
    y0, y1 = 36, 412

    def y_of(yr):
        return y0 + (yr - 1575) / (1680 - 1575) * (y1 - y0)

    out = [
        line(x_ax, y0, x_ax, y1, S.INK, 1.5),
        line(x_ax, y_of(1610), x_ax, y_of(1626), S.DIF, 4.0),
        line(x_ax, y_of(1626), x_ax, y_of(1641), S.DIF, 4.0),
    ]
    rows = [
        (1575, "1575", "Madri · nascimento", S.INK),
        (1605, "1599–1608", "Salamanca · Doutor em Leis", S.INK),
        (1618, "1610–1626", "Oidor em Lima (Felipe III)", S.DIF),
        (1631, "1629 · 1639", "De Indiarum iure (latim)", S.INK2),
        (1641, "1626–1641", "Conselheiro das Índias", S.DIF),
        (1649, "1647", "Política Indiana (castelhano)", S.DIF),
        (1660, "nov. 1647", "Índice Romano · Pase Regio", S.CONC),
        (1680, "1680", "Influência na Recopilación", S.INK2),
    ]
    ys = [40, 88, 140, 192, 244, 296, 348, 404]
    for (yr, ytxt, desc, tone), ly in zip(rows, ys):
        py = y_of(yr)
        out.append(port(x_ax, py, tone, 3.8))
        out.append(line(x_ax + 4, py, 108, ly, S.MUTED, 0.9))
        out.append(label(116, ly - 4, ytxt, kind="date", size=12.5, tone=tone))
        out.append(label(116, ly + 14, desc, kind="gloss" if "Pase" in desc else "place", size=13, tone=tone))

    return S.svg(w, h, "Linha do tempo da carreira de Solórzano Pereira (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
