"""Teoria Geral dos Contratos front: proposta and aceitação meet, become a contract, its threads run through
execução and leave by cumprimento or by a red exit. Run: python3 -m tools.fronts.drawings.contratos_front"""
from tools.fronts.drawings.diagrama import Diagram, KEY

INK, BLUE, RED, SOFT = "var(--ink)", "var(--dif)", "var(--conc)", "var(--ink-2)"
g = Diagram("teoria-geral-dos-contratos", p2_from=6)
CLA, PRE, CON, PA, PB = 124, 240, 312, 386, 422


def note(x, y, s, color=SOFT, anchor="start", size=13):
    g.text(x, y, s, size, "serif", color, anchor, italic=True, halo=True)


# phases
for a, b, t in ((20, 366, "formar"), (390, 1012, "executar"), (1040, 1165, "extinguir")):
    g.bracket(a, b, 20, t)

# two declarations: dashed talk, then two threads that meet
for y, col, k in ((PRE, BLUE, "prop"), (CON, INK, "aceit")):
    g.line(f"M20 {y}H134", col, 2, k, "5 5"); g.port(20, y, False, col)
g.line(f"M244 {PRE}C290 {PRE} 280 276 314 276", BLUE, 3, "prop pre")
g.line(f"M244 {CON}C290 {CON} 280 276 314 276", INK, 2.4, "aceit pre")
g.line("M366 276H390", BLUE, 3, "prop aceit pre")
for y, col, t in ((PRE, BLUE, "proposta"), (CON, INK, "aceitação")):
    g.box(134, y - 22, 110, 44, col, 2 if col == BLUE else 1.6); g.text(189, y + 5, t, 16, anchor="middle")
    g.port(244, y, True, col); g.port(134, y, False, col)
g.raw(f'<path class="fio f-prop f-aceit f-pre" d="M340 250L366 276L340 302L314 276Z" fill="var(--paper)" stroke="{BLUE}" stroke-width="2"/>')
note(20, 207, "tratativas: ainda sem contrato")
note(20, 353, "a proposta já obriga (art. 427)")
note(318, 207, "lesão se mede aqui", RED, "middle")
g.line(f"M263 410H318Q340 410 340 388V305", INK, 1.6, "inc", "5 4"); g.arrow(340, 304, "u", INK, 1.6, "inc")

# the contract
g.box(390, 46, 185, 408, BLUE, 2)
for y in (98, 150, 214, 350):
    g.line(f"M400 {y}H565", "var(--grid-major)", 1)
g.text(404, CLA + 5, "cláusulas", 16)
g.text(404, PRE + 5, "prestação", 16, weight=600)
g.text(404, CON + 5, "contraprestação", 16, weight=600)
g.text(404, PA + 5, "parte", 16)
g.text(404, PB + 5, "outra parte", 16)
note(429, 195, "onerosa? certa?")
note(429, 210, "com forma? dura?")

# cláusulas: read, and possibly a way out
g.line(f"M575 {CLA}H900", INK, 1.8, "cla")
g.line(f"M900 {CLA}H1040", RED, 2, "cla res", "5 4"); g.arrow(1040, CLA, "r", RED, 2, "cla res")
note(912, CLA - 9, "resolutiva expressa", RED)

# the two performances run opposite ways
g.line(f"M575 {PRE}H818C842 {PRE} 844 270 870 270C896 270 898 {PRE} 922 {PRE}H1040", BLUE, 4, "pres")
g.arrow(724, PRE, "r", BLUE, 3, "pres")
g.line(f"M575 {CON}H1040", BLUE, 2.2, "contra")
g.arrow(722, CON, "l", BLUE, 2.2, "contra")
g.line(f"M625 {PRE+2}V{CON-2}", RED, 2.4, "exc pres contra")
for y in (PRE, CON): g.port(625, y, True, RED)

# an outside fact bends the thread: adjust it, or leave
g.line(f"M870 194V253", RED, 2, "rev"); g.arrow(870, 256, "d", RED, 2, "rev")
note(862, 196, "fato de fora", RED, "end")
note(944, 262, "ajusta e segue", BLUE)
g.line(f"M918 {PRE}Q932 {PRE} 932 226V164Q932 150 946 150H1040", RED, 2, "rev res", "5 4"); g.arrow(1040, 150, "r", RED, 2, "rev res")
g.line(f"M1000 {PRE}Q1014 {PRE} 1014 226V196Q1014 182 1028 182H1040", RED, 2, "res pres"); g.arrow(1040, 182, "r", RED, 2, "res pres")
note(946, 142, "onerosa demais", RED)
note(1006, 214, "não cumpre", RED, "end", 12.5)

# parties: one can be swapped; both or one can end it
g.line(f"M575 {PA}H988Q1004 {PA} 1008 404", INK, 2, "partes")
g.line(f"M575 {PB}H694", INK, 2, "partes ces")
g.line(f"M697 {PB-11}V{PB+11}", RED, 3, "partes ces")
g.line(f"M657 468H680C712 468 706 {PB} 740 {PB}", INK, 1.8, "partes ces", "5 4")
g.line(f"M740 {PB}H988Q1004 {PB} 1008 404", INK, 2, "partes")
note(690, PB - 14, "sai", RED, "end")
note(722, 450, "outra entra, se quem fica aceitar")
g.line("M1008 404H1040", RED, 2.4, "partes"); g.arrow(1040, 404, "r", RED, 2.4, "partes")
g.line(f"M950 {PB}Q966 {PB} 966 438V446Q966 462 982 462H1040", RED, 2, "partes"); g.arrow(1040, 462, "r", RED, 2, "partes")
note(1000, 377, "as duas querem", RED, "end")
note(958, 473, "uma só, se a lei permite", RED, "end")

# exits
g.box(1040, 46, 125, 434)
for y in (100, 214, 348):
    g.line(f"M1050 {y}H1155", "var(--grid-major)", 1)
g.text(1052, 155, "resolução", 16, color=RED)
g.text(1052, 271, "cumprimento", 16, color=BLUE, weight=600)
g.text(1052, 289, "o fim normal", 12.5, color=SOFT, italic=True)
g.text(1052, 409, "distrato", 16, color=RED)
g.text(1052, 467, "denúncia", 16, color=RED)
g.port(1040, PRE, True, BLUE); g.port(1040, CON, True, BLUE)
for y in (PRE, CON): g.port(575, y, True, BLUE)
for y in (CLA, PA, PB): g.port(575, y, True, INK)
g.port(390, 276, False, BLUE)

# what runs the whole length
g.line("M20 512H340", INK, 1.8, "boa", "5 5")
g.line("M340 512H1165", INK, 1.8, "boa")
for x in (20, 340, 1165): g.line(f"M{x} 506V518", INK, 1.8, "boa")
note(20, 501, "boa-fé: já vale nas tratativas")
note(390, 501, "na execução e até depois de cumprido (art. 422)")
g.box(20, 534, 1145, 46, fill="var(--paper-2)", sw=1.4)
for x, a, b in ((196, "liberdade", "função social"), (498, "força obrigatória", "revisão"), (846, "só obriga as partes", "terceiro respeita")):
    g.text(x, 562, a, 15.5)
    bx = x + len(a) * 7.2 + 20
    g.line(f"M{x+len(a)*7.2+6:.0f} 557H{bx:.0f}M{bx:.0f} 547V567", RED, 2.4)
    g.text(bx + 14, 562, b, 15.5, color=RED)

# lessons
g.aula(1, 412, 74, "Contrato", size=19, weight=600, fio="cla pres contra partes")
g.aula(2, 45, 557, "princípios", size=16, weight=600)
g.aula(3, 340, 276, "", fio="prop aceit pre")
g.text(340, 236, "formação", 16, anchor="middle", weight=600, halo=True)
g.aula(4, 250, 410, "preliminar, arras, terceiros", "l", "inc", size=15.5)
g.aula(5, 412, 176, "de que classe?", fio="pres contra", size=16)
g.aula(6, 625, 276, "sem cumprir, não exige", fio="exc pres contra")
g.aula(7, 660, CLA, "", fio="cla")
g.text(660, CLA - 19, "interpretar a cláusula", 15.5, anchor="middle", halo=True)
g.aula(8, 645, 468, "cessão da posição", "l", "partes ces")
g.aula(9, 870, 270, "", fio="rev pres res")
g.text(870, 299, "revisão", 15.5, anchor="middle", halo=True)
g.aula(10, 1063, 74, "Extinção", size=17, weight=600, fio="res pres partes")
desk = g.svg(1180, 590, "Diagrama do contrato. Proposta e aceitação se encontram na formação e viram um contrato com cláusulas, prestação, contraprestação e partes. Essas linhas correm pela execução e saem pelo cumprimento ou por resolução, distrato e denúncia. Os números são as 10 aulas.")

# phone: two declarations descend, become four threads, end in the exits
L = 34
def row(n, x, y, t, fio, sub=""):
    g.aula(n, x, y, "", fio=fio, hit=(6, y - 24, 320, 50))
    s = f'<text class="lb halo" x="134" y="{y+(5 if not sub else -2)}" style="font-family:var(--serif);font-size:16px">{t}</text>'
    if sub:
        s += f'<text class="halo" x="134" y="{y+16}" style="font-family:var(--serif);font-size:12.5px;font-style:italic;fill:{SOFT}">{sub}</text>'
    g.out[-1] = g.out[-1].replace("</a>", s + "</a>")

def head(y, t, color=INK, h=34, w=344):
    g.box(8, y - 17, w, h, color, 1.8); g.text(22, y + 6, t, 17, weight=600)

# formation
for x, col, k in ((52, BLUE, "prop"), (80, INK, "aceit")):
    g.line(f"M{x} 44V92", col, 2, k, "5 5"); g.line(f"M{x} 92V266Q{x} 284 66 294V310", col, 2.6, k)
g.line("M66 294V310", BLUE, 3, "prop aceit")
head(28, "Proposta + aceitação")
g.text(134, 72, "tratativas: ainda sem contrato", 12.5, "serif", SOFT, italic=True)
# the contract's threads
g.line("M24 332V758", INK, 1.8, "cla")
g.line("M52 332V758", BLUE, 4, "pres"); g.line("M80 332V758", BLUE, 2, "contra")
g.line("M102 332V758M112 332V758", INK, 1.6, "partes")
g.arrow(52, 377, "d", BLUE, 3, "pres"); g.arrow(80, 377, "u", BLUE, 2, "contra")
g.line("M338 668V758", RED, 2, "rev res", "5 4"); g.line("M200 656H326Q338 656 338 668", RED, 2, "rev res", "5 4"); g.arrow(338, 760, "d", RED, 2, "rev res")
head(327, "Contrato", BLUE)
g.text(338, 333, "cláusulas · prestações · partes", 11.5, "serif", SOFT, "end", italic=True)
head(776, "Extinção", INK)
row(1, 66, 118, "conceito de contrato", "prop aceit")
row(2, 66, 164, "princípios", "prop aceit", "liberdade e seus limites")
row(3, 66, 214, "boa-fé e formação", "prop aceit", "proposta e aceitação")
row(4, 66, 268, "incidentes da formação", "prop aceit", "preliminar, arras, terceiros")
row(5, 66, 428, "de que classe?", "pres contra", "forma, risco, tempo")
g.line("M52 480H80", RED, 2)
g.port(52, 480, True, RED, 4)
g.port(80, 480, True, RED, 4)
row(6, 66, 480, "sem cumprir, não exige", "pres contra", "bilaterais, adesão, coligados")
row(7, 24, 532, "interpretar a cláusula", "cla")
row(8, 108, 584, "cessão da posição", "partes", "uma parte entra no lugar de outra")
row(9, 52, 656, "revisão", "pres rev res", "o fato de fora pesa na prestação")
g.aula(10, 318, 776, "", fio="res pres partes", hit=(8, 759, 344, 34))
for y, t, s, c in ((826, "cumprimento", "o fim normal", BLUE), (864, "resolução", "não cumpre, cláusula, fato de fora", RED), (902, "distrato", "as duas querem", RED), (940, "denúncia", "uma só, se a lei permite", RED)):
    g.port(24, y - 5, True, c, 5)
    g.text(44, y, t, 16, color=c, weight=600); g.text(154, y, s, 12.5, "serif", SOFT, italic=True)
g.line("M24 793V821", BLUE, 3, "res")
g.line("M24 821V935", RED, 1.6, "res")
g.port(24, 821, True, BLUE, 5)
phone = g.svg(360, 954, "O mesmo diagrama de cima para baixo: proposta e aceitação viram um contrato, cujas linhas descem até a extinção.")
g.save(desk, phone, "Leia da esquerda para a direita: proposta e aceitação formam o contrato, e cada linha dele corre até ser cumprida ou cortada por uma saída vermelha.", KEY("P1 · aulas 01 a 05", "P2 · aulas 06 a 10"))
