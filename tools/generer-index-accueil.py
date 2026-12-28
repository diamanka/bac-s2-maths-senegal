#!/usr/bin/env python3
"""Reconstruit l'index de recherche de la page d'accueil (const INDEX) à partir
de recherche/search-index.json : toutes les pages matières et leurs années.

Les notes déjà rédigées pour les entrées existantes sont conservées.

Usage : py tools/generer-index-accueil.py
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
INDEX_JSON = ROOT / "recherche" / "search-index.json"
ACCUEIL = ROOT / "bac.html"

# (slug de série dans les chemins, code affiché) — ordre des familles du site.
SERIES = [
    ("s1", "S1"), ("s2", "S2"), ("s1a", "S1A"), ("s2a", "S2A"),
    ("l1", "L1"), ("l2", "L2"), ("la", "LA"), ("lar", "L-AR"),
    ("steg", "STEG"), ("stidd", "STIDD"), ("s3", "S3"), ("s4-s5", "S4·S5"),
    ("s4", "S4"), ("s5", "S5"), ("t1-t2", "T1·T2"), ("f6", "F6"),
]
CODE = dict(SERIES)
ORDRE = {slug: i for i, (slug, _) in enumerate(SERIES)}

# Hubs de séries techniques : une entrée « Toutes matières » par série.
HUBS = [
    dict(serie="steg", s="STEG", m="Toutes matières", y0=2021, y1=2026, note="Sujets par matière", u="steg/"),
    dict(serie="stidd", s="STIDD", m="Toutes matières", y0=2023, y1=2026, note="Sujets par matière", u="stidd/"),
    dict(serie="s3", s="S3", m="Toutes matières", y0=2006, y1=2026, note="Sujets par matière", u="s3/"),
    dict(serie="s4-s5", s="S4·S5", m="Toutes matières", y0=2006, y1=2026, note="Sujets par matière", u="s4-s5/"),
    dict(serie="t1-t2", s="T1·T2", m="Toutes matières", y0=2020, y1=2026, note="Sujets par matière", u="t1-t2/"),
    dict(serie="f6", s="F6", m="Toutes matières", y0=2021, y1=2026, note="Sujets par matière", u="f6/"),
]

NOTE_DEFAUT = "Sujets officiels"
MOTIF_INDEX = re.compile(r'(const INDEX=\[).*?(\];)', re.S)
MOTIF_ENTREE = re.compile(
    r'\{s:"([^"]*)",m:"([^"]*)",y0:(\d+),y1:(\d+),note:"([^"]*)",u:"([^"]*)"\}')


def entrees_existantes(html):
    bloc = MOTIF_INDEX.search(html)
    assert bloc, "const INDEX introuvable dans bac.html"
    return {m.group(6): m.group(5) for m in MOTIF_ENTREE.finditer(bloc.group(0))}


def construire():
    donnees = json.loads(INDEX_JSON.read_text(encoding="utf-8"))
    ancres = {}
    for e in donnees:
        m = re.match(r"^annees/(\d{4})/#(.+)$", e.get("u", ""))
        if m:
            ancres.setdefault(m.group(2), set()).add(int(m.group(1)))

    html = ACCUEIL.read_text(encoding="utf-8")
    notes = entrees_existantes(html)
    entrees = []
    for e in donnees:
        titre, u = e.get("t", ""), e.get("u", "")
        if " — Annales " not in titre or "#" in u or not u.endswith("/"):
            continue
        if titre.startswith("Bac "):
            continue  # page de sujet isolée, pas une page matière
        segments = u.strip("/").split("/")
        if segments[0] == "annales-par-serie":
            serie, matiere = segments[1], "/".join(segments[2:])
        else:
            serie, matiere = segments[0], "/".join(segments[1:])
        if serie == "la" and matiere.startswith("l-ar/"):
            serie, matiere = "lar", matiere[len("l-ar/"):]
        assert serie in CODE, (u, titre)
        ancre = f"{serie}-{matiere.replace('/', '-')}"
        annees = set(ancres.get(ancre) or ())
        page = ROOT / u / "index.html"
        if page.is_file():
            annees |= {int(a) for a in re.findall(
                r"<b>((?:19|20)\d\d)</b>", page.read_text(encoding="utf-8", errors="ignore"))}
        assert annees, f"années introuvables pour {u} (ancre {ancre})"
        entrees.append(dict(
            serie=serie, s=CODE[serie], m=titre.split(" — Annales ")[0],
            y0=min(annees), y1=max(annees),
            note=notes.get(u, NOTE_DEFAUT), u=u))
    entrees += [dict(serie=h["serie"], s=h["s"], m=h["m"], y0=h["y0"], y1=h["y1"],
                     note=h["note"], u=h["u"]) for h in HUBS]
    entrees.sort(key=lambda x: (ORDRE[x["serie"]], x["m"].casefold()))
    return html, entrees


def main():
    html = ACCUEIL.read_text(encoding="utf-8")
    if not MOTIF_INDEX.search(html):
        print("bac.html n’a plus d’index de recherche local ; rien à écrire.")
        return
    html, entrees = construire()
    lignes = []
    for i, e in enumerate(entrees):
        fin = "," if i < len(entrees) - 1 else ""
        lignes.append(
            ' {s:%s,m:%s,y0:%d,y1:%d,note:%s,u:%s}%s' % (
                json.dumps(e["s"], ensure_ascii=False), json.dumps(e["m"], ensure_ascii=False),
                e["y0"], e["y1"], json.dumps(e["note"], ensure_ascii=False),
                json.dumps(e["u"], ensure_ascii=False), fin))
    nouveau = "const INDEX=[\n" + "\n".join(lignes) + "\n];"
    html, n = MOTIF_INDEX.subn(lambda _: nouveau, html, count=1)
    assert n == 1
    ACCUEIL.write_text(html, encoding="utf-8", newline="\n")
    print(f"{len(entrees)} entrées écrites dans bac.html")


if __name__ == "__main__":
    sys.exit(main())
