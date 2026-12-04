"""Prancha final de síntese e passagem à Unidade II: razão jurídica comum e costume (Cap. 5).

Object: a horizon plate closing Book I and Unidade I: on the upper track, theological proof stops
at the 17th-century confessional fracture (Catholics vs. Protestants, orange T-limit); on the main
track, the shared Ius Commune legal tradition crosses divided Europe in blue (auctoritates + ratio +
four sources) and anchors below to the custom stratum (seam to Aula 07 / Unidade II).
"""
from . import svg as S
from .mj02_portulano import line, path, label, port


def _desktop():
    w, h = 820, 296
    out = [
        # Vertical confessional divide line at x=410 stopping cleanly at the Ius Commune beam
        line(410, 32, 410, 144, S.MUTED, 1.1, stroke_dasharray="4 4"),
        label(232, 34, "REINOS CATÓLICOS", size=12.5, anchor="middle", tone=S.INK2),
        label(588, 34, "REINOS PROTESTANTES", size=12.5, anchor="middle", tone=S.INK2),

        # Upper track: Theological argument stops at the divide (orange)
        line(88, 78, 396, 78, S.CONC, 2.0),
        line(396, 66, 396, 90, S.CONC, 2.2),
        port(88, 78, S.CONC, 4.0),
        label(88, 62, "Prova teológica (providência)", kind="gloss", size=12.5, tone=S.CONC),
        label(426, 82, "não-concludente após a ruptura", kind="gloss", size=12.5, tone=S.CONC),

        # Main track: Common legal tradition crosses whole Europe (blue)
        line(88, 148, 732, 148, S.DIF, 2.8),
        port(88, 148, S.DIF, 4.5),
        port(410, 148, S.DIF, 4.5),
        port(732, 148, S.DIF, 4.5),
        label(240, 128, "Auctoritates · Ratio · Ius Commune", kind="gloss", anchor="middle", size=13, tone=S.DIF),
        label(588, 128, "apelo universal aos juristas europeus", kind="gloss", anchor="middle", size=13, tone=S.DIF),
        label(410, 176, "Política Indiana (1647) · razão jurídica prática, não sistemática", anchor="middle", size=12.5, tone=S.INK),

        # Bottom stratum: anchored in custom -> opening seam to Unidade II (Aula 07)
        path("M88,236 Q250,224 410,236 T732,236", S.INK2, 1.4, stroke_dasharray="5 3"),
        line(410, 186, 410, 234, S.DIF, 1.4, stroke_dasharray="3 3"),
        port(410, 236, S.DIF, 3.8),
        port(732, 236, S.DIF, 4.2),
        label(732, 268, "Unidade II · Aula 07: o costume no direito indiano →", kind="gloss", anchor="end", size=13, tone=S.DIF),
    ]
    return S.svg(w, h, "Síntese do argumento jurídico de Solórzano e passagem ao costume", out)


def _portrait():
    w, h = 350, 395
    out = [
        line(24, 152, 326, 152, S.MUTED, 1.0, stroke_dasharray="4 4"),
        label(175, 28, "RUPTURA CONFESSIONAL (SÉC. XVII)", size=12.5, anchor="middle", tone=S.INK2),
        line(36, 62, 36, 132, S.CONC, 2.2),
        line(26, 132, 46, 132, S.CONC, 2.0),
        label(54, 72, "Argumento teológico", size=13, tone=S.CONC),
        label(54, 96, "não-concludente entre", kind="gloss", size=12.5, tone=S.INK2),
        label(54, 118, "católicos e protestantes", kind="gloss", size=12.5, tone=S.INK2),

        line(36, 174, 36, 294, S.DIF, 2.8),
        port(36, 174, S.DIF, 4.2),
        port(36, 294, S.DIF, 4.2),
        label(54, 184, "TRADIÇÃO JURÍDICA COMUM", size=12.5, tone=S.DIF),
        label(54, 210, "Ius Commune e cânones", kind="gloss", size=13, tone=S.INK),
        label(54, 234, "apelo universal na Europa", size=12.5, tone=S.INK2),
        label(54, 260, "Política Indiana (1647)", kind="date", size=12.5, tone=S.DIF),

        path("M24,328 Q175,318 326,328", S.INK2, 1.3, stroke_dasharray="5 3"),
        label(175, 360, "Unidade II · Aula 07: costume →", kind="gloss", anchor="middle", size=13, tone=S.DIF),
    ]
    return S.svg(w, h, "Síntese da Aula 06 e passagem à Unidade II (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
