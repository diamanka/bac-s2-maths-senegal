# -*- coding: utf-8 -*-
"""Russe Première LV2 L’1/L2 : enrichissement des neuf ressources de transition.
Ne pas substituer au module de base dont dépend le parcours S2 séparé.
Programme national détaillé actuel de Première non retrouvé.
45 activités existantes conservées ; 36 nouvelles. Aucun texte littéraire nouveau
n'est attribué à un auteur : seuls les courts extraits historiques déjà sourcés
dans le module de base sont commentés ; les nouveaux supports sont originaux.
"""
from copy import deepcopy
from html import escape
from .modele import table, fig
from .premiere_russe import RUSSE as OLD

def path_map():
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" role="img" aria-label="Маршрут: дом, школа, библиотека. De la maison à l’école puis à la bibliothèque." font-family="system-ui,sans-serif"><rect width="360" height="180" rx="8" fill="#fff"/><path d="M83 85 H140 M218 85 H265" stroke="#64748b" stroke-width="3"/><path d="M132 79 L140 85 L132 91 M257 79 L265 85 L257 91" stroke="#64748b" stroke-width="3" fill="none"/><rect x="12" y="46" width="70" height="78" rx="8" fill="#e1efff" stroke="#315c89"/><text x="47" y="91" text-anchor="middle" fill="#163b66" font-size="15">дом</text><rect x="142" y="46" width="76" height="78" rx="8" fill="#eaf7eb" stroke="#39724c"/><text x="180" y="91" text-anchor="middle" fill="#245934" font-size="13">школа</text><rect x="266" y="46" width="88" height="78" rx="8" fill="#fff5df" stroke="#946013"/><text x="310" y="91" text-anchor="middle" fill="#63420e" font-size="11.5">библиотека</text><text x="113" y="25" text-anchor="middle" fill="#263951" font-size="12">из дома</text><text x="248" y="25" text-anchor="middle" fill="#263951" font-size="12">из школы</text><text x="180" y="153" text-anchor="middle" fill="#263951" font-size="13">куда? — в школу, в библиотеку</text></svg>', 'Trajet fictif : départ au génitif, destination à l’accusatif.')

ADD={
"six-cas":(
"Identifier les rôles dans une correspondance",
'<p lang="ru">Ава получает письмо от русской подруги. Она показывает письмо брату. Вместе они говорят о письме. Брат пишет ответ новой ручкой.</p><p>Le texte fictif met en jeu provenance, destinataire, thème et moyen. Dans la dernière phrase, <b>пишет новой ручкой</b> emploie l’instrumental sans с pour le moyen ; dans <b>пришёл с новой ручкой</b>, с новой ручкой marque l’objet emporté.</p>'
+table(["Question","Cas","Exemple"],[["от кого?","génitif","от подруги"],["кому?","datif","брату"],["о чём?","prépositionnel","о письме"],["чем?","instrumental","ручкой"]]),
[
("От кого Ава получает письмо? Кому она показывает его?", "От русской подруги; брату. Génitif après от, datif pour le destinataire."),
("Compléter : Я получил письмо от (новый друг). Я показал его (младшая сестра).", "Я получил письмо от <b>нового друга</b>. Я показал его <b>младшей сестре</b>."),
("Distinguer : Она пишет ручкой / Она пришла с ручкой. Expliquer le cas et sa construction.", "ручкой est instrumental sans préposition pour le moyen. с ручкой est instrumental avec с, ici objet emporté/accompagnant."),
("Écrire quatre phrases originales avec une lettre reçue, un destinataire, un sujet de conversation et un moyen d’écriture.", "Exemple : <b>Я получил письмо от друга. Я показал его сестре. Мы говорили о письме. Я написал ответ новой ручкой.</b>")
]),
"temps-aspect":(
"Raconter une lecture et sa préparation",
'<p lang="ru">В понедельник Марию интересовал рассказ. Она читала его весь вечер, но не дочитала. Во вторник она дочитала рассказ и написала короткий отзыв. Обычно она пишет отзывы после чтения. Завтра она будет читать другую книгу.</p><p>дочитать = terminer une lecture ; дочитывать = la mener progressivement jusqu’au bout, selon le contexte. L’opposition principale de la fiche reste читать / прочитать. Une durée n’interdit pas toute forme perfective : elle décrit le processus dans l’exemple avec читать, mais <i>прочитать за час</i> indique un résultat atteint en une heure.</p>'
+table(["Processus","Résultat"],[["читать весь вечер","прочитать за час"],["писать отзыв","написать отзыв"],["буду читать","прочитаю"]]),
[
("Когда Мария дочитала рассказ? Почему нельзя dire qu’elle l’a terminé lundi?", "Во вторник. В понедельник она читала рассказ, но не дочитала его."),
("Choisir : Она (читала / прочитала) книгу за два часа. Elle l’a achevée en deux heures.", "<b>прочитала</b> : résultat en un temps donné."),
("Raconter le même fait au masculin puis au pluriel : Она написала отзыв.", "Он <b>написал</b> отзыв. Они <b>написали</b> отзыв."),
("Produire quatre phrases avec un processus habituel, une lecture non achevée, un résultat achevé et un futur.", "Exemple : <b>Я часто читаю рассказы. Вчера я читал книгу, но не закончил её. Сегодня я прочитал книгу до конца. Завтра я буду читать новый рассказ.</b> (Pour une locutrice : читала, закончила, прочитала.)")
]),
"deplacements-lieux":(
"Décrire un trajet complet avec repère de direction",
path_map()+'<p lang="ru">Утром Лена выходит из дома и идёт в школу. После уроков она идёт из школы в библиотеку. В библиотеке она читает книгу. Обычно она ходит домой пешком, а сегодня едет домой на автобусе.</p><p>домой = vers chez soi (direction), дома = chez soi (lieu). Prépositions : из школы (provenance), в библиотеку (destination), в библиотеке (lieu).</p>',
[
("Куда Лена идёт после уроков? Откуда она идёт?", "<b>В библиотеку. Из школы.</b>"),
("Compléter : Сегодня я (иду / хожу) в библиотеку. Обычно я (иду / хожу) туда после уроков.", "<b>иду; хожу.</b> Trajet en cours puis habitude."),
("Compléter : Она возвращается (дома / домой), а сейчас она читает (в библиотеке / в библиотеку).", "<b>домой; в библиотеке.</b> Direction puis localisation."),
("En jeu de rôle, demander où une personne va, d’où elle revient et comment elle se déplace. Répondre par trois phrases.", "Exemple : <b>Куда ты идёшь? — В школу. Откуда ты возвращаешься? — Из библиотеки. Как ты едешь домой? — На автобусе.</b>")
]),
"senegal-russie":(
"Comparer deux établissements scolaires fictifs",
'<p lang="ru">В письме ученица из Дакара рассказывает о своём лицее, а её подруга из Москвы описывает свою школу. В обеих школах есть библиотека. В первом примере библиотека открыта утром, во втором — после уроков. Подруги понимают, что каждая школа может иметь своё расписание.</p>'
+table(["Пример","Библиотека"],[["Школа A","08:00–12:00"],["Школа B","14:00–17:00"]])
+'<p>Horaires inventés, sans lien avec des établissements réels. <i>в обеих школах</i> signifie dans les deux écoles ; <i>а</i> met en parallèle ; <i>но</i> marque un contraste. Rien dans ce texte ne permet de généraliser aux deux pays.</p>',
[
("Что есть в обеих школах? Чем отличаются расписания в примере?", "<b>В обеих школах есть библиотека.</b> В школе A библиотека открыта утром, в школе B — после уроков."),
("Compléter : В (обе школы) есть библиотека. У (две подруги) разные расписания.", "В <b>обеих школах</b> есть библиотека. У <b>двух подруг</b> разные расписания."),
("Traduire : Les horaires sont différents, mais les deux élèves aiment lire.", "<b>Расписания разные, но обе ученицы любят читать.</b>"),
("Écrire quatre phrases de comparaison sans généraliser à un pays : deux faits, un contraste et une limite.", "Exemple : <b>В школе A есть библиотека. В школе B тоже есть библиотека. В школе A она открыта утром, а в школе B — после уроков. Это пример, а не описание всех школ.</b>")
]),
"pouchkine-matin-hiver":(
"Lire à voix haute et justifier une impression",
'<p lang="ru">У́тро. Зимо́й на у́лице хо́лодно. Со́лнце све́тит. Ли́за смо́трит в окно́ и говори́т, что день прекра́сный.</p><p>Mini-texte original, accents toniques ajoutés pour entraîner la lecture (les accents ne s’écrivent pas habituellement). Le poème authentique et l’édition de 1830 restent les références données plus haut. Dans les deux vers de Pouchkine, les images du gel et du soleil créent un contraste ; le mot чудесный signale une appréciation positive. En comparaison, un texte descriptif ordinaire ne cherche pas nécessairement le même effet.</p>'
+table(["Nom","Adjectif"],[["день","чудесный"],["погода","чудесная"],["утро","чудесное"],["дни","чудесные"]]),
[
("Quel mot des deux vers authentiques justifie une impression positive? Le texte original ajouté est-il de Pouchkine?", "чудесный. Le texte ajouté est une composition pédagogique, non un poème de Pouchkine."),
("Accorder : (яркий) солнце ; (холодный) погода ; (прекрасный) день.", "<b>яркое солнце; холодная погода; прекрасный день.</b>"),
("Lire à voix haute : у́тро, зимо́й, окно́, прекра́сный. Indiquer les syllabes accentuées.", "у́-тро (у́), зи-мо́й (мо́й), ок-но́ (но́), пре-кра́с-ный (кра́с). Ne pas les prononcer toutes avec un accent sur la dernière syllabe."),
("Écrire quatre propositions de description originale : nature, lumière, impression, contraste. Ne pas attribuer ce texte à Pouchkine.", "Exemple : <b>Сегодня холодно. Светит яркое солнце. Мне нравится это утро. Вчера было пасмурно, а сегодня день прекрасный.</b>")
]),
"gogol-manteau":(
"Comprendre la valeur d’un objet dans un récit",
'<p lang="ru">В учебном пересказе чиновник долго собирал деньги на новую шинель. Сначала он думал о том, что зимой ему холодно. Когда он получил шинель, он был рад. Другой читатель считает, что этот предмет важен не только из-за холода, но и из-за положения героя в обществе.</p><p>Cette analyse originale ne reproduit pas un passage de Gogol. Le manteau a une fonction matérielle évidente ; son rôle social est une interprétation qu’il faut justifier. <i>из-за</i> exige le génitif : из-за холода. <i>не только…, но и…</i> relie deux raisons.</p>',
[
("Quel besoin matériel le manteau satisfait-il ? Distinguer cet élément et l’interprétation du lecteur.", "<b>Ему холодно зимой.</b> Le manteau protège du froid. Son rôle dans la reconnaissance sociale est une interprétation du lecteur."),
("Compléter le récit au passé : Он долго (собирать) деньги, потом (получить) шинель.", "Он долго <b>собирал</b> деньги, потом <b>получил</b> шинель."),
("Compléter : Герою трудно из-за (холод). Затем relier les deux motifs avec не только…, но и….", "Герою трудно из-за <b>холода</b>. Exemple : <b>Шинель важна не только из-за холода, но и из-за положения героя в обществе.</b>"),
("Écrire trois phrases de résumé et une phrase d’interprétation introduite par Я думаю, что…", "Exemple : <b>Акакий Акакиевич — чиновник. Он долго собирает деньги на шинель. Новая шинель ему нужна зимой. Я думаю, что шинель важна для него и как знак внимания к человеку.</b> (Dernière proposition : avis interprétatif.)")
]),
"tolstoi-fourmi-colombe":(
"Ordonner un récit, puis formuler sa morale",
'<p lang="ru">В учебном пересказе муравей попал в воду. Голубка увидела его и помогла ему. Потом муравей тоже помог голубке, когда она оказалась в опасности. Оба героя нуждались в помощи.</p><p>Ce nouveau résumé est original. Il ne faut pas le citer comme texte de Tolstoï. Employer le datif avec помочь : ему, ей, друг другу. <i>нуждаться в + prépositionnel</i> : нуждаться в помощи.</p>',
[
("Кто кому помогает сначала и потом? Répondre avec два verbes au passé.", "Сначала <b>голубка помогла муравью</b>, потом <b>муравей помог голубке</b>."),
("Compléter : Голубка помогла (он). Муравей помог (она). Они помогли (друг друг).", "<b>ему; ей; друг другу.</b> Ces compléments sont au datif."),
("Transformer la phrase en indiquant le féminin puis le pluriel : Он оказался в опасности.", "<b>Она оказалась в опасности. Они оказались в опасности.</b>"),
("Rédiger trois phrases de récit et une morale générale sans recopier l’extrait.", "Exemple : <b>Муравей попал в воду. Голубка помогла ему. Позже он помог ей. Нужно помогать друг другу, даже если мы очень разные.</b>")
]),
"tchekhov-vanka":(
"Lire une lettre : distinguer souhait et résultat",
'<p lang="ru">В учебном пересказе Ванька пишет дедушке. Он хочет, чтобы дедушка помог ему вернуться домой. Мальчик надеется, что письмо дойдёт до адресата. Но в этом кратком пересказе не сказано, получил ли дедушка письмо.</p><p>Cette reformulation originale n’ajoute pas de fin au support. <i>хотеть, чтобы + forme du passé</i> exprime ici le souhait concernant une autre personne ; <i>надеяться, что</i> introduit ce que l’on espère. <i>дойти до + génitif</i> : до адресата.</p>',
[
("Что Ванька хочет? Peut-on conclure, à partir de ce support seulement, que le grand-père a reçu la lettre?", "Он хочет, чтобы дедушка помог ему вернуться домой. Нет, в этом кратком пересказе об этом не сказано."),
("Compléter : Он хочет, чтобы дедушка (помочь) ему. Она хочет, чтобы подруга (написать) письмо.", "<b>помог; написала.</b> Après чтобы, les formes de passé s’accordent avec le sujet de la subordonnée ; elles n’expriment pas ici un fait passé avéré."),
("Mettre au datif : écrire à son grand-père, parler à son ami, demander de m’aider.", "<b>написать дедушке; говорить другу</b> (s’adresser à l’ami ; говорить с другом = converser avec) ; <b>попросить друга помочь мне</b>."),
("Rédiger une lettre fictive de quatre lignes : salutation, situation, demande polie, formule finale. Ne pas imiter le personnage ni raconter une expérience personnelle.", "Exemple : <b>Дорогая подруга! Я читаю новый рассказ и не понимаю одно слово. Пожалуйста, объясни мне это слово. Спасибо за помощь!</b>")
]),
"blok-nuit-ville":(
"Image poétique : décrire sans confondre observation et interprétation",
'<p lang="ru">Но́чью у́лица почти́ пуста́. У апте́ки гори́т фона́рь. Свет ту́склый. Прохо́жий стои́т неподалёку и смо́трит на у́лицу.</p><p>Ce mini-texte original décrit un décor ; il ne constitue pas un vers de Blok. Dans le court extrait authentique, l’énumération des noms et l’adjectif бессмысленный donnent une portée expressive. L’impression de monotonie est une interprétation appuyée sur ces procédés, pas un fait mesuré. Les accents indiqués servent uniquement à l’entraînement oral.</p>',
[
("Quels éléments du décor sont communs au mini-texte et aux deux vers de Blok? Citer trois noms russes.", "<b>улица, фонарь, аптека</b> (on peut aussi relever свет). Le mini-texte est une description originale."),
("Accorder : (тусклый) свет, (тёмный) улица, (тёмный) окно, (слабый) огни.", "<b>тусклый свет; тёмная улица; тёмное окно; слабые огни.</b>"),
("Lire : но́чью, фона́рь, апте́ка, ту́склый. Indiquer les syllabes accentuées et le son final doux de фонарь.", "но́-чью, фо-на́рь, ап-те́-ка, ту́с-клый. Le ь de фонарь marque la palatalisation de р ; il n’ajoute pas une syllabe."),
("Écrire une description de quatre phrases : deux observations, une impression personnelle et une comparaison avec la scène de Pouchkine.", "Exemple : <b>На улице темно. У аптеки горит фонарь. Мне кажется, что здесь тихо. У Пушкина светит солнце, а здесь свет тусклый.</b>")
]),
}

def enrich(old):
    c=deepcopy(old)
    title,body,activities=ADD[c["slug"]]
    c["sections"].append((title,body+'<p><small>Support de transition original, non officiel. Les extraits littéraires authentiques sont ceux déjà identifiés dans la fiche de base.</small></p>'))
    c["exercices"].extend(activities)
    c["sous"]+=" · 9 exercices corrigés"
    c["source"]+=" Enrichissement destiné aux L’1/L2 : entraînement linguistique original et commentaires des extraits de domaine public déjà sourcés, sans prétention au programme national détaillé."
    c["methode"].append("Lire un passage à voix haute, identifier l’accent tonique quand il est indiqué, puis répondre sans réciter. Justifier chaque interprétation littéraire par un mot ou un fait réellement présent, et distinguer le texte authentique de sa reformulation.")
    c["extra_css"]+=".box{overflow-wrap:break-word}.hero{background:linear-gradient(135deg,#78374e,#95566c)}"
    return c

RUSSE=[enrich(x) for x in OLD]
assert len(RUSSE)==len(ADD)==9
assert all(len(x["exercices"])==9 for x in RUSSE)

from .premiere_classiques_russe_visuels import russe as visuels_russe
visuels_russe(RUSSE)
