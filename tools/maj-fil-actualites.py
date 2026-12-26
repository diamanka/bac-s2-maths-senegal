#!/usr/bin/env python3
"""Met à jour le fil d'actualités de l'accueil (accueil-fil.json).

Bibliothèque standard uniquement. Le script :
  * interroge les flux officiels vérifiés (RSS ou API WordPress) ;
  * fusionne les annonces manuelles prioritaires de tools/accueil-fil-manuel.json ;
  * nettoie les liens (paramètres utm_*), normalise les titres (Unicode gras, espaces) ;
  * dédoublonne par URL et par titre proche ;
  * classe chaque élément dans une des 5 catégories : education, concours,
    universites, site, autres ;
  * limite le nombre d'éléments par source et retire les éléments automatiques
    trop anciens (jamais les annonces manuelles ni l'élément épinglé) ;
  * réécrit accueil-fil.json avec le schéma lu par accueil-prototype.js.

Si toutes les sources échouent, ou si le résultat ne passe pas les contrôles,
le fichier existant est conservé tel quel.

Usage :
  python3 tools/maj-fil-actualites.py              # met à jour accueil-fil.json
  python3 tools/maj-fil-actualites.py --sortie /tmp/fil.json   # écrit ailleurs (test)
  python3 tools/maj-fil-actualites.py --verifier   # contrôle aussi les liens
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHIER_FIL = os.path.join(RACINE, "accueil-fil.json")
FICHIER_MANUEL = os.path.join(RACINE, "tools", "accueil-fil-manuel.json")

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")
TIMEOUT = 20

CATEGORIES = ["education", "concours", "universites", "site", "autres"]
FILTRES_DEFAUT = [
    {"id": "education", "label": "Éducation"},
    {"id": "concours", "label": "Concours"},
    {"id": "universites", "label": "Universités"},
    {"id": "site", "label": "Nouveautés du site"},
    {"id": "autres", "label": "Autres"},
]

# Flux officiels vérifiés le 25 décembre 2026.
SOURCES = [
    {"id": "odb", "nom": "Office du baccalauréat", "format": "rss",
     "url": "https://officedubac.sn/feed/", "defaut": "education", "max": 3, "jours": 45},
    {"id": "mesri", "nom": "MESRI", "format": "rss",
     "url": "https://mesrisenegal.sn/feed", "defaut": "universites", "max": 4, "jours": 60},
    {"id": "eu", "nom": "Espace Universitaire (MESRI)", "format": "rss",
     "url": "https://espaceuniversitaire.mesrisenegal.sn/public/rss.xml",
     "defaut": "universites", "max": 4, "jours": 60},
    {"id": "aps", "nom": "APS", "format": "wp",
     "url": "https://aps.sn/wp-json/wp/v2/posts?categories=148,574&per_page=20&_fields=date,link,title",
     "defaut": "education", "max": 4, "jours": 45,
     "filtrer": True},
    {"id": "uam", "nom": "Université Amadou Mahtar Mbow", "format": "rss",
     "url": "https://uam.sn/feed/", "defaut": "universites", "max": 3, "jours": 60},
    {"id": "uasz", "nom": "Université Assane Seck de Ziguinchor", "format": "rss",
     "url": "https://uasz.sn/feed/", "defaut": "universites", "max": 3, "jours": 60},
    {"id": "ussein", "nom": "Université du Sine Saloum (USSEIN)", "format": "rss",
     "url": "https://www.ussein.sn/category/actualites/feed/",
     "defaut": "universites", "max": 3, "jours": 60},
    {"id": "unchk", "nom": "Université numérique Cheikh Hamidou Kane", "format": "rss",
     "url": "https://www.unchk.sn/feed/", "defaut": "universites", "max": 3, "jours": 60},
    {"id": "ucad", "nom": "Université Cheikh Anta Diop de Dakar", "format": "rss",
     "url": "https://www.ucad.sn/rss.xml", "defaut": "universites", "max": 3, "jours": 60},
    {"id": "esp", "nom": "École supérieure polytechnique", "format": "rss",
     "url": "https://esp.sn/feed/", "defaut": "universites", "max": 3, "jours": 60},
]

SITE_EN_LIGNE = "https://diamanka.github.io/bac-s2-maths-senegal/"
MAX_AUTO = 30          # nombre maximal d'éléments automatiques dans le fil
MAX_PAR_JOUR_SOURCE = 2  # évite qu'une source publiée en lot monopolise le fil

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]


# ---------------------------------------------------------------- utilitaires

def log(msg: str) -> None:
    print(msg, file=sys.stderr)


def telecharger(url: str) -> bytes:
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/rss+xml, application/xml, text/xml, application/json;q=0.9, */*;q=0.8",
        "Accept-Language": "fr-FR,fr;q=0.9",
    })
    with urllib.request.urlopen(req, timeout=TIMEOUT) as rep:
        return rep.read()


def nettoyer_url(url: str) -> str:
    url = html.unescape((url or "").strip())
    if not re.match(r"^https?://", url, re.I):
        return url
    p = urllib.parse.urlsplit(url)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
         if not k.lower().startswith("utm_")]
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(q), ""))


def cle_url(url: str) -> str:
    url = nettoyer_url(url)
    if not re.match(r"^https?://", url, re.I):
        return url.strip().lstrip("./").rstrip("/")
    p = urllib.parse.urlsplit(url)
    hote = p.netloc.lower()
    if hote.startswith("www."):
        hote = hote[4:]
    return hote + p.path.rstrip("/") + (("?" + p.query) if p.query else "")


def normaliser_titre(titre: str) -> str:
    t = html.unescape(titre or "")
    t = re.sub(r"<[^>]+>", " ", t)
    t = unicodedata.normalize("NFKC", t)  # lettres Unicode grasses/italiques -> lettres simples
    t = t.replace("\u00a0", " ").replace("\u202f", " ").replace("\u200b", "")
    t = t.replace("\ufffd", "")
    t = re.sub(r"\s+", " ", t).strip()
    return t


def cle_titre(titre: str) -> str:
    t = unicodedata.normalize("NFKD", normaliser_titre(titre).lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"(\d)\s+(?=\d)", r"\1", t)  # « 1 000 » -> « 1000 »
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


MOTS_VIDES = set(
    "le la les l un une des de du d a au aux et en pour sur dans par avec ce cette ces qui que se son "
    "sa ses leur leurs est sont il elle ou plus apres avant sous entre vers chez ne pas".split())


def mots_utiles(titre: str) -> set[str]:
    return {w for w in cle_titre(titre).split() if w not in MOTS_VIDES}


def titres_proches(a: str, b: str) -> bool:
    """Vrai si deux titres désignent la même annonce (reformulation comprise)."""
    if not a or not b:
        return False
    if a == b:
        return True
    ma, mb = mots_utiles(a), mots_utiles(b)
    if not ma or not mb:
        return False
    communs = len(ma & mb)
    # Un titre court entièrement repris dans un titre plus précis n'est pas un doublon
    # (ex. « Epreuves Bac 2026 » et « Epreuves Bac Tech 2026 »).
    if communs == min(len(ma), len(mb)):
        return False
    return communs / min(len(ma), len(mb)) >= 0.8 and communs >= 3


def date_libelle(d: dt.date) -> str:
    return f"{d.day} {MOIS[d.month - 1]} {d.year}"


def lire_date(valeur: str) -> dt.date | None:
    valeur = (valeur or "").strip()
    if not valeur:
        return None
    try:
        return parsedate_to_datetime(valeur).date()
    except (TypeError, ValueError, IndexError):
        pass
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", valeur)
    if m:
        try:
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def identifiant(source_id: str, url: str) -> str:
    chemin = urllib.parse.urlsplit(url).path.rstrip("/").rsplit("/", 1)[-1]
    base = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", chemin.lower())
                  .encode("ascii", "ignore").decode()).strip("-")
    h = hashlib.sha1(cle_url(url).encode("utf-8")).hexdigest()[:6]
    return f"{source_id}-{base[:60]}-{h}" if base else f"{source_id}-{h}"


# ---------------------------------------------------------------- classement

def sans_accents(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


MOTS_CONCOURS = re.compile(
    r"\bconcours\b|\bselection esp|\bfastef\b|\bcrem\b|recrutement d.(eleves|enseignants|professeurs)")
MOTS_UNIV = re.compile(
    r"universit|\bucad\b|\bugb\b|\buasz\b|\buadb\b|\buidt\b|\buam\b|\bussein\b|\bunchk\b|"
    r"\burdfs\b|campusen|\bmesri\b|enseignement superieur|\bcrous\b|\bise\b|\bdoctorat|\bmaster\b|"
    r"\bbacheliers?\b.*\borientation|\brecteur\b|\betudiants?\b|\bfaculte\b|\bisept?\b")
MOTS_EDUCATION = re.compile(
    r"\bbac\b|baccalaureat|\bbfem\b|\bcfee\b|mirador|\becoles?\b|\beleves?\b|\blycees?\b|"
    r"\bcolleges?\b|scolaire|\bclasse|enseignant|\bief\b|inspection d.academie|\bmen\b|"
    r"education nationale|\beps\b|pedagogi|\bcap\b|\bbfem\b|rentree des classes|\bceapd\b")


def classer(titre: str, defaut: str) -> list[str]:
    t = sans_accents(titre)
    if MOTS_CONCOURS.search(t):
        return ["concours"]
    if defaut == "universites":
        return ["universites"]
    if defaut == "education":
        if MOTS_UNIV.search(t) and not MOTS_EDUCATION.search(t):
            return ["universites"]
        return ["education"]
    if MOTS_UNIV.search(t):
        return ["universites"]
    if MOTS_EDUCATION.search(t):
        return ["education"]
    return ["autres"]


# ---------------------------------------------------------------- lecture des flux

def lire_rss(donnees: bytes) -> list[dict]:
    racine = ET.fromstring(donnees)
    elements = []
    for it in racine.iter("item"):
        elements.append({
            "titre": it.findtext("title") or "",
            "url": it.findtext("link") or "",
            "date": it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date") or "",
        })
    if not elements:  # Atom
        ns = "{http://www.w3.org/2005/Atom}"
        for it in racine.iter(ns + "entry"):
            lien = it.find(ns + "link")
            elements.append({
                "titre": it.findtext(ns + "title") or "",
                "url": (lien.get("href") if lien is not None else "") or "",
                "date": it.findtext(ns + "published") or it.findtext(ns + "updated") or "",
            })
    return elements


def lire_wp(donnees: bytes) -> list[dict]:
    data = json.loads(donnees.decode("utf-8"))
    if not isinstance(data, list):
        raise ValueError("réponse WordPress inattendue")
    elements = []
    for it in data:
        titre = it.get("title")
        if isinstance(titre, dict):
            titre = titre.get("rendered", "")
        elements.append({"titre": titre or "", "url": it.get("link") or "", "date": it.get("date") or ""})
    return elements


def charger_source(src: dict, aujourdhui: dt.date) -> tuple[dict, list[dict], str | None]:
    try:
        donnees = telecharger(src["url"])
        bruts = lire_rss(donnees) if src["format"] == "rss" else lire_wp(donnees)
    except Exception as e:  # réseau, XML, JSON : la source est ignorée
        return src, [], f"{type(e).__name__}: {e}"
    propres = []
    for b in bruts:
        titre = normaliser_titre(b["titre"])
        url = nettoyer_url(b["url"])
        date = lire_date(b["date"])
        if not titre or not re.match(r"^https?://", url, re.I) or date is None:
            continue
        if len(re.sub(r"[^\w]", "", titre)) < 12 or not re.search(r"[^\W\d_]", titre):
            continue  # titre vide, numérique ou trop court pour être une annonce
        age = (aujourdhui - date).days
        if age > src["jours"] or age < -1:
            continue
        if src.get("filtrer"):
            t = sans_accents(titre)
            if not (MOTS_CONCOURS.search(t) or MOTS_UNIV.search(t) or MOTS_EDUCATION.search(t)):
                continue
        propres.append({
            "id": identifiant(src["id"], url),
            "categories": classer(titre, src["defaut"]),
            "titre": titre,
            "date": date.isoformat(),
            "date_libelle": date_libelle(date),
            "source": src["nom"],
            "url": url,
            "_source_id": src["id"],
            "_max": src["max"],
        })
    propres.sort(key=lambda x: x["date"], reverse=True)
    return src, propres, None


# ---------------------------------------------------------------- assemblage

def charger_json(chemin: str) -> dict | None:
    try:
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def valider(fil: dict) -> list[str]:
    erreurs = []
    for cle in ("maj", "epinglé", "filtres", "items"):
        if cle not in fil:
            erreurs.append(f"clé manquante : {cle}")
    ids = set()
    for it in fil.get("items", []):
        for cle in ("id", "categories", "titre", "date", "date_libelle", "source", "url"):
            if cle not in it:
                erreurs.append(f"{it.get('id', '?')} : champ manquant {cle}")
        if it.get("id") in ids:
            erreurs.append(f"id en double : {it.get('id')}")
        ids.add(it.get("id"))
        for c in it.get("categories", []):
            if c not in CATEGORIES:
                erreurs.append(f"{it.get('id')} : catégorie inconnue {c}")
        if not it.get("categories"):
            erreurs.append(f"{it.get('id')} : aucune catégorie")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", it.get("date", "")):
            erreurs.append(f"{it.get('id')} : date invalide {it.get('date')}")
        if "\ufffd" in json.dumps(it, ensure_ascii=False):
            erreurs.append(f"{it.get('id')} : texte corrompu")
    if fil.get("epinglé") and fil["epinglé"] not in ids:
        erreurs.append("élément épinglé absent des items")
    return erreurs


def verifier_liens(fil: dict) -> list[tuple[str, str]]:
    casses = []

    def statut(url: str) -> str:
        for methode in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(url, method=methode, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=TIMEOUT) as rep:
                    return str(rep.status)
            except urllib.error.HTTPError as e:
                if methode == "GET" or e.code not in (403, 405, 406, 501):
                    return str(e.code)
            except Exception as e:
                if methode == "GET":
                    return type(e).__name__
        return "?"

    urls = []
    for it in fil.get("items", []):
        u = it["url"]
        if not re.match(r"^https?://", u, re.I):
            chemin = os.path.join(RACINE, u)
            ok = os.path.exists(chemin) or os.path.exists(os.path.join(chemin, "index.html"))
            if not ok:
                s = statut(SITE_EN_LIGNE + u.lstrip("./"))
                if s != "200":
                    casses.append((u, f"absent en local, site en ligne : {s}"))
            continue
        urls.append(u)
    with ThreadPoolExecutor(8) as ex:
        for u, s in zip(urls, ex.map(statut, urls)):
            if s != "200":
                casses.append((u, s))
    return casses


def synchroniser_compteurs_college(manuels: list[dict]) -> None:
    """Actualiser les annonces de fiches du collège sans toucher aux autres actualités."""
    for it in manuels:
        niveau = {"site-sixieme": "sixieme", "site-cinquieme": "cinquieme",
                  "site-quatrieme": "quatrieme"}.get(it.get("id"))
        if niveau is None:
            continue
        try:
            with open(os.path.join(RACINE, "college", niveau, "index.html"), encoding="utf-8") as f:
                cartes = re.findall(r'<a class="card" href="[^"]+/"><b>[^<]+</b><small>(\d+) fiches et (\d+) exercices corrigés', f.read())
        except OSError:
            continue
        if cartes:
            total = sum(int(c[0]) for c in cartes)
            it["titre"] = re.sub(r'\b\d+(?= fiches leçons)', str(total), it["titre"], count=1)


def construire(manuel: dict, existant: dict | None, aujourdhui: dt.date) -> tuple[dict | None, dict]:
    with ThreadPoolExecutor(len(SOURCES)) as ex:
        resultats = list(ex.map(lambda s: charger_source(s, aujourdhui), SOURCES))

    rapport = {"sources": [], "ok": 0}
    for src, items, err in resultats:
        rapport["sources"].append({"id": src["id"], "nom": src["nom"], "retenus_flux": len(items),
                                   "erreur": err})
        if err is None:
            rapport["ok"] += 1
    if rapport["ok"] == 0:
        return None, rapport

    manuels = [dict(it) for it in manuel.get("items", [])]
    synchroniser_compteurs_college(manuels)
    epingle = manuel.get("epinglé") or (existant or {}).get("epinglé")

    vus_url = {cle_url(it["url"]) for it in manuels}
    vus_titres = [cle_titre(it["titre"]) for it in manuels]

    autos = []
    for src, items, err in resultats:
        pris = 0
        par_jour: dict[str, int] = {}
        for it in items:
            if pris >= it["_max"]:
                break
            if par_jour.get(it["date"], 0) >= MAX_PAR_JOUR_SOURCE:
                continue
            ku = cle_url(it["url"])
            kt = cle_titre(it["titre"])
            if ku in vus_url or any(titres_proches(kt, t) for t in vus_titres):
                continue
            vus_url.add(ku)
            vus_titres.append(kt)
            par_jour[it["date"]] = par_jour.get(it["date"], 0) + 1
            pris += 1
            autos.append(it)
    autos.sort(key=lambda x: x["date"], reverse=True)
    autos = autos[:MAX_AUTO]

    items = manuels + [{k: v for k, v in it.items() if not k.startswith("_")} for it in autos]
    fil = {
        "maj": aujourdhui.isoformat(),
        "note": ("Fil d'actualité de l'accueil. Annonces manuelles prioritaires (tools/accueil-fil-manuel.json) "
                 "puis flux officiels récupérés automatiquement chaque jour par tools/maj-fil-actualites.py."),
        "epinglé": epingle,
        "filtres": manuel.get("filtres") or (existant or {}).get("filtres") or FILTRES_DEFAUT,
        "items": items,
    }
    if "a_venir" in manuel:
        fil["a_venir"] = manuel["a_venir"]
    elif existant and "a_venir" in existant:
        fil["a_venir"] = existant["a_venir"]
    rapport["manuels"] = len(manuels)
    rapport["autos"] = len(autos)
    return fil, rapport


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sortie", default=FICHIER_FIL, help="fichier à écrire (défaut : accueil-fil.json)")
    ap.add_argument("--manuel", default=FICHIER_MANUEL, help="fichier des annonces manuelles")
    ap.add_argument("--verifier", action="store_true", help="vérifie que chaque lien répond")
    ap.add_argument("--date", help="date du jour AAAA-MM-JJ (tests)")
    args = ap.parse_args()

    aujourdhui = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(dt.timezone.utc).date()
    existant = charger_json(FICHIER_FIL)
    manuel = charger_json(args.manuel)
    if manuel is None:
        log(f"Fichier manuel introuvable : {args.manuel}. Fichier existant conservé.")
        return 1

    fil, rapport = construire(manuel, existant, aujourdhui)
    for s in rapport["sources"]:
        etat = f"ERREUR {s['erreur']}" if s["erreur"] else f"{s['retenus_flux']} élément(s) récents"
        log(f"  {s['id']:7s} {s['nom']}: {etat}")
    if fil is None:
        log("Toutes les sources ont échoué : accueil-fil.json est conservé tel quel.")
        return 0

    erreurs = valider(fil)
    if erreurs:
        for e in erreurs:
            log("  contrôle : " + e)
        log("Résultat invalide : accueil-fil.json est conservé tel quel.")
        return 1

    if args.verifier:
        casses = verifier_liens(fil)
        for u, s in casses:
            log(f"  lien en échec ({s}) : {u}")
        log(f"Liens vérifiés : {len(casses)} en échec.")

    # Comparaison sans la date de mise à jour, pour éviter un commit quotidien inutile.
    def sans_maj(d: dict | None) -> str:
        if not d:
            return ""
        d = dict(d)
        d.pop("maj", None)
        return json.dumps(d, ensure_ascii=False, sort_keys=True)

    if existant is not None and sans_maj(existant) == sans_maj(fil) and args.sortie == FICHIER_FIL:
        log("Aucun changement de contenu : accueil-fil.json inchangé.")
    else:
        tmp = args.sortie + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(fil, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, args.sortie)
        log(f"Écrit : {args.sortie}")

    compte = {c: 0 for c in CATEGORIES}
    for it in fil["items"]:
        for c in it["categories"]:
            compte[c] = compte.get(c, 0) + 1
    log(f"Total : {len(fil['items'])} éléments ({rapport['manuels']} manuels, {rapport['autos']} automatiques). "
        + ", ".join(f"{c}={n}" for c, n in compte.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
