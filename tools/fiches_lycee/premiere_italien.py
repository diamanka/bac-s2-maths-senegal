# -*- coding: utf-8 -*-
"""Italien Première : progression pédagogique originale pour L et S ayant choisi
cette langue. Thèmes et compétences de la Commission nationale d’italien (IGEN),
document public reproduit en ligne, section commune Première–Terminale p. 7;
les révisions grammaticales sont mises en situation, et le découpage ci-dessous
n'est pas une liste officielle propre à Première."""
from html import escape
from .modele import fig, dt, hl

SRC = ('Source de programme : République du Sénégal, Ministère de l’Éducation nationale, IGEN, '
       'Commission nationale d’italien, <a href="https://fr.readkong.com/page/programme-d-italien-8752959">'
       'Programme d’italien (copie publique transcrite sur un site tiers)</a>, '
       'p. 7 : compétences et contenus de Première–Terminale ; p. 8 : remarques méthodologiques ; '
       'p. 9–10 : crédits horaires proposés et évaluation. '
       'Le document est commun aux deux classes, prévoit le rappel grammatical à partir de textes et ne fixe pas de leçons exhaustives : '
       'cette progression de Première est une proposition de révision, non officielle. '
       'Date et éventuelle actualisation nationale ultérieure non confirmées. '
       'Pour les élèves de L1, L2 et S2 ayant choisi l’italien, en adaptant la progression au professeur et au temps disponible. '
       'Textes et exercices pédagogiques originaux, non recopiés d’une annale.')
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#b4e8cc}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")
D = [
dict(id="politica", title="Politica, istituzioni e cittadinanza", ico="🏛️",
focus="Parlement, élections, partis et expression d’opinion",
ret=["Identifier les grandes institutions de la République italienne sans confondre Parlement et Gouvernement.","Comprendre un court document sur la vie électorale et distinguer information et opinion.","Employer l’indicatif pour les faits présentés comme établis et le subjonctif dans des tournures d’opinion étudiées."],
voc=["la Repubblica — la république","il Parlamento — le Parlement","la Camera — la Chambre","il Senato — le Sénat","il partito — le parti","il voto — le vote"],
context="L’Italie est une république parlementaire. Le Parlement comprend la Chambre des députés et le Sénat de la République (Constitution, art. 55). Les partis politiques présentent des programmes ; pour comparer ces programmes ou les règles électorales à une date donnée, il faut consulter des documents institutionnels datés, sans supposer que ces règles restent toujours identiques.",
source="https://www.senato.it/istituzione/la-costituzione/parte-ii/titolo-i/sezione-i/articolo-55", slabel="Sénat de la République, article 55 de la Constitution",
rule="<i>So che</i> introduce souvent un fait à l’indicatif : <i>So che il Parlamento comprende due Camere</i>. <i>Penso che</i> et <i>credo che</i> sont généralement suivis du subjonctif en italien soigné : <i>Penso che sia importante informarsi</i>. <i>Bisogna che tutti ascoltino.</i>",
text="In una scuola italiana, gli studenti organizzano una simulazione di elezioni per il consiglio scolastico. Tre gruppi presentano idee diverse: migliorare la biblioteca, organizzare attività sportive o curare il giardino. La professoressa ricorda che una proposta va confrontata con le risorse disponibili. Marco pensa che sia importante ascoltare tutti. Anna vuole conoscere i programmi prima di scegliere.",
graph=[("Informarsi","Leggere le proposte"),("Confrontare","Idee e risorse"),("Partecipare","Scelta responsabile")],
method="En lisant une proposition politique, identifie le document, la date, l’auteur, le but et les arguments. Ne présente pas une promesse comme un résultat déjà obtenu.",
ex=[("Quante proposte presentano i gruppi? Nomina due esempi.","Tre. Per esempio, migliorare la biblioteca e organizzare attività sportive."),("Quali sono le due Camere del Parlamento italiano?","La Camera dei deputati e il Senato della Repubblica."),("Completa: Penso che ___ (essere) utile leggere i programmi.","sia."),("Completa: So che gli studenti ___ (organizzare) una simulazione.","organizzano."),("Esprimi una proposta scolastica e una ragione in tre frasi.","Esempio: Vorrei migliorare la biblioteca. Penso che tutti debbano poter studiare. Prima di decidere, confronterei i costi.")]),
dict(id="scuola", title="La scuola e il sistema educativo", ico="🏫",
focus="Parcours éducatifs, comparatifs et relatifs",
ret=["Connaître les grandes catégories du second cycle scolaire italien : lycées, instituts techniques et professionnels.","Comparer des formations sans prétendre que le système italien est identique à celui du Sénégal.","Employer les comparatifs, les pronoms relatifs et des expressions de préférence."],
voc=["il liceo — le lycée","l’istituto tecnico — l’institut technique","l’istituto professionale — l’institut professionnel","l’orientamento — l’orientation","la materia — la matière","il percorso — le parcours"],
context="La documentation du ministère italien distingue la formation secondaire supérieure générale, technique et professionnelle, ainsi que des parcours de formation professionnelle spécifiques. Les appellations et durées exactes peuvent varier selon les parcours : les catégories n’équivalent pas directement aux séries sénégalaises.",
source="https://www.mim.gov.it/documents/9081911/0/La%2BBussola.pdf/f33c86a0-5249-ad13-12ac-373163beabd0?t=1746714913167#page=6", slabel="Ministère italien de l’Instruction, La Bussola, p.6",
rule="<i>Più… di</i> : <i>Il laboratorio è più grande dell’aula</i>. <i>Più… che</i> lorsqu’on compare deux qualités ou actions : <i>È più pratico che teorico</i>. Relatif <i>che</i> sujet ou objet : <i>La materia che preferisco</i> ; <i>in cui</i> après préposition : <i>La scuola in cui studio</i>.",
text="Luca sta scegliendo il suo percorso scolastico. Gli interessano sia la matematica sia le attività di laboratorio. Visita un liceo e un istituto tecnico, incontra gli insegnanti e legge gli orari delle materie. Sua sorella gli consiglia di scegliere il percorso che corrisponde ai suoi interessi, senza giudicare una scuola soltanto dal nome.",
graph=[("Interessi","Che cosa mi piace?"),("Percorsi","Informazioni e visite"),("Scelta","Obiettivi personali")],
method="Pour comparer deux parcours, utilise les mêmes critères (matières, activités, poursuite d’études) et explique un choix personnel.",
ex=[("Quali due percorsi visita Luca?","Un liceo e un istituto tecnico."),("Completa: Il laboratorio è più luminoso ___ corridoio.","del."),("Completa: Il percorso ___ Luca sceglie gli interessa.","che."),("Unisci: Studio in una scuola. La scuola ha un laboratorio.","La scuola in cui studio ha un laboratorio."),("Presenta in tre frasi i criteri che useresti per scegliere un percorso.","Esempio: Leggerei gli orari delle materie. Sceglierei la scuola che risponde ai miei interessi. Vorrei anche visitare i laboratori.")]),
dict(id="lavoro", title="Orientamento, formazione e lavoro", ico="🧰",
focus="Projets, expériences, conditionnel de politesse et futur",
ret=["Présenter ses compétences et ses objectifs dans une situation d’orientation ou de candidature.","Utiliser les temps du passé pour une expérience terminée et le futur pour un projet.","Employer le conditionnel et le vouvoiement italien Lei dans une demande polie."],
voc=["il lavoro — le travail","il tirocinio — le stage","la competenza — la compétence","il colloquio — l’entretien","la candidatura — la candidature","l’esperienza — l’expérience"],
context="Le passage de l’école au monde du travail est un thème du programme. La situation ci-dessous est imaginaire : elle permet de travailler un entretien ou une demande d’information sans prétendre à une règle générale de recrutement.",
rule="<i>Ho seguito un corso l’anno scorso.</i> (passato prossimo) ; <i>Frequentavo un laboratorio ogni settimana</i> (imperfetto). <i>Studierò la lingua</i> (futuro). <i>Vorrei avere informazioni</i>, <i>Potrebbe indicarmi l’orario?</i> sont des demandes polies.",
text="Sara ha frequentato un breve corso di informatica l’anno scorso. Adesso vorrebbe conoscere un’azienda che propone tirocini scolastici. Scrive un messaggio per chiedere informazioni sulle attività, sugli orari e sulle competenze richieste. Durante il colloquio spiega ciò che sa fare e ciò che vuole imparare. Non inventa esperienze: presenta un progetto realistico.",
graph=[("Esperienza","Che cosa ho imparato?"),("Progetto","Che cosa vorrei fare?"),("Colloquio","Risposte ed esempi")],
method="Une candidature comporte une salutation, une demande précise, une compétence ou expérience réelle, un remerciement et une formule finale.",
ex=[("Quale corso ha frequentato Sara?","Un breve corso di informatica."),("Coniuga al futuro: L'anno prossimo io ___ (cercare) un tirocinio.","cercherò."),("Trasforma in una richiesta cortese: Dammi informazioni.","Potrebbe darmi informazioni? / Vorrei avere informazioni."),("Completa: Quando ero a scuola, ___ (frequentare) il laboratorio ogni settimana.","frequentavo."),("Scrivi un breve messaggio per chiedere informazioni su un tirocinio immaginario.","Esempio: Gentile responsabile, vorrei ricevere informazioni sui tirocini. Mi interessa il lavoro di gruppo. Potrebbe indicarmi gli orari? La ringrazio. Cordiali saluti.")]),
dict(id="relazioni-abbigliamento", title="Rapporti sociali e abbigliamento", ico="👕",
focus="Relations, habillement, description et accords",
ret=["Décrire les habitudes vestimentaires d’une personne dans une situation donnée.","Employer les adjectifs qualificatifs, les possessifs et les démonstratifs avec le bon accord.","Distinguer une convention sociale locale d’un stéréotype sur toute une société."],
voc=["l’abbigliamento — l’habillement","la giacca — la veste","i pantaloni — le pantalon (italien : pluriel)","la camicia — la chemise","l’occasione — l’occasion","il rispetto — le respect"],
context="La façon de s’habiller peut dépendre de la météo, du travail, de l’occasion, du budget ou des préférences. Les usages italiens et sénégalais sont divers : la fiche ne fixe pas une tenue « typique » ni une façon unique de se présenter.",
rule="Adjectif : <i>una camicia bianca, due camicie bianche; un vestito elegante, due vestiti eleganti</i>. Démonstratif : <i>questa giacca, quegli abiti</i>. Possessif : <i>la mia camicia, i miei pantaloni</i>. Nom collectif : <i>la gente aspetta</i>, accord singulier standard.",
text="Giulia prepara una valigia per una visita scolastica. Sceglie una giacca leggera, due camicie chiare e un paio di scarpe comode. Il suo amico porta vestiti diversi perché preferisce altri colori. I due discutono delle regole della visita. Si rendono conto che l’abbigliamento può cambiare secondo l’occasione, ma il rispetto degli altri non dipende dal prezzo di un abito.",
graph=[("Occasione","Scuola, famiglia, lavoro"),("Scelta","Comfort e situazione"),("Rispetto","Niente stereotipi")],
method="Décris une tenue avec deux adjectifs et une justification, sans attribuer des qualités personnelles à la seule apparence.",
ex=[("Quali scarpe sceglie Giulia?","Un paio di scarpe comode."),("Metti al plurale: una camicia bianca.","Due camicie bianche (ou le camicie bianche, selon le contexte)."),("Completa con il possessivo: ___ (io) pantaloni sono comodi.","I miei."),("Correggi: La gente aspettano.","La gente aspetta."),("Descrivi un abbigliamento adatto a una visita scolastica e spiega perché.","Esempio: Indosserei una camicia leggera e pantaloni comodi. Porterei anche scarpe adatte a camminare. Sceglierei abiti in cui mi sento bene.")]),
dict(id="donne", title="Il ruolo delle donne e l’uguaglianza", ico="⚖️",
focus="Égalité, vie sociale, concession et argumentation",
ret=["Comprendre une question de participation des femmes et des hommes à la vie sociale.","Distinguer un principe juridique d’égalité des situations effectivement observées.","Exprimer comparaison, concession et proposition avec des exemples concrets."],
voc=["l’uguaglianza — l’égalité","la partecipazione — la participation","il diritto — le droit","l’opportunità — l’occasion / possibilité","la responsabilità — la responsabilité","la discriminazione — la discrimination"],
context="L’article 3 de la Constitution italienne proclame l’égalité des citoyens devant la loi sans distinction de sexe, notamment. Ce principe ne permet pas de déduire à lui seul que toutes les situations vécues sont identiques. Une discussion argumentée parle de faits, de droits et d’obstacles, sans réduire les femmes ou les hommes à des rôles supposés naturels.",
source="https://www.senato.it/istituzione/la-costituzione/principi-fondamentali/articolo-3", slabel="Sénat italien, article 3 de la Constitution",
rule="<i>Anche se</i> peut introduire une concession factuelle : <i>Anche se il tempo è poco, partecipiamo</i>. <i>Benché</i> demande le subjonctif : <i>Benché sia difficile, cerchiamo una soluzione</i>. <i>È importante che tutti abbiano le stesse opportunità.</i>",
text="In una scuola, alcuni alunni preparano una mostra sulle professioni. Notano che i manifesti mostrano poche donne in certi mestieri e pochi uomini in altri. Decidono di aggiungere testimonianze immaginarie più varie e di spiegare che le competenze non dipendono dal genere. Una compagna propone di presentare le difficoltà senza generalizzare. Tutti partecipano alla revisione.",
graph=[("Diritto","Pari dignità"),("Ostacolo","Esaminare i fatti"),("Azione","Proposte inclusive")],
method="Pour argumenter, formule le principe, donne un exemple précis et suggère une action réalisable. Évite les généralisations et distingue données et opinions.",
ex=[("Che cosa notano gli alunni nei manifesti?","Poche donne in certi mestieri e pochi uomini in altri."),("Completa: Benché ___ (essere) difficile, cerchiamo una soluzione.","sia."),("Completa: È importante che gli studenti ___ (avere) accesso alle informazioni.","abbiano."),("Vero o falso: il principio di uguaglianza dimostra che non esistono ostacoli concreti. Giustifica.","Falso. Un principio giuridico non descrive da solo tutte le situazioni vissute."),("Scrivi quattro frasi a favore delle pari opportunità a scuola.","Esempio: Tutti dovrebbero poter scegliere le attività. La scuola può offrire informazioni a ciascuno. Anche se esistono ostacoli, possiamo discuterne. È importante ascoltare gli studenti.")]),
dict(id="salute-natalita", title="Salute, educazione e natalità", ico="💬",
focus="Éducation à la santé, respect, données démographiques",
ret=["Comprendre le vocabulaire d’éducation à la santé et de respect mutuel sans transformer une fiche linguistique en consultation médicale.","Distinguer données de population, choix personnels et sources fiables.","Calculer un taux de natalité fictif exprimé pour 1 000 habitants et expliquer son unité."],
voc=["la natalità — la natalité","la salute — la santé","la prevenzione — la prévention","il consenso — le consentement","la contraccezione — la contraception","la fonte affidabile — la source fiable"],
context="Le programme mentionne la contraception, l’éducation sexuelle et la natalité. Ici ces notions sont traitées comme vocabulaire et compétences de lecture, dans un cadre scolaire adapté à l’âge : la contraception vise à éviter une grossesse non prévue ; le consentement libre et le respect sont essentiels. Une question individuelle relève d’un professionnel qualifié. Selon la définition d’ISTAT, le taux de natalité se calcule par les naissances vivantes annuelles divisées par la population moyenne, puis multipliées par 1 000. Ce taux n’est pas le nombre moyen d’enfants par femme.",
source="https://www.istat.it/it/files/2014/06/Indicatori-demografici.pdf#page=13", slabel="ISTAT, définition du taux de natalité (p.13)",
extra_link="https://www.who.int/news-room/fact-sheets/detail/comprehensive-sexuality-education",
extra_label="OMS, informations de santé et éducation adaptées à l’âge",
rule="<i>Ci sono 80 nati vivi in una popolazione media di 10 000 abitanti:</i> 8 per mille (8‰), dati inventati. Pour demander une information : <i>Dove posso trovare informazioni affidabili? A chi posso rivolgermi?</i> ; <i>È utile verificare la fonte.</i>",
text="Una classe legge una scheda demografica inventata. Nel paese A ci sono 80 nati vivi in un anno e la popolazione media è di 10 000 abitanti. Gli studenti calcolano il tasso di natalità e discutono la differenza tra un dato collettivo e una situazione individuale. L’insegnante ricorda che le informazioni sulla salute devono provenire da fonti affidabili e rispettare la riservatezza di ogni persona.",
graph=[("80 nati vivi","Dati inventati"),("10 000 abitanti","Popolazione media"),("8 per mille","80 / 10 000 × 1 000")],
method="Pour un document chiffré, relève la période, le numérateur et le dénominateur, calcule le taux, puis indique ce que le document ne permet pas de savoir.",
ex=[("Qual è il numero di nati vivi nel testo?","80 in un anno, dato inventato."),("Calcola il tasso di natalità per mille.","80 / 10 000 × 1 000 = 8‰."),("Il risultato di 8‰ è un numero medio di figli per donna?","No. Sono otto nati vivi per mille abitanti nella popolazione considerata."),("Formula una domanda cortese a un professionista della salute.","Esempio: Potrebbe indicarmi dove trovare informazioni affidabili?"),("Scrivi tre frasi che spiegano l’importanza di controllare una fonte di informazione.","Esempio: Una fonte deve essere identificabile. Le informazioni devono essere corrette e comprensibili. Per domande personali è meglio rivolgersi a un professionista qualificato.")]),
dict(id="cinema-cultura", title="Cinema, cultura e tempo libero", ico="🎬",
focus="Lecture critique, impressions, récit et temps du passé",
ret=["Comprendre une annonce, une présentation de film ou un avis culturel.","Distinguer résumé de l’intrigue, jugement du spectateur et information sur l’œuvre.","Utiliser passato prossimo et imperfetto pour raconter une sortie culturelle."],
voc=["il film — le film","il regista — le réalisateur","la mostra — l’exposition","il personaggio — le personnage","la trama — l’intrigue","la recensione — l’article critique"],
context="Le cinéma, les arts et les loisirs sont des thèmes de civilisation. Une critique utile ne révèle pas inutilement la fin d’un film, distingue ce que raconte l’œuvre et la réaction du spectateur. Le texte de la fiche porte sur un film imaginaire.",
rule="<i>Ieri ho visto un film</i> : action terminée. <i>La sala era piena</i> : description. <i>Mi è piaciuta la storia / Mi sono piaciuti i personaggi</i> : accord avec le sujet de piacere au passato prossimo.",
text="Ieri Elena è andata al cinema con due amici. La sala era piccola ma accogliente. Il film raccontava la storia inventata di una ragazza che cerca un luogo tranquillo per studiare. A Elena sono piaciuti i dialoghi, mentre un amico ha trovato il ritmo un po’ lento. Dopo la proiezione, tutti hanno discusso le scene e le impressioni, senza raccontare il finale ai compagni.",
graph=[("Titolo e genere","Informazioni di base"),("Trama","Riassunto breve"),("Opinione","Giudizio motivato")],
method="Rédige une critique en trois étapes : titre et genre, résumé sans divulgâcher, avis personnel motivé avec au moins un exemple.",
ex=[("Con chi è andata Elena al cinema?","Con due amici."),("Qual è il giudizio dell’amico sul ritmo?","Lo ha trovato un po’ lento."),("Completa: La sala ___ (essere) piccola; ieri noi ___ (andare) al cinema.","era; siamo andati/andate selon le groupe."),("Completa: Mi ___ piaciuti i dialoghi (essere, passato prossimo).","sono."),("Scrivi una breve recensione di un film immaginario senza raccontare il finale.","Esempio: Il film è una commedia ambientata in una scuola. I personaggi cercano una soluzione a un problema. Mi sono piaciuti i dialoghi perché erano divertenti. Consiglierei il film ai miei amici.")]),
dict(id="sport-giochi", title="Sport, giochi e regole condivise", ico="🏀",
focus="Règles, impératif, obligation et préférence",
ret=["Décrire une activité sportive ou un jeu collectif et comprendre ses règles.","Expliquer une obligation ou une interdiction de façon simple.","Employer impératif direct, invitation et impératif de politesse avec Lei."],
voc=["la squadra — l’équipe","la regola — la règle","il gioco — le jeu","la partita — le match","il turno — le tour","l’arbitro — l’arbitre"],
context="Le sport et les jeux font partie des contenus de loisirs du programme. Les règles d’une activité varient selon le jeu, le cadre et le niveau ; la fiche présente une organisation imaginaire, pas un règlement sportif officiel.",
rule="<i>Ascolta!</i> (tu) ; <i>Ascoltate!</i> (voi) ; <i>Non correre!</i> (tu négatif). Avec Lei : <i>Entri, per favore; non entri ancora.</i> Obligation : <i>Bisogna rispettare le regole; dobbiamo ascoltare l’arbitro.</i>",
text="Nel cortile, due squadre partecipano a un gioco inventato. Ogni gruppo decide un ordine di passaggio. Prima dell’attività, l’insegnante spiega: «Ascoltate le regole e rispettate il turno». Una studentessa preferisce organizzare il punteggio e un compagno vuole giocare. Dopo la partita, tutti discutono se le regole sono state chiare e se ciascuno ha avuto la possibilità di partecipare.",
graph=[("Prima","Capire le regole"),("Durante","Rispettare il turno"),("Dopo","Valutare insieme")],
method="Pour expliquer un jeu, précise le nombre de participants, le but, les règles essentielles et la façon de vérifier qu’elles s’appliquent à tous.",
ex=[("Chi spiega le regole prima dell’attività?","L’insegnante."),("Trasforma in un imperativo per voi: rispettare il turno.","Rispettate il turno!"),("Completa un divieto per tu: Non ___ (correre) nel corridoio.","correre."),("Invita una persona con Lei a entrare.","Entri, per favore."),("Scrivi quattro regole di un gioco inventato, senza riprodurre un regolamento ufficiale.","Esempio: Formate due gruppi. Scegliete un ordine. Aspettate il vostro turno. Alla fine, controllate insieme il punteggio.")]),
dict(id="valori", title="Valori, tradizioni e comportamenti", ico="🤝",
focus="Diversité culturelle, habitudes, quantificateurs et justification",
ret=["Décrire une tradition ou une valeur comme pratique située, sans généraliser à tous les habitants.","Comparer une expérience personnelle et une habitude observée avec des connecteurs.","Employer les indéfinis et les expressions de fréquence."],
voc=["l’abitudine — l’habitude","la tradizione — la tradition","la credenza — la croyance","l’ospitalità — l’hospitalité","la diversità — la diversité","il comportamento — le comportement"],
context="Le programme invite à découvrir des usages, croyances et comportements. Les cultures italiennes et sénégalaises ne sont pas homogènes : on peut présenter des exemples sans prétendre qu’une tradition vaut pour tout un pays.",
rule="<i>Alcune famiglie</i>, <i>molti ragazzi</i>, <i>ognuno</i>, <i>nessuno</i>. Fréquence : <i>spesso, di solito, a volte, raramente, mai</i>. <i>Non tutti</i> signifie « pas tous », pas « personne ».",
text="Durante uno scambio scolastico, Fatou domanda a due ragazzi italiani quali tradizioni familiari apprezzino. Uno racconta che spesso cucina con i nonni; l’altro preferisce visitare amici durante il fine settimana. Fatou descrive alcune abitudini della sua famiglia, senza dire che siano quelle di tutte le famiglie del Senegal. I tre scoprono molti punti comuni e qualche differenza.",
graph=[("Osservare","Esperienza concreta"),("Confrontare","Somiglianze e differenze"),("Rispettare","Evitare generalizzazioni")],
method="Présente une habitude observée en disant dans quel contexte elle existe ; utilise « certaines personnes » plutôt qu’une généralisation nationale.",
ex=[("Che cosa fa spesso uno dei ragazzi con i nonni?","Cucina con loro."),("Completa: ___ famiglie hanno abitudini diverse (alcune/ciascuno).","Alcune."),("Traduci in francese: Non tutti fanno la stessa cosa.","Tout le monde ne fait pas la même chose / Tous ne font pas la même chose."),("Scrivi una frase con a volte e una con di solito.","Esempio: A volte visito gli amici. Di solito studio nel pomeriggio."),("Descrivi una tradizione personale e aggiungi una frase che eviti le generalizzazioni.","Esempio: Nella mia famiglia prepariamo un pasto insieme la domenica. Mi piace ascoltare i racconti dei parenti. Questo non significa che tutte le famiglie abbiano le stesse abitudini.")]),
dict(id="informazione", title="Informazione, radio, stampa e dialogo", ico="📰",
focus="Compréhension orale/écrite, discours rapporté et vérification",
ret=["Repérer sujet, source, information essentielle et opinion dans une émission, un article ou une publicité.","S’entraîner à écouter une lecture à voix haute, puis à reformuler l’essentiel.","Employer le discours rapporté et distinguer une information annoncée d’un fait vérifié."],
voc=["il giornale — le journal","la radio — la radio","la notizia — la nouvelle","l’intervista — l’entretien","la pubblicità — la publicité","la fonte — la source"],
context="Le document IGEN attend la compréhension de l’italien parlé standard et de textes courants (journaux, publicités, correspondance). Dans cette fiche, l’émission est un script pédagogique original à faire lire par un camarade, pas un enregistrement réel.",
rule="<i>Il giornalista dice che la mostra è aperta.</i> Au passé, pour une action simultanée : <i>Disse che la mostra era aperta.</i> Futur par rapport à un passé : <i>Annunciò che sarebbe stata aperta il giorno dopo</i>. Une annonce doit être distinguée d’une réalisation.",
source="https://www.treccani.it/enciclopedia/futuro-nel-passato_%28La-grammatica-italiana%29/", slabel="Treccani, futur dans le passé",
text="Buongiorno. Oggi la radio della scuola presenta una notizia culturale immaginaria: venerdì prossimo gli studenti organizzeranno una mostra di disegni nella biblioteca. L’ingresso sarà gratuito. Una studentessa ha detto che i gruppi avrebbero preparato i loro lavori entro due giorni. Il giornalista invita il pubblico a controllare l’orario sulla bacheca, perché potrebbe essere modificato.",
graph=[("Ascoltare","Cogliere chi, dove, quando"),("Verificare","Fonte, data, conferma"),("Raccontare","Riassunto fedele")],
method="Première écoute : idée générale ; seconde écoute : note les détails. Ensuite, distingue information, opinion et détail encore à confirmer.",
ex=[("Chiedi a un compagno di leggere il testo due volte senza guardarlo tu. Qual è la notizia principale?","Una mostra di disegni sarà organizzata nella biblioteca scolastica (situazione immaginaria)."),("Dove il pubblico deve controllare l’orario?","Sulla bacheca."),("Passa al discorso indiretto con verbo introduttivo al passato: Ha detto: «Prepareremo i lavori».","Ha detto che avrebbero preparato i lavori."),("L’ingresso è a pagamento, secondo l’annuncio?","No, l’ingresso sarà gratuito."),("Prepara una breve notizia radiofonica immaginaria con un'informazione da confermare.","Esempio: Questa settimana la scuola prevede una visita al museo. Gli studenti si incontreranno al cancello. L’orario definitivo sarà confermato dall’insegnante. Controllate la bacheca.")]),
dict(id="grammaire-dialogue", title="Laboratorio di grammatica e corrispondenza", ico="✍️",
focus="Temps, pronoms, accord, politesse et rédaction",
ret=["Réviser les formes grammaticales en contexte, notamment futur dans le passé, Lei et impératif de politesse, signalés par le programme.","Maîtriser les pronoms usuels et l’accord des noms collectifs en italien soigné.","Rédiger une correspondance simple, cohérente et appropriée au destinataire."],
voc=["il passato prossimo — le passé composé","l’imperfetto — l’imparfait","il condizionale composto — le conditionnel passé","il congiuntivo — le subjonctif","il pronome — le pronom","la lettera — la lettre"],
context="Atelier transversal de consolidation, non une nouvelle séquence réglementaire. Les points délicats signalés par l’IGEN p.8 sont mis en situation : concordance et conditionnel composé, politesse à la 3e personne et accord standard des collectifs.",
source="https://www.treccani.it/enciclopedia/futuro-nel-passato_%28La-grammatica-italiana%29/", slabel="Treccani, futur dans le passé",
rule="<p><b>Temps :</b> <i>Studio ora; studiavo ogni sera; ho studiato ieri; studierò domani; avevo studiato prima della prova.</i> Futur dans le passé : <i>Mi disse che sarebbe venuto il giorno dopo.</i></p><p><b>Pronoms :</b> <i>Leggo il libro → lo leggo; scrivo a Maria → le scrivo; do il libro a Maria → glielo do.</i></p><p><b>Politesse :</b> <i>Lei parla; mi dica; entri; non si preoccupi.</i> Avec tu : <i>parla; dimmi; entra; non preoccuparti.</i> Collectif : <i>La gente parla.</i> Le registre et le destinataire déterminent la formule : <i>Ciao</i> / <i>Gentile professoressa</i>.</p>",
text="Gentile professoressa, ieri ho parlato con un compagno che mi ha spiegato il progetto. Mi ha detto che avrebbe preparato il materiale il giorno dopo. Vorrei sapere quando possiamo presentarlo. Potrebbe indicarmi l’orario? La ringrazio per la disponibilità. Cordiali saluti, Marta.",
graph=[("Contesto","Chi scrive a chi?"),("Forme","Tempo e registro"),("Revisione","Chiarezza e accordi")],
method="Avant d’écrire, identifie le destinataire et le but. Organise la lettre (salutation, demande, raison, formule finale), puis révise accords, temps, pronoms et registre.",
ex=[("Completa: Mi disse che ___ (venire, lui, futuro nel passato) il giorno dopo.","sarebbe venuto."),("Sostituisci i complementi: Do il libro a Maria.","Glielo do."),("Correggi: La gente parlano.","La gente parla."),("Trasforma in una richiesta con Lei: Dimmi l’orario.","Mi dica l’orario, per favore. / Potrebbe dirmi l’orario?"),("Scrivi un breve messaggio formale per chiedere un appuntamento a un insegnante.","Esempio: Gentile professore, vorrei discutere il mio lavoro. Potrebbe indicarmi un momento disponibile? La ringrazio per il Suo tempo. Cordiali saluti, Luca.")])
]

def scheme(rows):
    h = 16 + len(rows)*82
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="Schéma de révision" font-family="system-ui,sans-serif"><rect width="360" height="{h}" rx="14" fill="#eaf7f0"/>']
    for i, (head, detail) in enumerate(rows):
        y = 8+i*82
        out.append(f'<rect x="14" y="{y}" width="332" height="62" rx="10" fill="#fff" stroke="#286c4e" stroke-width="2"/><text x="180" y="{y+25}" text-anchor="middle" font-weight="700" font-size="16" fill="#145137">{escape(head)}</text><text x="180" y="{y+46}" text-anchor="middle" font-size="14" fill="#344c42">{escape(detail)}</text>')
        if i < len(rows)-1:
            out.append(f'<path d="M180 {y+62} V{y+77} m-5 -5 l5 5 l5 -5" fill="none" stroke="#286c4e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out) + "</svg>"

def make(d):
    ref = SRC
    if d.get("source"):
        ref += f' Repère documentaire : <a href="{escape(d["source"], quote=True)}">{escape(d["slabel"])}</a>.'
    if d.get("extra_link"):
        ref += f' <a href="{escape(d["extra_link"], quote=True)}">{escape(d["extra_label"])}</a>.'
    return dict(slug="italien-"+d["id"], titre="Italien · "+d["title"], ico=d["ico"],
                c1="#205e43", c2="#327e5a", niveau="Première",
                sous="Fiche leçon · Italien · Première · langue vivante choisie · 5 exercices corrigés",
                source=ref, plain_text=True, exo_anchor=True, repere_title="Repères linguistiques",
                repere_columns=["Objectif", "Notions"], extra_css=CSS,
                retenir=[escape(x) for x in d["ret"]],
                formules=[[dt("Objectif de la fiche"), hl(escape(d["focus"]))]],
                vocab=[escape(v) for v in d["voc"]],
                sections=[
                    ("Contexte et repères", "<p>"+escape(d["context"])+"</p>"),
                    ("Grammatica e comunicazione", '<div lang="it">'+(d["rule"] if d["rule"].startswith("<p>") else "<p>"+d["rule"]+"</p>")+"</div>"),
                    ("Lettura · testo originale", '<p lang="it">'+escape(d["text"])+'</p><p><small>Support pédagogique original écrit pour l’entraînement, non extrait d’une annale.</small></p>'),
                    ("Schéma de synthèse",fig(scheme(d["graph"]),"Repères de révision : situation et données d’entraînement fictives lorsqu’elles sont indiquées.")),
                ],
                exemples=[("Pour s’entraîner à l’oral", '<p>Lis le texte à voix haute, puis fais-le lire par un camarade sans regarder la fiche. Résume-le en deux phrases en italien et réponds à une question de ton partenaire. Vérifie la clarté et l’accentuation.</p>')],
                methode=[escape(d["method"])],
                pieges=["Ne traduis pas mot à mot : vérifie les expressions idiomatiques, les accords, les articles et le registre.", "Ne déduis pas une vérité générale sur une société à partir d’un exemple fictif. Distingue données et opinions."],
                exercices=[(f'<span lang="it">{escape(q)}</span>',f'<p lang="it">{escape(a)}</p>') for q,a in d["ex"]])

ITA_PREM = [make(d) for d in D]
ITA_L = ITA_PREM
ITA_S = ITA_PREM
