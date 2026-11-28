"""Aula09 chapter plates in the course's hand. mode=diptico|genealogia|base.
Diptico: categorical moments of imbalance, CC157 §1 / Venosa 70; no quantities.
Genealogia: families of explanations, Dias 331-333 / Luis Renato 29-30; conceptual branches, not direct influence.
Base: a pier under a span, Luis Renato 28-30 / Dias 332; performance remains possible after the common purpose goes.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, art

T = S.text


def build(p):
    mode = p.get('mode', 'diptico'); o = []
    if mode == 'diptico':
        for x, title, later in [(30, 'lesão · na celebração', False), (540, 'imprevisão · depois', True)]:
            x1 = x + 400
            o += [name(x, 30, title, size=11.5), rule(f'M{x},202 H{x1}', S.INK2, 1.0),
                  name(x, 246, 'assinatura', size=11, col=S.INK2), name(x1, 246, 'cumprimento', anchor='end', size=11, col=S.INK2)]
            if not later:
                o += [cord(x + 10, x1 - 10, 120, amp=6, half=24), mark(x, 120), S.rect(x1 - 6, 114, 12, 12, fill=S.PAPER, stroke=S.INK, stroke_width=1.8),
                      rule(f'M{x},112 V210', S.CONC, 2.0)]
                for xx in range(x + 90, x1 - 40, 78):
                    o.append(rule(f'M{xx},130 V192', S.CONC, 1.0, '2 4'))
            else:
                o += [S.path(f'M{x},202 H{x + 160} C{x + 220},202 {x + 220},120 {x + 280},120 H{x1 - 10}', fill='none', stroke=S.DIF, stroke_width=2.0),
                      cord(x + 280, x1 - 10, 120, amp=6, half=24), mark(x, 202), S.rect(x1 - 6, 114, 12, 12, fill=S.PAPER, stroke=S.INK, stroke_width=1.8),
                      rule(f'M{x1 + 16},126 V196 M{x1 + 11},191 L{x1 + 16},196 L{x1 + 21},191', S.CONC, 1.0)]
            o += [gloss(x, 282, 'desproporção originária' if not later else 'alteração superveniente', size=15),
                  art(x, 306, 'CC 157 · valores ao contratar' if not later else 'CC 478 · evento e risco a apurar')]
        o.append(rule('M510,24 V316', S.GRID))
        return S.svg(1000, 330, 'Díptico: distância entre prestações presente ao contratar ou produzida posteriormente', o), []
    if mode == 'genealogia':
        o += [cord(40, 190, 160, amp=6, half=22), mark(40, 160),
              rule('M190,160 C240,160 240,86 290,86 H440 C490,86 490,52 540,52 H800 M440,86 C490,86 490,168 540,168 H800', S.INK, 1.0),
              S.path('M190,160 C240,160 240,290 290,290 H800', fill='none', stroke=S.DIF, stroke_width=2.0)]
        for x, y, nm, sub in [(290, 86, 'Windscheid', 'pressuposição · 1850'), (570, 52, 'Oertmann', 'base subjetiva · 1921'),
                              (570, 168, 'Larenz', 'base objetiva'), (290, 290, 'imprevisão', 'evento e repercussão não previstos')]:
            o += [mark(x, y, r=5.5), name(x + 14, y - 12, nm, size=11.5), gloss(x + 14, y + 20, sub, size=13.5)]
        o += [name(40, 204, 'rebus sic stantibus', size=11.5), gloss(40, 224, 'estado das coisas', size=13.5),
              art(800, 316, 'CC 317 / 478', anchor='end', size=12)]
        return S.svg(900, 340, 'Genealogia conceitual: pressuposição, base e imprevisão', o), []
    if mode == 'base':
        for x, gone in [(30, False), (520, True)]:
            title = 'circunstância desaparecida' if gone else 'circunstância comum'
            o += [name(x, 30, title, size=11.5),
                  rule(f'M{x},228 H{x + 440}', S.INK2, 1.0)] + S.hatch(x, 228, 440, 9, step=10, stroke=S.GRID, stroke_width=1)
            o += [cord(x + 20, x + 420, 108, amp=6, half=24), mark(x + 20, 108), mark(x + 420, 108)]
            for xx in (x + 20, x + 420):
                o.append(rule(f'M{xx - 6},114 V228 M{xx + 6},114 V228', S.INK, 1.0))
            px = x + 220
            o.append(rule(f'M{px - 12},114 V228 M{px + 12},114 V228', S.MUTED if gone else S.INK, 1.0, '3 5' if gone else None))
            if gone:
                o.append(rule(f'M{px - 14},158 L{px - 4},168 L{px + 5},152 L{px + 15},162', S.CONC, 2.0))
            o += [gloss(x, 274, 'o cumprimento ainda é possível' if gone else 'fim compartilhado sustenta a operação', size=15),
                  gloss(x, 298, 'a utilidade comum se perdeu' if gone else 'a base comum sob as duas partes', size=13.5, col=S.INK2)]
        return S.svg(1000, 316, 'Metáfora da base: o vão permanece e o apoio comum desaparece', o), []
    raise ValueError('Unknown mode: ' + mode)
