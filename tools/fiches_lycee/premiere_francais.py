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

# Approfondissements : leçons existantes et activités précédentes conservées.
# Les passages marqués « texte original » ne sont pas des citations des auteurs.
from .modele import table

_CNF = 'https://ressources.ifmen.sn/IMG/pdf/franc_ens_sec_gen.pdf'
_CNF_COPIE = 'https://fr.scribd.com/document/362666864/Prog-Francais-Lycee'
_PHARES = 'https://www.scribd.com/document/957910382/PHARES-Franc-ais-1e-re-LS-Interacade-mie'
_LAC = 'https://fr.wikisource.org/wiki/M%C3%A9ditations_po%C3%A9tiques_%28%C3%A9d._originale_1820%29/Le_Lac'
_ART = 'https://fr.wikisource.org/wiki/L%E2%80%99Art'
_CORR = 'https://fr.wikisource.org/wiki/Les_Fleurs_du_mal_%28%C3%A9d._1857%29/Correspondances'
_GORIOT = 'https://fr.wikisource.org/wiki/Le_P%C3%A8re_Goriot_%281910%29/I'
_HERNANI = 'https://fr.wikisource.org/wiki/Hernani'
_STYLE = """
.fr-passage{border-left:4px solid #5364a5;padding:.55em .85em;background:#f2f4ff;border-radius:4px;margin:.7em 0;white-space:pre-line;display:block}
.fr-note{border-left:4px solid #ba8b29;padding:.55em .8em;background:#fff8e4;border-radius:4px}
:root[data-theme='dark'] .fr-passage{background:#26314f;color:#f0f3ff}
:root[data-theme='dark'] .fr-note{background:#423720;color:#fff4ce}
:root[data-theme='dark'] .box .tbl td{color:#e6eaf6}
.tbl th,.tbl td{overflow-wrap:anywhere}
"""
def _p(s):return '<p>'+s+'</p>'
def _q(s, label='Texte original d’entraînement'):
    return '<p><strong>'+escape(label)+'</strong></p><blockquote class="fr-passage">'+escape(s)+'</blockquote>'
def _source(url, label):
    return '<a href="'+url+'">'+escape(label)+'</a>'
def _add(c, sections, ex, cites=(), new_exemples=()):
    c['plain_text']=True
    c['extra_css']+=_STYLE
    c['sections'].extend(sections)
    c['exercices'].extend((q.replace('<p><strong>', '<span><strong>').replace('</strong></p>', '</strong></span> ').replace('<blockquote class="fr-passage">', '<span class="fr-passage">').replace('</blockquote>', '</span>'), a) for q,a in ex)
    c['exemples'].extend(new_exemples)
    c['source'] += ' Référentiel CNF : '+', '.join(_source(_CNF+'#page='+str(n),'p. '+str(n)) for n in (16,19,20,23,24,25))+'. La version institutionnelle est indexée mais le téléchargement direct n’a pas été confirmé ; '+_source(_CNF_COPIE,'copie web consultable')+'. Progression locale : '+_source(_PHARES,'PHARES 2025–2026 (copie web)')+'.'
    if cites: c['source'] += ' Textes primaires / références : '+' ; '.join(_source(u,l) for u,l in cites)+'.'
def _theme_table(rows):
    return table(['Œuvre ou auteur','Statut','Piste d’analyse'],rows)
def _guide(title,auteur,repere,personnages,questions):
    return _p('<strong>'+title+' — '+auteur+'</strong>. '+repere)+table(['Personnage / lien','Enjeu de lecture'],personnages)+_p('<strong>Après la lecture intégrale :</strong> '+questions)

# Ajustements bibliographiques et formulations sans retrait d'activité.
F7["sections"][-1]=(F7["sections"][-1][0],F7["sections"][-1][1].replace(
    '<i>Le Baobab fou</i> est une piste d’approfondissement, et non une œuvre intégrale imposée par le référentiel.',
    '<i>Le Baobab fou</i> figure explicitement dans les extraits proposés (CNF p. 20), et non parmi les œuvres intégrales imposées.'))
F8["sections"][1]=(F8["sections"][1][0],F8["sections"][1][1].replace('une conclusion ouvre sur une question nouvelle','la conclusion répond au sujet, une ouverture n’étant utile que si elle est pertinente'))
F1["pieges"][0]='Ne pas opposer mécaniquement romantisme et réalisme : leurs thèmes et démarches peuvent se recouper.'
F2["vocab"][0]='<b>Réalisme</b> : esthétique qui construit une représentation vraisemblable du monde contemporain, à partir de choix narratifs.'
F4["sections"][2]=(F4["sections"][2][0],'<p>Rimbaud explore les ressources du vers et du poème en prose ; Mallarmé expérimente le rôle du blanc et de la composition de la page. Tous les symbolistes n’emploient pas le vers libre.</p>')
F9["retenir"][1]='Les formes théâtrales sont diverses : traditions scéniques, drame, comédie, satire et tragédie permettent de mettre en scène des conflits historiques et sociaux.'
F10["sections"][2]=(F10["sections"][2][0],'<p>Tchicaya U Tam’si développe une recherche poétique singulière, qui ne se réduit pas aux catégories de la Négritude. Lire les images et les rythmes dans chaque texte.</p>')

_add(F1,[
 ('Du préromantisme aux formes romantiques',_p('Le <strong>préromantisme</strong> désigne rétrospectivement des sensibilités qui préparent le mouvement : solitude, nature, mémoire, sensibilité individuelle, notamment chez Rousseau et Chateaubriand. Les PHARES suggèrent une révision des Lumières avant le romantisme. Le roman romantique explore le passé, les passions et les conflits de l’individu ; le drame associe des registres contrastés. Le mouvement n’est pas limité au seul lyrisme.')),
 ('Repères de lecture',_theme_table([['Chateaubriand — René (1802)','Repère de lecture','Mélancolie, solitude, narration rétrospective.'],['Lamartine — Méditations poétiques (1820)','Auteur d’extraits poétiques CNF','Temps, souvenir, adresse lyrique.'],['Hugo — Notre-Dame de Paris (1831)','Exemple PHARES, roman','Histoire, architecture, destin des personnages.'],['Hugo — Hernani (1830) ; Musset — Lorenzaccio (1834)','Extraits CNF','Liberté dramaturgique, pouvoir, conflit.'],['Vigny ; Musset','Auteurs d’extraits poétiques CNF','Solitude, douleur, réflexion sur la condition humaine.']])),
 ('Le lyrisme au travail',_q('Ô temps ! suspends ton vol !','Lamartine, « Le Lac », Méditations poétiques, édition de 1820 (courte citation)')+_p('L’apostrophe personnifie le temps et l’impératif traduit un désir impossible : prolonger un moment heureux. L’expérience intime devient une méditation plus générale sur la fuite du temps. Le lyrisme social, lui, peut porter une parole collective, par exemple dans une œuvre engagée. Attention : le locuteur construit par le texte n’est pas automatiquement l’auteur.'))
],[
 ('<strong>Texte suivi de questions.</strong>'+_q('Le soleil disparaît derrière le fleuve. Je demeure sur la rive où nous parlions autrefois. L’eau avance, indifférente, tandis que mon souvenir revient vers toi. Je voudrais retenir ce soir dans une poignée de lumière.')+'<br>1. Repère deux marques du lyrisme. 2. Identifie une image et son effet. 3. Explique la relation entre le paysage et le souvenir.',
  _p('<strong>1.</strong> Le « je », « mon souvenir » et l’adresse « toi » expriment une expérience personnelle. <strong>2.</strong> La « poignée de lumière » est une image du désir de préserver un instant fragile. <strong>3.</strong> L’eau avance tandis que le souvenir revient : le paysage matérialise la tension entre le temps irréversible et la mémoire.')),
 ('<strong>Commentaire guidé.</strong> Sur la citation de Lamartine ci-dessus, explique l’apostrophe et l’impératif puis rédige une phrase d’interprétation.',
  _p('Le vocatif « Ô temps » transforme une notion abstraite en interlocuteur. « Suspends » est un impératif impossible à exécuter. Cette tension dramatise l’impuissance humaine devant le passage du temps. Exemple de phrase : le poète donne une voix à son désir de retenir le bonheur par une adresse à une force qu’il ne peut maîtriser.')),
 ('<strong>Dissertation littéraire.</strong> La poésie romantique ne sert-elle qu’à exprimer les sentiments personnels ? Propose une introduction, un plan et une conclusion.',
  _p('<strong>Introduction :</strong> l’expression du moi est un trait marquant de la poésie romantique, comme l’illustrent les méditations sur l’amour et le temps. Pourtant, la poésie peut aussi s’adresser à une communauté ou interroger une époque. Il faut donc étudier le passage de la parole intime à la parole collective.')+_p('<strong>I.</strong> Le lyrisme donne forme à une expérience singulière (Lamartine). <strong>II.</strong> Les mêmes procédés, l’apostrophe et les images, peuvent porter une expérience partagée ou une cause (Hugo). <strong>Conclusion :</strong> l’intime n’épuise pas la fonction du lyrisme ; il peut devenir le point de départ d’une réflexion collective.'))
],cites=[(_LAC,'Lamartine, Le Lac, édition 1820')])

_add(F2,[
 ('Deux œuvres intégrales au choix : guides de lecture',_guide('Le Père Goriot (1835)','Honoré de Balzac','Paris, 1819 : la pension Vauquer et les milieux aristocratiques font apparaître les échelons de la société. La trajectoire de Rastignac s’entrecroise avec celle de Goriot.',[['Goriot et ses filles','Sacrifice familial, argent, reconnaissance.'],['Rastignac','Apprentissage social et ambition.'],['Vautrin','Propositions et enjeux moraux.'],['Madame Vauquer','Pension, milieu social, regard narratif.']],'Décrire trois lieux et leur rôle, suivre l’évolution de Rastignac, expliquer comment les rapports d’argent et de famille structurent l’intrigue.')+
  _guide('Madame Bovary (1857)','Gustave Flaubert','Le roman suit les aspirations d’Emma Bovary et le décalage entre ses rêves nourris de lectures et son existence. La narration associe ironie, précision descriptive et proximité avec certains points de vue.',[['Emma','Désirs, ennui, illusions, choix.'],['Charles Bovary','Vie conjugale et décalage des attentes.'],['Rodolphe et Léon','Promesses et déceptions.'],['Lheureux','Crédit, consommation, endettement.']],'Reconstituer les principaux déplacements, distinguer la voix narrative de la pensée des personnages, analyser une description et ses relations avec l’intrigue.')),
 ('Outils du récit',table(['Outil','Définition','Question de lecture'],[['Narrateur','Instance qui raconte','Fait-il partie de l’histoire ?'],['Focalisation','Informations accessibles au lecteur','Le lecteur sait-il plus ou moins que le personnage ?'],['Scène','Temps du récit proche du temps de l’action','Dialogue, moment développé.'],['Sommaire','Longue période résumée','Quels éléments sont sélectionnés ?'],['Ellipse','Période non racontée','Quel saut temporel est effectué ?']])+_p('Le naturalisme est notamment illustré dans les PHARES par <i>La Bête humaine</i> (Zola) et <i>Une vie</i> (Maupassant). Ce sont des supports d’extraits, non les deux intégrales CNF. La comparaison réalisme/naturalisme porte sur la construction du milieu, les choix du narrateur et les déterminations envisagées par l’écrivain.')),
 ('Lire un détail concret',_q('une pension bourgeoise établie rue Neuve-Sainte-Geneviève','Balzac, Le Père Goriot, début, édition Calmann-Lévy 1910 (court extrait)')+_p('L’adresse précise situe l’action dans un espace parisien reconnaissable ; « bourgeoise » donne un indice socio-économique. L’espace construit par la fiction contribue à établir l’effet de réel.'))
],[
 ('<strong>TSQ : description réaliste.</strong>'+_q('Dans la cour, les pavés s’enfonçaient près d’une gouttière cassée. À la fenêtre du premier étage, un rideau neuf masquait une chaise fendue. Le propriétaire se plaignait des dépenses ; le locataire comptait le prix du charbon.')+'<br>1. Relève trois détails concrets. 2. Interprète leur contraste. 3. Montre comment le passage peut préparer un conflit.',
  _p('Les pavés, la gouttière, le rideau et la chaise donnent des informations matérielles. Le neuf et l’usé coexistent, suggérant un effort pour cacher la dégradation. La différence de préoccupations entre propriétaire et locataire annonce un conflit économique.')),
 ('<strong>Évaluation d’intégrale au choix.</strong> Pour Le Père Goriot OU Madame Bovary, prépare une fiche de lecture : situation initiale, trois personnages, un tournant et un enjeu narratif.',
  _p('Pour Balzac : situer Paris en 1819 et la pension ; Goriot, Rastignac et Vautrin ; un tournant peut être la confrontation de Rastignac aux choix moraux liés à son ascension sociale ; enjeu : hiérarchie et pouvoir de l’argent. Pour Flaubert : mariage et vie provinciale d’Emma ; Emma, Charles et Lheureux ; un tournant possible est la montée de l’endettement ; enjeu : conflit entre rêves, vie sociale et réalité. Appuyer chaque réponse sur un passage effectivement lu.')),
 ('<strong>Dissertation.</strong> Le roman réaliste reproduit-il la réalité ? Propose un plan argumenté.',
  _p('<strong>I.</strong> Il construit un monde vraisemblable : lieux nommés, objets, institutions et rapports sociaux. <strong>II.</strong> Il sélectionne et organise ces éléments : narrateur, focalisation, composition, ironie. <strong>Conclusion :</strong> il ne copie pas passivement le réel ; il en produit une représentation littéraire susceptible de le rendre intelligible.'))
],cites=[(_GORIOT,'Balzac, Le Père Goriot, édition 1910, I')])

_add(F3,[
 ('Régularité et précision, sans simplification',_p('Le Parnasse contemporain (premier recueil en 1866) rassemble des poètes différents. Théophile Gautier est un précurseur : les objets travaillés, la sculpture et l’émail deviennent des métaphores de l’écriture. Leconte de Lisle, Hérédia et Banville explorent notamment les formes régulières, les mythes et les tableaux descriptifs. Un poème peut être formellement exigeant tout en exprimant une émotion contenue.')),
 ('Lire la forme d’un poème',table(['Notion','Repère'],[['Sonnet','Quatorze vers, traditionnellement deux quatrains et deux tercets.'],['Alexandrin','Douze syllabes en versification française classique.'],['Rimes','Plates AABB, croisées ABAB, embrassées ABBA ; richesse selon les sons communs.'],['Césure','Coupe structurante du vers, souvent 6/6 dans l’alexandrin classique.']])+_q('Tout passe. — L’art robuste\nSurvit à la cité,','Gautier, « L’Art », Émaux et Camées, édition Lemerre 1890 (deux courts vers)')+_p('L’opposition entre le temps qui efface et l’art qui demeure valorise la résistance de l’œuvre. Les vers brefs renforcent la concision. La forme n’est pas un simple ornement : elle participe à l’idée du poème.'))
],[
 ('<strong>Analyse de vers.</strong> Observe les deux vers de Gautier ci-dessus. Quelle opposition apparaît ? Comment le choix de l’adjectif « robuste » contribue-t-il au sens ?',
  _p('« Tout passe » exprime la fragilité des choses, tandis que « survit » associe l’art à la durée. L’adjectif « robuste » donne à l’art une force presque matérielle, proche de celle d’une sculpture ou d’un objet travaillé.')),
 ('<strong>Exercice de versification.</strong> Un sonnet possède quatre strophes de 4, 4, 3, 3 vers. Les deux premières ont les rimes ABBA ABBA. Nomme les strophes, le schéma et explique pourquoi la forme seule ne prouve pas l’appartenance au Parnasse.',
  _p('Deux quatrains puis deux tercets ; quatrains à rimes embrassées ABBA. Le sonnet existe avant et après le Parnasse, chez des poètes d’esthétiques différentes. Il faut également observer le thème, la précision descriptive et le rapport à l’émotion.')),
 ('<strong>Sujet type d’invention.</strong> Décris un objet courant comme une œuvre d’art en quatre phrases ou quatre vers libres. Utilise deux détails concrets et évite l’expression directe de tes émotions.',
  _p('Exemple original : « Une calebasse claire repose sur la table. Sa paroi porte des lignes fines et régulières. Le bord poli retient un mince cercle de lumière. L’ombre dessine au sol sa courbe exacte. » La précision des détails (lignes, bord, lumière) donne forme à l’objet ; l’exercice n’imite pas un auteur particulier.'))
],cites=[(_ART,'Gautier, L’Art, Émaux et Camées, édition 1890')])

_add(F4,[
 ('Le signe, les correspondances et les sons',_p('Le symbolisme se constitue dans les années 1880 ; Baudelaire (1857) est un repère antérieur majeur. Les PHARES proposent aussi <i>Poèmes saturniens</i> de Verlaine. Comparer les images concrètes, les sonorités, les pauses et les champs lexicaux ; ils créent des relations entre les sensations et les idées. Le sonnet, le vers libre et le poème en prose ne sont pas interchangeables.')),
 ('Une phrase poétique en réseau',_q('La Nature est un temple où de vivants piliers','Baudelaire, « Correspondances », Les Fleurs du mal, édition 1857, premier vers')+_p('La métaphore du temple transforme le monde visible en espace porteur de sens. Les piliers « vivants » suggèrent que la nature est animée. Une lecture symbolique s’appuie sur plusieurs indices du poème, non sur un dictionnaire de symboles universels.')+table(['Procédé','Effet possible à justifier'],[['Métaphore','Rapproche deux réalités différentes.'],['Synesthésie','Associe des perceptions de sens différents.'],['Allitération','Répétition de sons consonantiques.'],['Assonance','Répétition de sons vocaliques.']]))
],[
 ('<strong>TSQ.</strong>'+_q('Un parfum violet flottait dans le couloir. Le silence avait la douceur d’une étoffe et les pas lointains glissaient comme de petites ombres.')+'<br>1. Relève une synesthésie. 2. Repère une comparaison. 3. Propose deux indices qui suggèrent l’atmosphère.',
  _p('« Parfum violet » unit odorat et vision ; « douceur d’une étoffe » associe silence et toucher. « Comme de petites ombres » est une comparaison. Les mots « silence », « lointains », « glissaient », « ombres » installent une ambiance feutrée et incertaine.')),
 ('<strong>Commentaire guidé.</strong> Explique comment la métaphore du temple dans « Correspondances » renouvelle la description de la nature.',
  _p('Le temple n’est pas une simple description topographique : il donne au monde naturel une dimension de signification et de mystère. L’adjectif « vivants » contribue à animer cette architecture symbolique. L’interprétation doit rester ouverte et être confrontée à la suite du sonnet.')),
 ('<strong>Discussion littéraire.</strong> Une poésie qui suggère rend-elle nécessairement la lecture obscure ?',
  _p('La suggestion exige un lecteur actif et peut accroître la difficulté, puisqu’un symbole n’explique pas directement son sens. Toutefois, elle permet d’évoquer des sensations ou des expériences difficiles à formuler autrement. L’obscurité n’est donc pas nécessairement un défaut, à condition que l’interprétation puisse s’appuyer sur les indices du texte.'))
],cites=[(_CORR,'Baudelaire, Correspondances, édition 1857')])

_add(F5,[
 ('Des extraits au programme, pas de catégorie uniforme',_theme_table([['René Maran — Batouala (1921)','Extrait CNF et PHARES','Regard critique sur la domination coloniale, voix narratives.'],['Ousmane Socé — Karim (1935) ou Mirages de Paris (1937)','Extraits CNF','Modernité, attentes sociales, déplacement et relations.'],['Paul Hazoumé — Doguicimi (1938)','Extrait CNF','Reconstitution d’un passé historique africain, choix narratifs.'],['Bakary Diallo — Force-Bonté (1926)','Exemple PHARES, complément local','Récit de parcours et mise en perspective de son contexte colonial.']])+_p('Le premier roman africain de langue française ne se définit pas par une date unique : les classifications dépendent des langues, de l’origine des auteurs et des formes éditées. Les groupes du CNF concernent les évolutions du roman, sans imposer des frontières idéologiques ou chronologiques strictes.')),
 ('Focalisation et contexte',_p('Distinguer ce que vit le personnage, ce que le narrateur sélectionne et le contexte historique dans lequel l’auteur écrit. Une œuvre historique raconte souvent des événements antérieurs à sa publication. Le regard posé sur les coutumes peut être critique, valorisant, ambivalent ou variable selon les scènes. Ne pas traiter chaque fiction comme un témoignage documentaire transparent.'))
],[
 ('<strong>TSQ : tradition et changement.</strong>'+_q('Au marché, Awa reconnut les paniers tressés que sa grand-mère vendait autrefois. Un commerçant voisin proposait désormais des sacs de toile. Elle hésita : les paniers lui rappelaient les fêtes de son enfance, mais la toile était facile à transporter.')+'<br>1. Repère les deux objets opposés. 2. Explique la focalisation. 3. La scène condamne-t-elle automatiquement la modernité ?',
  _p('Paniers tressés et sacs de toile représentent deux usages. Le passage donne accès au souvenir et à l’hésitation d’Awa : la perception est liée au personnage. La modernité n’est pas condamnée mécaniquement : la toile possède un avantage pratique, tandis que le panier porte une valeur affective.')),
 ('<strong>Comparaison de lectures.</strong> Pourquoi ne faut-il pas ranger Batouala, Karim et Doguicimi dans une même thèse politique ?',
  _p('Les trois œuvres se distinguent par leurs choix narratifs, situations historiques et préoccupations. On peut comparer la critique de la domination coloniale, la réflexion sociale et l’évocation historique ; mais un jugement doit s’appuyer sur les passages effectivement lus.')),
 ('<strong>Dissertation.</strong> Le roman africain doit-il avant tout sauvegarder les traditions ? Donne un plan et une conclusion.',
  _p('<strong>I.</strong> Le récit peut conserver la mémoire des pratiques, des lieux et des savoirs. <strong>II.</strong> Il peut aussi discuter ces traditions, mettre en évidence les conflits ou inventer de nouvelles formes. <strong>Conclusion :</strong> la sauvegarde est une fonction possible du roman, mais l’œuvre littéraire ne se réduit pas à une obligation de conservation. Elle reste un espace de création et de réflexion.'))
])

_add(F6,[
 ('Roman africain : intégrale au choix et extraits',_theme_table([['Abdoulaye Sadji — Nini, mulâtresse du Sénégal','Œuvre intégrale au choix (CNF p19)','Identité, hiérarchies et préjugés dans la société coloniale.'],['Ferdinand Oyono — Une vie de boy (1956)','Œuvre intégrale au choix (CNF p19)','Journal de Toundi, ironie, rapports de pouvoir.'],['Eza Boto (Mongo Beti) — Ville cruelle','Extrait CNF','Ville, rapports économiques, pouvoir.'],['Camara Laye — L’Enfant noir','Extrait CNF','Enfance, éducation, mémoire.'],['Chinua Achebe — Le Monde s’effondre','Extrait CNF, traduction d’un roman écrit en anglais','Transformation d’une société et confrontation coloniale.'],['Ferdinand Oyono — Le Vieux Nègre et la médaille ; Chemin d’Europe','Extraits CNF','Critique des hiérarchies et des contradictions coloniales.']])),
 ('Fiche de lecture de Nini',_p('Choisir Nini si c’est l’intégrale retenue par le professeur. Suivre la protagoniste dans son environnement saint-louisien, observer les interactions entre catégories sociales et les représentations attachées à la couleur de peau. Noter les aspirations et contradictions révélées par les scènes. Le titre historique emploie une catégorie d’époque qui demande une lecture contextualisée : ne pas la reprendre comme jugement sur les personnes.')),
 ('Fiche de lecture de Une vie de boy',_p('Choisir Une vie de boy si c’est l’intégrale retenue. Toundi, narrateur du journal, observe les contradictions de l’ordre colonial ; l’encadrement narratif permet la découverte de son témoignage. Relever les décalages entre les propos valorisants du pouvoir et les comportements, sans inventer des paroles exactes.')+
  fig(_schema([('Récit d’encadrement','Découverte du journal'),('Journal de Toundi','Regard du personnage'),('Lecture','Écart entre paroles et actes')]),'Schéma original du dispositif narratif de Une vie de boy.'))
],[
 ('<strong>TSQ : ironie.</strong> '+_q('Le responsable déclara que le règlement était identique pour tous. Pourtant, il fit entrer son invité sans lui demander le billet qu’il venait d’exiger des autres. Le narrateur nota qu’une règle aussi souple ne pouvait certainement gêner personne.')+'<br>1. Relève le décalage. 2. Quelle phrase a une valeur ironique ? 3. Quelle critique est suggérée ?',
  _p('Le responsable prétend appliquer une règle commune, mais l’invité en est exempté. La dernière phrase semble approuver la règle « souple » : sa valeur ironique apparaît par opposition au comportement arbitraire. Le passage critique l’inégalité de traitement.')),
 ('<strong>Œuvre intégrale — compte rendu de lecture.</strong> Pour Nini OU Une vie de boy, présente le protagoniste, la forme narrative, deux rapports sociaux et deux scènes précises étudiées en classe.',
  _p('Pour Nini, centrer la réponse sur la protagoniste, les aspirations et préjugés du milieu colonial ; pour Une vie de boy, Toundi et son journal, les rapports hiérarchiques et les contradictions du discours du pouvoir. L’enseignant évaluera la précision des scènes réellement lues, leur ordre et la justification. Une réponse valable ne se limite pas à raconter le sujet général.')),
 ('<strong>Dissertation.</strong> Le témoignage romanesque dénonce-t-il plus efficacement l’injustice qu’un discours direct ? Développe deux axes.',
  _p('<strong>I.</strong> Le personnage et les choix du narrateur permettent de ressentir concrètement des rapports sociaux : journal, ironie, contraste des scènes. <strong>II.</strong> Le discours direct peut préciser les faits et les arguments qu’une fiction laisse ouverts. <strong>Conclusion :</strong> l’efficacité varie selon le but ; le roman invite le lecteur à interpréter une expérience et ne remplace pas l’analyse historique.'))
])

_add(F7,[
 ('Œuvres proposées en extraits : élargir le parcours',_theme_table([['Cheikh Hamidou Kane — L’Aventure ambiguë','CNF p19','Foi, école, interrogation philosophique du personnage.'],['Ousmane Sembène — Les Bouts de bois de Dieu ; Le Dernier de l’empire','CNF p20','Action collective, ordre politique, composition narrative.'],['Alioum Fantouré — Le Cercle des tropiques','CNF p20 et PHARES mai','Expérience politique et pouvoir.'],['Ahmadou Kourouma — Les Soleils des indépendances','CNF p20','Désenchantement et transformation sociale.'],['Ken Bugul — Le Baobab fou','CNF p20','Déplacement, identité, voix narrative.'],['William Sassine — Le Jeune Homme de sable ; Sony Labou Tansi — La Vie et demie','CNF p20','Critique politique et recherche de formes narratives.'],['Peter Abrahams — Rouge est le sang des noirs ; André Brink — Une saison blanche et sèche ; Wolé Soyinka — Les Interprètes','CNF p20, œuvres en traduction française ou éditions françaises','Sociétés, violence institutionnelle, rapports de pouvoir.']])+_p('Ces titres relèvent des supports d’extraits proposés dans le référentiel ; cela n’en fait pas des lectures intégrales toutes obligatoires. La classe peut aussi étudier des œuvres récentes choisies par le professeur.')),
 ('Deux temps à distinguer : action et publication',table(['Œuvre','Date publiée','Temps ou contexte raconté'],[['Les Bouts de bois de Dieu','1960','Grève des cheminots 1947–1948, avant les indépendances.'],['L’Aventure ambiguë','1961','Formation du personnage dans un monde traversé par la rencontre entre traditions et école occidentale.'],['Les Soleils des indépendances','1968','Monde politique transformé après les indépendances.'],['Le Baobab fou','1983','Parcours de déplacement et travail de mémoire.']])+_p('Un roman peut revenir vers un passé colonial ou questionner des indépendances récentes sans que sa date de publication suffise à définir l’époque de l’action.'))
],[
 ('<strong>TSQ : désillusion.</strong>'+_q('La place portait désormais le nom d’un héros de la liberté. Abdou sourit en lisant la plaque, puis regarda l’école fermée depuis plusieurs mois. On avait changé les inscriptions ; il attendait encore que les bancs soient réparés.')+'<br>1. Identifie deux éléments matériels. 2. Analyse le contraste. 3. Quelle forme de désenchantement est évoquée ?',
  _p('La plaque et les bancs sont des éléments matériels. La plaque rappelle un changement symbolique, mais l’école fermée montre une difficulté quotidienne persistante. Le contraste entre promesse de progrès et attente concrète construit le désenchantement, sans condamner l’idée de liberté elle-même.')),
 ('<strong>Compare deux extraits.</strong> En choisissant Les Soleils des indépendances et L’Aventure ambiguë, formule une question commune et deux pistes spécifiques.',
  _p('Question possible : comment le roman rend-il visibles les tensions nées des changements historiques ? Kourouma permet d’interroger les transformations politiques et sociales ; Kane, l’expérience spirituelle, culturelle et intellectuelle du personnage. Appuyer cette comparaison sur les passages choisis par le professeur.')),
 ('<strong>Dissertation.</strong> Les romans des indépendances se limitent-ils à une critique du pouvoir ? Rédige une introduction et un plan.',
  _p('<strong>Introduction :</strong> plusieurs œuvres postérieures aux indépendances examinent le décalage entre projets politiques et réalités vécues. Toutefois, leur portée excède la dénonciation lorsqu’elles interrogent aussi la mémoire, les choix et les formes de vie. <strong>Problématique :</strong> comment la critique politique s’inscrit-elle dans une exploration plus large de l’expérience humaine ? <strong>I.</strong> La fiction donne à percevoir les contradictions de la société. <strong>II.</strong> L’attention à la voix narrative, à l’identité, à la mémoire et aux relations individuelles produit des enjeux proprement littéraires.'))
])

_add(F8,[
 ('Quatre modèles de méthodes',table(['Exercice','Démarche','Contrôle final'],[['Résumé','Repérer thèse, arguments essentiels, enchaînement ; reformuler en respectant longueur.','Nombre de mots, fidélité, neutralité.'],['Discussion/dissertation','Analyser sujet, problématique, arguments et exemples ; rédiger.','Chaque partie répond au sujet, conclusion explicite.'],['Commentaire suivi/composé','Repérer genre, situation de communication, lexique, syntaxe, figures et valeurs.','Observation précise → interprétation → effet.'],['Synthèse documentaire','Rassembler convergences et divergences, hiérarchiser, restituer sans avis personnel.','Sources identifiées, équilibre des informations.']])+_p('Une conclusion répond au sujet. Une ouverture n’est pas obligatoire : elle doit prolonger la réflexion sans introduire un développement inédit.')),
 ('Écrits sociaux et oral : CNF p18 et p25',_p('Le compte rendu restitue les faits ou échanges ; le procès-verbal consigne formellement déroulement et décisions ; le rapport associe constats, analyse et, s’il est demandé, recommandations. En-tête : auteur et destinataire, objet, lieu/date ; corps structuré ; signature et pièces jointes si nécessaires. La correspondance adapte son registre et sa formule au destinataire. Pour l’oral, sélectionner les faits, prendre des notes, répartir le temps, reformuler une question et citer les sources.')),
 ('Grille d’auto-évaluation',table(['Critère','Je vérifie'],[['Consigne','Genre, destinataire, longueur, sujet.'],['Contenu','Informations pertinentes, analyse et exemples.'],['Structure','Progression, paragraphes, transitions.'],['Langue','Accords, conjugaison, ponctuation, orthographe.'],['Présentation','Titres, clarté, sources, signature si demandée.']]))
],[
 ('<strong>Résumé suivi de discussion.</strong>'+_q('La lecture régulière donne à l’élève le temps de rencontrer des idées différentes. Elle ne sert pas uniquement à préparer les examens : elle enrichit le vocabulaire et apprend à comparer les points de vue. Cependant, lire vite sans comprendre ne suffit pas. Pour progresser, il faut s’arrêter sur les passages difficiles, noter les questions et vérifier son interprétation. L’échange avec d’autres lecteurs peut enfin permettre de corriger un malentendu. Une pratique attentive de la lecture développe donc l’autonomie.')+'<br>Résume en 35 à 45 mots. Discute ensuite : l’échange avec autrui est-il indispensable pour apprendre ?',
  _p('<strong>Résumé modèle (40 mots, mots séparés par des espaces) :</strong> Lire régulièrement enrichit la langue et apprend à confronter les idées au-delà des examens. Cette activité demande une compréhension attentive, des pauses et des vérifications. Le dialogue entre lecteurs peut corriger les erreurs et renforcer une capacité à penser seul.')+_p('<strong>Discussion :</strong> Les échanges rendent visibles des erreurs ou idées auxquelles on ne pense pas seul. Ils favorisent l’apprentissage lorsqu’ils apportent une explication ou une objection. Néanmoins, l’observation et l’exercice individuel restent nécessaires. Le dialogue enrichit l’autonomie s’il laisse à chacun la tâche de comprendre et de vérifier.')),
 ('<strong>Commentaire suivi et composé.</strong>'+_q('Le car s’éloigna dans un nuage de poussière. Mariama serra la poignée de sa valise ; le bruit du moteur s’effaça, puis le silence reprit sa place. Derrière elle, le portail demeurait ouvert ; devant elle, la route se prolongeait sans détour.')+'<br>Propose un plan suivi puis un plan composé et une introduction.',
  _p('Plan suivi : 1. Le départ du car, 2. Les gestes et perceptions de Mariama, 3. La mise en opposition de l’arrière et de l’avant. Plan composé : 1. Le passage d’un univers sonore au silence ; 2. L’espace comme expression de l’hésitation et du départ. Introduction : « Cet extrait narratif original décrit un moment de départ. Le récit présente des gestes, des sons et des lieux qui construisent une tension entre passé et avenir. Nous examinerons comment la perception du personnage donne sens à ce paysage. »')),
 ('<strong>Synthèse de deux documents originaux.</strong> A : « Une bibliothèque ouverte après les cours permet aux élèves de consulter des ressources sans acheter de livres. » B : « Les horaires tardifs sont utiles, mais certains élèves ne peuvent rentrer chez eux sans transport. » Rédige trois phrases de synthèse neutre.',
  _p('Les deux documents reconnaissent l’intérêt d’une bibliothèque accessible après les cours. Le premier souligne le gain d’accès aux ressources pour les élèves, tandis que le second rappelle les contraintes de déplacement. Une organisation des horaires doit donc tenir compte des conditions concrètes d’accès, sans que les documents imposent une solution unique.')),
 ('<strong>Compte rendu et procès-verbal.</strong> Cas fictif : la classe se réunit à Dakar le 12 mars. Quinze élèves sont présents ; ils décident d’organiser un échange de livres le 19 mars. Awa tient la liste. Rédige un bref compte rendu puis indique ce que le procès-verbal ajoute.',
  _p('<strong>Compte rendu :</strong> Objet : préparation de l’échange de livres. Dakar, 12 mars. La classe s’est réunie en présence de quinze élèves. Les participants ont retenu la date du 19 mars et confié à Awa la liste des ouvrages. Ce compte rendu est signé par le rédacteur fictif. <strong>Procès-verbal :</strong> ajouter notamment la liste des participants, la succession des points de l’ordre du jour, les décisions exactes, la modalité d’approbation et les signatures appropriées, sans inventer les votes qui n’ont pas été indiqués.')),
 ('<strong>Rapport et correspondance.</strong> Cas fictif : cinq élèves sur vingt rencontrent un problème d’accès au matériel. Rédige une recommandation motivée et une courte lettre au responsable pour demander un prêt collectif.',
  _p('<strong>Rapport :</strong> Objet : accès au matériel. Constat : cinq élèves sur vingt signalent une difficulté. Recommandation : prévoir un prêt collectif après vérification des besoins et établir une liste de suivi, afin de rendre possible le travail de tous. <strong>Lettre :</strong> Monsieur ou Madame le responsable, notre classe souhaite solliciter un dispositif de prêt de matériel. Cinq élèves sur vingt signalent une difficulté d’accès. Nous proposons un inventaire et un registre de suivi. Nous vous remercions d’étudier cette demande. Veuillez agréer nos salutations respectueuses. Ajouter date, identité fictive et signature.')),
 ('<strong>Oral et débat.</strong> Prépare un exposé de trois minutes sur « Le livre et le numérique sont-ils complémentaires ? », puis formule une objection et une réponse.',
  _p('Plan : 30 secondes pour définir le sujet, une minute sur la lecture imprimée (annotation et concentration), une minute sur le numérique (accessibilité et recherche), 30 secondes de conclusion nuancée. Objection : un outil numérique peut distraire. Réponse : il faut distinguer l’outil et les conditions d’usage ; organiser la lecture sans notifications et vérifier les informations. Citer les sources effectivement utilisées.'))
])

_add(F9,[
 ('Extraits et œuvre intégrale',_theme_table([['Hugo — Hernani ; Musset — Lorenzaccio','Extraits CNF p20','Drame romantique, conflit, pouvoir, tension entre registres.'],['Amadou Cissé Dia — Les Derniers Jours de Lat Dior','Extrait CNF p20','Mémoire historique, conflit de souveraineté, choix théâtraux.'],['Cheik Aliou Ndao — L’Exil d’Albouri','Extrait CNF p20 (titre d’éditeur)','Pouvoir, exil et conflit dramatique.'],['Bernard Dadié — Monsieur Thôgô-Gnini','Extrait CNF p20','Satire, opportunisme, travers de la société.'],['Aimé Césaire — La Tragédie du roi Christophe (1963)','Œuvre intégrale CNF p21','Indépendance, construction de l’État et exercice du pouvoir.']])),
 ('Lire La Tragédie du roi Christophe',_p('Aimé Césaire (1913–2008) met en scène les tensions du pouvoir après l’indépendance d’Haïti, sans écrire un document historique : il dramatise les conflits, donne voix à des personnages et construit des contrastes scéniques. Rechercher la manière dont Christophe justifie ses projets et la façon dont les autres personnages les discutent.')+table(['Personnage ou dispositif','Enjeu à vérifier au fil de la lecture'],[['Christophe','Projet de construction étatique, rapport au peuple et au pouvoir.'],['Pétion','Autre figure politique, contraste entre conceptions du pouvoir.'],['Hugonin','Registre comique et distance critique.'],['Madame Christophe','Regards sur le personnage et les choix de pouvoir.'],['Peuple et chœurs','Place des voix collectives et dramatique de la scène.']])+_p('Repères historiques : indépendance d’Haïti (1804) ; Christophe devient roi dans le Nord en 1811 et meurt en 1820 ; publication de la pièce en 1963. Il faut distinguer repères historiques et transformations dramaturgiques.')),
 ('Lexique et double énonciation',table(['Terme','Fonction'],[['Réplique','Parole d’un personnage dans le dialogue.'],['Tirade','Longue réplique.'],['Monologue','Parole développée d’un personnage seul ou se parlant à lui-même.'],['Aparté','Parole destinée à être entendue du public, non des autres personnages concernés.'],['Didascalie','Indication de jeu, décor, geste ou mouvement.']])+fig(_schema([('Personnage A','Adresse une réplique'),('Personnage B','Répond ou se tait'),('Public','Entend et interprète')]),'Schéma de la double énonciation : le dialogue informe aussi le spectateur.'))
],[
 ('<strong>TSQ : scène originale.</strong>'+_q('LE RESPONSABLE. — Nous devons terminer la salle avant la fête.\nL’OUVRIÈRE. — Et les bancs promis aux enfants ?\nLE RESPONSABLE, se levant. — Ils attendront.\n(L’ouvrière referme son carnet et ne répond plus.)')+'<br>1. Repère deux didascalies. 2. Identifie le conflit. 3. Propose deux interprétations du silence final.',
  _p('« se levant » et l’action de refermer le carnet sont des didascalies. Le responsable privilégie une échéance, tandis que l’ouvrière évoque un besoin des enfants. Le silence pourrait exprimer une protestation ou un sentiment d’impuissance ; le jeu scénique peut orienter l’interprétation.')),
 ('<strong>Œuvre intégrale : La Tragédie du roi Christophe.</strong> Prépare un compte rendu en distinguant situation historique, deux personnages, deux moments précis étudiés et enjeu dramatique.',
  _p('Situer l’action dans Haïti après l’indépendance. Contraster, par exemple, Christophe et Pétion, ou Christophe et les voix qui discutent ses choix. Relever deux scènes réellement lues et expliquer ce que le dialogue, le ton ou les didascalies révèlent du conflit entre construction d’un État et exercice du pouvoir. Les moments précis ne sont pas imposés : la correction vérifie la fidélité aux scènes et l’analyse.')),
 ('<strong>Dissertation.</strong> Le théâtre historique ne fait-il que raconter des événements ? Propose un plan.',
  _p('<strong>I.</strong> Il mobilise personnages, lieux et événements de l’histoire et permet d’interroger leur mémoire. <strong>II.</strong> Il transforme cette matière en action dramatique : choix des scènes, dialogue, registres, personnages et interprétation du public. <strong>Conclusion :</strong> le théâtre historique présente une lecture dramatique de l’histoire ; il ne remplace ni les archives ni l’enquête historique.')),
 ('<strong>Invention et jeu scénique.</strong> Écris une courte saynète originale de quatre répliques sur une décision contestée, avec deux didascalies.',
  _q('FATOU, montrant une liste. — Nous avions promis de partager le matériel.\nMALICK. — Il n’y a que trois cahiers pour quatre personnes.\nFATOU. — Alors choisissons un ordre de prêt.\nMALICK, après un silence. — D’accord, mais notons aussi qui en aura besoin demain.','Exemple original')+_p('Les didascalies donnent un geste et une pause ; le conflit évolue vers une proposition concrète.'))
],cites=[('https://catalogue.bnf.fr/ark:/12148/cb329456973','BnF, Césaire, première édition 1963'),('https://catalogue.bnf.fr/ark:/12148/cb394617550.public','BnF, distribution de la représentation 1966'),('https://www.neas.sn/catalogue/lexil-dalbouri','NEAS, L’Exil d’Albouri'),('https://catalogue.bnf.fr/ark:/12148/cb374515689','BnF, Monsieur Thôgô-Gnini')])

_add(F10,[
 ('Le corpus CNF : extraits précis et contextes',_theme_table([['René Depestre — Minerai noir','Extrait CNF p20','Mémoire et puissance des images.'],['Léopold Sédar Senghor — Lettres d’hivernage','Extrait CNF p20','Intimité, distance, rythme et adresse.'],['Malick Fall — Reliefs','Extrait CNF p20','Voix et construction des images.'],['Tchicaya U Tam’si — Arc musical','Extrait CNF p20','Forme et recherche poétique.'],['Cheik Aliou Ndao — Mogariennes','Extrait CNF p20','Voix et situations d’énonciation.'],['Paul Dakeyo — Soweto, soleils fusillés','Extrait CNF p20','Mémoire, parole publique et engagement.'],['Amadou Lamine Sall — Mante des aurores','Extrait CNF p20','Langage, images, rythme.']])+_p('Senghor, Aimé Césaire et Léon-Gontran Damas sont des figures historiques centrales de la Négritude. Les titres Pigments et Cahier d’un retour au pays natal servent de repères culturels, mais la liste précise d’extraits de Première est celle ci-dessus. Il ne faut pas attribuer automatiquement la Négritude à chacun des autres poètes cités, ni inventer des vers.')),
 ('Énonciation, versification et lecture comparée',table(['Indice','Question'],[['Je / nous / tu','Qui parle ? À qui ? La voix est-elle intime, collective ou adressée ?'],['Strophe et enjambement','Comment le sens déborde-t-il la ligne du vers ?'],['Rythme et répétition','Quelle insistance, quelle progression, quel écho ?'],['Images','Que rapprochent-elles ? Quelle atmosphère construisent-elles ?']])+_p('Pour comparer un poème et une peinture, partir des éléments observables : organisation de l’espace, couleurs, images, contraste, lumière et point de vue. Ne pas déduire une intention de l’auteur d’un seul élément. L’activité est textuelle et visuelle ; aucune chanson ou musique n’est ajoutée à cette fiche.'))
],[
 ('<strong>TSQ : poésie originale.</strong>'+_q('Nous garderons dans nos paumes la poussière des chemins,\nles paroles échangées sous le grand arbre,\net le bruit des pas qui reviennent.\nTu n’es pas loin lorsque ta voix demeure.')+'<br>1. Repère l’alternance des pronoms. 2. Identifie deux images de mémoire. 3. Pourquoi parler de rythme sans rimes régulières ?',
  _p('Le « nous » exprime une mémoire partagée ; le « tu » ouvre une adresse plus intime. Poussière, grand arbre, pas et voix matérialisent le souvenir. Les répétitions des déterminants, l’énumération et les pauses organisent un rythme, même en l’absence de rimes fixes. Le passage est original, non attribué à un poète du programme.')),
 ('<strong>Lecture comparée.</strong> Choisis un poème réellement lu de Senghor et un extrait réellement lu d’un autre poète CNF. Propose un tableau comparant voix, images, rythme, thème.',
  _p('La correction attend des indices cités avec référence au poème exact : préciser le locuteur et le destinataire, relever au moins deux images, observer la forme et les répétitions, formuler un thème. Une ressemblance ne suffit pas à identifier les deux auteurs au même courant ; expliquer les différences de démarche.')),
 ('<strong>Dissertation.</strong> La poésie est-elle nécessairement une parole collective ? Donne deux axes et une conclusion.',
  _p('<strong>I.</strong> La poésie peut exprimer une mémoire partagée, une revendication ou une histoire collective ; la parole adressée et le « nous » peuvent élargir le point de vue. <strong>II.</strong> Elle peut aussi explorer un sentiment individuel, une relation ou des recherches de langue sans prétendre représenter un groupe entier. <strong>Conclusion :</strong> la poésie peut relier l’intime et le collectif, mais les formes d’énonciation et les situations de lecture restent diverses.')),
 ('<strong>Invention et oral.</strong> Écris quatre lignes originales sur un lieu qui compte pour toi. Prépare une lecture à voix haute : pauses, accentuation, tempo. Puis explique un choix de rythme.',
  _q('Dans la cour, une porte bleue.\nÀ son seuil, des voix qui se souviennent.\nJe reviens, je m’arrête, je regarde.\nLe jour passe ; la cour demeure.','Exemple original')+_p('Les virgules du troisième vers ralentissent la lecture ; la reprise du « je » souligne l’expérience personnelle. Le contraste entre le jour qui passe et la cour qui demeure met en valeur la mémoire. L’élève peut préparer sa propre lecture orale, sans fichier audio.'))
],cites=[('https://catalogue.bnf.fr/ark:/12148/cb348844439','BnF, Mante des aurores')])

# Références bibliographiques complémentaires (pas d'extraits modernes reproduits).
F5['source']+=' '+_source('https://catalogue.bnf.fr/ark:/12148/cb12204657c.public','BnF, Bakary Diallo, Force-Bonté (1926)')+'.'
F6['source']+=' '+_source('https://catalogue.bnf.fr/ark:/12148/cb33162692t','BnF, Nini, mulâtresse du Sénégal')+'.'

# Première : retour aux scènes décisives des deux intégrales CNF p. 19.
# Références de l'édition de 1910 ; de courts fragments sont cités, analyses et exercices originaux.
F2["sections"].extend([
    ("Lire l’excipit du Père Goriot : du deuil au défi social",
     _p("<b>Situation.</b> Après l’enterrement de Goriot au Père-Lachaise, les voitures des familles Restaud et Nucingen sont présentes, mais vides ; le jeune Rastignac doit même emprunter de quoi donner un pourboire aux fossoyeurs. Resté seul, il observe la ville et le monde élégant auquel il aspire.")+
     _q("deux voitures armoriées, mais vides","Balzac, Le Père Goriot, Calmann-Lévy, 1910, feuille numérisée 350")+
     _p("Les armoiries signalent le rang ; l’absence des propriétaires dénonce indirectement le décalage entre prestige et affection. Le détail matériel de l'argent révèle les hiérarchies jusque dans le rituel funéraire.")+
     _q("À nous deux maintenant !","Balzac, même édition, feuille numérisée 351")+
     _p("L’apostrophe vise la société parisienne. Le passage construit un <b>tournant</b> : l’étudiant endeuillé se projette désormais dans le combat pour réussir. Le dernier acte, aller dîner chez Mme de Nucingen, rattache le défi symbolique aux réseaux de relations. Le lecteur peut questionner moralement cette décision sans la confondre avec l’opinion de l’auteur.")+
     fig(_schema([["Cimetière","Deuil et pauvreté"],["Paris aperçu","Ambition et hiérarchie"],["Dîner annoncé","Entrée dans le monde"]]),"Schéma narratif original : mouvement de l’excipit (sans carte géographique).")),
    ("Les comices agricoles : ironie et montage dans Madame Bovary",
     _p("<b>Situation.</b> Deuxième partie, chapitre VIII. À Yonville, les autorités célèbrent l’agriculture et distribuent des récompenses ; à proximité, Rodolphe entreprend de séduire Emma. L’alternance entre promesses amoureuses et annonces agricoles crée un contraste.")+
     _q("— Savais-je que je vous accompagnerais ?\n« Soixante et dix francs ! »","Flaubert, Madame Bovary, Louis Conard, 1910, II, VIII")+
     _p("Le <b>montage alterné</b> rapproche deux discours dont les personnages ne maîtrisent pas ensemble les effets : une déclaration intime se retrouve interrompue par un prix en argent. Le narrateur organise les voix de manière à rendre perceptible leur caractère convenu, sans avoir à énoncer un jugement frontal.")+
     _p("Dans la même scène, une ouvrière agricole, Catherine Leroux, reçoit une médaille de vingt-cinq francs pour cinquante-quatre ans de service. Le détail chiffré, le portrait de ses mains usées et le retour final aux rapports de domination éclairent une <b>critique sociale</b>. Ne pas confondre description, parole d'un personnage et interprétation du lecteur.")+
     table(["Procédé","Effet à expliquer"],[
         ["Alternance des discours","Le registre amoureux est mis en contraste avec la cérémonie matérielle."],
         ["Détail chiffré","La modestie de la récompense contraste avec la longue durée du travail."],
         ["Portrait physique","Les traces du travail rendent visible une condition sociale."]]))
])
F2["exercices"].extend([
    ("<strong>Commentaire guidé : Le Père Goriot.</strong> Dans le passage de l’excipit étudié ci-dessus, explique en quoi les voitures et le dîner final permettent de construire deux axes cohérents, puis rédige une phrase de transition.",
     _p("<strong>I. Une dénonciation indirecte de la pauvreté et de l’absence familiale.</strong> Les armoiries des voitures contrastent avec leur vacuité ; l’emprunt de Rastignac souligne sa situation matérielle. <strong>II. Un apprentissage social ambigu.</strong> Le défi de Rastignac à Paris et le dîner chez Mme de Nucingen montrent sa détermination à intégrer ce milieu. <strong>Transition possible :</strong> le deuil révèle le décalage entre prestige et solidarité ; cette désillusion n’empêche pas le personnage de vouloir entrer dans la société qui vient de l’éprouver.")),
    ("<strong>Commentaire guidé : Madame Bovary.</strong> Aux comices, la question de Rodolphe est suivie d’une annonce de soixante-dix francs. Puis une médaille de vingt-cinq francs récompense cinquante-quatre ans de travail. Distingue deux effets de l’argent dans le montage ; propose un paragraphe argumenté.",
     _p("Dans le dialogue amoureux, l’annonce d’argent surgit de la cérémonie et crée un effet comique ou ironique : la juxtaposition affaiblit la solennité de la déclaration. Dans le portrait de Catherine Leroux, le chiffre relie une valeur monétaire modeste à une durée de service considérable et ouvre sur une critique sociale. <strong>Paragraphe modèle :</strong> Flaubert donne à l’argent deux fonctions distinctes dans la scène des comices : il introduit un contraste dans la séduction et rend sensible la disproportion entre les honneurs publics et la réalité du travail. Le montage et le détail chiffré invitent donc à lire au-delà de la cérémonie officielle."))
])
F2["source"] += " Lectures des scènes : "+_source("https://fr.wikisource.org/wiki/Page:Balzac_Le_P%C3%A8re_Goriot_1910.djvu/350","Balzac, feuille 350")+", "+_source("https://fr.wikisource.org/wiki/Page:Balzac_Le_P%C3%A8re_Goriot_1910.djvu/351","feuille 351")+", "+_source("https://fr.wikisource.org/wiki/Madame_Bovary/Deuxi%C3%A8me_partie/08","Flaubert, II, VIII, pp. 183–214, éd. 1910")+". Les extraits sont très courts et les analyses originales ; les liens sont des références facultatives."

# Première, CNF p. 19 : dossiers autonomes des deux intégrales africaines au choix.
# Résumés et analyses originaux, sans reproduction d'extraits protégés.
F6["sections"].extend([
    ("Nini : une aspiration individuelle dans la société de Saint-Louis",
     _p("<b>Repères.</b> Abdoulaye Sadji situe le roman dans la société coloniale de Saint-Louis du Sénégal. Le texte paraît en 1954 dans Présence Africaine. Le titre historique emploie une catégorie raciale d’époque : elle doit être expliquée dans son contexte, non utilisée pour classer les personnes aujourd’hui.")+
     _p("<b>Situation romanesque.</b> Nini nourrit un projet de mariage avec un Européen qui lui en a fait la promesse. Son aspiration personnelle ne peut être séparée des hiérarchies et préjugés qui structurent la société représentée. Le récit permet ainsi de réfléchir au rapport entre la reconnaissance sociale, l’identité et les choix intimes. Il ne faut pas réduire Nini à une simple illustration d’une catégorie : c’est un personnage de fiction avec ses propres désirs et contradictions.")+
     table(["Élément du roman","Piste de lecture"],[
         ["Le cadre saint-louisien","Distinguer cadre historique et construction des lieux dans le récit."],
         ["La promesse de mariage","Étudier la tension entre aspiration personnelle, attentes et contraintes sociales."],
         ["Les interactions sociales","Observer les paroles, attitudes et jugements des personnages ; qui valorise ou déprécie qui ?"],
         ["Le personnage de Nini","Distinguer ses aspirations du regard que les autres portent sur elle et de la position du narrateur."]])+
     fig(_schema([["Saint-Louis colonial","Hiérarchies et préjugés"],["Nini","Projet de mariage"],["Tension","Intime et reconnaissance"]]).replace('font-size="16"','font-size="18"').replace('font-size="14"','font-size="16"'),"Schéma analytique original : rapports entre contexte social et projet intime, et non chronologie de l’intrigue.")+
     _p("<b>Lire l’intégrale.</b> Dans l’extrait donné par le professeur, relève un geste ou une parole, précise qui parle et à qui, puis explique le jugement qu’il révèle. Ne confonds pas un préjugé exprimé par un personnage avec une conviction de l’auteur. La fiche donne des repères ; elle ne remplace pas la lecture du roman.")),
    ("Une vie de boy : récit encadré, journal intime et critique coloniale",
     _p("<b>Repères.</b> Ferdinand Oyono publie Une vie de boy en 1956. Toundi, un jeune Camerounais, apprend auprès d’un missionnaire, le père Gilbert. Après la mort de ce dernier, il devient domestique au service du commandant. Sa position lui permet d’observer des rapports de domination dans la société coloniale, notamment la séparation entre le quartier africain et la Résidence.")+
     _p("<b>La construction du récit.</b> Le journal de Toundi est enchâssé dans un récit qui situe son témoignage : le jeune homme a trouvé refuge en Guinée espagnole, où il meurt. Le journal donne ensuite accès à une expérience racontée à la première personne. Le lecteur comprend donc progressivement des événements à travers ce que Toundi sait, observe ou interprète, sans que ce dernier puisse connaître les pensées de tous les autres personnages.")+
     table(["Procédé narratif","Effet à analyser"],[
         ["Récit d’encadrement","Place la lecture du journal sous un horizon tragique."],
         ["Narration à la première personne","Donne accès aux observations et à l'évolution du regard de Toundi."],
         ["Contraste entre lieux et statuts","Rend perceptibles les inégalités de la société représentée."],
         ["Décalage entre discours et actes","Invite à interroger les prétentions du pouvoir colonial ; l’ironie se démontre à partir du texte."]])+
     _p("<b>Point de méthode.</b> Ne confonds pas Ferdinand Oyono, auteur réel, Toundi, personnage et narrateur du journal, et le narrateur du récit d’encadrement. Une analyse littéraire explique comment le romancier organise différents points de vue ; elle ne transforme pas le texte de fiction en témoignage historique brut. Pour ton devoir, appuie chaque interprétation sur une scène effectivement lue."))
])
F6["exercices"].extend([
    ("<strong>Sujet type : paragraphe argumenté sur Nini.</strong> À partir des repères ci-dessus, explique comment le projet de mariage peut faire apparaître des tensions sociales. Donne une idée directrice, deux éléments d’analyse et une phrase de bilan.",
     _p("<strong>Idée directrice :</strong> le projet intime de Nini révèle que les relations personnelles sont liées au contexte social colonial. <strong>Premier élément :</strong> la promesse de mariage fait apparaître un désir de reconnaissance et un avenir espéré. <strong>Second élément :</strong> les hiérarchies et préjugés du milieu peuvent peser sur les relations entre personnages. <strong>Bilan possible :</strong> en représentant cette aspiration dans un cadre social inégalitaire, le roman invite le lecteur à réfléchir aux contraintes qui entourent les choix individuels. Dans un commentaire, compléter chaque idée avec un indice précis du passage proposé, sans inventer de citation.")),
    ("<strong>Sujet type : organisation narrative d’Une vie de boy.</strong> Explique la différence entre le récit d’encadrement et le journal. Puis propose deux axes pour étudier un passage dans lequel Toundi décrit ses observations.",
     _p("<strong>1.</strong> Le récit d’encadrement situe la découverte du témoignage et la fin tragique de Toundi ; le journal présente ensuite des observations racontées par Toundi lui-même. <strong>2. Plan possible :</strong> I. Un regard personnel sur le milieu colonial : observer les pronoms, les perceptions et le lexique. II. Une critique indirecte des rapports de pouvoir : rechercher les contrastes entre les principes affichés et les comportements, et expliquer une éventuelle ironie. <strong>Transition :</strong> les limites du point de vue du personnage peuvent précisément donner au lecteur l’occasion de percevoir des contradictions. Les axes sont à adapter aux indices du passage étudié.")),
    ("<strong>Dissertation originale.</strong> Le personnage d’un roman doit-il être exemplaire pour dénoncer une injustice ? Rédige une introduction, un plan développé et une conclusion, à partir des deux intégrales proposées au programme.",
     _p("<strong>Introduction modèle :</strong> Le roman permet d’explorer les rapports entre un individu et la société. Si un personnage courageux peut rendre une injustice visible, un personnage hésitant ou vulnérable peut-il jouer le même rôle ? Il convient d’étudier ces deux possibilités.")+
     _p("<strong>I. Un personnage qui observe ou résiste peut rendre l’injustice perceptible.</strong> Dans Une vie de boy, le regard de Toundi sur les hiérarchies coloniales permet d’interroger les contradictions de cet ordre. Il faut relier cette idée à la construction du journal et à une scène lue.")+
     _p("<strong>II. Un personnage complexe peut également dévoiler des contradictions sociales.</strong> Dans Nini, le projet intime de la protagoniste peut être lu à la lumière du contexte social colonial. Les aspirations et les tensions du personnage éclairent les normes de son milieu sans exiger d’en faire un modèle moral. La transition peut opposer dénonciation explicite et révélation indirecte.")+
     _p("<strong>Conclusion :</strong> le personnage n’a pas besoin d’être exemplaire pour dénoncer une injustice ; la construction narrative, les contradictions et le regard du lecteur comptent autant que les qualités morales du héros. Les exemples doivent s’appuyer sur les œuvres réellement étudiées."))
])
F6["source"] += " Repères sur les deux intégrales : "+_source("https://www.presenceafricaine.com/cataloguepae/catalogue.pdf#page=3","Présence Africaine, catalogue de l’éditeur")+", "+_source("https://mediatheque.ifs.sn/index.php?id=2982&lvl=notice_display","Institut français du Sénégal, notice de Nini")+", "+_source("https://ccfr.bnf.fr/portailccfr/ark:/16871/00111447148","BnF, publication de Nini en 1954")+", "+_source("https://catalogue.bnf.fr/ark:/12148/cb145196160","BnF, Une vie de boy")+", "+_source("https://search.worldcat.org/title/Une-vie-de-boy/oclc/1131305568","WorldCat, notice et présentation de l’édition Julliard")+". Les résumés, schémas et exercices sont originaux ; aucun passage protégé n’est reproduit."

# Première CNF pp. 19–20 : approfondissement de deux œuvres proposées en extraits.
# Aucun passage protégé n’est transcrit ; les analyses et sujets types sont originaux.
F7["sections"].extend([
    ("L’Aventure ambiguë : apprendre, choisir, se transformer",
     _p("<b>Repères de lecture.</b> Cheikh Hamidou Kane publie L’Aventure ambiguë en 1961. Le programme de Première en propose des extraits (CNF p. 19). Samba Diallo, jeune homme du pays des Diallobé, reçoit d’abord une formation coranique auprès de Thierno. Il fréquente ensuite l’école française et poursuit ses études en France. Le roman explore les conséquences intellectuelles et spirituelles de ce parcours, plutôt que de présenter deux cultures comme deux blocs immuables.")+
     _p("<b>Le choix de l’école.</b> La Grande Royale soutient l’entrée à l’école nouvelle : elle veut que la communauté acquière les savoirs et les moyens d’agir dans une situation de domination. Cette décision est néanmoins difficile, car la formation héritée conserve une valeur décisive. Le conflit n’est donc pas simplement entre passé et progrès : il concerne les conditions dans lesquelles une communauté peut apprendre sans renoncer à ce qui fait sens pour elle.")+
     table(["Voix ou situation","Enjeu littéraire"],[
         ["Thierno et la formation initiale","Observer le rôle de l’apprentissage spirituel, des gestes et des paroles du maître."],
         ["La Grande Royale","Étudier comment une décision collective est défendue malgré ses risques. Distinguer une parole de personnage de la position de l’auteur."],
         ["Samba Diallo et ses études","Suivre les doutes, les transformations du regard et les questions identitaires du personnage."],
         ["Le récit d’apprentissage","Comprendre que le déplacement géographique peut devenir l’occasion d’une interrogation philosophique et intérieure."]])+
     fig(_schema([["Formation héritée","Savoirs et valeurs"],["École nouvelle","Apprendre et agir"],["Samba Diallo","Identité et questionnement"]]).replace('font-size="16"','font-size="18"').replace('font-size="14"','font-size="16"'),"Schéma analytique original : apprentissages et questionnement du personnage ; ne signifie pas que les deux formations sont incompatibles.")+
     _p("<b>Méthode pour commenter.</b> Repère les interlocuteurs, leurs arguments, leurs interrogations et les mots qui expriment le doute ou la conviction. Analyse la progression des prises de parole ; ne déduis pas une opposition absolue entre une religion entière et une culture entière à partir du discours d’un seul personnage. Dans un devoir sur un extrait, appuie les interprétations sur des indices précis du passage fourni.")),
    ("Les Soleils des indépendances : mutation politique, satire et langue",
     _p("<b>Repères de lecture.</b> Le premier roman d’Ahmadou Kourouma paraît aux Presses de l’Université de Montréal en 1968, puis au Seuil en 1970. Il figure parmi les extraits proposés en Première (CNF p. 20), et parmi les possibilités de lecture intégrale au niveau Terminale (CNF p. 27). Ce dossier présente des repères de Première, pas une obligation de lecture intégrale.")+
     _p("<b>Fama et l’ordre nouveau.</b> Fama, héritier d’une famille princière malinké, doit faire face à un monde transformé par les indépendances et le parti unique. Son rang ancien ne lui assure plus la reconnaissance sociale espérée. Le récit met en relation les bouleversements collectifs et l’expérience d’un individu. Il faut cependant distinguer la nostalgie de Fama du jugement que le récit invite le lecteur à construire ; la critique des nouvelles institutions n’équivaut pas nécessairement à l’idéalisation de tout ordre ancien.")+
     _p("<b>Le travail de la langue.</b> Kourouma transforme l’usage romanesque du français au contact du malinké et de formes de parole orale. Au lieu de prendre toute tournure inhabituelle pour une faute, on peut chercher quel effet elle produit : proximité avec le regard d’un personnage, rythme, image, humour ou résistance à des habitudes de lecture. Il ne faut toutefois attribuer un procédé précis à un passage que lorsque celui-ci a été réellement observé.")+
     table(["Angle","Ce que le commentaire doit montrer"],[
         ["Le statut de Fama","Comparer le rang revendiqué et la situation effective du personnage."],
         ["L’ironie et la satire","Expliquer le décalage entre représentations glorieuses, pouvoir et expérience vécue ; vérifier le ton par les mots du passage."],
         ["Le titre et les images","Interroger l’idée d’une nouvelle époque, ses attentes et ses désillusions, sans présupposer une seule interprétation."],
         ["La voix narrative","Observer comment la langue, les répétitions ou la construction des phrases participent à la représentation du monde social."]])+
     _p("<b>Comparaison utile.</b> Kane explore surtout le questionnement lié à la formation de Samba Diallo ; Kourouma associe le destin de Fama aux bouleversements politiques, sociaux et langagiers. Dans les deux cas, l’histoire devient matière romanesque par le choix d’un personnage, d’une voix et d’une structure ; le roman ne remplace pas un cours d’histoire."))
])
F7["exercices"].extend([
    ("<strong>Sujet type : commenter le débat scolaire dans L’Aventure ambiguë.</strong> À partir des repères de lecture, explique pourquoi la décision de fréquenter l’école nouvelle peut être présentée comme une question collective. Propose deux axes et un court paragraphe argumenté.",
     _p("<strong>I. Une décision inscrite dans une situation historique.</strong> Le choix défendu par la Grande Royale vise à acquérir des moyens d’agir dans un monde marqué par la domination coloniale. Étudier les arguments et le rôle de la parole collective. <strong>II. Un apprentissage qui met en jeu l’identité.</strong> Les valeurs de la formation initiale restent importantes pour Samba Diallo. Le nouveau parcours soulève un questionnement spirituel et intellectuel.")+
     _p("<strong>Paragraphe modèle :</strong> Le débat sur l’école dépasse la simple orientation professionnelle d’un enfant. En faisant de l’instruction nouvelle une décision pour la communauté, le récit confronte une stratégie d’adaptation aux valeurs de transmission. À travers le parcours de Samba Diallo, cette tension devient également intime. Dans un commentaire, compléter chacun de ces arguments par des indices du passage étudié, sans inventer de citation.")),
    ("<strong>Sujet type : analyser le personnage de Fama.</strong> Distingue deux façons de lire son déclassement dans Les Soleils des indépendances : comme une critique des transformations politiques et comme un enjeu de construction du personnage. Explique ensuite pourquoi son point de vue ne se confond pas avec celui du romancier.",
     _p("<strong>Lecture historique et sociale :</strong> le rang de Fama ne lui garantit plus le pouvoir ou la reconnaissance dans les institutions issues des indépendances. Cette discordance donne à voir des transformations collectives.")+
     _p("<strong>Lecture littéraire :</strong> le récit construit un personnage dont les attentes et la situation peuvent entrer en contradiction. Le lecteur peut éprouver de la compassion et percevoir une distance ironique, selon les indices du passage. <strong>Point de méthode :</strong> la nostalgie de Fama appartient au personnage ; le narrateur sélectionne et organise ses paroles et ses actes. Il faut expliquer les procédés de la narration avant d’attribuer un jugement à l’auteur.")),
    ("<strong>Dissertation originale.</strong> Un romancier peut-il rendre compte d’une mutation historique à travers le parcours d’un seul personnage ? Rédige une introduction, un plan développé avec des exemples de lecture, puis une conclusion.",
     _p("<strong>Introduction modèle :</strong> Le roman place souvent un destin individuel au cœur d’une époque de changement. Ce choix permet de donner un visage aux transformations sociales, mais l’expérience d’une personne peut-elle rendre compte d’une histoire collective ? Il faut étudier le pouvoir de cette représentation, puis ses limites et sa dimension proprement littéraire.")+
     _p("<strong>I. Le parcours du personnage rend perceptibles les changements d’une époque.</strong> Samba Diallo permet au lecteur de comprendre les tensions liées à la formation et aux décisions scolaires ; à travers Fama, Kourouma interroge la transformation des statuts sociaux et des institutions après les indépendances. Développer chaque exemple à partir d’une scène réellement lue.")+
     _p("<strong>II. Le personnage ne résume pas à lui seul une société et sa représentation dépend des choix du récit.</strong> La multiplicité des voix, les limites du point de vue et la manière de travailler la langue ouvrent d’autres lectures. Une fiction peut suggérer une expérience historique, mais elle ne constitue pas une preuve documentaire suffisante sur tout un pays ou toute une époque.")+
     _p("<strong>Conclusion :</strong> le parcours individuel donne une forme concrète à la mutation historique, sans pouvoir l’épuiser. Le romancier fait de l’histoire une expérience littéraire par la narration, la composition et la langue."))
])
F7["source"] += " Repères supplémentaires : "+_source("https://bu.uam.sn/opac_css/index.php?id=1036&lvl=notice_display","Bibliothèque centrale de l’Université Amadou Mahtar Mbow, L’Aventure ambiguë")+", "+_source("https://www.bnfa.fr/livre?biblionumber=38406","BNFA, notice Kane et parcours de Samba Diallo")+", "+_source("https://bokundoli.org/doc/cheikh-hamidou-kane-laventure-ambigue-1961/","Bokundoli, contexte narratif de L’Aventure ambiguë")+", "+_source("https://catalogue.bnf.fr/rechercher.do?index=TIT3&numNotice=11992682","BnF, éditions Kourouma de 1968 et 1970")+", "+_source("https://pret.bnf.fr/resources/6425a0d6d10d1e00018cd1af","BnF, présentation des Soleils des indépendances")+", "+_source("https://asjp.cerist.dz/en/article/86554","Étude sur l’appropriation du français dans le roman")+". Les résumés, analyses et sujets types sont originaux ; aucun passage protégé n’est reproduit."

# Première CNF pp. 20–21 : étude du drame romantique et de l’œuvre intégrale.
# Le schéma de scène est une proposition pédagogique originale ; aucun extrait de Césaire repris.
_STAGE_HERNANI = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 300" role="img" aria-label="Plan de scène possible pour Hernani, acte I scène II : le public sait que Don Carlos est caché dans une armoire ; Doña Sol et Hernani ne le savent pas." font-family="system-ui,sans-serif">'
    '<rect width="320" height="300" rx="14" fill="#eff3fc"/>'
    '<rect x="14" y="12" width="292" height="190" rx="10" fill="#fff" stroke="#54649c" stroke-width="2"/>'
    '<text x="160" y="36" text-anchor="middle" font-size="18" font-weight="700" fill="#24336a">Espace scénique</text>'
    '<rect x="24" y="57" width="102" height="79" rx="7" stroke="#6b4c91" stroke-width="2" fill="#e9ddff"/>'
    '<text x="75" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#523480">Armoire</text>'
    '<text x="75" y="101" text-anchor="middle" font-size="15" fill="#523480">Don Carlos</text>'
    '<text x="75" y="121" text-anchor="middle" font-size="15" fill="#523480">caché</text>'
    '<circle cx="181" cy="99" r="13" fill="#087e6b"/><circle cx="245" cy="99" r="13" fill="#1b5fc4"/>'
    '<path d="M197 99H229" stroke="#374151" stroke-width="2.5"/><path d="M201 94L194 99L201 104M225 94L232 99L225 104" fill="none" stroke="#374151" stroke-width="2"/>'
    '<text x="181" y="133" text-anchor="middle" font-size="15" font-weight="700" fill="#087e6b">Doña Sol</text>'
    '<text x="245" y="151" text-anchor="middle" font-size="15" font-weight="700" fill="#1b5fc4">Hernani</text>'
    '<path d="M270 63H298V128H270" stroke="#93601e" stroke-width="3" fill="none"/>'
    '<text x="285" y="177" text-anchor="middle" font-size="15" fill="#7d4c11">Porte</text>'
    '<path d="M14 202H306" stroke="#54649c" stroke-width="4"/>'
    '<path d="M160 238V213" stroke="#6b4c91" stroke-width="2.5" stroke-dasharray="4 3"/><path d="M154 219L160 212L166 219" fill="none" stroke="#6b4c91" stroke-width="2.5"/>'
    '<rect x="25" y="240" width="270" height="48" rx="10" fill="#6b4c91"/>'
    '<text x="160" y="260" text-anchor="middle" font-size="18" font-weight="700" fill="#fff">Public</text>'
    '<text x="160" y="280" text-anchor="middle" font-size="15" fill="#fff">Connaît le secret de l’armoire</text>'
    '</svg>'
)
F9["sections"].extend([
    ("Hernani et Lorenzaccio : le drame romantique en action",
     _p("<b>Hernani</b> (Victor Hugo, 1830) s’ouvre à Saragosse en 1519. Dans la première scène, des coups successifs à une porte interrompent les gestes de Doña Josefa ; elle laisse entrer Don Carlos, qui se dissimule ensuite dans une armoire. Dans la scène suivante, Doña Sol reçoit Hernani. Les spectateurs connaissent déjà la présence du personnage caché : le dialogue amoureux est traversé par une menace dont les deux amants ne mesurent pas encore la portée.")+
     fig(_STAGE_HERNANI,"Plan de scène possible (schéma original, non à l’échelle). Les positions de jeu sont illustratives, pas la reproduction d’une mise en scène ; le public a vu Don Carlos se cacher à l’acte I, scène I.")+
     _p("<b>Le drame romantique</b> mêle des tonalités différentes : l’entrée clandestine et la cachette peuvent prêter à sourire, mais mettent aussi en place des tensions autour de l’amour, de l’autorité et de l’honneur. Le jeu des portes, les attentes et les silences construisent le suspense dès la scène d’exposition. Pour expliquer une scène de théâtre, ne sépare pas les paroles de ce que le public voit et entend.")+
     _p("<b>Lorenzaccio</b> (Alfred de Musset, 1834) multiplie les lieux et les scènes de la Florence du XVIe siècle. Dans le dialogue entre Lorenzo et Philippe Strozzi (acte III, scène III), le héros revient sur ses désillusions et sur ses choix politiques. L’énergie du drame naît du contraste entre l’idéal revendiqué et les contradictions du personnage. Le spectateur n’a pas à prendre toutes ses déclarations pour des vérités ; le dialogue et les autres personnages contribuent à les mettre à distance.")+
     table(["Procédé dramaturgique","Question à poser"],[
         ["Espace scénique","Quelles entrées, sorties ou cachettes rendent le conflit visible ?"],
         ["Double énonciation","Que sait le public que certains personnages ignorent ?"],
         ["Tirade","Quel projet ou conflit intérieur la longue prise de parole met-elle en scène ?"],
         ["Variation de registre","Comment une parole comique, pathétique ou tragique transforme-t-elle la tension ?"]])+
     _p("<b>À retenir pour le commentaire.</b> Après avoir identifié la situation, formule une problématique portant sur le fonctionnement de la scène, et non sur sa seule intrigue. Exemple : comment l’espace et l’information inégale des personnages créent-ils l’attente du spectateur ?")),
    ("La Tragédie du roi Christophe : la liberté à l’épreuve du pouvoir",
     _p("<b>Contexte historique.</b> Haïti proclame son indépendance en 1804. Dans le Nord de l’île, Henri Christophe devient roi en 1811. La Citadelle Laferrière édifiée entre 1805 et 1820 est aujourd’hui un site du patrimoine mondial. Ce repère historique aide à saisir les enjeux de la pièce, mais n’autorise pas à considérer la fiction comme la transcription des événements.")+
     _p("<b>Le personnage et son projet.</b> Dans la pièce d’Aimé Césaire, publiée en 1963 puis remaniée, Christophe veut construire un État qui affirme la dignité et l’autonomie d’une population sortie de l’esclavage. La citadelle condense ce projet collectif. Pourtant, l’exigence de travail et l’autorité exercée sur le peuple révèlent une contradiction entre l’idéal de liberté et les moyens employés. La démesure du personnage ne fait pas disparaître les enjeux politiques et historiques de son projet.")+
     table(["Moment ou motif à retrouver dans l’œuvre","Piste de lecture autonome"],[
         ["Le choix du pouvoir et la fondation du royaume","Analyser les arguments de Christophe et ceux qui lui sont opposés : comment le personnage légitime-t-il son action ?"],
         ["La construction de la citadelle","Étudier la valeur symbolique du monument et la tension entre ambition commune et contraintes imposées."],
         ["Les réactions de Madame Christophe, des proches et du peuple","Distinguer les voix qui soutiennent, questionnent ou critiquent le roi ; ne pas attribuer une opinion unique à tous."],
         ["L’isolement et la chute du souverain","Observer comment le contraste entre son projet initial et son destin produit un effet tragique."]])+
     _p("<b>Une représentation au Sénégal.</b> La pièce de Césaire, montée par Jean-Marie Serreau, et Les Derniers Jours de Lat Dior d’Amadou Cissé Dia figurent parmi les œuvres présentées au premier Festival mondial des arts nègres de Dakar en 1966. Ce rapprochement aide à réfléchir à la place du théâtre dans les indépendances : des dramaturges mettent en discussion la mémoire et l’avenir à travers des formes scéniques diverses, sans produire une simple leçon d’histoire.")+
     _p("<b>Travail personnel.</b> En lisant l’intégrale, tiens un tableau avec quatre colonnes : acte et scène, acteurs du conflit, réplique ou didascalie réellement relevée, interprétation. Il permet de construire une dissertation sur l’œuvre avec des preuves. Ce dossier résume des enjeux ; il ne remplace ni la lecture du texte ni l’analyse de ses différentes voix."))
])
F9["exercices"].extend([
    ("<strong>Sujet type : scène d’exposition et information du public.</strong> Dans Hernani, acte I, scène I (édition Hetzel, 1889), la didascalie « On frappe un second coup. » précède l’intervention de Doña Josefa : « Serait-ce déjà lui. » Don Carlos entre ensuite, puis se cache dans une armoire ; lors de la scène II, les amants se parlent sans connaître sa présence. 1. Quel rôle jouent les coups à la porte ? 2. Explique la différence d’information entre le public et Doña Sol. 3. Propose deux axes de commentaire.",
     _p("<strong>1.</strong> Les coups rythment l’action et suspendent l’ouverture de la porte. La réaction de Josefa montre qu’elle attend quelqu’un sans identifier le visiteur. Le bruit est donc à la fois un élément du spectacle et un moteur du suspense.")+
     _p("<strong>2.</strong> Les spectateurs assistent à l’entrée et à la dissimulation de Don Carlos ; Doña Sol ignore alors qu’il peut entendre l'entretien. Cette différence donne aux propos amoureux une portée supplémentaire : une scène intime devient aussi une scène de tension.")+
     _p("<strong>3. Plan possible :</strong> I. L’exposition dynamique par le décor, les bruits et les gestes. II. Le secret scénique et la double énonciation, qui installent l’attente. Dans le devoir, expliquer comment chaque procédé agit sur la perception du public.")),
    ("<strong>Sujet type : commentaire guidé de l’œuvre intégrale.</strong> À partir de l’exemple de la citadelle dans La Tragédie du roi Christophe, distingue le symbole historique et son rôle dans le conflit dramatique. Puis propose un paragraphe expliquant pourquoi le personnage de Christophe ne doit pas être réduit à une figure de tyran.",
     _p("<strong>Symbole historique :</strong> la citadelle témoigne de la volonté de défendre l’indépendance d’Haïti. <strong>Enjeu dramatique :</strong> dans la pièce, le projet du monument révèle aussi les tensions entre ambition nationale, autorité du souverain et contraintes subies par la population.")+
     _p("<strong>Paragraphe modèle :</strong> Christophe est un personnage complexe parce que son projet de dignité collective ne peut être séparé du souvenir de l’esclavage et de la conquête de l’indépendance. Pourtant, les méthodes autoritaires qu’il choisit menacent cet idéal. Le dramaturge fait de cette contradiction un conflit de théâtre en construisant des prises de parole opposées et la progression tragique de l’action. Pour un devoir, appuyer chaque idée sur une scène consultée dans l’œuvre : ne pas inventer de réplique.")),
    ("<strong>Dissertation originale.</strong> Le théâtre doit-il mettre en scène un héros admirable pour faire réfléchir le public ? Rédige une introduction, un plan développé avec des exemples précis et une conclusion.",
     _p("<strong>Introduction modèle :</strong> Le théâtre donne à voir des personnages qui poursuivent des projets parfois généreux, parfois discutables. Si l’admiration peut favoriser l’identification du spectateur, les contradictions et les échecs d’un héros peuvent aussi l’inviter à penser. Il faut donc étudier le rôle de l’identification, puis celui de la distance critique.")+
     _p("<strong>I. Un héros animé par un idéal peut donner une force à l’action.</strong> Dans le théâtre historique, la lutte pour la souveraineté, par exemple chez Cissé Dia ou Ndao, pose la question de la mémoire et de la responsabilité individuelle. Dans Césaire, le projet de dignité et de construction d’un État donne une portée collective à l’ambition de Christophe. Relier chaque exemple à une scène effectivement étudiée.")+
     _p("<strong>II. Un héros contradictoire peut rendre le public plus attentif aux enjeux moraux et politiques.</strong> Le projet de Christophe est confronté aux effets de ses décisions ; chez Musset, les désillusions de Lorenzo rendent son parcours complexe. Le dialogue, les silences et les contrastes de jeu donnent au spectateur des éléments pour juger sans adhérer automatiquement au personnage.")+
     _p("<strong>Conclusion :</strong> le théâtre peut faire réfléchir en suscitant l’admiration, mais aussi en organisant un regard critique. L’efficacité dramatique vient de la mise en scène des conflits, pas seulement des qualités morales du héros."))
])
F9["source"] += " Repères supplémentaires : "+_source("https://www.scribd.com/document/957910382/PHARES-Franc-ais-1e-re-LS-Interacade-mie","PHARES interacadémiques français Première L/S 2025–2026 (copie publique, théâtre)")+", "+_source("https://fr.wikisource.org/wiki/Hernani_%28Hetzel%2C_1889%29/Acte_I","Hugo, Hernani, édition Hetzel 1889, acte I, scènes I et II")+", "+_source("https://www.comedie-francaise.fr/2012-2013/hernani","Comédie-Française, Hernani")+", "+_source("https://www.comedie-francaise.fr/www/comedie/media/document/dossier-lorenzaccio.pdf","Comédie-Française, dossier Lorenzaccio")+", "+_source("https://www.presenceafricaine.com/theatre-afrique-caraibes/493-la-tragedie-du-roi-christophe-9782708701304.html","Présence Africaine, notice de l’œuvre de Césaire")+", "+_source("https://mediatheque.ifs.sn/index.php?id=6955&lvl=notice_display","Institut français du Sénégal, notice de La Tragédie du roi Christophe")+", "+_source("https://whc.unesco.org/fr/list/180","UNESCO, Citadelle Laferrière et patrimoine d’Haïti")+", "+_source("https://www.cambridge.org/core/books/abs/first-world-festival-of-negro-arts-dakar-1966/staging-culture-senghor-malraux-and-the-theatre-programme-at-the-first-world-festival-of-negro-arts/3F5FD6C510797EC8F5E2095F3EC76D2E","Brian Quinn, programme théâtral du Festival de Dakar 1966")+". Les analyses, schémas et sujets types sont originaux ; seules quelques expressions de Hugo (édition 1889, domaine public) sont citées. Aucun extrait de Césaire ou d’une autre œuvre protégée n’est reproduit."
