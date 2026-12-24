# -*- coding: utf-8 -*-
"""Enrichissement de Première allemand, parcours GC et régulier séparés.
12 fiches, 60 exercices conservés, 48 nouveaux.
Les repères académiques PHARES du module de base sont conservés sans prétention
à un programme national exhaustif. Les supports et situations sont fictifs.
"""
from copy import deepcopy
from html import escape
from .modele import table, fig
from .premiere_allemand import ALL_GC as OLD_GC, ALL_REG as OLD_REG

def map_school():
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200" role="img" aria-label="Plan fictif : Haltestelle à gauche, Park au centre, Schule en haut à droite. Route par le bas puis tourner à gauche vers l’école." font-family="system-ui,sans-serif"><rect width="360" height="200" rx="8" fill="#fff"/><path d="M25 151 H290 V52" stroke="#64748b" stroke-width="24" fill="none" stroke-linecap="round"/><rect x="14" y="105" width="100" height="30" rx="5" fill="#e1efff" stroke="#315c89"/><text x="64" y="124" text-anchor="middle" fill="#163b66" font-size="12">Haltestelle</text><rect x="132" y="72" width="95" height="55" rx="10" fill="#eaf7eb" stroke="#39724c"/><text x="179" y="103" text-anchor="middle" fill="#245934" font-size="14">Park</text><rect x="247" y="14" width="86" height="37" rx="5" fill="#fff5df" stroke="#946013"/><text x="290" y="37" text-anchor="middle" fill="#63420e" font-size="14">Schule</text><path d="M64 151 H290 V54" stroke="#b53a32" stroke-width="4" fill="none" stroke-linejoin="round"/><path d="M284 64 L290 54 L296 64" stroke="#b53a32" stroke-width="4" fill="none"/><text x="178" y="181" text-anchor="middle" font-size="12" fill="#263951">geradeaus → dann links</text></svg>', 'Plan imaginaire, sans échelle. Départ face à droite, puis rotation à gauche vers l’école.')
ADDITIONS = {
"allemand-gc-familie-gesundheit": (
"Se saluer, demander comment va un camarade",
'<p lang="de">Moussa: Guten Morgen, Eva! Wie geht es dir?<br>Eva: Danke, gut. Und dir?<br>Moussa: Mir geht es gut. Hilfst du mir mit den deutschen Wörtern?<br>Eva: Ja, gern. Ich zeige dir mein Heft.</p>'
+table(["Nominativ","Akkusativ","Dativ"],[["ich","mich","mir"],["du","dich","dir"],["er","ihn","ihm"],["sie (elle)","sie","ihr"]])
+'<p>À l’oral : dans la prononciation standard, <i>ich</i> se termine par [ç], tandis que <i>ach</i> se termine par [x]. Lis <i>ich, mich, nicht</i>, puis <i>ach, nach</i>, sans transformer ch en k. Le verbe <i>helfen</i> exige le datif, <i>besuchen</i> l’accusatif. Dans <i>Ich zeige dir mein Heft</i>, <i>dir</i> est le destinataire et <i>mein Heft</i> l’objet montré.</p>',
[
("Wer bittet um Hilfe? Wobei? Begründe mit dem Dialog.","Moussa. Er fragt: „Hilfst du mir mit den deutschen Wörtern?“"),
("Ersetze die Namen: Eva hilft Moussa. Moussa besucht Eva.", "Sie hilft ihm. Er besucht sie. Helfen verlangt Dativ, besuchen Akkusativ."),
("Korrigiere: Ich wasche mich die Hände. Ich helfe meinen Bruder.", "Ich wasche mir die Hände. Ich helfe meinem Bruder. Mir et meinem Bruder sont au datif."),
("Spielt den Dialog ohne Text: begrüßt euch, fragt nach dem Befinden, bittet um Hilfe und bedankt euch.", "Muster: Guten Morgen! Wie geht es dir? — Gut, danke. Kannst du mir helfen? — Ja, gern. — Vielen Dank!")
]),
"allemand-gc-stadt-land": (
"Se déplacer dans deux situations scolaires",
'<p lang="de">Amina wohnt in einem Dorf. Sie fährt morgens mit dem Bus zur Schule. Paul wohnt neben der Schule und geht zu Fuß. Nach dem Unterricht gehen beide in die Bibliothek. Heute regnet es, deshalb bleiben sie dort bis vier Uhr.</p>'
+table(["Wo?","Wohin?"],[["im Park","in den Park"],["in der Schule","in die Schule"],["auf dem Land","aufs Land"]])
+'<p>Pour les prépositions mixtes, le datif marque une localisation et l’accusatif un changement de destination. Un mouvement peut rester localisé : <i>Ich laufe im Park</i>, je cours à l’intérieur du parc.</p>',
[
("Warum bleiben die beiden bis vier Uhr in der Bibliothek?", "Weil es heute regnet. Le texte donne la cause avec deshalb."),
("Ergänze die Artikel: Paul läuft in ___ Park (lokaler Ort). Dann geht er in ___ Schule.", "dem (im Park); die. Le premier indique où il court, le second sa destination."),
("Formuliere eine Möglichkeit und eine Notwendigkeit: Amina, Bus; Paul, zu Fuß.", "Amina muss beispielsweise mit dem Bus fahren, wenn es keine andere Verbindung gibt. Paul kann zu Fuß gehen. Le texte ne prouve pas qu’Amina n’a aucune autre possibilité."),
("Vergleicht mündlich zwei Schulwege: mindestens zwei Unterschiede und einen Vorteil je Weg.", "Muster: Paul wohnt näher an der Schule als Amina. Amina fährt mit dem Bus, Paul geht zu Fuß. Paul braucht kein Verkehrsmittel. Amina kann unterwegs lesen.")
]),
"allemand-gc-reise": (
"Lire une invitation et compléter une préparation fictive",
'<p lang="de">Liebe Sara, am Samstag macht unser Deutschclub einen Ausflug ins Museum. Wir treffen uns um neun Uhr vor der Schule. Bring bitte einen kleinen Rucksack mit. Sag mir bis Donnerstag Bescheid! Viele Grüße, Anna.</p>'
+table(["Plan","Status"],[["Einladung lesen","erledigt"],["Rucksack packen","erledigt"],["Antwort schreiben","noch nicht"]])
+table(["Anmeldung (fiktiv)","Eintrag"],[["Name","Sara M."],["Treffpunkt","…"],["Uhrzeit","…"],["Teilnahme","Ja / Nein (ankreuzen)"]])
+'<p>Le Perfekt sépare auxiliaire et participe II : <i>Ich habe den Rucksack gepackt</i>. Avec beaucoup de verbes exprimant un déplacement sans complément direct, on emploie <i>sein</i> : <i>Ich bin zur Schule gegangen</i>.</p>',
[
("Wann und wo treffen sich die Jugendlichen? Bis wann soll Sara antworten?", "Am Samstag um neun Uhr vor der Schule. Sie soll bis Donnerstag antworten. Im Anmeldeformular: Treffpunkt vor der Schule; Uhrzeit 09:00; Teilnahme je nach Antwort."),
("Schreibe anhand der Tabelle zwei Perfekt-Sätze und einen Satz über die noch offene Aufgabe.", "Sara hat die Einladung gelesen und den Rucksack gepackt. Sie hat noch keine Antwort geschrieben."),
("Ergänze: Ich nehme d___ klein___ Rucksack. Er ist leicht___ als die große Tasche.", "den kleinen; leichter. Accusatif masculin avec article défini ; comparatif en -er."),
("Antworte auf die Einladung: bedanke dich, bestätige oder sage ab und stelle eine Frage.", "Liebe Anna, vielen Dank für die Einladung! Ich komme gern mit. Ich habe schon meinen Rucksack gepackt. Wie lange bleiben wir im Museum? Viele Grüße, Sara.")
]),
"allemand-gc-ankunft-email": (
"Lire un plan et expliquer un itinéraire",
map_school()+'<p lang="de">Max: Du bist an der Haltestelle. Geh geradeaus bis zur Ecke und dann nach links. Die Schule, die du am Ende der Straße siehst, liegt neben dem Park. Ich werde am Eingang warten.</p><p>Le présent est naturel avec un repère de temps futur ; <i>werden + infinitif</i> permet de marquer un projet. La relative <i>die du siehst</i> reprend Schule, objet de sehen, accusatif féminin.</p>',
[
("Wo wartet Max? Nenne die beiden Anweisungen auf dem Plan.", "Am Eingang der Schule. Geradeaus bis zur Ecke, dann nach links."),
("Verbinde: Das ist die Schule. Du siehst die Schule am Ende der Straße.", "Das ist die Schule, die du am Ende der Straße siehst."),
("Schreibe im Futur I und erkläre die Position des Infinitivs: Ich hole dich am Eingang ab.", "Ich werde dich am Eingang abholen. Abholen steht am Ende; le préfixe ab- reste attaché à l’infinitif."),
("Schreibe eine E-Mail mit Betreff, Begrüßung, Treffpunkt, Weg und Rückfrage (vier bis fünf Sätze).", "Betreff: Unser Treffen. Liebe Sara, ich warte morgen am Eingang der Schule. Geh von der Haltestelle geradeaus und dann nach links. Wirst du um neun Uhr da sein? Viele Grüße, Max.")
]),
"allemand-gc-familienalltag": (
"Dialogue familial : demander et transmettre un objet",
'<p lang="de">Eva: Kannst du mir bitte das Salz geben?<br>Ben: Natürlich, ich gebe es dir. Möchtest du auch das Brot?<br>Eva: Ja, danke. Gib es bitte auch unserer Schwester.<br>Ben: Gern. Gestern hatten wir kein Brot, heute haben wir genug.</p>'
+table(["Nomen + Nomen","Pronomen + Nomen","Pronomen + Pronomen"],[["der Schwester das Brot","ihr das Brot","es ihr"]])
+'<p>Deux pronoms non accentués : accusatif avant datif. Le génitif indique une relation : <i>der Teller des Bruders</i>, <i>das Glas der Schwester</i>. Ces choix de place ne sont pas des règles absolues d’ordre pour toutes les phrases allemandes.</p>',
[
("Welche zwei Dinge werden im Dialog genannt? Was war gestern anders?", "Salz und Brot. Gestern hatten sie kein Brot."),
("Ersetze in Ich gebe meiner Schwester das Brot zuerst den Dativ, dann beide Objekte.", "Ich gebe ihr das Brot. Ich gebe es ihr."),
("Forme den Genitiv: der Teller (der Bruder); die Bücher (die Kinder); das Glas (die Schwester).", "der Teller des Bruders; die Bücher der Kinder; das Glas der Schwester."),
("Spielt einen kurzen Dialog am Tisch: Bitte, Antwort mit zwei Pronomen, Dank und ein Satz über gestern.", "A: Kannst du mir das Glas geben? B: Ja, ich gebe es dir. A: Danke! Gestern hatte ich kein Glas auf dem Tisch.")
]),
"allemand-gc-jugend-legende": (
"Un court récit et une responsabilité collective",
'<p lang="de">Ein Junge fand auf dem Schulhof ein Heft. Er wusste nicht, wem es gehörte. Seine Freundin, mit der er jeden Tag lernte, schlug vor, es im Sekretariat abzugeben. Sie gingen dorthin, damit das Heft zurückgegeben werden konnte. Später freute sich ein Schüler, weil er sein Heft wiederhatte.</p><p><i>um…zu</i> exprime le but lorsque le sujet implicite de l’infinitif est celui de la principale ; <i>damit</i> admet aussi des sujets différents. Une relative avec préposition conserve le cas exigé par celle-ci.</p>',
[
("Wem gehört das Heft am Anfang? Kann man es schon wissen? Begründe.", "Der Junge weiß es nicht. Der Text sagt am Anfang nicht, wem das Heft gehört."),
("Verbinde: Er lernt jeden Tag mit seiner Freundin. Die Freundin hilft ihm.", "Die Freundin, mit der er jeden Tag lernt, hilft ihm."),
("Verbinde mit um…zu und mit damit: Sie gehen ins Sekretariat. Sie wollen das Heft abgeben. Ein Schüler soll es zurückbekommen.", "Sie gehen ins Sekretariat, um das Heft abzugeben. Sie gehen ins Sekretariat, damit ein Schüler es zurückbekommt."),
("Erzähle die Geschichte in vier Präteritum-Sätzen und ergänze eine allgemeine Meinung.", "Ein Junge fand ein Heft. Er wusste nicht, wem es gehörte. Er ging mit seiner Freundin ins Sekretariat. Ein Schüler bekam sein Heft zurück. Ich finde gegenseitige Hilfe wichtig.")
]),
"allemand-reg-revision-grammaire": (
"Relire un compte rendu scolaire",
'<p lang="de">Die Redaktion hat den Bericht gestern geschrieben. Heute werden die Quellen überprüft. Die Lehrerin fragt, ob alle Namen richtig geschrieben sind. Die Schülerinnen und Schüler versuchen, unklare Wörter zu erklären. Wenn der Bericht fertig ist, wird er veröffentlicht.</p>'
+table(["Aktiv","Vorgangspassiv"],[["Die Redaktion prüft den Bericht.","Der Bericht wird geprüft."],["Die Redaktion hat den Bericht geprüft.","Der Bericht ist geprüft worden."]])
+'<p>Au passif d’action, le complément accusatif actif peut devenir sujet nominatif ; le complément datif reste au datif. <i>Den Schülern wird geholfen.</i> (passif impersonnel). Attention à <i>worden</i> au Perfekt du passif, différent de <i>geworden</i> (devenir).</p>',
[
("Welche Arbeit ist schon erledigt, welche steht noch an? Begründe mit den Verbformen.", "Der Bericht ist schon geschrieben, aber die Quellen werden heute noch überprüft und unklare Wörter müssen erklärt werden."),
("Bilde das Vorgangspassiv im Präsens und Perfekt: Die Redaktion überprüft die Quellen.", "Die Quellen werden überprüft. Die Quellen sind überprüft worden."),
("Verbinde: Die Lehrerin fragt. Sind alle Quellen genannt? Dann: Wir beginnen. Der Bericht ist fertig.", "Die Lehrerin fragt, ob alle Quellen genannt sind. Wenn der Bericht fertig ist, beginnen wir."),
("Korrigiere und begründe: Die Schüler versuchen, sie können den Artikel zu lesen. Der Bericht ist geprüft geworden.", "Die Schüler versuchen, den Artikel zu lesen; oder: Sie können den Artikel lesen. Der Bericht ist geprüft worden. Nach Modalverb kein zu, im Perfekt des Vorgangspassivs worden.")
]),
"allemand-reg-theater": (
"Lire un programme de répétition et faire un retour",
'<p lang="de">Am Mittwoch probt die Gruppe einen selbst geschriebenen Dialog. Die wartenden Schüler beobachten die spielenden Schauspieler. Nach der Probe bewerten sie die gesprochenen Sätze und die verwendeten Requisiten. Die angekommenen Gäste dürfen später Fragen stellen.</p>'
+table(["Relativsatz","Partizip als Adjektiv"],[["Die Schüler, die warten","die wartenden Schüler"],["Die Sätze, die gesprochen wurden","die gesprochenen Sätze"],["Die Gäste, die angekommen sind","die angekommenen Gäste"]])
+'<p>Le participe I peut remplacer une relative active exprimant un procès. Le participe II est souvent résultat ou valeur passive avec un verbe transitif. <i>angekommen</i> est une forme de résultat active, pas un passif. Les deux participes adjectivaux se déclinent.</p>',
[
("Warum schauen die wartenden Schüler zu? Formuliere eine plausible Antwort und kennzeichne sie als Vermutung.", "Vielleicht sollen sie die Probe beobachten und später Rückmeldung geben. Der Text nennt die Beobachtung, aber keinen ausdrücklichen Grund."),
("Forme Partizipien: ein Schüler, der wartet; ein Text, der geschrieben wurde; eine Gruppe, die singt.", "ein wartender Schüler; ein geschriebener Text; eine singende Gruppe."),
("Erkläre, weshalb die angekommenen Gäste kein Passiv bezeichnen.", "Ankommen ist hier intransitiv und das Partizip bezeichnet das Ergebnis der Ankunft. Die Gäste sind angekommen."),
("Entwirf eine Ankündigung und eine Rückmeldung zu einer erfundenen Theaterprobe, mit zwei korrekt deklinierten Partizipien.", "Ankündigung: Am Mittwoch proben wir ein selbst geschriebenes Stück. Rückmeldung: Die spielenden Schüler sprachen deutlich. Die verwendeten Requisiten passten zur Handlung.")
]),
"allemand-reg-freundschaft": (
"Interview : relancer, comparer, nuancer",
'<p lang="de">Reporterin: Was macht eine gute Freundschaft für dich aus?<br>Ida: Ich finde, man sollte einander zuhören, auch wenn man nicht derselben Meinung ist.<br>Karim: Für mich ist außerdem wichtig, dass man gemeinsam etwas unternimmt. Aber gemeinsame Interessen sind keine Pflicht.<br>Reporterin: Könnt ihr ein Beispiel nennen?</p><p><i>aber</i>, <i>denn</i> et <i>sondern</i> coordonnent des principales. <i>obwohl</i> et <i>weil</i> ouvrent des subordonnées de verbe final. Pour nuancer : <i>Meiner Meinung nach…; Einerseits…, andererseits…; Das hängt davon ab, ob…</i>.</p>',
[
("Welche Werte sind Ida und Karim wichtig? Was behaupten sie nicht?", "Ida schätzt Zuhören, Karim gemeinsame Aktivitäten. Sie behaupten nicht, dass Freunde immer dieselbe Meinung oder dieselben Interessen haben müssen."),
("Verbinde mit denn und danach mit weil: Ida hört zu. Sie möchte andere verstehen.", "Ida hört zu, denn sie möchte andere verstehen. Ida hört zu, weil sie andere verstehen möchte."),
("Ergänze eine geeignete Konjunktion und begründe: Sie haben keine gleichen Interessen, ___ sie verstehen sich gut.", "aber. Es besteht ein Gegensatz, keine Korrektur eines verneinten Ausdrucks wie bei sondern."),
("Führt ein kurzes Interview mit zwei offenen Fragen, einer Nachfrage und einer Zusammenfassung. Keine privaten Erlebnisse erforderlich.", "Muster: Was ist dir bei einer Freundschaft wichtig? Warum? Kannst du ein allgemeines Beispiel nennen? — Mir ist Respekt wichtig. — Zusammenfassend: Du findest, dass Zuhören und Respekt wichtiger als gleiche Interessen sind.")
]),
"allemand-reg-schule-presse-konflikt": (
"Rédiger un article équilibré",
'<p lang="de"><b>Notiz:</b> Zwei Gruppen haben für eine Aufgabe unterschiedliche Abgabefristen notiert. Eine Gruppe sagt, sie habe die neue Frist nicht gehört. Die andere hält die alte Frist für fair. Die Lehrkraft erklärt, die Frist werde gemeinsam geklärt.</p><p>Ces paroles sont fictives. Un article doit distinguer information observable et déclaration rapportée : <i>Die erste Gruppe sagt, dass sie die Frist nicht gehört hat.</i> Pour proposer : <i>Man könnte die Frist schriftlich bestätigen.</i> Les formes <i>habe</i>, <i>werde</i> du texte sont ici introduites seulement comme formes de discours rapporté à reconnaître, pas comme chapitre obligatoire supplémentaire.</p>',
[
("Was ist im Text sicher? Welche zwei Angaben sind unterschiedliche Sichtweisen?", "Sicher ist, dass zwei Fristen notiert wurden. Eine Gruppe sagt, sie habe die neue Frist nicht gehört; die andere findet die alte Frist fair."),
("Verbinde: Die Gruppe hat die alte Frist notiert. Die Redakteurin spricht mit der Gruppe.", "Die Gruppe, mit der die Redakteurin spricht, hat die alte Frist notiert."),
("Formuliere zwei höfliche Lösungen mit könnten und wäre.", "Wir könnten die Frist gemeinsam schriftlich festhalten. Es wäre sinnvoll, alle Gruppen rechtzeitig zu informieren."),
("Schreibe einen kurzen Artikel mit Überschrift, zwei neutralen Angaben und einem Lösungsvorschlag. Nenne keine realen Namen.", "Unterschiedliche Fristen für eine Gruppenarbeit. Zwei Gruppen haben verschiedene Termine notiert. Nach Angaben einer Gruppe war die Änderung unklar. Die Lehrkraft möchte die Frist gemeinsam klären. Die Klasse könnte den Termin schriftlich bestätigen.")
]),
"allemand-reg-lesen-filme": (
"Faire un résumé sans inventer la fin",
'<p lang="de">Ein Jugendlicher erhielt eine Nachricht, in der nur ein Ort und eine Uhrzeit standen. Er ging zur alten Bibliothek. Dort wartete eine Freundin mit einer Kiste voller Bücher. Es war schon spät. Beide brachten die Bücher in einen Leseraum. Warum die Freundin die Nachricht ohne Erklärung geschrieben hatte, erfuhr er erst am nächsten Tag.</p><p><i>Es war schon spät</i> est une tournure impersonnelle ; <i>Das Buch liegt dort. Es ist alt</i> reprend un nom neutre. Un résumé restitue les événements explicitement donnés, pas ce que le lecteur imagine.</p>',
[
("Was steht in der Nachricht? Was erfahren die Leser am Ende des Textes noch nicht?", "Ein Ort und eine Uhrzeit. Der genaue Grund für die Nachricht ohne Erklärung bleibt offen."),
("Notiere drei Präteritum-Verben aus dem Text und bilde die Infinitive.", "erhielt → erhalten; ging → gehen; wartete → warten; auch brachten → bringen."),
("Bestimme es: Es war spät. Das Buch ist neu. Es liegt auf dem Tisch.", "Dans la première phrase, es est impersonnel. Dans la troisième, es reprend das Buch."),
("Schreibe eine Zusammenfassung in vier Sätzen und eine Empfehlung, ohne das offene Ende zu erfinden.", "Ein Jugendlicher bekam eine geheimnisvolle Nachricht. Er ging zur Bibliothek und traf dort eine Freundin mit Büchern. Beide brachten die Bücher in einen Leseraum. Der Grund für die Nachricht blieb zunächst unbekannt. Ich würde den Text empfehlen, weil er neugierig macht.")
]),
"allemand-reg-werbung-konsum": (
"Analyser une annonce fictive et vérifier les informations",
'<p lang="de"><b>Anzeige A:</b> „Die beste Schultasche für alle!“ Keine weiteren Informationen.</p><p lang="de"><b>Anzeige B:</b> „Blaue Schultasche, zwei Fächer, 600 Gramm.“</p>'
+table(["Behauptung","Prüfbare Angabe"],[["die beste Tasche","unklar: Maßstab fehlt"],["zwei Fächer","zählbar"],["600 Gramm","messbar"]])
+'<p>Une annonce peut contenir faits vérifiables, jugements et affirmations non étayées. <i>um…zu</i> indique le but avec sujet commun ; <i>damit</i> permet un autre sujet. Avec <i>ohne…zu</i> ou <i>statt…zu</i>, l’infinitif décrit une action absente ou remplacée.</p>',
[
("Welche Anzeige enthält überprüfbare Angaben? Welche Aussage bleibt unbegründet?", "B nennt zwei Fächer und 600 Gramm. A behauptet, die Tasche sei die beste, nennt aber keinen Maßstab."),
("Ergänze: ein leicht___ Rucksack; mit einem leicht___ Rucksack; zwei leicht___ Taschen.", "leichter; leichten; leichte. Les terminaisons dépendent de l’article, du cas, du genre et du nombre."),
("Verbinde: Ich lese die Angaben. Ich möchte das Gewicht vergleichen. Ich zeige sie meiner Freundin. Sie soll die Anzeige beurteilen können.", "Ich lese die Angaben, um das Gewicht zu vergleichen. Ich zeige sie meiner Freundin, damit sie die Anzeige beurteilen kann."),
("Schreibe eine kurze kritische Stellungnahme: zwei überprüfbare Angaben, eine fehlende Information und ein Rat mit statt…zu.", "B nennt zwei Fächer und ein Gewicht von 600 Gramm. Die Haltbarkeit bleibt unklar. A begründet die Aussage „die beste Tasche“ nicht. Statt nur auf Werbung zu hören, sollte man die Angaben prüfen.")
]),
}

def enrich(base):
    item=deepcopy(base)
    title,body,activities=ADDITIONS[item["slug"]]
    item["sections"].append((title,body+'<p><small>Support original fictif, proposé pour l’entraînement de ce parcours.</small></p>'))
    item["exercices"].extend((f'<span lang="de">{escape(q)}</span>',f'<p lang="de">{escape(a)}</p>') for q,a in activities)
    item["sous"]=item["sous"].replace("5 exercices corrigés","9 exercices corrigés")
    item["source"]+=" Enrichissement pédagogique : documents fictifs, exercices de compréhension, interaction et expression, non présentés comme une liste nationale officielle."
    item["methode"].append("Pour une réponse développée, relève un indice précis, distingue information et interprétation, puis formule une phrase complète. À l’oral, reformule le document sans le réciter.")
    item["extra_css"]+=".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}"
    return item

ALL_GC=[enrich(x) for x in OLD_GC]
ALL_REG=[enrich(x) for x in OLD_REG]
ALL_PREM=ALL_GC+ALL_REG
ALL_L=ALL_PREM
ALL_S=ALL_PREM
assert len(ALL_GC)==len(ALL_REG)==6 and len(ADDITIONS)==12
assert all(len(x["exercices"])==9 for x in ALL_PREM)
