"""Fiches leçons de Seconde : tools/fiches-seconde/<ensemble>-<n>-<slug>.txt → fiches/seconde-<serie>-<matiere>/.

programmes.json : ensemble → matiere, series, source, intro (HTML), programme (titres dans l'ordre).
Une fiche commune à S et L n'est écrite qu'une fois. Écrit aussi tools/fiches-seconde-index.json, lu par
generer-lycee.py. Ordre : generer-fiches-seconde.py puis generer-lycee.py. Mini-format : fiches_bfem_texte.py
(+ schémas en une ligne de fiches_seconde_schemas.py).
"""
import html
import json
import re
from pathlib import Path

from fiches_bfem_texte import convertir
from fiches_seconde_schemas import developper

RACINE = Path(__file__).resolve().parent.parent
SRC = RACINE / 'tools' / 'fiches-seconde'


def main():
    prog = json.loads((SRC / 'programmes.json').read_text(encoding='utf-8'))
    modele = (RACINE / 'fiches/premiere-l1-maths/carre-racine-fonctions-reciproques.html').read_text(encoding='utf-8')
    tete, reste = modele.split('<title>', 1)
    style = reste.split('</title>', 1)[1].split('<body>', 1)[0].replace(
        '</style>', '.box p,.box li{line-height:1.9}.box .cap{line-height:1.5}.box .katex .base{margin-top:.2em;margin-bottom:.2em}'
        '.box:first-of-type{background:linear-gradient(180deg,rgba(27,95,196,.10),transparent 70%),var(--card)}.box b{color:var(--c1)}'
        ':root[data-theme="dark"] .box b,:root[data-theme="dark"] .box h2{color:#8fb3ff}</style>', 1)
    pied = '</main>' + modele.rsplit('</main>', 1)[1]
    pilules = re.search(r'<span class="nav-pills">.*?</span>', modele, re.S)[0]
    index = {}
    for ens, p in prog.items():
        L = []
        for f in SRC.glob(f'{ens}-*.txt'):
            m = re.fullmatch(rf'{re.escape(ens)}-(\d+)-(.+)', f.stem)
            if not m: continue
            titre, icone, corps = convertir(developper(f.read_text(encoding='utf-8')))
            assert titre == p['programme'][int(m[1]) - 1], (f.name, titre, p['programme'][int(m[1]) - 1])
            assert '**' not in corps, f.name
            L.append(dict(n=int(m[1]), slug=m[2], titre=titre, icone=icone, corps=corps, exos=len(re.findall('<h3>Exercice', corps))))
        L.sort(key=lambda c: c['n'])
        for s in p['series']:
            nom = p['nom']; S = s.upper(); cle = f"{s}/{p['matiere']}"
            out = RACINE / f"fiches/seconde-{s}-{p['matiere']}"
            out.mkdir(exist_ok=True)
            e = index.setdefault(cle, dict(intro=p['intro'], chapitres=[], pretes={}))
            garde = lambda n: s in p.get('seuls', {}).get(str(n), p['series'])  # leçons réservées à une série
            e['chapitres'] += [x for n, x in enumerate(p['programme'], 1) if garde(n)]
            LS = [c for c in L if garde(c['n'])]
            for i, c in enumerate(LS):
                t = html.escape(c['titre'])
                nav = ''.join(f'<a class="back" href="{v["slug"]}.html">{a}{html.escape(v["titre"])}{b}</a> '
                              for v, a, b in ((LS[i-1] if i else None, '← ', ''), (LS[i+1] if i + 1 < len(LS) else None, '', ' →')) if v)
                corps = c['corps']
                if p.get('rtl'):
                    corps = re.sub(r'<(p|td|th|b|li)>([^<]*[\u0600-\u06ff][^<]*)</\1>', lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', m[2])
                                   else f'<p dir="rtl">{m[2]}</p>' if m[1] == 'p' else f'<{m[1]}><bdi dir="rtl">{m[2]}</bdi></{m[1]}>', corps)
                    # Paragraphe arabe avec du gras : de droite à gauche aussi.
                    corps = re.sub(r'<p>((?:[^<]|</?(?:b|strong)>)*[\u0600-\u06ff](?:[^<]|</?(?:b|strong)>)*)</p>', lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', re.sub('<[^>]+>', '', m[1])) else f'<p dir="rtl">{m[1]}</p>', corps)
                    # Flèches et séparateurs entre deux mots arabes : garder le sens de lecture français.
                    corps = re.sub(r' ([→;+=:]) ', ' \u200e\\1\u200e ', corps)
                (out / f"{c['slug']}.html").write_text(
                    tete + f'<title>{t} – Fiche leçon Seconde {S} · {nom}</title>' + style + f'<body>\n{pilules}\n'
                    f'<header class="hero"><div class="ico">{c["icone"]}</div><h1>{t}</h1><p>Fiche leçon · Seconde {S} · {nom} · '
                    f'{p.get("mot", "Chapitre")} {c["n"]} · {c["exos"]} {p.get("exos", "exercices corrigés")}</p></header>\n<main>\n'
                    f'<a class="back" href="../../lycee/seconde/{cle}/#fiches">← {nom}, Seconde {S}</a>\n{corps}\n<div>{nav}</div>\n'
                    f'<p class="foot">Support pédagogique original, non officiel, à faire relire par un professeur. {html.escape(p["source"])} '
                    'Exercices originaux ; les situations sont fictives.</p>\n' + pied, encoding='utf-8')
                e['pretes'][c['titre']] = [f"fiches/seconde-{s}-{p['matiere']}/{c['slug']}.html", f"{c['exos']} {p.get('exos', 'exercices corrigés')}"]
        print(ens, '/'.join(p['series']), len(L), 'fiches /', len(p['programme']))
    (RACINE / 'tools/fiches-seconde-index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
