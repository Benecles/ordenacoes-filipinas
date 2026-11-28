"""Aula 08, chapters 2-3: two clickable instruments (data-opt / data-ans, wired by casa.js).
Params: mode = tres | momentos.
tres: the three ways to change a person in an obligation set on the same three places. Sai (left) and
  Entra (right) swap; Permanece (top) is the one who stays. The ledger between them has three rows
  (crédito com acessórios, dívida, deveres e exceções da posição): a blue line crosses from Sai to Entra
  when that row passes, an orange stub stays with Sai when it doesn't. The Permanece mark is a hollow
  circle (só notificado, art. 290) or a filled square (consent required). Sources: CC arts. 286-303;
  Luis Renato Ferreira da Silva pp. 3-7 (the page's own quotes and notes).
momentos: a time ruler for the cedido's consent. The cedente-cessionário ajuste is a dot; the cedido's
  consent is a square before it (prévio), on it (simultâneo) or after it (posterior, with the orange
  hatch for the stretch in which the negócio still depends on whoever stays). Sources: Luis Renato
  pp. 6-7; Orlando Gomes (p. 7).
"""
from . import svg as S
from . import tgc01_hand as H

W = 1080


def _t(x, y, s, size=17, **kw):
    return S.text(x, y, s, size=size, family=S.SANS, **kw)


def _opts(choices, y, h=44, x0=30):
    n = len(choices)
    gap = 28
    cw = (W - 2 * x0 - gap * (n - 1)) / n
    o = []
    for i, (k, lab) in enumerate(choices):
        x = x0 + i * (cw + gap)
        o.append(f'<g data-opt="{k}" tabindex="0" role="button" aria-pressed="{"true" if i == 0 else "false"}" aria-label="{S.esc(lab)}">'
                 + H.hit(x, y - 22, cw, 44)
                 + S.circle(x + 6, y - 1, 5.5, fill=S.PAPER, stroke=S.INK, stroke_width=1.6)
                 + S.text(x + 18, y + 4, lab, size=14, family=S.SANS, weight=600)
                 + S.line(x, y + 16, x + cw, y + 16, stroke=S.INK2, stroke_width=1) + '</g>')
    return o


def _panel(y, h, col, verdict, lines):
    o = [S.line(30, y, 230, y, stroke=col, stroke_width=2),
         S.text(30, y + 32, verdict, size=21, family=S.SANS, weight='650', fill=col)]
    for i, (tag, line) in enumerate(lines):
        yy = y + 62 + i * 26
        o.append(S.text(30, yy, tag, size=11.5, family=S.SANS, weight=600, fill=S.INK2, letter_spacing='0.08em'))
        o.append(S.text(150, yy, line, size=15, family=S.SERIF))
    return o


def _mk(x, y, col=S.INK, solid=False, r=6.5):
    return S.circle(x, y, r, fill=col if solid else S.PAPER, stroke=col, stroke_width=1.8)


def _ghost(x, y):
    return S.circle(x, y, 6.5, fill=S.PAPER, stroke=S.CONC, stroke_width=1.8, stroke_dasharray='3 3')


# --- tres ---------------------------------------------------------------
CH3 = (('cred', 'Cessão de crédito'), ('div', 'Assunção de dívida'), ('pos', 'Cessão da posição contratual'))
ROWS3 = (('crédito e acessórios', 242), ('dívida', 302), ('deveres e exceções da posição', 362))
# per choice: roles (sai, entra, permanece), consent (True = consent required), rows passing, verdict, lines
T3 = {
    'cred': (('Cedente', 'Cessionário', 'Devedor'), False, (True, False, False), S.DIF,
             'Só o crédito circula; o devedor é notificado, não consulta',
             (('CONSENTE', 'Cedente e cessionário ajustam; ao devedor basta a notificação do art. 290.'),
              ('PASSA', 'O crédito com seus acessórios (art. 287); o resto da relação fica com o cedente.'),
              ('DEFESAS', 'O devedor opõe ao cessionário as suas exceções e as que tinha contra o cedente (art. 294).'))),
    'div': (('Devedor primitivo', 'Novo devedor', 'Credor'), True, (False, True, False), S.DIF,
            'A dívida muda de mãos se o credor consentir expressamente',
            (('CONSENTE', 'O credor, de modo expresso (art. 299); o silêncio, após o prazo assinado, vale como recusa.'),
             ('PASSA', 'O polo passivo, com a prestação preservada; o contrato segue entre as partes primitivas.'),
             ('DEFESAS', 'O novo devedor não opõe ao credor as exceções pessoais do primitivo (art. 302).'))),
    'pos': (('Cedente', 'Cessionário', 'Cedido'), True, (True, True, True), S.DIF,
            'A relação inteira passa, e o cedido precisa querer',
            (('CONSENTE', 'As três vontades: cedente, cessionário e cedido, antes, junto ou depois do ajuste.'),
             ('PASSA', 'A participação completa: direitos, deveres, ações, pretensões e exceções da relação.'),
             ('DEFESAS', 'O cedido segue com o contrato-base, agora com o novo titular no lugar do cedente.'))),
}
XS, XE, XP = 140, 940, 540


def _tres():
    o = [S.text(30, 26, 'TRÊS MANEIRAS DE TROCAR UMA PESSOA NA OBRIGAÇÃO', size=12, family=S.SANS, weight=600, letter_spacing='0.08em', fill=S.INK2)]
    o += _opts(CH3, 62)
    for k, lab in CH3:
        (sai, entra, perm), consent, rows, col, verdict, lines = T3[k]
        i = [c[0] for c in CH3].index(k)
        o.append(f'<g data-ans="{k}"' + ('' if i == 0 else ' display="none"') + '>')
        # the one who stays
        o.append(H.name(XP, 118, perm, S.INK, anchor='middle', size=14))
        o.append(_mk(XP, 134, S.INK))
        o.append(S.line(XP, 142, XP, 166, stroke=S.MUTED, stroke_width=1.2, stroke_dasharray='2 5'))
        if consent:
            o.append(_mk(XP, 176, S.CONC, solid=True, r=7))
            o.append(H.gloss(XP + 18, 181, 'consente', S.CONC, size=15))
        else:
            o.append(_mk(XP, 176, S.INK2, r=7))
            o.append(H.gloss(XP + 18, 181, 'só é notificado', S.INK2, size=15))
        # leaving and entering: two posts, no boxes
        for x, name, ent in ((XS, sai, False), (XE, entra, True)):
            c = S.DIF if ent else S.CONC
            o.append(H.name(x, 216, name, c, anchor='middle', size=14))
            o.append(H.gloss(x, 236, 'entra' if ent else 'sai', S.INK2, anchor='middle', size=14))
            o.append(S.line(x, 246, x, 372, stroke=c, stroke_width=1.2, stroke_dasharray=None if ent else '4 4'))
        for (name, y), moves in zip(ROWS3, rows):
            y = y + 12
            o.append(H.gloss(XP, y - 12, name, S.INK if moves else S.MUTED, anchor='middle', size=15))
            if moves:
                o.append(H.rule(f'M{XS + 8},{y} H{XE - 8}', S.DIF, 2.0))
                o.append(H.rule(f'M{XE - 20},{y - 5} L{XE - 10},{y} L{XE - 20},{y + 5}', S.DIF, 2.0))
                o.append(_mk(XS, y, S.DIF, solid=True, r=4.5))
            else:
                o.append(H.rule(f'M{XS + 8},{y} H{XS + 150}', S.CONC, 2.0, '7 5'))
                o.append(H.gloss(XS + 162, y + 5, 'fica', S.CONC, size=15))
                o.append(_mk(XS, y, S.CONC, solid=True, r=4.5))
        o += _panel(404, 140, col, verdict, lines)
        o.append('</g>')
    return S.svg(W, 540, 'Cessão de crédito, assunção de dívida e cessão da posição sobre as mesmas três posições', o), []


# --- momentos ------------------------------------------------------------
CH4 = (('pre', 'Anuência prévia'), ('sim', 'Anuência simultânea'), ('pos', 'Anuência posterior'))
XB, XC, XD = 250, 600, 920
T4 = {
    'pre': (S.DIF, 'A autorização vem no contrato-base',
            (('QUANDO', 'Ao assinar o contrato que vier a ser cedido, com as exigências postas nele.'),
             ('EXEMPLO', 'Promessa de compra e venda com cláusula para escriturar a quem o promitente indicar.'),
             ('EFEITO', 'A transferência corre dentro das condições pactuadas; a adesão prévia hoje é admitida.'))),
    'sim': (S.DIF, 'O cedido comparece no instrumento de cessão',
            (('QUANDO', 'No mesmo ato em que cedente e cessionário ajustam; é o modo mais corriqueiro.'),
             ('QUEM', 'O interveniente-anuente, que aceita a substituição do cedente pelo cessionário.'),
             ('EFEITO', 'Ajuste e anuência completam o negócio juntos.'))),
    'pos': (S.CONC, 'O ajuste espera por quem permanece',
            (('QUANDO', 'Depois do ajuste; nesta modalidade é viável o consentimento tácito.'),
             ('ENQUANTO', 'O negócio ainda depende do cedido, e a substituição ajustada não o vincula.'),
             ('EFEITO', 'A anuência completa o negócio já ajustado entre cedente e cessionário.'))),
}


def _momentos():
    o = [S.text(30, 26, 'QUANDO O CEDIDO CONSENTE, EM RELAÇÃO AO AJUSTE DA CESSÃO', size=12, family=S.SANS, weight=600, letter_spacing='0.08em', fill=S.INK2)]
    o += _opts(CH4, 62)
    o.append(H.gloss(XB, 126, 'contrato-base', S.INK2, anchor='middle', size=15))
    o.append(H.gloss(XC, 126, 'ajuste da cessão', S.INK2, anchor='middle', size=15))
    y = 180
    o.append(S.line(60, y, 1020, y, stroke=S.MUTED, stroke_width=1.2))
    o.append(H.gloss(60, y - 12, 'tempo', S.MUTED, size=14))
    o.append(_mk(XB, y, S.INK, solid=True, r=5))
    o.append(_mk(XC, y, S.INK, solid=True, r=6))
    for k, lab in CH4:
        col, verdict, lines = T4[k]
        i = [c[0] for c in CH4].index(k)
        o.append(f'<g data-ans="{k}"' + ('' if i == 0 else ' display="none"') + '>')
        if k == 'pre':
            o.append(H.bracket(XB, XC, y + 34, up=False, col=S.DIF))
            o.append(_mk(XB, y, S.DIF, r=11))
            o.append(H.gloss((XB + XC) / 2, y + 58, 'cláusula do contrato-base', S.INK2, anchor='middle', size=15))
        elif k == 'sim':
            o.append(_mk(XC, y, S.DIF, r=11))
            o.append(H.gloss(XC, y + 48, 'interveniente-anuente', S.INK2, anchor='middle', size=15))
        else:
            o.append(H.rule(f'M{XC + 8},{y} H{XD - 12}', S.CONC, 3.0))
            o.append(_mk(XD, y, S.CONC, r=11))
            o.append(H.gloss((XC + XD) / 2, y + 30, 'ainda depende de quem permanece', S.CONC, anchor='middle', size=15))
        o += _panel(274, 140, col, verdict, lines)
        o.append('</g>')
    return S.svg(W, 420, 'Anuência do cedido antes, junto e depois do ajuste da cessão', o), []


def build(p):
    mode = p.get('mode', 'tres')
    fn = {'tres': _tres, 'momentos': _momentos}.get(mode)
    if fn is None:
        raise ValueError(f'unknown Aula 08 vias mode: {mode}')
    return fn()
