# -*- coding: utf-8 -*-
"""Portugais Première : deux parcours DISTINCTS selon la circulaire IGEF
du 21 mars 2025, vérifiée visuellement dans une copie publique intégrale.
GC = niveau intermédiaire commun à la Seconde normale, objectifs 6–10.
NOR = Première normale, niveau avancé, thèmes 1–4. Les thèmes 5–8
(tradition/modernité dans le cycle avancé, droits humains, environnement,
médias/TIC) sont attribués à Terminale et ne sont pas importés comme thèmes
de Première normale. Des sujets de société en GC relèvent des objectifs
de communication spécifiques, pas du tableau avancé de Terminale.
"""
from html import escape
from .modele import fig, dt, hl

BASE = ('Source : République du Sénégal, Ministère de l’Éducation nationale, IGEF, '
        'Dr Paul Ngor Mack Ndour, <a href="https://www.scribd.com/document/934609692/Circulaire-Programme-de-PLE-Scan">'
        'Circulaire de mise au point relative à l’implémentation du programme de portugais, 21 mars 2025</a> '
        '(copie web publique de 7 pages dont les tableaux ont été lus visuellement ; original sur site ministériel non retrouvé). ')
COMPL = ('Contexte historique : Saloum Ndiaye, thèse UASZ, '
         '<a href="https://rivieresdusud.uasz.sn/bitstream/handle/123456789/2063/ndiaye_these_2023.pdf?isAllowed=y&amp;sequence=1#page=306">annexe 7, p.304–306</a>, programme ancien du cycle, '
         'non utilisé pour remplacer la répartition 2025. Pratique scolaire attestée en Première L’1/L2 et en S à titre facultatif par '
         '<a href="https://edition-efua.acaref.net/wp-content/uploads/sites/6/2025/09/2-Agnes-Agnes.pdf#page=3">Agnès, enquête à Thiès de juin 2025, p.42</a>. '
         'Ressources proposées aux élèves L1/L2 et S2 ayant choisi le portugais, selon le parcours effectivement suivi. '
         'Sous-découpages, exemples et exercices originaux, non officiels ; le professeur fixe la progression. '
         'Les exemples suivent principalement l’usage normé du portugais européen, sans exclure la diversité des usages lusophones.')
SRC_GC = BASE + 'Pages physiques 3–4 : niveau intermédiaire, Première grands commençants et Seconde normale, objectifs 6 à 10. ' + COMPL
SRC_NOR = BASE + 'Pages physiques 4–6 : Première normale avancée, thèmes 1 à 4, dans l’ordre du tableau 2025 ; les thèmes 5–8 sont réservés à Terminale. ' + COMPL
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#c3efc8}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")

# Objectifs généraux 6–10 de la Première grands commençants (niveau intermédiaire).
GC = [
dict(id="rotina", title="A rotina quotidiana no presente", ico="🕘",
focus="Objectif 6 : moments de la journée, horaires, habitudes et présent",
ret=["Décrire les activités d’une journée au présent, dire la date et l’heure.","Établir une comparaison d’habitudes ou de fêtes en contexte sans généraliser à tout un pays.","Utiliser les verbes pronominaux du quotidien, l’expression des heures et le superlatif absolu."],
voc=["a manhã — le matin","a tarde — l’après-midi","a noite — le soir/la nuit","acordar — se réveiller","levantar-se — se lever","o horário — l’horaire"],
context="Circulaire, objectif général 6, p.3 : actions quotidiennes au présent, moments et horaires, journal, fêtes. Les habitudes décrites dans le texte sont individuelles et fictives.",
rule="<p><i>Acordo às sete horas. Levanto-me cedo e vou para a escola. À tarde, ouço música e saio com os meus amigos.</i> Emploi de <i>à uma hora</i> / <i>às oito horas</i>. Déplacement : <i>ir para a escola; vir de casa; ir de autocarro.</i></p><p>Habitude indéfinie : <i>Festeja-se em família; fala-se português nesta aula.</i> Superlatif absolu : <i>muito cedo</i> ; <i>uma tarefa facílima</i> (très facile, -íssimo/-íssima et formes irrégulières usuelles).</p>",
text="Sou a Awa e estudo português numa escola de Thiès. Nos dias de aulas, acordo às sete horas e levanto-me logo. Vou para a escola de autocarro. À tarde, leio um texto, ouço música e faço os trabalhos de casa. Ao fim de semana, a minha família prepara uma refeição em conjunto. Gostamos de conversar sobre as atividades do dia.",
graph=[("Manhã","Acordar e ir à escola"),("Tarde","Estudar e ler"),("Noite","Descansar e preparar o dia")],
method="Pour décrire une journée, organise les actions dans l’ordre, indique les heures, puis précise un moment personnel.",
ex=[("A que horas acorda Awa?","Às sete horas."),("Completa: Eu ___ (levantar-se) cedo.","levanto-me."),("Completa: Temos aulas ___ oito horas.","às."),("Substitui muito fácil por um superlativo absoluto sintético: uma tarefa muito fácil.","uma tarefa facílima."),("Descreve a tua rotina em quatro frases.","Exemplo: Acordo cedo. Vou para a escola às oito horas. À tarde, faço os trabalhos de casa. À noite, descanso.")]),
dict(id="passado", title="Atividades e acontecimentos no passado", ico="📅",
focus="Objectif 7 : habitudes passées, imparfait et repères temporels",
ret=["Raconter des activités habituelles dans le passé et distinguer un événement considéré comme achevé.","Employer l’imparfait de l’indicatif de verbes fréquents et pronominaux.","Relier les actions à des repères comme antigamente, ontem ou naquela altura."],
voc=["antigamente — autrefois","naquela altura — à cette époque","ontem — hier","a recordação — le souvenir","ouvir — écouter/entendre","vestir-se — s’habiller"],
context="Circulaire p.4, objectif 7 du niveau intermédiaire : raconter au passé les activités quotidiennes. L’imparfait décrit une situation ou une habitude ; le parfait simple exprime souvent un événement situé dans un passé achevé.",
rule="<p>Imparfait : <i>acordava, levantava-me, ouvia, vestia-me, saía</i>. Exemple : <i>Antigamente, eu ia a pé para a escola.</i> (habitude). Passé achevé : <i>Ontem fui para a escola de autocarro.</i> Les irréguliers usuels : <i>era, estava, tinha, ia</i>.</p><p>En portugais, un fait daté et achevé s’exprime couramment au pretérito perfeito simples : <i>Ontem li o livro.</i> Le composé, dans son usage courant au Portugal, peut exprimer une répétition ou prolongation jusqu’au présent : <i>Tenho lido muito ultimamente.</i></p>",
source="https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/o-preterito-perfeito-do-indicativo-explicado-a-estrangeiros/34390", slabel="Ciberdúvidas, passé simple et valeurs du composé",
text="Quando era mais nova, Lina acordava muito cedo e ia a pé para a escola com a irmã. Naquela altura, ouvia histórias da avó ao fim da tarde. Ontem Lina visitou a antiga escola. Viu uma árvore que conhecia bem e recordou as conversas que tinha com os colegas. À noite escreveu algumas dessas recordações.",
graph=[("Antigamente","Hábitos: ia, ouvia"),("Ontem","Facto: visitou, viu"),("Hoje","Contar a recordação")],
method="Repère les expressions de temps avant de choisir la forme verbale. Sépare la description de l’événement qui fait avancer le récit.",
ex=[("Como ia Lina para a escola quando era mais nova?","Ia a pé com a irmã."),("Conjuga no imperfeito: Todos os dias eu ___ (ouvir) histórias.","ouvia."),("Conjuga no pretérito perfeito simples: Ontem Lina ___ (visitar) a escola.","visitou."),("Completa: Antes, nós ___ (ir, imperfeito) a pé; ontem ___ (ir, perfeito simples) de autocarro.","íamos; fomos."),("Conta em quatro frases uma recordação, com dois imperfeitos e um acontecimento acabado.","Exemplo: Quando era pequeno, morava perto da escola. Brincava com os amigos à tarde. Um dia visitámos uma biblioteca. Gostei muito dessa visita.")]),
dict(id="recordacoes", title="Recordações, histórias e mudanças sociais", ico="📝",
focus="Objectif 8 : raconter et comparer traditions, modes de vie et changements",
ret=["Raconter une histoire courte dans un ordre compréhensible.","Comparer une pratique ou une expérience passée à un usage actuel sans présenter l’une comme supérieure à l’autre.","Choisir imparfait ou passé simple, et employer les comparatifs."],
voc=["a história — l’histoire / le récit","a tradição — la tradition","a mudança — le changement","o costume — la coutume","o vestuário — l’habillement","a memória — la mémoire"],
context="Circulaire p.4, objectif 8 intermédiaire : exprimer des souvenirs, raconter des histoires, traiter les transformations socioculturelles dans ce cadre précis. Ce n’est pas le thème avancé de Terminale sur tradition et modernité.",
rule="<p><i>Antigamente, a família escrevia cartas; no ano passado enviou várias mensagens.</i> L’imparfait cadre ou répète ; le parfait simple situe un fait achevé. Comparatif : <i>mais rápido do que, menos rápido do que, tão interessante como.</i> Les comparaisons portent sur une situation définie.</p>",
text="Na casa de Amadu havia uma pequena caixa de cartas. Quando era novo, o avô escrevia aos seus amigos que viviam longe. Um dia Amadu encontrou uma carta e pediu-lhe que contasse a história. O avô explicou que as cartas demoravam algum tempo a chegar, enquanto as mensagens de hoje podem ser muito rápidas. Ambos conservaram a carta porque tinha valor para a família.",
graph=[("Situação inicial","A caixa de cartas"),("Acontecimento","Amadu encontra uma carta"),("Conclusão","Uma memória conservada")],
method="Repère situation initiale, événement, dialogue et résultat. En comparant passé et présent, donne un exemple concret plutôt qu’un jugement général.",
ex=[("O que encontrou Amadu?","Uma carta."),("Completa: O avô ___ (escrever, imperfeito) cartas; um dia Amadu ___ (encontrar, perfeito simples) uma.","escrevia; encontrou."),("Completa: A mensagem pode ser mais rápida ___ a carta.","do que."),("Porque conservaram a carta?","Porque tinha valor para a família."),("Conta uma pequena história comparando uma prática passada e uma atual.","Exemplo: A minha tia guardava fotografias em álbuns. Ontem mostrou-me um deles. Hoje também guarda imagens digitais. Para ela, ambos os formatos conservam memórias.")]),
dict(id="planificar", title="Planificar atividades e fazer convites", ico="🗓️",
focus="Objectif 9 : sorties, fêtes, voyages, futur et pronoms",
ret=["Planifier une sortie, une activité de vacances ou une fête imaginaire et demander les informations utiles.","Employer futur proche et futur simple, ainsi que des interrogatifs.","Reconnaître les trois positions usuelles des pronoms clitiques en portugais européen."],
voc=["a saída — la sortie","o convite — l’invitation","as férias — les vacances","o mês — le mois","a estação do ano — la saison","a viagem — le voyage"],
context="Circulaire p.4, objectif général 9 : sorties, fêtes, vacances, déplacements et saisons ; futur et place des pronoms. Les détails d’organisation sont fictifs.",
rule="<p>Futur proche : <i>Vamos visitar a biblioteca.</i> Futur simple : <i>Visitaremos a biblioteca amanhã.</i> Interrogatifs : <i>Quem vem? Onde nos encontramos? Quando começa?</i></p><p>Pronoms clitiques en portugais européen : affirmative principale simple <i>Convido-te</i> (enclise) ; négation <i>Não te convido</i> (proclise) ; au futur simple sans élément attracteur, mesóclise formelle : <i>Convidar-te-ei.</i> Une manière naturelle courante est <i>Vou convidar-te.</i> Avec négation au futur : <i>Não te convidarei.</i></p>",
source="https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/pronomes-pessoais-atonos-e-tonicos/17084", slabel="Ciberdúvidas, positions des pronoms personnels",
text="No próximo mês, a turma quer organizar uma pequena visita de estudo. Os alunos vão convidar uma professora e escolher uma data. Primeiro perguntam: «Quem pode ir? Quando nos encontramos?» Depois verificam as informações com a escola. Uma aluna diz: «Vou enviar-te o programa quando estiver pronto.» O grupo prefere preparar tudo com antecedência.",
graph=[("Antes","Escolher atividade e data"),("Informar","Convites e perguntas"),("Depois","Confirmar o programa")],
method="Un projet de sortie précise objectif, date, informations à confirmer et responsabilités. Utilise des questions claires.",
ex=[("Que atividade quer a turma organizar?","Uma pequena visita de estudo."),("Passa para o futuro simples: Nós vamos visitar a biblioteca.","Nós visitaremos a biblioteca."),("Transforma na negativa: Convido-te.","Não te convido."),("Coloca te na mesóclise formal: convidarei.","Convidar-te-ei."),("Escreve um convite breve para uma visita escolar imaginária.","Exemplo: Olá! Vamos visitar a biblioteca na sexta-feira. Encontramo-nos à entrada da escola. Queres participar? Confirmaremos a hora amanhã.")]),
dict(id="conselhos", title="Conselhos, ordens e boas práticas", ico="🤝",
focus="Objectif 10 : santé, environnement, conseils, voix et subjonctif",
ret=["Formuler conseils, recommandations et instructions simples dans un contexte scolaire.","Employer impératif affirmatif/négatif, présent du subjonctif et infinitif personnel.","Distinguer voix active et passive, et comparer plusieurs propositions."],
voc=["o conselho — le conseil","a ordem — l’ordre","a saúde — la santé","o ambiente — l’environnement","a regra — la règle","a responsabilidade — la responsabilité"],
context="Circulaire p.4, objectif 10 intermédiaire : conseils et ordres, santé, environnement, bonnes pratiques sociales. Les exemples sont de prévention générale, sans recommandations médicales individuelles. Ce n’est pas le thème avancé de Terminale sur l'environnement.",
rule="<p>Impératif (tu) : <i>Escreve a regra; não escrevas aqui.</i> Pluriel : <i>Leiam o texto; não deixem lixo no chão.</i> Conseil : <i>É melhor descansarmos</i> (infinitif personnel) / <i>É melhor que descansemos</i> (conjuntivo). <i>Talvez possamos ajudar.</i></p><p>Voix active : <i>A turma organiza a atividade.</i> Passive : <i>A atividade é organizada pela turma.</i> Comparaison : <i>É mais prudente pedir ajuda.</i></p>",
text="A escola prepara uma atividade de bem-estar e respeito pelos espaços comuns. A professora propõe que os alunos escrevam conselhos simples: «Respeitem os colegas; não deixem objetos no corredor; peçam ajuda quando precisarem.» A turma organiza as sugestões e coloca um cartaz numa sala. Todos percebem que uma regra deve ser explicada com clareza e respeito.",
graph=[("Observar","Uma necessidade"),("Aconselhar","Proposta respeitosa"),("Agir","Regra explicada")],
method="Pour conseiller, présente la situation puis un geste simple, prudent et réalisable. Une question personnelle de santé doit être orientée vers un professionnel qualifié.",
ex=[("O que a professora propõe à turma?","Que os alunos escrevam conselhos simples."),("Passa para o imperativo negativo (tu): Escreve aqui.","Não escrevas aqui."),("Completa: É melhor que nós ___ (descansar).","descansemos."),("Passa para a voz passiva: A turma organiza a atividade.","A atividade é organizada pela turma."),("Escreve três conselhos para respeitar os espaços comuns da escola.","Exemplo: Respeita os colegas. Não deixes lixo no chão. Pede ajuda quando precisares.")])
]

# Thèmes 1–4 de Première normale avancée (7 fiches, dans l’ordre du tableau p.4–6).
NOR = [
dict(id="familia", title="A família: responsabilidades, relações e mudanças", ico="🏠",
focus="Thème 1 : responsabilités parentales, relations, séparation et famille moderne",
ret=["Parler du rôle des parents et des autres adultes responsables, ainsi que des relations avec les enfants.","Discuter des changements familiaux et de l’éducation après une séparation sans stigmatiser les familles.","Réviser ser/estar, ter/haver, comparatifs, imparfait, présent du subjonctif, impératif et infinitif personnel."],
voc=["a família — la famille","os pais — les parents","os filhos — les enfants de la famille","a separação — la séparation","o divórcio — le divorce","o cuidado — le soin / l’attention"],
context="Thème 1 du tableau Première normale (p.4–5). Les modèles familiaux sont divers : la continuité de l’éducation, du lien et de la protection des enfants compte davantage qu’une forme familiale supposée unique.",
rule="<p><i>A família é diversa; a mãe está em casa.</i> Ser présente ici une caractéristique ; estar décrit une situation. <i>Ela tem dois filhos; há duas escolas no bairro.</i> Haver existentiel est impersonnel (singulier). Imparfait : <i>Antes, conversávamos todas as noites.</i> Comparatif : <i>mais fácil do que; tão importante como.</i></p><p><i>É importante que os adultos escutem os filhos.</i> (conjuntivo) ; <i>É importante escutarmos os outros.</i> (infinitif personnel). Impératif tu : <i>Ouve; não interrompas.</i></p>",
text="Na família de Ana, os adultos vivem em duas casas diferentes. Antes, todos conversavam à mesa ao fim do dia. Agora Ana e o irmão passam parte da semana com cada adulto responsável. Estes procuram combinar horários, ouvir as necessidades dos filhos e manter o contacto com a escola. Ana pensa que o mais importante é sentir-se segura e poder falar com alguém de confiança.",
graph=[("Responsabilidade","Cuidado e educação"),("Relação","Escutar e dialogar"),("Mudanças","Manter segurança e apoio")],
method="Commence par une situation concrète, explique les responsabilités et propose une façon de préserver un dialogue respectueux.",
ex=[("Em quantas casas vivem os adultos responsáveis no texto?","Em duas casas diferentes."),("Completa: ___ (haver, presente) duas escolas e ela ___ (ter) dois filhos.","Há; tem."),("Completa: Antes, nós ___ (conversar, imperfeito) à mesa.","conversávamos."),("Completa: É importante que os adultos ___ (escutar) os filhos.","escutem."),("Escreve três frases sobre uma responsabilidade familiar, utilizando um infinitivo pessoal.","Exemplo: É importante respeitarmos os outros. Os adultos devem ouvir os jovens. Cada família pode organizar os seus horários de modo diferente.")]),
dict(id="mulheres-educacao-trabalho", title="O estatuto da mulher: educação, trabalho e moda", ico="🎓",
focus="Thème 2 (partie 1) : éducation, activité professionnelle, égalité et mode",
ret=["Comprendre une question d’accès à l’éducation et au travail et en expliquer les obstacles.","Éviter de réduire une personne à une apparence vestimentaire ou à un rôle de genre.","Employer prépositions et relatifs, présent du subjonctif et voix active/passive."],
voc=["a educação — l’éducation","o emprego — l’emploi","a formação — la formation","a igualdade — l’égalité","a oportunidade — la possibilité","a moda — la mode"],
context="Thème 2.1, 2.2 et 2.5 de la Première normale (p.5). Le cas scolaire est fictif : on discute les possibilités et les obstacles sans généraliser selon le sexe ou l’apparence.",
rule="<p>Relatifs avec préposition : <i>A escola em que estudo; a pessoa com quem falei; a profissão de que gosto.</i> Selon le verbe, la préposition reste devant le relatif. Conjuntivo présent : <i>É necessário que todos tenham oportunidades.</i></p><p>Active : <i>A escola oferece bolsas.</i> Passive : <i>As bolsas são oferecidas pela escola.</i> L’accord du participe passé suit le sujet de la passive.</p>",
text="Uma associação escolar prepara uma exposição sobre profissões. Os alunos entrevistam pessoas com experiências diferentes. Uma jovem explica que gosta de tecnologia e outra fala da moda e do desenho. O grupo lembra que as capacidades não dependem da aparência. Os cartazes são preparados por alunos e alunas, para que todos possam conhecer várias opções de formação.",
graph=[("Educação","Acesso e informação"),("Trabalho","Competências e escolhas"),("Igualdade","Evitar estereótipos")],
method="Formule le principe, présente un obstacle concret puis propose un moyen d’améliorer l’accès. Ne confonds pas perception et fait.",
ex=[("Sobre que assunto é a exposição escolar?","Sobre profissões."),("Completa: A pessoa ___ (preposição com + relativo) falei gosta de tecnologia.","com quem."),("Completa: É importante que todos ___ (ter) oportunidades.","tenham."),("Passa para a voz passiva: Os alunos preparam os cartazes.","Os cartazes são preparados pelos alunos."),("Redige quatro frases a favor de oportunidades de formação para todos.","Exemplo: Cada pessoa tem interesses próprios. A escola deve informar todos os alunos. A profissão não depende da aparência. É necessário que existam oportunidades justas.")]),
dict(id="mulheres-protecao", title="O estatuto da mulher: dignidade, saúde e proteção", ico="🛡️",
focus="Thème 2 (partie 2) : mariage forcé, santé, exclusion et pratiques nuisibles",
ret=["Comprendre le vocabulaire du consentement, de la dignité et de la protection sans exposer de détails violents.","Identifier l’importance de sources fiables et d’un accompagnement professionnel lors de questions de santé, de violence ou de droit.","Employer pronoms clitiques, futur et imparfait du subjonctif dans des phrases respectueuses."],
voc=["a dignidade — la dignité","o consentimento — le consentement","o casamento forçado — le mariage forcé","a mutilação genital feminina — les mutilations génitales féminines (dont l’excision)","a interrupção da gravidez — l’interruption de grossesse / avortement","a exclusão — l’exclusion"],
context="Thème 2.3 et 2.4 du tableau p.5. Le mariage ne doit pas être imposé et les mutilations génitales féminines n’apportent aucun bénéfice pour la santé ; l’OMS les qualifie de pratique nocive. L’avortement, aussi mentionné dans la circulaire, est abordé comme terme de vocabulaire : toute question médicale ou juridique personnelle nécessite un professionnel qualifié et les règles locales applicables. Il ne s’agit pas de conseil médical ou juridique, ni de demander des récits personnels aux élèves.",
sources=[("https://www.who.int/news-room/fact-sheets/detail/female-genital-mutilation","OMS, mutilations génitales féminines"),("https://www.unicef.org/protection/child-marriage","UNICEF, protection contre le mariage d’enfants"),("https://www.unwomen.org/sites/default/files/Headquarters/Attachments/Sections/Library/Publications/2021/Handbook-on-gender-responsive-police-services-en.pdf#page=136","ONU Femmes, mariage forcé et consentement")],
rule="<p>Pronoms en portugais européen : <i>A escola apoia-a; a escola não a exclui.</i> Conjuntivo imparfait après souhait au passé : <i>Esperávamos que todas fossem ouvidas.</i> Futur du conjuntivo : <i>Quando houver uma dúvida, procuram-se fontes fiáveis.</i> Après se : <i>Se alguém precisar de ajuda, pode procurar uma pessoa adulta de confiança.</i></p>",
text="Numa aula, a professora apresenta palavras relacionadas com a proteção e a dignidade. Explica que ninguém deve ser obrigado a aceitar uma decisão contra a sua vontade. Os alunos aprendem a distinguir os factos de opiniões pessoais e a procurar informação fiável. Se alguém tiver uma preocupação real, a escola poderá indicar-lhe uma pessoa adulta de confiança ou um profissional qualificado. O grupo sabe que não precisa de contar experiências privadas.",
graph=[("Dignidade","Respeito e consentimento"),("Informação","Fontes fiáveis"),("Proteção","Apoio profissional")],
method="Lis les mots et les idées générales du document. Ne demande pas de récits personnels ni de détails traumatisants ; analyse le principe de respect et l’accès à une aide compétente.",
ex=[("Que valores são estudados nesta aula?","A proteção e a dignidade."),("Transforma na negativa: A escola apoia-a.","A escola não a apoia."),("Completa: Se alguém ___ (ter, futuro do conjuntivo) uma preocupação, pode pedir ajuda.","tiver."),("Completa: Esperávamos que todas ___ (ser, imperfeito do conjuntivo) ouvidas.","fossem."),("Escreve três frases gerais sobre respeito e proteção, sem dar informações pessoais.","Exemplo: Todas as pessoas merecem respeito. Ninguém deve ser obrigado a aceitar violência. É importante poder procurar informação e ajuda de confiança.")]),
dict(id="juventude-emprego", title="Educação e juventude: formação e empregabilidade", ico="💼",
focus="Thème 3 (partie 1) : éducation, formation, employabilité et chômage",
ret=["Décrire un projet de formation et des compétences utiles à l’insertion professionnelle.","Distinguer motivation, compétences et informations à vérifier, sans garantir l’accès à un emploi.","Employer la place des pronoms, les présents/futurs/imparfaits du subjonctif et le conseil."],
voc=["a juventude — la jeunesse","a formação — la formation","a empregabilidade — l’employabilité","o desemprego — le chômage","a competência — la compétence","o currículo — le CV / cursus selon le contexte"],
context="Thème 3.1–3.2 du tableau p.5. Le cas est un exemple fictif pour discuter orientation et vie professionnelle, sans données actuelles de marché de l’emploi.",
rule="<p><i>Quero que estudes; quando terminares o curso, poderás candidatar-te; se tivesse mais tempo, faria outro curso.</i> Présent, futur et imparfait du conjuntivo selon le contexte. Pour les verbes irréguliers, distinguer <i>quando fizeres</i> (futur du conjuntivo) et <i>para fazeres</i> (infinitif personnel). Pronoms : <i>Ela ajuda-me; ela não me ajuda hoje.</i></p>",
source="https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/a-confusao-entre-o-infinitivo-pessoal-e-o-futuro-do-conjuntivo/34437", slabel="Ciberdúvidas, infinitif personnel et futur du subjonctif",
text="Mário quer concluir a escola e aprender uma profissão. Visita um centro de formação, pergunta quais são as condições e lê informações sobre os cursos. A orientadora ajuda-o a organizar os seus objetivos. Quando tiver escolhido um percurso, poderá apresentar uma candidatura. Se tivesse dúvidas, voltaria a pedir informações. Sabe que um curso não garante automaticamente um emprego.",
graph=[("Formação","Interesses e competências"),("Orientação","Informar-se e comparar"),("Emprego","Projeto sem garantia")],
method="Rédige un projet en trois parties : compétences et intérêts, formation recherchée, prochaines démarches. Vérifie les informations concrètes.",
ex=[("Porque visita Mário um centro de formação?","Porque quer aprender uma profissão e informar-se sobre os cursos."),("Transforma na negativa: A orientadora ajuda-o.","A orientadora não o ajuda."),("Completa: Quando ___ (ter, eu, futuro do conjuntivo) tempo, lerei os documentos.","tiver."),("Completa: Se nós ___ (ter, imperfeito do conjuntivo) mais tempo, estudaríamos outro curso.","tivéssemos."),("Escreve quatro frases sobre um projeto de formação.","Exemplo: Gosto de aprender línguas. Quero conhecer cursos de comunicação. Quando tiver informações, compararei as opções. Espero que a escola me ajude.")]),
dict(id="juventude-protecao", title="Educação e juventude: prevenção, convivência e valores", ico="🤝",
focus="Thème 3 (partie 2) : violence, délinquance, drogues, protection contre les abus et valeurs",
ret=["Comprendre le vocabulaire de la prévention et du respect en contexte scolaire, sans décrire de conduites dangereuses.","Reconnaître que la protection contre la maltraitance et les abus relève des adultes et professionnels compétents ; aucune victime n’est responsable de l’abus subi.","Formuler une recommandation, un souhait et un conseil à l’aide du subjonctif et de l’impératif."],
voc=["a prevenção — la prévention","a violência — la violence","o crime — le crime","a delinquência juvenil — la délinquance juvénile","as drogas — les drogues","o abuso sexual de crianças — les abus sexuels sur les enfants"],
context="Thème 3.3–3.6 du tableau p.5 : violence, délinquance, drogues, protection face aux abus et valeurs. Les notions sont présentées dans une démarche non graphique de prévention et de recherche d’aide, sans méthode de violence, d’usage de drogue ou d’enquête personnelle. Il n’est pas nécessaire de partager une expérience vécue. Pour une difficulté réelle, solliciter un adulte de confiance et les services compétents.",
source="https://www.unicef.org/protection", slabel="UNICEF, protection de l’enfance",
rule="<p>Impératif affirmatif : <i>Respeita as outras pessoas. Peçam ajuda.</i> Négatif : <i>Não insultes ninguém. Não culpem as vítimas.</i> Souhait : <i>É essencial que os adultos protejam os jovens.</i> Futur du conjuntivo : <i>Se houver um problema, falem com uma pessoa de confiança.</i></p>",
text="Numa turma fictícia, os alunos preparam um cartaz sobre convivência e prevenção. Escrevem que os conflitos não devem ser resolvidos com violência e que cada pessoa merece respeito. A professora recorda que, se houver uma preocupação real, os jovens podem procurar uma pessoa adulta de confiança. Ninguém é obrigado a falar de uma experiência privada na aula. O objetivo é aprender palavras, ouvir os outros e conhecer formas de procurar ajuda.",
graph=[("Respeitar","Não culpar vítimas"),("Escutar","Sem exigir histórias privadas"),("Procurar apoio","Adultos e serviços competentes")],
method="Dans un débat scolaire, respecte la confidentialité. Décris des principes généraux de prévention, formule des conseils sûrs et n’impute pas à l’enfant la responsabilité de se protéger seul.",
ex=[("Qual é o objetivo do cartaz?","A convivência respeitosa e a prevenção."),("Passa para o imperativo negativo (tu): Insulta alguém.","Não insultes ninguém."),("Completa: É essencial que os adultos ___ (proteger) os jovens.","protejam."),("Completa: Se ___ (haver, futuro do conjuntivo) um problema, podem procurar ajuda.","houver."),("Escreve três frases de prevenção e respeito, sem contar experiências pessoais.","Exemplo: Ninguém merece sofrer violência. É importante que os adultos protejam os jovens. Peçam apoio a uma pessoa de confiança quando precisarem.")]),
dict(id="lazeres-viagens", title="Os lazeres: férias, viagens e turismo", ico="🧳",
focus="Thème 4 (partie 1) : vacances, déplacements, tourisme, temps du passé et futur",
ret=["Raconter un séjour et présenter un projet touristique imaginaires en distinguant faits passés et intentions.","Employer prépositions de déplacement, adverbes temporels et futur simple.","Utiliser des comparatifs et des superlatifs pour décrire deux options."],
voc=["as férias — les vacances","o turismo — le tourisme","a praia — la plage","a visita — la visite","o alojamento — l’hébergement","a paisagem — le paysage"],
context="Thème 4.1, 4.2 et 4.4 du tableau p.5–6 : vacances, voyages, tourisme. La classe compare des possibilités fictives, pas des horaires ou tarifs actuels.",
rule="<p><i>Fui a Lisboa; viajei de comboio; passei por uma vila; fiquei num alojamento.</i> Prépositions et contractions : <i>de + o = do; em + a = na.</i> Imparfait : <i>Quando viajávamos, acordávamos cedo.</i> Futur : <i>No próximo ano visitaremos outro lugar.</i> Comparaison : <i>mais tranquilo do que; o percurso mais curto; muito agradável.</i></p>",
text="No ano passado, Inês viajou com a família. O alojamento ficava perto de uma praia e, todos os dias, caminhavam ao fim da tarde. Um dia visitaram um museu e aprenderam algo sobre a região. No próximo período de férias querem conhecer outra localidade. Primeiro compararão os percursos, os interesses e os custos, sem esquecer o respeito pelos lugares visitados.",
graph=[("Passado","Contar o que aconteceu"),("Preferências","Comparar opções"),("Futuro","Descrever um projeto")],
method="Organise le récit autour du lieu, de la période et des activités. Indique les détails qui relèvent d’un plan plutôt que d’une expérience réellement réalisée.",
ex=[("Onde ficava o alojamento de Inês?","Perto de uma praia."),("Completa com a preposição: Viajei ___ comboio.","de."),("Completa: Quando viajávamos, ___ (acordar, imperfeito) cedo.","acordávamos."),("Conjuga no futuro simples: Nós ___ (visitar) outra localidade.","visitaremos."),("Descreve uma viagem imaginária passada e um plano futuro.","Exemplo: No ano passado, visitei uma pequena cidade. O museu era interessante. Nas próximas férias, visitarei outro lugar. Quero aprender sobre a região.")]),
dict(id="lazeres-cultura", title="Os lazeres: leitura, cinema, desporto e jogos", ico="📚",
focus="Thème 4 (partie 2) : activités culturelles, sport, jeux numériques et hasard",
ret=["Présenter plusieurs formes de loisir et justifier une préférence.","Distinguer un jeu de détente d’un jeu d’argent et identifier les risques sans proposer de pari ni de mise.","Employer adverbes, préfixes, suffixes et superlatifs en contexte."],
voc=["a leitura — la lecture","o cinema — le cinéma","o desporto — le sport","o jogo digital — le jeu numérique","o jogo de azar — le jeu de hasard","o tempo livre — le temps libre"],
context="Thème 4.3 du tableau p.5 : loisirs variés, dont jeux numériques et jeux de hasard. L’OMS souligne que les jeux d’argent peuvent entraîner des dommages financiers et sociaux ; la fiche privilégie les activités scolaires sûres et n’inclut aucun pari réel, stratégie de mise ou produit de jeu d’argent.",
source="https://www.who.int/news-room/fact-sheets/detail/gambling", slabel="OMS, risques liés aux jeux d’argent",
rule="<p>Adverbes : <i>frequentemente, raramente, ontem, amanhã, aqui.</i> Préfixes : <i>ler → reler; justo → injusto.</i> Suffixes : <i>leitura; leitor; desportista; livrinho.</i> Le sens peut changer selon le mot. Superlatifs : <i>o jogo mais simples; interessantíssimo; muito interessante.</i></p>",
text="O clube de leitura de uma escola organiza um encontro semanal. Alguns alunos preferem o desporto, outros gostam muito do cinema ou de jogos digitais sem dinheiro. O grupo escolhe atividades gratuitas e decide que vai respeitar o tempo de descanso. A professora explica que os jogos de azar com dinheiro podem causar dificuldades. Os alunos escrevem recomendações de lazer sem incentivar apostas.",
graph=[("Escolher","Leitura, cinema ou desporto"),("Equilibrar","Atividade e descanso"),("Evitar riscos","Lazer sem apostas")],
method="Présente une activité, justifie ton choix, indique un avantage ou une limite et respecte les préférences des autres. Une activité de loisir n’exige pas de mise d’argent.",
ex=[("Que tipo de jogos digitais é referido, e que atividades escolhe o grupo?","Jogos digitais sem dinheiro; o grupo escolhe atividades gratuitas."),("Acrescenta um prefixo para formar o sentido contrário de justo.","injusto."),("Forma uma palavra que significa 'ler outra vez' a partir de ler.","reler."),("Transforma muito interessante num superlativo absoluto sintético.","interessantíssimo (masculin) / interessantíssima (féminin)."),("Recomenda duas atividades de lazer seguras em quatro frases.","Exemplo: Recomendo a leitura porque é agradável. Também gosto de caminhar com os amigos. Podemos organizar uma sessão gratuita de cinema. É importante guardar tempo para descansar.")])
]

def scheme(rows, gc):
    h = 16 + len(rows)*82
    border, bg, ink = ("#8b6118","#fff6e3","#62450d") if gc else ("#2b704e","#e8f7ed","#174e32")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de révision" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="{bg}"/>']
    for i, (head, detail) in enumerate(rows):
        y = 8+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="{border}" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="{ink}">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#344c42">{escape(detail)}</text>')
        if i < len(rows)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="{border}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

def make(d, gc):
    ref = SRC_GC if gc else SRC_NOR
    if d.get("source"):
        ref += f' Repère documentaire : <a href="{escape(d["source"], quote=True)}">{escape(d["slabel"])}</a>.'
    for url,label in d.get("sources", []):
        ref += f' <a href="{escape(url, quote=True)}">{escape(label)}</a>.'
    tag = "GC" if gc else "Normale"
    longtag = "Grands commençants · niveau intermédiaire" if gc else "Normale · niveau avancé"
    c1,c2 = ("#805911","#a97a27") if gc else ("#205e43","#327e5a")
    return dict(slug="portugais-"+("gc-" if gc else "normale-")+d["id"],
                titre="Portugais · "+tag+" · "+d["title"],ico=d["ico"], c1=c1,c2=c2,niveau="Première",
                sous=f"Fiche leçon · Portugais · Première · {longtag} · 5 exercices corrigés",
                source=ref,plain_text=True,exo_anchor=True,repere_title="Repères linguistiques",
                repere_columns=["Objectif", "Notions"],extra_css=CSS,retenir=[escape(x) for x in d["ret"]],
                formules=[[dt("Objectif de la fiche"),hl(escape(d["focus"]))]],vocab=[escape(v) for v in d["voc"]],
                sections=[
                    ("Parcours et contexte", f'<p><b>{longtag} uniquement.</b> '+escape(d["context"])+"</p>"),
                    ("Gramática e comunicação", '<div lang="pt-PT">'+(d["rule"] if d["rule"].startswith("<p>") else "<p>"+d["rule"]+"</p>")+"</div>"),
                    ("Leitura · texto original", '<p lang="pt-PT">'+escape(d["text"])+'</p><p><small>Support pédagogique original écrit pour l’entraînement, non extrait d’une annale.</small></p>'),
                    ("Schéma de synthèse",fig(scheme(d["graph"],gc),"Repères de révision propres à ce parcours.")),
                ],
                exemples=[("Pour s’entraîner à l’oral", '<p>Lis le texte, puis demande à un camarade de te le relire sans regarder. Résume-le en deux phrases en portugais. Pour les sujets sensibles, discute uniquement des idées générales du document et ne demande jamais de récits personnels.</p>')],
                methode=[escape(d["method"])],
                pieges=["Ne traduis pas mot à mot : vérifie la place des pronoms, les formes verbales, les accords et les contractions.", "Ne mélange pas les modules GC (intermédiaire) et normale (avancé). Suis la progression du professeur."],
                exercices=[(f'<span lang="pt-PT">{escape(q)}</span>',f'<p lang="pt-PT">{escape(a)}</p>') for q,a in d["ex"]])

POR_GC = [make(d, True) for d in GC]
POR_NOR = [make(d, False) for d in NOR]
POR_PREM = POR_GC + POR_NOR
POR_L = POR_PREM
POR_S = POR_PREM
