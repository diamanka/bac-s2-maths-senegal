#!/usr/bin/env python3
"""Régénère sitemap.xml à partir des pages HTML réellement présentes.

Sont publiées : toutes les pages index.html (hubs de série, matières, années,
fiches de révision, recherche…) sauf les redirections et l'ancien dossier
techniques/, plus les contenus non-index (fiches, exercices, corrigés rédigés,
visionneuses sujet.html / sujets.html, et la page
Terminale – BAC bac.html).

Les corrigés HTML hors du dossier racine corrections/ sont inclus aussi :
dossiers corriges/ (BFEM, CFEE, concours) et pages de série dont le nom
commence par corrige. Les PDF, les redirections et les pages noindex restent
hors sitemap. Les URL sources gardent l'adresse GitHub Pages, comme le
reste du fichier : tools/build-cloudflare.sh les réécrit ensuite vers
https://annalesdusenegal.com/ sans .html.

Usage : py tools/generer-sitemap.py
"""
from pathlib import Path
import re
import sys

BASE = "https://diamanka.github.io/bac-s2-maths-senegal/"
ROOT = Path(__file__).resolve().parent.parent
# Anciens hubs remplacés par /steg/, /stidd/, /s3/, /s4-s5/, /t1-t2/, /f6/.
DOSSIERS_EXCLUS = {"techniques"}
CONTENUS_NON_INDEX = {"fiches", "exercices", "corrections"}
DOSSIERS_CORRIGES = {"corriges", "corrections"}
FICHIERS_RACINE = {"sujet.html", "sujets.html", "bac.html"}

REFRESH = re.compile(r'http-equiv=["\']refresh["\']', re.I)
NOINDEX = re.compile(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', re.I)


def est_page_corrige(parties):
    """Pages HTML de corrigé, y compris hors du dossier racine corrections/."""
    if any(p in DOSSIERS_CORRIGES for p in parties[:-1]):
        return True
    nom = parties[-1].lower()
    return nom.startswith("corrige")


def est_publiee(p: Path):
    rel = p.relative_to(ROOT).as_posix()
    parties = p.relative_to(ROOT).parts
    if any(x.startswith(".") for x in parties):
        return None
    if parties[0] in DOSSIERS_EXCLUS or rel == "404.html":
        return None
    index = rel.endswith("index.html")
    if (
        not index
        and parties[0] not in CONTENUS_NON_INDEX
        and rel not in FICHIERS_RACINE
        and not est_page_corrige(parties)
    ):
        return None
    with p.open(encoding="utf-8", errors="ignore") as f:
        tete = f.read(8192)
    if REFRESH.search(tete) or NOINDEX.search(tete):
        return None
    chemin = rel[: -len("index.html")] if index else rel
    return BASE + chemin


def main():
    urls = []
    for p in sorted(ROOT.rglob("*.html")):
        u = est_publiee(p)
        if u:
            urls.append(u)
    doublons = {u for u in urls if urls.count(u) > 1}
    assert not doublons, doublons
    urls.sort()
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lignes += [f"  <url><loc>{u}</loc></url>" for u in urls]
    lignes.append("</urlset>")
    sortie = ROOT / "sitemap.xml"
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(urls)} URL écrites dans {sortie.name}")


if __name__ == "__main__":
    sys.exit(main())
