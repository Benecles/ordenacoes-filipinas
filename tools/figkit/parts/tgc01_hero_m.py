"""Aula 01 portrait hero (MOBILE.md §3): O circuito do seguro folded vertically for 350px phone width.
Same facts as planta_tgc01_circuito: STJ REsp 1.176.019 (transportadora, seguradora, terceiro, limite de cobertura)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 430
CX = 64


def build(p):
    o = [
        # Vertical laid cord from Transportadora to Seguradora
        H.cord(46, 206, CX, amp=6.5, half=22, taper=24, portrait=True),
        H.mark(CX, 46, S.INK, portrait=True),
        H.name(CX + 22, 42, 'Transportadora', portrait=True),
        H.gloss(CX + 22, 60, 'consumidora · finalismo mitigado', portrait=True),
        H.art(CX + 22, 78, 'art. 2º CDC', portrait=True),

        # Seguradora node
        H.mark(CX, 206, S.DIF, solid=True, portrait=True),
        H.name(CX + 22, 202, 'Seguradora', col=S.DIF, portrait=True),
        H.gloss(CX + 22, 220, 'prêmio pago · frota e terceiros', portrait=True),

        # Branch 1: Reembolso negado (orange limit cut)
        H.rule(f'M{CX},126 H132', S.CONC, 1.8),
        H.rule('M132,112 V140', S.CONC, 2.2),
        H.name(142, 122, 'Limite de cobertura', col=S.CONC, portrait=True),
        H.gloss(142, 140, 'reembolso fora do risco', col=S.CONC, portrait=True),

        # Branch 2: Terceiro (indenização paga)
        H.cord(214, 338, CX, amp=5.5, half=22, taper=20, portrait=True),
        H.mark(CX, 338, S.INK, portrait=True),
        H.name(CX + 22, 334, 'Dono do caminhão', portrait=True),
        H.gloss(CX + 22, 352, 'terceiro · indenização paga', portrait=True),
        H.art(CX + 22, 370, 'REsp 1.176.019 · STJ', portrait=True),

        # Footnote rule: Táxi hypothesis
        H.rule(f'M16,396 H{W - 16}', S.GRID, 1.0),
        H.gloss(16, 416, 'Táxi: hipótese alterada, não quarta parte', portrait=True),
    ]
    return S.svg(W, HT, 'Circuito do seguro da transportadora (versão vertical)', o), []
