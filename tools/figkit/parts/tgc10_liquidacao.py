"""Three states of paired lines: Venosa p.95; Caio Mário p.142. Ink on paper, no boxes.

The fold unwinds exchanged performances; a detached end preserves consumed use.
No numerical scale. Narrow enough for the reading-side panel and a phone.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import strand


def build(p):
    state = p.get('state', 1)
    out = []
    if state in (1, 2):
        for y, label in [(88, 'Coisa recebida'), (182, 'Preço recebido')]:
            out.append(name(22, y - 22, label, size=12))
            out.append(cord(22, 336, y + 12, amp=7, half=22, taper=28))
            out.append(mark(22, y + 12, S.INK, r=5))
            if state == 2:
                out.append(S.path(f'M336,{y+12} C366,{y+12} 366,{y+60} 330,{y+60} H52 Q22,{y+60} 22,{y+34}', fill='none', stroke=S.DIF, stroke_width=1.6, stroke_dasharray='2 5'))
        out.append(gloss(22, 298, 'Troca recebida' if state == 1 else 'Restituir de ambos os lados', size=18, col=S.INK if state == 1 else S.DIF))
    else:
        out.append(name(22, 66, 'Relação continuada', size=12))
        out.append(cord(22, 190, 130, amp=7, half=22, taper=28))
        out.append(mark(22, 130, S.INK, r=5))
        out.append(rule('M216,100 V160', S.CONC, 2))
        out.append(rule('M228,130 H338', S.MUTED, 1.2, '2 5'))
        out.append(gloss(22, 218, 'Fruição passada preservada', size=18))
        out.append(gloss(22, 262, 'Futuro encerrado', size=18, col=S.CONC))
    return S.svg(360, 330, 'Liquidação: estado ' + str(state), out), []
