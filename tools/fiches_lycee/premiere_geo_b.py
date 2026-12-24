# -*- coding: utf-8 -*-
# Géographie de Première : leçons 12 à 23. Intitulés repris du programme officiel (Office du Baccalauréat, Sénégal).
# Contenu rédigé par une IA, non officiel : à relire par un professeur.
from .modele import hl, dt
from .premiere_geo_a import mkg

L12 = mkg(12, "L’évolution des formes de mise en valeur agricole en Europe", "🇪🇺", "Deuxième partie",
    retenir=[
        "En Europe, la révolution agricole (XVIIIe–XXe siècles) a fait passer l’agriculture de la subsistance à la production de masse.",
        "La Politique agricole commune (PAC), mise en place à partir de 1962, a soutenu la production et l’installation des agriculteurs.",
        "L’agriculture européenne est aujourd’hui très productive, mais elle emploie une faible part des actifs et pose des questions environnementales.",
    ],
    formules=[[dt("Repère"), hl("ancienne agriculture : assolement triennal et jachère · moderne : engrais, mécanisation, spécialisation")]],
    vocab=["<b>Révolution agricole</b> : ensemble de transformations qui augmentent la productivité agricole.", "<b>PAC</b> : politique commune de l’Union européenne pour l’agriculture.", "<b>Exode rural</b> : départ des campagnes vers les villes."],
    sections=[
        ("De la subsistance à la productivité", "<p>Jusqu’au XVIIIe siècle, l’Europe pratique souvent un assolement triennal avec jachère. Les progrès (plantes fourragères, engrais, outils, puis mécanisation) permettent de nourrir une population en hausse et de libérer des bras pour l’industrie.</p>"),
        ("La PAC et ses effets", "<p>La PAC garantit des prix et soutient les revenus. Elle a permis une forte hausse de la production, puis des excédents. Depuis les années 1990, elle évolue vers un soutien plus lié à l’environnement et à la qualité.</p><p>Les exploitations se sont agrandies, le nombre d’agriculteurs a fortement baissé, et les paysages se sont transformés (remembrement).</p>"),
    ],
    exemples=[("Mutations contemporaines", "<p>L’agriculture biologique, les circuits courts et l’agriculture de précision sont des réponses récentes aux attentes des consommateurs et aux contraintes environnementales.</p>")],
    methode=["Dater les grandes étapes et les replacer dans leur contexte économique.", "Expliquer le rôle de la PAC par ses objectifs et ses effets.", "Nuancer : productivité élevée, mais emploi réduit et impacts écologiques."],
    pieges=["Confondre PAC et politique nationale.", "Dire que la productivité européenne est liée à la seule mécanisation."],
    exercices=[
        ("Citez une conséquence de la PAC sur les exploitations.", "L’agrandissement des exploitations et la baisse du nombre d’agriculteurs (ou : la hausse de la production)."),
        ("Quel phénomène accompagne la révolution agricole européenne ?", "L’exode rural, c’est-à-dire le départ de main-d’œuvre des campagnes vers les villes et l’industrie."),
    ], duree="2 h")

L13 = mkg(13, "Les formes modernes de mise en valeur agricole dans les pays neufs", "🌽", "Deuxième partie",
    retenir=[
        "Les pays neufs sont des espaces peuplés récemment par des colons, peu densément peuplés, à grande disponibilité de terres (Amérique du Nord, Australie, Argentine, etc.).",
        "L’agriculture y est extensive, très mécanisée, tournée vers l’exportation de céréales et de viande.",
        "Ces espaces illustrent une agriculture de grandes exploitations, à forte productivité par travailleur.",
    ],
    formules=[[dt("Opposition"), hl("productivité par hectare (intensive) ↔ productivité par travailleur (extensive)")]],
    vocab=["<b>Agriculture extensive</b> : faible rendement par hectare mais grandes surfaces et peu de main-d’œuvre.", "<b>Exploitation céréalière</b> : grande exploitation de blé, maïs ou soja.", "<b>Pays neuf</b> : territoire colonisé récemment, avec de vastes terres disponibles."],
    sections=[
        ("Des espaces vastes et peu peuplés", "<p>Dans les pays neufs, la terre est abondante et la main-d’œuvre rare. Les exploitations sont donc très grandes, et l’agriculture est fortement mécanisée. Un seul agriculteur peut cultiver des centaines d’hectares.</p>"),
        ("Une agriculture tournée vers le marché", "<p>La production est destinée à l’exportation : céréales, oléagineux, viande. Elle est organisée autour de grandes entreprises, de coopératives et de filières bien structurées, avec des technologies avancées (irrigation par pivot, semis direct, suivi par satellite).</p>"),
    ],
    exemples=[("Le Middle West américain", "<p>Les grandes plaines américaines (Middle West) produisent maïs et soja à grande échelle, avec des exploitations de plusieurs centaines d’hectares.</p>")],
    methode=["Caractériser une agriculture par la taille des exploitations, la mécanisation et la destination de la production.", "Comparer avec les agricultures des pays tropicaux (leçons 9 à 11).", "Expliquer le caractère « neuf » par l’histoire du peuplement."],
    pieges=["Confondre pays neufs et pays en développement.", "Dire que l’agriculture extensive est forcément peu productive : elle l’est par hectare, pas par travailleur."],
    exercices=[
        ("Pourquoi une agriculture extensive est-elle possible dans les pays neufs ?", "Parce que la terre est abondante et peu chère, et que la mécanisation permet de cultiver de grandes surfaces avec peu de main-d’œuvre."),
        ("Citez une production typique de ces grandes exploitations.", "Céréales (blé, maïs), soja, élevage bovin (une seule réponse suffit)."),
    ], duree="2 h")

L14 = mkg(14, "La pêche : formes traditionnelle et moderne", "🎣", "Deuxième partie",
    retenir=[
        "La pêche traditionnelle (artisanale) utilise de petites embarcations, des filets et des techniques simples, pour un usage local et familial.",
        "La pêche moderne utilise des navires industriels, des chaluts et des techniques de repérage ; elle vise l’exportation et les marchés de masse.",
        "La pêche pose des enjeux de surexploitation, de conflits d’accès aux zones de pêche et de durabilité des ressources.",
    ],
    formules=[[dt("Idée clé"), hl("une ressource renouvelable mais fragile : au-delà d’un seuil, les stocks s’effondrent")]],
    vocab=["<b>Pêche artisanale</b> : pêche à petite échelle, avec pirogues et filets, pour l’emploi local.", "<b>Chalutage</b> : pêche en traînant un filet dans l’eau.", "<b>Surpêche</b> : prélèvement supérieur à la capacité de renouvellement des stocks."],
    sections=[
        ("La pêche traditionnelle", "<p>La pêche artisanale mobilise des pêcheurs sur des pirogues ou des barques, près des côtes ou des estuaires. Elle fournit de la nourriture et des emplois pour des familles entières (transformation, commerce, réparation des filets).</p>"),
        ("La pêche moderne et ses enjeux", "<p>Les navires industriels sillonnent les grandes zones de pêche et pratiquent le chalutage. Ils peuvent concurrencer les pêcheurs artisanaux, et la surpêche menace certaines espèces. Des accords de pêche, des quotas et des zones protégées tentent de limiter ces effets.</p><p>L’aquaculture (élevage de poissons ou de crustacés) se développe pour compléter la pêche de capture.</p>"),
    ],
    exemples=[("La pêche au Sénégal", "<p>Au Sénégal, la pêche artisanale est une activité majeure, avec des pirogues sur le littoral. Les ressources comme la sardinelle sont menacées par la surexploitation, ce qui suscite des débats sur la gestion des stocks.</p>")],
    methode=["Opposer pêche artisanale et pêche industrielle par les moyens, l’échelle et le marché.", "Présenter les enjeux environnementaux et sociaux.", "Donner un exemple concret de zone ou d’espèce."],
    pieges=["Dire que la pêche est une ressource inépuisable.", "Confondre pêche et aquaculture."],
    exercices=[
        ("Citez une différence entre pêche artisanale et pêche moderne.", "La pirogue et le filet (artisanale) contre le navire industriel et le chalutage (moderne)."),
        ("Qu’est-ce que la surpêche ?", "Un prélèvement qui dépasse la capacité de renouvellement des stocks de poissons."),
    ], duree="1 h 30")

L15 = mkg(15, "La ville : définition et fonctions", "🏙️", "Troisième partie",
    retenir=[
        "Une ville est une agglomération de population dense où se concentrent des activités et des fonctions ; son seuil statistique varie selon les pays.",
        "Une ville remplit des fonctions : résidentielle, économique, administrative, de services, culturelle, de transport.",
        "Plus une ville est grande et diversifiée en fonctions, plus elle rayonne et attire.",
    ],
    formules=[[dt("Idée clé"), hl("ville = concentration (population, activités, pouvoir) + rayonnement sur un territoire")]],
    vocab=["<b>Agglomération</b> : ensemble bâti continu de population.", "<b>Fonction urbaine</b> : rôle principal d’une ville (administrative, économique, etc.).", "<b>Rayonnement</b> : capacité d’une ville à attirer et à influencer au-delà de ses limites."],
    sections=[
        ("Définir une ville", "<p>Une ville se distingue par sa densité, la diversité de ses activités et la présence de services. Les seuils de population qui définissent une ville varient d’un pays à l’autre ; il faut donc toujours préciser le critère retenu.</p>"),
        ("Les fonctions de la ville", "<p>La ville est un centre administratif (capitale, préfecture), économique (industrie, commerce, banques), de services (santé, éducation, transports), culturel (universités, musées) et résidentiel. Plus une ville cumule ces fonctions, plus elle est puissante.</p>"),
    ],
    exemples=[("Dakar", "<p>Dakar, capitale du Sénégal, cumule des fonctions administratives, portuaires, économiques et universitaires, et attire une grande part de la population et des investissements du pays.</p>")],
    methode=["Définir la ville selon un critère clair.", "Identifier les fonctions d’une ville donnée à partir de documents.", "Hiérarchiser les fonctions selon leur importance."],
    pieges=["Confondre ville et capitale : toutes les villes ne sont pas des capitales.", "Oublier que les seuils varient selon les pays."],
    exercices=[
        ("Citez trois fonctions d’une ville.", "Administrative, économique, de services, culturelle, résidentielle (trois suffisent)."),
        ("Pourquoi les seuils de définition d’une ville varient-ils ?", "Parce que chaque pays fixe ses propres critères statistiques (taille de population, densité, statut administratif)."),
    ], duree="1 h 30")

L16 = mkg(16, "Diversité des processus et des formes d’urbanisation dans le monde", "🌆", "Troisième partie",
    retenir=[
        "L’urbanisation est la hausse de la part de la population qui vit en ville ; la population urbaine a dépassé la population rurale dans le monde vers 2007.",
        "Elle résulte de la croissance naturelle, de l’exode rural et des migrations internationales.",
        "Ses formes varient : métropoles, mégapoles, villes nouvelles, bidonvilles, périurbanisation.",
    ],
    formules=[[dt("Taux d’urbanisation"), hl("population urbaine ÷ population totale × 100")]],
    vocab=["<b>Métropole</b> : grande ville qui concentre les fonctions de rang supérieur dans une région.", "<b>Mégapole</b> : agglomération de plus de 10 millions d’habitants.", "<b>Périurbanisation</b> : extension de l’urbain vers les espaces ruraux voisins."],
    sections=[
        ("Des processus différents", "<p>Dans les pays développés, l’urbanisation est ancienne et a ralenti : elle se fait surtout par périurbanisation. Dans les pays en développement, elle est très rapide et repose surtout sur la croissance naturelle et l’exode rural.</p>"),
        ("Des formes variées", "<p>Les métropoles et mégapoles concentrent les activités et les pouvoirs. Les villes nouvelles sont planifiées. Les bidonvilles et quartiers spontanés témoignent d’une urbanisation qui dépasse les capacités d’accueil. La périurbanisation étale les villes dans les campagnes voisines.</p>"),
    ],
    exemples=[("Une croissance très rapide", "<p>Certaines villes d’Afrique et d’Asie ont vu leur population multipliée par plusieurs en quelques décennies, ce qui pose des problèmes de logement, d’eau et de transports.</p>")],
    methode=["Distinguer processus (comment la ville grandit) et formes (à quoi elle ressemble).", "Comparer un pays développé et un pays en développement.", "Relier chaque forme à une cause et à un effet."],
    pieges=["Confondre urbanisation et croissance urbaine (la première mesure la part urbaine, la seconde la hausse des effectifs).", "Dire que toutes les villes du monde croissent au même rythme."],
    exercices=[
        ("Quelle différence entre une métropole et une mégapole ?", "La métropole est un centre régional de rang supérieur ; la mégapole dépasse 10 millions d’habitants."),
        ("Citez deux causes de l’urbanisation rapide dans les pays en développement.", "La croissance naturelle, l’exode rural (ou les migrations vers les villes)."),
    ], duree="2 h")

L17 = mkg(17, "Les activités urbaines : l’industrie et ses mutations", "🏭", "Troisième partie",
    retenir=[
        "L’industrie urbaine regroupe la production de biens : extraction, transformation, artisanat et industries de pointe.",
        "Les mutations industrielles comprennent la délocalisation, la désindustrialisation dans certains pays et la création de zones spécialisées.",
        "Les zones industrielles et les zones franches attirent les investissements grâce à des infrastructures et des avantages fiscaux.",
    ],
    formules=[[dt("Idée clé"), hl("l’industrie se déplace vers les zones à bas coûts, tandis que les pays riches se tournent vers l’innovation")]],
    vocab=["<b>Délocalisation</b> : transfert d’une activité productive vers un autre pays.", "<b>Désindustrialisation</b> : recul de la part de l’industrie dans l’économie.", "<b>Zone franche</b> : espace bénéficiant d’avantages fiscaux et douaniers pour attirer les entreprises."],
    sections=[
        ("Une industrie concentrée dans les villes", "<p>Les villes concentrent les usines, car elles offrent main-d’œuvre, marchés, infrastructures et services. Les industries se regroupent dans des zones industrielles, près des ports et des axes de transport.</p>"),
        ("Des mutations profondes", "<p>Dans les pays développés, l’industrie traditionnelle recule au profit de la haute technologie et des services associés. Dans les pays émergents, de nouvelles industries (textile, électronique, automobile) s’installent, attirées par les coûts et les marchés.</p>"),
    ],
    exemples=[("Zones industrielles au Sénégal", "<p>Dakar et sa périphérie concentrent l’essentiel des industries sénégalaises (agroalimentaire, chimie, matériaux), autour du port et des axes routiers.</p>")],
    methode=["Décrire le type d’industrie et sa localisation.", "Expliquer les mutations par les coûts, les marchés et la technologie.", "Présenter les effets positifs et négatifs pour la ville."],
    pieges=["Dire que l’industrie disparaît : elle se transforme et se déplace.", "Confondre zone industrielle et zone franche."],
    exercices=[
        ("Qu’est-ce qu’une délocalisation ?", "Le transfert d’une activité de production d’un pays vers un autre, généralement pour réduire les coûts."),
        ("Donnez deux facteurs de localisation d’une industrie en ville.", "La main-d’œuvre, les marchés, les infrastructures, le port, les services (deux réponses suffisent)."),
    ], duree="2 h")

L18 = mkg(18, "Les activités urbaines : le commerce, les services et leurs mutations", "🛒", "Troisième partie",
    retenir=[
        "Le commerce urbain va du petit commerce de quartier aux grandes surfaces et aux marchés traditionnels.",
        "Les services (santé, éducation, finance, transports, numérique) sont l’essentiel de l’emploi urbain dans les pays développés.",
        "Une part importante de l’activité urbaine dans les pays en développement relève de l’économie informelle.",
    ],
    formules=[[dt("Tertiarisation"), hl("hausse de la part du tertiaire dans l’emploi et le PIB")]],
    vocab=["<b>Tertiaire</b> : secteur des services et du commerce.", "<b>Économie informelle</b> : activités non déclarées, souvent peu protégées, très présentes en ville.", "<b>Grande surface</b> : vaste commerce concentrant de nombreux produits."],
    sections=[
        ("Commerce et marchés", "<p>Les marchés urbains sont des lieux d’échange essentiels : ils approvisionnent les habitants en produits alimentaires et artisanaux, et créent des emplois. Les grandes surfaces, apparues dans les années 1960 en Occident, se développent aussi dans les grandes villes du Sud.</p>"),
        ("Services et mutations", "<p>La ville concentre les services rares ailleurs : hôpitaux, universités, banques, administrations. Le numérique transforme les services (commerce en ligne, paiements mobiles). L’informel reste une source de revenus pour une grande partie des urbains.</p>"),
    ],
    exemples=[("Dakar", "<p>Les marchés de Dakar combinent commerce traditionnel, petits métiers et services modernes, dans une économie où l’informel tient une place importante.</p>")],
    methode=["Classer les activités commerciales et de services selon leur taille et leur statut.", "Expliquer la tertiarisation par la demande et la technologie.", "Relier l’informel aux difficultés d’emploi et de protection sociale."],
    pieges=["Confondre commerce et services : les deux appartiennent au tertiaire, mais ne sont pas identiques.", "Dire que l’informel est forcément illégal : c’est une économie non déclarée."],
    exercices=[
        ("Qu’est-ce que la tertiarisation ?", "La hausse de la part des services dans l’emploi et la production."),
        ("Citez deux services urbains essentiels.", "Santé, éducation, banque, transports (deux réponses suffisent)."),
    ], duree="1 h 30")

L19 = mkg(19, "La dynamique urbaine et les problèmes des villes", "🚦", "Troisième partie",
    retenir=[
        "La croissance urbaine rapide crée des problèmes : logement insuffisant, bidonvilles, embouteillages, pollution, accès difficile à l’eau et à l’électricité.",
        "Les villes des pays du tiers monde cumulent ces difficultés, avec des moyens financiers limités.",
        "Les réponses : planification, assainissement, transports collectifs, habitat social, participation des habitants.",
    ],
    formules=[[dt("Idée clé"), hl("croissance rapide + moyens limités = déficit d’équipements")]],
    vocab=["<b>Bidonville</b> : quartier d’habitat précaire, sans équipements suffisants.", "<b>Étalement urbain</b> : extension des villes sur de grandes surfaces, souvent peu dense.", "<b>Assainissement</b> : gestion des eaux usées et des déchets."],
    sections=[
        ("Les problèmes", "<p>Le logement manque, et des quartiers spontanés se développent sans services de base. Les déplacements deviennent longs et coûteux, les embouteillages se multiplient, et la pollution atmosphérique augmente. L’accès à l’eau potable et à l’électricité reste inégal.</p>"),
        ("Les réponses possibles", "<p>Les autorités peuvent aménager les quartiers précaires, construire des logements sociaux, développer les transports en commun, améliorer l’assainissement et planifier l’extension urbaine. Les habitants et les associations jouent aussi un rôle dans l’amélioration de leur quartier.</p>"),
    ],
    exemples=[("Dakar", "<p>Dakar connaît l’étalement de sa périphérie, des embouteillages sur les axes principaux et des quartiers à équiper en assainissement. Ces problèmes illustrent la dynamique urbaine des villes du tiers monde.</p>")],
    methode=["Classer les problèmes par thème (habitat, transport, environnement, services).", "Relier chaque problème à sa cause (croissance, pauvreté, planification).", "Proposer des réponses réalistes et en discuter les limites."],
    pieges=["Présenter les bidonvilles comme seulement un problème moral : ce sont aussi des réponses des populations au manque de logements.", "Oublier de proposer des solutions."],
    exercices=[
        ("Citez deux problèmes liés à la croissance urbaine rapide.", "Logement insuffisant, embouteillages, pollution, bidonvilles (deux réponses suffisent)."),
        ("Quelle réponse peut améliorer les déplacements en ville ?", "Le développement des transports en commun (bus, BRT, tramway) et la planification des axes."),
    ], duree="2 h")

L20 = mkg(20, "Les moyens de communication : transports et télécommunications", "🛤️", "Quatrième partie",
    retenir=[
        "Les transports (routes, rail, mer, air) et les télécommunications (téléphonie, internet, fibre) relient les lieux et permettent les échanges.",
        "Les réseaux sont inégalement répartis : ils sont denses dans les pays riches et autour des grandes villes, plus rares dans les zones rurales des pays pauvres.",
        "Les ports et les aéroports sont des nœuds essentiels des réseaux mondiaux.",
    ],
    formules=[[dt("Idée clé"), hl("plus un réseau est dense et rapide, plus il réduit les distances et intègre les territoires")]],
    vocab=["<b>Nœud de transport</b> : lieu où plusieurs réseaux se rencontrent (port, aéroport, gare).", "<b>Corridor</b> : axe de transport majeur reliant des espaces économiques.", "<b>Fracture numérique</b> : inégalité d’accès aux technologies de l’information."],
    sections=[
        ("Transports et réseaux", "<p>Le transport maritime assure l’essentiel des échanges de marchandises. Les routes et les voies ferrées relient les pays et les régions à l’intérieur. L’avion transporte les personnes et des marchandises à forte valeur.</p>"),
        ("Télécommunications", "<p>La téléphonie mobile et internet ont fortement progressé, y compris dans les pays en développement, grâce à des équipements peu coûteux. Mais la fracture numérique persiste entre villes et campagnes, et entre pays riches et pauvres.</p>"),
    ],
    exemples=[("Le port de Dakar", "<p>Le port de Dakar est un nœud majeur de l’Afrique de l’Ouest : il relie le Sénégal aux routes maritimes mondiales et dessert plusieurs pays de la sous-région.</p>")],
    methode=["Distinguer transports (déplacement de personnes et de marchandises) et communications (échange d’informations).", "Localiser les nœuds et les axes sur une carte.", "Présenter les inégalités d’accès."],
    pieges=["Confondre réseau et flux : le réseau est l’infrastructure, le flux est ce qui circule.", "Dire que les télécommunications remplacent totalement les transports."],
    exercices=[
        ("Quel mode de transport assure l’essentiel des échanges de marchandises dans le monde ?", "Le transport maritime."),
        ("Qu’est-ce qu’un nœud de transport ?", "Un lieu où plusieurs réseaux se rencontrent (port, aéroport, gare, carrefour routier)."),
    ], duree="1 h 30")

L21 = mkg(21, "Les techniques d’échanges : troc et monnaie, bourse de valeurs etc.", "💱", "Quatrième partie",
    retenir=[
        "Le troc est un échange direct de biens sans monnaie ; la monnaie facilite les échanges en servant d’intermédiaire, de réserve de valeur et d’unité de compte.",
        "Les marchés financiers (bourses de valeurs) permettent d’échanger des titres (actions, obligations).",
        "La BRVM est la bourse régionale des valeurs mobilières de l’UEMOA, basée à Abidjan.",
    ],
    formules=[[dt("Trois fonctions de la monnaie"), hl("intermédiaire des échanges · réserve de valeur · unité de compte")]],
    vocab=["<b>Troc</b> : échange direct d’un bien contre un autre.", "<b>Bourse de valeurs</b> : marché où s’échangent des titres financiers.", "<b>Action</b> : titre représentant une part du capital d’une entreprise."],
    sections=[
        ("Du troc à la monnaie", "<p>Le troc suppose une double coïncidence des besoins : il est difficile d’échanger un bien contre un autre qui convienne aux deux parties. La monnaie, sous forme de pièces, de billets puis de monnaie scripturale (comptes bancaires), résout ce problème.</p>"),
        ("Les marchés financiers", "<p>Les entreprises se financent en émettant des actions ou des obligations, échangées sur les bourses. Les épargnants peuvent ainsi investir. Ces marchés sont concentrés dans les grandes places financières mondiales, et plus modestes en Afrique.</p>"),
    ],
    exemples=[("La BRVM", "<p>La BRVM relie les pays de l’UEMOA, dont le Sénégal, et permet à des entreprises de la zone de lever des capitaux sur un marché commun.</p>")],
    methode=["Expliquer le problème résolu par la monnaie.", "Distinguer marchés de biens et marchés financiers.", "Donner un exemple concret pour chaque technique."],
    pieges=["Confondre monnaie et richesse.", "Croire que la bourse ne sert qu’aux spéculateurs : elle finance aussi les entreprises."],
    exercices=[
        ("Quel problème la monnaie résout-elle par rapport au troc ?", "La double coïncidence des besoins : elle permet d’échanger sans que l’autre partie veuille exactement le bien proposé."),
        ("Qu’est-ce qu’une action ?", "Un titre qui représente une part du capital d’une entreprise."),
    ], duree="1 h 30")

L22 = mkg(22, "L’organisation du commerce mondial et l’échange inégal", "🚢", "Quatrième partie",
    retenir=[
        "Le commerce mondial est organisé autour de grands flux entre régions (Asie, Amérique du Nord, Europe) et de règles fixées par l’OMC, créée en 1995.",
        "L’échange inégal désigne la situation où les pays exportateurs de matières premières reçoivent peu en échange de leurs produits face aux produits manufacturés.",
        "Les cours des matières premières sont instables, ce qui fragilise les pays qui en dépendent.",
    ],
    formules=[[dt("Idée clé"), hl("termes de l’échange = prix des exportations ÷ prix des importations")]],
    vocab=["<b>OMC</b> : Organisation mondiale du commerce, chargée des règles du commerce entre pays.", "<b>Matière première</b> : produit brut (minerai, pétrole, produit agricole) non transformé.", "<b>Termes de l’échange</b> : rapport entre le prix des exportations et celui des importations."],
    sections=[
        ("Une organisation du commerce mondial", "<p>Les échanges sont concentrés entre quelques grandes zones : Asie de l’Est, Amérique du Nord, Europe. Les ports et les routes maritimes en sont les axes principaux. L’OMC (1995) succède au GATT (1947) et fixe des règles communes de commerce.</p>"),
        ("L’échange inégal", "<p>Les pays qui exportent surtout des matières premières subissent des cours instables et voient leurs termes de l’échange se dégrader quand le prix de leurs produits baisse par rapport à celui des produits manufacturés qu’ils importent. Leur développement est alors plus difficile.</p>"),
    ],
    exemples=[("Une matière première sénégalaise", "<p>L’arachide, le poisson et le phosphate ont longtemps été exportés bruts ou peu transformés. Les variations de prix ont pesé sur les revenus du pays.</p>")],
    methode=["Présenter les grands flux et leurs acteurs.", "Expliquer l’échange inégal par les termes de l’échange.", "Nuancer : certains pays en développement profitent de la croissance des échanges."],
    pieges=["Dire que tous les pays du Sud sont perdants : la situation dépend des produits.", "Confondre OMC et Union européenne."],
    exercices=[
        ("Quelle organisation fixe les règles du commerce mondial ?", "L’Organisation mondiale du commerce (OMC), créée en 1995."),
        ("Que se passe-t-il si les prix des exportations baissent alors que ceux des importations restent stables ?", "Les termes de l’échange se dégradent : il faut exporter davantage pour payer la même quantité d’importations."),
    ], duree="2 h")

L23 = mkg(23, "Les espaces d’intégration économique : problématique et organisation", "🤝", "Conclusion",
    retenir=[
        "L’intégration économique réunit des États qui suppriment progressivement les barrières aux échanges et coordonnent leurs politiques.",
        "Il existe plusieurs niveaux : zone de libre-échange, union douanière, marché commun, union économique et monétaire.",
        "Le programme cite la CEDEAO, l’UEMOA, l’Union européenne et l’ALENA (remplacé en 2020 par l’ACEUM).",
    ],
    formules=[[dt("Les étapes"), hl("zone de libre-échange → union douanière → marché commun → union économique et monétaire")]],
    vocab=["<b>Union douanière</b> : libre-échange entre les membres et tarif extérieur commun.", "<b>Marché commun</b> : libre circulation des biens, des services, des capitaux et des personnes.", "<b>CEDEAO</b> : Communauté économique des États de l’Afrique de l’Ouest, créée en 1975."],
    sections=[
        ("Problématique : pourquoi s’intégrer ?", "<p>Les États s’intègrent pour élargir leurs marchés, attirer les investissements, mutualiser des infrastructures et peser davantage dans les négociations internationales. L’intégration suppose de renoncer en partie à la souveraineté économique au profit d’institutions communes.</p>"),
        ("Organisation des grands ensembles", "<p>La CEDEAO (1975) regroupe des États d’Afrique de l’Ouest, dont le Sénégal, et vise la libre circulation et une union économique. L’UEMOA (1994) regroupe des États qui partagent le franc CFA et une union monétaire. L’Union européenne est allée le plus loin, avec un marché unique et une monnaie commune pour une partie de ses membres. L’ALENA (1994) reliait le Canada, les États-Unis et le Mexique avant d’être remplacé en 2020 par l’ACEUM.</p>"),
    ],
    exemples=[("Le Sénégal dans l’intégration", "<p>Le Sénégal appartient à la CEDEAO et à l’UEMOA : il bénéficie d’un marché plus large et d’une monnaie commune avec d’autres pays de la zone, tout en étant lié aux règles communes.</p>")],
    methode=["Présenter le niveau d’intégration atteint par chaque espace.", "Comparer les ensembles (étapes, monnaie, institutions).", "Conclure sur les avantages et les limites de l’intégration."],
    pieges=["Confondre CEDEAO et UEMOA : l’UEMOA est un ensemble plus intégré, dans la même zone géographique.", "Oublier de citer la date de création des ensembles."],
    exercices=[
        ("Quelle différence entre une zone de libre-échange et une union douanière ?", "L’union douanière ajoute un tarif extérieur commun aux membres, alors que la zone de libre-échange laisse chaque pays fixer ses droits de douane face aux pays tiers."),
        ("Citez deux ensembles d’intégration économique dont le Sénégal est membre.", "La CEDEAO et l’UEMOA."),
    ], duree="1 h")

GEO_B = [L12, L13, L14, L15, L16, L17, L18, L19, L20, L21, L22, L23]
