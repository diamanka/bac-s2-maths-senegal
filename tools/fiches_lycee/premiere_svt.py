# -*- coding: utf-8 -*-
# Première S1 et S2 : SVT. Liste de chapitres fournie par Ousmane (programme officiel de Première).
# Fiches rédigées par nous, en nos mots. Contenu de base ; la série S2 est plus approfondie.
from .modele import hl, dt

SRC = ("Liste des chapitres : programme de SVT de Première (Sénégal), transmis par Ousmane. "
       "Fiche rédigée par une IA, non officielle : à faire relire par un professeur. "
       "La série S2 est plus approfondie que la S1 ; la fiche peut être complétée.")

def mks(num, titre, ico, c1, c2, slug, domaine, retenir, formules, vocab, sections, exemples, methode, pieges, exercices):
    return dict(slug=slug, titre=f"{domaine} · {titre}", ico=ico, c1=c1, c2=c2,
                niveau="Première", sous=f"Fiche leçon · Première · SVT · Chapitre {num}", source=SRC,
                retenir=retenir, formules=formules, vocab=vocab, sections=sections, exemples=exemples,
                methode=methode, pieges=pieges, exercices=exercices)

B = "Biologie"
G = "Géologie"
GB1, GB2 = "#1e8449", "#58d68d"   # biologie (vert)
GG1, GG2 = "#7e5109", "#f0b27a"   # géologie (brun)

SVT1 = mks(1, "Organisation structurale et ultrastructurale de la cellule", "🔬", GB1, GB2, "cellule-organisation", B,
    retenir=[
        "La cellule est l’unité structurale et fonctionnelle du vivant.",
        "Une cellule procaryote n’a pas de noyau délimité (bactéries) ; une cellule eucaryote en a un (animaux, végétaux, champignons).",
        "Les cellules végétales et animales sont eucaryotes. Une cellule de feuille chlorophyllienne possède généralement une paroi, des chloroplastes et une grande vacuole ; une cellule animale typique n’a ni paroi cellulosique ni chloroplaste.",
    ],
    formules=[[dt("Idée clé"), hl("Les cellules animales et végétales partagent membrane, cytoplasme, noyau et nombreux organites ; la paroi et les chloroplastes caractérisent les cellules végétales chlorophylliennes.")]],
    vocab=["<b>Ultrastructure</b> : structure visible au microscope électronique.", "<b>Membrane plasmique</b> : enveloppe qui sépare la cellule de son milieu.", "<b>Cytoplasme</b> : ensemble du contenu de la cellule hors noyau."],
    sections=[
        ("Cellule eucaryote", "<p>Le noyau contient l’ADN. Le cytoplasme abrite les organites : mitochondries (respiration), réticulum endoplasmique et appareil de Golgi (fabrication et tri des protéines), ribosomes (synthèse des protéines).</p>"),
        ("Procaryotes et eucaryotes", "<p>Chez une bactérie typique, l’ADN est regroupé dans une région appelée nucléoïde, sans enveloppe nucléaire ; elle possède des ribosomes mais pas les organites membranaires typiques des eucaryotes. La paroi bactérienne, lorsqu’elle existe, diffère de la paroi végétale.</p>"),
    ],
    exemples=[("Exemple : comparer deux cellules", "<p>Une cellule de feuille chlorophyllienne possède des chloroplastes : elle peut réaliser la photosynthèse. Une cellule musculaire ne possède pas de chloroplastes, mais beaucoup de mitochondries pour fournir l’énergie nécessaire à la contraction.</p>")],
    methode=["Repérer si la cellule a un noyau délimité.", "Rechercher une paroi cellulosique et, dans une cellule chlorophyllienne, des chloroplastes et une grande vacuole ; aucune structure isolée ne suffit toujours à identifier une cellule.", "Relier chaque organite à sa fonction."],
    pieges=["Confondre paroi (végétaux) et membrane plasmique (tous).", "Dire qu’une bactérie a un noyau."],
    exercices=[
        ("Citer trois structures caractéristiques d’une cellule de feuille chlorophyllienne par comparaison avec une cellule animale typique.", "La paroi cellulosique (qui n’est pas un organite), les chloroplastes et la grande vacuole centrale. Toutes les cellules végétales ne sont pas chlorophylliennes."),
        ("Quelle est la différence essentielle entre une bactérie et une cellule animale ?", "La bactérie est procaryote : son ADN n’est pas dans un noyau délimité."),
        ("Une micrographie montre une membrane plasmique, un noyau et des mitochondries. Peut-on affirmer que la cellule est animale ?", "Non. Ces éléments sont aussi présents dans de nombreuses cellules végétales eucaryotes. Il faut d’autres indices : paroi, chloroplastes, vacuole, contexte du tissu."),
        ("Dans un modèle où une cellule animale mesure 20 µm et une bactérie 2 µm, calcule le rapport de leurs tailles. Ce rapport permet-il d'identifier à lui seul ces cellules ?", "20 ÷ 2 = 10. La cellule animale du modèle est dix fois plus grande ; la taille seule ne suffit pas, et les valeurs sont illustratives."),
        ("Pourquoi une cellule de racine végétale peut-elle ne pas contenir de chloroplastes alors qu’une cellule de feuille en possède ?", "Les organites dépendent de la fonction et de la différenciation. Les cellules de feuille chlorophylliennes photosynthétisent ; de nombreuses cellules de racine ne sont pas photosynthétiques."),
    ])

# Le modèle est ciblé sur les cellules typiques ; les dessins ne sont pas à l’échelle.
SVT1["exo_anchor"] = True
SVT1["repere_title"] = "Repères structuraux"
SVT1["repere_columns"] = ["Notion", "À retenir"]
SVT1["extra_css"] = ":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#b4e8ca}:root[data-theme='dark'] summary{color:#86e1d3}"
SVT1["source"] += ' Référence complémentaire : <a href="https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells">OpenStax Biology 2e (cellules eucaryotes)</a>.'

SVT2 = mks(2, "Les échanges cellulaires", "💧", GB1, GB2, "echanges-cellulaires", B,
    retenir=[
        "L’osmose est le passage de l’eau à travers une membrane semi-perméable, du milieu le moins concentré vers le plus concentré.",
        "La diffusion simple est le passage libre de petites molécules, du milieu le plus concentré vers le moins concentré.",
        "Le transport actif consomme de l’énergie (ATP) pour faire passer des substances contre leur gradient de concentration.",
    ],
    formules=[[dt("Sens de l’osmose"), hl("eau : milieu hypotonique → milieu hypertonique")]],
    vocab=["<b>Osmose</b> : diffusion de l’eau à travers une membrane.", "<b>Endocytose</b> : entrée de matière dans la cellule par invagination de la membrane.", "<b>Exocytose</b> : sortie de matière par fusion de vésicules avec la membrane."],
    sections=[
        ("Transport passif", "<p>Le transport passif ne demande pas d’énergie : diffusion simple et osmose suivent le gradient de concentration.</p>"),
        ("Transport actif et transfert en masse", "<p>Les pompes membranaires utilisent l’ATP. L’endocytose et l’exocytose transportent de grosses molécules ou des particules à l’aide de vésicules.</p>"),
    ],
    exemples=[("Exemple : globule rouge", "<p>Placé dans l’eau pure (milieu hypotonique), le globule rouge gonfle et peut éclater. Dans une solution très salée (hypertonique), il perd de l’eau et se ratatine.</p>")],
    methode=["Comparer les concentrations de part et d’autre de la membrane.", "Déterminer le sens de déplacement de l’eau ou de la substance.", "Dire si l’énergie est nécessaire (transport actif) ou non."],
    pieges=["Confondre osmose (eau) et diffusion (soluté).", "Oublier que le transport actif consomme de l’ATP."],
    exercices=[
        ("Une cellule végétale placée dans une solution très salée se plasmolyse. Que s’est-il passé ?", "L’eau est sortie de la cellule vers le milieu plus concentré : la membrane se décolle de la paroi."),
        ("Quel mode de transport utilise de l’énergie : la diffusion simple ou la pompe à sodium ?", "La pompe à sodium, un transport actif."),
    ])

SVT3 = mks(3, "Les constituants chimiques de la matière vivante", "🧬", GB1, GB2, "constituants-matiere-vivante", B,
    retenir=[
        "L’eau est le constituant le plus abondant de la cellule ; elle sert de solvant et intervient dans les réactions.",
        "Les glucides (sucres) fournissent l’énergie ; les lipides stockent l’énergie et forment les membranes ; les protides (protéines) ont un rôle de structure et de catalyse.",
        "Les acides nucléiques (ADN, ARN) portent l’information génétique.",
    ],
    formules=[[dt("Protéine"), hl("chaîne d’acides aminés liés par des liaisons peptidiques")]],
    vocab=["<b>Sels minéraux</b> : ions indispensables (Na⁺, K⁺, Ca²⁺…).", "<b>Acide aminé</b> : brique élémentaire des protéines.", "<b>Nucléotide</b> : brique élémentaire des acides nucléiques."],
    sections=[
        ("Macromolécules", "<p>Les grandes molécules sont formées par l’assemblage de petites unités : acides aminés pour les protéines, nucléotides pour les acides nucléiques, oses pour les glucides.</p>"),
        ("Rôle biologique", "<p>Chaque famille a un rôle précis, et le vivant dépend de leur équilibre : l’eau et les sels maintiennent le milieu intérieur.</p>"),
    ],
    exemples=[("Exemple : le glucose", "<p>Le glucose est un ose qui fournit l’énergie nécessaire à la respiration cellulaire. Le glycogène, polymère de glucose, est la réserve énergétique du foie et des muscles.</p>")],
    methode=["Identifier la famille de la molécule.", "Relier sa structure (unités assemblées) à sa fonction."],
    pieges=["Confondre glucides et lipides comme réserve (les deux stockent de l’énergie mais différemment).", "Oublier que les protéines sont formées d’acides aminés."],
    exercices=[
        ("Quel constituant fournit surtout l’énergie rapidement à la cellule ?", "Les glucides."),
        ("Quelle est la brique élémentaire d’une protéine ?", "L’acide aminé."),
    ])

SVT4 = mks(4, "Les enzymes et la catalyse enzymatique", "⚗️", GB1, GB2, "enzymes", B,
    retenir=[
        "Une enzyme est une protéine catalyseur : elle accélère une réaction sans être consommée.",
        "Chaque enzyme est spécifique d’un substrat : c’est le modèle clé-serrure ou modèle de l’ajustement induit.",
        "L’activité enzymatique dépend de la température et du pH ; au-delà d’une valeur optimale, l’enzyme se dénature.",
    ],
    formules=[[dt("Schéma"), hl("Enzyme + Substrat ⇌ Complexe enzyme-substrat → Enzyme + Produit")]],
    vocab=["<b>Site actif</b> : région de l’enzyme qui fixe le substrat.", "<b>Dénaturation</b> : perte de la forme tridimensionnelle, donc de l’activité.", "<b>Vitesse de réaction</b> : quantité de produit formé par unité de temps."],
    sections=[
        ("Principe de la catalyse", "<p>L’enzyme se fixe sur le substrat au niveau de son site actif, forme un complexe, puis libère le produit. Elle est réutilisée.</p>"),
        ("Facteurs d’activité", "<p>La vitesse augmente avec la concentration du substrat jusqu’à saturation. La température et le pH agissent sur la forme de l’enzyme : chacun a une valeur optimale.</p>"),
    ],
    exemples=[("Exemple : l’amylase salivaire", "<p>L’amylase coupe l’amidon en sucres simples dans la bouche. À basse température ou à pH très acide, son activité chute fortement.</p>")],
    methode=["Identifier l’enzyme et son substrat.", "Interpréter une courbe : plateau = saturation, pic = optimum."],
    pieges=["Dire que l’enzyme est consommée par la réaction.", "Oublier que la dénaturation est irréversible au-delà d’un seuil."],
    exercices=[
        ("Pourquoi une enzyme n’agit-elle que sur un seul type de substrat ?", "Parce que son site actif a une forme complémentaire de ce substrat."),
        ("Que se passe-t-il à 80 °C pour une enzyme humaine ?", "L’enzyme est dénaturée et perd son activité."),
    ])

SVT5 = mks(5, "La division cellulaire : la mitose", "🧫", GB1, GB2, "mitose", B,
    retenir=[
        "La mitose produit deux cellules filles identiques à la cellule mère, avec le même nombre de chromosomes.",
        "Elle comporte quatre phases : prophase, métaphase, anaphase, télophase.",
        "Elle assure la croissance, le renouvellement et la réparation des tissus.",
    ],
    formules=[[dt("Bilan"), hl("1 cellule (2n) → 2 cellules filles (2n)")]],
    vocab=["<b>Chromatide</b> : moitié d’un chromosome dupliqué.", "<b>Centromère</b> : point d’attache des deux chromatides.", "<b>Fuseau</b> : structure qui sépare les chromatides."],
    sections=[
        ("Les phases", "<p>En prophase, les chromosomes se condensent. En métaphase, ils s’alignent au centre. En anaphase, les chromatides sœurs se séparent. En télophase, deux noyaux se reforment.</p>"),
        ("Importance", "<p>La mitose garantit que chaque cellule fille reçoit la même information génétique que la cellule mère.</p>"),
    ],
    exemples=[("Exemple : la peau", "<p>Les cellules de la peau se divisent par mitose pour remplacer les cellules mortes et cicatriser une plaie.</p>")],
    methode=["Repérer la phase grâce à la position des chromosomes.", "Vérifier que les cellules filles ont le même nombre de chromosomes."],
    pieges=["Confondre chromosome et chromatide.", "Dire que la mitose crée de la diversité génétique (ce n’est pas le cas)."],
    exercices=[
        ("Une cellule à 2n = 8 chromosomes se divise par mitose. Combien de chromosomes ont les cellules filles ?", "8 chromosomes chacune."),
        ("Dans quelle phase les chromatides sœurs se séparent-elles ?", "En anaphase."),
    ])

SVT6 = mks(6, "Le support de l’information génétique", "🧬", GB1, GB2, "support-information-genetique", B,
    retenir=[
        "L’ADN est une double hélice formée de deux brins de nucléotides complémentaires (A–T, G–C).",
        "Les chromosomes sont des ADN condensés associés à des protéines (histones).",
        "La réplication est semi-conservative : chaque nouvelle molécule garde un brin ancien et un brin neuf.",
    ],
    formules=[[dt("Complémentarité"), hl("A–T et G–C")]],
    vocab=["<b>Nucléotide</b> : base azotée + sucre + phosphate.", "<b>Réplication</b> : copie de l’ADN avant la division.", "<b>Semi-conservative</b> : un brin ancien conservé par molécule."],
    sections=[
        ("Structure de l’ADN", "<p>Les deux brins sont antiparallèles et unis par des liaisons hydrogène entre les bases complémentaires.</p>"),
        ("Réplication", "<p>L’hélicase ouvre la double hélice, la polymérase ajoute des nucléotides complémentaires sur chaque brin. On obtient deux molécules identiques.</p>"),
    ],
    exemples=[("Exemple : brin matrice", "<p>Si un brin porte la séquence A–T–G–C, le brin complémentaire porte T–A–C–G.</p>")],
    methode=["Appliquer la règle A–T, G–C pour trouver le brin complémentaire.", "Identifier le brin ancien et le brin neuf après réplication."],
    pieges=["Oublier que les brins sont antiparallèles.", "Confondre ADN et chromosome."],
    exercices=[
        ("Le brin A–C–G–T a pour complémentaire quelle séquence ?", "T–G–C–A."),
        ("Pourquoi dit-on que la réplication est semi-conservative ?", "Chaque molécule fille garde un brin de la molécule mère et reçoit un brin neuf."),
    ])

SVT7 = mks(7, "L’expression de l’information génétique : la synthèse des protéines", "🧩", GB1, GB2, "synthese-proteines", B,
    retenir=[
        "La transcription copie un gène de l’ADN en ARN messager dans le noyau.",
        "La traduction lit l’ARN messager par codons (3 bases) au niveau des ribosomes et assemble les acides aminés.",
        "Le code génétique est universel : un codon correspond à un seul acide aminé.",
    ],
    formules=[[dt("Chaîne"), hl("ADN → ARN messager → protéine")]],
    vocab=["<b>Codon</b> : triplet de bases de l’ARNm.", "<b>Anticodon</b> : triplet porté par l’ARN de transfert.", "<b>Codon stop</b> : signal de fin de traduction."],
    sections=[
        ("Transcription", "<p>L’ARN polymérase synthétise l’ARN messager en utilisant le brin matrice de l’ADN. L’uracile (U) remplace la thymine (T).</p>"),
        ("Traduction", "<p>Dans le ribosome, chaque ARN de transfert apporte un acide aminé correspondant au codon lu. La chaîne s’allonge jusqu’au codon stop.</p>"),
    ],
    exemples=[("Exemple : codon AUG", "<p>Le codon AUG code pour la méthionine et sert de codon d’initiation.</p>")],
    methode=["Transcrire l’ADN en remplaçant T par U.", "Découper l’ARNm en codons, puis traduire grâce au tableau du code génétique."],
    pieges=["Oublier de remplacer T par U.", "Lire l’ARN par deux bases au lieu de trois."],
    exercices=[
        ("Quelle est la séquence d’ARNm issue du brin ADN matrice T–A–C ?", "A–U–G."),
        ("Combien de bases compte un codon ?", "Trois."),
    ])

SVT8 = mks(8, "Les besoins nutritifs et la digestion des aliments", "🍽️", GB1, GB2, "digestion", B,
    retenir=[
        "Les aliments sont transformés en nutriments simples (glucose, acides aminés, acides gras) par la digestion.",
        "La digestion combine des transformations mécaniques (mastication, péristaltisme) et chimiques (enzymes).",
        "L’absorption a lieu surtout dans l’intestin grêle, grâce à ses villosités.",
    ],
    formules=[[dt("Transformations"), hl("amidon → maltose → glucose ; protéines → acides aminés ; lipides → acides gras + glycérol")]],
    vocab=["<b>Bol alimentaire</b> : aliment broyé et mélangé à la salive.", "<b>Villosités</b> : replis de la muqueuse intestinale qui augmentent la surface d’absorption.", "<b>Chyle</b> : liquide riche en lipides absorbés par les vaisseaux lymphatiques."],
    sections=[
        ("Digestion", "<p>La bouche commence la digestion de l’amidon. L’estomac transforme les protéines grâce à l’acide et à la pepsine. L’intestin grêle reçoit les sucs pancréatique et biliaire.</p>"),
        ("Absorption", "<p>Les nutriments traversent la paroi intestinale : les sucres et acides aminés vont dans le sang, les acides gras dans la lymphe.</p>"),
    ],
    exemples=[("Exemple : l’amidon", "<p>L’amidon est attaqué par l’amylase salivaire puis pancréatique, puis le maltose est coupé en glucose par des enzymes de la paroi de l’intestin.</p>")],
    methode=["Suivre le trajet de l’aliment, organe par organe.", "Pour chaque organe, dire s’il y a transformation mécanique, chimique ou absorption."],
    pieges=["Dire que l’absorption se fait surtout dans l’estomac.", "Oublier le rôle des villosités dans la surface d’échange."],
    exercices=[
        ("Où a lieu la majeure partie de l’absorption des nutriments ?", "Dans l’intestin grêle."),
        ("Quel est le produit final de la digestion de l’amidon ?", "Le glucose."),
    ])

SVT9 = mks(9, "La respiration et les fermentations", "🔥", GB1, GB2, "respiration-fermentations", B,
    retenir=[
        "La respiration cellulaire dégrade le glucose en présence de dioxygène et libère l’énergie sous forme d’ATP.",
        "Elle comporte la glycolyse (cytoplasme), le cycle de Krebs et la chaîne respiratoire (mitochondrie).",
        "En l’absence d’oxygène, la fermentation (lactique ou alcoolique) produit beaucoup moins d’ATP.",
    ],
    formules=[[dt("Bilan"), hl("C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + énergie (ATP)")]],
    vocab=["<b>Glycolyse</b> : dégradation du glucose en pyruvate dans le cytoplasme.", "<b>Chaîne respiratoire</b> : transfert d’électrons qui produit l’ATP avec le dioxygène.", "<b>Fermentation</b> : dégradation sans dioxygène."],
    sections=[
        ("Respiration", "<p>Le glucose est dégradé complètement en CO₂ et H₂O. La chaîne respiratoire, dans la membrane interne des mitochondries, utilise l’O₂ comme accepteur final d’électrons.</p>"),
        ("Fermentations", "<p>Sans O₂, le pyruvate est transformé en acide lactique (muscle) ou en éthanol et CO₂ (levure). L’ATP produit est beaucoup plus faible.</p>"),
    ],
    exemples=[("Exemple : effort intense", "<p>Lors d’un sprint, les muscles manquent d’oxygène : ils fermentent et produisent de l’acide lactique, responsable de la fatigue.</p>")],
    methode=["Écrire le bilan global de la respiration.", "Dire quel est l’accepteur final d’électrons (O₂ ou non)."],
    pieges=["Confondre respiration (avec O₂) et fermentation (sans O₂).", "Dire que la photosynthèse est une respiration."],
    exercices=[
        ("Quel est le produit final de la fermentation lactique ?", "L’acide lactique."),
        ("Où se déroule la chaîne respiratoire chez les eucaryotes ?", "Dans la membrane interne des mitochondries."),
    ])

SVT10 = mks(10, "La photosynthèse", "🌿", GB1, GB2, "photosynthese", B,
    retenir=[
        "La photosynthèse transforme l’énergie lumineuse en énergie chimique dans la matière organique, dans les chloroplastes.",
        "Phase claire : la lumière est captée et de l’O₂ est libéré, avec production d’ATP et de NADPH.",
        "Phase sombre (cycle de Calvin) : le CO₂ est fixé et transformé en glucides grâce à l’ATP et au NADPH.",
    ],
    formules=[[dt("Bilan"), hl("6 CO₂ + 6 H₂O + énergie lumineuse → C₆H₁₂O₆ + 6 O₂")]],
    vocab=["<b>Chloroplaste</b> : organite qui réalise la photosynthèse.", "<b>Chlorophylle</b> : pigment qui capte la lumière.", "<b>Cycle de Calvin</b> : phase sombre qui fixe le CO₂."],
    sections=[
        ("Phase claire", "<p>Dans les thylakoïdes, la chlorophylle absorbe la lumière. L’eau est décomposée, ce qui libère du dioxygène et fournit des électrons.</p>"),
        ("Phase sombre", "<p>Dans le stroma, le CO₂ est fixé sur un composé à cinq carbones. Les glucides formés servent à la plante pour croître et stocker de l’énergie.</p>"),
    ],
    exemples=[("Exemple : feuille à l’ombre", "<p>À faible lumière, la photosynthèse ralentit : la production de matière organique diminue.</p>")],
    methode=["Identifier les réactifs et produits du bilan.", "Rattacher chaque étape à sa phase (claire ou sombre)."],
    pieges=["Dire que la plante produit du CO₂.", "Oublier que l’O₂ rejeté vient de la décomposition de l’eau."],
    exercices=[
        ("Quel gaz est libéré pendant la phase claire ?", "Le dioxygène (O₂)."),
        ("Où se déroule le cycle de Calvin ?", "Dans le stroma du chloroplaste."),
    ])

GEO1 = mks(11, "Structure et composition du globe terrestre", "🌍", GG1, GG2, "structure-globe", G,
    retenir=[
        "Le globe est formé de couches concentriques : croûte, manteau, noyau (externe liquide, interne solide).",
        "La sismologie étudie les ondes sismiques : les ondes P traversent liquides et solides, les ondes S ne traversent pas les liquides.",
        "La croûte océanique est plus dense et plus fine que la croûte continentale.",
    ],
    formules=[[dt("Ondes"), hl("ondes P (compression) plus rapides que les ondes S (cisaillement)")]],
    vocab=["<b>Discontinuité de Mohorovičić (Moho)</b> : limite croûte–manteau.", "<b>Lithosphère</b> : croûte et manteau supérieur rigide.", "<b>Asthénosphère</b> : couche du manteau plus ductile."],
    sections=[
        ("Enveloppes internes", "<p>La croûte est la couche superficielle. Le manteau, très épais, est formé de roches solides mais capables de fluer lentement. Le noyau externe est liquide, le noyau interne solide.</p>"),
        ("Ondes sismiques", "<p>Les ondes sismiques enregistrées à la surface permettent de déduire la structure interne : leur vitesse change brusquement aux discontinuités, et les ondes S disparaissent sous le noyau externe.</p>"),
    ],
    exemples=[("Exemple : zone d’ombre S", "<p>Les ondes S ne sont pas enregistrées dans une zone située de l’autre côté de la Terre : elles ne traversent pas le noyau externe liquide.</p>")],
    methode=["Nommer les couches du centre vers la surface.", "Relier chaque observation sismique à une propriété de la couche."],
    pieges=["Confondre lithosphère et croûte.", "Dire que les ondes S traversent le noyau externe."],
    exercices=[
        ("Quelle onde ne se propage pas dans un liquide ?", "L’onde S."),
        ("Quelle est la nature du noyau externe ?", "Liquide."),
    ])

GEO2 = mks(12, "La tectonique des plaques", "🗺️", GG1, GG2, "tectonique-plaques", G,
    retenir=[
        "La lithosphère est découpée en plaques rigides qui se déplacent sur l’asthénosphère.",
        "Aux dorsales, les plaques s’écartent (divergence) : création de croûte océanique par expansion des fonds.",
        "Aux zones de subduction, les plaques convergent : une plaque plonge sous l’autre. Aux failles transformantes, elles coulissent.",
    ],
    formules=[[dt("Preuve"), hl("âge des fonds océaniques croissant en s’éloignant des dorsales")]],
    vocab=["<b>Dorsale</b> : chaîne volcanique océanique de divergence.", "<b>Subduction</b> : enfoncement d’une plaque sous une autre.", "<b>Expansion des fonds océaniques</b> : création continue de croûte à la dorsale."],
    sections=[
        ("Dérive des continents et expansion", "<p>Les continents se déplacent. Les fonds océaniques s’éloignent de la dorsale, et leur âge augmente avec la distance : c’est une preuve de l’expansion.</p>"),
        ("Limites de plaques", "<p>Trois types de limites : divergence (dorsale), convergence (subduction ou collision), coulissage (faille transformante).</p>"),
    ],
    exemples=[("Exemple : Atlantique", "<p>L’océan Atlantique s’élargit de quelques centimètres par an au niveau de la dorsale médio-atlantique.</p>")],
    methode=["Identifier le type de limite grâce au relief et au volcanisme.", "Relier le mouvement des plaques aux phénomènes observés."],
    pieges=["Confondre subduction et divergence.", "Dire que la croûte océanique est plus vieille près des dorsales."],
    exercices=[
        ("Quel phénomène se produit à une dorsale ?", "La divergence et la création de croûte océanique."),
        ("Que se passe-t-il à une zone de subduction ?", "Une plaque plonge sous une autre et disparaît dans le manteau."),
    ])

GEO3 = mks(13, "Le volcanisme", "🌋", GG1, GG2, "volcanisme", G,
    retenir=[
        "Le magma est une roche en fusion, plus ou moins riche en gaz et en silice ; sa viscosité détermine le type d’éruption.",
        "Un magma fluide donne des éruptions effusives (coulées) ; un magma visqueux donne des éruptions explosives.",
        "Le volcanisme se situe surtout aux dorsales, aux zones de subduction et aux points chauds.",
    ],
    formules=[[dt("Relation"), hl("silice ↑ → viscosité ↑ → éruption explosive")]],
    vocab=["<b>Magma</b> : roche fondue dans le sous-sol.", "<b>Lave</b> : magma arrivé à la surface.", "<b>Point chaud</b> : zone de remontée de magma au milieu d’une plaque."],
    sections=[
        ("Origine des magmas", "<p>Le magma se forme par fusion partielle de la roche du manteau ou de la croûte, souvent liée à la baisse de pression (dorsales) ou à l’apport d’eau (subduction).</p>"),
        ("Types d’éruptions", "<p>Les éruptions effusives forment des coulées. Les éruptions explosives projettent des cendres et des blocs.</p>"),
    ],
    exemples=[("Exemple : Hawaï", "<p>Les îles hawaïennes se forment au-dessus d’un point chaud : elles sont alignées et les plus anciennes s’éloignent du point chaud.</p>")],
    methode=["Repérer la composition et la viscosité du magma.", "Relier le type d’éruption au cadre géodynamique."],
    pieges=["Confondre magma (sous terre) et lave (en surface).", "Dire que toutes les éruptions sont identiques."],
    exercices=[
        ("Pourquoi un magma riche en silice est-il plus explosif ?", "Il est plus visqueux, les gaz ont du mal à s’échapper."),
        ("Où trouve-t-on du volcanisme à la limite de plaques ?", "Aux zones de subduction et aux dorsales."),
    ])

GEO4 = mks(14, "Les séismes", "📉", GG1, GG2, "seismes", G,
    retenir=[
        "Un séisme est une rupture brutale de roches le long d’une faille, qui libère de l’énergie sous forme d’ondes.",
        "Le foyer (hypocentre) est le point de rupture en profondeur ; l’épicentre est le point de la surface situé à la verticale.",
        "L’intensité décrit les effets observés ; la magnitude mesure l’énergie libérée au foyer.",
    ],
    formules=[[dt("Repère"), hl("magnitude : une seule valeur pour un séisme ; intensité : variable selon le lieu")]],
    vocab=["<b>Faille</b> : cassure de la roche le long de laquelle elle glisse.", "<b>Hypocentre</b> : foyer du séisme.", "<b>Épicentre</b> : projection du foyer en surface."],
    sections=[
        ("Origine", "<p>Les séismes se produisent surtout aux limites de plaques, là où les roches accumulent des contraintes qui finissent par se libérer.</p>"),
        ("Mesure et risques", "<p>Les sismographes enregistrent les ondes. Les bâtiments, la nature des sols et la profondeur du foyer influencent les dégâts.</p>"),
    ],
    exemples=[("Exemple : deux stations", "<p>En comparant le retard entre ondes P et S dans deux stations, on déduit la distance à l’épicentre.</p>")],
    methode=["Distinguer foyer et épicentre sur un schéma.", "Distinguer intensité (effets) et magnitude (énergie)."],
    pieges=["Confondre magnitude et intensité.", "Dire que l’épicentre est à l’intérieur de la Terre."],
    exercices=[
        ("Quelle est la différence entre hypocentre et épicentre ?", "L’hypocentre est le foyer en profondeur, l’épicentre est sa projection à la surface."),
        ("Quelle grandeur est unique pour un séisme donné ?", "La magnitude."),
    ])

GEO5 = mks(15, "Les roches magmatiques", "🪨", GG1, GG2, "roches-magmatiques", G,
    retenir=[
        "Les roches magmatiques se forment par refroidissement et cristallisation du magma.",
        "Une cristallisation lente en profondeur donne des roches plutoniques à gros cristaux (granite) ; un refroidissement rapide en surface donne des roches volcaniques à petits cristaux (basalte).",
        "La taille des cristaux renseigne sur la vitesse de refroidissement.",
    ],
    formules=[[dt("Repère"), hl("gros cristaux = refroidissement lent ; petits cristaux = refroidissement rapide")]],
    vocab=["<b>Plutonique</b> : roche formée en profondeur.", "<b>Volcanique</b> : roche formée en surface.", "<b>Cristallisation</b> : formation des minéraux à partir du magma."],
    sections=[
        ("Classification", "<p>On distingue les roches selon leur lieu de formation et leur composition minérale. Le granite (plutonique) et la rhyolite (volcanique) ont des compositions chimiques globales proches, tout comme le gabbro (plutonique) et le basalte (volcanique). Les différences de texture reflètent notamment les conditions de refroidissement.</p>"),
        ("Interprétation", "<p>Observer la texture permet de remonter aux conditions de refroidissement du magma.</p>"),
    ],
    exemples=[("Exemple : granite et basalte", "<p>Le granite montre des cristaux visibles à l’œil nu, le basalte est très fin : le premier s’est refroidi en profondeur, le second en surface.</p>")],
    methode=["Observer la taille des cristaux.", "Déduire le lieu de refroidissement."],
    pieges=["Confondre roche volcanique et roche plutonique.", "Dire que le basalte est formé en profondeur."],
    exercices=[
        ("Une roche à gros cristaux visibles est-elle plutonique ou volcanique ?", "Plutonique."),
        ("Quelle roche volcanique correspond au granite ?", "La rhyolite (composition globale proche du granite, cristaux généralement fins)."),
    ])

GEO6 = mks(16, "Les roches métamorphiques", "⚒️", GG1, GG2, "roches-metamorphiques", G,
    retenir=[
        "Le métamorphisme transforme une roche à l’état solide, sous l’effet de la température et/ou de la pression, sans fusion.",
        "On distingue le métamorphisme de contact (près d’un magma) et le métamorphisme régional (lié aux collisions de plaques).",
        "Les minéraux se recristallisent ou se transforment en de nouveaux minéraux stables dans les nouvelles conditions.",
    ],
    formules=[[dt("Condition"), hl("température et/ou pression élevées, roche toujours solide")]],
    vocab=["<b>Métamorphisme</b> : transformation à l’état solide.", "<b>Schistosité</b> : orientation des minéraux en feuillets.", "<b>Faciès métamorphique</b> : ensemble de minéraux caractéristique des conditions."],
    sections=[
        ("Types de métamorphisme", "<p>Le métamorphisme de contact est local et lié à la chaleur d’un magma. Le métamorphisme régional affecte de grands volumes lors de la formation des chaînes de montagnes.</p>"),
        ("Transformations", "<p>Une argile peut devenir un schiste, puis un micaschiste, si la température et la pression augmentent.</p>"),
    ],
    exemples=[("Exemple : schiste", "<p>Le schiste présente une schistosité : ses minéraux sont alignés en feuillets, signe d’une pression dirigée.</p>")],
    methode=["Identifier les conditions (température, pression).", "Relier la texture (schistosité) aux contraintes subies."],
    pieges=["Dire qu’une roche métamorphique est fondue.", "Confondre métamorphisme de contact et régional."],
    exercices=[
        ("Quelle différence entre roche magmatique et roche métamorphique ?", "La roche métamorphique reste solide pendant sa transformation."),
        ("Quel type de métamorphisme est lié à une collision de plaques ?", "Le métamorphisme régional."),
    ])

GEO7 = mks(17, "Les déformations des roches", "📐", GG1, GG2, "deformations-roches", G,
    retenir=[
        "Sous l’effet des contraintes tectoniques, les roches se déforment de façon souple (plis) ou cassante (failles).",
        "Un pli est une ondulation des couches ; une faille est une cassure avec déplacement des deux compartiments.",
        "Un chevauchement (charriage) est une faille inverse à faible pendage, qui amène des roches anciennes sur des plus récentes.",
    ],
    formules=[[dt("Repère"), hl("pli : déformation souple ; faille : déformation cassante")]],
    vocab=["<b>Anticlinal</b> : pli convexe vers le haut.", "<b>Synclinal</b> : pli concave vers le haut.", "<b>Faille normale / inverse</b> : selon le sens du mouvement des compartiments."],
    sections=[
        ("Plis et failles", "<p>Les plis apparaissent quand les roches sont assez chaudes et plastiques. Les failles apparaissent quand elles se cassent, souvent à froid et en surface.</p>"),
        ("Contraintes", "<p>La compression produit des plis et des chevauchements ; la distension produit des failles normales.</p>"),
    ],
    exemples=[("Exemple : chaîne de montagnes", "<p>Les plis et chevauchements observés dans les chaînes alpines témoignent de la compression liée à la collision des plaques.</p>")],
    methode=["Repérer la forme des couches.", "Associer à la compression (plis, chevauchement) ou à la distension (failles normales)."],
    pieges=["Confondre pli et faille.", "Oublier le sens du mouvement pour nommer une faille."],
    exercices=[
        ("Quelle structure résulte de la compression d’une couche souple ?", "Un pli."),
        ("Comment nomme-t-on une faille inverse à faible pendage qui déplace des roches anciennes sur des plus récentes ?", "Un chevauchement (charriage)."),
    ])

GEO8 = mks(18, "La chronologie en géologie", "⏳", GG1, GG2, "chronologie-geologie", G,
    retenir=[
        "La datation relative classe les événements les uns par rapport aux autres grâce à des principes stratigraphiques.",
        "Principe de superposition : dans une série non déformée, la couche la plus ancienne est en bas.",
        "La datation absolue donne un âge en années, grâce à la radioactivité (désintégration d’isotopes).",
    ],
    formules=[[dt("Principes"), hl("superposition, horizontalité initiale, recoupement, inclusion")]],
    vocab=["<b>Fossile stratigraphique</b> : fossile de faible durée de vie et large répartition géographique.", "<b>Faciès</b> : ensemble des caractères d’une roche qui renseignent sur son milieu de formation.", "<b>Isotope radioactif</b> : atome instable qui se désintègre à vitesse constante."],
    sections=[
        ("Datation relative", "<p>Les principes de superposition, de recoupement et d’inclusion permettent de reconstituer l’ordre des événements. Les fossiles stratigraphiques permettent de corréler des couches éloignées.</p>"),
        ("Datation absolue", "<p>La demi-vie d’un isotope radioactif est constante. En mesurant la proportion d’isotope restant, on calcule l’âge de la roche.</p>"),
    ],
    exemples=[("Exemple : principe de recoupement", "<p>Une faille qui coupe des couches est plus récente que ces couches.</p>")],
    methode=["Appliquer les principes dans l’ordre, en partant de la couche la plus ancienne.", "Pour la datation absolue, utiliser la demi-vie."],
    pieges=["Confondre datation relative (ordre) et absolue (âge en années).", "Oublier que la faille est postérieure aux couches qu’elle coupe."],
    exercices=[
        ("Dans une série non déformée, quelle couche est la plus ancienne ?", "La couche du bas."),
        ("Quelle est la différence entre datation relative et absolue ?", "La relative donne l’ordre des événements, l’absolue donne un âge en années."),
    ])

SVT_BIO = [SVT1, SVT2, SVT3, SVT4, SVT5, SVT6, SVT7, SVT8, SVT9, SVT10]
SVT_GEO = [GEO1, GEO2, GEO3, GEO4, GEO5, GEO6, GEO7, GEO8]
SVT_ALL = SVT_BIO + SVT_GEO
