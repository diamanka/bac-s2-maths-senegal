#!/usr/bin/env python3
"""Présente le CFEE sous Collège sans déplacer le corpus source géré par Muse.

À exécuter sur la copie de publication AVANT la synchronisation des index.
Les URL des sujets et corrigés historiques restent strictement inchangées.
Le catalogue de concours/cfee est la seule source ; le nouvel index public
est reconstruit à chaque déploiement, et l'ancien index public redirige.
"""
import json
from hashlib import sha256
import re
from html import unescape
from pathlib import Path

LABEL = "CM2 – CFEE – Entrée en 6e"
OLD = "concours/cfee/"
NEW = "college/cfee/"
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
    s = nav(s, "../../")
    s = s.replace('<a class="l" href="../../concours/" aria-current="page">Concours</a>', '<a class="l" href="../../concours/">Concours</a>', 1)
    s = s.replace('<a class="l" href="../../college/">Collège</a>', '<a class="l" href="../../college/" aria-current="page">Collège</a>', 1)
    s = s.replace('<title>CFEE et entrée en sixième', '<title>' + LABEL, 1)
    s = s.replace('content="CFEE et entrée en sixième : sujets de concours du Sénégal."', 'content="' + LABEL + ' : sujets et corrigés de fin d’études élémentaires au Sénégal."', 1)
    s = s.replace('/concours/cfee/index.html">', '/college/cfee/index.html">', 1)
    s = s.replace('<h1>CFEE et entrée en sixième</h1>', '<h1>' + LABEL + '</h1>', 1)
    s = s.replace('<p><a href="../../index.html">← Retour à l’accueil</a></p>', '<p><a href="../">← Retour au collège</a></p>', 1)
    s = re.sub(r'\b(href|src)="((?:sujets|corriges)/[^"]+)"', r'\1="../../concours/cfee/\2"', s)
    return s

def random_subjects(catalog):
    rx = r'<details class="ann-card"><summary><b>(.*?)</b>.*?<small class="ann-meta">(.*?)</small></summary>.*?<a href="(?:../../concours/cfee/)?(sujets/[^"]+)">Sujet</a>'
    rows = []
    for year, title, doc in re.findall(rx, catalog, flags=re.S):
        title = unescape(re.sub(r'<[^>]+>', '', title))
        year = unescape(re.sub(r'<[^>]+>', '', year))
        rows.append(dict(t=f"{LABEL} · {year} — {title}", u=OLD + unescape(doc), classe="cfee", serie="cfee", page=NEW + "index.html"))
    assert len(rows) == len(re.findall(r'<details class="ann-card">', catalog)), "Rattachement incomplet des sujets CFEE"
    return rows

def relocate_parcours(data, catalog):
    data["niveaux"] = [n for n in data["niveaux"] if n["id"] != "cfee"]
    data["niveaux"].insert(0, {"id":"cfee","label":LABEL,"series":[{"id":"cfee","label":LABEL,"u":NEW,"matieres":[{"label":"Annales et corrigés","u":NEW}]}]})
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
        card = f'<a class="card" href="cfee/"><b>{LABEL}</b><small>Fin de l’école primaire · sujets et corrigés disponibles.</small></a>'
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
    dest = root / NEW / "index.html"
    source_text = source.read_text(encoding="utf-8")
    # Idempotence sur la copie de publication déjà normalisée.
    if '<details class="ann-card">' in source_text:
        catalog = relocate_catalog(source_text)
    else:
        catalog = dest.read_text(encoding="utf-8")
    count = len(random_subjects(catalog))
    assert count > 0
    # Contrôler chaque adresse locale de lecture avant de publier la redirection.
    links = re.findall(r'href="\.\./\.\./concours/cfee/((?:sujets|corriges)/[^"]+)"', catalog)
    for link in links:
        path = unescape(link).split("#", 1)[0].split("?", 1)[0]
        if not (root / OLD / path).is_file():
            raise FileNotFoundError(f"Document CFEE introuvable : {path}")
    assert len(links) >= count, "Des accès aux sujets CFEE ont été perdus"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(catalog, encoding="utf-8")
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

if __name__ == "__main__":
    main()
