# -*- coding: utf-8 -*-
"""Première S1 – SVT : les 10 leçons du programme national 2015 (p. 56, pp. 58-65).
Les anciennes URL cellule-organisation, echanges-cellulaires, synthese-proteines, mitose restent canoniques.
Les autres anciennes pages sont des compléments à conserver, non des leçons officielles distinctes.
"""
from copy import deepcopy
from .modele import hl, dt, fig
from .premiere_svt_l2 import SVT_L2, make, svg, PROG

def adapt(c,num,h,page,slug=None,title=None):
    a=deepcopy(c)
    a.update(niveau="Première",sous=f"Fiche leçon · Première S1 · SVT · Leçon {num} · {h} h",
       titre=title or a['titre'],slug=slug or a['slug'],exo_anchor=True)
    extra=""
    if " Autres références institutionnelles" in a["source"]:
        extra=" Autres références institutionnelles"+a["source"].split(" Autres références institutionnelles",1)[1]
    a["source"]=f'Fiche non officielle, exercices originaux. <a href="{PROG}#page={page}">Programme national SVT, Inspection générale de l’Éducation et de la Formation, septembre 2015, p. {page}</a> (tableau global p. 56).'+extra
    return a
def extend(a,sections=(),exercices=(),formules=(),retenir=(),vocab=()):
    a["sections"]+=list(sections)
    a["exercices"]+=list(exercices)
    a["formules"] += [[dt(x),hl(y)] for x,y in formules]
    a["retenir"]+=list(retenir)
    a["vocab"]+=list(vocab)
    return a

microscope=svg("Mesurer une cellule sur micrographie à l’aide de la barre d’échelle",
'<rect x="14" y="12" width="332" height="155" rx="8" fill="#eff6ff" stroke="#64748b"/><ellipse cx="176" cy="82" rx="88" ry="48" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/><ellipse cx="176" cy="82" rx="21" ry="20" fill="#c4b5fd" stroke="#7c3aed"/><path d="M88 25 V15 M264 25 V15 M88 20 H264" stroke="#334155" stroke-width="1.5"/><text x="121" y="35" font-weight="bold">44 mm sur le document</text><path d="M25 146 H65 M25 140 V152 M65 140 V152" stroke="#334155" stroke-width="3"/><text x="73" y="150">10 mm = 5 µm</text><text x="25" y="190" font-weight="bold">Taille réelle = (44 / 10) × 5</text><text x="25" y="208">= 22 µm (valeurs illustratives)</text>',220)
separation=svg("Principe de la séparation des organites",
'<rect x="12" y="15" width="140" height="58" rx="8" fill="#e0f2fe"/><text x="24" y="35" font-weight="bold">Mélange cellulaire</text><text x="24" y="53">Fragments, organites</text><path d="M152 43 H209 M200 37 L209 43 L200 49" stroke="#334155" stroke-width="2" fill="none"/><rect x="211" y="15" width="137" height="58" rx="8" fill="#e2e8f0"/><text x="224" y="35" font-weight="bold">Centrifugation</text><text x="224" y="53">Séparation physique</text><path d="M279 74 V103 M272 95 L279 103 L286 95" stroke="#334155" stroke-width="2" fill="none"/><path d="M237 111 H319 L311 186 Q278 207 245 186Z" stroke="#334155" stroke-width="2" fill="#e0f2fe"/><path d="M246 181 Q278 194 310 181 L311 186 Q278 207 245 186Z" fill="#b45309"/><text x="18" y="135">Surnageant</text><path d="M132 131 H242" stroke="#64748b" stroke-dasharray="4 3"/><text x="18" y="181">Culot</text><path d="M60 177 H245" stroke="#64748b" stroke-dasharray="4 3"/>',211)
TECH=make(1,"Les techniques d’étude de la cellule vivante","techniques-etude-cellule",4,58,
["Les microscopies, colorations et méthodes de séparation apportent des informations complémentaires, parfois sur des objets différents.",
 "L’observation optique offre une vue générale de cellules, tandis que l’électronographie révèle leur ultrastructure.",
 "Une coloration ou un traceur est un marqueur interprété à l’aide de témoins et de documents ; une observation seule ne suffit pas toujours."],
[("Microscope optique","Cellules et grandes structures ; observation de matériel vivant parfois possible"),("Microscope électronique","Ultrastructure de préparations non vivantes"),("Feulgen","Marquage de l’ADN dans un document préparé"),("Brachet","Mise en évidence différenciée des acides nucléiques"),("Centrifugation","Séparation selon comportement physique dans un champ centrifuge"),("Chromatographie","Séparation par affinité pour deux phases"),("Traçage","Suivi d’un marqueur dans des données fournies"),("Taille réelle","Longueur image × taille réelle barre / longueur image barre")],
["<b>Résolution</b> : distinguer deux points voisins.","<b>Grossissement</b> : rapport taille sur image / taille réelle, mêmes unités.","<b>Colorant vital</b> : utilisé pour certaines observations de cellules vivantes.","<b>Fixation</b> : immobilise et préserve des structures, généralement au prix de la viabilité."],
[("Préparation et observation","<p>Une préparation microscopique peut provenir d’un prélèvement, d’une coupe ou d’un frottis. Un document indique s’il s’agit d’une observation de cellule vivante ou de matériel fixé. Une coloration accroît le contraste ou révèle une molécule. Feulgen et Brachet sont étudiés ici à partir de résultats documentaires. Une micrographie électronique n’est pas une observation directe d’une cellule vivante.</p>"+fig(microscope,"Exemple illustratif : mesure par barre d’échelle, sans assimiler agrandissement du document et résolution.")),
 ("Fractionner et identifier","<p>La centrifugation sépare certains constituants d’un mélange selon masse, taille, forme et densité. Le culot et le surnageant contiennent des fractions à identifier ; une fraction n’est pas nécessairement pure. La chromatographie sépare les constituants selon leurs affinités pour une phase mobile et une phase stationnaire. La comparaison de données avec des références aide à identifier les fractions.</p>"+fig(separation,"Schéma de principe, pas de protocole de préparation ni de paramètres de manipulation.")),
 ("Tracer et interpréter","<p>Un marqueur détectable permet de suivre le déplacement d’une molécule ou son devenir dans une cellule. Les traceurs radioactifs historiques ont notamment permis de suivre des molécules dans des documents expérimentaux ; on n’en manipule pas sans cadre spécialisé et autorisation. Un signal dans une région ne suffit pas à démontrer sa fonction.</p>")],
[("Rapport d'échelle","Sur un document, la barre de 4 µm mesure 8 mm. L’objet mesure 20 mm. Taille = 20/8 × 4 = <b>10 µm</b>. Si l’objet est agrandi sur l’écran, la barre l’est aussi."),
 ("Interpréter un témoin","Données fournies : coloration A, signal nucléaire fort, témoin sans marqueur très faible. Cela soutient la présence d’une structure marquée dans le noyau ; l’identité précise dépend de la spécificité du marqueur.")],
["Repérer le type de document et la méthode.","Chercher la barre d’échelle, les unités et le témoin.","Expliquer l’information apportée et la limite de la méthode."],
["Assimiler grossissement élevé et bonne résolution.","Considérer toute micrographie comme observation de cellule vivante.","Déduire la nature d’une molécule sans spécificité ni témoin."],
[("Une cellule de 12 mm sur une image comporte une barre de 3 mm valant 2 µm. Taille réelle ?","12/3 × 2 = <b>8 µm</b>."),
 ("Une structure de 5 µm apparaît longue de 25 mm. Grossissement ?","25 mm = 25 000 µm ; 25 000/5 = <b>5 000×</b>."),
 ("Quelle méthode révèle le plus finement l’ultrastructure ?","Le <b>microscope électronique</b> ; l’observation requiert généralement un matériel préparé, non vivant."),
 ("Un document montre une coloration de Feulgen positive dans le noyau et témoin négatif. Que localise-t-elle ?","Elle indique la présence d’<b>ADN</b> dans la région nucléaire."),
 ("Un culot contient surtout des mitochondries mais quelques fragments de membranes. Est-il pur ?","Non ; c’est une fraction <b>enrichie</b> en mitochondries, pas une fraction pure."),
 ("Quel principe permet de distinguer différents pigments par chromatographie ?","Leur <b>répartition différente entre phase mobile et phase stationnaire</b> entraîne des déplacements différents."),
 ("Pourquoi comparer le signal d’un traceur à un témoin ?","Pour distinguer le signal lié au marqueur du bruit, d’un effet non spécifique ou d’une autre cause.")])
TECH=adapt(TECH,1,4,58)
CELL=extend(adapt(SVT_L2[0],2,6,59,slug="cellule-organisation"),
 sections=[("Organisation fonctionnelle","<p>Les ribosomes libres produisent de nombreuses protéines destinées au cytosol. Réticulum endoplasmique rugueux, Golgi et vésicules participent à la synthèse, la modification et l’acheminement de certaines protéines. Les mitochondries ont deux membranes ; leur membrane interne forme des crêtes. Les chloroplastes comportent des thylakoïdes. La membrane plasmique, la paroi et la grande vacuole ne remplissent pas la même fonction.</p>"),
 ("Électronographies et échelle","<p>Un organite est identifié à partir de plusieurs critères (membranes, forme, position, structures internes). L’épaisseur d'une membrane ou la taille d'un ribosome ne se mesure pas fiablement sur une simple image au microscope optique. Utiliser une échelle et distinguer l’observation du schéma de synthèse.</p>")],
 exercices=[("Une cellule de racine végétale contient mitochondries et noyau mais pas de chloroplastes visibles. Est-ce possible ?","Oui. De nombreuses racines ne sont pas chlorophylliennes ; les mitochondries assurent des fonctions énergétiques communes."),
 ("Un organite possède double membrane, crêtes internes et une taille d’environ 1 µm. Identifier et justifier.","Une <b>mitochondrie</b> : double membrane et replis internes caractéristiques (crêtes)."),
 ("Deux cellules ressemblent à des cellules eucaryotes ; A a une paroi cellulosique, B n’en a pas. Que conclure ?","A est compatible avec une cellule végétale, B peut être animale (mais l’absence apparente d’une paroi sur une coupe ne suffit pas à identifier avec certitude).")],
 formules=[("Réticulum rugueux et Golgi","Synthèse et maturation/tri de protéines destinées à certaines voies"),("Thylakoïdes","Membranes internes des chloroplastes")])
BACT=extend(adapt(SVT_L2[1],3,2,60),
 sections=[("Comparer sans surinterpréter","<p>Un schéma générique de bactérie et de virus permet de classer des structures. Le virus est une entité non cellulaire, parfois entourée d’une enveloppe lipidique ; son matériel génétique est ADN ou ARN. Le document peut montrer une capside ou une forme, mais ces caractères ne suffisent pas à déterminer une espèce précise. Aucun protocole de culture ou d’infection n’est proposé.</p>")],
 exercices=[("Une image schématique montre une cellule A de 2 µm et une particule virale B de 100 nm. Rapport des tailles ?","2 µm = 2 000 nm ; 2 000/100 = <b>20</b>. La taille seule n’est pas un critère d’identité."),
 ("Un tableau indique qu’une entité a ARN, capside et enveloppe mais pas de cytoplasme ni de ribosomes. Conclusion ?","Compatible avec un <b>virus enveloppé</b>. Cela ne permet pas de définir son espèce.")])
ECH=extend(adapt(SVT_L2[2],4,4,60,slug="echanges-cellulaires"),
 sections=[("Lire des données de dialyse","<p>Document fictif : un compartiment contient glucose et amidon, l’autre initialement de l’eau ; la membrane modèle est perméable à l’eau et au glucose mais pas à l’amidon. La présence ultérieure de glucose dans l’autre compartiment indique une diffusion de glucose. L’absence d’amidon à cet endroit est cohérente avec l’énoncé de perméabilité. En cas d’écart, vérifier l’intégrité du dispositif et les limites du test.</p>")],
 exercices=[("Une membrane modèle laisse passer le glucose, pas l’amidon. Au départ glucose et amidon sont d’un côté. Après échanges, glucose des deux côtés et amidon d’un seul : interpréter.","Le glucose a diffusé : <b>dialyse sélective</b>. L’amidon n’a pas traversé dans ce modèle."),
 ("Un fragment végétal passe de 12 g à 10,8 g. Variation relative, sens du flux net ?","(10,8−12)/12×100 = <b>−10 %</b> ; perte nette d’eau dans les conditions supposées."),
 ("À l'équilibre, un élève dit que plus aucune molécule d’eau ne traverse la membrane. Corriger.","Les molécules peuvent toujours passer dans les deux sens ; <b>flux net nul</b> signifie égalité des flux moyens, pas immobilité.")])
SYN=extend(adapt(SVT_L2[3],5,4,61,slug="synthese-proteines"),
 sections=[("Rôle des ARNt et phases de la traduction","<p>Lors de l’initiation, le ribosome s’assemble sur l’ARNm au codon de départ. Pendant l’élongation, les ARNt apportent les acides aminés associés à leurs anticodons ; la chaîne s’allonge par liaisons peptidiques. Lors de la terminaison, un codon STOP est reconnu par des facteurs de libération (pas un ARNt porteur d’un acide aminé). Les anticodons s’apparient de manière antiparallèle avec les codons. Un codon 5′–AUG–3′ peut s’apparier à l’anticodon 3′–UAC–5′.</p>")],
 exercices=[("Un brin codant fictif court est 5′–ATG GCT TAA–3′. ARN et traduction avec le code de la fiche ?","ARNm 5′–AUG GCU UAA–3′. Méthionine – alanine, puis arrêt."),
 ("Quel est l’anticodon (orientation 3′ vers 5′) complémentaire d’un codon 5′–GAA–3′ ?","<b>3′–CUU–5′</b>."),
 ("Distinguer réplication, transcription et traduction par leurs produits.","Réplication : ADN ; transcription : ARN ; traduction : chaîne polypeptidique. Les trois processus ne sont pas synonymes.")],
 formules=[("ARNt","Transport d’acide aminé et anticodon"),("Ribosome","Lit l’ARNm ; catalyse les liaisons peptidiques")])
caryotype=svg("Caryotype modèle normal et trisomie sur une paire",
'<text x="12" y="23" font-weight="bold">Modèle 2n = 4</text><text x="191" y="23" font-weight="bold">Modèle 2n + 1 = 5</text><g stroke="#3b5394" stroke-width="8" stroke-linecap="round"><path d="M37 50 L59 93 M59 50 L37 93 M86 50 L108 93 M108 50 L86 93"/><path d="M211 50 L233 93 M233 50 L211 93 M260 50 L282 93 M282 50 L260 93"/></g><g stroke="#a16207" stroke-width="8" stroke-linecap="round"><path d="M37 122 L53 151 M53 122 L37 151 M86 122 L102 151 M102 122 L86 151"/><path d="M211 122 L227 151 M227 122 L211 151 M260 122 L276 151 M276 122 L260 151 M309 122 L325 151 M325 122 L309 151"/></g><text x="25" y="112">Paire 1</text><text x="25" y="172">Paire 2</text><text x="191" y="112">Paire 1</text><text x="191" y="172">Paire 2 : 3 copies</text><text x="19" y="198">En métaphase : chaque X = 1 chromosome</text>',211)
DIV=extend(adapt(SVT_L2[4],6,6,62,slug="mitose"),
 sections=[("Lire un caryotype modèle",fig(caryotype,"Comparaison de modèles fictifs à deux paires. Chaque chromosome dupliqué est une unité composée de deux chromatides.")+"<p>Dans les espèces diploïdes, les chromosomes sont répartis en paires homologues dans les cellules somatiques typiques. Les autosomes sont distincts des chromosomes sexuels (gonosomes). Chez l’espèce humaine, la garniture somatique typique est 2n = 46, soit 44 autosomes et deux gonosomes. La formule décrit une garniture, non les caractéristiques complètes d’une personne.</p>"),
 ("Contrôles du cycle","<p>La division est régulée par des signaux internes et externes, dont la disponibilité de ressources, l’état de l’ADN et les signaux de croissance. Une cellule ne se divise pas automatiquement parce qu’un seul rapport de volumes change. Les documents permettent d'associer les étapes du cycle à la quantité d’ADN et à la morphologie chromosomique.</p>")],
 exercices=[("Une cellule modèle diploïde 2n = 8 est en métaphase. Combien d’autosomes si une paire de gonosomes est présente ?","<b>6 autosomes et 2 gonosomes</b> ; au total 8 chromosomes dupliqués."),
 ("Dans le schéma modèle 2n+1, anomalie ?","Une <b>trisomie</b> de la paire 2 du modèle, cinq chromosomes au lieu de quatre."),
 ("Une cellule forme une cloison au centre plutôt qu’un sillon périphérique au cours du partage cytoplasmique. Que suggère-t-on ?","Une cytocinèse de <b>cellule végétale</b>, où une plaque cellulaire se forme.")],
 formules=[("Autosome / gonosome","Chromosome non sexuel / chromosome sexuel"),("Garniture diploïde","Deux jeux chromosomiques homologues (2n)")])
respgraph=svg("Évolution fictive de la quantité de dioxygène dans une enceinte",
'<path d="M48 20 V155 H341" stroke="#334155" stroke-width="2" fill="none"/><text x="7" y="15">O₂ (mL)</text><text x="20" y="35">50</text><text x="20" y="95">40</text><text x="20" y="153">30</text><path d="M48 31 H332 M48 91 H332 M48 151 H332" stroke="#cbd5e1" stroke-dasharray="4 3"/><path d="M48 31 H321" stroke="#64748b" stroke-width="3"/><path d="M48 31 L321 121" stroke="#0f766e" stroke-width="3"/><g fill="#0f766e"><circle cx="48" cy="31" r="4"/><circle cx="139" cy="61" r="4"/><circle cx="230" cy="91" r="4"/><circle cx="321" cy="121" r="4"/></g><text x="240" y="24">Témoin</text><text x="177" y="72">Cellules vivantes</text><g text-anchor="middle"><text x="48" y="170">0</text><text x="139" y="170">5</text><text x="230" y="170">10</text><text x="321" y="170">15</text></g><text x="251" y="193">Temps (min)</text>',204)
atp=svg("Couplage énergétique par ATP",
'<rect x="14" y="18" width="145" height="43" rx="8" fill="#dcfce7"/><text x="28" y="37" font-weight="bold">Respiration</text><text x="28" y="53">Énergie libérée</text><path d="M86 63 V89 M80 82 L86 89 L92 82" stroke="#147d67" stroke-width="2" fill="none"/><rect x="15" y="92" width="145" height="52" rx="8" fill="#e0f2fe"/><text x="30" y="113">ADP + Pi</text><text x="30" y="132" font-weight="bold">→ ATP</text><path d="M160 118 H199 M192 112 L199 118 L192 124" stroke="#334155" stroke-width="2" fill="none"/><rect x="201" y="92" width="146" height="52" rx="8" fill="#ffedd5"/><text x="216" y="113">ATP → ADP + Pi</text><text x="216" y="132" font-weight="bold">Travail cellulaire</text><path d="M274 145 V182 H85 V145 M79 153 L85 145 L91 153" stroke="#334155" stroke-width="2" fill="none"/><text x="116" y="202">Recyclage de l’ADP</text><text x="201" y="36">Une partie dissipée</text><text x="201" y="53">sous forme de chaleur</text>',216)
RESP=adapt(make(7,"La libération d’énergie par la respiration","respiration",4,63,
["La respiration cellulaire aérobie utilise le dioxygène pour oxyder des nutriments ; l’oxydation complète du glucose fournit notamment CO₂ et H₂O.",
 "L’intensité respiratoire quantifie la consommation de dioxygène ou le rejet de CO₂ par unité de temps, souvent rapporté à une masse.",
 "Le quotient respiratoire (QR) est le rapport entre le volume de CO₂ produit et le volume de O₂ consommé dans les mêmes conditions.",
 "L’ATP assure un transfert temporaire d’énergie vers les activités cellulaires ; une partie de l’énergie est dissipée en chaleur."],
[("Bilan simplifié","C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + énergie"),("Intensité respiratoire","ΔV(O₂ consommé) / (masse × durée) ; ex. mL·g⁻¹·min⁻¹"),("Quotient respiratoire","QR = V(CO₂ rejeté) / V(O₂ consommé)"),("ATP","ADP + Pi ⇄ ATP ; sens direct : apport énergétique")],
["<b>Respiration cellulaire</b> : ensemble de transformations oxydatives libérant de l'énergie utilisable.","<b>Mitochondrie</b> : organite où se déroulent des étapes de la respiration des eucaryotes.","<b>Intensité respiratoire</b> : débit respiratoire rapporté à une référence clairement indiquée.","<b>ATP</b> : adénosine triphosphate ; intermédiaire énergétique."],
[("Mise en évidence sur documents",fig(respgraph,"Valeurs fictives : l’O₂ diminue en présence de cellules vivantes et reste stable dans le témoin.")+"<p>Une baisse de la quantité d’O₂ comparée au témoin indique une consommation nette dans le modèle. Le CO₂ produit et l’eau sont d’autres indicateurs. Les étapes simplifiées sont glycolyse dans le cytoplasme, oxydation des produits et cycle de Krebs dans la mitochondrie chez les eucaryotes, puis chaîne respiratoire et phosphorylation oxydative à la membrane interne. O₂ constitue l’accepteur final d’électrons dans la respiration aérobie.</p>"),
 ("Mesurer et comparer","<p>Dans le graphique, 50 mL au départ et 35 mL après 15 min donnent 15 mL consommés, soit 1 mL/min. Pour 2 g de cellules, IR = 0,5 mL·g⁻¹·min⁻¹. Le QR, à volumes comparables, est proche de 1 pour les glucides, souvent plus faible pour les lipides (vers 0,7) et autour de 0,8 pour les protéines, selon les conditions. Il ne suffit pas à lui seul à identifier précisément le mélange de substrats.</p>"),
 ("L’ATP et son devenir",fig(atp,"Schéma du recyclage ADP/ATP : énergie de respiration et utilisation cellulaire.")+"<p>L’énergie libérée permet la formation d’ATP à partir d’ADP et de phosphate inorganique. L’hydrolyse de l’ATP est couplée à certaines activités : transport actif, contraction et synthèse de molécules. L’ATP est renouvelé continuellement. Le rendement énergétique n’est pas constant dans toutes les cellules.</p>")],
[("Intensité et quotient","Un échantillon de 4 g consomme 24 mL O₂ et rejette 18 mL CO₂ en 12 min. IR = 24/(4×12) = <b>0,50 mL·g⁻¹·min⁻¹</b>. QR = 18/24 = <b>0,75</b>."),
 ("Comparaison sur données fictives","Deux échantillons de 2 g consomment respectivement 8 et 12 mL d’O₂ en 10 min. IR = 0,4 puis 0,6 mL·g⁻¹·min⁻¹ ; le second a une intensité plus forte dans les conditions du document.")],
["Relever la masse, la durée et les volumes.","Calculer IR et QR dans les conditions du document.","Comparer un témoin et préciser ce que les données démontrent."],
["Confondre respiration cellulaire et seule ventilation pulmonaire.","Confondre IR avec QR ; le QR est sans unité.","Présenter l’ATP comme une réserve durable ou un rendement fixe."],
[("Équilibrer le bilan de l’oxydation complète du glucose.","C₆H₁₂O₆ + 6 O₂ → <b>6 CO₂ + 6 H₂O</b> et énergie."),
 ("3 g de cellules consomment 9 mL O₂ en 6 min. IR ?","9/(3×6) = <b>0,50 mL·g⁻¹·min⁻¹</b>."),
 ("V(O₂)=20 mL, V(CO₂)=14 mL, mêmes conditions. QR et interprétation ?","QR = 14/20 = <b>0,70</b>, compatible avec une contribution importante de lipides (pas une preuve unique du substrat)."),
 ("Dans le graphique fictif, combien d’O₂ est consommé après 10 min et quel débit ?","50−40 = <b>10 mL</b>, débit moyen = <b>1 mL/min</b>."),
 ("Où s’effectue la glycolyse, puis les principales étapes mitochondriales ?","Glycolyse : cytoplasme ; oxydation mitochondriale de produits, cycle de Krebs et chaîne respiratoire dans la mitochondrie."),
 ("Pourquoi la quantité d’ATP doit-elle être régénérée ?","L’ATP est utilisé et hydrolysé continuellement ; l’ADP et Pi obtenus peuvent être réutilisés pour former de l’ATP."),
 ("Un échantillon A de 1 g consomme 12 mL O₂ en 10 min, B de 3 g consomme 18 mL en 10 min. Lequel a la plus forte IR massique ?","A = 1,2 mL·g⁻¹·min⁻¹, B = 0,6 ; <b>A</b>, même si B consomme plus de volume total.")]),7,4,63)
ferm=svg("Comparaison simplifiée respiration et fermentation",
'<rect x="115" y="12" width="130" height="32" fill="#e0f2fe" rx="7"/><text x="147" y="33" font-weight="bold">Glucose</text><path d="M180 44 V66 H90 V85 M180 66 H270 V85" stroke="#334155" stroke-width="2" fill="none"/><rect x="12" y="85" width="156" height="110" rx="8" fill="#dcfce7"/><text x="24" y="105" font-weight="bold">Respiration aérobie</text><text x="24" y="126">O₂ utilisé</text><text x="24" y="147">CO₂ + H₂O</text><text x="24" y="170">Beaucoup plus d’ATP</text><text x="24" y="186">par glucose</text><rect x="192" y="85" width="156" height="110" rx="8" fill="#ffedd5"/><text x="204" y="105" font-weight="bold">Fermentation</text><text x="204" y="126">O₂ non requis</text><text x="204" y="147">Produits organiques</text><text x="204" y="170">2 ATP nets*</text><text x="204" y="186">* voies usuelles</text>',207)
FERM=adapt(make(8,"La libération d’énergie par la fermentation","fermentation",2,64,
["Les fermentations alcoolique et lactique scolaires tirent de l’énergie du glucose sans utiliser O₂ comme accepteur final.",
 "Ces voies usuelles renouvellent le NAD⁺ nécessaire à la glycolyse ; le bilan net est de deux ATP par glucose.",
 "La fermentation alcoolique produit éthanol et CO₂ ; la fermentation lactique produit du lactate. Le terme fermentation acétique est historique, car cette transformation est en réalité une oxydation aérobie."],
[("Fermentation alcoolique","C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂"),("Fermentation lactique","Glucose → 2 lactates (bilan simplifié)"),("Bilan énergétique usuel","2 ATP nets / glucose (alcoolique ou lactique)"),("Aérobiose / anaérobiose","Présence / absence de dioxygène disponible"),("Comparaison","Respiration complète : rendement en ATP bien supérieur")],
["<b>Fermentation</b> : transformation métabolique avec production de composés organiques réduits.","<b>Ferment</b> : terme historique associé à des organismes ou agents de transformation.","<b>Lactate</b> : produit de la voie lactique.","<b>NAD⁺</b> : coenzyme intervenant dans les transferts d’électrons."],
[("Exploiter des observations","<p>Dans un document fictif, le glucose diminue et du CO₂ et de l’éthanol apparaissent dans le milieu A ; le témoin ne montre pas ces variations. Ce résultat est compatible avec la fermentation alcoolique. L'étude se limite à des données fournies sans culture ni protocole d’amplification.</p>"),
 ("Diversité des transformations","<p>La voie lactique forme du lactate ; la voie alcoolique produit éthanol et CO₂. Les transformations dites butyriques peuvent donner du butyrate et d’autres produits, selon la voie. La transformation acétique utilise généralement O₂ et transforme l’éthanol en acide acétique : malgré son nom traditionnel, ce n’est pas une fermentation anaérobie au sens biochimique strict. Le lait fermenté et les produits céréaliers illustrent des transformations alimentaires étudiées sur documents.</p>"),
 ("Comparaison énergétique",fig(ferm,"Deux modes d’exploitation énergétique du glucose. Les 2 ATP nets s’appliquent aux voies alcoolique et lactique usuelles.")+"<p>Dans les deux cas, la glycolyse produit une petite quantité d’ATP. Une respiration aérobie complète permet d’en produire beaucoup plus. La fermentation conserve une partie de l’énergie chimique dans ses produits organiques ; elle n’équivaut donc pas à une combustion complète. Le rendement varie selon le système ; éviter des valeurs universelles pour toutes les fermentations.</p>")],
[("Bilan simplifié","D'après l’équation alcoolique, une mole de glucose correspond à deux moles de CO₂ et deux moles d’éthanol dans le bilan théorique. Ce raisonnement est stœchiométrique, non une instruction de production."),
 ("Comparer les rendements","Pour trois molécules de glucose employées par la voie lactique usuelle, 3×2 = <b>6 ATP nets</b> (comptage moléculaire). La respiration aérobie fournit davantage.")],
["Identifier produits, substrat et présence ou absence de dioxygène dans le document.","Comparer les produits du bilan et l’ATP.","Nommer la transformation en tenant compte des exceptions de vocabulaire."],
["Dire que toute transformation appelée fermentation est anaérobie.","Confondre lactate et éthanol.","Assimiler fermentation et combustion complète."],
[("Quels produits caractérisent le bilan alcoolique scolaire ?","<b>Éthanol et CO₂</b>."),
 ("Quel produit caractérise la voie lactique ?","<b>Lactate</b>."),
 ("Dans le modèle de glycolyse suivi d’une fermentation alcoolique, combien d’ATP nets par trois glucoses ?","3×2 = <b>6 ATP nets</b>."),
 ("Quel processus extrait généralement plus d’énergie utilisable d’un glucose, respiration complète ou fermentation lactique ?","<b>Respiration aérobie complète</b> ; la voie lactique garde de l’énergie dans le lactate."),
 ("Pourquoi parler de particularité pour la « fermentation acétique » ?","Elle correspond généralement à une oxydation de l’éthanol nécessitant O₂ : le terme fermentation est traditionnel."),
 ("Un document fictif indique disparition du glucose et apparition du lactate, sans consommation d’O₂. Quelle voie est compatible ?","<b>Fermentation lactique</b> ; le résultat est compatible, mais seul un dossier complémentaire établirait le mécanisme précis."),
 ("Le témoin sans activité métabolique garde une quantité de glucose stable alors qu’un échantillon la fait diminuer. Que conclure ?","La différence soutient une consommation de glucose liée à l’activité de l’échantillon, si les autres conditions sont identiques.")]),8,2,64)
GEO=extend(adapt(SVT_L2[7],9,2,65),
 sections=[("Exemple sénégalais","<p>Au Sénégal, l’interprétation du bassin sédimentaire à l’ouest et du socle ancien à l’est fait appel à la pétrographie, à la stratigraphie et à la cartographie. Une formation rocheuse observée en affleurement ne représente toutefois pas l’ensemble du sous-sol régional. Les géologues confrontent plusieurs indices.</p>")],
 exercices=[("Une roche contient des cristaux visibles et des couches voisines contiennent des fossiles. Deux disciplines utiles ?","<b>Pétrographie</b> pour la roche, <b>paléontologie et stratigraphie</b> pour les couches et leur histoire."),
 ("Un affleurement est masqué par du sable sur une carte. Peut-on dire que la roche sous-jacente n’existe pas ?","Non : l’absence d’affleurement ne prouve pas l'absence de roche. D’autres documents sont nécessaires.")])
GEO["source"]+=' <a href="https://energie-mines.gouv.sn/geologie/">Ministère, géologie du Sénégal</a>.'
RESS=extend(adapt(SVT_L2[8],10,4,65),
 sections=[("Distinguer indices, ressources et réserves","<p>Un indice signale la présence possible d’une substance. Une ressource correspond à une concentration évaluée selon des données géologiques. Une réserve exploitable tient aussi compte de critères économiques, techniques et réglementaires. Les cartes des ressources ne sont donc pas des cartes des exploitations actives.</p>")],
 exercices=[("Associer zircon littoral, phosphates, calcaire à trois usages possibles.","Zircon : matériaux céramiques ou réfractaires ; phosphates : engrais ; calcaire : ciment (usages possibles)."),
 ("Dans un modèle de nappe, recharge = 900 unités/an, prélèvements = 700, sorties naturelles = 250. Solde ?","900−700−250 = <b>−50 unités/an</b>. Les sorties naturelles comptent aussi."),
 ("Pourquoi une carte géologique et des mesures de qualité de l’eau sont-elles complémentaires ?","La première renseigne la structure et les formations ; les mesures permettent d’évaluer la qualité réelle de l’eau. Ni l’une ni l’autre ne suffit seule.")])
SVT_S1=[TECH,CELL,BACT,ECH,SYN,DIV,RESP,FERM,GEO,RESS]

# Plan d’intégration : les slugs historiques non canoniques restent accessibles.
# Générer des compléments depuis SVT_ALL (sans les compter dans le programme S1).
LEGACY_S1_MAP={
"cellule-organisation":"cellule-organisation",
"echanges-cellulaires":"echanges-cellulaires",
"constituants-matiere-vivante":"cellule-organisation (complément de chimie du vivant)",
"enzymes":"respiration (complément transversal, enzymes)",
"mitose":"mitose",
"support-information-genetique":"synthese-proteines",
"synthese-proteines":"synthese-proteines",
"digestion":"hors programme S1 ; conserver comme complément",
"respiration-fermentations":"respiration + fermentation (ancien portail combiné)",
"photosynthese":"hors programme S1 ; conserver comme complément",
"structure-globe":"introduction-geologie (complément)",
"tectonique-plaques":"introduction-geologie (complément)",
"volcanisme":"introduction-geologie (complément)",
"seismes":"introduction-geologie (complément)",
"roches-magmatiques":"introduction-geologie (complément)",
"roches-metamorphiques":"introduction-geologie (complément)",
"deformations-roches":"introduction-geologie (complément)",
"chronologie-geologie":"introduction-geologie (complément)",
}
