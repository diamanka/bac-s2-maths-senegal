#!/usr/bin/env python3
"""Génère les pages Seconde et Première (séries -> matières -> fiches / exercices).

Même parcours que la terminale : niveau -> séries -> matières -> page matière
(fiches de cours + séries d'exercices). Les listes de matières sont dans NIVEAUX.
À relancer après toute modification de la liste : python3 tools/generer-lycee.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://diamanka.github.io/bac-s2-maths-senegal/"

M = ("maths", "Mathématiques")
PC = ("physique", "Sciences physiques")
SVT = ("svt", "SVT")
FR = ("francais", "Français")
EN = ("anglais", "Anglais")
HG = ("histoire-geographie", "Histoire-Géographie")
PH = ("philosophie", "Philosophie")
ECO = ("economie", "Économie")
LV2 = [("espagnol", "Espagnol"), ("allemand", "Allemand"), ("arabe", "Arabe"),
       ("italien", "Italien"), ("portugais", "Portugais"), ("russe", "Russe")]
LV2_S = [("allemand", "Allemand"), ("espagnol", "Espagnol"), ("portugais", "Portugais")]
ANC = [("latin", "Latin"), ("grec", "Grec")]

# Chapitres par matière (progression annuelle officielle), dans l'ordre du programme.
CHAPITRES = {
    ("premiere", "s1", "maths"): [
        "Polynômes, équations, inéquations et systèmes",
        "Applications",
        "Compléments sur le calcul vectoriel",
        "Angles orientés et trigonométrie",
        "Fonction numérique d’une variable réelle : généralités",
        "Limites et continuité",
        "Suites numériques",
        "Transformations ponctuelles et isométries",
        "Dérivation",
        "Étude de fonctions et primitives",
        "Dénombrement",
        "Géométrie dans l’espace",
        "Statistique",
    ],
}

NIVEAUX = {
    "premiere": {
        "titre": "Première",
        "series": [
            ("s1", "S1", "Sciences exactes", "Mathématiques et sciences physiques en dominante.",
             [M, PC, SVT, FR, EN, HG]),
            ("s2", "S2", "Sciences expérimentales", "SVT, sciences physiques et mathématiques en dominante.",
             [M, PC, SVT, FR, EN, HG] + LV2_S),
            ("l1", "L1", "Lettres et langues", "Français, philosophie et langues en dominante.",
             [FR, PH, EN, HG, M] + LV2 + ANC),
            ("l2", "L2", "Sciences sociales et humaines", "Histoire-géographie, philosophie, français et langues en dominante.",
             [FR, PH, HG, EN, M, PC, SVT, ECO] + LV2),
        ],
    },
    "seconde": {
        "titre": "Seconde",
        "series": [
            ("s", "S", "Série scientifique", "Mathématiques, sciences physiques et SVT.",
             [M, PC, SVT, FR, EN, HG]),
            ("l", "L", "Série littéraire", "Français, philosophie, histoire-géographie et langues.",
             [FR, PH, HG, EN, M, PC, SVT] + LV2),
        ],
    },
}

CSS = """:root{--paper:#f2f8fc;--ink:#16212e;--ink-2:#54627a;--line:#d5e2ec;--accent:#fdef42;--signal:#e31b23;--green:#00853f;--blue:#1b5fc4;--blue-2:#1b3a6b;--blue-tint:#dcebf7;--grid-line:rgba(22,33,46,.055);--radius:7px}
[data-theme="dark"]{--paper:#101822;--ink:#e8f0f7;--ink-2:#9db1c6;--line:#2a3a4d;--blue:#8fb3ff;--blue-2:#a8c6ff;--blue-tint:#182233;--grid-line:rgba(232,240,247,.05);color-scheme:dark}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Spectral",Georgia,serif;font-size:17px;line-height:1.65;color:var(--ink);background:var(--paper);background-image:linear-gradient(var(--grid-line) 1px,transparent 1px),linear-gradient(90deg,var(--grid-line) 1px,transparent 1px);background-size:24px 24px;min-height:100dvh}
a{color:inherit}:focus-visible{outline:2px solid var(--signal);outline-offset:3px}
.wrap{max-width:1120px;margin:0 auto;padding:0 1.1rem}
.crumb{font-size:.92rem;color:var(--ink-2);margin:1.4rem 0 0}.crumb a{color:var(--blue)}
h1{font-size:clamp(1.7rem,5vw,2.8rem);line-height:1.15;margin:.6rem 0 .8rem}h1 em{color:var(--blue)}
h2{font-size:1.25rem;margin:1.8rem 0 .4rem}
.lede{color:var(--ink-2);max-width:46rem;margin-bottom:1.2rem}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem;margin:1.2rem 0 2.5rem}
.card{display:block;text-decoration:none;background:var(--blue-tint);border:1px solid var(--line);border-radius:var(--radius);padding:1.1rem 1.2rem}
.card:hover{border-color:var(--blue)}.card b{display:block;font-size:1.2rem;margin-bottom:.2rem}.card small{color:var(--ink-2);font-size:.92rem}
.card .tag{display:inline-block;font:600 .78rem "IBM Plex Mono",monospace;background:var(--accent);color:#16212e;border-radius:4px;padding:.05rem .45rem;margin-bottom:.4rem}
.soon{border:1px dashed var(--line);border-radius:var(--radius);padding:1rem 1.2rem;margin:.6rem 0;max-width:46rem}
.back{margin:1.6rem 0}
.tabs{display:flex;gap:.5rem;margin:1.2rem 0 .4rem;border-bottom:2px solid var(--line)}
.tabs button{font:600 1rem "Spectral",Georgia,serif;padding:.6rem 1.1rem;border:1px solid var(--line);border-bottom:0;border-radius:var(--radius) var(--radius) 0 0;background:var(--blue-tint);color:var(--ink);cursor:pointer;margin-bottom:-2px}
.tabs button[aria-selected="true"]{background:var(--accent);color:#16212e;border-color:var(--accent)}
.js .panel[hidden]{display:none}
.chapters{margin:.6rem 0 1rem 1.4rem;max-width:46rem}.chapters li{margin:.35rem 0}.chapters small{color:var(--ink-2);font-size:.82rem;margin-left:.4rem}
footer{border-top:1px solid var(--line);padding:1.2rem 0 2rem;color:var(--ink-2);font-size:.9rem;margin-top:2rem}
"""


TABS_JS = """<script>(function(){document.documentElement.className+=" js";var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));function show(n){tabs.forEach(function(b){var on=b.id==="t-"+n;b.setAttribute("aria-selected",on);document.getElementById(b.getAttribute("aria-controls")).hidden=!on});}tabs.forEach(function(b){b.addEventListener("click",function(){var n=b.id.slice(2);show(n);try{history.replaceState(null,"","#"+n)}catch(e){}})});show(location.hash==="#exercices"?"exercices":"fiches");})();</script>"""


def nav(r):
    return (
        '<nav class="lvl" aria-label="Niveaux"><ul>'
        f'<li><a class="l" href="{r}index.html">Accueil</a></li>'
        f'<li class="has"><a class="l" href="{r}college/">Collège</a><div class="sub"><a href="{r}college/bfem/">Troisième – BFEM</a></div></li>'
        f'<li class="has"><a class="l" href="{r}lycee/" aria-current="page">Lycée</a><div class="sub">'
        f'<a href="{r}lycee/seconde/">Seconde</a><a href="{r}lycee/premiere/">Première</a><a href="{r}bac.html">Terminale – BAC</a></div></li>'
        f'<li class="has"><a class="l" href="{r}concours/">Concours</a><div class="sub"><a href="{r}concours/crem/">CREM</a><a href="{r}concours/fastef/">FASTEF</a></div></li>'
        '</ul></nav>'
    )


def page(rel, titre, desc, r, corps):
    url = SITE + rel
    h = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<script>(function(){{var r=document.documentElement;try{{r.dataset.theme=localStorage.getItem("abs-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")}}catch(e){{r.dataset.theme="light"}}}})()</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)} — Annales Bac Sénégal</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="manifest" href="{r}manifest.json"><link rel="icon" type="image/png" href="{r}icon-192.png"><link rel="apple-touch-icon" href="{r}icon-192.png">
<meta name="application-name" content="Annales Bac Sénégal"><meta name="apple-mobile-web-app-title" content="Annales Bac Sénégal">
<meta name="theme-color" content="#f2f8fc" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#101822" media="(prefers-color-scheme: dark)">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}site-nav.css"><script defer src="{r}site-nav.js"></script>
<style>
{CSS}</style></head><body>
{nav(r)}<main class="wrap">{corps}</main><footer><div class="wrap">Annales Bac Sénégal · sujets, corrigés et fiches pour les élèves du Sénégal.</div></footer></body></html>
"""
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(h, encoding="utf-8")


def main():
    for nk, niv in NIVEAUX.items():
        T = niv["titre"]
        # page du niveau : liste des séries
        r = "../../"
        cartes = "".join(
            f'<a class="card" href="{s[0]}/"><span class="tag">{s[1]}</span><b>{escape(s[2])}</b><small>{escape(s[3])}</small></a>'
            for s in niv["series"])
        corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › {T}</p><h1>{T}</h1>'
                 f'<p class="lede">Choisissez votre série.</p><div class="cards">{cartes}</div>'
                 f'<p class="back"><a href="{r}lycee/">← Lycée</a></p>')
        page(f"lycee/{nk}/index.html", T, f"{T} au Sénégal : choisir sa série et ses matières.", r, corps)
        for sk, sl, sname, sdesc, mats in niv["series"]:
            r = "../../../"
            cartes = "".join(
                f'<a class="card" href="{m[0]}/"><b>{escape(m[1])}</b><small>Fiches de cours et séries d’exercices.</small></a>'
                for m in mats)
            corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › <a href="../">{T}</a> › {sl}</p>'
                     f'<h1>{T} {sl}</h1><p class="lede">{escape(sname)}. Choisissez une matière.</p>'
                     f'<div class="cards">{cartes}</div><p class="back"><a href="../">← {T}</a></p>')
            page(f"lycee/{nk}/{sk}/index.html", f"{T} {sl}",
                 f"{T} {sl} au Sénégal : matières, fiches de cours et séries d’exercices.", r, corps)
            for mk, ml in mats:
                r = "../../../../"
                chs = CHAPITRES.get((nk, sk, mk), [])

                def liste(msg, chs=chs):
                    if not chs:
                        return f'<div class="soon"><p><strong>En préparation.</strong> {msg}</p></div>'
                    return '<ol class="chapters">' + "".join(
                        f'<li>Chapitre {i} : {escape(c)} <small>bientôt</small></li>' for i, c in enumerate(chs, 1)) + '</ol>'

                corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › <a href="../../">{T}</a> › '
                         f'<a href="../">{sl}</a> › {escape(ml)}</p>'
                         f'<h1>{escape(ml)} <em>{T} {sl}</em></h1>'
                         '<div class="tabs" role="tablist" aria-label="Contenu de la matière">'
                         '<button type="button" role="tab" id="t-fiches" aria-controls="fiches" aria-selected="true">Fiches</button>'
                         '<button type="button" role="tab" id="t-exercices" aria-controls="exercices" aria-selected="false">Exercices</button></div>'
                         '<section class="panel" id="fiches" role="tabpanel" aria-labelledby="t-fiches"><h2>Fiches de cours</h2>' +
                         liste("Une fiche par chapitre du programme officiel, comme en terminale.") + '</section>' +
                         '<section class="panel" id="exercices" role="tabpanel" aria-labelledby="t-exercices"><h2>Séries d’exercices</h2>' +
                         liste("Des exercices corrigés par chapitre, dans le même ordre que les fiches.") + '</section>' +
                         f'<p class="back"><a href="../">← {T} {sl}</a></p>' + TABS_JS)
                page(f"lycee/{nk}/{sk}/{mk}/index.html", f"{ml} — {T} {sl}",
                     f"{ml} en {T} {sl} au Sénégal : fiches de cours et séries d’exercices (en préparation).", r, corps)
    # page Lycée
    r = "../"
    corps = ('<h1>Lycée</h1><p class="lede">Choisissez votre classe.</p><div class="cards">'
             '<a class="card" href="seconde/"><b>Seconde</b><small>Séries S et L.</small></a>'
             '<a class="card" href="premiere/"><b>Première</b><small>Séries S1, S2, L1 et L2.</small></a>'
             f'<a class="card on" href="{r}bac.html"><b>Terminale – BAC</b><small>Annales, fiches et exercices.</small></a>'
             '</div>')
    page("lycee/index.html", "Lycée", "Lycée au Sénégal : seconde, première et terminale.", r, corps)


if __name__ == "__main__":
    main()
