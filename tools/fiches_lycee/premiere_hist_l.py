# -*- coding: utf-8 -*-
"""Parcours Histoire Première L1/L2 : 23 leçons, programme CNHG septembre 2004."""
from copy import deepcopy
from html import escape
from .modele import fig,dt,hl
from .premiere_hist_a import H_A,mkh
from .premiere_hist_b import H_B
from .premiere_hist_c import H_C

SRC=('Programme de la Commission nationale d’histoire et de géographie, septembre 2004, '
     '<a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Histoire_Tle.pdf#page=24">Office du Baccalauréat, Première (PDF p.24–25)</a>. '
     'Fiche pédagogique originale ou adaptée du site, non officielle, à faire relire par le professeur.')
AFR='<a href="https://www.unesco.org/en/general-history-africa?hub=378">UNESCO, Histoire générale de l’Afrique, volumes VI–VIII</a>'
NEW=[
  [
    2,
    "Conséquences économiques, politiques, sociales et culturelles de la révolution industrielle",
    "🏙️",
    [
      "La hausse de la production et l'expansion des échanges s'accompagnent de profondes transformations du travail.",
      "La croissance des villes et de la bourgeoisie industrielle va de pair avec des inégalités et des revendications ouvrières.",
      "Les transformations politiques et culturelles sont progressives et différentes selon les régions."
    ],
    [
      [
        "Une économie et un espace transformés",
        "L'industrialisation accroît la capacité de produire et favorise la concentration des activités. Les réseaux ferroviaires et les ports relient les régions, tandis que banques et sociétés par actions facilitent certains investissements. Les activités agricoles et artisanales ne disparaissent pas pour autant."
      ],
      [
        "Sociétés, droits et culture",
        "L'urbanisation s'accompagne de nouveaux quartiers, de difficultés de logement et de santé, mais aussi de services et de transports. Les ouvriers et ouvrières organisent leurs revendications. Presse, alphabétisation, techniques de communication et débats publics contribuent à des changements culturels. Ces progrès restent inégaux."
      ]
    ],
    "Une famille quitte une campagne pour une ville d'usines : les revenus, les horaires, le logement et les déplacements peuvent se transformer. Ce modèle aide à relier économie et expérience sociale sans prétendre décrire toutes les familles.",
    [
      [
        "Quelles deux transformations économiques peut-on distinguer ?",
        "Augmentation des capacités productives et développement des réseaux d'échange et de financement."
      ],
      [
        "Pourquoi l'urbanisation ne se réduit-elle pas à un progrès social ?",
        "Elle crée des emplois et des services mais peut aussi entraîner surpeuplement, difficultés sanitaires et inégalités."
      ],
      [
        "Sujet type : « L'industrialisation transforme-t-elle toute la société européenne ? » Construis un plan.",
        "I. Production, marchés et villes ; II. Classes sociales et mobilisations ; III. Nouveaux modes de vie et progrès inégaux. Une conclusion doit distinguer changements majeurs et continuités."
      ]
    ],
    "",
    ""
  ],
  [
    4,
    "Rappel méthodologique sur la dissertation et le commentaire",
    "📝",
    [
      "La dissertation construit une démonstration ; le commentaire interprète un document en le replaçant dans son contexte.",
      "Une problématique transforme un sujet en question précise, sans ajouter une question étrangère.",
      "Les connaissances servent à expliquer le document et l'argumentation, pas à remplacer l'analyse."
    ],
    [
      [
        "La dissertation",
        "Lis le sujet et repère les limites spatiales et chronologiques. Définis les mots importants ; formule une question centrale. Le plan est une réponse organisée en axes, chacune illustrée de faits datés et expliqués. L'introduction situe le sujet, pose la problématique et annonce le plan. La conclusion répond à la question."
      ],
      [
        "Le commentaire historique",
        "Présente la nature, l'auteur, la date, le destinataire et la source si ces renseignements sont disponibles. Analyse ce que le document affirme, cite seulement un élément utile, explique avec les connaissances et souligne les limites. Distingue le point de vue du document et les faits établis."
      ]
    ],
    "Sujet fictif : « La révolution industrielle a-t-elle changé la vie des travailleurs ? » Une problématique utile est : comment les nouvelles formes de production transforment-elles le travail et les rapports sociaux ? Le plan peut opposer les changements matériels et les revendications sociales, puis montrer des différences selon les secteurs.",
    [
      [
        "Transforme « Les causes de l'impérialisme européen » en question centrale.",
        "Quels facteurs économiques, politiques et idéologiques expliquent l'expansion impérialiste européenne ?"
      ],
      [
        "Un texte a été écrit par un administrateur colonial. Pourquoi identifier l'auteur ?",
        "Sa position peut déterminer son vocabulaire et les intérêts défendus ; on confronte son récit à d'autres sources."
      ],
      [
        "Sujet type : « Les conséquences de l'industrialisation en Europe ». Rédige une introduction en quatre étapes.",
        "Situer le XIXe siècle ; définir industrialisation ; poser la question des transformations économiques et sociales ; annoncer I. production et échanges, II. villes et travail, III. idées, droits et limites."
      ]
    ],
    "",
    ""
  ],
  [
    6,
    "Carte commentée des positions en 1870",
    "🗺️",
    [
      "La carte d'époque permet de repérer des zones de présence européenne, sans confondre comptoir, influence et contrôle territorial.",
      "Au XIXe siècle, de nombreux États et sociétés africains demeurent autonomes ; la présence coloniale européenne est surtout circonscrite.",
      "Une carte historique exprime aussi le savoir et le regard de son producteur : on doit la dater et la confronter à d'autres sources."
    ],
    [
      [
        "Lire la carte d'époque",
        "Le document conservé à l'University of Alabama Map Library (atlas publié à Gotha en 1870) est un support de lecture historique. Repère son titre, sa légende, la date et l'échelle. Observe particulièrement les littoraux et les appellations : elles ne correspondent pas forcément aux frontières actuelles."
      ],
      [
        "Des positions très inégales",
        "Au Sénégal et sur d'autres littoraux ouest-africains, les Européens possèdent des établissements commerciaux ou des territoires de contrôle variable. En Afrique australe et en Afrique du Nord, des formes différentes de colonisation existent. Il faut distinguer les situations dans le temps et éviter de colorier tout l'arrière-pays comme déjà conquis."
      ]
    ],
    "Méthode : à partir de la carte liée, repère un littoral, une implantation et un espace dont la carte ne permet pas de définir clairement la souveraineté. Écris une légende qui distingue document et interprétation.",
    [
      [
        "Pourquoi ne faut-il pas projeter les frontières d'aujourd'hui sur 1870 ?",
        "Les États, royaumes et limites politiques ont changé ; les cartes coloniales utilisaient aussi des catégories et représentations propres à leur époque."
      ],
      [
        "Quelle différence entre un comptoir et une colonie ?",
        "Le comptoir est un établissement d'échange ; une colonie implique une domination politique et administrative sur un territoire. Les situations historiques peuvent évoluer."
      ],
      [
        "Commentaire guidé : compare une implantation littorale et un espace intérieur sur la carte consultable.",
        "Présente le document et sa date, relève les noms et symboles de la légende sans extrapoler, puis explique l'inégale implantation européenne et les limites de l'information cartographique."
      ]
    ],
    "https://alabamamaps.ua.edu/historicalmaps/africa/index1851-1875.html",
    "Cartes historiques de l'Afrique (carte de Gotha, 1870), University of Alabama"
  ],
  [
    8,
    "Carte commentée des positions en 1914",
    "🗺️",
    [
      "La carte de 1914 montre l'extension considérable de la domination coloniale, sans signifier que les résistances ont cessé.",
      "Les territoires administrés par des puissances européennes sont nombreux ; le Liberia et l'Éthiopie conservent leur indépendance formelle à cette date.",
      "Les cartes historiques distinguent des statuts souverains ou coloniaux, à replacer dans leur contexte."
    ],
    [
      [
        "Une carte produite en 1914",
        "La carte Wagner & Debes conservée par la Library of Congress utilise différentes couleurs pour les possessions coloniales. Lis sa légende d'époque, repère les puissances et les espaces représentés. Certaines désignations territoriales ont changé depuis 1914."
      ],
      [
        "Comparer 1870 et 1914",
        "Entre les deux dates, le contrôle colonial s'étend fortement. L'Afrique occidentale française, les possessions britanniques, allemandes, portugaises, belges, italiennes et d'autres ressortent dans les sources. Toutefois la carte est un document construit qui peut mettre en avant des revendications plutôt qu'une maîtrise effective uniforme."
      ]
    ],
    "En choisissant deux territoires d'Afrique occidentale et un autre d'Afrique orientale, décris les couleurs de la carte et explique ce que montre la légende. Ne transforme pas la couleur en preuve d'un contrôle identique dans chaque localité.",
    [
      [
        "Identifie deux États qui n'étaient pas formellement colonies européennes en 1914.",
        "Liberia et Éthiopie."
      ],
      [
        "Que change la comparaison avec 1870 ?",
        "Elle montre l'ampleur de l'expansion du contrôle colonial. Il faut distinguer la portée juridique de la couleur et le contrôle effectif."
      ],
      [
        "Sujet type : « Comparez les positions européennes en Afrique en 1870 et en 1914. »",
        "I. Des implantations encore limitées et inégales en 1870 ; II. Une colonisation étendue en 1914 ; III. Permanence des sociétés et des résistances, limites du document."
      ]
    ],
    "https://www.loc.gov/item/2021668660",
    "Carte originale Africa, 1914, Library of Congress"
  ],
  [
    10,
    "Confection de dossiers sur la résistance locale",
    "📂",
    [
      "Un dossier doit partir d'une question précise et réunir des documents identifiés.",
      "Les résistances africaines ne sont pas uniquement militaires : actions politiques, culturelles, religieuses et refus sociaux comptent.",
      "Une source orale est une source historique à traiter avec contexte, respect et confrontation."
    ],
    [
      [
        "Délimiter une enquête locale",
        "Choisis une localité, une période et une question : quels acteurs ont contesté une domination ? Quelles formes ont pris les résistances ? Rassemble un ouvrage historique fiable, une carte ou un document d'archive et, si possible, une tradition orale contextualisée. Note toujours les références."
      ],
      [
        "Comparer et présenter",
        "Fais une fiche par source : origine, date, auteur, contenu, point de vue, limites. Repère accords et divergences. Structure l'exposé en introduction, contexte, formes de résistance, effets et héritages, conclusion. N'invente pas de témoignages et respecte les personnes citées."
      ]
    ],
    "Dossier d'entraînement sur les résistances au Sénégal : préparer une chronologie courte de la contestation de la domination, distinguer acteurs, objectifs et formes ; le nom de Lat Dior peut être un point de départ, mais consulter une source historique et une source locale avant d'affirmer un détail.",
    [
      [
        "Quelle est la première étape ?",
        "Définir question, lieu et période, puis rechercher des sources."
      ],
      [
        "Deux témoignages ne s'accordent pas. Faut-il en supprimer un ?",
        "Non : identifier leurs dates, positions et conditions de production, puis comparer avec des documents indépendants."
      ],
      [
        "Sujet type : construis un plan d'exposé sur une résistance locale.",
        "Introduction géographique et historique ; I. Contexte et acteurs ; II. Formes de résistance ; III. Conséquences, mémoire et sources. Terminer par une réponse nuancée."
      ]
    ],
    "https://www.unesco.org/en/general-history-africa?hub=378",
    "UNESCO, Histoire générale de l'Afrique, volumes VI–VII"
  ],
  [
    14,
    "L’Afrique dans la première guerre mondiale",
    "🌍",
    [
      "La Première Guerre mondiale touche aussi les sociétés africaines, mobilisées par les puissances coloniales.",
      "Des Africains servent dans les armées et les économies de guerre ; l'expérience varie selon les régions et les individus.",
      "Après la guerre, la redistribution de territoires et les revendications politiques contribuent à modifier les relations coloniales."
    ],
    [
      [
        "Une guerre vécue en Afrique et au-delà",
        "Les colonies fournissent des soldats, des travailleurs, des produits et des ressources. Dans certaines régions, des combats ont lieu également sur le continent. La mobilisation a des conséquences sur les familles, les économies et les conditions de vie. Il faut éviter de réduire les Africains à un rôle passif."
      ],
      [
        "Réorganisations et revendications",
        "Après la défaite allemande, certaines anciennes colonies sont administrées sous mandat de la Société des Nations. Des anciens combattants et des organisations politiques revendiquent des droits, tandis que les systèmes coloniaux demeurent. Les trajectoires ne sont ni uniformes ni immédiatement indépendantes."
      ]
    ],
    "Un document sur le recrutement de travailleurs ou de soldats peut être comparé à un témoignage de famille : la première source renseigne sur les objectifs administratifs, la seconde sur l'expérience sociale. L'intérêt est de croiser les points de vue.",
    [
      [
        "Cite deux formes de participation africaine à la guerre.",
        "Mobilisation militaire ou de travailleurs, approvisionnement en produits, contributions économiques ; plusieurs formes possibles."
      ],
      [
        "Pourquoi les conséquences sont-elles aussi politiques ?",
        "La redistribution de territoires et l'expérience de guerre posent des questions de droits et de pouvoir, sans supprimer immédiatement la colonisation."
      ],
      [
        "Sujet type : « L’Afrique est-elle seulement spectatrice de la Première Guerre mondiale ? »",
        "I. Participation africaine à la guerre et aux économies ; II. Conséquences sociales et territoriales ; III. Revendications politiques et continuité coloniale."
      ]
    ],
    "https://www.unesco.org/en/articles/first-world-war-and-its-consequences-africa-0",
    "UNESCO, The First World War and its consequences in Africa"
  ],
  [
    17,
    "La montée du fascisme et la crise économique des années 30",
    "📉",
    [
      "Les années 1930 sont marquées par une crise économique mondiale et la fragilisation de nombreux régimes.",
      "Les fascismes sont des régimes et mouvements autoritaires, nationalistes et hostiles au pluralisme démocratique.",
      "La crise ne produit pas partout la même réponse : les institutions, les choix politiques et les contextes nationaux comptent."
    ],
    [
      [
        "La crise et sa diffusion",
        "La chute des cours boursiers en 1929 est l'un des épisodes d'une crise qui se diffuse par les banques, le crédit, le commerce, la baisse de la demande et les difficultés de production. Le chômage et la précarité augmentent dans de nombreux pays. L'intervention publique prend des formes diverses."
      ],
      [
        "Fascismes et réponses politiques",
        "En Italie, le fascisme est au pouvoir avant la crise mondiale ; en Allemagne, la crise économique et politique favorise la progression du nazisme, dont le régime élimine les libertés et instaure de graves persécutions. Les États-Unis mettent en œuvre le New Deal ; d'autres pays expérimentent des réponses démocratiques ou autoritaires. Le lien entre crise et fascisme n'est donc pas mécanique."
      ]
    ],
    "Compare l'Italie et l'Allemagne : la première illustre une instauration fasciste antérieure à 1929, la seconde une montée du nazisme dans un contexte de crise. Un facteur économique ne suffit pas à lui seul à expliquer un régime politique.",
    [
      [
        "Pourquoi la crise de 1929 devient-elle internationale ?",
        "Le crédit, les investissements, le commerce et les échanges relient les économies, diffusant les difficultés."
      ],
      [
        "Fascisme et crise sont-ils synonymes ?",
        "Non : le fascisme est un mouvement/régime politique ; la crise est un phénomène économique et social. Certaines réponses à la crise restent démocratiques."
      ],
      [
        "Sujet type : « Dans quelle mesure la crise des années trente favorise-t-elle la montée des fascismes ? »",
        "I. Crise et insécurité sociale ; II. Facteurs politiques et idéologiques ; III. Comparaison des réponses nationales et limites d'une explication unique."
      ]
    ],
    "",
    ""
  ],
  [
    18,
    "La faillite de la sécurité collective",
    "🕊️",
    [
      "La Société des Nations vise à organiser la coopération internationale après la Première Guerre mondiale.",
      "La sécurité collective repose sur des engagements communs de règlement des différends et de réaction aux violations du pacte.",
      "Les conflits et tensions des années 1930 révèlent les limites politiques et institutionnelles de cette organisation."
    ],
    [
      [
        "L'objectif de la SDN",
        "Le Pacte de la Société des Nations, intégré aux traités de paix, prévoit des mécanismes pour traiter les différends et préserver l'indépendance des membres. Les articles 10, 11 et 16 sont utiles pour comprendre l'idée de solidarité collective. L'ONU donne accès au texte historique."
      ],
      [
        "Pourquoi le système s'affaiblit",
        "Les absences et retraits de grandes puissances, les divergences d'intérêts, les difficultés à appliquer des mesures communes et la montée des politiques expansionnistes fragilisent la SDN. Les crises liées à la Mandchourie, l'Éthiopie et les tensions européennes montrent les limites du système sans qu'un seul événement suffise à expliquer la guerre."
      ]
    ],
    "Commentaire : une disposition du Pacte protège en principe l'intégrité territoriale des États membres. Compare cet objectif à la difficulté de le faire respecter lorsque les gouvernements ne réagissent pas de manière coordonnée.",
    [
      [
        "Définis la sécurité collective.",
        "Principe selon lequel la sécurité de chaque État repose sur des engagements et une réaction commune face aux menaces définies par les accords."
      ],
      [
        "Pourquoi le texte d'un pacte ne garantit-il pas à lui seul la paix ?",
        "Son application dépend des institutions, des moyens et de la volonté des États de respecter leurs engagements."
      ],
      [
        "Sujet type : « Les limites de la Société des Nations ont-elles contribué à la montée des tensions ? »",
        "I. Espoirs du système ; II. Faiblesses d'application et divergences ; III. Grandes crises, autres causes de la guerre et héritage institutionnel."
      ]
    ],
    "https://www.un.org/unispal/en/document/auto-insert-199451",
    "Pacte de la Société des Nations, document historique reproduit par l'ONU"
  ],
  [
    21,
    "Le Sénégal dans l’entre-deux-guerres (évolution politique, sociale et économique)",
    "🇸🇳",
    [
      "Le Sénégal colonial s'inscrit dans l'Afrique occidentale française, avec des statuts politiques et sociaux inégaux.",
      "À côté de la croissance des villes, l'économie d'exportation de l'arachide dépend des marchés et des transports.",
      "La crise mondiale des années 1930 détériore les conditions de vie et renforce les débats sociaux et politiques."
    ],
    [
      [
        "Évolution politique et sociale",
        "Le statut des habitants des quatre communes et celui des autres populations ne se confondent pas. Les droits politiques, les associations, la presse et les débats urbains évoluent. Dakar, Saint-Louis et Rufisque ont des rôles distincts ; les sociétés rurales et les réseaux confrériques jouent aussi un rôle important."
      ],
      [
        "Une économie dépendante",
        "L'arachide, les maisons de commerce, les chemins de fer et les ports structurent une économie tournée en partie vers l'extérieur. Dakar renforce son rôle commercial. La crise des années 1930 fait baisser les prix de certaines productions, affectant les revenus des cultivateurs et des travailleurs, avec des réponses coloniales centrées notamment sur les infrastructures."
      ]
    ],
    "Étudier la concurrence entre les activités portuaires de Dakar et Rufisque montre le lien entre investissements, réseaux de transport, commerce et organisation urbaine. Le changement de centre commercial ne signifie pas la disparition de toutes les autres activités.",
    [
      [
        "Pourquoi l'économie est-elle sensible à une crise extérieure ?",
        "La dépendance aux exportations et aux prix fixés par des marchés extérieurs expose les revenus et les échanges aux chocs."
      ],
      [
        "Cite une transformation sociale et une politique.",
        "Urbanisation et transformations de l'emploi ; débats sur représentation, droits et organisations politiques."
      ],
      [
        "Sujet type : « Les mutations du Sénégal entre les deux guerres. »",
        "I. Évolution politique et statuts ; II. Économie d'exportation et crise ; III. Villes, monde rural et revendications. Insister sur les inégalités et les continuités."
      ]
    ],
    "https://horizon.documentation.ird.fr/exl-doc/pleins_textes/divers18-05/27620.pdf#page=27",
    "IRD, Sénégal : la nature, le pays, les hommes, repères historiques"
  ],
  [
    22,
    "Le Sénégal dans la deuxième guerre mondiale",
    "🇸🇳",
    [
      "Le Sénégal et l'AOF sont intégrés aux enjeux politiques et économiques du conflit.",
      "Les mobilisations, contraintes de transport et difficultés de ravitaillement touchent les populations.",
      "La guerre et ses suites soulèvent des enjeux de mémoire, de reconnaissance et de droits, qui prolongent les débats politiques."
    ],
    [
      [
        "Le contexte colonial",
        "Après la défaite française de 1940, l'AOF est d'abord sous le régime de Vichy avant son ralliement aux Alliés en 1942. Dakar est une position importante de l'Atlantique. La situation politique modifie le fonctionnement administratif et les relations extérieures."
      ],
      [
        "Économie, société et mémoire",
        "Les difficultés du transport maritime perturbent le ravitaillement et certaines exportations. La guerre contribue à des transformations de la production locale. Les sacrifices et revendications des soldats et travailleurs africains font partie de l'histoire et de la mémoire, notamment les événements tragiques de Thiaroye et les demandes de reconnaissance. Ne pas réduire cette histoire aux seuls épisodes militaires."
      ]
    ],
    "Une étude sur les ports, importations de denrées et exportations d'arachide peut montrer comment une perturbation des échanges se répercute sur les ménages et les entreprises.",
    [
      [
        "Quel rôle jouent les contraintes de transport ?",
        "Elles rendent plus difficiles certaines importations et exportations, affectant prix, production et ravitaillement."
      ],
      [
        "Pourquoi la guerre est-elle aussi une question de mémoire ?",
        "Les expériences et revendications de soldats, travailleurs et civils soulèvent des questions de reconnaissance historique."
      ],
      [
        "Sujet type : « Les effets politiques, économiques et sociaux de la Deuxième Guerre mondiale sur le Sénégal. »",
        "I. Situation politique coloniale ; II. Mobilisation et économie ; III. Conditions de vie, mémoire et revendications. Ne pas confondre changement et indépendance immédiate."
      ]
    ],
    "https://horizon.documentation.ird.fr/exl-doc/pleins_textes/pleins_textes_5/pt5/travaux_d/00855.pdf#page=214",
    "IRD, L'espace Dakar-Rufisque en devenir, conséquences économiques de la guerre"
  ],
  [
    23,
    "Dossiers ou exposés sur la vie économique au Sénégal de 1914 à 1945",
    "📊",
    [
      "Le dossier économique doit présenter des faits et données vérifiables en distinguant production, prix, exportations et revenus.",
      "La filière arachidière, les ports et les transports constituent des axes d'étude, mais ne représentent pas toute l'économie sénégalaise.",
      "La période comprend changements de conjoncture, crise des années 1930 et perturbations de la Seconde Guerre mondiale."
    ],
    [
      [
        "Construire un dossier documentaire",
        "Délimite la période 1914–1945 et choisis un aspect : agriculture, ports, travail, ravitaillement ou industrie. Sélectionne une étude historique et si possible une série statistique, en précisant l'unité, le lieu et la source. Une donnée de production n'est pas nécessairement une donnée d'exportation."
      ],
      [
        "Articuler les phases",
        "Présente les dynamiques antérieures à la crise, puis la crise et ses conséquences, enfin les difficultés de la guerre et les adaptations. Compare les points de vue des administrations, des commerçants, des travailleurs et des exploitants agricoles. Un dossier détaillé doit rester nuancé et sourcé."
      ]
    ],
    "Modèle purement fictif pour s'entraîner au calcul : quantité exportée de 100 unités à une date A et 75 à une date B ; la diminution est de 25 %. Une telle variation ne permet pas d'affirmer à elle seule une variation identique des revenus ou de la production.",
    [
      [
        "Quels éléments identifier avant de commenter un tableau ?",
        "Date, territoire, auteur/source, unités et catégorie de données."
      ],
      [
        "Calcule l'évolution fictive de 100 à 75.",
        "(75−100)/100 × 100 = −25 %."
      ],
      [
        "Sujet type : dossier « Arachide, ports et échanges du Sénégal (1914–1945) ». Propose plan et documents.",
        "I. Organisation de la filière et réseaux ; II. Crise et effets sur producteurs/commerce ; III. Perturbations et adaptations durant la guerre. Dossier : carte des réseaux, données sourcées de production ou d'exportation, étude historique ; distinguer catégories."
      ]
    ],
    "https://sup.sorbonne-universite.fr/commerce-file/3833/download#page=22",
    "Étude universitaire, mutations portuaires de Dakar et Rufisque et crise"
  ],
  [
    9,
    "Les différentes formes de résistance à l’impérialisme européen",
    "🛡️",
    [
      "Les sociétés africaines ont des réponses diverses face à la domination coloniale et ses contraintes.",
      "Résistance armée, engagement politique, mobilisation culturelle et religieuse ne sont pas des catégories exclusives.",
      "Les choix varient au cours du temps, selon les acteurs, ressources et relations locales."
    ],
    [
      [
        "Acteurs et diversité des résistances",
        "Au Sénégal et dans d'autres régions africaines, des souverains et responsables politiques contestent la progression coloniale ; Lat Dior, Samori Touré et Béhanzin figurent parmi les acteurs étudiés. Des communautés recourent également à des formes de refus, de maintien de pratiques culturelles et de mobilisation collective."
      ],
      [
        "Les dimensions culturelles et sociales",
        "Au Sénégal, les réseaux religieux et communautaires constituent des espaces d'organisation et de transmission. Cheikh Ahmadou Bamba est un repère de l'histoire du mouridisme et de la résistance spirituelle ; son histoire exige de distinguer sources religieuses, administratives et historiques. Aucun groupe ou acteur ne représente à lui seul toutes les formes de résistance."
      ]
    ],
    "Comparer dans un dossier deux acteurs de régions différentes : identifier leur contexte, leur objectif et la forme de leur contestation. Éviter de juger les personnes à partir des catégories d'un seul auteur colonial.",
    [
      [
        "Cite trois formes de résistance.",
        "Politique, culturelle ou religieuse, refus social, résistance armée : trois formes possibles."
      ],
      [
        "Pourquoi les résistances ne sont-elles pas uniformes ?",
        "Les histoires politiques, moyens, objectifs et contextes locaux sont différents."
      ],
      [
        "Sujet type : « Les sociétés africaines sont-elles passives face à l'impérialisme ? »",
        "I. Diversité des acteurs et résistances ; II. Formes militaires, politiques, sociales et culturelles ; III. Limites et héritages, sans réduire les acteurs à une seule catégorie."
      ]
    ],
    "https://www.unesco.org/en/general-history-africa?hub=378",
    "UNESCO, l'Histoire générale de l'Afrique (volumes VI et VII)"
  ],
  [
    19,
    "La Seconde Guerre mondiale : principales étapes et Afrique dans la guerre",
    "🕊️",
    [
      "La guerre de 1939 à 1945 devient mondiale et transforme profondément les sociétés.",
      "Le conflit est marqué par la violence de masse contre des civils, dont le génocide des Juifs d'Europe et les persécutions nazies.",
      "L'Afrique y participe par les mobilisations militaires, économiques et sociales ; les conséquences politiques se prolongent après la paix."
    ],
    [
      [
        "Grandes phases et caractère mondial",
        "À partir de 1939, le conflit s'étend en Europe, en Afrique et en Asie-Pacifique. La défaite française de 1940, l'élargissement de la guerre en 1941, les changements d'équilibre au milieu du conflit et les capitulations de 1945 permettent de construire une chronologie générale. Les sociétés sont mobilisées dans l'effort de guerre et la violence atteint les populations civiles."
      ],
      [
        "Mémoire, conséquences et Afrique",
        "Les populations africaines sont affectées par recrutements, productions et difficultés d'approvisionnement ; des soldats africains participent aux combats et à la libération. Les crimes nazis sont jugés après la guerre. La création de l'ONU en 1945, la recomposition des rapports de puissance et les revendications anticoloniales font partie des conséquences majeures. Ces processus ne sont pas immédiats ni uniformes."
      ]
    ],
    "Sur une frise, placer 1939 début de guerre en Europe, 1940 défaite française, 1941 extension mondiale, 1945 fin du conflit et création de l'ONU. Puis ajouter un axe parallèle consacré à l'Afrique : mobilisations, contraintes économiques et revendications. Cette frise montre plusieurs dimensions sans entrer dans les détails des combats.",
    [
      [
        "Pourquoi qualifie-t-on cette guerre de mondiale ?",
        "Elle concerne plusieurs continents, de nombreux États et leurs colonies ; les économies et les sociétés sont largement mobilisées."
      ],
      [
        "Quelle organisation internationale est fondée en 1945 ?",
        "L'Organisation des Nations unies (ONU)."
      ],
      [
        "Sujet type : « Quels rôles et conséquences de la Seconde Guerre mondiale en Afrique ? »",
        "I. Mobilisations et rôle des populations ; II. Économie, conditions de vie et mémoire ; III. Changements politiques et revendications, avec continuité de la colonisation après la guerre."
      ]
    ],
    "https://www.un.org/en/model-united-nations/history-united-nations",
    "ONU, histoire de sa création"
  ]
]
OLDER=[
  [
    1,
    "hist-01",
    "La révolution industrielle : genèse, formes et manifestations",
    "Sujet type : « Comment les innovations et les conditions économiques expliquent-elles la naissance puis l’extension de l’industrie ? »",
    "I. Conditions et première industrialisation ; II. Nouvelles sources d’énergie, techniques et modes de production ; III. Diffusion inégale et effets sur les échanges."
  ],
  [
    3,
    "hist-09",
    "Syndicalisme et socialisme",
    "Sujet type : « Pourquoi les transformations du travail industriel favorisent-elles le syndicalisme et les courants socialistes ? »",
    "I. Conditions de travail ; II. Organisation collective et revendications ; III. Diversité des projets socialistes et de leurs relations avec les syndicats."
  ],
  [
    5,
    "hist-02",
    "Causes, doctrines et méthodes de l’impérialisme en Afrique",
    "Sujet type : « L’impérialisme européen en Afrique est-il seulement économique ? »",
    "I. Intérêts économiques ; II. Rivalités politiques ; III. Justifications idéologiques et méthodes de domination, en distinguant leurs discours des faits."
  ],
  [
    7,
    "hist-03",
    "La conférence de Berlin",
    "Commentaire guidé : confronte l'Acte final de Berlin à une carte de 1914.",
    "Présente le traité, repère les règles commerciales et de notification d'occupation, puis constate l'accélération du contrôle colonial. La conférence n'a pas fixé toutes les frontières de l'Afrique en une séance."
  ],
  [
    11,
    "hist-10",
    "L’impérialisme en Asie : impérialismes étrangers, japonais et russe",
    "Sujet type : « Comment la Chine est-elle située au croisement des impérialismes en Asie ? »",
    "I. Pressions et concessions étrangères ; II. Expansion japonaise et russe dans la région ; III. Réactions politiques et sociales chinoises, diversité des formes d'influence."
  ],
  [
    12,
    "hist-11",
    "L’impérialisme en Amérique et dans les Caraïbes : fondements, méthodes, manifestations",
    "Sujet type : « Décrivez les formes de l'influence américaine dans les Caraïbes au début du XXe siècle. »",
    "I. Fondements économiques et politiques ; II. Interventions, dépendances et influences ; III. Réactions et spécificités nationales. Éviter de présenter toute l'Amérique comme un espace uniforme."
  ],
  [
    13,
    "hist-05",
    "La première guerre mondiale et ses conséquences",
    "Sujet type : « Pourquoi la guerre de 1914–1918 bouleverse-t-elle les sociétés et la carte politique ? »",
    "I. Causes et élargissement du conflit ; II. Mobilisation des économies et populations ; III. Traités, réorganisations, conséquences sociales et politiques."
  ],
  [
    15,
    "hist-12",
    "La révolution russe",
    "Sujet type : « Expliquez le passage de l'Empire russe à l'URSS. »",
    "I. Crises de l'Empire et révolutions ; II. Compétition politique et changements institutionnels ; III. Formation de l'URSS et transformations sociales. Distinguer 1917 et 1922."
  ],
  [
    16,
    "hist-13",
    "La Chine de 1911 à 1945",
    "Sujet type : « Quels défis politiques la Chine rencontre-t-elle entre 1911 et 1945 ? »",
    "I. Fin de l'Empire et fragilité de la République ; II. Fragmentations et rivalités politiques internes ; III. Pressions étrangères, guerre et situation en 1945."
  ],
  [
    20,
    "hist-14",
    "Le Sénégal dans la première guerre mondiale",
    "Sujet type : « Comment la Première Guerre mondiale modifie-t-elle l'économie et la vie politique sénégalaises ? »",
    "I. Mobilisations coloniales ; II. Conséquences économiques et sociales ; III. Droits, revendications et mémoire. Distinguer les quatre communes et les autres populations."
  ]
]
BASE={c["slug"]:c for c in H_A+H_B+H_C}

def timeline(points,label):
    rows=[]
    for i,(year,caption) in enumerate(points):
        y=22+i*52
        rows.append(f'<circle cx="45" cy="{y}" r="6" fill="#326b92"/><text x="59" y="{y+4}" font-size="13" fill="#163751" font-weight="700">{escape(year)}</text><text x="59" y="{y+21}" font-size="12" fill="#163751">{escape(caption)}</text>')
    h=48+52*(len(points)-1)
    svg=f'<svg viewBox="0 0 360 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(label)}" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="8" fill="#fff"/><path d="M45 22 V{22+52*(len(points)-1)}" stroke="#326b92" stroke-width="2"/>'+"".join(rows)+'</svg>'
    return fig(svg,"Frise pédagogique originale : principaux repères, sans échelle chronologique.")

def change(x, pairs):
    if isinstance(x,str):
        for a,b in pairs:x=x.replace(a,b)
        return x
    if isinstance(x,list):return [change(i,pairs) for i in x]
    if isinstance(x,tuple):return tuple(change(i,pairs) for i in x)
    if isinstance(x,dict):return {k:change(v,pairs) for k,v in x.items()}
    return x

FIX={
 1:[("1879 : ampoule électrique (Edison)","1879 : développement de la lampe à incandescence commerciale (Edison, parmi plusieurs inventeurs)")],
 3:[("Le socialisme propose de remplacer le capitalisme par la propriété collective des moyens de production.","Les socialismes regroupent des projets divers de transformation sociale, de redistribution, de propriété collective ou de réforme des institutions.")],
 7:[("occupation effective : un territoire n’est reconnu à une puissance que si elle l’occupe réellement","Acte final : notification des nouvelles prises de possession ou protectorats sur les côtes d’Afrique et engagement d’y exercer une autorité suffisante"),("et obligation d’occupation effective pour que la domination soit reconnue.","et clauses concernant les nouvelles prises de possession ou protectorats sur les côtes africaines (notification et autorité suffisante)."),("Les frontières coupent des peuples et des États en deux, source de conflits après la décolonisation.","Certaines frontières divisent des espaces politiques ou culturels ; leurs conséquences doivent être étudiées selon les contextes."),("L’occupation effective.","Le principe d’une autorité suffisante dans les nouvelles possessions côtières et leur notification, selon l’Acte final."),("territoire attribué à titre personnel au roi des Belges Léopold II.","État sous l’autorité personnelle de Léopold II, reconnu par des accords diplomatiques distincts."),("Le territoire du Congo devient une propriété personnelle de Léopold II","L’État indépendant du Congo est placé sous l’autorité personnelle de Léopold II"),("Quel principe permet à une puissance de faire reconnaître son autorité sur un territoire ?","Quelles exigences concernent les nouvelles possessions côtières selon l’Acte final ?")],
 12:[("Cuba, Porto Rico, Guam et les Philippines sous influence ou contrôle américain.","Porto Rico sous souveraineté américaine et Cuba sous occupation puis influence ; Guam et les Philippines relèvent du versant pacifique de cette expansion.")],
 13:[("l’attentat de Sarajevo (28 juin 1914)","l’assassinat de l’archiduc à Sarajevo"),("28 juin 1914 : Sarajevo","1914 : crise de Sarajevo"),("L’attentat de Sarajevo, le 28 juin 1914, déclenche le conflit.","La crise qui suit l’assassinat à Sarajevo contribue au déclenchement de la guerre."),("Verdun (1916) et la Somme (1916) font des centaines de milliers de morts sans percée décisive.","Les combats du front occidental causent de lourdes pertes sans changement territorial décisif."),("de l’autre la Triplice (Allemagne, Autriche-Hongrie, Italie).","de l’autre la Triplice d’avant-guerre (Allemagne, Autriche-Hongrie, Italie). L’Italie reste neutre en 1914, puis entre dans la guerre aux côtés des Alliés en 1915.")],
 20:[("aux habitants des quatre communes du Sénégal","aux originaires des quatre communes du Sénégal et à leurs descendants"),("aux habitants des quatre communes.","aux originaires des quatre communes et à leurs descendants."),("seuls ceux des quatre communes le sont.","le texte concerne les originaires des quatre communes et leurs descendants."),("Blaise Diagne mène une campagne de recrutement au Sénégal ;","Blaise Diagne intervient dans le débat sur le statut civique et le recrutement, puis mène une mission de recrutement en 1918 ;"),("accorde la citoyenneté","confirme la citoyenneté"),("premier député africain à l’Assemblée nationale française","premier député noir africain élu à la Chambre des députés française")]
}

M={}
for n,slug,title,question,reponse in OLDER:
    c=change(deepcopy(BASE[slug]),FIX.get(n,[]))
    c["titre"]="Histoire · "+title
    c["exercices"].append((question,"<p>"+reponse+"</p>"))
    if n==1:
        c["sections"].insert(0,("La genèse","<p>La première industrialisation commence en Grande-Bretagne à partir de la seconde moitié du XVIIIe siècle, avec transformations du textile, recours à l’énergie hydraulique et à la vapeur, charbon et évolution des transports. Elle se diffuse de façon inégale. La seconde industrialisation au XIXe siècle s’appuie aussi sur électricité et chimie.</p>"))
        c["retenir"].insert(0,"Distinguer première industrialisation et seconde industrialisation : transformations et diffusion inégales.")
        c["sections"][0]=(c["sections"][0][0],c["sections"][0][1]+timeline([("XVIIIe siècle","Première industrialisation"),("XIXe siècle","Extension des réseaux et usines"),("vers 1870–1914","Seconde industrialisation")],"Repères chronologiques de l’industrialisation"))
    if n==11:
        c["sections"].append(("Impérialismes japonais et russe","<p>L’expansion du Japon et celle de l’Empire russe affectent l’Asie orientale et les relations autour de la Chine. Les rivalités de la région s’articulent aux pressions européennes et américaines et aux mobilisations chinoises. Distinguer une concession, une zone d’influence et une annexion.</p>"))
    if n in (5,7,13,20):c["source"]=SRC+" "+AFR+"."
    else:c["source"]=SRC
    if n==11:c["source"]+=' <a href="https://history.state.gov/milestones/1899-1913/hay-and-china">Office of the Historian, documents sur la politique des portes ouvertes</a> (point de vue diplomatique américain).'
    if n==12:c["source"]+=' <a href="https://history.state.gov/milestones/1899-1913/roosevelt-and-monroe-doctrine">Office of the Historian, doctrine Monroe et corollaire Roosevelt</a> (point de vue diplomatique américain).'
    if n==16:c["source"]+=' <a href="https://history.state.gov/milestones/1899-1913/chinese-rev">Office of the Historian, révolution chinoise de 1911</a>.'
    if n==7:c["source"]+=' <a href="https://tile.loc.gov/storage-services/service/gdc/gdclccn/a2/20/00/95/6/a22000956/a22000956.pdf#page=137">Acte général de Berlin, édition historique reproduite par la Library of Congress</a>.'
    if n==20:c["source"]+=' <a href="https://www.senat.fr/comptes-rendus-seances/3eme/pdf/documents_parlementaires/1916/DP1916_430_529.pdf#page=8">documents parlementaires de 1916</a> ; <a href="https://www2.assemblee-nationale.fr/sycomore/fiche?num_dept=2496">notice de Blaise Diagne, Assemblée nationale</a>.'
    M[n]=c

for n,title,ico,ret,sections,example,exercises,link,linkname in NEW:
    c=mkh(n,title,ico,retenir=ret,formules=[[dt("Objectif"),hl("Comprendre le contexte, analyser une source et construire une réponse argumentée.")]],vocab=["<b>Contexte</b> : ensemble des circonstances qui permettent de situer un fait.", "<b>Source</b> : document dont on examine origine, date, usage et limites."],
          sections=[(t,"<p>"+escape(p)+"</p>") for t,p in sections],
          exemples=[("Exemple travaillé", "<p>"+escape(example)+"</p>")],
          methode=["Délimiter l’époque et l’espace.", "Classer et expliquer les faits à partir de sources.", "Rédiger une réponse structurée, sans généralisation ni confusion de chronologie."],
          pieges=["Inventer une information non présente dans le document.", "Confondre un exemple et une règle générale."],
          exercices=[(escape(q),"<p>"+escape(a)+"</p>") for q,a in exercises])
    c["source"]=SRC+(" <a href=\""+escape(link,quote=True)+"\">"+escape(linkname)+"</a>." if link else "")
    if n==6:
        c["source"]+=' Comparaison possible : <a href="https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~333183~90101341%3AAfrika">Stielers Hand-Atlas, Afrika, 1874 (David Rumsey Map Collection)</a>, carte postérieure de quatre ans, à ne pas confondre avec 1870.'
    if n in (6,8):c["sections"].append(("Carte historique à consulter",'<p><a href="'+escape(link,quote=True)+'">'+escape(linkname)+'</a>. Notice et options d’affichage dans la collection d’origine ; aucun tracé de frontières inventé. Pour la carte de 1870, une interface d’image ancienne peut demander un autre mode d’affichage.</p>'))
    if n==19:c["sections"][0]=(c["sections"][0][0],c["sections"][0][1]+timeline([("1939","Début du conflit en Europe"),("1940","Défaite française"),("1941","Extension mondiale"),("1945","Fin du conflit et création de l’ONU")],"Repères généraux de la Seconde Guerre mondiale"))
    if n==18:c["sections"][0]=(c["sections"][0][0],c["sections"][0][1]+timeline([("1919–1920","Pacte et mise en place de la SDN"),("Années 1930","Crises et affaiblissement"),("1945","Création de l’ONU")],"De la SDN à l’ONU"))
    M[n]=c

HIST_L=[]
for n in range(1,24):
    c=M[n];c["slug"]=f"hist-p{n:02d}";c["sous"]=f"Première · Histoire · Leçon {n} du programme"+" · Activité de consolidation"*(n in (4,10,13,23))
    c["exo_anchor"]=True;c["plain_text"]=True;c["repere_title"]="Repères historiques";c["repere_columns"]=["Notion","À retenir"]
    c["extra_css"]=".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}:root[data-theme='dark'] .cap{color:#c4cce1}:root[data-theme='dark'] .box a,:root[data-theme='dark'] .foot a{color:#a6d2ff}:root[data-theme='dark'] .box h2,:root[data-theme='dark'] .hl{color:#a6d2ff}:root[data-theme='dark'] .dt{color:#a6d2ff}"
    HIST_L.append(c)
