"""Aula 05 chapter openers: the stretch of the cord this chapter is about, one mark naming its move.
params: mode = vantagens | risco | defeitos | eviccao | forma | tempo. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def N(x, y, s, **kw):
    return H.name(x, y, s, size=14.5, **kw)


def _one(x0, x1, y):
    return S.path(f'M{x0},{y} H{x1}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round')


def build(p):
    m = p.get('mode', 'vantagens')
    o = []
    if m == 'vantagens':
        o += [H.cord(0, 520, Y, taper=24), H.mark(520, Y, solid=True), _one(526, W, Y),
              N(6, 24, 'Oneroso'), H.gloss(6, 82, 'cada vantagem tem seu encargo'),
              N(540, 24, 'Gratuito', col=S.INK2), H.gloss(540, 82, 'uma só vontade carrega o peso')]
        t = 'Oneroso: duas vertentes torcidas; gratuito: uma só'
    elif m == 'risco':
        o += [H.cord(0, 600, Y, amp=9, taper=24), H.mark(600, Y),
              H.rule(f'M612,{Y} C650,{Y - 22} 690,{Y + 22} 730,{Y}', S.DIF, 1.0, '2 5'),
              N(6, 24, 'Comutativo'), N(620, 24, 'Álea', col=S.CONC),
              H.gloss(620, 82, 'a incerteza entra no objeto do contrato')]
        t = 'Álea: o vínculo segue por incerteza assumida'
    elif m == 'defeitos':
        o += [H.cord(0, 540, Y, taper=24), H.rule(f'M540,{Y - 15} V{Y + 15}', S.CONC, 2.0), _one(548, W - 200, Y),
              H.mark(540, Y), N(500, 24, 'Vício', col=S.CONC, anchor='end'),
              H.gloss(6, 82, 'a utilidade da coisa entregue')]
        t = 'Vício redibitório: o defeito oculto corta a utilidade da coisa'
    elif m == 'eviccao':
        o += [H.bracket(60, 420, 22, up=False, col=S.CONC), N(60, 12, 'Direito anterior', col=S.CONC),
              H.cord(60, 760, Y + 8, taper=24), H.mark(60, Y + 8), H.mark(420, Y + 8), H.mark(760, Y + 8, solid=True),
              H.rule(f'M815,{Y + 20} L825,{Y - 4}', S.CONC, 2.0),
              H.gloss(850, Y + 12, 'o título é atingido', col=S.CONC)]
        t = 'Evicção: um direito anterior à compra atinge o título do adquirente'
    elif m == 'forma':
        for x, nm in [(120, 'Consensual'), (480, 'Formal'), (840, 'Real')]:
            o += [H.mark(x, Y, solid=(nm == 'Real')), N(x, 82, nm, anchor='middle')]
        o += [H.cord(130, 470, Y, taper=24), H.cord(490, 830, Y, taper=24), _one(850, W, Y)]
        t = 'Consensual, formal e real: três momentos em que o contrato se forma'
    else:
        o += [H.cord(0, 400, Y, taper=24), H.mark(400, Y, solid=True),
              '<g opacity="0.45">' + H.cord(420, W, Y, taper=24) + '</g>',
              N(6, 24, 'Instantânea'), N(440, 24, 'Trato sucessivo'),
              H.gloss(440, 82, 'o uso continua no período seguinte')]
        t = 'Execução instantânea esgota o vínculo; a sucessiva o prolonga'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
