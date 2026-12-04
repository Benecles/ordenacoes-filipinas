"""Sonda da ordem subsidiária e forquilha do critério do pecado nas Ordenações (§15).

mode:
  sonda (state=1..4): desce a sonda por um caso omisso (prescrição de má-fé).
  forquilha (regime='afonsinas'|'manuelinas'|'filipinas'): testa pecado e autoridade em cada código.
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


def port(x, y, tone=S.INK, radius=4.5, filled=False):
    return S.circle(x, y, radius, fill=tone if filled else S.PAPER, stroke=tone, stroke_width=1.6)


def sonda(state):
    """4 stepped depths for a legal gap (prescrição de má-fé)."""
    w, h = 420, 274
    x_spine = 52
    levels = [
        (46, "1. Direito pátrio", "lei do reino · estilo · costume", S.DIF),
        (104, "2. Direito comum", "Leis Imperiais vs Cânones", S.CONC),
        (162, "3. Doutores", "Acúrsio → Bártolo → opinio", S.DIF),
        (220, "4. Lacuna absoluta", "remessa ao monarca (corte)", S.INK),
    ]
    out = [
        line(x_spine, 28, x_spine, 236, S.GRID, 1.2),
        line(x_spine, 28, x_spine, levels[state - 1][0], S.DIF, 2.2),
    ]
    for idx, (y, title, sub, tone) in enumerate(levels, 1):
        active = idx == state
        past = idx < state
        t_col = tone if active else (S.INK2 if past else S.MUTED)
        out.append(port(x_spine, y, t_col, radius=5.5 if active else 4, filled=active))
        out.append(label(72, y - 3, title, size=15, tone=t_col))
        out.append(label(72, y + 17, sub, kind="gloss", size=14, tone=S.INK2 if active else S.MUTED))
        if active:
            out.append(line(x_spine + 8, y, 68, y, tone, 1.6))
    # State-specific sounding mark on clear right space
    if state == 1:
        out.append(label(402, 46, "omisso", kind="date", anchor="end", size=13.5, tone=S.CONC))
    elif state == 2:
        out.append(path("M264,104 L294,88 M264,104 L294,120", S.CONC, 1.5))
        out.append(label(304, 92, "pecado → Cân.", kind="gloss", anchor="start", size=13.5, tone=S.CONC))
    elif state == 3:
        out.append(label(402, 162, "1446 / 1521", kind="date", anchor="end", size=13.5, tone=S.DIF))
    elif state == 4:
        out.append(label(402, 220, "integração", kind="gloss", anchor="end", size=13.5, tone=S.INK))
    out.append(label(210, 260, f"profundidade {state} de 4", kind="date", anchor="middle", size=13.5, tone=S.MUTED))
    return S.svg(w, h, f"Sonda da ordem subsidiária — passo {state}", out)


def forquilha(regime):
    """Decision fork comparing the sin criterion and doctrinal tie-breakers across the 3 Ordenações."""
    w, h = 440, 250
    # Common entry trunk from the left
    out = [
        port(24, 96, S.INK, 4.5),
        line(29, 96, 128, 96, S.INK, 2),
        label(18, 76, "Sem lei pátria", size=14.5),
        port(132, 96, S.CONC, 5),
        label(132, 58, "Critério do pecado", kind="gloss", anchor="middle", size=14.5, tone=S.CONC),
        line(132, 66, 132, 90, S.MUTED, 1),
    ]
    if regime == "afonsinas":
        hdr = "Ordenações Afonsinas (1446–47 · Liv. II, tít. 9)"
        top_branch = "traz pecado → Cânones"
        bot_branch = "sem pecado → Leis Imperiais"
        top_tone, bot_tone = S.CONC, S.DIF
        doctrina = "Acúrsio → Bártolo vinculativo"
        d_tone = S.DIF
        mark_top = "vale para o temporal e espiritual"
    elif regime == "manuelinas":
        hdr = "Ordenações Manuelinas (1521 · Liv. II, tít. 5)"
        top_branch = "com pecado → Cânones"
        bot_branch = "sem pecado → Leis (boa razão)"
        top_tone, bot_tone = S.CONC, S.DIF
        doctrina = "Acúrsio → Bártolo, salvo opinio communis"
        d_tone = S.CONC
        mark_top = "expande o direito romano nos tribunais civis"
    else:
        hdr = "Ordenações Filipinas (1603 · Liv. III, tít. 64)"
        top_branch = "com pecado → Cânones"
        bot_branch = "sem pecado → Leis (boa razão)"
        top_tone, bot_tone = S.CONC, S.DIF
        doctrina = "Acúrsio → Bártolo → opinio communis"
        d_tone = S.DIF
        mark_top = "passa do Liv. II para o Liv. III (a lide)"

    out += [
        label(18, 26, hdr, kind="date", size=13.5, tone=S.INK2),
        # Upper fork (canon)
        path("M137,94 Q174,62 212,62 H422", top_tone, 2),
        port(212, 62, top_tone, 4),
        label(224, 54, top_branch, size=14, tone=top_tone),
        # Lower fork (imperial)
        path("M137,98 Q174,130 212,130 H422", bot_tone, 2),
        port(212, 130, bot_tone, 4),
        label(224, 122, bot_branch, size=14, tone=bot_tone),
        # Scope note
        label(220, 162, mark_top, kind="gloss", anchor="middle", size=14, tone=S.INK2),
        # Doctrinal fallback line below
        line(18, 188, 422, 188, S.MUTED, 1),
        port(36, 188, d_tone, 4),
        port(404, 188, d_tone, 4),
        label(220, 218, doctrina, anchor="middle", size=14.5, tone=d_tone),
    ]
    return S.svg(w, h, hdr, out)


def build(params):
    mode = params["mode"]
    if mode == "sonda":
        return sonda(params["state"]), []
    if mode == "forquilha":
        return forquilha(params["regime"]), []
    raise ValueError(f"unknown mj02_ordenacoes mode {mode!r}")
