"""Aula 08 portrait hero (MOBILE.md §3): The contractual position sleeve sliding along a vertical cord (350px)."""
from . import svg as S
from . import tgc01_hand as H

W, HT = H.PORTRAIT_W, 450
CX = 68


def build(p):
    o = [
        # Cedente leaving (dashed off-axis at top)
        H.rule(f'M{CX},54 C{CX - 28},74 {CX - 42},88 {CX - 44},118', S.INK2, 1.3, dash='4 4'),
        H.mark(CX - 44, 118, S.INK2, r=5.0),
        H.name(112, 42, 'Cedente · sai', col=S.INK2, portrait=True),
        H.gloss(112, 60, 'deixa a posição contratual', portrait=True),

        # Cessionário entering on the main cord
        H.cord(54, 376, CX, amp=6.5, half=22, taper=24, portrait=True),
        H.mark(CX, 54, S.DIF, solid=True, portrait=True),
        H.name(112, 102, 'Cessionário · entra', col=S.DIF, portrait=True),
        H.gloss(112, 120, 'assume o mesmo contrato', portrait=True),

        # The Sleeve around the cord (y=170..278) with 3 pendants
        H.rule(f'M{CX - 16},170 V278 M{CX + 16},170 V278', S.INK, 2.0),
        H.rule(f'M{CX - 16},170 H{CX + 16} M{CX - 16},278 H{CX + 16}', S.INK, 1.4),
        H.leader(CX + 18, 192, 114, 192, S.DIF),
        H.name(120, 196, 'Créditos', col=S.DIF, portrait=True),
        H.leader(CX + 18, 224, 114, 224, S.INK),
        H.name(120, 228, 'Débitos', col=S.INK, portrait=True),
        H.leader(CX + 18, 256, 114, 256, S.INK2),
        H.name(120, 260, 'Potestativos', col=S.INK2, portrait=True),
        H.gloss(120, 286, 'a posição passa como unidade', col=S.DIF, portrait=True),

        # Cedido at the foot with anuência gate
        H.rule(f'M{CX - 22},336 H{CX + 22}', S.CONC, 2.0),
        H.gloss(112, 340, 'anuência do cedido', col=S.CONC, portrait=True),
        H.mark(CX, 376, S.INK, solid=True, portrait=True),
        H.name(112, 374, 'Cedido', portrait=True),
        H.gloss(112, 392, 'permanece no mesmo vínculo', portrait=True),
    ]
    return S.svg(W, HT, 'Cessão da posição contratual: a luva sobre o vínculo (versão vertical)', o), []
