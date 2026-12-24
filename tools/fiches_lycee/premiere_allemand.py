# -*- coding: utf-8 -*-
"""Allemand Première : deux parcours DISTINCTS.
GC = grands commençants (PHARES Pikine-Guédiawaye 2024–25, Ihr und Wir plus 2).
REG = Première régulière, niveau attesté par PHARES Thiès 2017–18, Ihr und Wir plus 3.
Le document Thiès intitule sa section « Première (1ère) », sans mention GC;
ce parcours avancé est proposé aux élèves déjà réguliers, sans prétention de
couvrir l'actuel programme national des réguliers. Aucun thème importé du
programme ivoirien, camerounais, français ou de la Terminale.
"""
from html import escape
from .modele import fig, dt, hl

BASE = ('Fiches et exercices originaux, non officiels. Ordre et regroupements proposés pour la révision, '
        'non reproduits d’un manuel ni d’une annale. Pour L1, L2 et S2 ayant choisi l’allemand, '
        'en respectant le parcours réellement suivi en classe. Ne pas traiter les deux parcours comme un même programme.')
SRC_GC = ('Parcours grands commençants : Inspection d’académie de Pikine-Guédiawaye, Ministère de l’Éducation nationale du Sénégal, '
          '<a href="https://fr.scribd.com/document/849148659/2-Ph-Allemand-Premiere-2025-Iapg">PHARES 2024–2025, Première GC / Ihr und Wir plus 2</a> '
          '(copie web publique, 7 pages). Progression académique, pas PDF national intégral confirmé. ' + BASE)
SRC_REG = ('Parcours régulier : Inspection d’académie de Thiès, Ministère de l’Éducation nationale du Sénégal, '
           '<a href="https://www.cemdjibrildiaw.com/wp-content/uploads/2025/03/phares-allemand-2017-2018.pdf#page=42">PHARES allemand 2017–2018, section Première, p.42–51</a> '
           '(PDF public sur le site d’un CEM de Thiès ; niveaux et contenus attestés, manuel Ihr und Wir plus 3). '
           'Programme national complet et éventuelles révisions plus récentes non retrouvés pour ce parcours ; cette source académique ancienne est à confronter à la progression du professeur. ' + BASE)
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#f4d89f}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")
# PHARES Pikine-Guédiawaye 2024–25 : six regroupements uniquement GC.
GC = [
dict(id="familie-gesundheit", title="Familie, Körper und Gesundheit", ico="👋",
focus="Présentation, parties du corps, nominatif/accusatif/datif, pronoms",
ret=["Se présenter, décrire sa famille et comprendre une question simple sur l’état de santé.","Reconnaître le sujet au nominatif, certains objets à l’accusatif et les compléments au datif.","Utiliser les possessifs et pronoms personnels ou réfléchis dans des situations familières."],
voc=["die Familie — la famille","der Kopf — la tête","der Arm — le bras","das Bein — la jambe","der Bruder — le frère","das Befinden — l'état, le bien-être"],
context="Révisions d’octobre et novembre du PHARES Première GC. Le vocabulaire de santé est scolaire ; il permet de demander comment quelqu’un se sent, pas de diagnostiquer ni donner un traitement.",
rule="<p><b>Cas :</b> <i>Der Bruder</i> (sujet) <i>besucht den Freund</i> (objet accusatif). <i>Er hilft dem Freund</i> (datif imposé par helfen). Possessifs : <i>mein Bruder, meine Schwester, meinem Bruder</i>.</p><p><b>Réfléchis :</b> <i>Ich wasche mich.</i> (accusatif) / <i>Ich wasche mir die Hände.</i> (datif réfléchi avec le groupe accusatif die Hände). <i>Wie geht es dir? Mir geht es gut. Mein Kopf tut weh.</i> Pour expliquer : <i>Ich bleibe heute zu Hause, weil ich müde bin.</i></p>",
text="Hallo! Ich heiße Aminata und wohne mit meiner Familie in Thiès. Mein Bruder lernt auch Deutsch. Heute fragt er mich: „Wie geht es dir?“ Ich antworte: „Mir geht es gut.“ Am Morgen wasche ich mir die Hände und frühstücke mit meiner Schwester. Danach schreiben wir gemeinsam neue deutsche Wörter auf. Mein Bruder hilft mir bei den Artikeln.",
graph=[("Nominativ","Wer handelt?"),("Akkusativ","Wen besucht er?"),("Dativ","Wem hilft er?")],
method="Commence par le verbe, identifie le sujet et le complément. Apprends les prépositions et verbes avec leur cas ; n’identifie pas un cas seulement par la place du mot.",
ex=[("Wo wohnt Aminata im Text?","In Thiès."),("Ergänze: ___ Bruder (mein) hilft ___ Freund (der, Dativ).","Mein; dem."),("Ergänze: Ich wasche ___ (reflexiv) die Hände.","mir."),("Ordne: weil / müde / ich / bin.","weil ich müde bin."),("Stelle dich kurz vor und frage nach dem Befinden einer anderen Person.","Beispiel: Hallo, ich heiße Awa. Ich lerne Deutsch in der Schule. Wie geht es dir? Mir geht es gut.")]),
dict(id="stadt-land", title="Stadt, Land und Wetter", ico="🌦️",
focus="Comparer ville/campagne, modalité, météo et prépositions",
ret=["Décrire les lieux, les services, les saisons et le temps qu’il fait dans une région.","Exprimer possibilité, nécessité ou préférence à l’aide de verbes modaux.","Distinguer une position (Wo?) et une destination (Wohin?) avec les prépositions mixtes."],
voc=["die Stadt — la ville","das Land — la campagne / le pays","das Wetter — le temps météorologique","die Jahreszeit — la saison","die Haltestelle — l’arrêt","die Bibliothek — la bibliothèque"],
context="PHARES GC : ville/campagne en novembre et avril, comparaison de climats et saisons en mars. Le temps météorologique du texte est imaginaire et ne représente pas une mesure climatique réelle.",
rule="<p><i>Ich kann die Bibliothek besuchen. Wir müssen auf den Bus warten.</i> Avec un modal, verbe modal conjugué en 2e position et infinitif en fin de principale.</p><p><i>Wo?</i> (position) : <i>Ich lerne in der Bibliothek</i> (datif). <i>Wohin?</i> (destination) : <i>Ich gehe in die Bibliothek</i> (accusatif). <i>Mit dem Bus</i> (mit + datif), <i>durch den Park</i> (durch + accusatif).</p>",
text="Nora lebt in einer kleinen Stadt. Sie kann zu Fuß zur Bibliothek gehen. Ihr Freund Malik wohnt auf dem Land und fährt mit dem Bus zur Schule. An einem regnerischen Tag bleiben beide nach dem Unterricht in einem Gebäude. Später gehen sie in den Park. Sie vergleichen die Wege zur Schule und sprechen über ihre Lieblingsjahreszeiten. Beide finden an ihrem Wohnort Vorteile.",
graph=[("Wo?","In der Bibliothek"),("Wohin?","In die Bibliothek"),("Womit?","Mit dem Bus")],
method="Pour décrire un lieu : indique ce qu’on y trouve, une particularité et une comparaison. Pour un trajet, distingue lieu, destination et moyen de déplacement.",
ex=[("Wie kommt Malik zur Schule?","Mit dem Bus."),("Ergänze: Ich gehe in ___ Bibliothek (die). Ich bin in ___ Bibliothek.","die; der."),("Ergänze: Wir ___ (müssen) auf den Bus warten.","müssen."),("Ordne: kann / die Bibliothek / ich / besuchen.","Ich kann die Bibliothek besuchen."),("Vergleiche Stadt und Land in drei Sätzen.","Beispiel: In der Stadt gibt es eine Bibliothek in der Nähe. Auf dem Land ist der Weg für manche Schüler länger. Beide Orte haben Vorteile.")]),
dict(id="reise", title="Einladung, Reisewünsche und Reisevorbereitung", ico="🧳",
focus="Invitation, passé composé, adjectif épithète, comparatif et superlatif",
ret=["Comprendre une invitation et présenter les préparatifs d’un déplacement.","Former le Perfekt avec haben ou sein selon les verbes étudiés.","Décliner des adjectifs simples et comparer différentes options de voyage."],
voc=["die Einladung — l’invitation","die Reise — le voyage","der Koffer — la valise","die Fahrkarte — le billet","die Unterkunft — l’hébergement","der Wunsch — le souhait"],
context="Unité 1 du parcours GC (novembre–décembre) : invitation, préparatifs, préférences et souhaits. Les horaires et prix sont fictifs ; la fiche n’est pas un guide pour organiser un déplacement réel.",
rule="<p>Perfekt : <i>Ich habe eine Einladung bekommen; ich habe den Koffer gepackt; ich bin zum Bahnhof gefahren.</i> Le participe II est en fin de principale. Les verbes de déplacement sans objet qui expriment un changement de lieu prennent souvent sein.</p><p>Adjectif après article défini : <i>der kleine Koffer, die kleine Tasche, das kleine Heft, die kleinen Hefte</i> ; accusatif masculin : <i>den kleinen Koffer</i>. Comparatif : <i>kleiner als</i>, <i>so klein wie</i> ; superlatif employé seul : <i>am kleinsten</i> ; devant nom (épithète) : <i>der kleinste Koffer</i>.</p>",
text="Fatou hat von ihrer Brieffreundin eine Einladung bekommen. Sie freut sich über die Nachricht und schreibt eine Antwort. Für eine imaginäre Schulreise hat sie einen kleinen Koffer gepackt. Der leichte Koffer ist praktischer als der große. Ihre Freundin hat zwei Möglichkeiten für die Anreise beschrieben. Fatou möchte zuerst die Zeiten und die Kosten vergleichen, bevor sie eine Entscheidung trifft.",
graph=[("Einladung","Lesen und antworten"),("Vorbereitung","Koffer und Informationen"),("Vergleich","Zeit, Kosten, Wünsche")],
method="Pour relater les préparatifs, cite d’abord la décision, puis ce que tu as déjà fait et ce qui reste à faire. Pour comparer, utilise als (inégalité) et wie (égalité).",
ex=[("Von wem hat Fatou eine Einladung bekommen?","Von ihrer Brieffreundin."),("Bilde das Perfekt: Ich packe den Koffer.","Ich habe den Koffer gepackt."),("Bilde das Perfekt: Ich fahre zum Bahnhof.","Ich bin zum Bahnhof gefahren."),("Ergänze: den klein___ Koffer; ein Koffer ist leichter ___ der andere.","en (kleinen); als."),("Schreibe eine Antwort auf eine fiktive Einladung und nenne zwei Vorbereitungen.","Beispiel: Liebe Lina, danke für deine Einladung! Ich freue mich sehr. Ich habe meinen Koffer gepackt und die Informationen gelesen. Bis bald!")]),
dict(id="ankunft-email", title="Ankunft, Wegbeschreibung und E-Mail", ico="✉️",
focus="Accueillir, indiquer un trajet, relatif simple et futur",
ret=["Accueillir un visiteur, demander son chemin, comprendre une indication simple.","Former une proposition relative au nominatif ou à l’accusatif et la ponctuer.","Employer le Futur I pour présenter une intention et rédiger un courriel cohérent."],
voc=["die Ankunft — l’arrivée","der Flughafen — l’aéroport","der Weg — le chemin","rechts — à droite","links — à gauche","die Nachricht — le message"],
context="Unité 2 du parcours GC (janvier–mars) : accueil, trajets, courriel au club et projets. Les lieux du dialogue sont imaginaires.",
rule="<p>Relative : <i>Der Schüler, der am Flughafen wartet, heißt Ben.</i> (der sujet) ; <i>Das ist der Schüler, den ich abhole.</i> (den objet). Le verbe conjugué de la relative est en fin. La relative est entourée de virgules.</p><p>Futur I : <i>Ich werde dich morgen abholen.</i> Werden conjugué + infinitif en fin ; le présent avec repère temporel est également fréquent : <i>Ich hole dich morgen ab.</i></p>",
text="Liebe Awa, willkommen in unserer Stadt! Ich werde dich an der Haltestelle abholen. Der Weg, den wir nehmen, ist kurz. Wir gehen geradeaus, dann nach links. Das Gebäude, das du neben dem Park siehst, ist unsere Schule. Am Nachmittag werden wir den Deutschclub besuchen. Schreib mir bitte, wenn sich deine Ankunftszeit ändert. Viele Grüße, Max.",
graph=[("Begrüßen","Willkommen!"),("Orientieren","Geradeaus, dann links"),("Planen","Wir werden besuchen")],
method="Un e-mail comprend une salutation, une information essentielle, une question éventuelle et une formule finale. Pour décrire le chemin, emploie des repères simples dans l’ordre.",
ex=[("Wo wird Max Awa abholen?","An der Haltestelle."),("Ergänze: Der Weg, ___ wir nehmen, ist kurz.","den."),("Ergänze: Das Gebäude, ___ du siehst, ist eine Schule.","das."),("Bilde Futur I: Wir besuchen morgen den Deutschclub.","Wir werden morgen den Deutschclub besuchen."),("Schreibe drei Sätze, um einen Gast zu begrüßen und ihm den Weg zu erklären.","Beispiel: Willkommen in unserer Schule! Geh geradeaus bis zur Tür und dann nach rechts. Ich werde dort auf dich warten.")]),
dict(id="familienalltag", title="Familienalltag und Essen am Tisch", ico="🍽️",
focus="Conversation familiale, ordre des pronoms, génitif et prétérit de haben/sein",
ret=["Participer à une conversation à table et comparer plusieurs formes de vie familiale.","Employer le génitif pour exprimer une relation de possession.","Organiser deux pronoms objets et utiliser war/hatte pour raconter une situation passée."],
voc=["das Frühstück — le petit-déjeuner","der Tisch — la table","der Saft — le jus","das Glas — le verre","die Eltern — les parents","das Familienleben — la vie familiale"],
context="Unité 3 du parcours GC (mars–avril) : échanges à table, comparaison de la vie familiale. Les habitudes décrites appartiennent à une famille fictive, pas à tout un pays.",
rule="<p>Avec deux noms compléments, le datif précède souvent l’accusatif : <i>Ich gebe meiner Schwester das Glas.</i> Avec deux pronoms personnels non accentués, ordre habituel accusatif-datif : <i>Ich gebe es ihr.</i> Un pronom précède souvent un nom : <i>Ich gebe ihr das Glas.</i></p><p>Génitif : <i>das Glas des Kindes, das Frühstück der Familie, die Bücher der Eltern</i> ; masculin/neutre : souvent -(e)s, féminin/pluriel : der sans terminaison supplémentaire du nom au génitif. Präteritum : <i>Ich war, wir waren; ich hatte, wir hatten.</i></p>",
text="Gestern war die ganze Familie beim Frühstück zusammen. Eva hatte Saft und Brot bereitgestellt. Ihr Bruder wollte ein Glas, und sie gab es ihm. Die Mutter erzählte vom Besuch der Nachbarin. Alle sprachen über ihre Pläne für den Tag. Am Ende räumten die Kinder gemeinsam den Tisch ab. Die Familie weiß, dass andere Familien ihren Alltag anders organisieren können.",
graph=[("Zwei Nomen","der Schwester das Glas"),("Zwei Pronomen","es ihr"),("Besitz","das Glas des Kindes")],
method="Pour remplacer deux groupes nominaux par des pronoms, repère le cas exigé par le verbe et vérifie leur ordre dans cette phrase précise.",
ex=[("Was gab Eva ihrem Bruder?","Ein Glas."),("Ersetze beide Ergänzungen: Ich gebe meinem Bruder das Glas.","Ich gebe es ihm."),("Ergänze den Genitiv: das Buch ___ Kindes.","des."),("Ergänze im Präteritum: Gestern ___ (sein) wir zu Hause und ___ (haben) Zeit.","waren; hatten."),("Schreibe einen kurzen Dialog am Tisch mit Bitte und Dank.","Beispiel: Kannst du mir das Brot geben? — Ja, gern, ich gebe es dir. — Vielen Dank!")]),
dict(id="jugend-legende", title="Jugend, Rechte und Pflichten; eine Erzählung lesen", ico="📚",
focus="Portrait, relatif avec préposition, infinitif zu, cause/but et récit au Präteritum",
ret=["Faire le portrait d’un jeune et discuter de droits et responsabilités dans une situation scolaire.","Employer le relatif précédé d’une préposition, le zu infinitif et une expression de cause ou de but.","Lire et résumer un court conte pédagogique en repérant le Präteritum."],
voc=["die Jugendlichen — les jeunes","die Pflicht — le devoir","das Recht — le droit","der Verein — l’association","die Geschichte — l’histoire / le récit","der Mut — le courage"],
context="Unités 4 et 5 GC (mai–juin) : portraits de jeunes, droits et devoirs, découverte d’un récit. Aucune règle d’âge allemande n’est donnée, car elle dépend de l’activité et des textes applicables. Le conte est original.",
rule="<p><i>Die Freundin, mit der ich lerne, heißt Lena</i> (mit + datif). Infinitif : <i>Sie hat vor, einen Text zu lesen</i> ; séparables : <i>Sie versucht, früh aufzustehen.</i> Pas de zu après un modal : <i>Sie kann lesen.</i></p><p>But : <i>Ich lerne, um den Text zu verstehen</i> (même sujet). <i>Ich erkläre den Text, damit du ihn verstehst</i> (sujets distincts possibles). Cause : <i>weil</i> + verbe final. Narration : <i>Sie ging, las, sagte und half.</i></p>",
text="Eine kurze erfundene Geschichte: Ein junger Schüler fand eines Tages ein altes Buch. Darin las er von einer Stadt, in der alle Menschen einander halfen. Er wollte diese Stadt kennenlernen, aber er wusste nicht, wo sie lag. Seine Freundin sagte: „Wir können hier anfangen.“ Die beiden organisierten eine kleine Lesegruppe, damit auch jüngere Kinder Geschichten hören konnten.",
graph=[("Ausgangslage","Ein altes Buch"),("Entscheidung","Hier anfangen"),("Ergebnis","Eine Lesegruppe")],
method="Pour résumer un récit, repère le personnage, le problème, la décision et le résultat. Puis exprime une opinion en indiquant le but et la raison.",
ex=[("Was fand der Schüler?","Ein altes Buch."),("Ergänze: Die Freundin, mit ___ ich lerne, ist hier.","der."),("Ergänze: Er versucht, einen Text ___ lesen.","zu."),("Ergänze: Wir lesen vor, ___ die Kinder zuhören können (but).","damit."),("Fasse die Geschichte in drei Sätzen zusammen.","Beispiel: Ein Schüler fand ein Buch über eine hilfsbereite Stadt. Eine Freundin schlug vor, vor Ort anzufangen. Beide gründeten eine Lesegruppe für jüngere Kinder.")])
]

# PHARES Thiès 2017–18, p.42–51 : six regroupements du niveau régulier uniquement.
REG = [
dict(id="revision-grammaire", title="Grammatikwerkstatt: Satzbau und Passiv", ico="🧩",
focus="Consolidation : cas, temps, passif, subordonnées, infinitif avec/sans zu",
ret=["Réviser les trois cas nominatif/accusatif/datif, les prépositions et les temps du présent et du Perfekt.","Transformer une phrase active en passif d’action avec werden et participe II.","Construire une subordonnée introduite par weil/dass/ob/wenn, et employer un infinitif à bon escient."],
voc=["der Satz — la phrase","das Subjekt — le sujet","das Objekt — l’objet","der Nebensatz — la subordonnée","das Partizip — le participe","das Passiv — le passif"],
context="Révisions initiales octobre–novembre p.42–43 du PHARES Première à Thiès : cas, temps, passif, subordonnées et infinitifs. Atelier de consolidation, non manuel officiel.",
rule="<p>Actif : <i>Die Schüler schreiben einen Text.</i> Passif d’action : <i>Ein Text wird (von den Schülern) geschrieben.</i> Perfekt : <i>Die Schüler haben einen Text geschrieben.</i> Passif au Perfekt : <i>Ein Text ist geschrieben worden.</i></p><p><i>Ich weiß, dass er kommt. Ich frage, ob er kommt. Ich bleibe, weil ich lernen muss. Wenn er kommt, beginnen wir.</i> Infinitif : <i>Sie versucht, den Text zu lesen.</i> Après modal : <i>Sie kann den Text lesen.</i> Avec un verbe séparable : <i>Sie versucht, früh aufzustehen.</i></p>",
text="Die Klasse hat einen kurzen Bericht geschrieben. Er wird von zwei Schülern überprüft. Awa fragt, ob alle Quellen genannt sind, während ihr Freund die Überschriften kontrolliert. Beide versuchen, Fehler zu finden, weil sie den Bericht verständlich machen wollen. Wenn sie fertig sind, besprechen sie die Änderungen mit der ganzen Klasse.",
graph=[("Hauptsatz","Der Bericht wird geprüft"),("Nebensatz","weil er wichtig ist"),("Infinitiv","versuchen, ihn zu lesen")],
method="Dans une transformation au passif, repère d'abord le complément accusatif de l'actif, puis le temps du verbe, avant de reconstruire le sujet et le groupe verbal.",
ex=[("Bilde das Passiv: Zwei Schüler prüfen den Bericht.","Der Bericht wird von zwei Schülern geprüft."),("Ordne: ob / die Quellen / genannt / sind.","ob die Quellen genannt sind."),("Bilde Perfekt: Die Klasse schreibt einen Bericht.","Die Klasse hat einen Bericht geschrieben."),("Ergänze: Sie versucht, früh ___ (aufstehen).","aufzustehen."),("Schreibe zwei verbundene Sätze mit weil und wenn über eine Schulaufgabe.","Beispiel: Ich lese den Text noch einmal, weil ich Fehler vermeiden möchte. Wenn ich fertig bin, gebe ich ihn ab.")]),
dict(id="theater", title="Theater, ein Projekt und Partizipien", ico="🎭",
focus="Projet théâtral, Partizip I/II et présentation créative",
ret=["Comprendre ou présenter un projet théâtral et identifier son organisation.","Distinguer le participe I à valeur de procès en cours du participe II, notamment dans les formes de passé et les adjectifs.","Utiliser le lexique du théâtre dans une description argumentée."],
voc=["das Theater — le théâtre","die Bühne — la scène","die Probe — la répétition","das Stück — la pièce","die Rolle — le rôle","das Publikum — le public"],
context="PHARES Première Thiès p.45 : projet théâtral, Partizip I und II. Le projet et les phrases d’entraînement ne viennent pas du manuel.",
rule="<p>Partizip I : infinitif + d ; comme adjectif il prend une terminaison : <i>die wartenden Schüler</i> (les élèves qui attendent). Partizip II : <i>geschrieben, gelernt, gespielt</i> ; comme adjectif : <i>der geschriebene Text</i> (le texte écrit). Son sens dépend du verbe et du contexte ; par exemple <i>der angekommene Gast</i> exprime un résultat, sans valeur passive.</p>",
text="Eine Theatergruppe bereitet ein selbst geschriebenes Stück vor. Auf der Bühne stehen die wartenden Schauspielerinnen und Schauspieler, während zwei Schüler die Requisiten ordnen. Die Gruppe hat die Rollen gemeinsam verteilt. Sie will zeigen, wie ein Missverständnis durch ein Gespräch gelöst werden kann. Nach jeder Probe besprechen die Beteiligten, was gelungen ist und was noch verbessert werden muss.",
graph=[("Projekt","Idee und Rollen"),("Probe","Spielen und beobachten"),("Auswertung","Rückmeldung und Änderungen")],
method="Présente titre ou idée, personnages, message, organisation et conclusion. Décris les actes et résultats avec des participes accordés, sans confondre participe et verbe conjugué.",
ex=[("Was ist das Thema des erfundenen Stücks?","Ein Missverständnis, das durch ein Gespräch gelöst werden kann."),("Bilde ein Partizip I: die Schüler, die warten.","die wartenden Schüler."),("Bilde ein Partizip II als Adjektiv: der Text, der geschrieben wurde.","der geschriebene Text."),("Ergänze: Die Gruppe hat die Rollen gemeinsam ___ (verteilen).","verteilt."),("Beschreibe ein fiktives Theaterprojekt in vier Sätzen, mit einem Partizip I oder II.","Beispiel: Unsere Gruppe schreibt ein Stück. Die wartenden Schüler üben ihre Rollen. Der geschriebene Text wird gemeinsam gelesen. Wir möchten eine respektvolle Diskussion zeigen.")]),
dict(id="freundschaft", title="Freundschaft, Begegnungen und Diskussion", ico="🤝",
focus="Relations interculturelles, débat, interview, conjonctions de coordination",
ret=["Parler d’amitié et de rencontres interculturelles sans caricaturer les personnes.","Mener une interview ou une discussion courte, argumenter poliment et nuancer une opinion.","Relier les phrases avec und, aber, denn, sondern et oder, en gardant la construction de la principale."],
voc=["die Freundschaft — l’amitié","die Begegnung — la rencontre","die Meinung — l’opinion","die Frage — la question","der Unterschied — la différence","das Verständnis — la compréhension"],
context="PHARES Thiès p.45–46 : relations humaines et interculturelles, interview, débat, poésie. Le dialogue de la fiche est original et n’impose aucune norme personnelle sur les relations.",
rule="<p><i>Ich höre zu, und ich antworte.</i> <i>Wir haben verschiedene Interessen, aber wir arbeiten zusammen.</i> <i>Sie fragt nach, denn sie möchte verstehen.</i> <i>Er spricht nicht über alle Menschen, sondern über seine Erfahrung.</i> <i>Wir können schreiben oder wir können sprechen.</i> Après ces conjonctions, la principale conserve normalement son ordre du verbe.</p>",
text="Eine Schülerin interviewt zwei Freunde aus verschiedenen Familien. Sie fragt: „Was ist euch in einer Freundschaft wichtig?“ Der erste antwortet, dass Vertrauen wichtig ist. Die zweite sagt: „Wir haben nicht immer dieselbe Meinung, aber wir hören einander zu.“ Beide erklären, dass Unterschiede kein Hindernis sein müssen. Sie wollen nicht über Klischees sprechen, sondern konkrete persönliche Erfahrungen schildern.",
graph=[("Fragen","Offen und höflich"),("Zuhören","Antwort verstehen"),("Argumentieren","Begründung und Beispiel")],
method="Prépare deux questions ouvertes et une question de suivi. Pour débattre : formule une opinion, une raison, un exemple et reconnais un point de vue différent.",
ex=[("Was ist dem ersten Freund wichtig?","Vertrauen."),("Verbinde mit aber: Wir haben verschiedene Meinungen. Wir hören zu.","Wir haben verschiedene Meinungen, aber wir hören zu."),("Ergänze: Er spricht nicht über Klischees, ___ über Erfahrungen.","sondern."),("Schreibe eine offene Interviewfrage über Freundschaft.","Beispiel: Was schätzt du an einer Freundschaft besonders?"),("Verfasse drei eigene poetische Zeilen oder drei Argumentationssätze zum Thema Freundschaft.","Beispiel (poetisch): Zwei Wege treffen sich. / Wir hören unsere Stimmen. / Gemeinsam finden wir Worte.")]),
dict(id="schule-presse-konflikt", title="Schülerpresse, Schulkonflikte und Lösungen", ico="🗞️",
focus="Journal scolaire, conseil, relative et Konjunktiv II",
ret=["Présenter un projet de journal scolaire et distinguer un fait, un témoignage et une opinion.","Expliquer un conflit scolaire de manière constructive et proposer une résolution non violente.","Employer la relative et le Konjunktiv II pour proposer ou conseiller."],
voc=["die Schülerzeitung — le journal d’élèves","der Artikel — l’article","der Konflikt — le conflit","der Vorschlag — la proposition","die Lösung — la solution","der Rat — le conseil"],
context="PHARES Thiès p.46 et 48 : journal d’élèves, jeux de rôle sur les conflits à l’école, conseils et souhaits, révision du Konjunktiv II. Le cas est fictif.",
rule="<p>Relative : <i>Die Redakteurin, die den Artikel schreibt, befragt Schüler.</i> <i>Der Artikel, den sie schreibt, ist kurz.</i> <i>Die Schüler, mit denen sie spricht, sind freundlich.</i> Verbe à la fin, virgules.</p><p>Konjunktiv II : <i>Ich würde zuerst zuhören; wir könnten eine andere Lösung suchen; du solltest mit einer Vertrauensperson sprechen.</i> Ces formes permettent de proposer sans présenter un conseil comme un ordre.</p>",
text="Die Redaktion einer Schülerzeitung plant einen Artikel über Missverständnisse im Unterricht. Zwei Schüler, die sich über eine Gruppenaufgabe gestritten haben, erklären ihre Sicht. Die Redakteurin könnte beide befragen, ohne jemanden zu beschuldigen. Die Klasse würde gern klare Regeln für die nächste Gruppenarbeit vereinbaren. Sie schlägt vor, ruhig zuzuhören und Hilfe bei einer Vertrauensperson zu suchen, wenn der Konflikt nicht gemeinsam gelöst werden kann.",
graph=[("Problem","Beide Sichtweisen"),("Vorschlag","Zuhören und Regeln"),("Lösung","Vereinbarung und Hilfe")],
method="Pour rendre compte d’un conflit, décris la situation sans insultes, indique les points de vue et propose une démarche de résolution. Respecte la confidentialité des personnes.",
ex=[("Worüber plant die Redaktion einen Artikel?","Über Missverständnisse im Unterricht."),("Ergänze: Der Artikel, ___ sie schreibt, ist kurz.","den."),("Ergänze: Wir ___ (können, Konjunktiv II) gemeinsam eine Lösung suchen.","könnten."),("Formuliere mit sollten einen Ratschlag.","Beispiel: Ihr solltet ruhig zuhören."),("Schreibe drei Vorschläge für eine respektvolle Gruppenarbeit.","Beispiel: Wir könnten die Aufgaben verteilen. Jede Person sollte ausreden dürfen. Wenn ein Problem entsteht, würden wir es zuerst gemeinsam besprechen.")]),
dict(id="lesen-filme", title="Lesen, Bücher, Filme und Zusammenfassung", ico="📖",
focus="Lecture et recommandations, emploi de es, Präteritum, résumé",
ret=["Exprimer une réaction à une lecture ou à un film et justifier une recommandation.","Distinguer es impersonnel, es pronom qui reprend un nom neutre, et es dans des expressions usuelles.","Reconnaître les verbes au Präteritum dans un récit et en résumer la progression."],
voc=["die Lektüre — la lecture / le livre à lire","die Empfehlung — la recommandation","der Film — le film","die Handlung — l’intrigue","die Überraschung — la surprise","die Zusammenfassung — le résumé"],
context="PHARES Thiès p.47 : lectures, recommandations de livres et films, es, récit et résumé au Präteritum. Le récit est imaginaire, sans reproduction d'un texte de manuel.",
rule="<p><i>Es regnet; es gibt viele Bücher; es ist spät</i> : es dans des constructions impersonnelles ou figées. <i>Das Buch liegt auf dem Tisch. Ich lese es.</i> : es reprend le nom neutre. Präteritum : <i>sie fand, las, fragte, schrieb</i>. Ne confonds pas le rôle de es selon le contexte.</p>",
text="Ein Mädchen fand in einer alten Bibliothek ein Buch ohne Titel. Es lag zwischen zwei Heften. Sie las die erste Seite und bemerkte, dass die Geschichte von einer Reise erzählte. Als es draußen regnete, blieb sie in der Bibliothek und las weiter. Am nächsten Tag empfahl sie das Buch einer Freundin, ohne das Ende zu verraten. Sie begründete ihre Meinung mit der spannenden Handlung.",
graph=[("Anfang","Ein Buch ohne Titel"),("Entwicklung","Die Geschichte lesen"),("Schluss","Empfehlung begründen")],
method="Un résumé restitue les événements principaux dans l’ordre et distingue la réaction du lecteur. Une recommandation cite une qualité précise sans révéler inutilement la fin.",
ex=[("Wo fand das Mädchen das Buch?","In einer alten Bibliothek."),("Worauf bezieht sich Es in 'Es lag zwischen zwei Heften'?","Auf das Buch."),("Ergänze im Präteritum: Sie ___ (lesen) und ___ (finden) die Geschichte spannend.","las; fand."),("Bilde einen Satz mit es gibt über eine Bibliothek.","Beispiel: Es gibt viele Bücher in der Bibliothek."),("Fasse den Text in drei Sätzen zusammen und füge eine eigene Empfehlung an.","Beispiel: Das Mädchen fand ein Buch ohne Titel und las darin eine Reisegeschichte. Danach empfahl die Schülerin das Buch einer Freundin. Ich würde das Buch wegen seiner spannenden Handlung lesen.")]),
dict(id="werbung-konsum", title="Schönheitsideale, Werbung und Konsum", ico="📊",
focus="Lecture critique, déclinaison adjectivale, but et alternatives",
ret=["Analyser un message publicitaire et distinguer impression, argument et donnée vérifiable.","Parler de critères esthétiques sans attribuer de valeur aux personnes sur leur apparence.","Employer les formes adjectivales et les propositions de but, d’absence ou d’alternative."],
voc=["die Werbung — la publicité","der Konsum — la consommation","das Schönheitsideal — l’idéal de beauté","die Behauptung — l’affirmation","der Bedarf — le besoin","der Kauf — l’achat"],
context="PHARES Thiès p.49–50 : apparence, consommation et publicité, déclinaison adjectivale, propositions finales et constructions avec ohne/anstatt. Aucun achat réel ni marque n’est recommandé.",
rule="<p>Adjectifs : <i>der wichtige Hinweis, ein wichtiger Hinweis, wichtige Hinweise, mit einem wichtigen Hinweis</i>. Finalité : <i>Ich vergleiche Preise, um Geld zu sparen.</i> (même sujet) ; <i>Ich erkläre den Text, damit du ihn verstehst.</i> (sujets différents possibles).</p><p><i>Sie kauft das Heft, ohne den Preis zu vergleichen.</i> ; <i>Sie entscheidet, ohne dass wir es wissen.</i> <i>Statt sofort zu kaufen, liest sie die Informationen.</i> Avec sujet distinct, on peut employer <i>anstatt dass</i>.</p>",
text="In einer Werbeanzeige wird eine blaue Tasche als etwas Besonderes dargestellt. Zwei Jugendliche prüfen die Aussage. Eine Schülerin vergleicht den Preis mit anderen Taschen, um eine vernünftige Entscheidung zu treffen. Ihr Freund möchte die Qualität kennen, damit beide die Anzeige besser beurteilen können. Sie finden, dass Werbung Bedürfnisse beeinflussen kann. Sie diskutieren auch, warum das Aussehen oder eine bestimmte Marke nicht über den Wert einer Person entscheidet.",
graph=[("Werbung","Welche Behauptung?"),("Prüfung","Preis, Nutzen, Belege"),("Entscheidung","Bedarf statt Druck")],
method="Avant de commenter une publicité : repère le produit, son message, ses preuves et ce qui manque. Dans ta rédaction, distingue nécessité et désir, sans juger les personnes.",
ex=[("Was vergleicht die Schülerin?","Den Preis mit anderen Taschen."),("Ergänze: ein wichtig___ Hinweis; mit einem wichtig___ Hinweis.","er (wichtiger); en (wichtigen)."),("Verbinde mit um…zu: Ich vergleiche Preise. Ich möchte Geld sparen.","Ich vergleiche Preise, um Geld zu sparen."),("Verbinde mit damit: Ich zeige dir den Text. Du verstehst die Werbung.","Ich zeige dir den Text, damit du die Werbung verstehst."),("Schreibe drei Sätze mit einem Ratschlag zum kritischen Umgang mit Werbung, darunter statt…zu.","Beispiel: Prüfe die Informationen. Statt sofort zu kaufen, kannst du Preise vergleichen. Eine Marke entscheidet nicht über den Wert einer Person.")])
]

def scheme(rows, gc):
    h = 16 + len(rows)*82
    border, bg, ink = ("#946013","#fff5df","#63420e") if gc else ("#315c89","#eaf3ff","#163b66")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de révision" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="{bg}"/>']
    for i, (head, detail) in enumerate(rows):
        y = 8+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="{border}" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="{ink}">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#344c42">{escape(detail)}</text>')
        if i < len(rows)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="{border}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

def make(d, gc):
    ref = SRC_GC if gc else SRC_REG
    tag = "GC" if gc else "Régulier"
    longtag = "Grands commençants" if gc else "Réguliers"
    c1,c2 = ("#8a5a13","#aa7b2c") if gc else ("#234e7e","#356fa3")
    return dict(slug="allemand-"+("gc-" if gc else "reg-")+d["id"],
                titre="Allemand · "+tag+" · "+d["title"], ico=d["ico"], c1=c1,c2=c2, niveau="Première",
                sous=f"Fiche leçon · Allemand · Première · {longtag} · 5 exercices corrigés",
                source=ref, plain_text=True, exo_anchor=True, repere_title="Repères linguistiques",
                repere_columns=["Objectif", "Notions"], extra_css=CSS,
                retenir=[escape(x) for x in d["ret"]],
                formules=[[dt("Objectif de la fiche"), hl(escape(d["focus"]))]],
                vocab=[escape(v) for v in d["voc"]],
                sections=[
                    ("Parcours et contexte", f'<p><b>{longtag} uniquement.</b> '+escape(d["context"])+"</p>"),
                    ("Grammatik und Kommunikation", '<div lang="de">'+(d["rule"] if d["rule"].startswith("<p>") else "<p>"+d["rule"]+"</p>")+"</div>"),
                    ("Leseverstehen · eigener Übungstext", '<p lang="de">'+escape(d["text"])+'</p><p><small>Support pédagogique original écrit pour l’entraînement, non extrait d’une annale.</small></p>'),
                    ("Schéma de synthèse",fig(scheme(d["graph"],gc),"Repères de révision propres à ce parcours.")),
                ],
                exemples=[("Pour s’entraîner à l’oral", '<p>Lis le texte, puis demande à un camarade de te le relire sans regarder. Résume-le en deux phrases en allemand et pose une question de compréhension. Vérifie la prononciation et l’accentuation.</p>')],
                methode=[escape(d["method"])],
                pieges=["Ne traduis pas mot à mot : vérifie la position du verbe, les cas et les terminaisons.","Ne mélange pas les modules GC (grands commençants) et réguliers. Suis la progression de ton professeur."],
                exercices=[(f'<span lang="de">{escape(q)}</span>',f'<p lang="de">{escape(a)}</p>') for q,a in d["ex"]])

ALL_GC = [make(d, True) for d in GC]
ALL_REG = [make(d, False) for d in REG]
# Deux catalogues identifiables dans les titres, même langue scolaire optionnelle.
ALL_PREM = ALL_GC + ALL_REG
ALL_L = ALL_PREM
ALL_S = ALL_PREM
