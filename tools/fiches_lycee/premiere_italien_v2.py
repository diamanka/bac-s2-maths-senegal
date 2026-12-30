# -*- coding: utf-8 -*-
"""Enrichissement Première italien : progression pédagogique non officielle.
Conserve les références du programme commun Première–Terminale, 11 slugs et
55 exercices historiques. Ajoute 44 activités et documents originaux.
"""
from copy import deepcopy
from html import escape
from .modele import table, fig
from .premiere_italien import ITA_PREM as OLD

def natality():
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" role="img" aria-label="Dati fittizi: tasso di natalità A otto per mille, B sei per mille" font-family="system-ui,sans-serif"><rect width="360" height="180" rx="8" fill="#fff"/><text x="180" y="21" text-anchor="middle" fill="#263951" font-weight="700" font-size="13">Nati vivi per 1 000 abitanti</text><path d="M75 41 V145 H325" fill="none" stroke="#64748b"/><rect x="75" y="52" width="200" height="30" fill="#286c4e"/><rect x="75" y="100" width="150" height="30" fill="#315c89"/><text x="68" y="71" text-anchor="end" fill="#263951" font-size="14">A</text><text x="68" y="119" text-anchor="end" fill="#263951" font-size="14">B</text><text x="282" y="72" fill="#263951" font-size="13">8‰</text><text x="232" y="120" fill="#263951" font-size="13">6‰</text><text x="75" y="162" text-anchor="middle" fill="#263951" font-size="12">0</text><text x="325" y="162" text-anchor="middle" fill="#263951" font-size="12">10</text></svg>', 'Données fictives, même année. Le taux de natalité ne mesure pas la fécondité moyenne par femme.')

ADD={
"italien-politica":(
"Comparer deux propositions scolaires",
'<p lang="it"><b>Gruppo A:</b> Vogliamo aprire la biblioteca un pomeriggio in più. Prima bisogna verificare la disponibilità degli adulti responsabili.</p><p lang="it"><b>Gruppo B:</b> Proponiamo di organizzare incontri di lettura nella biblioteca già aperta. Crediamo che sia utile iniziare con un piccolo progetto.</p><p>Il s’agit d’une simulation de conseil scolaire, pas d’élections nationales. Distinguer une proposition, ses conditions et un résultat vérifié. <i>So che</i> + indicatif pour ce qui est présenté comme connu ; <i>credo che</i> + subjonctif dans l’usage soigné.</p>',
[
("I due gruppi propongono la stessa cosa? Quale condizione rimane da verificare?", "No. A vuole ampliare l'orario, B organizzare incontri negli orari esistenti. A deve verificare la disponibilità degli adulti responsabili."),
("Completa: So che la biblioteca (essere) aperta oggi; credo che il progetto (essere) utile.", "è; sia. Indicativo per un fatto presentato come noto; congiuntivo per un’opinione."),
("Trasforma in una proposta prudente: Apriremo sicuramente la biblioteca il mercoledì.", "Esempio: Vorremmo aprire la biblioteca il mercoledì, se ci fosse la disponibilità necessaria."),
("Prepara un intervento di cinque frasi: proposta, motivo, condizione, confronto e conclusione.", "Propongo un incontro di lettura. Credo che sia utile per gli studenti. Prima dobbiamo verificare la disponibilità della sala. L’altro progetto potrebbe richiedere più tempo. Perciò inizierei con una prova.")
]),
"italien-scuola":(
"Comparer deux fiches d’orientation fictives",
table(["Percorso immaginario","Materie / attività","Informazione da verificare"],[["A","Lingue, matematica, storia","Orari dettagliati"],["B","Matematica, laboratorio, tecnologia","Condizioni di accesso"]])+
'<p lang="it">Luca ama la matematica, ma vorrebbe fare anche attività pratiche. Non sa ancora quali siano le condizioni di accesso al percorso B. Prima di scegliere vuole visitare entrambe le scuole.</p><p>Les parcours A et B sont inventés pour pratiquer la comparaison ; ils ne sont pas assimilables à des filières officielles italiennes ou sénégalaises. <i>Più… di</i> compare deux éléments ; <i>più… che</i> peut comparer deux qualités ou actions du même sujet.</p>',
[
("Quale percorso potrebbe interessare Luca? Perché non si può ancora concludere che sia la scelta migliore?", "B potrebbe interessargli per matematica e laboratorio, ma bisogna verificare l’accesso e considerare anche il percorso A."),
("Correggi: Il laboratorio è più grande che l’aula. Questo corso è più pratico di teorico.", "Il laboratorio è più grande dell’aula. Questo corso è più pratico che teorico."),
("Unisci: Luca visita un istituto. Nell’istituto ci sono laboratori. Poi usa che con una frase nuova.", "Luca visita un istituto in cui ci sono laboratori. Esempio: Luca preferisce il percorso che comprende attività pratiche."),
("Scrivi una raccomandazione di quattro o cinque frasi, con due criteri e una domanda da verificare.", "Il percorso B offre attività di laboratorio. Tuttavia, Luca dovrebbe confrontare anche le materie del percorso A. È importante verificare gli orari. Quali sono le condizioni di accesso? Dopo aver raccolto le informazioni, Luca potrà scegliere.")
]),
"italien-lavoro":(
"Lire une annonce et préparer un CV fictif",
'<p lang="it"><b>Annuncio immaginario:</b> Laboratorio scolastico di informatica, il sabato mattina. Si richiedono interesse per il lavoro in gruppo e disponibilità. Per partecipare, presentare una breve scheda e chiedere conferma dell’orario.</p>'
+table(["Scheda fittizia","Informazioni"],[["Nome","S. Diop"],["Studi","Scuola secondaria (in corso)"],["Competenze","Informatica di base, italiano"],["Disponibilità","Sabato mattina"]])
+'<p>Une demande formalise la motivation et les renseignements nécessaires. Ne communique aucune donnée personnelle réelle ici. Le conditionnel <i>vorrei, potrebbe</i> permet une demande polie ; <i>Lei</i> emploie la 3e personne du singulier.</p>',
[
("La scheda risponde alle richieste? Quale informazione bisogna ancora confermare?", "Indica competenze e disponibilità al sabato; occorre confermare l’orario preciso e l’organizzazione del gruppo."),
("Trasforma in una domanda cortese al responsabile: Dimmi l’orario e spiegami le condizioni.", "Potrebbe dirmi l’orario e spiegarmi le condizioni?"),
("Completa: Ogni settimana (frequentare, io) il laboratorio; ieri (seguire, io) un corso; domani (chiedere, io) informazioni.", "frequentavo; ho seguito; chiederò."),
("Redigi un’e-mail di candidatura: oggetto, saluto, motivazione, una competenza, disponibilità e domanda.", "Oggetto: Laboratorio di informatica. Gentile responsabile, vorrei partecipare al laboratorio. Ho conoscenze informatiche di base e mi interessa il lavoro di gruppo. Sono disponibile il sabato mattina. Potrebbe confermarmi l’orario? La ringrazio. Cordiali saluti, S. Diop.")
]),
"italien-relazioni-abbigliamento":(
"Décrire une tenue selon la situation",
'<p lang="it">Per una visita a piedi, Bianca preferisce scarpe comode e una giacca leggera. Paolo porta una camicia chiara e pantaloni scuri. Nel gruppo tutti rispettano le indicazioni della scuola, ma scelgono colori diversi. Nessuno dovrebbe giudicare una persona soltanto dal suo abbigliamento.</p>'
+table(["Singolare","Plurale"],[["una giacca leggera","due giacche leggere"],["una camicia chiara","due camicie chiare"],["un abito elegante","due abiti eleganti"],["quell’abito","quegli abiti"]])
+'<p>Les adjectifs en <i>-o</i> changent genre et nombre ; ceux en <i>-e</i> ont une forme au singulier et une forme en <i>-i</i> au pluriel. La tenue décrite dépend de la situation et des préférences individuelles.</p>',
[
("Perché Bianca sceglie scarpe comode? È possibile dedurre dal testo quale stile sia migliore?", "La visita si svolge a piedi. Non si può dedurre quale stile sia migliore: le preferenze sono diverse."),
("Metti al plurale: questa giacca leggera; quell’abito elegante; la mia camicia bianca.", "queste giacche leggere; quegli abiti eleganti; le mie camicie bianche."),
("Correggi: La gente aspettano e Bianca porta due camicia chiare.", "La gente aspetta e Bianca porta due camicie chiare."),
("Descrivi in cinque frasi due scelte di abbigliamento per una visita. Giustifica entrambe senza giudicare le persone.", "Porterei scarpe comode perché cammineremo molto. Sceglierei anche una giacca leggera. Un’altra persona potrebbe preferire una camicia. I colori possono essere diversi. L’importante è rispettare le indicazioni della scuola e sentirsi a proprio agio.")
]),
"italien-donne":(
"Analyser une information et proposer une action",
'<p lang="it">Una classe confronta due locandine di un club scientifico immaginario. La prima dice che tutti gli studenti possono iscriversi. La seconda indica che la riunione si svolge in un orario in cui alcuni studenti hanno altre attività. La classe propone di chiedere a tutti se un altro orario sarebbe più accessibile.</p><p>Le principe d’égalité de l’article 3 de la Constitution italienne reste la référence indiquée en bas de fiche. Les affiches sont inventées : elles servent à distinguer égalité annoncée et conditions concrètes, sans prétendre établir des statistiques sur les femmes ou les hommes.</p>',
[
("L’accesso è formalmente aperto? Quale ostacolo pratico potrebbe esistere?", "Sì, tutti possono iscriversi. L’orario potrebbe impedire ad alcuni di partecipare."),
("Completa: Benché l’attività (essere) aperta a tutti, bisogna verificare l’orario. È importante che tutti (potere) partecipare.", "sia; possano."),
("Riformula una generalizzazione: Tutte le ragazze preferiscono le stesse professioni.", "Non tutte le ragazze hanno gli stessi interessi; le preferenze e le competenze variano da persona a persona."),
("Scrivi cinque frasi con principio, ostacolo, esempio, concessione e proposta.", "Tutti dovrebbero avere accesso alle informazioni. Un orario può essere difficile per alcuni studenti. Per esempio, una riunione può coincidere con un’altra attività. Benché l’iscrizione sia aperta a tutti, conviene verificare l’accessibilità. Proporrei un breve questionario.")
]),
"italien-salute-natalita":(
"Lire un indicateur fictif et distinguer statistique et choix individuel",
table(["Paese immaginario","Nati vivi in un anno","Popolazione media"],[["A","80","10 000"],["B","120","20 000"]])+natality()+
'<p lang="it">Gli studenti confrontano il numero di nati vivi con la popolazione media. Il paese B ha più nascite in totale, ma il tasso è più basso. Questi dati non spiegano le scelte individuali.</p><p>Définition statistique ISTAT déjà référencée. Les valeurs sont fictives. L’exercice ne demande aucune donnée personnelle ni conseil médical ; les questions personnelles relèvent de professionnels qualifiés.</p>',
[
("Calcola i due tassi e confrontali. Quale paese ha più nascite in totale?", "A: 80/10 000 × 1 000 = 8‰; B: 120/20 000 × 1 000 = 6‰. B ha più nascite in totale, ma A ha un tasso maggiore."),
("Completa: B ha (più/meno) nati vivi in totale, ma un tasso (più/meno) alto di A.", "più; meno."),
("Perché non possiamo dedurre dal grafico il numero medio di figli per donna né le scelte personali?", "Il denominatore è la popolazione media, non il numero di donne né una misura della fecondità. I dati sono aggregati e non descrivono le situazioni personali."),
("Scrivi quattro frasi per presentare i dati e una loro limitazione, senza fare raccomandazioni mediche.", "A ha un tasso di otto per mille. B ha un tasso di sei per mille. Tuttavia, B ha più nati vivi in totale e una popolazione più grande in questo esempio. I dati inventati non descrivono le scelte individuali.")
]),
"italien-cinema-cultura":(
"Comparer deux critiques fictives",
'<p lang="it"><b>Recensione A:</b> Il film immaginario racconta di due amici che cercano un libro perduto. Mi sono piaciuti i dialoghi perché erano divertenti.</p><p lang="it"><b>Recensione B:</b> La storia era interessante, ma mi è sembrata un po’ lenta. Mi è piaciuta soprattutto la scena iniziale.</p><p>Le résumé répond à la question <i>Che cosa racconta il film?</i> et la critique à <i>Che cosa ne pensi e perché?</i> Avec piacere au passato prossimo, le participe s’accorde avec le sujet qui plaît.</p>',
[
("Le recensioni sono opposte in tutti gli aspetti? Indica un elemento dell’opinione di ciascuna.", "No. A apprezza i dialoghi divertenti; B trova la storia interessante ma il ritmo lento."),
("Completa: Mi (essere) piaciuta la scena; mi (essere) piaciuti i dialoghi; mi sono piaciute le (scena).", "è; sono; scene."),
("Scegli: Ieri (andare, noi) al cinema. La sala (essere) piccola e i personaggi (sembrare) simpatici.", "siamo andati/andate; era; sembravano."),
("Redigi una recensione di cinque frasi: titolo immaginario, genere, trama breve, opinione motivata e raccomandazione.", "Il film immaginario Un libro perduto è una commedia. Due amici cercano un libro. Mi sono piaciuti i dialoghi perché erano vivaci. Alcune scene erano lente. Lo consiglierei a chi ama le storie di amicizia.")
]),
"italien-sport-giochi":(
"Expliquer une règle et vérifier sa clarté",
'<p lang="it">Il club propone un gioco immaginario con due gruppi. Ogni partecipante deve rispondere a una domanda a turno. Una studentessa propone di leggere le istruzioni ad alta voce prima di iniziare. Un altro studente chiede che le domande siano chiare e che tutti possano intervenire.</p>'
+table(["Tu","Voi","Lei"],[["ascolta","ascoltate","ascolti"],["non correre","non correte","non corra"],["dimmi","ditemi","mi dica"]])
+'<p>L’impératif varie selon le destinataire. Pour un groupe : <i>ascoltate</i> ; pour une seule personne vouvoyée : <i>ascolti</i>. Avec <i>tu</i>, l’ordre négatif se construit normalement avec <i>non + infinitif</i>.</p>',
[
("Perché la studentessa propone di leggere le istruzioni ad alta voce? La risposta è esplicita o inferita?", "Probabilmente per rendere le istruzioni chiare a tutti. È un’inferenza sostenuta dal fatto che il gruppo vuole domande chiare e partecipazione."),
("Trasforma per voi e Lei: Ascolta e non correre.", "Ascoltate e non correte. Ascolti e non corra."),
("Trasforma in richiesta cortese: Dimmi le regole del gioco.", "Mi dica le regole del gioco, per favore; oppure: Potrebbe dirmi le regole del gioco?"),
("In coppia, spiegate un gioco inventato e chiedete un chiarimento. Indicate scopo, turno e regola comune.", "A: Lo scopo è rispondere alle domande. Aspettate il vostro turno. B: Quando posso intervenire? A: Dopo il partecipante precedente. Rispettiamo la stessa regola per tutti.")
]),
"italien-valori":(
"Décrire une expérience culturelle sans généraliser",
'<p lang="it">Durante uno scambio scolastico, Ada racconta che a volte prepara un dolce con la nonna. Karim dice che nella sua famiglia si raccontano spesso storie la domenica. Lucia osserva che non tutti i suoi amici hanno le stesse abitudini. I tre decidono di raccogliere esempi diversi in un quaderno.</p><p>Les quantificateurs <i>alcuni</i>, <i>molti</i>, <i>non tutti</i>, <i>nessuno</i> modifient la portée d’une affirmation. <i>Non tutti partecipano</i> ne signifie pas <i>nessuno partecipa</i>. Les exemples sont fictifs, pas des descriptions nationales.</p>',
[
("Quali abitudini vengono descritte? Il testo permette di attribuirle a tutti gli abitanti di un paese?", "Ada prepara un dolce con la nonna; Karim racconta storie in famiglia. No, sono esempi individuali."),
("Spiega la differenza: Non tutti partecipano. Nessuno partecipa.", "Non tutti partecipano significa che almeno una persona non partecipa (non sappiamo se partecipi qualcuno); nessuno partecipa significa zero partecipanti."),
("Riformula evitando una generalizzazione: Gli italiani fanno sempre la stessa cosa durante il fine settimana.", "Alcune persone hanno abitudini simili durante il fine settimana, ma non tutti fanno le stesse cose."),
("Simula un’intervista: due domande aperte, una risposta e una conclusione rispettosa.", "A: Quale attività apprezzi nel fine settimana? Con chi la fai di solito? B: A volte leggo con un amico. A: Grazie. La tua risposta descrive una preferenza personale, non quella di tutte le persone.")
]),
"italien-informazione":(
"Script oral : annonce provisoire et information vérifiée",
'<p lang="it">Buongiorno! La redazione scolastica informa che il club di lettura prevede una mostra di illustrazioni giovedì. In un primo messaggio era indicata la sala A. Il nuovo avviso propone la sala B, ma la scelta definitiva sarà confermata domani. L’ingresso è previsto gratuito. Controllate il prossimo avviso.</p><p>Faire lire le script deux fois par un camarade ; première écoute : thème ; seconde écoute : jour, lieu, gratuité et éléments à confirmer. Ce n’est pas un enregistrement ni un bulletin réel.</p>',
[
("Qual è la notizia principale? Che cosa non è ancora definitivo?", "Il club prevede una mostra giovedì. La sala definitiva non è ancora confermata."),
("Passa al discorso indiretto con verbo introduttivo al passato: Ha detto: «Confermeremo la sala domani».", "Ha detto che avrebbero confermato la sala il giorno dopo. Le futur dans le passé s’exprime ici au conditionnel composé."),
("Distingui previsione e fatto verificato: L’ingresso è previsto gratuito. La sala B è già confermata.", "La prima è una previsione; la seconda sarebbe un fatto verificato, ma non è sostenuto dal testo."),
("Scrivi e leggi un annuncio radiofonico di cinque frasi con luogo, data, informazione provvisoria e invito alla verifica.", "Buongiorno! Venerdì è previsto un incontro di lettura. L’incontro si terrà probabilmente nella biblioteca. L’orario definitivo sarà confermato domani. Controllate l’avviso della scuola.")
]),
"italien-grammaire-dialogue":(
"Corriger un courriel et choisir le registre",
'<p lang="it">Gentile professoressa, ieri un compagno mi ha detto che avrebbe preparato il materiale oggi. Glielo consegneremo domani, se sarà disponibile. Potrebbe indicarmi l’orario? La ringrazio. Cordiali saluti, Ada.</p>'
+table(["Forma","Esempio"],[["Futuro nel passato","Disse che sarebbe venuto."],["Due pronomi","Do il quaderno a Maria → glielo do"],["Tu / Lei","Dimmi / Mi dica"],["Collettivo","La gente aspetta"]])
+'<p>Au futur dans le passé, le conditionnel composé exprime un événement futur par rapport à une parole passée. Dans <i>glielo</i>, <i>glie-</i> représente le destinataire, <i>-lo</i> l’objet direct. Les pronoms de politesse à la 3e personne peuvent s’écrire avec majuscule, mais ce n’est pas obligatoire.</p>',
[
("Quale informazione resta da ottenere? Quale forma indica un futuro rispetto a ieri?", "L’orario della consegna. Avrebbe preparato esprime un futuro rispetto alle parole del compagno di ieri."),
("Trasforma: Maria disse: «Domani verrò». Poi sostituisci i complementi: Porto i libri a Maria.", "Maria disse che sarebbe venuta il giorno dopo. Glieli porto."),
("Correggi spiegando le forme: Gentile professoressa, dimmi l’orario. La gente parlano. Mi disse che verrà il giorno dopo (passato narrativo).", "Mi dica l’orario / Potrebbe dirmi l’orario? La gente parla (singolare standard). Mi disse che sarebbe venuta il giorno dopo, se il soggetto è la professoressa; sarebbe venuto se maschile."),
("Redigi un messaggio formale di cinque frasi per chiedere chiarimenti, riportando un impegno precedente e una domanda cortese.", "Gentile professore, ieri mi ha detto che avrebbe spiegato il progetto oggi. Ho letto il documento, ma ho una domanda. Potrebbe indicarmi un momento disponibile? La ringrazio per il Suo tempo. Cordiali saluti, Ada.")
]),
}
def enrich(old):
    c=deepcopy(old)
    title,body,activities=ADD[c["slug"]]
    c["sections"].append((title,body+'<p><small>Support pédagogique original : situations, annonces et données d’entraînement fictives.</small></p>'))
    c["exercices"].extend((f'<span lang="it">{escape(q)}</span>',f'<p lang="it">{escape(a)}</p>') for q,a in activities)
    c["sous"]=c["sous"].replace("5 exercices corrigés","9 exercices corrigés")
    c["source"]+=" Enrichissement : activité communicative et grammaire en contexte. La répartition par dossiers reste une proposition pédagogique, non un découpage officiel de Première."
    c["methode"].append("Pour une réponse développée, justifie ton interprétation par un indice du support, puis donne un exemple. À l’oral, reformule sans réciter et adapte le registre à ton interlocuteur.")
    c["extra_css"]+=".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}"
    return c
ITA_PREM=[enrich(x) for x in OLD]
ITA_L=ITA_PREM
ITA_S=ITA_PREM
assert len(ITA_PREM)==11 and len(ADD)==11
assert all(len(x["exercices"])==9 for x in ITA_PREM)
