#!/usr/bin/env python3
"""Switch Constitucional I to its 25 rebuilt lessons and the tree front. Safe to run again.

Lessons are recopied on every run (rerun when a redrawn lesson is finished). The review sheet,
cards and atlas are re-pointed once; a MARK keeps later runs from touching them.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SLUG = 'direito-constitucional-i'
C = ROOT / 'courses' / SLUG
DATA = ROOT / 'tools/fronts/data' / f'{SLUG}.json'
MACHINE = ROOT.parent / 'wt-machine-site/courses' / SLUG
SOL = ROOT.parent / 'wt-constitucional-sol/courses' / SLUG
FROM_SOL = {1, 2, 3, 4, 5, 17, 18}
MARK = '<!-- repontado: consti gen5 -->'
PROF = 'Profa. Vivian Caminha'
OLD_PROF = 'Profa. Roberta Camineiro Baggio'

# retired companion page -> lesson that now teaches its topic
RETIRED = {
    'aula-03-republica': 8, 'aula-04-casos': 10, 'aula-06-casos': 12, 'aula-06-casos-precatorios': 12,
    'aula-07-casos': 12, 'aula-15-casos': 22, 'aula-16-casos': 22, 'aula-18-casos': 21,
    'aula-18-limites': 21, 'aula-19-casos': 21, 'aula-21-casos': 22, 'aula-22-retrocesso': 23,
}

# Review sheet: one target per "Reler" link, in page order (None: nothing teaches it, link removed)
REVIEW = [
    '06#filadelfia', '06#disputa', '07#compromisso-congresso', '04#acordo', '05#direitos', '04#soberania',
    '03#ontologia', '03', '09#forca-normativa', '09#folha-de-papel',
    '01#fundacao', '04#acordo', '04#fontes', '03#forma', '03#ontologia', '08#imperio', '08#oscilacoes',
    '10#marbury-e-kelsen', '10#marbury-e-kelsen', '10#arquitetura-atual', '10#arquitetura-atual', None,
]

# Atlas: one target per lesson link, in page order
ATLAS = [
    '04#acordo', '06#filadelfia', '05#direitos', '08#imperio', '08#imperio', '08#republica-federativa',
    '08#oscilacoes', '08#oscilacoes', '08#oscilacoes', '08#oscilacoes', '08#oscilacoes',
    '10#marbury-e-kelsen', '10#marbury-e-kelsen', None,
]

# Flashcards: card number (order of the old deck) -> target. Missing numbers have no lesson.
CARDS = {}


def cards(spec):
    for item in spec.split():
        nums, target = item.split(':')
        first, _, last = nums.partition('-')
        for n in range(int(first), int(last or first) + 1):
            CARDS[n] = target


cards('''
0:01#governo-limitado 1:01#coroa 2:04#acordo 3:04#comuns 4:01#fundacao 5:01
6:02#sentidos-materiais 7:03#origem 8:03#reforma 9:03#extensao 10:03#ontologia 11:03#brasil
12-13:08#imperio 14:08#republica-federativa 15-17:08#oscilacoes
18:10#vicio-e-guardiao 19-20:10#marbury-e-kelsen 21:10#historia-brasil 22-23:10#arquitetura-atual
30:11#natureza 31:11#titular 32-33:11 34:12#clausulas-petreas 35:13
36:12#poder-reformador 37:12 38:12#clausulas-petreas 39:12#alcance-e-implicitos 40:12#rito-e-tempo 41:12#poder-reformador
48:14 49:14#tres-pedidos 50-51:14#graus-de-eficacia 52:14 53:14#criticas-e-aplicacao-imediata
60:15#regras-principios 61:10#arquitetura-atual 62:15 63-65:15#modelo-neves
66-69:15#regras-principios 70-71:15#limites-ponderacao
72:16#novacao 73:16#forma-e-conteudo 74-75:16#tres-correntes 76-77:16#vias-de-controle
78-79:17#direito-estrangeiro 81-82:17#incorporacao 83:17#depositario
84:18#direito-fundamental 86:04#consentimento 87-88:19#dimensoes 89:19#brasil
90-93:18#catalogo 94:17#hierarquia 95:18#catalogo 96-97:18#funcoes 98-99:18#titularidade
100:18#protecao-e-acesso 101:18#titularidade 102-104:18#aplicacao 105:14#funcao-e-eficacia 106:18#aplicacao
107:20#particulares 108-110:22#familia 111:18#funcoes 112:20#particulares 113:22#familia
114-117:18#restricoes 118:15#regras-principios 119:18#restricoes
126:20#consciencia 127:20#laicidade 128:20 129:20#escusa 130:20#limites
132:21#liberdades 133:21#limites 134:21#censura 135:21#autoria 136:21#resposta 137:21#limites
138-143:21#lei-de-imprensa 144-145:21#liberdades 147:21#liberdades 148:18#restricoes 149:21#autoria
150-155:21#lei-de-imprensa
156:24#tres-coisas 157:24#estado 158:24#criterios 159:24#estado 160:24#terreno-parado 161:24#usucapiao
162-163:22#sem-nome 164:22#consentimento 165-171:22#familia
174:23#promessa 175:23#deveres 176:23#promessa 177:23#reserva 178:23#ativismo 179:23#piso
180-182:24#moradia 183:24#terreno-parado 184-185:24#usucapiao
186:25#direito-dever 187:25#antes-depois 188-190:25#direito-dever 191:25#direito-dever
192:25#terra 193:25#cultura 194-197:25#terra
198:01#coroa 199:03#forma 201:10#vicio-e-guardiao 203:11#titular 204:12#rito-e-tempo 206:14
208:12#clausulas-petreas 209:15#regras-principios
212:19#dimensoes 213:18#catalogo 214:19#garantias 215:20#associacao 217:18#restricoes 219:20#acomodacao
220:21#censura 221:21#lei-de-imprensa 223:21#lei-de-imprensa 224:24#terreno-parado 225:22#familia
227:23#promessa 228:24#moradia
''')


def lesson_title(n):
    return re.search(r'<title>(.*?) · Aula', (C / f'aula-{n:02d}.html').read_text(encoding='utf-8')).group(1)


def href(target):
    n, _, anchor = target.partition('#')
    page = f'aula-{n}.html'
    if anchor:
        assert re.search(rf'\bid="{anchor}"', (C / page).read_text(encoding='utf-8')), f'{page}#{anchor} missing'
        return f'{page}#{anchor}'
    return page


def copy_lessons():
    (C / 'assets').mkdir(exist_ok=True)
    styles = ROOT.parent / 'wt-fronts-objeto/courses' / SLUG / 'assets'
    for name in ('licao-base.css', 'licao.css'):
        shutil.copyfile(styles / name, C / 'assets' / name)
    for n in range(1, 26):
        src = (SOL if n in FROM_SOL else MACHINE) / f'm-{n:02d}.html'
        page = re.sub(r'\bm-(\d\d)\.html', r'aula-\1.html', src.read_text(encoding='utf-8'))
        (C / f'aula-{n:02d}.html').write_text(page, encoding='utf-8')


def retire_old():
    for stem, n in RETIRED.items():
        to = f'aula-{n:02d}.html'
        (C / f'{stem}.html').write_text(
            '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="robots" content="noindex">\n'
            f'<meta http-equiv="refresh" content="0; url={to}">\n<link rel="canonical" href="{to}">\n'
            f'<title>Aula {n:02d} · redirecionamento</title>\n</head>\n<body>\n'
            f'<p><a href="{to}">Ir para a aula canônica →</a></p>\n</body>\n</html>\n', encoding='utf-8')
    shutil.rmtree(ROOT / 'tools/shell/src/courses' / SLUG, ignore_errors=True)  # old sources would overwrite
    data = json.loads(DATA.read_text(encoding='utf-8'))
    stubs = [f'{s}.html' for s in RETIRED]
    data['excluded_pages'] = [e for e in data['excluded_pages'] if e['page'] not in stubs] + [
        {'page': f'{s}.html', 'reason': f'Redirecionamento: o tema mora na Aula {n:02d}.'} for s, n in RETIRED.items()]
    data['prof'] = PROF
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    off = ROOT / 'tools/offline_build.py'
    text = re.sub(rf"\n    'courses/{SLUG}/aula-[^']*',[^\n]*", '', off.read_text(encoding='utf-8'))
    block = ''.join(f"\n    'courses/{SLUG}/{p}',  # redirect stub" for p in stubs)
    off.write_text(text.replace('OFFLINE_EXCLUDED_ROUTES = {', 'OFFLINE_EXCLUDED_ROUTES = {' + block, 1), encoding='utf-8')


def professor():
    shell = ROOT / 'tools/fronts/shell' / f'{SLUG}.html'
    shell.write_text(shell.read_text(encoding='utf-8').replace(OLD_PROF, PROF), encoding='utf-8')
    path = ROOT / 'tools/fronts/data/professors.json'
    text = path.read_text(encoding='utf-8')
    for person in json.loads(text):
        if person['name'] == 'Roberta Camineiro Baggio' and SLUG in person['courses']:
            # edit only that person's list, keeping the file's own formatting
            at = text.index(person['name'])
            end = text.index(']', at)
            block = re.sub(rf'\s*"{SLUG}",?', '', text[at:end])
            block = re.sub(r',(\s*)$', r'\1', block)
            path.write_text(text[:at] + block + text[end:], encoding='utf-8')
            json.loads(path.read_text(encoding='utf-8'))


def one_by_one(text, pattern, targets, change):
    found = list(re.finditer(pattern, text, re.S))
    assert len(found) == len(targets), f'{len(found)} links, {len(targets)} targets'
    for m, target in reversed(list(zip(found, targets))):
        text = text[:m.start()] + (change(m, target) if target else '') + text[m.end():]
    return text


def repoint_review():
    path = C / 'revisao-p1.html'
    text = path.read_text(encoding='utf-8')
    if MARK in text:
        return

    def change(m, target):
        label = re.sub(r'^Reler: Aula \d\d(?: \([^)]*\))? · ', '', m.group(2))
        return f'{m.group(1)}href="{href(target)}">Reler: Aula {target[:2]} · {label}</a>'

    text = one_by_one(text, r'(<a (?:class="reler-i" )?)href="aula[^"]*">(Reler:[^<]*)</a>', REVIEW, change)
    text = text.replace('<p class="reler"></p>', '').replace('Aulas 01 a 04', 'Aulas 01 a 10')
    path.write_text(text.replace('</body>', MARK + '\n</body>'), encoding='utf-8')


def repoint_atlas():
    path = C / 'atlas-constitucional.html'
    text = path.read_text(encoding='utf-8')
    if MARK in text:
        return

    def change(m, target):
        return f'<a href="{href(target)}">Aula {target[:2]} · {m.group(1)}</a>'

    text = one_by_one(text, r'<a href="aula-[^"]*">Aula \d\d · (.*?)</a>', ATLAS, change)
    text = text.replace('Direito Constitucional I · Aulas 01 a 05', 'Direito Constitucional I · Aulas 04 a 10')
    path.write_text(text.replace('</body>', MARK + '\n</body>'), encoding='utf-8')


def repoint_cards():
    path = C / 'cartoes.html'
    text = path.read_text(encoding='utf-8')
    if MARK in text:
        return
    start = text.index('var ALL=') + len('var ALL=')
    deck, end = json.JSONDecoder().raw_decode(text, start)
    assert len(deck) == 231, 'deck changed: check the CARDS numbers'
    titles = {n: lesson_title(n) for n in range(1, 26)}
    for i, card in enumerate(deck):
        card['o'] = card['a']  # saved progress is keyed by the old number
        target = CARDS.get(i)
        if target:
            n = int(target[:2])
            card.update(a=f'{n:02d}', t=titles[n], href=href(target))
        else:
            card.update(a='extra', t='Sem aula correspondente', href='')
    deck.sort(key=lambda c: c['a'])  # stable; "extra" goes last
    text = text[:start] + json.dumps(deck, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + text[end:]
    for old, new in (
        ("hash(c.a+'|'+c.q)", "hash(c.o+'|'+c.q)"),
        ("o.textContent='Aula '+c.a+' · '+c.t", "o.textContent=c.href?'Aula '+c.a+' · '+c.t:c.t"),
        ("var link=document.createElement('a');link.href=cur.href;link.textContent='Aula '+cur.a;"
         "$('where').replaceChildren(link,document.createTextNode(' · '+cur.t))",
         "if(cur.href){var link=document.createElement('a');link.href=cur.href;link.textContent='Aula '+cur.a;"
         "$('where').replaceChildren(link,document.createTextNode(' · '+cur.t))}else $('where').textContent=cur.t"),
    ):
        assert old in text, old
        text = text.replace(old, new)
    path.write_text(text.replace('</body>', MARK + '\n</body>'), encoding='utf-8')


def backstage():
    path = ROOT / 'tools/build_backstage.py'
    text = path.read_text(encoding='utf-8')
    text = re.sub(rf'(\("{SLUG}", "[^"]*", "[^"]*", )"[^"]*", "legacy", "[^"]*"\)',
                  r'\1"25-lesson Gen 5 build with new diagrams and the living-tree front", "gen5", "Gen 5 · Live")', text)
    text = re.sub(r'(\("Direito Constitucional I", )"Legacy live · (46 sources[^"]*", "[^"]*", "[^"]*", "ok", )"Ready for Gen 5"',
                  r'\1"Gen 5 live · \2"Live"', text)
    path.write_text(text, encoding='utf-8')


def main():
    copy_lessons()
    professor()
    retire_old()
    repoint_review()
    repoint_atlas()
    repoint_cards()
    backstage()
    for cmd in (['tools/fronts/drawings/consti_arvore.py'],
                ['-c', "import sys; sys.path.insert(0,'tools'); import assetver; assetver.run()"],
                ['tools/build_backstage.py'], ['tools/build_search.py'], ['tools/offline_build.py']):
        subprocess.run([sys.executable, *cmd], check=True, cwd=ROOT)
        if cmd == ['tools/build_backstage.py']:  # its mirrors of other courses are not ours to change
            subprocess.run(['git', 'checkout', '-q', '--', 'backstage/courses', f':!backstage/courses/{SLUG}'],
                           check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
