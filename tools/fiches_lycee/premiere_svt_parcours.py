# -*- coding: utf-8 -*-
"""Parcours nationaux 2015 de Première et sauvegarde des anciennes fiches S."""
from copy import deepcopy
from html import escape
from .premiere_svt_s1 import SVT_S1
from .premiere_svt_s2 import SVT_S2
from .premiere_svt import SVT_ALL
from .premiere_svt_detail import enrichir as approfondir_s2
from .premiere_svt_complements import enrichir_complement
from .premiere_svt_officiel_suite import enrichir as approfondir_suite
from .premiere_svt_geologie_detail import enrichir as approfondir_geologie
from .premiere_svt_precision import enrichir as approfondir_precision
from .premiere_svt_terrain import enrichir as approfondir_terrain
from .premiere_svt_energie import enrichir as approfondir_energie
from .premiere_svt_microscopie import enrichir as approfondir_microscopie
from .premiere_svt_ressources import enrichir as approfondir_ressources
from .premiere_svt_geologie_activites import enrichir as approfondir_geo_act
from .premiere_svt_geologie_dossiers import enrichir as approfondir_geo_dossiers
from .premiere_svt_cytologie_dossiers import enrichir as approfondir_cyto_dossiers
from .premiere_svt_geologie_synthese import enrichir as approfondir_geo_synthese

def parcours(serie, legacy):
    courses=deepcopy(SVT_S1 if serie=="s1" else SVT_S2)
    old={x["slug"]:x for x in legacy}
    index={x["slug"]:x for x in courses}
    # Les exercices historiques pertinents restent disponibles, sans doublons
    # pédagogiques et avec dix exercices au plus par leçon officielle.
    for slug,c in index.items():
        if slug not in old: continue
        if slug=="cellule-organisation":
            # 5 exercices anciens complets + 5 nouveaux (échelle, ultrastructure, etc.).
            c["exercices"]=deepcopy(old[slug]["exercices"])+[c["exercices"][i] for i in [0,2,3,4,6]]
        else:
            for e in old[slug]["exercices"]:
                if e in c["exercices"]: continue
                if slug=="roches-magmatiques" and "correspond au granite" in e[0]:
                    e=(e[0],"La rhyolite : composition chimique globale proche de celle du granite, mais texture généralement plus fine.")
                c["exercices"].append(e)
        if not 5<=len(c["exercices"])<=10: raise ValueError(f"{serie} {slug} {len(c['exercices'])}")
    if serie=="s2":
        for c in courses:
            approfondir_s2(c)
            approfondir_suite(c)
            approfondir_geologie(c)
            approfondir_precision(c)
    links_s1={
      "constituants-matiere-vivante":["cellule-organisation"],"enzymes":["respiration"],"support-information-genetique":["synthese-proteines"],
      "respiration-fermentations":["respiration","fermentation"],"structure-globe":["introduction-geologie"],"tectonique-plaques":["introduction-geologie"],
      "volcanisme":["introduction-geologie"],"seismes":["introduction-geologie"],"roches-magmatiques":["introduction-geologie"],"roches-metamorphiques":["introduction-geologie"],
      "deformations-roches":["introduction-geologie"],"chronologie-geologie":["introduction-geologie"]}
    links_s2={"constituants-matiere-vivante":["aliments-humains"],"enzymes":["digestion"],"support-information-genetique":["synthese-proteines","chromosomes"],
              "respiration-fermentations":["respiration","fermentation"],"volcanisme":["structure-globe","tectonique-plaques"],"seismes":["structure-globe","tectonique-plaques"],"deformations-roches":["tectonique-plaques","roches-metamorphiques"]}
    links=links_s1 if serie=="s1" else links_s2
    supp=[]
    for slug,o in old.items():
        if slug in index: continue
        c=deepcopy(o)
        c["sous"]=f"Première {serie.upper()} · Complément historique du site (hors décompte officiel)"
        c["source"]='Ancienne fiche conservée comme approfondissement ; elle ne constitue pas une leçon distincte du <a href="https://svtdakar.e-monsite.com/medias/files/programme-svt-2e-cycle-2016-2017.pdf">programme officiel de SVT (2015)</a>.'
        c["exo_anchor"]=True
        c["repere_title"]="Repères essentiels";c["repere_columns"]=["Notion","À connaître"]
        # Une correction scientifique ciblée du cours hérité quand le contenu est conservé.
        if slug=="roches-magmatiques":
            c["sections"].append(("Précision pétrographique","<p>Le granite et la rhyolite ont des compositions globales proches ; le basalte et le gabbro forment un autre couple. Granite et basalte ne présentent pas la même composition de base.</p>"))
        valid=[x for x in links.get(slug,[]) if x in index]
        if valid:
            c["sections"].append(("Lien avec les leçons officielles",'<ul>'+''.join(f'<li><a href="{escape(x)}.html">{escape(index[x]["titre"])}</a></li>' for x in valid)+'</ul>'))
            for x in valid:
                index[x].setdefault("_complements",[]).append((slug,c["titre"]))
        enrichir_complement(c)
        approfondir_precision(c)
        supp.append(c)
    for c in courses:
        approfondir_terrain(c,serie)
        approfondir_energie(c)
        approfondir_microscopie(c)
        approfondir_ressources(c)
        if serie=="s2":
            approfondir_geo_act(c)
            approfondir_geo_dossiers(c)
            approfondir_cyto_dossiers(c)
        approfondir_geo_synthese(c,serie)
        if c.get("_complements"):
            c["sections"].append(("Approfondissements conservés",'<ul>'+''.join(f'<li><a href="{escape(slug)}.html">{escape(title)}</a></li>' for slug,title in c.pop("_complements"))+'</ul>'))
    return courses,supp
