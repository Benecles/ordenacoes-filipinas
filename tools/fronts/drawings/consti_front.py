"""Direito Constitucional I front: how the Constitution is made and changed (left), and what it guarantees (right),
ending in the test every restriction of a right goes through. Run: python3 -m tools.fronts.drawings.consti_front"""
import re

from tools.fronts.drawings.diagrama import Diagram, KEY

INK, BLUE, RED, SOFT, PAPER = "var(--ink)", "var(--dif)", "var(--conc)", "var(--ink-2)", "var(--paper)"


class Consti(Diagram):
    """37 pages, 26 aulas: a stop shows the class number its page uses; a case page is a small stop beside it."""

    def stop(self, n, x, y, label="", side="r", fio="", **kw):
        l = self.lessons[n - 1]
        num = l["label"].split()[-1]
        sat = bool(l.get("complementary"))
        self.aula(n, x, y, label, side, fio, **kw)
        s = self.out[-1]
        code = num + ("c" if sat else "")
        s = s.replace(f'data-n="{n:02d}"', f'data-n="{code}"').replace(f"Aula {n:02d}:", f"Aula {num}{', página complementar' if sat else ''}:")
        s = re.sub(r'(<text class="sn"[^>]*>)\d+(</text>)', lambda m: m[1] + ("c" if sat else num) + m[2], s)
        if sat:
            s = s.replace('r="12"', 'r="8.5"').replace(f'y="{y+4.2}"', f'y="{y+3.6}"').replace("font-size:11.5px", "font-size:11px")
        self.out[-1] = s

    def sat(self, n, x, y, to, fio="", rt=12):
        """A case page tied to its aula, which sits at `to`."""
        d = 1 if x > to else -1
        self.line(f"M{to + rt * d} {y}H{x - 8.5 * d}", INK, 1.4, fio)
        self.stop(n, x, y, fio=fio, hit=(x - 10, y - 16, 20, 32))


g = Consti("direito-constitucional-i", p2_from=7)
W, H = 1180, 610
it = lambda x, y, s, c=SOFT, a="start", size=13, fio="": g.text(x, y, s, size, "serif", c, a, italic=True, halo=True)


def cut(x, y, fio=""):
    g.line(f"M{x} {y-7}V{y+7}", RED, 3, fio)


# ---- history: each charter is cut off by the next; the last one is replaced by 1988
for i, yr in enumerate(("1824", "1891", "1934", "1937", "1946", "1967")):
    x = 46 + 43 * i
    g.line(f"M{x} 60H{x+32}", INK, 2.2, "hist"); g.port(x, 60, True, INK, 3.5); cut(x + 32, 60, "hist")
    g.text(x + 16, 45, yr, 12.5, "mono", SOFT, "middle")
it(46, 24, "cada carta revoga a anterior", RED)
g.line("M300 60H318Q330 60 330 72V150", BLUE, 3, "hist"); g.arrow(330, 150, "d", BLUE, 3, "hist")
g.text(340, 108, "1988", 14, "mono", BLUE, weight=600)
g.line("M46 70V76H121V70", INK, 1.2, "hist"); g.line("M132 70V76H293V70", INK, 1.2, "hist")

# ---- the box's left side: constituent power, reform, reception, treaties
g.line("M16 190H270", INK, 3, "pc"); g.arrow(270, 190, "r", INK, 3, "pc")

g.line("M270 242H44Q28 242 28 258V298Q28 314 44 314H270", BLUE, 2.2, "ref"); g.arrow(270, 314, "r", BLUE, 2.2, "ref")
g.line("M222 290V338", RED, 3.5, "ref")
g.line("M180 314Q196 314 198 332V346", RED, 2, "ref"); g.line("M192 341L204 353M204 341L192 353", RED, 2.2, "ref")
it(150, 236, "emenda", BLUE, "middle")
it(184, 351, "abolir não passa", RED, "end")
it(264, 364, "art. 60, § 4º", RED, "end", size=12.5)

g.line("M16 402H270", INK, 1.8, "rec"); g.arrow(270, 402, "r", INK, 1.8, "rec")
g.line("M176 402Q196 402 198 420V426", RED, 2, "rec"); g.line("M192 421L204 433M204 421L192 433", RED, 2.2, "rec")
it(16, 395, "lei anterior"); it(232, 395, "recebida", INK, "middle"); it(166, 431, "não recebida", RED, "end")

g.line("M16 484H232Q250 484 250 468V466Q250 450 266 450H270", INK, 1.8, "trat"); g.arrow(270, 450, "r", INK, 1.8, "trat")
g.line("M178 484Q196 484 196 500V520", INK, 1.6, "trat", "5 4"); g.arrow(196, 522, "d", INK, 1.6, "trat")
it(16, 505, "vem de fora"); it(140, 468, "§ 3º: como emenda", INK, size=12.5)
it(196, 539, "sem § 3º, de direitos", INK, "middle", 12.5); it(196, 554, "humanos: supralegal", INK, "middle", 12.5)

# ---- below: ordinary law, under the Constitution and checked against it
g.line("M330 562V470", INK, 2, "sup"); g.arrow(330, 470, "u", INK, 2, "sup")
g.line("M304 532H356", RED, 3.5, "sup")
g.line("M330 548H356", RED, 2, "sup"); g.arrow(362, 548, "r", RED, 2, "sup")
it(369, 552, "contrária: cai", RED)
g.box(280, 562, 100, 30); g.text(330, 582, "leis", 16, anchor="middle")

# ---- norms leave the box: efficacy, rules and principles
g.line("M390 250H494", BLUE, 3, "norm")
g.line("M494 250C524 250 522 222 560 222", BLUE, 2.2, "norm"); g.line("M494 250C524 250 522 282 560 282", BLUE, 2.2, "norm")
it(550, 212, "regras", BLUE, "end", 14); it(554, 304, "princípios", BLUE, "end", 14)

# ---- the two documents
g.box(270, 150, 120, 320, BLUE, 2.2)
g.text(330, 176, "Constituição", 17, anchor="middle", weight=600); g.text(330, 196, "de 1988", 17, anchor="middle", weight=600)
for y, c, s in ((190, INK, False), (242, BLUE, True), (314, BLUE, False), (402, INK, False), (450, INK, False)):
    g.port(270, y, s, c)
g.port(390, 250, True, BLUE); g.port(330, 470, False, INK); g.port(330, 150, False, BLUE)

g.box(560, 36, 262, 562)
g.text(576, 62, "Direitos fundamentais", 18, weight=600)
g.line("M570 166H812", "var(--grid-major)", 1.4)
for y in (222, 282): g.port(560, y, False, BLUE)

ROWS = 202
rights = [(24, "crença e consciência", ()), (25, "expressão", (26, 27)), (28, "informação", (29,)), (30, "propriedade", ()),
          (31, "liberdade sexual", (32,)), (33, "direitos sociais", (34,)), (35, "moradia", ()), (36, "ambiente", ()), (37, "povos indígenas", ())]
for i in range(9):
    y = ROWS + 44 * i
    k = f"r{i} teste"
    g.line(f"M822 {y}H836Q848 {y} 848 {y-12}V92Q848 80 860 80H900", BLUE, 1.8, k)
    g.port(822, y, True, BLUE)

# ---- the test: one thread, down
g.line("M900 80V540", BLUE, 4.5, "teste")
g.line("M1152 238V546", RED, 2, "teste"); g.arrow(1152, 548, "d", RED, 2, "teste")
g.port(900, 80, True, BLUE, 6)
g.text(918, 78, "âmbito de proteção", 17, weight=600, halo=True); it(918, 96, "o que o direito protege")
it(918, 172, "o Estado restringe")
g.text(918, 212, "justificação", 17, weight=600, halo=True)
for y, s, w in ((244, "fundamento", 86), (338, "meio e fim lícitos", 112), (378, "adequação", 68), (418, "necessidade", 78),
                (458, "sentido estrito", 92), (500, "núcleo essencial", 108)):
    g.line(f"M886 {y}H914", RED, 3.5, "teste")
    g.text(924, y + 5, s, 15.5, halo=True)
    g.line(f"M{924 + w + 10} {y}H1140Q1152 {y} 1152 {y+12}", RED, 1.3, "teste")
it(924, 262, "a Constituição permite?")
g.port(900, 540, True, BLUE, 6)
g.text(900, 570, "restrição válida", 16, color=BLUE, anchor="middle", weight=600)
g.text(1166, 570, "violação", 17, color=RED, anchor="end", weight=600)

# ---- lessons (n = position in the course list)
g.stop(1, 296, 226, "origens", "r", "hist", size=16)
g.stop(3, 52, 94, "Império", "r", "hist", size=14)
g.stop(4, 172, 94, "1930 a 1988", "r", "hist", size=14)
g.stop(2, 296, 262, "tipos", "r", "hist", size=16)

g.stop(7, 92, 190, "", fio="pc")
it(112, 180, "poder constituinte", INK, size=15.5)

g.stop(8, 222, 278, "", fio="ref")
g.sat(9, 198, 278, 222, "ref"); g.sat(10, 179, 278, 198, "ref", 8.5)
it(165, 283, "limites", INK, "end", 15.5)

g.stop(15, 126, 402, "recepção", "t", "rec")
g.stop(16, 100, 484, "tratados", "t", "trat")

g.stop(5, 330, 506, "", fio="sup")
it(349, 511, "guarda", INK, size=15.5)
g.sat(6, 306, 506, 330, "sup")

g.stop(11, 440, 250, "eficácia", "t", "norm")
g.sat(12, 415, 250, 440, "norm")
g.stop(13, 494, 250, "", fio="norm")

g.stop(17, 584, 100, "humanos", "r", "norm")
g.stop(18, 704, 100, "catálogo", "r", "norm trat")
g.stop(19, 584, 140, "titulares", "r", "norm")
g.stop(20, 704, 140, "destinatários", "r", "norm")
g.sat(21, 704 - 24, 140, 704, "norm")

for i, (n, label, cases) in enumerate(rights):
    y, k = ROWS + 44 * i, f"r{i} teste"
    g.stop(n, 584, y, "", fio=k, hit=(570, y - 20, 24, 40))
    for j, c in enumerate(cases):
        g.sat(c, 608 + 19 * j, y, 589 + 19 * j if j else 584, k, 8.5 if j else 12)
    g.text(656, y + 5, label, 16)
    g.line(f"M{672 + int(len(label) * 7.6)} {y}H822", BLUE, 1.6, k)

g.stop(22, 900, 150, "intervenção", "r", "teste", size=17, weight=600)
g.sat(23, 876, 150, 900, "teste")
g.stop(14, 900, 298, "proporcionalidade", "r", "teste", size=16)
desk = g.svg(W, H, "Diagrama de Direito Constitucional I. À esquerda, como a Constituição de 1988 se faz e muda: as cartas anteriores, o poder constituinte, a emenda com os limites do art. 60, § 4º, a recepção de leis, os tratados e a supremacia sobre as leis. À direita, as normas viram direitos fundamentais, e cada restrição a um direito passa por âmbito de proteção, intervenção e justificação. Os números são as aulas; as bolinhas menores, páginas complementares.")

# ---- phone: the same parts from top to bottom; every page is a row
ROW_T = {1: "origens", 3: "Império e 1ª República", 4: "de 1930 a 1988", 2: "tipos de Constituição", 7: "poder constituinte",
         8: "reforma e limites", 9: "caso: ADIs 2.096 e 5.316", 10: "caso: precatórios", 15: "recepção", 16: "tratados",
         5: "supremacia e guarda", 6: "caso: ADI 3.345", 11: "eficácia", 12: "caso: aposentadoria aos 75", 13: "regras e princípios",
         17: "humanos e fundamentais", 18: "catálogo aberto", 19: "funções e titulares", 20: "aplicação imediata",
         21: "caso: ADPF 132", 24: "crença e consciência", 25: "expressão", 26: "ódio e sátira eleitoral", 27: "caso: ADPF 130",
         28: "informação", 29: "caso: imprensa livre", 30: "propriedade", 31: "liberdade sexual", 32: "casos: ADPF 132 e adoção",
         33: "direitos sociais", 34: "retrocesso e teto", 35: "moradia", 36: "ambiente", 37: "povos indígenas",
         22: "restrições: o teste", 23: "caso: licença à adotante", 14: "proporcionalidade"}
# (header, thread colour, rows); a str row is a step of the test with no page of its own
parts = [("Cartas anteriores", INK, [1, 3, 4]),
         ("Constituição de 1988", BLUE, [2, 7, 8, 9, 10, 15, 16, 5, 6]),
         ("Normas", BLUE, [11, 12, 13]),
         ("Direitos fundamentais", BLUE, [17, 18, 19, 20, 21]),
         ("Cada direito", BLUE, [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]),
         ("O teste de toda restrição", BLUE, ["âmbito de proteção", 22, 23, "fundamento", 14, "meio e fim lícitos",
                                             "adequação", "necessidade", "sentido estrito", "núcleo essencial"])]


def behind(a, b, color, w):
    """a thread drawn under the stops already placed"""
    g.out.insert(0, f'<path d="M30 {a}V{b}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')


y, tops, prev, gates = 22, [], None, []
for head, col, rows in parts:
    w = 4.5 if head.startswith("O teste") else 2.6
    if prev is not None:
        if head == "Constituição de 1988":
            behind(end_prev, y - 24, INK, 2.6); cut(30, y - 22)
        else:
            behind(end_prev, y - 6, col, w)
        y += 8
    g.box(10, y - 14, 300 if head != "Constituição de 1988" else 326, 30, BLUE if col == BLUE else INK, 1.8)
    g.text(22, y + 6, head, 16.5, weight=600)
    y += 16
    start, last = y, y
    for r in rows:
        y += 27 if isinstance(r, str) else 40
        if isinstance(r, str):
            if r == "âmbito de proteção":
                g.port(30, y, True, BLUE, 6); g.text(82, y + 5, r, 16, weight=600)
            else:
                g.line(f"M19 {y}H41", RED, 3.5); g.text(82, y + 5, r, 15.5, color=INK, halo=True)
                gates.append((y, 82 + len(r) * 7.8 + 16))
        else:
            sat = bool(g.lessons[r - 1].get("complementary"))
            if head == "Cada direito" and not sat:
                g.line(f"M43 {y}H{58}", BLUE, 1.8)
            if sat:
                g.stop(r, 58, y, fio="", hit=(10, y - 19, 310, 38))
                g.line(f"M30 {y-18}Q30 {y} 49 {y}", INK, 1.3)
            else:
                g.stop(r, 30, y, hit=(10, y - 19, 310, 38))
            g.out_t = f'<text class="lb halo" x="82" y="{y+5}" style="font-family:var(--serif);font-size:{15 if sat else 16}px{";fill:var(--ink-2)" if sat else ""}">{ROW_T[r]}</text></a>'
            i = -2 if sat else -1
            g.out[i] = g.out[i].replace("</a>", g.out_t)
        last = y
    # the thread of this part, behind its stops
    g.out.insert(0, f'<path d="M30 {start-14}V{last}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    y += 46
    prev, end_prev = head, last
end = last + 42
g.line(f"M30 {last}V{end-12}", BLUE, 4.5); g.port(30, end - 10, True, BLUE, 6)
g.text(44, end - 5, "restrição válida", 16, color=BLUE, weight=600)
for gy, x in gates:
    g.line(f"M{x:.0f} {gy}H336Q346 {gy} 346 {gy+10}", RED, 1.4)
g.line(f"M346 {gates[0][0]+10}V{end-18}", RED, 2); g.arrow(346, end - 16, "d", RED, 2)
g.text(352, end + 8, "violação", 16, color=RED, anchor="end", weight=600)
phone = g.svg(360, end + 20, "O mesmo diagrama de cima para baixo: as cartas anteriores, a Constituição de 1988, as normas, os direitos e o teste que toda restrição atravessa.")

g.save(desk, phone, "À esquerda, como a Constituição se faz e muda. À direita, o que ela garante: cada direito desce pelo mesmo teste até sair válido ou violado. Bolinha pequena é página complementar.",
       KEY("P1 · aulas 01 a 04", "depois da P1"))
