# -*- coding: utf-8 -*-
# Français de Première (S1, S2, L1, L2) : 8 chapitres.
# Structure proposée par DeepSeek (non vérifiée : aucun programme sénégalais de Première n'a été trouvé).
# Contenu rédigé par une IA, non officiel : à faire relire par un professeur.
from .modele import hl, dt

SRC = ("Structure proposée par DeepSeek, non vérifiée : aucun programme sénégalais de Première trouvé en ligne. "
       "Fiche rédigée par une IA, non officielle : à faire relire par un professeur. "
       "Les œuvres indiquées sont à confirmer avec la liste officielle.")

def mkf(num, titre, ico, retenir, repere, vocab, sections, exemples, methode, pieges, exercices, duree="1 h 30"):
    return dict(slug=f"francais-{num:02d}", titre=f"Français · {titre}", ico=ico, c1="#3949ab", c2="#c5cae9",
                niveau="Première", sous=f"Fiche leçon · Première · Français · Chapitre {num} · {duree}",
                source=SRC, retenir=retenir, formules=[[dt("Repères"), hl(repere)]], vocab=vocab,
                sections=sections, exemples=exemples, methode=methode, pieges=pieges, exercices=exercices)

F1 = mkf(1, "Le romantisme", "🌙",
    retenir=[
        "Le romantisme (vers 1820-1850) met en avant l’émotion, le moi, la nature et la liberté.",
        "Il renverse les règles classiques : le drame mêle le tragique et le comique.",
        "Les grands auteurs : Lamartine, Hugo, Musset, Vigny, Chateaubriand.",
    ],
    repere="1802 : Chateaubriand, René · 1820 : Lamartine, Méditations poétiques · 1827 : Hugo, préface de Cromwell · 1830 : Hugo, Hernani",
    vocab=["<b>Romantisme</b> : mouvement qui privilégie le sentiment, l’imagination et la subjectivité.", "<b>Mal du siècle</b> : mélancolie et désenchantement d’une jeunesse née après la Révolution."],
    sections=[
        ("Le moi et l’émotion", "<p>Le poète exprime ses sentiments personnels. Lamartine chante la perte et le temps qui passe dans les <i>Méditations poétiques</i> (1820).</p>"),
        ("La nature et la liberté", "<p>La nature reflète les états d’âme. La liberté politique et artistique est revendiquée contre les règles classiques.</p>"),
        ("Le théâtre romantique", "<p>Dans la préface de <i>Cromwell</i> (1827), Hugo défend le mélange des genres. <i>Hernani</i> (1830) fait scandale à la Comédie-Française.</p>"),
    ],
    exemples=[("Un texte type", "<p>Un poème de Lamartine : le lecteur entend une voix qui parle de sa propre peine. C’est le lyrisme romantique.</p>")],
    methode=["Repérer le « je » et le registre lyrique.", "Relier le texte à la nature, à la liberté ou à la mélancolie.", "Situer le texte dans le contexte post-révolutionnaire."],
    pieges=["Confondre romantisme et réalisme : le premier vise le sentiment, le second l’observation.", "Oublier de dater le mouvement (vers 1820-1850)."],
    exercices=[
        ("Citez deux auteurs romantiques et une de leurs œuvres.", "Lamartine (Méditations poétiques) et Hugo (Hernani) : deux réponses suffisent."),
        ("Quelle est la règle défendue par Hugo dans la préface de Cromwell ?", "Le mélange des genres : tragique et comique peuvent se côtoyer."),
    ])

F2 = mkf(2, "Le réalisme et le naturalisme", "🏭",
    retenir=[
        "Le réalisme (vers 1850-1880) décrit la société telle qu’elle est, avec précision et distance.",
        "Le naturalisme, prolongé par Zola, applique une méthode scientifique à l’étude des milieux et de l’hérédité.",
        "Les grands auteurs : Balzac, Stendhal, Flaubert, Zola, Maupassant.",
    ],
    repere="1830 : Stendhal, Le Rouge et le Noir · 1835 : Balzac, Le Père Goriot · 1857 : Flaubert, Madame Bovary · 1885 : Zola, Germinal",
    vocab=["<b>Réalisme</b> : représentation fidèle du réel contemporain, y compris ses aspects sombres.", "<b>Naturalisme</b> : réalisme fondé sur le déterminisme (milieu, hérédité) selon Zola."],
    sections=[
        ("Décrire le réel", "<p>Balzac, dans <i>La Comédie humaine</i>, peint la société de la Restauration et de la monarchie de Juillet. Le Père Goriot montre la misère et l’ambition.</p>"),
        ("L’impersonnalité de l’auteur", "<p>Flaubert veut une écriture précise et objective. <i>Madame Bovary</i> (1857) analyse les illusions romanesques d’Emma.</p>"),
        ("Le roman expérimental", "<p>Zola observe un milieu social et une famille, comme un savant. <i>Germinal</i> (1885) décrit la vie des mineurs.</p>"),
    ],
    exemples=[("Le détail qui fait sens", "<p>Une description minutieuse d’un intérieur bourgeois révèle la condition sociale du personnage.</p>")],
    methode=["Repérer la précision des descriptions et leur fonction.", "Analyser le point de vue : narrateur distant ou omniscient.", "Relier le texte au contexte social du XIXe siècle."],
    pieges=["Dire qu’un roman réaliste est neutre : le choix des détails est toujours orienté.", "Confondre réalisme et naturalisme."],
    exercices=[
        ("Quel roman de Zola décrit la vie des mineurs ?", "Germinal (1885)."),
        ("Quel est le rôle du détail dans le roman réaliste ?", "Il donne l’illusion du réel et révèle la condition des personnages."),
    ])

F3 = mkf(3, "Le parnasse", "💎",
    retenir=[
        "Le parnasse (vers 1850-1870) défend l’art pour l’art : la forme parfaite compte plus que le sentiment.",
        "Le poète doit rester impassible, sans s’épancher.",
        "Les auteurs : Théophile Gautier, Leconte de Lisle, José-Maria de Hérédia, Banville.",
    ],
    repere="1852 : Gautier, Émaux et camées · 1852 : Leconte de Lisle, Poèmes antiques · 1893 : Hérédia, Les Trophées",
    vocab=["<b>Parnasse</b> : mouvement poétique qui recherche la perfection formelle.", "<b>Impassibilité</b> : refus de l’épanchement personnel."],
    sections=[
        ("La perfection formelle", "<p>Les parnassiens travaillent les rimes, les mètres et les images. Le sonnet est un genre privilégié, notamment chez Hérédia.</p>"),
        ("Une poésie impersonnelle", "<p>Le poète décrit des objets, des paysages ou des époques lointaines, sans parler de lui-même.</p>"),
    ],
    exemples=[("Analyse rapide", "<p>Un sonnet de Hérédia décrit une scène antique avec des images précises : le sentiment reste contenu.</p>")],
    methode=["Repérer la forme : sonnet, alexandrin, rimes riches.", "Montrer comment l’auteur reste impassible.", "Relier le poème à la recherche de beauté pure."],
    pieges=["Confondre parnasse et symbolisme : le premier décrit, le second suggère.", "Oublier que la forme est le sujet du poème."],
    exercices=[
        ("Quel principe le parnasse défend-il ?", "L’art pour l’art : la forme parfaite, sans épanchement personnel."),
        ("Citez un recueil parnassien.", "Émaux et camées (Gautier), Les Trophées (Hérédia)."),
    ])

F4 = mkf(4, "Le symbolisme", "🌀",
    retenir=[
        "Le symbolisme (vers 1870-1900) suggère plus qu’il ne décrit, par des images et des correspondances.",
        "La musicalité du vers et le vers libre sont recherchés.",
        "Les auteurs : Baudelaire, Verlaine, Rimbaud, Mallarmé.",
    ],
    repere="1857 : Baudelaire, Les Fleurs du mal (« Correspondances ») · 1871 : Rimbaud, Le Bateau ivre · 1874 : Verlaine, Romances sans paroles · 1897 : Mallarmé, Un coup de dés",
    vocab=["<b>Symbole</b> : image qui renvoie à une idée ou à un état intérieur.", "<b>Correspondances</b> : idée selon laquelle les sens et les réalités se répondent."],
    sections=[
        ("La suggestion", "<p>Le poète ne dit pas tout. Une image concrète renvoie à un sentiment ou à une idée abstraite.</p>"),
        ("La musicalité", "<p>Verlaine, dans son <i>Art poétique</i>, recommande la musique avant toute chose. Les rimes et les sons comptent autant que le sens.</p>"),
        ("La liberté formelle", "<p>Rimbaud et Mallarmé brisent le cadre traditionnel du vers et de la page.</p>"),
    ],
    exemples=[("Une image symboliste", "<p>Dans « Correspondances », les parfums, les couleurs et les sons se répondent : le monde est un ensemble de signes.</p>")],
    methode=["Repérer les images et les symboles.", "Analyser la musicalité : sonorités, rythme, rimes.", "Expliquer ce que l’image suggère, sans la réduire à une seule idée."],
    pieges=["Traduire un symbole par une seule signification figée.", "Oublier la dimension sonore du poème."],
    exercices=[
        ("Quelle idée est au cœur de « Correspondances » de Baudelaire ?", "Les sens et les réalités se répondent : le monde est un ensemble de signes."),
        ("Que recherche Verlaine avant tout dans la poésie ?", "La musique : le son compte autant que le sens."),
    ])

F5 = mkf(5, "La littérature négro-africaine (1920-1945)", "✊🏾",
    retenir=[
        "Dans l’entre-deux-guerres, les premiers romans africains de langue française paraissent sous le regard colonial.",
        "Les auteurs décrivent la société africaine et les rapports avec l’administration coloniale.",
        "Œuvres à retenir : Batouala (René Maran, 1921), Karim (Ousmane Socé, 1935), Doguicimi (Paul Hazoumé, 1938).",
    ],
    repere="1921 : René Maran, Batouala · 1935 : Ousmane Socé, Karim · 1938 : Paul Hazoumé, Doguicimi",
    vocab=["<b>Littérature négro-africaine</b> : littérature des auteurs d’Afrique noire, notamment en langue française.", "<b>Roman colonial</b> : roman écrit dans le contexte de la domination européenne."],
    sections=[
        ("Premiers romans en langue française", "<p>René Maran, administrateur colonial, publie <i>Batouala</i> en 1921. Le roman dénonce les abus de la colonisation.</p>"),
        ("Une société observée de l’intérieur", "<p>Ousmane Socé, dans <i>Karim</i> (1935), décrit la jeunesse sénégalaise tiraillée entre tradition et modernité.</p>"),
    ],
    exemples=[("Enjeu de lecture", "<p>Un texte de cette époque peut être lu comme témoignage et comme œuvre marquée par le regard de son temps.</p>")],
    methode=["Situer l’auteur et son contexte colonial.", "Analyser le point de vue du narrateur.", "Repérer les tensions entre tradition et modernité."],
    pieges=["Juger l’œuvre sans la replacer dans son époque.", "Confondre les dates de publication des œuvres."],
    exercices=[
        ("Qui publie Batouala en 1921 ?", "René Maran."),
        ("Quel roman de 1935 décrit la jeunesse sénégalaise ?", "Karim, d’Ousmane Socé."),
    ])

F6 = mkf(6, "La littérature négro-africaine (1945-1960)", "🌍",
    retenir=[
        "Après la Seconde Guerre mondiale, la littérature africaine dénonce la colonisation et exprime l’identité.",
        "L’enfance et la culture traditionnelle deviennent des thèmes majeurs.",
        "Œuvres à retenir : L’Enfant noir (Camara Laye, 1953), Ville cruelle (Eza Boto, 1954), Une vie de boy (Ferdinand Oyono, 1956).",
    ],
    repere="1953 : Camara Laye, L’Enfant noir · 1954 : Eza Boto, Ville cruelle · 1956 : Ferdinand Oyono, Une vie de boy · 1958 : Chinua Achebe, Things Fall Apart (en anglais)",
    vocab=["<b>Décolonisation</b> : processus par lequel les colonies accèdent à l’indépendance.", "<b>Roman d’apprentissage</b> : récit du passage de l’enfance à l’âge adulte."],
    sections=[
        ("Dénoncer la colonisation", "<p>Ferdinand Oyono, dans <i>Une vie de boy</i> (1956), montre le regard d’un domestique africain sur ses maîtres européens.</p>"),
        ("Évoquer l’enfance et la tradition", "<p>Camara Laye, dans <i>L’Enfant noir</i> (1953), raconte une enfance guinéenne marquée par la tradition et l’école.</p>"),
    ],
    exemples=[("Un texte à commenter", "<p>Un passage sur l’école coloniale peut être étudié comme témoignage et comme critique du système.</p>")],
    methode=["Identifier le narrateur : enfant, domestique, témoin.", "Repérer l’ironie ou la critique dans le récit.", "Relier l’œuvre à la décolonisation."],
    pieges=["Confondre <i>Things Fall Apart</i> (écrit en anglais par Achebe) avec une œuvre écrite en français : sa traduction française est <i>Le Monde s’effondre</i>.", "Oublier que plusieurs de ces auteurs sont des témoins directs de la colonisation."],
    exercices=[
        ("Quel est le thème principal de L’Enfant noir ?", "L’enfance guinéenne, la tradition et l’école."),
        ("Pourquoi Une vie de boy est-il un roman critique ?", "Il montre la colonisation à travers le regard d’un domestique africain."),
    ])

F7 = mkf(7, "La littérature négro-africaine (1960 à nos jours)", "🌱",
    retenir=[
        "Après les indépendances, les œuvres interrogent le pouvoir, la modernité et la place de la tradition.",
        "Les romanciers critiquent aussi les régimes post-coloniaux.",
        "Œuvres à retenir : Les Bouts de bois de Dieu (Sembène, 1960), L’Aventure ambiguë (Cheikh Hamidou Kane, 1961), Les Soleils des indépendances (Kourouma, 1968), Le Baobab fou (Ken Bugul, 1982).",
    ],
    repere="1960 : Sembène, Les Bouts de bois de Dieu · 1961 : Cheikh Hamidou Kane, L’Aventure ambiguë · 1968 : Kourouma, Les Soleils des indépendances · 1982 : Ken Bugul, Le Baobab fou",
    vocab=["<b>Indépendance</b> : accès d’un pays à la souveraineté politique.", "<b>Tiraillement</b> : conflit intérieur entre deux mondes, tradition et modernité."],
    sections=[
        ("La tradition face à la modernité", "<p>Cheikh Hamidou Kane, dans <i>L’Aventure ambiguë</i> (1961), décrit un jeune Diallobé pris entre la foi de ses ancêtres et l’école occidentale.</p>"),
        ("La critique du pouvoir", "<p>Kourouma, dans <i>Les Soleils des indépendances</i> (1968), montre la désillusion après les indépendances. Sembène, dans <i>Les Bouts de bois de Dieu</i> (1960), décrit une grève de cheminots.</p>"),
    ],
    exemples=[("Un texte à relier", "<p>Un extrait de Sembène peut être rapproché d’un passage de Kane : deux regards sur la modernité africaine.</p>")],
    methode=["Situer l’œuvre dans l’après-indépendance.", "Repérer le conflit entre deux mondes.", "Comparer deux auteurs sur un même thème."],
    pieges=["Réduire le roman à une thèse politique : les personnages ont aussi une vie intérieure.", "Confondre les dates des œuvres."],
    exercices=[
        ("Quel roman de 1961 raconte le tiraillement entre foi et école occidentale ?", "L’Aventure ambiguë, de Cheikh Hamidou Kane."),
        ("Quel roman de Kourouma critique la désillusion des indépendances ?", "Les Soleils des indépendances (1968)."),
    ])

F8 = mkf(8, "Méthode : les types d’exercices", "🖋️",
    retenir=[
        "Le commentaire composé analyse un texte en étapes : situer, lire, dégager des axes, conclure.",
        "La dissertation répond à une question par une problématique et un plan argumenté.",
        "L’explication comparée, le résumé suivi de discussion, l’exposé et le débat complètent la formation.",
    ],
    repere="Commentaire : situer, lire, axes, conclusion · Dissertation : amener, problématique, plan, conclusion",
    vocab=["<b>Problématique</b> : question directrice qui guide la réflexion.", "<b>Axe</b> : partie d’un plan qui développe une idée."],
    sections=[
        ("Le commentaire composé", "<p>On présente le texte et l’auteur, on lit le texte, on dégage deux ou trois mouvements, puis on conclut sur l’intérêt de l’œuvre.</p>"),
        ("La dissertation", "<p>On amène le sujet, on pose une problématique, on construit un plan en deux ou trois parties, puis une conclusion ouvre sur une question nouvelle.</p>"),
        ("Les autres exercices", "<p>L’explication comparée rapproche deux textes. Le résumé suivi de discussion exige de restituer un texte puis de le discuter. L’exposé et le débat développent l’oral.</p>"),
    ],
    exemples=[("Exemple de problématique", "<p>Sujet : « La littérature peut-elle témoigner de l’histoire ? » La problématique interroge la différence entre témoignage et fiction.</p>")],
    methode=["Lire la consigne avant de commencer.", "Pour le commentaire : un mouvement = une idée.", "Pour la dissertation : une partie = un argument, avec exemple."],
    pieges=["Paraphraser le texte au lieu de l’analyser.", "Faire un plan sans problématique."],
    exercices=[
        ("Quelles sont les étapes d’un commentaire composé ?", "Situer le texte, lire, dégager des axes, conclure."),
        ("Quelle est la différence entre commentaire et dissertation ?", "Le commentaire analyse un texte ; la dissertation répond à une question par une argumentation."),
    ], duree="1 h")

F9 = mkf(9, "La littérature négro-africaine : le théâtre", "🎭",
    retenir=[
        "Le théâtre négro-africain met en scène l’histoire, la colonisation et les conflits de valeurs.",
        "Il emprunte souvent des formes européennes pour dire une réalité africaine.",
        "Œuvres à retenir : L’Exil d’Albouri (Cheik Aliou Ndao), Monsieur Thôgô-Gnini (Bernard Dadié), La Tragédie du roi Christophe (Aimé Césaire, œuvre intégrale).",
    ],
    repere="Extraits : Cheik Aliou Ndao, L’Exil d’Albouri · Bernard Dadié, Monsieur Thôgô-Gnini · Œuvre intégrale : Aimé Césaire, La Tragédie du roi Christophe",
    vocab=["<b>Didascalie</b> : indication scénique qui guide le jeu et la mise en scène.", "<b>Tragédie</b> : œuvre où le héros est confronté à un destin qui le dépasse."],
    sections=[
        ("Le théâtre de l’histoire", "<p>Cheik Aliou Ndao, dans <i>L’Exil d’Albouri</i>, met en scène la résistance d’un chef face à la pénétration coloniale.</p>"),
        ("La satire sociale", "<p>Bernard Dadié utilise la comédie pour critiquer les travers de la société et des politiques.</p>"),
        ("La tragédie du pouvoir", "<p>Césaire, dans <i>La Tragédie du roi Christophe</i>, montre la chute d’un souverain qui reproduit la domination qu’il combattait.</p>"),
    ],
    exemples=[("Lire une scène", "<p>Une réplique qui oppose deux personnages révèle un conflit de valeurs : c’est le moteur de la scène.</p>")],
    methode=["Repérer les personnages, le lieu et l’enjeu de la scène.", "Analyser le discours : répliques, monologues, didascalies.", "Relier la scène au thème de l’histoire ou du pouvoir."],
    pieges=["Oublier les didascalies : elles font partie du sens.", "Confondre tragédie et drame."],
    exercices=[
        ("Quel dramaturge écrit La Tragédie du roi Christophe ?", "Aimé Césaire."),
        ("Quel est le thème central de L’Exil d’Albouri ?", "La résistance d’un chef face à la colonisation."),
    ])

F10 = mkf(10, "La littérature négro-africaine : la poésie et la négritude", "🥁",
    retenir=[
        "La négritude est un mouvement poétique qui affirme l’identité noire et la fierté culturelle.",
        "Léopold Sédar Senghor, Aimé Césaire et Léon-Gontran Damas en sont des figures majeures.",
        "Extraits à retenir : Lettres d’hivernage (Senghor), Arc musical (Tchicaya U Tam’si).",
    ],
    repere="1937 : Léon-Gontran Damas, Pigments · Extraits : Léopold Sédar Senghor, Lettres d’hivernage · Tchicaya U Tam’si, Arc musical",
    vocab=["<b>Négritude</b> : mouvement qui revendique l’identité noire face à la domination coloniale.", "<b>Vers libre</b> : vers sans régularité stricte de mètre ni de rimes."],
    sections=[
        ("Revendiquer l’identité", "<p>La négritude refuse le mépris colonial et affirme la valeur des cultures africaines et de la mémoire noire.</p>"),
        ("Une poésie de la mémoire", "<p>Senghor, dans ses poèmes, évoque la terre, le souvenir et la nostalgie de l’Afrique, en utilisant des images de la nature sénégalaise.</p>"),
        ("La poésie après la négritude", "<p>Tchicaya U Tam’si prolonge la recherche poétique par des images plus libres et une forme plus ouverte.</p>"),
    ],
    exemples=[("Un poème à commenter", "<p>Dans un extrait de Senghor, le lecteur repère les images de la terre et la voix du poète qui parle au nom de son peuple.</p>")],
    methode=["Repérer le « nous » et le « je » : identité collective ou personnelle.", "Analyser les images et leur sens symbolique.", "Relier le poème à la revendication identitaire."],
    pieges=["Réduire la négritude à un slogan : c’est aussi une recherche poétique.", "Confondre les poètes et leurs recueils."],
    exercices=[
        ("Qui sont trois figures de la négritude ?", "Senghor, Césaire, Damas (deux réponses suffisent)."),
        ("Que revendique la négritude ?", "L’identité noire et la valeur des cultures africaines face au mépris colonial."),
    ])

FR_PREM = [F1, F2, F3, F4, F5, F6, F7, F8, F9, F10]
