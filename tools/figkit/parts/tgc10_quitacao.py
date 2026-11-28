"""Unfilled receipt: the evidence of discharge, CC 319-320; Venosa p.93. Ink on paper, no frame.

The cord of the bond is tied off in a square at the head of the sheet: the debt is discharged.
Field lengths are typographic, never amounts or a fictional transaction.
"""
from . import svg as S
from .tgc01_hand import cord, rule, name, gloss


def build(p):
    out = [cord(20, 200, 34, amp=6, half=18, taper=24), S.rect(205, 29, 10, 10, fill=S.PAPER, stroke=S.INK, stroke_width=1.8)]
    out.append(name(232, 39, 'Quitação', size=14))
    for y, label in [(96, 'Valor e espécie da dívida'), (148, 'Devedor, ou quem pagou'), (200, 'Tempo e lugar do pagamento')]:
        out.append(gloss(20, y, label, size=17))
        out.append(rule(f'M20,{y + 12} H460', S.MUTED, 1))
    out.append(rule('M200,262 H460', S.INK, 1))
    out.append(name(200, 284, 'Assinatura do credor', size=12.5))
    return S.svg(480, 300, 'Recibo de quitação: campos do art. 320, sem preenchimento', out), []
