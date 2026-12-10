"""O foro colonial como mapa (Flores e Sliwka, pp. 545-546). Três estados, um mapa Natural Earth.
1 os recursos das comarcas convergem nas Relações da Bahia e do Rio de Janeiro e, dali, atravessam o Atlântico até a
Casa da Suplicação portuguesa; 2 o programa de 1769 chega com alcance imediato limitado, diante de um corpo de juristas
desigual; 3 normas régias, instâncias recursais e ordens locais coexistem sem hierarquia única.
Só se fixam no mapa lugares nomeados na aula (Bahia, Rio de Janeiro, Portugal); as comarcas e o programa entram pela
borda do quadro. Elementos novos de um estado levam as classes mj05-draw / mj05-in (a página as anima)."""
from . import svg as S
from .mj12_mapa import BAH, RIO, Map, T, arc, pin

DESK = dict(W=540, H=440, mapH=440, lonk=[(-80, 0), (-34, 232), (-9, 436), (6, 520)], latk=[(46, 0), (-36, 440)],
            fs=14, fs2=13, box=(344, 292, 188, 140), note_ph=False)
PHONE = dict(W=343, H=500, mapH=350, lonk=[(-80, 0), (-34, 150), (-9, 290), (6, 337)], latk=[(46, 0), (-36, 350)],
             fs=13, fs2=12, box=(8, 366, 327, 126), note_ph=True)

ARIA = {
    1: "Mapa: recursos das comarcas convergem nas Relações da Bahia e do Rio de Janeiro; dali seguem, atravessando o Atlântico, até a Casa da Suplicação portuguesa",
    2: "Mapa: o programa de 1769 chega da Coroa ao Brasil com alcance imediato limitado; o corpo de juristas é desigual",
    3: "Mapa: normas régias, instâncias recursais e ordens locais convivem sem hierarquia única",
}
TITLE = {1: "1 · O CAMINHO DO RECURSO", 2: "2 · O ALCANCE DO PROGRAMA", 3: "3 · SEM HIERARQUIA ÚNICA"}


def _box(x, y, w, h, title, rows, fs, fs2, tone, ph):
    o = [S.rect(x, y, w, h, fill=S.PAPER, stroke=tone, stroke_width=1.4)]
    o.append(S.text(x + 10, y + 20, title, size=fs2, family=S.MONO, fill=tone, letter_spacing="0.05em"))
    for i, (a, b) in enumerate(rows):
        yy = y + 42 + i * (fs + 9 if not ph else fs + 8)
        o.append(S.text(x + 10, yy, a, size=fs, family=S.SANS, fill=S.INK, weight="600"))
        if b:
            o.append(S.text(x + 10 + 8 + len(a) * fs * .56, yy, b, size=fs2, family=S.SERIF, font_style="italic", fill=S.INK2))
    return "".join(o)


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, mh = V["W"], V["H"], V["fs"], V["fs2"], V["mapH"]
    M = Map(W, mh, V["lonk"], V["latk"], 1)
    o = [S.rect(0, 0, W, H, fill=S.PAPER)]
    o.append("<desc>Comarcas. Relação da Bahia. Relação do Rio. Casa da Suplicação. Atlântico.</desc>")
    land = M.land(tol=.7, amin=10)
    g = [S.rect(0, 0, W, mh, fill=S.PAPER),
         S.path(land, fill="none", stroke=S.GRID, stroke_width=6, stroke_linejoin="round", opacity=.7),
         S.path(land, fill=S.PAPER2, stroke=S.INK2, stroke_width=.6, stroke_linejoin="round"),
         S.path(M.land(only=("BRA",), tol=.4, amin=4), fill="none", stroke=S.INK2, stroke_width=1.1, stroke_linejoin="round")]
    if state == 1 or state == 2:
        g.append(S.path(M.land(only=("PRT",), tol=.2, amin=30), fill="var(--dif-wash)", stroke=S.DIF, stroke_width=1))
    o.append(f'<svg x="0" y="0" width="{W}" height="{mh}" viewBox="0 0 {W} {mh}">' + "".join(g) + "</svg>")
    o.append(T(12, 22, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    atl = M.xy(-30, 28) if not ph else M.xy(-30, 24)
    if state in (1, 2) and not ph:
        atl = M.xy(-47, 12)
    o.append(T(atl[0], atl[1], "Atlântico", size=fs2 + 1, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.2em"))
    bah, rio = M.xy(*BAH), M.xy(*RIO)
    prt = M.xy(-12.2, 38.6)
    ghost = state > 1
    op = .35 if ghost else None
    # recursos: comarcas enter from the left frame edge, converge on the two Relações
    c1, c2 = (3, bah[1] - 16), (3, rio[1] + 2)
    cl = (lambda n: f"mj05-draw mj05-d{n}") if state == 1 else (lambda n: "")
    hc = (lambda n: f"mj05-in mj05-d{n}") if state == 1 else (lambda n: "")
    o += arc(c1, bah, -.06, S.INK, 1.8, heads=(0, 1), trim=(0, 7), cls=cl(0), hcls=hc(2), opacity=op)
    o += arc(c2, rio, -.05, S.INK, 1.8, heads=(0, 1), trim=(0, 7), cls=cl(0), hcls=hc(2), opacity=op)
    o.append(T(10, c1[1] - 12, "Comarcas", size=fs, weight="600"))
    # recursos: Relações -> Casa da Suplicação (dashed, across the Atlantic)
    o += arc(bah, prt, -.1, S.CONC, 2.2, dash="6 5", heads=(0, 1), trim=(7, 4), cls=cl(2) if False else "", hcls=hc(3), opacity=op)
    o += arc(rio, prt, -.14, S.CONC, 2.2, dash="6 5", heads=(0, 1), trim=(7, 4), hcls=hc(3), opacity=op)
    for p in (bah, rio):
        o.append(pin(*p, S.INK, r=4.8))
    dim = S.MUTED if ghost else S.INK
    o.append(T(bah[0] + 11, bah[1] + 2, "Relação da Bahia", size=fs, weight="600", fill=dim))
    o.append(T(rio[0] + 11, rio[1] + 10, "Relação do Rio", size=fs, weight="600", fill=dim))
    o.append(T(prt[0] - 14, prt[1] - 12 + (46 if ph else 0), "Casa da Suplicação", size=fs, weight="600", anchor="end", fill=dim))
    bx, by, bw, bh = V["box"]
    if state == 2 and not ph:
        bx, by, bw, bh = 12, 36, 264, 132
    if state == 1 and not ph:
        bx, by, bw, bh = 12, 36, 250, 112
    if state == 2:
        # the 1769 programme enters from the frame edge (Portugal) and stops short on the Brazilian side
        a, b = M.xy(-12.2, 33.5), (M.xy(-37.6, -10.6) if not ph else M.xy(-35.6, -6.5))   # phone: lands on the NE coast, as in the hero
        o += arc(a, b, .14, S.DIF, 2.6, heads=(0, 1), trim=(2, 2), cls="mj05-draw mj05-d1", hcls="mj05-in mj05-d3", hs=7)
        o.append(S.path(f"M{b[0]-9:.1f} {b[1]+5:.1f}L{b[0]+9:.1f} {b[1]-3:.1f}", fill="none", stroke=S.DIF, stroke_width=2.4,
                        stroke_linecap="round", class_="mj05-in mj05-d3"))
        m = (b[0] + 34, b[1] - 56) if not ph else (b[0] + 36, b[1] - 40)
        o.append(T(m[0] + 8, m[1] + 2, "Programa de 1769", size=fs, weight="600", fill=S.DIF, anchor="start"))
        o.append(T(m[0] + 8, m[1] + 18, "alcance imediato limitado", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF, anchor="start"))
        o.append(_box(bx, by, bw, bh, "CORPO DE JURISTAS", [
            ("Letrados", None), ("Solicitadores", "encaminham negócios"), ("Rábulas", "sem formação letrada"), ("Escrivães", "até nos grandes centros")],
            fs, fs2, S.INK2, ph))
    if state == 3:
        o.append(_box(bx, by, bw, bh, "COEXISTÊNCIA", [
            ("Normas régias", None), ("Instâncias recursais", None), ("Ordens locais", None), ("sem hierarquia única", None)],
            fs, fs2, S.CONC, ph))
    if state == 1:
        o.append(_box(bx, by, bw, bh, "RECURSO", [
            ("Comarca", None), ("Relação", "Bahia ou Rio"), ("Suplicação", "Atlântico a cruzar")], fs, fs2, S.CONC, ph))
    o.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], o), []
