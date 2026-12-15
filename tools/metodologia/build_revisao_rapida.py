#!/usr/bin/env python3
"""Gera courses/metodologia-juridica/revisao-rapida.html (versão enxuta da revisão das provas).

Lê o enunciado e as alternativas de revisao_data.json e as fichas curtas de revisao_rapida/<id>.json.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA_PATH = HERE / "revisao_data.json"
FICHA_DIR = HERE / "revisao_rapida"
OUT_PATH = ROOT / "courses" / "metodologia-juridica" / "revisao-rapida.html"


def esc(text: str) -> str:
    return escape(text, quote=True)


def ficha_id(qid: str) -> str:
    exam, num = qid.split("-q")
    return f"{exam}-{num}"


def words(f: dict) -> int:
    parts = list(f["resposta"]) + [f.get("armadilha", "")]
    for p in f["pontos"]:
        parts.append(p["rotulo"])
        parts.extend(p["itens"])
    return sum(len(x.split()) for x in parts)


def render_question(q: dict, f: dict) -> str:
    qid = q["id"]
    key = q["key"]
    opts = "".join(
        f'<li class="{"rr-key" if k == key else ""}"><b>({k})</b> {esc(v)}</li>'
        for k, v in q["opts"].items()
    )
    resposta = "".join(f"<p>{esc(p)}</p>" for p in f["resposta"])
    pontos = "".join(
        f'<div class="rr-ponto"><h4><span>{i}</span>{esc(p["rotulo"])}</h4><ul>'
        + "".join(f"<li>{esc(it)}</li>" for it in p["itens"])
        + "</ul></div>"
        for i, p in enumerate(f["pontos"], 1)
    )
    armadilha = f'<p class="rr-trap"><b>Armadilha.</b> {esc(f["armadilha"])}</p>' if f.get("armadilha") else ""
    return f"""<article class="rr-q" id="{qid}">
  <header class="rr-head"><span class="rr-tag">{q['exam']} · Q{q['num']}</span><span class="rr-aula"><a href="aula-{q['aula']}.html">Aula {q['aula']}</a> · {esc(q['aula_title'])}</span></header>
  <h3>{esc(q['title'])}</h3>
  <p class="rr-stem">{esc(q['enunciado'])}</p>
  <ol class="rr-opts">{opts}</ol>
  <div class="rr-ans">
    <section class="rr-resp"><h4 class="rr-lbl">Resposta esperada · gabarito ({key})</h4>{resposta}</section>
    <section class="rr-pontos" aria-label="Três pontos para memorizar">{pontos}</section>
    {armadilha}
    <p class="rr-src">{esc(f['fonte'])} · <a href="revisao-provas.html#{qid}">versão completa →</a></p>
  </div>
</article>"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    blocks, index, total = [], [], 0
    for exam in ("p1", "p2"):
        cards, links = [], []
        for q in data[exam]:
            f = json.loads((FICHA_DIR / f"{ficha_id(q['id'])}.json").read_text(encoding="utf-8"))
            assert len(f["pontos"]) == 3, q["id"]
            total += words(f) + len(q["enunciado"].split()) + sum(len(v.split()) for v in q["opts"].values())
            cards.append(render_question(q, f))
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
<meta name="description" content="Versão enxuta das 20 questões de P1 e P2 de Metodologia Jurídica: enunciado, resposta esperada em um ou dois parágrafos e três pontos para memorizar por questão.">
<link rel="stylesheet" href="assets/curso.css">
<link rel="stylesheet" href="../../assets/casa.css">
<script src="assets/curso.js" defer></script>
<script src="../../assets/casa.js" defer></script>
<style>
.rr-hero{{max-width:900px;margin:0 auto;padding:20px clamp(16px,4vw,48px) 8px}}
.rr-hero h1{{font:800 clamp(30px,4.4vw,48px)/1.04 var(--sans);letter-spacing:-.035em;margin:18px 0 12px}}
.rr-hero .deck{{font:400 clamp(17px,1.7vw,20px)/1.5 var(--serif);max-width:64ch;color:var(--ink-2);margin:0 0 16px}}
.rr-main{{max-width:900px;margin:0 auto;padding:8px clamp(16px,4vw,48px) 72px}}
.rr-tools{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 18px}}
.rr-tools button{{font:600 13px/1 var(--sans);padding:10px 14px;border:1.5px solid var(--ink);background:var(--paper);color:var(--ink);cursor:pointer}}
.rr-tools button[aria-pressed="true"]{{background:var(--ink);color:var(--paper)}}
.rr-tools span{{font:12px/1.4 var(--mono);color:var(--ink-2)}}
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
.rr-resp p{{font:400 16px/1.55 var(--serif);margin:0 0 8px}}
.rr-pontos{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:10px 0}}
.rr-ponto{{border-top:3px solid var(--ink);padding:8px 2px 0}}
.rr-ponto h4{{font:700 14px/1.25 var(--sans);margin:0 0 6px}}
.rr-ponto h4 span{{display:inline-block;width:20px;height:20px;line-height:20px;text-align:center;background:var(--ink);color:var(--paper);font:700 11px/20px var(--mono);margin-right:6px;border-radius:50%}}
.rr-ponto ul{{margin:0;padding-left:16px;font:400 14px/1.45 var(--serif)}}
.rr-ponto li{{margin:0 0 4px}}
.rr-trap{{font:400 14.5px/1.45 var(--serif);margin:8px 0;padding:8px 10px;border-left:3px solid var(--ink-2)}}
.rr-src{{font:11.5px/1.5 var(--mono);color:var(--ink-2);margin:8px 0 0}}
body.rr-hide .rr-opts li.rr-key{{background:none;font-weight:400}}
body.rr-hide .rr-q:not(.rr-open) .rr-ans{{filter:blur(6px);cursor:pointer;user-select:none}}
@media (max-width:720px){{
  .rr-pontos,.rr-index{{grid-template-columns:1fr}}
  .rr-q{{padding:14px 14px 12px}}
}}
@media print{{.rr-tools,.rr-index{{display:none}} .rr-q{{break-inside:avoid}} body.rr-hide .rr-ans{{filter:none}}}}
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
  <p class="deck">As 20 questões em formato de memorização: enunciado e alternativas, a resposta esperada em um ou dois parágrafos curtos e os três pontos que a dissertação deve ligar. Leitura completa em cerca de {minutes} minutos. Para o contexto, a análise de cada alternativa e a dissertação modelo, use a <a href="revisao-provas.html">revisão completa</a>.</p>
</header>

<main class="rr-main">
  <div class="rr-tools">
    <button type="button" id="rr-hide" aria-pressed="false">Modo memorização: esconder respostas</button>
    <span>Com o modo ligado, toque numa questão para revelar a resposta.</span>
  </div>
  <nav class="rr-index" aria-label="Índice das 20 questões">{"".join(index)}</nav>
  {"".join(blocks)}
  <nav class="endnav" aria-label="Navegação do curso">
    <a href="index.html"><span>← Índice do curso</span>Metodologia Jurídica (15 aulas)</a>
    <a href="revisao-provas.html" style="text-align:right"><span>Versão completa →</span>Revisão das provas com aprofundamentos</a>
  </nav>
</main>

<script>
(() => {{
  const btn = document.getElementById('rr-hide');
  btn.addEventListener('click', () => {{
    const on = document.body.classList.toggle('rr-hide');
    btn.setAttribute('aria-pressed', String(on));
    document.querySelectorAll('.rr-q.rr-open').forEach(q => q.classList.remove('rr-open'));
  }});
  document.querySelectorAll('.rr-q').forEach(q => q.addEventListener('click', () => {{
    if (document.body.classList.contains('rr-hide')) q.classList.add('rr-open');
  }}));
}})();
</script>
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
