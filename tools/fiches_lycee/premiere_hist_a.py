# -*- coding: utf-8 -*-
# Histoire de Première : chapitres 1 à 4 (liste fournie par Ousmane). Contenu rédigé par une IA, non officiel : à relire.
from .modele import hl, dt

SRC = ("Liste des chapitres : transmise par Ousmane (aucun programme sénégalais de Première trouvé en ligne). "
       "Fiche rédigée par une IA, non officielle : à faire relire par un professeur.")

def mkh(num, titre, ico, retenir, formules, vocab, sections, exemples, methode, pieges, exercices, duree="1 h 30"):
    return dict(slug=f"hist-{num:02d}", titre=f"Histoire · {titre}", ico=ico, c1="#1f618d", c2="#85c1e9",
                niveau="Première", sous=f"Fiche leçon · Première · Histoire · Chapitre {num} · {duree}",
                source=SRC, retenir=retenir, formules=formules, vocab=vocab, sections=sections,
                exemples=exemples, methode=methode, pieges=pieges, exercices=exercices)

H1 = mkh(1, "Les transformations scientifiques et industrielles", "⚙️",
    retenir=[
        "De 1870 à 1914, une « deuxième révolution industrielle » repose sur l’électricité, le pétrole, l’acier et la chimie.",
        "L’organisation du travail change : taylorisme et fordisme visent à produire plus vite, en série.",
        "Les sciences (microbiologie, vaccins) et les techniques (télégraphe, automobile, téléphone) transforment la vie quotidienne et les échanges.",
    ],
    formules=[[dt("Repère"), hl("1856 : procédé Bessemer (acier) · 1879 : ampoule électrique (Edison) · 1897 : moteur Diesel · 1913 : chaîne de montage Ford")]],
    vocab=["<b>Révolution industrielle</b> : transformation durable de la production, de l’énergie et de la société.", "<b>Taylorisme</b> : organisation scientifique du travail qui découpe chaque tâche et la chronomètre.", "<b>Fordisme</b> : production de masse sur chaîne de montage, avec des produits standardisés."],
    sections=[
        ("Les nouvelles sources d’énergie et les matériaux", "<p>Le charbon reste central, mais l’électricité et le pétrole prennent une place croissante. L’électricité éclaire les villes et fait tourner de nouveaux moteurs. L’acier, moins cher grâce au procédé Bessemer puis aux fours Siemens-Martin, sert aux rails, aux ponts et aux navires. La chimie produit colorants, engrais et explosifs.</p>"),
        ("Transports et communications", "<p>Le chemin de fer relie les régions, les paquebots traversent l’Atlantique, et le moteur à explosion donne naissance à l’automobile. Le télégraphe, puis le téléphone (1876), accélèrent la circulation de l’information. Le canal de Suez (1869) raccourcit la route vers l’Asie.</p>"),
        ("Organisation du travail et sciences", "<p>Taylor (Principes d’organisation scientifique du travail, 1911) cherche le rendement maximal. Ford applique la chaîne de montage en 1913 : la production de masse fait baisser le prix des voitures. Les sciences progressent : Pasteur démontre le rôle des microbes et met au point des vaccins (rage, 1885), tandis que Koch identifie les bactéries responsables de maladies.</p>"),
    ],
    exemples=[("Une société qui change", "<p>Les villes grandissent, l’exode rural s’accélère, les ouvriers se regroupent et créent des syndicats. Les grandes entreprises se concentrent en cartels et trusts, et les banques financent leur expansion.</p>")],
    methode=["Classer les transformations : énergie, matériaux, transports, organisation, sciences.", "Relier chaque innovation à ses conséquences sociales ou économiques.", "Replacer les progrès dans la mondialisation naissante."],
    pieges=["Confondre première et deuxième révolution industrielle.", "Oublier les effets sociaux : urbanisation, luttes ouvrières."],
    exercices=[
        ("Citez trois sources d’énergie ou matériaux nouveaux de la deuxième révolution industrielle.", "Électricité, pétrole, acier (ou chimie) : trois réponses suffisent."),
        ("Qu’apporte la chaîne de montage de Ford ?", "Une production de masse à bas coût, par tâches répétées et standardisées."),
    ])

H2 = mkh(2, "Causes et doctrines de l’impérialisme", "🌍",
    retenir=[
        "L’impérialisme est la domination politique, économique et culturelle d’un État sur d’autres territoires.",
        "Ses causes sont économiques (matières premières, débouchés, capitaux), politiques (prestige, rivalités), démographiques et idéologiques.",
        "Les doctrines justifient la conquête : darwinisme social, hiérarchie des « races », « mission civilisatrice » de Jules Ferry.",
    ],
    formules=[[dt("Idée clé"), hl("économie + politique + idéologie = conquête coloniale")]],
    vocab=["<b>Impérialisme</b> : volonté d’un État d’étendre son pouvoir sur d’autres peuples et territoires.", "<b>Colonie / protectorat</b> : territoire contrôlé directement, ou indirectement par un traité.", "<b>Darwinisme social</b> : idée transposant la sélection naturelle aux sociétés, pour justifier la domination."],
    sections=[
        ("Les causes économiques", "<p>Les industries ont besoin de matières premières (caoutchouc, coton, minerais) et de marchés. Les capitaux accumulés cherchent des placements rentables. Hobson (1902) et plus tard Lénine (1916) analysent l’impérialisme comme une conséquence du capitalisme.</p>"),
        ("Les causes politiques et démographiques", "<p>Chaque puissance veut affirmer son rang : une colonie est un signe de prestige. Le nationalisme renforce cette rivalité. La croissance démographique pousse certains États à chercher des terres pour l’émigration.</p>"),
        ("Les doctrines qui justifient la conquête", "<p>Le darwinisme social assure que les peuples « les plus forts » dominent naturellement. Des théories racistes hiérarchisent les humains. Jules Ferry défend en 1885 le « devoir de civiliser » les peuples « inférieurs ». Les missionnaires religieux appuient aussi la présence européenne.</p>"),
    ],
    exemples=[("Le discours de Jules Ferry", "<p>Devant la Chambre des députés en 1885, Ferry relie colonisation, expansion économique et devoir moral. Ce discours résume la doctrine de l’époque, vivement contestée dès cette date.</p>")],
    methode=["Classer les causes en économiques, politiques, idéologiques.", "Distinguer ce que disent les doctrines et ce que font réellement les puissances.", "Analyser un texte de doctrine : auteur, date, idée, objectif."],
    pieges=["Réduire l’impérialisme à la seule économie.", "Présenter les doctrines comme des vérités scientifiques : ce sont des justifications idéologiques."],
    exercices=[
        ("Citez une cause économique et une cause politique de l’impérialisme.", "Matières premières ou débouchés (économique) ; prestige ou rivalité entre puissances (politique)."),
        ("Que signifie la « mission civilisatrice » ?", "L’idée que les Européens devraient apporter civilisation, religion et progrès aux peuples colonisés (doctrine justifiant la conquête)."),
    ])

H3 = mkh(3, "La conférence de Berlin et le partage de l’Afrique", "🗺️",
    retenir=[
        "La conférence de Berlin (novembre 1884 – février 1885), convoquée par Bismarck, réunit quatorze États, sans aucun représentant africain.",
        "Elle fixe les règles de la conquête : liberté de commerce dans le bassin du Congo, libre navigation sur le Congo et le Niger, et occupation effective pour être reconnu.",
        "En 1914, la quasi-totalité de l’Afrique est sous domination européenne ; les frontières tracées ignorent les réalités des peuples.",
    ],
    formules=[[dt("Règle clé"), hl("occupation effective : un territoire n’est reconnu à une puissance que si elle l’occupe réellement")]],
    vocab=["<b>Occupation effective</b> : présence réelle d’une administration sur un territoire.", "<b>État indépendant du Congo</b> : territoire attribué à titre personnel au roi des Belges Léopold II.", "<b>Scramble for Africa</b> : expression désignant la course au partage de l’Afrique."],
    sections=[
        ("Le contexte et la conférence", "<p>Les puissances européennes rivalisent en Afrique. Bismarck organise la conférence pour éviter une guerre entre elles. Les quatorze États participants (dont la France, le Royaume-Uni, l’Allemagne, le Portugal) discutent du bassin du Congo, sans qu’aucun Africain ne soit présent.</p>"),
        ("Les règles adoptées", "<p>L’Acte final fixe des principes : liberté de commerce et de navigation dans le bassin du Congo et sur le Niger, et obligation d’occupation effective pour que la domination soit reconnue. Les puissances ne se partagent pas formellement tout le continent, mais elles tracent ensuite des frontières sur des cartes.</p>"),
        ("Les conséquences", "<p>Le partage s’accélère. Les tensions entre puissances éclatent : mission Marchand et crise de Fachoda (1898), crises marocaines de Tanger (1905) et d’Agadir (1911), traité de Fès (1912) faisant du Maroc un protectorat français. Les frontières coupent des peuples et des États en deux, source de conflits après la décolonisation.</p>"),
    ],
    exemples=[("Le cas du Congo", "<p>Le territoire du Congo devient une propriété personnelle de Léopold II, qui l’exploite de manière brutale (caoutchouc, travail forcé), ce qui provoque une indignation internationale.</p>")],
    methode=["Présenter la conférence : date, acteurs, objectifs, absence des Africains.", "Expliquer les règles par leurs effets concrets sur la conquête.", "Relier le partage aux tensions européennes qui l’ont suivi."],
    pieges=["Dire que l’Afrique a été partagée en une seule séance : la conférence fixe des règles, le partage se fait ensuite.", "Oublier que les frontières ont été tracées sans tenir compte des peuples."],
    exercices=[
        ("Quel principe permet à une puissance de faire reconnaître son autorité sur un territoire ?", "L’occupation effective."),
        ("Pourquoi les frontières africaines posent-elles problème après les indépendances ?", "Elles coupent des peuples et regroupent des populations différentes, sans correspondre aux réalités historiques et culturelles."),
    ], duree="2 h")

H4 = mkh(4, "Conquêtes et résistances en Afrique occidentale et centrale", "🛡️",
    retenir=[
        "La conquête française de l’Afrique occidentale s’appuie sur la force militaire, des traités et des alliances avec certaines élites locales.",
        "Des résistances armées (Lat Dior, Samori Touré, Béhanzin) et religieuses ou politiques (Ahmadou Bamba) s’opposent à la conquête, avec des issues diverses.",
        "Faidherbe, gouverneur du Sénégal, est l’un des artisans de l’expansion française dans la région.",
    ],
    formules=[[dt("Repère"), hl("1854–1865 : Faidherbe au Sénégal · 1886 : mort de Lat Dior à Dekhélé · 1898 : capture de Samori Touré")]],
    vocab=["<b>Résistance</b> : opposition armée ou politique à la domination étrangère.", "<b>Almamy</b> : chef politique et religieux dans plusieurs États du Fouta et du Sénégal oriental.", "<b>Confrérie</b> : communauté religieuse organisée autour d’un guide (marabout), par exemple la confrérie mouride."],
    sections=[
        ("Une conquête par étapes", "<p>Faidherbe construit des forts, établit le contrôle du fleuve Sénégal et soumet les royaumes voisins. Au Sénégal, la conquête s’étend au Cayor, au Baol et au Sine, souvent par la force, parfois par des accords avec des chefs locaux.</p><p>Plus à l’est, les Français avancent vers le Soudan (actuel Mali) et contrôlent les routes commerciales.</p>"),
        ("Les grandes résistances", "<p>Lat Dior, damel du Cayor, combat les Français pendant des années avant d’être tué à Dekhélé en 1886. Samori Touré crée un empire militaire dans le Wassoulou et résiste de 1880 à 1898 ; capturé, il est exilé au Gabon, où il meurt en 1900. Béhanzin, roi du Dahomey, est vaincu en 1894 puis exilé à la Martinique.</p><p>Cheikh Ahmadou Bamba, fondateur du mouridisme, choisit une résistance spirituelle et pacifique. Il est exilé au Gabon (1895-1902) par les autorités coloniales, mais son influence grandit.</p>"),
        ("Les formes de domination", "<p>Après la conquête, l’administration coloniale s’installe : commandants de cercle, impôt, travail forcé pour les grands travaux, cultures commerciales (arachide). Elle s’appuie parfois sur des chefs locaux, ce qui divise les sociétés.</p>"),
    ],
    exemples=[("Le Sénégal", "<p>Au Sénégal, la conquête coloniale transforme l’économie (arachide, chemin de fer Dakar–Saint-Louis) et pousse les résistants à s’adapter : armes, alliances, mais aussi engagement religieux et politique.</p>")],
    methode=["Dater les étapes de la conquête et les replacer dans le partage de l’Afrique.", "Classer les résistances : militaire, politique, religieuse, et leur issue.", "Expliquer les formes de domination coloniale par l’administration, l’économie et les élites."],
    pieges=["Présenter les résistances comme uniformes : elles diffèrent selon les régions et les époques.", "Oublier que la résistance religieuse de Bamba est pacifique."],
    exercices=[
        ("Qui était Lat Dior et comment est-il mort ?", "Damel du Cayor, il combat les Français et est tué à Dekhélé en 1886."),
        ("Quelle forme de résistance est celle de Cheikh Ahmadou Bamba ?", "Une résistance spirituelle et pacifique, fondée sur la confrérie mouride."),
    ], duree="2 h")

H_A = [H1, H2, H3, H4]
