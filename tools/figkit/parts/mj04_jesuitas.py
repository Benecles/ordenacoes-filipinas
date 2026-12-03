"""Espinha temporal em passos: de Loayza a Mogrovejo e a virada jesuítica (1545–1583, Cap. 4).

Object: a ruled historical timeline spine from 1545 to 1583 showing four steps:
  state=1: 1545–1568 · Loayza (Instrução 1545, Concílios 1551/1567) e Instrucciones de 1568
  state=2: 1569–1572 · Toledo, conflito com as Constituições jesuíticas e 4 condições de Borja
  state=3: 1573–1576 · Crítica de Ovando (1573) e virada de José de Acosta (1576)
  state=4: 1582–1583 · III Concílio de Lima (catecismos em quechua/aimará e atas de Acosta)
"""
from . import svg as S


def _x(yr):
    return round(30 + (yr - 1544) * 340 / 40, 1)


def build(params):
    state = int(params["state"])
    w, h = 400, 305
    y_ax = 54
    out = [
        S.line(_x(1544), y_ax, _x(1584), y_ax, stroke=S.MUTED, stroke_width=1.3),
    ]
    for yr in (1545, 1567, 1576, 1583):
        xx = _x(yr)
        out.append(S.line(xx, y_ax - 6, xx, y_ax + 6, stroke=S.MUTED, stroke_width=1.1))
        out.append(S.text(xx, y_ax - 14, str(yr), size=13.5, family=S.MONO, fill=S.INK2, anchor="middle"))

    if state == 1:
        x1, x2 = _x(1545), _x(1568)
        out += [
            S.line(x1, y_ax, x1, 134, stroke=S.DIF, stroke_width=2.0),
            S.line(x2, y_ax, x2, 206, stroke=S.DIF, stroke_width=2.0),
            S.circle(x1, y_ax, 4.5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.circle(x2, y_ax, 4.5, fill=S.PAPER, stroke=S.DIF, stroke_width=1.8),
            S.text(x1 + 12, 112, "Loayza · bispo 1541 · metropolitano 1545", size=13.5, family=S.MONO, fill=S.DIF),
            S.text(x1 + 12, 132, "Instrução (1545): pregação como título", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(x1 + 12, 152, "Concílios de 1551 e 1567 · Junta", size=13.5, family=S.SERIF, fill=S.INK2),
            S.text(x2 - 12, 198, "28/12/1568 · Instrucciones", size=13.5, family=S.MONO, fill=S.INK, anchor="end"),
            S.text(x2 - 12, 218, "Felipe II ao vice-rei Toledo", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="end"),
        ]
    elif state == 2:
        xt = _x(1569)
        out += [
            S.line(xt, y_ax, xt, 152, stroke=S.CONC, stroke_width=2.2),
            S.circle(xt, y_ax, 4.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.text(xt - 12, 102, "Toledo · Huarochirí", size=14, family=S.SANS, fill=S.CONC, anchor="end", weight="600"),
            S.text(xt - 12, 122, "8 doctrinas ofertadas", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(xt - 12, 142, "Constituições vedam", size=13.5, family=S.SERIF, fill=S.CONC, anchor="end"),
            S.text(xt - 12, 160, "ofício estável de pároco", size=13.5, family=S.SERIF, fill=S.CONC, anchor="end"),
            # Borja's 4 conditions in a clean 2x2 open layout below
            S.line(30, 184, 370, 184, stroke=S.DIF, stroke_width=1.6),
            S.text(30, 206, "4 condições de Borja:", size=13.5, family=S.SANS, fill=S.DIF, weight="600"),
            S.text(30, 228, "1. probatæ virtutis", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK),
            S.text(204, 228, "2. perto da residência", size=13.5, family=S.SERIF, fill=S.INK),
            S.text(30, 250, "3. sem tempo fixo", size=13.5, family=S.SERIF, fill=S.INK),
            S.text(204, 250, "4. sem estipêndio", size=13.5, family=S.SERIF, fill=S.INK),
        ]
    elif state == 3:
        x3, x6 = _x(1573), _x(1576)
        out += [
            S.line(x3, y_ax, x3, 124, stroke=S.CONC, stroke_width=2.0),
            S.line(x6, y_ax, x6, 190, stroke=S.DIF, stroke_width=2.4),
            S.circle(x3, y_ax, 4.5, fill=S.CONC, stroke=S.CONC, stroke_width=1.5),
            S.circle(x6, y_ax, 5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.text(x3 - 10, 118, "1573 · Juan de Ovando", size=13.5, family=S.MONO, fill=S.CONC, anchor="end"),
            S.text(x3 - 10, 138, "crítica à recusa de", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(x3 - 10, 158, "pároco (Plaza → Mercuriano)", size=13.5, family=S.SERIF, fill=S.INK2, anchor="end"),
            S.path(f"M{x3},124 Q288,156 {x6},190", fill="none", stroke=S.DIF, stroke_width=1.6, stroke_dasharray="4 3"),
            S.text(x6 - 12, 200, "1576 · 1ª Congregação em Lima", size=13.5, family=S.MONO, fill=S.DIF, anchor="end"),
            S.text(x6 - 12, 222, "José de Acosta vira a diretriz", size=14, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(x6 - 12, 244, "superação das missões volantes", size=13.5, family=S.SERIF, fill=S.INK2, anchor="end"),
        ]
    else:
        xm = _x(1582)
        out += [
            S.line(xm, y_ax, xm, 174, stroke=S.DIF, stroke_width=2.4),
            S.circle(xm, y_ax, 5, fill=S.DIF, stroke=S.DIF, stroke_width=1.5),
            S.text(xm - 12, 108, "III Concílio de Lima · 1582–1583", size=14, family=S.SANS, fill=S.DIF, anchor="end", weight="600"),
            S.text(xm - 12, 132, "Catecismos em quechua e aimará", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK, anchor="end"),
            S.text(xm - 12, 154, "Francisco Falcón: defesa dos naturais", size=13.5, family=S.SERIF, fill=S.INK, anchor="end"),
            S.text(xm - 12, 176, "Acosta influi na redação das Atas", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="end"),
            S.text(xm - 12, 208, "União das Coroas (1580–1640):", size=13.5, family=S.MONO, fill=S.INK2, anchor="end"),
            S.text(xm - 12, 228, "gramáticas na América e no Japão", size=13.5, family=S.SERIF, font_style="italic", fill=S.INK2, anchor="end"),
        ]

    out.append(S.text(200, 290, f"etapa {state} de 4", size=13.5, family=S.MONO, fill=S.MUTED, anchor="middle"))
    return S.svg(w, h, f"Cronologia de Loayza aos jesuítas — etapa {state}", out), []
