"""Fiches de révision du BFEM : tools/fiches-bfem/*.html → fiches/troisieme-<matiere>/.

Un fichier source par chapitre : <matiere>-<numero>-<slug>.html, avec un
commentaire de tête « titre: … | icone: … » puis les blocs <section class="box">.
Le programme (liste des chapitres) est dans <matiere>.json. Lancer ensuite
tools/generer-college.py, qui affiche les fiches et exercices dans leurs onglets.
"""
import html
import json
import re
import runpy
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SRC = RACINE / 'tools' / 'fiches-bfem'
NOMS = {'mathematiques': 'Mathématiques', 'physique-chimie': 'Physique-chimie', 'svt': 'SVT', 'histoire-geographie': 'Histoire-géographie', 'francais': 'Français', 'education-civique': 'Éducation civique', 'anglais': 'Anglais', 'espagnol': 'Espagnol', 'arabe': 'Arabe'}


def chapitres(matiere):
    r = []
    for p in sorted([*SRC.glob(f'{matiere}-*.html'), *SRC.glob(f'{matiere}-*.txt')]):
        n, slug = re.fullmatch(rf'{matiere}-(\d+)-(.+)', p.stem).groups()
        t = p.read_text(encoding='utf-8')
        if p.suffix == '.txt':
            titre, icone, corps = runpy.run_path(str(SRC.parent / 'fiches_bfem_texte.py'))['convertir'](t)
        else:
            titre, icone = re.match(r'<!-- titre: (.+?) \| icone: (.+?) -->', t).groups()
            corps = re.sub(r'\\\(.+?\\\)', lambda m: m[0].replace('<', '&lt;').replace('>', '&gt;'),
                           t.split('-->', 1)[1].strip(), flags=re.S)
        r.append(dict(n=int(n), slug=slug, titre=titre, icone=icone, corps=corps,
                      exos=len(re.findall(r'<h3>Exercice', corps)), href=f'fiches/troisieme-{matiere}/{slug}.html'))
    return sorted(r, key=lambda c: c['n'])


def main():
    modele = (RACINE / 'fiches/premiere-l1-maths/carre-racine-fonctions-reciproques.html').read_text(encoding='utf-8')
    tete, reste = modele.split('<title>', 1)
    style = reste.split('</title>', 1)[1].split('<body>', 1)[0]
    style = style.replace('</style>', '.box p,.box li{line-height:2}.box .cap{line-height:1.5}.box .katex .base{margin-top:.22em;margin-bottom:.22em}</style>', 1)
    pied = '</main>' + modele.rsplit('</main>', 1)[1]
    pilules = re.search(r'<span class="nav-pills">.*?</span>', modele, re.S)[0]
    for matiere, nom in NOMS.items():
        prog = json.loads((SRC / f'{matiere}.json').read_text(encoding='utf-8'))
        L = chapitres(matiere)
        out = RACINE / f'fiches/troisieme-{matiere}'
        out.mkdir(exist_ok=True)
        for i, c in enumerate(L):
            assert c['titre'] == prog['programme'][c['n'] - 1], c['titre']
            t = html.escape(c['titre'])
            retour = f'../../college/bfem/{matiere}/#fiches'
            nav = ''.join(f'<a class="back" href="{v["slug"]}.html">{a}{html.escape(v["titre"])}{b}</a> '
                          for v, a, b in ((L[i-1] if i else None, '← ', ''), (L[i+1] if i + 1 < len(L) else None, '', ' →')) if v)
            corps = c['corps']
            if matiere == 'arabe':  # texte tout en arabe : lecture de droite à gauche
                corps = re.sub(r'<(p|td|th|b)>([^<]*[\u0600-\u06ff][^<]*)</\1>', lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', m[2])
                               else f'<p dir="rtl">{m[2]}</p>' if m[1] == 'p' else f'<{m[1]}><bdi dir="rtl">{m[2]}</bdi></{m[1]}>', corps)
                # Paragraphe arabe avec du gras : de droite à gauche aussi.
                corps = re.sub(r'<p>((?:[^<]|</?(?:b|strong)>)*[\u0600-\u06ff](?:[^<]|</?(?:b|strong)>)*)</p>', lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', re.sub('<[^>]+>', '', m[1])) else f'<p dir="rtl">{m[1]}</p>', corps)
                # Flèches et séparateurs entre deux mots arabes : garder le sens de lecture français.
                corps = re.sub(r' ([→;+=:]) ', ' \u200e\\1\u200e ', corps)
            page = (tete + f'<title>{t} – Fiche BFEM Troisième · {nom}</title>' + style + f'<body>\n{pilules}\n'
                    f'<header class="hero"><div class="ico">{c["icone"]}</div><h1>{t}</h1><p>Fiche de révision · BFEM · Troisième · {nom} · '
                    f'Chapitre {c["n"]} · {c["exos"]} exercices corrigés</p></header>\n<main>\n'
                    f'<a class="back" href="{retour}">← {nom} du BFEM</a>\n{corps}\n<div>{nav}</div>\n'
                    f'<p class="foot">Support pédagogique original, non officiel, à faire relire par un professeur. {html.escape(prog["source"])} '
                    'Exercices originaux ; les situations sont fictives.</p>\n' + pied)
            (out / f'{c["slug"]}.html').write_text(page, encoding='utf-8')
        print(matiere, len(L), 'fiches /', len(prog['programme']), 'chapitres')


if __name__ == '__main__':
    main()
