#!/usr/bin/env python3
"""Processo Civil I-a front: Cecília's case drawn inside the bounded 900×450 front-map stage.

Matches the proportions, tabs, reading panel, hatched phase strip, and mobile vignette rhythm
of Teoria Geral dos Contratos and Metodologia Jurídica — keeping the full procedural mechanism
(Petição inicial → Contestação → Saneamento → Sentença) airy and free of numbered-dot clutter.

    python3 tools/fronts/drawings/processo_front.py
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]
DATA = ROOT / "tools/fronts/data/processo-civil-i.json"


def esc(v: object) -> str:
    return html.escape(str(v), quote=True)


def load_lessons() -> dict[int, tuple[str, str, str]]:
    """Map lesson number (1..24) -> (href, title, desc) from processo-civil-i.json."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    out: dict[int, tuple[str, str, str]] = {}
    for unit in data["units"]:
        for lesson in unit["lessons"]:
            num_str = "".join(ch for ch in lesson["label"] if ch.isdigit())
            n = int(num_str)
            out[n] = (lesson["href"], lesson["title"], lesson.get("desc", ""))
    return out


def wave(x0: float, x1: float, y: float, amp: float, period: float) -> str:
    """Gentle horizontal sine path for mutable claims before stabilization."""
    n = max(2, round((x1 - x0) / period))
    step = (x1 - x0) / n / 2
    seg = "".join(f"q{step / 2:.1f} {-amp if i % 2 == 0 else amp:.1f} {step:.1f} 0" for i in range(2 * n))
    return f"M{x0:.1f} {y:.1f}{seg}"


def hot_label(n: int, x: float, y: float, text: str, cls: str = "", anchor: str = "middle",
              leader: tuple[float, float, float, float] | None = None, size: float | None = None) -> str:
    c = f"lb {cls}".strip()
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    fs = f' style="font-size:{size:.1f}px"' if size else ""
    w = max(36, len(text) * (size or 14) * 0.56 + 10)
    rx = x if anchor == "start" else (x - w if anchor == "end" else x - w / 2)
    ld = (f'<path class="lead" d="M{leader[0]:.1f} {leader[1]:.1f}L{leader[2]:.1f} {leader[3]:.1f}"/>'
          if leader else "")
    return (f'<g class="hot" data-n="{n:02d}" role="link" tabindex="0" aria-label="Aula {n:02d}: {esc(text)}">'
            f'{ld}<rect x="{rx:.1f}" y="{y - 16:.1f}" width="{w:.1f}" height="24"/>'
            f'<text x="{x:.1f}" y="{y:.1f}" class="{c}"{a}{fs}>{esc(text)}</text></g>')


def txt(x: float, y: float, s: str, cls: str = "", anchor: str = "start") -> str:
    c = f' class="{cls}"' if cls else ""
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}"{c}{a}>{esc(s)}</text>'


def port(x: float, y: float, filled: bool, tone: str = "ink") -> str:
    stroke = {"dif": "var(--dif)", "conc": "var(--conc)"}.get(tone, "var(--ink)")
    fill = stroke if filled else "var(--paper)"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'


def arrow_head(x: float, y: float, direction: str, tone: str = "ink") -> str:
    stroke = {"dif": "var(--dif)", "conc": "var(--conc)"}.get(tone, "var(--ink)")
    d = {
        "r": f"M{x - 6:.1f} {y - 4.2:.1f}L{x:.1f} {y:.1f}L{x - 6:.1f} {y + 4.2:.1f}",
        "u": f"M{x - 4.2:.1f} {y + 6:.1f}L{x:.1f} {y:.1f}L{x + 4.2:.1f} {y + 6:.1f}",
        "d": f"M{x - 4.2:.1f} {y - 6:.1f}L{x:.1f} {y:.1f}L{x + 4.2:.1f} {y - 6:.1f}",
    }[direction]
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'


# ── key coordinates on the 900×450 sheet ────────────────────────────────────
PI_X, PI_W = 18, 140      # Petição inicial: 18..158
CT_X, CT_W = 306, 136     # Contestação:     306..442
ST_X, ST_W = 774, 108     # Sentença:        774..882
CIT_X, SAN_X = 232, 518   # terracotta gates
DM_X, DM_Y, DM_R = 684, 246, 19  # proof diamond ("basta?")

PED, REC, CAU, PRO, PAR = 186, 210, 246, 294, 338
Y_SEM, Y_CEDO = 58, 92


def part_early_exits() -> str:
    """Two clean exit lanes running across the top into Sentença."""
    out = [
        # sem mérito (terracotta)
        f'<path class="fio f-conc" d="M62 128V{Y_SEM + 10}Q62 {Y_SEM} 72 {Y_SEM}H{ST_X}"/>',
        arrow_head(ST_X, Y_SEM, "r", "conc"),
        f'<path class="fio f-conc" d="M352 128V{Y_CEDO + 8}A8 8 0 0 1 352 {Y_CEDO - 8}V{Y_SEM + 10}Q352 {Y_SEM} 362 {Y_SEM}"/>',
        # com mérito antes das provas (blue)
        f'<path class="fio f-dif" d="M128 128V{Y_CEDO + 10}Q128 {Y_CEDO} 138 {Y_CEDO}H{ST_X}"/>',
        arrow_head(ST_X, Y_CEDO, "r", "dif"),
        f'<path class="fio f-dif" d="M466 {PED}Q480 {PED} 480 {PED - 14}V{Y_CEDO + 10}Q480 {Y_CEDO} 490 {Y_CEDO}"/>',
        # lane captions
        txt(206, Y_SEM - 7, "termina sem resolver o pedido · art. 485", "note conc", "start"),
        txt(206, Y_CEDO - 7, "resolve antes das provas", "note dif", "start"),
        hot_label(2, 62, 118, "indeferida", "conc sm", anchor="middle"),
        hot_label(3, 128, 118, "liminar", "dif sm", anchor="middle"),
        hot_label(15, 352, 118, "preliminar", "conc sm", anchor="middle"),
        hot_label(16, 480, 146, "julgar já", "dif sm", anchor="middle"),
    ]
    return "".join(out)


def part_documents() -> str:
    """Three crisp drafting-sheet document frames."""
    def doc(x: float, y: float, w: float, h: float, tone: str = "ink") -> str:
        c = " doc-dif" if tone == "dif" else ""
        return f'<rect class="doc{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="1"/>'

    def div(x: float, w: float, y: float) -> str:
        return f'<path class="doc-div" d="M{x + 10} {y}H{x + w - 10}"/>'

    pi = [
        doc(PI_X, 128, PI_W, 232, "dif"),
        hot_label(1, PI_X + 12, 152, "Petição inicial", "strong", anchor="start", size=15),
        div(PI_X, PI_W, 224), div(PI_X, PI_W, 272), div(PI_X, PI_W, 316),
        txt(PI_X + 12, PED + 2, "pedido", "row-t dif"),
        txt(PI_X + 12, PED + 16, "máquina e aluguel", "row-s"),
        txt(PI_X + 12, CAU + 2, "causa de pedir", "row-t"),
        txt(PI_X + 12, CAU + 16, "máquina retida", "row-s"),
        txt(PI_X + 12, PRO + 2, "provas", "row-t"),
        txt(PI_X + 12, PRO + 15, "recibos, mensagens", "row-s"),
        txt(PI_X + 12, PAR + 2, "partes", "row-t"),
        txt(PI_X + 12, PAR + 15, "Cecília", "row-s"),
    ]
    ct = [
        doc(CT_X, 128, CT_W, 232),
        hot_label(12, CT_X + 12, 152, "Contestação", "strong", anchor="start", size=15),
        div(CT_X, CT_W, 224), div(CT_X, CT_W, 272), div(CT_X, CT_W, 316),
        txt(CT_X + 12, PED + 2, "nega o pedido", "row-t"),
        hot_label(13, CT_X + 12, REC + 5, "reconvenção", "dif sm", anchor="start"),
        txt(CT_X + 12, CAU + 2, "fatos", "row-t"),
        txt(CT_X + 12, CAU + 16, "autorizou a peça", "row-s"),
        txt(CT_X + 12, PRO + 2, "provas", "row-t"),
        txt(CT_X + 12, PRO + 15, "caderno, telefone", "row-s"),
        txt(CT_X + 12, PAR + 2, "partes", "row-t"),
        txt(CT_X + 12, PAR + 15, "Oficina Horizonte", "row-s"),
    ]
    st = [
        doc(ST_X, 40, ST_W, 320),
        txt(ST_X + 12, Y_SEM + 4, "sem mérito", "row-t conc"),
        txt(ST_X + 12, Y_CEDO + 4, "com mérito", "row-t dif"),
        div(ST_X, ST_W, 114),
        txt(ST_X + 12, 146, "Sentença", "doc-h"),
        div(ST_X, ST_W, 162),
        txt(ST_X + 12, PED + 3, "dispositivo", "row-t dif"),
        txt(ST_X + 12, REC + 2, "cada pedido", "row-s"),
        txt(ST_X + 12, CAU + 4, "fundamentos", "row-t"),
        txt(ST_X + 12, PRO + 4, "regra do ônus", "row-t conc"),
        txt(ST_X + 12, PAR + 4, "autora e ré", "row-t"),
    ]
    ports = [
        port(PI_X + PI_W, PED, True, "dif"), port(PI_X + PI_W, CAU, True),
        port(PI_X + PI_W, PRO, True), port(PI_X + PI_W, PAR, True),
        port(CT_X, PED, False, "dif"), port(CT_X, CAU, False),
        port(CT_X, PRO, False), port(CT_X, PAR, False),
        port(CT_X + CT_W, PED, False, "dif"), port(CT_X + CT_W, REC, True, "dif"),
        port(CT_X + CT_W, CAU, False), port(CT_X + CT_W, PRO, False), port(CT_X + CT_W, PAR, False),
        port(ST_X, PED, True, "dif"), port(ST_X, REC, True, "dif"),
        port(ST_X, CAU, True), port(ST_X, PAR, True),
    ]
    return "".join(pi + ct + st + ports)


def part_threads_postular() -> str:
    """Mutable threads between Petição, Citação, Contestação, and Saneamento."""
    out = [
        f'<path class="fio f-dif-thick" d="{wave(158, CIT_X, PED, 4.0, 24)}"/>',
        f'<path class="fio f-dif-thick" d="{wave(CIT_X, CT_X, PED, 2.2, 24)}"/>',
        f'<path class="fio f-dif-thick" d="{wave(442, SAN_X, PED, 2.0, 25)}"/>',
        f'<path class="fio f-ink-mid" d="{wave(158, CIT_X, CAU, 3.6, 24)}"/>',
        f'<path class="fio f-ink-mid" d="{wave(CIT_X, CT_X, CAU, 2.0, 24)}"/>',
        f'<path class="fio f-ink-mid" d="{wave(442, SAN_X, CAU, 1.9, 25)}"/>',
        f'<path class="fio f-ink" d="M158 {PRO}H{CT_X}"/>',
        # double parties line + third-party joinder arrows
        f'<path class="fio f-ink" d="M158 {PAR - 3}H{CT_X}M158 {PAR + 3}H{CT_X}"/>',
        f'<path class="fio f-ink-dash" d="M180 374H212Q232 374 244 {PAR + 5}"/>',
        arrow_head(244, PAR + 5, "u"),
        f'<path class="fio f-ink-dash" d="M402 374H446Q468 374 480 {PAR + 5}"/>',
        arrow_head(480, PAR + 5, "u"),
        hot_label(4, 194, PAR - 12, "partes", "sm", anchor="middle"),
        hot_label(6, 178, 392, "assistência", "sm", anchor="middle"),
        hot_label(7, 434, 392, "denunciação · chamamento", "sm", anchor="middle"),
        hot_label(9, 88, 392, "atos · prazos", "sm", anchor="middle"),
        hot_label(14, 312, 392, "nulidade", "conc sm", anchor="middle"),
    ]
    return "".join(out)


def part_gates() -> str:
    """Two terracotta stabilization gates: citação and saneamento."""
    return "".join([
        f'<path class="gate" d="M{CIT_X} 168V352"/>',
        f'<path class="gate" d="M{SAN_X} 168V352"/>',
        hot_label(10, CIT_X, 160, "citação", "conc sm", anchor="middle"),
        hot_label(17, SAN_X, 160, "saneamento", "conc sm", anchor="middle"),
        txt(195, 224, "muda sozinha", "micro conc", "middle"),
        txt(270, 224, "só se aceita", "micro conc", "middle"),
        txt(526, 316, "estabiliza", "micro conc", "start"),
    ])


def part_instruir() -> str:
    """Stabilized threads crossing into the proof diamond (basta?) and ônus fallback."""
    out = [
        f'<path class="fio f-dif-thick" d="M{SAN_X} {PED}H{ST_X}"/>',
        f'<path class="fio f-dif" d="M442 {REC}H{ST_X}"/>',
        f'<path class="fio f-ink-mid" d="M{SAN_X} {CAU}H{DM_X - DM_R}"/>',
        f'<path class="fio f-ink-mid" d="M{DM_X + DM_R} {CAU}H{ST_X}"/>',
        f'<path class="fio f-ink" d="M442 {PRO}H{DM_X}V{DM_Y + DM_R}"/>',
        # diamond
        f'<path class="diamond" d="M{DM_X} {DM_Y - DM_R}L{DM_X + DM_R} {DM_Y}L{DM_X} {DM_Y + DM_R}L{DM_X - DM_R} {DM_Y}Z"/>',
        # ônus fallback
        f'<path class="fio f-conc-dash" d="M{DM_X + 12} {DM_Y + 12}Q726 {PRO} {ST_X} {PRO}"/>',
        arrow_head(ST_X, PRO, "r", "conc"),
        # parties converging into single outcome (unitário)
        f'<path class="fio f-ink" d="M442 {PAR - 3}H704Q714 {PAR - 3} 722 {PAR}M442 {PAR + 3}H704Q714 {PAR + 3} 722 {PAR}"/>',
        f'<path class="fio f-ink-thick" d="M722 {PAR}H{ST_X}"/>',
        # clean italic labels
        hot_label(19, 594, CAU - 10, "fato controvertido", "sm", anchor="middle"),
        hot_label(20, DM_X, DM_Y - DM_R - 8, "basta?", "strong sm", anchor="middle"),
        txt(740, CAU - 9, "provado", "micro", "middle"),
        hot_label(21, 738, PRO + 19, "na dúvida", "conc sm", anchor="middle"),
        hot_label(23, 578, PRO - 10, "documentos", "sm", anchor="middle"),
        hot_label(24, 650, PRO - 10, "audiência", "sm", anchor="middle"),
        hot_label(18, 608, PAR - 14, "o que é provar", "sm", anchor="middle"),
        hot_label(5, 722, PAR + 20, "uma sorte só?", "sm", anchor="middle"),
    ]
    return "".join(out)


def phase_strip() -> str:
    """Hatched phase bar matching Contratos's exact visual rhythm at y=414."""
    y = 414
    hatch = "".join(f"M{x} {y + 8}l8 -8" for x in range(18, 876, 7))
    ticks = "".join(f"M{x} {y - 5}v22" for x in (18, 496, 586, 770, 882))
    return (
        f'<g class="strip"><path class="st-hatch" d="{hatch}"/>'
        f'<path class="st-rule" d="M18 {y}H882M18 {y + 8}H882{ticks}"/>'
        + txt(257, y + 26, "POSTULAR", "st", "middle")
        + txt(541, y + 26, "ORGANIZAR", "st-sm", "middle")
        + txt(678, y + 26, "INSTRUIR", "st", "middle")
        + txt(826, y + 26, "DECIDIR", "st", "middle")
        + "</g>"
    )


def desktop_svg() -> str:
    g = lambda name, body: f'<g data-g="{name}">{body}</g>'
    return (
        '<svg class="proc-svg" viewBox="0 0 900 450" role="group" '
        'aria-label="Diagrama do processo civil. Da petição inicial saem pedido, causa de pedir, provas e partes; '
        'elas atravessam a citação, a contestação e o saneamento, passam pelo teste da prova e chegam à sentença. '
        'Duas rotas saem antes: sem mérito (art. 485) e com mérito antes das provas.">'
        + g("postular organizar decidir", part_early_exits())
        + g("postular", part_threads_postular())
        + g("postular organizar instruir decidir", part_gates())
        + g("instruir decidir", part_instruir())
        + g("postular organizar instruir decidir", part_documents())
        + phase_strip()
        + "</svg>"
    )


def vignette(name: str, box: str) -> str:
    parts = {
        "postular": part_threads_postular() + part_gates() + part_documents(),
        "organizar": part_early_exits() + part_gates() + part_documents(),
        "instruir": part_instruir() + part_gates() + part_documents(),
        "decidir": part_early_exits() + part_instruir() + part_documents(),
    }[name]
    parts = re.sub(r' role="link" tabindex="0" aria-label="[^"]*"', "", parts)
    return f'<svg class="proc-svg proc-{name}" viewBox="{box}" aria-hidden="true">{parts}</svg>'


VIEWS = (
    ("tudo", "O processo inteiro", "Como uma queixa vira sentença?",
     "Quatro fios saem da petição inicial de Cecília — pedido, causa de pedir, provas e partes. "
     "Eles podem mudar no início, travam na estabilização e chegam à sentença (ou saem antes por uma das duas rotas de cima).",
     (1, 12, 17, 20)),
    ("postular", "Postular", "Quem pede, quem responde e quem entra",
     "Na fase postulatória as partes definem o caso, comunicam os atos e abrem espaço para terceiros ingressarem antes do saneamento.",
     (1, 2, 3, 4, 6, 10, 12, 13)),
    ("organizar", "Organizar", "Quando o processo para ou se estabiliza",
     "Nulidades se refazem; defeitos graves encerram sem mérito (art. 485); se não há fato a provar, julga-se já. Fora disso, o saneamento fixa a disputa.",
     (14, 15, 16, 17)),
    ("instruir", "Instruir", "Provar o que ficou controvertido",
     "Só o fato contestado vai para prova. Documentos, testemunhas e perícias alimentam o teste: basta para provar? Na dúvida, decide a regra do ônus.",
     (18, 19, 20, 21, 22, 23, 24)),
    ("decidir", "Decidir", "As portas de entrada na sentença",
     "A sentença pode encerrar sem mérito, resolver antes das provas, julgar o mérito pelo provado ou aplicar o ônus — sempre fixando quem é atingido.",
     (5, 15, 16, 20, 21)),
)

PHONE = (
    ("postular", "Postular", "10 116 446 290", (1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13)),
    ("organizar", "Organizar", "220 42 320 330", (14, 15, 16, 17)),
    ("instruir", "Instruir", "506 146 286 226", (18, 19, 20, 21, 22, 23, 24)),
    ("decidir", "Decidir", "660 34 232 340", (5, 15, 16, 20, 21)),
)

CSS = """
.proc { border: 0; box-shadow: none; margin: 0; }
.proc-tabs { display: flex; flex-wrap: wrap; gap: 2px; border-bottom: 1px solid var(--ink); margin: 10px 0 14px; }
.proc-tabs button { font: 600 13.5px/1 var(--sans); color: var(--ink-2); background: none; border: 0; border-bottom: 3px solid transparent;
  padding: 10px 16px 9px; margin-bottom: -1px; cursor: pointer; }
.proc-tabs button:hover { color: var(--ink); }
.proc-tabs button[aria-selected="true"] { color: var(--ink); border-bottom-color: var(--dif); }
.proc-tabs button:focus-visible { outline: 2px solid var(--dif); outline-offset: -2px; }
.proc-stage { display: grid; grid-template-columns: minmax(0, 1fr) clamp(300px, 24vw, 380px); gap: clamp(24px, 2.6vw, 44px); align-items: start; }
.proc-art > svg { display: block; width: 100%; max-width: max(700px, min(1100px, calc((100svh - 328px) * 2))); height: auto; margin-inline: auto; overflow: visible; }
.proc-read { border-left: 1px solid var(--ink-2); padding-left: 24px; align-self: stretch; }
.proc-svg .doc { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; }
.proc-svg .doc.doc-dif { stroke: var(--dif); stroke-width: 1.7; }
.proc-svg .doc-div { fill: none; stroke: var(--grid-major); stroke-width: .9; }
.proc-svg .doc-h { font: 600 15.5px var(--serif); fill: var(--ink); }
.proc-svg .row-t { font: 500 12.5px var(--serif); fill: var(--ink); }
.proc-svg .row-t.dif { fill: var(--dif); }
.proc-svg .row-t.conc { fill: var(--conc); }
.proc-svg .row-s { font: italic 400 10.5px var(--serif); fill: var(--ink-2); }
.proc-svg .fio { fill: none; stroke-linecap: round; stroke-linejoin: round; }
.proc-svg .f-dif-thick { stroke: var(--dif); stroke-width: 2.3; }
.proc-svg .f-dif { stroke: var(--dif); stroke-width: 1.5; }
.proc-svg .f-ink-thick { stroke: var(--ink); stroke-width: 2.3; }
.proc-svg .f-ink-mid { stroke: var(--ink); stroke-width: 1.8; }
.proc-svg .f-ink { stroke: var(--ink); stroke-width: 1.3; }
.proc-svg .f-ink-dash { stroke: var(--ink); stroke-width: 1.2; stroke-dasharray: 4 3; }
.proc-svg .f-conc { stroke: var(--conc); stroke-width: 1.7; }
.proc-svg .f-conc-dash { stroke: var(--conc); stroke-width: 1.5; stroke-dasharray: 4 3; }
.proc-svg .gate { fill: none; stroke: var(--conc); stroke-width: 2.2; stroke-linecap: round; }
.proc-svg .diamond { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; stroke-linejoin: round; }
.proc-svg .note { font: italic 400 12px var(--serif); paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.proc-svg .note.conc { fill: var(--conc); }
.proc-svg .note.dif { fill: var(--dif); }
.proc-svg .micro { font: italic 400 10px var(--serif); fill: var(--ink-2); paint-order: stroke; stroke: var(--paper); stroke-width: 3.5px; stroke-linejoin: round; }
.proc-svg .micro.conc { fill: var(--conc); }
.proc-svg .lb { font: italic 500 14.5px var(--serif); fill: var(--ink); paint-order: stroke; stroke: var(--paper); stroke-width: 4px; stroke-linejoin: round; }
.proc-svg .lb.sm { font-size: 12px; }
.proc-svg .lb.conc { fill: var(--conc); }
.proc-svg .lb.dif { fill: var(--dif); }
.proc-svg .lb.strong { font-style: normal; font-weight: 700; }
.proc-svg .lead { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.proc-svg .st-hatch { stroke: var(--ink-2); stroke-width: .6; }
.proc-svg .st-rule { fill: none; stroke: var(--ink-2); stroke-width: .8; }
.proc-svg .st { font: 500 11px var(--mono); letter-spacing: .16em; fill: var(--ink-2); }
.proc-svg .st-sm { font: 500 9.5px var(--mono); letter-spacing: .11em; fill: var(--ink-2); }
.proc-svg .hot { cursor: pointer; outline: none; }
.proc-svg .hot rect { fill: transparent; stroke: none; }
.proc-svg .hot:hover .lb, .proc-svg .hot:focus-visible .lb, .proc-svg .hot.is-on .lb { text-decoration: underline; text-underline-offset: 4px; }
.proc-svg .hot:focus-visible rect { stroke: var(--dif); stroke-width: 1.4; }
.proc-svg g[data-g] { transition: opacity .22s ease; }
.proc[data-view="postular"] .proc-art g[data-g]:not([data-g~="postular"]),
.proc[data-view="organizar"] .proc-art g[data-g]:not([data-g~="organizar"]),
.proc[data-view="instruir"] .proc-art g[data-g]:not([data-g~="instruir"]),
.proc[data-view="decidir"] .proc-art g[data-g]:not([data-g~="decidir"]) { opacity: .15; }
.proc-view h2, .proc-one h2 { font: 500 clamp(21px, 1.7vw, 26px)/1.18 var(--serif); margin: 2px 0 10px; color: var(--ink); text-wrap: balance; }
.proc-view p, .proc-one p { font: 15px/1.5 var(--serif); margin: 0 0 14px; color: var(--ink); }
.proc-view ol { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }
.proc-view li > a { display: block; position: relative; padding: 5px 0 5px 32px; border-bottom: 1px solid var(--rule);
  font: 14px/1.3 var(--sans); color: var(--ink); text-decoration: none; }
.proc-view li > a:hover span { text-decoration: underline; text-underline-offset: 3px; }
.proc-view li b { position: absolute; left: 0; font: 500 11.5px/1.6 var(--mono); color: var(--ink-2); }
.proc-view[hidden], .proc-one[hidden] { display: none; }
.proc-one .k { display: block; font: 500 11.5px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin-bottom: 8px; }
.proc-phone { display: none; }
.front-map .register .reg-does { font-family: var(--serif); }
@media (max-width: 959px) and (orientation: portrait) {
  .proc { max-width: 100%; overflow: hidden; }
  .proc-tabs, .proc-stage { display: none; }
  .proc-phone { display: block; list-style: none; margin: 0; padding: 0; max-width: 100%; }
  .proc-phone li { border-top: 1px solid var(--ink-2); padding: 14px 0 16px; overflow: hidden; }
  .proc-phone h2 { font: 500 22px/1.2 var(--serif); margin: 0 0 6px; }
  .proc-phone svg { display: block; width: 100%; max-width: 100%; height: auto; margin: 0 auto 8px; overflow: hidden; }
  .proc-phone .hot { cursor: default; pointer-events: none; }
  .proc-phone p { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: 0; }
  .proc-phone p > span:first-child { font: 500 11.5px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); margin-right: 4px; }
  .proc-phone p > a { font: 500 13px var(--mono); border: 1px solid var(--ink-2); min-width: 36px; min-height: 32px;
    display: inline-flex; align-items: center; justify-content: center; color: var(--ink); text-decoration: none; }
  .proc-phone p > a i { font-style: normal; }
}
@media (prefers-reduced-motion: reduce) { .proc-svg g[data-g] { transition: none; } }
"""

SCRIPT = """<script>(() => {
  const root = document.currentScript.parentElement;
  const tabs = [...root.querySelectorAll('[role="tab"]')];
  const views = [...root.querySelectorAll('.proc-view')];
  const one = root.querySelector('.proc-one');
  const info = JSON.parse(root.dataset.lessons);
  const hots = [...root.querySelectorAll('.proc-art .hot')];
  function pick(id, focus) {
    root.dataset.view = id;
    one.hidden = true;
    hots.forEach(h => h.classList.remove('is-on'));
    tabs.forEach(b => { const on = b.dataset.pick === id; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; if (on && focus) b.focus(); });
    views.forEach(v => { v.hidden = v.dataset.view !== id; });
  }
  tabs.forEach((b, i) => {
    b.addEventListener('click', () => pick(b.dataset.pick));
    b.addEventListener('keydown', e => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length].dataset.pick, true); }
    });
  });
  function show(hot) {
    const n = hot.dataset.n, item = info[n];
    if (!item) return;
    const [_href, title, desc] = item;
    one.querySelector('.k').textContent = 'Aula ' + n;
    one.querySelector('h2').textContent = title;
    one.querySelector('p').textContent = desc;
    views.forEach(v => { v.hidden = true; });
    one.hidden = false;
    hots.forEach(h => h.classList.toggle('is-on', h.dataset.n === n));
  }
  const open = hot => { const item = info[hot.dataset.n]; if (item) location.href = item[0]; };
  hots.forEach(hot => {
    hot.addEventListener('pointerenter', () => show(hot));
    hot.addEventListener('focus', () => show(hot));
    hot.addEventListener('click', () => open(hot));
    hot.addEventListener('keydown', e => { if (e.key === 'Enter') open(hot); });
  });
  root.querySelector('.proc-stage').addEventListener('pointerleave', () => pick(root.dataset.view));
  root.addEventListener('keydown', e => { if (e.key === 'Escape') pick(root.dataset.view); });
})();</script>"""


def drawing_html(lessons: dict[int, tuple[str, str, str]]) -> str:
    info = {f"{n:02d}": [href, title, desc] for n, (href, title, desc) in lessons.items()}
    tabs = "".join(
        f'<button type="button" role="tab" data-pick="{vid}" aria-selected="{str(vid == "tudo").lower()}" '
        f'tabindex="{0 if vid == "tudo" else -1}">{esc(name)}</button>'
        for vid, name, *_ in VIEWS
    )
    views = ""
    for vid, _name, head, text, nums in VIEWS:
        rows = "".join(
            f'<li><a href="{esc(lessons[n][0])}"><b>{n:02d}</b><span>{esc(lessons[n][1])}</span></a></li>'
            for n in nums
        )
        views += (
            f'<div class="proc-view" data-view="{vid}"{"" if vid == "tudo" else " hidden"}>'
            f"<h2>{esc(head)}</h2><p>{esc(text)}</p><ol>{rows}</ol></div>"
        )
    phone = ""
    for name, head, box, nums in PHONE:
        links = "".join(
            f'<a href="{esc(lessons[n][0])}" aria-label="Aula {n:02d}: {esc(lessons[n][1])}"><i>{n:02d}</i></a>'
            for n in nums
        )
        phone += f"<li><h2>{esc(head)}</h2>{vignette(name, box)}<p><span>Aulas</span>{links}</p></li>"
    return (
        f'<div class="proc" data-view="tudo" data-lessons="{esc(json.dumps(info, ensure_ascii=False))}">'
        f'<div class="proc-tabs" role="tablist" aria-label="Partes do processo">{tabs}</div>'
        f'<div class="proc-stage"><div class="proc-art">{desktop_svg()}</div>'
        f'<div class="proc-read" aria-live="polite">{views}<div class="proc-one" hidden><span class="k"></span><h2></h2><p></p></div></div></div>'
        f'<ol class="proc-phone">{phone}</ol>{SCRIPT}</div>'
    )


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    lessons = load_lessons()
    data["drawing"] = {"html": drawing_html(lessons), "css": CSS, "map": True}
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/fronts/front.py"), "processo-civil-i"], check=True)
    print("OK: processo-civil-i front rebuilt with bounded 900x450 stage")


if __name__ == "__main__":
    main()
