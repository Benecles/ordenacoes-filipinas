"""Four paper instruments from Savigny's final chapters.

A timetable places the requirements on year rules and examination marks.
A section cuts through the territorial laws to the common sources underneath.
A proof sheet distinguishes counted votes from aligned or incompatible texts.
The comparative register juxtaposes the kinds of evidence available for study.

Params:
  form   str  horarios | corte | prova | registro
  state  str  horarios: paris | austria | prussia
              prova: votos | roma | alemanha
"""
from . import svg as S

WIDTH = 420


def label(x, y, value, *, size=16, ink=S.INK, anchor=None, italic=False):
    return S.text(x, y, value, size=size, fill=ink, anchor=anchor,
                  family=S.SERIF if italic else S.SANS, font_style="italic" if italic else None)


def _rule(x1, y, x2, ink=S.GRID, weight=1):
    return S.line(x1, y, x2, y, stroke=ink, stroke_width=weight)


def _mark(x, y, ink=S.INK, radius=4):
    return S.circle(x, y, radius, fill=S.PAPER, stroke=ink, stroke_width=1.4)


def _duration(left, right, y, ink=S.INK2):
    return [_rule(left, y, right, ink, 2),
            S.line(left, y-5, left, y+5, stroke=ink),
            S.line(right, y-5, right, y+5, stroke=ink)]


def horarios(state):
    out = []
    if state in ("paris", "austria"):
        out.append(label(22, 29, "Paris" if state == "paris" else "Áustria · 1810"))
        for year in range(1, 5):
            x = 31 + 84 * year
            out.extend([S.line(x, 45, x, 139, stroke=S.GRID, stroke_width=.7),
                        label(x, 59, f"{year}º ano", size=15, anchor="middle")])
        if state == "paris":
            out.append(_rule(31, 95, 367, S.INK2))
            for year, name, roman in [(2, "Bacharel", "obrigatório"), (3, "Licenciado", "facultativo"),
                                      (4, "Doutor", "obrigatório")]:
                x = 31 + 84 * year
                out.extend([_mark(x, 95), label(x, 121, name, size=15, anchor="middle"),
                            label(x, 151, roman, size=15, ink=S.INK2, anchor="middle", italic=True)])
            out.append(label(26, 151, "Direito Romano", size=15))
        else:
            out.extend(_duration(31, 367, 95))
            out.append(label(31, 124, "Curso · 4 anos", size=15))
            roman_span = (367 - 31) / (4 * 2)
            out.extend(_duration(31, 31 + roman_span, 158, S.CONC))
            out.append(label(89, 163, "Direito Romano · 6 meses", size=15))
    else:
        out.append(label(22, 29, "Prússia"))
        first, second, third = 118, 247, 365
        out.extend(_duration(31, first, 95))
        out.extend(_duration(first, third, 95))
        out.extend([label(74, 66, "Universidade", size=15, anchor="middle"),
                    label(247, 66, "Formação prática", size=15, anchor="middle")])
        for num, x in enumerate((first, second, third), 1):
            out.extend([_mark(x, 95), label(x, 123, f"{num}ª prova", size=15, anchor="middle")])
        out.extend([label(first, 151, "Direito comum", size=15, anchor="middle", italic=True),
                    label(331, 151, "Comum e territorial", size=15, anchor="middle", italic=True)])
    return S.svg(WIDTH, 190, "Requisitos da formação jurídica", out)


def corte(_state):
    out = []
    zones = [(25, 127, "Áustria"), (150, 260, "Prússia"), (283, 395, "Novo código")]
    for left, right, name in zones:
        out.extend([label((left+right)/2, 28, name, size=15, anchor="middle"),
                    _rule(left, 53, right, S.INK, 2),
                    _rule(left+7, 64, right-7, S.INK2),
                    _rule(left+13, 75, right-13, S.GRID)])
        mid = (left+right)/2
        out.extend([S.line(mid, 75, mid, 181, stroke=S.GRID, stroke_width=1),
                    _mark(mid, 143, S.DIF)])
    out.extend([_rule(25, 143, 395, S.DIF, 2), _rule(25, 181, 395, S.INK2),
                label(27, 130, "Estudo comum", size=15, ink=S.DIF, italic=True),
                label(27, 204, "Fontes históricas", size=15, italic=True)])
    return S.svg(WIDTH, 231, "O estudo comum atravessa territórios com códigos distintos", out)


def _galley(x, y, measures, ink):
    return [_rule(x, y + row * 9, x + length, ink, 1.1)
            for row, length in enumerate(measures)]


def prova(state):
    out = []
    if state == "votos":
        out.append(label(23, 28, "Votos de um colegiado"))
        for vote in range(6):
            x = 52 + vote * 62
            out.extend([_mark(x, 81, radius=7), _rule(x-5, 112, x+5, S.INK, 1.4)])
        out.extend([S.path("M46 128 v12 H368 v-12", fill="none", stroke=S.INK2),
                    label(207, 170, "Apuração da sentença", anchor="middle", italic=True)])
    else:
        coherent = state == "roma"
        out.append(label(23, 28, "Juristas da época de Papiniano" if coherent else "Redatores alemães"))
        galleys = [(80, 65, 76, 46), (77, 68, 73, 48), (82, 63, 78, 42)] if coherent else [
            (80, 41, 56, 32), (42, 78, 68, 58), (60, 27, 45, 73)]
        for i, measures in enumerate(galleys):
            x = 40 + i * 128
            y = 67 if coherent else (58, 80, 64)[i]
            out.extend(_galley(x, y, measures, S.INK))
            out.append(S.line(x, y-7, x, y+39, stroke=S.GRID, stroke_width=.7))
        if coherent:
            out.extend([_rule(40, 138, 375, S.DIF, 2),
                        label(207, 170, "Redações compatíveis", anchor="middle", italic=True, ink=S.DIF)])
        else:
            out.extend([_rule(40, 138, 142, S.CONC, 2), _rule(172, 138, 256, S.CONC, 2),
                        _rule(284, 138, 375, S.CONC, 2),
                        label(207, 170, "Unidade por construir", anchor="middle", italic=True, ink=S.CONC)])
    return S.svg(WIDTH, 190, "A unidade de uma redação e a contagem de votos", out)


def registro(_state):
    out = [label(25, 29, "Estudo das fontes"), label(244, 29, "Vida do direito"),
           _rule(25, 45, 395, S.INK2), S.line(207, 45, 207, 176, stroke=S.GRID)]
    for row, (source, practice) in enumerate([
        ("Direito romano", "Direito recebido"),
        ("Direitos próximos", "Instituições a comparar"),
        ("Permanência no país", "Instituições em uso"),
    ]):
        y = 78 + row * 44
        out.extend([label(25, y, source, size=15), label(244, y, practice, size=15, italic=True),
                    _rule(25, y+13, 395)])
    return S.svg(WIDTH, 196, "Registro de fontes e de experiência na comparação jurídica", out)


def build(params):
    forms = {"horarios": horarios, "corte": corte, "prova": prova, "registro": registro}
    return forms[params["form"]](params.get("state")), []
