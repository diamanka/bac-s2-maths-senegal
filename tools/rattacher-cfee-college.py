#!/usr/bin/env python3
"""Présente le CFEE sous Collège sans déplacer le corpus source géré par Muse.

À exécuter sur la copie de publication AVANT la synchronisation des index.
Les URL des sujets et corrigés historiques restent strictement inchangées.
Le catalogue de concours/cfee est la seule source ; tout est reconstruit à
chaque déploiement, et l'ancien index public redirige.

Présentation (demande d'Ousmane, 26/12/2026) : comme la Troisième.
  college/cfee/                    cartes des matières
  college/cfee/<matiere>/          onglets Annales du CFEE, Fiches de révision, Exercices
  college/cfee/annales/            tous les sujets, session par session (catalogue complet)
Les onglets Fiches et Exercices viennent de tools/fiches-cfee/panneaux.json, écrit par
tools/generer-fiches-college.py à partir de tools/fiches-cfee/*.txt. Les gabarits sont les
pages publiques de la Troisième : college/bfem/index.html et college/bfem/mathematiques/index.html.
Un nouveau sujet ajouté à concours/cfee se range seul dans sa matière (voir MATIERES).
"""
import json
from hashlib import sha256
import re
import runpy
from html import unescape
from pathlib import Path

LABEL = "CM2 – CFEE – Entrée en 6e"
OLD = "concours/cfee/"
NEW = "college/cfee/"
TOUS = NEW + "annales/"
# slug, nom, début de l'intitulé du sujet (moderne), intitulés anciens, description, icône, déco, couleurs
MATIERES = [
    ("mathematiques", "Mathématiques", ("Mathématiques",), ("Calcul",), "Nombres, mesures, géométrie et problèmes.", "📐", "½ × ÷ m² km/h", "#1b5fc4", "#2367c3"),
    ("langue-communication", "Langue et communication", ("Langue et communication",), ("Rédaction", "Dictée et questions"), "Lecture, grammaire, conjugaison, dictée et rédaction.", "📖", "lecture · dictée", "#3949ab", "#ae2857"),
    ("decouverte-du-monde", "Découverte du monde", ("Découverte du monde",), ("Questions de cours",), "Histoire, géographie, initiation scientifique et technologique.", "🌍", "histoire · cartes · sciences", "#8a5208", "#ac5207"),
    ("developpement-durable", "Éducation au développement durable", ("Éducation au développement durable",), (), "Vivre dans son milieu et vivre ensemble.", "🌱", "santé · milieu · citoyen", "#217945", "#2b773d"),
    ("education-artistique", "Éducation artistique", ("Éducation artistique",), (), "Dessin, couleurs, musique et scène.", "🎨", "dessin · musique", "#ad1457", "#a74368"),
    ("arabe", "Arabe (option)", ("Arabe",), (), "Épreuve optionnelle de langue arabe.", "🕌", "العربية · langue", "#6d4c41", "#74564c"),
]
ROOT = Path(__file__).resolve().parent.parent

def nav(s, prefix):
    """Mettre à jour uniquement la barre commune de la page, sans toucher les liens de lecture."""
    def edit(m):
        bar = m[0]
        bar = re.sub(r'<a href="[^"]*concours/cfee/">CFEE, entrée en 6e</a>', '', bar)
        # concours/index.html emploie une adresse relative à son propre dossier
        if prefix == "../":
            bar = bar.replace('<a href="cfee/">CFEE, entrée en 6e</a>', '')
        levels = [("cfee/", LABEL), ("sixieme/", "Sixième"), ("cinquieme/", "Cinquième"), ("quatrieme/", "Quatrième"), ("bfem/", "Troisième – BFEM")]
        links = "".join(f'<a href="{prefix}college/{slug}">{name}</a>' for slug, name in levels)
        pattern = r'(<a class="l" href="' + re.escape(prefix + "college/") + r'"[^>]*>Collège</a><div class="sub">).*?</div>'
        bar = re.sub(pattern, lambda a: a[1] + links + "</div>", bar, count=1, flags=re.S)
        return bar
    return re.sub(r'<nav class="lvl"[^>]*>.*?</nav>', edit, s, count=1, flags=re.S)

def relocate_catalog(s):
    if not re.search(r'<details class="ann-card">', s):
        raise ValueError("Catalogue source CFEE vide ou inattendu")
    s = re.sub(r'\b(href|src)="\.\./\.\./', r'\1="../../../', s)
    s = nav(s, "../../../")
    s = s.replace('<a class="l" href="../../../concours/" aria-current="page">Concours</a>', '<a class="l" href="../../../concours/">Concours</a>', 1)
    s = s.replace('<a class="l" href="../../../college/">Collège</a>', '<a class="l" href="../../../college/" aria-current="page">Collège</a>', 1)
    s = s.replace('<title>CFEE et entrée en sixième', '<title>' + LABEL, 1)
    s = s.replace('content="CFEE et entrée en sixième : sujets de concours du Sénégal."', 'content="' + LABEL + ' : sujets et corrigés de fin d’études élémentaires au Sénégal."', 1)
    s = s.replace('/concours/cfee/index.html">', '/college/cfee/annales/index.html">', 1)
    s = s.replace('<h1>CFEE et entrée en sixième</h1>', '<h1>CFEE : tous les sujets, session par session</h1>', 1)
    s = s.replace('<p><a href="../../../index.html">← Retour à l’accueil</a></p>', '<p><a href="../">← Matières du CFEE</a></p>', 1)
    s = re.sub(r'\b(href|src)="((?:sujets|corriges)/[^"]+)"', r'\1="../../../concours/cfee/\2"', s)
    # Version du lecteur étroit propre au CFEE, sans modifier les liens documentaires.
    s = re.sub(r'annales-ui\.css(?:\?v=\d+)?', 'annales-ui.css?v=3', s)
    s = re.sub(r'annales-ui\.js(?:\?v=\d+)?', 'annales-ui.js?v=2', s)
    return s

def decouper(catalog):
    """Cartes de premier niveau (les corrigés sont des <details> imbriqués) → [(intitulé, html)]."""
    cartes, i = [], 0
    while (d := catalog.find('<details class="ann-card"', i)) >= 0:
        n = 0
        for m in re.compile(r'<details\b|</details>').finditer(catalog, d):
            n += 1 if m[0] != '</details>' else -1
            if n == 0:
                break
        i = m.end()
        carte = catalog[d:i]
        cartes.append((unescape(re.sub(r'<[^>]+>', '', re.search(r'<small class="ann-meta">(.*?)</small></summary>', carte, re.S)[1])).strip(), carte))
    return cartes

def pages_matieres(root, catalog):
    """college/cfee/index.html et une page à trois onglets par matière."""
    panneaux = json.loads((root / "tools/fiches-cfee/panneaux.json").read_text(encoding="utf-8"))
    gabarit = (root / "college/bfem/mathematiques/index.html").read_text(encoding="utf-8")
    accueil = (root / "college/bfem/index.html").read_text(encoding="utf-8")
    cartes = decouper(catalog)
    rangees = {m[0]: [] for m in MATIERES}
    for titre, carte in cartes:
        for slug, _, modernes, anciens, *_ in MATIERES:
            if titre.startswith(modernes) or titre in anciens:
                rangees[slug].append((titre, carte, titre in anciens))
                break
        else:
            raise ValueError(f"Sujet CFEE sans matière : {titre} (compléter MATIERES)")
    hors = re.findall(r'<a class="card" href="([^"]+)"><b>(.*?)</b><small>(.*?)</small></a>', catalog)
    note2021 = re.search(r'<h2>Session 2021[^<]*</h2>(<p class="ann-note">.*?</p>)', catalog, re.S)

    def entete(s, titre, desc, chemin):
        s = re.sub(r'<title>.*?</title>', f'<title>{titre} — Annales du Sénégal</title>', s, count=1, flags=re.S)
        s = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m[1] + desc, s)
        s = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda m: m[1] + titre, s)
        return re.sub(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m[1] + 'https://diamanka.github.io/bac-s2-maths-senegal/' + chemin, s)

    def corps(s, contenu):
        a, b = s.index('<header><h1>'), s.rindex('<footer>')
        return s[:a] + contenu + '</main></main>' + s[b:]

    script = re.search(r'<script>\(function\(\)\{var b=document\.querySelectorAll\("\.tab"\).*?</script>', gabarit, re.S)[0]
    blocs = ''
    for slug, nom, modernes, anciens, desc, icone, deco, c1, c2 in MATIERES:
        L, P = rangees[slug], panneaux[slug]
        assert L, f"Aucun sujet CFEE pour {nom}"
        recents, vieux = [c for t, c, v in L if not v], [c for t, c, v in L if v]
        g = lambda c, k, cl: c.replace('<details class="ann-card">', f'<details class="ann-card{cl}" data-g="{k}">', 1)
        grille = ''.join(g(c, '1', '') for c in recents) + ''.join(g(c, '2', ' g-2') for c in vieux)
        onglets = ''
        if vieux:
            onglets = ('<div class="ann-tabs" role="group" aria-label="Filtrer par période"><button type="button" class="p-all" data-g="all" aria-pressed="true">Tous les sujets</button>'
                       '<button type="button" class="p-1" data-g="1" aria-pressed="false">Depuis 2013</button><button type="button" class="p-2" data-g="2" aria-pressed="false">1992 à 2012 : ' + ', '.join(a.lower() for a in anciens) + '</button></div>')
        annales = ('<h2>Sujets et corrigés</h2><div class="ann-ui ann-catalogue">' + onglets + '<p class="hint">Choisissez une année.</p><section class="ch ann-section"><div class="ann-grid">' + grille + '</div></section></div>')
        cles = [m.replace("Éducation au ", "").lower() for m in modernes]
        docs = [h for h in hors if any(c in unescape(h[1]).lower() for c in cles)]
        if docs:
            annales += '<h2>Guides et corrections de référence</h2>'
            if any('2021' in h[0] for h in docs) and note2021:
                annales += note2021[1]
            annales += '<div class="cards">' + ''.join(f'<a class="card" href="{u}"><b>{b}</b><small>{d.replace(" ci-dessus", " dans la liste des sujets")}</small></a>' for u, b, d in docs) + '</div>'
        annales += '<p><a href="../annales/">Voir tous les sujets du CFEE, session par session →</a></p>'
        rev, exo = re.fullmatch(r'<section id="fiches" class="panel">(.*?)</section><section id="exercices" class="panel">(.*)</section>', P["html"], re.S).groups()
        page = ('<header><h1>CM2 – CFEE · ' + nom + '</h1><p>Certificat de fin d’études élémentaires · annales, fiches et exercices</p></header><main class="wrap"><p><a class="back" href="../">← Matières du CFEE</a></p>'
                '<div class="tabs" role="tablist"><button class="tab t-ann on" role="tab" aria-selected="true" data-t="annales">📄 Annales du CFEE</button><button class="tab t-fic" role="tab" aria-selected="false" data-t="fiches">📚 Fiches de révision</button><button class="tab t-exo" role="tab" aria-selected="false" data-t="exercices">✏️ Exercices</button></div>'
                '<section class="panel" data-p="annales">' + annales + '</section><section class="panel" data-p="fiches" hidden>' + rev + '</section><section class="panel" data-p="exercices" hidden>' + exo + '</section>' + script)
        s = entete(gabarit, f"CM2 – CFEE · {nom}", f"CM2 – CFEE · {nom} : annales corrigées, fiches de révision et exercices.", f"{NEW}{slug}/index.html")
        d = root / NEW / slug
        d.mkdir(parents=True, exist_ok=True)
        # la feuille annales-ui.css est appelée au début du contenu de la page modèle, avant l'en-tête
        (d / "index.html").write_text(re.sub(r'annales-ui\.js(?:\?v=\d+)?', 'annales-ui.js?v=2', re.sub(r'annales-ui\.css(?:\?v=\d+)?', 'annales-ui.css?v=3', nav(corps(s, page), "../../../"))), encoding="utf-8")
        blocs += (f'<a class="serie mat" href="{slug}/" style="--c1:{c1};--c2:{c2}"><span class="deco" aria-hidden="true">{deco}</span><span class="lt">{icone}</span><b>{nom}</b>'
                  f'<small>{desc}</small><small>{len(L)} sujet{"s" if len(L) > 1 else ""} · {P["fiches"]} fiches · {P["exercices"]} exercices corrigés</small></a>')
    assert sum(map(len, rangees.values())) == len(cartes) == len(random_subjects(catalog)), "Des sujets CFEE ont été perdus au classement"
    contenu = ('<header><h1>' + LABEL + '</h1><p>Certificat de fin d’études élémentaires · annales, fiches et exercices</p></header><main class="wrap"><p><a class="back" href="../">← Collège</a></p><h2>Matières du CFEE</h2><div class="grid">'
               + blocs + '</div><p><a class="cta" href="annales/">Tous les sujets, session par session →</a></p>')
    s = entete(accueil, LABEL, f"{LABEL} : matières, annales corrigées, fiches de révision et exercices.", NEW + "index.html")
    (root / NEW / "index.html").write_text(nav(corps(s, contenu), "../../"), encoding="utf-8")

def random_subjects(catalog):
    rx = r'<details class="ann-card"><summary><b>(.*?)</b>.*?<small class="ann-meta">(.*?)</small></summary>.*?<a href="(?:(?:\.\./)+concours/cfee/)?(sujets/[^"]+)">Sujet</a>'
    rows = []
    for year, title, doc in re.findall(rx, catalog, flags=re.S):
        title = unescape(re.sub(r'<[^>]+>', '', title))
        year = unescape(re.sub(r'<[^>]+>', '', year))
        rows.append(dict(t=f"{LABEL} · {year} — {title}", u=OLD + unescape(doc), classe="cfee", serie="cfee", page=TOUS + "index.html"))
    assert len(rows) == len(re.findall(r'<details class="ann-card">', catalog)), "Rattachement incomplet des sujets CFEE"
    return rows

def relocate_parcours(data, catalog):
    data["niveaux"] = [n for n in data["niveaux"] if n["id"] != "cfee"]
    data["niveaux"].insert(0, {"id":"cfee","label":LABEL,"series":[{"id":"cfee","label":LABEL,"u":NEW,"matieres":[{"label":nom,"u":NEW + slug + "/"} for slug, nom, *_ in MATIERES] + [{"label":"Tous les sujets par session","u":TOUS}]}]})
    for n in data["niveaux"]:
        if n["id"] == "concours":
            for s in n["series"]:
                s["matieres"] = [m for m in s["matieres"] if m["u"].rstrip("/") not in (OLD.rstrip("/"), NEW.rstrip("/"))]
    key = "concours/concours"
    data["sujets"][key] = [o for o in data["sujets"].get(key, []) if not o["u"].startswith((OLD,NEW))]
    data["sujets"]["cfee/cfee"] = random_subjects(catalog)
    return data

def portal_college(s, n):
    s = nav(s, "../")
    s = s.replace("Collège : sixième, cinquième, quatrième et troisième – BFEM, matières, fiches et exercices.", "Collège : CM2 – CFEE – Entrée en 6e, sixième, cinquième, quatrième et troisième – BFEM.", 3)
    s = s.replace("Choisissez votre classe pour retrouver les matières, les fiches de révision, les exercices corrigés et les annales du BFEM.", "Retrouvez les annales du CFEE (fin du CM2), puis choisissez votre classe au collège pour les fiches, exercices et annales du BFEM.", 1)
    if '<a class="card" href="cfee/">' not in s:
        card = f'<a class="card" href="cfee/"><b>{LABEL}</b><small>Fin de l’école primaire · matières, annales, fiches et exercices corrigés.</small></a>'
        s = s.replace('<div class="cards"><a class="card" href="sixieme/">', '<div class="cards">' + card + '<a class="card" href="sixieme/">', 1)
    assert '<a class="card" href="cfee/">' in s
    return s

def portal_concours(s):
    s = nav(s, "../")
    return re.sub(r'<a class="card" href="cfee/">.*?</a>', "", s, count=1, flags=re.S)

def home(s):
    s = nav(s, "")
    return s.replace('<a href="concours/cfee/">CFEE (entrée en 6e)', '<a href="college/cfee/">' + LABEL, 1)

def legacy_redirect():
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>' + LABEL + '</title><link rel="canonical" href="https://diamanka.github.io/bac-s2-maths-senegal/college/cfee/">'
            '<meta http-equiv="refresh" content="0;url=../../college/cfee/">'
            '</head><body><p>Le catalogue a rejoint la rubrique Collège : <a href="../../college/cfee/">' + LABEL + '</a>.</p></body></html>')

def main(root=ROOT):
    source = root / OLD / "index.html"
    dest = root / TOUS / "index.html"
    source_text = source.read_text(encoding="utf-8")
    # Idempotence sur la copie de publication déjà normalisée.
    if '<details class="ann-card">' in source_text:
        catalog = relocate_catalog(source_text)
    else:
        catalog = dest.read_text(encoding="utf-8")
    count = len(random_subjects(catalog))
    assert count > 0
    # Contrôler chaque adresse locale de lecture avant de publier la redirection.
    links = re.findall(r'href="(?:\.\./)+concours/cfee/((?:sujets|corriges)/[^"]+)"', catalog)
    for link in links:
        path = unescape(link).split("#", 1)[0].split("?", 1)[0]
        if not (root / OLD / path).is_file():
            raise FileNotFoundError(f"Document CFEE introuvable : {path}")
    assert len(links) >= count, "Des accès aux sujets CFEE ont été perdus"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(catalog, encoding="utf-8")
    pages_matieres(root, catalog)
    # Les seuls anciens sujets promus vers les fac-similés exacts : conserver
    # les transcriptions dans Git et rediriger uniquement la copie publique.
    for stem in ("mathematiques_2025", "developpement-durable_2025", "decouverte-du-monde_2024"):
        old = root / OLD / "sujets" / (stem + ".html")
        pdf = old.with_suffix(".pdf")
        if old.is_file() and pdf.is_file() and ("sujets/" + pdf.name) in catalog:
            old.write_text('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CFEE – fac-similé du sujet</title><meta http-equiv="refresh" content="0;url=' + pdf.name + '"></head><body><p>Le sujet original est désormais disponible : <a href="' + pdf.name + '">ouvrir le PDF</a>.</p></body></html>', encoding="utf-8")
    source.write_text(legacy_redirect(), encoding="utf-8")
    for p, fn in [("index.html", home), ("college/index.html", lambda s: portal_college(s, count)), ("concours/index.html", portal_concours)]:
        f = root / p
        f.write_text(fn(f.read_text(encoding="utf-8")), encoding="utf-8")
    parcours = root / "accueil-parcours.json"
    d = relocate_parcours(json.loads(parcours.read_text(encoding="utf-8")), catalog)
    payload = json.dumps(d, ensure_ascii=False, separators=(",",":")) + "\n"
    parcours.write_text(payload, encoding="utf-8")
    # L'accueil peut sinon relire un ancien JSON via le cache HTTP/service worker.
    # Versionner le JSON ET le script qui l'appelle à partir de leur contenu réel.
    rev = sha256(payload.encode("utf-8")).hexdigest()[:12]
    js = root / "accueil-prototype.js"
    script, matches = re.subn(r'fetch\("accueil-parcours\.json(?:\?v=[0-9a-f]+)?"\)',
                              'fetch("accueil-parcours.json?v=' + rev + '")',
                              js.read_text(encoding="utf-8"), count=1)
    assert matches == 1, "Accès au parcours d'accueil introuvable"
    js.write_text(script, encoding="utf-8")
    script_rev = sha256(script.encode("utf-8")).hexdigest()[:12]
    index = root / "index.html"
    accueil, matches = re.subn(r'src="accueil-prototype\.js(?:\?v=[0-9a-f]+)?"',
                               'src="accueil-prototype.js?v=' + script_rev + '"',
                               index.read_text(encoding="utf-8"), count=1)
    assert matches == 1, "Script d'accueil introuvable"
    index.write_text(accueil, encoding="utf-8")
    print(f"CFEE placé dans Collège : {count} sujets, adresses des documents inchangées ; parcours {rev}")
    print(runpy.run_path(str(root / "tools/injecter-jsonld.py"))["appliquer"](root), "pages : JSON-LD à jour")

if __name__ == "__main__":
    main()
