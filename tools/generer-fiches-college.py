"""Fiches leçons du collège (4e) : tools/fiches-quatrieme/<ensemble>-<n>-<slug>.txt → fiches/quatrieme-<matiere>/.

programmes.json : ensemble → matiere (slug de college/quatrieme/), nom, source, intro (HTML), programme (titres dans l'ordre),
mot, exos, rtl. Plusieurs ensembles peuvent partager une matière. Remplit aussi les sections #fiches et #exercices de
college/quatrieme/<matiere>/index.html et la carte de la matière. Mini-format : fiches_bfem_texte.py + fiches_seconde_schemas.py.
Relançable sans risque. Pour une autre classe : ajouter une entrée à NIVEAUX.
"""
import html
import json
import re
from pathlib import Path

from fiches_bfem_texte import convertir
from fiches_seconde_schemas import developper

RACINE = Path(__file__).resolve().parent.parent
NIVEAUX = {'quatrieme': ('Quatrième', '4e'), 'cinquieme': ('Cinquième', '5e'), 'sixieme': ('Sixième', '6e'),
           'cfee': ('CM2 – CFEE', 'CM2')}  # cfee : pas de pages dans Git, les onglets vont dans panneaux.json (lu par rattacher-cfee-college.py)
TEINTES = [('#1b5fc4', '#2367c3'), ('#1a7440', '#217945'), ('#0f7a66', '#137767'),
           ('#7d3c98', '#8e4ba9'), ('#b34700', '#ad500a'), ('#5b3f9e', '#7658b7')]
CSS = """<style id="css-fiches">.cards-fiches{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:14px;list-style:none;padding:0;margin:0 0 1rem}.cards-fiches li{display:flex;min-width:0}.fiche{position:relative;flex:1;min-width:0;text-decoration:none;border-radius:16px;padding:16px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;box-shadow:0 2px 6px rgba(20,30,60,.15);overflow-wrap:break-word}.fiche .ico{display:block;font:700 1.6rem/1.3 "IBM Plex Mono",monospace}.fiche .deco{position:absolute;right:12px;top:12px;font-size:1.5rem;line-height:1.3}.fiche b{display:block;font-size:1.05rem;line-height:1.35;margin-top:6px}.fiche small{display:block;margin-top:4px;line-height:1.4}.fiche:hover{filter:brightness(1.07)}.intro-box{padding:1rem 1.15rem;border:1px solid #e6d3a3;border-radius:1rem;background:#fbf3df;color:#16213a;margin-bottom:.85rem;--tx:#8a5a00}.intro-box h2{margin:.15rem 0;color:var(--tx)}.intro-box p{margin:.35rem 0 0;line-height:1.5}.intro-box .badge{font:700 .73rem/1.3 system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--tx)}#exercices .intro-box{border-color:#d8c6ec;background:#f3ecfb;--tx:#593382}[data-theme="dark"] .intro-box{background:#33290f;border-color:#6d5722;color:#f3ead2;--tx:#f0c96b}[data-theme="dark"] #exercices .intro-box{background:#2e2140;border-color:#715594;color:#efe6fa;--tx:#e2c9ff}.js .panel[hidden]{display:none}.js .tabs a:not([aria-current]){background:transparent;color:#8a5a00}.js .tabs a.ex:not([aria-current]){color:#654093}[data-theme="dark"].js .tabs a:not([aria-current]){color:#f0c96b}[data-theme="dark"].js .tabs a.ex:not([aria-current]){color:#e2c9ff}</style>"""
JS = """<script id="js-fiches">(function(){document.documentElement.classList.add("js");var t=[].slice.call(document.querySelectorAll(".tabs a"));function s(h){t.forEach(function(a){var on=a.getAttribute("href")===h;on?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current");var p=document.querySelector(a.getAttribute("href"));if(p)p.hidden=!on})}t.forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();var h=a.getAttribute("href");s(h);try{history.replaceState(null,"",h)}catch(x){}})});s(location.hash==="#exercices"?"#exercices":"#fiches")})();</script>"""


def arabe(corps):
    corps = re.sub(r'<(p|td|th|b|li)>([^<]*[\u0600-\u06ff][^<]*)</\1>', lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', m[2])
                   else f'<p dir="rtl">{m[2]}</p>' if m[1] == 'p' else f'<{m[1]}><bdi dir="rtl">{m[2]}</bdi></{m[1]}>', corps)
    corps = re.sub(r'<p>((?:[^<]|</?(?:b|strong)>)*[\u0600-\u06ff](?:[^<]|</?(?:b|strong)>)*)</p>',
                   lambda m: m[0] if re.search('[A-Za-zÀ-ÿ]', re.sub('<[^>]+>', '', m[1])) else f'<p dir="rtl">{m[1]}</p>', corps)
    return re.sub(r' ([→;+=:]) ', ' \u200e\\1\u200e ', corps)


def main():
    modele = (RACINE / 'fiches/premiere-l1-maths/carre-racine-fonctions-reciproques.html').read_text(encoding='utf-8')
    tete, reste = modele.split('<title>', 1)
    style = reste.split('</title>', 1)[1].split('<body>', 1)[0].replace(
        '</style>', '.box p,.box li{line-height:1.9}.box .cap{line-height:1.5}.box .katex .base{margin-top:.2em;margin-bottom:.2em}'
        '.box:first-of-type{background:linear-gradient(180deg,rgba(27,95,196,.10),transparent 70%),var(--card)}.box b{color:var(--c1)}'
        ':root[data-theme="dark"] .box b,:root[data-theme="dark"] .box h2{color:#8fb3ff}</style>', 1)
    pied = '</main>' + modele.rsplit('</main>', 1)[1]
    pilules = re.search(r'<span class="nav-pills">.*?</span>', modele, re.S)[0]
    for niv, (NIV, court) in NIVEAUX.items():
        src = RACINE / f'tools/fiches-{niv}'
        prog = json.loads((src / 'programmes.json').read_text(encoding='utf-8'))
        matieres = {}
        for ens, p in prog.items():
            L = []
            for f in src.glob(f'{ens}-*.txt'):
                m = re.fullmatch(rf'{re.escape(ens)}-(\d+)-(.+)', f.stem)
                if not m: continue
                titre, icone, corps = convertir(developper(re.sub(r'^@carte (\S+)$', lambda c: 'svg:' + (RACINE / f'tools/cartes/{c[1]}.svg').read_text(encoding='utf-8'), f.read_text(encoding='utf-8'), flags=re.M)))
                assert titre == p['programme'][int(m[1]) - 1], (f.name, titre, p['programme'][int(m[1]) - 1])
                assert '**' not in corps, f.name
                L.append(dict(n=int(m[1]), slug=m[2], titre=titre, icone=icone, corps=arabe(corps) if p.get('rtl') else corps,
                              exos=len(re.findall('<h3>Exercice', corps))))
            L.sort(key=lambda c: c['n'])
            nom, mat = p['nom'], p['matiere']
            out = RACINE / f'fiches/{niv}-{mat}'
            out.mkdir(exist_ok=True)
            for i, c in enumerate(L):
                t = html.escape(c['titre'])
                nav = ''.join(f'<a class="back" href="{v["slug"]}.html">{a}{html.escape(v["titre"])}{b}</a> '
                              for v, a, b in ((L[i-1] if i else None, '← ', ''), (L[i+1] if i + 1 < len(L) else None, '', ' →')) if v)
                (out / f"{c['slug']}.html").write_text(
                    tete + f'<title>{t} – Fiche leçon {NIV} · {nom}</title>' + style + f'<body>\n{pilules}\n'
                    f'<header class="hero"><div class="ico">{c["icone"]}</div><h1>{t}</h1><p>Fiche leçon · {NIV} · {nom} · '
                    f'{p.get("mot", "Chapitre")} {c["n"]} · {c["exos"]} {p.get("exos", "exercices corrigés")}</p></header>\n<main>\n'
                    f'<a class="back" href="../../college/{niv}/{mat}/#fiches">← {nom}, {NIV}</a>\n{c["corps"]}\n<div>{nav}</div>\n'
                    f'<p class="foot">Support pédagogique original, non officiel, à faire relire par un professeur. {html.escape(p["source"])} '
                    'Exercices originaux ; les situations sont fictives.</p>\n' + pied, encoding='utf-8')
            M = matieres.setdefault(mat, dict(intro=p['intro'], exos=p.get('exos', 'exercices corrigés'), L=[]))
            faits = {c['n']: c for c in L}
            M['L'] += [(t, faits.get(i)) for i, t in enumerate(p['programme'], 1)]
            print(ens, len(L), 'fiches /', len(p['programme']))
        hub = RACINE / f'college/{niv}/index.html'
        h = hub.read_text(encoding='utf-8') if niv != 'cfee' else ''
        panneaux = {}
        for mat, M in matieres.items():
            pretes = [c for _, c in M['L'] if c]
            if not pretes: continue

            def cartes(ancre, texte):
                r = ''
                for i, (t, c) in enumerate(M['L'], 1):
                    c1, c2 = TEINTES[(i - 1) % 6]
                    d = f'<span class="ico">{i}</span><b>{html.escape(t)}</b><small>{texte(c) if c else "en préparation"}</small>'
                    r += (f'<li><a class="fiche" href="../../../fiches/{niv}-{mat}/{c["slug"]}.html{ancre}" style="--c1:{c1};--c2:{c2}">'
                          f'<span class="deco" aria-hidden="true">{c["icone"]}</span>{d}</a></li>' if c else
                          f'<li><div class="fiche" style="--c1:#5b6785;--c2:#5f6b85">{d}</div></li>')
                return f'<ul class="cards-fiches">{r}</ul>'
            total = sum(c['exos'] for c in pretes)
            corps = ('<section id="fiches" class="panel"><div class="intro-box"><span class="badge">Révision</span><h2>Fiches de révision</h2>'
                     f'<p>{M["intro"]}</p></div>' + cartes('', lambda c: f'Fiche leçon · {NIV}') + '</section>'
                     '<section id="exercices" class="panel"><div class="intro-box"><span class="badge">Entraînement</span><h2>Exercices corrigés</h2>'
                     f'<p>{total} exercices, dans le même ordre que les fiches : essayez d’abord, puis ouvrez le corrigé.</p></div>'
                     + cartes('#entrainement', lambda c: f'{c["exos"]} {M["exos"]}') + '</section>')
            if niv == 'cfee':
                panneaux[mat] = dict(fiches=len(pretes), exercices=total, html=corps)
                continue
            f = RACINE / f'college/{niv}/{mat}/index.html'
            s = f.read_text(encoding='utf-8')
            s = re.sub(r'<style id="css-fiches">.*?</style>|<script id="js-fiches">.*?</script>', '', s, flags=re.S)
            s, n = re.subn(r'<section id="fiches".*</section>(?=<details class="references">)', lambda m: corps + JS, s, flags=re.S)
            assert n == 1, f
            s = s.replace('</head>', CSS + '</head>', 1).replace('fiches de révision et exercices corrigés en préparation.', 'fiches de révision et exercices corrigés.')
            f.write_text(s, encoding='utf-8')
            h = re.sub(rf'(<a class="card" href="{mat}/"><b>[^<]*</b><small>)[^<]*', lambda m: f'{m[1]}{len(pretes)} fiches et {total} exercices corrigés', h)
        if niv == 'cfee':
            (src / 'panneaux.json').write_text(json.dumps(panneaux, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
            continue
        # Les descriptions Google/partage doivent refléter les cartes réellement publiées.
        compteurs = re.findall(r'<a class="card" href="[^"]+/"><b>[^<]+</b><small>(\d+) fiches et (\d+) exercices corrigés', h)
        if compteurs:
            nb_fiches = sum(int(c[0]) for c in compteurs)
            nb_matieres = len(compteurs)
            h = re.sub(r'(\d+) matières, (\d+) fiches leçons avec exercices corrigés\.', lambda m: f'{nb_matieres} matières, {nb_fiches} fiches leçons avec exercices corrigés.', h)
        hub.write_text(h, encoding='utf-8')


if __name__ == '__main__':
    main()
