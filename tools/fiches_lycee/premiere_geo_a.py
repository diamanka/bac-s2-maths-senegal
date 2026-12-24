# -*- coding: utf-8 -*-
# Géographie de Première : leçons 1 à 11. Intitulés repris du programme officiel (Office du Baccalauréat, Sénégal).
# Contenu rédigé par une IA, non officiel : à relire par un professeur.
from .modele import hl, dt
from . import schemas_geo as G

SRC = ("Intitulés : programme officiel de géographie (Office du Baccalauréat, Sénégal), section Première. "
       "Fiche rédigée par une IA, non officielle : à faire relire par un professeur.")

# Titres parlants (choisis par Ousmane) ; le titre officiel reste en sous-titre.
CLEAR = {
    1: "Un monde inégal : riches et pauvres",
    2: "Un monde de peuples, de langues et de croyances",
    3: "Croître ou freiner : la politique démographique",
    4: "Partir : les migrations dans le monde",
    5: "Qui sont les habitants ? Les structures de la population",
    6: "Lire une pyramide des âges",
    7: "Où vit-on ? La répartition de la population",
    8: "Serrés ou dispersés : les densités",
    9: "Les campagnes d’hier : l’agriculture traditionnelle",
    10: "Cultiver pour vendre : les cultures commerciales",
    11: "Les campagnes qui changent",
    12: "L’Europe rurale : une agriculture intensive",
    13: "Les pays neufs : conquérir de nouvelles terres",
    14: "La mer nourricière : la pêche",
    15: "La ville : un espace qui concentre",
    16: "Des villes qui grandissent : l’urbanisation",
    17: "L’industrie dans la ville",
    18: "Commerce et services : la ville qui vend",
    19: "La ville en crise : les problèmes urbains",
    20: "Relier le monde : transports et télécoms",
    21: "Les flux qui relient : les techniques d’échanges",
    22: "Commerce mondial : qui gagne, qui perd ?",
    23: "Ensemble, on est plus fort : les espaces d’intégration",
}

def mkg(num, titre, ico, partie, retenir, formules, vocab, sections, exemples, methode, pieges, exercices, duree="1 h"):
    return dict(slug=f"geo-{num:02d}", titre=f"Géographie · {CLEAR.get(num, titre)}", ico=ico, c1="#7e5109", c2="#f0b27a",
                niveau="Première", sous=f"Programme officiel : {titre} · Leçon {num} ({partie}) · {duree}",
                source=SRC, retenir=retenir, formules=formules, vocab=vocab, sections=sections,
                exemples=exemples, methode=methode, pieges=pieges, exercices=exercices)

L1 = mkg(1, "Les inégalités de développement dans le monde", "⚖️", "Introduction",
    retenir=[
        "Le développement ne se limite pas à la richesse : il combine revenu, santé et éducation.",
        "L’Indicateur de développement humain (IDH) du PNUD (créé en 1990) résume ces trois dimensions entre 0 et 1.",
        "Les inégalités opposent des pays très développés à des pays en développement, et certains pays sont classés parmi les moins avancés (PMA).",
    ],
    formules=[[dt("IDH"), hl("moyenne géométrique de trois indices : espérance de vie, éducation, revenu (PIB par habitant corrigé)")],
              [dt("Seuils usuels"), hl("très élevé ≥ 0,800 · élevé 0,700–0,799 · moyen 0,550–0,699 · faible &lt; 0,550")]],
    vocab=["<b>PIB par habitant</b> : richesse produite divisée par le nombre d’habitants.", "<b>Espérance de vie à la naissance</b> : nombre moyen d’années qu’un nouveau-né peut espérer vivre.", "<b>PMA</b> : pays les moins avancés, cumulant faible revenu, faible capital humain et forte vulnérabilité."],
    sections=[
        ("Qu’est-ce que le développement ?", "<p>Le développement désigne l’amélioration durable des conditions de vie : accès à la santé, à l’éducation, à un revenu suffisant, à la liberté et à la sécurité. La croissance économique (augmentation du PIB) est nécessaire, mais elle ne suffit pas : un pays peut croître vite sans que la population en profite.</p><p>C’est pourquoi l’on utilise des indicateurs composites comme l’IDH. Le PNUD le calcule à partir de trois dimensions : une vie longue et saine (espérance de vie), l’accès au savoir (années de scolarisation attendues et moyennes) et un niveau de vie décent (revenu par habitant en parité de pouvoir d’achat).</p>"),
        ("Des inégalités fortes et persistantes", "<p>Les inégalités de développement se lisent sur une carte du monde : l’Europe de l’Ouest, l’Amérique du Nord, l’Australie et le Japon ont des IDH très élevés. L’Afrique subsaharienne concentre une grande partie des pays à IDH faible et la plupart des PMA.</p><p>Ces inégalités sont aussi internes : un même pays peut avoir des métropoles très développées et des zones rurales isolées. L’IDH moyen masque donc des écarts régionaux et sociaux, d’où l’intérêt de regarder les données par région ou par groupe social.</p>"),
    ],
    exemples=[("Exemple à retenir", "<p>Deux pays peuvent avoir un revenu moyen proche et un IDH très différent : un pays qui investit dans la santé et l’école obtient un meilleur score qu’un pays riche en ressources mais où l’espérance de vie et la scolarisation restent faibles.</p>")],
    methode=["Définir le développement avant de comparer les pays.", "Expliquer chacune des trois dimensions de l’IDH avec un exemple.", "Relier la carte des IDH à une explication (histoire, ressources, politiques publiques)."],
    pieges=["Confondre croissance économique et développement.", "Lire l’IDH comme une mesure du bonheur : il ne dit rien des inégalités internes sans données complémentaires."],
    exercices=[
        ("Citez les trois dimensions prises en compte par l’IDH.", "L’espérance de vie (vie longue et saine), l’éducation (scolarisation) et le revenu par habitant."),
        ("Un pays a un IDH de 0,48. Dans quelle catégorie se situe-t-il ?", "Dans la catégorie faible (IDH inférieur à 0,550)."),
    ], duree="2 h")

L2 = mkg(2, "La population : groupes humains, langues et religions", "🗣️", "Première partie",
    retenir=[
        "La population mondiale est très diverse : groupes ethniques, langues et religions se mêlent et se transforment.",
        "Les langues sont très nombreuses dans le monde ; une minorité d’entre elles est parlée par la majorité des humains.",
        "Les grandes religions structurent les sociétés, les calendriers et les paysages (lieux de culte, fêtes).",
    ],
    formules=[[dt("Idée clé"), hl("la diversité humaine est le résultat de migrations, de conquêtes et d’échanges anciens")]],
    vocab=["<b>Groupe humain</b> : ensemble de personnes partageant une culture, une langue ou une origine commune.", "<b>Langue véhiculaire</b> : langue utilisée pour communiquer entre groupes qui n’ont pas la même langue maternelle.", "<b>Aire culturelle</b> : espace où une langue ou une religion est dominante."],
    sections=[
        ("Des groupes humains aux identités multiples", "<p>Les groupes humains se définissent par des critères culturels, linguistiques, religieux ou historiques. Une même personne peut se sentir à la fois membre d’une famille, d’une communauté, d’une nation et d’une religion.</p><p>Les frontières politiques ne correspondent pas toujours aux groupes humains : un même groupe peut être réparti entre plusieurs États, et un État peut regrouper plusieurs groupes.</p>"),
        ("Langues et religions", "<p>Le monde compte plusieurs milliers de langues. Quelques langues, comme l’anglais, le chinois ou l’espagnol, sont parlées par un grand nombre de personnes, tandis que beaucoup de langues locales sont menacées de disparition.</p><p>Les grandes religions (christianisme, islam, hindouisme, bouddhisme, judaïsme) ont des aires de diffusion historiques. Leur présence se lit dans les paysages : églises, mosquées, temples, et dans les calendriers (fêtes religieuses).</p>"),
    ],
    exemples=[("Au Sénégal", "<p>Le wolof, le pulaar, le sérère, le diola et le mandingue sont parlés au Sénégal, et le français est la langue officielle. La population est majoritairement musulmane, avec une présence chrétienne minoritaire. Ces réalités se retrouvent dans la vie quotidienne et les fêtes.</p>")],
    methode=["Définir le groupe humain selon un ou plusieurs critères.", "Montrer comment les langues et religions se répartissent dans l’espace.", "Expliquer la diversité par l’histoire (migrations, colonisation, échanges)."],
    pieges=["Confondre groupe ethnique, nation et État.", "Dire qu’une langue ou une religion est « partout la même » : il existe toujours des minorités."],
    exercices=[
        ("Pourquoi les frontières politiques ne correspondent-elles pas toujours aux groupes humains ?", "Parce que les frontières ont été tracées par l’histoire et la colonisation, sans tenir compte des groupes existants : un groupe peut être coupé entre plusieurs États."),
        ("Donnez un exemple de langue véhiculaire.", "L’anglais (ou le français, ou le swahili en Afrique de l’Est)."),
    ], duree="1 h 30")

L3 = mkg(3, "L’accroissement de la population mondiale et les politiques démographiques", "📈", "Première partie",
    retenir=[
        "L’accroissement naturel = taux de natalité − taux de mortalité, en pour mille (‰) ou en pourcentage.",
        "La population mondiale a dépassé 8 milliards d’habitants en 2022 ; la croissance ralentit depuis les années 1960.",
        "La transition démographique fait passer les sociétés d’une forte mortalité et forte natalité à une faible mortalité et faible natalité.",
    ],
    formules=[[dt("Accroissement naturel"), hl("TAN = TN − TM (en ‰)")],
              [dt("Taux de croissance annuel"), hl("(P<sub>n+1</sub> − P<sub>n</sub>) / P<sub>n</sub> × 100")]],
    vocab=["<b>Taux de natalité (TN)</b> : nombre de naissances pour 1 000 habitants sur une année.", "<b>Taux de mortalité (TM)</b> : nombre de décès pour 1 000 habitants sur une année.", "<b>Transition démographique</b> : passage progressif d’un régime démographique ancien à un régime moderne."],
    sections=[
        ("Le moteur de la croissance", "<p>La croissance de la population dépend de deux mouvements : les naissances et les décès. Lorsque la mortalité baisse (progrès de la médecine, de l’hygiène, de l’alimentation) mais que la natalité reste élevée, la population croît fortement. C’est le cas de nombreux pays au XXe siècle.</p><p>Le graphique de la population mondiale (courbe d’évolution) montre une croissance rapide après 1950, un ralentissement de la hausse du taux de croissance, et une population qui continue d’augmenter en valeur absolue.</p>"),
        ("La transition démographique", "<p>Le modèle de la transition démographique comporte quatre phases. Dans la première, natalité et mortalité sont fortes et la population stagne. Dans la deuxième, la mortalité baisse et la population croît fortement. Dans la troisième, la natalité baisse à son tour et la croissance ralentit. Dans la quatrième, natalité et mortalité sont faibles et la population se stabilise, voire diminue.</p>"),
        ("Les politiques démographiques", "<p>Les États agissent sur la population : certains encouragent la natalité (allocations familiales, aides à la famille), d’autres la limitent (planification familiale, politique de l’enfant unique en Chine de 1980 à 2015). Au Sénégal, la politique de santé et de planification familiale vise à espacer les naissances et à réduire la mortalité maternelle et infantile.</p>"),
    ],
    exemples=[("Courbe de transition", "<p>Le schéma ci-dessous représente les quatre phases : la courbe de mortalité passe sous celle de la natalité en phase 2, ce qui crée la croissance naturelle la plus forte ; l’écart se réduit ensuite en phase 3.</p>")],
    methode=["Calculer l’accroissement naturel à partir des taux de natalité et de mortalité.", "Construire une courbe d’évolution à partir de données (années en abscisses, population ou taux en ordonnées).", "Replacer un pays dans une phase de la transition démographique."],
    pieges=["Oublier de diviser par 1 000 lorsque les taux sont en pour mille.", "Confondre accroissement naturel et croissance totale (qui inclut les migrations)."],
    exercices=[
        ("Un pays a un taux de natalité de 35 ‰ et un taux de mortalité de 8 ‰. Calculez son accroissement naturel.", "35 − 8 = 27 ‰, soit 2,7 % par an (accroissement naturel)."),
        ("Dans quelle phase de la transition un pays à forte natalité et faible mortalité se trouve-t-il ?", "Dans la deuxième phase : la mortalité a baissé mais la natalité reste élevée, la croissance est très forte."),
    ], duree="2 h")

L4 = mkg(4, "Les migrations", "🧳", "Première partie",
    retenir=[
        "Une migration est un déplacement de population qui implique un changement durable de lieu de résidence.",
        "Les causes sont souvent économiques, politiques, environnementales ou familiales ; on parle de facteurs de répulsion (push) et d’attraction (pull).",
        "Les migrations internationales concernent environ 280 millions de personnes dans le monde (estimation de l’ONU pour 2020).",
    ],
    formules=[[dt("Solde migratoire"), hl("immigrants − émigrants : positif (gain) ou négatif (perte) pour un territoire")]],
    vocab=["<b>Émigration / immigration</b> : sortie / entrée d’un territoire.", "<b>Migration interne</b> : déplacement à l’intérieur d’un même pays (exode rural).", "<b>Transferts d’argent</b> : sommes envoyées par les migrants à leur famille restée au pays."],
    sections=[
        ("Pourquoi migre-t-on ?", "<p>Les facteurs de répulsion poussent à quitter un lieu : pauvreté, chômage, conflits, catastrophes, manque de terres. Les facteurs d’attraction attirent vers un autre lieu : emplois, salaires, sécurité, études, regroupement familial.</p><p>Le migrant fait un calcul entre coûts et avantages ; les réseaux familiaux et amicaux facilitent le départ et l’insertion.</p>"),
        ("Les grands flux", "<p>Les flux vont surtout du Sud vers le Nord (Afrique vers Europe, Amérique latine vers Amérique du Nord), mais de nombreuses migrations ont lieu entre pays du Sud (Afrique de l’Ouest, Golfe). Les migrations internes, notamment l’exode rural, sont souvent plus nombreuses que les migrations internationales.</p><p>Les migrations ont des effets : elles soulagent parfois le chômage, mais elles peuvent vider les campagnes de jeunes actifs. Les transferts d’argent des migrants sont une ressource importante pour de nombreux pays, dont le Sénégal.</p>"),
    ],
    exemples=[("La diaspora sénégalaise", "<p>Une partie importante des Sénégalais vit à l’étranger, en Europe, en Afrique centrale et aux États-Unis. Leurs transferts d’argent soutiennent les familles et l’économie locale, en particulier dans les zones rurales et urbaines d’origine.</p>")],
    methode=["Distinguer facteurs de répulsion et d’attraction.", "Classer une migration (interne ou internationale, Sud–Nord ou Sud–Sud).", "Présenter à la fois les effets positifs et négatifs pour le pays d’origine et le pays d’accueil."],
    pieges=["Confondre émigré et immigré selon le point de vue.", "Croire que la majorité des humains migre : la plupart restent dans leur pays."],
    exercices=[
        ("Un pays reçoit 500 000 immigrants et perd 320 000 émigrants. Quel est son solde migratoire ?", "500 000 − 320 000 = +180 000 : solde positif, le pays gagne de la population par les migrations."),
        ("Citez un facteur de répulsion et un facteur d’attraction.", "Répulsion : chômage ou conflit ; attraction : emploi ou salaires plus élevés (plusieurs réponses acceptées)."),
    ], duree="2 h")

L5 = mkg(5, "Les structures de la population mondiale", "🧑‍🤝‍🧑", "Première partie",
    retenir=[
        "La structure par âge se décompose en jeunes (0-14 ans), adultes en âge de travailler (15-64 ans) et personnes âgées (65 ans et plus).",
        "L’indice de dépendance rapporte les inactifs aux actifs ; il est élevé lorsque la population jeune ou âgée est nombreuse.",
        "La structure socioprofessionnelle distingue les secteurs primaire, secondaire et tertiaire.",
    ],
    formules=[[dt("Indice de dépendance"), hl("(population 0–14 ans + 65 ans et plus) / population 15–64 ans × 100")]],
    vocab=["<b>Pyramide des âges</b> : graphique qui présente la population par âge et par sexe.", "<b>Secteur primaire</b> : agriculture, pêche, élevage, extraction.", "<b>Vieillissement</b> : hausse de la part des personnes âgées dans la population."],
    sections=[
        ("Une population jeune ou âgée", "<p>Les pays à forte natalité ont une population très jeune : la base de leur pyramide est large. Les pays à faible natalité et forte espérance de vie ont une population plus âgée, avec une pyramide au sommet élargi.</p><p>Ces structures ont des conséquences : une population jeune exige des écoles et des emplois, une population âgée exige des retraites et des soins.</p>"),
        ("Une population active répartie entre trois secteurs", "<p>Les actifs travaillent dans trois secteurs : le primaire (agriculture, pêche), le secondaire (industrie, bâtiment) et le tertiaire (commerce, services, administration). Dans les pays pauvres, une large part des actifs travaille dans le primaire ; dans les pays riches, le tertiaire domine.</p>"),
    ],
    exemples=[("Structure au Sénégal", "<p>Le Sénégal a une population très jeune, avec une forte part de moins de 20 ans. Cette structure pèse sur l’éducation et sur la création d’emplois, et explique un indice de dépendance élevé.</p>")],
    methode=["Lire une pyramide : base (jeunes), milieu (actifs), sommet (âgés).", "Calculer un indice de dépendance à partir des effectifs par âge.", "Relier la structure à un niveau de développement."],
    pieges=["Confondre actifs (qui travaillent ou cherchent du travail) et population en âge de travailler.", "Lire la pyramide en oubliant que les deux côtés représentent les deux sexes."],
    exercices=[
        ("Dans un pays : 40 % de jeunes, 55 % d’adultes, 5 % de personnes âgées. Calculez l’indice de dépendance.", "(40 + 5) / 55 × 100 ≈ 82 : il y a environ 82 dépendants pour 100 personnes en âge de travailler."),
        ("Dans quel secteur travaille un pêcheur artisanal ?", "Dans le secteur primaire."),
    ], duree="1 h 30")

L6 = mkg(6, "Construction et commentaire de pyramides des âges et de diagrammes triangulaires sur les structures socioprofessionnelles", "📊", "Première partie · TP",
    retenir=[
        "Une pyramide des âges porte en abscisse les effectifs (ou %) des hommes à gauche et des femmes à droite, et en ordonnée les classes d’âge.",
        "Un diagramme triangulaire représente trois parts qui totalisent 100 % ; il permet de comparer plusieurs pays sur les trois secteurs d’activité.",
        "Commenter : décrire la forme, identifier les tendances, puis expliquer par les facteurs démographiques et économiques.",
    ],
    formules=[[dt("Méthode"), hl("1 : totaliser par classe d’âge · 2 : calculer les % · 3 : tracer en deux demi-barres symétriques")]],
    vocab=["<b>Classe d’âge</b> : tranche de 5 ans en général (0-4, 5-9, etc.).", "<b>Diagramme triangulaire</b> : triangle équilatéral dont chaque point représente trois proportions.", "<b>Effectif</b> : nombre de personnes dans une classe."],
    sections=[
        ("Construire une pyramide", "<p>Calculez, pour chaque classe d’âge, le pourcentage d’hommes et de femmes par rapport à la population totale. Tracez les barres horizontales à partir d’un axe central : hommes à gauche, femmes à droite. Gardez la même échelle pour comparer deux pays.</p>"),
        ("Construire un diagramme triangulaire", "<p>Chaque sommet du triangle représente un secteur (primaire, secondaire, tertiaire). Un point situé près d’un sommet indique une forte part de ce secteur. Les trois pourcentages doivent faire 100 %. On place un point par pays ou par région.</p>"),
        ("Commenter", "<p>Un bon commentaire suit trois temps : présenter le document (titre, date, lieu), décrire les formes et les écarts, puis expliquer. Pour une pyramide jeune, parlez de forte natalité ; pour une pyramide âgée, de faible natalité et de forte espérance de vie.</p>"),
    ],
    exemples=[("Pyramide type", "<p>La pyramide ci-dessous est de type progressif : base large, classes d’âge qui se réduisent avec l’âge.</p>")],
    methode=["Vérifier que les pourcentages sont justes avant de tracer.", "Garder la même échelle et le même ordre des classes d’âge.", "Rédiger un commentaire structuré : introduction, description, explication, conclusion."],
    pieges=["Inverser les hommes et les femmes.", "Oublier de totaliser à 100 % sur un diagramme triangulaire."],
    exercices=[
        ("Une pyramide a une base très large et un sommet étroit. Quel type de population décrit-elle ?", "Une population jeune, à forte natalité et à faible espérance de vie : type progressif."),
        ("Un point proche du sommet « primaire » indique-t-il une économie agricole ou tertiaire ?", "Une économie où le secteur primaire est fortement représenté (agricole)."),
    ], duree="2 h")

L7 = mkg(7, "La répartition de la population mondiale", "🌐", "Première partie",
    retenir=[
        "Plus de la moitié de la population mondiale vit en Asie ; la population est très inégalement répartie.",
        "Les fortes densités se trouvent dans les plaines fertiles, les littoraux et les grandes villes ; les espaces vides sont les déserts, les pôles et les hautes montagnes.",
        "La répartition dépend du climat, du relief, des ressources en eau et des activités économiques.",
    ],
    formules=[[dt("Idée clé"), hl("la population se concentre là où les conditions naturelles et économiques sont favorables")]],
    vocab=["<b>Densité de population</b> : nombre d’habitants par km².", "<b>Ecoumène</b> : partie de la surface terrestre habitée de manière permanente.", "<b>Littoralisation</b> : concentration de population sur les côtes."],
    sections=[
        ("Les grands foyers de peuplement", "<p>Quelques régions concentrent l’essentiel de la population : l’Asie de l’Est et du Sud (Chine, Inde), l’Europe de l’Ouest, l’Asie du Sud-Est, et certaines zones d’Afrique de l’Ouest et de l’Est. Ces régions combinent souvent des plaines fertiles, des climats favorables et une longue histoire de peuplement.</p>"),
        ("Les espaces peu peuplés", "<p>Les déserts (Sahara, Arabie), les régions polaires et les hautes montagnes sont très peu peuplés. Les conditions climatiques extrêmes, le manque d’eau et le relief limitent l’installation durable.</p><p>La répartition est aussi liée à l’économie : l’industrie, les services et les grandes villes attirent des populations, parfois au détriment des campagnes.</p>"),
    ],
    exemples=[("Au Sénégal", "<p>Au Sénégal, la population se concentre dans l’ouest (région de Dakar, littoral) et dans les zones de culture arachidière, tandis que l’est et le nord-est sont moins peuplés.</p>")],
    methode=["Localiser les foyers de peuplement sur une carte.", "Expliquer chaque concentration par au moins deux facteurs (naturels et économiques).", "Distinguer espaces densément peuplés et espaces vides."],
    pieges=["Confondre répartition (où vit-on ?) et densité (combien par km² ?).", "Attribuer toute la répartition au climat : l’histoire et l’économie comptent aussi."],
    exercices=[
        ("Citez deux espaces très peuplés et deux espaces très peu peuplés.", "Très peuplés : Asie de l’Est, Europe de l’Ouest. Peu peuplés : Sahara, régions polaires."),
        ("Quel facteur explique la concentration de population sur les littoraux ?", "L’accès aux échanges maritimes, aux ports, aux activités économiques (et souvent aux ressources de pêche)."),
    ], duree="2 h")

L8 = mkg(8, "Calcul et carte des densités de population", "🗺️", "Première partie · TP",
    retenir=[
        "Densité = population ÷ superficie, exprimée en habitants par km² (hab/km²).",
        "Une carte de densité classe les valeurs en intervalles et utilise une gamme de couleurs du clair (faible) au foncé (forte).",
        "La densité moyenne masque les contrastes : il faut regarder les moyennes par région ou par commune.",
    ],
    formules=[[dt("Densité"), hl("D = P / S (P : population, S : superficie en km²)")],
              [dt("Exemple"), hl("Sénégal : environ 18 millions d’habitants pour 196 722 km², soit environ 92 hab/km²")]],
    vocab=["<b>Superficie</b> : surface d’un territoire, en km².", "<b>Carte choroplèthe</b> : carte où chaque unité est colorée selon une valeur.", "<b>Classes</b> : intervalles de valeurs regroupant les unités de même niveau."],
    sections=[
        ("Calculer une densité", "<p>Divisez la population par la superficie. Vérifiez les unités : population en habitants, superficie en km². Pour une région, utilisez les données régionales, pas celles du pays entier.</p>"),
        ("Construire la carte", "<p>Choisissez des classes régulières (par exemple 0–10, 10–50, 50–100, plus de 100 hab/km²). Attribuez une couleur à chaque classe, du plus clair au plus foncé. Ajoutez une légende, une échelle et un titre.</p>"),
        ("Commenter", "<p>Décrivez les contrastes (zones foncées et claires), puis expliquez-les. Une faible densité peut venir du désert, du manque d’eau ou du relief ; une forte densité d’une ville ou d’une plaine fertile.</p>"),
    ],
    exemples=[("Calcul guidé", "<p>Une région de 12 000 km² comptant 600 000 habitants a une densité de 600 000 ÷ 12 000 = 50 hab/km².</p>")],
    methode=["Toujours écrire la formule puis les valeurs avec leurs unités.", "Arrondir à l’unité près pour les densités.", "Choisir des classes qui mettent en évidence les contrastes."],
    pieges=["Diviser la superficie par la population (inversion).", "Mélanger des données de dates ou de sources différentes sur une même carte."],
    exercices=[
        ("Une région compte 300 000 habitants pour 6 000 km². Calculez sa densité.", "300 000 ÷ 6 000 = 50 hab/km²."),
        ("Une carte utilise les classes 0–10, 10–50, plus de 50 hab/km². Quelle couleur donne-t-on à la classe 10–50 si la gamme va du clair au foncé ?", "Une couleur intermédiaire, plus foncée que la classe 0–10 et plus claire que la classe la plus forte."),
    ], duree="2 h")

L9 = mkg(9, "Les formes de mise en valeur agricole dans les pays tropicaux : les formes traditionnelles", "🌾", "Deuxième partie",
    retenir=[
        "Les formes traditionnelles de mise en valeur sont destinées surtout à l’autoconsommation.",
        "L’agriculture itinérante sur brûlis, la jachère et le pastoralisme nomade en sont les formes principales.",
        "Elles ont une faible productivité mais sont adaptées à des milieux fragiles et à une faible densité.",
    ],
    formules=[[dt("Caractères"), hl("autoconsommation · outils simples · faible capital · main-d’œuvre familiale")]],
    vocab=["<b>Agriculture itinérante sur brûlis</b> : on défriche une parcelle en brûlant la végétation, on cultive quelques années, puis on laisse la terre se reconstituer.", "<b>Jachère</b> : période pendant laquelle une parcelle n’est pas cultivée pour retrouver sa fertilité.", "<b>Pastoralisme nomade</b> : élevage itinérant suivant les pâturages au rythme des saisons."],
    sections=[
        ("L’agriculture itinérante", "<p>Dans les zones tropicales humides et sèches, les paysans défrichent une petite parcelle par le feu, cultivent (mil, manioc, riz pluvial selon les régions) pendant deux à trois ans, puis abandonnent la parcelle. La forêt ou la savane reprend ses droits et restaure les sols.</p><p>Ce système fonctionne lorsque la densité est faible et que la terre est abondante. Avec la hausse de la population, les jachères se raccourcissent et les sols s’appauvrissent.</p>"),
        ("L’élevage et la cueillette", "<p>Les éleveurs nomades mènent leurs troupeaux vers les pâturages selon les saisons (transhumance). La cueillette (fruits, racines, plantes sauvages) et la chasse complètent parfois les ressources alimentaires.</p>"),
    ],
    exemples=[("Au Sénégal", "<p>Au Sénégal oriental, les pratiques de défrichement et de jachère ont longtemps structuré l’agriculture familiale, et le pastoralisme peul se déplace avec les saisons.</p>")],
    methode=["Décrire le cycle de la parcelle (défrichement, culture, jachère).", "Expliquer pourquoi ces formes sont durables ou fragiles selon la densité.", "Opposer formes traditionnelles et formes commerciales (leçon suivante)."],
    pieges=["Dire que l’agriculture traditionnelle ne produit rien : elle nourrit les familles.", "Oublier que la pression démographique remet ces systèmes en cause."],
    exercices=[
        ("Pourquoi la jachère est-elle nécessaire dans l’agriculture itinérante ?", "Pour restaurer la fertilité du sol après plusieurs années de culture."),
        ("Donnez deux caractéristiques de l’agriculture traditionnelle.", "Autoconsommation, outils simples, faible productivité, main-d’œuvre familiale (deux réponses suffisent)."),
    ], duree="2 h")

L10 = mkg(10, "Les formes de mise en valeur agricole dans les pays tropicaux : les cultures commerciales", "🌱", "Deuxième partie",
    retenir=[
        "Les cultures commerciales sont destinées à la vente, souvent à l’exportation (cacao, café, hévéa, palmier à huile, canne à sucre, coton, arachide).",
        "Elles sont souvent organisées en plantations ou en grandes exploitations, avec des capitaux extérieurs.",
        "Elles rendent les pays dépendants des cours mondiaux et de quelques produits.",
    ],
    formules=[[dt("Opposition"), hl("cultures vivrières (pour manger) ↔ cultures commerciales (pour vendre)")]],
    vocab=["<b>Plantation</b> : grande exploitation spécialisée dans une culture de rente.", "<b>Culture de rente</b> : culture vendue pour procurer des revenus monétaires.", "<b>Monoculture</b> : une seule culture sur une grande surface."],
    sections=[
        ("Des cultures tournées vers l’extérieur", "<p>Les cultures commerciales ont été introduites ou développées pendant la colonisation pour fournir des matières premières aux pays industriels. Elles occupent de grandes surfaces, avec des méthodes plus modernes (engrais, variétés sélectionnées, parfois irrigation).</p>"),
        ("Avantages et limites", "<p>Elles apportent des devises et de l’emploi salarié. Mais elles exposent le pays aux variations des cours mondiaux, peuvent réduire les terres disponibles pour les cultures vivrières, et dépendent souvent d’investisseurs étrangers.</p>"),
    ],
    exemples=[("L’arachide au Sénégal", "<p>L’arachide a longtemps été la principale culture commerciale du Sénégal, cultivée dans le bassin arachidier. Elle a structuré l’économie rurale et l’exportation, tout en rendant le pays vulnérable aux prix mondiaux.</p>")],
    methode=["Définir une culture commerciale et la distinguer d’une culture vivrière.", "Présenter un exemple concret avec un produit, une zone et un débouché.", "Évaluer avantages et limites avant de conclure."],
    pieges=["Confondre plantation et exploitation familiale.", "Dire qu’une culture commerciale est forcément plus productive pour les paysans."],
    exercices=[
        ("Citez trois cultures commerciales tropicales.", "Cacao, café, hévéa, palmier à huile, canne à sucre, coton (trois suffisent)."),
        ("Quel est le principal risque d’une monoculture d’exportation ?", "La dépendance aux variations des cours mondiaux et aux aléas climatiques."),
    ], duree="2 h")

L11 = mkg(11, "Les formes de mise en valeur agricole dans les pays tropicaux : les mutations récentes", "🚜", "Deuxième partie",
    retenir=[
        "Les mutations récentes visent à augmenter la production : intensification, irrigation, mécanisation, engrais et semences améliorées.",
        "Elles transforment les campagnes : agro-industrie, agriculture contractuelle, développement des cultures maraîchères près des villes.",
        "Elles soulèvent des enjeux : sécurité alimentaire, environnement, accès à la terre (accaparements de terres).",
    ],
    formules=[[dt("Idée clé"), hl("productivité = production ÷ surface (ou ÷ travailleur)")]],
    vocab=["<b>Intensification</b> : hausse de la production par hectare grâce aux intrants et au travail.", "<b>Agro-industrie</b> : agriculture liée à la transformation industrielle des produits.", "<b>Accaparement de terres</b> : acquisition de grandes surfaces agricoles par des investisseurs, souvent étrangers."],
    sections=[
        ("Produire plus", "<p>Les pays tropicaux ont développé des périmètres irrigués, des semences sélectionnées et l’usage d’engrais. La mécanisation, même partielle, réduit la pénibilité du travail. Ces changements augmentent les rendements là où ils sont appliqués.</p>"),
        ("Des campagnes qui se transforment", "<p>Les cultures maraîchères se développent autour des villes pour les besoins urbains. L’agriculture contractuelle lie des paysans et des entreprises qui fournissent semences et intrants en échange de la récolte.</p><p>Mais ces mutations profitent inégalement : les grands exploitants gagnent, les petits paysans peuvent perdre l’accès à la terre.</p>"),
    ],
    exemples=[("Le maraîchage périurbain", "<p>Autour de Dakar et des grandes villes, les jardins maraîchers approvisionnent les marchés en légumes frais. Cette agriculture proche des consommateurs est une réponse à la demande urbaine.</p>")],
    methode=["Présenter une mutation par ses causes, ses formes et ses effets.", "Nuancer : progrès pour certains, fragilité pour d’autres.", "Relier au contexte (urbanisation, demande alimentaire, climat)."],
    pieges=["Présenter la mécanisation comme une solution unique, sans parler des coûts ou de l’endettement.", "Confondre irrigation et agriculture pluviale."],
    exercices=[
        ("Quelle est la différence entre intensification et extensification ?", "L’intensification augmente la production sur la même surface ; l’extensification augmente les surfaces cultivées."),
        ("Pourquoi les cultures maraîchères se développent-elles près des villes ?", "Parce que la demande urbaine est forte et que les produits frais se vendent vite et près des consommateurs."),
    ], duree="2 h")
