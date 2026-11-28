"""Aula 10, chapter 5: when a failure lets the creditor resolve. An instrument.

Two prestações on one sheet (A's and B's) above a time axis with the due date. The reader picks the
failure; the sheet shows what was given, what is missing and when, and the answer says if it resolves.
Sources: Aguiar Júnior p.31 (mora qualificada; termo essencial; vestido da noiva); CC art. 395, parágrafo
único; Caio Mário p.141, Enunciados 361 (adimplemento substancial); Venosa p.99 (FGTS: quem não cumpriu o
próprio dever não resolve). Params: none. Positions ordinal.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_hand import options

W, H = 1080, 470
CH = [
    ('a', 'vestido entregue após o casamento', 155),
    ('b', 'atraso que ainda atende ao fim', 417),
    ('c', 'quase todo o contrato cumprido', 679),
    ('d', 'autor sem cumprir o próprio dever', 941),
]
ANS = {
    'a': ('A resolução cabe', 'Termo essencial: depois do casamento o vestido perdeu a utilidade, e o art. 395, parágrafo único, permite recusar a prestação.', True),
    'b': ('A resolução não cabe', 'A mora simples ainda deixa prestar utilmente; só a mora qualificada, que frustra o interesse do credor, permite resolver.', False),
    'c': ('A resolução não cabe', 'Adimplemento substancial: resta ao credor a ação de cobrança, e a parcela faltante continua devida.', False),
    'd': ('A resolução não cabe', 'No caso do FGTS, quem não entregou a documentação do próprio dever não pode exigir o da outra parte nem resolver (Venosa, p. 99).', False),
}
X0, X1 = 150, 1010


def build(p):
    o = [S.text(24, 30, 'Falta de prestação · a resolução da parte lesada', size=13, family=S.MONO)]
    o += options(CH)
    ya, yb, yt = 214, 270, 150
    for yy, lab in ((ya, 'A, credor'), (yb, 'B, devedor')):
        o.append(name(X0 - 14, yy + 4, lab, anchor='end', size=12))
        o.append(rule(f'M{X0},{yy} H{X1}', S.MUTED, 1))
        o.append(rule(f'M{X0},{yy - 5} v10 M{X1},{yy - 5} v10', S.MUTED, 1))
    o.append(rule(f'M{X0},{yt} H{X1}', S.MUTED, 1))
    o.append(mark(X0, yt, S.INK, r=6))
    o.append(rule(f'M400,{yt - 14} V{yt + 14}', S.INK, 1.6))
    o.append(name(400, yt - 24, 'vencimento', anchor='middle', size=12))
    spec = {'a': (True, X1, 640, 400), 'b': (True, X1, 640, 860),
            'c': (True, 960, None, None), 'd': (False, None, None, None)}
    for k, lab, cx in CH:
        af, bto, dx, fim = spec[k]
        head, why, ok = ANS[k]
        col = S.DIF if ok else S.CONC
        o.append(f'<g data-ans="{k}"' + ('' if k == 'a' else ' display="none"') + '>')
        if af:
            o.append(cord(X0, X1 - 4, ya, amp=7, half=24, taper=30))
        else:
            o.append(rule(f'M{X0},{ya} H{X1}', S.CONC, 1.4, '2 5'))
            o.append(gloss(X1, ya - 14, 'por cumprir', size=14, col=S.CONC, anchor='end'))
        if bto:
            o.append(cord(X0, bto - 4, yb, amp=7, half=24, taper=30))
            if bto < X1:
                o.append(rule(f'M{bto},{yb} H{X1}', S.CONC, 1.6, '2 5'))
                o.append(gloss(X1, yb + 34, 'parcela faltante', size=14, col=S.CONC, anchor='end'))
        if fim:
            o.append(rule(f'M{fim},{yt} V{yb + 14}', S.CONC, 1.2, '5 5'))
            o.append(gloss(fim, yb + 34, 'fim contratado', size=14, col=S.CONC, anchor='middle'))
        if dx:
            o.append(rule(f'M{dx},{yt} V{yb + 14}', S.INK, 1))
            o.append(mark(dx, yt, S.INK, r=5, solid=True))
            o.append(name(dx, yt - 24, 'entrega', anchor='middle', size=12))
        o.append(name(60, 366, head, col=col, size=14))
        for i, ln in enumerate(S.wrap(why, 100)):
            o.append(S.text(60, 400 + i * 24, ln, size=16, family=S.SERIF))
        o.append('</g>')
    return S.svg(W, H, 'Falta de prestação: quando a parte lesada pode resolver', o), []
