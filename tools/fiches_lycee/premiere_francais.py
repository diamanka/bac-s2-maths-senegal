# -*- coding: utf-8 -*-
# Français de Première (S1, S2, L1, L2) : parcours pédagogique d’après la CNF.
# Conserver les adresses historiques ; les dix chapitres sont un découpage du site.
from .modele import hl, dt, fig
from html import escape

SRC = ('Référentiel : Commission nationale de français du Sénégal, Nouveaux programmes de français, '
       'édition 2008-2009, Première p. 16-25 ; recoupé avec une copie web des PHARES 2025-2026. '
       '<a href="../../lycee/premiere/francais-programme.html">Consulter les repères et les sources</a>. '
       'Découpage et fiche pédagogiques non officiels, à faire relire par ton professeur.')

def mkf(num, titre, ico, retenir, repere, vocab, sections, exemples, methode, pieges, exercices, duree="1 h 30"):
    return dict(slug=f"francais-{num:02d}", titre=f"Français · {titre}", ico=ico, c1="#354184", c2="#5665a9",
                niveau="Première", sous=f"Fiche leçon · Première · Français · Chapitre {num} · {duree}",
                source=SRC, exo_anchor=True, repere_title="Repères littéraires et méthodologiques", repere_columns=["Notion", "Repères"], extra_css=(":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#bacaff}:root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}"), retenir=retenir, formules=[[dt("Repères"), hl(repere)]], vocab=vocab,
                sections=sections, exemples=exemples, methode=methode, pieges=pieges, exercices=exercices)

F1 = mkf(1, "Le romantisme : poésie, roman et drame", "🌙",
    retenir=[
        "Le romantisme : poésie, roman et drame (vers 1820-1850) met en avant l’émotion, le moi, la nature et la liberté.",
        "Le drame romantique remet en question certaines règles classiques et associe tragique et comique.",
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

F2 = mkf(2, "Le réalisme et le naturalisme : roman français", "🏭",
    retenir=[
        "Le réalisme s’affirme au XIXe siècle, notamment vers 1850, et construit une représentation vraisemblable du monde social.",
        "Le naturalisme s’inspire des sciences de son époque pour explorer l’influence des milieux et de l’hérédité ; un roman n’est pas une expérience scientifique.",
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
        "Le Parnasse (années 1860-1880, avec des précurseurs) défend l’art pour l’art : la forme parfaite compte plus que le sentiment.",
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
    pieges=["Confondre parnasse et symbolisme : le premier décrit, le second suggère.", "Oublier que la construction formelle et le choix des sujets contribuent ensemble au sens."],
    exercices=[
        ("Quel principe le parnasse défend-il ?", "L’art pour l’art : la forme parfaite, sans épanchement personnel."),
        ("Citez un recueil parnassien.", "Émaux et camées (Gautier), Les Trophées (Hérédia)."),
    ])

F4 = mkf(4, "Le symbolisme", "🌀",
    retenir=[
        "Le symbolisme (affirmé dans les années 1880, avec des précurseurs) suggère plus qu’il ne décrit, par des images et des correspondances.",
        "La musicalité du vers et le vers libre sont recherchés.",
        "Baudelaire est un précurseur ; Verlaine et Rimbaud nourrissent le mouvement, auquel Mallarmé est associé.",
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

F5 = mkf(5, "Roman africain : mœurs, traditions et débuts (repères 1920-1945)", "✊🏾",
    retenir=[
        "Dans la première moitié du XXe siècle, des romans d’auteurs noirs de langue française explorent les sociétés africaines dans le contexte colonial.",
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

F6 = mkf(6, "Roman africain : contestation et décolonisation (repères 1945-1960)", "🌍",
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

F7 = mkf(7, "Roman africain : désenchantement et tendances récentes (depuis 1960)", "🌱",
    retenir=[
        "Après les indépendances, les œuvres interrogent le pouvoir, la modernité et la place de la tradition.",
        "Les romanciers critiquent aussi les régimes post-coloniaux.",
        "Œuvres à retenir : Les Bouts de bois de Dieu (Ousmane Sembène, 1960), L’Aventure ambiguë (Cheikh Hamidou Kane, 1961), Les Soleils des indépendances (Kourouma, 1968), Le Baobab fou (Ken Bugul, 1983).",
    ],
    repere="1960 : Sembène, Les Bouts de bois de Dieu · 1961 : Cheikh Hamidou Kane, L’Aventure ambiguë · 1968 : Kourouma, Les Soleils des indépendances · 1983 : Ken Bugul, Le Baobab fou",
    vocab=["<b>Indépendance</b> : accès d’un pays à la souveraineté politique.", "<b>Tiraillement</b> : conflit intérieur entre deux mondes, tradition et modernité."],
    sections=[
        ("La tradition face à la modernité", "<p>Cheikh Hamidou Kane, dans <i>L’Aventure ambiguë</i> (1961), décrit un jeune Diallobé pris entre la foi de ses ancêtres et l’école occidentale.</p>"),
        ("La critique du pouvoir", "<p>Kourouma, dans <i>Les Soleils des indépendances</i> (1968), montre la désillusion après les indépendances. Sembène, dans <i>Les Bouts de bois de Dieu</i> (1960), décrit une grève de cheminots.</p>"),
    ],
    exemples=[("Un texte à relier", "<p>Un extrait de Sembène peut être rapproché d’un passage de Kane : deux regards sur la modernité africaine.</p>")],
    methode=["Distinguer date de publication et époque de l’action : par exemple, la grève des cheminots décrite par Sembène a lieu avant les indépendances.", "Repérer le conflit entre deux mondes.", "Comparer deux auteurs sur un même thème."],
    pieges=["Réduire le roman à une thèse politique : les personnages ont aussi une vie intérieure.", "Confondre les dates des œuvres."],
    exercices=[
        ("Quel roman de 1961 raconte le tiraillement entre foi et école occidentale ?", "L’Aventure ambiguë, de Cheikh Hamidou Kane."),
        ("Quel roman de Kourouma critique la désillusion des indépendances ?", "Les Soleils des indépendances (1968)."),
    ])

F8 = mkf(8, "Méthodes : résumé, discussion, commentaire, dissertation et oral", "🖋️",
    retenir=[
        "Le commentaire composé analyse un texte en étapes : situer, lire, dégager des axes, conclure.",
        "La dissertation répond à une question par une problématique et un plan argumenté.",
        "L’explication comparée, le résumé suivi de discussion, l’exposé et le débat complètent la formation.",
    ],
    repere="Commentaire : situer, lire, axes, conclusion · Dissertation : amener, problématique, plan, conclusion",
    vocab=["<b>Problématique</b> : question directrice qui guide la réflexion.", "<b>Axe</b> : partie d’un plan qui développe une idée."],
    sections=[
        ("Le commentaire composé", "<p>On présente le texte et sa problématique, organise l’analyse en axes thématiques et justifie chaque interprétation par des indices précis. Le commentaire suivi, lui, suit la progression du passage.</p>"),
        ("La dissertation", "<p>On amène le sujet, on pose une problématique, on construit un plan en deux ou trois parties, puis une conclusion ouvre sur une question nouvelle.</p>"),
        ("Les autres exercices", "<p>L’explication comparée rapproche deux textes. Le résumé suivi de discussion exige de restituer un texte puis de le discuter. L’exposé et le débat développent l’oral.</p>"),
    ],
    exemples=[("Exemple de problématique", "<p>Sujet : « La littérature peut-elle témoigner de l’histoire ? » La problématique interroge la différence entre témoignage et fiction.</p>")],
    methode=["Lire la consigne avant de commencer.", "Dans le commentaire suivi : respecter la progression du texte ; dans le composé : regrouper les observations par axes.", "Dans la dissertation : chaque partie défend une idée directrice développée par des arguments et exemples analysés."],
    pieges=["Paraphraser le texte au lieu de l’analyser.", "Faire un plan sans problématique."],
    exercices=[
        ("Quelles sont les étapes d’un commentaire composé ?", "Situer le texte, lire, dégager des axes, conclure."),
        ("Quelle est la différence entre commentaire et dissertation ?", "Le commentaire analyse un texte ; la dissertation répond à une question par une argumentation."),
    ], duree="1 h")

F9 = mkf(9, "Théâtre romantique et négro-africain", "🎭",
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

F10 = mkf(10, "Poésie de la Négritude et autres voix africaines", "🥁",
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
        ("Qui sont trois figures de la négritude ?", "Senghor, Césaire et Damas."),
        ("Que revendique la négritude ?", "L’identité noire et la valeur des cultures africaines face au mépris colonial."),
    ])

FR_PREM = [F1, F2, F3, F4, F5, F6, F7, F8, F9, F10]

# Enrichissements pédagogiques originaux, référentiel CNF et repères bibliographiques.
def _schema(items):
    h = 26 + len(items)*82
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de synthèse" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="#f3f5ff"/>']
    for i, (head, detail) in enumerate(items):
        y = 12+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="#7180bd" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="#273569">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#37415e">{escape(detail)}</text>')
        if i < len(items)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="#5665a9" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

_ENRICH = [{"title":"Le lyrisme, du sentiment personnel à la voix collective","body":"<p>Le lyrisme personnel exprime une expérience intime ; le lyrisme social transforme une émotion en prise de parole pour autrui. Étudier l’énonciation, le rythme et les images, sans confondre auteur et locuteur. Le roman romantique et le drame explorent aussi la liberté, le conflit et l’imagination.</p><p><b>Repères de lecture :</b> Lamartine, <i>Méditations poétiques</i> ; Hugo, <i>Notre-Dame de Paris</i> ou <i>Hernani</i> ; Musset, <i>Lorenzaccio</i>.</p>","graph":[["Une expérience","Perte, amour, inquiétude"],["Une mise en mots","Je, images, rythme"],["Une portée","Intime ou collective"]],"ex":[["Dans le vers inventé « Mon cœur cherche un rivage que le temps efface », relève une image et interprète-la.","Le rivage figure un refuge ; le temps qui l’efface évoque la perte. L’image rend concrète une inquiétude intime."],["À partir d’une scène opposant un souverain à son peuple, quel enjeu du drame romantique pourrais-tu étudier ?","Les libertés et le conflit entre l’individu et l’autorité, en s’appuyant sur la parole et les actions des personnages."],["Propose deux axes pour une dissertation sur le pouvoir du lyrisme.","1. Le poème donne forme aux sentiments personnels. 2. Il peut aussi transmettre une expérience collective et défendre une cause. Chaque axe doit être illustré."]]},{"title":"Lire le roman français du XIXe siècle","body":"<p><b>Œuvre intégrale au choix :</b> <i>Le Père Goriot</i> (Balzac) ou <i>Madame Bovary</i> (Flaubert). Les extraits de Stendhal, Zola, Maupassant ou Hugo complètent la lecture. Compare le rôle du narrateur, les lieux, les relations sociales et l’évolution des personnages.</p><p>Le réalisme vise la vraisemblance, sans être une copie neutre du réel. Le naturalisme met davantage l’accent sur les déterminations sociales et biologiques selon les conceptions du XIXe siècle.</p>","graph":[["Réalisme","Vraisemblance et société"],["Point commun","Observation et détail"],["Naturalisme","Milieu et hérédité"]],"ex":[["Pourquoi le naturalisme n’est-il pas synonyme de réalisme ?","Le naturalisme est un courant particulier qui approfondit l’observation des milieux et l’idée de déterminisme ; le réalisme est plus large."],["Un narrateur décrit les meubles luxueux d’une maison et les vêtements usés du domestique. Quelle fonction remplit ce détail ?","Le contraste fait apparaître la hiérarchie sociale et peut orienter un regard critique."],["Pour une fiche de lecture du Père Goriot, quelles quatre informations rechercher ?","Personnages et liens, lieux et époque, étapes de l’intrigue, thèmes et choix narratifs. Expliquer comment ces éléments se répondent."]]},{"title":"Forme et travail du vers","body":"<p>Le premier <i>Parnasse contemporain</i> paraît en 1866. La régularité des vers, la précision du lexique et la composition des images contribuent à créer un objet esthétique. La retenue n’interdit ni toute émotion ni tout sujet social.</p><p><b>Lectures :</b> Gautier, <i>Émaux et camées</i> ; Leconte de Lisle, <i>Poèmes antiques</i> ; Hérédia, <i>Les Trophées</i> ; Théodore de Banville.</p>","graph":[["Matière du poème","Objets, paysages, mythes"],["Travail de la forme","Mètre, rimes, images"],["Effet de lecture","Précision et beauté"]],"ex":[["Le titre Les Trophées renvoie à quel auteur ?","José-Maria de Hérédia."],["Écris une hypothèse de lecture pour un sonnet décrivant une statue.","Le poème peut rivaliser avec la sculpture en donnant au langage une forme précise et durable ; vérifier cette hypothèse par les détails et le rythme."],["Un poème est-il nécessairement parnassien parce qu’il est un sonnet ?","Non. Le sonnet est utilisé par plusieurs courants ; il faut aussi considérer la démarche, les thèmes et le style."]]},{"title":"Sonorités, images et suggestion","body":"<p>Le symbolisme se constitue comme mouvement au cours des années 1880. La poésie privilégie l’évocation indirecte : une image peut susciter plusieurs interprétations. Baudelaire, avec <i>Les Fleurs du mal</i>, sert de repère préalable ; étudier aussi Verlaine, <i>Poèmes saturniens</i>, Rimbaud et Mallarmé.</p><p>Une allitération est la répétition de consonnes ; une assonance est celle de sons vocaliques. Il faut relier leur effet à l’atmosphère et au sens du passage.</p>","graph":[["Signe concret","Une image, un son"],["Réseau d’échos","Correspondances des sens"],["Sens suggéré","Hypothèses argumentées"]],"ex":[["Dans le vers inventé « Le silence sème ses secrets », relève un procédé sonore.","La répétition du son /s/ forme une allitération, qui peut suggérer une ambiance feutrée."],["Compare une description réaliste d’un brouillard et son usage symbolique.","La première peut situer le lieu ; la seconde peut évoquer une incertitude intérieure. Un texte peut cumuler ces fonctions."],["Comment justifier une interprétation symboliste sans arbitraire ?","Relever plusieurs indices convergents (images, champs lexicaux, sonorités, contexte), puis expliquer leur relation."]]},{"title":"Romans de mœurs et de traditions : des œuvres différentes","body":"<p>Le programme propose des extraits de René Maran, Ousmane Socé et Paul Hazoumé. Les romans ne forment pas un ensemble idéologiquement uniforme : <i>Batouala</i> remet en cause les violences coloniales ; <i>Karim</i> interroge la société et la modernité ; <i>Doguicimi</i> met en scène un passé africain.</p><p>Pour étudier une œuvre, distingue le contexte d’écriture, l’époque racontée et le point de vue du récit.</p>","graph":[["Contexte d’écriture","Période coloniale"],["Monde raconté","Sociétés, traditions, histoire"],["Regard du récit","Distance, critique, tensions"]],"ex":[["Pourquoi faut-il éviter de qualifier tous les romans des années 1920-1945 de romans de consentement ?","Ils présentent des regards variés, de la description à la critique de la domination ; Batouala en est un contre-exemple important."],["Distingue contexte d’écriture et époque racontée dans un roman historique.","Le premier désigne le moment où l’auteur écrit ; la seconde désigne le temps de l’action, qui peut être bien antérieur."],["Propose une question de commentaire sur le rapport à la tradition dans un extrait de Karim.","Comment les choix du narrateur font-ils émerger les tensions entre héritage culturel et aspirations individuelles ?"]]},{"title":"Romans de contestation : parcours d’œuvres","body":"<p><b>Œuvre intégrale africaine au choix dans le référentiel :</b> Abdoulaye Sadji, <i>Nini, mulâtresse du Sénégal</i>, ou Ferdinand Oyono, <i>Une vie de boy</i>. Extraits complémentaires : Eza Boto (Mongo Beti), Camara Laye, Chinua Achebe (en traduction), Ferdinand Oyono, notamment <i>Le Vieux Nègre et la médaille</i>.</p><p>Le choix d’un narrateur, l’ironie et le contraste entre discours et actes permettent d’interroger les effets du système colonial. Le roman d’enfance n’est pas nécessairement une dénonciation directe.</p>","graph":[["Discours de pouvoir","Promesses, autorité"],["Expérience du héros","Contraintes et contradictions"],["Effet du récit","Ironie ou critique"]],"ex":[["Quels deux romans africains le référentiel propose-t-il en œuvre intégrale au choix ?","Nini, mulâtresse du Sénégal (Abdoulaye Sadji) ou Une vie de boy (Ferdinand Oyono)."],["Comment le regard d’un personnage subalterne peut-il produire de l’ironie ?","Il révèle le décalage entre les paroles valorisantes du pouvoir et les injustices vécues."],["Que comparerais-tu entre deux récits sur la colonisation ?","Le narrateur, la position des personnages, la situation historique, les procédés de critique et l’effet produit sur le lecteur."]]},{"title":"Désenchantement et tendances récentes","body":"<p>Le troisième ensemble aborde les critiques des indépendances et les évolutions du roman africain. <i>L’Aventure ambiguë</i> est citée dans le programme ; <i>Les Soleils des indépendances</i> illustre la critique du pouvoir. <i>Les Bouts de bois de Dieu</i> paraît en 1960 mais raconte une grève de 1947-1948.</p><p>Les tendances récentes peuvent explorer la migration, les voix féminines, la mémoire, les langues et les formes narratives. <i>Le Baobab fou</i> est une piste d’approfondissement, et non une œuvre intégrale imposée par le référentiel.</p>","graph":[["Traditions et mœurs","Représenter un monde"],["Contestation","Interroger la domination"],["Désenchantement","Critiquer les promesses"],["Tendances récentes","Migrations, voix, mémoire"]],"ex":[["Pourquoi une œuvre publiée en 1960 n’est-elle pas forcément un récit de l’après-indépendance ?","L’époque de l’action peut précéder la publication ; Sembène raconte une grève de cheminots des années 1947-1948."],["Que peut apporter une narration à plusieurs voix à un roman contemporain ?","Elle fait entendre des expériences et perspectives différentes, peut remettre en question un récit unique et enrichit le débat."],["Propose deux axes sur la littérature et la désillusion politique.","1. L’écrivain met en scène l’écart entre promesses et expérience. 2. La fiction explore aussi les choix individuels, la mémoire et les espoirs. Appuyer chaque axe sur des œuvres."]]},{"title":"Méthodes : résumé, commentaire, argumentation et oral","body":"<h3>Résumé et discussion</h3><p>Dégager la thèse, les étapes du raisonnement et la hiérarchie des idées. Reformuler dans la longueur demandée sans avis personnel. La discussion, distincte du résumé, défend un point de vue argumenté.</p><h3>Commentaire suivi ou composé</h3><p>Observer les procédés, relier forme et sens ; le suivi conserve l’ordre du passage, tandis que le composé rassemble les observations en axes. Éviter la paraphrase et les citations sans analyse.</p><h3>Oral et écrits fonctionnels</h3><p>Pour un exposé ou débat : délimiter le sujet, sélectionner des sources, organiser les arguments et écouter les objections. Un compte rendu restitue fidèlement les faits ; un rapport expose constats et, si nécessaire, recommandations. Adapter toute correspondance au destinataire, à l’objet et au registre.</p>","graph":[["Comprendre","Consigne et sujet"],["Organiser","Idées, exemples, plan"],["Rédiger / exposer","Arguments et preuves"],["Relire","Cohérence et langue"]],"ex":[["Résumé : le texte défend la lecture régulière, donne deux anecdotes et conclut qu’elle développe l’autonomie. Que conserver ?","La thèse et les arguments indispensables ; écarter les anecdotes illustratives sauf si leur fonction est nécessaire. Reformuler en respectant la consigne."],["Commentaire suivi et composé : explique la différence de plan.","Le suivi respecte la progression du passage ; le composé regroupe des observations selon des axes cohérents, sans nécessairement suivre l’ordre du texte."],["Exposé : prépare un plan de trois parties sur des œuvres qui contestent la domination coloniale.","1. Contexte et définition du sujet. 2. Analyse comparée de procédés narratifs sur deux textes. 3. Bilan argumenté et limites, avec sources."]]},{"title":"Théâtre romantique et théâtre négro-africain","body":"<p>Le programme associe des extraits de <i>Hernani</i> (Hugo) et <i>Lorenzaccio</i> (Musset) au théâtre d’Amadou Cissé Dia (<i>Les Derniers Jours de Lat Dior</i>), Cheik Aliou Ndao (<i>L’Exil d’Albouri</i>, titre de l’éditeur), Bernard Dadié et Aimé Césaire. <b>Œuvre intégrale :</b> <i>La Tragédie du roi Christophe</i> (1963). Étudier le conflit entre construction d’un État libre et exercice autoritaire du pouvoir en Haïti, sans réduire la pièce à une simple leçon d’histoire.</p><p>La double énonciation : un personnage s’adresse à un autre, mais son discours est aussi entendu par le public.</p>","graph":[["Auteur / texte","Dialogues et didascalies"],["Scène","Acteurs, gestes, espace"],["Public","Interprétation et émotion"]],"ex":[["Quelle œuvre théâtrale intégrale figure au programme national ?","La Tragédie du roi Christophe d’Aimé Césaire."],["Une didascalie indique qu’un personnage se tait après une menace. Pourquoi l’étudier ?","Le silence et le jeu scénique peuvent exprimer peur, résistance ou hésitation ; ils modifient la lecture du dialogue."],["En quoi le théâtre historique n’est-il pas un simple manuel d’histoire ?","Il transforme les faits en action dramatique, sélectionne des événements et construit des personnages, des conflits et une interprétation."]]},{"title":"La poésie de la Négritude et au-delà","body":"<p>Le référentiel cite, entre autres, Senghor (<i>Lettres d’hivernage</i>), René Depestre, Malick Fall, Tchicaya U Tam’si, Cheik Aliou Ndao, Paul Dakeyo et Amadou Lamine Sall. Ne pas ramener chaque poète à la Négritude : leurs esthétiques et leurs époques diffèrent.</p><p>Réviser la versification (mètre, strophe, rime, rythme), puis relier ces formes aux images, à l’énonciation et aux thèmes. Distinguer une parole intime d’une prise de parole collective.</p>","graph":[["Voix poétique","Je, nous, adresse"],["Matière du poème","Rythme, images, sons"],["Lecture interprétative","Identité, mémoire, époque"]],"ex":[["Cite deux poètes africains du référentiel autres que Senghor.","Par exemple Malick Fall et Amadou Lamine Sall ; Tchicaya U Tam’si et René Depestre sont aussi cités."],["Pourquoi un poème écrit en vers libres n’est-il pas sans rythme ?","Le rythme dépend aussi des accents, pauses, répétitions, groupes syntaxiques et longueurs des vers."],["Présente une distinction entre Négritude et autres voix de la poésie africaine.","La Négritude est un mouvement historique d’affirmation culturelle ; d’autres poètes revendiquent des approches esthétiques, politiques et personnelles variées."]]}]
for _c, _e in zip(FR_PREM, _ENRICH):
    _c["sections"].append((_e["title"], _e["body"] + fig(_schema(_e["graph"]), "Schéma de synthèse original : les liens entre les notions.")))
    _c["exercices"].extend(tuple(x) for x in _e["ex"])
