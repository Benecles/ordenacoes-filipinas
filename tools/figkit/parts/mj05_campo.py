"""Prancha de síntese: entre o direito nos livros e o direito em ação no império (Cap. 6).

Object: a two-band measured synthesis plate in the course's portolan hand:
  - Upper band: historiographical bridge locating "livros jurídicos em ação" between
    "direito nos livros" (scientificization teleology) and "direito em ação" (court records
    and social discipline), anchored in Hespanha (2008) trivialização and Honores.
  - Lower band: imperial rhumb-line transect running outward from the "cidade letrada"
    (Madrid, Lima, México) through portos/audiências (Manila, Santo Domingo) to reducciones,
    rural areas and borderlands where small religious books sustained basic legal literacy.
"""
from . import svg as S


def _desktop():
    w, h = 820, 330
    out = [
        S.text(410, 26, "ENTRE O «DIREITO NOS LIVROS» E O «DIREITO EM AÇÃO»", size=12, family=S.SANS, fill=S.INK, anchor="middle", weight="600"),
        # Upper historiographical bridge
        S.line(56, 112, 764, 112, stroke=S.GRID, stroke_width=1.2),
        # Left pole (orange bracket)
        S.line(56, 68, 56, 130, stroke=S.CONC, stroke_width=2.0),
        S.line(56, 68, 72, 68, stroke=S.CONC, stroke_width=1.6),
        S.line(56, 130, 72, 130, stroke=S.CONC, stroke_width=1.6),
        S.text(80, 78, "DIREITO NOS LIVROS", size=12, family=S.SANS, fill=S.CONC, weight="600"),
        S.text(80, 98, "grandes tratados", size=12, family=S.SERIF, font_style="italic", fill=S.INK2),
        S.text(80, 128, "cientifização teleológica", size=12, family=S.SERIF, fill=S.INK2),
        # Right pole (orange bracket)
        S.line(764, 68, 764, 130, stroke=S.CONC, stroke_width=2.0),
        S.line(748, 68, 764, 68, stroke=S.CONC, stroke_width=1.6),
        S.line(748, 130, 764, 130, stroke=S.CONC, stroke_width=1.6),
        S.text(740, 78, "DIREITO EM AÇÃO", size=12, family=S.SANS, fill=S.CONC, anchor="end", weight="600"),
        S.text(740, 98, "autos forenses e prática", size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="end"),
        S.text(740, 128, "disciplina e controle", size=12, family=S.SERIF, fill=S.INK2, anchor="end"),
        # Center blue bridge: Livros jurídicos em ação
        S.line(256, 112, 564, 112, stroke=S.DIF, stroke_width=2.8),
        S.circle(256, 112, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.circle(564, 112, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.text(410, 74, "LIVROS JURÍDICOS EM AÇÃO", size=13, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.text(410, 94, "Hespanha (2008): compacidade · legibilidade · simplicidade", size=12, family=S.SERIF, font_style="italic", fill=S.INK, anchor="middle"),
        S.text(410, 138, "direitos indígenas e inteligibilidade jurídica básica (Honores)", size=12, family=S.SERIF, fill=S.DIF, anchor="middle"),

        # Lower imperial rhumb transect (cidade letrada -> reducciones & fronteiras)
        S.line(56, 226, 764, 226, stroke=S.DIF, stroke_width=2.0),
    ]
    # Minor scale ticks along the portolan transect
    for tx in range(76, 756, 20):
        out.append(S.line(tx, 223, tx, 229, stroke=S.GRID, stroke_width=0.7))

    stops = [
        (96, "Cidade letrada", "Madrid · Lima · México", S.INK, True),
        (296, "Portos e audiências", "Manila · Santo Domingo", S.DIF, True),
        (512, "Reduções e missões", "párocos e índios letrados", S.DIF, True),
        (716, "Zonas rurais e fronteiras", "terras entre impérios", S.DIF, False),
    ]
    for xx, t1, t2, tone, filled in stops:
        out += [
            S.line(xx, 217, xx, 235, stroke=tone, stroke_width=1.5),
            S.circle(xx, 226, 4.6, fill=tone if filled else S.PAPER, stroke=tone, stroke_width=1.6),
            S.text(xx, 200, t1, size=12.5, family=S.SANS, fill=tone, anchor="middle", weight="600" if tone == S.DIF else None),
            S.text(xx, 254, t2, size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
        ]
    out += [
        S.text(410, 290, "GRANDES IMPÉRIOS · PEQUENOS LIVROS · GLOCALIZAÇÃO (SÉC. XVI–XVII)", size=12, family=S.MONO, fill=S.DIF, anchor="middle"),
        S.text(410, 312, "Constitutio Imperatoriam (533) · Castillo de Bobadilla (1597): letras, armas e religião", size=12, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="middle"),
    ]
    return S.svg(w, h, "Campo historiográfico e eixo imperial da literatura normativa pragmática", out)


def _portrait():
    w, h = 350, 425
    out = [
        S.text(175, 26, "LIVROS JURÍDICOS EM AÇÃO", size=12.5, family=S.SANS, fill=S.DIF, anchor="middle", weight="600"),
        S.line(24, 48, 326, 48, stroke=S.CONC, stroke_width=1.8),
        S.text(24, 68, "Direito nos livros (tratados eruditos)", size=12, family=S.SERIF, fill=S.CONC),
        S.line(24, 92, 326, 92, stroke=S.DIF, stroke_width=2.6),
        S.text(24, 114, "Livros jurídicos em ação (via média)", size=12.5, family=S.SERIF, font_style="italic", fill=S.DIF),
        S.text(24, 134, "Hespanha: compacidade e trivialização", size=12, family=S.SERIF, fill=S.INK2),
        S.line(24, 158, 326, 158, stroke=S.CONC, stroke_width=1.8),
        S.text(24, 178, "Direito em ação (autos forenses)", size=12, family=S.SERIF, fill=S.CONC),

        # Vertical transect
        S.text(24, 218, "ALCANCE IMPERIAL · GLOCALIZAÇÃO", size=12, family=S.SANS, fill=S.INK, weight="600"),
        S.line(36, 238, 36, 366, stroke=S.DIF, stroke_width=2.0),
    ]
    pts = [
        (246, "Cidade letrada (Madrid · Lima · México)", S.INK),
        (286, "Audiências e portos (Manila · S. Domingo)", S.DIF),
        (326, "Reduções · euro-americanos e indígenas", S.DIF),
        (366, "Zonas rurais e fronteiras ibéricas", S.DIF),
    ]
    for yy, txt, tone in pts:
        out += [
            S.circle(36, yy, 4.2, fill=tone, stroke=tone, stroke_width=1.4),
            S.text(50, yy + 4, txt, size=12, family=S.SERIF, fill=S.INK),
        ]
    out.append(S.text(175, 404, "pequenos livros · inteligibilidade básica", size=12, family=S.SERIF, font_style="italic", fill=S.DIF, anchor="middle"))
    return S.svg(w, h, "Livros jurídicos em ação e alcance imperial (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
