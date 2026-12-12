#!/usr/bin/env python3
"""Render the study pages for the DIR03044 syllabus from the editorial source bank."""

from html import escape
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE = HERE.parents[1] / "courses" / "metodologia-juridica"

LESSONS = (
    "As escolas jurídicas na Idade Média",
    "A recepção do direito comum em Portugal e o Humanismo",
    "Casuísmo e sistema I · O caso",
    "A prática jurídica na América colonial",
    "A literatura normativa pragmática",
    "O jurista hispano-colonial",
    "O costume no Direito indiano",
    "Casuísmo e sistema II · A peculiaridade indiana",
    "Casuísmo e sistema III · A ideia racional de sistema",
    "Casuísmo e sistema IV · O sistema na sociedade",
    "A prática dos juristas oitocentistas",
    "A Lei da Boa Razão e sua recepção no Brasil",
    "A polêmica da codificação na Alemanha",
    "A educação jurídica no Brasil do século XIX",
    "Dogmática e tradição jurídica",
)
UNITS = (
    (1, "I", "A tradição do direito comum", 1, 6),
    (2, "II", "A ascensão da sistematização", 7, 10),
    (3, "III", "Tradição e codificação no século XIX", 11, 15),
)
PROMPTS = (
    "Como a autoridade de um texto antigo decide um caso novo? Acompanhe a glosa, o parecer, o caso e a circulação dos instrumentos dos juristas.",
    "O que acontece com o costume e as circunstâncias do caso quando o jurista passa a exigir coerência do sistema inteiro?",
    "O que muda na prática quando a reforma, o ensino e a codificação passam a reorganizar a autoridade dos juristas?",
)
MOODLE = "https://moodle.ufrgs.br/mod/"


def paragraphs(lines):
    return "".join(f"<p>{escape(line)}</p>" for line in lines)


def link(href, label, css=""):
    attribute = f' class="{css}"' if css else ""
    return f'<a{attribute} href="{escape(href, quote=True)}">{escape(label)}</a>'


def page(title, deck, body, kicker="UFRGS · DIR03044 · Turma A · 2026/2"):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<script src="../../assets/turn.js"></script>
<script>try{{if(localStorage.getItem("ordenacoes-theme")==="dark")document.documentElement.dataset.theme="dark"}}catch(e){{}}</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Metodologia Jurídica</title>
<meta name="description" content="{escape(deck, quote=True)}">
<link rel="stylesheet" href="assets/curso.css">
<link rel="stylesheet" href="assets/exames.css">
</head>
<body class="mj-exams">
<nav class="topbar">
 <a href="index.html">← Metodologia Jurídica</a>
 <div class="mj-exams-tools"><button class="theme-toggle" type="button" aria-pressed="false"><span class="tt-track" aria-hidden="true"><span class="tt-knob"></span></span><span class="tt-label">Modo noite</span></button></div>
</nav>
<main class="mj-exams-main">
<header class="mj-exams-header">
 <p class="mj-exams-label">{escape(kicker)}</p>
 <h1>{escape(title)}</h1>
 <p>{escape(deck)}</p>
</header>
{body}
</main>
<script src="assets/exames.js" defer></script>
<script src="../../assets/offline.js" defer></script>
<script src="../../assets/highlight.js" defer></script>
<script src="../../assets/highlight-panel.js" defer></script>
</body>
</html>
'''


def unit_for(aula):
    return next(number for number, _, _, first, last in UNITS if first <= int(aula) <= last)


def lesson_link(aula, prefix="Aula"):
    return link(f"exames-{unit_for(aula)}.html#aula-{int(aula):02}", f"{prefix} {int(aula):02}")


def lesson_index():
    units = []
    for number, roman, title, first, last in UNITS:
        rows = "".join(
            '<li>' + link(f"exames-{number}.html#aula-{aula:02}", f"Aula {aula:02} · {LESSONS[aula - 1]}") + '</li>'
            for aula in range(first, last + 1)
        )
        units.append(f'<article><p class="mj-exams-label">{"P1" if number == 1 else "P2"} · Aulas {first:02}–{last:02}</p><h2>{link(f"exames-{number}.html", f"{roman} · {title}")}</h2>'
                     f'<p>{escape(PROMPTS[number - 1])}</p><ol>{rows}</ol></article>')
    return '<div class="mj-exams-units">' + "".join(units) + '</div>'


def source_gaps(readings, talks):
    reading_items = []
    for row in readings:
        if row["status"] == "found" or row["priority"] not in {"assigned", "recommended"}:
            continue
        reading_items.append(
            f'<li><strong>Aula {escape(row["aula"])} · {escape(row["title"])}</strong>'
            f'<p>{escape(row.get("public_note", "Acesso à fonte ainda em conferência."))}</p></li>'
        )
    talks_open = [talk for talk in talks if not talk.get("sections") or talk["status"] == "partial"]
    talk_items = "".join(
        f'<li>{link(MOODLE + "url/view.php?id=" + talk["moodle_id"], talk["title"])}'
        f'<p>{"Síntese local; conferência com a transcrição pendente." if talk.get("sections") else "Transcrição ainda não confirmada."}</p></li>'
        for talk in talks_open
    )
    if not reading_items and not talk_items:
        return ""
    return f'''<section class="mj-exams-note" id="fontes-pendentes">
<h2>Fontes a conferir</h2>
<ul>{"".join(reading_items)}{talk_items}</ul>
</section>'''


def study_routes(routes):
    sections = []
    for route in routes:
        steps = "".join(f"<li>{link(*step)}</li>" for step in route["steps"])
        sections.append(
            f'<section><h3>{escape(route["title"])}</h3>'
            f'<ol>{steps}</ol>'
            f'<p>{escape(route["task"])}</p>'
            f'<p>{link(*route["practice"])}</p></section>'
        )
    return (
        '<article class="mj-exams-article" id="roteiros" aria-labelledby="roteiros-titulo">'
        '<h2 id="roteiros-titulo">Roteiros entre aulas</h2>'
        + "".join(sections) + "</article>"
    )


def overview(data):
    exam = data["past_exams"]
    sections = "".join(
        f'<section><h3>{escape(section["title"])}</h3>{paragraphs(section["paragraphs"])}</section>'
        for section in exam["sections"]
    )
    provenance = "".join(
        f'<li><strong>{escape(source["label"])}</strong> · {escape(source["coverage"])}</li>'
        for source in exam["sources"]
    )
    return page(
        "Preparação para as provas",
        "Releia os pontos decisivos de cada aula, compare as fontes do programa e resolva questões que exigem distinguir argumentos, exemplos e exceções.",
        '<nav class="mj-exams-nav" aria-label="Revisão">'
        + link("#unidades", "As 15 aulas")
        + link("#roteiros", "Roteiros entre aulas")
        + link("exames-palestras.html", "Palestras indicadas")
        + link("exames-bibliografia.html", "Leituras complementares")
        + link("#provas-anteriores", "Provas anteriores")
        + (link("#fontes-pendentes", "Fontes a conferir") if source_gaps(data["readings"], data["talks"]) else "")
        + '</nav><section id="unidades" aria-label="As três unidades">' + lesson_index() + '</section>'
        + study_routes(data["study_routes"])
        + '<article class="mj-exams-article" id="provas-anteriores"><h2>O que observar nas provas anteriores</h2>'
        + sections
        + f'<details class="mj-exams-source"><summary>Origem das questões e dos exemplos</summary><ul>{provenance}</ul></details></article>'
        + source_gaps(data["readings"], data["talks"]),
    )


def question_markup(aula, index, question):
    qid = f"mj-{aula}-q{index}"
    choices = "".join(
        f'<label><input type="radio" name="{qid}" value="{i}"><span>{escape(choice)}</span></label>'
        for i, choice in enumerate(question["choices"])
    )
    correct = question["choices"][question["answer"]]
    return f'''<form class="mj-exams-question" data-answer="{question["answer"]}" id="{qid}">
<fieldset>
 <legend><span>{index:02}</span> {escape(question["prompt"])}</legend>
 <div class="mj-exams-options">{choices}</div>
</fieldset>
<details class="mj-exams-answer">
 <summary>Conferir resposta</summary>
 <p class="mj-exams-verdict" role="status"></p>
 <p><strong>{escape(correct)}</strong></p>
 <p>{escape(question["why"])}</p>
 <p class="mj-exams-label">{escape(question["source"])}</p>
</details>
</form>'''


def study_lesson(record, talks, data_readings):
    aula = record["aula"]
    title = LESSONS[int(aula) - 1]
    notes = "".join(
        f'<section class="mj-exams-spread"><header><h3>{escape(section["title"])}</h3>'
        f'<p class="mj-exams-label">{escape(section["source"])} · {escape(section["locator"])}</p></header>'
        f'<div>{paragraphs(section["paragraphs"])}</div></section>'
        for section in record["sections"]
    )
    reading_guide = "".join(
        f'<li><strong>{escape(row["source"])} · {escape(row["locator"])}</strong>'
        f'<p>{escape(row["note"])}</p>'
        f'<p>{link("aula-{}.html#{}".format(aula, row["anchor"]), "Ver a passagem na aula")}</p></li>'
        for row in record["coverage"]
    )
    related = [
        link("exames-palestras.html#palestra-" + talk["moodle_id"], talk["title"])
        for talk in talks if aula in talk.get("aulas", []) and talk.get("sections")
    ]
    pointers = (
        '<details class="mj-exams-source"><summary>Palestras ligadas a esta aula</summary><ul>'
        + "".join(f'<li>{entry}</li>' for entry in related) + '</ul></details>'
        if related else ""
    )
    readings = [
        link("exames-bibliografia.html#leitura-" + row["moodle_ids"][0], row["title"])
        for row in data_readings if aula in row.get("aulas", []) and row.get("sections")
    ]
    if readings:
        pointers += '<details class="mj-exams-source"><summary>Leituras ligadas a esta aula</summary><ul>' + "".join(
            f'<li>{entry}</li>' for entry in readings
        ) + '</ul></details>'
    questions = "".join(question_markup(aula, index, question) for index, question in enumerate(record["questions"], 1))
    return f'''<section class="mj-exams-lesson" id="aula-{aula}" aria-labelledby="titulo-{aula}">
<header class="mj-exams-lesson-head">
 <p class="mj-exams-label">Aula {aula}</p>
 <h2 id="titulo-{aula}">{escape(title)}</h2>
 {link(f"aula-{aula}.html", "Voltar à aula completa →")}
</header>
<details class="mj-exams-source" id="leituras-{aula}">
 <summary>O que observar nas leituras</summary><ul>{reading_guide}</ul>
</details>
{notes}
{pointers}
<section class="mj-exams-practice" aria-labelledby="questoes-{aula}">
 <h3 id="questoes-{aula}">Questões de revisão</h3>
 {questions}
</section>
</section>'''


def unit_page(unit, data):
    number, roman, title, first, last = unit
    nav = (
        '<nav class="mj-exams-nav" aria-label="Aulas desta unidade">'
        + link("exames.html", "Todas as unidades")
        + "".join(link(f"#aula-{aula:02}", f"Aula {aula:02}") for aula in range(first, last + 1))
        + '</nav>'
    )
    records = "".join(study_lesson(data["lessons"][i - 1], data["talks"], data["readings"]) for i in range(first, last + 1))
    more = link(f"exames-{number + 1}.html", "Unidade seguinte →") if number < len(UNITS) else link("exames-palestras.html", "Palestras indicadas →")
    return page(f"{roman} · {title}", PROMPTS[number - 1], nav + records
                + f'<nav class="mj-exams-nav" aria-label="Continuar">{link("exames.html", "← Preparação para as provas")}{more}</nav>',
                kicker="Metodologia Jurídica · Preparação para as provas")


def talk_page(talks):
    contents = []
    for talk in talks:
        material = "".join(
            f'<section><h3>{escape(section["title"])}</h3>{paragraphs(section["paragraphs"])}</section>'
            for section in talk.get("sections", [])
        )
        if not material:
            material = '<p>Transcrição ainda não confirmada.</p>'
        related = ' · '.join(lesson_link(aula) for aula in talk.get("aulas", []))
        contents.append(f'''<article class="mj-exams-article" id="palestra-{talk["moodle_id"]}">
<header><p class="mj-exams-label">{escape(talk["speaker"] if talk["speaker"] != "Unknown" else "Aula 14")}</p>
<h2>{escape(talk["title"])}</h2>
<p>{link(MOODLE + "url/view.php?id=" + talk["moodle_id"], "Abrir no Moodle ↗")}</p></header>
{material}
<p class="mj-exams-label">{escape(talk.get("source_quality", ""))}</p>
{"<p>" + related + "</p>" if related else ""}
</article>''')
    return page("Palestras indicadas", "As palestras retomam questões do programa por meio de casos, pesquisas e debates próprios.",
                '<nav class="mj-exams-nav" aria-label="Revisão">' + link("exames.html", "← Preparação para as provas") + '</nav>'
                + "".join(contents))


def bibliography_page(readings):
    contents = []
    labels = {"recommended": "Leitura recomendada", "secondary": "Bibliografia secundária",
              "complementary": "Bibliografia complementar"}
    for row in readings:
        if row["priority"] not in labels:
            continue
        detail = row.get("sections", [])
        body = "".join(
            f'<section><h3>{escape(section["title"])}</h3>'
            '<p class="mj-exams-label">' + escape(section["locator"]) + '</p>'
            + paragraphs(section["paragraphs"]) + '</section>'
            for section in detail
        )
        related = " · ".join(lesson_link(aula) for aula in row.get("aulas", []))
        if not body:
            body = f'<p>{escape(row.get("public_note", "Conferência da leitura pendente."))}</p>'
        moodle = row["moodle_ids"][0]
        path = "resource" if moodle in {"6314049", "6314047", "6405954"} else "url"
        contents.append(
            f'<article class="mj-exams-article" id="leitura-{moodle}">'
            f'<header><p class="mj-exams-label">{labels[row["priority"]]}</p><h2>{escape(row["title"])}</h2>'
            f'<p>{link(MOODLE + path + "/view.php?id=" + moodle, "Abrir leitura no Moodle ↗")}</p></header>'
            + body + ("<p>" + related + "</p>" if related else "") + '</article>'
        )
    return page(
        "Leituras complementares",
        "O que a bibliografia recomendada, secundária e complementar acrescenta às questões do programa.",
        '<nav class="mj-exams-nav" aria-label="Revisão">' + link("exames.html", "← Preparação para as provas") + '</nav>'
        + "".join(contents),
    )


def main():
    data = json.loads((HERE / "exames.json").read_text(encoding="utf-8"))
    if [row["aula"] for row in data["lessons"]] != [f"{i:02}" for i in range(1, 16)]:
        raise SystemExit("São necessárias as 15 aulas, em ordem de programa.")
    pages = {
        "exames.html": overview(data),
        "exames-palestras.html": talk_page(data["talks"]),
        "exames-bibliografia.html": bibliography_page(data["readings"]),
    }
    for unit in UNITS:
        pages[f"exames-{unit[0]}.html"] = unit_page(unit, data)
    for fname, html in pages.items():
        (COURSE / fname).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
