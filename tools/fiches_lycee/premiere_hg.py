# -*- coding: utf-8 -*-
"""Histoire-géographie de Première : progression nationale commune L et S.
Les URL des cours scientifiques précédents sont conservées. Les deux anciennes
fiches sur la crise et les fascismes restent accessibles comme compléments.
"""
from copy import deepcopy
from html import escape
from .modele import fig
from .premiere_hist_l import HIST_L
from .premiere_geo_l import GEO_L
from .premiere_hist_a import H_A
from .premiere_hist_b import H_B
from .premiere_hist_c import H_C

def svg(label, body, h=220):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="{escape(label,quote=True)}" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="9" fill="#ffffff"/>{body}</svg>'

def t(x,y,label,size=13,anchor="middle",color="#203b56",bold=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{escape(label)}</text>'

def chain(label, steps):
    h=28+len(steps)*59
    body=""
    for i,(a,b) in enumerate(steps):
        y=12+i*59
        body+=f'<rect x="20" y="{y}" width="320" height="43" rx="8" fill="#eaf3f7" stroke="#356b91"/>'+t(180,y+17,a,13,bold=True)+t(180,y+34,b,12)
        if i<len(steps)-1:
            body+=f'<path d="M180 {y+43} V{y+55} m-4 -5 l4 5 4 -5" fill="none" stroke="#285477" stroke-width="1.8"/>'
    return fig(svg(label,body,h),"Schéma d’analyse original : les liens présentés dépendent du contexte.")

def timeline(label, events):
    h=40+len(events)*48
    b=f'<path d="M35 28 V{28+(len(events)-1)*48}" fill="none" stroke="#286589" stroke-width="2"/>'
    for i,(year,text) in enumerate(events):
        y=28+48*i
        b+=f'<circle cx="35" cy="{y}" r="5" fill="#286589"/>'+t(48,y+4,year,13,"start",bold=True)+t(48,y+20,text,12,"start")
    return fig(svg(label,b,h),"Frise originale : repères sélectionnés, intervalles non proportionnels.")

def transition():
    b='<path d="M33 25 V168 H338" stroke="#254960" fill="none" stroke-width="1.5"/>'
    for x in (100,188,270):
        b+=f'<path d="M{x} 25 V168" stroke="#b8cbd8" stroke-dasharray="4 4"/>'
    # High natality and mortality initially, mortality decreases first, natality later.
    b+='<polyline points="33,43 100,43 145,46 188,72 225,122 270,147 338,150" stroke="#ad4151" fill="none" stroke-width="3"/><polyline points="33,55 100,62 145,121 188,145 270,151 338,152" stroke="#216f99" fill="none" stroke-width="3"/>'
    for x,n in [(65,"I"),(144,"II"),(228,"III"),(305,"IV")]:
        b+=t(x,188,n,13,bold=True)
    b+=t(33,16,"Taux",12,"start")+t(338,188,"temps",11,"end")+t(180,209,"Rouge : natalité · Bleu : mortalité",12)
    return fig(svg("Transition démographique : la mortalité baisse avant la natalité",b,225),"Modèle schématique sans données ni dates réelles. Au cours de la transition, l’écart entre natalité et mortalité peut se creuser puis diminuer.")

def flows():
    b='<rect x="13" y="52" width="117" height="76" rx="9" fill="#eaf3f7" stroke="#356b91"/><rect x="230" y="52" width="117" height="76" rx="9" fill="#f3e7d6" stroke="#986c3c"/>'
    b+=t(71,75,"Départ",13,bold=True)+t(71,94,"Situation locale",12)+t(71,110,"Choix / contraintes",11)+t(288,75,"Arrivée",13,bold=True)+t(288,94,"Accueil / séjour",12)+t(288,110,"Droits, réseaux",11)
    b+='<path d="M135 82 H224 m-7 -5 7 5 -7 5" stroke="#226f81" stroke-width="2" fill="none"/><path d="M224 107 H135 m7 -5 -7 5 7 5" stroke="#986c3c" stroke-width="2" fill="none"/>'
    b+=t(180,45,"Mobilités de personnes",12)+t(180,150,"Retours, liens familiaux, transferts",12)
    return fig(svg("Flux migratoires et relations entre les territoires",b,169),"Les mobilités ont plusieurs motifs : travail, études, famille, déplacement forcé. Les relations peuvent continuer après l’arrivée.")

def city():
    b='<rect x="18" y="12" width="324" height="180" rx="8" fill="#eef5ef" stroke="#698876"/>'
    for x,y,label,color in [(180,80,"Centre","#d1e4f6"),(68,39,"Pôle secondaire","#f4e3bf"),(280,143,"Zone d’emploi","#e6d9f3")]:
        b+=f'<circle cx="{x}" cy="{y}" r="22" fill="{color}" stroke="#39586e"/>'+t(x,y+35,label,12)
    b+='<path d="M75 48 L165 72 M193 91 L264 132 M78 57 L265 139" stroke="#39586e" stroke-width="2.1" fill="none" stroke-dasharray="4 3"/>'
    b+=t(180,184,"Quartiers d’habitat et réseau de déplacements",11)
    return fig(svg("Ville à plusieurs centres, schéma non géographique",b,205),"Une ville peut être polycentrique : centre ancien, pôles périphériques et réseaux. Il s’agit d’un modèle, non d’une carte de Dakar.")
    
def trade():
    b='<rect x="15" y="43" width="86" height="66" rx="7" fill="#eaf3f7" stroke="#356b91"/><rect x="259" y="43" width="86" height="66" rx="7" fill="#f3e7d6" stroke="#986c3c"/>'
    b+=t(58,70,"Pays A",13,bold=True)+t(58,88,"Exportateur",11)+t(302,70,"Pays B",13,bold=True)+t(302,88,"Acheteur",11)
    b+='<path d="M106 57 H254 m-6 -5 6 5 -6 5" stroke="#226f81" stroke-width="2" fill="none"/><path d="M254 94 H106 m6 -5 -6 5 6 5" stroke="#986c3c" stroke-width="2" fill="none"/>'
    b+=t(180,48,"Matières premières",11)+t(180,86,"Biens transformés",11)
    b+=t(180,135,"Indice de prix export/import : 100 → 80",13,bold=True)+t(180,153,"Le pouvoir d’achat des exportations diminue.",11)
    return fig(svg("Échanges et détérioration fictive des termes de l’échange",b,170),"Exemple fictif, non réductible à l’opposition Nord/Sud : structure et prix des exportations varient selon les pays et les périodes.")

def add(c, visual):
    c["sections"].append(("Lire et interpréter le document",visual))

def task(c,q,a):
    c["exercices"].append(("<b>Document et raisonnement.</b> "+q,"<p>"+a+"</p>"))

HIST=deepcopy(HIST_L); GEO=deepcopy(GEO_L)

# Nouveaux schémas de synthèse : accessibles, courts, sans carte historique inventée.
hs={
 2:chain("Transformations économiques et sociales",[("Innovation et investissement","Transformation de la production"),("Emplois et urbanisation","Croissance de nouveaux quartiers"),("Organisation du travail","Revendications et inégalités")]),
 3:chain("De la revendication au droit négocié",[("Conditions de travail","Observations et revendications"),("Collectifs et syndicats","Solidarités, négociations"),("Réponses des pouvoirs","Conflits, lois, compromis")]),
 5:chain("Facteurs de l’impérialisme",[("Échanges économiques","Matières premières, débouchés"),("Rivalités politiques","Prestige et domination"),("Justifications idéologiques","Discours et représentations")]),
 7:timeline("Conférence de Berlin", [("1884–1885","Conférence et Acte général"),("Après 1885","Poursuite des rivalités et conquêtes"),("Fin XIXe siècle","Extension inégale des dominations")]),
 9:timeline("Repères des résistances africaines", [("1886","Mort de Lat Dior au Sénégal"),("1894","Reddition de Béhanzin"),("1898","Capture de Samory Touré")]),
 13:timeline("Repères de la Première Guerre mondiale",[("1914","Début de la guerre en Europe"),("1915–1917","Extension et mobilisation"),("1918","Armistice"),("1919","Traités et réorganisations")]),
 15:timeline("Révolution russe et création de l’URSS",[("1905","Révolution et réformes limitées"),("1917","Février puis octobre"),("1918","Traité de Brest-Litovsk"),("1922","Création de l’URSS")]),
 16:timeline("Chine 1911–1945",[("1911–1912","Chute de l’empire, République"),("1931","Crise en Mandchourie"),("1937","Guerre sino-japonaise"),("1945","Fin du conflit mondial")]),
 17:chain("Une dynamique possible de crise économique",[("Crise financière","Crédit et confiance diminuent"),("Contraction de la demande","Entreprises en difficulté"),("Chômage et pauvreté","Réponses politiques diverses")]),
 21:chain("Évolutions du Sénégal entre les guerres",[("Production et exportations","Économie arachidière"),("Urbanisation et travail","Développement des villes"),("Vie politique et sociale","Revendications et organisations")]),
 23:chain("Construire un dossier historique",[("Choisir une question","Délimiter l’espace et la période"),("Sélectionner des documents","Auteur, nature, date, critique"),("Comparer et conclure","Citer les sources, nuancer")]),
}
for n,visual in hs.items(): add(HIST[n-1],visual)

gs={
 3:transition(),
 4:flows(),
 9:chain("Agriculture familiale tropicale",[("Sol, climat et savoir-faire","Choisir et associer les cultures"),("Production","Consommation et vente possibles"),("Évolution","Adaptation, équipements, marchés")]),
 10:chain("Filière de culture commerciale",[("Production agricole","Exemple : arachide"),("Collecte et transformation","Transport, tri, valorisation"),("Distribution","Marchés local et international")]),
 14:chain("Une filière de pêche",[("Capture et débarquement","Ressource renouvelable limitée"),("Conservation et transformation","Froid, séchage, fumage"),("Commerce et consommation","Valeur, accès, gestion durable")]),
 15:city(),
 19:chain("Analyser une difficulté urbaine",[("Croissance de la population","Besoins de logements et services"),("Réseaux inégalement répartis","Accès, coûts et déplacements"),("Choix d’aménagement","Évaluer effets et compromis")]),
 20:chain("Une circulation multimodale",[("Production","Acheminement vers une plateforme"),("Port, rail ou route","Transfert et contrôle de flux"),("Destination","Distribution et information")]),
 22:trade(),
 23:chain("Formes d’intégration économique",[("Zone de libre-échange","Réduction des droits internes"),("Union douanière","Tarif extérieur commun"),("Marché commun","Mobilité de facteurs"),("Union plus poussée","Coordination selon les accords")]),
}
for n,visual in gs.items(): add(GEO[n-1],visual)

# Activités supplémentaires : argumentation ou lecture de données, pas de simple répétition.
tasks_h={
 2:("Le chemin de fer peut-il être à la fois conséquence et facteur d’industrialisation ? Appuie-toi sur deux exemples de la fiche.","Oui : il demande acier, charbon et capitaux, donc bénéficie de l’industrie. Il réduit aussi le coût de transport et élargit marchés et possibilités d’approvisionnement, ce qui stimule la production."),
 5:("Un discours vante la mission civilisatrice d’une puissance ; une statistique montre les débouchés de ses entreprises. Distingue nature, objectif et portée des deux documents.","Le premier manifeste une justification idéologique, pas une preuve de bienfaits. Le second renseigne sur les intérêts économiques ; il ne suffit pas à démontrer une causalité unique. Croiser les sources avec les décisions politiques et les réactions locales."),
 7:("Après 1885, certaines conquêtes ont pris des années. Explique pourquoi il est inexact d’affirmer que la conférence décide de toutes les frontières de l’Afrique.","L’Acte général organise notamment commerce, navigation et règles de notification et d’autorité pour les nouvelles possessions côtières. Les frontières et les dominations se construisent ensuite par décisions, accords, résistances et conquêtes."),
 17:("Compare dans un court paragraphe une conséquence économique et une conséquence politique possible de la crise des années 1930. Évite une causalité simpliste.","La contraction de l’activité aggrave le chômage et la précarité. Les gouvernements adoptent des réponses diverses : réformes, protectionnisme ou autoritarisme selon les situations. La crise fragilise certains régimes mais n’explique pas seule la montée du fascisme."),
 21:("Construis une problématique pour un exposé sur le développement des villes au Sénégal entre les deux guerres. Choisis trois catégories de sources.","Dans quelle mesure la croissance urbaine transforme-t-elle les conditions de travail et les relations sociales ? Cartes/plans datés ; recensements ou statistiques ; témoignages, archives locales et presse, chacun analysé dans son contexte."),
}
tasks_g={
 3:("Dans un territoire fictif, natalité 25 ‰, mortalité 8 ‰, entrées 1 800 et sorties 1 300 sur une population moyenne de 100 000. Calcule l’accroissement naturel et total.","Naturel : 25 − 8 = 17 ‰, soit 1 700 personnes. Solde migratoire : +500. Hausse théorique de 2 200 personnes, soit 22 ‰ ou 2,2 %. Hypothèse de données cohérentes sur une même année."),
 4:("Une commune fictive enregistre 420 arrivées et 310 départs. Calcule le solde migratoire et indique ce qu’il ne permet pas de connaître.","420 − 310 = +110 personnes. Le solde ne renseigne ni sur l’origine géographique, ni sur les motifs, ni sur le statut ou la durée des séjours."),
 10:("Une coopérative vend 300 sacs de 50 kg à 220 unités/kg ; le transport coûte 200 000 unités. Calcule la recette brute et la recette après transport seulement.","Masse 15 000 kg ; recette brute 3 300 000 unités ; après transport = 3 100 000. Ce n’est pas le bénéfice, car les autres coûts ne sont pas déduits."),
 19:("Une ville fictive passe de 200 000 à 260 000 habitants en dix ans ; sa capacité de transport augmente de 15 %. Compare les variations et propose un indicateur complémentaire.","Population : +30 %, transport : +15 %. L’écart suggère une pression potentielle, sans prouver seul une insuffisance. Examiner par exemple la capacité par habitant et l’accessibilité des quartiers."),
 22:("L’indice des prix à l’exportation passe de 100 à 90 et celui des prix à l’importation de 100 à 120. Calcule l’indice des termes de l’échange.","90 ÷ 120 × 100 = 75 : baisse de 25 % par rapport à la base 100. À volume d’exportation inchangé, la capacité d’acheter des importations diminue ; tenir compte des quantités et de la composition des échanges."),
}
for n,(q,a) in tasks_h.items(): task(HIST[n-1],q,a)
for n,(q,a) in tasks_g.items(): task(GEO[n-1],q,a)

from .premiere_hg_detail_suite import enrichir as enrichir_detail_suite
enrichir_detail_suite(HIST,GEO)
from .premiere_geo_suite import enrichir as enrichir_geo_suite
enrichir_geo_suite(GEO)
from .premiere_hg_derniers_visuels import enrichir as enrichir_derniers_visuels
enrichir_derniers_visuels(HIST,GEO)
from .premiere_hg_sujets_types import enrichir as enrichir_sujets_types
enrichir_sujets_types(HIST,GEO)
from .premiere_hg_approfondir_types import enrichir as enrichir_hg_types_plus
enrichir_hg_types_plus(HIST,GEO)
from .premiere_hg_cinq_activites import enrichir as enrichir_hg_cinq
enrichir_hg_cinq(HIST,GEO)
from .premiere_geo_ansd import enrichir as enrichir_geo_ansd
enrichir_geo_ansd(GEO)
from .premiere_geo_integration_2026 import enrichir as enrichir_geo_integration
enrichir_geo_integration(GEO)
from .premiere_geo_migration_2026 import enrichir as enrichir_geo_migration
enrichir_geo_migration(GEO)
from .premiere_geo_age_2026 import enrichir as enrichir_geo_age
enrichir_geo_age(GEO)
from .premiere_geo_filieres_2026 import enrichir as enrichir_geo_filieres
enrichir_geo_filieres(GEO)
from .premiere_geo_villes_2026 import enrichir as enrichir_geo_villes
enrichir_geo_villes(GEO)
from .premiere_geo_activites_2026 import enrichir as enrichir_geo_activites
enrichir_geo_activites(GEO)
from .premiere_geo_echanges_2026 import enrichir as enrichir_geo_echanges
enrichir_geo_echanges(GEO)

from .premiere_geo_transports_2026 import enrichir as enrichir_geo_transports
enrichir_geo_transports(GEO)

from .premiere_hist_berlin_2026 import enrichir as enrichir_hist_berlin
enrichir_hist_berlin(HIST)

from .premiere_hist_economie_2026 import enrichir as enrichir_hist_economie
enrichir_hist_economie(HIST)

from .premiere_hist_caraibes_2026 import enrichir as enrichir_hist_caraibes
enrichir_hist_caraibes(HIST)

from .premiere_geo_repartition_monde_2026 import enrichir as enrichir_geo_repartition_monde
enrichir_geo_repartition_monde(GEO)

from .premiere_geo_riz_2026 import enrichir as enrichir_geo_riz
enrichir_geo_riz(GEO)

from .premiere_hist_sdn_2026 import enrichir as enrichir_hist_sdn
enrichir_hist_sdn(HIST)

from .premiere_geo_agriculture_usa_2026 import enrichir as enrichir_geo_agriculture_usa
enrichir_geo_agriculture_usa(GEO)

HG_L=deepcopy(HIST+GEO)
HG_S=deepcopy(HIST+GEO)
legacy={1:"hist-01",3:"hist-09",5:"hist-02",7:"hist-03",9:"hist-04",11:"hist-10",12:"hist-11",13:"hist-05",15:"hist-12",16:"hist-13",19:"hist-08",20:"hist-14"}
for n,slug in legacy.items(): HG_S[n-1]["slug"]=slug
HG_S[16]["sections"].append(("Approfondissements : les anciennes fiches restent disponibles",'<ul><li><a href="hist-06.html">La crise de 1929</a></li><li><a href="hist-07.html">La montée des fascismes en Europe</a></li></ul>'))

# Les suppléments ne sont pas des leçons supplémentaires du programme officiel.
from .premiere_hg_complements import enrichir as enrichir_hg_complement
HG_SUP=[]
for old in H_A+H_B+H_C:
    if old["slug"] not in ("hist-06","hist-07"): continue
    c=deepcopy(old)
    c["sous"]="Première · Histoire · Approfondissement de la leçon 17"
    c["source"]=HIST[16]["source"]
    c["exo_anchor"]=True; c["plain_text"]=True
    c["extra_css"]=HIST[16]["extra_css"]
    c["repere_title"]="Repères historiques"; c["repere_columns"]=["Notion","À retenir"]
    c["sections"].append(("Retour au programme",'<p><a href="hist-p17.html">Leçon 17 : la montée du fascisme et la crise économique des années 30</a>.</p>'))
    add(c,hs[17] if old["slug"]=="hist-06" else timeline("Montée des régimes fascistes en Europe",[("1922","Mussolini au pouvoir en Italie"),("1933","Hitler chancelier en Allemagne"),("Années 1930","Expansion des régimes autoritaires")]))
    HG_SUP.append(enrichir_hg_complement(c))
