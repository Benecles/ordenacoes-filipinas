"""Interpretation drawings in the course hand (tgc01_hand: ink, cord, no boxes), fixed to Aula 07's assigned reading.

assinatura: REsp 1.013.976, p. 1 (schematic, not a facsimile).
rebanho: Venosa pp. 63–64; silhouettes do not enumerate the herd.
quotas: REsp 15.339, escritura's 49%; 100 marks express percentage,
not a count of companies or beneficiaries.
lacuna: Venosa p. 65, three analytical states, not a chronology.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket


def label(x, y, words, tone=S.INK, size=18, anchor=None):
    return S.text(x, y, words, size=size, family=S.SERIF, fill=tone, anchor=anchor)


def textlines(x, y0, rows):
    """The body of a document as hairline rules, no sheet around it."""
    return [rule(f'M{x},{y} H{e}', S.GRID, 1.0) for y, e in zip(range(y0, y0 + 16 * len(rows), 16), rows)]


def assinatura():
    o = [name(86, 40, 'mútuo · esquema da assinatura', size=12.5)]
    o += textlines(86, 66, [520, 492, 520, 465])
    o += [mark(98, 168, S.INK), name(116, 173, 'sociedade devedora', S.INK),
          mark(98, 224, S.DIF), name(116, 229, 'sócio · coobrigado', S.DIF),
          cord(300, 440, 224, amp=7, half=24), mark(448, 224, S.DIF, solid=True),
          rule('M390,262 Q414,230 402,261 Q429,245 438,260 Q450,270 471,249 M442,267 L502,254', S.INK, 1.6),
          rule('M378,282 H520', S.INK, 1.0),
          gloss(378, 306, 'assinatura no contrato', size=15),
          label(86, 365, 'O nome “avalista” não cria título de crédito.', S.CONC, 17),
          rule('M86,342 H260', S.CONC, 1.0)]
    return S.svg(650, 390, 'Assinatura no mútuo: a obrigação decorre do conteúdo da avença', o)


def sheep(x, y, small=False, conceived=False):
    k = .56 if small else 1
    # An unborn lamb is enclosed by the mother's body: membership without visibility.
    o = [f'<g transform="translate({x} {y}) scale({k})">',
         S.path('M0,0 C-12,-15 1,-31 14,-28 C22,-42 42,-39 49,-29 C67,-35 79,-20 72,-8 C86,4 70,17 56,12 C36,22 12,16 0,0 Z',
                fill=S.PAPER, stroke=S.INK, stroke_width=1.2),
         S.path('M66,-17 Q96,-29 96,-7 L83,1 L72,-1 M14,13 V34 M51,15 V34',
                fill='none', stroke=S.INK, stroke_width=1.2)]
    if conceived:
        o += [S.path('M24,-9 Q35,-21 47,-9 Q54,4 40,6 L28,3 Z', fill='none', stroke=S.DIF, stroke_width=1.6)]
    o.append('</g>')
    return o


def rebanho():
    o = [S.path('M58,104 Q278,24 575,105', fill='none', stroke=S.MUTED, stroke_width=1.0),
         name(58, 40, 'venda do rebanho', size=13),
         cord(58, 575, 330, amp=8, half=26), mark(52, 330, S.DIF), mark(582, 330, S.DIF, solid=True),
         gloss(58, 366, 'As crias concebidas acompanham o conjunto.', S.DIF, size=16)]
    for x, y, pregnant in [(125, 151, True), (310, 143, False), (200, 244, True), (420, 228, False)]:
        o += sheep(x, y, conceived=pregnant)
    o += [rule('M169,146 L191,72', S.DIF, 1.0), gloss(203, 77, 'cria ainda não nascida', S.INK, size=16)]
    return S.svg(650, 385, 'O rebanho inclui as crias concebidas, mesmo desconhecidas', o)


def quotas():
    o = [name(32, 30, 'cada participação nas empresas', size=12.5),
         gloss(32, 56, '100 marcas = a totalidade; não o número de ações', size=14)]
    for i in range(100):
        x, y = 48 + (i % 10) * 25, 93 + (i // 10) * 25
        o.append(mark(x, y, S.INK, r=6, solid=i < 49))
    o += [label(330, 115, '49% atribuídos'), label(330, 142, 'aos beneficiários'),
          label(330, 207, 'Restante conservado'), label(330, 234, 'pelo instituidor'),
          cord(330, 603, 269, amp=7, half=24),
          label(330, 300, 'Fim: continuidade', S.DIF),
          label(330, 326, 'da organização', S.DIF)]
    return S.svg(650, 355, 'A divisão das participações servia à continuidade da organização', o)


def lacuna(state):
    o = [name(42, 52, 'conteúdo contratual', size=12.5)]
    o += textlines(42, 72, [350, 326, 350])
    o += textlines(42, 232, [350, 308, 350])
    if state == 1:
        # the cord is cut where the index disappeared
        o += [cord(42, 150, 162, amp=7, half=22, taper=20), cord(268, 378, 162, amp=7, half=22, taper=20),
              rule('M150,146 V178', S.CONC, 2.0), rule('M268,146 V178', S.CONC, 2.0),
              gloss(209, 140, 'correção monetária', S.INK, anchor='middle', size=16),
              gloss(209, 197, 'índice extinto', S.CONC, anchor='middle', size=16)]
        bottom = ['A previsão perdeu', 'seu índice.']
    elif state == 2:
        # the inserted strand fills precisely the gap
        o += [cord(42, 150, 162, amp=7, half=22, taper=20), cord(268, 378, 162, amp=7, half=22, taper=20),
              rule('M150,162 H268', S.DIF, 2.0), mark(150, 162, S.DIF, r=5), mark(268, 162, S.DIF, r=5),
              gloss(209, 140, 'índice próximo', S.DIF, anchor='middle', size=16),
              bracket(150, 268, 182, up=False, col=S.DIF)]
        bottom = ['Reconstrução da', 'declaração incompleta.']
    else:
        # external sources: the bond is held from outside by bracket, not by a replacement inserted in the text
        o += [cord(42, 378, 162, amp=7, half=24), mark(209, 162, S.CONC, r=6),
              gloss(209, 140, 'ponto não previsto', S.CONC, anchor='middle', size=16),
              rule('M42,200 V210 H378 V200', S.DIF, 1.4)]
        bottom = ['Efeitos integrados:', 'lei, usos, equidade.']
    for i, line in enumerate(bottom):
        o.append(label(42, 318 + i * 26, line, S.DIF if state > 1 else S.INK))
    return S.svg(420, 370, 'Lacuna contratual: ' + ' '.join(bottom), o)


def doacao():
    """REsp 1.938.997/MS: the earlier private instrument, the addendum and the deed, laid out in order."""
    o = []
    sheets = [(40, 'instrumento particular', '22.11.2012', 'encargo: construir', 'a “Arena Cultural”', S.INK),
              (370, 'aditivo', 'poucos dias depois', 'inexiste encargo', '', S.CONC),
              (700, 'escritura pública', 'forma do art. 108', 'doação pura e simples', '', S.INK)]
    for x, head, when, l1, l2, tone in sheets:
        o += [name(x, 52, head, size=13), gloss(x, 74, when, S.MUTED, size=14)]
        o += textlines(x, 100, [236, 214, 236])
        o.append(label(x, 190, l1, tone))
        if l2:
            o.append(label(x, 216, l2, S.DIF))
        o.append(rule(f'M{x},258 H{x + 140}', S.INK, 1.0))
    o += [cord(40, 318, 238, amp=8, half=26), mark(332, 238, S.DIF),
          rule('M346,222 V254', S.CONC, 2.0),
          rule('M364,238 H690', S.INK2, 1.0), rule('M684,232 L694,238 L684,244', S.INK2, 1.0),
          S.circle(902, 238, 24, fill='none', stroke=S.DIF, stroke_width=1.6),
          S.circle(902, 238, 15, fill='none', stroke=S.DIF, stroke_width=1),
          label(40, 340, 'O encargo não passou à escritura; a doação ficou pura e simples.', S.DIF)]
    return S.svg(1000, 372, 'Doação: o encargo do instrumento particular não chegou à escritura pública', o)


def escala(cx, tilt, left_n, right_n, title, note, stop):
    """Beam on a post; squares are what each pan carries. Positive tilt lowers the right pan."""
    lx, rx = cx - 190, cx + 190
    ly, ry = 130 - tilt, 130 + tilt
    o = [name(cx - 230, 40, title, size=13),
         rule(f'M{cx - 34},300 L{cx},136 L{cx + 34},300', S.INK, 1.0),
         rule(f'M{cx - 70},300 H{cx + 70}', S.INK, 1.0),
         rule(f'M{lx},{ly} L{rx},{ry}', S.INK, 2.0),
         mark(cx, 130, S.INK, r=6)]
    for px, py, n, who in [(lx, ly, left_n, 'dá o devedor'), (rx, ry, right_n, 'recebe o credor')]:
        o += [rule(f'M{px},{py} L{px - 62},{py + 70} M{px},{py} L{px + 62},{py + 70}', S.INK, 1.0),
              rule(f'M{px - 62},{py + 70} H{px + 62}', S.INK, 1.8)]
        for k in range(n):
            o.append(S.rect(px - 13 * n - 2 * (n - 1) + k * 30, py + 70 - 26, 26, 26,
                            fill=S.INK2 if who == 'dá o devedor' else S.DIF, stroke=S.INK, stroke_width=1))
        if who == 'dá o devedor':
            o.append(gloss(px, py - 26, who, S.INK2, anchor='middle', size=14))
        else:  # right pan: text stays inside the beam's box and above the beam, clear of its edge
            o.append(gloss(px - 4, py - 28, who, S.INK2, anchor='end', size=14))
    if stop:  # the pan rests on the stop: the reading cannot sink further than what was given (art. 114)
        top = ry + 72
        o += [rule(f'M{rx - 52},{top} H{rx + 52}', S.CONC, 3.0), rule(f'M{rx},{top} V300', S.CONC, 1.0),
              name(rx + 10, top + (300 - top) / 2 + 5, 'art. 114', S.INK2, anchor='start', size=12)]
    o.append(label(cx - 230, 354, note, S.DIF if not stop else S.CONC, 17))
    return o


def extrema():
    o = escala(250, 38, 1, 3, 'Contrato gratuito', 'leitura estrita: não vai além do que se deu', True)
    o += escala(750, 0, 2, 2, 'Contrato oneroso', 'equitativo equilíbrio entre os interesses', False)
    return S.svg(1000, 372, 'Gratuito: a balança pende e o art. 114 trava a leitura; oneroso: equilíbrio', o)


def build(p):
    mode = p['mode']
    if mode == 'lacuna':
        return lacuna(int(p['state'])), []
    return {'assinatura': assinatura, 'rebanho': rebanho, 'quotas': quotas, 'doacao': doacao, 'extrema': extrema}[mode](), []
