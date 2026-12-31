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
PH_INIT = ("philosophie", "Philosophie · initiation facultative")
ECO = ("economie", "Économie")
LV2 = [("espagnol", "Espagnol"), ("allemand", "Allemand"), ("arabe", "Arabe"),
       ("italien", "Italien"), ("portugais", "Portugais"), ("russe", "Russe")]
LV2_S = [("allemand", "Allemand"), ("espagnol", "Espagnol"), ("italien", "Italien"), ("portugais", "Portugais"), ("russe", "Russe")]
ANC = [("latin", "Latin"), ("grec", "Grec")]

# Chapitres par matière (progression annuelle officielle), dans l'ordre du programme.
_PREM_MATHS = [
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
]
CHAPITRES = {
    ("premiere", "s1", "maths"): _PREM_MATHS,
    ("premiere", "s2", "maths"): _PREM_MATHS,  # provisoire : liste S1 en attendant la liste S2 validée
}

def _pc(phys, chim):
    return [f"Physique · {x}" for x in phys] + [f"Chimie · {x}" for x in chim]


_PREM_S_PHYS = ["Travail et puissance", "Énergie cinétique", "Énergie potentielle. Énergie mécanique",
                "Calorimétrie", "Force et champ électrostatiques",
                "Travail de la force électrostatique. Énergie potentielle électrostatique",
                "Énergie électrique mise en jeu dans un circuit électrique",
                "Condensateurs : capacité, énergie emmagasinée",
                "Amplificateur opérationnel : montages dérivateur et intégrateur ; applications",
                "Propagation des signaux, ondes progressives, interférences mécaniques",
                "Étude expérimentale des lentilles minces"]
_PREM_S_CHIM = ["Généralités sur la chimie organique", "Les alcanes",
                "Les chaînes carbonées insaturées : alcènes et alcynes", "Le benzène", "Les composés oxygénés",
                "Notion de couple oxydant – réducteur",
                "Classification qualitative des couples oxydant-réducteur ion métallique/métal",
                "Classification quantitative des couples oxydant-réducteur",
                "Généralisation de l’oxydoréduction en solution aqueuse", "Électrolyses, bilan quantitatif",
                "Oxydoréduction par voie sèche", "Thèmes : phosphates, engrais, matières plastiques"]
CHAPITRES[("premiere", "s1", "physique")] = _pc(_PREM_S_PHYS, _PREM_S_CHIM)
CHAPITRES[("premiere", "s2", "physique")] = _pc(_PREM_S_PHYS, _PREM_S_CHIM)
CHAPITRES[("premiere", "l2", "physique")] = _pc(
    ["Étude expérimentale du mouvement de chute libre", "Travail et puissance", "Énergie cinétique",
     "Énergie mécanique", "Étude expérimentale des lentilles minces"],
    ["Généralités en chimie organique", "Les alcanes",
     "Les chaînes carbonées insaturées : les alcènes et les alcynes", "Les composés organiques oxygénés",
     "Réaction d’oxydoréduction ion métallique/métal", "Piles électrochimiques : exemple de la pile Daniell"])
# SVT de Première : titres des fiches (liste fournie par Ousmane), même liste en S1 et S2.
_PREM_SVT = ['Biologie · Organisation structurale et ultrastructurale de la cellule', 'Biologie · Les échanges cellulaires', 'Biologie · Les constituants chimiques de la matière vivante', 'Biologie · Les enzymes et la catalyse enzymatique', 'Biologie · La division cellulaire : la mitose', 'Biologie · Le support de l’information génétique', 'Biologie · L’expression de l’information génétique : la synthèse des protéines', 'Biologie · Les besoins nutritifs et la digestion des aliments', 'Biologie · La respiration et les fermentations', 'Biologie · La photosynthèse', 'Géologie · Structure et composition du globe terrestre', 'Géologie · La tectonique des plaques', 'Géologie · Le volcanisme', 'Géologie · Les séismes', 'Géologie · Les roches magmatiques', 'Géologie · Les roches métamorphiques', 'Géologie · Les déformations des roches', 'Géologie · La chronologie en géologie']
CHAPITRES[("premiere", "s1", "svt")] = _PREM_SVT
CHAPITRES[("premiere", "s2", "svt")] = _PREM_SVT
# Géographie de Première (23 leçons, programme officiel). Histoire ajoutée ensuite.
_PREM_GEO = ['Histoire · Les transformations scientifiques et industrielles', 'Histoire · Causes et doctrines de l’impérialisme', 'Histoire · La conférence de Berlin et le partage de l’Afrique', 'Histoire · Conquêtes et résistances en Afrique occidentale et centrale', 'Histoire · La Première Guerre mondiale et ses conséquences', 'Histoire · La crise économique de 1929', 'Histoire · La montée des fascismes en Europe', 'Histoire · La Seconde Guerre mondiale', 'Histoire · Le syndicalisme et le socialisme', 'Histoire · L’impérialisme en Asie', 'Histoire · L’impérialisme en Amérique et dans les Caraïbes : fondements, méthodes, manifestations', 'Histoire · La révolution russe', 'Histoire · La Chine de 1911 à 1945', 'Histoire · Le Sénégal dans la Première Guerre mondiale', 'Géographie · Un monde inégal : riches et pauvres', 'Géographie · Peuples, langues et religions', 'Géographie · Croissance démographique et politiques de population', 'Géographie · Les migrations dans le monde', 'Géographie · Structures de la population mondiale', 'Géographie · Pyramides des âges et diagrammes triangulaires', 'Géographie · Répartition de la population mondiale', 'Géographie · Densités de population : calcul et carte', 'Géographie · L’agriculture traditionnelle', 'Géographie · Les cultures commerciales', 'Géographie · Les mutations récentes des campagnes', 'Géographie · L’agriculture intensive en Europe', 'Géographie · Les pays neufs : nouvelles terres agricoles', 'Géographie · La pêche : formes traditionnelle et moderne', 'Géographie · La ville : définition et fonctions', 'Géographie · Diversité des processus d’urbanisation', 'Géographie · L’industrie urbaine et ses mutations', 'Géographie · Commerce et services urbains', 'Géographie · Dynamique urbaine et problèmes des villes', 'Géographie · Transports et télécommunications', 'Géographie · Techniques d’échanges : troc, monnaie et bourse', 'Géographie · Commerce mondial et échange inégal', 'Géographie · Les blocs régionaux : CEDEAO, UE, ALENA']
CHAPITRES[("premiere", "s1", "histoire-geographie")] = _PREM_GEO
CHAPITRES[("premiere", "s2", "histoire-geographie")] = _PREM_GEO
CHAPITRES[("seconde", "s", "physique")] = _pc(
    ["Phénomènes d’électrisation", "Généralités sur le courant électrique", "Intensité du courant électrique",
     "Tension électrique", "Dipôles passifs", "Dipôles actifs",
     "Amplificateur opérationnel : amplification d’une tension", "Généralités sur le mouvement",
     "Généralités sur les forces", "Le poids – La masse – Relation entre poids et masse",
     "Équilibre d’un solide soumis à des forces non parallèles", "Équilibre d’un solide mobile autour d’un axe",
     "Propagation rectiligne de la lumière", "Réflexion de la lumière", "Réfraction – dispersion de la lumière"],
    ["Mélanges et corps purs", "Éléments, atomes, classification périodique des éléments", "Liaisons chimiques",
     "Mole, grandeurs molaires", "Réactions chimiques. Équation-bilan", "Généralités sur les solutions aqueuses",
     "Solution aqueuse acide", "Solution aqueuse basique", "Notion de pH – Indicateurs colorés",
     "Caractérisation de quelques ions"])
CHAPITRES[("seconde", "l", "physique")] = _pc(
    ["L’électricité dans notre environnement", "Le circuit électrique", "Notion d’intensité et de tension",
     "Mouvements – Vitesse", "Interaction entre objets : la force", "Poids, masse d’un corps, relation poids-masse"],
    ["Mélanges et corps purs", "Structure de la matière – Quantité de matière", "Transformations de la matière",
     "Solutions acides, basiques et neutres"])

# Français de Première : parcours pédagogique d’après la CNF (voir page programme).
_PREM_FR = [
    "Français · Le romantisme : poésie, roman et drame",
    "Français · Le réalisme et le naturalisme : roman français",
    "Français · Le parnasse",
    "Français · Le symbolisme",
    "Français · Roman africain : mœurs, traditions et débuts (repères 1920-1945)",
    "Français · Roman africain : contestation et décolonisation (repères 1945-1960)",
    "Français · Roman africain : désenchantement et tendances récentes (depuis 1960)",
    "Français · Méthodes : résumé, discussion, commentaire, dissertation et oral",
    "Français · Théâtre romantique et négro-africain",
    "Français · Poésie de la Négritude et autres voix africaines",
]

for _s in ("s1", "s2", "l1", "l2"):
    CHAPITRES[("premiere", _s, "francais")] = _PREM_FR

# Anglais de Première : référentiel CNA 2017, parcours pédagogique distinct selon la série.
_PREM_EN_S = [
    "Anglais · Work, trades and careers",
    "Anglais · Economy and consumption",
    "Anglais · Health, welfare and environment",
    "Anglais · Science and technology",
    "Anglais · Information and communication",
    "Anglais · Grammar workshop: nouns and descriptions",
    "Anglais · Grammar workshop: tenses, modals and conditionals",
    "Anglais · Grammar workshop: questions, linking and reporting",
    "Anglais · Skills workshop: reading, writing, listening and speaking"
]
_PREM_EN_L = [
    "Anglais · Work, trades and careers",
    "Anglais · Free time and entertainment",
    "Anglais · Economy and consumption",
    "Anglais · Health, welfare and environment",
    "Anglais · Events and changes",
    "Anglais · Cultural heritage",
    "Anglais · Information and communication",
    "Anglais · Education and learning",
    "Anglais · Grammar workshop: nouns and descriptions",
    "Anglais · Grammar workshop: tenses, modals and conditionals",
    "Anglais · Grammar workshop: questions, linking and reporting",
    "Anglais · Skills workshop: reading, writing, listening and speaking"
]
for _s in ('s1', 's2'):
    CHAPITRES[('premiere', _s, 'anglais')] = _PREM_EN_S
for _s in ('l1', 'l2'):
    CHAPITRES[('premiere', _s, 'anglais')] = _PREM_EN_L


NIVEAUX = {
    "premiere": {
        "titre": "Première",
        "series": [
            ("s1", "S1", "Sciences exactes", "Mathématiques et sciences physiques en dominante.",
             [M, PC, SVT, FR, EN, HG]),
            ("s2", "S2", "Sciences expérimentales", "SVT, sciences physiques et mathématiques en dominante.",
             [M, PC, SVT, FR, EN, HG] + LV2_S),
            ("l1", "L1", "Lettres et langues", "Français et langues en dominante ; initiation philosophique facultative.",
             [FR, PH_INIT, EN, HG, M] + LV2 + ANC),
            ("l2", "L2", "Sciences sociales et humaines", "Histoire-géographie, français et langues en dominante ; initiation philosophique facultative.",
             [FR, PH_INIT, HG, EN, M, PC, SVT, ECO] + LV2),
        ],
    },
    "seconde": {
        "titre": "Seconde",
        "series": [
            ("s", "S", "Série scientifique", "Mathématiques, sciences physiques et SVT.",
             [M, PC, SVT, FR, EN, HG] + LV2_S),
            ("l", "L", "Série littéraire", "Français, philosophie, histoire-géographie et langues.",
             [FR, PH, HG, EN, M, PC, SVT] + LV2),
        ],
    },
}

CSS = """:root{--bg:#f5f7fb;--card:#fff;--ink:#16213a;--mut:#5b6785;--pri:#1b3a6b;--acc:#e8c800;--line:#dbe1ee}
:root[data-theme="dark"]{--bg:#0f1626;--card:#18223a;--ink:#e8edf8;--mut:#9aa8c7;--pri:#8fb3ff;--acc:#ffb84d;--line:#2b3858}
*{box-sizing:border-box}body{margin:0;font-family:"Spectral",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.5;min-height:100dvh}
a{color:inherit}:focus-visible{outline:2px solid #e31b23;outline-offset:3px}
header{background:rgba(220,235,247,.94);color:var(--ink);padding:18px 16px;border-bottom:1px solid var(--line);position:relative}
header::after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#00853f 0 33.33%,#fdef42 33.33% 66.66%,#e31b23 66.66% 100%)}
:root[data-theme="dark"] header{background:rgba(24,34,51,.94)}
header h1{margin:0;font-size:1.3rem}header p{margin:4px 0 0;opacity:.9;font-size:.92rem}
main{max-width:760px;margin:0 auto;padding:16px}
.crumb{font-size:.9rem;color:var(--mut);margin:0 0 10px}.crumb a{color:#1b5fc4}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.ch{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;color:inherit;text-decoration:none;border-top:4px solid #1b5fc4}
a.ch:hover,a.ch:focus-visible{border-color:var(--acc);outline:none}
.ch b{display:block;font-size:1.05rem}.ch small{color:var(--mut)}
.ch.on{border-top-color:#fdef42}
.tag{display:inline-block;font:600 .78rem "IBM Plex Mono",monospace;background:#fdef42;color:#16213a;border-radius:4px;padding:.05rem .45rem;margin-bottom:.4rem}
.back{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:12px;background:#1b5fc4;color:#fff;font-weight:700;text-decoration:none;box-shadow:0 2px 6px rgba(20,30,60,.18);font-size:.95rem;margin:12px 0}.back:hover{filter:brightness(1.08)}
.tabs{display:flex;gap:8px;margin:6px 0 14px}
.tabs button{flex:1;min-height:44px;padding:12px 8px;border:2px solid #8a5a00;border-radius:12px;background:var(--card);color:var(--ink);font:600 .95rem "Spectral",system-ui,sans-serif;text-align:center;cursor:pointer}
.tabs button.t-ex{border-color:#7652a2;color:#593382}
.tabs button[aria-selected="true"]{background:#8a5a00;color:#fff}
.tabs button.t-ex[aria-selected="true"]{background:#654093;border-color:#654093;color:#fff}
:root[data-theme="dark"] .tabs button.t-ex:not([aria-selected="true"]){color:#e2c9ff;border-color:#b499d4}
.js .panel[hidden]{display:none}
.panel h2{font-size:1.15rem;margin:.2rem 0 .8rem}
.cards-fiches{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;list-style:none;padding:0;margin:0}
.serie{display:block;border-radius:18px;padding:18px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;text-decoration:none;box-shadow:0 2px 6px rgba(20,30,60,.15)}
.serie .lt{display:inline-block;font:700 1.5rem "IBM Plex Mono",monospace;background:rgba(255,255,255,.2);border-radius:12px;padding:2px 12px}
.serie b{display:block;font-size:1.15rem;margin-top:8px}.serie small{display:block;opacity:.92;margin-top:4px;line-height:1.35}
.serie .mats{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.serie .mats span{background:rgba(255,255,255,.2);border-radius:999px;padding:3px 10px;font-size:.82rem}
.serie.mat{padding:16px 18px}.serie.mat .lt{font-size:1.9rem;padding:2px 10px}
.serie.hero{margin:0 0 14px;cursor:default}
.serie{position:relative;overflow:hidden}.serie>*{position:relative}
.serie>.deco{position:absolute;right:12px;top:10px;text-align:right;white-space:pre;font:700 1.25rem/1.35 "IBM Plex Mono",monospace;opacity:.26;pointer-events:none;letter-spacing:.02em}
.serie.mat>.deco{font-size:1.05rem}
.serie .go{display:block;margin-top:12px;font-weight:700}
.fiche{display:block;text-decoration:none;border-radius:16px;padding:18px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;box-shadow:0 2px 6px rgba(20,30,60,.15)}
.fiche .ico{font:700 1.6rem "IBM Plex Mono",monospace}.fiche b{display:block;font-size:1.05rem;margin-top:6px}.fiche small{opacity:.9}
.exos{--ex:#593382;--ex-bg:#f3ecfb;--ex-border:#d8c6ec}
:root[data-theme="dark"] .exos{--ex:#e2c9ff;--ex-bg:#2e2140;--ex-border:#715594}
.exos .intro{padding:1rem 1.15rem;border:1px solid var(--ex-border);border-radius:1rem;background:var(--ex-bg);margin-bottom:.85rem}
.exos .intro b{color:var(--ex)}
.exos ul:not(.cards-fiches){display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,235px),1fr));gap:.75rem;list-style:none;padding:0;margin:.85rem 0}
.exos ul:not(.cards-fiches) li{padding:1rem;border:1px solid var(--ex-border);border-top:3px solid var(--ex);border-radius:.85rem;background:var(--card);overflow-wrap:anywhere}
.exos ul:not(.cards-fiches) li b{color:var(--ex)}.exos ul:not(.cards-fiches) li small{display:block;color:var(--mut)}
.intro-box{padding:1rem 1.15rem;border:1px solid var(--bd);border-radius:1rem;background:var(--bg);margin-bottom:.85rem;--bd:#e6d3a3;--bg:#fbf3df;--tx:#8a5a00}
.exos .intro-box{--bd:#d8c6ec;--bg:#f3ecfb;--tx:#593382}
.intro-box .badge{font:700 .73rem/1.3 system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--tx)}
.intro-box h2{margin:.15rem 0;color:var(--tx);font-size:clamp(1.25rem,4vw,1.55rem)}.intro-box p{margin:.35rem 0 0}
.soon{border:1px dashed var(--line);border-radius:14px;padding:1rem 1.2rem;margin:.6rem 0;background:var(--card)}
footer{max-width:760px;margin:8px auto 28px;padding:0 16px;color:var(--mut);font-size:.82rem}
"""

PALETTE = [("#1b5fc4", "#4aa3ff"), ("#1e8449", "#58d68d"), ("#16a085", "#48c9b0"),
           ("#8e44ad", "#c39bd3"), ("#d35400", "#f5b041"), ("#7d3c98", "#d7bde2")]


import json as _json, pathlib as _pl, re as _re
_ip = _pl.Path(__file__).parent / "fiches-lycee-index.json"
PRETES = _json.loads(_ip.read_text(encoding="utf-8")) if _ip.exists() else {}

def _fiche_activites(rel):
    """Nombre de corrigés générés dans une fiche de Première, sans compteur statique."""
    f = ROOT / rel
    if f.is_file():
        n = len(_re.findall(r"<h3>Exercice \d+</h3>", f.read_text(encoding="utf-8")))
        if n:
            return f"{n} exercices corrigés"
    return "Exercices corrigés"

_sp = _ip.with_name("fiches-lycee-supplements.json")
SUPPLEMENTS = _json.loads(_sp.read_text(encoding="utf-8")) if _sp.exists() else {}
# Nouvelles ressources Première : ordre du parcours vérifié dans l’index des fiches.
for _s, _m in (("s1","maths"),("s2","maths"),("s1","svt"),("s2","svt"),("s1","histoire-geographie"),("s2","histoire-geographie"),("l1","histoire-geographie"),("l2","histoire-geographie"),("l1","espagnol"),("l2","espagnol"),("s2","espagnol"),("l2","economie"),("l1","maths"),("l2","maths"),("l2","physique"),("s2","italien"),("l1","italien"),("l2","italien"),("l1","arabe"),("l2","arabe"),("l1","latin"),("l1","grec"),("l2","svt"),("s2","allemand"),("l1","allemand"),("l2","allemand"),("s2","portugais"),("l1","portugais"),("l2","portugais"),("s2","russe"),("l1","russe"),("l2","russe"),("l1","philosophie"),("l2","philosophie")):
    _p=PRETES.get(f"premiere/{_s}/{_m}", {})
    if _p: CHAPITRES[("premiere",_s,_m)] = list(_p)

# Seconde : programmes, introductions et fiches prêtes (generer-fiches-seconde.py).
_is = _ip.with_name("fiches-seconde-index.json")
SECONDE = _json.loads(_is.read_text(encoding="utf-8")) if _is.exists() else {}
for _k, _v in SECONDE.items():
    CHAPITRES[("seconde", *_k.split("/"))] = _v["chapitres"]
    PRETES[f"seconde/{_k}"] = {a: b[0] for a, b in _v["pretes"].items()}

TABS_JS = """<script>(function(){document.documentElement.className+=" js";var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));function show(n){tabs.forEach(function(b){var on=b.id==="t-"+n;b.setAttribute("aria-selected",on);document.getElementById(b.getAttribute("aria-controls")).hidden=!on});}tabs.forEach(function(b){b.addEventListener("click",function(){var n=b.id.slice(2);show(n);try{history.replaceState(null,"","#"+n)}catch(e){}})});show(location.hash==="#exercices"?"exercices":"fiches");})();</script>"""


def nav(r):
    return (
        '<nav class="lvl" aria-label="Niveaux"><ul>'
        f'<li><a class="l" href="{r}index.html">Accueil</a></li>'
        f'<li class="has"><a class="l" href="{r}college/">Collège</a><div class="sub"><a href="{r}college/bfem/">Troisième – BFEM</a></div></li>'
        f'<li class="has"><a class="l" href="{r}lycee/" aria-current="page">Lycée</a><div class="sub">'
        f'<a href="{r}lycee/seconde/">Seconde</a><a href="{r}lycee/premiere/">Première</a><a href="{r}bac.html">Terminale – BAC</a></div></li>'
        f'<li class="has"><a class="l" href="{r}concours/">Concours</a><div class="sub"><a href="{r}concours/crem/">CREM</a><a href="{r}concours/concours-general/">Concours général</a><a href="{r}concours/cfee/">CFEE, entrée en 6e</a><a href="{r}concours/fastef/">FASTEF</a><a href="{r}concours/sante/">Santé</a><a href="{r}concours/douanes/">Douanes</a><a href="{r}concours/police/">Police</a><a href="{r}concours/gendarmerie/">Gendarmerie</a><a href="{r}concours/armee/">Armée</a><a href="{r}concours/ecoles-militaires/">Écoles militaires (6e)</a><a href="{r}concours/ensa/">ENSA Thiès</a><a href="{r}concours/esp/">ESP Dakar</a><a href="{r}concours/cnft/">Eaux et forêts (CNFT)</a><a href="{r}concours/lsed/">Lycée de Diourbel</a><a href="{r}concours/ept/">EPT Thiès</a><a href="{r}concours/esea/">ESEA (ex-ENEA)</a><a href="{r}concours/esmt/">ESMT Dakar</a><a href="{r}concours/ipsl/">IPSL Saint-Louis</a><a href="{r}concours/ena/">ENA</a><a href="{r}concours/greffe/">Greffe et magistrature</a><a href="{r}concours/liens-externes/">Liens externes</a></div></li>'
        '</ul></nav>'
    )


def page(rel, titre, desc, r, h1, sous, corps):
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
{nav(r)}<header><h1>{h1}</h1><p>{sous}</p></header><main>{corps}</main><footer>Annales du Sénégal · CFEE, BFEM, BAC et Concours : sujets, corrigés, fiches et exercices.<div class="foot-credit">Créé par Ousmane Diamanka, Ingénieur en Data Science et Robotique</div></footer></body></html>
"""
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():  # garder les balises de partage déjà posées dans la page
        og = _re.search(r'<meta property="og:type".*?<meta name="twitter:image:alt"[^>]*>\n', p.read_text(encoding="utf-8"), _re.S)
        if og: h = h.replace('<link rel="manifest"', og[0] + '<link rel="manifest"', 1)
    p.write_text(h, encoding="utf-8")


SERIE_STYLE = {"s1": ("📐", "#1b5fc4", "#4aa3ff"), "s2": ("🧬", "#1e8449", "#58d68d"),
               "l1": ("📖", "#d35400", "#f5b041"), "l2": ("🌍", "#7d3c98", "#c39bd3"),
               "s": ("🔬", "#1b5fc4", "#4aa3ff"), "l": ("📖", "#d35400", "#f5b041")}
MATIERE_STYLE = {"maths": ("📐", "#1b5fc4", "#4aa3ff"), "physique": ("⚗️", "#4a3fb5", "#8d7df0"),
                 "svt": ("🧬", "#1e8449", "#58d68d"), "francais": ("🗼", "#3949ab", "#ec407a"),
                 "anglais": ("🎡", "#1b2a49", "#c0392b"), "histoire-geographie": ("🌍", "#b9770e", "#f5b041"),
                 "philosophie": ("💭", "#6c3483", "#bb8fce"), "economie": ("📊", "#455a64", "#78909c"),
                 "latin": ("🏛️", "#7e5109", "#d4ac0d"), "grec": ("🏺", "#1f618d", "#85c1e9"),
                 "espagnol": ("💃", "#c0392b", "#f4b400"), "allemand": ("🥨", "#212121", "#b71c1c"),
                 "arabe": ("🕌", "#0b5345", "#d4ac0d"), "italien": ("🍕", "#2e7d32", "#e53935"),
                 "portugais": ("⛵", "#006d77", "#ffb703"), "russe": ("🪆", "#1f3a93", "#c0392b")}
DECO_MATIERE = {"maths": "∑  π  ∞\n∫ √x dx\nx² + y²", "physique": "F = m·a\nE = mc²\n⚛  λ  Ω",
                "svt": "🧬  🌿\nADN · ARN\n🔬  🧫", "francais": "🗼  « »\nÀ la plume\n📚  ✒️",
                "anglais": "🎡  ☕\nHello!\nA B C", "histoire-geographie": "🗺️  🌍\n1789 · 1960\n⏳  🧭",
                "philosophie": "?  ∴  ⚖\nÊtre · Savoir\n💭", "economie": "📈  %  €\nPIB · F CFA\n📊",
                "latin": "SPQR\nVeni · Vidi\nA · Z", "grec": "α  β  γ\nΩ  Σ  π\nΦ  Δ",
                "espagnol": "¡Hola!\n💃  🐂\nñ  ¿?", "allemand": "Hallo!\n🥨  🏰\nä  ö  ß", "arabe": "مرحبا\n🕌  ☪\nسلام",
                "italien": "Ciao!\n🍕  🏛️\nà  è  ò", "portugais": "Olá!\n⛵  🌊\nã  ç  õ", "russe": "Привет!\n🪆  ❄️\nЖ  Я  Ю"}
DECO_LANG = "Aa  Bb\nHello\n✨"
DECO_SERIE = {"s1": "∑  ∫  π\n⚛  E = mc²\nF = m·a", "s2": "🧬  ⚗️  🔬\nADN · pH\n∫  🌿",
              "l1": "« »  ✒️\nAa · Hola\n📖", "l2": "🌍  ⚖️  💭\n1789\n📈  %",
              "s": "∑  ∫  π\n⚛  🧬\nF = m·a", "l": "« »  ✒️\nAa · Hola\n📖  🌍"}
DESC_MATIERE = {"maths": "Algèbre, analyse, géométrie et probabilités.", "physique": "Mécanique, électricité, optique et chimie.",
                "svt": "Corps humain, génétique, écologie et géologie.", "francais": "Lecture, commentaire, dissertation et grammaire.",
                "anglais": "Compréhension, expression écrite, grammaire et vocabulaire.",
                "histoire-geographie": "Grandes périodes de l’histoire, cartes et territoires.",
                "philosophie": "Notions, dissertations et explications de textes.",
                "economie": "Production, échanges, monnaie et croissance.",
                "latin": "Traduction, grammaire et civilisation romaine.", "grec": "Traduction, grammaire et civilisation grecque.",
                "espagnol": "Compréhension, expression et civilisation hispanique.", "allemand": "Compréhension, expression et civilisation allemande.",
                "arabe": "Lecture, grammaire, expression et littérature arabe.", "italien": "Compréhension, expression et civilisation italienne.",
                "portugais": "Compréhension, expression et civilisation lusophone.", "russe": "Alphabet, grammaire, compréhension et expression."}
LANG_STYLE = ("🗣️", "#0e6655", "#45b39d")


def carte(href, titre, petit, tag=None, on=False):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f'<a class="ch{" on" if on else ""}" href="{href}">{t}<b>{escape(titre)}</b><small>{escape(petit)}</small></a>'


def main():
    for nk, niv in NIVEAUX.items():
        T = niv["titre"]
        r = "../../"
        def serie(i, s):
            noms = [m[1] for m in s[4]]
            chips = "".join(f"<span>{escape(n)}</span>" for n in noms[:6]) + (f"<span>+{len(noms) - 6}</span>" if len(noms) > 6 else "")
            em, c1, c2 = SERIE_STYLE.get(s[0], ("📘", PALETTE[i % 6][0], PALETTE[i % 6][1]))
            return (f'<a class="serie" href="{s[0]}/" style="--c1:{c1};--c2:{c2}">'
                    f'<span class="deco" aria-hidden="true">{DECO_SERIE.get(s[0], "")}</span><span class="lt">{em} {escape(s[1])}</span><b>{escape(s[2])}</b><small>{escape(s[3])}</small>'
                    f'<span class="mats">{chips}</span><span class="go">{len(noms)} matières →</span></a>')
        cartes = "".join(serie(i, s) for i, s in enumerate(niv["series"]))
        corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › {T}</p><div class="grid">{cartes}</div>'
                 f'<a class="back" href="{r}lycee/">← Lycée</a>')
        page(f"lycee/{nk}/index.html", T, f"{T} au Sénégal : choisir sa série et ses matières.", r,
             T, "Choisissez votre série.", corps)
        for sk, sl, sname, sdesc, mats in niv["series"]:
            r = "../../../"
            def matiere(m):
                em, c1, c2 = MATIERE_STYLE.get(m[0], LANG_STYLE)
                n = len(CHAPITRES.get((nk, sk, m[0]), []))
                info = f"{n} chapitres" if n else DESC_MATIERE.get(m[0], "Fiches et exercices corrigés.")
                if nk=="premiere" and sk=="s2" and m[0]=="russe": info=f"LV2 option · {n} fiches de transition" if n else "LV2 option · fiches en préparation"
                return (f'<a class="serie mat" href="{m[0]}/" style="--c1:{c1};--c2:{c2}">'
                        f'<span class="deco" aria-hidden="true">{DECO_MATIERE.get(m[0], DECO_LANG)}</span>'
                        f'<span class="lt">{em}</span><b>{escape(m[1])}</b><small>{info}</small></a>')
            cartes = "".join(matiere(m) for m in mats)
            corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › <a href="../">{T}</a> › {sl}</p>'
                     f'<div class="grid">{cartes}</div><a class="back" href="../">← {T}</a>')
            page(f"lycee/{nk}/{sk}/index.html", f"{T} {sl}",
                 f"{T} {sl} au Sénégal : matières, fiches de cours et séries d’exercices.", r,
                 f"{T} {sl}", f"{sname}. Choisissez une matière.", corps)
            for mk, ml in mats:
                r = "../../../../"
                chs = CHAPITRES.get((nk, sk, mk), [])
                if chs:
                    _sec = SECONDE.get(f"{sk}/{mk}") if nk == "seconde" else None
                    _fr_prem = nk == "premiere" and mk == "francais"
                    _en_prem = nk == "premiere" and mk == "anglais"
                    _hg_l_prem = nk == "premiere" and sk in ("s1","s2","l1","l2") and mk == "histoire-geographie"
                    _esp_prem = nk == "premiere" and sk in ("s2","l1","l2") and mk == "espagnol"
                    _eco_prem = nk == "premiere" and sk == "l2" and mk == "economie"
                    _math_l_prem = nk == "premiere" and sk in ("l1","l2") and mk == "maths"
                    _math_s_prem = nk == "premiere" and sk in ("s1","s2") and mk == "maths"
                    _pc_l_prem = nk == "premiere" and sk == "l2" and mk == "physique"
                    _pc_s_prem = nk == "premiere" and sk in ("s1","s2") and mk == "physique"
                    _ita_prem = nk == "premiere" and sk in ("s2","l1","l2") and mk == "italien"
                    _ar_prem = nk == "premiere" and sk in ("l1","l2") and mk == "arabe"
                    _anc_prem = nk == "premiere" and sk=="l1" and mk in ("latin","grec")
                    _svt_l_prem = nk == "premiere" and sk=="l2" and mk=="svt"
                    _svt_s_prem = nk == "premiere" and sk in ("s1","s2") and mk=="svt"
                    _de_prem = nk=="premiere" and sk in ("s2","l1","l2") and mk=="allemand"
                    _pt_prem = nk=="premiere" and sk in ("s2","l1","l2") and mk=="portugais"
                    _ru_prem = nk=="premiere" and sk in ("s2","l1","l2") and mk=="russe"
                    _ru_s_prem = _ru_prem and sk=="s2"
                    _ph_init = nk=="premiere" and sk in ("l1","l2") and mk=="philosophie"
                    _intro = ('<p>Fiches communes de Première : œuvres, repères, méthodes et exercices. <a href="../../francais-programme.html">Consulter le programme et les sources</a>.</p>' if _fr_prem
                              else '<p>Thèmes adaptés aux séries L ou S, fiches et exercices en anglais. <a href="../../anglais-programme.html">Consulter le programme et les sources</a>.</p>' if _en_prem
                              else '<p>Géographie : les 23 leçons du <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Geographie_Tle.pdf#page=33">programme publié par l’Office du Bac (PDF p.33–34)</a>. Histoire : 23 leçons du <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Histoire_Tle.pdf#page=24">programme d’histoire publié par l’Office du Bac (PDF p.24–25)</a>. Les listes de chapitres suivent les deux référentiels nationaux.</p>' if _hg_l_prem
                              else '<p>Espagnol choisi comme langue vivante : dossiers et ateliers de révision fondés sur <a href="https://ojsspdc.ulpgc.es/ojs/index.php/ElGuiniguada/article/download/280/257/#page=13">l’étude du programme national de 2006</a>. Progression pédagogique non officielle ; PDF national intégral non retrouvé.</p>' if _esp_prem
                              else '<p>Quatre chapitres et trois ateliers méthodologiques, d’après la <a href="https://studylibfr.com/doc/10213400/programme-e-g--1ere-l2">copie consultable du programme sénégalais d’économie générale de Première L2</a>. Exemples et exercices originaux.</p>' if _eco_prem
                              else (('<p>13 fiches de Première S1, selon le <a href="https://www.examens-concours.net/curricula/SEN-Maths-1er-S1-et-S3.pdf">référentiel national de mathématiques Première S1/S3, octobre 2006 (p. 23–38)</a>. Progression pédagogique : statistiques à deux variables, régression, géométrie, fonctions et primitives.</p>' if sk=="s1" else '<p>13 fiches de Première S2, selon le <a href="https://examens-concours.net/curricula/SEN-Maths-1er-S2-et-S4.pdf">référentiel national de mathématiques Première S2/S4, octobre 2006 (p. 39–55)</a>. Progression pédagogique spécifique : méthode de Mayer, produit vectoriel, sections de solides. Primitives conservées uniquement en complément facultatif, hors programme S2.</p>')) if _math_s_prem
                              else '<p>Onze fiches pédagogiques communes L1/L2 d’après le référentiel d’octobre 2006 : <a href="https://www.apams.gouv.sn/node/91">référence APAMS</a> et <a href="https://fr.scribd.com/document/919006876/Math-Series-l">copie web consultée, p.88–94</a>.</p>' if _math_l_prem
                              else '<p>23 leçons communes S1/S2 (11 physique, 12 chimie), d’après le <a href="https://joobpc.yolasite.com/resources/PROGRAMME_DE_SC_PHY/Progr%201%C3%A8re%20S.pdf#page=2">programme national de sciences physiques IGEN, août 2008 (sommaire p. 101–102)</a>. Fiches approfondies et exercices corrigés.</p>' if _pc_s_prem
                              else '<p>Onze leçons de sciences physiques d’après le <a href="https://joobpc.yolasite.com/resources/PROGRAMME_DE_SC_PHY/prog%20%201%C3%A8re%20%20%20L.pdf#page=2">programme IGEN Première L, août 2008 (copie publique)</a>, avec exercices originaux.</p>' if _pc_l_prem
                              else '<p>Italien choisi comme langue vivante : dossiers et ateliers d’après le <a href="https://fr.readkong.com/page/programme-d-italien-8752959">document IGEN commun à la Première et la Terminale (copie publique p.7–10)</a>. Découpage pédagogique, non officiel.</p>' if _ita_prem
                              else '<p>Arabe moderne LV1/LV2 pour les élèves concernés en L’1/L2, distinct de l’arabe classique. <a href="https://senprof2.education.sn/%C3%89l%C3%A8ves/4.Secondaire/2.Premi%C3%A8re/Enseignement%20arabeLV1-LV2/res/ARABE_1er_2019-2020.pdf">Manuel officiel SENPROF Première (2019–2020)</a> et progression PHARES 2025–2026.</p>' if _ar_prem
                              else ('<p>Option Latin L1a/L1b : version, thème, lecture et versification. Repères du <a href="https://www.demarches-administratives.gouv.sn/storage/texte_references/brochure_troisieme_2004.pdf#page=10">CNOS</a> et des <a href="https://www.scribd.com/document/471466163/REAJUSTEMENT-DES-PROGRAMMES-SCOLAIRES-Copie-pdf">réajustements 2020</a>. Dossiers ciblés, programme annuel non retrouvé.</p>' if mk=="latin" else '<p>Option Grec ancien L1a uniquement : explication de textes, version, thème et scansion. Repères du <a href="https://www.demarches-administratives.gouv.sn/storage/texte_references/brochure_troisieme_2004.pdf#page=10">CNOS</a> et des <a href="https://www.scribd.com/document/471466163/REAJUSTEMENT-DES-PROGRAMMES-SCOLAIRES-Copie-pdf">réajustements 2020</a>. Dossiers ciblés, programme annuel non retrouvé.</p>') if _anc_prem
                              else (f'<p><strong>{10 if sk=="s1" else 28} leçons officielles de SVT {sl}</strong>, selon le <a href="https://svtdakar.e-monsite.com/medias/files/programme-svt-2e-cycle-2016-2017.pdf#page={56 if sk=="s1" else 66}">programme national de septembre 2015 (p. {56 if sk=="s1" else "66–67"})</a>. Les anciennes fiches hors progression restent disponibles dans les approfondissements.</p>') if _svt_s_prem
                              else '<p>Neuf leçons de SVT L2 d’après le <a href="https://asprofsvt.com/wp-content/uploads/2021/11/programme-SVT-2e-cycle-2015.pdf#page=47">programme national de septembre 2015 (copie publique, p.47 et 49–55)</a>. Fiches et exercices adaptés aux objectifs de la série.</p>' if _svt_l_prem
                              else '<p>Allemand LV choisi : <strong>deux parcours distincts</strong>, choisissez celui suivi avec votre professeur. Grands commençants (GC), <a href="https://fr.scribd.com/document/849148659/2-Ph-Allemand-Premiere-2025-Iapg">PHARES de Pikine-Guédiawaye 2024–2025</a> ; réguliers, <a href="https://www.cemdjibrildiaw.com/wp-content/uploads/2025/03/phares-allemand-2017-2018.pdf#page=42">PHARES Thiès 2017–2018 (p.42–51)</a>, actualisation nationale non confirmée. Dossiers pédagogiques, pas programme national exhaustif.</p>' if _de_prem
                              else '<p>Portugais LV choisi : deux parcours distincts, d’après la <a href="https://www.scribd.com/document/934609692/Circulaire-Programme-de-PLE-Scan">circulaire IGEF du 21 mars 2025</a> (copie web intégrale consultée). Grands commençants : objectifs 6–10 du niveau intermédiaire ; normale : niveau avancé, thèmes 1–4 (famille, statut des femmes, éducation/jeunesse, loisirs). Suivez le parcours de votre professeur.</p>' if _pt_prem
                              else '<p><strong>Option russe LV2 en Première S2 :</strong> attestée le 19 juin 2025 par la <a href="https://www.scribd.com/document/865114392/Planning-des-compositions-du-second-semestre-2025-lycees#page=3">copie du calendrier des compositions MEN / Inspection d’Académie de Dakar, année 2024–2025, p. 3</a>. Neuf dossiers d’entraînement adaptés aux élèves scientifiques. Le programme national détaillé actuel n’a pas été retrouvé : progression pédagogique non officielle, à suivre si votre établissement propose cette option.</p>' if _ru_s_prem
                              else '<p>Russe LV2 choisi en L’1/L2 : ressources de transition fondées sur des repères historiques et linguistiques. Programme détaillé actuel de Première non retrouvé. <a href="https://www.vie-publique.sn/docs/64dfdb51-9b8e-44c3-9d09-d7ca491634af/JO-4274-du-01-fevrier-1973.pdf#page=68">Décret de 1972 (historique, non confirmé en vigueur)</a>.</p>' if _ru_prem
                              else '<p><strong>Initiation FACULTATIVE à la philosophie</strong>, en préparation de la Terminale ; aucune matière nationale obligatoire de Première ainsi attestée. Voir <a href="https://lesoleil.sn/opinions/tribune-dexpert/lepreuve-de-philosophie-au-dela-des-polemiques-par-bado-ndoye/">l’explication de Bado Ndoye, inspecteur général de philosophie (21 juillet 2026)</a>. Dossiers méthodologiques originaux, non programme officiel.</p>' if _ph_init
                              else '<p>Une fiche par chapitre du programme : l’essentiel du cours, les formules et une méthode.</p>')
                    if _sec: _intro = f'<p>{_sec["intro"]}</p>'
                    fiches = ('<div class="intro-box"><span class="badge">Révision</span><h2>Fiches de révision</h2>'
                              + _intro + '</div><ul class="cards-fiches">') + "".join(
                        (f'<li><a class="fiche" href="{r}{PRETES[f"{nk}/{sk}/{mk}"][c]}" style="--c1:{PALETTE[i % 6][0]};--c2:{PALETTE[i % 6][1]}">'
                         f'<span class="ico">{i - 5 if _de_prem and i >= 6 else i - 4 if _pt_prem and i >= 5 else i + 1}</span><b>{escape(c)}</b><small>Fiche leçon · {T} {sl} · disponible</small></a></li>'
                         if c in PRETES.get(f"{nk}/{sk}/{mk}", {}) else
                         f'<li><span class="fiche" style="--c1:{PALETTE[i % 6][0]};--c2:{PALETTE[i % 6][1]}">'
                         f'<span class="ico">{i - 5 if _de_prem and i >= 6 else i - 4 if _pt_prem and i >= 5 else i + 1}</span><b>{escape(c)}</b><small>Fiche · {T} {sl} · bientôt</small></span></li>')
                        for i, c in enumerate(chs)) + '</ul>'
                    exos = ('<div class="intro-box"><span class="badge">Entraînement</span><h2>Exercices corrigés</h2>'
                            '<p>Dans le même ordre que les fiches : essayez d’abord, puis ouvrez le corrigé.</p></div>'
                            '<ul class="cards-fiches">' + "".join(
                        (f'<li><a class="fiche" href="{r}{PRETES[f"{nk}/{sk}/{mk}"][c]}#entrainement" style="--c1:{PALETTE[i % 6][0]};--c2:{PALETTE[i % 6][1]}">'
                         f'<span class="ico">{i - 5 if _de_prem and i >= 6 else i - 4 if _pt_prem and i >= 5 else i + 1}</span><b>{escape(c)}</b><small>{_sec["pretes"][c][1] if _sec else "Exercices et sujets types corrigés" if (_hg_l_prem or _fr_prem) else _fiche_activites(PRETES[f"{nk}/{sk}/{mk}"][c]) if (_eco_prem or _en_prem or (_math_s_prem and sk=="s2")) else "9 exercices corrigés" if (_de_prem or _pt_prem or _esp_prem or _math_l_prem or _pc_l_prem or _ita_prem or _svt_l_prem or _ar_prem or _ph_init or _anc_prem or (_ru_prem and not _ru_s_prem)) else "7 à 8 exercices corrigés" if _pc_s_prem else ("8 à 10 exercices corrigés" if sk=="s1" else "6 à 8 exercices corrigés") if _math_s_prem else "8 exercices corrigés" if _ru_s_prem else "5 à 10 exercices corrigés" if _svt_s_prem else "5 exercices corrigés"} · {T} {sl}</small></a></li>'
                         if (_sec or _fr_prem or _en_prem or _hg_l_prem or _esp_prem or _eco_prem or _math_l_prem or _math_s_prem or _pc_l_prem or _pc_s_prem or _ita_prem or _ar_prem or _anc_prem or _svt_l_prem or _svt_s_prem or _de_prem or _pt_prem or _ru_prem or _ph_init or (nk == "premiere" and sk in ("s1", "s2") and mk == "svt" and c == "Biologie · Organisation structurale et ultrastructurale de la cellule")) and c in PRETES.get(f"{nk}/{sk}/{mk}", {}) else
                         f'<li><span class="fiche" style="--c1:{PALETTE[i % 6][0]};--c2:{PALETTE[i % 6][1]}">'
                         f'<span class="ico">{i - 5 if _de_prem and i >= 6 else i - 4 if _pt_prem and i >= 5 else i + 1}</span><b>{escape(c)}</b><small>Exercices · {T} {sl} · bientôt</small></span></li>')
                        for i, c in enumerate(chs)) + '</ul>')
                    if _hg_l_prem and sk in ("s1","s2"):
                        sup=f"{r}fiches/premiere-{sk}-histoire-geographie/"
                        fiches+=f'<div class="intro-box"><h3>Pour approfondir la leçon 17</h3><p><a href="{sup}hist-06.html">La crise de 1929</a> · <a href="{sup}hist-07.html">La montée des fascismes en Europe</a></p></div>'
                        exos+=f'<div class="intro-box"><h3>Exercices complémentaires · leçon 17</h3><p><a href="{sup}hist-06.html#entrainement">La crise de 1929</a> · <a href="{sup}hist-07.html#entrainement">La montée des fascismes en Europe</a></p></div>'
                    if _svt_s_prem:
                        supplements=SUPPLEMENTS.get(f"{nk}/{sk}/{mk}",{})
                        if supplements:
                            fiches+='<div class="intro-box"><h3>Approfondissements conservés (hors leçons officielles)</h3><ul>'+''.join(f'<li><a href="{r}{path}">{escape(title)}</a></li>' for title,path in supplements.items())+'</ul></div>'
                            exos+='<div class="intro-box"><h3>Exercices complémentaires (hors leçons officielles)</h3><ul>'+''.join(f'<li><a href="{r}{path}#entrainement">{escape(title)}</a></li>' for title,path in supplements.items())+'</ul></div>'
                    if _de_prem or _pt_prem:
                        cut=6 if _de_prem else 5
                        marker=f'<li><a class="fiche" href="{r}{PRETES[f"{nk}/{sk}/{mk}"][chs[cut]]}'
                        first_track="Parcours GC · Grands commençants (plus 2)" if _de_prem else "Parcours GC · Niveau intermédiaire (objectifs 6–10)"
                        second_track="Parcours régulier (plus 3)" if _de_prem else "Parcours normal · Niveau avancé (thèmes 1–4)"
                        def separate_tracks(markup):
                            markup=markup.replace('<ul class="cards-fiches">',f'<h3>{first_track}</h3><ul class="cards-fiches">',1)
                            if marker not in markup: raise ValueError("Missing language track boundary")
                            return markup.replace(marker,f'</ul><h3>{second_track}</h3><ul class="cards-fiches">'+marker,1)
                        fiches=separate_tracks(fiches)
                        exos=separate_tracks(exos)
                    if _ph_init:
                        exos=exos.replace("Dans le même ordre que les fiches : essayez d’abord, puis ouvrez le corrigé.","Entraînement facultatif au raisonnement : essayez d’abord, puis ouvrez le corrigé.")
                elif nk=="premiere" and sk=="s2" and mk=="russe":
                    fiches=('<div class="soon"><p><strong>Option russe en Première S2 : attestée à Dakar en 2025.</strong> Aucun programme actuel spécifique S2 n’a été retrouvé ; dossiers en préparation. Si votre établissement propose cette langue, '
                            'les <a href="../../l1/russe/">ressources de transition L’1/L2</a> peuvent servir d’entraînement complémentaire, selon votre professeur ; elles ne sont pas un programme S2.</p></div>')
                    exos=('<div class="soon"><p><strong>Entraînement facultatif.</strong> <a href="../../l1/russe/#exercices">Consulter les exercices de transition L’1/L2</a> sans les assimiler à un programme S2.</p></div>')
                else:
                    fiches = ('<div class="soon"><p><strong>En préparation.</strong> '
                              'Une fiche par chapitre du programme officiel, comme en terminale.</p></div>')
                    exos = ('<div class="soon"><p><strong>En préparation.</strong> '
                            'Des exercices corrigés par chapitre, dans le même ordre que les fiches.</p></div>')
                em, c1, c2 = MATIERE_STYLE.get(mk, LANG_STYLE)
                nch = len(chs)
                banniere = (f'<div class="serie mat hero" style="--c1:{c1};--c2:{c2}"><span class="deco" aria-hidden="true">{DECO_MATIERE.get(mk, DECO_LANG)}</span><span class="lt">{em}</span>'
                            f'<b>{escape(ml)}</b><small>{T} · série {sl}'
                            + (f' · {nch} dossiers de transition' if nk=="premiere" and sk=="s2" and mk=="russe" and nch else f' · {nch} chapitres' if nch else '') + '</small></div>')
                corps = (f'<p class="crumb"><a href="{r}lycee/">Lycée</a> › <a href="../../">{T}</a> › '
                         f'<a href="../">{sl}</a> › {escape(ml)}</p>' + banniere +
                         '<div class="tabs" role="tablist" aria-label="Contenu de la matière">'
                         '<button type="button" role="tab" id="t-fiches" aria-controls="fiches" aria-selected="true">📚 Fiches de révision</button>'
                         '<button type="button" class="t-ex" role="tab" id="t-exercices" aria-controls="exercices" aria-selected="false">✏️ Exercices corrigés</button></div>'
                         f'<section class="panel" id="fiches" role="tabpanel" aria-labelledby="t-fiches">{fiches}</section>'
                         f'<section class="panel exos" id="exercices" role="tabpanel" aria-labelledby="t-exercices">{exos}</section>'
                         f'<a class="back" href="../">← {T} {sl}</a>' + TABS_JS)
                page(f"lycee/{nk}/{sk}/{mk}/index.html", f"{ml} — {T} {sl}",
                     (f"{ml} en {T} {sl} au Sénégal : fiches de cours et séries d’exercices." if chs and all(c in PRETES.get(f"{nk}/{sk}/{mk}",{}) for c in chs) else f"{ml} en {T} {sl} au Sénégal : fiches de cours et séries d’exercices (en préparation)."), r,
                     f"{escape(ml)} · {T} {sl}",
                     ("Fiches pédagogiques et exercices corrigés d’après le référentiel national de mathématiques de 2006, propre à la série."
                      if (nk == "premiere" and sk in ("s1","s2") and mk == "maths") else
                      "Fiches de mathématiques et exercices corrigés, programme L documenté." if nk=="premiere" and sk in ("l1","l2") and mk=="maths" else
                      "Fiches d’histoire et de géographie, exercices et sujets types corrigés." if nk=="premiere" and sk in ("s1","s2","l1","l2") and mk=="histoire-geographie" else
                      "Fiches de révision, textes originaux et exercices corrigés ; programme documenté par une source académique." if nk=="premiere" and sk in ("s2","l1","l2") and mk=="espagnol" else
                      "Cours, méthodes et exercices corrigés, d’après une copie consultable du curriculum." if nk=="premiere" and sk=="l2" and mk=="economie" else
                      "Fiches de sciences physiques adaptées à la série L2, selon le programme IGEN consulté." if nk=="premiere" and sk=="l2" and mk=="physique" else
                      "Fiches et entraînement à l’italien LV choisi ; thèmes du référentiel commun Première–Terminale." if nk=="premiere" and sk in ("s2","l1","l2") and mk=="italien" else
                      "Fiches d’arabe moderne LV1/LV2, L’1/L2, distinctes de l’arabe classique." if nk=="premiere" and sk in ("l1","l2") and mk=="arabe" else
                      "Ressources ciblées de l’option Latin L1a/L1b, programme annuel non retrouvé." if nk=="premiere" and sk=="l1" and mk=="latin" else
                      "Ressources ciblées de l’option Grec ancien L1a, programme annuel non retrouvé." if nk=="premiere" and sk=="l1" and mk=="grec" else
                      "Fiches SVT L2 selon le programme de la Commission nationale, septembre 2015." if nk=="premiere" and sk=="l2" and mk=="svt" else
                      "Deux parcours autonomes d’allemand LV : grands commençants ou réguliers." if nk=="premiere" and sk in ("s2","l1","l2") and mk=="allemand" else
                      "Portugais LV choisi : parcours GC ou normal, circulaire IGEF 2025." if nk=="premiere" and sk in ("s2","l1","l2") and mk=="portugais" else
                      "Russe LV2 : ressources de transition non officielles, option L’1/L2." if nk=="premiere" and sk in ("l1","l2") and mk=="russe" else
                      "Option russe LV2 attestée à Dakar en 2025 ; dossiers de transition non officiels." if nk=="premiere" and sk=="s2" and mk=="russe" else
                      "Initiation philosophique facultative pour préparer la Terminale ; non programme officiel de Première." if nk=="premiere" and sk in ("l1","l2") and mk=="philosophie" else
                      ("Fiches de révision et exercices corrigés, parcours non officiel." if nk == "seconde" and mk in ("italien", "russe", "philosophie") else "Fiches de révision et exercices corrigés, selon le programme officiel.")), corps)
    r = "../"
    corps = ('<div class="grid">'
             + carte("seconde/", "Seconde", "Séries S et L.")
             + carte("premiere/", "Première", "Séries S1, S2, L1 et L2.")
             + carte(f"{r}bac.html", "Terminale – BAC", "Annales, fiches et exercices.", on=True)
             + '</div>')
    page("lycee/index.html", "Lycée", "Lycée au Sénégal : seconde, première et terminale.", r,
         "Lycée", "Choisissez votre classe.", corps)


if __name__ == "__main__":
    main()
    import runpy
    print(runpy.run_path(str(ROOT / "tools/injecter-jsonld.py"))["appliquer"](ROOT), "pages : JSON-LD à jour")
