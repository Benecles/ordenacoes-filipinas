"""Aula 07 (the hand of tgc01_hand: ink on paper, nothing boxed): folio planta, dot tally and six-decision hemicycle.

params: mode = folio | atos | hemiciclo. All facts are fixed to this lesson's
assigned decisions; no invented votes, quantities or chronology. The folio's
clause is a spliced HTML source block over the empty document centre.
Desktop and phone versions use the same facts at legible native coordinates.
Folio extends the lesson planta's thread contract, replacing the railway form.
"""
from __future__ import annotations
from math import cos, sin, radians
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss, bracket, hit


def paired(large, small):
    return '<div class="tgc07-large">' + large + '</div><div class="tgc07-small">' + small + '</div>'


def thread(key, label, body):
    return (f'<g data-thread="{key}" tabindex="0" role="link" aria-label="{S.esc(label)}" data-fio="{key}">'
            + ''.join(body) + '</g>')


def folio(phone=False):
    if phone:
        w, h = 340, 580
        o = []
        rows = [('intencao', 'art. 112 CC', 'intenção declarada', 'sentido comum das partes', 346, S.INK),
                ('conjunto', 'art. 113 CC', 'conjunto e execução', 'boa-fé e usos do tráfego', 392, S.INK),
                ('letra', 'letra da cláusula', 'preço ligado à renovação', '', 452, S.DIF),
                ('atos', 'atos de André', 'gestão, passivo, parcela e receitas', '', 498, S.DIF),
                ('resultado', 'solução · TJSP', 'efeito imediato, renovação não condiciona', '', 544, S.DIF)]
        o.append(rule('M16,452 V544', S.DIF, 2.0))
        for key, nm, g1, g2, y, tone in rows:
            body = [mark(16, y - 4, tone, r=5.5), name(34, y, nm, tone, size=12), gloss(34, y + 17, g1, size=13)]
            if g2:
                body.append(gloss(34, y + 33, g2, size=13))
            o.append(thread(key, nm + ': ' + g1, body))
        o.append(rule('M16,430 H324', S.INK2, 1.0))
        return S.svg(w, h, 'Planta da leitura: uma cláusula glosada pelos arts. 112 a 114', o)

    g12 = lambda *a, **k: gloss(*a, size=12.5, **k)
    n12 = lambda *a, **k: name(*a, size=12.0, **{kk: v for kk, v in k.items() if kk != 'size'})
    w, h = 1040, 384
    # the clause (spliced HTML) sits free on the paper at x 281-759, y 66-170; hairline brackets mark what each article reads
    o = [rule('M272,66 H266 V170 H272', S.INK2, 1.0), rule('M768,66 H774 V170 H768', S.INK2, 1.0)]
    t112 = [n12(24, 80, 'art. 112 CC', S.INK2), g12(24, 99, 'intenção declarada'), g12(24, 116, 'sentido comum das partes'),
            rule('M236,92 H266', S.DIF, 1.4), mark(230, 92, S.DIF, r=5.5),
            rule('M290,216 V262 H52 V298', S.DIF, 1.0)]
    t113 = [n12(24, 140, 'art. 113 CC', S.INK2), g12(24, 159, 'conjunto e execução'), g12(24, 176, 'boa-fé e usos do tráfego'),
            rule('M236,150 H266', S.DIF, 1.4), mark(230, 150, S.DIF, r=5.5),
            rule('M500,216 V298', S.DIF, 1.0)]
    o.append(thread('intencao', 'art. 112 CC: intenção declarada, sentido comum das partes', t112))
    o.append(thread('conjunto', 'art. 113 CC: conjunto e execução, boa-fé e usos do tráfego', t113))
    cy = 306
    res = [rule('M774,118 H1000 V298', S.DIF, 1.6), cord(60, 992, cy, amp=8, half=26),
           mark(52, cy, S.DIF), mark(500, cy, S.DIF), mark(1000, cy, S.DIF, solid=True),
           n12(40, cy + 34, 'letra da cláusula', S.DIF), g12(40, cy + 53, 'preço ligado à renovação'),
           n12(500, cy + 34, 'atos de André', S.DIF, anchor='middle'),
           g12(500, cy + 53, 'gestão, passivo, parcela e receitas', anchor='middle'),
           n12(1008, cy + 34, 'solução · TJSP', S.DIF, anchor='end'),
           g12(1008, cy + 53, 'efeito imediato, renovação não condiciona', anchor='end')]
    o.append(thread('resultado', 'TJSP: resultado interpretativo, efeito imediato independente da renovação', res))
    o += [rule(f'M760,{cy - 18} V{cy + 18}', S.CONC, 2.0),
          n12(760, cy - 30, 'art. 114 · interpretação estrita', S.INK2, anchor='middle', size=12.0)]
    svg = S.svg(w, h, 'Planta da leitura: uma cláusula glosada pelos arts. 112 a 114', o)
    return svg.replace('viewBox="0 0 1040 384"', 'viewBox="0 40 1040 336"', 1)


def atos(phone=False):
    names = ['Administração assumida', 'Passivo assumido', 'Primeira parcela paga', 'Receitas recebidas']
    if phone:
        w, h = 340, 280
        o = [name(12, 24, 'atos de execução', size=12), gloss(w - 12, 24, '4 registros', anchor='end'),
             rule('M25,52 V236', S.DIF, 2.0)]
        for i, nm in enumerate(names):
            y = 62 + i * 56
            o += [mark(25, y + 10, S.DIF, r=5.5, solid=True), S.text(45, y + 16, nm, size=15, family=S.SERIF)]
        return S.svg(w, h, 'Quatro atos registrados no contrato de cessão de quotas', o)
    w, h = 650, 220
    # every knot is one kind of act, not frequency or strength of proof
    o = [name(12, 26, 'atos de execução', size=12.5), gloss(w - 12, 26, '4 registros', anchor='end'),
         cord(30, 620, 108, amp=8, half=26)]
    for i, nm in enumerate(names):
        x = 70 + i * 170
        up = i % 2 == 0
        o += [mark(x, 108, S.DIF, r=6.5, solid=True),
              rule(f'M{x},{108 - 12 if up else 108 + 12} V{108 - 34 if up else 108 + 34}', S.INK2, 1.0),
              S.text(x, 108 - 44 if up else 108 + 56, nm, size=15, family=S.SERIF, anchor='middle')]
    return S.svg(w, h, 'Quatro atos registrados no contrato de cessão de quotas', o)


def hemiciclo(phone=False):
    w, h = (340, 420) if phone else (980, 410)
    cx, cy = (170, 200) if phone else (490, 280)
    rx, ry = (135, 160) if phone else (320, 200)
    o = []
    for factor in [1, .79]:
        o.append(rule(f'M{cx - rx * factor},{cy} A{rx * factor},{ry * factor} 0 0 1 {cx + rx * factor},{cy}', S.GRID, 1.0))
    data = [('AR 7.296', 'letra mantida', 'intencao'), ('REsp 1.013.976', 'nome insuficiente', 'intencao'),
            ('REsp 1.938.997', 'liberalidade limitada', 'criterios'), ('REsp 15.339', 'todo qualificado', 'qualificacao'),
            ('AC 1000680', 'execução confirma', 'criterios'), ('AREsp 1.679.541', 'prova preservada', 'criterios')]
    for i, (case, meaning, target) in enumerate(data):
        angle = 180 - i * 36
        x = cx + rx * cos(radians(angle)); y = cy - ry * sin(radians(angle))
        o.append(f'<a tabindex="0" data-thread="caso-{i}" href="#{target}" aria-label="{S.esc(case + ": " + meaning)}">')
        o.append(mark(x, y, S.INK, r=6))
        if not phone:
            if i in (1, 4):
                side = -1 if i == 1 else 1
                tx = cx + side * (rx + 14); ty = y - 2
                an = 'end' if i == 1 else 'start'
                o += [rule(f'M{x + side * 9},{y} H{tx - side * 4}', S.MUTED, 1.0), name(tx, ty - 24, case, anchor=an, size=12),
                      gloss(tx, ty - 2, meaning, anchor=an, size=15)]
            else:
                ty = 335 if i in (0, 5) else 36
                o += [rule(f'M{x},{y - 9 if i in (2, 3) else y + 9} V{ty + 32 if i in (2, 3) else ty - 21}', S.MUTED, 1.0),
                      name(x, ty, case, anchor='middle', size=12), gloss(x, ty + 22, meaning, anchor='middle', size=15)]
        else:
            o.append(S.text(x, y - 12, str(i + 1), size=12, anchor='middle'))
        o.append('</a>')
    if phone:
        o += [name(cx, cy - 34, 'declaração', anchor='middle', size=12), gloss(cx, cy - 14, 'lida nas circunstâncias', anchor='middle', size=14),
              cord(cx - 90, cx + 90, cy + 8, amp=6, half=20, taper=24)]
        for i, (case, meaning, target) in enumerate(data):
            o.append(f'<a href="#{target}">')
            o.append(S.text(8, 250 + i * 27, f'{i + 1}  {case} · {meaning}', size=12, family=S.SERIF)); o.append('</a>')
    else:
        o += [name(cx, cy - 52, 'declaração', anchor='middle', size=12.5), gloss(cx, cy - 30, 'lida nas circunstâncias', anchor='middle', size=15),
              cord(cx - 130, cx + 130, cy - 4, amp=8, half=26), mark(cx - 138, cy - 4, S.DIF), mark(cx + 138, cy - 4, S.DIF)]
    return S.svg(w, h, 'Seis julgados em torno da declaração: fundamentos distintos de leitura, sem contagem de votos', o)


def build(p: dict) -> tuple[str, list[dict]]:
    fn = {'folio': folio, 'atos': atos, 'hemiciclo': hemiciclo}[p['mode']]
    return paired(fn(), fn(True)), []
