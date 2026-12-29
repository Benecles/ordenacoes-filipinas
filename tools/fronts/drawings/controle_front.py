"""Controle de Constitucionalidade front: one norm measured against the Constitution, two routes to the answer.
Run: python3 -m tools.fronts.drawings.controle_front"""
from tools.fronts.drawings.diagrama import Diagram

INK, BLUE, RED, SOFT = "var(--ink)", "var(--dif)", "var(--conc)", "var(--ink-2)"
g = Diagram("controle-de-constitucionalidade")

LAW = 200                       # the norm's thread
ADI, ADC, ADO, ADPF, IF, TJ = 200, 244, 288, 332, 376, 422
DIF = 492                       # the constitutional question in a concrete case
TIME = 116                      # the law's life in time


def note(x, y, s, color=SOFT, anchor="start", size=12.5):
    g.text(x, y, s, size, "serif", color, anchor, italic=True, halo=True)


# the yardstick
g.box(20, 14, 1148, 46, fill="var(--paper-2)", sw=1.6)
g.line("".join(f"M{x} 53V60" for x in range(32, 1164, 12)), INK, 1)
g.text(1150, 42, "a régua", 13, "mono", SOFT, "end", spacing=".08em")

# the measure comes down on the norm
g.line(f"M190 60V{LAW}", INK, 1.6, "regua"); g.arrow(190, LAW - 4, "d", INK, 1.6, "regua")
note(207, 126, "como nasceu,"); note(207, 142, "o que diz")

# the norm's thread: project, publication, law
g.line(f"M90 {LAW}H440", BLUE, 5, "antes depois")
for x, t in ((170, "comissão"), (218, "veto"), (262, "MS")):
    g.line(f"M{x} {LAW}V{LAW+30}M{x-9} {LAW+30}H{x+9}", RED, 2.4, "antes")
    note(x, LAW + 48, t, RED, "middle")
note(196, LAW + 68, "o projeto pode parar aqui", RED, "middle")
g.line(f"M294 {LAW-18}V{LAW+40}", INK, 2.4, "antes depois tempo")
note(294, LAW + 57, "publicação", INK, "start", 13.5)
g.box(20, LAW - 19, 70, 38, BLUE, 2); g.text(55, LAW + 5, "projeto", 16, weight=600, anchor="middle")
g.box(308, LAW - 17, 46, 34, BLUE, 2); g.text(331, LAW + 5, "lei", 16, weight=600, anchor="middle")

# concentrated: who may sue, then the action chosen by what is wrong
g.line(f"M440 {ADI}H880", BLUE, 3.4, "conc adi")
for y, k in ((ADC, "adc"), (ADO, "ado"), (ADPF, "adpf")):
    g.line(f"M462 {LAW}C500 {LAW} 490 {y} 530 {y}H880", BLUE, 2, f"conc {k}")
g.line(f"M452 {LAW}V{IF-14}Q452 {IF} 466 {IF}H756", BLUE, 2, "conc int")
g.port(756, IF, True, BLUE); note(767, IF + 4, "intervenção", INK)
g.line(f"M452 {IF-14}V{TJ-14}Q452 {TJ} 466 {TJ}H880", BLUE, 2, "conc tj")
g.line(f"M530 {ADI-14}V{ADPF+14}", RED, 3.4, "conc adi adc ado adpf")
g.text(546, ADI - 9, "ADI", 15, "sans", BLUE, weight=700, halo=True)
note(870, TJ - 8, "RE ao STF", SOFT, "end")

# diffuse: the case goes on, the question is split off, decided and sent back
g.line(f"M440 {LAW}V{DIF-14}Q440 {DIF} 454 {DIF}H600", BLUE, 3.4, "dif")
g.line(f"M600 {DIF}Q622 {DIF} 622 476V468Q622 456 636 456H756Q770 456 770 468V476Q770 {DIF} 792 {DIF}H880", BLUE, 3.4, "dif")
g.line(f"M440 {DIF}V{DIF+4}Q440 {DIF+18} 454 {DIF+18}H880", INK, 1.6, "dif")
note(466, DIF - 10, "caso concreto: juiz")
note(696, DIF - 4, "no tribunal", INK, "middle")
g.text(826, DIF - 9, "RE", 13, "sans", BLUE, "middle", 700, halo=True)
note(466, DIF + 40, "direito travado por omissão: mandado de injunção")

# the decision
g.box(880, 150, 170, 390, INK, 2)
g.text(894, 177, "Decisão", 19, weight=600)
for y in (222, 266, 310, 354, 398, 444): g.line(f"M890 {y}H1040", "var(--grid-major)", 1)
for y, t in ((205, "nula, no todo ou parte"), (249, "constitucional"), (293, "mora declarada")):
    g.text(894, y, t, 15, color=INK)
g.line(f"M880 {ADI-2}V{DIF+4}", BLUE, 6, "conc dif")
g.port(880, DIF + 18, True, INK)

# time: back to the law's birth, or only from the decision on
g.line(f"M915 150V{TIME+12}Q915 {TIME} 903 {TIME}H306Q294 {TIME} 294 {TIME+12}V{LAW-24}", RED, 3, "tempo")
g.arrow(294, LAW - 21, "d", RED, 3, "tempo")
g.line(f"M975 150V{TIME+12}Q975 {TIME} 987 {TIME}H1022A8 8 0 0 1 1038 {TIME}H1160", INK, 2.2, "tempo")
g.arrow(1163, TIME, "r", INK, 2.2, "tempo")
note(314, TIME + 21, "ex tunc: apaga até o nascimento", RED, size=14)
note(895, TIME + 22, "modulação, art. 27", INK, "end")
note(1043, TIME + 20, "ex nunc: daqui em diante", INK)

# reaction returns to the yardstick
g.line(f"M1030 150V66", INK, 1.6, "regua", "5 4"); g.arrow(1030, 62, "u", INK, 1.6, "regua")
note(1040, 88, "backlash: reagir")

# reach
g.line("M1050 200H1070", BLUE, 3.4, "conc adi alcance"); g.port(1070, 200, True, BLUE)
g.text(1080, 205, "para todos", 16, weight=600, color=BLUE)
note(1080, 222, "e vincula")
g.line(f"M1050 {DIF}H1070", BLUE, 3.4, "dif alcance"); g.port(1070, DIF, False, BLUE)
g.text(1080, DIF + 2, "entre as", 16, weight=600); g.text(1080, DIF + 20, "partes", 16, weight=600)
g.line(f"M1070 {DIF-5}V232", INK, 1.8, "dif alcance", "5 4"); g.arrow(1070, 228, "u", INK, 1.8, "dif alcance")
for y in (300, 400): g.line(f"M1060 {y}H1080", RED, 3.4, "dif alcance")
for y, t in ((297, "súmula"), (312, "vinculante")): g.text(1088, y, t, 13.5, halo=True)
g.text(1088, 392, "Senado", 13.5, halo=True); g.text(1088, 407, "art. 52, X", 13.5, halo=True)
note(1088, 424, "em debate")

# lessons
g.aula(1, 45, 37, "Constituição", fio="regua", size=18, weight=600)
g.aula(2, 215, 37, "bloco e tratados", fio="regua")
g.aula(10, 430, 37, "mutação: muda o sentido, não o texto", fio="regua")
g.aula(3, 190, 92, "vício formal ou material", fio="regua")
g.aula(4, 600, TIME, "nula desde o começo?", fio="tempo", dy=-9)
g.aula(5, 134, LAW, "preventivo", "t", "antes", 16)
g.aula(6, 388, LAW, "", fio="depois")
g.text(380, LAW + 36, "repressivo", 16, halo=True, anchor="middle")
note(372, LAW + 78, "exceção: Congresso", SOFT, "middle"); note(372, LAW + 94, "susta ato do Executivo", SOFT, "middle")
g.aula(7, 440, LAW, "", fio="dif conc")
g.text(432, LAW - 22, "dois caminhos", 13.5, "serif", INK, "middle", italic=True, halo=True)
g.aula(12, 530, ADI - 30, "quem pode propor", "t", "adi adc ado adpf", 14.5)
g.aula(11, 612, ADI, "cabimento", fio="adi", dy=-9)
g.aula(13, 716, ADI, "cautelar", fio="adi", dy=-9)
g.aula(14, 810, ADI, "eficácia", fio="adi alcance", dy=-9, size=14.5)
g.aula(15, 565, ADC, "ADC: confirmar a lei", fio="adc", dy=-8)
g.aula(16, 565, ADO, "ADO: a norma não veio", fio="ado", dy=-8)
g.aula(17, 565, ADPF, "ADPF: não há outro meio", fio="adpf", dy=-8)
g.aula(18, 565, IF, "interventiva: só o PGR", fio="int", dy=-8)
g.aula(20, 565, TJ, "no TJ: Constituição estadual", fio="tj", dy=-8)
g.aula(21, 696, 456, "reserva de plenário", fio="dif", dy=-10)
g.aula(9, 906, 332, "", fio="adi adc"); g.text(924, 328, "interpretação", 15); g.text(924, 345, "conforme", 15)
g.aula(8, 906, 376, "", fio="adi adpf"); g.text(924, 372, "arrastamento,", 15); g.text(924, 389, "estado de coisas", 15)
g.aula(19, 906, 421, "", fio="alcance"); g.text(924, 417, "o que vincula,", 15); g.text(924, 434, "reclamação", 15)
g.text(894, 468, "no difuso também", 15); note(894, 486, "nula desde o começo", SOFT)

desk = g.svg(1180, 560, "Diagrama do controle de constitucionalidade. A Constituição é a régua que mede a norma. O projeto pode ser barrado antes da publicação. Publicada a lei, há dois caminhos: o concentrado, com as ações diretas, e o difuso, num caso concreto. A decisão pode valer para todos ou só entre as partes, desde o nascimento da lei ou daqui em diante.")

# phone: the same thread runs downwards; ex tunc climbs back on the right
rows = [("h", "A régua: Constituição"), (1, "", "a Constituição como régua"), (2, "", "bloco e tratados"), (3, "", "vício formal ou material"), (10, "", "mutação e backlash"),
        ("h", "Projeto"), (5, "m", "preventivo", "stop"),
        ("h", "Publicação: nasce a lei"), (6, "m", "repressivo"), (7, "m", "difuso ou concentrado"),
        ("h", "Concentrado: ação direta"), (12, "m", "quem pode propor"), (11, "m", "ADI: cabimento"), (13, "m", "ADI: rito e cautelar"), (14, "m", "ADI: julgamento e eficácia"),
        (15, "m", "ADC: confirmar a lei"), (16, "m", "ADO: a norma não veio"), (17, "m", "ADPF: não há outro meio"), (18, "m", "interventiva: só o PGR"), (20, "m", "no TJ: controle estadual"),
        ("h", "Difuso: num caso concreto"), (21, "d", "reserva de plenário"),
        ("h", "Decisão"), (4, "md", "nula desde o começo?"), (9, "md", "interpretação conforme"), (8, "md", "arrastamento e ECI"), (19, "md", "alcance e reclamação"),
        ("h", "")]
y, pos = 0, []
for r in rows: y += 46 if r[0] == "h" else 40; pos.append(y)
at = {r[1] if r[0] == "h" else r[0]: p for p, r in zip(pos, rows)}
end = pos[-1]
proj, pub, fork, dif, dec = at["Projeto"], at["Publicação: nasce a lei"], at[7], at["Difuso: num caso concreto"], at["Decisão"]
g.line(f"M30 {proj}V{dec}", BLUE, 4.5)
g.line(f"M30 {fork}Q62 {fork} 62 {fork+30}V{dec}", BLUE, 3)
s = at[5]
g.line(f"M30 {s}H58M58 {s-9}V{s+9}", RED, 2.6)
g.line(f"M340 {at[4]}H336Q346 {at[4]} 346 {at[4]-10}V{pub+24}Q346 {pub} 322 {pub}H316", RED, 2.6); g.arrow(316, pub, "l", RED, 2.6)
for p, r in zip(pos, rows):
    if r[0] == "h":
        if r[1]:
            g.box(10, p - 14, 300, 28, BLUE if r[1].startswith("Pub") else INK, 1.6, fill="var(--paper-2)" if p == pos[0] else "var(--paper)")
            g.text(22, p + 5.5, r[1], 16, weight=600)
        continue
    n, k, t = r[:3]
    x = {"d": 62, "md": 30}.get(k, 30)
    if n == 4: g.line(f"M{134+len(t)*7.7+6:.0f} {p}H340", RED, 2.6)
    g.aula(n, x, p, "", hit=(6, p - 20, 312, 40))
    g.out[-1] = g.out[-1].replace("</a>", f'<text class="lb halo" x="92" y="{p+5}" style="font-family:var(--serif);font-size:16px">{t}</text></a>')
g.text(338, pub + 40, "ex tunc", 12.5, "serif", RED, "end", italic=True, halo=True)
g.line(f"M30 {dec+14}", INK, 1)
g.text(22, end - 8, "concentrado: para todos", 15, color=BLUE, weight=600)
g.text(22, end + 14, "difuso: entre as partes; Senado ou súmula ampliam", 14.5)
note(22, end + 38, "vermelho: barra o projeto ou volta ao nascimento")
phone = g.svg(360, end + 48, "O mesmo diagrama de cima para baixo: a régua, o projeto, a publicação, os caminhos concentrado e difuso e a decisão, que pode voltar até o nascimento da lei.")
g.save(desk, phone, "Siga a norma do projeto à lei, escolha um dos dois caminhos até a decisão e veja para onde ela volta: até o nascimento da lei, ou só daqui em diante.", "Prova única · aulas 01 a 21")
