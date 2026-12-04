"""Coluna anotada das fontes de 1769. A base permanece visível enquanto
os estratos se revelam. As aberturas distinguem admissão e precedência.

Params: state (1: direito pátrio e assentos; 2: costume; 3: fontes subsidiárias).
"""
from . import svg as S


def build(params):
    state = params["state"]
    art = []

    def stratum(top, title, detail, *, extent, active):
        tone = S.INK if active else S.MUTED
        art.append(S.path(f"M24 {top} H{extent} l12 7 l-12 7 H24 l12 -7 Z",
                          fill=S.PAPER2, stroke=tone, stroke_width=1))
        art.append(S.text(26, top - 10, title, size=16, family=S.SANS, fill=tone))
        art.append(S.text(26, top + 36, detail, size=15, family=S.SERIF, fill=tone,
                          font_style="italic"))

    stratum(39, "Direito pátrio", "Assento · Casa da Suplicação", extent=297, active=True)
    if state >= 2:
        stratum(113, "Costume", "Razão, antiguidade e acordo com a lei", extent=226, active=state == 2)
        if state == 2:
            for x in (239, 258, 277):
                art.append(S.line(x, 108, x, 132, stroke=S.CONC, stroke_width=1.5))
    if state >= 3:
        stratum(187, "Leis modernas", "Política, economia, comércio e navegação", extent=262, active=True)
        stratum(261, "Direito romano", "Subsidiário sob a boa razão", extent=172, active=True)
        art.append(S.path("M315 179 h13 v91 h-134", fill="none", stroke=S.DIF, stroke_width=1.5))
    return S.svg(336, 312, "Entrada das fontes no regime de 1769", art), []
