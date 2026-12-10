"""Roda de tradução recursiva em passos: das informações à norma casuística (Cap. 2).

Object: a 4-stage water-wheel of recursive translation (informação → conhecimento →
ars inveniendi → norma casuística → retorno ao estoque), with radial paddles strictly
between inner hub (r=22) and outer rim (r=68) so no text ever overlaps any ring or spoke.
  state=1: 1ª tradução · informação contextualizada em meio + gargalo (1680)
  state=2: 2ª tradução · ars inveniendi (Dig. 50.17.1) contra subsunção
  state=3: Decisão casuística particular e comunidades de prática
  state=4: Retorno recursivo ao estoque (doses homeopáticas) e cultura jurisdicional
"""
import math
from . import svg as S


def _arc_path(cx, cy, r, a0_deg, a1_deg):
    a0, a1 = math.radians(a0_deg), math.radians(a1_deg)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}"


def build(params):
    state = int(params["state"])
    w, h = 400, 320
    cx, cy, r_out, r_in = 200, 136, 68, 22

    # Four quadrants (angles in screen SVG coordinates: 0=right, 90=down, 180=left, 270=up)
    arcs = [
        (1, 188, 262, None),
        (2, 278, 352, None),
        (3, 8, 82, None),
        (4, 98, 172, "5 4"),
    ]
    out = [
        S.circle(cx, cy, r_in, fill=S.PAPER, stroke=S.INK2, stroke_width=1.2),
        S.circle(cx, cy, 3.5, fill=S.INK2, stroke=S.INK2, stroke_width=1.0),
    ]
    # Radial spokes strictly between inner hub and outer rim (never entering text area)
    for deg in (0, 90, 180, 270):
        rad = math.radians(deg)
        out.append(S.line(
            cx + r_in * math.cos(rad), cy + r_in * math.sin(rad),
            cx + (r_out + 8) * math.cos(rad), cy + (r_out + 8) * math.sin(rad),
            stroke=S.GRID, stroke_width=0.9,
        ))

    for idx, a0, a1, dash in arcs:
        active = idx == state
        past = idx < state
        tone = S.DIF if active else (S.INK2 if past else S.MUTED)
        sw = 3.0 if active else (1.8 if past else 1.2)
        out.append(S.path(
            _arc_path(cx, cy, r_out, a0, a1),
            fill="none", stroke=tone, stroke_width=sw,
            stroke_dasharray=dash if active or idx == 4 else None,
        ))
        # Water-wheel paddle ticks on active quadrant arc
        if active:
            for pd in (a0 + 18, a0 + 37, a0 + 56):
                pr = math.radians(pd)
                out.append(S.line(
                    cx + (r_out - 6) * math.cos(pr), cy + (r_out - 6) * math.sin(pr),
                    cx + (r_out + 6) * math.cos(pr), cy + (r_out + 6) * math.sin(pr),
                    stroke=tone, stroke_width=1.6,
                ))
        ex, ey = cx + r_out * math.cos(math.radians(a1)), cy + r_out * math.sin(math.radians(a1))
        out.append(S.circle(ex, ey, 4.2 if active else 3.2, fill=tone if active else S.PAPER, stroke=tone, stroke_width=1.4))

    # 4 corner station labels well clear of the r=68 circle (x in 132..268, y in 68..204)
    stations = [
        (1, 16, 48, "start", "Informação", "dados gerais"),
        (2, 384, 48, "end", "Conhecimento", "campo de ação"),
        (3, 384, 210, "end", "Caso concreto", "ars inveniendi"),
        (4, 16, 210, "start", "Retorno", "doses homeopáticas"),
    ]
    for idx, sx, sy, anc, l1, l2 in stations:
        active = idx == state
        out.append(S.text(sx, sy, l1, size=13.2, family=S.SANS, fill=S.DIF if active else S.INK, anchor=anc, weight="600" if active else None))
        out.append(S.text(sx, sy + 16, l2, size=13.2, family=S.SERIF, font_style="italic", fill=S.INK2 if active else S.MUTED, anchor=anc))

    # State-specific annotations strictly below the wheel (y >= 248) in open paper
    if state == 1:
        out += [
            S.text(cx, 28, "1ª TRADUÇÃO · MEIO E AUTORIDADE", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 252, "Zumárraga (1543) · seleção explícita", size=13.2, family=S.MONO, fill=S.DIF, anchor="middle"),
            S.text(cx, 274, "Recopilación (1680) · efeito gargalo", size=13.2, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        ]
    elif state == 2:
        out += [
            S.text(cx, 28, "2ª TRADUÇÃO · ARS INVENIENDI", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 248, "Dig. 50.17.1 · ex iure quod regula fiat", size=13.2, family=S.MONO, fill=S.DIF, anchor="middle"),
            S.line(136, 264, 264, 264, stroke=S.CONC, stroke_width=2.0),
            S.line(264, 257, 264, 271, stroke=S.CONC, stroke_width=1.8),
            S.text(cx, 284, "subsunção silogística recusada", size=13.2, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="middle"),
        ]
    elif state == 3:
        out += [
            S.text(cx, 28, "TEORIA DA PRÁTICA + PRAXIOLOGIA", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 252, "topica · dialectica · habitus", size=13.2, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(cx, 274, "confessor, juiz ou conselheiro decide o caso", size=13.2, family=S.SERIF, fill=S.INK, anchor="middle"),
        ]
    else:
        out += [
            S.text(cx, 28, "RETORNO RECURSIVO E DESLOCALIZAÇÃO", size=13.2, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
            S.text(cx, 252, "cultura jurisdicional (Garriga Acosta)", size=13.2, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"),
            S.text(cx, 274, "normas locais entram em coleções e mudam o sistema", size=13.2, family=S.SERIF, fill=S.INK, anchor="middle"),
        ]

    out.append(S.text(cx, 306, f"etapa {state} de 4", size=13.2, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return S.svg(w, h, f"Roda da tradução normativa — etapa {state}", out), []
