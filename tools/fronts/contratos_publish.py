#!/usr/bin/env python3
"""Switch Teoria Geral dos Contratos to the 23 new lessons.

    python3 tools/fronts/contratos_publish.py <folder with m-01..m-23.html and assets/> [--partial]

Copies m-NN.html -> aula-NN.html plus the two lesson stylesheets, retires the old
companion pages (redirect stubs), re-points review sheets, flashcards and the
article index by topic, then rebuilds the front, search index and offline files.
Safe to re-run: pages already re-pointed carry a marker and are left alone.
--partial accepts missing lessons (for testing; do not commit the result).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = 'teoria-geral-dos-contratos'
COURSE = ROOT / 'courses' / SLUG
SHELL_SRC = ROOT / 'tools/shell/src/courses' / SLUG
MARK = '<!--repointed: 23 lessons-->'
N = [f'{i:02d}' for i in range(1, 24)]

# retired companion page -> new lesson that teaches its topic
SATELLITES = {
    'aula-01-consumo': '02', 'aula-01-elementos': '01', 'aula-02-estipulacao': '08',
    'aula-03-continuidade': '04', 'aula-03-informacao': '04', 'aula-03-silencio': '06',
    'aula-04-fundamentos': '09', 'aula-05-garantias': '12', 'aula-10-fundamentos': '23',
}

# (old lesson, old anchor) -> (new lesson, new anchor)
ANCHORS = {}
for row in '''
01 negocio 01 estrutura|01 operacao 01 funcao|01 norma 01 validade|01 consumo 02 destinatario|01 destino 02 juridica
02 liberdade 03 liberdade|02 relatividade 03 relatividade|02 conduta 03 terceiro|02 funcao-social 05 art421
03 c1 04 cooperacao|03 c3 06 tratativas|03 c4 06 proposta|03 c5 06 aceitacao|03 c6 06 tempo
04 estipulacao 08 estipulacao|04 promessa 08 fato-de-terceiro|04 nomeacao 08 pessoa-a-declarar
04 preliminar 09 meio-do-caminho|04 arras 09 arras-confirmatorias
05 vantagens 11 -|05 risco 11 -|05 defeitos 12 -|05 eviccao 12 -|05 forma 13 -|05 tempo 13 -
06 excecao 10 bilaterais|06 inseguridade 10 inseguridade|06 adesao 14 -|06 redes 14 -
07 intencao 15 -|07 criterios 15 -|07 protecao 15 -|07 qualificacao 15 -
08 circulacao 20 -|08 diferencas 20 -|08 vontade 20 -|08 responsabilidade 20 -
09 causas 17 -|09 lesao 17 -|09 remedios 19 -|09 riscos 18 -|09 base 18 -
10 c1 21 -|10 c2 23 -|10 c3 21 -|10 c4 21 -|10 c5 22 -|10 c6 22 -
'''.replace('\n', '|').split('|'):
    if row.strip():
        a, x, b, y = row.split()
        ANCHORS[a, x] = (b, None if y == '-' else y)

# a whole old lesson -> new lessons (group headings in the review sheets)
SPAN = {'01': ('01', '01–02'), '02': ('03', '03 e 05'), '03': ('04', '04 e 06'), '04': ('07', '07–09'),
        '05': ('11', '11–13'), '06': ('10', '10 e 14'), '07': ('15', '15–16'), '08': ('20', '20'),
        '09': ('17', '17–19'), '10': ('21', '21–23')}

# flashcards: new lesson of each card, in the file's original order
CARDS = ('02 02 01 01 02 03 03 05 03 04 05 04 05 07 07 09 07 06 06 06 06 06 08 08 08 09 09 '
         '10 11 12 12 11 13 14 13 14 13 15 16 15 15 16 15 15 15 16 17 17 18 17 17 '
         '18 18 18 19 18 18 18 18 18 18 19 18 20 20 20 20 20 23 23 23 23 23 21 21 21 21 '
         '22 22 22 22 22 22').split()

# article index: (code, first number) -> new lessons, the home lesson first
ARTICLES = [('CC', 104, 104, '01'), ('CC', 107, 107, '01 13'), ('CC', 108, 108, '13 09'), ('CC', 109, 109, '13'),
            ('CC', 111, 111, '06'), ('CC', 112, 112, '15 16'), ('CC', 113, 113, '15 04 16'), ('CC', 114, 114, '16'), ('CC', 117, 117, '01'),
            ('CC', 157, 157, '17 05'), ('CC', 178, 178, '17'), ('CC', 187, 187, '04 07'), ('CC', 234, 250, '23'),
            ('CC', 286, 303, '20'), ('CC', 317, 317, '18 19'), ('CC', 319, 320, '21'), ('CC', 392, 392, '11'),
            ('CC', 393, 393, '23'), ('CC', 394, 397, '22'), ('CC', 399, 399, '23'), ('CC', 416, 420, '09'),
            ('CC', 421, 421, '05 03 14'), ('CC', 422, 422, '04 07'), ('CC', 423, 423, '14 15'), ('CC', 424, 424, '14'),
            ('CC', 425, 425, '13 14'), ('CC', 427, 435, '06'), ('CC', 436, 440, '08'), ('CC', 441, 457, '12'),
            ('CC', 458, 461, '11'), ('CC', 462, 466, '09'), ('CC', 467, 471, '08'), ('CC', 472, 473, '21'),
            ('CC', 474, 475, '22'), ('CC', 476, 477, '10'), ('CC', 478, 478, '18 19'), ('CC', 479, 480, '19 18'),
            ('CC', 555, 555, '21'), ('CC', 608, 608, '03'), ('CC', 626, 626, '23'), ('CC', 682, 685, '21'),
            ('CC', 2035, 2035, '05'), ('CDC', 2, 4, '02'), ('CDC', 6, 6, '18 17 02'), ('CDC', 30, 35, '06 02'), ('CDC', 46, 47, '15 14 02'),
            ('CDC', 51, 51, '17 02'), ('CDC', 54, 54, '14 02'), ('CPC', 966, 966, '22')]

titles, ids, warnings = {}, {}, []


def copy_lessons(src, partial):
    missing = [n for n in N if not (src / f'm-{n}.html').is_file()]
    if missing and not partial:
        sys.exit(f'contratos_publish: missing {len(missing)} lesson(s): ' + ' '.join(f'm-{n}.html' for n in missing))
    for name in ('licao.css', 'licao-base.css'):
        if not (src / 'assets' / name).is_file():
            sys.exit(f'contratos_publish: missing assets/{name}')
        (COURSE / 'assets' / name).write_bytes((src / 'assets' / name).read_bytes())
    for n in N:
        if n in missing:
            continue
        page = (src / f'm-{n}.html').read_text(encoding='utf-8')
        page = re.sub(r'\bm-(\d\d)\.html', r'aula-\1.html', page)
        (COURSE / f'aula-{n}.html').write_text(page, encoding='utf-8')
        t = re.search(r'<title>(.*?) · Aula', page)
        titles[n] = t[1] if t else ''
        ids[n] = set(re.findall(r'\bid="([^"]+)"', page))
    print(f'lessons: {23 - len(missing)}/23 copied')


def retire_old():
    for name, n in SATELLITES.items():
        to = f'aula-{n}.html'
        (COURSE / f'{name}.html').write_text(
            '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="robots" content="noindex">\n'
            f'<meta http-equiv="refresh" content="0; url={to}">\n<link rel="canonical" href="{to}">\n'
            f'<title>Aula {n} · redirecionamento</title>\n</head>\n<body>\n'
            f'<p><a href="{to}">Ir para a aula canônica →</a></p>\n</body>\n</html>\n', encoding='utf-8')
    for p in SHELL_SRC.glob('aula-*.html'):  # the new lessons are built pages; old sources would overwrite them
        p.unlink()
    data_path = ROOT / f'tools/fronts/data/{SLUG}.json'
    data = json.loads(data_path.read_text(encoding='utf-8'))
    listed = {e['page'] for e in data['excluded_pages']}
    data['excluded_pages'] += [{'page': f'{s}.html', 'reason': f'Redirecionamento: o tema mora na Aula {n}.'}
                               for s, n in SATELLITES.items() if f'{s}.html' not in listed]
    data_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    build = ROOT / 'tools/offline_build.py'
    text = build.read_text(encoding='utf-8')
    text = re.sub(rf"\n    'courses/{SLUG}/aula-[^']*',[^\n]*", '', text)
    stubs = ''.join(f"\n    'courses/{SLUG}/{s}.html'," for s in sorted(SATELLITES))
    text = text.replace('OFFLINE_EXCLUDED_ROUTES = {', 'OFFLINE_EXCLUDED_ROUTES = {' + stubs, 1)
    build.write_text(text, encoding='utf-8')


def target(n, anchor=None):
    if anchor and anchor not in ids.get(n, ()):
        if n in ids:
            warnings.append(f'aula-{n}#{anchor} does not exist; linking the lesson')
        anchor = None
    return f'aula-{n}.html' + (f'#{anchor}' if anchor else '')


def named(n):
    return f'Aula {n} · {titles[n]}' if titles.get(n) else f'Aula {n}'


def repoint_review(name, old_range, new_range):
    path = COURSE / name
    s = path.read_text(encoding='utf-8')
    if MARK in s:
        return
    s = re.sub(r'>Aula (\d\d)<', lambda m: f'>Aula{"s" if len(SPAN[m[1]][1]) > 2 else ""} {SPAN[m[1]][1]}<', s)

    def link(m):
        head, old, anchor, tail, inner = m.groups()
        if anchor:
            if (old, anchor) not in ANCHORS:
                sys.exit(f'contratos_publish: {name}: no mapping for aula-{old}.html#{anchor}')
            n, new_anchor = ANCHORS[old, anchor]
            href = target(n, new_anchor)
            head = re.sub(r'aria-label="[^"]*"', f'aria-label="{named(n)}"', head)
            tail = re.sub(r'aria-label="[^"]*"', f'aria-label="{named(n)}"', tail)
            inner = re.sub(r'cap\. \d+', f'Aula {n}', inner)
            inner = re.sub(r'Aula \d\d · [^<]+', named(n), inner)
        else:
            n, span = SPAN[old]
            href = target(n)
            word = 'Aulas' if len(span) > 2 else 'Aula'
            inner = re.sub(rf'Aulas? {old}(?![\d–])', f'{word} {span}', inner)
        return f'{head}href="{href}"{tail}{inner}</a>'

    s = re.sub(r'(<a\b[^>]*?)href="aula-(\d\d)\.html(?:#([\w-]+))?"([^>]*>)(.*?)</a>', link, s, flags=re.S)
    s = s.replace(f'ulas {old_range}', f'ulas {new_range}')
    path.write_text(s.replace('<head>', '<head>\n' + MARK, 1), encoding='utf-8')


def repoint_cards():
    path = COURSE / 'cartoes.html'
    s = path.read_text(encoding='utf-8')
    if MARK in s:
        return
    start = s.index('var ALL=') + 8
    cards, end = json.JSONDecoder().raw_decode(s[start:])
    if len(cards) != len(CARDS):
        sys.exit(f'contratos_publish: cartoes.html has {len(cards)} cards, the map has {len(CARDS)}; update CARDS')
    for card, n in zip(cards, CARDS):
        card['a'], card['t'] = n, titles.get(n) or card['t']
        card['r'] = card['r'].replace('Veja a Aula 12.', 'Veja a Aula 18.')
    cards.sort(key=lambda c: c['a'])
    s = s[:start] + json.dumps(cards, ensure_ascii=False).replace('</', '<\\/') + s[start + end:]
    s = s.replace("n<=8:n>=9", "n<=14:n>=15")
    path.write_text(s.replace('<head>', '<head>\n' + MARK, 1), encoding='utf-8')


def repoint_articles():
    path = COURSE / 'artigos.html'
    s = path.read_text(encoding='utf-8')
    if MARK in s:
        return

    def row(m):
        label = re.sub(r'<[^>]+>', ' ', m[2])
        code, num = re.search(r'\b(CDC|CPC|CC)\b', label), re.search(r'\d[\d.]*', label)
        hit = code and num and next((a for a in ARTICLES
                                     if a[0] == code[1] and a[1] <= int(num[0].replace('.', '')) <= a[2]), None)
        if not hit:
            sys.exit(f'contratos_publish: artigos.html: no lesson mapped for "{label.strip()}"')
        links = ''.join(f'<a href="aula-{n}.html"{" class=home" if i == 0 else ""}>{n}</a>'
                        for i, n in enumerate(hit[3].split()))
        return m[1] + links + '</td>'

    s = re.sub(r'(<tr data-k=[^>]*><th scope="row">(.*?)</th>(?:(?!</tr>).)*?<td class="aulas">)(?:(?!</td>).)*</td>',
               row, s, flags=re.S)
    path.write_text(s.replace('<head>', '<head>\n' + MARK, 1), encoding='utf-8')


def main():
    args = [a for a in sys.argv[1:] if a != '--partial']
    if len(args) != 1:
        sys.exit(__doc__)
    copy_lessons(Path(args[0]).expanduser().resolve(), '--partial' in sys.argv)
    repoint_review('revisao-p1.html', '01 a 05', '01 a 13')
    repoint_review('revisao-p2.html', '06 a 10', '10, 13 a 19 e 21 a 23')
    p2 = COURSE / 'revisao-p2.html'
    page = p2.read_text(encoding='utf-8')
    notice = """<section class="rv-part" id="programa-p2">
<h2>O que entra na segunda prova</h2>
<p>Para a prova de 27 de novembro, a professora indicou no Moodle estes temas. Os demais assuntos desta revisão servem de apoio.</p>
<ul>
<li><a href="aula-10.html#inseguridade">Exceção de inseguridade</a></li>
<li><a href="aula-13.html">Contratos consensuais, formais e reais, principais e acessórios, de execução imediata, diferida e continuada</a></li>
<li><a href="aula-14.html">Contratos paritários e de adesão, mistos, coligados e conexos e união de contratos</a></li>
<li><a href="aula-15.html">Interpretação</a> e <a href="aula-16.html">aplicação aos casos</a></li>
<li><a href="aula-17.html">Revisão</a>, <a href="aula-18.html">fato superveniente</a> e <a href="aula-19.html">modificação e renegociação</a></li>
<li><a href="aula-21.html">Extinção, distrato e resilição</a>, <a href="aula-22.html">resolução</a> e <a href="aula-23.html#morte">morte</a>. A lista inclui também revogação e rescisão.</li>
</ul>
</section>"""
    if 'id="programa-p2"' not in page:
        page = page.replace('<main class="tgc-body">', '<main class="tgc-body">' + notice, 1)
        p2.write_text(page, encoding='utf-8')
    repoint_cards()
    repoint_articles()
    retire_old()
    stamp = "import sys; sys.path.insert(0, 'tools'); import assetver; assetver.run()"
    for step in (['tools/fronts/drawings/contratos_front.py'], ['-c', stamp], ['tools/build_search.py'], ['tools/offline_build.py']):
        subprocess.run([sys.executable, *step], cwd=ROOT, check=True, stdout=subprocess.DEVNULL if step[0] == '-c' else None)
    for w in sorted(set(warnings)):
        print('WARN', w)


if __name__ == '__main__':
    main()
