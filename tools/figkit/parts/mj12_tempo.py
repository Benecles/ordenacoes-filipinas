"""Duas trilhas do tempo (aula 12, c3): a Lei da Boa Razão em vigor em Portugal (até o Código Civil de 1867) e no Brasil
(corte de 25 de abril de 1821, art. 1º da lei de 20 de outubro de 1823, até o Código Civil de 1916). Escala comum 1769-1916;
só datas e relações que a aula enuncia."""
from . import svg as S

Y0, Y1 = 1769, 1916
ARIA = ("Duas trilhas do tempo com escala comum: em Portugal a Lei da Boa Razão vigorou até o Código Civil de 1867; "
        "no Brasil, partindo da legislação de 25 de abril de 1821 mantida pelo art. 1º da lei de 20 de outubro de 1823, até o Código Civil de 1916")


def _t(x, y, s, fs, fam, fill=S.INK, **kw):
    return S.text(x, y, s, size=fs, family=fam, fill=fill, **kw)


def build(params):
    ph = bool(params.get("portrait"))
    if ph:
        W, H, x0, x1, fs, fs2 = 343, 392, 14, 329, 13, 12
    else:
        W, H, x0, x1, fs, fs2 = 900, 330, 44, 856, 14, 13

    def X(y):
        return x0 + (y - Y0) / (Y1 - Y0) * (x1 - x0)

    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    if not ph:
        # Portugal
        o.append(_t(x0, 40, "PORTUGAL", fs2, S.MONO, S.DIF, letter_spacing="0.06em"))
        yb = 78
        o.append(S.rect(X(Y0), yb - 7, X(1867) - X(Y0), 14, fill="var(--dif-wash)", stroke=S.DIF, stroke_width=1.4))
        o.append(_t(X(Y0) + 8, yb - 14, "Lei da Boa Razão em vigor", fs, S.SANS, weight="600"))
        o.append(S.line(X(1867), yb - 18, X(1867), yb + 18, stroke=S.DIF, stroke_width=2))
        o.append(_t(X(1867) + 10, yb + 5, "Código Civil de 1867", fs, S.SANS, weight="600"))
        # Brasil
        o.append(_t(x0, 138, "BRASIL", fs2, S.MONO, S.CONC, letter_spacing="0.06em"))
        yc = 176
        o.append(S.rect(X(1821), yc - 7, X(1916) - X(1821), 14, fill="var(--conc-wash)", stroke=S.CONC, stroke_width=1.4))
        o.append(S.line(X(Y0), yc, X(1821), yc, stroke=S.CONC, stroke_width=1.4, stroke_dasharray="5 5"))
        o.append(_t(X(Y0), yc - 14, "Lei da Boa Razão (1769)", fs2, S.SERIF, S.INK2, font_style="italic"))
        o.append(S.line(X(1916), yc - 18, X(1916), yc + 18, stroke=S.CONC, stroke_width=2))
        o.append(_t(X(1916) - 10, yc - 22, "Código Civil de 1916", fs, S.SANS, weight="600", anchor="end"))
        o.append(_t(X(1869), yc + 34, "em vigor no Brasil", fs2, S.SERIF, S.INK2, font_style="italic"))
        # marcos de 1821 e 1823, abaixo da barra
        for yr, lab, sub, anc, dx, yy in ((1821, "25 abr 1821", "data de corte da legislação portuguesa", "end", -10, 232),
                                          (1823, "20 out 1823", "art. 1º mantém essa legislação", "start", 10, 232)):
            o.append(S.line(X(yr), yc + 8, X(yr), yy - 16, stroke=S.CONC, stroke_width=1.4))
            o.append(_t(X(yr) + dx, yy, lab, fs, S.SANS, weight="600", anchor=anc))
            o.append(_t(X(yr) + dx, yy + 20, sub, fs2, S.SERIF, S.INK2, font_style="italic", anchor=anc))
        o.append(_t(x0, H - 22, "Escala comum, 1769 a 1916.", fs2, S.SERIF, S.INK2, font_style="italic"))
    else:
        o.append(_t(x0, 28, "PORTUGAL", fs2, S.MONO, S.DIF, letter_spacing="0.06em"))
        yb = 56
        o.append(S.rect(X(Y0), yb - 7, X(1867) - X(Y0), 14, fill="var(--dif-wash)", stroke=S.DIF, stroke_width=1.4))
        o.append(S.line(X(1867), yb - 14, X(1867), yb + 14, stroke=S.DIF, stroke_width=2))
        o.append(_t(x0, yb + 34, "Lei da Boa Razão em vigor", fs, S.SANS, weight="600"))
        o.append(_t(x0, yb + 54, "até o Código Civil de 1867", fs, S.SANS, weight="600"))
        o.append(_t(x0, 156, "BRASIL", fs2, S.MONO, S.CONC, letter_spacing="0.06em"))
        yc = 184
        o.append(S.line(X(Y0), yc, X(1821), yc, stroke=S.CONC, stroke_width=1.4, stroke_dasharray="5 5"))
        o.append(S.rect(X(1821), yc - 7, X(1916) - X(1821) - 1, 14, fill="var(--conc-wash)", stroke=S.CONC, stroke_width=1.4))
        o.append(S.line(X(1916) - 1, yc - 14, X(1916) - 1, yc + 14, stroke=S.CONC, stroke_width=2))
        rows = (("25 abr 1821", "data de corte da legislação portuguesa"),
                ("20 out 1823", "art. 1º mantém essa legislação"),
                ("Código Civil de 1916", "fim da vigência da lei no Brasil"))
        for i, (a, b) in enumerate(rows):
            yy = 228 + i * 50
            o.append(_t(x0, yy, a, fs, S.SANS, weight="600"))
            o.append(_t(x0, yy + 19, b, fs2, S.SERIF, S.INK2, font_style="italic"))
        o.append(_t(x0, 238 + 3 * 50 - 4, "Escala comum, 1769 a 1916.", fs2, S.SERIF, S.INK2, font_style="italic"))
    return S.svg(W, H, ARIA, o), []
