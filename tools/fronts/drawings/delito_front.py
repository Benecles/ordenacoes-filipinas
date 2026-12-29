"""Teoria do Delito front: one fact, four gates, each with its own way out. Run: python3 -m tools.fronts.drawings.delito_front"""
import re

from tools.fronts.drawings.diagrama import Diagram, KEY

INK, BLUE, RED, SOFT = "var(--ink)", "var(--dif)", "var(--conc)", "var(--ink-2)"
g = Diagram("teoria-do-delito", p2_from=11)     # P1: positions 1-10 (Aulas 01-07), P2: the rest
PAGE = {i + 1: (None if l.get("complementary") else l["label"].split()[-1]) for i, l in enumerate(g.lessons)}
CSS = """.dg .sup .stop{stroke:var(--ink-2);stroke-width:1.4;stroke-dasharray:3 2.6}
.dg .sup.p2 .stop{fill:var(--ink-2);stroke-dasharray:none}
.dg .sup .lb{fill:var(--ink-2);font-style:italic}
"""


def aula(n, x, y, label="", side="r", fio="", **kw):
    """The pen counts list positions; show the number the lesson page itself carries, and '+' for extra readings."""
    g.aula(n, x, y, label, side, fio, **kw)
    s = g.out[-1]
    if PAGE[n]:
        s = s.replace(f'>{n:02d}</text>', f'>{PAGE[n]}</text>').replace(f'data-n="{n:02d}"', f'data-n="{PAGE[n]}"').replace(f"Aula {n:02d}:", f"Aula {PAGE[n]}:")
    else:
        s = re.sub(r'class="hz( p2)?"', r'class="hz sup\1"', s).replace('r="12"', 'r="10"').replace(f'>{n:02d}</text>', '>+</text>')
        s = s.replace(f'data-n="{n:02d}"', 'data-n="Leitura"').replace(f"Aula {n:02d}:", "Leitura complementar:")
    g.out[-1] = s


# ---------------------------------------------------------------- desktop
TY, NAO, ISENTO = 212, 564, 522
GATES = [(200, 160, "Conduta", "há ação?", "f1"), (392, 236, "Tipicidade", "cabe no tipo?", "f2"),
         (660, 176, "Antijuridicidade", "há permissão?", "f3"), (864, 188, "Culpabilidade", "cabe censura?", "f4")]

# iter criminis: how far the act travelled
g.line("M200 76H500", INK, 1.6, "iter", "2 6")
g.line("M500 76H1052", BLUE, 3, "iter fato")
for x in (200, 350, 900, 1052): g.line(f"M{x} 70V82", INK, 1.4, "iter")
for x, t in ((275, "cogitação"), (425, "preparação"), (700, "execução"), (976, "consumação")):
    g.text(x, 60, t, 13, "mono", INK, "middle")
g.line("M500 48V100", RED, 3, "iter")
g.text(512, 100, "tentativa pune daqui", 13, color=RED, italic=True)
for x, a, b in ((704, "parou por causa alheia:", "tentativa, pena menor"), (848, "parou porque quis:", "só pelo já feito")):
    g.line(f"M{x} 77V88", RED, 2.4, "iter"); g.port(x, 76, True, RED, 4.5)
    g.text(x, 103, a, 12.5, color=RED, anchor="middle", italic=True)
    g.text(x, 119, b, 13, anchor="middle")

# the four categories, seen from criminal policy
g.line("M200 158V148H524M724 148H1052V158", SOFT, 1.1)

# the fact and who joins it
g.line(f"M122 {TY}H200", BLUE, 4.5, "fato")
g.line(f"M116 310H134Q160 310 160 284V{TY+22}Q160 {TY} 186 {TY}", BLUE, 2.4, "autor")
g.line(f"M153 382H158Q182 382 182 358V{TY+14}Q182 {TY} 196 {TY}", INK, 1.8, "part", "5 4")
g.text(57, 329, "e coautoria", 13, color=SOFT, italic=True)
g.text(28, 409, "só com crime tentado", 12.5, color=RED, italic=True)
g.text(22, 268, "quem concorre", 12.5, "mono", SOFT)

# the thread between gates, and its arrival
for a, b in ((360, 392), (628, 660), (836, 864), (1052, 1072)): g.line(f"M{a} {TY}H{b}", BLUE, 4.5, "fato")

# gates
for x, w, name, q, f in GATES:
    g.box(x, 176, w, 268, INK, 1.8)
    g.text(x + 14, TY + 1, name, 18, weight=600)
    g.text(x + 14, TY + 21, q, 13.5, color=SOFT, italic=True)
    g.port(x, TY, False, BLUE, 4.5); g.port(x + w, TY, True, BLUE, 4.5)

# exits: red drops into the lanes that end without crime or without penalty
for x, f in ((228, "f1"), (420, "f2"), (688, "f3")):
    g.line(f"M{x} 444V{NAO-12}Q{x} {NAO} {x+12} {NAO}H1072", RED, 2.2, f"sai {f}")
g.line(f"M892 444V{ISENTO-12}Q892 {ISENTO} 904 {ISENTO}H1072", RED, 2.2, "sai f4")
g.arrow(1072, NAO, "r", RED, 2.2, "sai f1 f2 f3"); g.arrow(1072, ISENTO, "r", RED, 2.2, "sai f4")
for x, f, rows in ((228, "f1", ("reflexo, força física,", "inconsciência")), (420, "f2", ("atípico: falta elemento,", "nexo, dolo ou culpa")),
                   (688, "f3", ("justificado", "art. 23")), (892, "f4", ("inimputável,", "erro de proibição,", "coação moral, ordem"))):
    for i, s in enumerate(rows): g.text(x + 11, 466 + 17 * i, s, 13.5, color=RED, italic=True, halo=True)
# excess is not covered by the permission: it goes on
g.line(f"M688 510H838Q850 510 850 498V{TY+8}", RED, 1.8, "excesso f3", "5 4"); g.arrow(850, TY + 6, "u", RED, 1.8, "excesso f3")
g.text(769, 503, "o excesso segue", 13, color=RED, anchor="middle", italic=True, halo=True)

# ends
g.box(1072, 176, 106, 92, BLUE, 2.4); g.port(1072, TY, True, BLUE, 4.5)
g.text(1125, TY + 6, "crime", 21, color=BLUE, anchor="middle", weight=600); g.text(1125, TY + 36, "pena", 16, anchor="middle")
for y, a in ((ISENTO, "isento de pena"), (NAO, "não há crime")):
    g.box(1072, y - 17, 106, 34, RED, 1.8); g.text(1125, y + 5, a, 13.5, color=RED, anchor="middle", weight=600)

# lessons on what they teach
aula(1, 40, TY, "o fato", fio="fato", size=20, weight=600)
aula(19, 40, 310, "autoria", fio="autor fato", size=16)
aula(20, 40, 382, "participação", fio="part fato", size=16)
aula(11, 40, 76, "iter criminis", fio="iter fato", size=16)
aula(4, 544, 148, "política criminal e método", fio="f1 f2 f3 f4 fato", size=14.5)
aula(2, 222, 270, "modelos de ação", fio="f1 fato")
aula(3, 222, 304, "teorias", fio="f1 fato", size=14.5)
g.text(214, 340, "ação ou omissão", 13.5, color=SOFT, italic=True)
aula(5, 416, 264, "tipo objetivo", fio="f2 fato")
aula(10, 416, 294, "nexo e imputação", fio="f2 fato")
aula(6, 416, 324, "dolo", fio="f2 fato")
aula(7, 416, 354, "erro de tipo", fio="f2 fato")
g.line("M416 366V382", BLUE, 2, "f2 fato", "3 3")
g.text(433, 376, "evitável: resta culpa, se prevista", 12.5, color=BLUE, italic=True)
aula(8, 416, 394, "culpa e preterdolo", fio="f2 fato")
aula(9, 416, 424, "dever e omissão", fio="f2 fato", size=14.5)
aula(12, 684, 270, "norma permissiva", fio="f3")
g.text(674, 300, "defesa, necessidade,", 13, color=SOFT, italic=True)
g.text(674, 317, "dever, direito", 13, color=SOFT, italic=True)
aula(13, 684, 350, "limites, excesso", fio="f3 excesso")
aula(14, 684, 386, "conflito social", fio="f3", size=14.5)
aula(15, 888, 264, "reprovação", fio="f4 fato")
aula(16, 888, 298, "imputabilidade", fio="f4")
g.text(905, 320, "parcial: pena reduzida", 12.5, color=SOFT, italic=True)
g.text(905, 346, "consciência do ilícito", 14.5)
aula(17, 888, 376, "exigibilidade", fio="f4")
aula(18, 888, 418, "pena necessária?", fio="f4 iter", size=14.5)
desk = g.svg(1180, 586, "Diagrama do crime. O fato entra pela esquerda, acompanhado de autores e partícipes, e atravessa conduta, tipicidade, antijuridicidade e culpabilidade até crime e pena. De cada filtro sai uma linha vermelha para não há crime ou isento de pena. Acima, a régua do iter criminis mostra até onde o ato foi.")

# ---------------------------------------------------------------- phone: the same thread runs downwards
y = 0


def head(t, q="", color=INK, h=34):
    global y
    y += 22; top = y
    g.box(10, top, 302, h, color, 1.8); g.text(22, top + 23, t, 17, weight=600)
    if q: g.text(302, top + 22, q, 13, color=SOFT, anchor="end", italic=True)
    y = top + h
    return top


def row(n, t, fio="", x=34):
    global y
    y += 38
    aula(n, x, y - 14, "", fio=fio, hit=(8, y - 33, 306, 38))
    g.out[-1] = g.out[-1].replace("</a>", f'<text class="lb halo" x="74" y="{y-9}" style="font-family:var(--serif);font-size:16px">{t}</text></a>')


def note(t, color=SOFT, step=24, fio=""):
    global y
    y += step; g.text(74, y - 7, t, 13.5, color=color, italic=True, halo=True)


def out(rows, lane, fio):
    """A red exit leaving the thread at this height, towards its lane."""
    global y
    y += 14; top = y
    g.line(f"M34 {top}H{lane-10}Q{lane} {top} {lane} {top+10}", RED, 2, fio)
    g.port(34, top, True, RED, 4)
    for s in rows:
        y += 19; g.text(74, y, s, 13.5, color=RED, italic=True, halo=True)
    y += 4
    return top


thread_at = len(g.out)
head("O fato", "", BLUE); fact_top = 22
row(1, "arquitetura do delito", "fato")
note("quem concorre", SOFT, 30)
join_at = len(g.out)
row(19, "autoria e coautoria", "autor", 54)
row(20, "participação", "part", 54)
join_end = y
g.line(f"M54 {join_end-52}V{join_end-6}Q54 {join_end+14} 34 {join_end+14}", BLUE, 2, "autor part")
g.out.insert(join_at, g.out.pop())
y += 14
head("Até onde o ato foi", "iter criminis")
row(11, "tentativa e desistência", "iter")
note("cogitação · preparação · execução · consumação", INK, 24)
note("tentativa pune a partir da execução", RED, 22)
row(4, "política criminal e método", "f1 f2 f3 f4")
head("Conduta", "há ação?")
row(2, "modelos de ação", "f1"); row(3, "teorias da conduta", "f1")
e1 = out(("reflexo, força física, inconsciência",), 346, "sai f1")
head("Tipicidade", "cabe no tipo?")
row(5, "tipo objetivo", "f2"); row(6, "dolo", "f2"); row(7, "erro de tipo", "f2"); row(8, "culpa e preterdolo", "f2"); row(10, "nexo e imputação", "f2")
row(9, "dever e omissão", "f2")
note("erro evitável: resta culpa, se prevista", BLUE, 24)
e2 = out(("atípico, ou erro inevitável",), 346, "sai f2")
head("Antijuridicidade", "há permissão?")
row(12, "normas de permissão", "f3"); row(13, "limites e excesso", "f3"); row(14, "conflito social", "f3")
e3 = out(("justificado (art. 23); o excesso segue",), 346, "sai f3")
head("Culpabilidade", "cabe censura?")
row(15, "conceito e teorias", "f4"); row(16, "imputabilidade", "f4"); row(17, "exigibilidade", "f4"); row(18, "pena necessária?", "f4")
e4 = out(("inimputável, erro de proibição,", "coação moral, ordem"), 328, "sai f4")
crime = head("Crime e pena", "", BLUE)
y = crime + 34 + 38
end_top = y
g.box(130, end_top, 116, 30, RED); g.text(188, end_top + 20, "isento de pena", 14, color=RED, anchor="middle", weight=600)
g.box(258, end_top, 100, 30, RED); g.text(308, end_top + 20, "não há crime", 14, color=RED, anchor="middle", weight=600)
tail, g.out = g.out, []
g.line(f"M34 {fact_top+34}V{crime}", BLUE, 4, "fato")
g.line(f"M346 {e1+10}V{end_top-2}", RED, 2, "sai"); g.arrow(346, end_top, "d", RED, 2, "sai")
g.line(f"M328 {e4+10}V{end_top-24}Q328 {end_top-14} 318 {end_top-14}H198Q188 {end_top-14} 188 {end_top-4}V{end_top-2}", RED, 2, "sai f4")
g.arrow(188, end_top, "d", RED, 2, "sai f4")
g.out += tail
phone = g.svg(360, end_top + 40, "O mesmo diagrama de cima para baixo: o fato desce pelos quatro filtros e as saídas vermelhas levam a isento de pena ou não há crime.")

g.save(desk, phone, "O fato entra pela esquerda e só vira crime se atravessar os quatro filtros; cada linha vermelha mostra por onde ele sai.",
       KEY("P1 · aulas 01 a 07", "P2 · aulas 08 a 15"), CSS)
