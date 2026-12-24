# -*- coding: utf-8 -*-
"""Approfondissements autonomes de trois leçons officielles SVT Première S2."""
from html import escape as E
from .modele import fig
from .premiere_svt_complements import T,p,svg,chain
from .premiere_svt_detail import GRANITE,BASALTE,GNEISS,ARKOSE

def chrom():
    return fig(svg("Chromosomes homologues et chromatides sœurs",
        '<text x="180" y="19" text-anchor="middle" fill="#203650" font-size="13" font-weight="800">Avant et après réplication</text>'
        '<rect x="14" y="30" width="157" height="144" rx="8" fill="#edf5fa" stroke="#71899d"/>'
        '<rect x="189" y="30" width="157" height="144" rx="8" fill="#edf5fa" stroke="#71899d"/>'
        '<text x="92" y="49" text-anchor="middle" fill="#203650" font-weight="700" font-size="12">Paire avant S</text>'
        '<text x="267" y="49" text-anchor="middle" fill="#203650" font-weight="700" font-size="12">Même paire après S</text>'
        '<path d="M58 67 V127" stroke="#2b6f9c" stroke-width="12" stroke-linecap="round"/><circle cx="58" cy="97" r="5" fill="#173750"/>'
        '<path d="M126 67 V127" stroke="#ba7650" stroke-width="12" stroke-linecap="round"/><circle cx="126" cy="97" r="5" fill="#75452f"/>'
        '<path d="M221 66 L242 97 L221 128 M262 66 L242 97 L262 128" stroke="#2b6f9c" stroke-width="9" stroke-linecap="round" fill="none"/><circle cx="242" cy="97" r="5" fill="#173750"/>'
        '<path d="M287 66 L306 97 L287 128 M325 66 L306 97 L325 128" stroke="#ba7650" stroke-width="9" stroke-linecap="round" fill="none"/><circle cx="306" cy="97" r="5" fill="#75452f"/>'
        '<text x="91" y="150" font-size="12" fill="#203650" font-weight="700" text-anchor="middle">2 chromosomes</text><text x="91" y="165" font-size="11" fill="#203650" text-anchor="middle">2 chromatides</text>'
        '<text x="268" y="150" font-size="12" fill="#203650" font-weight="700" text-anchor="middle">2 chromosomes</text><text x="268" y="165" font-size="11" fill="#203650" text-anchor="middle">4 chromatides</text>'
        '<circle cx="28" cy="191" r="5" fill="#173750"/><text x="40" y="195" fill="#203650" font-size="12">Centromère (région schématisée)</text>'
        '<path d="M23 212H38" stroke="#2b6f9c" stroke-width="6"/><path d="M23 229H38" stroke="#ba7650" stroke-width="6"/>'
        '<text x="46" y="216" font-size="12" fill="#203650">Homologue d’origine maternelle</text><text x="46" y="233" font-size="12" fill="#203650">Homologue d’origine paternelle</text>',247),
        "Modèle fictif d’une paire d’autosomes ; la forme en X est conventionnelle et les chromosomes ne sont pas condensés en permanence. Les deux couleurs distinguent les homologues, non les chromatides d’un même chromosome.")

def sediment():
    return fig(svg("Deux devenirs possibles des produits d’altération",
        '<text x="180" y="20" text-anchor="middle" fill="#203650" font-size="13" font-weight="800">Altération d’une roche : deux voies</text>'
        '<rect x="14" y="35" width="332" height="42" rx="7" fill="#dcebf7" stroke="#60788e"/><text x="180" y="61" fill="#203650" font-size="13" font-weight="700" text-anchor="middle">Roche initiale : eau, climat, relief</text>'
        '<path d="M180 77V92H93V108M180 92H267V108" stroke="#60788e" stroke-width="2" fill="none"/><path d="M88 102L93 108 98 102M262 102L267 108 272 102" stroke="#60788e" stroke-width="2" fill="none"/>'
        '<rect x="14" y="109" width="157" height="58" rx="7" fill="#fff1d2" stroke="#60788e"/><rect x="189" y="109" width="157" height="58" rx="7" fill="#e8f3e5" stroke="#60788e"/>'
        '<text x="92" y="130" font-size="12" fill="#203650" font-weight="700" text-anchor="middle">Produits mobilisés</text><text x="92" y="146" font-size="12" fill="#203650" text-anchor="middle">Transport et dépôt</text>'
        '<text x="268" y="130" font-size="12" fill="#203650" font-weight="700" text-anchor="middle">Résidu en place</text><text x="268" y="146" font-size="12" fill="#203650" text-anchor="middle">Transformations locales</text>'
        '<path d="M92 167V185M268 167V185M87 179L92 185 97 179M263 179L268 185 273 179" stroke="#60788e" stroke-width="2" fill="none"/>'
        '<rect x="14" y="186" width="157" height="50" rx="7" fill="#f3d9b7" stroke="#60788e"/><rect x="189" y="186" width="157" height="50" rx="7" fill="#ede6fa" stroke="#60788e"/>'
        '<text x="92" y="205" font-size="12" font-weight="700" fill="#203650" text-anchor="middle">Diagenèse possible</text><text x="92" y="221" font-size="12" fill="#203650" text-anchor="middle">Roche sédimentaire</text>'
        '<text x="268" y="205" font-size="12" font-weight="700" fill="#203650" text-anchor="middle">Enrichissement relatif</text><text x="268" y="221" font-size="12" fill="#203650" text-anchor="middle">Formation résiduelle</text>',247),
        "Schéma de comparaison de deux voies, sans exclure des transferts et précipitations à l’intérieur d’un profil d’altération.")

D={
"chromosomes":dict(sections=[
("Chromosome, chromatide, chromatine : trois notions à distinguer",
 p("La <strong>chromatine</strong> est l’ensemble de l’ADN nucléaire et des protéines associées, notamment les histones, qui organisent et compactent la molécule. Un chromosome est une unité de cette organisation. Avant la réplication, le chromosome comporte une chromatide ; après la phase S, il en possède deux, associées jusqu’à leur séparation. Le centromère intervient dans la mise en place et la séparation des chromosomes pendant la division. Le nombre de chromosomes et la quantité d’ADN sont donc deux grandeurs distinctes.")+chrom()+T(["État d’une cellule modèle","Chromosomes","Chromatides"],[["2n = 4 avant S","4","4"],["Fin de S et métaphase","4","8"],["Chaque cellule fille après mitose","4","4"]])),
("Analyser un caryotype : observer, comparer, conclure",
 p("Un caryotype ordonne les chromosomes d’après la taille, la position du centromère et les bandes visibles. Dans une paire d’autosomes homologues, les gènes se retrouvent en général aux mêmes positions, mais leurs variantes (allèles) peuvent différer. Les chromatides sœurs proviennent au contraire de la duplication d’un même chromosome. La comparaison d’un caryotype à une référence permet d’identifier des variations visibles de nombre ou de grandes structures ; elle ne permet pas de lire toutes les séquences d’ADN.")+T(["Observation","Interprétation scolaire"],[["Trois exemplaires d’un même autosome","Trisomie dans le modèle"],["Un exemplaire au lieu d’une paire","Monosomie dans le modèle"],["Perte d’une portion","Délétion"],["Déplacement d’un segment vers un autre chromosome","Translocation"]]))],
ex=[("Une cellule fictive possède 2n = 12. Complète le nombre de chromosomes et de chromatides avant la phase S, après S, puis dans chaque cellule fille.","Avant S : 12 chromosomes et 12 chromatides. Après S : 12 chromosomes et 24 chromatides. Chaque cellule fille après la mitose : 12 chromosomes et 12 chromatides."),
("Deux chromosomes homologues portent les allèles A et a. Après réplication, représentent-ils quatre chromosomes différents ? Justifie.","Non. Les deux chromosomes homologues restent deux chromosomes ; chacun possède deux chromatides sœurs issues de sa duplication. Les allèles A et a distinguent les deux homologues dans ce modèle.")],
ref="NHGRI, Chromosomes Fact Sheet et Chromatid (Talking Glossary) ; Chromosome Abnormalities Fact Sheet. "),
"types-roches":dict(sections=[
("Reconnaître les trois grandes familles avec des observations réelles",
p("La <strong>genèse</strong> permet de classer une roche ; l’aspect sert à formuler une hypothèse. Un échantillon de granite à cristaux jointifs n’a pas la même texture qu’un basalte fin ou qu’un grès à grains consolidés. Le gneiss révèle souvent une orientation des minéraux. Un critère isolé ne suffit pas toujours : un marbre métamorphique peut être cristallin sans présenter de foliation visible.")+GRANITE+BASALTE+GNEISS),
("Choisir les indices utiles et expliquer leurs limites",
T(["Indices observables","Hypothèse et vérification"],[["Cristaux grossiers jointifs, sans orientation","Origine magmatique plutonique possible ; vérifier composition et géologie"],["Petits grains arrondis cimentés, stratification","Origine détritique possible ; examiner grains et ciment"],["Bandes de minéraux, foliation","Origine métamorphique possible ; examiner texture et contexte"],["Croûte rouille, profil en place","Formation résiduelle possible ; comparer au substrat et au profil"]])+chain("Démarche d’identification",["Décrire l’échantillon sans le nommer","Observer plusieurs indices indépendants","Proposer une famille et une origine","Vérifier avec d’autres données"],"Une détermination pétrographique sérieuse combine plusieurs observations."))],
ex=[("Un échantillon B possède des grains cristallins grossiers et un échantillon C des bandes minérales orientées. Propose des hypothèses et une vérification.","B : roche plutonique possible, mais vérifier l’organisation et les minéraux ; C : roche métamorphique possible, vérifier la nature de la foliation et le contexte géologique."),
("À partir des photos du cours, construis une comparaison entre granite et basalte. Pourquoi leur différence de couleur ne suffit-elle pas à les classer ?","Granite : grains visibles et jointifs ; basalte : texture fine sur l’échantillon. Tous deux proviennent d’un magma mais les vitesses de refroidissement et compositions diffèrent. La couleur dépend de plusieurs facteurs ; elle ne prouve pas seule la genèse.")],
ref="National Park Service, How Rocks are Classified ; British Geological Survey, Rocks and Minerals. "),
"roches-sedimentaires-residuelles":dict(sections=[
("Relier la nature des sédiments et leur environnement",
p("Dans une voie détritique, l’altération produit des particules qui peuvent être mobilisées puis accumulées. La vitesse d'un courant, la taille et la densité des particules contribuent à leur tri. Une couche de grès renseigne sur les grains déposés, leur organisation et parfois leur provenance. Des ciments minéraux lient les grains pendant la diagenèse ; le degré de consolidation dépend du milieu et de l’histoire du dépôt. Les roches chimiques et biogènes suivent aussi d’autres voies : précipitation de minéraux dissous, accumulation de tests ou fragments d’organismes.")+ARKOSE+T(["Type de formation","Exemple et origine"],[["Détritique","Grès : grains de sable accumulés puis consolidés"],["Chimique","Gypse : précipitation possible lorsque les conditions favorisent sa cristallisation"],["Biogène","Calcaire coquillier : fragments de coquilles et autres composants"],["Résiduelle","Certaines formations latéritiques : altération et enrichissement local"]])),
("Comparer une transformation en place à un dépôt transporté",
p("Dans un modèle d’altération tropicale, le lessivage peut mobiliser des éléments tandis que d’autres se concentrent relativement. Des matériaux ferrugineux peuvent former des cuirasses. Les études pédologiques du Sénégal oriental décrivent de tels profils ; ils ne sont ni uniformes ni toujours liés à des mécanismes purement résiduels. Un enrichissement exprimé en pourcentage ne signifie pas automatiquement un apport de matière : il peut résulter de la perte d’autres constituants.")+sediment()+T(["Modèle fictif sans apport de fer","Roche initiale","Résidu"],[["Masse totale","100 g","50 g"],["Masse de fer","10 g","10 g"],["Proportion de fer","10 %","20 %"]]))],
ex=[("Dans le tableau fictif, calcule la perte totale de matière et l’évolution de la proportion de fer. Y a-t-il eu un apport net de fer ?","La perte est (100−50)/100 = 50 %. La proportion de fer passe de 10 % à 20 %, mais sa masse reste 10 g. Il y a enrichissement relatif et aucun apport net de fer dans ce modèle."),
("Un document montre une couche de sable consolidé dans un bassin et une croûte ferrugineuse au-dessus d’une roche altérée. Explique les deux voies sans conclure uniquement d’après la couleur.","Pour le sable : mobilisation, transport, accumulation et diagenèse possibles. Pour la croûte : transformation et enrichissement dans un profil d’altération possibles. Il faut vérifier la nature des constituants, la structure, les contacts et le contexte.")],
ref="USGS, What are Sedimentary Rocks ; NPS, Sedimentary Rocks ; IRD–ORSTOM, Carte pédologique du Sénégal oriental, notice de Dalafi (p. 25). ")
}

def enrichir(c):
    d=D.get(c['slug'])
    if not d:return
    c['sections'].extend(d['sections'])
    c['exercices'].extend((E(q),p(E(a))) for q,a in d['ex'])
    c['source']+=' Références documentaires facultatives : '+d['ref']+' Illustrations locales, données fictives signalées.'
    if not 5<=len(c['exercices'])<=10: raise ValueError(f"{c['slug']}: {len(c['exercices'])}")
