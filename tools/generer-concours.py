"""Génère concours/crem/ et concours/fastef/ : sujets publics rangés par matière.

Lancer depuis la racine du dépôt : python3 tools/generer-concours.py
Ajouter un sujet = déposer le PDF dans concours/<nom>/sujets/ et une ligne ci-dessous.
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "concours"
UCAD = "En-tête de l’UCAD et de la FASTEF visible sur la copie. Photo publiée par samabac.sn."
CONCOURS = {
    "crem": ("CREM", "Concours de recrutement d’élèves-maîtres · sujets publics", [
        ("Dictées", [
            ("2025", "Admissibilité", "2025_dictee.pdf", "En-tête non vérifié : seule la dictée est visible sur la photo publiée par concoursn.com."),
            ("2024", "Dictée", "2024_dictee.pdf", "En-tête non vérifié : seule la dictée est visible sur la photo publiée par concoursn.com."),
        ]),
        ("Admission 2024", [
            ("2024", "Anglais", "2024_anglais.pdf", "En-tête officiel et tampon du ministère visibles sur la copie. Le bas de la page 2 est peu net. Photos publiées par samabac.sn."),
            ("2024", "Option français", "2024_cce_francais.pdf", "Contrôle de connaissances à enseigner : texte suivi de questions, mathématiques, sciences. Tampon du ministère visible. La photo de la page 2 est coupée à droite et porte une réponse manuscrite d’un candidat. Photos publiées par samabac.sn."),
        ])],
        "Depuis 2026, la présélection a changé de format : ces sujets sont ceux des sessions précédentes."),
    "fastef": ("FASTEF", "Concours d’entrée à la FASTEF (UCAD, Dakar) · sujets publics", [
        ("Histoire-géographie", [
            ("2024", "Niveau licence", "2024_hg_licence.pdf", UCAD), ("2024", "Niveau master", "2024_hg_master.pdf", UCAD),
            ("2023", "Niveau bac", "2023_hg_bac.pdf", UCAD)]),
        ("Mathématiques", [("2024", "Niveau licence", "2024_maths_licence.pdf", UCAD)]),
        ("Physique", [("2024", "Niveau licence", "2024_physique_licence.pdf", UCAD), ("2024", "Niveau master", "2024_physique_master.pdf", UCAD)]),
        ("Chimie", [("2024", "Niveau licence", "2024_chimie_licence.pdf", UCAD), ("2024", "Niveau master", "2024_chimie_master.pdf", UCAD)]),
    ], ""),
}


def carte(annee, titre, fichier, note):
    return (f'<details class="ann-card"><summary><b>{annee}</b><small class="ann-ok">Sujet</small><small class="ann-meta">{titre}</small></summary>'
            f'<div class="ann-docs"><div class="ann-reader" data-kind="pdf" data-auto><a href="sujets/{fichier}">Sujet</a><div class="ann-render"></div></div>'
            f'<p class="ann-note">{note}</p></div></details>')


for slug, (nom, sous, groupes, avis) in CONCOURS.items():
    f = BASE / slug / "index.html"
    h = f.read_text(encoding="utf-8")
    corps = '<link rel="stylesheet" href="../../annales-ui.css?v=1"><script defer src="../../annales-ui.js?v=1"></script>'
    corps += f'<h1>{nom}</h1><p>{sous}</p>' + (f'<p class="ann-note">{avis}</p>' if avis else "")
    for titre, sujets in groupes:
        for s in sujets:
            assert (BASE / slug / "sujets" / s[2]).exists(), s[2]
        corps += (f'<h2>{titre}</h2><div class="ann-ui ann-catalogue"><section class="ch ann-section"><div class="ann-grid">'
                  + "".join(carte(*s) for s in sujets) + '</div></section></div>')
    corps += '<p><a href="../../index.html">← Retour à l’accueil</a></p>'
    i, j = h.index('<main class="wrap">'), h.rindex("</main>")
    f.write_text(h[:i] + '<main class="wrap">' + corps + h[j:], encoding="utf-8")
print("pages concours générées :", len(CONCOURS))
