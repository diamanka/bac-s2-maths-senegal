# -*- coding: utf-8 -*-
"""Russe LV2 – Première S2, progression de transition non officielle.
L'offre est documentée pour l'IA Dakar en 2024–2025 ; pas de référentiel national détaillé retrouvé.
Les fiches L restent inchangées. Importer RUSSE_S2 uniquement dans le parcours S2.
"""
from copy import deepcopy
from .premiere_russe import RUSSE
from .modele import fig, table

CAL = "https://www.scribd.com/document/865114392/Planning-des-compositions-du-second-semestre-2025-lycees#page=3"
INS = "https://russkiymir.ru/publications/342423/"
MEN_RU = "https://edu.gov.ru/press/10000/sergey-kravcov-obsudil-s-ministrom-nacionalnogo-obrazovaniya-respubliki-senegal-vozmozhnosti-razvitiya-sotrudnichestva/"
SOURCAGE = (f'Option LV2 attestée pour la Première S2 dans une copie web du <a href="{CAL}">calendrier des compositions du second semestre 2024–2025, MEN / IA de Dakar, p. 3</a> : jeudi 19 juin 2025, 12 h–14 h, LV2 comprenant RU. '
    'Cette pièce ne certifie pas l’offre dans toutes les écoles ni pour 2026–2027. '
    f'<a href="{INS}">Entretien de Manétou Ndiaye, inspectrice générale du russe, 24 décembre 2025</a> : révision des programmes et développement de l’oral et de la culture. '
    f'<a href="{MEN_RU}">Ministère russe de l’Éducation, coopération avec le MEN sénégalais</a> : présence du russe comme deuxième langue étrangère. '
    'Progression pédagogique proposée, non officielle et non exhaustive ; aucun programme national détaillé actuel de Première S2 n’a été retrouvé. '
    'Les textes et activités scientifiques ajoutés sont des supports linguistiques originaux à niveau progressif, et non des leçons de sciences ni des sujets officiels. ')

def comparison():
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 195" role="img" aria-label="Moscou : moins cinq degrés ; Dakar : vingt-cinq degrés. Exemple fictif." font-family="system-ui,sans-serif"><rect x="0" y="0" width="360" height="195" rx="8" fill="#fff"/><text x="180" y="22" text-anchor="middle" fill="#263951" font-size="13" font-weight="700">Температура (°C)</text><path d="M66 140 H330 M110 38 V152" stroke="#64748b"/><rect x="79" y="52" width="31" height="26" fill="#4479ae"/><rect x="110" y="96" width="155" height="26" fill="#a14d29"/><text x="72" y="69" text-anchor="end" fill="#263951" font-size="13">−5</text><text x="273" y="113" fill="#263951" font-size="13">25</text><text x="115" y="69" fill="#263951" font-size="13">Москва</text><text x="115" y="92" fill="#263951" font-size="13">Дакар</text><text x="110" y="168" text-anchor="middle" fill="#263951" font-size="12">0</text><text x="265" y="168" text-anchor="middle" fill="#263951" font-size="12">25</text></svg>', 'Données fictives, même instant : comparer deux températures, sans en déduire le climat.')

ADAPT = {
'six-cas': (
 'À l’école : parler d’une mesure',
 '<p lang="ru">В кабинете физики ученики измеряют температуру воды термометром. Ава даёт тетрадь учителю. Они говорят о результатах. У одной ученицы нет карандаша.</p><p>Dans la salle de physique, les élèves mesurent la température de l’eau avec un thermomètre. Ava donne un cahier au professeur. Ils parlent des résultats. Une élève n’a pas de crayon. Comparez температуру (accusatif de температура), воды (génitif de вода), термометром (instrumental) et учителю (datif).</p>',
 ['<b>термометр</b> : thermomètre.', '<b>температура</b> : température.', '<b>результат</b> : résultat.'],
 [('Identifier le cas de воды dans температура воды et de термометром dans le texte.', 'Génitif de possession/complément du nom ; instrumental de moyen.'),
  ('Compléter : Я показываю таблицу (учитель).', 'Я показываю таблицу <b>учителю</b>. Datif.'),
  ('Avec les mots ученик, задача, учитель, formuler une phrase puis la lire à voix haute.', 'Exemple : <b>Ученик показывает задачу учителю.</b> (L’élève montre le problème au professeur.)')]),
'temps-aspect': (
 'Raconter un travail scolaire',
 '<p lang="ru">Вчера группа два часа решала задачу. Наконец ученики решили её и записали ответ. Сегодня они проверяют решение. Завтра они будут работать над новой задачей.</p><p>Les élèves ont travaillé deux heures sur un problème, puis l’ont résolu. Aujourd’hui ils vérifient la solution ; demain ils travailleront sur un nouveau problème. Opposez решать (chercher la solution) et решить (résoudre).</p>',
 ['<b>задача</b> : problème, exercice.', '<b>решение</b> : solution.', '<b>проверять</b> : vérifier.'],
 [('Choisir : Вчера мы два часа (решали / решили) задачу, но не нашли ответа.', '<b>решали</b> : processus, sans réponse trouvée.'),
  ('Transformer en futur perfectif : Мы решили задачу.', '<b>Мы решим задачу.</b> Nous résoudrons le problème.'),
  ('Dire en deux phrases ce que vous faites maintenant et ce que vous terminerez demain.', 'Exemple : <b>Сейчас я читаю текст. Завтра я прочитаю его до конца.</b>')]),
'deplacements-lieux': (
 'Se repérer dans le lycée',
 '<p lang="ru">В понедельник мы идём из класса в кабинет химии. Потом мы идём в библиотеку, где читаем книги. Во вторник мы едем на автобусе в музей. Обычно мы ходим в лицей пешком.</p><p>Identifiez le départ, la destination et le moyen de transport. Les formulations décrivent un trajet scolaire, pas une activité de laboratoire.</p>',
 ['<b>кабинет химии</b> : salle de chimie.', '<b>музей</b> : musée.', '<b>пешком</b> : à pied.'],
 [('В тексте: Откуда ученики идут в кабинет химии?', '<b>Из класса.</b>'),
  ('Compléter : Мы возвращаемся из (музей).', '<b>из музея</b> (génitif).'),
  ('Donner un itinéraire en deux phrases de la classe vers la bibliothèque, puis indiquer un lieu statique.', 'Exemple : <b>Мы идём из класса в библиотеку. Сейчас мы в библиотеке.</b>')]),
'senegal-russie': (
 'Lire des données chiffrées et comparer',
 '<p lang="ru">В условном примере температура в Москве минус пять градусов, а в Дакаре плюс двадцать пять градусов. Разница — тридцать градусов. В таблице приведены данные за один день.</p><p>Exemple fictif d’une journée, valeurs inventées pour apprendre le lexique et la comparaison. <b>градус</b> : degré ; après пять et двадцать пять, génitif pluriel градусов.</p>' + comparison(),
 ['<b>градус</b> : degré.', '<b>разница</b> : différence.', '<b>таблица</b> : tableau.'],
 [('Какая температура в Дакаре, по примеру?', '<b>Плюс двадцать пять градусов.</b>'),
  ('Calculer l’écart illustré et exprimer le résultat en russe.', '25 − (−5) = 30. <b>Разница — тридцать градусов.</b>'),
  ('Comparer oralement les deux valeurs, puis préciser si elles permettent de décrire le climat.', '<b>В Дакаре теплее, чем в Москве.</b> Seulement dans cet exemple ; une mesure journalière ne décrit pas le climat.')]),
'pouchkine-matin-hiver': (
 'Décrire le temps et observer la nuance',
 '<p lang="ru">Утром на небе светит солнце. Вода в стакане холодная. После урока ученики записывают температуру. Они описывают погоду простыми словами: ясно, тепло, холодно.</p><p>Ce support original revient sur le champ lexical du poème en distinguant sentiment littéraire, observation et mesure. <b>На улице холодно</b> (il fait froid dehors) emploie le prédicatif холодно, différent de холодная вода (eau froide).</p>',
 ['<b>погода</b> : temps météorologique.', '<b>ясно</b> : le temps est clair.', '<b>холодная вода</b> : eau froide.'],
 [('Trouver l’adjectif qualifiant l’eau et le mettre au masculin avec воздух (air).', '<b>холодная</b> ; <b>холодный воздух</b>.'),
  ('Traduire : Le soleil brille, mais il fait froid dehors.', '<b>Светит солнце, но на улице холодно.</b>'),
  ('Comparer le support scolaire et le poème : lequel cherche surtout à suggérer une émotion ?', 'Le poème exprime une émotion et une atmosphère ; le support scolaire décrit surtout des observations. Dire par exemple : <b>В стихотворении — настроение, в тексте — наблюдения.</b>')]),
'gogol-manteau': (
 'Expression pratique : comparer deux objets',
 '<p lang="ru">У Мари есть старая куртка. Она хочет купить новую. В магазине первая куртка стоит десять тысяч франков КФА, а вторая — пятнадцать тысяч. Мари сравнивает цену и качество.</p><p>Support fictif indépendant du récit de Gogol. Il permet de réutiliser le vocabulaire du vêtement, les adjectifs et les nombres sans modifier l’histoire du personnage du Manteau.</p>' + table(['Предмет','Цена'],[['первая куртка','10 000 FCFA'],['вторая куртка','15 000 FCFA']]),
 ['<b>куртка</b> : veste.', '<b>цена</b> : prix.', '<b>качество</b> : qualité.'],
 [('Сколько стоит первая куртка?', '<b>Десять тысяч франков КФА.</b>'),
  ('Exprimer la comparaison : la deuxième veste est plus chère que la première.', '<b>Вторая куртка дороже первой.</b>'),
  ('En jeu de rôle au magasin, demander le prix puis dire que l’on compare les prix.', '<b>Сколько стоит эта куртка? Я сравниваю цены.</b>')]),
'tolstoi-fourmi-colombe': (
 'Observer et décrire un être vivant',
 '<p lang="ru">Ученики наблюдают за муравьями во дворе. Муравей несёт маленький кусочек пищи. Птица сидит на дереве. Ученики записывают только то, что видят.</p><p>Support fictif : distinguer description d’une observation et leçon morale de la fable. Наблюдать за + instrumental ; сидеть на + prépositionnel pour un lieu statique.</p>',
 ['<b>наблюдать за</b> : observer.', '<b>пища</b> : nourriture.', '<b>дерево</b> : arbre.'],
 [('Compléter : Мы наблюдаем за (муравьи).', '<b>за муравьями</b> (instrumental pluriel).'),
  ('Où se trouve l’oiseau ? Répondre en russe.', '<b>На дереве.</b>'),
  ('Écrire une phrase d’observation et une phrase distinguant la morale de la fable.', 'Exemple : <b>Муравей несёт пищу. В басне герои помогают друг другу.</b> La première décrit ; la seconde résume une relation morale dans le récit.')]),
'tchekhov-vanka': (
 'Écrire une demande dans un contexte scolaire',
 '<p lang="ru">Уважаемая Анна Ивановна! Я не понял задачу по математике. Пожалуйста, объясните второе задание. Спасибо за помощь! С уважением, Муса.</p><p>Message fictif : formule respectueuse pour une enseignante, demande à l’impératif pluriel de politesse, remerciement. Comparez Уважаемая… à Дорогой друг… et объясните à объясни.</p>',
 ['<b>объяснить</b> : expliquer.', '<b>по математике</b> : en mathématiques.', '<b>с уважением</b> : cordialement, formule respectueuse de clôture.'],
 [('К кому обращается Муса?', '<b>К Анне Ивановне.</b>'),
  ('Remplacer l’impératif familier de объяснить (объясни) par une forme de politesse.', '<b>объясните</b>.'),
  ('Rédiger trois lignes à un enseignant pour demander une explication d’un exercice.', 'Exemple : <b>Уважаемый Иван Петрович! Пожалуйста, объясните первое задание. Спасибо за помощь!</b>')]),
'blok-nuit-ville': (
 'Décrire la lumière : observation et impression',
 '<p lang="ru">На улице горит фонарь. Свет слабый. В комнате есть яркая лампа. Ученик читает книгу рядом с лампой. Он описывает то, что видит.</p><p>Le texte scolaire fictif décrit deux sources de lumière ; le poème de Blok suggère une impression. <b>яркий</b> (lumineux), <b>слабый</b> (faible), <b>тусклый</b> (terne) sont ici des adjectifs usuels, sans définition technique de la lumière.</p>',
 ['<b>яркий свет</b> : lumière vive.', '<b>слабый свет</b> : lumière faible.', '<b>лампа</b> : lampe.'],
 [('Quel adjectif qualifie la lampe dans le texte ? Quel est son genre ?', '<b>яркая</b>, féminin singulier, accordé à лампа.'),
  ('Compléter : Ученик читает книгу рядом с (лампа).', '<b>рядом с лампой</b> (instrumental).'),
  ('Donner une phrase d’observation et une phrase exprimant une impression personnelle.', 'Exemple : <b>В комнате горит лампа. Мне кажется, что свет приятный.</b> La seconde exprime une impression subjective.')]),
}

RUSSE_S2 = deepcopy(RUSSE)
for i, c in enumerate(RUSSE_S2, 1):
    label, body, vocab, ex = ADAPT[c['slug']]
    c['sous'] = f'Russe LV2 · Première S2 (option attestée IA Dakar 2025) · Transition {i}'
    c['source'] = SOURCAGE + c['source']
    c['retenir'].insert(0, 'Progression d’entraînement S2 : option documentée par l’IA Dakar 2024–2025. Programme national détaillé actuel non retrouvé ; travailler selon les indications du professeur.')
    if i >= 5:
        c['retenir'].append('Ce texte littéraire est proposé comme support culturel et linguistique ; il n’est pas attesté comme œuvre obligatoire de Première S2.')
    c['vocab'].extend(vocab)
    c['sections'].append((label + ' (support original S2)', body))
    c['methode'].append('Lire à voix haute un court passage, puis reformuler son sens en une ou deux phrases russes sans traduction mot à mot.')
    c['exercices'].extend(ex)
    c['extra_css'] += '.hero{background:linear-gradient(135deg,#78374e,#95566c)}'
assert len(RUSSE_S2) == len(ADAPT) == 9
assert all(len(x['exercices']) == 8 for x in RUSSE_S2)

from .premiere_classiques_russe_visuels import russe as visuels_russe
visuels_russe(RUSSE_S2)
