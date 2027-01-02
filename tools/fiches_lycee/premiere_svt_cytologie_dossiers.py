# -*- coding: utf-8 -*-
"""Première S2 : exploitation de documents, L4/L7/L8 du programme MEN 2015."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def positions():
    return fig(svg("Deux observations d'une cellule et d'un organite dans un repère fixe", '''
<g fill="#203650" text-anchor="middle" font-size="13">
<text x="180" y="20" font-size="16" font-weight="800">Deux repères de mouvement</text>
<text x="44" y="50" font-weight="800">0 s</text>
<text x="44" y="130" font-weight="800">4 s</text>
<g fill="#dbeafe" stroke="#1d4ed8" stroke-width="2">
<ellipse cx="110" cy="70" rx="60" ry="24"/>
<ellipse cx="170" cy="150" rx="60" ry="24"/>
</g>
<g fill="#a16207" stroke="#713f12"><circle cx="130" cy="70" r="7"/><circle cx="210" cy="150" r="7"/></g>
<g stroke="#334155" stroke-dasharray="4 3"><path d="M110 94 V190 M130 77 V190 M170 174 V190 M210 157 V190"/></g>
<path d="M50 190 H330" stroke="#203650" stroke-width="2"/>
<g font-size="12">
<path d="M50 186 V194 M90 186 V194 M130 186 V194 M170 186 V194 M210 186 V194 M250 186 V194 M290 186 V194 M330 186 V194" stroke="#203650"/>
<text x="50" y="208">0</text><text x="90" y="208">4</text><text x="130" y="208">8</text><text x="170" y="208">12</text><text x="210" y="208">16</text><text x="250" y="208">20</text><text x="290" y="208">24</text><text x="330" y="208">28</text>
<text x="180" y="224">Position dans le repère fixe (µm)</text>
</g>
<rect x="17" y="239" width="18" height="13" rx="5" fill="#dbeafe" stroke="#1d4ed8"/><text x="42" y="250" text-anchor="start">Cellule</text>
<circle cx="153" cy="245" r="6" fill="#a16207"/><text x="165" y="250" text-anchor="start">Organite</text>
<text x="180" y="271" font-size="12">Positions fictives sur un même axe.</text>
</g>''',282),"Le milieu extérieur définit l'axe fixe. À 0 s, le centre cellulaire est à 6 µm et l'organite à 8 µm ; à 4 s, le centre est à 12 µm et l'organite à 16 µm. Les positions verticales séparent seulement les deux instants.")

def garniture():
    # Rectangles représentent des chromosomes condensés doubles; étranglement par centromère.
    def chrom(x,y,a,b,label):
        return f'<g stroke="#3b5280" stroke-width="6" stroke-linecap="round"><path d="M{x-5} {y-a} V{y+b} M{x+5} {y-a} V{y+b}"/></g><circle cx="{x}" cy="{y}" r="6" fill="#b45309"/><text x="{x}" y="138" font-weight="800">{label}</text>'
    return fig(svg("Quatre chromosomes fictifs à classer par longueur relative et position du centromère", '''
<g fill="#203650" font-size="13" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Classer les chromosomes</text>
'''+chrom(55,83,32,32,"1")+chrom(134,88,12,25,"2")+chrom(221,83,32,32,"3")+chrom(302,88,12,25,"4")+'''
<text x="180" y="150" font-size="12">Modèle schématique, sans bandes</text>
<circle cx="34" cy="174" r="6" fill="#b45309"/><text x="47" y="179" text-anchor="start">Centromère (région repère)</text>
<path d="M27 196 H40" stroke="#3b5280" stroke-width="6" stroke-linecap="round"/><text x="47" y="201" text-anchor="start">Chromatides sœurs</text>
</g>''',214),"Quatre chromosomes doubles fictifs, numérotés avant classement. Les profils 1 et 3 sont longs avec centromère médian ; 2 et 4 sont plus courts avec centromère décentré. Le classement proposé est celui de ce modèle, pas d'un caryotype humain réel.")

def phases():
    return fig(svg("Effectifs fictifs de 200 cellules à un instant donné", '''
<g fill="#203650" font-size="13">
<text x="180" y="20" text-anchor="middle" font-size="16" font-weight="800">Observation de 200 cellules</text>
<text x="12" y="39" font-size="12">Effectif (cellules)</text>
<path d="M42 52 V190 H344" stroke="#334155" fill="none" stroke-width="2"/>
<g stroke="#cbd5e1" stroke-dasharray="3 3"><path d="M42 152 H344 M42 114 H344 M42 76 H344"/></g>
<g text-anchor="end"><text x="36" y="194">0</text><text x="36" y="156">50</text><text x="36" y="118">100</text><text x="36" y="80">150</text></g>
<g fill="#60a5fa" stroke="#1d4ed8"><rect x="54" y="62.32" width="37" height="127.68"/><rect x="114" y="177.84" width="37" height="12.16"/><rect x="174" y="183.92" width="37" height="6.08"/><rect x="234" y="186.96" width="37" height="3.04"/><rect x="294" y="186.96" width="37" height="3.04"/></g>
<g text-anchor="middle" font-weight="800"><text x="72.5" y="56">168</text><text x="132.5" y="171">16</text><text x="192.5" y="177">8</text><text x="252.5" y="180">4</text><text x="312.5" y="180">4</text></g>
<g text-anchor="middle" font-size="11"><text x="72.5" y="206">Inter.</text><text x="132.5" y="206">Pro.</text><text x="192.5" y="206">Méta.</text><text x="252.5" y="206">Ana.</text><text x="312.5" y="206">Télo.</text></g>
<text x="180" y="229" text-anchor="middle" font-size="12">Phases distinguées dans le modèle</text>
</g>''',240),"Échantillon fictif de 200 cellules : interphase 168, prophase 16, métaphase 8, anaphase 4, télophase 4. Une image instantanée n'est pas un chronométrage.")

def enrichir(c):
    slug=c["slug"]
    if slug=="mouvements-cellulaires":
        c["sections"].append(("Mouvement relatif et mouvement du milieu",positions()+p("Pour comparer le mouvement d'un organite à celui de la cellule, choisir une origine fixe et une même direction, puis soustraire la position du centre de la cellule à celle de l'organite. La <strong>position relative</strong> ainsi obtenue peut varier même si la cellule se déplace. Dans le schéma, elle vaut 2 µm, puis 4 µm. Le déplacement interne sur cet axe est donc de 2 µm en 4 s.")+T(["Observation","Interprétation"],[["Contour mobile et organite fixe dans la cellule","Translation de la cellule dans le milieu"],["Contour fixe et organite mobile","Mouvement intracellulaire"],["Contour fixe et particules du milieu mobiles près des cils","Mouvement du fluide, possiblement lié aux cils"]])+p("Pour attribuer un déplacement du milieu aux cils, il faut confronter cette observation à celle des cils eux-mêmes et écarter un courant extérieur. Une image seule ne permet pas de déduire le mécanisme.")))
        c["exercices"].extend([
            ("Dans le schéma des deux repères, calculer le déplacement du centre cellulaire et celui de l'organite dans le repère fixe, puis le déplacement de l'organite relativement au centre. Calculer sa vitesse moyenne suivant l'axe dans ce dernier repère.","Le centre avance de 12 − 6 = 6 µm, l'organite de 16 − 8 = 8 µm. Relativement au centre, l'organite avance de 8 − 6 = <strong>2 µm</strong> ; vitesse moyenne suivant l'axe : 2/4 = <strong>0,5 µm/s</strong>. Ne pas confondre avec 2 µm/s dans le repère fixe."),
            ("Une cellule fixée présente des cils mobiles. Des particules du liquide voisin se déplacent vers la droite. Loin de la cellule, les particules restent immobiles. Que suggère l'observation et que ne démontre-t-elle pas ?","La cellule reste immobile dans ce repère ; l'observation suggère un <strong>mouvement local du liquide</strong> associé au battement des cils. Elle ne démontre pas à elle seule une causalité : comparer les observations du milieu et vérifier l'absence de courant extérieur.")
        ])
        c["pieges"].append("Déduire le déplacement interne de l'organite sans soustraire celui de la cellule.")
    elif slug=="chromosomes":
        c["sections"].append(("Réaliser un classement sur un document modèle",garniture()+p("Dans un modèle où les chromosomes sont observés au même grossissement et au même stade de condensation, on peut comparer leur longueur, la position relative du centromère et les bandes visibles si elles existent. Le regroupement des homologues n'est pas une simple recherche de rectangles identiques : dans un document réel, plusieurs caractères doivent être confrontés.")+p("La <strong>formule chromosomique</strong> exprime le nombre et l'organisation des chromosomes. Un lot de quatre chromosomes doubles peut représenter 2n = 4 dans le modèle ; il ne constitue pas huit chromosomes. Les variations visibles ne permettent pas de prédire une caractéristique individuelle.")))
        c["exercices"].extend([
            ("Sur le schéma des quatre chromosomes, proposer les deux paires du modèle et justifier avec deux critères. Donner leur nombre total de chromatides.","Paires 1–3 et 2–4 : les deux éléments de chaque paire ont une longueur comparable et une position relative du centromère comparable. Ce modèle possède <strong>4 chromosomes doubles et 8 chromatides</strong>."),
            ("Dans un second modèle à quatre chromosomes doubles, l'un des chromosomes a perdu un segment distal visible par comparaison avec son homologue. Le nombre de chromosomes est-il changé ? Quel type de variation est suggéré ?","Toujours <strong>4 chromosomes</strong> : le segment perdu n'est pas un chromosome entier. La différence de longueur peut évoquer une <strong>délétion</strong> dans ce modèle. Dans une observation réelle, vérifier la condensation, l'échelle et les autres critères avant d'interpréter.")
        ])
        c["pieges"].append("Faire un caryotype sur le seul critère de longueur lorsque d'autres caractères sont disponibles.")
    elif slug=="mitose":
        c["sections"].append(("Interpréter les effectifs observés par phase",phases()+p("L'<strong>indice mitotique</strong> rapporte le nombre de cellules observées en mitose au total. Il faut exclure l'interphase du numérateur. Dans ce modèle, 32 cellules sur 200 sont en mitose, soit 16 %. La prophase est la plus représentée parmi les phases mitotiques. Un effectif dépend de la durée des phases, mais aussi de l'échantillonnage et du fonctionnement de la population ; une seule observation ne permet pas de mesurer leur durée absolue.")))
        c["exercices"].append(("À partir du diagramme, calculer la proportion des cellules en prophase parmi toutes les cellules, puis parmi les cellules en mitose. Peut-on en déduire directement une durée de 16 minutes ?","Parmi toutes les cellules : 16/200 × 100 = <strong>8 %</strong>. Parmi les cellules en mitose : 16/(16 + 8 + 4 + 4) × 100 = <strong>50 %</strong>. Non : aucune durée du cycle ou de la mitose n'est fournie. Ces proportions ne donnent pas une durée absolue."))
        c["pieges"].append("Changer de dénominateur sans préciser la population de référence.")
    else:
        return
    c["source"]+=" Dossiers originaux sur documents fictifs : MEN/IGEF 2015, L4 p.71, L7 p.73, L8 p.74."
    assert len(c["exercices"])==10
