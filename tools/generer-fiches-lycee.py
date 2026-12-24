#!/usr/bin/env python3
"""Génère les fiches leçons du lycée (fiches/<niveau-serie>/*.html) et tools/fiches-lycee-index.json
(lu par generer-lycee.py pour relier les cartes). Relancer ensuite : python3 tools/generer-lycee.py"""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fiches_lycee.modele import page
from fiches_lycee import p1s1_maths_01, p1s1_maths_02, p1s1_maths_03_05 as m35, p1s1_maths_06_08 as m68, p1s1_maths_09_11 as m911, p1s1_maths_12_13 as m1213

RACINE = Path(__file__).resolve().parent.parent
CHAPS_S1 = [p1s1_maths_01.C, p1s1_maths_02.C, m35.C3, m35.C4, m35.C5, m68.C6, m68.C7, m68.C8, m911.C9, m911.C10, m911.C11, m1213.C12, m1213.C13]
# Première S2 : même liste de chapitres que S1 en attendant la liste S2 validée par Ousmane.
# Copies profondes, avec le niveau et la source réécrits pour la série S2.
CHAPS_S2 = []
for _c in CHAPS_S1:
    _x = copy.deepcopy(_c)
    for _k, _v in list(_x.items()):
        if isinstance(_v, str):
            _x[_k] = _v.replace("Première S1", "Première S2").replace("de Première S1", "de Première S2")
    _x["source"] = _x.get("source", "").replace("Première S2", "Première S2") + " Liste de chapitres provisoire : identique à Première S1, en attente de validation pour la série S2."
    CHAPS_S2.append(_x)
# Physique-chimie de Première : 11 chapitres de physique + 12 de chimie, écrits une fois dans S1
# puis dupliqués pour S2 (même programme, liste provisoire comme en maths).
from fiches_lycee.premiere_physique import PHYSIQUE
from fiches_lycee.premiere_chimie import CHIMIE
PC_S1 = PHYSIQUE + CHIMIE
# Schémas : ce qui se passe, pour les fiches où un dessin aide à comprendre (physique, chimie).
from fiches_lycee import schemas as SCH
_par = {c["slug"]: c for c in PC_S1}
for _slug, _svg, _leg in [
    ("lentilles-minces", SCH.lentille(), "Image d’un objet par une lentille convergente : construction avec les rayons remarquables."),
    ("condensateurs", SCH.condensateur(), "Un générateur charge le condensateur : les plaques portent des charges opposées."),
    ("force-champ-electrostatiques", SCH.champ(), "Champ électrostatique entre une charge positive et une charge négative."),
    ("ondes-progressives-interferences", SCH.ondes(), "Interférences de deux sources en phase : zones de renforcement et d’annulation."),
    ("energie-potentielle-mecanique", SCH.chute(), "Une bille qui tombe : l’énergie potentielle se transforme en énergie cinétique."),
    ("chimie-organique-generalites", SCH.isomeres(), "Deux isomères de formule brute C₄H₁₀."),
    ("benzene", SCH.benzene(), "Le cycle du benzène et la formule de Kékulé."),
    ("classification-quantitative-oxydoreduction", SCH.pile(), "Pile Daniell : réaction spontanée qui produit un courant électrique."),
]:
    SCH.ajouter(_par[_slug], _svg, _leg)
# SVT de Première (liste de chapitres fournie par Ousmane) : fiches S1 et S2, même contenu.
from fiches_lycee.premiere_svt import SVT_ALL
# Importer les nouveaux cours avant de décorer les anciennes fiches supplémentaires.
from fiches_lycee.premiere_svt_parcours import parcours
SCH.ajouter(next(c for c in SVT_ALL if c["slug"] == "cellule-organisation"), SCH.cellule_comparee(), "Comparaison de trois cellules types (schéma original, non à l’échelle).", sec=0)
for _slug, _svg, _leg in [
    ("echanges-cellulaires", SCH.osmose(), "Osmose : l’eau traverse la membrane vers le milieu le plus concentré."),
    ("structure-globe", SCH.couches(), "Couches internes du globe, de la croûte au noyau."),
    ("tectonique-plaques", SCH.plaques(), "Les trois types de limites de plaques : divergence, convergence, coulissage."),
]:
    SCH.ajouter(next(c for c in SVT_ALL if c["slug"] == _slug), _svg, _leg)
from fiches_lycee import schemas_hist as SH
from fiches_lycee.premiere_francais import FR_PREM
from fiches_lycee.premiere_anglais import ANG_L, ANG_S
def _svt(sub):
    return next(c for c in SVT_ALL if sub in c["titre"])
SH.ajouter(_svt("photosynth"), SH.chaine("De la lumière à la matière organique", ["Lumière captée par la chlorophylle", "Photolyse de l’eau : dégagement de dioxygène", "Production d’ATP et de NADPH", "Fixation du CO₂ : matière organique"]), "Les deux phases de la photosynthèse (schéma simplifié).", sec=0)
SH.ajouter(_svt("respiration"), SH.chaine("Dégrader le glucose pour produire de l’énergie", ["Glucose et dioxygène", "Glycolyse dans le cytoplasme", "Krebs et chaîne respiratoire", "CO₂, eau et énergie (ATP)"]), "Les étapes de la respiration cellulaire (schéma simplifié).", sec=0)
SH.ajouter(_svt("mitose"), SH.chaine("Les quatre phases de la mitose", ["Prophase : condensation des chromosomes", "Métaphase : alignement au centre de la cellule", "Anaphase : séparation des chromatides", "Télophase : deux noyaux identiques"]), "Les étapes de la mitose (schéma simplifié).", sec=0)
SH.ajouter(_svt("enzymes"), SH.regles("Trois propriétés d’une enzyme", ["Spécificité : un substrat reconnu par le site actif", "Efficacité : accélère fortement la réaction", "Sensibilité : température et pH"]), "Les propriétés des enzymes (schéma simplifié).", sec=0)
SH.ajouter(_svt("séismes"), SH.chaine("De la contrainte à la secousse", ["Accumulation de contraintes dans la roche", "Rupture brutale le long d’une faille", "Propagation des ondes sismiques", "Secousses ressenties en surface"]), "Le mécanisme d’un séisme (schéma simplifié).", sec=0)
for _c in PC_S1:
    if "Travail et puissance" in _c["titre"]:
        SCH.ajouter(_c, SCH.travail(), "Trois angles repères entre la force F et le déplacement d (schéma simplifié).", sec=0)
    if "Notion de couple" in _c["titre"]:
        SH.ajouter(_c, SH.regles("Vocabulaire de l’oxydoréduction", ["Oxydation : perte d’électrons", "Réduction : gain d’électrons", "Oxydant et réducteur forment un couple"]), "Les mots clés de l’oxydoréduction (schéma simplifié).", sec=0)
    if "Électrolyses" in _c["titre"]:
        SH.ajouter(_c, SH.regles("Ce qui se passe dans une électrolyse", ["Un générateur impose le courant", "Cathode : réduction", "Anode : oxydation"]), "Le principe de l’électrolyse (schéma simplifié).", sec=0)
PC_S2 = []
for _c in PC_S1:
    _x = copy.deepcopy(_c)
    _x["source"] = _x.get("source", "") + " Liste de chapitres provisoire : identique à Première S1, en attente de validation pour la série S2."
    PC_S2.append(_x)
NEW_SVT_S1, SUPP_SVT_S1 = parcours("s1", SVT_ALL)
NEW_SVT_S2, SUPP_SVT_S2 = parcours("s2", SVT_ALL)

# Histoire et géographie de Première : 23 + 23 leçons nationales communes L/S.
# Les deux anciens cours séparés crise/fascismes demeurent des approfondissements.
from fiches_lycee.premiere_hg import HG_L, HG_S, HG_SUP
import copy as _copy
from fiches_lycee.premiere_espagnol import ESP_L, ESP_S
from fiches_lycee.premiere_economie import ECO_L2
from fiches_lycee.premiere_maths_l import MATHS_L
from fiches_lycee.premiere_italien import ITA_L, ITA_S
from fiches_lycee.premiere_allemand import ALL_L, ALL_S
from fiches_lycee.premiere_portugais import POR_L, POR_S
from fiches_lycee.premiere_russe import RUSSE
from fiches_lycee.premiere_philosophie import PHILO_INIT_L
from fiches_lycee.premiere_physique_l2 import PC_L2
from fiches_lycee.premiere_svt_l2 import SVT_L2
from fiches_lycee.premiere_arabe import ARABE_L
from fiches_lycee.premiere_classiques import LATIN_L1, GREC_L1A

LOTS = {
    ("premiere", "s2", "portugais"): ("premiere-s2-portugais", _copy.deepcopy(POR_S)),
    ("premiere", "l1", "portugais"): ("premiere-l1-portugais", _copy.deepcopy(POR_L)),
    ("premiere", "l2", "portugais"): ("premiere-l2-portugais", _copy.deepcopy(POR_L)),
    ("premiere", "l1", "russe"): ("premiere-l1-russe", _copy.deepcopy(RUSSE)),
    ("premiere", "l2", "russe"): ("premiere-l2-russe", _copy.deepcopy(RUSSE)),
    ("premiere", "l1", "philosophie"): ("premiere-l1-philosophie", _copy.deepcopy(PHILO_INIT_L)),
    ("premiere", "l2", "philosophie"): ("premiere-l2-philosophie", _copy.deepcopy(PHILO_INIT_L)),
    ("premiere", "s2", "allemand"): ("premiere-s2-allemand", _copy.deepcopy(ALL_S)),
    ("premiere", "l1", "allemand"): ("premiere-l1-allemand", _copy.deepcopy(ALL_L)),
    ("premiere", "l2", "allemand"): ("premiere-l2-allemand", _copy.deepcopy(ALL_L)),
    ("premiere", "l2", "svt"): ("premiere-l2-svt", _copy.deepcopy(SVT_L2)),
    ("premiere", "l1", "latin"): ("premiere-l1-latin", _copy.deepcopy(LATIN_L1)),
    ("premiere", "l1", "grec"): ("premiere-l1-grec", _copy.deepcopy(GREC_L1A)),
    ("premiere", "l2", "physique"): ("premiere-l2-physique", _copy.deepcopy(PC_L2)),
    ("premiere", "s2", "italien"): ("premiere-s2-italien", _copy.deepcopy(ITA_S)),
    ("premiere", "l1", "italien"): ("premiere-l1-italien", _copy.deepcopy(ITA_L)),
    ("premiere", "l2", "italien"): ("premiere-l2-italien", _copy.deepcopy(ITA_L)),
    ("premiere", "l1", "arabe"): ("premiere-l1-arabe", _copy.deepcopy(ARABE_L)),
    ("premiere", "l2", "arabe"): ("premiere-l2-arabe", _copy.deepcopy(ARABE_L)),
    ("premiere", "l1", "maths"): ("premiere-l1-maths", _copy.deepcopy(MATHS_L)),
    ("premiere", "l2", "maths"): ("premiere-l2-maths", _copy.deepcopy(MATHS_L)),
    ("premiere", "l2", "economie"): ("premiere-l2-economie", _copy.deepcopy(ECO_L2)),
    ("premiere", "l1", "histoire-geographie"): ("premiere-l1-histoire-geographie", _copy.deepcopy(HG_L)),
    ("premiere", "l2", "histoire-geographie"): ("premiere-l2-histoire-geographie", _copy.deepcopy(HG_L)),
    ("premiere", "l1", "espagnol"): ("premiere-l1-espagnol", _copy.deepcopy(ESP_L)),
    ("premiere", "l2", "espagnol"): ("premiere-l2-espagnol", _copy.deepcopy(ESP_L)),
    ("premiere", "s2", "espagnol"): ("premiere-s2-espagnol", _copy.deepcopy(ESP_S)),
    ("premiere", "s1", "francais"): ("premiere-s1-francais", _copy.deepcopy(FR_PREM)),
    ("premiere", "s2", "francais"): ("premiere-s2-francais", _copy.deepcopy(FR_PREM)),
    ("premiere", "l1", "francais"): ("premiere-l1-francais", _copy.deepcopy(FR_PREM)),
    ("premiere", "l2", "francais"): ("premiere-l2-francais", _copy.deepcopy(FR_PREM)),
    ("premiere", "s1", "histoire-geographie"): ("premiere-s1-histoire-geographie", _copy.deepcopy(HG_S)),
    ("premiere", "s2", "histoire-geographie"): ("premiere-s2-histoire-geographie", _copy.deepcopy(HG_S)),
    ("premiere", "s1", "svt"): ("premiere-s1-svt", NEW_SVT_S1),
    ("premiere", "s2", "svt"): ("premiere-s2-svt", NEW_SVT_S2),
    ("premiere", "s1", "maths"): ("premiere-s1", CHAPS_S1),
    ("premiere", "s2", "maths"): ("premiere-s2", CHAPS_S2),
    ("premiere", "s1", "physique"): ("premiere-s1-physique", PC_S1),
    ("premiere", "s2", "physique"): ("premiere-s2-physique", PC_S2),
    ("premiere", "s1", "anglais"): ("premiere-s1-anglais", _copy.deepcopy(ANG_S)),
    ("premiere", "s2", "anglais"): ("premiere-s2-anglais", _copy.deepcopy(ANG_S)),
    ("premiere", "l1", "anglais"): ("premiere-l1-anglais", _copy.deepcopy(ANG_L)),
    ("premiere", "l2", "anglais"): ("premiere-l2-anglais", _copy.deepcopy(ANG_L)),
}

index = {}
for (nk, sk, mk), (dossier, chaps) in LOTS.items():
    d = RACINE / "fiches" / dossier
    d.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chaps):
        c["retour"] = f"../../lycee/{nk}/{sk}/{mk}/"
        prev = ((chaps[i-1]['slug']+'.html'), chaps[i-1]['titre']) if i else None
        nxt = ((chaps[i+1]['slug']+'.html'), chaps[i+1]['titre']) if i+1 < len(chaps) else None
        if nk == "premiere" and mk == "allemand":
            if prev and c["slug"].startswith("allemand-reg-") and prev[0].startswith("allemand-gc-"):
                prev = None
            if nxt and c["slug"].startswith("allemand-gc-") and nxt[0].startswith("allemand-reg-"):
                nxt = None
        if nk == "premiere" and mk == "portugais":
            if prev and c["slug"].startswith("portugais-normale-") and prev[0].startswith("portugais-gc-"):
                prev = None
            if nxt and c["slug"].startswith("portugais-gc-") and nxt[0].startswith("portugais-normale-"):
                nxt = None
        (d / f"{c['slug']}.html").write_text(page(c, prev, nxt), encoding="utf-8")
        index.setdefault(f"{nk}/{sk}/{mk}", {})[c["titre"]] = f"fiches/{dossier}/{c['slug']}.html"
# Les suppléments restent accessibles aux anciennes URL, hors du catalogue officiel.
for sk in ("s1", "s2"):
    d=RACINE / "fiches" / f"premiere-{sk}-histoire-geographie"
    for c in _copy.deepcopy(HG_SUP):
        c["retour"]=f"../../lycee/premiere/{sk}/histoire-geographie/"
        (d/f"{c['slug']}.html").write_text(page(c,None,("hist-p17.html","Leçon 17 : crise et fascisme")),encoding="utf-8")
# Préserver les anciennes URL SVT hors progression officielle et leur accès.
supp_index={}
for sk,complements in (("s1",SUPP_SVT_S1),("s2",SUPP_SVT_S2)):
    d=RACINE/"fiches"/f"premiere-{sk}-svt"
    for c in complements:
        c["retour"]=f"../../lycee/premiere/{sk}/svt/"
        (d/f"{c['slug']}.html").write_text(page(c,None,None),encoding="utf-8")
        supp_index.setdefault(f"premiere/{sk}/svt",{})[c["titre"]]=f"fiches/premiere-{sk}-svt/{c['slug']}.html"
(RACINE/"tools"/"fiches-lycee-supplements.json").write_text(json.dumps(supp_index,ensure_ascii=False,indent=1),encoding="utf-8")
(RACINE / "tools" / "fiches-lycee-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print("fiches générées :", sum(len(v) for v in index.values()))
