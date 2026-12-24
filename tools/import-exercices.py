"""Import the exercise catalogue from the supplied ZIP, not its application code.

Usage: python3 tools/import-exercices.py /path/to/archive.zip
"""
from collections import defaultdict
from html import escape, unescape
import json
import os
from pathlib import Path
import re
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'exercices'
SERIES = {'s1': 'S1', 's2': 'S2', 'l1': "L'1", 'l2': 'L2'}
MAT = {'maths': 'Mathématiques', 'physique': 'Sciences physiques', 'svt': 'SVT',
       'francais': 'Français', 'philosophie': 'Philosophie',
       'histoire-geographie': 'Histoire-géographie', 'anglais': 'Anglais'}
GROUP = {'maths': 'maths', 'pc': 'physique', 'svt': 'svt', 'philosophie': 'philosophie',
         'francais': 'francais', 'histoire': 'histoire-geographie',
         'geographie': 'histoire-geographie', 'anglais': 'anglais'}
SAFE_TAG = re.compile(r'(</?(?:li|strong|p|ol|em|br|blockquote|ul|td|tr|th|b|table|thead|tbody)\s*/?>)', re.I)


def body_html(text):
    # Keep passive formatting only; never import scripts, attributes or URLs.
    return ''.join(p if i % 2 else escape(unescape(p), quote=False)
                   for i, p in enumerate(SAFE_TAG.split(text)))


CSS = '''
:root{color-scheme:light dark;--paper:#f7f8fb;--card:#fff;--ink:#18283e;--muted:#475a70;--line:#d5e0e9;--accent:#16516d;--correct:#edf6f3}
@media(prefers-color-scheme:dark){:root{--paper:#121c27;--card:#1a2938;--ink:#e9f1f7;--muted:#b5c7d7;--line:#3a5168;--accent:#9ed9f5;--correct:#193932}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:1rem/1.55 system-ui,sans-serif}
main{max-width:54rem;margin:auto;padding:1.3rem 1rem 3rem}a{color:var(--accent);text-underline-offset:.18em}a:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
h1,h2,h3{line-height:1.2}h1,h2{font-family:Georgia,serif}h1{font-size:clamp(1.85rem,5vw,3.15rem);margin:.35em 0}h2{font-size:1.55rem}h3{font-size:1.08rem}
.intro{border-bottom:2px solid var(--accent);padding:.8rem 0 1.2rem}.label{font:700 .77rem/1.4 ui-monospace,monospace;text-transform:uppercase;letter-spacing:.09em;color:var(--accent)}.muted{color:var(--muted)}
.jump{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.1rem 0}.jump a{border:1px solid var(--line);border-radius:.5rem;padding:.35rem .75rem;background:var(--card)}
.unit{margin:1rem 0 1.6rem;padding:1rem 1.2rem;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:.5rem;overflow-wrap:break-word;scroll-margin-top:1rem}
.unit h3{margin:.25rem 0 .75rem}.chapters{padding-left:1.4rem}.chapters li{margin:.65rem 0}.chapters small{color:var(--muted);display:inline-block;margin-left:.35rem}
/* Liste des chapitres d'exercices : mêmes cartes colorées que les fiches */
.chapters{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;counter-reset:ch}
.chapters li{margin:0;counter-increment:ch;border-radius:16px;padding:14px 16px;color:#fff;background:linear-gradient(135deg,var(--c1,#1b5fc4),var(--c2,#4aa3ff));box-shadow:0 2px 6px rgba(20,30,60,.15);overflow-wrap:anywhere}
.chapters li:nth-child(6n+2){--c1:#1e8449;--c2:#58d68d}.chapters li:nth-child(6n+3){--c1:#16a085;--c2:#48c9b0}.chapters li:nth-child(6n+4){--c1:#8e44ad;--c2:#c39bd3}.chapters li:nth-child(6n+5){--c1:#d35400;--c2:#f5b041}.chapters li:nth-child(6n+6){--c1:#7d3c98;--c2:#d7bde2}
.chapters li::before{content:counter(ch);display:block;font:700 1.5rem ui-monospace,monospace}
.chapters li a{display:block;color:#fff;font-weight:700;text-decoration:none;margin-top:4px}.chapters li a:hover{text-decoration:underline}
.chapters li small{display:block;margin:2px 0 0;color:#fff;opacity:.9}
details{background:var(--correct);border:1px solid var(--line);border-radius:.5rem;margin-top:1rem}summary{cursor:pointer;padding:.7rem 1rem;color:var(--accent);font-weight:700}details>div{padding:0 1rem .5rem}.content{overflow-x:auto}table{border-collapse:collapse}td,th{border:1px solid var(--line);padding:.35em}blockquote{border-left:2px solid var(--line);margin-inline:0;padding-inline:1rem}
'''
MATH = '''<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']]}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>'''


def page(title, prefix, content, math=False):
    return (f'<!doctype html>\n<html lang="fr"><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)} · Annales du Bac Sénégal</title>'
            f'<link rel="icon" href="{prefix}icon-192.png"><style>{CSS}</style>'
            f'{MATH if math else ""}<body><main>{content}</main></body></html>\n')


def update_link(path, href, label, marker='</header>', key='exercices'):
    if not path.is_file():
        return False
    text = path.read_text()
    ident = f'id="lien-{key}"'
    if ident not in text:
        if marker not in text:
            raise ValueError(f'Point d’insertion absent : {path}')
        link = (f'<p {ident} style="max-width:760px;margin:10px auto;padding:0 16px">'
                f'<a href="{escape(href)}" style="display:inline-block;padding:.35em .65em;'
                f'border:1px solid currentColor;border-radius:.4em;font-weight:700">'
                f'{escape(label)}</a></p>')
        text = text.replace(marker, marker + '\n' + link, 1)
        path.write_text(text)
    return True


rows = defaultdict(lambda: defaultdict(list))
chapters = {}
with ZipFile(sys.argv[1]) as z:
    catalogue = json.loads(z.read('data/catalogue.json'))
    for family in catalogue['matieres']:
        for ch in family['chapitres']:
            cid = ch['id']
            assert re.fullmatch(r'[a-z0-9-]+', cid) and cid not in chapters
            src = json.loads(z.read(ch['fichier']))
            is_mock = family['id'].startswith('sujets-blancs')
            mat = GROUP[cid.split('-')[1]] if is_mock else GROUP[family['id'].split('-')[0]]
            exs = src['exercices']
            assert exs and all(e[k].strip() for e in exs for k in ('titre', 'enonce', 'corrige'))
            chapters[cid] = (ch['titre'], exs, mat, is_mock, family['series'])
            for ser in family['series']:
                rows[ser.lower()][mat].append(cid)

OUT.mkdir(exist_ok=True)
for cid, (title, exs, mat, is_mock, series) in chapters.items():
    ser_label = ' · '.join(SERIES[s.lower()] for s in series)
    back = ' · '.join(f'<a href="./#{s.lower()}-{mat}">{SERIES[s.lower()]}</a>' for s in series)
    blocks = []
    for i, ex in enumerate(exs, 1):
        ex_title = escape(ex['titre'])
        number = f'Exercice {i}' if not is_mock else f'Partie {i}'
        blocks.append(f'<article class="unit" id="exercice-{i}"><div class="label">{number} · '
                      f'{escape(ex["niveau"])}</div><h2>{ex_title}</h2>'
                      f'<div class="content enonce">{body_html(ex["enonce"])}</div>'
                      '<details><summary>Voir le corrigé</summary>'
                      f'<div class="content corrige">{body_html(ex["corrige"])}</div></details></article>')
    jump = '' if len(exs) < 2 else '<nav class="jump" aria-label="Dans cette page">' + ''.join(
        f'<a href="#exercice-{i}">{"Partie" if is_mock else "Exercice"} {i}</a>'
        for i in range(1, len(exs) + 1)) + '</nav>'
    content = (f'<nav aria-label="Retour aux exercices">Retour au catalogue : {back} · '
               '<a href="../">Accueil</a></nav><header class="intro">'
               f'<div class="label">{escape(MAT[mat])} · {escape(ser_label)}</div>'
               f'<h1>{escape(title)}</h1><p class="muted">Entraînement — hors annales officielles. '
               'Cherchez d’abord, puis ouvrez le corrigé.</p></header>')
    (OUT / f'{cid}.html').write_text(page(title, '../', content + jump + ''.join(blocks), math=True))

sections = []
subject_links = 0
for ser, label in SERIES.items():
    sections.append(f'<section id="{ser}"><h2>Série {escape(label)}</h2>')
    for mat, name in MAT.items():
        ids = sorted(rows[ser][mat], key=lambda i: chapters[i][3])
        if not ids:
            continue
        section = f'{ser}-{mat}'
        items = []
        for cid in ids:
            title, exs, _, is_mock, _ = chapters[cid]
            n = len(exs)
            badge = 'Sujet blanc corrigé' if is_mock else f'{n} exercice{"s" if n > 1 else ""}'
            items.append(f'<li><a href="{cid}.html">{escape(title)}</a> <small>{badge}</small></li>')
        sections.append(f'<section class="unit" id="{section}"><h3>{escape(name)}</h3>'
                        f'<ol class="chapters">{"".join(items)}</ol></section>')
        subject_links += update_link(ROOT / ser / mat / 'index.html', f'../../exercices/#{section}',
                                     'Exercices corrigés par chapitre')
    sections.append('</section>')
    update_link(ROOT / ser / 'index.html', f'../exercices/#{ser}', 'Exercices corrigés de la série')

total = sum(len(e) for _, e, _, _, _ in chapters.values())
mock_count = sum(mock for _, _, _, mock, _ in chapters.values())
(OUT / 'index.html').write_text(page('Exercices corrigés par chapitre', '../',
    '<nav><a href="../">← Accueil</a></nav><header class="intro"><div class="label">Cahier d’entraînement · Terminale</div>'
    '<h1>Exercices corrigés par chapitre</h1><p>Choisissez votre série, puis votre matière. '
    f'Le catalogue contient {len(chapters) - mock_count} chapitres et thèmes, et {mock_count} sujets blancs.</p></header>'
    '<nav class="jump" aria-label="Choisir une série">' + ''.join(
        f'<a href="#{s}">{escape(label)}</a>' for s, label in SERIES.items()) + '</nav>' + ''.join(sections)))

# Direct links on the existing maths revision sheets, where the topics match.
fiches = {
    's1': {'arithmetique': ['maths-s1-arithmetique'], 'geometrie-espace': ['maths-s1-espace'],
           'fonctions': [f'maths-tc-ch{i:02}' for i in range(1, 6)], 'integrales': ['maths-tc-ch06'],
           'equations-diff': ['maths-tc-ch07'], 'suites-probas': ['maths-tc-ch08', 'maths-tc-ch10']},
    's2': {'fonctions': ['maths-tc-ch01', 'maths-tc-ch03'], 'limites-primitives': ['maths-tc-ch02', 'maths-tc-ch06'],
           'exp-log': ['maths-tc-ch04', 'maths-tc-ch05'], 'integrales': ['maths-tc-ch06'],
           'equations-diff': ['maths-tc-ch07'], 'suites': ['maths-tc-ch08'],
           'complexes': ['maths-tc-ch09'], 'probas': ['maths-tc-ch10']},
}
for ser, slugs in fiches.items():
    for slug, ids in slugs.items():
        path = ROOT / 'fiches' / ser / (slug + '.html')
        for cid in ids:
            title = re.sub(r'^Chapitre [^:]+ : ', '', chapters[cid][0])
            assert update_link(path, f'../../exercices/{cid}.html', f'Exercices corrigés : {title}',
                               marker='</h1>', key=cid)

home = ROOT / 'index.html'
text = home.read_text()
if 'href="exercices/"' not in text:
    assert '<a href="#methode">Méthode</a>' in text
    text = text.replace('<a href="#methode">Méthode</a>',
                        '<a href="exercices/">Exercices</a>\n      <a href="#methode">Méthode</a>', 1)
    assert '<div class="search" id="recherche">' in text
    text = text.replace('<div class="search" id="recherche">',
                        '<p><a href="exercices/">S’entraîner avec les exercices corrigés par chapitre →</a></p>\n'
                        '    <div class="search" id="recherche">', 1)
    home.write_text(text)

print(f'{len(chapters)} pages de contenu, dont {mock_count} sujets blancs ; {total} entrées corrigées ; '
      f'{subject_links} pages matière reliées ; {sum(map(len, fiches.values()))} fiches maths reliées.')
