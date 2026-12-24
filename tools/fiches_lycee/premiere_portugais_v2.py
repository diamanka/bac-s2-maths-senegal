# -*- coding: utf-8 -*-
"""Enrichissement Première portugais : GC intermédiaire / normale avancée.
Conserve source, slugs, 60 exercices et contenus historiques. 48 activités inédites.
Les thèmes et leur ordre suivent la circulaire IGEF du 21/03/2025 telle que documentée
dans le module de base. Les découpages et documents sont des supports non officiels.
"""
from copy import deepcopy
from html import escape
from .modele import table, fig
from .premiere_portugais import POR_GC as OLD_GC, POR_NOR as OLD_NOR

ADDITIONS = {
"portugais-gc-rotina": (
"Horaires et rendez-vous : lire un emploi du temps",
'<p lang="pt-PT">A biblioteca abre às nove horas. Awa tem aulas até ao meio-dia. Às duas da tarde, ela encontra-se com a colega na biblioteca. Ao fim da tarde, voltam para casa de autocarro.</p>'
+table(["Hora","Atividade"],[["09:00","Abertura da biblioteca"],["12:00","Fim das aulas"],["14:00","Encontro"],["17:00","Regresso (previsto)"]])
+'<p>En portugais européen, <i>à uma</i> mais <i>às duas</i> ; <i>ao meio-dia</i> et <i>à meia-noite</i>. Avec les verbes pronominaux affirmatifs, le pronom suit normalement le verbe conjugué : <i>encontro-me</i> ; avec négation : <i>não me encontro</i>.</p>',
[
("Awa pode encontrar a colega às onze da manhã? Justifica com dois elementos.", "Não: tem aulas até ao meio-dia e o encontro está marcado para as duas da tarde."),
("Transforma: Encontro-me com a colega às duas. Usa a negativa e outra hora.", "Não me encontro com a colega às duas. Encontro-me com ela às três."),
("Em pares: pede e dá duas informações sobre o horário, sem olhar para a tabela durante a resposta.", "A: A que horas acaba a aula? B: Ao meio-dia. A: Como voltam para casa? B: De autocarro."),
("Escreve um aviso de três linhas para mudar o encontro para as quatro, indicando o lugar.", "Exemplo: Atenção! Hoje encontramo-nos às quatro da tarde na biblioteca. Voltamos para casa depois das cinco.")
]),
"portugais-gc-passado": (
"Événement et arrière-plan : une journée différente",
'<p lang="pt-PT">Durante a semana, Rui acordava às seis e ia para a escola com a irmã. Na terça-feira passada, o autocarro chegou tarde. Enquanto esperavam, os dois conversavam com um vizinho. Finalmente, apanharam outro autocarro.</p>'
+table(["Situação ou hábito","Facto situado"],[["acordava, ia, esperavam","chegou, apanharam"],["era / estava / tinha","foi / esteve / teve"]])
+'<p>Les marqueurs <i>enquanto</i> et <i>finalmente</i> structurent le récit. Un verbe à l’imparfait décrit une situation en cours ; le parfait simple peut marquer un événement isolé qui interrompt le cadre.</p>',
[
("Explica a diferença entre chegava tarde todos os dias e chegou tarde na terça-feira.", "Chegava descreve um hábito; chegou apresenta um facto situado numa terça-feira."),
("Reescreve: Acordo cedo e vou para a escola. Começa por Antigamente e acrescenta um facto de ontem.", "Antigamente acordava cedo e ia para a escola. Ontem fui para a escola mais tarde."),
("Enquanto eles (esperar), o autocarro (chegar). Escolhe tempos adequados e explica.", "Enquanto eles esperavam, o autocarro chegou. A espera estava em curso; a chegada é o acontecimento situado."),
("Conta oralmente uma história inventada de quatro frases: hábito, problema, ação e resultado.", "Exemplo: Eu ia sempre a pé. Ontem chovia muito. Pedi ajuda a uma colega. Chegámos juntos à escola.")
]),
"portugais-gc-recordacoes": (
"Comparer des habitudes sans généraliser",
'<p lang="pt-PT">Na associação de bairro, os sócios guardavam notícias num caderno. Há dois anos, criaram um boletim digital. Agora distribuem os dois formatos: o papel chega a quem não usa a Internet, e a versão digital permite consultar edições anteriores.</p><p>Le texte n’oppose pas le passé à la modernité de manière absolue. <i>Enquanto</i> peut introduire un contraste, <i>também</i> un ajout, <i>por isso</i> une conséquence. Comparaisons : <i>mais acessível do que; tão útil como; menos cómodo do que</i>.</p>',
[
("Porque conservam o papel se já têm uma publicação digital? Justifica com o texto.", "Porque o papel chega às pessoas que não usam a Internet."),
("Une as frases com enquanto: O papel chega a alguns leitores. A versão digital permite consultas antigas.", "O papel chega a alguns leitores, enquanto a versão digital permite consultar edições anteriores."),
("Corrige e justifica: A edição digital é mais útil como o papel.", "A edição digital é mais útil do que o papel, ou tão útil como o papel. Sem indicar para quem e em que situação, a comparação fica demasiado geral."),
("Escreve quatro frases comparando duas formas de guardar recordações, com uma concessão ou contraste.", "Exemplo: A fotografia em papel é fácil de mostrar. O ficheiro digital ocupa menos espaço físico. No entanto, pode perder-se se não houver uma cópia. Para mim, os dois formatos são úteis.")
]),
"portugais-gc-planificar": (
"Préparer une invitation avec une réponse",
'<p lang="pt-PT"><b>Mensagem A</b> — Olá, Binta! No sábado, vamos visitar a biblioteca municipal. Encontramo-nos à entrada às dez. Queres vir? Confirma até sexta-feira.</p><p lang="pt-PT"><b>Mensagem B</b> — Obrigada pelo convite! De manhã não posso. Encontrar-nos-emos depois do almoço? Podes enviar-me a localização?</p><p>Le futur simple peut exprimer une promesse ou une prévision ; le futur proche est fréquent pour un projet concret. <i>Encontrar-nos-emos</i> est une formulation avec mesóclise, plus formelle. Lorsqu’un interrogatif attire le pronom, on dit <i>Onde nos encontraremos?</i></p>',
[
("O convite foi aceite para as dez? Cita a justificação e a alternativa.", "Não. Binta diz que de manhã não pode e propõe um encontro depois do almoço."),
("Transforma em pergunta com Onde: Encontrar-nos-emos à entrada.", "Onde nos encontraremos? O interrogativo atrai o pronome."),
("Duas pessoas querem datas diferentes. Escrevam oralmente uma proposta e uma resposta, com confirmação.", "A: Podemos encontrar-nos no domingo às três? B: Sim, parece-me bem. A: Confirmarei a hora amanhã."),
("Redige uma mensagem de alteração do programa: informa o novo horário, pede confirmação e usa um pronome.", "Exemplo: Olá! Vamos encontrar-nos à entrada às duas da tarde. Envio-te o novo programa. Podes confirmar até sexta-feira?")
]),
"portugais-gc-conselhos": (
"Transformer une règle en conseil",
'<p lang="pt-PT">O clube de leitura quer organizar a sala. Um cartaz sugere: «Guardem os livros depois da leitura. Não deixem papéis nas mesas. É importante que todos colaborem.»</p>'
+table(["Ordem (tu)","Conselho / pedido coletivo"],[["Guarda o livro.","É melhor guardarmos os livros."],["Não deixes papéis.","É importante que não deixemos papéis."],["Pede ajuda.","Podemos pedir ajuda."]])
+'<p>Le conseil est une recommandation ; l’impératif peut être plus direct. Avec <i>é importante que</i>, utiliser le subjonctif ; l’infinitif personnel permet parfois une reformulation équivalente.</p>',
[
("Identifica duas instruções e uma finalidade implícita do cartaz.", "Guardar livros e não deixar papéis nas mesas. A finalidade é manter a sala organizada para todos."),
("Reformula para incluir quem fala: É importante que todos colaborem. Usa o infinitivo pessoal de nós.", "É importante colaborarmos todos."),
("Passa para a voz passiva: Os alunos guardam os livros depois da leitura.", "Os livros são guardados pelos alunos depois da leitura."),
("Em grupo, escreve duas instruções e um conselho para melhorar a sala de estudo. Explica a finalidade.", "Exemplo: Arrumem os materiais. Não deixem objetos no corredor. É melhor que todos respeitem o silêncio. Assim todos podem estudar.")
]),
"portugais-normale-familia": (
"Lire deux points de vue et argumenter",
'<p lang="pt-PT"><b>Joana:</b> «Os horários dos adultos mudaram. Gostaria que combinássemos as tarefas com antecedência.»</p><p lang="pt-PT"><b>Paulo:</b> «Concordo, mas nem todos têm tempo livre à mesma hora. Podemos fazer uma tabela flexível e revê-la ao domingo.»</p><p>Le raisonnement peut comporter un accord partiel, une objection et une solution. <i>Gostaria que</i> appelle l’imparfait du subjonctif ; <i>é importante que</i> suivi du présent exprime une nécessité actuelle.</p>',
[
("As duas opiniões são incompatíveis? Justifica citando a solução proposta.", "Não necessariamente. Joana quer planear as tarefas; Paulo propõe uma tabela flexível que pode ser revista aos domingos."),
("Reformula: É necessário que nós combinemos as tarefas. Usa o infinitivo pessoal.", "É necessário combinarmos as tarefas."),
("Completa e explica: Joana gostaria que todos (participar). Hoje é importante que todos (participar).", "participassem; participem. Gostaria que exprime um desejo em construção condicional; é importante que exprime necessidade atual."),
("Escreve uma intervenção de cinco frases numa reunião fictícia: acordo parcial, dificuldade, proposta e justificação.", "Exemplo: Concordo com a ideia de distribuir as tarefas. Contudo, os horários são diferentes. Gostaria que fizéssemos um plano flexível. É importante que todos possam participar. Assim, podemos repartir o trabalho de maneira justa.")
]),
"portugais-normale-mulheres-educacao-trabalho": (
"Comparer une annonce et un témoignage",
'<p lang="pt-PT"><b>Aviso fictício:</b> «Clube de ciência: inscrições abertas a todos os alunos. A seleção baseia-se no interesse e na disponibilidade.»</p><p lang="pt-PT"><b>Testemunho fictício:</b> «Eu gostava de participar, mas não conhecia o clube. Uma colega informou-me sobre as inscrições.»</p><p>Un accès formellement ouvert n’assure pas à lui seul que toute personne ait reçu la même information. Enchaîner <i>embora</i> + subjonctif, <i>por isso</i> + indicatif, puis une proposition concrète.</p>',
[
("Que obstáculo surge no testemunho? É uma regra de exclusão indicada no aviso?", "A estudante não conhecia o clube. O aviso não estabelece uma regra de exclusão; o obstáculo apontado é a falta de informação."),
("Completa: Embora o clube (estar) aberto a todos, algumas pessoas não o conhecem.", "esteja, presente do conjuntivo."),
("Transforma: A direção envia os avisos aos alunos. Usa voz passiva e depois um relativo com preposição.", "Os avisos são enviados aos alunos pela direção. Exemplo: São avisos de que os alunos precisam."),
("Redige uma proposta de cinco frases para melhorar a informação sobre oportunidades escolares, usando uma concessão e um conjuntivo.", "Exemplo: Embora as inscrições estejam abertas, nem todos recebem informação. É necessário que os avisos sejam divulgados em todas as turmas. Podemos criar um quadro de informações. Os alunos poderão fazer perguntas. Assim, a participação será mais acessível.")
]),
"portugais-normale-mulheres-protecao": (
"Reformuler un message de respect et d’information",
'<p lang="pt-PT">Um grupo de alunos revê um cartaz escolar fictício: «Cada pessoa merece respeito. Quando houver uma dúvida, procurem fontes fiáveis. Se alguém precisar de apoio, pode falar com uma pessoa adulta de confiança ou com um profissional qualificado.»</p><p>Le document traite exclusivement de vocabulaire et d’accès à l’information ; aucune expérience personnelle ne doit être racontée. Le futur du subjonctif marque une condition possible, tandis que <i>se tivesse… poderia</i> introduit une hypothèse.</p>',
[
("Qual é a finalidade do cartaz? Indica duas ações gerais propostas.", "Promover respeito e informação fiável: procurar fontes fiáveis e conversar com uma pessoa adulta de confiança ou profissional qualificado."),
("Distingue informação de opinião: O cartaz recomenda fontes fiáveis. Acho o cartaz bem escrito.", "A primeira frase descreve uma informação verificável no documento; a segunda exprime uma opinião pessoal."),
("Transforma a hipótese: Se alguém precisar de apoio, poderá pedir informação. Usa imperfeito do conjuntivo e condicional.", "Se alguém precisasse de apoio, poderia pedir informação."),
("Reescreve este aviso de forma respeitosa, sem exigir relatos privados: Todos devem contar a sua experiência.", "Exemplo: Ninguém é obrigado a contar experiências privadas. Podem participar discutindo ideias gerais. Se alguém tiver dúvidas reais, pode procurar apoio qualificado.")
]),
"portugais-normale-juventude-emprego": (
"Préparer un CV et une demande de formation",
'<p lang="pt-PT"><b>Oferta fictícia:</b> Oficina de comunicação, aos sábados. Condições: saber ler e escrever em português básico, disponibilidade e interesse em trabalho de grupo. A candidatura deve incluir uma apresentação breve.</p>'
+table(["CV fictício","Informação"],[["Nome","M. Diop"],["Formação","Ensino secundário (em curso)"],["Competências","Português, informática básica"],["Interesses","Comunicação, trabalho de grupo"],["Disponibilidade","Sábado de manhã"]])
+'<p>Utiliser uniquement les informations scolaires utiles dans une candidature fictive ; aucune donnée personnelle réelle n’est demandée ici. <i>Quando fizer</i> est futur du subjonctif ; <i>para fazer</i> peut être infinitif personnel (avec <i>eu</i> implicite), et <i>para fazermos</i> distingue le pluriel.</p>',
[
("O perfil fictício parece cumprir as condições? Indica informação confirmada e informação a verificar.", "Tem português, interesse em trabalho de grupo e disponibilidade no sábado de manhã. É necessário verificar se o horário completo coincide e qual é o nível de português exigido."),
("Completa: Quando eu (fazer) a candidatura, vou revê-la; para nós (fazer) a candidatura, precisamos de informação.", "fizer (futuro do conjuntivo); fazermos (infinitivo pessoal)."),
("Corrige: A orientadora não ajuda-me. Explica a regra e escreve uma afirmativa.", "A orientadora não me ajuda. A negação atrai o pronome; na afirmativa: A orientadora ajuda-me."),
("Escreve um e-mail de candidatura fictícia, com saudação, duas competências, disponibilidade, pergunta e despedida.", "Exemplo: Exmos. Senhores, gostaria de participar na oficina. Estudo português e tenho conhecimentos básicos de informática. Tenho disponibilidade aos sábados de manhã. Podem confirmar o horário, por favor? Com os melhores cumprimentos, M. Diop.")
]),
"portugais-normale-juventude-protecao": (
"Choisir des formulations respectueuses",
'<p lang="pt-PT">A turma fictícia prepara um documento sobre convivência. O primeiro grupo escreve: «É essencial que os adultos protejam os jovens.» O segundo acrescenta: «Se houver um problema, procurem uma pessoa adulta de confiança. Não culpem as vítimas.» Todos concordam em não pedir relatos privados.</p><p>Pour un message de prévention, distinguer la règle, le souhait et la condition. L’objectif linguistique est le respect, non une description de conduites dangereuses. La personne victime n’est pas responsable de ce qu’elle subit.</p>',
[
("Que princípio orienta a discussão sobre experiências privadas? Justifica.", "Não se pedem relatos privados. A turma discute ideias gerais e promove uma convivência respeitosa."),
("Reformula com infinitivo pessoal: É necessário que respeitemos a privacidade.", "É necessário respeitarmos a privacidade."),
("Transforma em conselho polido: Não culpem as vítimas. Usa É essencial que.", "É essencial que não culpem as vítimas."),
("Em pares, preparem oralmente três mensagens gerais para um cartaz: respeito, confidencialidade e apoio adulto.", "Exemplo: Respeitem todos os colegas. Não exijam relatos privados. Se houver uma preocupação, é importante procurar uma pessoa adulta de confiança ou apoio profissional.")
]),
"portugais-normale-lazeres-viagens": (
"Comparer deux propositions de sortie fictives",
table(["Opção","Duração","Atividade","Custo fictício"],[["A","2 horas","Museu","1 000 FCFA"],["B","3 horas","Passeio guiado","500 FCFA"]])
+'<p lang="pt-PT">O grupo tem três horas disponíveis e prefere uma atividade ligada à história. Alguns alunos também querem gastar pouco. Antes de decidir, verificarão se o passeio inclui explicações históricas.</p><p>Une comparaison argumentée s’appuie sur plusieurs critères : <i>mais barato</i>, <i>menos demorado</i>, <i>tão interessante como</i>. Le prix et les horaires sont inventés pour l’exercice ; on ne propose aucune sortie réelle.</p>',
[
("Qual opção é mais barata? E qual é menos demorada? Justifica com os dados.", "A opção B é mais barata (500 contra 1 000 FCFA). A opção A é menos demorada (duas contra três horas)."),
("Explica por que o grupo ainda não pode escolher apenas com os dados da tabela.", "Quer uma atividade ligada à história; falta confirmar se o passeio inclui explicações históricas."),
("Escreve uma frase de futuro e uma de hipótese usando viajar de e passar por.", "Exemplo: Amanhã viajaremos de autocarro. Se tivéssemos tempo, passaríamos por outra localidade."),
("Redige uma recomendação de cinco frases, comparando as duas opções e indicando o que deve ser confirmado.", "Exemplo: O museu dura menos tempo. O passeio guiado é mais barato. Como gostamos de história, prefiro o museu. Contudo, o passeio também pode ser interessante. Antes de escolher, devemos confirmar o conteúdo da visita.")
]),
"portugais-normale-lazeres-cultura": (
"Élaborer un programme culturel gratuit et accessible",
'<p lang="pt-PT">O clube escolar propõe três atividades gratuitas: leitura às quartas-feiras, desporto às sextas e cinema uma vez por mês. Os alunos podem escolher uma ou duas atividades. Uma aluna prefere a leitura porque pode escolher livros diferentes; outro prefere o desporto porque gosta de atividades em grupo.</p><p>La formation des mots enrichit l’expression : <i>ler → releitura</i> (re- + leitura), <i>cultura → cultural</i>, <i>organizar → organização</i>, <i>regular → regularmente</i>. Une même base peut donner plusieurs catégories grammaticales.</p>',
[
("Compara as preferências dos dois alunos e explica se precisam de escolher a mesma atividade.", "Uma aluna prefere a leitura e outro prefere o desporto; não precisam de escolher a mesma atividade, pois o clube admite escolhas diferentes."),
("Classifica em nome ou adjetivo: cultura, cultural, organização. Forma um advérbio a partir de regular.", "cultura e organização: nomes; cultural: adjetivo; regularmente: advérbio."),
("Reformula usando um comparativo e uma razão: A leitura é interessante. O cinema também é interessante.", "Exemplo: A leitura é tão interessante como o cinema, porque ambas as atividades permitem descobrir histórias."),
("Escreve um anúncio cultural de cinco frases sem dinheiro nem apostas, com horário, duas opções e uma forma de participação.", "Exemplo: O clube escolar organiza atividades gratuitas. À quarta-feira, temos leitura. À sexta-feira, há desporto. Para participar, basta falar com a equipa do clube. Escolhe a atividade que mais te interessa.")
]),
}

def enrich(base):
    item = deepcopy(base)
    name, body, activities = ADDITIONS[item["slug"]]
    item["sections"].append((name, body + '<p><small>Support pédagogique original ajouté pour l’entraînement. Les informations chiffrées, personnages et annonces sont fictifs.</small></p>'))
    item["exercices"].extend((f'<span lang="pt-PT">{escape(q)}</span>', f'<p lang="pt-PT">{escape(a)}</p>') for q,a in activities)
    item["sous"] = item["sous"].replace("5 exercices corrigés", "9 exercices corrigés")
    item["source"] += " Enrichissement : activités de compréhension, interaction et expression originales, conçues pour le parcours indiqué et non présentées comme contenu exhaustif de la circulaire."
    item["methode"].append("Pour une réponse développée, annonce ton idée, cite un indice du support, puis justifie ou propose un exemple. À l’oral, reformule plutôt que réciter.")
    item["extra_css"] += ".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}"
    return item

POR_GC = [enrich(x) for x in OLD_GC]
POR_NOR = [enrich(x) for x in OLD_NOR]
POR_PREM = POR_GC + POR_NOR
POR_L = POR_PREM
POR_S = POR_PREM
assert len(POR_GC)==5 and len(POR_NOR)==7 and len(ADDITIONS)==12
assert all(len(x["exercices"])==9 for x in POR_PREM)
