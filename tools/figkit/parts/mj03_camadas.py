"""Corte estratigráfico: Ideia (superfície instável) vs Crença (solo profundo).

Object: a geological cross-section inspired by Ortega y Gasset / Marías / Maravall (p. 2)
and Tau's twin historical roots (pp. 3–6). Upper thin orange wave = Idea (explicit,
debated, fluctuating); lower dense hatched stratum = Belief (tacit, vital, inherited from
Roman civil law and medieval ius commune, unbroken until the 19th-century rupture).
"""
from . import svg as S


def _desktop():
    w, h = 780, 248
    out = [
        # Upper choppy wavy stratum: IDEIA
        S.path("M42,56 Q128,36 214,56 T386,56 T558,56 T736,52",
               fill="none", stroke=S.CONC, stroke_width=2.2),
        S.path("M42,84 Q142,74 240,86 T440,82 T620,86 L736,84",
               fill="none", stroke=S.MUTED, stroke_width=1.0, stroke_dasharray="4 4"),
        S.text(46, 32, "IDEIA · CAMADA EPIDÉRMICA", size=13, family=S.MONO, fill=S.CONC),
        S.text(736, 32, "enunciada · provada · flutuante", size=14, family=S.SERIF,
               font_style="italic", fill=S.CONC, anchor="end"),
        # Vertical depth gauge on the left
        S.line(26, 46, 26, 214, stroke=S.INK2, stroke_width=1.2),
        S.line(22, 56, 30, 56, stroke=S.CONC, stroke_width=1.6),
        S.line(22, 146, 30, 146, stroke=S.DIF, stroke_width=1.6),
        S.line(22, 214, 30, 214, stroke=S.INK, stroke_width=1.6),
        # Lower deep bedrock stratum: CRENÇA
        *S.hatch(42, 108, 694, 86, step=14, stroke=S.GRID, stroke_width=0.9),
        S.line(42, 108, 736, 108, stroke=S.DIF, stroke_width=2.4),
        S.line(42, 194, 736, 194, stroke=S.INK, stroke_width=1.8),
        S.text(46, 134, "CRENÇA · SOLO PROFUNDO (CASUÍSMO)", size=13.5, family=S.MONO, fill=S.DIF),
        S.text(736, 134, "tácita · sem prova · aprovação silente", size=14, family=S.SERIF,
               font_style="italic", fill=S.INK, anchor="end"),
        # Inherited roots embedded inside the deep stratum
        S.circle(136, 166, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.text(148, 171, "Direito civil romano", size=14, family=S.SANS, fill=S.INK),
        S.circle(362, 166, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.text(374, 171, "Ius commune · séc. XII", size=14, family=S.SANS, fill=S.INK),
        S.circle(576, 166, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
        S.text(588, 171, "Direito castelhano", size=14, family=S.SANS, fill=S.INK),
        # 19th-century fault line breaking spontaneous continuity at right
        S.line(716, 44, 716, 206, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 3"),
        S.text(712, 224, "ruptura do séc. XIX", size=13.5, family=S.SERIF,
               font_style="italic", fill=S.CONC, anchor="end"),
        S.text(46, 224, "Ortega y Gasset · Marías · Maravall", size=13, family=S.MONO, fill=S.MUTED),
    ]
    return S.svg(w, h, "Corte estratigráfico entre ideia superficial e crença profunda", out)


def _portrait():
    w, h = 350, 300
    out = [
        S.path("M20,54 Q88,36 164,54 T314,52", fill="none", stroke=S.CONC, stroke_width=2.1),
        S.text(20, 26, "IDEIA · EPIDÉRMICA", size=13, family=S.MONO, fill=S.CONC),
        S.text(20, 76, "enunciada · contestada · instável", size=13.5, family=S.SERIF, font_style="italic", fill=S.CONC),
        *S.hatch(20, 108, 294, 134, step=14, stroke=S.GRID, stroke_width=0.9),
        S.line(20, 108, 314, 108, stroke=S.DIF, stroke_width=2.3),
        S.line(20, 242, 314, 242, stroke=S.INK, stroke_width=1.6),
        S.text(20, 132, "CRENÇA · SOLO PROFUNDO", size=13, family=S.MONO, fill=S.DIF),
        S.text(20, 152, "tácita · aprovação silente", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
        S.circle(34, 178, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.text(46, 183, "Direito civil romano", size=13.5, family=S.SANS, fill=S.INK),
        S.circle(34, 202, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.text(46, 207, "Ius commune · séc. XII", size=13.5, family=S.SANS, fill=S.INK),
        S.circle(34, 226, 4, fill=S.PAPER, stroke=S.DIF, stroke_width=1.6),
        S.text(46, 231, "Direito castelhano", size=13.5, family=S.SANS, fill=S.INK),
        S.line(314, 42, 314, 256, stroke=S.CONC, stroke_width=1.8, stroke_dasharray="5 3"),
        S.text(314, 276, "ruptura do séc. XIX", size=13.5, family=S.SERIF, font_style="italic", fill=S.CONC, anchor="end"),
    ]
    return S.svg(w, h, "Corte estratigráfico entre ideia e crença", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
