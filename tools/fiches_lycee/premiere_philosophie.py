# -*- coding: utf-8 -*-
"""Initiation FACULTATIVE à la philosophie en Première L’1/L2. Non programme officiel."""
from html import escape
from .modele import table

CNP='https://officedubac.sn/wp-content/uploads/2026/01/Programme_Philosophie_Tle.pdf'
NDOYE='https://lesoleil.sn/opinions/tribune-dexpert/lepreuve-de-philosophie-au-dela-des-polemiques-par-bado-ndoye/'
DESCARTES='https://fr.wikisource.org/wiki/Discours_de_la_m%C3%A9thode_%28%C3%A9d._Cousin%29/Premi%C3%A8re_partie'
ROUSSEAU='https://fr.wikisource.org/wiki/Du_contrat_social_%28%C3%89dition_Beaulavon_1903%29/Livre_I-I'
CSS="""
.philo-notice{border:2px solid #8e6ab8;border-radius:10px;padding:.7em;background:#f6f0ff}
.philo-flow{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:7px;list-style:none;padding:0!important;margin:.7em 0!important;counter-reset:step}
.philo-flow li{background:#edf5f2;color:#23483f;border:1px solid #aacdc2;border-radius:9px;padding:.6em;counter-increment:step}
.philo-flow li:before{content:counter(step) ". ";font-weight:bold}
.philo-text{border-left:4px solid #5b408c;padding:.5em .8em;margin:.7em 0;background:#f6f2fb}
:root[data-theme="dark"] .philo-notice,:root[data-theme="dark"] .philo-text{background:#2c2743;color:#f1eefb}
:root[data-theme="dark"] .philo-flow li{background:#233e38;color:#eef8f3;border-color:#487b6d}
:root[data-theme="dark"] .box h2,:root[data-theme="dark"] .box h3{color:#d4beff}
:root[data-theme="dark"] .piege h2{color:#ffb1aa}
:root[data-theme="dark"] .exo h2{color:#f7ce80}
:root[data-theme="dark"] summary{color:#9fe0c8}
:root[data-theme="dark"] .foot a{color:#a7d6ff}
"""
SOURCE=('Initiation facultative préparant la Terminale ; cette ressource ne constitue ni une matière obligatoire '
        'de Première ni un programme national de Première. Aucun programme national complet applicable à ce niveau n’a été retrouvé. '
        f'<a href="{NDOYE}">Bado Ndoye, Le Soleil, 21 juillet 2026</a> : témoignage direct sur le projet d’extension non abouti. '
        f'<a href="{CNP}#page=9">MEN Sénégal, CNP/IGEN, Programme de philosophie des classes de Terminale, transition 2006-2008, p. 9-10 PDF</a> : '
        'historique de l’extension et objectifs méthodologiques de Terminale. Ces objectifs inspirent seulement les activités préparatoires, '
        'sans transposer le programme notionnel de Terminale. Les exercices et textes non attribués sont originaux ; '
        'les pistes de correction ne sont pas des réponses uniques.')
def p(s):return '<p>'+s+'</p>'
def flow(items):return '<ol class="philo-flow">'+''.join('<li>'+escape(x)+'</li>' for x in items)+'</ol>'
def passage(s):return '<blockquote class="philo-text">'+escape(s)+'</blockquote>'
def mk(slug,title,ret,rows,vocab,sec,exemple,method,pitfalls,exercises,extra=''):
    intro=('Statut du parcours', '<p class="philo-notice"><strong>Initiation facultative.</strong> '
           'Ces activités peuvent préparer la Terminale ; elles ne sont pas un cours obligatoire de Première. '
           'Aucun programme national propre à la Première n’a été attesté.</p>')
    return dict(slug='philo-initiation-'+slug,titre='Philosophie (initiation facultative) · '+title,ico='💭',c1='#5b408c',c2='#25567b',niveau='Première',
     sous='Initiation facultative · Première L’1/L2 · Préparation à la Terminale · 5 activités corrigées',
     source=SOURCE+' '+extra,plain_text=True,exo_anchor=True,repere_title='Repères pour raisonner',repere_columns=['Outil','Utilisation'],
     extra_css=CSS,retenir=ret,formules=rows,vocab=vocab,sections=[intro]+sec,exemples=[('Exemple guidé',exemple)],
     methode=method,pieges=pitfalls,exercices=exercises)

PHILO_INIT_L = [
mk('questionnement','Apprendre à questionner',
['Philosopher commence par examiner ce qui paraît évident, sans refuser tous les savoirs.',
 'Une question de fait appelle une vérification ; une question philosophique interroge les concepts, les principes ou leur justification.',
 'La recherche raisonnée implique l’écoute, la précision et la possibilité de revoir son avis.'],
[['Fait','Le règlement de classe fixe-t-il une heure de début ?'],['Principe','Pourquoi faut-il respecter une règle commune ?'],['Concept','Qu’entendons-nous par respect ?'],['Contre-exemple','Une règle injuste mérite-t-elle toujours d’être respectée ?']],
['Opinion : jugement qu’une personne tient pour vrai, sans que la justification soit nécessairement établie.',
 'Étonnement : prendre conscience qu’une chose familière mérite d’être interrogée.',
 'Raison : faculté d’examiner, relier et justifier des idées.',
 'Doute méthodique : suspension provisoire d’un assentiment pour vérifier son bien-fondé.'],
[('De l’expérience à la question',p('Une discussion dans la classe peut faire naître une question philosophique. Un élève estime qu’une règle est juste parce qu’elle s’applique à tous ; un autre répond qu’elle peut désavantager certaines personnes. Le désaccord conduit à interroger la justice elle-même.')+flow(['Partir d’une situation','Identifier l’évidence','Chercher une difficulté','Formuler une question'])),
 ('Distinguer plusieurs démarches',p('Les sciences vérifient des hypothèses par des méthodes adaptées aux phénomènes étudiés ; la philosophie peut interroger les notions employées, les raisons de tenir une preuve pour valide, ou les valeurs qui orientent une décision. La discussion n’oppose pas nécessairement philosophie et autres formes de savoir : elle peut éclairer leurs présupposés.')),
 ('Repère d’auteur',p('René Descartes (1596–1650), dans la première partie du Discours de la méthode (1637), part de la capacité de juger commune aux êtres humains et insiste sur la manière de conduire sa pensée. Ce repère invite à travailler le raisonnement plutôt qu’à accumuler des opinions.'))],
p('Situation : chacun affirme respecter ses amis. Difficulté : est-ce leur faire preuve de respect que de leur cacher une erreur ? Question philosophique : une attitude respectueuse suppose-t-elle toujours de dire la vérité ? Deux raisons initiales : la vérité permet la correction ; mais la manière et le moment de la dire peuvent préserver la dignité.'),
['Décrire précisément la situation, sans jugement immédiat.','Transformer une affirmation en question ouverte.','Présenter une raison puis examiner un contre-exemple.','Conclure provisoirement en indiquant ce qui reste à examiner.'],
['Ne pas croire que toute interrogation est philosophique.','Ne pas confondre questionner et contester systématiquement.','Ne pas attaquer la personne qui formule une opinion.'],
[('Classe ces questions (factuelle ou philosophique) : « À quelle heure ouvre la bibliothèque ? » ; « À quoi sert le savoir ? »',
  p('La première peut recevoir une réponse vérifiable par l’emploi du temps. La seconde interroge la valeur ou la finalité du savoir. Une enquête empirique peut toutefois éclairer cette interrogation.')),
 ('Transforme « une règle est juste parce que tout le monde l’accepte » en une question philosophique.',
  p('Exemple : l’accord de la majorité suffit-il à rendre une règle juste ? Une majorité pourrait accepter une règle défavorable à une minorité.')),
 ('Trouve un contre-exemple à : « Tout ce qui est ancien est inutile. »',
  p('La lecture d’un texte ancien peut éclairer une difficulté actuelle. Un savoir transmis depuis longtemps peut encore être utile. Il faut donc distinguer ancienneté et absence d’utilité.')),
 ('Explique en quatre lignes pourquoi un doute peut aider à mieux savoir.',
  p('Le doute invite à rechercher les raisons et les éléments de vérification d’une affirmation. Il permet de reconnaître les erreurs possibles. Lorsqu’une justification est suffisante, il n’oblige pas à refuser toute conclusion.')),
 ('Sujet type : « Faut-il toujours être d’accord avec ses amis ? » Propose une réponse nuancée, deux raisons et un exemple.',
  p('L’accord peut renforcer la confiance, mais il n’est pas une condition nécessaire de l’amitié. Un véritable ami peut signaler une erreur pour aider. Par exemple, un camarade peut contester une réponse d’exercice sans humilier son ami. On peut donc désapprouver une idée tout en respectant la personne.'))],
extra=f'<a href="{DESCARTES}">Descartes, Discours de la méthode, I, texte établi par Victor Cousin, édition 1824</a>.'),
mk('concepts-arguments','Définir, distinguer et argumenter',
['Un concept n’est pas un simple mot : il regroupe des caractéristiques que nous devons préciser.',
 'Un argument est une raison en faveur d’une thèse ; un exemple l’éclaire ou l’éprouve.',
 'Une objection peut révéler que l’argument ne justifie pas toute la conclusion.',
 'Une argumentation solide explicite ses prémisses et le lien avec sa conclusion.'],
[['Concept','Liberté : capacité de choisir ou d’agir, à préciser.'],['Distinction','Liberté / absence totale de contrainte.'],['Thèse','Certaines règles favorisent la liberté.'],['Argument','Elles protègent chacun contre les abus d’autrui.'],['Exemple','Une règle de partage du temps de parole.'],['Objection','Une règle arbitraire peut au contraire limiter une liberté.']],
['Prémisse : proposition dont un raisonnement part.',
 'Conclusion : proposition que le raisonnement cherche à établir.',
 'Contre-exemple : cas incompatible avec une affirmation universelle.',
 'Sophisme : raisonnement trompeur qui peut sembler convaincant.',
 'Généralisation hâtive : tirer une conclusion trop large d’un nombre insuffisant de cas.'],
[('Construire un argument logique',p('Considérons : tous les membres du groupe ont le droit de prendre la parole ; Aïcha est membre du groupe ; donc Aïcha a le droit de prendre la parole. La conclusion découle des deux prémisses. Il reste à examiner si ces prémisses sont vraies ou justifiées.')+flow(['Énoncer la thèse','Donner une raison','Justifier le lien','Tester par objection'])),
 ('Définir avec précision',p('Dire que la liberté est « faire ce que l’on veut » laisse ouverte la question des désirs contradictoires. On peut distinguer la liberté de choix, la possibilité concrète d’agir, et la protection par des droits. Ces distinctions permettent de discuter plutôt que de parler de choses différentes sous le même mot.')),
 ('Détecter des raisonnements faibles',table(['Raisonnement','Difficulté'],[['« Tous le disent, donc c’est vrai »','Popularité et vérité ne sont pas identiques.'],['« Il s’est trompé hier, donc tout ce qu’il dit est faux »','Attaque de la personne et généralisation.'],['« Soit tu es d’accord avec moi, soit tu es contre la justice »','Faux dilemme.']]))],
p('Thèse : la coopération facilite certains apprentissages. Argument : un camarade peut expliquer autrement une notion difficile. Exemple : deux élèves confrontent leurs méthodes de lecture. Objection : une coopération sans contribution de chacun peut entretenir la dépendance. Réponse : organiser une participation active puis vérifier individuellement la compréhension.'),
['Écrire une thèse en une phrase.','Introduire une raison par « parce que ».','Vérifier le lien logique et les prémisses.','Chercher une objection sérieuse et y répondre.'],
['Ne pas utiliser un seul exemple pour prétendre prouver une proposition universelle.','Ne pas confondre explication d’un fait et justification d’une règle.','Ne pas répéter plusieurs fois la même idée sous d’autres mots.'],
[('Repère la thèse et la raison : « Nous devons écouter les autres parce que leur expérience peut révéler nos erreurs. »',
  p('Thèse : il faut écouter les autres. Argument : leurs expériences peuvent mettre au jour nos erreurs. La raison ne signifie pas qu’il faut accepter automatiquement leur opinion.')),
 ('Fais une distinction entre savoir et croire.',
  p('Croire consiste à tenir une affirmation pour vraie. Savoir, au sens épistémique usuel, suppose une vérité et une justification suffisante, même si les théories philosophiques divergent sur les conditions exactes du savoir.')),
 ('Évalue : « Deux camarades ont oublié leur devoir, donc toute la classe est irresponsable. »',
  p('La conclusion dépasse les deux observations. C’est une généralisation hâtive. Il faudrait une enquête plus large et un critère d’irresponsabilité.')),
 ('Propose une objection : « Il suffit d’être informé pour agir correctement. »',
  p('On peut savoir qu’une action est mauvaise et la choisir malgré tout par intérêt ou habitude. L’information est importante, mais le jugement, la volonté et les circonstances jouent aussi un rôle.')),
 ('Sujet type : « L’entraide empêche-t-elle l’autonomie ? » Construis thèse, argument, objection et réponse.',
  p('Thèse possible : une entraide bien organisée renforce souvent l’autonomie. Argument : elle apporte des outils que l’élève pourra ensuite utiliser seul. Objection : si l’on fait entièrement le travail à sa place, la dépendance augmente. Réponse : l’aide doit être graduée, puis retirée lorsque l’élève maîtrise la démarche.'))]),
mk('problematique','Passer du sujet à une problématique',
['La problématique est une difficulté raisonnée, non une simple répétition du sujet.',
 'Clarifier termes et présupposés, puis faire apparaître des raisons en tension.',
 'La réponse doit annoncer les conditions, limites ou distinctions qui permettront de dépasser la difficulté.'],
[['Sujet','Peut-on être libre tout en obéissant ?'],['Évidence initiale','Obéir semble limiter nos choix.'],['Raison opposée','Une loi juste peut protéger nos libertés.'],['Problématique','À quelles conditions une règle est-elle compatible avec la liberté ?']],
['Présupposé : idée admise implicitement par la formulation d’une question.',
 'Paradoxe : rapprochement d’idées qui semblent contradictoires.',
 'Enjeu : ce que l’analyse permet de comprendre ou de décider.',
 'Problématique : articulation intelligible d’une difficulté et d’une question directrice.'],
[('Les termes de la question',p('Dans « Peut-on être libre tout en obéissant ? », peut-on interroge une possibilité ou une compatibilité ; libre peut renvoyer à l’absence de contrainte ou à l’autonomie ; obéir signifie suivre une règle ou une injonction. La difficulté naît lorsque l’on distingue obéir à la force et suivre volontairement une règle justifiée.')),
 ('Mettre au jour la tension',flow(['Définir les termes','Formuler une réponse intuitive','Construire une difficulté opposée','Poser la question directrice'])+p('Le problème est d’expliquer comment certaines règles limitent nos actions immédiates, mais peuvent rendre possible l’exercice d’une liberté commune.')),
 ('Repère d’auteur',p('Jean-Jacques Rousseau (1712–1778), Du contrat social (1762), livre I, chapitre 1, ouvre la réflexion sur la liberté et les formes de dépendance en écrivant :')+passage('L’homme est né libre, et partout il est dans les fers.')+p('Le contraste soulève une question de légitimité politique ; Rousseau ne cherche pas seulement à expliquer l’existence des contraintes.'))],
p('Sujet différent : « Être heureux, est-ce satisfaire tous ses désirs ? » Première idée : obtenir ce que l’on désire procure du plaisir. Difficulté : certains désirs se contredisent ou se renouvellent sans fin. Problématique possible : le bonheur repose-t-il sur la satisfaction de nos désirs ou suppose-t-il de les examiner et de les ordonner ?'),
['Souligner notions et verbes interrogatifs.','Suggérer deux réponses raisonnables en tension.','Expliquer pourquoi aucune réponse immédiate ne suffit.','Formuler une question de fond que le développement résoudra.'],
['Ne pas transformer simplement « peut-on » en « est-il possible ».','Éviter une opposition caricaturale entre une réponse évidente et une réponse absurde.','Une liste de cinq questions n’est pas automatiquement une problématique.'],
[('Dans « Faut-il toujours dire la vérité ? », distingue les deux mots décisifs.',
  p('« Faut-il » évoque une obligation morale ; « toujours » introduit une exigence sans exception. La vérité doit elle-même être distinguée de la sincérité.')),
 ('Formule deux idées en tension pour « Le travail rend-il libre ? »',
  p('Le travail peut développer des compétences et l’indépendance économique. Mais des formes de travail imposées ou abusives peuvent restreindre le choix.')),
 ('Problématise « Peut-on apprendre sans se tromper ? »',
  p('Si apprendre suppose d’acquérir des connaissances fiables, l’erreur peut sembler l’empêcher. Mais identifier et corriger une erreur peut être précisément un apprentissage. Quelle place accorder à l’erreur dans l’acquisition du savoir ?')),
 ('Explique ce que le contraste de Rousseau soulève comme question.',
  p('La liberté initiale contraste avec les dépendances sociales et politiques. On peut demander à quelles conditions une autorité ou une règle collective est légitime, plutôt que seulement imposée par la force.')),
 ('Sujet type : « La technique nous rend-elle indépendants ? » Rédige une problématique en quatre phrases.',
  p('La technique élargit notre capacité d’action, comme le transport ou les moyens de communication. Pourtant, elle peut rendre nos activités dépendantes d’outils, de réseaux ou de personnes qui les maîtrisent. Il ne suffit donc pas d’opposer progrès et dépendance. À quelles conditions les techniques favorisent-elles une autonomie réelle ?'))],
extra=f'<a href="{ROUSSEAU}">Rousseau, Du contrat social, I, 1, édition Beaulavon 1903</a> (court extrait).'),
mk('lecture-texte','Lire et expliquer un texte philosophique',
['Le thème désigne ce dont parle le texte ; la thèse est la position défendue.',
 'Le problème est la difficulté à laquelle la thèse répond.',
 'L’explication montre la progression logique et précise les concepts au lieu de paraphraser.',
 'Une objection éventuelle n’a de valeur qu’après avoir compris l’argument de l’auteur.'],
[['Thème','Vérité, jugement, liberté, etc.'],['Problème','Question qui rend nécessaire une réflexion.'],['Thèse','Réponse principale défendue.'],['Argument','Raison avancée à son appui.'],['Mouvement','Étape logique du passage.']],
['Paraphrase : redire une idée avec d’autres mots sans l’éclairer.',
 'Connecteur : mot qui marque un rapport logique (mais, donc, car, pourtant).',
 'Enjeu : importance théorique ou pratique de la thèse.',
 'Interprétation : compréhension fondée sur les éléments du texte, non invention.'],
[('Lire plusieurs fois',flow(['Identifier le sujet','Trouver la difficulté','Repérer la thèse','Suivre les arguments','Expliquer un concept'])+p('Lire d’abord sans interrompre le sens général. À la deuxième lecture, marquer les connecteurs et les termes récurrents. À la troisième, repérer la question et la progression.')),
 ('Texte original d’entraînement',passage('On peut avoir raison sans savoir pourquoi. Celui qui répète une réponse correcte sans en comprendre la justification rencontre souvent une difficulté dès que les circonstances changent. Au contraire, celui qui a examiné les raisons de sa réponse est mieux préparé à la rectifier. Apprendre ne consiste donc pas seulement à mémoriser des résultats, mais à acquérir la capacité de les éprouver.')),
 ('Repère d’auteur',p('Descartes, Discours de la méthode (1637), première partie, écrit :')+passage('Le bon sens est la chose du monde la mieux partagée.')+p('Dans la suite du passage, Descartes distingue la faculté de juger et la manière dont on conduit cette faculté. Ce n’est pas dire que toutes les opinions se valent ou que toutes les personnes possèdent les mêmes connaissances.'))],
p('Pour le texte original, le thème est l’apprentissage raisonné. Le problème est la différence entre disposer d’une bonne réponse et la comprendre. La première phrase introduit le paradoxe ; les deux suivantes opposent répétition et examen ; « donc » conduit à la thèse finale. « Éprouver » signifie ici mettre les raisons à l’épreuve, et non simplement ressentir une émotion.'),
['Délimiter le passage et reconnaître le thème.','Écrire le problème sous forme de question.','Identifier la thèse sans la confondre avec un exemple.','Commenter deux ou trois étapes à l’aide de mots du texte.'],
['Ne pas attribuer à Descartes le texte original d’entraînement.','Ne pas expliquer une citation isolée comme s’il s’agissait de toute une doctrine.','Ne pas commencer par une opinion personnelle qui remplace l’analyse.'],
[('Quel est le thème du texte original ?',
  p('L’apprentissage et la compréhension raisonnée des réponses, par opposition à une mémorisation sans justification.')),
 ('Quelle est la difficulté de la première phrase ?',
  p('Une personne peut donner une réponse correcte sans connaître les raisons qui la rendent correcte ; elle possède un résultat, mais pas nécessairement une compréhension.')),
 ('Explique le rôle du connecteur « Au contraire ». ',
  p('Il introduit l’opposition entre celui qui répète une réponse et celui qui l’examine. La seconde démarche prépare à rectifier une erreur ou à s’adapter à une nouvelle situation.')),
 ('Explique pourquoi la phrase de Descartes ne signifie pas que toutes les opinions sont vraies.',
  p('Dans le contexte du Discours, le bon sens désigne la capacité de juger. Une capacité commune ne garantit pas que son exercice soit toujours correct ; la méthode importe.')),
 ('Sujet type : rédige un paragraphe expliquant la dernière phrase du texte original, puis propose une limite.',
  p('Selon le texte, apprendre exige de connaître les raisons qui soutiennent un résultat, car elles permettent de le vérifier dans une situation nouvelle. La mémorisation n’est pas rejetée : elle peut fournir des connaissances nécessaires, mais elle devient insuffisante lorsqu’elle remplace le raisonnement. Limite possible : certaines connaissances de base doivent être mémorisées avant de pouvoir être examinées.'))],
extra=f'<a href="{DESCARTES}">Descartes, Discours de la méthode, I, édition Cousin 1824</a> (court extrait).'),
mk('dissertation','Initiation à la dissertation',
['Une dissertation est une réponse argumentée à une question, organisée selon une difficulté réelle.',
 'L’introduction définit le problème et oriente l’étude ; le développement justifie et examine les idées ; la conclusion répond.',
 'Un plan ne doit pas être imposé mécaniquement : il découle de la question et des distinctions nécessaires.',
 'Chaque paragraphe défend une proposition par des raisons et, lorsque c’est utile, un exemple.'],
[['Introduction','Situation ou difficulté pertinente, termes, problématique, orientation.'],['Développement','Arguments organisés, objections, transitions.'],['Conclusion','Bilan raisonné et réponse explicite.'],['Paragraphe','Idée + justification + mise à l’épreuve + lien au problème.']],
['Transition : phrase qui justifie le passage d’une étape de la réflexion à la suivante.',
 'Plan : progression organisée de l’argumentation.',
 'Nuance : précision des limites ou conditions d’une affirmation.',
 'Exemple pertinent : cas concret qui éclaire exactement l’idée examinée.'],
[('Analyser le sujet avant de rédiger',flow(['Définir les notions','Faire apparaître la tension','Organiser les arguments','Rédiger et vérifier'])+p('Un plan en deux ou trois mouvements peut convenir selon la question ; le nombre de parties seul ne garantit pas la qualité de l’argumentation.')),
 ('Structurer un paragraphe',p('Commencer par une idée directement liée au problème. La justifier avec une raison explicite. Éprouver cette raison par un exemple ou une objection et expliquer son intérêt. Terminer en montrant le lien avec la problématique.')),
 ('Sujet guidé : Le dialogue permet-il toujours de résoudre un désaccord ?',p('Une discussion peut clarifier ce que chacun pense et mettre à l’épreuve les raisons avancées. Mais un désaccord peut persister en raison de valeurs différentes, d’intérêts incompatibles ou de conditions de discussion insuffisantes. Il faut donc distinguer résolution du désaccord, compréhension mutuelle et compromis.')+table(['Mouvement','Idée','Appui'],[['1','Le dialogue peut corriger un malentendu.','Reformuler les positions et vérifier les informations.'],['2','Le dialogue ne garantit pas l’accord.','Des intérêts ou valeurs divergent durablement.'],['3','Un désaccord compris peut être géré.','Respect, règles équitables, compromis ou constat raisonné.']]))],
p('<strong>Introduction modèle :</strong> Dans une classe, deux élèves peuvent être en désaccord sur la manière de répartir le travail. La discussion permet souvent d’identifier la difficulté, mais elle ne garantit pas que leurs intérêts deviennent compatibles. Le dialogue doit-il donc être jugé à sa capacité d’obtenir un accord, ou à sa capacité de rendre le désaccord compréhensible et traitable ? Nous examinerons ses ressources, ses limites puis les conditions d’un échange utile.')+
p('<strong>Conclusion modèle :</strong> Le dialogue n’assure pas une résolution systématique, car les désaccords peuvent dépasser les malentendus. Cependant, s’il est sincère et équitable, il aide à corriger les erreurs et à construire un compromis ou un désaccord mieux compris.'),
['Préparer un brouillon avec les termes et le problème.','Vérifier que chaque partie répond à une difficulté distincte.','Rédiger des transitions et une conclusion explicite.','Relire : chaque exemple soutient-il vraiment l’argument ?'],
['Ne pas réciter des cours sans les relier au sujet.','Ne pas utiliser systématiquement « thèse-antithèse-synthèse » sans progression réelle.','Ne pas conclure par « chacun a son avis » si la question appelle une réponse raisonnée.'],
[('Pour « Le savoir est-il un pouvoir ? », définis les deux notions principales.',
  p('Le savoir désigne ici des connaissances justifiées ; le pouvoir, une capacité d’agir, d’influencer ou de décider. Les sens sont à préciser selon les situations.')),
 ('Construis une problématique pour « La loi limite-t-elle nécessairement la liberté ? »',
  p('La loi limite effectivement certaines actions ; mais elle peut protéger les droits de chacun. À quelles conditions la limitation juridique d’une action permet-elle l’exercice d’une liberté commune plutôt que l’obéissance à une contrainte arbitraire ?')),
 ('Améliore cet argument : « Le dialogue est bon parce qu’il est utile. »',
  p('Le dialogue peut permettre de découvrir une information ignorée et de corriger un malentendu. Par exemple, deux élèves qui se croient mutuellement responsables d’un oubli comprennent, en comparant les faits, qu’une consigne était ambiguë. La raison de son utilité est ainsi précisée.')),
 ('Rédige une transition entre deux idées : « le dialogue clarifie les opinions » et « il ne résout pas tous les conflits ». ',
  p('Clarifier les positions rend parfois l’accord possible. Toutefois, comprendre les raisons de l’autre ne signifie pas nécessairement partager ses intérêts ou ses valeurs : il faut donc examiner les situations où la discussion ne suffit pas à supprimer le désaccord.')),
 ('Sujet type : « Être indépendant, est-ce ne dépendre de personne ? » Donne un plan argumenté et une conclusion.',
  p('<strong>Problème :</strong> si l’indépendance suppose de ne pas subir le pouvoir d’autrui, nos vies reposent pourtant sur des échanges et des relations. <strong>I.</strong> L’indépendance exige une capacité de choix et de jugement qui limite la domination. <strong>II.</strong> Une absence totale de dépendance semble irréalisable, puisque le savoir, le travail et les besoins matériels reposent sur des relations. <strong>III.</strong> Il faut distinguer dépendance subie et coopération choisie ou encadrée. <strong>Conclusion :</strong> être indépendant ne signifie pas vivre sans les autres, mais pouvoir agir et juger sans être soumis arbitrairement à leur volonté.'))]),
mk('ethique-culture','Discuter les valeurs, l’éthique et la culture',
['Une question éthique interroge les raisons de juger une action juste, bonne ou acceptable.',
 'Un fait culturel est une pratique ou une valeur transmise ; sa description ne suffit pas à justifier moralement une action.',
 'Comprendre une pratique exige de considérer son contexte, sans interdire de discuter ses effets ou ses raisons.',
 'Une discussion respectueuse distingue personnes, idées, actes et conséquences.'],
[['Fait','Cette pratique existe dans un groupe.'],['Norme','Cette pratique doit être suivie.'],['Principe','Chacun mérite d’être écouté et traité avec dignité.'],['Critère','La règle respecte-t-elle les personnes et évite-t-elle un tort injustifié ?']],
['Éthique : réflexion raisonnée sur la conduite et les valeurs.',
 'Norme : règle ou attente qui guide les comportements.',
 'Culture : pratiques, savoirs, valeurs et formes d’expression transmis et transformés.',
 'Respect : reconnaissance de la dignité d’une personne, distincte de l’accord avec toutes ses idées.',
 'Responsabilité : capacité de répondre raisonnablement de ses actes et de leurs conséquences.'],
[('Comparer sans réduire',p('Une classe qui organise une journée culturelle peut accueillir des élèves de différentes langues et régions. Comprendre les pratiques suppose de demander leur signification et d’écouter ceux qui les connaissent. La diversité des pratiques ne dispense pas de discuter les effets d’une règle, sa finalité et la liberté des personnes concernées.')),
 ('Du fait à la norme',p('Dire « cela se fait » ne prouve pas automatiquement « cela doit se faire ». À l’inverse, une pratique inhabituelle n’est pas mauvaise du seul fait qu’elle est nouvelle. On examine la justification, le contexte, les personnes concernées et les conséquences.')+flow(['Décrire le fait','Identifier les valeurs','Examiner les effets','Écouter les objections','Justifier une décision'])),
 ('Délibérer',p('Cas fictif : un groupe de travail veut choisir une seule langue pour préparer une présentation. Certains avancent l’efficacité, d’autres craignent une exclusion. Une réponse peut distinguer la langue de rédaction finale et les langues utilisées pendant la préparation pour permettre à chacun de participer.'))],
p('Sujet : faut-il partager une information sur un camarade parce qu’elle intéresse tout le monde ? Une première raison serait le désir d’informer. Toutefois, il faut distinguer curiosité, information utile et respect de la vie privée. Une réponse proportionnée examine la nécessité, la véracité, le consentement et les effets prévisibles de la diffusion.'),
['Décrire la situation sans caricaturer une culture ou un groupe.','Nommer les personnes, valeurs et effets concernés.','Comparer les raisons de plusieurs décisions possibles.','Préciser les limites et la condition d’une décision acceptable.'],
['Ne pas confondre respecter une personne et approuver chacune de ses actions.','Ne pas généraliser à toute une culture à partir d’un seul témoignage.','Ne pas déclarer une pratique bonne ou mauvaise seulement parce qu’elle est ancienne ou nouvelle.'],
[('Distingue fait et norme : « les membres de cette association s’entraident » ; « les membres doivent toujours s’entraider ». ',
  p('La première phrase décrit une pratique ; la seconde pose une obligation. Il faut justifier la portée et les limites de cette obligation.')),
 ('Propose une règle juste pour partager la parole entre élèves.',
  p('Exemple : chaque élève dispose d’un temps initial égal, avec possibilité d’ajustement pour permettre à une personne qui rencontre une difficulté de s’exprimer. La règle combine égalité et participation effective.')),
 ('Quel est le problème de cette affirmation : « Un groupe fait autrement que le mien, donc il agit mal » ?',
  p('La différence est utilisée comme preuve de faute. Il s’agit d’un jugement non justifié. Il faut comprendre le contexte et examiner les raisons et conséquences plutôt que juger sur la seule différence.')),
 ('Sujet type discussion : « Faut-il informer toute la classe d’une rumeur ? » Donne un argument, une objection et une réponse.',
  p('On pourrait vouloir protéger les camarades d’une information importante. Mais une rumeur non vérifiée peut porter injustement atteinte à une personne. Il faut d’abord établir les faits, examiner la nécessité d’en parler et, en cas de problème réel, s’adresser de manière appropriée à un responsable.')),
 ('Sujet type : « Le respect de la diversité empêche-t-il toute critique ? » Rédige une réponse argumentée.',
  p('Le respect de la diversité invite à écouter les personnes et à comprendre leurs pratiques, ce qui évite les jugements hâtifs. Il n’interdit pas toute critique : des actes et règles peuvent être examinés au regard de leurs effets, des droits et de leur justification. Une critique respectueuse porte sur des raisons précises et non sur la valeur des personnes ou des groupes.'))]),
]
