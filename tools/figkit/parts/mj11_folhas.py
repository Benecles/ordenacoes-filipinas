"""Draw the source strata, substitution tracing, curriculum score, genealogy,
consultation shelf or excerpt of the Statutes. In stepped forms the anchored
marks keep position while line weight changes or new connections appear.

Params: mode (estratos, traco, pauta, genealogia, estante, tipos);
step (1–3) for the tracing, curriculum and genealogy.
"""
from . import svg as S


WIDTH = 430


def _label(x, y, value, *, size=18, fill=S.INK, anchor=None):
    return S.text(x, y, value, size=size, family=S.SERIF, fill=fill, anchor=anchor)


def _stroke(d, *, stroke=S.INK, stroke_width=1.25, **attrs):
    return S.path(d, fill="none", stroke=stroke, stroke_width=stroke_width, **attrs)


def _strata():
    bands = [
        ('M17 131 Q102 113 207 125 T412 110 L412 151 Q312 166 207 157 T17 178 Z',
         'Estrato liberal', 'Leis novas e códigos europeus', 26),
        ('M17 178 Q102 151 207 157 T412 151 L412 193 Q309 215 207 205 T17 223 Z',
         'Estrato jusnaturalista', 'Reformas e doutrina setecentista', 75),
        ('M17 223 Q103 201 207 205 T412 193 L412 248 Q311 267 207 253 T17 275 Z',
         'Fundo escolástico', 'Ordenações, leis e praxistas', 124),
    ]
    marks = []
    for (d, name, detail, y), end in zip(bands, (126, 175, 222)):
        marks.append(_stroke(d, stroke=S.INK2))
        x = 45 + y
        marks.append(S.line(x, y+19, x, end, stroke=S.MUTED, stroke_width=.7))
        marks.append(_label(x, y, name))
        marks.append(_label(x, y+18, detail, size=15, fill=S.INK2))
    for x in range(24, 380, 15):
        marks.append(S.line(x, 236, x+13, 226, stroke=S.GRID, stroke_width=.6))
    return "Estratos conviventes no direito em uso", 288, marks


def _tracing(step):
    marks = [
        _stroke("M26 48 H399 M26 205 H399", stroke=S.GRID, stroke_width=.7),
        _label(29, 35, "Preceitos em uso"),
        _label(29, 235, "Casos a resolver"),
        _stroke("M31 80 Q103 61 157 97 Q187 124 172 160 Q142 200 36 183 Z",
                stroke=S.INK if step == 1 else S.CONC, stroke_width=1.7,
                stroke_dasharray="5 5" if step > 1 else None),
        _label(48, 118, "Lei antiga" if step == 1 else "Desuso"),
        _label(48, 142, "ainda no papel" if step == 1 else "Erro relevante", size=16),
    ]
    if step == 3:
        marks.extend([
            S.path("M394 70 Q270 50 220 114 Q171 171 61 173 Q150 214 246 166 Q299 126 394 144 Z",
                   fill="var(--dif-wash)"),
            _stroke("M394 69 Q269 55 215 112 Q173 167 107 167", stroke=S.DIF, stroke_width=2.4),
            _label(246, 98, "Princípio extraído", fill=S.DIF),
            _label(231, 154, "Extensão ao caso", fill=S.DIF),
        ])
    else:
        marks.extend([
            _stroke("M394 69 Q320 65 275 83 L241 119 Q309 123 394 143"),
            _label(272, 106, "Lei moderna"),
            _label(220, 185, "Espaço aberto" if step == 2 else "Regra concorrente", size=16, fill=S.INK2),
        ])
    return "Da lei antiga à extensão do princípio", 249, marks


def _score(step):
    marks = [_label(26, 29, "Ano")]
    for year in range(1, 6):
        x = 112 + (year - 1) * 66
        marks.append(_label(x, 29, str(year), anchor="middle", fill=S.INK2))
        marks.append(S.line(x, 43, x, 202, stroke=S.GRID, stroke_width=.65))
    rows = [
        (1, 71, "Direito Natural e História", 112, 112),
        (2, 127, "Cadeiras sintéticas", 112, 310),
        (3, 183, "Jurisprudência Analítica", 376, 376),
    ]
    for opens, y, label, first, last in rows:
        color = S.INK if opens <= step else S.MUTED
        if opens == step:
            color = S.DIF
        marks.append(_label(26, y-11, label, fill=color))
        if first != last:
            marks.append(S.line(first, y, last, y, stroke=color, stroke_width=2.4))
        for x in range(first, last+1, 66):
            marks.append(S.circle(x, y, 4.6, stroke=color, fill=color if opens <= step else S.PAPER))
    return "A formação jurídica em Coimbra segundo os Estatutos de 1772", 220, marks


def _genealogy(step):
    marks = []
    xs = (81, 215, 349)
    names = ("Pessoas", "Coisas", "Ações")
    last = ("Sujeito", "Objeto", "Fato jurídico")
    top = ("Gaio e Justiniano", "Leibniz", "Coelho da Rocha")[step-1]
    marks.append(_label(215, 30, top, size=22, anchor="middle"))
    for index, (x, name) in enumerate(zip(xs, names)):
        marks.append(_label(x, 79, name, anchor="middle"))
        marks.append(S.circle(x, 96, 4, fill=S.PAPER, stroke=S.INK))
        if step == 1:
            marks.append(_stroke(f"M{x} 104 V188"))
            for n in range(4):
                marks.append(S.line(x-29, 138+15*n, x+29, 138+15*n, stroke=S.MUTED, stroke_width=.8))
        else:
            marks.append(_stroke(f"M{x} 104 V139 Q{x} 155 215 202",
                                 stroke=S.DIF if step == 3 else S.INK))
            marks.append(_label(x, 136, last[index], size=17, anchor="middle"))
    if step == 1:
        marks.append(_label(215, 222, "Normas agrupadas por assunto", anchor="middle"))
    else:
        marks.append(S.circle(215, 202, 5, fill=S.DIF if step == 3 else S.INK))
        marks.append(_label(215, 231, "Uma relação jurídica", anchor="middle", fill=S.DIF if step == 3 else S.INK))
    return "Da classificação por matéria à estrutura da relação", 249, marks


def _shelf():
    books = (
        (23, 123, 52, "Digesto", "Matéria"),
        (154, 271, 65, "Repertório", "Data"),
        (302, 408, 43, "Dicionário", "Verbete"),
    )
    marks = []
    for left, right, y, name, key in books:
        center = (left+right)/2
        spread = (right-left)/2
        marks.append(_stroke(f"M{left} {y} Q{left+35} {y-12} {center} {y+9} Q{right-35} {y-12} {right} {y} "
                             f"V{y+95} Q{right-35} {y+84} {center} {y+103} Q{left+35} {y+84} {left} {y+95} Z"))
        marks.append(S.line(center, y+9, center, y+103, stroke=S.GRID))
        for row in range(4):
            line_y = y+27+15*row
            inset = row*5 if key == "Verbete" else 0
            marks.append(S.line(left+10, line_y, center-7-inset, line_y, stroke=S.MUTED, stroke_width=.75))
            marks.append(S.line(center+8, line_y, center+spread-8, line_y, stroke=S.MUTED, stroke_width=.75))
        for row in range(3):
            if key == "Data":
                marks.append(S.line(left+10+15*row, y+20, left+10+15*row, y+83, stroke=S.GRID))
            elif key == "Matéria":
                marks.append(S.line(right-4, y+19+20*row, right+6, y+19+20*row, stroke=S.INK2))
            else:
                marks.append(_label(right-12, y+29+21*row, "ABC"[row], size=13, anchor="end"))
        marks.append(_label(center, 198, name, anchor="middle"))
        marks.append(_label(center, 218, key, size=15, anchor="middle", fill=S.INK2))
    return "Três arranjos de consulta em uma biblioteca jurídica", 236, marks


def _type_proof():
    marks = [
        _stroke("M25 47 H409 M25 194 H409", stroke=S.GRID, stroke_width=.7),
        _label(25, 30, "Estatutos · 1772", size=17),
        _label(28, 96, "antigas e barbaras", size=24, fill=S.CONC),
        _label(228, 96, "Escolas", size=34),
        _label(28, 145, "opiniões", size=24, fill=S.INK2),
        _label(228, 145, "Commentarios", size=26),
        S.line(28, 108, 208, 108, stroke=S.CONC, stroke_width=1.2),
        S.line(228, 108, 255, 108, stroke=S.INK, stroke_width=1.5),
        S.line(228, 155, 255, 155, stroke=S.INK, stroke_width=1.5),
        _label(28, 182, "Trabalho e qualificação", size=16),
        _label(228, 182, "Instituição e obra", size=16),
    ]
    return "A adjetivação condena, a maiúscula prestigia", 208, marks


def build(params):
    mode = params["mode"]
    if mode in {"traco", "pauta", "genealogia"}:
        draw = {"traco": _tracing, "pauta": _score, "genealogia": _genealogy}[mode]
        title, height, marks = draw(params["step"])
    else:
        draw = {"estratos": _strata, "estante": _shelf, "tipos": _type_proof}[mode]
        title, height, marks = draw()
    return S.svg(WIDTH, height, title, marks), []
