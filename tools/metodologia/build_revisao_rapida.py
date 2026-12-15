#!/usr/bin/env python3
"""Gera courses/metodologia-juridica/revisao-rapida.html (versão enxuta da revisão das provas).

Por questão: enunciado, alternativas e a resposta discursiva modelo (recuperação), tudo de revisao_data.json,
o mesmo texto da seção 3 de revisao-provas.html.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

from build_revisao_provas import paras_html, rich

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA_PATH = HERE / "revisao_data.json"
OUT_PATH = ROOT / "courses" / "metodologia-juridica" / "revisao-rapida.html"


def esc(text: str) -> str:
    return escape(text, quote=True)


def render_question(q: dict) -> str:
    qid = q["id"]
    key = q["key"]
    opts = "".join(
        f'<li class="{"rr-key" if k == key else ""}"><b>({k})</b> {esc(v)}</li>'
        for k, v in q["opts"].items()
    )
    essay = "".join(f"<p>{rich(p.strip())}</p>" for p in q["essay"] if p.strip())
    return f"""<article class="rr-q" id="{qid}">
  <header class="rr-head"><span class="rr-tag">{q['exam']} · Q{q['num']}</span><span class="rr-aula"><a href="aula-{q['aula']}.html">Aula {q['aula']}</a> · {esc(q['aula_title'])}</span></header>
  <p class="rr-stem">{esc(q['enunciado'])}</p>
  <ol class="rr-opts">{opts}</ol>
  <section class="rr-thesis"><h4 class="rr-lbl">Tese central</h4>{paras_html(q["thesis"])}</section>
  <section class="rr-resp"><h4 class="rr-lbl">Resposta discursiva modelo (recuperação) · gabarito ({key})</h4>{essay}</section>
</article>"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    blocks, index, total = [], [], 0
    for exam in ("p1", "p2"):
        cards, links = [], []
        for q in data[exam]:
            total += sum(len(p.split()) for p in q["essay"]) + len(q["thesis"].split()) + len(q["enunciado"].split()) + sum(len(v.split()) for v in q["opts"].values())
            cards.append(render_question(q))
            links.append(f'<li><a href="#{q["id"]}"><b>Q{q["num"]}</b> {esc(q["title"])}</a></li>')
        label = "P1 · 22/09/2026" if exam == "p1" else "P2 · 08/12/2026"
        blocks.append(f'<section class="rr-sec" id="sec-{exam}"><h2>{label}</h2>\n' + "\n".join(cards) + "</section>")
        index.append(f'<div><h2>{label}</h2><ol>{"".join(links)}</ol></div>')
    minutes = round(total / 130)

    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<script src="../../assets/turn.js"></script>
<script src="../../assets/theme-toggle.js"></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Revisão rápida (P1 e P2) · Metodologia Jurídica</title>
<meta name="description" content="As 20 questões de P1 e P2 de Metodologia Jurídica em versão enxuta: enunciado, alternativas e resposta discursiva modelo para a recuperação.">
<link rel="stylesheet" href="assets/curso.css">
<link rel="stylesheet" href="../../assets/casa.css">
<script src="assets/curso.js" defer></script>
<script src="../../assets/casa.js" defer></script>
<style>
.rr-hero{{max-width:900px;margin:0 auto;padding:20px clamp(16px,4vw,48px) 8px}}
.rr-hero h1{{font:800 clamp(30px,4.4vw,48px)/1.04 var(--sans);letter-spacing:-.035em;margin:18px 0 12px}}
.rr-hero .deck{{font:400 clamp(17px,1.7vw,20px)/1.5 var(--serif);max-width:64ch;color:var(--ink-2);margin:0 0 16px}}
.rr-main{{max-width:900px;margin:0 auto;padding:8px clamp(16px,4vw,48px) 72px}}
.rr-index{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin:0 0 32px}}
.rr-index h2{{font:700 13px/1.2 var(--mono);letter-spacing:.06em;text-transform:uppercase;margin:0 0 6px}}
.rr-index ol{{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}}
.rr-index li{{border-bottom:1px solid var(--rule)}}
.rr-index a{{display:block;padding:6px 2px;font:400 14px/1.35 var(--serif);color:var(--ink);text-decoration:none}}
.rr-index a b{{font:600 11px var(--mono);color:var(--conc);margin-right:6px}}
.rr-sec>h2{{font:800 24px/1.1 var(--sans);margin:36px 0 14px;padding-bottom:6px;border-bottom:2px solid var(--ink)}}
.rr-q{{border:1.5px solid var(--ink);background:var(--paper);padding:18px 22px 16px;margin:0 0 22px;scroll-margin-top:70px}}
.rr-head{{display:flex;flex-wrap:wrap;gap:6px 14px;font:11px/1.4 var(--mono);color:var(--ink-2);letter-spacing:.04em}}
.rr-tag{{font-weight:700;color:var(--conc)}}
.rr-q h3{{font:700 19px/1.25 var(--sans);margin:6px 0 8px}}
.rr-stem{{font:600 16.5px/1.45 var(--serif);margin:0 0 6px}}
.rr-opts{{list-style:none;margin:0 0 14px;padding:0;font:400 15px/1.45 var(--serif)}}
.rr-opts li{{padding:3px 6px;margin:1px 0}}
.rr-opts li.rr-key{{background:color-mix(in srgb,var(--conc) 14%,transparent);font-weight:600}}
.rr-lbl{{font:700 11px/1.3 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--conc);margin:0 0 4px}}
.rr-thesis{{border-left:3px solid var(--conc);padding:6px 0 4px 14px;margin:0 0 16px}}
.rr-thesis p{{font:500 16px/1.55 var(--serif);margin:0 0 6px}}
.rr-resp p{{font:400 16px/1.55 var(--serif);margin:0 0 8px}}
@media (max-width:720px){{
  .rr-index{{grid-template-columns:1fr}}
  .rr-q{{padding:14px 14px 12px}}
}}
@media print{{.rr-index{{display:none}}}}
</style>
</head>
<body>
<nav class="topbar">
  <a href="index.html">← Metodologia Jurídica</a>
  <span>Revisão rápida · P1 e P2 (2026/2)</span>
  <button class="theme-toggle" type="button" aria-pressed="false" title="Alternar modo noite"><span class="tt-track" aria-hidden="true"><span class="tt-knob"></span></span><span class="tt-label">Modo noite</span></button>
</nav>

<header class="hero rr-hero">
  <div class="kicker label"><span>UFRGS · DIR03044</span><span>Turma A · 2026/2</span><span>Prof. Alfredo de J. Flores</span></div>
  <h1>Revisão rápida (P1 e P2)</h1>
  <p class="deck">As 20 questões em versão enxuta: enunciado, alternativas (gabarito destacado), tese central e a resposta discursiva modelo para a recuperação. Leitura completa em cerca de {minutes} minutos. Para contexto, citações e aprofundamentos, use a <a href="revisao-provas.html">revisão completa</a>.</p>
</header>

<main class="rr-main">
  <nav class="rr-index" aria-label="Índice das 20 questões">{"".join(index)}</nav>
  {"".join(blocks)}
  <nav class="endnav" aria-label="Navegação do curso">
    <a href="index.html"><span>← Índice do curso</span>Metodologia Jurídica (15 aulas)</a>
    <a href="revisao-provas.html" style="text-align:right"><span>Versão completa →</span>Revisão das provas com aprofundamentos</a>
  </nav>
</main>

<script src="../../assets/offline.js" defer></script>
<script src="../../assets/highlight.js" defer></script>
<script src="../../assets/highlight-panel.js" defer></script>
</body>
</html>
"""
    OUT_PATH.write_text(doc, encoding="utf-8")
    print(f"Wrote {OUT_PATH}: {len(doc.split())} words, ~{minutes} min de leitura")


if __name__ == "__main__":
    main()
