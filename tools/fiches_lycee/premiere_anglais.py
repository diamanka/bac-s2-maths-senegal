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

ANG_L = [make(d) for d in DATA if "L" in d["stream"]]
ANG_S = [make(d) for d in DATA if "S" in d["stream"]]
