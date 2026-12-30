# -*- coding: utf-8 -*-
"""Anglais Première : 9 thèmes du référentiel CNA + 4 ateliers transversaux.
Les thèmes L/S sont filtrés séparément ; les cours et exercices sont originaux.
"""
from html import escape
from .modele import fig, dt, hl

SRC = ('Référentiel : Commission nationale pour l’anglais (CNA), ministère de l’Éducation du Sénégal, '
       '4e édition révisée, mars 2017, Première p. 20–22. '
       '<a href="../../lycee/premiere/anglais-programme.html">Consulter le programme et les sources</a>. '
       'Supports originaux non officiels, à faire relire par ton professeur.')
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#bad1ff}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")
DATA = [
 {
  "num": 1,
  "id": "jobs",
  "title": "Work, trades and careers",
  "stream": "LS",
  "ico": "🧰",
  "focus": "Jobs and training • Employment and migration",
  "ret": [
   "Distinguish a job, a trade and a career; describe present duties and past experience.",
   "Ask appropriate interview questions and explain future plans.",
   "Use present simple for routines, present perfect for experience, and past simple for dated events."
  ],
  "voc": [
   "apprentice — apprenti",
   "skills — compétences",
   "vacancy — poste vacant",
   "wage — salaire",
   "unemployment — chômage",
   "vocational training — formation professionnelle"
  ],
  "rule": "<p><b>Present simple:</b> She repairs bicycles every day. <b>Past simple:</b> She started in 2024. <b>Present perfect:</b> She has worked here for two years (still relevant now). Questions: Do you repair bikes? Why did you apply? Have you worked with customers?</p><p>If I complete the training, I will apply for a job (real future possibility).</p>",
  "text": "Awa is an apprentice in a small repair shop in Thiès. She helps customers, learns to diagnose mechanical problems and keeps a record of parts. Last year, she completed a short training course. She has improved her English because some customers use it. If she passes her final assessment, she will apply for a position at another workshop. Her friend Moussa is considering training in electricity rather than moving to another city immediately.",
  "graph": [
   [
    "Skills and interests",
    "What can I do?"
   ],
   [
    "Training and experience",
    "Learn and practise"
   ],
   [
    "Application and interview",
    "Present evidence"
   ],
   [
    "Employment or further study",
    "Choose the next step"
   ]
  ],
  "method": "Pour un entretien : prépare une présentation, indique une expérience précise, pose une question sur le poste, remercie l'interlocuteur. Pour un CV, organise les rubriques contact, formation, compétences et expériences ; ne fabrique pas d'expérience.",
  "ex": [
   [
    "What has Awa improved, and why?",
    "She has improved her English because some customers use it."
   ],
   [
    "Complete: She ____ (start) the course last year; she ____ (work) here since January.",
    "started; has worked / has been working."
   ],
   [
    "Form a question: Moussa is considering training in electricity.",
    "What is Moussa considering?"
   ],
   [
    "Complete: If I finish the training, I ____ (apply) for the job.",
    "will apply."
   ],
   [
    "Write a 4-line application email for a fictional apprenticeship.",
    "Example: Dear Sir or Madam, I am applying for the apprenticeship advertised at your workshop. I am interested in repair work and I enjoy helping customers. I would welcome an interview. Yours faithfully, Awa Ndiaye."
   ]
  ]
 },
 {
  "num": 2,
  "id": "leisure",
  "title": "Free time and entertainment",
  "stream": "L",
  "ico": "🎭",
  "focus": "Hobbies and sports • Arts, media and leisure",
  "ret": [
   "Talk about preferences and free-time activities.",
   "Use modals for advice, permission and prohibition; use would rather for preferences.",
   "Use enjoy + -ing, want + to-infinitive; distinguish mustn't from don't have to."
  ],
  "voc": [
   "leisure — loisirs",
   "audience — public",
   "exhibition — exposition",
   "performance — représentation",
   "membership — adhésion",
   "volunteer — bénévole"
  ],
  "rule": "<p>I enjoy reading plays. I want to join a drama club. I'd rather watch a match than play it. You should make time for rest. You mustn't disturb the audience (prohibition); you don't have to buy a ticket (no obligation).</p><p>Wish + past simple expresses an unreal present: I wish I had more free time.</p>",
  "text": "The youth centre in Saint-Louis offers a film club on Fridays and a debate club on Saturdays. Mariama enjoys watching films, but she would rather take part in the debate club because she wants to improve her public speaking. The clubs are free, so participants do not have to pay. They must, however, respect the other members. The centre also organises an exhibition of local artists once a month.",
  "graph": [
   [
    "What do I enjoy?",
    "Reading, sport, theatre"
   ],
   [
    "What are my choices?",
    "Time and cost"
   ],
   [
    "How do I express it?",
    "Enjoy, prefer, would rather"
   ]
  ],
  "method": "Dans un dialogue, annonce ton choix, donne deux raisons et réagis poliment à la préférence d'autrui. Savoir accepter ou refuser une suggestion : That's a good idea / I'd prefer something else.",
  "ex": [
   [
    "Why does Mariama prefer the debate club?",
    "She wants to improve her public speaking."
   ],
   [
    "Choose: I enjoy (read / reading / to read) novels.",
    "reading."
   ],
   [
    "Rewrite using would rather: I prefer playing football to watching it.",
    "I'd rather play football than watch it."
   ],
   [
    "Express prohibition: It is forbidden to interrupt a speaker.",
    "You mustn't interrupt a speaker."
   ],
   [
    "Write a short dialogue suggesting a weekend activity and politely disagreeing.",
    "Example: Shall we visit the museum? — I'd rather go to the film club, because the new film sounds interesting. — That's fine. Can we visit the museum next week?"
   ]
  ]
 },
 {
  "num": 3,
  "id": "economy",
  "title": "Economy and consumption",
  "stream": "LS",
  "ico": "📊",
  "focus": "Shopping and prices • Development and agriculture",
  "ret": [
   "Compare prices, quantities and information in a simple table.",
   "Use countable and uncountable nouns, quantifiers and comparisons.",
   "Give reasons and propose solutions in a short problem–solution paragraph."
  ],
  "voc": [
   "price — prix",
   "budget — budget",
   "income — revenu",
   "household — ménage",
   "goods — biens",
   "sustainable — durable"
  ],
  "rule": "<p>Many customers / much water; a few bags / a little rice. How much does it cost? How many bags are there? The local shop is cheaper than the supermarket. The market has the lowest price. Therefore introduces a consequence; however introduces a contrast.</p><p>Passive: Rice is grown in several regions; vegetables were sold yesterday.</p>",
  "text": "A school cooperative compares the prices of a basket containing rice, oil and vegetables. In a fictional survey, the basket costs 5,000 CFA francs at stall A and 5,600 at stall B. Stall B is closer to the school. The students decide that price is not the only factor: transport, food quality and the ability to buy small quantities also matter. They suggest comparing total costs before shopping.",
  "graph": [
   [
    "Stall A",
    "5,000 CFA (fictional)"
   ],
   [
    "Stall B",
    "5,600 CFA (fictional)"
   ],
   [
    "Difference",
    "600 CFA before travel"
   ]
  ],
  "method": "Pour commenter un tableau : titre et unités, comparaison chiffrée, une interprétation prudente. A costs 600 CFA less than B. The table does not tell us the quality of the goods.",
  "ex": [
   [
    "How much more does the basket cost at stall B?",
    "600 CFA francs."
   ],
   [
    "Choose: How (much / many) rice does the cooperative buy?",
    "much (rice is uncountable in this context)."
   ],
   [
    "Change to passive: The cooperative compares the prices.",
    "The prices are compared by the cooperative."
   ],
   [
    "Complete: Stall B is closer; ____ , stall A is cheaper.",
    "however."
   ],
   [
    "Write 3 sentences advising a shopper how to compare two stalls.",
    "Example: First, compare the cost of the same quantities. Then include the cost of transport. Finally, consider quality before deciding."
   ]
  ]
 },
 {
  "num": 4,
  "id": "health-environment",
  "title": "Health, welfare and environment",
  "stream": "LS",
  "ico": "🌱",
  "focus": "Cleanliness and well-being • Pollution and public action",
  "ret": [
   "Describe a problem, make a plan and suggest reasonable action.",
   "Use present progressive for current actions, passive for processes, future for plans.",
   "Use should, could and need to to make suggestions, not unsupported medical claims."
  ],
  "voc": [
   "waste — déchets",
   "pollution — pollution",
   "well-being — bien-être",
   "clean-up — nettoyage",
   "reusable — réutilisable",
   "prevention — prévention"
  ],
  "rule": "<p>People are collecting waste now. The streets are cleaned every week (present passive). The club will organise a clean-up next month. We should reduce litter. We could place labelled bins near the entrance. To express purpose: We are raising awareness to keep the school clean.</p>",
  "text": "A class has noticed that litter collects near the school entrance after lunch. The students are interviewing their classmates and counting discarded wrappers. They plan to organise a clean-up and make posters explaining how to use the bins. Their teacher reminds them to avoid handling dangerous waste and to ask a responsible adult for help. They will compare the number of wrappers before and after the campaign.",
  "graph": [
   [
    "Observe the problem",
    "Count wrappers"
   ],
   [
    "Plan a response",
    "Bins and awareness"
   ],
   [
    "Act safely",
    "Adult supervision"
   ],
   [
    "Evaluate",
    "Compare counts"
   ]
  ],
  "method": "Décris le problème avec des observations, propose deux solutions réalisables puis un indicateur simple. Évite les affirmations sans preuve. Pour un processus, utilise first, next, finally.",
  "ex": [
   [
    "What are the students counting?",
    "Discarded wrappers."
   ],
   [
    "Complete: They ____ (interview) classmates right now.",
    "are interviewing."
   ],
   [
    "Rewrite: The students will make posters explaining the bins. (passive)",
    "Posters explaining the bins will be made by the students."
   ],
   [
    "Give advice in English about unsafe waste.",
    "They should ask a responsible adult for help; they should not handle dangerous waste."
   ],
   [
    "Write a four-sentence campaign proposal.",
    "Example: We have noticed litter near the entrance. We should provide labelled bins and inform students. The class could organise a supervised clean-up. We will compare the number of wrappers before and after the campaign."
   ]
  ]
 },
 {
  "num": 5,
  "id": "events-changes",
  "title": "Events and changes",
  "stream": "L",
  "ico": "🌍",
  "focus": "History and independence • Contemporary society and civic life",
  "ret": [
   "Distinguish events, opinions and consequences; organise a short narrative in chronological order.",
   "Use past simple and past perfect to order past events.",
   "Report statements and questions and explain change without inventing evidence."
  ],
  "voc": [
   "independence — indépendance",
   "citizenship — citoyenneté",
   "change — changement",
   "witness — témoin",
   "evidence — preuve",
   "community — communauté"
  ],
  "rule": "<p>Past simple: The project began in June. Past perfect: the group had gathered information before the meeting began. Reported speech: He said, 'I am ready.' → He said he was ready. She asked, 'Where did they meet?' → She asked where they had met.</p><p>Keep time references clear: yesterday → the day before, when the reporting time has changed.</p>",
  "text": "A history club interviews three residents about how their town has changed. One resident remembers walking to school. Another says that new roads have made travel easier. The students compare these memories with dated photographs. They do not assume that one person's experience describes every resident. At the end, they present a short report and clearly distinguish recorded facts from personal memories.",
  "graph": [
   [
    "Evidence",
    "Interviews and photos"
   ],
   [
    "Timeline",
    "Before → now"
   ],
   [
    "Interpretation",
    "Change and continuity"
   ]
  ],
  "method": "Pour raconter un événement : quand, où, qui, quoi, conséquences ; comparer plusieurs sources si possible. Indique les opinions comme opinions (according to, she believes).",
  "ex": [
   [
    "What two kinds of evidence do the students compare?",
    "Residents' memories and dated photographs."
   ],
   [
    "Complete: Before the meeting began, they ____ (collect) photos.",
    "had collected."
   ],
   [
    "Report: 'I remember the old road,' she said.",
    "She said that she remembered the old road."
   ],
   [
    "Report: 'Where did you go to school?' he asked her.",
    "He asked her where she had gone to school."
   ],
   [
    "Write a brief report of a fictional change in your town with one fact and one opinion.",
    "Example: The library opened last year (a factual claim in the fictional situation). One student said she found the new library useful (her opinion). The club should compare more residents' experiences."
   ]
  ]
 },
 {
  "num": 6,
  "id": "heritage",
  "title": "Cultural heritage",
  "stream": "L",
  "ico": "🏛️",
  "focus": "Traditions and celebrations • Shared values and tolerance",
  "ret": [
   "Describe cultural practices respectfully, without assuming all people share the same customs.",
   "Express past habits with used to and present familiarity with be used to.",
   "Justify opinions and give examples using because, although and for instance."
  ],
  "voc": [
   "heritage — patrimoine",
   "custom — coutume",
   "craft — artisanat",
   "celebration — fête",
   "tolerance — tolérance",
   "solidarity — solidarité"
  ],
  "rule": "<p>My grandmother used to tell stories in the evening (past habit). I am used to hearing different languages (familiarity + noun/-ing). Although the festival is popular, not everyone attends. We should respect different traditions because communities are diverse.</p><p>Adjectives describing feelings: I was surprised by the exhibition; I felt proud of the work.</p>",
  "text": "At a fictional community heritage day, students interview craftspeople, listen to family stories and display photographs of local events. They prepare short notes explaining each object rather than presenting it without context. Some visitors prefer music, while others enjoy storytelling. The organisers invite everyone to share ideas respectfully, including people who practise different customs.",
  "graph": [
   [
    "Explore",
    "Ask and listen"
   ],
   [
    "Interpret",
    "Explain the context"
   ],
   [
    "Share",
    "Respect diverse voices"
   ]
  ],
  "method": "Un texte argumentatif sur la culture présente une opinion, des exemples et une nuance. Évite les généralisations ; some, many, several are often more accurate than all.",
  "ex": [
   [
    "Why do the students prepare notes about the objects?",
    "To explain their context."
   ],
   [
    "Complete: My grandfather ____ tell stories every evening. (past habit)",
    "used to."
   ],
   [
    "Complete: I am used to ____ (listen) to stories.",
    "listening."
   ],
   [
    "Combine: The festival is popular. Not everybody attends. Use although.",
    "Although the festival is popular, not everybody attends."
   ],
   [
    "Write a short opinion paragraph about why cultural heritage matters.",
    "Example: Cultural heritage connects people with their history. For instance, stories can teach us about past ways of life. However, communities change, so we should respect different traditions and new perspectives."
   ]
  ]
 },
 {
  "num": 7,
  "id": "science-technology",
  "title": "Science and technology",
  "stream": "S",
  "ico": "🔬",
  "focus": "Inventions and discoveries • ICT and evidence",
  "ret": [
   "Explain a simple scientific process in English, with clear steps.",
   "Compare results and distinguish observation from inference.",
   "Use passive voice, modals, comparatives and conditionals to explain and discuss evidence."
  ],
  "voc": [
   "device — appareil",
   "measurement — mesure",
   "evidence — preuve",
   "research — recherche",
   "experiment — expérience",
   "reliable — fiable"
  ],
  "rule": "<p>The readings are recorded every five minutes. The team can compare the results. If the light changes, the reading may change. The second sample is warmer than the first. A reliable claim must be supported by observations.</p><p>For a procedure, use first, then, next and finally. Do not equate correlation with cause without further evidence.</p>",
  "text": "A science club tests how recorded room temperature differs between a sunny and a shaded place. It uses two similar thermometers and records temperature at the same times. The measurements are entered into a table. At midday, the sunny position reads 31°C and the shaded position reads 27°C. The club reports the four-degree difference but says that more measurements would be necessary to generalise.",
  "graph": [
   [
    "Question",
    "Does location affect readings?"
   ],
   [
    "Measurement",
    "Same time, similar devices"
   ],
   [
    "Comparison",
    "31°C vs 27°C (example)"
   ],
   [
    "Conclusion",
    "4°C difference; more data"
   ]
  ],
  "method": "Décrire un tableau ou graphique : nommer les variables et unités, comparer précisément et limiter la conclusion à ce que les données prouvent.",
  "ex": [
   [
    "Which place was warmer at midday? By how much?",
    "The sunny position, by 4°C."
   ],
   [
    "Rewrite in passive: The club records the measurements.",
    "The measurements are recorded by the club."
   ],
   [
    "Choose: The result (may / must) change tomorrow; we do not know.",
    "may."
   ],
   [
    "Make a comparison using warm: 31°C and 27°C.",
    "31°C is warmer than 27°C; the sunny location was 4°C warmer."
   ],
   [
    "Write a short report of the fictional observations without claiming a universal law.",
    "Example: At midday, the sunny place was 31°C and the shaded place was 27°C. The difference was 4°C. These are measurements from one example; further observations are needed."
   ]
  ]
 },
 {
  "num": 8,
  "id": "communication",
  "title": "Information and communication",
  "stream": "LS",
  "ico": "💬",
  "focus": "Media and digital communication • Ethics and reliable information",
  "ret": [
   "Identify a source, its purpose and tone; distinguish a factual claim from an opinion.",
   "Report what someone says, give reasons and connect ideas logically.",
   "Use polite questions and instructions to verify information before sharing."
  ],
  "voc": [
   "headline — titre",
   "source — source",
   "claim — affirmation",
   "reliable — fiable",
   "advertisement — publicité",
   "privacy — vie privée"
  ],
  "rule": "<p>I agree because the source is clear. However, we should check the date. Could you tell me where you found this report? She said that the notice had been updated. First check the source; then compare it with another reliable source.</p>",
  "text": "A student receives a message claiming that an examination date has changed. Instead of forwarding it immediately, she checks the school notice board and contacts the teacher through the authorised channel. The school confirms that the message refers to another class. She informs her friends politely and explains why checking a source is important.",
  "graph": [
   [
    "Receive a claim",
    "Who said it?"
   ],
   [
    "Check the source",
    "Date, authority, evidence"
   ],
   [
    "Compare",
    "Independent confirmation"
   ],
   [
    "Share responsibly",
    "Correct or abstain"
   ]
  ],
  "method": "Pour un commentaire de document, identifie le destinataire, le support, le but (inform, persuade, entertain) et le registre. Ne partage pas de données personnelles inutiles.",
  "ex": [
   [
    "Why was the message misleading for the student's class?",
    "It referred to another class."
   ],
   [
    "Make a polite question asking someone for the source.",
    "Could you tell me where you found this information?"
   ],
   [
    "Report: 'The notice is for another class,' the teacher said.",
    "The teacher said that the notice was for another class."
   ],
   [
    "Complete: The headline looks convincing; ____ , we must check the source.",
    "however."
   ],
   [
    "Write a four-sentence message warning a friend about unverified information.",
    "Example: I have seen the message, but I have not confirmed it. Please check the official school notice before forwarding it. It may concern another class. Let us wait for reliable confirmation."
   ]
  ]
 },
 {
  "num": 9,
  "id": "education",
  "title": "Education and learning",
  "stream": "L",
  "ico": "📚",
  "focus": "Schooling and learning • Citizenship, changing values and peace",
  "ret": [
   "Compare learning experiences and express goals and intentions.",
   "Use comparisons, relative clauses and conditionals to present alternatives.",
   "Write a short formal letter or opinion paragraph about education."
  ],
  "voc": [
   "schooling — scolarisation",
   "literacy — alphabétisation",
   "knowledge — connaissances",
   "equal opportunities — égalité des chances",
   "curriculum — programme",
   "citizenship — citoyenneté"
  ],
  "rule": "<p>A library is a place where students can read and research. A teacher who explains a difficult idea helps the class. If each student shares a book, more pupils will have access to reading materials. Group work can be more interactive than individual work, but both have advantages.</p>",
  "text": "A class is planning a reading project. Some students prefer individual reading, while others want to discuss books in groups. The teacher suggests a mix of the two approaches. Each group will choose a book, prepare questions and share a summary. Students who do not have a book can use the school library. The project aims to improve comprehension and encourage participation.",
  "graph": [
   [
    "Set a goal",
    "What should I learn?"
   ],
   [
    "Choose a strategy",
    "Read alone or together"
   ],
   [
    "Practise",
    "Discuss, ask, write"
   ],
   [
    "Evaluate",
    "What have I understood?"
   ]
  ],
  "method": "Une lettre formelle indique l'objet, explique la demande poliment, donne des raisons et se termine par une formule adaptée. Une production d'opinion développe une idée à l'aide d'exemples.",
  "ex": [
   [
    "Why does the teacher suggest mixing individual and group reading?",
    "Students have different preferences, and the project can use both approaches."
   ],
   [
    "Combine: A library is a place. Students can borrow books there.",
    "A library is a place where students can borrow books."
   ],
   [
    "Complete: If students share books, more pupils ____ (have) access.",
    "will have."
   ],
   [
    "Compare group reading and individual reading using one comparative.",
    "Group reading can be more interactive than individual reading."
   ],
   [
    "Write a short formal request for more books in the library.",
    "Example: Dear Head Teacher, I am writing to request more books for our reading project. More books would allow all students to participate. We would be grateful for your support. Yours faithfully, a member of the class."
   ]
  ]
 },
 {
  "num": 10,
  "id": "noun-phrases",
  "title": "Grammar workshop: nouns and descriptions",
  "stream": "LS",
  "ico": "🧩",
  "focus": "Articles, plurals, quantifiers, pronouns, relative clauses, adjectives and adverbs",
  "ret": [
   "Choose articles by meaning, not only by spelling; a/an before singular count nouns, the for a specific referent, no article for many general plural or uncountable nouns.",
   "Distinguish countable/uncountable nouns, possessives and pronouns; use defining and non-defining relative clauses.",
   "Use adjective order, degree, comparative/superlative and adverbs of frequency or manner."
  ],
  "voc": [
   "a useful tool / an hour",
   "information (uncountable)",
   "children, women, people",
   "my book / mine",
   "who, which, that, whose",
   "often, carefully, more carefully"
  ],
  "rule": "<p><b>Articles:</b> a university (consonant sound), an umbrella (vowel sound), the book we discussed. <b>Quantifiers:</b> many students, much information, a few books, a little time. <b>Relative clauses:</b> The student who won the prize is here (identifying); Awa, who won the prize, is here (extra information, commas). <b>Comparison:</b> cheaper / more useful / the most useful. Adjective order: a small red bag. He often arrives early; she works carefully.</p>",
  "text": "A new school library has a small reading room and several shelves. The books that students borrow most often are kept near the entrance. The librarian, who works carefully, gives each reader a card. Some students need a little more time to finish a book; others can read a few books in a week.",
  "graph": [
   [
    "Name an object",
    "a book / books"
   ],
   [
    "Specify it",
    "the book / my book"
   ],
   [
    "Describe it",
    "a small red book"
   ],
   [
    "Add information",
    "a book that I like"
   ]
  ],
  "method": "Identifie d’abord le nom principal : dénombrable ou non, singulier/pluriel, déterminé ou général. Choisis ensuite l'article, le quantifieur, le pronom ou la relative.",
  "ex": [
   [
    "Complete: She needs ____ hour and ____ useful guide.",
    "an; a."
   ],
   [
    "Choose: There is (much/many) information, but (few/little) books.",
    "much; few."
   ],
   [
    "Combine without ambiguity: Awa is a student. Awa won a prize. Add non-defining information.",
    "Awa, who won a prize, is a student."
   ],
   [
    "Order: a / red / small / bag.",
    "a small red bag."
   ],
   [
    "Rewrite using the comparative: This tool is useful; that tool is even more useful.",
    "That tool is more useful than this one."
   ]
  ]
 },
 {
  "num": 11,
  "id": "verb-forms",
  "title": "Grammar workshop: tenses, modals and conditionals",
  "stream": "LS",
  "ico": "⏳",
  "focus": "Present, past, future, progressive/perfect, passive, modals and three conditionals",
  "ret": [
   "Choose tense/aspect based on the time and meaning, not only time markers.",
   "Express possibility, obligation, regret and advice using modals, including modal + perfect.",
   "Use real, hypothetical present and unreal past conditionals; recognise active and passive structures."
  ],
  "voc": [
   "now / at the moment",
   "yesterday / in 2024",
   "since / for",
   "already / yet",
   "must / might / should",
   "if / unless"
  ],
  "rule": "<p><b>Time:</b> I study every day; I am studying now; I studied yesterday; I have studied here since 2024; I had studied before the test; I am going to study tonight / I will study. <b>Passive:</b> The report is written; it was written; it has been written. <b>Modals:</b> should + base verb (advice), might + base verb (possibility), should have + past participle (past regret/criticism).</p><p><b>Conditionals:</b> Type 1: If I study, I will pass (possible). Type 2: If I had more time, I would study (hypothetical now). Type 3: If I had studied, I would have passed (imaginary past).</p>",
  "text": "A group has been working on a project for two weeks. Yesterday, it completed the first draft. Today, its members are checking their examples. If they find an error, they will correct it. One student forgot to record a source and says he should have written it down earlier.",
  "graph": [
   [
    "Type 1",
    "If + present → will + verb"
   ],
   [
    "Type 2",
    "If + past → would + verb"
   ],
   [
    "Type 3",
    "If + past perfect → would have + pp"
   ]
  ],
  "method": "Commence par situer l'action dans le temps, puis demande-toi si elle est en cours, achevée ou habituelle. Pour un conditionnel, distingue possibilité future et hypothèses présentes/passées.",
  "ex": [
   [
    "Complete: We ____ (work) here since Monday, and yesterday we ____ (finish) the first part.",
    "have worked / have been working; finished."
   ],
   [
    "Passive: They have completed the report.",
    "The report has been completed."
   ],
   [
    "Express regret: I didn't check my sources.",
    "I should have checked my sources."
   ],
   [
    "Complete: If I had more money, I ____ (buy) the book. (hypothetical present)",
    "would buy."
   ],
   [
    "Complete: If she had listened, she ____ (understand) the instruction. (unreal past)",
    "would have understood."
   ]
  ]
 },
 {
  "num": 12,
  "id": "sentence-communication",
  "title": "Grammar workshop: questions, linking and reporting",
  "stream": "LS",
  "ico": "🔗",
  "focus": "Questions, phrasal verbs, subjunctive, conjunctions, prepositions, reported speech",
  "ret": [
   "Form yes/no and wh-questions, tag questions and indirect questions.",
   "Use connectors to sequence, contrast and give reasons; distinguish conjunctions and sentence adverbs.",
   "Report statements, questions and instructions; use common phrasal verbs and the mandative subjunctive."
  ],
  "voc": [
   "because / although",
   "therefore / however",
   "in order to / so that",
   "look after / find out / give up",
   "I suggest that she be…",
   "Could you tell me…?"
  ],
  "rule": "<p>Do you study English? What did you read? You are ready, aren't you? Indirect: Could you tell me where he lives? (statement order). <b>Linking:</b> although it rained, we worked; it rained; however, we worked. <b>Reported:</b> 'I am studying' → she said she was studying; 'Sit down' → he told me to sit down; 'Where are you going?' → she asked where I was going. <b>Subjunctive:</b> The teacher suggests that he be on time (also 'should be' in some usage). <b>Phrasal verbs:</b> find out (discover), look after (care for), give up (stop).</p>",
  "text": "During a discussion, a teacher asks students to find out why a notice was posted. The students ask a polite question, compare information and report what they have learned. Although they receive different answers, they do not give up. The teacher suggests that each group be ready to explain its evidence.",
  "graph": [
   [
    "Ask",
    "Wh-word + auxiliary"
   ],
   [
    "Connect",
    "Because / although"
   ],
   [
    "Report",
    "Statement order"
   ],
   [
    "Clarify",
    "Polite indirect question"
   ]
  ],
  "method": "Repère d’abord le but de la phrase : question, information, ordre, concession. Vérifie ensuite l'ordre des mots, l'auxiliaire, le temps et la ponctuation.",
  "ex": [
   [
    "Turn into a question: She bought a book yesterday. Ask what.",
    "What did she buy yesterday?"
   ],
   [
    "Make an indirect question: Where does he live? Start with Could you tell me…",
    "Could you tell me where he lives?"
   ],
   [
    "Report: 'Please close the door,' the teacher said to him.",
    "The teacher asked/told him to close the door."
   ],
   [
    "Choose: He was tired; (although / however), he went to class.",
    "however."
   ],
   [
    "Complete: The teacher suggests that each pupil ____ (be) ready.",
    "be (or should be, depending on usage)."
   ]
  ]
 },
 {
  "num": 13,
  "id": "four-skills",
  "title": "Skills workshop: reading, writing, listening and speaking",
  "stream": "LS",
  "ico": "📝",
  "focus": "Comprehension, interpretation of charts, application letters, CVs, reports, note-taking and phonology",
  "ret": [
   "Read for the main idea, then locate details and infer meaning using textual clues.",
   "Separate factual information and interpretation in a text or graph; paraphrase instead of repeating.",
   "Practise an interview, report, summary and polite correspondence; pronounce words with attention to stress, vowels and intonation."
  ],
  "voc": [
   "gist — idée générale",
   "inference — déduction",
   "paraphrase — reformulation",
   "supporting evidence — élément de preuve",
   "stress — accent tonique",
   "intonation — intonation"
  ],
  "rule": "<p><b>Reading:</b> skim first, scan for evidence, infer carefully. <b>Writing:</b> plan, write, check. A CV uses headings, not a long paragraph. An application letter states purpose, evidence and request. <b>Speaking:</b> announce topic, present reasons, conclude; listen and respond politely. <b>Phonology:</b> compare ship / sheep (/ɪ/ vs /iː/), practise word stress (PREsent noun vs preSENT verb), and typical rising yes/no questions and falling wh-questions. Intonation can vary with communicative intent.</p>",
  "text": "In a fictional school survey, 12 students say they prefer studying alone, 18 prefer working in groups and 10 use both methods equally. The class reporter writes: 'Group study is the most frequently selected option.' She avoids claiming that it is the most effective method, because the survey only measured preference. She then asks classmates to explain their answers in an interview.",
  "graph": [
   [
    "Input",
    "Read or listen"
   ],
   [
    "Select",
    "Gist, details, evidence"
   ],
   [
    "Transform",
    "Notes, table, paraphrase"
   ],
   [
    "Produce",
    "Summary, report, speech"
   ]
  ],
  "method": "Pour travailler la compréhension orale, demande à un partenaire de lire le texte original de la fiche sans le montrer, puis réponds de mémoire. Compare ensuite avec le texte. Pour l'intonation, lis les questions avec un partenaire et discutez des intentions. Aucun enregistrement n'est fourni ici.",
  "ex": [
   [
    "How many pupils participated? What was the most frequently selected preference?",
    "40 pupils; group study (18)."
   ],
   [
    "Why cannot the survey prove group study is most effective?",
    "It measures preferences, not learning results."
   ],
   [
    "Paraphrase: The pupils selected group study more often than other options.",
    "Group work was the most popular choice among the pupils surveyed."
   ],
   [
    "In ship and sheep, what sound differs? Practise aloud with a partner.",
    "The vowel contrast is /ɪ/ in ship and /iː/ in sheep. Ask a partner to identify which word you say."
   ],
   [
    "Write a three-sentence report from the fictional survey, including one limitation.",
    "Example: Forty pupils answered the survey. Eighteen preferred group study, while twelve preferred studying alone and ten used both equally. These figures show preferences, not which method leads to better results."
   ]
  ]
 }
]

def scheme(rows):
    h = 26 + len(rows)*82
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de révision" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="#eaf3fa"/>']
    for i, (head, detail) in enumerate(rows):
        y = 12+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="#5487aa" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="#173752">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#344c5f">{escape(detail)}</text>')
        if i < len(rows)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="#36759a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

def bar_chart(title, labels, vals, maxv, units):
    # Axe démarre à zéro, deux à trois mesures fictives. Valeurs indiquées dans le dessin.
    h = 70 + 59*len(labels)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="{escape(title)}" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="#eaf3fa"/><text x="180" y="23" text-anchor="middle" fill="#173752" font-size="16" font-weight="700">{escape(title)}</text><line x1="108" y1="37" x2="108" y2="{h-24}" stroke="#344c5f" stroke-width="1.5"/>']
    colors=["#386b88","#a36529","#52825b"]
    for i,(label,v) in enumerate(zip(labels,vals)):
        y=43+i*59
        w=204*v/maxv
        out.append(f'<text x="100" y="{y+17}" text-anchor="end" fill="#173752" font-size="14">{escape(label)}</text><rect x="108" y="{y}" width="{w:.1f}" height="26" rx="3" fill="{colors[i%3]}"/><text x="{108+w/2:.1f}" y="{y+18}" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">{v:,}</text>')
    out.append(f'<text x="108" y="{h-8}" text-anchor="middle" fill="#344c5f" font-size="12">0</text><text x="340" y="{h-8}" text-anchor="end" fill="#344c5f" font-size="12">{escape(units)} · fictional data</text></svg>')
    return "".join(out)

def diagram(d):
    if d["id"] == "economy":
        return bar_chart("Basket prices",["Stall A","Stall B"],[5000,5600],5600,"CFA francs")
    if d["id"] == "four-skills":
        return bar_chart("Study preferences",["Alone","Groups","Both"],[12,18,10],18,"Pupils")
    return scheme(d["graph"])

def make(d):
    tag = "L et S" if d["stream"] == "LS" else "séries " + d["stream"]
    # Theme source tags are not chapter numbers: the site offers a study sequence.
    return dict(slug=f"anglais-{d['id']}", titre="Anglais · " + d["title"], ico=d["ico"],
                c1="#234469", c2="#386b88", niveau="Première",
                sous=f"Fiche leçon · Anglais · Première · {tag} · 5 exercices corrigés",
                source=SRC, plain_text=True, exo_anchor=True, repere_title="Language focus · repères", repere_columns=["Objectif", "Notions"],
                extra_css=CSS, retenir=[f'<span lang="en">{escape(x)}</span>' for x in d["ret"]],
                formules=[[dt("Focus"),hl(d["focus"])]],
                vocab=[escape(v) for v in d["voc"]],
                sections=[
                    ("Grammar and communicative functions", '<div lang="en">'+d["rule"]+"</div>"),
                    ("Reading: original practice text", '<p lang="en">'+escape(d["text"])+'</p><p><small>Texte pédagogique original, non extrait d’une annale.</small></p>'),
                    ("Schéma de synthèse",fig(diagram(d),"Lis les repères et révise les expressions de la fiche ; les données chiffrées sont fictives.")),
                ],
                exemples=[("Pour s’entraîner à l’oral", '<p>Lis le texte à voix haute ou fais-le lire par un camarade. Résume-le en anglais en deux phrases, puis explique l’idée essentielle. Concentre-toi sur les mots accentués et la clarté.</p>')],
                methode=[escape(d["method"])],
                pieges=["Ne traduis pas mot à mot : repère la fonction de l’énoncé et le sens des structures.", "Dans une production, vérifie le sujet, le verbe, l’ordre des mots, les temps et le vocabulaire."],
                exercices=[(f'<span lang="en">{escape(q)}</span>',f'<p lang="en">{escape(a)}</p>') for q,a in d["ex"]])

# Phase 2 — enrichissements originaux. Les 65 exercices de DATA sont conservés.
# Les exemples complémentaires ne sont ni des annales ni des extraits de manuels.
ENRICH = {
"jobs": {
"title":"Career paths, employment and a sample CV",
"body":"""<p lang="en">A fictional technical centre offers two routes: a repair apprenticeship and a short course in solar panel maintenance. Both involve practical work. A candidate who has completed the first course can apply for an apprenticeship, but completion does not guarantee employment. The centre asks applicants to provide evidence of their skills.</p>
<p><b>Application form (fictional):</b></p><dl lang="en"><dt>Applicant</dt><dd>Aminata Ba (fictional)</dd><dt>Course requested</dt><dd>Repair apprenticeship</dd><dt>Availability</dt><dd>Weekdays after 3 pm</dd><dt>Training completed</dt><dd>Basic workshop safety</dd><dt>Reason for applying</dt><dd>To develop practical repair skills.</dd></dl>
<p><b>Modèle de CV entièrement fictif</b></p><div lang="en" class="practice-card"><strong>Aminata Ba</strong><br>Contact: [fictional school contact]<br><b>Objective:</b> Repair apprenticeship<br><b>Education:</b> Première, fictional secondary school<br><b>Training:</b> Basic workshop safety<br><b>Skills:</b> Teamwork, keeping records, basic English<br><b>Activities:</b> School repair club<br><b>Availability:</b> Weekdays after 3 pm</div>
<p>Un CV n'est ni une lettre ni un récit. Indique uniquement des qualifications réelles, avec dates exactes si connues ; évite d'exposer des informations privées dans un exercice en ligne.</p>""",
"ex":[("What does the centre require besides course completion?","Evidence of the applicant's skills."),
("Can we infer that every trainee will get a job? Justify.","No. Completion does not guarantee employment."),
("Complete the form above for Aminata: requested course, availability and completed training.","Repair apprenticeship; weekdays after 3 pm; basic workshop safety."),
("Write a CV with four headings for a fictional student who wants to train as an electrician.","Example: Objective: electrical training. Education: Première. Skills: teamwork and basic maths. Activities: science club. Use only fictional details here."),
("Offer an interview time politely, and write a polite reply requesting clarification.","Example: Would you be available on Tuesday? — Thank you. Could you tell me what time the interview starts?")]
},
"leisure":{
"title":"Sport, culture and entertainment",
"body":"""<p lang="en">At a fictional school arts festival, the theatre performance starts at 4 pm, the football final at 5 pm and a free exhibition remains open until 7 pm. Issa wants to watch the match, but his friend prefers seeing the play. They decide to visit the exhibition together after the match and play have ended.</p><p><b>Agreeing and negotiating:</b> <span lang="en">I'd prefer to see the play. Shall we meet afterwards? That sounds good. I would rather not miss the final. Would you like me to save you a seat?</span> <i>Prefer X to Y</i> ; <i>would rather + base verb</i> ; <i>would like + to-infinitive</i>.</p>""",
"ex":[("Which activity can the two friends do together later?","Visit the exhibition."),
("What does 'remains open until 7 pm' imply?","They can still visit the exhibition before 7 pm."),
("Complete: I'd rather ____ (see) the play; would you like ____ (join) me?","see; to join."),
("Make an offer to someone attending the match, using Would you like…?","Example: Would you like me to save you a seat?"),
("Compose an exchange of four turns: two different preferences, one compromise and an agreement.","Example: I'd prefer the match. — I'd rather see the play. — Shall we visit the exhibition afterwards? — That sounds good.")]
},
"economy":{
"title":"Agriculture and sustainable development",
"body":"""<p lang="en">A fictional village cooperative grows vegetables. During one season it harvests 100 baskets but loses 20 before sale. The following season it harvests 100 again and loses 10 after improving storage. The members can sell more produce without expanding the cultivated area. They still need to compare the cost of the new storage against any additional income.</p><p><b>Vocabulary:</b> harvest (récolte), storage (stockage), output (production), loss (perte), revenue (recette). <b>Economic distinction:</b> <span lang="en">Revenue is money received from sales; profit is revenue minus costs.</span> A reduction in losses is not proof of higher profit unless costs are known.</p><p><b>Expressing changes:</b> <span lang="en">Losses fell from 20 to 10 baskets, a decrease of 10 baskets, or 50%. The number sold rose from 80 to 90 baskets if all usable baskets were sold.</span></p>""",
"chart":("Harvest losses",["Season 1","Season 2"],[20,10],20,"Baskets"),
"ex":[("How many baskets remain usable in each season?","80 in season 1; 90 in season 2."),
("Calculate the percentage reduction in losses, then state it in English.","(20 − 10) ÷ 20 × 100 = 50%. Losses fell by 50%."),
("Why cannot we conclude that the cooperative made more profit?","The storage and other costs are not given; sales prices are also unknown."),
("Rewrite using fewer: There were 20 lost baskets before and 10 afterwards.","There were fewer lost baskets afterwards than before."),
("Write three sentences explaining how storage could support sustainable production.","Example: Better storage may reduce losses. The cooperative can use more of its harvest without increasing land use. However, it should compare costs and benefits before expanding the system.")]
},
"health-environment":{
"title":"Well-being, accessibility and hygiene",
"body":"""<p lang="en">A fictional youth centre wants its activities to be accessible to more pupils. The organisers check whether entrances are easy to use, provide written instructions as well as oral ones and ask participants for suggestions. During the sports day, they plan rest breaks, drinking water and clearly marked waste bins. They do not assume everyone has the same needs.</p><p><b>Inclusive language:</b> Ask what support is useful rather than guessing. <span lang="en">Could you tell us which adjustments would help? We need to make the entrance accessible. There is no need to disclose private medical information.</span> Les exemples travaillent le handicap, le bien-être et l'hygiène ; ils ne constituent pas des conseils médicaux.</p>""",
"ex":[("Name two arrangements intended to improve accessibility.","Entrances that are easy to use; written as well as oral instructions."),
("Why do the organisers ask for suggestions rather than assume the same needs?","Needs differ from person to person; that is implied by the last sentence."),
("Distinguish necessity from lack of necessity: Pupils ____ disclose private medical information, but organisers ____ give clear instructions.","do not have to; need to / must."),
("Rewrite politely: Tell me what support would help.","Could you tell me what support would help?"),
("Write a four-line announcement explaining two inclusive arrangements and one hygiene measure.","Example: Instructions will be available in writing and orally. We will check the accessibility of entrances. Please use the marked waste bins. Contact the organisers if you need additional support.")]
},
"events-changes":{
"title":"An historical document and its limits",
"body":"""<p lang="en">After Senegal proclaimed its independence, a new constitution was adopted on 25 August 1960, according to a diplomatic letter from the Senegalese government preserved in the United Nations Treaty Series. On 28 September 1960, the United Nations General Assembly admitted Senegal as a member. These documents establish two specific historical milestones; they do not tell us everything about colonial rule, the independence movement or everyday life at the time.</p><p>Texte pédagogique reformulé à partir de l’UN Treaty Series, vol. 376, p. 81, et de la résolution de l’Assemblée générale du 28 septembre 1960 (références facultatives en bas de page). La date d'adhésion à l'ONU ne doit pas être confondue avec la date de célébration de l'indépendance.</p><p><b>Time and evidence:</b> <span lang="en">By the time Senegal joined the UN, a new constitution had been adopted. According to the letter… ; the document does not establish…</span></p>""",
"graph":[["25 August 1960","New constitution"],["28 September 1960","UN membership"],["Historical inquiry","Other sources needed"]],
"ex":[("Which happened first, the new constitution or UN membership?","The new constitution (25 August 1960)."),
("Complete: By 28 September, a new constitution ____ (adopt).","had been adopted."),
("Does the text establish how all Senegalese citizens experienced independence? Explain.","No. The documents establish institutional milestones, not everyone's daily experiences."),
("Rewrite with according to: A diplomatic letter records the constitution date.","According to a diplomatic letter, the constitution was adopted on 25 August 1960."),
("Write a three-sentence historical summary: two facts, then a limit.","Example: A new constitution was adopted on 25 August 1960. Senegal became a UN member on 28 September 1960. These records alone do not describe the whole independence movement.")]
},
"heritage":{
"title":"Religious events, solidarity and respectful dialogue",
"body":"""<p lang="en">In a fictional community, pupils from several religious and cultural backgrounds help at a volunteer event. Some participants mention celebrations that matter to their families, while others choose not to discuss personal beliefs. The group collects books for a community library and agrees that participation should not depend on sharing a particular belief. Each pupil is invited, but no one is required to disclose private convictions.</p><p><b>Language of respect:</b> <span lang="en">Some families celebrate differently. I respect that view, although my experience is different. We should avoid making assumptions. Everyone is welcome to take part.</span> Décris un fait particulier sans attribuer une pratique à toute une religion ou à toute une communauté.</p>""",
"ex":[("What common goal does the group share?","Collecting books for a community library."),
("What can we infer about participation and beliefs?","Participation is open regardless of religious or cultural background; sharing beliefs is not required."),
("Replace the overgeneralisation: All families celebrate in the same way.","Different families may celebrate in different ways."),
("Complete with although: I respect your view. My experience is different.","I respect your view, although my experience is different."),
("Write a short report on a fictional act of solidarity, using one fact and one respectful observation.","Example: Twenty pupils collected books for a library. The participants had different backgrounds. They worked together without asking anyone to disclose personal beliefs.")]
},
"science-technology":{
"title":"Invention, design and reliable information",
"body":"""<p lang="en">A fictional science club develops a simple digital timetable that shows whether a school reading room is open. The first prototype uses coloured icons alone. Some users cannot distinguish the icons clearly, so the students add text labels and test the revised design with volunteers. The project shows how feedback can improve an invention.</p><p><b>Invention or discovery?</b> A discovery reveals something previously unknown; an invention is a newly devised tool, system or process. <span lang="en">The prototype was revised after users gave feedback. If the labels are clearer, fewer users may misinterpret the timetable.</span></p>""",
"graph":[["Prototype","Coloured icons"],["Feedback","Some users confused"],["Revision","Add text labels"],["Test again","Compare results"]],
"ex":[("What problem did users encounter?","Some could not distinguish the coloured icons clearly."),
("Was the timetable a discovery or an invention? Justify.","An invention/design: students devised a new tool in the fictional situation."),
("Use passive: The students added labels to the timetable.","Labels were added to the timetable by the students."),
("Can the club claim that the revised design works for everyone before collecting feedback?","No; it needs to test the revised design and evaluate feedback."),
("Explain the improvement process in four sentences with sequence markers.","Example: First, the students built a prototype. Next, they collected feedback. Then, they added labels. Finally, they tested the revised design.")]
},
"communication":{
"title":"Advertisements, purpose and tone",
"body":"""<p lang="en"><b>Message A (fictional advertisement):</b> Discover our exciting school festival! Join the workshops this Saturday. Places are limited, so register early.</p><p lang="en"><b>Message B (fictional notice):</b> The school festival takes place on Saturday from 9 am to 12 noon. Registration is required. Contact the school office for information.</p><p><b>Register and tone:</b> <span lang="en">Message A uses persuasive adjectives and an imperative to encourage action. Message B gives practical information in a neutral style.</span> Tone is how the writer sounds, purpose is what the writer wants to achieve, and register is the language level suitable for the situation.</p>""",
"ex":[("Which message mainly persuades, and which mainly informs?","A mainly persuades; B mainly informs."),
("Quote a phrase in Message A that creates urgency.","'Places are limited' or 'register early'."),
("Which practical information in B is missing from A?","The exact time (9 am to 12 noon) or the school office contact."),
("Rewrite A's invitation in a neutral formal register.","The school festival will take place on Saturday; participants are invited to register."),
("Ask for clarification about opening hours and report the answer from B.","Example: Could you clarify the festival hours? — The notice says that it takes place from 9 am to noon.")]
},
"education":{
"title":"Civics, peace and different ways of learning",
"body":"""<p lang="en">A fictional school council discusses a disagreement about library rules. Instead of asking which group is louder, the representatives invite each group to explain its needs. They record proposals, look for a common solution and agree to review the rules after two weeks. In a separate class project, pupils compare knowledge gained through family storytelling, practical apprenticeship and formal schooling. They recognise that different ways of learning can complement one another.</p><p><b>Building an argument:</b> <span lang="en">In my view… ; one reason is… ; for example… ; on the other hand… ; therefore…</span> An effective argument gives reasons, recognises a different opinion, and proposes a realistic conclusion.</p>""",
"ex":[("What two methods does the council use to resolve the disagreement?","Listening to both groups and seeking a shared solution; also recording proposals and reviewing rules."),
("Why does it plan to review the rules after two weeks?","To find out whether the solution works and adjust it if necessary (inference)."),
("Name two forms of learning mentioned besides formal schooling.","Family storytelling and practical apprenticeship."),
("Use a relative clause to define a mediator.","Example: A mediator is someone who helps people discuss a disagreement."),
("Write a six-sentence opinion paragraph on how a school can encourage peaceful dialogue.","Example: Schools should encourage respectful dialogue. Pupils can explain disagreements without insulting others. A council can listen to different views. Some decisions require compromise. The school should review its solutions. In this way, pupils can learn how to cooperate.")]
},
"noun-phrases":{
"title":"Adverbs, pronoun reference and adjective order",
"body":"""<p lang="en"><b>Adverb formation:</b> careful → carefully; happy → happily; easy → easily. Some forms are irregular: good → well; fast → fast; hard → hard. <i>Hardly</i> means almost not, not 'with effort'. Adjectives modify nouns; adverbs often modify verbs or adjectives.</p><p lang="en"><b>Pronoun reference:</b> 'Awa lent Mariama her book' is ambiguous. 'Awa lent her own book to Mariama' is clearer. <b>Adjective order:</b> opinion normally comes before size and colour: a beautiful small blue bag. The order can vary with emphasis.</p><p lang="en"><b>Prepositional phrases:</b> on the table; interested in science; responsible for the project; good at maths. Learn the expression as a unit.</p>""",
"ex":[("Transform the adjective into an adverb: The pupil answers (careful).","carefully."),
("Choose: She works (hard/hardly); she studies every evening.","hard."),
("Rewrite to remove ambiguity: Awa lent Mariama her book. Awa owned it.","Awa lent her own book to Mariama."),
("Put in typical order: blue / beautiful / small / a / bag.","a beautiful small blue bag."),
("Complete the expressions: interested ___ science, good ___ maths, responsible ___ the project.","in; at; for.")]
},
"verb-forms":{
"title":"Tense contrasts, progressive aspect and modals",
"body":"""<p lang="en"><b>Present perfect / past simple:</b> I have lost my key (current result); I lost it yesterday (finished time). <b>Past progressive:</b> I was reading when the bell rang (background + event). <b>Past perfect:</b> I had read the report before the discussion began (earlier past).</p><p lang="en"><b>Future:</b> I am going to revise tonight (prior intention); I will help you (offer); the bus leaves at eight (scheduled departure). <b>Modal + perfect:</b> She might have forgotten (past possibility), he should have checked (past criticism/regret); context distinguishes certainty from speculation.</p>""",
"graph":[["Earlier past","had finished"],["Past moment","discussion began"],["Now","report the sequence"]],
"ex":[("Complete: While I ____ (read), the bell ____ (ring).","was reading; rang."),
("Choose: I (have seen / saw) him yesterday.","saw."),
("Make an immediate offer using will: your classmate needs help.","Example: I will help you."),
("Express uncertainty about a past event: Perhaps she forgot the appointment.","She might have forgotten the appointment."),
("Express past regret and rewrite as a type 3 conditional: I did not revise, so I failed.","I should have revised. If I had revised, I would have passed (hypothetical consequence in the exercise).")]
},
"sentence-communication":{
"title":"Question tags, prepositions and practical exchanges",
"body":"""<p lang="en"><b>Question tags:</b> a positive statement normally takes a negative tag: You know the answer, don't you? A negative statement takes a positive tag: He isn't here, is he? With <i>will</i>: She'll come, won't she? Intonation helps signal confirmation or a genuine question.</p><p lang="en"><b>Clarifying:</b> What do you mean by…? Could you repeat that, please? <b>Offering:</b> Shall I help you? <b>Asking advice:</b> What would you recommend? <b>Making a decision:</b> Let's choose the earlier option because…</p><p lang="en"><b>Prepositions:</b> at 8 am; on Monday; in January; depend on; apologise for; agree with a person / on a plan. Coordinators link equal clauses (and, but, or); subordinators introduce a dependent clause (because, although, if).</p>""",
"ex":[("Add question tags: You enjoy English, ____? She isn't late, ____?","don't you; is she."),
("Complete: We agreed ____ the plan and apologised ____ the delay.","on; for."),
("Link the clauses with a coordinating conjunction: I wanted to attend. I was busy.","I wanted to attend, but I was busy."),
("Use a polite clarification question after hearing an unfamiliar word.","Example: Could you explain what that word means, please?"),
("Write a dialogue including an offer, a request for advice and a decision.","Example: Shall I help you choose? — What would you recommend? — The earlier session is less crowded. — Let's choose that one.")]
},
"four-skills":{
"title":"Listening, connected speech, notes and visual information",
"body":"""<p><b>Phonology (exemples textuels, usage britannique de référence, variations d'accent possibles).</b> <span lang="en">Long and short vowel contrast: ship /ʃɪp/ vs sheep /ʃiːp/. Diphthongs: day /deɪ/, time /taɪm/. Consonant clusters: school /skuːl/, street /striːt/. Weak forms in connected speech: to often /tə/, and often /ən(d)/ when unstressed; the full form may return with emphasis. The schwa /ə/ is frequent in unstressed syllables, e.g. the first syllable in about /əˈbaʊt/. In 'an apple', the final consonant of an can link to the next vowel. In rapid speech some speakers omit sounds (elision) or adapt a consonant to a neighbouring sound (assimilation); these are listening features, not rules to force.</span></p>
<p><b>Stress and intonation:</b> <span lang="en">I wanted the BLUE bag (not the red one) vs I WANTED the blue bag (I did not necessarily buy it). Mark thought groups with / and practise pauses: After the meeting / we went home. Yes/no questions often rise and wh-questions often fall, but attitude and context can change the pattern.</span> Lis ces phrases avec un partenaire. Les majuscules représentent l'accent de phrase ; aucun audio n'est fourni.</p>
<p lang="en"><b>Original listening/reading task:</b> On Tuesday, a club received 15 books; on Wednesday it received 25; on Thursday it received 10. The organiser said the club would sort the books on Friday. A volunteer said, 'That's quite a lot!' The listener must use tone and context to decide whether this is surprise, praise or another attitude.</p><p><b>Note-taking:</b> ne copie pas tout. Note les jours, quantités, action à venir ; vérifie les chiffres. Transforme ces notes en tableau ou en diagramme ; le tableau des données ne prouve pas quelle journée fut la plus efficace.</p>""",
"graph":[["I wanted the BLUE bag","Focus: colour"],["I WANTED the blue bag","Focus: intention"],["Context and tone","Interpret attitude"]],
"ex":[("Without looking, after a partner reads the new text aloud, list the days and the corresponding number of books.","Tuesday 15; Wednesday 25; Thursday 10."),
("Create a table from the listening passage and calculate the total.","Tuesday | 15; Wednesday | 25; Thursday | 10; total 50 books."),
("Identify the weak vowel in unstressed to /tə/ and the diphthong in day /deɪ/.","/ə/ (schwa); /eɪ/."),
("Say 'I wanted the blue bag' with stress on BLUE, then on WANTED. What changes?","BLUE contrasts colour; WANTED stresses intention, possibly contrasting it with obtaining the bag. Practise with a partner."),
("Can we decide the volunteer's exact attitude from the sentence alone? Give a two-sentence explanation.","No. 'That's quite a lot!' may express surprise, praise or another attitude; pitch, emphasis and context help the listener interpret it.")]
}
}

# Enrich the original generator without modifying original exercise wording.
_make_base = make
def make(d):
    page = _make_base(d)
    ext = ENRICH[d["id"]]
    addition = '<div class="practice-extension">'+ext["body"]+'</div>'
    if "chart" in ext:
        addition += fig(bar_chart(*ext["chart"]), "Données fictives : compare les valeurs et vérifie leur unité.")
    if "graph" in ext:
        addition += fig(scheme(ext["graph"]), "Repères complémentaires pour comprendre le texte et les expressions.")
    page["sections"].append((ext["title"], addition))
    page["exercices"].extend((f'<span lang="en">{escape(q)}</span>',f'<p lang="en">{escape(a)}</p>') for q,a in ext["ex"])
    page["sous"] = page["sous"].replace("5 exercices corrigés", f'{len(page["exercices"])} exercices corrigés')
    page["extra_css"] += ".practice-card{padding:12px;border:1px solid #9bb9d2;border-radius:10px;overflow-wrap:anywhere;line-height:1.75}.practice-extension dt{font-weight:700}.practice-extension dd{margin:0 0 .45rem .8rem}.practice-extension a{overflow-wrap:anywhere}:root[data-theme='dark'] .practice-extension a{color:#bccdff}"
    page["source"] += " Compléments de compétences, fonctions et phonologie : CNA p.20–22. Fiches enrichies, dix activités originales corrigées chacune."
    if d["id"] == "events-changes":
        page["source"] += ' Références historiques facultatives (le passage et les exercices sont complets ci-dessus) : <a href="https://treaties.un.org/doc/Publication/UNTS/Volume%20376/v376.pdf#page=95">UN Treaty Series, vol. 376, p. 81</a> ; <a href="https://digitallibrary.un.org/record/206140?ln=en">résolution du 28 septembre 1960</a>.'
    return page

def _internet_access():
    # Valeurs vérifiées : ANSD, SESN 2024, pp. 60–61, ENTICS 2024.
    # Les taux ont des dénominateurs différents ; ils ne sont pas des parts à additionner.
    rows = (("Urban", 79.4, 83), ("Rural", 41.3, 125), ("National", 62.3, 167))
    bars = ''.join(f'<text x="12" y="{y+17}" font-size="15" font-weight="700" fill="#163655">{label}</text>'
                   f'<rect x="91" y="{y}" width="{1.72*value:.3f}" height="23" rx="4" fill="#126c87"/>'
                   f'<text x="{97+1.72*value:.3f}" y="{y+17}" font-size="15" font-weight="700" fill="#163655">{value:.1f}%</text>'
                   for label,value,y in rows)
    ticks = ''.join(f'<line x1="{91+1.72*n:.1f}" x2="{91+1.72*n:.1f}" y1="70" y2="200" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                    f'<text x="{91+1.72*n:.1f}" y="218" text-anchor="middle" fill="#163655" font-size="13">{n}</text>'
                    for n in (0,25,50,75,100))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 252" role="img" aria-label="Internet access in Senegal in 2024: urban 79.4 percent, rural 41.3 percent, national 62.3 percent" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="250" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="25" text-anchor="middle" font-size="17" font-weight="700" fill="#163655">Internet access in Senegal</text>'
            '<text x="160" y="47" text-anchor="middle" font-size="14" fill="#163655">2024 · People aged 10 and over</text>'
            +ticks+bars+
            '<text x="177" y="241" text-anchor="middle" font-size="14" fill="#163655">Access rate (%) · Source: ANSD</text></g></svg>')


def _communication_dossier(page):
    # Le programme CNA, p. 22 (S et L), demande notamment de transmettre et comparer des informations.
    section = '''<div class="practice-extension">
<p><strong class="hl" lang="en">Digital divide</strong> : inégalité d’accès aux outils numériques. <strong class="hl" lang="en">Data</strong> : données ; <strong class="hl" lang="en">evidence</strong> : éléments qui permettent d'étayer une affirmation ; <strong class="hl" lang="en">reliable source</strong> : source fiable ; <strong class="hl" lang="en">claim</strong> : affirmation ; <strong class="hl" lang="en">rumour</strong> : rumeur ; <strong class="hl" lang="en">percentage point</strong> : point de pourcentage.</p>
<p lang="en"><b>Reading real data:</b> the national statistics agency's 2024 survey measured Internet access among people aged ten or over in Senegal. The national access rate was 62.3%. The rate was 79.4% in urban areas but 41.3% in rural areas. These are rates within each group, not percentages of all Internet users. The chart tells us who had access, not why a particular individual did or did not use the Internet.</p>'''
    section += fig(_internet_access(), "Données réelles : ANSD, Situation économique et sociale du Sénégal, édition 2024, pp. 60–61, enquête ENTICS 2024 et graphique VI.4. Les barres ont la même échelle (0 à 100 %).")
    section += '''<p><b>Commenter sans extrapoler.</b> <span lang="en">The chart shows…; according to the survey…; whereas…; the urban rate is higher than the rural rate.</span> Pour exprimer un écart, utilise <span lang="en">percentage points</span> (79.4 − 41.3 = 38.1 points) et non « 38.1% higher ». <span lang="en">Nearly twice as high</span> décrit ici un rapport approximatif, pas une égalité exacte. Pour une cause non établie : <span lang="en">The difference may be linked to…; the chart does not establish the cause.</span></p>
<div class="practice-card" lang="en"><b>Model: a short report</b><p>According to Senegal's national statistics agency, 62.3% of people aged ten or over could access the Internet in 2024. The urban rate reached 79.4%, whereas the rural rate was 41.3%. This gap of 38.1 percentage points suggests that access differs substantially by place of residence. However, the chart does not tell us whether cost, infrastructure or other factors explain the difference. A school could provide lightweight materials and printed copies so that learners can choose the most accessible format. Further information would be needed to evaluate which measure works best.</p></div></div>'''
    page["sections"].append(("Reading a chart: Internet access and the digital divide",section))
    page["sections"].append(("Information ethics: fact, opinion and verification", '''<div class="practice-extension">
<p lang="en">A fictional message circulates in a school group: “All classes will be cancelled tomorrow. Share this immediately!” A dated announcement from the head teacher states that only the sports practice is postponed; lessons continue as usual. Another message says, “I think the announcement was confusing.”</p>
<p><b>Distingue trois choses :</b> un fait vérifiable (<span lang="en">the notice is dated</span>), une opinion (<span lang="en">I think…</span>) et une affirmation sans preuve suffisante. La répétition d’un message ou le grand nombre de partages n’est pas une preuve. Avant de transmettre, vérifie la source primaire, la date, le contenu exact et le contexte. Évite de diffuser des données personnelles inutiles ; le droit de s'informer ne rend pas toute information privée publiable.</p>
<p><b>Reporting accurately:</b> <span lang="en">The message claimed that classes would be cancelled. The head teacher confirmed that sports practice, not lessons, had been postponed. She said that lessons would continue as usual.</span> Choisis le verbe de discours selon le statut de l’information : <span lang="en">claim</span> (affirmer sans valider), <span lang="en">state</span> (déclarer), <span lang="en">confirm</span> (confirmer), <span lang="en">suggest</span> (suggérer).</p>
<p><b>Polite clarification:</b> <span lang="en">Could you confirm whether the notice applies to all classes? Could you tell me when the practice will take place?</span> Dans une question indirecte, le sujet précède le verbe : <span lang="en">when the practice will take place</span>, pas <span lang="en">when will the practice take place</span>.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading and data (6 marks).</b> Use the chart. (a) Identify the population, country and year (2). (b) Find the rural and urban rates and calculate the gap in percentage points (2). (c) Explain why “79.4% of all Internet users live in urban areas” cannot be concluded from this chart (2).</span>',
       '<p lang="en"><b>(a)</b> People aged ten or over in Senegal in 2024. <b>(b)</b> Rural: 41.3%; urban: 79.4%; 79.4 − 41.3 = <strong>38.1 percentage points</strong>. <b>(c)</b> 79.4% is the share of urban residents aged ten and over who had access, not the share of all Internet users living in urban areas. The denominators differ.</p>'),
      ('<span lang="en"><b>Part II — Language in context (6 marks).</b> A pupil said on Monday, “Our school will post a notice tomorrow.” (a) Report this statement on Wednesday, using the past reporting verb said (2). (b) Complete the indirect question: Could you tell me where … (the announcement / be / posted)? Use the future passive (2). (c) Rewrite without changing the meaning: The rural access rate was lower than the urban rate. Begin with “The urban rate…” (2).</span>',
       '<p lang="en"><b>(a)</b> The pupil said on Monday that their school would post a notice the following day (Tuesday). “Our” changes to a pronoun matching the reported speaker; may also use “his/her school” if specified. <b>(b)</b> Could you tell me where the announcement will be posted? <b>(c)</b> The urban rate was higher than the rural rate. Notice the normal subject–verb order in the indirect question.</p>'),
      ('<span lang="en"><b>Part III — Writing (8 marks).</b> Write 90–120 words to your fictional school newsletter explaining why access to reliable educational information matters. Use one statistic from the chart, distinguish a fact from an opinion, propose two practical ways to reach students with different Internet access, and end with a recommendation. Do not invent a statistic or use real personal details.</span>',
       '<p lang="en"><b>One possible answer:</b> Reliable educational information helps students plan their work and avoid rumours. In Senegal, the rural Internet access rate among people aged ten and over was 41.3% in 2024, according to ANSD. In my view, every learner should have a fair chance to receive school notices, but that is an opinion rather than a statistic. Schools could share short, low-data files and also display printed notices in a central place. Before sharing an announcement, students should check its date and confirm it with the school. I recommend using both digital and printed channels so that more learners can stay informed.</p><p><b>Barème indicatif :</b> contenu et statistique exacte (3), deux propositions et recommandation (2), distinction fait/opinion et cohésion (1), grammaire et vocabulaire (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=6">Programme national CNA, mars 2017, p. 22</a> ; <a href="https://www.ansd.sn/sites/default/files/2026-02/SESN%202024.pdf">ANSD, Situation économique et sociale du Sénégal, édition 2024, pp. 60–61, graphique VI.4 (ENTICS 2024)</a>. Les données, le graphique, les supports et les réponses sont autonomes dans la fiche.'
    return page


def _neet_chart():
    # ENES T2 2026, p. 7–8 imprimées, graphique 7 (source ANSD).
    rows=(("Urban",27.5),("Rural",46.3),("Men",29.4),("Women",40.4),("National",35.3))
    bars=[]
    for i,(label,value) in enumerate(rows):
        y=82+37*i
        color="#126c87" if i<2 else "#8a507d" if i<4 else "#8a621d"
        bars.append(f'<text x="12" y="{y+17}" font-size="15" font-weight="700" fill="#163655">{label}</text>'
                    f'<rect x="88" y="{y}" width="{1.72*value:.3f}" height="22" rx="4" fill="{color}"/>'
                    f'<text x="{94+1.72*value:.3f}" y="{y+17}" font-size="15" font-weight="700" fill="#163655">{value:.1f}%</text>')
    ticks=''.join(f'<line x1="{88+1.72*n:.1f}" x2="{88+1.72*n:.1f}" y1="70" y2="264" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                   f'<text x="{88+1.72*n:.1f}" y="281" text-anchor="middle" fill="#163655" font-size="13">{n}</text>'
                   for n in (0,25,50,75,100))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 318" role="img" aria-label="NEET rates in Senegal, ages 15 to 24, second quarter 2026: urban 27.5 percent, rural 46.3, men 29.4, women 40.4, national 35.3" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="316" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="25" text-anchor="middle" font-size="17" font-weight="700" fill="#163655">Young people and training</text>'
            '<text x="160" y="46" text-anchor="middle" font-size="14" fill="#163655">Senegal · Q2 2026 · ages 15–24</text>'
            '<text x="160" y="64" text-anchor="middle" font-size="13" fill="#163655">Neither in work, study nor training</text>'
            +ticks+''.join(bars)+
            '<text x="170" y="305" text-anchor="middle" font-size="14" fill="#163655">NEET rate (%) · Source: ANSD</text></g></svg>')


def _jobs_dossier(page):
    section='''<div class="practice-extension">
<p><strong class="hl" lang="en">Employment</strong> : emploi ; <strong class="hl" lang="en">job seeker</strong> : demandeur d’emploi ; <strong class="hl" lang="en">qualification</strong> : qualification ; <strong class="hl" lang="en">apprenticeship</strong> : apprentissage ; <strong class="hl" lang="en">training opportunity</strong> : possibilité de formation ; <strong class="hl" lang="en">career guidance</strong> : orientation professionnelle.</p>
<p lang="en"><b>Reading real data:</b> ANSD's employment survey for the second quarter of 2026 estimated that 35.3% of Senegal's population aged 15–24 was neither working nor taking part in education or training (NEET). The rate was 46.3% in rural areas, compared with 27.5% in urban areas. Among women of that age it was 40.4%, compared with 29.4% among men.</p>'''
    section += fig(_neet_chart(), "Données réelles : ANSD, Enquête nationale sur l’emploi au Sénégal, 2e trimestre 2026, pp. 7–8 (rapport PDF pp. 8–9), graphique 7. Axe commun 0–100 % ; catégories de résidence et de sexe qui se recoupent.")
    section += '''<p><b>Comprendre l’indicateur.</b> <span lang="en">NEET</span> signifie <span lang="en">not in employment, education or training</span>. Ce taux porte sur toutes les personnes âgées de 15 à 24 ans du groupe étudié. Il ne faut pas le confondre avec le taux de chômage, calculé sur la population active selon une définition statistique. Une personne sans travail qui poursuit des études n’est pas NEET. Les cinq taux du graphique ne s’additionnent pas.</p>
<table class="table"><thead><tr><th>Expression</th><th>Usage</th></tr></thead><tbody><tr><th scope="row">A higher rate than</th><td>Comparer deux taux : <span lang="en">The rural rate was higher than the urban rate.</span></td></tr><tr><th scope="row">By … percentage points</th><td>Écart arithmétique : 46.3 − 27.5 = 18.8 points de pourcentage.</td></tr><tr><th scope="row">May help</th><td>Proposition prudente : <span lang="en">Accessible training may help.</span></td></tr><tr><th scope="row">Does not establish</th><td>Limite : <span lang="en">These data do not establish the causes of the gap.</span></td></tr></tbody></table>
<p lang="en"><b>Model interpretation:</b> The survey shows an 18.8-percentage-point gap between rural and urban young people aged 15–24. Rural training centres and affordable transport might widen access to opportunities, but we would need more evidence before deciding which measures work best.</p></div>'''
    page["sections"].append(("Careers and training: reading real employment data",section))
    page["sections"].append(("Job advertisements and interviews: ask, answer, follow up",'''<div class="practice-extension">
<p><b>Annonce fictive, distincte du CV précédent :</b></p>
<div class="practice-card" lang="en"><b>Library assistant trainee</b><p>A fictional community library in Louga is looking for a trainee for a four-week placement. Duties include organising returned books, welcoming visitors and updating borrowing records. Applicants should be punctual and able to communicate politely. Previous paid work is not required. The placement takes place on weekday afternoons. Training and supervision are provided. The advertisement does not state whether transport costs are covered.</p></div>
<p><strong class="hl">Lire l’offre avant de répondre.</strong> Repère les tâches (<span lang="en">duties</span>), compétences (<span lang="en">skills</span>), exigences (<span lang="en">requirements</span>) et renseignements manquants. Distingue <span lang="en">must</span> (obligation), <span lang="en">should</span> (attente ou conseil) et <span lang="en">do not have to</span> (absence d’obligation).</p>
<p><b>Relier temps et intentions :</b> <span lang="en">I helped at a school library last year</span> (événement daté : past simple) ; <span lang="en">I have learnt to keep records</span> (expérience utile aujourd’hui : present perfect) ; <span lang="en">I would like to develop my communication skills</span> (motivation).</p>
<div class="practice-card" lang="en"><b>Short interview model</b><p><b>Interviewer:</b> Why are you interested in this placement?<br><b>Applicant:</b> I enjoy reading and helping other learners. I organised books at my fictional school library last year, and I would like to improve my communication skills.<br><b>Interviewer:</b> Are you available every weekday afternoon?<br><b>Applicant:</b> Yes, if the placement does not conflict with my lessons. Could you tell me what time the training starts?<br><b>Interviewer:</b> We will confirm the timetable before you accept the placement.</p></div>
<p>Ne présente jamais une activité fictive comme une expérience réelle. Si une information manque, pose une question polie : <span lang="en">Could you tell me whether transport costs are covered?</span> ; l’ordre dans la question indirecte est sujet puis verbe.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading real data (6 marks).</b> Use the chart. (a) Identify the age range, period and country (2). (b) Calculate the gap between the rates for women and men, in percentage points (2). (c) Explain whether a 19-year-old student who is not employed must be classified as NEET (2).</span>',
       '<p lang="en"><b>(a)</b> People aged 15–24 in Senegal, second quarter of 2026. <b>(b)</b> 40.4 − 29.4 = <strong>11.0 percentage points</strong>. <b>(c)</b> No. The person is in education, so not being employed is insufficient to classify them as NEET.</p>'),
      ('<span lang="en"><b>Part II — Language in context (6 marks).</b> Read the fictional advertisement. (a) State one listed duty and one expected personal quality (2). (b) Complete with the correct tense: In 2025, I … (help) at a library; since then, I … (learn) to organise records (2). (c) Ask politely whether the library pays for transport, beginning with “Could you tell me…” (2).</span>',
       '<p lang="en"><b>(a)</b> For example, organising returned books; punctuality. Welcoming visitors or updating records are other listed duties; polite communication is another expected quality. <b>(b)</b> helped; have learnt / have learned. <b>(c)</b> Could you tell me whether the library pays for transport? The indirect question keeps the subject before the verb; “if” is also accepted.</p>'),
      ('<span lang="en"><b>Part III — Writing (8 marks).</b> Write 90–120 words to a fictional school careers club. Explain why access to education and training matters, quote one accurately labelled statistic from the chart, suggest two practical initiatives and explain how you would check whether one initiative works. Use cautious language and avoid real personal details.</span>',
       '<p lang="en"><b>One possible answer:</b> Careers guidance can help young people understand the options available to them. According to ANSD, in the second quarter of 2026 the national NEET rate for people aged 15 to 24 in Senegal was 35.3%. This figure does not explain why individuals were outside work, education or training. Our fictional careers club could organise information sessions with local training centres and hold free workshops on applications. These initiatives might help students discover new opportunities. To evaluate the workshops, the club could ask participants whether they understood the application process before and after each session. I recommend testing the activities before expanding them.</p><p><b>Barème indicatif :</b> statistique datée et exacte (2), deux initiatives cohérentes (2), évaluation concrète (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=6">Programme national CNA, mars 2017, Première, p. 22 (Trade Professions and Occupations, L et S)</a> ; <a href="https://www.ansd.sn/sites/default/files/2026-09/Rapport_ENES_T2_2026_version-ok-dssscv.pdf#page=8">ANSD, ENES T2 2026, pp. 7–8, graphique 7</a>. Supports et corrigés autonomes, annonce et entretien fictifs.'
    return page


def _prices_chart():
    # ANSD IHPC, novembre 2026, p. 6, tableau 1 : variations /12 mois.
    values=(("All items",1.6),("Food & drink",2.1),("Clothing",1.3),("Transport",0.7),("Education",2.5))
    bars=[]
    for i,(label,v) in enumerate(values):
        y=82+i*42
        color="#8a621d" if i==0 else "#126c87"
        bars.append(f'<text x="10" y="{y+17}" font-size="15" font-weight="700" fill="#163655">{label.replace("&","&amp;")}</text>'
                    f'<rect x="121" y="{y}" width="{48*v:.1f}" height="22" rx="4" fill="{color}"/>'
                    f'<text x="{127+48*v:.1f}" y="{y+17}" font-size="15" font-weight="700" fill="#163655">+{v:.1f}%</text>')
    ticks=''.join(f'<line x1="{121+48*n}" x2="{121+48*n}" y1="68" y2="285" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                   f'<text x="{121+48*n}" y="302" text-anchor="middle" fill="#163655" font-size="13">{n}</text>' for n in (0,1,2,3))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 338" role="img" aria-label="Annual consumer price changes in Senegal, November 2026 compared with November 2025: all items 1.6 percent, food and non-alcoholic drinks 2.1, clothing and footwear 1.3, transport 0.7, education services 2.5" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="336" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="26" text-anchor="middle" font-size="18" font-weight="700" fill="#163655">Consumer prices in Senegal</text>'
            '<text x="160" y="46" text-anchor="middle" font-size="14" fill="#163655">November 2026 vs November 2025</text>'
            '<text x="160" y="64" text-anchor="middle" font-size="13" fill="#163655">Selected categories · annual variation (%)</text>'
            +ticks+''.join(bars)+
            '<text x="160" y="326" text-anchor="middle" font-size="13" fill="#163655">Year-on-year change (%) · ANSD</text></g></svg>')


def _economy_dossier(page):
    section='''<div class="practice-extension">
<p><strong class="hl" lang="en">Consumer price index (CPI)</strong> : indice des prix à la consommation ; <strong class="hl" lang="en">inflation</strong> : hausse générale des prix ; <strong class="hl" lang="en">basket of goods and services</strong> : panier de biens et services ; <strong class="hl" lang="en">year-on-year</strong> : sur un an ; <strong class="hl" lang="en">month-on-month</strong> : par rapport au mois précédent ; <strong class="hl" lang="en">purchasing power</strong> : pouvoir d’achat.</p>
<p lang="en"><b>Reading real data:</b> Senegal's national statistics agency, ANSD, reported that consumer prices in November 2026 were 1.6% higher than in November 2025. Food and non-alcoholic drinks rose by 2.1%, education services by 2.5%, clothing and footwear by 1.3%, and transport by 0.7%. These are changes in price indices, not prices in CFA francs. The overall index combines categories using weights that reflect household expenditure.</p>'''
    section += fig(_prices_chart(), "Données réelles : ANSD, IHPC (base 100 en 2023), note mensuelle de novembre 2026, pp. 2 et 6, tableau 1. « Food & drink » = produits alimentaires et boissons non alcoolisées ; « Clothing » = vêtements et chaussures. Échelle commune de 0 à 3 %.")
    section += '''<table class="table"><thead><tr><th>Selected category</th><th>Monthly change (Oct.–Nov. 2026)</th><th>Annual change (Nov. 2025–Nov. 2026)</th></tr></thead><tbody><tr><th scope="row">All items</th><td>−0.2%</td><td>+1.6%</td></tr><tr><th scope="row">Food &amp; non-alcoholic drinks</th><td>−0.4%</td><td>+2.1%</td></tr><tr><th scope="row">Clothing &amp; footwear</th><td>−0.2%</td><td>+1.3%</td></tr><tr><th scope="row">Transport</th><td>−0.2%</td><td>+0.7%</td></tr><tr><th scope="row">Education services</th><td>0.0%</td><td>+2.5%</td></tr></tbody></table>
<p><strong class="hl">Deux périodes, deux comparaisons.</strong> Une baisse de 0,2 % entre octobre et novembre 2026 et une hausse de 1,6 % depuis novembre 2025 ne sont pas contradictoires. <span lang="en">Prices fell during the month but were higher than a year earlier.</span> « Rose by 2.1% » exprime la variation du niveau des prix ; « 2.5% − 2.1% = 0.4 percentage points » compare deux taux. Le chiffre global n'est pas la moyenne simple des quatre catégories sélectionnées.</p>
<p><b>Interpreting the index:</b> le panier statistique décrit une évolution moyenne pondérée. Il ne donne pas le prix de chaque produit, ni les dépenses d'un ménage particulier. Si le revenu nominal reste fixe, une hausse de prix peut réduire ce que le ménage peut acheter, mais la situation dépend de ses achats et de son revenu.</p>
<div class="practice-card" lang="en"><b>Model: a short report</b><p>According to ANSD, consumer prices in Senegal were 1.6% higher in November 2026 than one year earlier, although they fell by 0.2% compared with October 2026. Education services rose faster than transport over the year. However, the index is a weighted average, so it does not mean that every product became more expensive. A household may compare prices, quantities and transport costs before making a decision.</p></div></div>'''
    page["sections"].append(("Reading real data: inflation and consumer prices",section))
    page["sections"].append(("Shopping decisions: unit prices and a limited budget",'''<div class="practice-extension">
<p><b>Situation fictive (les prix ci-dessous ne sont pas des prix observés).</b> Une famille compare les offres pour quatre kilos de riz, un litre d’huile et un panier de légumes. Elle dispose de 5,000 CFA francs. Les montants de transport représentent un aller-retour.</p>
<table class="table"><thead><tr><th>Item</th><th>Shop A</th><th>Shop B</th></tr></thead><tbody><tr><th scope="row">Rice (per kg)</th><td>550 F</td><td>500 F</td></tr><tr><th scope="row">Oil (per litre)</th><td>1,300 F</td><td>1,450 F</td></tr><tr><th scope="row">Vegetables (one basket)</th><td>900 F</td><td>950 F</td></tr><tr><th scope="row">Return transport</th><td>250 F</td><td>450 F</td></tr></tbody></table>
<p><b>Compare like with like:</b> <span lang="en">How much rice do we need? How many baskets of vegetables? How much does a litre of oil cost?</span> <strong class="hl">Rice, oil, money</strong> sont indénombrables ; <span lang="en">kilos, litres, baskets, coins</span> sont dénombrables. Pour un choix raisonné, utilise <span lang="en">per kilogram, per litre, total cost, change, cheaper, less expensive, within budget, afford</span>.</p>
<p><b>Worked example:</b> Shop A: 4 × 550 + 1,300 + 900 + 250 = <strong>4,650 F</strong>. Shop B: 4 × 500 + 1,450 + 950 + 450 = <strong>4,850 F</strong>. Both are within the 5,000 F budget; although rice costs less at B, the total is 200 F higher. A leaves 350 F; B leaves 150 F.</p>
<p lang="en"><b>Polite request:</b> Could you tell me how much the oil costs per litre? <b>Decision:</b> I would choose shop A if the quantities and quality were comparable, because the total cost is lower. <b>Limit:</b> If product quality or availability differs, price alone is not enough.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading real data (6 marks).</b> Use the chart and the monthly table. (a) Give the country, year and the period compared by the annual rates (2). (b) Calculate the difference between the annual rates for education and transport (2). (c) Explain how the overall price index could fall during November 2026 while increasing over the year (2).</span>',
       '<p lang="en"><b>(a)</b> Senegal, November 2026 compared with November 2025. <b>(b)</b> 2.5 − 0.7 = <strong>1.8 percentage points</strong>. <b>(c)</b> The monthly comparison uses October 2026; the annual comparison uses November 2025. An index can fall compared with the previous month and still be above its level a year earlier.</p>'),
      ('<span lang="en"><b>Part II — Language and shopping (6 marks).</b> Use the same fictional shop prices, but a different basket: two kilos of rice, two litres of oil and one basket of vegetables, plus return transport. (a) Calculate the total at each shop (2). (b) Complete: How … oil do we need? How … kilos of rice? (2). (c) Compare the two totals in English using “by … francs” and “cheaper” (2).</span>',
       '<p lang="en"><b>(a)</b> A: 2 × 550 + 2 × 1,300 + 900 + 250 = <strong>4,850 F</strong>. B: 2 × 500 + 2 × 1,450 + 950 + 450 = <strong>5,300 F</strong>. <b>(b)</b> much; many. <b>(c)</b> Shop A is cheaper by 450 CFA francs for this basket (5,300 − 4,850).</p>'),
      ('<span lang="en"><b>Part III — Writing (8 marks).</b> Write 90–120 words to a fictional school consumer club. Explain one accurately labelled ANSD statistic, distinguish a monthly change from an annual change, propose two practical ways to compare shopping offers and end with a cautious recommendation. Do not treat the fictional prices as actual market data.</span>',
       '<p lang="en"><b>One possible answer:</b> Consumer prices can affect what families are able to buy. According to ANSD, food and non-alcoholic drinks in Senegal were 2.1% more expensive in November 2026 than a year earlier, even though their price index fell by 0.4% from October. These figures describe average price movements, not the cost of each food item. Shoppers could compare the price per kilogram at different stalls and add the cost of transport before choosing a shop. I would recommend preparing a simple budget and comparing products of similar quality. A lower price is useful only if the product meets our needs.</p><p><b>Barème indicatif :</b> statistique datée et exacte (2), distinction des périodes (2), deux conseils et recommandation (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=4">Programme CNA, mars 2017, Première p. 20 (Economy, S et L)</a> ; <a href="https://www.ansd.sn/sites/default/files/2026-12/IHPC_base2023_Novembre_26.pdf#page=2">ANSD, IHPC, novembre 2026, pp. 2 et 6, tableau 1</a>. Supports, graphique et réponses autonomes ; exemple d’achat fictif.'
    return page


def _waste_chart():
    # ANSD, RGPH-5 2023, chapitre VIII.9.3.5, graphique 11 ; deux modes sélectionnés.
    groups=(("Urban",61.7,9.3),("Rural",3.9,58.0),("Senegal",40.3,27.3))
    parts=[]
    x0=29
    scale=3.45
    for i,(label,truck,dump) in enumerate(groups):
        y=119+i*76
        parts.append(f'<text x="12" y="{y-7}" font-size="16" font-weight="700" fill="#163655">{label}</text>')
        for v,dy,color in ((truck,0,"#126c87"),(dump,24,"#a34c29")):
            parts.append(f'<rect x="{x0}" y="{y+dy}" width="{v*scale:.2f}" height="19" rx="3" fill="{color}"/>'
                         f'<text x="{x0+v*scale+6:.2f}" y="{y+dy+14}" font-size="14" font-weight="700" fill="#163655">{v:.1f}%</text>')
    ticks=''.join(f'<line x1="{x0+scale*n:.2f}" x2="{x0+scale*n:.2f}" y1="110" y2="318" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                  f'<text x="{x0+scale*n:.2f}" y="336" text-anchor="middle" fill="#163655" font-size="13">{n}</text>' for n in (0,20,40,60))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 369" role="img" aria-label="Main household waste disposal methods in Senegal, 2023: truck collection urban 61.7 percent, rural 3.9, national 40.3; uncontrolled dumping urban 9.3, rural 58.0, national 27.3" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="367" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="26" text-anchor="middle" font-size="18" font-weight="700" fill="#163655">Household waste in Senegal</text>'
            '<text x="160" y="46" text-anchor="middle" font-size="14" fill="#163655">Main disposal method · 2023</text>'
            '<rect x="16" y="59" width="13" height="13" rx="2" fill="#126c87"/><text x="35" y="70" font-size="13" fill="#163655">Truck collection (first bar)</text>'
            '<rect x="16" y="77" width="13" height="13" rx="2" fill="#a34c29"/><text x="35" y="88" font-size="13" fill="#163655">Uncontrolled dumping (second)</text>'
            +ticks+''.join(parts)+
            '<text x="160" y="357" text-anchor="middle" font-size="13" fill="#163655">Share of households (%) · ANSD</text></g></svg>')


def _environment_dossier(page):
    section='''<div class="practice-extension">
<p><strong class="hl" lang="en">Household waste</strong> : ordures ménagères ; <strong class="hl" lang="en">waste collection</strong> : collecte des déchets ; <strong class="hl" lang="en">uncontrolled dumping</strong> : dépôt sauvage ; <strong class="hl" lang="en">litter</strong> : déchets abandonnés ; <strong class="hl" lang="en">public services</strong> : services publics ; <strong class="hl" lang="en">raise awareness</strong> : sensibiliser.</p>
<p lang="en"><b>Reading real data:</b> the 2023 population and housing census in Senegal (RGPH-5) recorded the main way households disposed of their waste. Truck collection was the main method for 61.7% of urban households, compared with 3.9% of rural households. Uncontrolled dumping accounted for 9.3% in urban areas and 58.0% in rural areas. The census also recorded other methods, including carts and authorised disposal sites.</p>'''
    section += fig(_waste_chart(), "Données réelles : ANSD, RGPH-5, 2023, rapport provisoire de juillet 2024, chapitre VIII.9.3.5, graphique 11, p. 37 du chapitre Habitat. Deux modes principaux sélectionnés ; les chiffres représentent des parts de ménages, pas des masses de déchets.")
    section += '''<table class="table"><thead><tr><th>Area</th><th>Truck collection</th><th>Uncontrolled dumping</th></tr></thead><tbody><tr><th scope="row">Urban</th><td>61.7%</td><td>9.3%</td></tr><tr><th scope="row">Rural</th><td>3.9%</td><td>58.0%</td></tr><tr><th scope="row">Senegal</th><td>40.3%</td><td>27.3%</td></tr></tbody></table>
<p><strong class="hl">Lire les bons dénominateurs.</strong> 61.7% correspond à la part des ménages urbains dont le camion est le mode principal d’évacuation. Le graphique ne mesure ni le tonnage des déchets, ni la qualité du service, ni la fréquence des collectes. Les deux modes ne totalisent pas 100% : il existe d'autres modes. La situation nationale n'est pas forcément la moyenne simple des pourcentages rural et urbain.</p>
<p><b>Worked comparison:</b> nationally, truck collection was more common than uncontrolled dumping (40.3% versus 27.3%). The difference was <strong>13.0 percentage points</strong>. Do not write <em>13% more households</em> when you mean a difference of 13 points.</p>
<p lang="en"><b>Model interpretation:</b> The two areas differ substantially in their main waste disposal methods. More information is needed about available services, distances and local conditions before explaining the gap. These data describe households in 2023, not every neighbourhood today.</p></div>'''
    page["sections"].append(("Reading real data: household waste and the environment",section))
    page["sections"].append(("A school campaign: evidence, inclusive language and evaluation",'''<div class="practice-extension">
<p><b>Fictional situation:</b> a school council in Senegal wants to reduce litter in the playground. It works with staff to place clearly labelled bins and share short, accessible notices. Before launching the campaign, students count visible wrappers in two marked areas after lunch, without touching dangerous waste. One week later they repeat the count at the same time and under comparable conditions.</p>
<table class="table"><thead><tr><th>Expression</th><th>Function</th><th>Example</th></tr></thead><tbody><tr><th scope="row">Should / could</th><td>Advice / possibility</td><td>We could improve the signs.</td></tr><tr><th scope="row">Must not</th><td>Prohibition</td><td>Pupils must not touch hazardous objects.</td></tr><tr><th scope="row">Do not have to</th><td>Absence of necessity</td><td>Volunteers do not have to share private health information.</td></tr><tr><th scope="row">Will be + past participle</th><td>Future passive</td><td>The signs will be checked by staff.</td></tr><tr><th scope="row">Although / however</th><td>Concession / contrast</td><td>Although litter decreased, more observations are needed.</td></tr></tbody></table>
<p><strong class="hl">Mesurer avant de conclure.</strong> Exemple fictif : 40 emballages avant la campagne, 30 après ; la diminution est de 10 emballages, soit 25% de la valeur initiale. Il faut répéter la mesure pour tenir compte de la fréquentation, de la météo et du nettoyage. Une baisse observée ne prouve pas à elle seule que les affiches en sont la cause.</p>
<div class="practice-card" lang="en"><b>A short public notice (fictional)</b><p>Please use the labelled bins. Report broken glass or other hazardous waste to a responsible adult; do not touch it. Staff will check whether the signs are clear and accessible. The council welcomes suggestions from all pupils. We will compare our observations over several weeks to see whether the plan needs to be improved.</p></div>
<p><b>Method:</b> describe the evidence and its limits, suggest realistic action using modals, and state how you would assess progress. Keep your report respectful: do not blame a group or assume a disability or health condition.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading real data (6 marks).</b> Use the chart. (a) Identify the country, year and population measured (2). (b) Calculate the difference between the urban and rural truck collection shares in percentage points (2). (c) Explain whether we can use this chart to calculate the number of tonnes of waste collected (2).</span>',
       '<p lang="en"><b>(a)</b> Senegal, 2023, households classified by their main waste disposal method. <b>(b)</b> 61.7 − 3.9 = <strong>57.8 percentage points</strong>. <b>(c)</b> No. These percentages refer to households, not to the weight or quantity of waste.</p>'),
      ('<span lang="en"><b>Part II — Language and evaluation (6 marks).</b> In a new fictional observation, the council counts 54 wrappers before a campaign and 33 after it. (a) Calculate the decrease in wrappers (2). (b) Rewrite in the future passive: Staff will check the bins (2). (c) Complete with “must not” or “do not have to”: Pupils … touch hazardous objects; volunteers … disclose private medical information (2).</span>',
       '<p lang="en"><b>(a)</b> 54 − 33 = <strong>21 wrappers</strong>. <b>(b)</b> The bins will be checked by staff. <b>(c)</b> must not; do not have to. The first is a prohibition; the second means disclosure is not necessary.</p>'),
      ('<span lang="en"><b>Part III — Writing (8 marks).</b> Write 90–120 words to a fictional school council. Describe one accurately labelled 2023 ANSD statistic and its limits. Suggest two safe, inclusive measures to reduce litter and explain how you would evaluate one of them. Use a modal verb and a contrast connector. Do not invent personal or medical details.</span>',
       '<p lang="en"><b>One possible answer:</b> A cleaner school is a shared responsibility. According to ANSD, in 2023 uncontrolled dumping was the main waste disposal method for 27.3% of households in Senegal. However, this national figure does not describe our school or the amount of waste produced. We could place labelled bins near the playground and ask pupils whether the signs are easy to understand. Staff should deal with dangerous objects. The council could count visible wrappers in the same areas after lunch each week and compare the results. Although a decrease would be encouraging, further observations would help us judge whether the campaign is working.</p><p><b>Barème indicatif :</b> donnée datée et limite (2), deux propositions adaptées (2), évaluation concrète (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=5">Programme national CNA, mars 2017, Première p. 21 (Health, Welfare &amp; Environment, S et L)</a> ; <a href="https://www.ansd.sn/sites/default/files/recensements/rapport/Chapitre%208-%20HABITAT-Rapport-Provisoire-RGPH5_juillet2024.pdf#page=37">ANSD, RGPH-5 2023, rapport provisoire, chapitre Habitat, p. 37, graphique 11</a>. Graphique et exercices autonomes, campagne fictive.'
    return page


def _education_chart():
    # ANSD, RGPH-5, rapport définitif, thème XII, tableau XII-9 (p. 23).
    groups = (("Urban", 41.2, 19.8), ("Rural", 17.5, 7.1), ("Senegal", 30.3, 14.0))
    x0, scale = 29, 4.8
    bars = []
    for i, (name, gross, net) in enumerate(groups):
        y = 121 + i * 76
        bars.append(f'<text x="12" y="{y-7}" font-size="16" font-weight="700" fill="#163655">{name}</text>')
        for v, dy, color in ((gross, 0, "#126c87"), (net, 24, "#a34c29")):
            bars.append(f'<rect x="{x0}" y="{y+dy}" width="{v*scale:.2f}" height="19" rx="3" fill="{color}"/>'
                        f'<text x="{x0+v*scale+6:.2f}" y="{y+dy+14}" font-size="14" font-weight="700" fill="#163655">{v:.1f}%</text>')
    ticks = ''.join(f'<line x1="{x0+scale*n:.2f}" x2="{x0+scale*n:.2f}" y1="111" y2="318" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                    f'<text x="{x0+scale*n:.2f}" y="336" text-anchor="middle" fill="#163655" font-size="13">{n}</text>' for n in (0,10,20,30,40,50))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 369" role="img" aria-label="Secondary school enrolment rates in Senegal, 2023, official ages 16 to 18: urban gross 41.2 percent net 19.8, rural gross 17.5 net 7.1, national gross 30.3 net 14.0" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="367" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="26" text-anchor="middle" font-size="18" font-weight="700" fill="#163655">Secondary schooling in Senegal</text>'
            '<text x="160" y="47" text-anchor="middle" font-size="14" fill="#163655">2023 · official age range 16–18</text>'
            '<rect x="16" y="60" width="13" height="13" rx="2" fill="#126c87"/><text x="35" y="71" font-size="14" fill="#163655">Gross enrolment rate (first bar)</text>'
            '<rect x="16" y="80" width="13" height="13" rx="2" fill="#a34c29"/><text x="35" y="91" font-size="14" fill="#163655">Net enrolment rate (second bar)</text>'
            +ticks+''.join(bars)+
            '<text x="160" y="358" text-anchor="middle" font-size="13" fill="#163655">Enrolment rate (%) · ANSD, RGPH-5</text></g></svg>')


def _education_dossier(page):
    section = '''<div class="practice-extension">
<p><strong class="hl" lang="en">School enrolment</strong> : scolarisation ; <strong class="hl" lang="en">official school-age population</strong> : population de l’âge théorique d’un cycle ; <strong class="hl" lang="en">gross enrolment rate (GER)</strong> : taux brut de scolarisation (TBS) ; <strong class="hl" lang="en">net enrolment rate (NER)</strong> : taux net de scolarisation (TNS) ; <strong class="hl" lang="en">gap</strong> : écart ; <strong class="hl" lang="en">learning opportunities</strong> : possibilités d’apprentissage.</p>
<p lang="en"><b>Reading real data:</b> the 2023 population census in Senegal (RGPH-5) reports a gross secondary enrolment rate of 30.3% and a net rate of 14.0%. The official age range used for this level is 16–18. Both rates are higher in urban areas than in rural areas. The two indicators have the same age-group denominator, but different numerators.</p>'''
    section += fig(_education_chart(), "Données réelles : ANSD, RGPH-5 2023, rapport définitif, thème XII, p. 23, tableau XII-9. Cycle secondaire (16–18 ans), ensemble des sexes. Comparaison sur une même échelle de 0 à 50 %.")
    section += '''<table class="table"><thead><tr><th>Area</th><th>Gross rate (%)</th><th>Net rate (%)</th></tr></thead><tbody><tr><th scope="row">Urban</th><td>41.2</td><td>19.8</td></tr><tr><th scope="row">Rural</th><td>17.5</td><td>7.1</td></tr><tr><th scope="row">Senegal</th><td>30.3</td><td>14.0</td></tr></tbody></table>
<p><strong class="hl">Two measures, two questions.</strong> Le <em>gross enrolment rate</em> rapporte tous les élèves inscrits au cycle secondaire, quel que soit leur âge, à la population d’âge théorique (16–18 ans). Le <em>net enrolment rate</em> rapporte uniquement les 16–18 ans inscrits à ce cycle à la même population. Le taux brut peut donc dépasser 100 % ; pas le taux net. Ces taux ne sont ni des taux de réussite au Bac, ni des taux d'abandon scolaire.</p>
<p><b>Worked example (fictional counts):</b> if a district has 200 young people aged 16–18, 60 learners of all ages enrolled at secondary level, and 32 learners aged 16–18 enrolled at that level, GER = 60 ÷ 200 × 100 = <strong>30%</strong>, NER = 32 ÷ 200 × 100 = <strong>16%</strong>. These invented numbers illustrate the definitions, not an actual district.</p>
<p><strong class="hl">Compare rates in percentage points.</strong> The urban/rural difference in the gross rate is 41.2 − 17.5 = <strong>23.7 percentage points</strong>. The national rate is not the simple mean of both area rates. A lower rate alone cannot tell us why students are not enrolled or which intervention would be effective.</p>
<p lang="en"><b>Model:</b> According to ANSD, the urban net enrolment rate at secondary level was 19.8% in Senegal in 2023, compared with 7.1% in rural areas. This difference is worth investigating. The census figures do not prove that any single factor caused the gap. More information about transport, school access and other circumstances would be useful.</p></div>'''
    page["sections"].append(("Reading real data: secondary education and equal opportunities", section))
    page["sections"].append(("Citizenship, study skills and a school reading project", '''<div class="practice-extension">
<p><b>Fictional situation:</b> a school reading club wants pupils with different learning needs to participate. It plans a reading corner, a quiet study session, a storytelling meeting and group discussions with agreed rules. The club welcomes knowledge from families and communities as well as written books. Participation is voluntary and no pupil has to disclose personal or family circumstances.</p>
<table class="table"><thead><tr><th>Structure</th><th>Use</th><th>Example</th></tr></thead><tbody><tr><th scope="row">who / which / where</th><td>Relative clauses</td><td>A library is a place where students can read.</td></tr><tr><th scope="row">more … than</th><td>Comparison</td><td>Group work can be more interactive than silent reading.</td></tr><tr><th scope="row">if + present, will + verb</th><td>First conditional</td><td>If the library opens after class, more pupils will be able to use it.</td></tr><tr><th scope="row">could / should</th><td>Possibility / recommendation</td><td>The club could lend books; members should listen respectfully.</td></tr><tr><th scope="row">although / whereas</th><td>Concession / contrast</td><td>Although learners differ, everyone deserves respect.</td></tr></tbody></table>
<p><strong class="hl">Plan, practise, evaluate.</strong> Before a project, set a clear learning goal (e.g. explain the main idea of a short text). Use a checklist: title, two useful ideas, new vocabulary, one question. After a session, try a different but similar text and compare your answers with the criteria, not with other pupils. This connects study skills with active citizenship and peaceful discussion.</p>
<div class="practice-card" lang="en"><b>Model: a polite request</b><p>Dear Head Teacher,</p><p>We are writing to suggest a reading corner where pupils can borrow books and share summaries. If the school gives the club a regular meeting time, we will organise sessions that welcome different ways of learning. We could invite volunteers to tell stories and help pupils discuss them respectfully. We would be grateful for your advice.</p><p>Yours faithfully,<br>Members of the fictional reading club</p></div>
<p><b>Method:</b> present an accurate observation, explain its limits, make realistic proposals, and choose a way to evaluate progress without collecting private information. In a formal letter, use a polite opening and closing; in an opinion paragraph, include a clear argument and example.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading real data (6 marks).</b> Use the chart. (a) Identify the country, year and official age range for secondary education (2). (b) Calculate the urban/rural difference in the <em>net</em> rate in percentage points (2). (c) Does the national net rate of 14.0% mean that 14% of enrolled pupils passed the Bac? Justify (2).</span>',
       '<p lang="en"><b>(a)</b> Senegal, 2023, ages 16–18. <b>(b)</b> 19.8 − 7.1 = <strong>12.7 percentage points</strong>. <b>(c)</b> No. The net rate compares those aged 16–18 who are enrolled at secondary level with the whole population of that age group. It does not measure exam results.</p>'),
      ('<span lang="en"><b>Part II — Language and applying definitions (6 marks).</b> A fictional district has 500 young people aged 16–18, 155 pupils of all ages at secondary level and 70 pupils aged 16–18 at that level. (a) Calculate GER and NER (2). (b) Join: This is a room. Pupils study there after class. Use <em>where</em> (2). (c) Complete: If the club lends books, more pupils … (be able to) read them (2).</span>',
       '<p lang="en"><b>(a)</b> GER = 155 ÷ 500 × 100 = <strong>31%</strong>; NER = 70 ÷ 500 × 100 = <strong>14%</strong>. <b>(b)</b> This is a room where pupils study after class. <b>(c)</b> If the club lends books, more pupils will be able to read them.</p>'),
      ('<span lang="en"><b>Part III — Writing (8 marks).</b> Write 90–120 words to a fictional school council about learning opportunities. Include one accurate, dated ANSD statistic and its limits, suggest two inclusive actions, and explain how you would check whether one works. Use a relative clause and a first conditional. No real identities or private data.</span>',
       '<p lang="en"><b>One possible answer:</b> According to ANSD, in 2023 the rural net secondary enrolment rate in Senegal was 7.1%. This measure concerns the official age group of 16 to 18, not examination results. Our fictional school council could create a quiet reading corner where pupils can use shared books. It could also organise discussion sessions that welcome different ways of learning. If the club provides short practice texts, pupils will be able to check their understanding. We could compare anonymous group totals from similar reading activities before and after the project. However, the national census does not explain our individual school’s needs, so we should ask for suggestions.</p><p><b>Barème indicatif :</b> donnée datée et limite (2), deux propositions adaptées (2), évaluation concrète (2), relative, conditionnelle et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=6">Programme national CNA, mars 2017, Première p. 22 (Education, séries L)</a> ; <a href="https://www.ansd.sn/sites/default/files/recensements/rapport/Chapitre-12_SITUATION-FEMMES-Rapport-def-RGPH-5.pdf#page=23">ANSD, RGPH-5 2023, rapport définitif, thème XII, p. 23, tableau XII-9</a> ; <a href="https://www.ansd.sn/sites/default/files/recensements/rapport/Chapitre-2_EDUCATION-Rapport-def-RGPH-5.pdf#page=27">ANSD, thème II, p. 27</a>. Supports et corrigés autonomes, exemples et club fictifs.'
    return page


def _science_power_chart():
    # Senelec Rapport annuel 2025, p. 22, tableau de production par source.
    values = (("Thermal", 5832.76, "#a34c29"), ("Hydropower", 806.97, "#126c87"),
              ("Solar", 437.91, "#367a49"), ("Wind", 408.69, "#6957a6"))
    total = sum(v for _, v, _ in values)
    bars = []
    x0, scale = 23, 2.45
    for i, (name, value, color) in enumerate(values):
        share = value / total * 100
        y = 81 + i * 58
        bars.append(f'<text x="15" y="{y-7}" font-size="16" font-weight="700" fill="#163655">{name}</text>'
                    f'<rect x="{x0}" y="{y}" width="{share*scale:.2f}" height="22" rx="3" fill="{color}"/>'
                    f'<text x="{x0+share*scale+6:.2f}" y="{y+16}" font-size="14" font-weight="700" fill="#163655">{share:.1f}%</text>')
    ticks = ''.join(f'<line x1="{x0+scale*n:.2f}" x2="{x0+scale*n:.2f}" y1="70" y2="281" stroke="#bfd3df" stroke-dasharray="3 3"/>'
                    f'<text x="{x0+scale*n:.2f}" y="302" text-anchor="middle" fill="#163655" font-size="13">{n}</text>' for n in (0,25,50,75,100))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 339" role="img" aria-label="Electricity by source in Senegal in 2025, Senelec annual report: thermal 77.9 percent, hydropower 10.8, solar 5.8, wind 5.5" style="max-width:100%;height:auto">'
            '<rect x="1" y="1" width="318" height="337" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>'
            '<g font-family="Arial,sans-serif"><text x="160" y="27" text-anchor="middle" font-size="19" font-weight="700" fill="#163655">Electricity by source</text>'
            '<text x="160" y="50" text-anchor="middle" font-size="15" fill="#163655">Senegal · 2025 · Senelec report</text>'
            +ticks+''.join(bars)+
            '<text x="160" y="323" text-anchor="middle" font-size="13" fill="#163655">Share of electricity generated (%)</text></g></svg>')


def _science_dossier(page):
    section = '''<div class="practice-extension">
<p lang="en"><strong class="hl">Science, energy and reliable evidence.</strong> In its 2025 annual report, Senelec records 7,486.33 GWh of electricity produced or purchased, classified by energy source. Thermal generation was the largest category. Electricity from hydropower, sunlight and wind represented about 22.1% of the reported total. These figures describe energy over a year, not how much power each generator can supply at one moment.</p>
<figure style="margin:12px 0">''' + _science_power_chart() + '''<figcaption>Original chart from Senelec, <i>Rapport annuel 2025</i>, p. 22, production by source. Shares calculated from the published GWh totals, rounded to one decimal place.</figcaption></figure>
<table class="table"><thead><tr><th>Source</th><th>2024 (GWh)</th><th>2025 (GWh)</th></tr></thead><tbody><tr><th scope="row">Thermal</th><td>6,029.92</td><td>5,832.76</td></tr><tr><th scope="row">Hydropower</th><td>651.73</td><td>806.97</td></tr><tr><th scope="row">Solar</th><td>410.38</td><td>437.91</td></tr><tr><th scope="row">Wind</th><td>373.83</td><td>408.69</td></tr><tr><th scope="row">Total</th><td>7,465.86</td><td>7,486.33</td></tr></tbody></table>
<p><strong class="hl">Power vs energy.</strong> Power is the rate of energy transfer (W, kW or MW); energy is an amount over a period (Wh, kWh or GWh). One GWh equals one million kWh. For constant power, energy in kWh equals power in kW multiplied by time in hours. A fictional 0.2 kW projector used for 3 hours consumes 0.6 kWh, not 0.6 kW.</p>
<p><b>Worked example:</b> the amount from the three renewable categories in 2025 was 806.97 + 437.91 + 408.69 = <strong>1,653.57 GWh</strong>; its share was 1,653.57 ÷ 7,486.33 × 100 ≈ <strong>22.1%</strong>. In 2024 it was about 19.2%. The difference is approximately 2.9 percentage points using the unrounded shares. This is not a percentage of installed power or the share of households with access to electricity.</p>
<p lang="en"><b>Model:</b> Solar generation increased from 410.38 GWh in 2024 to 437.91 GWh in 2025, whereas thermal generation fell. However, the data do not establish why this happened. We would need further evidence about demand, weather and other factors before explaining the changes.</p>
<p><b>Language toolkit:</b> <strong class="hl">generate</strong> (produire), <strong class="hl">energy source</strong> (source d'énergie), <strong class="hl">power</strong> (puissance), <strong class="hl">annual output</strong> (production annuelle), <strong class="hl">share</strong> (part), <strong class="hl">evidence</strong> (éléments de preuve). Use <em>rose from … to …</em> for a change; <em>rose by …</em> for the amount of the change. English numbers use a decimal point and a comma as a thousands separator here: 1,653.57.</p></div>'''
    page["sections"].append(("Reading real scientific data: electricity production in Senegal", section))
    page["sections"].append(("A scientific report: evidence, information and clear language", '''<div class="practice-extension">
<p lang="en">A fictional class wants to compare how much electricity its classroom equipment uses. Instead of making assumptions, pupils read a simulated table of power ratings and operating times. They check units and calculate energy using the same method for each device. They then write a short report stating their assumptions and the limits of their results. No practical electrical work is required.</p>
<table class="table"><thead><tr><th>Structure</th><th>Use</th><th>Example</th></tr></thead><tbody><tr><th scope="row">Passive voice</th><td>Process and evidence</td><td>The figures are recorded in gigawatt-hours.</td></tr><tr><th scope="row">whereas / compared with</th><td>Compare facts</td><td>Solar output rose, whereas thermal output fell.</td></tr><tr><th scope="row">may / might</th><td>Possibility</td><td>Several factors may influence annual output.</td></tr><tr><th scope="row">if + present, will + verb</th><td>Likely result under a condition</td><td>If the duration doubles at constant power, the energy used will double.</td></tr><tr><th scope="row">must / should</th><td>Requirement / recommendation</td><td>We must check the units; we should record our assumptions.</td></tr></tbody></table>
<p><strong class="hl">Four steps to reliable reporting:</strong> identify the source and date; check units and reproduce a calculation; report observations separately from possible explanations; state what additional evidence would be useful. For online information, compare the original report with the secondary summary, rather than treating a headline as proof.</p>
<div class="practice-card" lang="en"><b>Model scientific paragraph</b><p>The data were taken from a dated annual report. I calculated the share of each source using the total for the same year. Hydropower contributed more electricity than either solar or wind. These figures show annual energy, not installed capacity. If we want to explain the changes, we should examine more information about the generation conditions and electricity demand.</p></div></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading real data (6 marks).</b> Use the chart and production table. (a) Which source contributed most electricity in 2025 and what was its share, rounded to one decimal place? (2) (b) Calculate the absolute change in solar generation from 2024 to 2025 in GWh (2). (c) Does the 2025 wind share measure installed wind power? Explain (2).</span>',
       '<p lang="en"><b>(a)</b> Thermal generation, <strong>77.9%</strong>. <b>(b)</b> 437.91 − 410.38 = <strong>27.53 GWh</strong>. <b>(c)</b> No. The share compares the amount of wind-generated electricity over the year with the total energy reported, not installed capacity in MW.</p>'),
      ('<span lang="en"><b>Part II — Language and calculation (6 marks).</b> (a) A fictional device with constant power of 0.15 kW operates for four hours. Calculate the energy used in kWh (2). (b) Rewrite in the passive: The students recorded the readings (2). (c) Complete: If the device operates for eight hours at the same constant power, it … (use) twice as much energy (2).</span>',
       '<p lang="en"><b>(a)</b> 0.15 × 4 = <strong>0.60 kWh</strong>. <b>(b)</b> The readings were recorded by the students. <b>(c)</b> If the device operates for eight hours at the same constant power, it will use twice as much energy (1.20 kWh).</p>'),
      ('<span lang="en"><b>Part III — Scientific writing (8 marks).</b> Write 90–120 words to a fictional science club. Cite two dated values from the Senelec data and compare them; distinguish observation and explanation; suggest a method for checking a claim about electricity use. Include a passive construction and a conditional. Use only a paper or simulated investigation.</span>',
       '<p lang="en"><b>One possible answer:</b> According to Senelec, hydropower supplied 806.97 GWh in 2025, compared with 651.73 GWh in 2024. The figures were recorded as annual energy, not power. They show an increase, but they do not prove which factors caused it. Our fictional science club could check a claim about classroom electricity use by studying a simulated list of device ratings and operating times. If we use the same units for each calculation, our results will be easier to compare. We should state our assumptions and repeat the calculations independently. A clear data table would help readers assess our findings.</p><p><b>Barème indicatif :</b> données datées et comparaison (2), distinction constat/explication (2), méthode réaliste (2), passive/conditionnelle/cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=6">Programme national CNA, mars 2017, Première p. 22 (Science and Technology, séries S)</a> ; <a href="https://senelec.sn/media/rapports/pdf/Rapport_annuel_Senelec_2025_VF.pdf#page=22">Senelec, rapport annuel 2025, p. 22, tableau de production par source</a>. Graphique, méthode et exercices originaux, autonomes. Situations de classe fictives.'
    return page


def _heritage_dossier(page):
    page["sections"].append(("Senegal's heritage: places and living traditions", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> distinguer patrimoine matériel et immatériel, comprendre un document culturel en anglais, défendre une idée sans généraliser, et proposer une action de sauvegarde.</p>
<p lang="en"><b class="hl">Tangible heritage</b> includes physical places, buildings and objects that communities value. <b class="hl">Intangible cultural heritage</b> includes knowledge, skills, customs and practices that people teach and learn. A place and a living tradition may be connected without belonging to the same UNESCO list.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 316" role="img" aria-label="Three UNESCO inscription dates in Senegal: Saint-Louis 2000, Saloum Delta 2011, Ceebu Jën 2021" style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect width="320" height="316" rx="14" fill="#f8fafc" stroke="#64748b"/>
<g font-family="Arial,sans-serif" fill="#142d47"><text x="16" y="24" font-size="16" font-weight="700">Heritage in Senegal</text><text x="16" y="42" font-size="11.5">Dates of UNESCO inscription</text>
<path d="M37 67 V266" stroke="#64748b" stroke-width="3" stroke-linecap="round"/>
<g><rect x="57" y="55" width="247" height="68" rx="10" fill="#dbeafe" stroke="#2563eb"/><circle cx="37" cy="79" r="8" fill="#1d4ed8"/><text x="69" y="77" font-size="17" font-weight="700">2000 · Saint-Louis</text><text x="69" y="94" font-size="12">Historic urban heritage</text><text x="69" y="111" font-size="11" font-weight="700">WORLD HERITAGE SITE</text></g>
<g><rect x="57" y="132" width="247" height="68" rx="10" fill="#dcfce7" stroke="#15803d"/><circle cx="37" cy="156" r="8" fill="#166534"/><text x="69" y="154" font-size="17" font-weight="700">2011 · Saloum Delta</text><text x="69" y="171" font-size="12">Cultural landscape</text><text x="69" y="188" font-size="11" font-weight="700">WORLD HERITAGE SITE</text></g>
<g><rect x="57" y="209" width="247" height="68" rx="10" fill="#fef3c7" stroke="#a16207"/><circle cx="37" cy="233" r="8" fill="#92400e"/><text x="69" y="231" font-size="17" font-weight="700">2021 · Ceebu Jën</text><text x="69" y="248" font-size="12">Culinary knowledge and customs</text><text x="69" y="265" font-size="11" font-weight="700">INTANGIBLE HERITAGE LIST</text></g>
<text x="16" y="298" font-size="11">Sources: UNESCO lists 956, 1359, 01748.</text></g></svg><figcaption>Frise originale : années d'inscription, et non de création des traditions ou des sites.</figcaption></figure>
<div class="tbl"><table><thead><tr><th>Heritage</th><th>What it tells us</th><th>Possible action</th></tr></thead><tbody>
<tr><th scope="row">Island of Saint-Louis (2000)</th><td>Urban history: streets, quays and architecture.</td><td>Document buildings and support responsible conservation.</td></tr>
<tr><th scope="row">Saloum Delta (2011)</th><td>Cultural landscape: evidence of the long relationship between coastal communities and their environment.</td><td>Protect archaeological sites and respect local livelihoods.</td></tr>
<tr><th scope="row">Ceebu Jën (2021)</th><td>Living tradition: culinary skills and shared social practices, with regional variation.</td><td>Encourage intergenerational learning without prescribing one recipe to everyone.</td></tr>
</tbody></table></div>
<p lang="en"><b class="hl">Reading dossier.</b> UNESCO recognised the Island of Saint-Louis in 2000 and the Saloum Delta in 2011 on its World Heritage List. The first is a historic town, whereas the second bears evidence of generations of coastal settlement. In 2021, Ceebu Jën was recognised on the separate Representative List for living cultural heritage. Its history is linked to fishing communities in Saint-Louis. Recipes may differ, but preparing and sharing the meal can pass knowledge from one generation to another. Inscription does not mean that these traditions began in those years, nor does it mean that every family practises them in exactly the same way. Protecting heritage requires listening to communities as well as caring for objects and places.</p>
<p>Texte pédagogique original fondé sur les notices et décisions UNESCO (références facultatives en bas de fiche), sans reproduction de leurs images ni de leur texte.</p>
</div>'''))
    page["sections"].append(("Respectful language and a heritage project", '''<div class="practice-extension">
<p lang="en"><b class="hl">Key words:</b> safeguarding — sauvegarde; to pass on — transmettre; to preserve — préserver; community — communauté; custom — coutume; living heritage — patrimoine vivant; cultural landscape — paysage culturel; craftsmanship — savoir-faire artisanal.</p>
<p lang="en"><b class="hl">Language workshop:</b> Use the past simple for a dated event (<i>UNESCO recognised the practice in 2021</i>), the present perfect for an ongoing result without a specified past time (<i>Communities have passed on their skills</i>), <i>used to + infinitive</i> for past habits, and <i>be used to + noun/-ing</i> for familiarity. The passive highlights the heritage (<i>The site was inscribed in 2000</i>). <i>Although, whereas, because</i> compare, qualify and explain.</p>
<div class="practice-card" lang="en"><b class="hl">Example: fictional school heritage day.</b><p>Students invite willing community members to explain a craft, a family recipe or a local celebration. A speaker may choose what to share; nobody must disclose a religious belief or appear in a photograph. Students ask permission before recording, prepare labels in French and English, and distinguish what one participant says from what a published source establishes. Although they come from different backgrounds, they can work together on the same exhibition.</p><p><b>Method:</b> Identify the practice → Ask and listen → Verify the context → Share with permission → Reflect on what could be improved.</p></div>
<p><b class="hl">Pièges :</b> ne pas confondre date d’inscription et date d’origine ; ne pas assimiler une pratique à un site ni à toutes les familles ; ne pas confondre <i>used to do</i> et <i>am used to doing</i> ; ne pas donner une opinion comme un fait vérifié.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading and comparison (6 marks).</b> Use the timeline and dossier. (a) Name the two World Heritage sites, with their inscription dates (2). (b) Which example belongs to a different UNESCO list? Why? (2). (c) Does 2021 mean that Ceebu Jën was invented that year? Explain (2).</span>',
       '<p lang="en"><b>(a)</b> Island of Saint-Louis (2000) and Saloum Delta (2011). <b>(b)</b> Ceebu Jën (2021); it represents a living culinary practice rather than a listed physical site. <b>(c)</b> No. The date marks its UNESCO inscription, not the origin of the tradition.</p>'),
      ('<span lang="en"><b>Part II — Vocabulary and language (6 marks).</b> (a) Rewrite in the passive: UNESCO inscribed the Island of Saint-Louis in 2000 (2). (b) Complete: My aunt used to … (prepare) the dish on Sundays; I am used to … (learn) from her (2). (c) Combine using <i>although</i>: Our classmates follow different customs. They can cooperate on the exhibition (2).</span>',
       '<p lang="en"><b>(a)</b> The Island of Saint-Louis was inscribed by UNESCO in 2000. <b>(b)</b> My aunt used to <strong>prepare</strong> the dish on Sundays; I am used to <strong>learning</strong> from her. <b>(c)</b> Although our classmates follow different customs, they can cooperate on the exhibition.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write 90–120 words to propose a fictional school heritage exhibition. Include two accurate, dated facts from the dossier, explain how to safeguard one living practice or cultural site, and describe how to welcome people with different customs. Use one passive sentence and one contrast connector.</span>',
       '<p lang="en"><b>One possible answer:</b> Our school could organise an exhibition about Senegalese heritage. The Island of Saint-Louis was inscribed on the World Heritage List in 2000, while Ceebu Jën was recognised on the intangible heritage list in 2021. These examples show that heritage includes both places and living practices. We could invite willing community members to describe how they learned a craft or a recipe. Although families may have different customs, everyone should be welcome. We would ask permission before taking photographs and explain the context of each contribution. Our exhibition could also encourage pupils to care for historic places.</p><p><b>Barème indicatif :</b> faits exacts et datés (2), sauvegarde concrète (2), respect et nuance (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=6">Programme national CNA, mars 2017, Première p. 22 (Cultural Heritage, séries L)</a> ; UNESCO : <a href="https://whc.unesco.org/en/list/956/">Island of Saint-Louis (2000)</a>, <a href="https://whc.unesco.org/en/list/1359/">Saloum Delta (2011)</a>, <a href="https://ich.unesco.org/en/Decisions/16.COM/8.b.36">décision 16.COM 8.b.36 (Ceebu Jën, 2021)</a> et <a href="https://ich.unesco.org/en/RL/ceebu-jn-the-culinary-art-of-senegal-01748">notice 01748</a>. Frise, textes pédagogiques et exercices originaux, autonomes. Projet de classe fictif.'
    return page


def _leisure_dossier(page):
    page["sections"].append(("Sport, culture and participation: Dakar 2026", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> lire et comparer des données culturelles et sportives, expliquer ses préférences, négocier un programme de loisirs et proposer des activités accessibles.</p>
<p lang="en"><b class="hl">Reading dossier.</b> At the Youth Olympic Games in Senegal, sports and cultural exchange were brought together. The official media advisory, updated on 29 October 2026, announced a programme running from 31 October to 13 November, with venues in Dakar, Diamniadio and Saly. It distinguished sports in the medal competition from activities intended to encourage young people to discover sports. The two categories have different purposes: winning a medal is not the only way to take part. The event also offered opportunities for learning and cultural exchange. A school does not need to organise a large international event to apply this idea. It could combine a sports activity with a drama workshop, a reading club or an exhibition.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 258" role="img" aria-label="Dakar 2026 official programme: 25 competition sports and 10 engagement sports, not numbers of athletes" style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="256" rx="12" fill="#f3f8fc" stroke="#86a8bd"/>
<g font-family="Arial,sans-serif" fill="#163655">
<text x="16" y="25" font-size="18" font-weight="700">Dakar 2026</text><text x="16" y="45" font-size="13">Official programme · number of sports</text>
<text x="16" y="72" font-size="16" font-weight="700">Medal competition</text><rect x="16" y="80" width="250" height="29" rx="4" fill="#145d8a"/><text x="256" y="100" text-anchor="end" font-size="17" font-weight="700" fill="#fff">25</text>
<text x="16" y="137" font-size="16" font-weight="700">Sport discovery / engagement</text><rect x="16" y="145" width="100" height="29" rx="4" fill="#247a48"/><text x="106" y="165" text-anchor="end" font-size="17" font-weight="700" fill="#fff">10</text>
<line x1="16" y1="192" x2="266" y2="192" stroke="#64748b"/><g font-size="12" text-anchor="middle">
<text x="16" y="208">0</text><text x="66" y="208">5</text><text x="116" y="208">10</text><text x="166" y="208">15</text><text x="216" y="208">20</text><text x="266" y="208">25</text></g>
<g stroke="#64748b"><path d="M16 188v8 M66 188v8 M116 188v8 M166 188v8 M216 188v8 M266 188v8"/></g>
<text x="16" y="231" font-size="12" font-weight="700">Source: IOC media advisory, 29 Oct. 2026</text>
<text x="16" y="246" font-size="11.5">Sports, not athletes or medals.</text></g></svg><figcaption>Graphique original d'après le programme annoncé dans le dossier du CIO, p. 1. Les barres comparent des nombres de sports, pas une fréquentation réelle.</figcaption></figure>
<div class="tbl"><table><thead><tr><th>Activity</th><th>Purpose</th><th>Language</th></tr></thead><tbody><tr><th scope="row">Competition</th><td>Take part in a sporting contest.</td><td>compete, athlete, medal</td></tr><tr><th scope="row">Discovery activity</th><td>Try a sport and acquire new skills.</td><td>participate, learn, practise</td></tr><tr><th scope="row">Cultural activity</th><td>Meet others and share artistic interests.</td><td>performance, workshop, exhibition</td></tr></tbody></table></div>
<p lang="en"><b class="hl">Interpreting the graph:</b> the number of competition sports was 25 in the announced programme, compared with 10 engagement sports. There were 15 more sports in the first category. You cannot conclude that the first category involved 2.5 times as many participants: the unit of measurement is sports, not people.</p>
<p>Références : dossier du CIO mis à jour le 29 octobre 2026, p. 1, et communiqué d'ouverture daté du 31 octobre ; texte reformulé et graphique autonomes.</p></div>'''))
    page["sections"].append(("Planning accessible leisure activities", '''<div class="practice-extension">
<p lang="en"><strong class="hl">Language workshop:</strong> say <i>I prefer reading to watching TV</i> for a general preference, <i>I'd rather visit the exhibition than play a match</i> for a choice, and <i>Why don't we organise a workshop?</i> to suggest an activity. <i>I'd rather</i> is followed by the bare infinitive; <i>prefer X to Y</i> uses parallel structures. Use <i>could</i> for a proposal, <i>should</i> for advice, and <i>don't have to</i> to indicate that something is optional.</p>
<p lang="en"><b>Useful vocabulary:</b> <strong class="hl">leisure</strong> (loisirs), <strong class="hl">take part in</strong> (participer à), <strong class="hl">teamwork</strong> (travail d'équipe), <strong class="hl">fair play</strong> (respect du jeu), <strong class="hl">workshop</strong> (atelier), <strong class="hl">audience</strong> (public), <strong class="hl">venue</strong> (lieu), <strong class="hl">accessible</strong> (accessible).</p>
<div class="practice-card" lang="en"><b class="hl">Worked example: a fictional school programme.</b><div class="tbl"><table><thead><tr><th>Time</th><th>Activity</th><th>Arrangement</th></tr></thead><tbody><tr><th scope="row">09:00–09:45</th><td>Reading workshop</td><td>Printed texts and oral reading</td></tr><tr><th scope="row">10:00–10:45</th><td>Team games</td><td>Several roles, including non-playing roles</td></tr><tr><th scope="row">11:00–11:45</th><td>Drama and art</td><td>Perform, draw or listen</td></tr></tbody></table></div>
<p>Amina prefers drama to sport. Mamadou would rather play a team game. Amina suggests taking part in different activities, then meeting at the drama workshop. Neither pupil has to perform in front of an audience. They can choose a role that suits them. Organisers ask participants what practical arrangements would help them join, instead of assuming everyone has the same needs.</p></div>
<p><b class="hl">Method:</b> identify two interests; propose an activity; explain a preference; agree on a feasible timetable; check that different ways of taking part are available.</p>
<p><b class="hl">Pièges :</b> <i>play football</i>, mais <i>go swimming</i> ou <i>do athletics</i> ; ne pas écrire <i>would rather to go</i> ; distinguer <i>spectator</i> (spectateur) et <i>participant</i> ; ne pas confondre nombre de sports et nombre de personnes.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading a factual document (6 marks).</b> Use the Dakar 2026 dossier and graph. (a) Give the three host locations and the announced dates (2). (b) Calculate the difference between the two numbers of sports and express it in a sentence (2). (c) Does the graph give the number of young people who attended? Explain (2).</span>',
       '<p lang="en"><b>(a)</b> Dakar, Diamniadio and Saly; 31 October–13 November 2026. <b>(b)</b> 25 − 10 = <strong>15</strong>: the competition category contained 15 more sports than the discovery category. <b>(c)</b> No. The figures describe categories of sports in the announced programme, not attendance.</p>'),
      ('<span lang="en"><b>Part II — Vocabulary and communication (6 marks).</b> (a) Rewrite using <i>would rather</i>: I prefer going to the theatre to staying at home (2). (b) Rewrite as an optional activity: It is not necessary to perform on stage (2). (c) Suggest that two classmates visit an art exhibition together, and add a polite refusal giving a reason (2).</span>',
       '<p lang="en"><b>(a)</b> I would rather go to the theatre than stay at home. <b>(b)</b> You don’t have to perform on stage. <b>(c)</b> Example: Why don’t we visit the art exhibition together? — Thank you, but I’d rather go tomorrow because I’m busy this afternoon.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> In 90–120 words, propose a fictional school leisure day inspired by the Dakar 2026 dossier. Include one accurate fact, one sporting and one artistic or intellectual activity, two ways to help pupils participate and a reasonable timetable. Express a preference and a suggestion.</span>',
       '<p lang="en"><b>One possible answer:</b> The official programme for Dakar 2026 included 25 competition sports and ten engagement sports. Our school could use this idea to organise a leisure day that is not only about winning. At nine o’clock, students could choose a reading workshop or a friendly team game. At eleven, we could hold an exhibition of drawings. I would rather help with the exhibition than play football, but both choices deserve respect. We should offer different roles and provide clear written and oral instructions so more pupils can participate. Let’s finish with a discussion about what each group enjoyed and what we could improve next time.</p><p><b>Barème indicatif :</b> fait exact (2), activités et organisation (2), participation inclusive (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=4">Programme national CNA, mars 2017, Première p. 20 (Free Time and Entertainment, séries L)</a> ; <a href="https://stillmed.olympics.com/media/Documents/News/2026/04/Dakar-2026-Media-Advisory-Full-ENG.pdf#page=1">CIO, Media advisory Dakar 2026, mise à jour 29 octobre 2026, p. 1</a>. Graphique, texte et activités originaux, autonomes. Programme de classe fictif.'
    return page


def _events_dossier(page):
    page["sections"].append(("Senegal in 1960: from agreement to UN membership", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> situer des événements dans l'ordre chronologique, distinguer signature d'un accord, indépendance et adhésion à une organisation internationale, comparer des documents historiques et présenter une synthèse en anglais.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 402" role="img" aria-label="Senegal in 1960: 4 April transfer agreement; 20 June Mali Federation independent; 20 August Senegal withdraws and proclaims independence; 25 August constitution; 28 September UN admission" style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="400" rx="13" fill="#f3f8fc" stroke="#86a8bd"/>
<g font-family="Arial,sans-serif" fill="#163655"><text x="15" y="27" font-size="18" font-weight="700">Senegal in 1960</text><text x="15" y="45" font-size="11.5">Five milestones · in chronological order</text>
<path d="M32 66 V355" stroke="#64748b" stroke-width="3" stroke-linecap="round"/>
<g><circle cx="32" cy="82" r="8" fill="#145d8a"/><rect x="51" y="57" width="253" height="62" rx="8" fill="#dbeafe" stroke="#2563eb"/><text x="62" y="78" font-size="16" font-weight="700">4 April</text><text x="62" y="96" font-size="12">Transfer agreement signed</text><text x="62" y="111" font-size="10.5">Date celebrated as Independence Day</text></g>
<g><circle cx="32" cy="149" r="8" fill="#166534"/><rect x="51" y="125" width="253" height="62" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="62" y="146" font-size="16" font-weight="700">20 June</text><text x="62" y="164" font-size="12">Mali Federation gains full</text><text x="62" y="178" font-size="12">independence</text></g>
<g><circle cx="32" cy="216" r="8" fill="#92400e"/><rect x="51" y="193" width="253" height="62" rx="8" fill="#fef3c7" stroke="#a16207"/><text x="62" y="214" font-size="16" font-weight="700">20 August</text><text x="62" y="232" font-size="12">Senegal leaves the Federation</text><text x="62" y="246" font-size="12">and proclaims independence</text></g>
<g><circle cx="32" cy="283" r="8" fill="#145d8a"/><rect x="51" y="261" width="253" height="52" rx="8" fill="#dbeafe" stroke="#2563eb"/><text x="62" y="281" font-size="16" font-weight="700">25 August</text><text x="62" y="299" font-size="12">New constitution adopted</text></g>
<g><circle cx="32" cy="345" r="8" fill="#166534"/><rect x="51" y="319" width="253" height="52" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="62" y="339" font-size="16" font-weight="700">28 September</text><text x="62" y="357" font-size="12">Senegal admitted to the UN</text></g>
<text x="15" y="390" font-size="10.5">Sources: 1960 agreement; UN records.</text></g></svg><figcaption>Frise originale : les cinq jalons sont ordonnés, mais les intervalles ne sont pas proportionnels au temps écoulé.</figcaption></figure>
<p lang="en"><b class="hl">Reading dossier.</b> In 1959, Senegal and the Sudanese Republic (the former French Sudan, now Mali) formed the Federation of Mali. On 4 April 1960, a transfer agreement was signed with France. Senegal celebrates that date as its Independence Day. The Federation attained full independence on 20 June 1960. Its government then applied for UN membership, and the Security Council recommended its admission on 28 June. However, the Federation divided before admission. On 20 August, the Senegalese Assembly declared Senegal's withdrawal from the Federation and proclaimed the Republic's independence. A new constitution followed on 25 August. The UN considered separate applications and admitted Senegal and Mali on 28 September. The dates therefore refer to different stages of a political and diplomatic process, not to five identical events.</p>
<div class="tbl"><table><thead><tr><th>Evidence</th><th>What it establishes</th><th>What it cannot establish alone</th></tr></thead><tbody>
<tr><th scope="row">Agreement, 4 April</th><td>A transfer of powers was agreed.</td><td>How people experienced the changes.</td></tr>
<tr><th scope="row">UN memorandum, 1962, paras 26–31</th><td>The Federation's independence, separate applications, and admissions.</td><td>The whole history of the independence movement.</td></tr>
<tr><th scope="row">Senegalese diplomatic letter, 20 September 1960</th><td>The constitution was adopted on 25 August; the government requested UN admission.</td><td>Whether every citizen held the same political views.</td></tr>
</tbody></table></div>
<p>Document pédagogique original d'après l'accord du 4 avril conservé par l'ambassade du Sénégal en France, le mémorandum juridique de l'ONU (Annuaire 1962, vol. II, p. 105) et la lettre sénégalaise (Recueil des traités, vol. 376, p. 81). Les références sont facultatives : la frise et le dossier suffisent pour les exercices.</p></div>'''))
    page["sections"].append(("Writing history: time, cause and evidence", '''<div class="practice-extension">
<p lang="en"><b class="hl">Vocabulary:</b> <b>to sign an agreement</b> — signer un accord; <b>to transfer powers</b> — transférer des compétences; <b>to gain independence</b> — accéder à l'indépendance; <b>to withdraw from</b> — se retirer de; <b>to proclaim</b> — proclamer; <b>to apply for membership</b> — demander l'adhésion; <b>to be admitted</b> — être admis; <b>evidence</b> — preuve(s), nom indénombrable en anglais.</p>
<div class="practice-card" lang="en"><b class="hl">Worked example: explain the sequence.</b><p>By the time the Federation applied for UN membership, it had gained independence. <i>Had gained</i> marks the earlier past event, while <i>applied</i> marks the later one. However, it divided before admission. <i>However</i> introduces a contrast, not a cause. On 28 September, Senegal and Mali were admitted separately. The passive highlights the two States rather than the institution acting.</p></div>
<p lang="en"><b class="hl">Source-aware reporting:</b> use <i>According to the UN memorandum…</i> to identify the evidence. Use <i>This suggests…</i> for an interpretation, and <i>The document does not establish…</i> to acknowledge a limit. Write <i>in 1960</i>, <i>on 20 August</i>, <i>by 28 September</i> for a deadline or latest point, and <i>after the agreement was signed</i> for a sequence.</p>
<p><b class="hl">Pièges :</b> le past perfect ne désigne pas toute date ancienne, mais un fait antérieur à un autre fait passé ; <i>apply for</i> ≠ <i>be admitted to</i> ; ne pas confondre le Soudan français avec l'actuel État du Soudan ; distinguer la fête nationale (4 avril), l'indépendance de la Fédération (20 juin), la proclamation séparée (20 août) et l'adhésion à l'ONU (28 septembre).</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading the timeline (6 marks).</b> (a) What did the 4 April agreement concern, and which state grouping became independent on 20 June? (2). (b) What two events occurred on 20 August and 28 September respectively? (2). (c) Why is the Security Council recommendation of 28 June not the same as membership of the Federation? (2).</span>',
       '<p lang="en"><b>(a)</b> A transfer of powers; the Federation of Mali, consisting of Senegal and the Sudanese Republic. <b>(b)</b> Senegal withdrew from the Federation and proclaimed independence on 20 August; Senegal entered the UN on 28 September (Mali was also admitted). <b>(c)</b> A recommendation concerned possible admission; the Federation divided before admission, and separate applications followed.</p>'),
      ('<span lang="en"><b>Part II — Language and source analysis (6 marks).</b> (a) Complete: By the time the Federation applied for membership, it … (gain) independence. (2). (b) Rewrite in the passive: The General Assembly admitted Senegal and Mali on 28 September. (2). (c) Explain in one sentence why the diplomatic letter cannot establish what every Senegalese citizen thought. Begin with <i>Although</i>. (2).</span>',
       '<p lang="en"><b>(a)</b> <strong>had gained</strong>. <b>(b)</b> Senegal and Mali were admitted by the General Assembly on 28 September. <b>(c)</b> Although the letter documents institutional decisions, it does not record every citizen’s opinion.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write 90–120 words for a school history exhibition. Explain why 4 April and 20 August are distinct dates in Senegalese history, include at least two other accurate milestones, report one source and state one limit. Use a past perfect form and a contrast connector.</span>',
       '<p lang="en"><b>One possible answer:</b> Senegal’s independence was a process rather than a single institutional event. On 4 April 1960, a transfer agreement was signed with France; this is the date Senegal celebrates. By the time Senegal withdrew from the Federation of Mali on 20 August, the Federation had gained full independence on 20 June. However, its application for UN membership had not resulted in admission. According to a Senegalese diplomatic letter, a new constitution was adopted on 25 August. The UN admitted Senegal on 28 September. These documents explain the political sequence, but they cannot describe every family’s experience of independence.</p><p><b>Barème indicatif :</b> distinction des dates (2), deux autres jalons exacts (2), source et limite (2), langue et cohésion (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Références facultatives : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=5">Programme national CNA, mars 2017, Première p. 21 (Events and Changes, séries L)</a> ; <a href="https://ambasenparis.gouv.sn/wp-content/uploads/2025/12/1960-Accord-particulier-portant-transfert-des-competences-de-la-Communaute.pdf#page=2">accords du 4 avril, archives de l’ambassade du Sénégal en France</a> ; <a href="https://legal.un.org/ilc/publications/yearbooks/english/ilc_1962_v2.pdf#page=111">ONU, Annuaire CDI 1962, vol. II, p. 105, par. 26–31</a> ; <a href="https://treaties.un.org/doc/source/docs/senegal.pdf#page=3">Recueil des Traités, vol. 376, p. 81, lettre du 20 septembre</a> ; <a href="https://justice.sec.gouv.sn/4-avril/">fête nationale, Ministère de la Justice</a>. Frise et matériel pédagogique originaux.'
    return page


def _noun_phrases_dossier(page):
    page["sections"].append(("Build a noun phrase: from the head noun to the determiner", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> identifier le nom principal d’un groupe nominal, choisir l’article ou le quantifieur selon le sens, réaliser l’accord et produire une description de matériel scolaire précise. On peut mémoriser les expressions avec leurs exemples plutôt que traduire chaque mot du français.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 318" role="img" aria-label="Choosing a determiner: singular countable noun a book; general plural books; general uncountable information; specific referent the book or the information" style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="316" rx="14" fill="#f3f8fc" stroke="#86a8bd"/>
<g font-family="Arial,sans-serif" fill="#163655"><text x="15" y="27" font-size="18" font-weight="700">Choose a determiner</text><text x="15" y="45" font-size="11.5">First identify the noun and intended meaning.</text>
<rect x="15" y="58" width="290" height="53" rx="8" fill="#dbeafe" stroke="#2563eb"/><text x="26" y="78" font-size="15" font-weight="700">Singular, countable</text><text x="26" y="98" font-size="13">a book · an exercise · each pupil</text>
<rect x="15" y="120" width="290" height="53" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="26" y="140" font-size="15" font-weight="700">Plural, general</text><text x="26" y="160" font-size="13">Books help us learn. · some books</text>
<rect x="15" y="182" width="290" height="53" rx="8" fill="#fef3c7" stroke="#a16207"/><text x="26" y="202" font-size="15" font-weight="700">Uncountable, general</text><text x="26" y="222" font-size="13">Information is useful. · some advice</text>
<rect x="15" y="244" width="290" height="56" rx="8" fill="#e0e7ff" stroke="#6366f1"/><text x="26" y="264" font-size="15" font-weight="700">Specific referent</text><text x="26" y="284" font-size="13">the book · the books · the information</text></g></svg><figcaption>Schéma original : première décision selon la nature du nom, puis selon le contexte. Ce ne sont pas quatre catégories exclusives : un nom dénombrable ou indénombrable peut aussi désigner une réalité précise.</figcaption></figure>
<p lang="en"><b class="hl">The noun phrase:</b> <i>those three useful English books on the shelf</i>. <b>Books</b> is the head noun; <i>those</i> is a demonstrative determiner; <i>three</i> gives the number; <i>useful English</i> modifies the head; <i>on the shelf</i> specifies its location. The head determines the agreement: <i>Those three books <b>are</b> on the shelf.</i> Compare <i>The box of books <b>is</b> on the shelf.</i> The head is now singular <i>box</i>, not plural <i>books</i>.</p>
<div class="tbl"><table><thead><tr><th>Quantity</th><th>Countable plural</th><th>Uncountable</th></tr></thead><tbody>
<tr><th scope="row">A large amount</th><td>many pencils</td><td>much equipment</td></tr>
<tr><th scope="row">A small but positive amount</th><td>a few pencils</td><td>a little time</td></tr>
<tr><th scope="row">Almost none / not enough</th><td>few pencils</td><td>little time</td></tr>
<tr><th scope="row">Question / negative</th><td>any pencils</td><td>any information</td></tr>
<tr><th scope="row">Both types</th><td>some pencils, a lot of books</td><td>some water, a lot of advice</td></tr></tbody></table></div>
<p><b class="hl">Points de vigilance :</b> on compte <i>two pieces of information</i> ou <i>two pieces of advice</i>, non <i>two informations</i> ; <i>furniture</i> et <i>equipment</i> sont normalement indénombrables. Certains noms changent de sens : <i>paper</i> (matière) / <i>a paper</i> (article ou document), <i>chicken</i> (viande) / <i>a chicken</i> (animal). On emploie souvent <i>some</i> dans une offre ou une demande polie : <i>Would you like some water?</i></p>
<p lang="en"><b class="hl">Worked example:</b> The school received <i>a few dictionaries</i> (some, enough to begin), but it has <i>little space</i> (almost none). The dictionaries are now known, so <i>the dictionaries</i> can identify them. The indefinite article depends on the first <b>sound</b>: <i>a useful dictionary</i>, <i>an honest answer</i>. General statements often use no article: <i>Libraries support learning.</i></p></div>'''))
    page["sections"].append(("Describe accurately: pronouns, relative clauses and degree", '''<div class="practice-extension">
<div class="tbl"><table><thead><tr><th>Function</th><th>Example</th><th>Meaning</th></tr></thead><tbody>
<tr><th scope="row">Subject / object</th><td>She asked him.</td><td>Who acts? Who receives the action?</td></tr>
<tr><th scope="row">Possessive determiner</th><td>my notebook, their notebooks</td><td>It precedes a noun.</td></tr>
<tr><th scope="row">Possessive pronoun</th><td>mine, yours, theirs</td><td>It replaces the whole noun phrase: The notebook is mine.</td></tr>
<tr><th scope="row">Reflexive / emphasis</th><td>She introduced herself. She made it herself.</td><td>The subject is also the object; or the subject does it personally.</td></tr>
<tr><th scope="row">Singular and plural possessors</th><td>the pupil’s desk; the pupils’ desks; the children’s books</td><td>Singular: ’s; regular plural ending in s: apostrophe after s; irregular plural: ’s.</td></tr></tbody></table></div>
<p lang="en"><b class="hl">Identifying relatives</b> give information needed to identify the referent: <i>The pupils who registered yesterday can borrow books.</i> Only that group can borrow. An object pronoun can be omitted: <i>The book (that) I borrowed is new.</i> A subject relative pronoun cannot: <i>The pupil who borrowed the book is here.</i></p>
<p lang="en"><b class="hl">Non-defining relatives</b> add extra information between commas: <i>Awa, who registered yesterday, can borrow books.</i> We do not use <i>that</i> or omit the relative pronoun here. <i>Whose</i> expresses possession: <i>The pupil whose notebook was lost reported it.</i></p>
<div class="practice-card" lang="en"><b class="hl">Worked example: degree and comparison.</b><p>The old room is small. The new room is <i>larger than</i> the old room. It is also <i>more comfortable</i> and <i>much quieter</i>. A third room is <i>the most spacious</i> of the three. Use <i>as … as</i> for equality. Irregular forms: <i>good — better — best</i>; <i>bad — worse — worst</i>. Compare <i>very quiet</i> (strong degree) with <i>too noisy to study</i> (excess that prevents an action). Adjective: <i>a careful pupil</i>; adverb: <i>the pupil works carefully</i>. Frequency: <i>Awa often studies here</i>, but <i>Awa is often here</i>.</p></div>
<p><b class="hl">Méthode de relecture :</b> souligner le nom principal et son verbe ; vérifier singulier/pluriel, puis article et quantifieur ; rechercher un antécédent clair pour chaque pronom ; vérifier ponctuation des relatives et forme des comparatifs. Éviter <i>more better</i>, <i>the most easiest</i>, <i>she sings good</i> et <i>it's cover</i> : écrire <i>better</i>, <i>the easiest</i>, <i>she sings well</i>, <i>its cover</i> (possessif) ; <i>it's</i> = <i>it is</i> ou <i>it has</i>.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Determiners and agreement (6 marks).</b> (a) Complete with <i>a</i>, <i>an</i> or <i>the</i>: We found … useful map near … old cupboard. … map shows our region (3). (b) Correct the sentence: The box of new books are on the table (1). (c) Choose <i>few</i> or <i>a few</i>: We have … pencils, so we can begin; but … rulers, so most pupils cannot measure the lines (2).</span>',
       '<p lang="en"><b>(a)</b> <strong>a</strong> useful map, <strong>an</strong> old cupboard, <strong>The</strong> map. The map is now known. <b>(b)</b> The box of new books <strong>is</strong> on the table: the head noun is box. <b>(c)</b> <strong>a few</strong> pencils (positive quantity); <strong>few</strong> rulers (insufficient number).</p>'),
      ('<span lang="en"><b>Part II — Relative clauses and reference (6 marks).</b> (a) Combine as an identifying relative: The pupil lost a ruler. The ruler belongs to the school (2). (b) Add non-defining information: Aminata is our librarian. She speaks three languages (2). (c) Rewrite without repeating the noun: These are my notebooks; those are your notebooks. Then complete with an adverb: The assistant explains the instructions (clear) (2).</span>',
       '<p lang="en"><b>(a)</b> The ruler <strong>that/which the pupil lost</strong> belongs to the school; the object relative may be omitted. <b>(b)</b> Aminata, <strong>who speaks three languages</strong>, is our librarian. The commas mark extra information. <b>(c)</b> These are my notebooks; those are <strong>yours</strong>. The assistant explains the instructions <strong>clearly</strong>.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write 90–120 words describing a fictional school reading room and proposing two improvements. Use at least one uncountable noun with a quantifier, a specific <i>the</i>, an identifying relative, one non-defining relative with commas, a comparative and an adverb of frequency or manner. Underline or identify four of these forms.</span>',
       '<p lang="en"><b>One possible answer:</b> Our school has a reading room that opens every afternoon. There are <strong>a few</strong> dictionaries on <strong>the</strong> central shelf, but we need <strong>more equipment</strong> for group projects. The pupils who work quietly can use the small tables. Awa, <strong>who organises</strong> the reading club, often helps younger pupils choose books. The new shelf is <strong>larger than</strong> the old one, so it can hold more dictionaries. I suggest adding a cupboard for shared materials and putting clear labels on the shelves. We could also write simple instructions for borrowing books. The room would become more welcoming and easier to use.</p><p><b>Barème indicatif :</b> contenu et deux améliorations (2), articles/quantifieurs et accord (2), relatives et ponctuation (2), comparatif/adverbe et cohérence (2). Les formes surlignées sont des exemples, pas les seules réponses possibles.</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Référence facultative : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=4">Programme national CNA, mars 2017, Première p. 20 (Nouns, Adjectives, Adverbs, séries L et S)</a>. Schéma, situations et exercices originaux, autonomes.'
    return page



def _verb_forms_dossier(page):
    page["sections"].append(("Time and aspect: a timeline for choosing the verb", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> situer un événement par rapport au moment de parole, choisir entre temps simple, progressif et perfect, puis justifier le choix. Un même événement peut être décrit différemment selon le point de vue du locuteur ; un marqueur temporel ne suffit pas toujours à déterminer le temps.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 316" role="img" aria-label="Three timelines: finished past at yesterday; ongoing activity from Monday to now; past perfect before another past event" style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="314" rx="14" fill="#f3f8fc" stroke="#86a8bd"/>
<g font-family="Arial,sans-serif" fill="#163655"><text x="15" y="25" font-size="17" font-weight="700">Time and aspect</text><text x="15" y="42" font-size="11.5">Examples from a fictional school project.</text>
<rect x="12" y="53" width="296" height="78" rx="8" fill="#dbeafe" stroke="#2563eb"/><text x="22" y="71" font-size="14" font-weight="700">Finished past</text><path d="M32 98H282" stroke="#163655" stroke-width="2"/><circle cx="95" cy="98" r="5" fill="#2563eb"/><path d="M262 88V107" stroke="#163655" stroke-width="2"/><text x="76" y="89" font-size="12">yesterday</text><text x="251" y="86" font-size="11">now</text><text x="22" y="120" font-size="12.5">We finished the poster yesterday.</text>
<rect x="12" y="139" width="296" height="78" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="22" y="157" font-size="14" font-weight="700">Ongoing until now</text><path d="M32 184H282" stroke="#163655" stroke-width="2"/><path d="M70 184H260" stroke="#15803d" stroke-width="7" stroke-linecap="round"/><path d="M262 173V194" stroke="#163655" stroke-width="2"/><text x="55" y="175" font-size="11.5">Monday</text><text x="251" y="171" font-size="11">now</text><text x="22" y="206" font-size="12">We have been working since Monday.</text>
<rect x="12" y="225" width="296" height="78" rx="8" fill="#fef3c7" stroke="#a16207"/><text x="22" y="243" font-size="14" font-weight="700">Earlier than another past event</text><path d="M32 270H282" stroke="#163655" stroke-width="2"/><circle cx="76" cy="270" r="5" fill="#a16207"/><circle cx="178" cy="270" r="5" fill="#2563eb"/><path d="M262 260V279" stroke="#163655" stroke-width="2"/><text x="53" y="261" font-size="11">prepared</text><text x="160" y="261" font-size="11">arrived</text><text x="251" y="258" font-size="11">now</text><text x="22" y="292" font-size="12">We had prepared before she arrived.</text></g></svg><figcaption>Frises originales : points = événements ponctuels ; segment vert = activité qui se prolonge jusqu’au présent. Elles illustrent trois usages, non tous les temps anglais.</figcaption></figure>
<div class="tbl"><table><thead><tr><th>Form</th><th>Use</th><th>Example</th></tr></thead><tbody>
<tr><th scope="row">Present simple</th><td>Habit, general fact or state</td><td>We meet on Fridays. I know the answer.</td></tr>
<tr><th scope="row">Present continuous</th><td>Action in progress or temporary situation</td><td>We are preparing an exhibition this week.</td></tr>
<tr><th scope="row">Past simple / continuous</th><td>Finished event / background activity</td><td>While we were arranging the tables, the visitor arrived.</td></tr>
<tr><th scope="row">Present perfect simple</th><td>Past connected to now; experience or result</td><td>We have finished three posters so far.</td></tr>
<tr><th scope="row">Present perfect continuous</th><td>Duration or ongoing/recent activity</td><td>We have been designing posters for two hours.</td></tr>
<tr><th scope="row">Past perfect</th><td>Looking back from a past reference point</td><td>We had printed the posters before the meeting started.</td></tr>
<tr><th scope="row">Future forms</th><td>Plan, decision, arrangement or timetable</td><td>We are going to revise tonight. I will help. We are meeting at four. The bus leaves at five.</td></tr>
</tbody></table></div>
<p><b class="hl">Since / for :</b> <i>since Monday</i> indique le début ; <i>for two weeks</i> indique une durée. Avec un état toujours vrai, dire <i>I have known her since 2024</i>, pas normalement <i>I have been knowing her</i>. Avec le prétérit, utiliser une période terminée : <i>We worked there for two weeks last year</i>. Avec le perfect, la situation garde un lien avec le présent : <i>We have worked there for two weeks and still work there</i>.</p>
<p lang="en"><b class="hl">Worked example:</b> On Tuesday, Awa started collecting books for a school project. The collection continues today, Friday. She <i>has been collecting</i> books since Tuesday; she <i>has collected</i> forty books so far (result); she <i>collected</i> twelve books yesterday (finished day). The verb choice changes what the speaker emphasises.</p>
<p><b class="hl">Éviter :</b> <i>I have finished yesterday</i> → <i>I finished yesterday</i>; <i>she work every day</i> → <i>she works every day</i>; <i>since three days</i> → <i>for three days</i>.</p></div>'''))
    page["sections"].append(("Active and passive, modals and conditional choices", '''<div class="practice-extension">
<p><b class="hl">Voix passive :</b> mettre l’objet de l’active en position de sujet ; conjuguer <i>be</i> au temps ou à l’aspect d’origine, puis ajouter le participe passé. L’agent introduit par <i>by</i> est facultatif s’il n’est pas utile. Exemple : <i>The pupils are cleaning the room → The room is being cleaned (by the pupils).</i> Le sens temporel ne change pas.</p>
<div class="tbl"><table><thead><tr><th>Active</th><th>Passive</th></tr></thead><tbody>
<tr><th scope="row">They record the results.</th><td>The results are recorded.</td></tr>
<tr><th scope="row">They recorded the results.</th><td>The results were recorded.</td></tr>
<tr><th scope="row">They are recording the results.</th><td>The results are being recorded.</td></tr>
<tr><th scope="row">They have recorded the results.</th><td>The results have been recorded.</td></tr>
<tr><th scope="row">They will record the results.</th><td>The results will be recorded.</td></tr>
<tr><th scope="row">They must record the results.</th><td>The results must be recorded.</td></tr></tbody></table></div>
<p><b class="hl">Modal + base verb:</b> <i>can</i> ability; <i>could</i> possibility or polite request; <i>may / might</i> possibility; <i>must</i> strong obligation or deduction; <i>should</i> advice. <i>You must not enter</i> = interdiction ; <i>You do not have to enter</i> = absence d’obligation. Past possibility: <i>She might have missed the bus.</i> Past deduction: <i>She must have missed the bus</i> (speaker's strong inference, not proof). Past regret: <i>I should have checked the date.</i></p>
<div class="tbl"><table><thead><tr><th>Condition</th><th>Consequence</th><th>Meaning</th></tr></thead><tbody>
<tr><th scope="row">If we finish early,</th><td>we will revise together.</td><td>Possible future (type 1)</td></tr>
<tr><th scope="row">If we had more time,</th><td>we would revise together.</td><td>Hypothetical present or future (type 2)</td></tr>
<tr><th scope="row">If we had planned better,</th><td>we would have finished earlier.</td><td>Unreal past (type 3)</td></tr></tbody></table></div>
<p><b class="hl">Méthode :</b> demande-toi d’abord si la condition est encore réalisable, imaginaire au présent ou irréalisée dans le passé. Dans les modèles étudiés ici, ne mets pas automatiquement <i>will</i> ou <i>would</i> après <i>if</i>. Dans une hypothèse au présent, <i>If I were you, I would revise</i> est usuel. <i>Unless</i> signifie <i>if … not</i> dans de nombreux contextes : <i>Unless you revise, you may struggle</i> = <i>If you do not revise, you may struggle</i>. Éviter la double négation accidentelle.</p>
<p><b class="hl">Phrasal verbs :</b> <i>put off</i> a meeting = postpone it ; <i>hand in</i> a report = submit it ; <i>look after</i> equipment = take care of it. Avec les verbes séparables, le pronom se place entre verbe et particule : <i>hand it in</i>, non <i>hand in it</i>. <i>Look after it</i> est inséparable.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Time and aspect (6 marks).</b> A fictional reading club started its collection on Monday and is still collecting on Friday. (a) Complete to emphasise duration: The club … (collect) books since Monday (2). (b) Complete with the finished past: It … (receive) twelve books yesterday (1). (c) Complete to emphasise completed results up to now: So far, it … (receive) forty books (1). (d) Complete with the past perfect: Before the visitors arrived yesterday, the pupils … (arrange) the tables (2).</span>',
       '<p lang="en"><b>(a)</b> <strong>has been collecting</strong> (duration of an ongoing activity). <b>(b)</b> <strong>received</strong> (finished day). <b>(c)</b> <strong>has received</strong> (result so far). <b>(d)</b> <strong>had arranged</strong> (action completed before another past event).</p>'),
      ('<span lang="en"><b>Part II — Transformations (6 marks).</b> (a) Change to the passive without changing aspect: The pupils are arranging the chairs (2). (b) Express an absence of obligation: It is not necessary to bring a dictionary (1). (c) Express past regret: I did not hand in the report on time (1). (d) Rewrite as an unreal past conditional: We did not check the timetable, so we missed the bus (2).</span>',
       '<p lang="en"><b>(a)</b> The chairs <strong>are being arranged</strong> (by the pupils). <b>(b)</b> You <strong>do not have to</strong> bring a dictionary; <i>need not</i> is also accepted. <b>(c)</b> I <strong>should have handed in</strong> the report on time. <b>(d)</b> <strong>If we had checked the timetable, we would not have missed the bus.</strong> The conditional describes the alternative outcome of the fictional exercise, not a proof of causation.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write 90–120 words to a fictional classmate about a school exhibition. Explain one completed task, one ongoing task and a future plan. Give advice and describe what you would do if you had more time. Use a past simple, a present perfect continuous, a passive, a modal and a type 2 conditional. Identify these forms.</span>',
       '<p lang="en"><b>One possible answer:</b> Yesterday, our club <strong>printed</strong> the posters for its school exhibition. We <strong>have been preparing</strong> the reading area since Monday, and several tables <strong>have been arranged</strong> near the windows. The exhibition will open on Friday afternoon. We <strong>should</strong> check the labels before the visitors arrive, because clear information helps everyone enjoy the displays. If I <strong>had</strong> more time, I <strong>would prepare</strong> a short quiz about the books. We are going to invite the other classes and ask for their suggestions. After the exhibition, we will discuss what worked well and what we could improve next time.</p><p><b>Barème indicatif :</b> contenu et chronologie (2), temps/aspect (2), passive et modal (2), conditionnel et cohérence (2). Autres réponses cohérentes acceptées.</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Référence facultative : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=4">Programme national CNA, mars 2017, Première p. 20 (Verbs, séries L et S)</a>. Frises, exemples et exercices originaux, autonomes.'
    return page



def _sentence_communication_dossier(page):
    page["sections"].append(("Ask, clarify and report information accurately", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> construire une question directe, une question indirecte polie et une question rapportée ; maîtriser la place du sujet et de l’auxiliaire ; ajuster les pronoms, temps et repères temporels au contexte. À l’oral comme à l’écrit, une question doit permettre d’obtenir l’information qui manque.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 318" role="img" aria-label="Direct question Where does the club meet? Indirect question Could you tell me where the club meets? Reported question She asked where the club met." style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="316" rx="14" fill="#f3f8fc" stroke="#86a8bd"/>
<g font-family="Arial,sans-serif" fill="#163655"><text x="15" y="26" font-size="17" font-weight="700">Questions: change the order</text><text x="15" y="43" font-size="11.5">Same information, different purpose.</text>
<rect x="12" y="55" width="296" height="76" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="24" y="74" font-size="14" font-weight="700">Direct question</text><text x="24" y="94" font-size="13">Where <tspan fill="#1d4ed8" font-weight="700">does</tspan> the club <tspan font-weight="700">meet</tspan>?</text><text x="24" y="116" font-size="12">WH + auxiliary + subject + base verb</text>
<rect x="12" y="139" width="296" height="76" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="24" y="158" font-size="14" font-weight="700">Polite indirect question</text><text x="24" y="179" font-size="12.5">Could you tell me where</text><text x="24" y="195" font-size="13"><tspan fill="#166534" font-weight="700">the club meets</tspan>?</text><text x="24" y="209" font-size="11">Normal subject–verb order after where.</text>
<rect x="12" y="223" width="296" height="77" rx="9" fill="#fef3c7" stroke="#a16207"/><text x="24" y="243" font-size="14" font-weight="700">Reported question</text><text x="24" y="264" font-size="13">She <tspan font-weight="700">asked</tspan> where the club <tspan fill="#92400e" font-weight="700">met</tspan>.</text><text x="24" y="286" font-size="12">Statement order; time may shift.</text></g></svg><figcaption>Schéma original : l’inversion appartient à la question directe. Dans la proposition enchâssée d’une question polie ou rapportée, le sujet reste avant le verbe. Ici, le verbe de discours est au passé.</figcaption></figure>
<div class="tbl"><table><thead><tr><th>Purpose</th><th>Structure and example</th></tr></thead><tbody>
<tr><th scope="row">Yes/no question</th><td>Auxiliary + subject: <i>Did you read the notice?</i></td></tr>
<tr><th scope="row">Object question</th><td><i>What did Awa read?</i> (Awa is still the subject.)</td></tr>
<tr><th scope="row">Subject question</th><td><i>Who read the notice?</i> (Who replaces the subject, so no extra <i>did</i> in a neutral question.)</td></tr>
<tr><th scope="row">Question with be</th><td><i>Where is the library?</i> (Do not add <i>do</i>.)</td></tr>
<tr><th scope="row">Polite embedded question</th><td><i>Could you tell me where the library is?</i> No inversion inside.</td></tr>
<tr><th scope="row">Polite yes/no question</th><td><i>Could you tell me whether the library is open?</i> (<i>if</i> is also common.)</td></tr>
<tr><th scope="row">Confirmation</th><td><i>It opens at nine, doesn’t it?</i> The tag uses the auxiliary and a matching pronoun.</td></tr>
</tbody></table></div>
<p><b class="hl">Question tags :</b> <i>She can swim, can’t she?</i> ; <i>They didn’t arrive, did they?</i> ; <i>I’m late, aren’t I?</i> ; <i>Let’s go, shall we?</i>. Ces deux dernières structures sont des formes usuelles à mémoriser. Une intonation montante exprime souvent une vraie demande de confirmation, et une intonation descendante une confirmation attendue ; le contexte compte.</p>
<div class="practice-card" lang="en"><b class="hl">Worked example: a fictional school club.</b><p>On Monday, Awa asked the librarian, “Will you open the room tomorrow?” The librarian answered, “Yes, we will open it at nine.” On Wednesday, Awa told a classmate: “I asked the librarian <strong>whether the room would open the next day</strong>. She said <strong>they would open it at nine</strong>.” Note the reference: <i>tomorrow</i> meant Tuesday, and <i>we</i> meant the librarian's team.</p></div>
<div class="tbl"><table><thead><tr><th>Direct speech</th><th>Reported speech (past context)</th></tr></thead><tbody>
<tr><th scope="row">Statement</th><td>“I can help,” she said. → She said (that) she could help.</td></tr>
<tr><th scope="row">Wh-question</th><td>He asked me, “Where do you study?” → He asked me where I studied.</td></tr>
<tr><th scope="row">Yes/no question</th><td>She asked me, “Have you finished?” → She asked me if I had finished.</td></tr>
<tr><th scope="row">Request</th><td>“Please wait,” he said to me. → He asked me to wait.</td></tr>
<tr><th scope="row">Negative instruction</th><td>“Do not enter,” she told us. → She told us not to enter.</td></tr>
</tbody></table></div>
<p><b class="hl">Repères :</b> <i>today → that day; yesterday → the day before; tomorrow → the next day; now → then; here → there</i> si le repère change. Le recul des temps (<i>will → would</i>, <i>present → past</i>, <i>past → past perfect</i> dans de nombreux cas) est usuel quand le récit est situé dans le passé. Il n’est pas obligatoire si le fait reste vrai ou le contexte le justifie : <i>The teacher said that water boils at 100°C at standard atmospheric pressure.</i> Distinguer <i>say something (to somebody)</i> et <i>tell somebody something</i>.</p></div>'''))
    page["sections"].append(("Connect ideas, give reasons and make suggestions", '''<div class="practice-extension">
<div class="tbl"><table><thead><tr><th>Relation</th><th>Structures</th><th>Example</th></tr></thead><tbody>
<tr><th scope="row">Cause</th><td>because + clause; because of + noun phrase</td><td>We stayed inside because it rained / because of the rain.</td></tr>
<tr><th scope="row">Result</th><td>so; therefore (adverb)</td><td>The room was full, so we moved. The room was full; therefore, we moved.</td></tr>
<tr><th scope="row">Contrast</th><td>but; however (adverb); although + clause</td><td>Although it was late, we finished. It was late; however, we finished.</td></tr>
<tr><th scope="row">Purpose</th><td>to / in order to + verb; so that + clause</td><td>We wrote a notice to inform pupils. We wrote it so that everyone could read it.</td></tr>
<tr><th scope="row">Sequence</th><td>first; then; finally</td><td>First, check the date; then, ask for confirmation.</td></tr>
</tbody></table></div>
<p><b class="hl">Ponctuation et sens :</b> <i>Although she was tired, she continued.</i> Ne pas ajouter <i>but</i> à la même jonction. <i>However</i> et <i>therefore</i> sont des adverbes de liaison : entre deux propositions autonomes, choisir un point ou un point-virgule plutôt qu’une virgule seule. <i>Despite / in spite of</i> précèdent un nom, un pronom ou une forme en <i>-ing</i> : <i>Despite the rain, we continued.</i></p>
<p><b class="hl">Prépositions et locutions :</b> <i>at seven, on Tuesday, in December, by Friday</i> (au plus tard vendredi), <i>until Friday</i> (jusqu’à vendredi). Apprendre les expressions entières : <i>interested in, worried about, responsible for, depend on, agree with a person, agree on a plan</i>. Exemple : <i>We must hand in the form by Friday; the library will remain open until Friday.</i></p>
<p><b class="hl">Suggestion ou nécessité :</b> <i>The head teacher recommends that each pupil be on time.</i> Ici <i>be</i> est le subjonctif mandatif (base verbale, même avec <i>he/she</i>). Dans certains usages, en particulier britanniques, <i>should be</i> est une alternative usuelle. <i>She suggests checking the date</i> est une autre construction ; éviter <i>suggest someone to do</i> : préférer <i>suggest that someone do / should do</i> ou <i>suggest doing</i> selon le sens.</p>
<div class="practice-card" lang="en"><b class="hl">Model exchange — planning a study session.</b><p><b>Awa:</b> Could you tell me whether the reading room will be available on Friday?<br><b>Idrissa:</b> It will open at nine, but the library closes early.<br><b>Awa:</b> Shall we meet at nine so that we can finish before noon?<br><b>Idrissa:</b> That sounds good. I suggest that each pupil bring one dictionary.<br><b>Awa:</b> We should confirm the date first; however, we can prepare a list today.</p></div>
<p><b class="hl">Méthode :</b> identifier d’abord l’intention (demander, proposer, expliquer, rapporter), puis la relation logique. Vérifier la structure de chaque proposition, la ponctuation, le temps et la personne. Relire le dialogue à voix haute ; dans un compte rendu, ne pas inventer ce qui n’a pas été dit.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Questions and confirmation (6 marks).</b> Awa sent a message to the librarian on Tuesday. (a) Ask who sent it. (1) (b) Ask what Awa sent. (2) (c) Turn “Where does the librarian work?” into a polite indirect question beginning “Could you tell me…?” (2) (d) Add a tag: The library closes at noon, …? (1)</span>',
       '<p lang="en"><b>(a)</b> <strong>Who sent the message?</strong> (Subject question, no extra did.) <b>(b)</b> <strong>What did Awa send on Tuesday?</strong> (Other time phrasing acceptable.) <b>(c)</b> <strong>Could you tell me where the librarian works?</strong> Normal subject–verb order. <b>(d)</b> The library closes at noon, <strong>doesn’t it?</strong></p>'),
      ('<span lang="en"><b>Part II — Reporting and linking (6 marks).</b> On Tuesday Mariama said to Ali, “I will bring the form tomorrow.” On Thursday Ali reports her statement. (a) Rewrite it using “Mariama said that…” (2). (b) On Tuesday Mariama asked Ali, “Have you read the notice?” Ali reports her question on Thursday. Begin “Mariama asked me…” (2). (c) Combine using <i>because of</i>: The session was postponed. It rained (1). (d) Complete with the base-form subjunctive: The teacher recommends that every pupil … (bring) a pen (1).</span>',
       '<p lang="en"><b>(a)</b> Mariama said that <strong>she would bring the form the next day</strong> (Wednesday). <b>(b)</b> Mariama asked me <strong>if/whether I had read the notice</strong>. <b>(c)</b> The session was postponed <strong>because of the rain</strong>. <b>(d)</b> The teacher recommends that every pupil <strong>bring</strong> a pen (also <i>should bring</i> in ordinary usage; the task asks for the base form).</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write 90–120 words to a fictional classmate planning a group revision session. Ask two polite questions, report one piece of information from a teacher, propose an action using the mandative subjunctive or <i>should</i>, and use a contrast connector and an expression of purpose. Identify the forms. Keep the details fictional.</span>',
       '<p lang="en"><b>One possible answer:</b> Dear Aminata, could you tell me <strong>where we can meet</strong> for our revision session? Could you also confirm <strong>whether the room is available</strong> on Saturday? Yesterday our teacher said that we <strong>could use</strong> the school library in the morning. I suggest that each pupil <strong>bring</strong> one exercise to discuss. We should prepare a short plan <strong>so that everyone can participate</strong>. Some learners may need more time; <strong>however,</strong> we can work in pairs before the whole group shares its answers. We could start with vocabulary and finish with writing practice. Please let me know what time suits you best.</p><p><b>Barème indicatif :</b> pertinence des informations et proposition (2), questions indirectes (2), discours rapporté et suggestion (2), connecteurs, cohérence et lisibilité (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Référence facultative : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=5">Programme national CNA, mars 2017, Première p. 21 (Subjunctive, Question formation, Sentence structure, Conjunctions, Prepositions, Reported speech, séries L et S)</a>. Schéma, dialogues et exercices originaux, autonomes.'
    return page


def _four_skills_dossier(page):
    page["sections"].append(("Four skills in action: from evidence to a presentation", '''<div class="practice-extension">
<p><b class="hl">Objectifs :</b> identifier les informations explicites et implicites, distinguer donnée et interprétation, prendre des notes en écoutant, reformuler sans déformer, organiser une lettre de candidature, présenter et évaluer un projet. Le programme CNA de Première associe compréhension, production, phonologie et méthodes de travail dans les séries L et S.</p>
<div class="tbl"><table><thead><tr><th>Skill</th><th>Method and useful language</th></tr></thead><tbody>
<tr><th scope="row">Reading</th><td>Skim the headline and first lines; scan for names, dates and figures; check the context before inferring meaning. <i>The text states… / This suggests… because…</i></td></tr>
<tr><th scope="row">Listening</th><td>First listen for topic and purpose; second listen for key details (who, when, where, how many); note abbreviations, not every word. Ask for clarification when possible.</td></tr>
<tr><th scope="row">Writing</th><td>Identify audience, task and register. Plan paragraphs, support claims with evidence, use connectors and revise agreement, punctuation and spelling.</td></tr>
<tr><th scope="row">Speaking</th><td>Introduce the topic, explain a result, give a reason, acknowledge a limitation and conclude. Respond to a partner's question rather than memorising a speech.</td></tr>
</tbody></table></div>
<div class="practice-card" lang="en"><b class="hl">Worked example — a fictional reading club survey.</b><p>Forty pupils answered one question: which activity would they like the club to organise next? Sixteen chose a reading circle, fourteen chose a writing workshop and ten chose storytelling. The survey measured interest, not attendance or improvement in reading.</p>
<figure style="margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 226" role="img" aria-label="Fictional survey of forty pupils: reading circle 16, writing workshop 14, storytelling 10. Horizontal axis number of pupils." style="width:100%;height:auto;max-width:560px;display:block;margin:auto">
<rect x="1" y="1" width="318" height="224" rx="12" fill="#f3f8fc" stroke="#90a5bb"/>
<g font-family="Arial,sans-serif" fill="#163655"><text x="12" y="25" font-size="16" font-weight="700">Preferred club activity</text><text x="12" y="43" font-size="11.5">Fictional survey · 40 pupils · one choice each</text>
<g stroke="#c0d0dc" stroke-dasharray="3 3"><path d="M116 54V179 M151 54V179 M186 54V179 M221 54V179 M256 54V179"/></g>
<text x="12" y="81" font-size="12" font-weight="700">Reading circle</text><rect x="116" y="64" width="140" height="23" rx="3" fill="#166534"/><text x="263" y="81" font-size="13" font-weight="700">16</text>
<text x="12" y="111" font-size="12" font-weight="700">Writing</text><text x="12" y="125" font-size="12" font-weight="700">workshop</text><rect x="116" y="104" width="122.5" height="23" rx="3" fill="#1d4ed8"/><text x="245" y="121" font-size="13" font-weight="700">14</text>
<text x="12" y="161" font-size="12" font-weight="700">Storytelling</text><rect x="116" y="144" width="87.5" height="23" rx="3" fill="#a16207"/><text x="211" y="161" font-size="13" font-weight="700">10</text>
<path d="M116 179H256" stroke="#163655"/><g text-anchor="middle" font-size="11"><text x="116" y="194">0</text><text x="151" y="194">4</text><text x="186" y="194">8</text><text x="221" y="194">12</text><text x="256" y="194">16</text></g><text x="186" y="213" text-anchor="middle" font-size="12">Number of pupils</text></g></svg><figcaption>Original chart, fictional data. Every bar starts at zero; each pupil selected one option.</figcaption></figure>
<p><strong>Model interpretation:</strong> The reading circle was the most popular single option (16 out of 40, or 40%). It attracted two more pupils than the writing workshop. However, it did not receive a majority of responses and the survey does not establish which activity improves reading most.</p></div>
<p><b class="hl">Reformulation :</b> “Sixteen pupils chose the reading circle” → <i>The reading circle was selected by sixteen pupils.</i> Change the structure without altering numbers or meaning. <b class="hl">Inférence :</b> “Awa looked at the clock, then packed her bag” suggests she may be preparing to leave; it does not prove why.</p>
<p><b class="hl">Professional writing :</b> A short CV uses headings (education, skills, activities). A formal application letter uses a salutation, the reason for writing, relevant evidence and a courteous closing. Do not invent qualifications or send personal details in a classroom simulation. In a report, distinguish observations from recommendations.</p>
<div class="practice-card"><b class="hl">Listening and speaking with a partner (sans audio ni lien extérieur)</b><p>Un partenaire lit le passage de la partie II une première fois à vitesse naturelle pendant que l’autre écoute sans voir le texte ; deuxième lecture pour prendre des notes. Le lecteur ne donne pas les réponses. Inversez les rôles ensuite. Marquez les groupes de souffle avec une barre oblique ; essayez une intonation montante et descendante, puis discutez de leur effet. Le texte seul ne détermine pas toujours l'attitude exprimée.</p><p lang="en"><i>Could you repeat the date, please? / Let me check that I understood. / In my view… / The evidence suggests… / One limitation is…</i></p></div>
<p><b class="hl">Project method:</b> choose a question → collect information responsibly → compare evidence → prepare a table or notes → present findings → evaluate limitations. Avoid copying a source word for word. Acknowledge it and check dates and units.</p>
<p><b>Pièges :</b> confondre 40 % et une majorité (plus de 50 %) ; utiliser un chiffre sans préciser son unité ; prendre une opinion pour un fait ; traduire mot à mot ; employer un registre familier dans une candidature ; imposer une intonation comme unique, même lorsque le contexte change.</p></div>'''))
    page["exercices"].extend([
      ('<span lang="en"><b>Part I — Reading and data (6 marks).</b> A fictional library asked 30 pupils to choose one preferred visiting time: morning (9), midday (6), afternoon (15). (a) What did the survey measure? (1) (b) Calculate the percentage choosing afternoon. (2) (c) Compare the figures for morning and midday. (1) (d) Is afternoon preferred by more than half? (1) (e) Give one limitation of the survey. (1)</span>',
       '<p lang="en"><b>(a)</b> Preferred visiting time, not actual visits. <b>(b)</b> 15 ÷ 30 × 100 = <strong>50%</strong>. <b>(c)</b> Three more pupils chose morning than midday (9 − 6 = 3). <b>(d)</b> No, exactly half chose afternoon. <b>(e)</b> For example, the survey does not measure actual attendance or all pupils’ preferences.</p>'),
      ('<span lang="en"><b>Part II — Listening and oral report (6 marks).</b> Ask a partner to read this original notice twice with the text hidden from you. “The debate club will meet in Room 3 on Wednesday at four o’clock. Each pair should prepare one argument and one example. The presentation must be no longer than two minutes. If you need a dictionary, ask the librarian before Tuesday afternoon.” (a) Note place, day and time. (3) (b) What must each pair prepare and what is the time limit? (2) (c) Give a short oral summary using your notes, without reading the full passage. (1)</span>',
       '<p lang="en"><b>(a)</b> Room 3; Wednesday; four o’clock. <b>(b)</b> One argument and one example per pair; at most two minutes per presentation. <b>(c)</b> Example: The debate club is meeting in Room 3 on Wednesday at four. Pairs need one argument and an example for a presentation of up to two minutes. Anyone who needs a dictionary should contact the librarian before Tuesday afternoon. Equivalent clear summaries are acceptable.</p>'),
      ('<span lang="en"><b>Part III — Written expression (8 marks).</b> Write an 85–110-word formal application to join a fictional school reading club as a volunteer. State your purpose, two relevant fictional skills or experiences, one activity you could organise and a courteous closing. No personal identifying information.</span>',
       '<p lang="en"><b>One possible answer:</b> Dear Club Coordinator, I am writing to apply for a volunteer position in the school reading club. I enjoy reading short stories and helping classmates understand unfamiliar vocabulary. Last term, I helped organise a fictional classroom discussion, which taught me how to listen to different opinions. I can also prepare clear notes and simple charts. If selected, I would like to organise a weekly reading circle where pupils share one favourite passage and explain its meaning. Thank you for considering my application. I would be happy to discuss my ideas at a short interview. Yours faithfully, A pupil.</p><p><b>Barème indicatif :</b> objet (1), deux compétences/expériences pertinentes (2), activité proposée (2), registre et formule de politesse (1), organisation et correction linguistique (2).</p>')
    ])
    page["sous"] = page["sous"].replace("10 exercices corrigés", "13 exercices corrigés")
    page["source"] = page["source"].replace("Fiches enrichies, dix activités originales corrigées chacune.", "Fiche enrichie, treize activités originales corrigées.")
    page["source"] += ' Référence facultative : <a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Anglais_Tle.pdf#page=4">Programme national CNA, mars 2017, Première p. 20–22 (Listening, Speaking, Reading, Writing, Study skills, Phonology)</a>. Graphique, données et exercices originaux, autonomes.'
    return page


_make_enriched = make
def make(d):
    page = _make_enriched(d)
    if d["id"] == "communication":
        _communication_dossier(page)
    elif d["id"] == "jobs":
        _jobs_dossier(page)
    elif d["id"] == "economy":
        _economy_dossier(page)
    elif d["id"] == "health-environment":
        _environment_dossier(page)
    elif d["id"] == "education":
        _education_dossier(page)
    elif d["id"] == "science-technology":
        _science_dossier(page)
    elif d["id"] == "heritage":
        _heritage_dossier(page)
    elif d["id"] == "leisure":
        _leisure_dossier(page)
    elif d["id"] == "events-changes":
        _events_dossier(page)
    elif d["id"] == "noun-phrases":
        _noun_phrases_dossier(page)
    elif d["id"] == "verb-forms":
        _verb_forms_dossier(page)
    elif d["id"] == "sentence-communication":
        _sentence_communication_dossier(page)
    elif d["id"] == "four-skills":
        _four_skills_dossier(page)
    return page


ANG_L = [make(d) for d in DATA if "L" in d["stream"]]
ANG_S = [make(d) for d in DATA if "S" in d["stream"]]
