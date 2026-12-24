#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages Troisième – BFEM : une page d'accueil avec les matières
(sans LV2, les élèves de troisième n'en passent pas) et une page par matière.
Les sujets sont des liens vers les PDF d'origine, jamais recopiés.
"""
import pathlib, re

RACINE = pathlib.Path(__file__).resolve().parent.parent
BASE = RACINE / "college" / "bfem"

# Sources vérifiées (en-tête lu, aucun contenu recopié).
SOURCES = {
    "mathematiques": [
        dict(titre="Mathématiques · BFEM 2018 · session normale, 1<sup>er</sup> groupe (juillet)",
             note="Durée 2 h, coefficient 3. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours.",
             url="https://sitestest.ucad.sn/IREMPTdrupal/sites/default/files/2018Epreuve1%287%29.pdf",
             lien="Ouvrir le sujet (UCAD, IREMPT)"),
        dict(titre="Mathématiques · BFEM 2015 · correction, 1<sup>er</sup> groupe (juillet)",
             note="Le document ne précise pas s’il est officiel ou produit par un tiers : à considérer comme non officiel.",
             url="https://sitestest.ucad.sn/IREMPTdrupal/sites/default/files/BFEM_2015_Maths_1er_GroupeCorrection.pdf",
             lien="Ouvrir la correction (UCAD, IREMPT)"),
    ],
    "svt": [
        dict(titre="SVT · BFEM 2015 · trois sessions",
             note="Session normale de juillet, session de secours de juillet, session normale d’octobre. Durée 1 h 30, coefficient 2. Fichier hébergé par l’AUF.",
             url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015.pdf",
             lien="Ouvrir le fichier (AUF)"),
    ],
}

# Matières de troisième. La physique-chimie et la deuxième langue sont deux parcours distincts :
# un élève qui fait une deuxième langue ne fait pas de physique-chimie, et inversement.
MATIERES = [
    ("mathematiques", "Mathématiques", "Algèbre, géométrie, statistiques et proportionnalité."),
    ("physique-chimie", "Physique-Chimie", "Électricité, mécanique, chimie et lois de la matière. Parcours sans deuxième langue."),
    ("svt", "SVT", "Corps humain, génétique, écologie et géologie."),
    ("francais", "Français", "Lecture, grammaire, production écrite et dictée."),
    ("anglais", "Anglais", "Compréhension, expression écrite, grammaire et vocabulaire."),
    ("histoire-geographie", "Histoire-Géographie", "Grandes périodes de l’histoire, cartes et territoires."),
    ("deuxieme-langue", "Deuxième langue", "Allemand, espagnol, italien, portugais, russe. Parcours sans physique-chimie."),
]

LANGUES = ["Allemand", "Espagnol", "Italien", "Portugais", "Russe"]

EXTRA_CSS = (".bfem-list{list-style:none;padding:0;margin:1rem 0;max-width:46rem}"
             ".bfem-list li{border:1px solid var(--line);border-radius:var(--radius);padding:.9rem 1.1rem;margin:.6rem 0}"
             ".bfem-list b{display:block;margin-bottom:.2rem}"
             ".bfem-list small{color:var(--ink-2);display:block;margin-bottom:.4rem}"
             ".mat-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:.8rem;list-style:none;padding:0;margin:1rem 0}"
             ".mat-grid a{display:block;border:1px solid var(--line);border-radius:var(--radius);padding:.9rem 1rem;text-decoration:none;background:var(--card)}"
             ".mat-grid a:hover{border-color:var(--blue)}"
             ".mat-grid b{display:block;font-size:1.1rem}.mat-grid small{color:var(--ink-2)}"
             ".tabs{display:flex;gap:8px;margin:1rem 0}.tab{flex:1;padding:10px 8px;border:2px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}"
             ".tab.on{background:#1b5fc4;border-color:#1b5fc4;color:#fff}.panel[hidden]{display:none}"
             ".tab-js-off .tabs{display:none}")


def modele():
    """Reprend l'en-tête et le pied de page de la page BFEM actuelle (profondeur 2)."""
    t = (BASE / "index.html").read_text(encoding="utf-8")
    i = t.index('<main class="wrap">')
    j = t.index("</main>") + len("</main>")
    head, tail = t[:i], t[j:]
    if ".bfem-list" not in head:
        head = head.replace("</style></head>", EXTRA_CSS + "</style></head>", 1)
    return head, tail


def page(rel_prefix, slug_chemin, titre, desc, corps, head, tail):
    h = head
    h = re.sub(r"<title>.*?</title>", f"<title>{titre} — Annales Bac Sénégal</title>", h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               f'<link rel="canonical" href="https://diamanka.github.io/bac-s2-maths-senegal/{slug_chemin}">', h, count=1)
    if rel_prefix != "../../":
        h = h.replace("../../", rel_prefix)
    return h + f"<main class=\"wrap\">{corps}</main>" + (tail.replace("../../", rel_prefix) if rel_prefix != "../../" else tail)


def cartes_matieres(prefixe):
    lignes = []
    for slug, nom, desc in MATIERES:
        if slug in SOURCES:
            lignes.append(f'<li><a href="{prefixe}{slug}/"><b>{nom}</b><small>{desc} Sujets publics disponibles.</small></a></li>')
        else:
            lignes.append(f'<li><a href="{prefixe}{slug}/"><b>{nom}</b><small>{desc} En préparation.</small></a></li>')
    return '<ul class="mat-grid">' + "".join(lignes) + "</ul>"


def corps_accueil():
    return ('<h1>Troisième – BFEM</h1>'
            '<p>Les matières du BFEM, dans une seule liste. Chaque élève lit les matières qui le concernent : '
            'la physique-chimie ou une deuxième langue, selon son parcours. '
            'Cliquez sur une matière pour voir les sujets publics disponibles, avec leur source.</p>'
            + cartes_matieres("") +
            '<p><a href="../../index.html">← Retour à l’accueil</a></p>')


def sujets_html(slug):
    if slug in SOURCES:
        items = "".join(
            f'<li><b>{s["titre"]}</b><small>{s["note"]}</small><br><a href="{s["url"]}" rel="noopener">{s["lien"]}</a></li>'
            for s in SOURCES[slug])
        return ('<p>Sujets publics du BFEM, avec leur source. Les documents ne sont pas recopiés : '
                'chaque lien ouvre le PDF d’origine.</p><ul class="bfem-list">' + items + '</ul>')
    if slug == "deuxieme-langue":
        items = "".join(f'<li><b>{langue}</b><small>Sujets en cours de recherche.</small></li>' for langue in LANGUES)
        return '<p>Sujets de deuxième langue, par langue.</p><ul class="bfem-list">' + items + '</ul>'
    return '<p>Les sujets publics de cette matière ne sont pas encore rassemblés ici.</p>'


def corps_matiere(slug, nom):
    onglets = ('<div class="tabs" role="tablist">'
               '<button class="tab on" role="tab" aria-selected="true" data-t="enonces">📄 Énoncés</button>'
               '<button class="tab" role="tab" aria-selected="false" data-t="fiches">📚 Fiches de révision</button>'
               '<button class="tab" role="tab" aria-selected="false" data-t="exercices">✏️ Exercices</button>'
               '</div>')
    panneaux = (
        '<section class="panel" data-p="enonces">' + sujets_html(slug) + '</section>'
        '<section class="panel" data-p="fiches" hidden><p><strong>En préparation.</strong> '
        'Les fiches de révision de cette matière arrivent bientôt.</p></section>'
        '<section class="panel" data-p="exercices" hidden><p><strong>En préparation.</strong> '
        'Les exercices corrigés de cette matière arrivent bientôt.</p></section>')
    script = ('<script>(function(){var b=document.querySelectorAll(".tab");'
              'b.forEach(function(x){x.addEventListener("click",function(){'
              'b.forEach(function(y){var on=y===x;y.classList.toggle("on",on);y.setAttribute("aria-selected",on)});'
              'document.querySelectorAll(".panel").forEach(function(p){p.hidden=p.dataset.p!==x.dataset.t});'
              '})})})();</script>')
    return (f'<h1>Troisième – BFEM · {nom}</h1>' + onglets + panneaux + script +
            '<p><a href="../">← Retour aux matières du BFEM</a></p>')


def main():
    head, tail = modele()
    # Accueil BFEM
    (BASE / "index.html").write_text(
        page("../../", "college/bfem/index.html", "Troisième – BFEM",
             "Troisième – BFEM : matières et sujets publics disponibles, avec leur source.",
             corps_accueil(), head, tail), encoding="utf-8")
    # Pages par matière (profondeur 3)
    for slug, nom, desc in MATIERES:
        dossier = BASE / slug
        dossier.mkdir(exist_ok=True)
        (dossier / "index.html").write_text(
            page("../../../", f"college/bfem/{slug}/index.html", f"Troisième – BFEM · {nom}",
                 f"Troisième – BFEM · {nom} : sujets publics et sources.",
                 corps_matiere(slug, nom), head, tail), encoding="utf-8")
    print("pages BFEM générées :", 1 + len(MATIERES))


if __name__ == "__main__":
    main()
