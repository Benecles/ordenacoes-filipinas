"""Processo Civil I front: the claim's threads from petição to sentença. Run: python3 -m tools.fronts.drawings.processo_front"""
from tools.fronts.drawings.diagrama import Diagram, KEY

INK, BLUE, RED, SOFT = "var(--ink)", "var(--dif)", "var(--conc)", "var(--ink-2)"
g = Diagram("processo-civil-i", p2_from=15)
PED, REC, CAU, PRO, PAR = 200, 224, 266, 330, 402

# phases
for a, b, t in ((20, 640, "postular"), (646, 694, ""), (700, 1010, "instruir"), (1040, 1165, "decidir")):
    if t: g.bracket(a, b, 20, t)
    else: g.line(f"M{a} 26V20H{b}V26", SOFT, 1.2)
g.text(670, 14, "organizar", 12.5, "mono", SOFT, "middle", halo=True)

# early endings: two lanes into the sentença
g.line("M75 146V72Q75 60 87 60H1040", RED, 2, "sem"); g.arrow(1040, 60, "r", RED, 2, "sem")
g.line("M175 146V112Q175 100 187 100H1040", BLUE, 2, "cedo"); g.arrow(1040, 100, "r", BLUE, 2, "cedo")
g.line("M440 146V106A6 6 0 0 1 440 94V72Q440 60 452 60", RED, 2, "sem")
g.line(f"M572 {PED}Q590 {PED} 590 182V112Q590 100 602 100", BLUE, 2, "cedo")
g.text(245, 52, "termina sem resolver o pedido · art. 485", 13, "serif", RED, italic=True, halo=True)
g.text(245, 92, "resolve o pedido antes das provas", 13, "serif", BLUE, italic=True, halo=True)
g.text(83, 128, "indeferida", 13, "serif", RED, italic=True, halo=True)

# threads
for y, col, w, k in ((PED, BLUE, 3, "pedido"), (CAU, INK, 2.4, "causa")):
    g.line(g.wave(200, 300, y, 4.5, 25), col, w, k); g.line(g.wave(300, 385, y, 2.4, 28), col, w, k)
    g.line(g.wave(560, 650, y, 2.4, 30), col, w, k)
g.line(f"M650 {PED}H1040", BLUE, 3, "pedido")
g.line(f"M560 {REC}H1040", BLUE, 1.8, "pedido reconv")
g.line(f"M650 {CAU}H925", INK, 2.4, "causa prova")
g.line(f"M200 {PRO}H385M560 {PRO}H940V{CAU+23}", INK, 1.8, "prova")
for o in (-4, 4):
    g.line(f"M200 {PAR+o}H385M560 {PAR+o}H960Q972 {PAR+o} 978 {PAR}", INK, 1.8, "partes")
g.line(f"M978 {PAR}H1040", INK, 3, "partes")

# third parties join the parties' thread from below
g.line(f"M232 468H262Q292 468 312 {PAR+4}", INK, 1.6, "partes", "5 4"); g.arrow(312, PAR + 7, "u", INK, 1.6, "partes")
g.line(f"M410 440V492", INK, 1.6, "partes", "5 4")
g.line(f"M556 466H596Q632 466 634 {PAR+4}M566 494H586Q600 494 600 480V466", INK, 1.6, "partes", "5 4"); g.arrow(634, PAR + 7, "u", INK, 1.6, "partes")

# proof: facts in dispute meet the evidence; doubt falls to the ônus
g.line(f"M963 {CAU}H1040", INK, 2.4, "causa prova")
g.line(f"M951 {CAU+12}Q962 304 990 304H1040", RED, 2, "prova onus", "5 4"); g.arrow(1040, 304, "r", RED, 2, "prova onus")
g.line(f"M885 354V{PRO}", INK, 1.6, "prova", "5 4")
g.raw(f'<path class="fio f-prova f-causa" d="M940 {CAU-23}L963 {CAU}L940 {CAU+23}L917 {CAU}Z" fill="var(--paper)" stroke="{INK}" stroke-width="1.8"/>')
g.text(972, CAU - 8, "provado", 12.5, "serif", INK, italic=True, halo=True)

# gates
for x in (300, 650): g.line(f"M{x} 186V416", RED, 3)
for x, t in ((250, "muda sozinha"), (342, "só se a ré aceita")): g.text(x, 370, t, 11.5, "serif", RED, "middle", italic=True, halo=True)
g.text(657, 370, "estabiliza", 11.5, "serif", RED, italic=True, halo=True)

# documents
g.box(20, 146, 180, 294, BLUE, 2); g.box(385, 146, 175, 294); g.box(1040, 40, 128, 400)
for y in (PED + 32, 298, 366): g.line(f"M30 {y}H190", "var(--grid-major)", 1)
for y in (CAU - 21, 298, 366): g.line(f"M395 {y}H550", "var(--grid-major)", 1)
rows = [(PED, "pedido", "a máquina e o aluguel"), (CAU, "causa de pedir", "a máquina retida"), (PRO, "provas", "recibos, mensagens")]
for y, t, s in rows[1:]: g.text(34, y + 1, t, 16); g.text(34, y + 17, s, 12.5, color=SOFT, italic=True)
g.text(63, PED + 20, "a máquina e o aluguel", 12.5, color=SOFT, italic=True)
g.text(63, PAR + 21, "Cecília", 12.5, color=SOFT, italic=True)
for y, t, s in ((CAU, "fatos", "ela autorizou a peça"), (PRO, "provas", "caderno, telefone"), (PAR, "partes", "Oficina Horizonte")):
    g.text(402, y + 1, t, 16); g.text(402, y + 17, s, 12.5, color=SOFT, italic=True)
g.text(402, PED + 4, "nega o pedido", 16)
for y, t, s, c in ((60, "sem mérito", "", RED), (100, "com mérito", "", BLUE), (PED, "dispositivo", "responde a cada pedido", BLUE), (CAU, "fundamentos", "", INK), (304, "regra do ônus", "", RED)):
    g.text(1052, y + 5, t, 15.5, color=c)
g.text(1052, 162, "Sentença", 18, weight=600); g.text(1052, REC + 4, "cada pedido", 12.5, color=SOFT, italic=True)
g.text(1052, PAR + 5, "autora e ré", 15.5)
for y, c in ((PED, BLUE), (CAU, INK), (PRO, INK), (PAR, INK)): g.port(200, y, True, c); g.port(385, y, False, c); g.port(560, y, False, c)
g.port(560, REC, True, BLUE)
for y, c in ((PED, BLUE), (REC, BLUE), (CAU, INK), (PAR, INK)): g.port(1040, y, True, c)

# the record underneath: acts, terms, nullity
g.box(20, 540, 1148, 24, fill="var(--paper-2)", sw=1.4)
g.line("".join(f"M{x} 541V563" for x in range(24, 1168, 6)), "var(--grid-major)", 1)
for x, t in ((20, "PETIÇÃO"), (300, "CITAÇÃO"), (385, "CONTESTAÇÃO"), (650, "SANEAMENTO"), (765, "PROVAS"), (1040, "SENTENÇA")):
    w = len(t) * 7.6 + 20
    g.line(f"M{x} 564V519H{x+w:.0f}L{x+w-7:.0f} 528L{x+w:.0f} 537H{x}", INK, 1.3); g.text(x + 7, 532.5, t, 12, "mono", INK)
g.line("M300 570V576H385V570", INK, 1.4)
g.line("M770 568Q770 596 735 596H697Q662 596 662 572", RED, 2, "nul", "5 4"); g.arrow(662, 570, "u", RED, 2, "nul")

# lessons
g.aula(1, 45, 168, "Petição inicial", size=18, weight=600)
g.aula(2, 45, PED, "pedido", fio="pedido causa sem", size=16)
g.aula(3, 175, 124, "liminar", fio="cedo")
g.aula(4, 45, PAR, "partes", fio="partes", size=16)
g.aula(5, 978, PAR, "uma sorte só?", "b", "partes", size=14)
g.aula(6, 220, 468, "assistência", "b", "partes")
g.aula(7, 410, 466, "denunciação da lide", fio="partes")
g.aula(8, 410, 494, "chamamento, amicus", fio="partes")
g.aula(9, 45, 590, "atos e cooperação")
g.aula(10, 300, 172, "citação", fio="partes")
g.aula(11, 342, 590, "prazos e preclusão")
g.aula(12, 410, 168, "Contestação", size=18, weight=600)
g.aula(13, 410, REC, "reconvenção", fio="reconv", size=16)
g.aula(14, 790, 594, "nulidade: o ato se refaz", fio="nul")
g.aula(15, 440, 124, "preliminar", fio="sem")
g.aula(16, 590, 140, "julgar já", fio="cedo")
g.aula(17, 650, 172, "saneamento", fio="pedido causa")
g.aula(18, 748, 366, "o que é provar", fio="prova")
g.aula(19, 692, CAU, "fato controvertido", fio="causa", dy=-9)
g.aula(20, 940, CAU, "", fio="prova causa")
g.text(918, CAU - 12, "basta?", 14, "serif", INK, "end", halo=True)
g.aula(21, 988, 304, "na dúvida", "b", fio="onus", size=14)
g.aula(22, 885, 366, "máximas e poderes", fio="prova")
g.aula(23, 716, PRO, "documentos", fio="prova", dy=-8)
g.aula(24, 836, PRO, "audiência", fio="prova", dy=-8)
desk = g.svg(1180, 616, "Diagrama do processo. Da petição inicial saem quatro linhas: pedido, causa de pedir, provas e partes. Elas passam pela contestação e pelo saneamento e chegam à sentença. Duas rotas saem antes: a que termina sem resolver o pedido e a que o resolve sem provas. Os números são as 24 aulas.")

# phone: the same threads run downwards; early endings leave to the right
X = {"pedido": 24, "causa": 52, "prova": 80, "partes": 108}; COL = {"pedido": BLUE}
rows = [("h", "Petição inicial"), (1, "pedido", "petição inicial"), (2, "causa", "pedidos e causas", "s"), (3, "pedido", "improcedência liminar", "c"),
        ("h", "Quem entra"), (4, "partes", "partes e litisconsórcio"), (5, "partes", "uma sorte só?"), (6, "partes", "assistência"), (7, "partes", "denunciação da lide"), (8, "partes", "chamamento, amicus"),
        ("h", "Citação"), (9, "partes", "atos e cooperação"), (10, "partes", "citação e intimação"), (11, "partes", "prazos e preclusão"),
        ("h", "Contestação"), (12, "causa", "contestação"), (13, "pedido", "revelia e reconvenção"), (14, "partes", "nulidades"), (15, "pedido", "sem mérito", "s"), (16, "pedido", "julgar já", "c"),
        ("h", "Saneamento"), (17, "causa", "saneamento"),
        ("h", "Provas"), (18, "prova", "o que é provar"), (19, "causa", "fato controvertido"), (20, "prova", "quanto basta?"), (21, "prova", "ônus: na dúvida"), (22, "prova", "máximas e poderes"), (23, "prova", "documentos"), (24, "prova", "audiência e perícia"),
        ("h", "Sentença")]
y, pos = 0, []
for r in rows: y += 46 if r[0] == "h" else 40; pos.append(y)
end = pos[-1]
s_ys = [p for p, r in zip(pos, rows) if len(r) > 3 and r[3] == "s"]; c_ys = [p for p, r in zip(pos, rows) if len(r) > 3 and r[3] == "c"]
san = pos[[r[1] for r in rows].index("Saneamento")]
for k, x in X.items():
    c = COL.get(k, INK)
    if k in ("pedido", "causa"):
        n = round((san - 46) / 28); p = (san - 46) / n / 2
        g.line(f"M{x} 46" + "".join(f"q{7 if i % 2 else -7} {p/2:.2f} 0 {p:.2f}" for i in range(2 * n)) + f"V{end}", c, 2.6)
    else: g.line(f"M{x} 46V{end}", c, 1.8)
for ys, x, c in ((s_ys, 346, RED), (c_ys, 328, BLUE)):
    g.line(f"M{x} {ys[0]+10}V{end-14}", c, 2); g.arrow(x, end - 13, "d", c, 2)
for p, r in zip(pos, rows):
    if r[0] == "h":
        g.box(10, p - 14, 342 if r[1] == "Sentença" else 300, 28, BLUE if p == pos[0] else INK, 1.6); g.text(22, p + 5.5, r[1], 16, weight=600)
        if r[1] == "Saneamento": g.text(302, p + 5, "nada mais muda", 12.5, "serif", RED, "end", italic=True)
        if p == pos[0]: g.text(302, p + 5, "pedido · causa · provas · partes", 11.5, "serif", SOFT, "end", italic=True)
        continue
    n, k, t = r[:3]
    if len(r) > 3:
        x, c = (346, RED) if r[3] == "s" else (328, BLUE)
        g.line(f"M{134+len(t)*7.7+8:.0f} {p}H{x-10}Q{x} {p} {x} {p+10}", c, 1.6)
    g.aula(n, X[k], p, "", hit=(6, p - 20, 312, 40))
    g.out[-1] = g.out[-1].replace("</a>", f'<text class="lb halo" x="134" y="{p+5}" style="font-family:var(--serif);font-size:16px">{t}</text></a>')
phone = g.svg(360, end + 44, "O mesmo diagrama de cima para baixo: quatro linhas descem da petição à sentença e duas rotas terminam antes.")
phone = phone.replace("</svg>", f'<text x="346" y="{end+34}" text-anchor="end" style="font-family:var(--serif);font-size:12.5px;font-style:italic;fill:{SOFT}">vermelho: sem mérito · azul: julgado antes das provas</text></svg>')
g.save(desk, phone, "Cada linha é uma parte da causa de Cecília contra a oficina. Siga uma delas da petição até a sentença, ou veja por onde o processo pode acabar antes.", KEY("P1 · aulas 01 a 14", "P2 · aulas 15 a 24"))
