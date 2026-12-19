#!/usr/bin/env python3
"""Sort les cartes SVG intégrées des fiches en fichiers .svg externes.

Une carte de 300 à 600 Ko en ligne dans le HTML alourdit chaque page et
empêche sa mise en cache séparée. Chaque <svg class="mp"> de plus de 20 Ko
est donc écrit dans un fichier .svg voisin, puis remplacé par une balise
<img> (dimensions du viewBox pour éviter les décalages de mise en page,
chargement différé). Le CSS de la fiche est complété pour dimensionner les
images exactement comme les SVG en ligne.

Le script est idempotent : relancé, il ne trouve plus de grand SVG en ligne.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "fiches" / "l2-histoire-geographie"
SEUIL = 20_000
SVG = re.compile(r"<svg\b[^>]*>.*?</svg>", re.S)


def adapter_css(texte: str) -> str:
    texte = re.sub(r"\.fig svg\.mp(\s*)\{", r".fig svg.mp,.fig img.mp\1{", texte)
    texte = re.sub(r"\.fig svg(\s*)\{", r".fig svg,.fig img.mp\1{", texte)
    return texte.replace(":has(svg.mp)", ":has(.mp)")


def traiter(chemin: Path) -> tuple[int, list[str]]:
    texte = chemin.read_bytes().decode("utf-8")
    grands = [m for m in SVG.finditer(texte) if len(m.group(0)) > SEUIL]
    if not grands:
        return 0, []

    produits: list[str] = []
    morceaux: list[str] = []
    debut = 0
    for indice, m in enumerate(grands, 1):
        morceaux.append(texte[debut:m.start()])
        svg = m.group(0)
        ouverture = re.match(r"<svg\b[^>]*>", svg).group(0)
        viewbox = re.search(r'viewBox="0 0 (\d+) (\d+)"', ouverture)
        if not viewbox:
            sys.exit(f"{chemin.name} : viewBox introuvable dans le SVG n°{indice}")
        largeur, hauteur = viewbox.groups()
        etiquette = re.search(r'aria-label="([^"]*)"', ouverture)
        alt = html.unescape(etiquette.group(1)) if etiquette else ""
        try:
            ElementTree.fromstring(svg)
        except ElementTree.ParseError as erreur:
            sys.exit(f"{chemin.name} : SVG n°{indice} invalide en XML ({erreur})")

        nom = f"{chemin.stem}-carte.svg" if len(grands) == 1 else f"{chemin.stem}-carte{indice}.svg"
        (chemin.parent / nom).write_bytes((svg + "\n").encode("utf-8"))
        produits.append(nom)
        attributs = f'class="mp" src="{nom}" alt="{html.escape(alt, quote=True)}"'
        morceaux.append(
            f'<img {attributs} width="{largeur}" height="{hauteur}" loading="lazy" decoding="async">'
        )
        debut = m.end()
    morceaux.append(texte[debut:])
    resultat = adapter_css("".join(morceaux))
    chemin.write_bytes(resultat.encode("utf-8"))
    return len(grands), produits


def main() -> None:
    total = 0
    for chemin in sorted(DOSSIER.glob("*.html")):
        nombre, produits = traiter(chemin)
        if nombre:
            total += nombre
            avant = chemin.stat().st_size
            print(f"{chemin.name}: {nombre} carte(s) -> {', '.join(produits)} ({avant} octets)")
    if total == 0:
        print("Aucune carte en ligne à extraire.")
    else:
        print(f"Terminé : {total} carte(s) extraite(s).")


if __name__ == "__main__":
    main()
