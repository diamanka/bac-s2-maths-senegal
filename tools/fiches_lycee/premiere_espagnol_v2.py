# -*- coding: utf-8 -*-
"""Enrichissement de Première espagnol L1/L2 et S2 option.
Les repères de 2006 restent documentés par une source académique secondaire.
12 fiches/60 activités historiques préservées, 48 nouvelles activités non officielles.
"""
from copy import deepcopy
from html import escape
from .modele import table, fig
from .premiere_espagnol import ESP_PREM as OLD

def chart():
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200" role="img" aria-label="Datos ficticios, biblioteca A veinte plazas para cuarenta usuarios, biblioteca B treinta plazas para noventa usuarios" font-family="system-ui,sans-serif"><rect width="360" height="200" rx="8" fill="#fff"/><text x="180" y="21" text-anchor="middle" fill="#263951" font-weight="700" font-size="13">Plazas por 100 usuarios</text><path d="M75 41 V155 H330" fill="none" stroke="#64748b"/><rect x="75" y="53" width="125" height="32" fill="#315c89"/><rect x="75" y="105" width="83.33" height="32" fill="#975124"/><text x="68" y="73" text-anchor="end" fill="#263951" font-size="14">A</text><text x="68" y="126" text-anchor="end" fill="#263951" font-size="14">B</text><text x="207" y="74" fill="#263951" font-size="13">50</text><text x="166" y="126" fill="#263951" font-size="13">33,3</text><text x="75" y="173" text-anchor="middle" fill="#263951" font-size="12">0</text><text x="200" y="173" text-anchor="middle" fill="#263951" font-size="12">50</text><text x="325" y="173" text-anchor="middle" fill="#263951" font-size="12">100</text></svg>', 'Exemple fictif, capacités relatives. 20/40 × 100 = 50 ; 30/90 × 100 ≈ 33,3. Ni statistique nationale ni mesure de qualité.')

ADD={
"espagnol-siglo-oro":(
"Leer un relato original: narrador, realidad e ironía",
'<p lang="es">Tomás llegó a una plaza y vio tres figuras que, según él, eran gigantes. Su hermana observó que las figuras no se movían. El narrador añadió que los «gigantes» tenían un pequeño cartel a sus pies: eran estatuas del museo. Tomás sonrió y admitió que su imaginación había ido demasiado lejos.</p><p>Ce récit original ne reproduit pas Cervantes. Le narrateur fournit une information que le personnage interprète autrement. Impératif de rappel : <i>Recuerda la realidad; míralas; no las confundas</i> (pronom après l’impératif affirmatif, avant la négation). L’ironie vient du décalage entre le mot «gigantes» et l’objet réel. L’imparfait décrit une situation, le prétérit fait progresser le récit ; le plus-que-parfait situe une action antérieure à un passé.</p>',
[
("¿Qué indicio permite al lector identificar las figuras? ¿Qué efecto produce el contraste?", "El cartel indica que eran estatuas. El contraste con la palabra gigantes produce un efecto humorístico e irónico."),
("Explica la diferencia temporal en llegó, observó, eran y había ido.", "Llegó y observó son hechos narrativos acabados; eran describe el estado de las figuras; había ido expresa una acción anterior al momento en que Tomás admitió su error."),
("Corrige: un bueno relato, la primera obra, el tercero capítulo, una grande escritora. Da después una instrucción con mirar y las.", "un buen relato, la primera obra (ya correcta), el tercer capítulo, una gran escritora. Míralas (imperativo afirmativo) / No las mires (negativo). La tilde de míralas conserva el acento tónico."),
("Escribe un relato de cinco frases con un narrador, un error del personaje, un indicio que lo corrige y un desenlace irónico.", "Ejemplo: Sara iba por el jardín y vio una sombra enorme. Pensó que era un animal. Su amigo señaló una ventana iluminada. La sombra era la de una pequeña planta. Sara decidió que su imaginación necesitaba descansar.")
]),
"espagnol-invasion-napoleonica":(
"Comparer chronologie et interprétation historique",
table(["Fecha","Acontecimiento"],[["1808","Comienzo de la guerra de Independencia"],["1812","Constitución de Cádiz"],["1814","Final de la guerra"]])
+'<p lang="es">Dos estudiantes examinan esta cronología. Clara afirma que una fecha sitúa un acontecimiento, pero no explica por sí sola sus causas. Omar considera importante leer documentos que permitan comprender qué instituciones se debatían en Cádiz.</p><p>Repères historiques : Congrès des députés, déjà référencé en bas de fiche. Le débat est fictif. Une cause répond à <i>¿por qué?</i> et une conséquence peut être introduite par <i>por lo tanto</i> ; ne pas déduire une causalité de la seule succession des dates.</p>',
[
("¿Por qué Clara considera insuficiente una cronología? Distingue lo que dice y lo que se puede inferir.", "Dice que sitúa hechos pero no explica sus causas. Se puede inferir que valora el análisis de fuentes, sin afirmar que rechaza la cronología."),
("Redacta una frase de causa y otra de consecuencia sobre el método de trabajo, sin inventar una causa del conflicto.", "Los estudiantes leen documentos porque quieren comprender el debate. Por lo tanto, consultan fuentes además de ordenar fechas."),
("Completa y explica: Si (consultar, nosotros) la fuente, podremos comprobar la fecha. Si (disponer, nosotros) de más fuentes, (comparar) sus perspectivas.", "consultamos; dispusiéramos/dispusiésemos; compararíamos. Primer supuesto posible; segundo hipotético."),
("Redacta cuatro o cinco frases que expliquen el orden 1808–1812–1814 y una limitación de la cronología.", "En 1808 comenzó la guerra de Independencia española. En 1812 se aprobó la Constitución de Cádiz. La guerra terminó en 1814. Estos datos permiten situar tres hechos. Sin embargo, para explicar los debates políticos conviene consultar documentos de la época.")
]),
"espagnol-1898":(
"Lire deux points de vue sans leur attribuer une source historique",
'<p lang="es"><b>Reseña ficticia A:</b> «El tratado de 1898 puso fin a un conflicto entre España y Estados Unidos. Conviene estudiar sus consecuencias políticas.»</p><p lang="es"><b>Reseña ficticia B:</b> «Para comprender aquella crisis, también es útil estudiar las preguntas culturales de la época.»</p><p>Les deux textes sont des commentaires pédagogiques, pas des articles de 1898. Le repère du traité est sourcé à la Library of Congress (voir pied de fiche). Au discours indirect, les repères de lieu et de temps dépendent du contexte : <i>hoy → aquel día</i>, <i>mañana → al día siguiente</i>, si le point de référence a changé.</p>',
[
("¿Qué semejanza y qué diferencia observas en las reseñas? ¿Son testimonios de 1898?", "Ambas estudian la crisis; A privilegia la política, B añade la cultura. No son testimonios históricos, sino reseñas ficticias actuales."),
("Pasa al indirecto desde un momento posterior: Ayer dijo: «Hoy leo esta reseña y mañana leeré otra».", "Ayer dijo que aquel día leía esa reseña y que al día siguiente leería otra."),
("Distingue hecho y valoración: El tratado se firmó en 1898. Es imprescindible analizar todas las perspectivas.", "La primera frase presenta un dato histórico verificable; la segunda expresa una valoración metodológica."),
("Escribe una comparación de cinco frases de A y B con un hecho, una semejanza, un contraste y una conclusión prudente.", "El tratado de 1898 es un hecho histórico. Las dos reseñas consideran importante estudiar la crisis. La primera destaca las consecuencias políticas, mientras que la segunda se interesa también por la cultura. Ambas son textos pedagógicos. No permiten saber por sí solas lo que pensaban todos los contemporáneos.")
]),
"espagnol-1898-1936":(
"Citoyenneté : fait, argument, concession",
'<p lang="es">Un grupo prepara una exposición sobre las Cortes de 1931. Elena quiere explicar los debates sobre el voto y el papel de Clara Campoamor. Su compañero propone añadir una ficha que distinga el reconocimiento de un derecho y las condiciones prácticas para ejercerlo. Los dos están de acuerdo en que una exposición debe identificar sus fuentes.</p><p>Repères historiques : II République et débats relatifs au suffrage, à vérifier dans la source du Congrès des députés signalée en bas de fiche. La scène est inventée ; elle ne rapporte aucune parole réelle de Clara Campoamor.</p>',
[
("¿Qué aporta el compañero al proyecto de Elena? ¿El texto afirma que ambos tienen ideas opuestas?", "Propone distinguir el reconocimiento de un derecho y las condiciones de su ejercicio. No: sus propuestas son complementarias."),
("Elige el modo y justifica: Aunque la fuente (ser) antigua, puede ser útil (hecho constatado). Aunque mañana (faltar) información, presentaremos lo comprobado (hipótesis).", "es, indicativo; falte, subjuntivo por situación futura no asegurada."),
("Pasa al pasado: Elena quiere que su compañero prepare la ficha y que todos consulten fuentes.", "Elena quería que su compañero preparara/preparase la ficha y que todos consultaran/consultasen fuentes."),
("Redacta un párrafo sobre cómo analizar un derecho histórico: introduce el contexto, una pregunta y una concesión.", "En 1931 hubo debates sobre representación y derechos. Una cuestión importante es quién podía participar políticamente. Aunque se reconozca un derecho, conviene estudiar cómo se ejerce en la práctica. Las fuentes permiten comprender argumentos y decisiones. Una única opinión no representa toda la sociedad.")
]),
"espagnol-juventud-formacion":(
"Observer une annonce fictive et écrire une candidature",
'<p lang="es"><b>Anuncio ficticio:</b> Taller de diseño gráfico los sábados por la mañana. Se requiere interés por aprender y disponibilidad. Para solicitar plaza, envía una presentación breve con tus competencias y una pregunta sobre el curso.</p>'
+table(["Ficha ficticia","Datos"],[["Nombre","N. Diop"],["Estudios","Bachillerato en curso"],["Competencias","Español, informática básica"],["Interés","Diseño"],["Disponibilidad","Sábados por la mañana"]])
+'<p>Une candidature scolaire précise l’objet, les compétences, la disponibilité, une demande et une formule de clôture. Les données sont fictives ; n’écris pas d’adresse ni de coordonnées réelles dans l’exercice.</p>',
[
("¿Cumple el perfil las condiciones anunciadas? Distingue datos conocidos y algo que habría que comprobar.", "Tiene interés y disponibilidad de mañana. Conviene comprobar el horario exacto, el nivel requerido y las condiciones de inscripción."),
("Reformula con infinitivo y luego con subjuntivo: Nuria desea aprender diseño; Nuria desea que su amiga aprenda diseño.", "Nuria quiere aprender diseño. Nuria quiere que su amiga aprenda diseño. Le gustaría aprender diseño / le gustaría que su amiga aprendiera diseño sont aussi possibles."),
("Da un consejo respetuoso y una hipótesis sobre una formación sin garantizar un empleo.", "Deberías comparar varios cursos. Si tuvieras más información, podrías elegir mejor. Un curso no garantiza por sí solo un empleo."),
("Redacta un correo de solicitud de cinco frases con saludo, motivación, competencias, disponibilidad y pregunta.", "Estimados señores: Me gustaría participar en el taller de diseño. Estoy cursando bachillerato y tengo conocimientos básicos de informática. Estoy disponible los sábados por la mañana. ¿Podrían confirmar el horario y las condiciones de inscripción? Muchas gracias. Atentamente, N. Diop.")
]),
"espagnol-juventud-bienestar":(
"Dialoguer face à des préférences différentes",
'<p lang="es"><b>Paula:</b> Me interesa hacer actividades en grupo después de clase, pero algunos compañeros prefieren descansar.</p><p lang="es"><b>Idrissa:</b> A mí me preocupa que el programa sea demasiado exigente. Propongo una actividad voluntaria y un espacio tranquilo.</p><p lang="es"><b>Coordinadora:</b> Escuchemos ambas propuestas antes de decidir.</p><p>Avec <i>gustar, interesar, preocupar</i>, le groupe qui provoque le sentiment régit l’accord. Le pronom indirect indique qui éprouve le sentiment : <i>a mí me gustan</i>, <i>a ellos les preocupa</i>. Une demande collective se formule avec <i>propongo que + subjuntivo</i>.</p>',
[
("¿Por qué Idrissa propone una actividad voluntaria? Distingue la preocupación y la solución.", "Le preocupa que el programa sea demasiado exigente; propone que la participación sea voluntaria y que exista un espacio tranquilo."),
("Corrige: A ellos le interesa los deportes; a mí me preocupan el horario.", "A ellos les interesan los deportes; a mí me preocupa el horario."),
("Completa: Propongo que todos (poder) elegir. Espero que (haber) tiempo libre.", "puedan; haya. Les deux déclencheurs introduisent ici un souhait ou une proposition."),
("En pareja, preparad cuatro intervenciones: preocupación, opinión distinta, acuerdo parcial y solución. Sin datos personales.", "A: Me preocupa el horario. B: Entiendo tu opinión, pero me gusta la actividad. A: Estoy de acuerdo en que es útil. B: Propongo que sea voluntaria y que todos puedan elegir.")
]),
"espagnol-colonizacion":(
"Comparer les limites de deux documents",
table(["Documento pedagógico ficticio","Qué mostraría","Qué no mostraría por sí solo"],[["Mapa A","Rutas de navegación europeas","Organización de las comunidades indígenas"],["Mapa B","Pueblos del Caribe antes de 1492","Perspectivas de todos los grupos después de la llegada"]])
+'<p lang="es">La exposición explica que un mapa puede tener un objetivo concreto. Los alumnos no consideran falso un mapa porque omita otros datos; preguntan qué información falta y qué fuentes podrían complementarlo.</p><p>Le repère historique de 1492 et l’existence antérieure des Taínos proviennent de la Library of Congress mentionnée dans la fiche. Les cartes ci-dessus sont des descriptions d’exemples imaginaires, et non des documents d’archives reproduits.</p>',
[
("¿Qué limitación tiene cada mapa? ¿Una omisión convierte automáticamente el mapa en una falsificación?", "A no muestra la organización indígena; B no reúne todas las perspectivas posteriores. Una omisión no equivale automáticamente a una falsificación: hay que considerar título, objetivo y contexto."),
("Completa: (ninguno) mapa cuenta toda la historia; no creo que una fuente (ser) suficiente.", "Ningún; sea. Apócope delante de un nombre masculino y subjuntivo tras no creo que."),
("Reformula sin perspectiva única: En 1492 empezó la historia de América.", "En 1492 llegaron europeos al Caribe; América estaba habitada por pueblos indígenas desde mucho antes."),
("Redacta cinco frases para explicar cómo comparar fuentes de procedencias distintas sobre el pasado.", "Primero identifico la fecha y el autor. Después examino qué representa cada fuente. También pregunto qué información falta. Comparo las perspectivas sin tratarlas como idénticas. Finalmente, distingo lo comprobado de las hipótesis.")
]),
"espagnol-emancipacion":(
"Lire une source politique comme un projet situé",
'<p lang="es">En clase se presenta la Carta de Jamaica de 1815. Una estudiante pregunta si los proyectos políticos que aparecen en una carta se realizaron necesariamente. El profesor responde que una fuente permite estudiar las ideas de su autor y que hay que consultar otros documentos para conocer los resultados.</p><p>La date et l’identification de la Lettre de Jamaïque de Bolívar sont attestées par l’UNESCO, déjà mentionnée. Le dialogue est original et n’attribue aucune citation à Bolívar. <i>No solo… sino que también…</i> relie deux propositions ; <i>tanto… como…</i> identifie deux éléments de même rang.</p>',
[
("¿Qué distinción establece el profesor entre una carta política y los resultados históricos?", "La carta expresa las ideas de su autor; no demuestra que todos sus proyectos se realizaran."),
("Une con un relativo: Los alumnos estudian una carta. La carta fue escrita en 1815. La carta expresa una visión política.", "Los alumnos estudian una carta que fue escrita en 1815 y que expresa una visión política."),
("Completa: Conviene analizar no solo las ideas, ___ también sus resultados. No solo leemos la carta, ___ que consultamos otras fuentes.", "sino; sino (sino que, porque la segunda parte contiene un verbo conjugado)."),
("Escribe cinco frases sobre por qué pueden existir diferencias entre independencia política, proyectos y participación ciudadana.", "Un proyecto político expresa aspiraciones. La independencia puede abrir un proceso de organización institucional. Sin embargo, los derechos y la participación no se garantizan de forma automática. Conviene estudiar tanto los proyectos como los resultados. Para ello necesitamos fuentes de diferentes grupos.")
]),
"espagnol-latam-educacion":(
"Lire un indicateur relatif au lieu de comparer seulement des totaux",
table(["Biblioteca ficticia","Plazas","Usuarios previstos"],[["A","20","40"],["B","30","90"]])+chart()+
'<p lang="es">La asociación compara las plazas con el número previsto de usuarios. Así obtiene cincuenta plazas por cada cien usuarios en A y unas treinta y tres en B. No concluye que una biblioteca sea mejor en todos los aspectos.</p><p>Les nombres de places sont ceux du cas initial ; les usagers prévus sont de nouvelles données fictives. Un indicateur relatif permet d’affiner la comparaison, mais ne mesure ni les horaires, ni la distance, ni la qualité.</p>',
[
("¿Qué biblioteca tiene más plazas en total? ¿Cuál tiene más plazas por cada cien usuarios?", "B tiene 30 plazas, frente a 20. A tiene 50 plazas por cada 100 usuarios frente a unas 33,3 de B."),
("Completa el comentario: B ofrece ___ plazas que A, ___ A tiene una proporción mayor.", "más; pero."),
("¿Por qué el cociente no basta para decidir qué biblioteca tiene mejor acceso? Da dos límites.", "No mide las distancias, los horarios, la disponibilidad efectiva de las plazas ni la calidad. Basta con dos límites argumentados."),
("Redacta cinco frases con los datos, un contraste, una limitación y una propuesta concreta.", "B tiene más plazas en total. Sin embargo, A tiene más plazas por cada cien usuarios. Esta proporción no demuestra que todos puedan acceder a la biblioteca. Hay que conocer los horarios y las distancias. Por eso propongo encuestar a los usuarios antes de decidir.")
]),
"espagnol-latam-entorno":(
"Argumenter avec un bilan local fictif",
'<p lang="es">El grupo comunitario ha celebrado dos reuniones. En la primera propuso mejorar un pequeño jardín. En la segunda decidió comprobar si había voluntarios suficientes y si el lugar estaba disponible. Algunos vecinos quieren comenzar pronto; otros prefieren preparar un calendario. Todavía no se ha realizado ninguna actividad.</p><p>Pour commenter un projet, ne pas confondre proposition et résultat. <i>Aunque hay opiniones distintas</i> présente un fait ; <i>aunque haya dificultades</i> peut exprimer une éventualité. <i>Jardincito</i> peut évoquer un petit jardin ou exprimer une nuance affective.</p>',
[
("¿Se ha realizado ya el jardín? Cita el indicio que justifica tu respuesta.", "No. El texto dice que todavía no se ha realizado ninguna actividad."),
("Completa: Si (haber) suficientes voluntarios, (poder, nosotros) preparar el jardín. Aunque (haber) dificultades imprevistas, intentaremos dialogar.", "hay; podremos; haya. Condition possible et concession hypothétique."),
("Explica qué cambia de sentido entre jardín y jardincito. Da un ejemplo neutro.", "Jardincito puede expresar tamaño pequeño o afecto; ejemplo: Hay un jardincito detrás de la escuela."),
("Escribe un acta ficticia en cinco frases que distinga propuesta, condición pendiente, decisión y forma de evaluación.", "El grupo se reunió para hablar del jardín. Propuso comprobar la disponibilidad del lugar. Si hay suficientes voluntarios, preparará un calendario. Todavía no ha comenzado la actividad. Después revisará los resultados antes de ampliar el proyecto.")
]),
"espagnol-grammaire":(
"Choisir le temps, le mode et les pronoms en contexte",
'<p lang="es">Ayer Marta entregó un trabajo que había preparado durante la semana. Su amiga le pidió que le explicara dos preguntas. Marta se las explicó después de clase. Hoy espera que ambas entiendan mejor el tema. Si tuvieran más tiempo, revisarían otro ejercicio.</p>'
+table(["Valor","Ejemplo"],[["Hecho pasado acabado","entregó"],["Anterioridad respecto al pasado","había preparado"],["Petición en pasado","pidió que explicara"],["Hipótesis","si tuvieran… revisarían"]])
+'<p>Deux pronoms compléments : <i>le/les + lo/la/los/las → se + lo/la/los/las</i>. Le pronom <i>se</i> de <i>se las explicó</i> remplace le destinataire, <i>las</i> reprend las preguntas. Il ne s’agit pas ici d’un pronom réfléchi.</p>',
[
("Ordena los hechos: preparó el trabajo, entregó el trabajo, explicó las preguntas. Identifica el tiempo que expresa anterioridad.", "Preparó → entregó → explicó. Había preparado es el pluscuamperfecto y sitúa la preparación antes de la entrega."),
("Sustituye los complementos: Marta explicó las preguntas a sus amigas. El alumno dio el libro al profesor.", "Marta se las explicó. El alumno se lo dio. Le/les se convierte en se delante del pronombre de objeto directo."),
("Corrige y explica: Espero que él viene; si tendría tiempo, leería; me interesa los resultados.", "Espero que él venga (deseo); si tuviera/tuviese tiempo, leería (hipótesis); me interesan los resultados (acuerdo con el sujeto plural)."),
("Reformula una situación usando presente, un pasado anterior, un deseo y una hipótesis: indica los cuatro valores.", "Hoy estudio una historia. Ayer ya había leído la introducción antes de clase. Espero que mi amiga la entienda. Si tuviéramos tiempo, leeríamos otro capítulo. Valores: presente, anterioridad, deseo e hipótesis.")
]),
"espagnol-methodes":(
"Mini-dossier de compréhension et d’expression",
'<p lang="es"><b>Nota ficticia del club:</b> «La biblioteca abre dos tardes por semana. Algunos estudiantes solicitan otra tarde porque tienen otras clases en ese horario. La dirección propone probar un tercer día durante un mes y preguntar a los usuarios si el nuevo horario les resulta adecuado.»</p><p>Méthode : une réponse explicite relève une information, une réponse implicite déduit un sens et le justifie, une réponse personnelle présente un avis distinct. À l’oral : <i>biblioteca</i> (te), <i>dirección</i> (ción), <i>adecuado</i> (cua). La distinction /s/–/θ/ varie selon les régions ; aucune variété n’est présentée comme inférieure.</p>',
[
("¿La decisión de abrir un tercer día es definitiva? Justifica tu inferencia con una expresión exacta.", "No. La nota habla de probar un tercer día durante un mes; es una medida de prueba."),
("Pasa al discurso indirecto en pasado: La dirección dijo: «Probaremos otro día y preguntaremos a los usuarios».", "La dirección dijo que probaría otro día y que preguntaría a los usuarios."),
("Lee en voz alta biblioteca, dirección y adecuado; indica la sílaba tónica y explica por qué dirección lleva tilde.", "bi-blio-te-ca (te); di-rec-ción (ción); a-de-cua-do (cua). Dirección es aguda terminada en n, por eso lleva tilde."),
("Redacta un texto argumentativo de seis frases (propuesta, razón, ejemplo, concesión, condición y conclusión) sobre el horario ficticio.", "Propongo probar otro horario. Algunos alumnos tienen clases mientras la biblioteca está abierta. Por ejemplo, pueden asistir después de sus otras clases. Aunque la apertura adicional demande organización, puede ser útil. Si los usuarios confirman su interés, se podría mantener el cambio. En conclusión, conviene evaluar antes de decidir.")
]),
}
def enrich(old):
    c=deepcopy(old)
    title,body,activities=ADD[c["slug"]]
    c["sections"].append((title,body+'<p><small>Support pédagogique original ; les dialogues, annonces et données d’entraînement sont fictifs, les repères historiques sont documentés dans la source de la fiche.</small></p>'))
    c["exercices"].extend((f'<span lang="es">{escape(q)}</span>',f'<p lang="es">{escape(a)}</p>') for q,a in activities)
    c["sous"]=c["sous"].replace("5 exercices corrigés","9 exercices corrigés")
    c["source"]+=" Enrichissement pédagogique : mini-dossiers et productions originales. La répartition nationale exhaustive reste non vérifiée."
    c["methode"].append("Pour une réponse implicite, indique le passage qui justifie ton inférence. Pour une opinion, distingue ton avis du contenu du document et développe un argument avec un exemple.")
    c["extra_css"]+=".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}"
    return c
ESP_PREM=[enrich(x) for x in OLD]
ESP_L=ESP_PREM
ESP_S=ESP_PREM
assert len(ESP_PREM)==12 and len(ADD)==12
assert all(len(x["exercices"])==9 for x in ESP_PREM)
