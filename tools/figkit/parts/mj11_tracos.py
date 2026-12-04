"""Two strokes of a shore and the genealogy of a legal classification.
Broken ink marks withdrawal, blue ink marks the extension or the common root.
"""
from . import svg as S
from .mj11_folhas import WIDTH, _label, _shelf, _stroke


def shore(step):
    marks = [_label(25, 34, ("Regra em uso", "Perda de aplicação", "Extensão ao caso")[step - 1], size=21)]
    marks += [
        _label(32, 92, "Lei antiga"),
        _label(309, 92, "Lei moderna", anchor="middle"),
        _stroke("M34 111 Q86 105 126 124", stroke=S.INK if step == 1 else S.CONC,
                stroke_width=2, stroke_dasharray=None if step == 1 else "5 5"),
        _stroke("M397 111 Q330 100 278 122", stroke=S.INK if step < 3 else S.DIF,
                stroke_width=2),
        S.line(22, 185, 408, 185, stroke=S.GRID),
        S.circle(211, 185, 5, fill=S.PAPER, stroke=S.DIF if step == 3 else S.INK),
        _label(211, 220, "Caso a resolver", anchor="middle"),
    ]
    if step == 1:
        marks.append(_stroke("M126 124 Q178 142 208 180"))
    else:
        marks.append(_label(32, 161, "Desuso ou erro", fill=S.CONC))
    if step == 3:
        marks.append(_stroke("M278 122 Q231 142 214 180", stroke=S.DIF, stroke_width=2))
    return "A regra antiga recua e o princípio da lei moderna alcança o caso", 239, marks


def genealogy(step):
    title = ("Gaio e Justiniano", "Leibniz", "Coelho da Rocha")[step - 1]
    marks = [_label(215, 31, title, size=22, anchor="middle")]
    names = ("Pessoas", "Coisas", "Ações") if step < 3 else ("Sujeito", "Objeto", "Fato jurídico")
    tone = S.DIF if step == 3 else S.INK
    for x, name in zip((80, 215, 350), names):
        marks.append(_label(x, 83, name, anchor="middle"))
        marks.append(S.circle(x, 102, 4, fill=S.PAPER, stroke=tone))
        if step == 1:
            marks.append(S.line(x, 107, x, 179, stroke=S.INK))
            for y in (129, 150, 171):
                marks.append(S.line(x - 26, y, x + 26, y, stroke=S.INK2, stroke_width=.8))
        else:
            marks.append(_stroke(f"M{x} 107 Q{x} 158 215 185", stroke=tone, stroke_width=2))
    if step > 1:
        marks.append(S.circle(215, 185, 5, fill=S.PAPER, stroke=tone))
    label = "Normas por assunto" if step == 1 else "Uma relação jurídica"
    marks.append(_label(215, 221, label, anchor="middle", fill=tone))
    return "Da classificação por matéria à estrutura da relação", 239, marks


def build(params):
    if params["mode"] == "estante":
        title, height, marks = _shelf()
        marks = [mark.replace('font-size="13"', 'font-size="15"') for mark in marks]
    else:
        draw = {"traco": shore, "genealogia": genealogy}[params["mode"]]
        title, height, marks = draw(params["step"])
    return S.svg(WIDTH, height, title, marks), []
