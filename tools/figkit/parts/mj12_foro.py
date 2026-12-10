"""O foro colonial como mapa (Flores e Sliwka, pp. 545-546). Três estados, um mapa Natural Earth.
1 os recursos das comarcas convergem nas Relações da Bahia e do Rio de Janeiro e, dali, atravessam o Atlântico até a
Casa da Suplicação portuguesa; 2 o programa de 1769 chega com alcance imediato limitado, diante de um corpo de juristas
desigual; 3 normas régias, instâncias recursais e ordens locais coexistem sem hierarquia única.
Só se fixam no mapa lugares nomeados na aula (Bahia, Rio de Janeiro, Portugal); as comarcas e o programa entram pela
borda do quadro. Elementos novos de um estado levam as classes mj05-draw / mj05-in (a página as anima)."""
from ..mj_atlas import Frame
from . import svg as S
from .mj05_circuito import T, arc, pin
from .mj12_mapa import BAH, LIS, RIO, ground

DESK = dict(W=540, H=440, mapH=440, scale=4.85, fs=14, fs2=13, box=(12, 38, 250, 112))
PHONE = dict(W=343, H=500, mapH=350, scale=3.83, fs=13, fs2=12, box=(8, 366, 327, 126))

ARIA = {
    1: "Mapa: recursos das comarcas convergem nas Relações da Bahia e do Rio de Janeiro; dali seguem, atravessando o Atlântico, até a Casa da Suplicação portuguesa",
    2: "Mapa: o programa de 1769 chega da Coroa ao Brasil com alcance imediato limitado; o corpo de juristas é desigual",
    3: "Mapa: normas régias, instâncias recursais e ordens locais convivem sem hierarquia única",
}
TITLE = {1: "1 · O CAMINHO DO RECURSO", 2: "2 · O ALCANCE DO PROGRAMA", 3: "3 · SEM HIERARQUIA ÚNICA"}


def _box(x, y, w, h, title, rows, fs, fs2, tone):
    o = [S.rect(x, y, w, h, fill=S.PAPER, stroke=tone, stroke_width=1.4)]
    o.append(S.text(x + 10, y + 20, title, size=fs2, family=S.MONO, fill=tone, letter_spacing="0.05em"))
    for i, (a, b) in enumerate(rows):
        yy = y + 42 + i * (fs + 8)
        o.append(S.text(x + 10, yy, a, size=fs, family=S.SANS, fill=S.INK, weight="600"))
        if b:
            o.append(S.text(x + 10 + 8 + len(a) * fs * .56, yy, b, size=fs2, family=S.SERIF, font_style="italic", fill=S.INK2))
    return "".join(o)


def build(params):
    state = int(params.get("state", 1))
    ph = bool(params.get("portrait"))
    V = PHONE if ph else DESK
    W, H, fs, fs2, mh = V["W"], V["H"], V["fs"], V["fs2"], V["mapH"]
    M = Frame(W, mh, -44, 9, V["scale"])
    o = [S.rect(0, 0, W, H, fill=S.PAPER), ground(M)]
    o.append("<desc>Comarcas. Relação da Bahia. Relação do Rio. Casa da Suplicação. Atlântico.</desc>")
    o.append(T(12, 22, TITLE[state], size=fs2, fam=S.MONO, fill=S.INK2, ls="0.06em"))
    atl = M.xy(-30, 28) if not ph else M.xy(-30, 24)
    if state in (1, 2) and not ph:
        atl = M.xy(-47, 12)
    o.append(T(atl[0], atl[1], "Atlântico", size=fs2 + 1, fam=S.SERIF, fill=S.MUTED, anchor="middle", italic=True, ls="0.2em"))
    bah, rio = M.xy(*BAH), M.xy(*RIO)
    prt = M.xy(*LIS)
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
    o += arc(bah, prt, -.1, S.CONC, 2.2, dash="6 5", heads=(0, 1), trim=(7, 4), hcls=hc(3), opacity=op)
    o += arc(rio, prt, -.14, S.CONC, 2.2, dash="6 5", heads=(0, 1), trim=(7, 4), hcls=hc(3), opacity=op)
    for p in (bah, rio, prt):
        o.append(pin(*p, S.INK, r=4.8))
    dim = S.MUTED if ghost else S.INK
    o.append(T(bah[0] + 11, bah[1] + 2, "Relação da Bahia", size=fs, weight="600", fill=dim))
    o.append(T(rio[0] + 11, rio[1] + 10, "Relação do Rio", size=fs, weight="600", fill=dim))
    o.append(T(prt[0] - 14, prt[1] - 8, "Casa da Suplicação", size=fs, weight="600", anchor="end", fill=dim))
    bx, by, bw, bh = V["box"]
    if not ph and state in (2, 3):
        bh = 132
    if state == 2:
        b = M.xy(-35.6, -9)
        o += arc(prt, b, .18, S.DIF, 2.6, heads=(0, 1), trim=(7, 2),
                 cls="mj05-draw mj05-d1", hcls="mj05-in mj05-d3", hs=7)
        o.append(S.path(f"M{b[0]-5:.1f} {b[1]-6:.1f}l10 12", fill="none", stroke=S.DIF, stroke_width=2.4,
                        stroke_linecap="round", class_="mj05-in mj05-d3"))
        tx, ty = (12, 111) if ph else (275, 204)
        o.append(T(tx, ty, "Programa de 1769", size=fs, weight="600", fill=S.DIF))
        o.append(T(tx, ty + 18, "alcance imediato limitado", size=fs2, fam=S.SERIF, italic=True, fill=S.DIF))
        o.append(_box(bx, by, bw, bh, "CORPO DE JURISTAS", [
            ("Letrados", None), ("Solicitadores", "encaminham negócios"), ("Rábulas", "sem formação letrada"), ("Escrivães", "até nos grandes centros")],
            fs, fs2, S.INK2))
    if state == 3:
        o.append(_box(bx, by, bw, bh, "COEXISTÊNCIA", [
            ("Normas régias", None), ("Instâncias recursais", None), ("Ordens locais", None), ("sem hierarquia única", None)],
            fs, fs2, S.CONC))
    if state == 1:
        o.append(_box(bx, by, bw, bh, "RECURSO", [
            ("Comarca", None), ("Relação", "Bahia ou Rio"), ("Suplicação", "Atlântico a cruzar")], fs, fs2, S.CONC))
    o.append(S.rect(0.7, 0.7, W - 1.4, H - 1.4, fill="none", stroke=S.INK, stroke_width=1.4))
    return S.svg(W, H, ARIA[state], o), []
