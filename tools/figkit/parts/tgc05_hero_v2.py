"""Aula 05 hero variant 2: ledger. Hairline rows, one contract a row; the cord runs left to right and takes a hollow
mark under each regime it switches on. Items 1,2,3,4,8 of the craft sheet; surprise: Doação alone ends in orange."""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc05_campo import tr

COLS = [('vícios redibitórios', 'utilidade da coisa', 520), ('evicção', 'direito transmitido', 660),
        ('álea assumida', 'resultado suportado', 800), ('interpretação estrita', 'benefício não se amplia', 960)]


def build(p):
    o = []
    for t, g, x in COLS:
        o += [name(x, 26, t, anchor='middle', size=11.5, col=S.CONC if 'estrita' in t else S.INK),
              gloss(x, 46, g, anchor='middle', size=13), rule(f'M{x},58 V352', S.GRID, 1.0)]
    rows = [('doacao', 'Doação pura', 'vantagem sem encargo', [3]), ('lotes', 'Lotes de Vandir', 'preço e lotes definidos', [0, 1]),
            ('capital', 'Integralização', 'imóvel por quotas', [0, 1]), ('swap', 'Swap', 'oscilação assumida', [2]),
            ('loteria', 'Projeto de loteria', 'remuneração incerta', [2])]
    for i, (ident, lab, note, on) in enumerate(rows):
        y = 96 + i * 62
        o.append(rule(f'M20,{y + 28} H1060', S.GRID, 1.0))
        x_end = COLS[max(on)][2]
        body = [mark(24, y), name(40, y + 4, lab, size=12.5), gloss(40, y + 22, note, size=13.5)]
        if ident == 'doacao':
            body.append(S.path(f'M440,{y} H{x_end}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'))
        else:
            body.append(cord(440, x_end, y, amp=6.5, half=24, taper=30))
        for k in on:
            body.append(mark(COLS[k][2], y, S.CONC if k == 3 else S.INK, 5, solid=True))
        o.append(f'<g data-thread="{ident}" data-fio="{ident}" tabindex="0" role="button" aria-label="Traçar {lab}" aria-pressed="false">'
                 + S.rect(14, y - 24, 1050, 54, fill='none', pointer_events='all') + ''.join(body) + '</g>')
    # the classification survives: a hairline bracket in the left margin groups the rows (V1/V3 structure)
    for y0, y1, lab in [(96, 96, 'gratuito'), (158, 220, 'oneroso · sem álea'), (282, 344, 'oneroso · com álea')]:
        o += [rule(f'M252,{y0 - 20} H246 V{y1 + 20} H252', S.INK2, 1.0), name(262, (y0 + y1) / 2 + 4, lab, col=S.INK2, size=11.5)]
    return S.svg(1080, 380, 'Registro: cada contrato tem sua corda até os regimes que aciona', o), []
