# -*- coding: utf-8 -*-
"""Ressources géologiques du Sénégal, Première S1/S2.
Dossiers originaux fictifs : lire des indicateurs de suivi et raisonner sur les limites."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def evolution_nappe():
    body = '''
<g font-size="14" fill="#203650">
<text x="180" y="20" text-anchor="middle" font-weight="800" font-size="16">Suivi fictif dans une nappe libre</text>
<text x="180" y="39" text-anchor="middle">Même point et même repère</text>
<rect x="7" y="49" width="346" height="154" rx="8" fill="#eff6ff" stroke="#64748b"/>
<text x="20" y="68" font-size="15" font-weight="700">A. Cote de la nappe (m)</text>
<path d="M56 80 V177 H330 M56 129H330 M56 81H330" stroke="#94a3b8" fill="none"/>
<g text-anchor="end"><text x="47" y="86">4</text><text x="47" y="134">2</text><text x="47" y="181">0</text></g>
<path d="M85 81 L199 100 L285 119" stroke="#1d4ed8" stroke-width="3" fill="none"/>
<g fill="#1d4ed8"><circle cx="85" cy="81" r="4.5"/><circle cx="199" cy="100" r="4.5"/><circle cx="285" cy="119" r="4.5"/></g>
<g text-anchor="middle" font-weight="700"><text x="85" y="103">4,0</text><text x="199" y="92">3,2</text><text x="285" y="111">2,4</text></g>
<g text-anchor="middle"><text x="85" y="194">Oct.</text><text x="199" y="194">Fév.</text><text x="285" y="194">Mai</text></g>
<rect x="7" y="211" width="346" height="154" rx="8" fill="#fff7ed" stroke="#64748b"/>
<text x="20" y="230" font-weight="700" font-size="15">B. Chlorures (mg/L)</text>
<path d="M56 242 V339 H330 M56 291H330 M56 243H330" stroke="#94a3b8" fill="none"/>
<g text-anchor="end"><text x="47" y="248">300</text><text x="47" y="296">150</text><text x="47" y="343">0</text></g>
<path d="M85 300.6 L199 281.4 L285 243" stroke="#9a3412" stroke-width="3" fill="none"/>
<g fill="#9a3412"><rect x="81" y="296.6" width="8" height="8"/><rect x="195" y="277.4" width="8" height="8"/><rect x="281" y="239" width="8" height="8"/></g>
<g text-anchor="middle" font-weight="700"><text x="85" y="292">120</text><text x="199" y="273">180</text><text x="285" y="263">300</text></g>
<g text-anchor="middle"><text x="85" y="356">Oct.</text><text x="199" y="356">Fév.</text><text x="285" y="356">Mai</text></g>
<text x="180" y="387" text-anchor="middle" font-size="13">Données inventées, pas des relevés officiels.</text>
</g>'''
    return fig(svg("Suivi fictif : cote de la nappe 4,0, 3,2, 2,4 m et chlorures 120, 180, 300 mg/L",body,400),
        "Les cercles représentent la cote de l’eau, les carrés la concentration en chlorures. Les deux graphiques ont des unités différentes ; leur évolution simultanée ne prouve pas une relation de cause à effet.")

def enrichir(c):
    if c["slug"] != "ressources-geologiques-senegal":
        return
    assert len(c["exercices"]) == 8
    c["retenir"].append("<strong>Quantité et qualité de l’eau :</strong> une baisse de niveau et une hausse de concentration observées ensemble constituent des indices, non la preuve d’une cause unique.")
    c["vocab"].extend([
      "<strong>Cote piézométrique</strong> : altitude du niveau de l’eau mesurée par rapport à un repère de référence commun, exprimée en mètres.",
      "<strong>Chlorures</strong> : ions dissous ; leur concentration peut constituer un indicateur de salinisation, sans résumer toute la qualité de l’eau."
    ])
    c["sections"].extend([
      ("Suivre une nappe : quantité et qualité", p("Dans une nappe libre, la cote du niveau de l’eau, mesurée depuis un repère fixe, peut varier avec les saisons, les apports et les sorties. À altitude de terrain inchangée, une cote plus basse signifie que le niveau de l’eau se trouve plus profondément sous le sol. La concentration en chlorures est un des indicateurs de salinisation ; elle n’indique pas à elle seule l’origine des sels ni l’aptitude de l’eau à un usage donné.") + p("La synthèse hydrogéologique de l’OMVS décrit notamment les nappes alluviales de la vallée et les enjeux de salinité dans le delta du fleuve Sénégal. Le dossier ci-dessous est entièrement fictif : il sert uniquement à apprendre à lire deux indicateurs.") + evolution_nappe() +
       T(["Mesure fictive","Cote (m)","Chlorures (mg/L)"],[["Octobre","4,0","120"],["Février","3,2","180"],["Mai","2,4","300"]])),
      ("Une observation ne suffit pas à attribuer un impact", p("Pour analyser l’effet possible d’une activité sur une ressource géologique, distinguer trois niveaux : <strong>l’observation</strong> (ce qui est mesuré), <strong>l’hypothèse</strong> explicative et <strong>les indices supplémentaires</strong> nécessaires. Une variation peut résulter de plusieurs facteurs : pluies, écoulement, géologie locale ou activités humaines. Un document de référence, plusieurs points comparables et une série de mesures dans le temps réduisent l’incertitude.") +
       T(["Ressource","Enjeu à examiner","Exemple d’indicateur"],[["Eau souterraine","Quantité et qualité","Cote, concentrations"],["Calcaire","Usages, sols et paysage","Surface de terrain modifiée"],["Phosphates","Usage agricole et environnement","Qualité de l’eau, état des sols"]]) +
       p("La présence d’une substance utile ne suffit pas à décider de son exploitation. L’utilisation des matériaux peut aussi être raisonnée par la réutilisation, la limitation du gaspillage et la remise en état des milieux. Les effets possibles doivent être examinés et non supposés à partir d’un seul indicateur."))
    ])
    c["exemples"].append(("Lire deux tendances sans confondre leurs unités", "Entre octobre et février, la cote passe de 4,0 à 3,2 m : variation <strong>−0,8 m</strong>. Les chlorures passent de 120 à 180 mg/L : variation <strong>+60 mg/L</strong>. Les deux tendances coexistent dans ce modèle ; il faut d’autres informations pour expliquer chacune."))
    c["methode"].append("Pour lire une série de mesures : identifier la grandeur, l’unité et le repère, calculer une variation, puis distinguer conclusion observable et hypothèse à vérifier.")
    c["pieges"].append("Conclure que toute hausse de chlorures résulte d’une exploitation ou que cet unique indicateur suffit à caractériser la qualité de l’eau.")
    c["exercices"].extend([
      ("Reprendre les deux graphiques fictifs. D’octobre à mai, calculer la variation de la cote de la nappe puis le rapport entre les concentrations finales et initiales en chlorures. Peut-on déduire la cause des variations ?",
       "Cote : 2,4−4,0 = <strong>−1,6 m</strong>, soit une baisse de 1,6 m. Rapport : 300/120 = <strong>2,5</strong> ; la concentration finale vaut 2,5 fois l’initiale. Les tendances sont concomitantes, mais ne permettent pas d’établir leur cause. Les données sont fictives."),
      ("Dans un dossier fictif relatif à un site de matériaux, deux points voisins présentent au même mois 90 mg/L et 210 mg/L de chlorures. Un élève attribue immédiatement l’écart au site. Quel constat peut-on faire et quelles informations permettraient de mieux examiner cette hypothèse ?",
       "L’écart mesuré vaut <strong>120 mg/L</strong>. Mais une comparaison spatiale isolée ne prouve pas l’origine de l’écart. Examiner les mesures historiques, les variations saisonnières, les formations traversées et les relations entre les eaux ; comparer à un point de référence pertinent. D’autres indicateurs sont nécessaires pour caractériser la qualité et les impacts. L'existence géologique, l'usage économique et l'impact environnemental doivent rester distingués.")
    ])
    c["source"]+=' Prolongement documentaire : <a href="https://www.omvs.org/download/59/files-omvs/22291/rapport-omvs_syntheses-hydrogeologiques_final_revu.pdf#page=59">OMVS, synthèse hydrogéologique, relations entre eaux de surface et nappes dans le delta</a>. Graphique, tableaux et exercices originaux, données fictives.'
    assert len(c["exercices"]) == 10
