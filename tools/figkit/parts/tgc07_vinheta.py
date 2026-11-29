"""Aula 07 chapter openers: the stretch of the cord this chapter is about, one mark naming its move.
params: mode = intencao | criterios | pothier | qualificacao | integracao | protecao. Hand: tgc01_hand (o vinculo)."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 96, 46


def _one(x0, x1, y=Y):
    return S.path(f'M{x0},{y} H{x1}', fill='none', stroke=S.DIF, stroke_width=2, stroke_linecap='round')


def _fade(x):
    return f'<g opacity="0.45">{x}</g>'


def build(p):
    m = p.get('mode', 'intencao')
    o = []
    if m == 'intencao':
        o += [_fade(H.cord(0, 450, Y, taper=24)), H.mark(470, Y, solid=True), H.cord(490, W, Y, taper=24),
              H.bracket(0, 450, Y - 24, up=True, col=S.INK2),
              H.name(6, 12, 'Letra', col=S.INK2), H.gloss(6, 82, 'o sentido literal da linguagem'),
              H.name(500, 24, 'Intenção'), H.gloss(500, 82, 'atende-se mais à intenção nelas consubstanciada')]
        t = 'Letra e intenção: a intenção pesa mais que o sentido literal'
    elif m == 'criterios':
        for x, nm, gl in [(120, 'Art. 85 · 1916', 'a intenção já tinha primazia'),
                          (540, 'Arts. 112 e 113 · 2002', 'boa-fé objetiva e usos'),
                          (960, 'Lei 13.874/2019', 'critérios e regras pactuadas')]:
            o += [H.mark(x, Y, solid=(x == 960)), H.name(x, 24, nm, anchor='middle'), H.gloss(x, 82, gl, anchor='middle')]
        o += [H.cord(130, 530, Y, taper=24), H.cord(550, 950, Y, taper=24)]
        t = 'Do art. 85 de 1916 aos arts. 112 e 113 e à Lei 13.874 de 2019'
    elif m == 'pothier':
        for x, nm, gl in [(150, 'Efeito', 'efeito útil, não efeito nenhum'),
                          (540, 'Conjunto', 'as cláusulas se explicam entre si'),
                          (930, 'Alcance', 'a cláusula genérica cobre só o tratado')]:
            o += [H.mark(x, Y, solid=(x == 930)), H.name(x, 24, nm, anchor='middle'), H.gloss(x, 82, gl, anchor='middle')]
        o += [H.cord(0, 140, Y, taper=24), H.cord(160, 530, Y, taper=24), H.cord(550, 920, Y, taper=24), _one(940, W)]
        t = 'Três regras de Pothier: efeito, conjunto e alcance'
    elif m == 'qualificacao':
        o += [H.cord(0, 880, Y, taper=24), H.mark(900, Y, solid=True), _one(910, W),
              H.bracket(0, 880, Y - 24, up=True, col=S.INK2),
              H.name(6, 12, 'O todo do contrato', col=S.INK2), H.name(780, 82, 'Qualificação', anchor='end'),
              H.gloss(6, 82, 'o contrato se qualifica pelo conjunto')]
        t = 'O todo do contrato define sua qualificação'
    elif m == 'integracao':
        o += [H.cord(0, 410, Y, taper=24), H.mark(420, Y), H.mark(660, Y),
              H.rule(f'M428,{Y - 6} C480,{Y - 34} 600,{Y - 34} 652,{Y - 6}', S.INK2, 1.0, '2 5'),
              H.cord(670, W, Y, taper=24), H.name(540, 24, 'Lacuna', col=S.INK2, anchor='middle'),
              H.gloss(540, 82, 'a inserção recompõe o conteúdo declarado', anchor='middle')]
        t = 'Lacuna: a inserção recompõe o conteúdo declarado'
    else:
        o += [H.cord(0, 520, Y, taper=24), H.mark(540, Y, solid=True), _one(550, W),
              _fade(S.path(f'M550,{Y} C600,{Y} 620,{Y + 16} 700,{Y + 22}', fill='none', stroke=S.DIF, stroke_width=1.0, stroke_dasharray='2 5')),
              H.name(6, 24, 'Predisponente'), H.gloss(6, 82, 'quem redigiu escolheu as cláusulas'),
              H.name(600, 24, 'Aderente'), H.gloss(600, 82, 'a ambiguidade se lê a seu favor')]
        t = 'Contrato de adesão: a ambiguidade se interpreta a favor do aderente'
    return S.svg(W, HT, t, o).replace(f'viewBox="0 0 {W} {HT}"', f'viewBox="0 -12 {W} {HT + 24}"', 1), []
