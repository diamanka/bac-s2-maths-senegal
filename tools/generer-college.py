#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages Troisième – BFEM, sur le même chemin que le bac :
Troisième BFEM → liste des matières (même affichage que la seconde / la terminale)
→ matière → trois onglets : « Annales du BFEM », « Fiches de révision », « Exercices ».
Les sujets sont des liens vers les PDF d'origine, jamais recopiés.
"""
import pathlib, re

RACINE = pathlib.Path(__file__).resolve().parent.parent
BASE = RACINE / "college" / "bfem"
MARQUEUR = "/*BFEM-EXTRA*/"

# Sources vérifiées (en-tête lu, aucun contenu recopié).
# groupe : "1" = 1er groupe, "2" = 2e groupe, "r" = remplacement ; une liste séparée par des espaces si plusieurs.
SOURCES = {
    "mathematiques": [
        dict(annee="2018", groupe="1", session="Session normale · 1<sup>er</sup> groupe (juillet)",
             titre="Sujet de mathématiques", note="Durée 2 h, coefficient 3. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours.",
             url="https://sitestest.ucad.sn/IREMPTdrupal/sites/default/files/2018Epreuve1%287%29.pdf",
             lien="Ouvrir le sujet (UCAD, IREMPT)"),
        dict(annee="2015", groupe="1", session="Correction · 1<sup>er</sup> groupe (juillet)",
             titre="Correction de mathématiques", note="Le document ne précise pas s’il est officiel ou produit par un tiers : à considérer comme non officiel.",
             url="https://sitestest.ucad.sn/IREMPTdrupal/sites/default/files/BFEM_2015_Maths_1er_GroupeCorrection.pdf",
             lien="Ouvrir la correction (UCAD, IREMPT)"),
    ],
    "svt": [
        dict(annee="2015", groupe="1 r", session="Trois sessions : normale (juillet), secours (juillet), normale (octobre)",
             titre="Sujets de SVT", note="Durée 1 h 30, coefficient 2. Fichier hébergé par l’AUF.",
             url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015.pdf",
             lien="Ouvrir le fichier (AUF)"),
    ],
}

# Matières : même liste que la seconde et la terminale (sans les LV2 de seconde, remplacées par la « deuxième langue »).
MATIERES = [
    ("mathematiques", "Mathématiques", "📐", "1b5fc4", "4aa3ff", "∑ π ∞ ∫ √x dx x² + y²", "Algèbre, géométrie, statistiques et proportionnalité."),
    ("physique-chimie", "Physique-Chimie", "⚗️", "4a3fb5", "8d7df0", "F = m·a E = mc² ⚛ λ Ω", "Électricité, mécanique, chimie et lois de la matière. Parcours sans deuxième langue."),
    ("svt", "SVT", "🧬", "1e8449", "58d68d", "🧬 🌿 ADN · ARN 🔬", "Corps humain, génétique, écologie et géologie."),
    ("francais", "Français", "📖", "b03a2e", "e67e73", "lecture · grammaire · dictée", "Lecture, grammaire, production écrite et dictée."),
    ("anglais", "Anglais", "🇬🇧", "7d3c98", "bb8fce", "grammar · vocabulary", "Compréhension, expression écrite, grammaire et vocabulaire."),
    ("histoire-geographie", "Histoire-Géographie", "🌍", "b9770e", "f5b041", "histoire · cartes · territoires", "Grandes périodes de l’histoire, cartes et territoires."),
    ("deuxieme-langue", "Deuxième langue", "🗣️", "117a65", "48c9b0", "allemand · espagnol · italien", "Allemand, espagnol, italien, portugais, russe. Parcours sans physique-chimie."),
]

LANGUES = ["Allemand", "Espagnol", "Italien", "Portugais", "Russe"]

EXTRA_CSS = (MARQUEUR +
             ".crumb{font-size:.9rem;color:var(--ink-2);margin:.2rem 0 .8rem}"
             ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;list-style:none;padding:0;margin:1rem 0}"
             ".serie{display:block;position:relative;overflow:hidden;border-radius:18px;padding:16px 18px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;text-decoration:none;box-shadow:0 2px 6px rgba(20,30,60,.15)}"
             ".serie .lt{display:inline-block;font:700 1.9rem 'IBM Plex Mono',monospace;background:rgba(255,255,255,.2);border-radius:12px;padding:2px 10px}"
             ".serie b{display:block;font-size:1.15rem;margin-top:8px}"
             ".serie small{display:block;opacity:.92;margin-top:4px;line-height:1.35}"
             ".serie .deco{position:absolute;right:12px;top:10px;font:700 1rem/1.35 'IBM Plex Mono',monospace;opacity:.26;pointer-events:none}"
             ".tabs{display:flex;gap:8px;margin:1rem 0 .8rem}.tab{flex:1;padding:10px 8px;border:2px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}"
             ".tab.on{background:#1b5fc4;border-color:#1b5fc4;color:#fff}.panel[hidden]{display:none}"
             ".ann-tabs{display:flex;flex-wrap:wrap;gap:6px;margin:.6rem 0}.ann-tabs button{padding:6px 12px;border:1px solid var(--line);border-radius:99px;background:var(--card);color:var(--ink);font:inherit;cursor:pointer}"
             ".ann-tabs button[aria-pressed=true]{background:#1b5fc4;border-color:#1b5fc4;color:#fff}"
             ".ann-list{display:grid;gap:10px;list-style:none;padding:0;margin:.8rem 0}"
             ".ann-card{border:1px solid var(--line);border-radius:14px;padding:.8rem 1rem;background:var(--card)}"
             ".ann-card summary{cursor:pointer;list-style:none}"
             ".ann-card b{font-size:1.1rem}.ann-meta{display:block;color:var(--ink-2)}"
             ".ann-card .ann-note{color:var(--ink-2);font-size:.92rem;margin:.4rem 0}"
             ".ann-card[hidden]{display:none}")


def modele():
    """En-tête et pied de page de la page BFEM, sans l'ancien bloc de style ajouté."""
    t = (BASE / "index.html").read_text(encoding="utf-8")
    if MARQUEUR in t:
        debut = t.index(MARQUEUR)
        fin = t.index("</style>", debut)
        t = t[:debut] + t[fin:]
    i = t.index('<main class="wrap">')
    j = t.index("</main>") + len("</main>")
    head, tail = t[:i], t[j:]
    head = head.replace("</style></head>", EXTRA_CSS + "</style></head>", 1)
    return head, tail


def page(prefixe, slug_chemin, titre, desc, corps, head, tail):
    h = re.sub(r"<title>.*?</title>", f"<title>{titre} — Annales Bac Sénégal</title>", head, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               f'<link rel="canonical" href="https://diamanka.github.io/bac-s2-maths-senegal/{slug_chemin}">', h, count=1)
    if prefixe != "../../":
        h = h.replace("../../", prefixe)
        tail = tail.replace("../../", prefixe)
    return h + f'<main class="wrap">{corps}</main>' + tail


def accueil_corps():
    cartes = []
    for slug, nom, ico, c1, c2, deco, desc in MATIERES:
        cartes.append(
            f'<a class="serie mat" href="{slug}/" style="--c1:#{c1};--c2:#{c2}">'
            f'<span class="deco" aria-hidden="true">{deco}</span><span class="lt">{ico}</span>'
            f'<b>{nom}</b><small>{desc}</small></a>')
    return ('<p class="crumb"><a href="../../index.html">Accueil</a> › Troisième</p>'
            '<h1>Troisième – BFEM</h1>'
            '<div class="grid">' + "".join(cartes) + '</div>')


def annales_html(slug):
    entrees = sorted(SOURCES.get(slug, []), key=lambda s: s["annee"], reverse=True)
    if not entrees:
        return ('<p>Les sujets publics de cette matière ne sont pas encore rassemblés ici.</p>')
    filtres = ('<div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'
               '<button type="button" data-g="all" aria-pressed="true">Tous les groupes</button>'
               '<button type="button" data-g="1" aria-pressed="false">1er groupe</button>'
               '<button type="button" data-g="2" aria-pressed="false">2e groupe</button>'
               '<button type="button" data-g="r" aria-pressed="false">Remplacement</button></div>')
    cartes = []
    for s in entrees:
        cartes.append(
            f'<details class="ann-card" data-g="{s["groupe"]}"><summary><b>{s["annee"]}</b>'
            f'<small class="ann-meta">{s["session"]}</small></summary>'
            f'<div class="ann-docs"><p class="ann-note">{s["note"]}</p>'
            f'<p><a href="{s["url"]}" rel="noopener">{s["lien"]}</a></p></div></details>')
    return (filtres + '<p>Sujets publics du BFEM, avec leur source. Les documents ne sont pas recopiés : '
            'chaque lien ouvre le PDF d’origine.</p>'
            '<div class="ann-list">' + "".join(cartes) + '</div>')


def matiere_corps(slug, nom):
    if slug == "deuxieme-langue":
        annales = ('<p>Sujets de deuxième langue, par langue.</p><ul class="ann-list">'
                   + "".join(f'<li class="ann-card"><b>{l}</b><small class="ann-meta">En préparation.</small></li>' for l in LANGUES)
                   + '</ul>')
    else:
        annales = annales_html(slug)
    onglets = ('<div class="tabs" role="tablist">'
               '<button class="tab on" role="tab" aria-selected="true" data-t="annales">📄 Annales du BFEM</button>'
               '<button class="tab" role="tab" aria-selected="false" data-t="fiches">📚 Fiches de révision</button>'
               '<button class="tab" role="tab" aria-selected="false" data-t="exercices">✏️ Exercices</button>'
               '</div>')
    panneaux = (
        '<section class="panel" data-p="annales">' + annales + '</section>'
        '<section class="panel" data-p="fiches" hidden><p><strong>En préparation.</strong> '
        'Les fiches de révision de cette matière arrivent bientôt.</p></section>'
        '<section class="panel" data-p="exercices" hidden><p><strong>En préparation.</strong> '
        'Les exercices corrigés de cette matière arrivent bientôt.</p></section>')
    script = ('<script>(function(){'
              'var b=document.querySelectorAll(".tab");'
              'b.forEach(function(x){x.addEventListener("click",function(){'
              'b.forEach(function(y){var on=y===x;y.classList.toggle("on",on);y.setAttribute("aria-selected",on)});'
              'document.querySelectorAll(".panel").forEach(function(p){p.hidden=p.dataset.p!==x.dataset.t});'
              '})});'
              'var f=document.querySelectorAll(".ann-tabs button");'
              'f.forEach(function(x){x.addEventListener("click",function(){'
              'f.forEach(function(y){y.setAttribute("aria-pressed",y===x)});'
              'var g=x.dataset.g;'
              'document.querySelectorAll(".ann-card[data-g]").forEach(function(c){'
              'c.hidden=!(g==="all"||(" "+c.dataset.g+" ").indexOf(" "+g+" ")>-1)})'
              '})});'
              '})();</script>')
    return (f'<p class="crumb"><a href="../../../index.html">Accueil</a> › <a href="../">Troisième – BFEM</a> › {nom}</p>'
            f'<h1>Troisième – BFEM · {nom}</h1>' + onglets + panneaux + script)


def main():
    head, tail = modele()
    (BASE / "index.html").write_text(
        page("../../", "college/bfem/index.html", "Troisième – BFEM",
             "Troisième – BFEM : matières, sujets publics avec leur source, fiches et exercices.",
             accueil_corps(), head, tail), encoding="utf-8")
    for slug, nom, *_ in MATIERES:
        dossier = BASE / slug
        dossier.mkdir(exist_ok=True)
        (dossier / "index.html").write_text(
            page("../../../", f"college/bfem/{slug}/index.html", f"Troisième – BFEM · {nom}",
                 f"Troisième – BFEM · {nom} : annales du BFEM, fiches et exercices.",
                 matiere_corps(slug, nom), head, tail), encoding="utf-8")
    print("pages BFEM générées :", 1 + len(MATIERES))


if __name__ == "__main__":
    main()
