"""Aula 09 chapter openers: the stretch of cord each chapter is about, one mark naming its move (o vinculo hand).
params: mode = causas | lesao | teorias | riscos | remedios | base."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


class _H:
    """tgc01_hand with the type nudged up so labels stay >= 10.5px rendered at 1000x650."""
    cord, rule, mark, bracket = staticmethod(H.cord), staticmethod(H.rule), staticmethod(H.mark), staticmethod(H.bracket)
    name = staticmethod(lambda x, y, s, **k: H.name(x, y, s, **{**k, 'size': max(k.get('size', 13.5), 13.5)}))
    gloss = staticmethod(lambda x, y, s, **k: H.gloss(x, y, s, **{**k, 'size': max(k.get('size', 14.5), 14.5)}))
    art = staticmethod(lambda x, y, s, **k: H.art(x, y, s, **{**k, 'size': max(k.get('size', 13.5), 13.5)}))




def build(p):
    H = _H
    m = p.get('mode', 'causas')
    o = []
    if m == 'causas':      # the cord from signing to execution: the imbalance can already be there, or arrive later
        o += [H.cord(0, W, Y, taper=24), H.rule(f'M420,{Y - 18} V{Y + 18}', S.INK, 1.4),
              H.bracket(0, 410, 16, up=True), H.bracket(430, W, 16, up=True),
              H.name(6, 90, 'Formação'), H.gloss(118, 90, 'o desequilíbrio já pode estar aqui'),
              H.name(430, 90, 'Execução'), H.gloss(530, 90, 'ou surgir depois'),
              H.mark(420, Y, solid=True, r=4.5)]
        t = 'Formação e execução: o desequilíbrio pode nascer em qualquer das duas'
    elif m == 'lesao':     # lesão is measured at the signing only
        o += [H.cord(0, W, Y, taper=24), H.mark(60, Y, solid=True),
              H.bracket(60, 190, 16, up=True), H.rule(f'M190,{Y - 16} V{Y + 16}', S.INK, 1.4),
              H.name(60, 82, 'Art. 157'), H.gloss(168, 82, 'a desproporção se mede ao contratar'),
              H.gloss(260, 30, 'a execução futura fica de fora', col=S.MUTED)]
        t = 'Lesão: a desproporção se mede no momento da contratação'
    elif m == 'teorias':   # a dated cord: sequence by position only, years as stated
        pts = [(90, '1850', 'Windscheid', 24), (520, '1918', 'Lei Faillot', 82), (640, '1921', 'Oertmann', 24), (800, '1942', 'Modelo italiano', 82)]
        o += [H.cord(0, W, Y, taper=24)]
        for x, yr, who, ty in pts:
            o += [H.mark(x, Y, r=4.5, solid=True), H.art(x + 10, 36 if ty == 24 else 66, yr), H.name(x + 52, 36 if ty == 24 else 66, who, size=11.5)]
        t = 'Da pressuposição de 1850 ao modelo italiano de 1942'
    elif m == 'riscos':    # a cord in its margin of oscillation; one strand leaves it
        o += [H.rule(f'M0,{Y - 22} H760', S.INK2, 0.8), H.rule(f'M0,{Y + 22} H760', S.INK2, 0.8),
              H.cord(0, 740, Y, amp=11, half=22, taper=24),
              S.path(f'M740,{Y} C790,{Y} 800,{Y - 42} 860,{Y - 42} H{W - 20}', fill='none', stroke=S.CONC, stroke_width=2, stroke_linecap='round'),
              H.rule(f'M740,{Y - 12} V{Y + 12}', S.CONC, 2.0),
              H.name(6, 90, 'Margem de oscilação'), H.gloss(228, 90, 'o ganho e a perda normais do contrato'),
              H.name(860, 90, 'Fato estranho à álea', col=S.CONC)]
        t = 'Margem de oscilação e fato estranho à álea'
    elif m == 'remedios':  # the cord forks: resolução cuts, modificação re-ties
        o += [H.cord(0, 380, Y, taper=24), H.mark(380, Y, solid=True),
              S.path(f'M380,{Y} C440,{Y} 450,{Y - 24} 510,{Y - 24} H700', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
              H.rule(f'M700,{Y - 38} V{Y - 10}', S.CONC, 2.0),
              S.path(f'M380,{Y} C440,{Y} 450,{Y + 22} 510,{Y + 22} H1000', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round'),
              H.rule(f'M650,{Y + 12} V{Y + 32}', S.INK, 1.2), H.rule(f'M664,{Y + 12} V{Y + 32}', S.INK, 1.2),
              H.name(716, Y - 18, 'Resolução'), H.art(812, Y - 18, 'art. 478'),
              H.name(676, 88, 'Modificação equitativa'), H.art(860, 88, 'art. 479')]
        t = 'O vínculo se bifurca em resolução e modificação equitativa'
    else:                  # base: the cord runs on a base; the base is lost at one point
        o += [H.cord(60, 900, Y - 6, amp=6, taper=24), H.mark(60, Y - 6), H.mark(900, Y - 6, solid=True),
              H.rule(f'M60,{Y + 20} H470', S.INK2, 1.0), H.rule(f'M530,{Y + 20} H900', S.INK2, 1.0),
              H.rule(f'M498,{Y + 8} V{Y + 32}', S.CONC, 2.0),
              H.name(60, 90, 'Base comum'), H.name(498, 90, 'Quebra da base', col=S.CONC, anchor='middle'),
              H.gloss(930, Y - 2, 'cumprir ainda é possível', size=13)]
        t = 'Base comum do contrato e quebra da base'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
