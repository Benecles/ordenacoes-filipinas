"""Aula 08 page-layer figures in the course hand (o vinculo), nothing boxed.
params: mode = silencio | sucessoes.
silencio: a ledger. Rows are the figures that put a new person in a bond; columns say what is asked of the one who
  stays and what his silence means. Hairlines only; the row the lesson is about (posição inteira) takes the 2px cord.
sucessoes: a triptych, one small frame per legal succession (morte, estabelecimento, locação). The cord changes holder
  where the law says so; orange marks only the limits (obrigações personalíssimas, noventa dias, art. 8º)."""
from . import svg as S
from . import tgc01_hand as H


def _silencio():
    o = []
    X1, X2, X3 = 250, 270, 620
    o += [H.name(0, 22, 'Figura', S.INK2, size=11.5), H.name(X2, 22, 'O que se pede a quem permanece', S.INK2, size=11.5),
          H.name(X3, 22, 'O silêncio vale como', S.INK2, size=11.5), H.rule('M0,34 H900', S.INK, 1.0)]
    rows = [('Cessão de crédito', 'art. 290', 'ciência do devedor, sem autorização', 'ciencia', None, None),
            ('Assunção de dívida', 'art. 299', 'consentimento expresso do credor', 'corte', 'recusa, depois do prazo', 'corte'),
            ('Imóvel hipotecado', 'art. 303', 'credor notificado, trinta dias para impugnar', 'ciencia', 'assentimento tácito', 'tacito'),
            ('Locação predial', 'Lei 8.245/91, art. 13', 'consentimento prévio e escrito', 'corte', None, None),
            ('Posição inteira', 'cedido', 'concordância de quem permanece', 'corte', 'só nas condições do art. 111', 'regra')]
    y = 34
    for i, (nm, art, ask, k1, sil, k2) in enumerate(rows):
        h = 62
        yc = y + h / 2
        last = i == len(rows) - 1
        o.append(H.rule(f'M0,{y + h} H900', S.INK if last else S.GRID, 2.0 if last else 1.0))
        o.append(H.name(0, yc - 3, nm, S.DIF if last else S.INK, size=12.5))
        o.append(H.art(0, yc + 15, art, size=12))
        # mark for what is asked
        if k1 == 'ciencia':
            o.append(H.mark(X1, yc, S.INK, r=4.5))
        else:
            o.append(H.rule(f'M{X1},{yc - 11} V{yc + 11}', S.CONC, 2.0))
        o.append(H.gloss(X2, yc + 5, ask, size=15))
        if sil:
            if k2 == 'corte':
                o.append(H.rule(f'M{X3 - 20},{yc - 11} V{yc + 11}', S.CONC, 2.0))
            elif k2 == 'tacito':
                o.append(H.mark(X3 - 20, yc, S.DIF, r=4.5, solid=True))
            else:
                o.append(H.rule(f'M{X3 - 26},{yc} H{X3 - 14}', S.INK2, 1.0))
            o.append(H.gloss(X3, yc + 5, sil, size=15))
        else:
            o.append(H.rule(f'M{X3 - 24},{yc} H{X3 - 12}', S.GRID, 1.0))
        y += h
    return S.svg(900, y + 10, 'Cessão de crédito, assunção de dívida, imóvel hipotecado, locação predial e posição inteira: o que se pede a quem permanece e o valor do silêncio', o).replace(f'viewBox="0 0 900 {y + 10}"', f'viewBox="-8 0 916 {y + 10}"', 1)


def _sucessoes():
    o = []
    xs = (0, 372, 744)
    heads = (('Morte', 'art. 1.784'), ('Estabelecimento', 'art. 1.148'), ('Locação', 'Lei 8.245/91'))
    for x, (a, b) in zip(xs, heads):
        o += [H.name(x, 22, a, size=12.5), H.art(x + 336, 22, b, anchor='end', size=12), H.rule(f'M{x},34 H{x + 336}', S.INK, 1.0)]
    y = 122
    # morte
    x = xs[0]
    o += [H.cord(x + 14, x + 300, y, taper=24), H.mark(x + 14, y, S.MUTED), H.mark(x + 300, y, S.DIF, solid=True),
          H.name(x + 14, y - 22, 'Falecido', S.INK2, size=13.5), H.name(x + 300, y - 22, 'Herdeiros', S.DIF, anchor='end', size=13.5),
          H.gloss(x, 226, 'a herança passa com a abertura da sucessão', size=14),
          S.path(f'M{x + 150},{y + 4} V{y + 32}', fill='none', stroke=S.DIF, stroke_width=1.2, stroke_linecap='round', opacity='0.55'),
          H.rule(f'M{x + 140},{y + 36} H{x + 160}', S.CONC, 2.0),
          H.gloss(x + 150, 184, 'só se extinguem as obrigações personalíssimas', S.CONC, anchor='middle', size=14)]
    # estabelecimento
    x = xs[1]
    o += S.hatch(x + 150, y - 26, 110, 52, step=8, stroke=S.INK2, stroke_width=0.5, opacity='0.55')
    o += [H.cord(x + 14, x + 300, y, taper=24), H.mark(x + 14, y, S.MUTED), H.mark(x + 300, y, S.DIF, solid=True),
          H.name(x + 14, y - 40, 'Alienante', S.INK2, size=13.5), H.name(x + 300, y - 40, 'Adquirente', S.DIF, anchor='end', size=13.5),
          H.gloss(x, 226, 'o adquirente se sub-roga nos contratos', size=14),
          H.bracket(x + 150, x + 260, y + 40, up=False, col=S.CONC),
          H.gloss(x + 205, 184, 'terceiros rescindem em noventa dias', S.CONC, anchor='middle', size=14)]
    # locação
    x = xs[2]
    o += [H.cord(x + 14, x + 76, y, taper=16), H.mark(x + 14, y, S.MUTED),
          H.name(x + 14, y - 40, 'Locatário', S.INK2, size=13.5)]
    for dy, nm, art in ((-44, 'Herdeiros', 'art. 10'), (0, 'Cônjuge que permanece', 'art. 12'), (44, 'Adquirente', 'art. 8º')):
        o.append(S.path(f'M{x + 76},{y} C{x + 98},{y} {x + 98},{y + dy} {x + 106},{y + dy}', fill='none', stroke=S.DIF,
                        stroke_width=2 if dy == 0 else 1.2, stroke_linecap='round', opacity=None if dy == 0 else '0.7'))
        o += [H.mark(x + 106, y + dy, S.DIF, r=4.5, solid=True), H.name(x + 120, y + dy - 1, nm, S.INK, size=13.5),
              H.art(x + 120, y + dy + 14, art, size=12)]
    o.append(H.gloss(x, 226, 'a lei prevê as modalidades de continuidade', size=14))
    return S.svg(1080, 244, 'Três sucessões determinadas pela lei: morte, estabelecimento e locação', o).replace('viewBox="0 0 1080 244"', 'viewBox="-10 0 1100 244"', 1)


def build(p):
    m = p.get('mode', 'silencio')
    fn = {'silencio': _silencio, 'sucessoes': _sucessoes}.get(m)
    if fn is None:
        raise ValueError(f'unknown Aula 08 craft mode: {m}')
    return fn(), []
