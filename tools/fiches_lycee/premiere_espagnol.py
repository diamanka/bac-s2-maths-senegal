# -*- coding: utf-8 -*-
"""Espagnol Première : parcours de révision construit à partir des thèmes de la CNE/IGEN
(octobre 2006) documentés par Cheikh Guèye et corroborés par des PHARES.
Ce n'est pas une reproduction du programme national ni une séquence réglementaire.
Les textes, exemples et exercices sont originaux; aucun texte officiel d'épreuve recopié.
Public : L1/L2 et élèves scientifiques qui suivent effectivement cette langue; le
catalogue du site la propose en S2, pas en S1. Les deux heures en S contre trois en
L sont documentées par Guèye (2012, p.61), pas une distinction nationale S1/S2.
"""
from html import escape
from .modele import fig, dt, hl

SRC = ('Référentiel secondaire documenté par Cheikh Guèye, '
       '<a href="https://ojsspdc.ulpgc.es/ojs/index.php/ElGuiniguada/article/download/280/257/#page=13">'
       'El Guiniguada, 21 (2012), p.59–61</a>, qui cite le programme CNE/IGEN d’octobre 2006. '
       'Progressions de Première : '
       '<a href="https://fastef.ucad.sn/liens/LIEN32/liens32_article12.pdf#page=9">tableau 4, p.217, CRFPE (2019), revue FASTEF/UCAD (2021)</a> ; '
       '<a href="https://fr.scribd.com/document/883082239/FASCICULE-ESPAGNOL-PREMIERES-1">fascicule CRFPE-Kaolack 2020–21 (copie web)</a> ; '
       '<a href="https://fr.scribd.com/document/962337612/PHar-Esp-1iereL-2022-2023-Kolda">PHARES Kolda 2022–23 (copie web)</a>. '
       'Le PDF national intégral et une éventuelle actualisation postérieure n’ont pas été retrouvés. '
       'Ordre, découpages, textes et exercices proposés par le site, non officiels. '
       'Pour les élèves de L1/L2 et de S2 ayant choisi l’espagnol ; adapter le volume à la série et à la progression du professeur.')
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#ffd2aa}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")
# 6 dossiers Espagne, 4 dossiers Amérique latine, 2 ateliers; subdivisions pédagogiques.
D = [
dict(id="siglo-oro", title="El Siglo de Oro", ico="📚",
focus="Le récit littéraire, l’apocope et les temps du passé",
ret=["Situer le Siècle d’or dans le développement des arts et des lettres espagnoles (XVIe–XVIIe siècles).","Reconnaître le regard ironique d’un narrateur et distinguer le réel de l’imaginaire.","Raconter au passé en choisissant entre imparfait de description et prétérit d’action."],
voc=["el caballero — le chevalier","la imprenta — l’imprimerie","la obra — l’œuvre","la realidad — la réalité","el narrador — le narrateur","el desengaño — la désillusion"],
context="Miguel de Cervantes (Don Quijote, 1605 et 1615) met en scène un homme qui lit le monde à travers ses romans de chevalerie ; l’écart entre ses rêves et les observations de Sancho ouvre une lecture humoristique. Autres repères : théâtre de Lope de Vega et Calderón, poésie baroque. Ces auteurs sont proposés comme repères, non comme bibliographie obligatoire.",
source="https://cvc.cervantes.es/literatura/clasicos/quijote/introduccion/bibliografia/bibliografia.htm",
slabel="Bibliographie de Don Quijote (Instituto Cervantes)",
rule="El imperfecto describe hábitos o el fondo: <i>El pueblo era tranquilo</i>. El pretérito indefinido cuenta un hecho terminado: <i>Un viajero llegó ayer</i>. Apócope delante de un nombre: <i>un buen amigo, el primer capítulo, una gran obra</i> (pero <i>una buena amiga</i>).",
text="En una biblioteca de Castilla, Inés abrió un libro de Cervantes. Un personaje confundía la realidad con sus sueños. Inés sonrió porque el relato mostraba dos maneras de interpretar el mundo. Su compañero Pablo pensaba que el personaje era ingenuo; ella opinaba que también tenía ideales generosos. Los dos decidieron comparar los hechos del relato con las palabras del narrador.",
graph=[("Siglos XVI–XVII","Renacimiento y Barroco"),("1605 y 1615","Don Quijote"),("Lectura","Realidad frente a ideal")],
method="Repère les personnages, les faits et les jugements ; cite un mot du texte original pédagogique pour justifier une interprétation, sans confondre auteur et narrateur.",
ex=[("¿Qué comparan Inés y Pablo al final?","Comparan los hechos del relato y las palabras del narrador."),("Completa: Mientras el pueblo ___ (estar) tranquilo, Inés ___ (abrir) un libro.","estaba; abrió."),("Elige: un (bueno/buen) libro; una (buena/buen) amiga; el (primero/primer) capítulo.","buen; buena; primer."),("¿Por qué Pablo e Inés no tienen exactamente la misma opinión?","Pablo destaca la ingenuidad; Inés ve también unos ideales generosos."),("Escribe cuatro frases sobre un personaje que confunde sus sueños con el mundo real.","Ejemplo: Lucía leía cuentos cada noche. Un día encontró una llave. Pensó que abría un castillo, pero era la llave del jardín. Su amigo le explicó la realidad.")]),
dict(id="invasion-napoleonica", title="La invasión napoleónica", ico="🏛️",
focus="Le récit historique, l’opinion et la phrase conditionnelle",
ret=["Distinguer occupation napoléonienne, résistance espagnole et Constitution de Cadix.","Comprendre une chronologie et exprimer les causes et les conséquences.","Employer le conditionnel et les hypothèses dans une discussion."],
voc=["la invasión — l’invasion","la resistencia — la résistance","la monarquía — la monarchie","la soberanía — la souveraineté","la constitución — la constitution","la libertad — la liberté"],
context="Le Congrès des députés situe la guerre d’Indépendance espagnole entre 1808 et 1814. Les Cortes réunies à Cadix adoptent une Constitution le 19 mars 1812. Il faut distinguer la résistance à une occupation et la discussion sur l’organisation politique.",
source="https://constitucion.congreso.es/w/constituci%C3%B3n-de-1812", slabel="Congreso de los Diputados, Constitution de 1812",
rule="Condición posible: <i>Si leemos el documento, entenderemos el debate</i>. Hipótesis irreal o poco probable: <i>Si yo viviera en aquella época, buscaría información</i>. Después de <i>si</i> condicional no se usa el futuro o el condicional en estos modelos.",
text="En clase, los alumnos prepararon una exposición sobre el período napoleónico. Primero ordenaron los acontecimientos entre 1808 y 1814. Después discutieron por qué una constitución podía cambiar la relación entre el Estado y sus ciudadanos. El profesor recordó que no todas las personas defendían las mismas ideas. «Si leemos opiniones diferentes, comprenderemos mejor la época», dijo.",
graph=[("1808","Comienza el conflicto"),("1812","Constitución de Cádiz"),("1814","Fin de la guerra")],
method="Construis une frise, puis distingue trois réponses : que s’est-il passé, pourquoi, avec quelles conséquences ?",
ex=[("¿Qué actividad preparan los alumnos?","Una exposición sobre el período napoleónico."),("Ordena 1812, 1814, 1808.","1808 → 1812 → 1814."),("Completa: Si estudiamos otros documentos, ___ (comprender) el contexto.","comprenderemos."),("Completa: Si tuviera tiempo, ___ (leer) el texto de 1812.","leería."),("En cuatro líneas, explica por qué conviene comparar documentos históricos.","Ejemplo: Cada fuente refleja un punto de vista. Una cronología ayuda a situar los hechos. Comparar varias fuentes permite detectar diferencias. No debemos confundir opiniones con hechos.")]),
dict(id="1898", title="1898: crisis y reflexión", ico="📰",
focus="Contexte historique, démonstratifs et style direct/indirect",
ret=["Comprendre la portée de la crise de 1898 dans l’Espagne de la fin du XIXe siècle.","Associer les débats sur le pays à une réflexion littéraire, sans réduire tous les écrivains à une opinion identique.","Rapporter une déclaration au discours indirect en observant les temps."],
voc=["la crisis — la crise","la pérdida — la perte","el tratado — le traité","la renovación — le renouvellement","la prensa — la presse","el paisaje — le paysage"],
context="Le traité de Paris du 10 décembre 1898 marque la fin de la guerre entre Espagne et États-Unis. Cuba cesse d’être espagnole ; Porto Rico et les Philippines changent de souveraineté. La crise de 1898 est un repère de la réflexion sur l’identité nationale, souvent rapprochée d’écrivains tels Unamuno et Machado (sans les présenter comme un mouvement uniforme).",
source="https://guides.loc.gov/world-of-1898/treaty-of-paris", slabel="Bibliothèque du Congrès, traité de Paris de 1898",
rule="Discurso directo: <i>La periodista dijo: «Es una crisis»</i>. Indirecto, con verbo introductorio pasado: <i>La periodista dijo que era una crisis</i>. Pregunta indirecta: <i>Preguntó si había cambios</i>. Demostrativos: <i>este texto, esa noticia, aquella época</i> ; los demostrativos normalmente no llevan tilde.",
text="Un club de lectura compara dos noticias escritas desde perspectivas distintas sobre la crisis de 1898. Una noticia insiste en los cambios políticos; otra describe el debate cultural. La profesora dice: «Una crisis puede provocar nuevas preguntas». Ayer pidió a los alumnos que escribieran una comparación y que distinguieran las informaciones de los juicios personales.",
graph=[("Acontecimiento","Cambio político"),("Debate público","Identidad y futuro"),("Lectura crítica","Hecho y opinión")],
method="Dans un compte rendu, précise le locuteur puis reformule le propos. Les pronoms, les repères temporels et les démonstratifs peuvent devoir changer.",
ex=[("¿Qué diferencia hay entre las dos noticias?","Una insiste en los cambios políticos; otra describe el debate cultural."),("Pasa al indirecto: La profesora dijo: «Es importante» (situación pasada).","La profesora dijo que era importante."),("Elige: ___ época (muy lejana: este/esa/aquella).","aquella."),("Pasa al indirecto: Preguntó: «¿Hay cambios?»","Preguntó si había cambios."),("Redacta tres frases que distingan un hecho histórico, una opinión y una pregunta.","Ejemplo: El tratado se firmó en 1898. Creo que el cambio fue importante. ¿Qué pensaban los lectores de la época?")]),
dict(id="1898-1936", title="De 1898 a 1936: sociedad y ciudadanía", ico="⚖️",
focus="Réformes politiques, concordance des temps, concession",
ret=["Replacer la Seconde République dans la période 1898–1936, sans confondre son début (1931) et la rupture de 1936.","Lire un document sur les droits politiques et l’éducation dans son contexte.","Exprimer une concession et employer le subjonctif après un souhait au passé."],
voc=["la república — la république","el voto — le vote","la ciudadanía — la citoyenneté","la reforma — la réforme","el derecho — le droit","la igualdad — l’égalité"],
context="La Seconde République est proclamée le 14 avril 1931. Les débats constitutionnels portent notamment sur la représentation et les droits des citoyens. Clara Campoamor constitue un repère utile pour étudier le suffrage féminin. La guerre civile débute en 1936 ; elle n’est pas étudiée ici comme thème détaillé.",
source="https://www.congreso.es/es/cem/iirepesp", slabel="Congreso de los Diputados, II República Española",
rule="Concesión con indicativo si el hecho se presenta como constatado: <i>Aunque no todos están de acuerdo, se abre el debate</i>. Con subjuntivo si es hipotético: <i>Aunque no estén de acuerdo, escucharemos</i>. Deseo anterior: <i>Querían que todos participaran</i>.",
text="En un taller sobre ciudadanía, una alumna presenta una imagen de las Cortes españolas de 1931. Explica que estudiar los debates permite comprender el significado del derecho al voto. Su compañero añade que las reformas no producen los mismos efectos para todas las personas. Los jóvenes comparan dos opiniones, y eligen un argumento para defender la participación ciudadana.",
graph=[("1898","Crisis y debates"),("1931","Segunda República"),("1936","Ruptura del período")],
method="Pour analyser une réforme, distingue la règle, les personnes concernées, ses limites et le contexte historique.",
ex=[("¿Por qué estudian los debates de las Cortes?","Para comprender el significado del derecho al voto."),("Pasa al pasado: Quieren que todos participen.","Querían que todos participaran/participasen."),("Completa (hipótesis): Aunque no ___ (estar) de acuerdo, vamos a escuchar argumentos.","estén."),("Completa (hecho constatado): Aunque la reforma ___ (ser) importante, plantea dificultades.","es."),("Da dos razones para estudiar un debate histórico y una limitación.","Ejemplo: Permite conocer opiniones y comprender decisiones. Sin embargo, un único debate no representa a toda la sociedad.")]),
dict(id="juventud-formacion", title="La juventud: formación y empleo", ico="🎓",
focus="Projets personnels, souhaits, apprentissage et emploi",
ret=["Évoquer la formation, le travail et les projets des jeunes sans généraliser à partir d’un exemple.","Exprimer le désir, le conseil et les préférences.","Distinguer l’infinitif et le subjonctif dans l’expression de volonté."],
voc=["la beca — la bourse","la formación — la formation","el aprendizaje — l’apprentissage","el desempleo — le chômage","el oficio — le métier","la oportunidad — l’occasion"],
context="Le programme demande d’aborder plusieurs réalités de la jeunesse espagnole. Ici le thème est travaillé par une situation fictive centrée sur la formation et la recherche d’un premier emploi.",
rule="Mismo sujeto: <i>Quiero aprender un oficio</i>. Sujetos diferentes: <i>Quiero que mi amigo aprenda un oficio</i>. Consejo: <i>Deberías preparar tu entrevista</i>. Preferencia: <i>Prefiero estudiar cerca de casa</i>.",
text="Nuria termina el instituto y se interesa por una formación profesional. Le gustaría aprender diseño gráfico, pero todavía compara varias opciones. Su vecino está buscando un primer empleo y le aconseja preparar un currículum. Juntos visitan una feria de formación y preguntan por las becas. Quieren adquirir nuevas competencias sin dejar de apoyar a sus familias.",
graph=[("Intereses","¿Qué quiero aprender?"),("Opciones","Formación y becas"),("Acción","Preparar un proyecto")],
method="Pour présenter un projet oral, indique l’objectif, deux raisons, puis un moyen concret de le réaliser.",
ex=[("¿Qué quiere aprender Nuria?","Le gustaría aprender diseño gráfico."),("Completa: Quiero ___ (aprender); quiero que ella ___ (aprender).","aprender; aprenda."),("Da un consejo con deberías.","Ejemplo: Deberías preparar un currículum claro."),("¿Por qué visitan una feria?","Para informarse sobre opciones de formación y becas."),("Presenta un proyecto de formación en cuatro frases.","Ejemplo: Quiero formarme como técnico. Me interesa reparar objetos. Voy a comparar cursos. Espero que mi familia pueda acompañarme.")]),
dict(id="juventud-bienestar", title="La juventud: convivencia y bienestar", ico="🤝",
focus="Tournures affectives, conseil, expression d’opinion",
ret=["Décrire les difficultés de la vie quotidienne des jeunes et proposer un dialogue constructif.","Utiliser les tournures affectives avec gustar, preocupar, interesar et les pronoms indirects.","Exprimer l’accord ou le désaccord avec courtoisie."],
voc=["la convivencia — la vie en commun","el apoyo — le soutien","la presión — la pression","el descanso — le repos","la amistad — l’amitié","el temor — la crainte"],
context="Le thème jeunesse offre un espace d’expression des préoccupations des adolescents. Le cas pédagogique est fictif ; toute situation individuelle de santé doit être orientée vers un adulte ou un professionnel compétent.",
rule="<i>Me gusta el deporte / me gustan los libros</i>: el verbo concuerda con lo que gusta. <i>Me preocupa la situación / me preocupan las dificultades</i>. <i>Estoy de acuerdo con…, no comparto esa opinión, porque…</i>. <i>Ojalá podamos dialogar</i> expresa deseo.",
text="En un centro juvenil, los estudiantes organizan una reunión. A Ana le preocupa la presión que algunos compañeros sienten antes de los exámenes. A Diego le gustan las actividades deportivas, pero prefiere que sean voluntarias. La coordinadora propone abrir un espacio de conversación y escuchar a quienes necesitan apoyo. El grupo decide crear un calendario equilibrado de actividades y tiempo libre.",
graph=[("Escuchar","Identificar necesidades"),("Dialogar","Comparar ideas"),("Acordar","Proponer una actividad")],
method="Dans un échange : formule une préoccupation sans juger, écoute l’autre, propose une solution, puis résume l’accord.",
ex=[("¿Qué preocupa a Ana?","La presión que algunos compañeros sienten antes de los exámenes."),("Completa: A Diego le ___ (gustar) las actividades deportivas.","gustan."),("Completa: Ojalá ___ (poder, nosotros) dialogar.","podamos."),("Da una respuesta cortés de desacuerdo.","Ejemplo: Entiendo tu opinión, pero no la comparto porque cada persona tiene necesidades distintas."),("Redacta un mensaje breve proponiendo una actividad equilibrada.","Ejemplo: Hola a todos. Me gusta la idea de reunirnos los viernes. Podríamos reservar tiempo para conversar y descansar. Espero que todos puedan participar.")]),
dict(id="colonizacion", title="América: llegada europea y colonización", ico="🌎",
focus="Regards historiques, passé et degrés de certitude",
ret=["Situer l’arrivée de Christophe Colomb dans les Caraïbes en 1492 et reconnaître l’existence des peuples autochtones avant cette arrivée.","Distinguer rencontre, conquête et colonisation ; comparer des points de vue historiques.","Employer les indéfinis et les expressions de certitude ou de doute."],
voc=["los pueblos indígenas — les peuples autochtones","el encuentro — la rencontre","la conquista — la conquête","la colonia — la colonie","la lengua — la langue","el testimonio — le témoignage"],
context="La Bibliothèque du Congrès documente l’arrivée de Colomb à Guanahani en 1492 et la présence des Taínos. Le terme traditionnel « descubrimiento » décrit un point de vue européen et n’efface pas l’histoire des populations déjà présentes. Il est important de considérer les sources autochtones, coloniales et leurs limites.",
source="https://www.loc.gov/exhibits/exploring-the-early-americas/columbus-and-the-taino.html", slabel="Library of Congress, Columbus and the Taíno",
rule="<i>Algunos documentos describen el encuentro; otros hablan de la conquista.</i> <i>Ningún texto cuenta toda la historia.</i> Certeza afirmativa: <i>Es evidente que existían sociedades indígenas</i>. Duda: <i>No creo que una sola fuente baste</i>.",
text="Una exposición escolar presenta un mapa de los viajes europeos y otro dedicado a los pueblos que habitaban el Caribe. La guía explica que la fecha de 1492 señala una llegada europea, no el comienzo de la historia de América. Los alumnos examinan las palabras de dos testimonios y descubren que cada fuente tiene un punto de vista y un contexto diferentes.",
graph=[("Antes de 1492","Sociedades indígenas"),("1492","Llegada europea"),("Después","Conquista y colonización")],
method="Décris la source (auteur, date, public), puis son point de vue, sans supposer qu’elle représente la voix de tous les groupes concernés.",
ex=[("¿Qué señala la fecha de 1492 según la guía?","Una llegada europea al Caribe, no el comienzo de la historia de América."),("Completa: ___ texto cuenta toda la historia (ninguno antes de sustantivo masculino).","Ningún."),("Completa: No creo que una fuente ___ (bastar).","baste."),("¿Por qué se necesitan varios testimonios?","Porque reflejan contextos y puntos de vista diferentes."),("Escribe cuatro líneas explicando cómo comparar dos mapas históricos.","Ejemplo: Primero identifico la fecha. Después leo los títulos y la leyenda. Comparo los territorios representados. Finalmente, indico qué información no muestra cada mapa.")]),
dict(id="emancipacion", title="La emancipación en América Latina", ico="🕊️",
focus="Indépendances, argumentation, relatifs et corrélatifs",
ret=["Identifier les mouvements d’indépendance dans l’Amérique espagnole au début du XIXe siècle comme des processus pluriels.","Situer la Lettre de Jamaïque de Simón Bolívar (1815) comme document de perspective historique.","Relier les idées par les pronoms relatifs et les structures corrélatives."],
voc=["la emancipación — l’émancipation","la independencia — l’indépendance","la autonomía — l’autonomie","la unión — l’union","la desigualdad — l’inégalité","el movimiento — le mouvement"],
context="L’UNESCO recense la Lettre de Jamaïque du 6 septembre 1815, dans laquelle Bolívar développe sa vision politique. C’est une source située dans les mouvements d’indépendance, non un témoignage unique. Les processus d’émancipation ont varié selon les régions et les groupes sociaux.",
source="https://www.unesco.org/es/memory-world/lac/reply-south-american-gentleman-island-jamaica-letter-simon-bolivar-1815", slabel="UNESCO, Lettre de Jamaïque de Simón Bolívar",
rule="<i>El documento que leemos es una carta.</i> <i>La ciudad donde se escribió fue Kingston.</i> Correlación: <i>No solo analiza la situación, sino que también propone ideas.</i> <i>Tanto… como…</i> reúne dos elementos.",
text="Un grupo de alumnos prepara una presentación sobre la emancipación latinoamericana. Examina un documento político de 1815 y se pregunta qué futuro deseaban sus protagonistas. La profesora recuerda que la independencia de un territorio podía abrir nuevos debates sobre los derechos y la participación. Cada alumno redacta una conclusión en la que diferencia las aspiraciones de los resultados.",
graph=[("Dominación colonial","Contextos diversos"),("Emancipación","Ideas y movimientos"),("Independencia","Nuevas instituciones")],
method="Associe chaque document à une question : quelles aspirations, quels acteurs et quelles conséquences ? Distingue projet politique et fait accompli.",
ex=[("¿Qué diferencia deben establecer los alumnos?","Entre las aspiraciones y los resultados."),("Une: Leemos una carta. La carta expresa una visión política.","Leemos una carta que expresa una visión política."),("Completa: No solo habla del pasado, ___ que también imagina el futuro.","sino."),("Escribe una frase con tanto… como…","Ejemplo: Analizamos tanto las ideas como los resultados."),("En tres frases comenta por qué la independencia no termina todos los debates.","Ejemplo: La independencia permite organizar nuevas instituciones. Los derechos no se garantizan automáticamente. Es importante estudiar los cambios y las dificultades.")]),
dict(id="latam-educacion", title="América Latina actual: educación y desigualdades", ico="🏫",
focus="Comparaison, cause et conséquence — une enquête fictive",
ret=["Comparer des situations sociales à partir d’un document concret, sans déduire une réalité régionale d’un seul exemple fictif.","Exprimer la quantité, la comparaison et la cause.","Proposer une réponse argumentée à une difficulté d’accès à l’éducation."],
voc=["la desigualdad — l’inégalité","el acceso — l’accès","el transporte — le transport","el barrio — le quartier","la enseñanza — l’enseignement","la asistencia — la présence scolaire"],
context="Un des dossiers de réalités contemporaines est consacré aux questions sociales. Le support ne fournit pas de statistique réelle : il s’agit d’un cas fictif destiné à l’entraînement linguistique.",
rule="<i>Más… que, menos… que, tan… como</i>. <i>Muchos alumnos</i> pero <i>mucha distancia</i>. Causa: <i>porque, ya que</i>; consecuencia: <i>por eso, por lo tanto</i>.",
text="En dos localidades ficticias de América Latina, una asociación escolar estudia el acceso a la biblioteca. La localidad A ofrece veinte plazas de estudio y la B, treinta. Algunas familias viven lejos de la escuela y otras necesitan horarios flexibles. La asociación no concluye que una localidad sea mejor en todos los aspectos: propone avanzar con transporte, horarios adecuados y más libros.",
graph=[("A: 20 plazas","Caso ficticio"),("B: 30 plazas","Caso ficticio"),("Diferencia","10 plazas")],
method="Pour commenter des chiffres, indique l’unité et la différence chiffrée, puis une limite : le nombre de places ne mesure pas à lui seul la qualité de l’accueil.",
ex=[("¿Cuántas plazas más ofrece B?","Diez plazas más (30 − 20 = 10)."),("Completa: B ofrece ___ plazas ___ A.","más; que."),("Expresa la causa: Algunas familias viven lejos; necesitan transporte.","Necesitan transporte porque viven lejos."),("¿Qué límite tiene la comparación de plazas?","No mide por sí sola el acceso real ni la calidad de la biblioteca."),("Propón dos mejoras en cuatro frases.","Ejemplo: Hay que adaptar los horarios. Las familias deberían poder elegir. También conviene mejorar el transporte. Así más alumnos podrían participar.")]),
dict(id="latam-entorno", title="América Latina actual: entorno y comunidad", ico="🌱",
focus="Conditionnelle, concession et suffixes en contexte",
ret=["Lire un projet local portant sur l’environnement et la vie collective.","Exprimer une proposition et discuter des limites d’une action.","Identifier le rôle des diminutifs et augmentatifs sans les traduire mécaniquement."],
voc=["el entorno — l’environnement","el residuo — le déchet","el agua — l’eau","la recogida — la collecte","el huerto — le potager","la comunidad — la communauté"],
context="Second dossier des réalités contemporaines : une situation locale imaginaire donne l’occasion de discuter des besoins d’une communauté, sans attribuer des pratiques uniformes à tous les pays latino-américains.",
rule="<i>Si separamos los residuos, facilitaremos la recogida.</i> <i>Aunque sea difícil, podemos colaborar.</i> Diminutivo: <i>huerto → huertito</i> (tamaño o afecto); aumentativo: <i>casa → casona</i> (tamaño o matiz expresivo). No todos los usos son literales.",
text="En un barrio ficticio, los vecinos quieren mejorar un espacio comunitario. Algunos proponen un huerto pequeño y otros prefieren organizar la recogida de residuos. Aunque haya opiniones diferentes, todos coinciden en la necesidad de cuidar el lugar. Acuerdan reunirse cada mes, distribuir tareas voluntarias y evaluar los resultados antes de ampliar el proyecto.",
graph=[("Problema","Espacio descuidado"),("Propuestas","Huerto y recogida"),("Evaluación","Observar y mejorar")],
method="Pour un texte argumentatif, présente le problème, deux propositions, une limite et une conclusion prudente.",
ex=[("¿Qué dos propuestas aparecen en el texto?","Crear un huerto pequeño y organizar la recogida de residuos."),("Completa: Si colaboramos, ___ (mejorar) el lugar.","mejoraremos."),("Completa: Aunque ___ (haber) opiniones diferentes, podemos dialogar.","haya."),("Da un diminutivo de huerto y explica un matiz posible.","huertito; puede indicar tamaño reducido o cariño."),("Redacta una propuesta de cuatro frases que incluya una concesión.","Ejemplo: Propongo cuidar el jardín. Aunque no tengamos muchos recursos, podemos colaborar. Si repartimos las tareas, avanzaremos. Conviene verificar el resultado cada mes.")]),
dict(id="grammaire", title="Taller de gramática: tiempos, modos y estructuras", ico="🧩",
focus="Atelier transversal : temps, subjonctif, conditionnel, pronoms",
ret=["Réviser les temps de l’indicatif : présent, imparfait, prétérit, futur, passé composé et plus-que-parfait.","Maîtriser les emplois courants du subjonctif présent et imparfait, et la concordance dans les contextes étudiés.","Mobiliser les pronoms, démonstratifs, indéfinis, relatifs, apocope, conditionnelles et concession."],
voc=["el presente — le présent","el pretérito imperfecto — l’imparfait","el pretérito indefinido — le passé simple","el subjuntivo — le subjonctif","el relativo — le relatif","la apócope — l’apocope"],
context="Atelier complémentaire aux thèmes, sur les notions citées dans Guèye (2012) et les progressions CRFPE/PHARES. La grammaire se consolide en contexte plutôt que par une progression officielle de chapitres.",
rule="<p><b>Temps :</b> <i>Leo hoy; leía cada noche; leí ayer; he leído el capítulo; había leído antes de la clase; leeré mañana.</i> Le passé composé et le prétérit varient selon les usages régionaux et le contexte.</p><p><b>Modes :</b> <i>Creo que viene; no creo que venga; quería que viniera/viniese; si viniera, hablaríamos.</i> Pour les sujets différents, <i>quiero que vengas</i>.</p><p><b>Structures :</b> <i>un buen libro, ningún alumno, aquella noticia, la persona que escribe, me interesa el tema/me interesan los temas, no solo… sino también…</i>. Les pronoms compléments : <i>Leo el libro → lo leo; doy un libro a Ana → le doy un libro; se lo doy.</i></p>",
text="Un estudiante revisó su cuaderno ayer. Antes de empezar, ya había escrito una lista de dificultades. Su amiga espera que él entienda mejor los tiempos. Si tuviera una duda, preguntaría al profesor. Los dos leen un texto y practican varias maneras de reformularlo. Aunque algunos ejemplos les parezcan difíciles, siguen trabajando.",
graph=[("Indicativo","Hechos y descripción"),("Subjuntivo","Deseo, duda, hipótesis"),("Condicional","Resultado hipotético")],
method="Identifie d’abord le sens de la phrase (fait, habitude, hypothèse, désir), puis le sujet, le verbe introducteur et les repères temporels.",
ex=[("Completa: Ayer ___ (leer, yo) un texto; antes ya ___ (escribir, yo) mis notas.","leí; había escrito."),("Completa: Espero que tú ___ (venir); esperaba que tú ___ (venir).","vengas; vinieras/vinieses."),("Completa: Si ___ (tener, yo) más tiempo, ___ (leer, yo) otra novela.","tuviera/tuviese; leería."),("Sustituye ambos complementos: Doy el cuaderno a Ana.","Se lo doy. (Le + lo → se lo)."),("Corrige tres expresiones: un bueno libro, ninguno alumno, me gusta los cuentos.","un buen libro; ningún alumno; me gustan los cuentos.")]),
dict(id="methodes", title="Taller de comunicación: lectura, oral y redacción", ico="✍️",
focus="Compréhension, résumé, discours rapporté et production personnelle",
ret=["Identifier genre, source, sujet et idée principale d’un texte.","Reformuler fidèlement sans traduire mot à mot, puis exprimer une opinion argumentée.","S’exercer à la prononciation, à la concession, au discours rapporté et à la cohésion."],
voc=["la idea principal — l’idée principale","el argumento — l’argument","el resumen — le résumé","el ejemplo — l’exemple","el conector — le connecteur","la conclusión — la conclusion"],
context="Atelier méthodologique original, inspiré des compétences d’interaction, compréhension et expression des progressions harmonisées. Il ne reproduit pas de sujet de Bac.",
rule="<p>Orden: <i>primero, después, por último</i>. Contraste: <i>sin embargo, aunque</i>. Causa y consecuencia: <i>porque, por eso</i>. Opinión: <i>en mi opinión, considero que</i>. Informe: <i>La autora afirma que…</i>; en pasado: <i>afirmó que quería…</i>.</p><p>Acento: <i>jóvenes, educación, también, diálogo</i>. Distingue interrogativos acentuados (<i>¿qué?, ¿cómo?, ¿por qué?</i>) de los relativos o conjunciones (<i>que, como, porque</i>).</p>",
text="Dos alumnos preparan un debate escolar sobre los hábitos de estudio. Una alumna propone sesiones en grupo porque permiten compartir preguntas. El otro prefiere estudiar primero a solas y comparar después las respuestas. Ambos deciden probar los dos métodos. En su informe explican las razones de cada propuesta y reconocen que los resultados pueden variar de una persona a otra.",
graph=[("Leer o escuchar","Identificar la idea"),("Reformular","Respetar el sentido"),("Argumentar","Razón y conclusión")],
method="Trois temps : compréhension (réponse appuyée sur le texte), langue (justifie la structure), expression (problématique et arguments personnels, connecteurs, conclusion).",
ex=[("Resume el texto en dos frases.","Los alumnos comparan dos métodos de estudio. Deciden probarlos y reconocer que sus efectos pueden variar."),("Pasa al indirecto: La alumna dijo: «Prefiero estudiar en grupo».","La alumna dijo que prefería estudiar en grupo."),("Elige: ¿(Por qué/Porque) lees? Leo (por qué/porque) quiero aprender.","Por qué; porque."),("Lee en voz alta: jóvenes, educación, diálogo. ¿Qué sílaba lleva el acento tónico?","jó-ve-nes (jó), e-du-ca-ción (ción), diá-lo-go (diá)."),("Redacta cinco frases para defender un hábito de estudio, con una concesión.","Ejemplo: Considero que conviene planificar el estudio. Primero, organizo mis tareas. Aunque a veces sea difícil, hago pausas. Después compruebo mis respuestas. Por eso puedo mejorar poco a poco.")])
]

def scheme(rows):
    h = 16 + len(rows)*82
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de révision" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="#fff4e8"/>']
    for i, (head, detail) in enumerate(rows):
        y = 8+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="#975124" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="#612c12">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#544033">{escape(detail)}</text>')
        if i < len(rows)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="#975124" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

def make(d):
    ref = SRC
    if d.get("source"):
        ref += f' Repère documentaire : <a href="{escape(d["source"], quote=True)}">{escape(d["slabel"])}</a>.'
    # Les numéros/identifiants ci-dessus servent uniquement à la navigation pédagogique.
    return dict(slug="espagnol-"+d["id"], titre="Espagnol · "+d["title"], ico=d["ico"],
                c1="#8b3c18", c2="#b85825", niveau="Première",
                sous="Fiche leçon · Espagnol · Première · langue vivante choisie · 5 exercices corrigés",
                source=ref, plain_text=True, exo_anchor=True, repere_title="Repères linguistiques",
                repere_columns=["Objectif", "Notions"], extra_css=CSS,
                retenir=[escape(x) for x in d["ret"]],
                formules=[[dt("Objectif de la fiche"), hl(escape(d["focus"]))]],
                vocab=[escape(v) for v in d["voc"]],
                sections=[
                    ("Contexte et repères", "<p>"+escape(d["context"])+"</p>"),
                    ("Gramática y comunicación", '<div lang="es">'+(d["rule"] if d["rule"].startswith("<p>") else "<p>"+d["rule"]+"</p>")+"</div>"),
                    ("Lectura · texto original", '<p lang="es">'+escape(d["text"])+'</p><p><small>Support pédagogique original écrit pour l’entraînement, non extrait d’une annale.</small></p>'),
                    ("Schéma de synthèse",fig(scheme(d["graph"]),"Repères de révision. Les exemples et les chiffres éventuels sont pédagogiques et fictifs, sauf dates historiques indiquées.")),
                ],
                exemples=[("Pour s’entraîner à l’oral", '<p>Lis le texte à voix haute ; repère les accents écrits, puis résume l’idée principale en espagnol en deux phrases. Demande à un camarade de te poser une question et réponds en justifiant ta réponse.</p>')],
                methode=[escape(d["method"])],
                pieges=["Ne traduis pas mot à mot : vérifie les expressions idiomatiques et l’accord sujet–verbe.", "Dans une production, vérifie les temps, les accords, les connecteurs et l’accentuation ; n’attribue jamais à tout un pays ce qui n’est montré que dans un exemple."],
                exercices=[(f'<span lang="es">{escape(q)}</span>',f'<p lang="es">{escape(a)}</p>') for q,a in d["ex"]])

ESP_PREM = [make(d) for d in D]
ESP_L = ESP_PREM
# La même offre de ressources, pas un programme exhaustif scientifique ; adaptation par l’enseignant.
ESP_S = ESP_PREM
