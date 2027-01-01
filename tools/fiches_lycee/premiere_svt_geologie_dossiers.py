# -*- coding: utf-8 -*-
"""Dossiers originaux : SVT Première S2, programme MEN/IGEF 2015 L18, L21, L25."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def littoral():
    return fig(svg("Deux secteurs littoraux fictifs : même recul observé, enjeux distincts",'''
<g font-size="13" fill="#203650">
<text x="180" y="20" text-anchor="middle" font-weight="800" font-size="16">Aléa et enjeux : deux secteurs</text>
<text x="94" y="42" text-anchor="middle" font-weight="800">A. Sans bâtiment</text>
<text x="266" y="42" text-anchor="middle" font-weight="800">B. Habité</text>
<g stroke="#64748b">
<rect x="12" y="53" width="160" height="114" rx="4" fill="#f3e8cc"/>
<rect x="188" y="53" width="160" height="114" rx="4" fill="#f3e8cc"/>
<rect x="12" y="53" width="45" height="114" fill="#9bd5ed"/>
<rect x="188" y="53" width="45" height="114" fill="#9bd5ed"/>
<path d="M75 53 V167 M251 53 V167" stroke="#ad492d" stroke-width="2.5" stroke-dasharray="6 4"/>
</g>
<g fill="#e1e7ef" stroke="#334155" stroke-width="2">
<rect x="258" y="67" width="29" height="23"/><path d="M254 67L272.5 54L291 67Z" fill="#b76340"/>
<rect x="261" y="121" width="29" height="22"/><path d="M257 121L275.5 108L294 121Z" fill="#b76340"/>
</g>
<g stroke="#1d4ed8" stroke-width="2" fill="none">
<path d="M57 110 H75 m-5 -4 5 4 -5 4 M233 110 H251 m-5 -4 5 4 -5 4"/>
</g>
<text x="34" y="153" text-anchor="middle" font-size="12">Mer</text>
<text x="210" y="153" text-anchor="middle" font-size="12">Mer</text>
<text x="122" y="106" text-anchor="middle" font-weight="700">Sol nu</text>
<text x="315" y="105" text-anchor="middle" font-size="12">Maisons</text>
<path d="M15 188 H43" stroke="#64748b" stroke-width="2"/>
<text x="50" y="192">Trait de côte initial</text>
<path d="M15 210 H43" stroke="#ad492d" stroke-width="2.5" stroke-dasharray="6 4"/>
<text x="50" y="214">Position après recul</text>
<path d="M15 232 H43 m-5 -4 5 4 -5 4" stroke="#1d4ed8" stroke-width="2" fill="none"/>
<text x="50" y="236">Recul de 4 m dans les deux cas</text>
<text x="180" y="260" text-anchor="middle" font-size="12">Vue conceptuelle, sans échelle géographique.</text>
</g>''',270),"Données fictives, vues de dessus. Le même déplacement de la limite terre-mer ne signifie pas des conséquences identiques : on observe aussi les enjeux et leur vulnérabilité.")

def sediment():
    return fig(svg("Deux modèles de texture après dépôt : grains libres et grès cimenté",'''
<g font-size="13" fill="#203650" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Dépôt et cimentation</text>
<text x="92" y="43" font-weight="800">A. Sable meuble</text>
<text x="268" y="43" font-weight="800">B. Grès cimenté</text>
<rect x="12" y="53" width="160" height="112" rx="6" fill="#e0f2fe" stroke="#64748b"/>
<rect x="188" y="53" width="160" height="112" rx="6" fill="#c6a889" stroke="#64748b"/>
<g fill="#f4d28c" stroke="#956b32" stroke-width="2">
<circle cx="40" cy="79" r="15"/><circle cx="78" cy="73" r="12"/><circle cx="119" cy="82" r="17"/><circle cx="150" cy="70" r="10"/>
<circle cx="50" cy="127" r="17"/><circle cx="95" cy="112" r="19"/><circle cx="141" cy="133" r="16"/><circle cx="91" cy="150" r="10"/>
<circle cx="216" cy="79" r="15"/><circle cx="254" cy="73" r="12"/><circle cx="295" cy="82" r="17"/><circle cx="326" cy="70" r="10"/>
<circle cx="226" cy="127" r="17"/><circle cx="271" cy="112" r="19"/><circle cx="317" cy="133" r="16"/><circle cx="267" cy="150" r="10"/>
</g>
<g text-anchor="start"><rect x="16" y="183" width="15" height="15" fill="#f4d28c" stroke="#956b32"/><text x="38" y="195">Grain</text>
<rect x="112" y="183" width="15" height="15" fill="#e0f2fe" stroke="#64748b"/><text x="134" y="195">Pore</text>
<rect x="205" y="183" width="15" height="15" fill="#c6a889" stroke="#64748b"/><text x="227" y="195">Ciment minéral</text></g>
<text x="180" y="220" font-size="12">Modèle simplifié : les grains gardent leur taille.</text>
<text x="180" y="237" font-size="12">Des pores peuvent subsister dans un grès réel.</text>
</g>''',247),"Modèles de texture sans échelle, ni représentation exhaustive de la diagenèse. La cimentation remplit une partie des espaces entre les grains et contribue à leur cohésion.")

def colonnes():
    return fig(svg("Deux colonnes fictives à un horizon repère commun : continent à A et milieu marin à B",'''
<g font-size="13" fill="#203650" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Deux coupes, un repère commun</text>
<text x="91" y="43" font-weight="800">Site A</text><text x="269" y="43" font-weight="800">Site B</text>
<g stroke="#64748b" stroke-width="1.5">
<rect x="31" y="55" width="120" height="63" rx="2" fill="#e9d5a5"/>
<rect x="209" y="55" width="120" height="63" rx="2" fill="#dbeafe"/>
<rect x="31" y="128" width="120" height="58" rx="2" fill="#e9d5a5"/>
<rect x="209" y="128" width="120" height="58" rx="2" fill="#dbeafe"/>
<rect x="31" y="118" width="120" height="10" fill="#7b6ab4"/>
<rect x="209" y="118" width="120" height="10" fill="#7b6ab4"/>
<path d="M151 123H209" stroke="#7b6ab4" stroke-dasharray="5 3" stroke-width="2"/>
</g>
<g font-size="12"><text x="91" y="78" font-weight="700">Grès de chenal</text><text x="91" y="94">Restes végétaux</text>
<text x="269" y="78" font-weight="700">Calcaire</text><text x="269" y="94">Fossiles marins</text>
<text x="91" y="153" font-weight="700">Grès de chenal</text><text x="91" y="169">Restes végétaux</text>
<text x="269" y="153" font-weight="700">Calcaire</text><text x="269" y="169">Fossiles marins</text></g>
<path d="M180 123 V201" stroke="#7b6ab4" stroke-width="1.8" fill="none"/>
<text x="180" y="218" font-weight="800">Même niveau de cendre volcanique</text>
<text x="180" y="235" font-size="12">Repère instantané supposé identifié</text>
<text x="180" y="255" font-size="12">Épaisseurs schématiques, sites imaginaires.</text>
</g>''',265),"Deux successions non renversées. On suppose que le niveau de cendre directement déposé et identifié est issu du même épisode. Le repère permet de comparer les milieux à un même moment, indépendamment de la nature des couches voisines.")

def enrichir(c):
    slug=c["slug"]
    if slug not in {"geologie-senegal","roches-sedimentaires-residuelles","paleogeographie"}: return
    assert len(c["exercices"])==8
    if slug=="geologie-senegal":
        c["retenir"].append("Une <strong>potentialité géologique</strong> n'est pas une ressource déjà exploitée ; un <strong>risque</strong> dépend d'un aléa, des enjeux exposés et de leur vulnérabilité.")
        c["vocab"].extend(["<strong>Aléa</strong> : possibilité qu'un phénomène dommageable survienne, avec une intensité donnée.", "<strong>Enjeu</strong> : personne, bien, activité ou milieu susceptible d'être affecté."])
        c["sections"].append(("Potentialités et risques : interpréter les observations",
            p("Les formations du bassin sédimentaire, du socle et de la transition ont des propriétés diverses. Une formation rocheuse poreuse dont les pores communiquent peut, selon les conditions, permettre le stockage et la circulation d'eau souterraine. Cependant, ni sa présence sur une carte ni sa porosité seule ne garantissent un débit disponible ou une eau potable. Les conditions hydrogéologiques et la qualité de l'eau doivent être étudiées.")+
            littoral()+T(["Observation","Interprétation et limite"],[
              ["Roche poreuse aux pores connectés","Circulation d'eau possible ; vérifier saturation et qualité."],
              ["Recul du trait de côte","Indice d'érosion littorale ; vérifier durée et mesures répétées."],
              ["Habitations près du rivage","Enjeux exposés à un recul ultérieur ; évaluer vulnérabilité."]])+
            p("Au Sénégal, les observations géologiques peuvent éclairer des questions environnementales, par exemple l'évolution du littoral. Le recul mesuré peut varier suivant la période et le secteur ; il n'est pas une prédiction automatique de l'avenir. Les chiffres ci-dessous sont un modèle scolaire, non des mesures locales.")))
        c["methode"].append("Séparer les propriétés observées, les potentialités supposées et les risques : relever les enjeux, expliquer l'incertitude et indiquer les informations complémentaires nécessaires.")
        c["pieges"].append("Confondre la présence de pores avec la certitude d'une réserve d'eau utilisable, ou le recul du rivage avec une mesure complète du risque.")
        c["exercices"].extend([
          ("Dans les secteurs fictifs A et B du schéma, le rivage a reculé de 4 m en deux ans. Calculer le recul annuel moyen observé. Les mêmes conséquences sont-elles attendues dans les deux secteurs ? Justifier.",
           "Le recul moyen est de 4 ÷ 2 = <strong>2 m/an</strong> sur la période observée. Le même recul physique concerne les deux secteurs, mais les bâtiments en B constituent des enjeux supplémentaires ; les conséquences dépendent de leur exposition et de leur fragilité. Ce calcul ne prédit pas le recul futur."),
          ("Dossier fictif : une couche de grès présente des pores connectés ; une couche argileuse voisine possède de petits pores et laisse traverser l'eau beaucoup plus lentement. Laquelle paraît plus favorable à la circulation de l'eau ? Citer deux vérifications avant de conclure à une ressource disponible.",
           "Le <strong>grès</strong> paraît plus favorable dans ce dossier. Vérifier notamment s'il est saturé en eau, sa perméabilité effective, son extension et sa recharge ; pour une utilisation humaine, contrôler aussi sa qualité. La porosité n'est pas synonyme de forte perméabilité.")
        ])
    elif slug=="roches-sedimentaires-residuelles":
        c["retenir"].append("La <strong>cimentation</strong> et la compaction sont des mécanismes distincts de diagenèse ; toutes les roches détritiques n'ont pas la même porosité.")
        c["vocab"].extend(["<strong>Pore</strong> : espace entre grains ou dans la roche.", "<strong>Tri granulométrique</strong> : degré d'homogénéité de la taille des grains."])
        c["sections"].append(("Observer la texture, le tri et les traces de cimentation",sediment()+
          p("La compaction sous l'effet de l'enfouissement réduit certains espaces entre grains ; un ciment minéral peut ensuite précipiter dans les pores et relier les particules. Ces mécanismes peuvent coexister, sans être nécessairement complets. La taille des grains, leur forme, les structures et la composition renseignent sur la genèse. Un sable bien trié contient surtout des grains de tailles voisines : le tri n'est pas une mesure de la durée du transport.")+
          T(["Dossier fictif","Observation","Hypothèse à vérifier"],[
            ["P","Grains de sable liés par un ciment","Grès, consolidation après dépôt."],
            ["Q","Graviers arrondis cimentés","Conglomérat à éléments arrondis."],
            ["R","Fragments anguleux cimentés","Brèche détritique ; transport limité possible, non démontré."],
            ["S","Croûte ferrugineuse au-dessus d'un profil d'altération continu","Formation résiduelle possible ; rechercher le passage au substrat."]])+
          p("Une croûte résiduelle peut comporter une cimentation secondaire, mais son contexte doit être distingué de celui d'un dépôt de fragments transportés. Rechercher la continuité avec la roche altérée, les contacts et les structures ; un aspect rougeâtre seul ne permet pas de trancher.")))
        c["methode"].append("Décrire d'abord grains, ciment, taille, forme et contacts, puis proposer un processus et une vérification qui permettrait de départager les hypothèses.")
        c["pieges"].append("Assimiler toute roche rouge à une latérite ou la cimentation seule à l'ensemble de la diagenèse.")
        c["exercices"].extend([
          ("Dans le modèle A du schéma, les grains de sable sont libres ; dans B, ils sont liés par un ciment qui occupe certains pores. Les grains ont la même taille. Quel mécanisme est représenté ? La compaction est-elle directement montrée ?",
           "C'est la <strong>cimentation</strong> : un minéral précipité lie les grains et comble une partie des pores. Le modèle garde leur disposition et ne montre pas une compaction effective. Dans la nature les deux processus peuvent participer à la diagenèse."),
          ("Deux roches contiennent des fragments ferrugineux cimentés. X forme une couche de galets arrondis située au-dessus d'un contact érosif ; Y passe progressivement vers une roche altérée en dessous. Proposer une hypothèse pour chaque roche et expliquer pourquoi la couleur est insuffisante.",
           "X est compatible avec un <strong>dépôt détritique</strong> transporté puis cimenté ; les galets et le contact érosif en sont des indices. Y est compatible avec une <strong>formation résiduelle</strong> en lien avec l'altération du substrat. La couleur ferrugineuse peut se rencontrer dans les deux cas ; vérifier les contacts, la structure et les constituants.")
        ])
    else:
        c["retenir"].append("Le <strong>principe de l'actualisme</strong> utilise les processus et milieux observables aujourd'hui pour interpréter les traces du passé, sans supposer que toutes les conditions anciennes étaient identiques.")
        c["vocab"].append("<strong>Horizon repère</strong> : niveau reconnaissable permettant une corrélation entre coupes, si son identité et sa position stratigraphique sont établies.")
        c["sections"].append(("Reconstituer la répartition des milieux à un même moment",colonnes()+
          p("Une succession verticale renseigne sur l'évolution des milieux à un endroit. La paléogéographie ajoute une comparaison latérale : à une même époque, un continent et une mer peuvent coexister. Dans ce modèle, un dépôt de cendres non remaniées issu d'un même événement est utilisé comme repère temporel. Les terrains voisins du niveau repère présentent des faciès différents : les observations justifient deux hypothèses distinctes de milieu.")+
          T(["Indice","Ce qu'il permet","Limite"],[
            ["Niveau repère commun identifié","Corrélation temporelle de ce niveau","Vérifier identité et absence de remaniement."],
            ["Grès de chenal et restes végétaux","Milieu continental plausible","Vérifier structures et provenance."],
            ["Calcaire et assemblage marin","Milieu marin plausible","Vérifier caractère non remanié."],
            ["Deux sites seulement","Différence latérale de milieux","Insuffisant pour tracer précisément un rivage."]])+
          p("Le principe de l'actualisme aide à tester ces hypothèses grâce aux processus actuels et aux assemblages fossiles. Appliqué à l'histoire du Sénégal, il faut confronter la succession des dépôts du bassin sédimentaire et les épisodes enregistrés dans le socle, en utilisant des cartes et datations vérifiées. Le modèle fictif ne représente aucune région réelle du Sénégal.")))
        c["methode"].append("Pour une reconstitution latérale, identifier un repère temporel commun, comparer les faciès au voisinage du repère, puis distinguer ce qui est connu de ce qui reste à localiser.")
        c["pieges"].append("Tracer une ancienne limite continent-mer à partir de deux coupes seulement, ou traiter les épaisseurs schématiques comme des durées.")
        c["exercices"].extend([
          ("Dans les coupes fictives A et B, quelle observation permet de comparer les deux milieux à un même moment ? Proposer le milieu de chaque site au voisinage de ce repère.",
           "La cendre non remaniée, supposée provenir du même épisode, forme un <strong>horizon repère commun</strong>. Au voisinage de celui-ci, A est compatible avec un milieu continental (grès de chenal, restes végétaux), B avec un milieu marin (calcaire et fossiles marins). Des faciès différents peuvent être contemporains."),
          ("Un élève relie deux sites fictifs, A continental et B marin, par un trait exactement au milieu et affirme qu'il a retrouvé l'ancienne côte. Est-ce justifié ? Que faudrait-il pour préciser sa carte ?",
           "Non. Ces deux sites indiquent une différence de milieu au temps étudié, mais n'imposent ni le tracé ni la position exacte de l'ancien rivage. Il faudrait des <strong>coupes intermédiaires</strong> corrélées, des données de datation, des indices de milieu et des informations sur les déformations ultérieures.")
        ])
    c["source"]+=" Dossiers originaux de raisonnement sur documents et schémas fictifs, programme MEN/IGEF 2015 : L18 p.80, L21 pp.81–82, L25 p.84."
    assert len(c["exercices"])==10
