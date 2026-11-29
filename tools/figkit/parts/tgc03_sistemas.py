"""Aula 03 c6, a passage turned into a timeline: the four systems for the moment of conclusion between absent parties,
with art. 434's three exceptions and art. 435's place on its own rule."""
from . import svg as S
from . import tgc01_hand as H

W, HT, Y = 1083, 296, 96


def build(p):
    xs = [(130, 'Declaração'), (410, 'Expedição'), (690, 'Recepção'), (970, 'Informação')]
    o = [H.cord(60, 1030, Y, taper=30)]
    for x, n in xs:
        on = n == 'Expedição'
        o += [H.mark(x, Y, r=6.5, solid=on), H.name(x, Y - 26, n, anchor='middle', size=14.5, col=S.DIF if on else S.INK)]
    o += [H.gloss(410, Y - 46, 'a regra do art. 434', anchor='middle', col=S.DIF),
          H.gloss(970, Y - 46, 'preferida por Medeiros da Fonseca', anchor='middle', size=14.5),
          H.gloss(130, Y - 46, 'critério distinto dos demais', anchor='middle', size=14.5)]
    # the three exceptions hang from expedição as orange drops
    ex = [(300, 'retratação oportuna', 'art. 433'), (410, 'compromisso de esperar', ''), (520, 'chegada no prazo convencionado', '')]
    for x, a, b in ex:
        o += [H.rule(f'M410,{Y + 8} C410,{Y + 34} {x},{Y + 30} {x},{Y + 56}', S.CONC, 1.0), H.mark(x, Y + 60, r=3.5, col=S.CONC, solid=True)]
    o += [H.gloss(292, Y + 84, 'retratação oportuna', anchor='end', size=13), H.art(292, Y + 100, 'art. 433', anchor='end', size=14.5),
          H.gloss(410, Y + 84, 'compromisso de esperar', anchor='middle', size=13),
          H.gloss(528, Y + 84, 'chegada no prazo', anchor='start', size=13), H.gloss(528, Y + 100, 'convencionado', anchor='start', size=13),
          H.name(410, Y + 122, 'Expedição mitigada', anchor='middle', size=14.5, col=S.CONC)]
    # place: its own ruler, tied to the proposal, not to any of the four moments
    yl = 272
    o += [H.rule(f'M60,{yl} H1030', S.INK2, 0.6), H.mark(130, yl, r=5, solid=True),
          H.name(150, yl - 10, 'Lugar', size=14.5), H.gloss(210, yl - 10, 'onde foi proposto', size=13), H.art(372, yl - 10, 'art. 435', size=14.5)]
    return S.svg(W, HT, 'Os quatro momentos da conclusão entre ausentes e o lugar, que segue a proposta', o), []
