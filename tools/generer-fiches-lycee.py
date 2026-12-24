#!/usr/bin/env python3
"""Génère les fiches leçons du lycée (fiches/<niveau-serie>/*.html) et tools/fiches-lycee-index.json
(lu par generer-lycee.py pour relier les cartes). Relancer ensuite : python3 tools/generer-lycee.py"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fiches_lycee.modele import page
from fiches_lycee import p1s1_maths_01, p1s1_maths_02, p1s1_maths_03_05 as m35, p1s1_maths_06_08 as m68, p1s1_maths_09_11 as m911, p1s1_maths_12_13 as m1213

RACINE = Path(__file__).resolve().parent.parent
LOTS = {("premiere", "s1", "maths"): ("premiere-s1", [p1s1_maths_01.C, p1s1_maths_02.C, m35.C3, m35.C4, m35.C5, m68.C6, m68.C7, m68.C8, m911.C9, m911.C10, m911.C11, m1213.C12, m1213.C13])}

index = {}
for (nk, sk, mk), (dossier, chaps) in LOTS.items():
    d = RACINE / "fiches" / dossier
    d.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chaps):
        c["retour"] = f"../../lycee/{nk}/{sk}/{mk}/"
        prev = ((chaps[i-1]['slug']+'.html'), chaps[i-1]['titre']) if i else None
        nxt = ((chaps[i+1]['slug']+'.html'), chaps[i+1]['titre']) if i+1 < len(chaps) else None
        (d / f"{c['slug']}.html").write_text(page(c, prev, nxt), encoding="utf-8")
        index.setdefault(f"{nk}/{sk}/{mk}", {})[c["titre"]] = f"fiches/{dossier}/{c['slug']}.html"
(RACINE / "tools" / "fiches-lycee-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print("fiches générées :", sum(len(v) for v in index.values()))
