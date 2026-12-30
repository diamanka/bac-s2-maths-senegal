#!/usr/bin/env python3
"""Injecte un bloc JSON-LD idempotent sur les pages principales et les catalogues.

Les sources gardent l'ancienne adresse GitHub Pages. Les copies publiées
réécrivent ces URL vers https://annalesdusenegal.com/.
Usage : python3 tools/injecter-jsonld.py [--root DOSSIER]
"""
from __future__ import annotations

import argparse
import json
import re
from html import unescape
from pathlib import Path

BASE = "https://diamanka.github.io/bac-s2-maths-senegal/"
MARQUE = "data-annales-jsonld"
SCRIPT_LD = re.compile(
    r'<script\b[^>]*\btype\s*=\s*["\']application/ld\+json["\'][^>]*>.*?</script>\s*',
    re.I | re.S,
)
META = re.compile(r"<meta\b[^>]*>", re.I)
ATTR = re.compile(r'([^\s=]+)\s*=\s*("([^"]*)"|\'([^\']*)\')', re.I)
TITLE = re.compile(r"<title>(.*?)</title>", re.I | re.S)
H1 = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.I | re.S)
CANONICAL = re.compile(
    r'<link\b[^>]*\brel\s*=\s*["\']canonical["\'][^>]*>',
    re.I,
)
HREF = re.compile(r'\bhref\s*=\s*["\']([^"\']+)["\']', re.I)
TAGS = re.compile(r"<[^>]+>")

PRINCIPALES = {
    "index.html",
    "bac.html",
    "college/index.html",
    "college/bfem/index.html",
    "lycee/index.html",
    "lycee/seconde/index.html",
    "lycee/premiere/index.html",
    "concours/index.html",
    "universites/index.html",
    "actualites/index.html",
    "contact/index.html",
    "mentions-legales/index.html",
    "confidentialite/index.html",
}
SERIES = {
    "s1", "s2", "s1a", "s2a", "s1a-s2a", "l1", "l2", "la", "lar",
    "s3", "s4", "s5", "s4-s5", "steg", "stidd", "t1-t2", "f6",
}
LIBELLES = {
    "college": "Collège",
    "cfee": "CM2 – CFEE – Entrée en 6e",
    "sixieme": "Sixième",
    "cinquieme": "Cinquième",
    "quatrieme": "Quatrième",
    "bfem": "Troisième – BFEM",
    "lycee": "Lycée",
    "seconde": "Seconde",
    "premiere": "Première",
    "concours": "Concours",
    "universites": "Liens utiles",
    "actualites": "Actualités",
    "contact": "Contact",
    "mentions-legales": "Mentions légales",
    "confidentialite": "Confidentialité",
    "techniques": "Séries techniques",
    "annales-par-serie": "Annales par série",
    "s1": "Série S1",
    "s2": "Série S2",
    "s1a": "Série S1A",
    "s2a": "Série S2A",
    "s1a-s2a": "Séries S1A–S2A",
    "l1": "Série L’1",
    "l2": "Série L2",
    "la": "Série LA",
    "lar": "Série L-AR",
    "l-ar": "Série L-AR",
    "s3": "Série S3",
    "s4": "Série S4",
    "s5": "Série S5",
    "s4-s5": "Séries S4–S5",
    "steg": "Série STEG",
    "stidd": "Série STIDD",
    "t1-t2": "Séries T1–T2",
    "f6": "Série F6",
    "s": "Série S",
    "l": "Série L",
    "maths": "Mathématiques",
    "mathematiques": "Mathématiques",
    "physique": "Sciences physiques",
    "physique-chimie": "Physique-chimie",
    "svt": "SVT",
    "francais": "Français",
    "anglais": "Anglais",
    "philosophie": "Philosophie",
    "histoire-geographie": "Histoire-géographie",
    "histoire": "Histoire",
}


def texte(html: str) -> str:
    return unescape(TAGS.sub("", html)).replace("\xa0", " ").strip()


def attributs(tag: str) -> dict[str, str]:
    valeurs = {}
    for nom, _brut, double, simple in ATTR.findall(tag):
        valeurs[nom.lower()] = unescape(double or simple)
    return valeurs


def meta_contenu(html: str, **cibles: str) -> str:
    for tag in META.findall(html):
        attrs = attributs(tag)
        if all(attrs.get(cle) == valeur for cle, valeur in cibles.items()):
            return attrs.get("content", "").strip()
    return ""


def chemin_public(rel: str) -> str:
    if rel == "index.html":
        return ""
    if rel.endswith("/index.html"):
        return rel[: -len("index.html")]
    if rel.endswith(".html"):
        return rel[:-5]
    return rel


def url_source(rel: str) -> str:
    return BASE + chemin_public(rel)


def pages_empreinte(racine: Path) -> set[str]:
    bloquees: set[str] = set()
    outils = racine / "tools"
    if not outils.is_dir():
        return bloquees
    for registre in outils.rglob("*.json"):
        try:
            brut = registre.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if "empreinte_corps" not in brut and "sha256_sujet" not in brut:
            continue
        for trouve in re.findall(r'[^"\']+\.html', brut):
            bloquees.add(trouve.lstrip("./"))
    return bloquees


def est_catalogue(rel: str) -> bool:
    parties = Path(rel).parts
    if not parties or parties[-1] != "index.html":
        return False
    if parties[0] in SERIES and len(parties) in (2, 3):
        return True
    if parties[0] == "annales-par-serie" and len(parties) in (3, 4):
        return True
    if parties[0] == "college" and len(parties) in (3, 4):
        return True
    if parties[0] == "lycee" and len(parties) >= 3 and parties[1] in {"seconde", "premiere"}:
        return len(parties) in (4, 5)
    if parties[0] == "concours" and len(parties) == 3:
        return True
    if parties[0] == "techniques" and len(parties) in (2, 3):
        return True
    return False


def page_cible(rel: str) -> bool:
    return rel in PRINCIPALES or est_catalogue(rel)


def nom_site(racine: Path) -> str:
    accueil = racine / "index.html"
    if accueil.is_file():
        html = accueil.read_text(encoding="utf-8")
        nom = meta_contenu(html, property="og:site_name")
        if nom:
            return nom
    manifeste = racine / "manifest.json"
    if manifeste.is_file():
        try:
            nom = json.loads(manifeste.read_text(encoding="utf-8")).get("name", "").strip()
        except json.JSONDecodeError:
            nom = ""
        if nom:
            return nom
    return "Annales du Sénégal"


def reseaux(racine: Path) -> list[str]:
    contact = racine / "contact" / "index.html"
    liens = []
    if contact.is_file():
        html = contact.read_text(encoding="utf-8")
        for href in re.findall(r'href="(https://(?:www\.)?(?:facebook|tiktok)\.com/[^"]+)"', html):
            if href not in liens:
                liens.append(href)
    youtube = "https://www.youtube.com/@annalesdusenegal"
    if youtube not in liens:
        liens.append(youtube)
    return liens


def description_page(html: str) -> str:
    desc = meta_contenu(html, name="description")
    if desc:
        return desc
    entete = re.search(r"<header\b[^>]*>.*?<p\b[^>]*>(.*?)</p>", html, re.I | re.S)
    if entete:
        return texte(entete.group(1))
    lede = re.search(r'<p\b[^>]*class="[^"]*lede[^"]*"[^>]*>(.*?)</p>', html, re.I | re.S)
    if lede:
        return texte(lede.group(1))
    return ""


def nom_page(html: str, rel: str) -> str:
    if rel == "bac.html":
        return "Terminale – BAC"
    if rel == "index.html":
        titre = TITLE.search(html)
        if titre:
            return texte(titre.group(1))
    h1 = H1.search(html)
    if h1:
        nom = texte(h1.group(1))
        if nom and len(nom) <= 80:
            return nom
    titre = TITLE.search(html)
    if titre:
        return texte(titre.group(1))
    if h1:
        nom = texte(h1.group(1))
        if nom:
            return nom
    return LIBELLES.get(Path(rel).parent.name, Path(rel).parent.name)


def parent_rel(rel: str) -> str | None:
    if rel in {"index.html"}:
        return None
    parties = list(Path(rel).parts)
    if parties[-1] == "index.html":
        parties = parties[:-1]
    elif parties[-1].endswith(".html"):
        parties = parties[:-1]
    if not parties:
        return "index.html"
    if parties == ["bac"]:
        return "index.html"
    dossier = Path(*parties[:-1]) if len(parties) > 1 else Path()
    candidat = (dossier / "index.html").as_posix() if dossier.parts else "index.html"
    if candidat == "bac.html":
        return "index.html"
    return candidat


def fil(rel: str, racine: Path, nom_courant: str) -> list[dict]:
    chaine = []
    courant = rel
    vus = set()
    while courant and courant not in vus:
        vus.add(courant)
        if courant == rel:
            nom = nom_courant
        elif courant == "index.html":
            nom = "Accueil"
        elif courant == "bac.html":
            nom = "Terminale – BAC"
        else:
            page = racine / courant
            nom = LIBELLES.get(Path(courant).parent.name, Path(courant).parent.name)
            if page.is_file():
                try:
                    nom = nom_page(page.read_text(encoding="utf-8"), courant)
                except (OSError, UnicodeDecodeError):
                    pass
        chaine.append({"nom": nom, "url": url_source(courant)})
        if courant == "index.html":
            break
        courant = parent_rel(courant)
        if courant and courant != "index.html" and not (racine / courant).is_file():
            # Remonter jusqu'à une page existante, sinon l'accueil.
            while courant and courant != "index.html" and not (racine / courant).is_file():
                courant = parent_rel(courant)
    chaine.reverse()
    elements = []
    for i, item in enumerate(chaine, start=1):
        elements.append({
            "@type": "ListItem",
            "position": i,
            "name": item["nom"],
            "item": item["url"],
        })
    return elements


def graphe(rel: str, html: str, racine: Path, site: str, sociaux: list[str]) -> dict:
    page_url = url_source(rel)
    nom = nom_page(html, rel)
    desc = description_page(html)
    organisation = {
        "@type": "Organization",
        "@id": BASE + "#organization",
        "name": site,
        "url": BASE,
        "logo": BASE + "icon-512.png",
    }
    if sociaux:
        organisation["sameAs"] = sociaux
    site_web = {
        "@type": "WebSite",
        "@id": BASE + "#website",
        "name": site,
        "alternateName": ["Annales Sénégal", "annalesdusenegal.com"],
        "url": BASE,
        "inLanguage": "fr",
        "publisher": {"@id": BASE + "#organization"},
    }
    accueil_desc = description_page((racine / "index.html").read_text(encoding="utf-8")) if (racine / "index.html").is_file() else ""
    if accueil_desc:
        site_web["description"] = accueil_desc
    if rel == "index.html":
        site_web["potentialAction"] = {
            "@type": "SearchAction",
            "target": {
                "@type": "EntryPoint",
                "urlTemplate": BASE + "recherche/?q={search_term_string}",
            },
            "query-input": "required name=search_term_string",
        }
        if desc:
            site_web["description"] = desc
        page = {
            "@type": "WebPage",
            "@id": BASE + "#webpage",
            "url": BASE,
            "name": nom,
            "inLanguage": "fr",
            "isPartOf": {"@id": BASE + "#website"},
            "about": {"@id": BASE + "#organization"},
            "publisher": {"@id": BASE + "#organization"},
        }
        if desc:
            page["description"] = desc
        return {"@context": "https://schema.org", "@graph": [site_web, organisation, page]}

    if rel == "contact/index.html":
        type_page = "ContactPage"
    elif rel in {"mentions-legales/index.html", "confidentialite/index.html"}:
        type_page = "WebPage"
    else:
        type_page = "CollectionPage"
    page = {
        "@type": type_page,
        "@id": page_url + "#webpage",
        "url": page_url,
        "name": nom,
        "inLanguage": "fr",
        "isPartOf": {"@id": BASE + "#website"},
        "publisher": {"@id": BASE + "#organization"},
    }
    if desc:
        page["description"] = desc
    page["breadcrumb"] = {"@id": page_url + "#breadcrumb"}
    return {
        "@context": "https://schema.org",
        "@graph": [
            site_web,
            organisation,
            page,
            {
                "@type": "BreadcrumbList",
                "@id": page_url + "#breadcrumb",
                "itemListElement": fil(rel, racine, nom),
            },
        ],
    }


def bloc(donnees: dict) -> str:
    payload = json.dumps(donnees, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")
    return f'<script type="application/ld+json" {MARQUE}="1">{payload}</script>\n'


def injectable(rel: str, html: str, bloquees: set[str]) -> bool:
    if rel in bloquees or rel == "google47fd4f48cb8ca2b4.html":
        return False
    if re.fullmatch(r"google[0-9a-f]{16}\.html", Path(rel).name):
        return False
    if not re.search(r"</head>", html, re.I) and not re.search(r"<body\b", html, re.I):
        return False
    if re.search(r'\bhttp-equiv=["\']refresh["\']', html, re.I):
        return False
    if not TITLE.search(html):
        return False
    return page_cible(rel)


def appliquer(racine: Path | str = ".") -> int:
    racine = Path(racine)
    bloquees = pages_empreinte(racine)
    site = nom_site(racine)
    sociaux = reseaux(racine)
    modifies = 0
    for page in sorted(racine.rglob("*.html")):
        rel = page.relative_to(racine).as_posix()
        if any(part.startswith(".") or part in {"tools", "_site", "node_modules"} for part in page.relative_to(racine).parts):
            continue
        try:
            html = page.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if not injectable(rel, html, bloquees):
            continue
        neuf = SCRIPT_LD.sub("", html)
        insertion = bloc(graphe(rel, html, racine, site, sociaux))
        if re.search(r"</head>", neuf, re.I):
            neuf, n = re.subn(r"</head>", insertion + "</head>", neuf, count=1, flags=re.I)
        else:
            neuf, n = re.subn(r"<body\b", insertion + "<body", neuf, count=1, flags=re.I)
        if n != 1:
            continue
        if neuf != html:
            page.write_text(neuf, encoding="utf-8")
            modifies += 1
    return modifies


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    print(f"JSON-LD injecté : {appliquer(args.root)} pages")


if __name__ == "__main__":
    main()
