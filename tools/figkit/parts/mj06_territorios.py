"""Levantamento ramificado das três classes de territórios americanos no Livro I (Cap. 4).

Object: a branching survey plate showing all three territory branches from a common imperial stem,
with the selected class highlighted in 2.4px accent and the other two kept visible as hairline
comparison tracks:
  mode="vazio": terras cerbidas, desiertas, i realengas -> 1ª ocupação (Colombo, Aristóteles, Cícero)
  mode="selvagem": nativos selvagens e agrestes -> barreira de resistência e licitum bellum (Vitória)
  mode="civilizado": nativos civilizados -> bifurcação de José de Acosta e guerra justa condicionada
"""
from . import svg as S
from .mj02_portulano import line, path, label, port


def _desktop(mode):
    w, h = 520, 268
    stem = (48, 138)
    b_y = {"vazio": 62, "selvagem": 138, "civilizado": 214}
    b_tone = {"vazio": S.DIF, "selvagem": S.CONC, "civilizado": S.DIF}

    out = [
        port(*stem, S.INK, 4.5),
        line(36, 250, 484, 250, S.GRID, 1.0),
    ]

    # Always draw all three branches from the common root so structure speaks with words off
    for key, y in b_y.items():
        active = key == mode
        t = b_tone[key] if active else S.GRID
        wt = 2.4 if active else 1.1
        d = f"M{stem[0]},{stem[1]} Q94,{y} 138,{y}"
        out.append(path(d, t, wt))
        out.append(port(138, y, t if active else S.MUTED, 4.2 if active else 3.2))

    if mode == "vazio":
        y = b_y["vazio"]
        out += [
            # Open contour with blue first-occupation plumb pin at branch I
            path("M158,68 Q186,40 220,58 T268,66", S.INK2, 1.3, stroke_dasharray="4 3"),
            line(212, 26, 212, 82, S.DIF, 2.2),
            port(212, 26, S.DIF, 4.0),
            label(284, 48, "I · TERRAS VAZIAS E REALENGAS", size=12.5, tone=S.DIF),
            label(284, 70, "1ª ocupação dispensa guerra", kind="gloss", size=12.5, tone=S.INK),
            label(284, 92, "Colombo · Aristóteles · Cícero", kind="gloss", size=12.5, tone=S.INK2),
            label(158, b_y["selvagem"] + 4, "II · Nativos selvagens (guerra justa)", size=12.5, tone=S.MUTED),
            label(158, b_y["civilizado"] + 4, "III · Nativos civilizados (Acosta)", size=12.5, tone=S.MUTED),
        ]
    elif mode == "selvagem":
        y = b_y["selvagem"]
        out += [
            label(158, b_y["vazio"] + 4, "I · Terras vazias (1ª ocupação)", size=12.5, tone=S.MUTED),
            # Occupied shore + orange limit bar + blue licitum bellum arc at branch II
            line(186, 114, 186, 162, S.CONC, 2.2),
            line(178, 114, 194, 114, S.CONC, 1.8),
            path("M156,120 Q198,96 244,132", S.DIF, 2.0),
            port(244, 132, S.DIF, 4.0),
            label(260, 122, "II · NATIVOS SELVAGENS E AGRESTES", size=12.5, tone=S.CONC),
            label(260, 144, "ocupação simples não basta", kind="gloss", size=12.5, tone=S.INK),
            label(260, 166, "6 injúrias ao ius gentium (Vitória)", kind="gloss", size=12.5, tone=S.DIF),
            label(158, b_y["civilizado"] + 4, "III · Nativos civilizados (Acosta)", size=12.5, tone=S.MUTED),
        ]
    else:
        y = b_y["civilizado"]
        out += [
            label(158, b_y["vazio"] + 4, "I · Terras vazias (1ª ocupação)", size=12.5, tone=S.MUTED),
            label(158, b_y["selvagem"] + 4, "II · Nativos selvagens (guerra justa)", size=12.5, tone=S.MUTED),
            # Sub-fork of José de Acosta at branch III
            path("M138,214 Q174,186 212,186", S.INK2, 1.8),
            path("M138,214 Q174,236 212,236", S.DIF, 2.2),
            port(212, 186, S.INK2, 3.8),
            port(212, 236, S.DIF, 4.0),
            label(226, 178, "IIIa · Chinos, Japones e Orientais", size=12.5, tone=S.INK),
            label(226, 198, "repúblicas, leis e letras próprias", kind="gloss", size=12.5, tone=S.INK2),
            label(226, 224, "IIIb · Peruanos, Mexicanos e Chilenos", size=12.5, tone=S.DIF),
            label(226, 244, "reis e cidades · guerra só por injúria", kind="gloss", size=12.5, tone=S.CONC),
        ]

    return S.svg(w, h, f"Classificação dos territórios americanos — {mode}", out)


def _portrait(mode):
    w, h = 350, 290
    stem = (34, 145)
    b_y = {"vazio": 54, "selvagem": 145, "civilizado": 236}
    b_tone = {"vazio": S.DIF, "selvagem": S.CONC, "civilizado": S.DIF}

    out = [port(*stem, S.INK, 4.2)]
    for key, y in b_y.items():
        active = key == mode
        t = b_tone[key] if active else S.GRID
        out.append(path(f"M{stem[0]},{stem[1]} Q66,{y} 96,{y}", t, 2.4 if active else 1.1))
        out.append(port(96, y, t if active else S.MUTED, 4.0 if active else 3.0))

    if mode == "vazio":
        out += [
            line(118, 28, 118, 72, S.DIF, 2.0),
            port(118, 28, S.DIF, 3.5),
            label(134, 46, "I · TERRAS VAZIAS", size=12.5, tone=S.DIF),
            label(134, 68, "1ª ocupação legítima (Colombo)", kind="gloss", size=12.5, tone=S.INK),
            label(112, 150, "II · Nativos selvagens", size=12.5, tone=S.MUTED),
            label(112, 240, "III · Nativos civilizados", size=12.5, tone=S.MUTED),
        ]
    elif mode == "selvagem":
        out += [
            label(112, 58, "I · Terras vazias", size=12.5, tone=S.MUTED),
            line(116, 122, 116, 168, S.CONC, 2.0),
            line(108, 122, 124, 122, S.CONC, 1.8),
            label(134, 134, "II · NATIVOS SELVAGENS", size=12.5, tone=S.CONC),
            label(134, 156, "exige guerra justa (Vitória)", kind="gloss", size=12.5, tone=S.DIF),
            label(112, 240, "III · Nativos civilizados", size=12.5, tone=S.MUTED),
        ]
    else:
        out += [
            label(112, 58, "I · Terras vazias", size=12.5, tone=S.MUTED),
            label(112, 150, "II · Nativos selvagens", size=12.5, tone=S.MUTED),
            path("M96,236 Q118,214 140,214", S.INK2, 1.8),
            path("M96,236 Q118,256 140,256", S.DIF, 2.2),
            label(150, 212, "IIIa · Orientais (letrados)", size=12.5, tone=S.INK),
            label(150, 236, "IIIb · Peru, México, Chile", size=12.5, tone=S.DIF),
            label(150, 260, "só por injúria (Acosta)", kind="gloss", size=12.5, tone=S.CONC),
        ]

    return S.svg(w, h, f"Classificação dos territórios americanos — {mode} (telefone)", out)


def build(params):
    mode = params.get("mode", "vazio")
    if params.get("portrait", False):
        return _portrait(mode), []
    return _desktop(mode), []
