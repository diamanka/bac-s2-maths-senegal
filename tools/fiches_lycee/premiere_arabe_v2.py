# -*- coding: utf-8 -*-
"""Enrichissement arabe moderne LV1/LV2, Première L’1/L2.
Hors arabe classique/filière arabo-islamique. Préserve 13 fiches, 65 exercices,
sources SENPROF et PHARES, ajoute 52 activités originales.
"""
from copy import deepcopy
from html import escape
from .modele import table
from .premiere_arabe import ARABE_L as OLD, a, ar, p, ex, _flow

ADD={
"arabe-phrase-date-nombres":(
"Lire et noter un rendez-vous scolaire",
'اليومُ الثلاثاءُ. المكتبةُ مفتوحةٌ من الساعةِ التاسعةِ إلى الساعةِ الثانيةَ عشرةَ. دخلَ خمسةٌ وعشرونَ تلميذًا إلى المكتبةِ. قرأَ التلاميذُ نصًّا قصيرًا.',
'Repérer jour, horaires et nombre avant de reformuler. Dans la phrase verbale, le verbe qui précède un sujet pluriel reste normalement au singulier ; lorsqu’un sujet pluriel humain est placé en tête, le verbe s’accorde normalement au pluriel.',
[
('Relever le jour et la période d’ouverture. Répondre par une phrase arabe.', 'متى تفتح المكتبة؟', 'Le mardi, de neuf heures à midi.', 'تفتحُ المكتبةُ يومَ الثلاثاءِ من الساعةِ التاسعةِ إلى الساعةِ الثانيةَ عشرةَ.'),
('Distinguer nom et prédicat ; puis verbe, sujet et objet.', 'المكتبةُ مفتوحةٌ. قرأَ التلاميذُ نصًّا.', 'La première est nominale ; la seconde verbale. Le verbe précède un sujet pluriel.', 'المكتبةُ: مبتدأ؛ مفتوحةٌ: خبر. قرأَ: فعل؛ التلاميذُ: فاعل؛ نصًّا: مفعولٌ به.'),
('Commencer la seconde phrase par le sujet pluriel et accorder le verbe au passé.', 'قرأَ التلاميذُ نصًّا.', 'L’accord verbal devient pluriel lorsque le sujet humain est placé avant le verbe.', 'التلاميذُ قرؤوا نصًّا.'),
('Rédiger trois phrases pour un avis fictif d’ouverture : jour, horaires et nombre de places.', '', 'Exemple original ; le jour et les chiffres doivent être lisibles et non présentés comme une information réelle.', 'المكتبةُ مفتوحةٌ يومَ الأربعاءِ. تبدأُ القراءةُ في الساعةِ العاشرةِ. في القاعةِ ثلاثونَ مقعدًا.')
]),
"arabe-nombres-tamyiz":(
"Lire un inventaire et comparer des données",
'في المكتبةِ ثلاثةُ معاجمَ وخمسُ مجلّاتٍ. استعارَ الطلابُ خمسةَ عشرَ كتابًا وسبعَ عشرةَ قصةً. جاءَ الطالبُ الثالثُ إلى القاعةِ قبلَ الطالبةِ الرابعةِ.',
'Les nombres 3–10 prennent le genre opposé au singulier compté ; le nom est au génitif. Attention aux pluriels diptotes : معاجمَ porte ici fatḥa au génitif, alors que مجلّاتٍ porte kasra. Les nombres 11–99 sont suivis du singulier accusatif. Les ordinaux s’accordent avec le nom.',
[
('Combien de dictionnaires et de revues sont dans la bibliothèque ? Écrire les expressions.', 'كم معجمًا وكم مجلةً في المكتبة؟', 'Trois dictionnaires et cinq revues. معجم est masculin, مجلة féminin ; معاجم est diptote.', 'ثلاثةُ معاجمَ وخمسُ مجلّاتٍ.'),
('Remplacer quinze livres par douze livres et dix-sept histoires par douze histoires, en les conservant comme objets du verbe.', 'استعارَ الطلابُ ...', 'Douze : accord des deux parties avec le genre ; la première partie est à l’accusatif (اثني / اثنتي). Le nom compté reste singulier accusatif.', 'استعارَ الطلابُ اثني عشرَ كتابًا واثنتي عشرةَ قصةً.'),
('Donner les ordinaux du texte et expliquer leur accord et leur cas.', 'الطالبُ الثالثُ؛ الطالبةِ الرابعةِ', 'Troisième masculin nominatif, quatrième féminin génitif après قبلَ (annexion).', 'الثالثُ صفةٌ مرفوعةٌ؛ الرابعةِ صفةٌ مجرورةٌ.'),
('Écrire un inventaire fictif de trois lignes : 6 livres, 24 histoires et 100 pages. Les nombres sont sujets ou groupes isolés.', '', 'Six et vingt-quatre suivent l’opposition du genre. Après cent : nom singulier génitif.', 'ستةُ كتبٍ؛ أربعٌ وعشرونَ قصةً؛ مئةُ صفحةٍ.')
]),
"arabe-verbes-formes":(
"Raconter une activité d’apprentissage avec des verbes dérivés",
'اجتمعَ الطلابُ بعدَ الدرسِ. نظَّموا مسابقةً في القراءةِ. تعلَّمتْ فاطمةُ كلماتٍ جديدةً واستَخدمتْها في جملٍ مفيدةٍ. دَحرجَ طفلٌ كرةً في الساحةِ فتدحرجتْ بعيدًا.',
'Comparer la forme II نظّم, V تعلّم, VIII اجتمع et X استخدم. Dans un verbe dérivé, le modèle et la racine aident à reconnaître la forme, mais le sens précis dépend du mot et du contexte.',
[
('Repérer trois verbes dérivés et donner leurs racines et modèles.', 'اجتمعَ؛ تعلَّمَ؛ استخدمَ', 'Formes VIII, V et X. Les préfixes ne font pas partie des radicales.', 'ج م ع: اِفْتَعَلَ؛ ع ل م: تَفَعَّلَ؛ خ د م: اِسْتَفْعَلَ.'),
('Réécrire avec « nous » au présent : ils organisèrent une compétition et nous apprenons des mots nouveaux.', 'نظَّموا مسابقةً؛ تعلَّمَ...', 'Forme II : نُنَظِّمُ ; forme V : نَتَعَلَّمُ.', 'نُنَظِّمُ مسابقةً ونَتَعَلَّمُ كلماتٍ جديدةً.'),
('Comparer دحرج et تدحرج. Identifier qui réalise ou subit le mouvement dans le texte.', 'دَحْرَجَ طفلٌ كرةً فتَدَحْرَجَتْ.', 'Le premier verbe a un objet direct (balle) ; le second décrit le mouvement de la balle. Racine quadrilitère commune.', 'دَحْرَجَ: فَعْلَلَ؛ تَدَحْرَجَتْ: تَفَعْلَلَتْ. الطفلُ فاعلُ الفعلِ الأولِ، والكرةُ هي التي تدحرجتْ.'),
('Écrire trois phrases au passé sur un travail de groupe en utilisant deux formes dérivées.', '', 'Exemple : formes VIII اجتمع, II نظّم, X استخدم.', 'اجتمعْنا في القاعةِ. نظَّمْنا نشاطًا مدرسيًّا. استخدمْنا المعجمَ لفهمِ الكلماتِ.')
]),
"arabe-vocatif":(
"S’adresser à des personnes dans un dialogue scolaire",
'قالَتِ المعلّمةُ: يا عليُّ، افتحْ كتابَكَ. يا أيَّتُها الطالبةُ، اقرئي السؤالَ. وقالَ أحدُ الطلابِ: يا معلّمةَ اللغةِ، هل يمكنُ أنْ تشرحي هذه الكلمةَ؟',
'Le nom propre et le nom indéfini visé sont bâtis sur la marque du nominatif en position d’accusatif. L’annexion est à l’accusatif. Ne pas confondre une marque de construction (بناء) avec la fonction syntaxique (محل).',
[
('Qui s’adresse à qui dans les trois appels ? Relever chaque groupe vocatif.', 'مَنِ المنادى في كلِّ جملةٍ؟', 'La professeure appelle Ali puis une élève ; un élève s’adresse à la professeure de langue.', 'عليُّ؛ أيَّتُها الطالبةُ؛ معلّمةَ اللغةِ.'),
('Justifier la finale d’Ali et celle de معلّمة dans le texte.', 'يا عليُّ؛ يا معلّمةَ اللغةِ.', 'Nom propre construit sur ḍamma, en position d’accusatif ; nom en annexion à l’accusatif.', 'عليُّ: منادى عَلَمٌ مبنيٌّ على الضمِّ في محلِّ نصبٍ. معلّمةَ: منادى مضافٌ منصوبٌ.'),
('Adresser d’abord un appel à un élève précis, puis à un élève quelconque non désigné.', '', 'Le premier est indéfini visé construit sur ḍamma ; le second non visé, accusatif avec tanwīn.', 'يا طالبُ، ساعدْني. يا طالبًا، ساعدْني.'),
('Jouer un dialogue scolaire : saluer une personne, l’appeler, lui demander une explication et la remercier.', '', 'Exemple oral original, sans information personnelle réelle.', 'السلامُ عليكِ يا مريمُ. هل تشرحينَ لي هذه الجملةَ؟ نعم، بكلِّ سرورٍ. شكرًا لكِ.')
]),
"arabe-subjonctif":(
"Exprimer un objectif d’étude et une intention",
'يريدُ الطلابُ أنْ يُنظِّموا معرضًا مدرسيًّا. يقرؤونَ النصوصَ كي يفهموا الموضوعَ. لنْ يُهمِلوا المراجعَ. وتراجعُ فاطمةُ الكلماتِ لتكتبَ تقريرًا واضحًا.',
'Pour les cinq verbes, la suppression du nūn marque l’accusatif. L’alif écrit après wāw de la troisième/deuxième personne masculine plurielle n’est pas prononcé ; il ne constitue pas un nūn. Pour un verbe régulier au singulier, fatḥa finale.',
[
('Relever les quatre constructions exprimant l’intention, le but ou la négation future.', 'ما هدفُ الطلابِ؟', 'أنْ + volonté ; كي et lām de but ; لنْ + négation future.', 'أنْ يُنظِّموا؛ كي يفهموا؛ لن يُهمِلوا؛ لتكتبَ.'),
('Mettre les formes au mode demandé : les élèves écrivent au présent, puis ils n’écriront pas ; tu écris (féminin), puis tu veux écrire.', 'يكتبونَ؛ تكتبينَ', 'Accusatif verbal : chute du nūn dans les deux formes. تريدينَ est indicatif, تكتبي accusatif après أن.', 'يكتبونَ؛ لن يكتبوا. تكتبينَ؛ تريدينَ أن تكتبي.'),
('Relier deux phrases au moyen de كي et proposer une variante avec lām de but.', 'أقرأُ النصَّ. أفهمُ الفكرةَ.', 'L’inaccompli est accusatif en contexte de but.', 'أقرأُ النصَّ كي أفهمَ الفكرةَ. أقرأُ النصَّ لأفهمَ الفكرةَ.'),
('Décrire un projet scolaire en trois phrases contenant une intention, un but et une négation future.', '', 'Exemple : marques fatḥa et chute du nūn, suivant la personne.', 'نريدُ أنْ نُنجزَ تقريرًا. نقرأُ المراجعَ لكي نفهمَ الموضوعَ. لن نُهمِلَ المصادرَ.')
]),
"arabe-jussif-imperatif":(
"Lire des consignes et indiquer ce qui reste à faire",
'قالَتْ مريمُ لزميلتِها: اكتبي عنوانَ التقريرِ ولا تُهملي المراجعَ. لم نكتبْ المقدّمةَ بعدُ. ولمّا ينتهِ الفريقُ من العملِ، فليُراجعْ كلُّ طالبٍ فقرتَهُ.',
'لم exprime une négation du passé. لمّا indique ici « pas encore ». Un verbe faible à finale yāʾ, comme ينتهي, perd cette lettre au jussif : ينتهِ. Le jussif des cinq verbes est marqué par la suppression du nūn.',
[
('Relever l’ordre, l’interdiction et la tâche non achevée.', 'ماذا قالتْ مريمُ؟ وما الذي لم ينتهِ بعدُ؟', 'Ordre : écrire le titre ; interdiction : ne pas négliger les références. Le travail de l’équipe n’est pas encore terminé.', 'اكتبي عنوانَ التقريرِ؛ لا تُهملي المراجعَ؛ لمّا ينتهِ الفريقُ من العملِ.'),
('Transformer avec لم et vocaliser la finale de chaque verbe.', 'يكتبُ؛ يمشي؛ يدعو؛ يسعى', 'Verbe fort : sukūn ; faibles : perte de la lettre finale, voyelle résiduelle adaptée à la racine.', 'لم يكتبْ؛ لم يمشِ؛ لم يدعُ؛ لم يسعَ.'),
('Donner le même ordre de lire à un garçon, une fille et un groupe masculin ou mixte, puis forme négative au féminin singulier.', '', 'Accord avec le destinataire ; défense après لا الناهية avec chute du nūn.', 'اقرأْ؛ اقرئي؛ اقرؤوا؛ لا تقرئي.'),
('Rédiger deux consignes et dire qu’une tâche n’est pas encore achevée.', '', 'Exemple original avec impératif, défense et لمّا.', 'اكتبوا الفكرةَ الرئيسةَ. لا تُهمِلوا المراجعَ. لمّا ينتهِ التقريرُ.')
]),
"arabe-participes-derives":(
"Décrire un projet : celui qui agit et ce qui est préparé",
'شاركتْ مجموعةٌ من الطلابِ في معرضٍ مدرسيٍّ. الطالبُ مُنَظِّمٌ للمسابقةِ، والقاعةُ مُنَظَّمَةٌ. يستخدمُ المشاركونَ أدواتٍ بسيطةً. الأدواتُ المُسْتَخْدَمَةُ مناسبةٌ للنشاطِ.',
'Dans les participes dérivés réguliers, la voyelle avant la dernière radicale distingue souvent le participe actif (kasra) du participe passif (fatḥa). L’accord de l’adjectif avec un pluriel non humain se fait souvent au féminin singulier : الأدواتُ المستخدمةُ.',
[
('Identifier les participes actif et passif du verbe نظّم dans le texte.', 'مُنَظِّمٌ؛ مُنَظَّمَةٌ', 'Le premier désigne l’organisateur ; le second caractérise la salle organisée.', 'مُنَظِّمٌ: اسمُ فاعلٍ؛ مُنَظَّمَةٌ: اسمُ مفعولٍ مؤنثٌ.'),
('Former les deux participes de دَرَّبَ (entraîner) et de أَكْرَمَ (honorer).', '', 'Formes II et IV régulières : kasra active, fatḥa passive avant la dernière radicale.', 'مُدَرِّبٌ، مُدَرَّبٌ؛ مُكْرِمٌ، مُكْرَمٌ.'),
('Expliquer l’accord du participe passif dans cette phrase.', 'الأدواتُ المُسْتَخْدَمَةُ بسيطةٌ.', 'الأدوات est un pluriel non humain ; le participe adjectival se met au féminin singulier défini et au nominatif.', 'الأدواتُ جمعُ غيرِ عاقلٍ؛ المستَخدَمَةُ صفةٌ مفردةٌ مؤنثةٌ مرفوعةٌ.'),
('Décrire un atelier en deux phrases avec un participe actif et un participe passif.', '', 'Exemple : l’organisatrice est agent, la salle est objet d’organisation.', 'الطالبةُ مُنَظِّمَةٌ للورشةِ. القاعةُ مُنَظَّمَةٌ.')
]),
"arabe-masdar":(
"Planifier une activité et nommer les actions",
'بدأَ الفريقُ بتنظيمِ الوقتِ. ساعدَ الاجتماعُ على توزيعِ المهمّاتِ. يحتاجُ الطلابُ إلى التَّعَلُّمِ وإلى استخدامِ المصادرِ. بعدَ التدريبِ عرضوا نتائجَ العملِ.',
'Le maṣdar exprime une action sans marque personnelle ni temporelle. Il peut être sujet, objet ou génitif après une préposition. Les modèles réguliers II, IV, V, VIII et X servent de repères ; les racines faibles peuvent demander des ajustements.',
[
('Relever quatre noms verbaux dérivés et donner les verbes correspondants.', 'تنظيم؛ اجتماع؛ تعلُّم؛ استخدام', 'II, VIII, V et X en ordre.', 'نَظَّمَ؛ اِجْتَمَعَ؛ تَعَلَّمَ؛ اِسْتَخْدَمَ.'),
('Transformer avec le maṣdar en sujet : les élèves apprennent ; l’apprentissage est utile.', 'يتعلّمُ الطلابُ.', 'Le nom verbal est nominatif sujet de la phrase nominale.', 'التَّعَلُّمُ مفيدٌ.'),
('Expliquer la fonction du maṣdar dans chacune des trois phrases.', 'التنظيمُ مفيدٌ؛ أحبُّ التنظيمَ؛ أبدأُ بالتنظيمِ.', 'Respectivement sujet nominal au nominatif, objet au cas accusatif, complément de préposition au génitif.', 'مبتدأٌ مرفوعٌ؛ مفعولٌ به منصوبٌ؛ اسمٌ مجرورٌ بالباءِ.'),
('Rédiger trois phrases sur une activité de classe avec trois noms verbaux dérivés.', '', 'Exemple, avec maṣdar II, VIII et X.', 'تنظيمُ الوقتِ مهمٌّ. بعدَ الاجتماعِ نوزّعُ العملَ. يساعدُنا استخدامُ المعجمِ.')
]),
"arabe-objet-absolu":(
"Décrire la manière et le nombre d’actions",
'كتبَ التلميذُ التقريرَ كتابةً واضحةً. فرحَ زملاؤُه فرحًا. قرأتِ المعلّمةُ النصَّ قراءتينِ ثمّ ناقشتِ الفكرةَ مع الطلابِ.',
'Identifier le verbe, l’objet éventuel et le maṣdar de même racine. Le complément absolu peut être emphatique, préciser la manière ou compter les occurrences. La lecture en arabe standard écrit met en évidence le duel accusatif en ـينِ.',
[
('Relever trois compléments absolus et préciser leur valeur.', 'كتابةً واضحةً؛ فرحًا؛ قراءتينِ', 'Manière, insistance, nombre de fois.', 'كتابةً واضحةً: لبيانِ النوعِ؛ فرحًا: للتأكيدِ؛ قراءتينِ: لبيانِ العددِ.'),
('Distinguer les deux compléments dans cette phrase.', 'كتبَ التلميذُ التقريرَ كتابةً واضحةً.', 'التقريرَ est l’objet écrit ; كتابةً est le complément absolu. واضحةً le qualifie.', 'التقريرَ: مفعولٌ به؛ كتابةً: مفعولٌ مطلقٌ؛ واضحةً: صفةٌ.'),
('Transformer la phrase en précisant que le professeur explique la règle clairement, puis deux fois.', 'شرحَ الأستاذُ القاعدةَ.', 'Maṣdar شرحًا pour manière, duel شرحينِ pour nombre d’explications.', 'شرحَ الأستاذُ القاعدةَ شرحًا واضحًا. شرحَ الأستاذُ القاعدةَ شرحينِ.'),
('Écrire trois phrases différentes : insistance, manière, nombre de fois.', '', 'Exemple distinct pour chacun des trois emplois.', 'اجتهدَ الطالبُ اجتهادًا. قرأتِ الطالبةُ قراءةً هادئةً. طرقَ الحارسُ البابَ طرقتينِ.')
]),
"arabe-relatifs-condition":(
"Organiser un événement et exprimer les conditions",
'هذه المعلّمةُ التي تنظِّمُ المعرضَ. وهذا النصُّ الذي قرأناهُ في الفصلِ. إنْ نتعاونْ ننجحْ في تنظيمِ العملِ. إذا حضرَ الضيوفُ نرحّبُ بهم. لو كانَ لدينا وقتٌ أطولُ لقرأنا نصوصًا أخرى.',
'Le relatif dépend de l’antécédent ; le suffixe de reprise peut être objet. إن conditionnel commande le jussif dans les modèles réguliers ; إذا exprime souvent une condition attendue et لو une hypothèse non réalisée. L’écriture correcte sépare لو et كان.',
[
('Repérer les deux antécédents et les pronoms relatifs ; identifier la reprise dans le deuxième exemple.', 'المعلّمةُ التي تنظِّمُ؛ النصُّ الذي قرأناهُ', 'Féminin singulier puis masculin singulier. ـه reprend النص comme objet de قرأنا.', 'المعلّمةُ: التي؛ النصُّ: الذي؛ الهاءُ في قرأناهُ عائدٌ على النصِّ.'),
('Réunir les phrases en conservant la reprise de l’objet.', 'هذا هو الكتابُ. استعرتُ الكتابَ من المكتبةِ.', 'Le nom الكتاب est repris dans la relative par ـه, complément direct.', 'هذا هو الكتابُ الذي استعرتُهُ من المكتبةِ.'),
('Compléter les trois structures en respectant le sens : condition possible, condition attendue et hypothèse irréalisée.', 'إنْ تدرسْ ...؛ إذا جاءَ الضيفُ ...؛ لو اجتهدَ ...', 'Jussif avec إن ; réponse sans jussif imposé avec إذا ; lām dans la réponse positive de لو.', 'إنْ تدرسْ تنجحْ؛ إذا جاءَ الضيفُ نُرحّبُ به؛ لو اجتهدَ لنجحَ.'),
('Écrire un court plan de projet : nommer une personne avec une relative, puis une condition et un résultat attendu.', '', 'Exemple avec relative féminine et condition à deux verbes jussifs réguliers.', 'هذه صديقتي التي تنظِّمُ النشاطَ. إنْ نعملْ معًا ننجحْ. إذا حضرَ المشاركونَ نبدأُ العملَ.')
]),
"arabe-hal":(
"Décrire une action en indiquant l’état d’un participant",
'وصلَ الطالبانِ إلى المكتبةِ متحمِّسَينِ. دخلتِ الطالباتُ القاعةَ مبتسماتٍ. قرأَتْ مريمُ النصَّ وهي جالسةٌ. ثمّ عادَ الفريقُ مسرورًا.',
'Le ḥāl simple est généralement un adjectif indéfini accusatif. La marque du duel est yāʾ et nūn, celle du pluriel féminin régulier accusatif est kasra, comme مبتسماتٍ. La proposition de ḥāl avec wāw et pronom décrit un état sans fatḥa finale imposée à toute la proposition.',
[
('Relever les quatre expressions d’état et leurs référents.', 'متحمِّسَينِ؛ مبتسماتٍ؛ وهي جالسةٌ؛ مسرورًا', 'Duel masculin, pluriel féminin, proposition nominale de ḥāl, masculin singulier référant au collectif فريق.', 'الطالبانِ؛ الطالباتُ؛ مريمُ؛ الفريقُ.'),
('Remplacer le singulier masculin par un duel masculin puis un pluriel féminin.', 'دخلَ الطالبُ مستعدًّا.', 'Verbe initial au singulier, sujet au duel ou pluriel, état au cas accusatif selon la forme.', 'دخلَ الطالبانِ مستعدَّينِ. دخلتِ الطالباتُ مستعدّاتٍ.'),
('Expliquer la différence : le garçon heureux est revenu / le garçon est revenu heureux.', 'عادَ الطالبُ المسرورُ؛ عادَ الطالبُ مسرورًا.', 'Premier : adjectif défini nominatif épithète du sujet ; second : ḥāl indéfini accusatif, état pendant le retour.', 'المسرورُ: صفةٌ مرفوعةٌ؛ مسرورًا: حالٌ منصوبةٌ.'),
('Produire deux phrases sur une sortie de classe : un ḥāl simple et un ḥāl propositionnel.', '', 'Exemple original, accord féminin pluriel ou sujet collectif selon le référent.', 'عادتِ الطالباتُ مسروراتٍ. دخلَ الطفلُ القاعةَ وهو يضحكُ.')
]),
"arabe-comparaison-exclamation":(
"Comparer deux bibliothèques fictives sans surinterpréter",
'في المكتبةِ الأولى عشرونَ مقعدًا، وفي المكتبةِ الثانيةِ ثلاثونَ. قاعةُ المكتبةِ الثانيةِ أكبرُ من قاعةِ الأولى في هذا المثالِ. لكنّ المكتبةَ الأولى أقربُ إلى المدرسةِ. ما أجملَ نظامَ المكتبتَينِ!',
'Les chiffres sont fictifs. L’espace et la distance constituent deux critères différents ; un comparatif sur un seul critère ne signifie pas que tout est meilleur. Dans la construction indéfinie avec من, أفعل reste au masculin singulier.',
[
('Comparer le nombre de places ; peut-on en conclure que la deuxième bibliothèque est meilleure à tous égards ?', 'أيُّ المكتبتَينِ أكثرُ مقاعدَ؟', 'La seconde a 10 places de plus ; la première est plus proche. La comparaison ne prouve pas une supériorité générale.', 'المكتبةُ الثانيةُ فيها ثلاثونَ مقعدًا؛ يزيدُ عددُ مقاعدِها على عددِ مقاعدِ الأولى بعشرةِ مقاعدَ. لا نستطيعُ أن نحكمَ على كلِّ الجوانبِ.'),
('Compléter avec un comparatif, puis donner un superlatif en annexion.', 'هذه القاعةُ ... من تلك؛ هذا ... كتابٍ.', 'Comparatif indéfini أكبرُ malgré sujet féminin ; superlatif en annexion أفضلُ كتابٍ.', 'هذه القاعةُ أكبرُ من تلك؛ هذا أفضلُ كتابٍ.'),
('Transformer cette phrase en exclamation selon les deux modèles réguliers.', 'النظامُ جميلٌ.', 'Après ما أجملَ, le nom est accusatif ; après أجملْ بـ, le nom porte la marque du génitif.', 'ما أجملَ النظامَ! أجملْ بالنظامِ!'),
('Rédiger quatre phrases comparant deux lieux scolaires selon deux critères. Ajouter une appréciation et une limite.', '', 'Exemple : critère distance, critère espace, exclamation puis limite.', 'المكتبةُ الأولى أقربُ من الثانيةِ. القاعةُ الثانيةُ أكبرُ من الأولى. ما أجملَ المكتبتَينِ! لكلِّ مكتبةٍ مزاياها.')
]),
"arabe-auteurs-lecture":(
"Lire un passage original et justifier une interprétation",
'قرأَ يوسفُ حكايةً عن حيوانٍ حاولَ أنْ يخدعَ صديقَهُ بكلامٍ جميلٍ. لكنَّ الصديقَ طلبَ دليلًا على كلامِه. ثمّ قرأَ يوسفُ وصفًا لقريةٍ جميلةٍ، فأعجبتْهُ صورُ الأشجارِ وذكرياتُ السكانِ. قالَ: إنَّ الأدبَ يساعدُنا على فهمِ الأخلاقِ والأماكنِ.',
'Ce passage original ne reproduit ni Shawqi ni Madiakhaté Kala et ne se présente pas comme un extrait historique. Les deux auteurs et les deux œuvres sont attestés par les pages du manuel SENPROF signalées dans la fiche. Distinguer récit à morale, description du lieu, interprétation personnelle et citation réellement vérifiée.',
[
('Quelle leçon Yusuf peut-il tirer de l’histoire du premier animal ? Justifier par le texte.', 'ما العبرةُ من الحكايةِ؟', 'Prudence face à de belles paroles : le personnage demande une preuve.', 'لا ينبغي أن نصدّقَ كلَّ كلامٍ جميلٍ؛ فقد طلبَ الصديقُ دليلًا.'),
('Relever deux éléments décrivant le lieu et préciser le genre du deuxième texte lu.', 'ماذا أعجبَ يوسفَ في وصفِ القريةِ؟', 'Les arbres et souvenirs des habitants ; le texte est descriptif.', 'أعجبتْهُ صورُ الأشجارِ وذكرياتُ السكانِ. النصُّ وصفيٌّ.'),
('Identifier dans le texte un nom verbal, un verbe au subjonctif et le rôle de la particule correspondante.', 'وصفًا؛ حاولَ أنْ يخدعَ', 'وصف est maṣdar, objet de قرأ ; أنْ introduit le verbe يخدعَ à l’accusatif.', 'وصفًا: مصدرٌ ومفعولٌ به. أنْ: حرفُ نصبٍ؛ يخدعَ: فعلٌ مضارعٌ منصوبٌ.'),
('Rédiger quatre phrases originales : morale du premier récit, une justification, une impression de lecture descriptive et une conclusion.', '', 'Exemple original ; n’attribuer aucune citation inventée à Ahmed Shawqi ou au Qadi Kala.', 'أتعلّمُ من الحكايةِ أنْ أتحقّقَ من الكلامِ. طلبَ الصديقُ دليلًا على الكلامِ الجميلِ. أعجبني وصفُ القريةِ والأشجارِ. تساعدُنا قراءةُ الأدبِ على فهمِ الإنسانِ والمكانِ.')
]),
}

def enrich(old):
    c=deepcopy(old)
    title,mini,rule,activities=ADD[c["slug"]]
    c["sections"].append((title,ar(mini)+p(escape(rule))+'<p><small>Support original en arabe moderne standard, non extrait d’une annale ou d’un manuel.</small></p>'))
    c["exercices"].extend(ex(*activity) for activity in activities)
    c["sous"]=c["sous"].replace("5 exercices corrigés","9 exercices corrigés")
    c["source"]+=" Enrichissement : compréhension, grammaire et expression contextualisée en arabe moderne standard ; supports originaux, non une nouvelle séquence réglementaire."
    c["methode"].append("Lire le court support à voix haute, identifier l’information essentielle et justifier la fonction grammaticale par une marque ou une construction. Écrire une réponse personnelle en arabe sans copier mot à mot.")
    c["extra_css"]+=".ar-text{max-width:100%;overflow-wrap:break-word}.ar-inline{overflow-wrap:anywhere}.box{overflow-wrap:break-word}"
    return c

ARABE_L=[enrich(x) for x in OLD]
assert len(ARABE_L)==len(ADD)==13
assert all(len(x["exercices"])==9 for x in ARABE_L)

from .premiere_arabe_visuels import enrichir as visuels_arabe
visuels_arabe(ARABE_L)
