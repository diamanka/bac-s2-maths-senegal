# -*- coding: utf-8 -*-
"""Approfondissements ciblés : Latin L1a/L1b et Grec ancien L1a.
Les dix slugs, cinquante exercices, sources et réserves historiques sont conservés.
Progression annuelle nationale exhaustive non confirmée.
"""
from copy import deepcopy
from .premiere_classiques import LATIN_L1 as BL, GREC_L1A as BG, lat, gr, p, block, table
LATIN_L1=deepcopy(BL)
GREC_L1A=deepcopy(BG)
by_slug={c["slug"]:c for c in LATIN_L1+GREC_L1A}
CAESAR="https://beta.perseus.tufts.edu/urn%3Acts%3AlatinLit%3Aphi0448.phi001.perseus-lat2/section%3A1.1.1/"
XENO="https://beta.perseus.tufts.edu/urn%3Acts%3AgreekLit%3Atlg0032.tlg006.perseus-grc2/section%3A1.1.1/"

def add(slug,title,body,exos,method=(),traps=(),ref=""):
    c=by_slug[slug]; lang=lat if slug.startswith("latin-") else gr
    c["sections"].append((title,body))
    c["exercices"].extend((q+(" "+lang(raw) if raw else ""),p(sol)+(block(ans,lang) if ans else "")) for q,raw,sol,ans in exos)
    c["methode"].extend(method); c["pieges"].extend(traps)
    count=len(c["exercices"])
    c["sous"]=c["sous"].replace("5 activités corrigées",f"{count} activités corrigées")
    if ref: c["source"]+=" "+ref

add("latin-cas-fonctions","Approfondissement : les formes ambiguës et l’accord",
    p("Le nominatif et l’accusatif peuvent être identiques pour un neutre. Ainsi "+lat("templum")+" est nominatif ou accusatif singulier. Au pluriel neutre, "+lat("templa")+" peut être sujet ou objet. Le verbe, les autres noms et leur fonction permettent de reconnaître le sujet.")+
    table(["Cas","Masculin : dominus","Féminin : puella","Neutre : templum"],[[x,lat(y),lat(z),lat(w)] for x,y,z,w in [("Nom. sg.","dominus","puella","templum"),("Acc. sg.","dominum","puellam","templum"),("Gén. sg.","domini","puellae","templi"),("Dat. sg.","domino","puellae","templo"),("Abl. sg.","domino","puella","templo"),("Nom./acc. pl. neutre","—","—","templa")]])+
    p("Dans "+lat("Puer templum videt.")+", puer est nominatif et templum accusatif ; dans "+lat("Templum magnum est.")+", templum est sujet (neutre singulier) et magnum attribut. Un même mot ne reçoit pas systématiquement la même fonction."),
    [
    ("Analyse et traduis.","Magister discipulis fabulam narrat.","Magister nominatif, discipulis datif pluriel, fabulam accusatif. Le maître raconte une histoire aux élèves.",""),
    ("Identifie le cas et la fonction des trois noms.","Puellae amicum magistri vident.","Puellae nominatif pluriel, sujet de vident ; amicum accusatif (objet), magistri génitif singulier (complément de amicum). Les jeunes filles voient l’ami du maître.",""),
    ("Que désigne templum dans chacune des deux phrases ?","Puer templum videt. Templum magnum est.","Dans la première, accusatif neutre singulier, objet de videt ; dans la seconde, nominatif neutre singulier sujet de est.",""),
    ("Mets au pluriel le sujet, l’objet et le verbe.","Servus dominum audit.","Servi nominatif pluriel, dominos accusatif pluriel, audiunt troisième personne du pluriel.","Servi dominos audiunt.")
    ],("Lorsque deux formes sont possibles, énumérer les analyses puis utiliser l’accord du verbe et le contexte.",))

add("latin-version-propositions","Approfondissement : temps relatifs et subordonnées",
    p("Le plus-que-parfait situe une action avant un moment passé : "+lat("legerat")+" « avait lu ». Dans le récit, l’imparfait décrit une situation en cours ; le parfait rapporte souvent un événement achevé. Après un verbe de déclaration, l’infinitif présent marque normalement la simultanéité avec le verbe principal, même si celui-ci est au passé.")+
    table(["Construction","Forme","Traduction"],[["Relative",lat("librum quem legis"),"le livre que tu lis"],["Infinitive contemporaine",lat("Puto puerum venire."),"Je pense que l’enfant vient."],["Infinitive antérieure",lat("Puto puerum venisse."),"Je pense que l’enfant est venu."],["Plus-que-parfait",lat("Puer librum legerat."),"L’enfant avait lu le livre."]])+
    p("Dans "+lat("Magister dixit puerum venisse.")+", le parfait dixit signifie « a dit » ; venisse, infinitif parfait, situe l’arrivée avant la déclaration. Traduction possible : le maître a dit que l’enfant était venu."),
    [
    ("Analyse et traduis.","Puer librum quem legerat amico dedit.","Dedit parfait ; quem accusatif objet de legerat, plus-que-parfait ; amico datif. L’enfant a donné à son ami le livre qu’il avait lu.",""),
    ("Traduis en distinguant les temps.","Dum pueri ludebant, magister intravit.","Ludebant imparfait, intravit parfait. Pendant que les enfants jouaient, le maître entra.",""),
    ("Traduis et justifie le temps de l’infinitive.","Putat puellam scripsisse.","Putat présent, puellam accusatif sujet de scripsisse (infinitif parfait de scribere). Il pense que la jeune fille a écrit.",""),
    ("Repère le relatif et son antécédent.","Puella libros quos habet legit.","Quos masculin accusatif pluriel, s’accorde avec libros en genre et nombre et est objet de habet. La jeune fille lit les livres qu’elle possède.","")
    ],("Identifier le rapport temporel entre l’infinitif et le verbe introducteur avant de choisir le temps français.",),("Un infinitif parfait ne se traduit pas toujours par un infinitif passé français.",))

add("latin-theme","Approfondissement : enrichir la phrase sans calque du français",
    p("Pour traduire « les élèves diligents offrent des fleurs aux maîtres », isoler d’abord le sujet, l’objet et le destinataire. Une proposition possible est "+lat("Discipuli diligentes magistris flores dant.")+" : diligentes s’accorde au nominatif masculin pluriel, magistris est datif pluriel, flores accusatif pluriel de flos. L’ordre peut varier sans modifier la construction.")+
    table(["Expression française","Construction latine"],[["avec un ami",lat("cum amico")],["sans livre",lat("sine libro")],["vers la maison de campagne",lat("ad villam")],["dans le jardin",lat("in horto")],["dans le jardin (mouvement vers l’intérieur)",lat("in hortum")]])+
    p("Cum et sine régissent ici l’ablatif ; ad l’accusatif. À la relecture, contrôler d’abord la flexion, puis la conjugaison. La traduction latine proposée est un modèle, non le seul ordre acceptable."),
    [
    ("Traduis : Les élèves donnent des livres nouveaux au maître.", "", "Discipuli nominatif pluriel, libros novos accusatif pluriel, magistro datif singulier, dant troisième personne pluriel.","Discipuli magistro libros novos dant."),
    ("Traduis : Je marche avec une amie.", "", "Cum + ablatif, amica (féminin), ambulo première personne.","Cum amica ambulo."),
    ("Traduis : Les enfants se dirigent vers la maison de campagne.", "", "Ad + accusatif, villam ; eunt troisième personne pluriel.","Pueri ad villam eunt."),
    ("Traduis : Le maître a lu le livre que tu possèdes.", "", "Magister nominatif, librum accusatif ; quem relatif accusatif, habes deuxième personne. Heri peut lever l’ambiguïté de legit mais n’est pas requis par le français.","Magister librum quem habes legit.")
    ],("Accepter un ordre des mots différent si les accords et les fonctions demeurent corrects.",))

add("latin-lecture-explication","Approfondissement : un exemple bref de prose historique",
    p("César, <i>De Bello Gallico</i>, I, 1, 1, début de phrase (édition T. Rice Holmes, 1914, domaine public) :")+block("Gallia est omnis divisa in partes tres, quarum unam incolunt Belgae",lat)+
    p("Traduction personnelle : L’ensemble de la Gaule est divisé en trois parties, dont l’une est habitée par les Belges. Ce début géographique ordonne le récit selon des divisions spatiales. Gallia est nominatif singulier ; omnis s’accorde avec Gallia ; est divisa est une forme du parfait passif, traduisible ici par un état résultant.")+
    table(["Mot","Analyse","Effet dans le passage"],[["Gallia","Nominatif féminin singulier","Sujet géographique"],["partes tres","Accusatif pluriel","Division en trois"],["quarum","Relatif génitif féminin pluriel","Reprend partes ; valeur partitive"],["Belgae","Nominatif masculin pluriel","Sujet de incolunt"]])+
    p("L’analyse porte sur ce court passage, sans prétendre rendre compte de l’ensemble du récit ni confirmer toute description géographique historique."),
    [
    ("Repère l’accord de divisa.","Gallia est omnis divisa.","Divisa est un participe parfait passif féminin nominatif singulier accordé avec Gallia. Est divisa est le parfait passif.",""),
    ("Analyse quarum et unam.","in partes tres, quarum unam incolunt Belgae","Quarum : génitif féminin pluriel relatif à partes. Unam : accusatif féminin singulier, avec partem sous-entendu, objet de incolunt.",""),
    ("Explique le mouvement de ce court extrait.","","La première proposition définit un territoire par sa division en trois ; la relative introduit le premier groupe qui occupe l’une de ces parties. Deux échelles se succèdent : ensemble puis partie.",""),
    ("Rédige une phrase d’explication appuyée sur deux mots du texte.","","La mention de partes tres et du relatif quarum organise la description selon un découpage géographique, que le nom Belgae commence à préciser.","")
    ],("Citer brièvement les formes qui appuient la traduction ou l’explication.",),ref=f'<a href="{CAESAR}">César, De Bello Gallico I.1.1, éd. T. Rice Holmes (1914), Perseus</a> (court extrait classique, traduction originale).')

add("latin-versification","Approfondissement : césure et lecture du vers",
    p("Dans le vers de Virgile déjà cité (Bucoliques I, 1), les limites des mots et des pieds ne coïncident pas toujours. La limite après patulae intervient après la première longue du troisième pied : c’est une césure penthémimère possible. À l’oral, lire les groupes de sens sans transformer systématiquement les symboles métriques en accents toniques.")+
    table(["Pied","Syllabes du vers","Structure"],[["1",lat("Tī-ty-re"),"— ∪ ∪"],["2",lat("tū-pa-tu"),"— ∪ ∪"],["3",lat("lae-re-cu"),"— ∪ ∪"],["4",lat("bāns-sub"),"— —"],["5",lat("teg-mi-ne"),"— ∪ ∪"],["6",lat("fā-gī"),"— ×"]])+
    p("La quantité métrique du groupe sub devant t vient de la position de la syllabe. Le sixième pied accepte une fin longue ou brève (anceps). Pour la récitation, faire une pause de sens possible sans nécessairement séparer tous les pieds."),
    [
    ("Dans le premier vers de Virgile, où tombe la césure penthémimère ?","","Après patulae : la dernière syllabe lae constitue la première longue du troisième pied, et la limite de mot tombe à l’intérieur de ce pied.","patulae | recubans"),
    ("Découpe le schéma synthétique suivant en six pieds : — ∪ ∪ — — — ∪ ∪ — ∪ ∪ — ∪ ∪ — ×.","","Dactyle, spondée, dactyle, dactyle, dactyle, pied final —×. C’est un schéma abstrait, pas un vers latin transmis.","— ∪ ∪ | — — | — ∪ ∪ | — ∪ ∪ | — ∪ ∪ | — ×"),
    ("Explique la différence entre les syllabes de sub tegmine et une voyelle longue par nature.","","Sub est lourde devant t, car b+t font position ; sa voyelle n’a pas à être naturellement longue. Une voyelle longue par nature, comme ū dans tū, suffit à rendre la syllabe longue dans ce contexte.",""),
    ("Lecture orale : repère le groupe évoquant l’ombre protectrice et explique comment le lire.","","Sub tegmine fagi signifie « sous le couvert du hêtre ». Lire ce groupe avec son unité de sens en respectant les distinctions de quantité travaillées ; les limites métriques et les pauses syntaxiques ne sont pas forcément identiques.","sub tegmine fagi")
    ],("Repérer une limite de mot intérieure au pied pour identifier une césure, plutôt que de faire une pause après chaque pied.",))

add("grec-cas-articles","Approfondissement : le neutre pluriel et les prépositions",
    p("L’article neutre présente une même forme au nominatif et à l’accusatif. Ainsi "+gr("τὰ δῶρα")+" peut être sujet ou objet. En attique, un sujet neutre pluriel reçoit souvent un verbe au singulier : "+gr("Τὰ δῶρα καλά ἐστιν.")+" (les cadeaux sont beaux). Cet accord particulier ne dispense pas de vérifier le contexte.")+
    table(["Construction","Grec","Valeur"],[["ἐν + datif",gr("ἐν τῇ χώρᾳ"),"dans le pays"],["εἰς + accusatif",gr("εἰς τὴν χώραν"),"vers le pays"],["ἐκ + génitif",gr("ἐκ τῆς χώρας"),"hors du pays"]])+
    p("L’article et le substantif forment un groupe. Les formes isolées peuvent avoir un accent aigu final alors que cet accent devient grave devant un mot suivant dans la phrase."),
    [
    ("Analyse le groupe.","τοῖς μαθηταῖς","Datif masculin pluriel, aux élèves ; le nom μαθητής appartient à la première déclinaison masculine.",""),
    ("Traduis et identifie le complément de lieu.","Ὁ φίλος ἐν τῷ κήπῳ μένει.","L’ami reste dans le jardin. ἐν régit le datif τῷ κήπῳ.",""),
    ("Analyse le neutre et l’accord verbal.","Τὰ δῶρα καλά ἐστιν.","τὰ δῶρα : nominatif neutre pluriel, sujet. καλά : neutre nominatif pluriel attribut. ἐστιν au singulier, accord fréquent du sujet neutre pluriel en attique.",""),
    ("Détermine le cas du groupe de départ et traduis.","Ὁ μαθητὴς ἐκ τῆς οἰκίας βαίνει.","ἐκ + génitif τῆς οἰκίας. L’élève sort de la maison (littéralement, va hors de la maison).","")
    ],("Ne pas supprimer les marques de l’article à la première lecture : elles aident à reconnaître le groupe nominal.",))

add("grec-verbes-propositions","Approfondissement : aoriste, participe et relative",
    p("L’imparfait indicatif décrit notamment un procès en cours dans le passé ; l’aoriste indicatif présente globalement le procès. Les participes, quant à eux, combinent des marques de cas, genre et nombre avec un aspect verbal. Un participe présent exprime souvent un procès contemporain du verbe principal.")+
    table(["Forme","Analyse","Interprétation courante"],[[gr("γράφων"),"Participe présent actif, nominatif masculin singulier","en écrivant"],[gr("γράψας"),"Participe aoriste actif, nominatif masculin singulier","ayant écrit"],[gr("γράφειν"),"Infinitif présent actif","écrire"],[gr("γράψαι"),"Infinitif aoriste actif","écrire (aspect global)"]])+
    p("L’aoriste infinitif n’est pas mécaniquement un passé français : sa valeur temporelle dépend de la construction, notamment discours indirect ou verbe de volonté."),
    [
    ("Analyse et traduis le participe.","Ὁ μαθητὴς γράψας τὸν λόγον μένει.","Γράψας participe aoriste actif nominatif masculin singulier lié au sujet. L’élève, ayant écrit le discours, reste.",""),
    ("Distingue les formes verbales.","γράφει, ἔγραφεν, ἔγραψεν","Trois formes à la troisième personne du singulier : présent, imparfait indicatif et aoriste indicatif actifs.",""),
    ("Traduis et justifie le relatif.","Ὁ λόγος ὃν γράφεις καλός ἐστιν.","ὃν relatif masculin accusatif singulier, objet de γράφεις ; antécédent ὁ λόγος. Le discours que tu écris est beau.",""),
    ("Analyse et traduis l’infinitif après le verbe de volonté.","Ὁ μαθητὴς βούλεται γράψαι.","Γράψαι infinitif aoriste actif, sujet commun avec βούλεται (présent de βούλομαι). L’élève veut écrire ; l’infinitif aoriste ne signifie pas ici « avoir déjà écrit ».","")
    ],("Distinguer d’abord aspect verbal et fonction syntaxique du participe ou de l’infinitif.",))

add("grec-theme","Approfondissement : accord et groupes prépositionnels",
    p("En grec attique, l’épithète attributive peut se placer entre l’article et le nom : "+gr("ὁ καλὸς λόγος")+". Dans un groupe attributif, l’adjectif peut apparaître hors de l’article, avec un verbe d’état : "+gr("Ὁ λόγος καλός ἐστιν.")+". Pour le thème, construire d’abord les groupes et vérifier les articles.")+
    table(["Expression","Construction"],[["le beau discours",gr("ὁ καλὸς λόγος")],["le discours est beau",gr("ὁ λόγος καλός ἐστιν")],["au bon élève",gr("τῷ ἀγαθῷ μαθητῇ")],["dans la belle maison",gr("ἐν τῇ καλῇ οἰκίᾳ")]])+
    p("Le déterminant, l’adjectif et le nom s’accordent. Ἐν régit le datif ; εἰς l’accusatif ; ἐκ ou ἐξ le génitif."),
    [
    ("Traduis : les élèves écrivent de beaux discours.","","Μαθηταί nominatif masculin pluriel, λόγους καλούς accusatif masculin pluriel sans article indéfini, γράφουσιν troisième personne pluriel.","Οἱ μαθηταὶ καλοὺς λόγους γράφουσιν."),
    ("Traduis : la jeune fille reste dans la belle maison.","","Κόρη nominatif féminin ; ἐν + datif avec adjectif et nom accordés.","Ἡ κόρη ἐν τῇ καλῇ οἰκίᾳ μένει."),
    ("Traduis : le maître donne un cadeau au bon élève.","","Δῶρον accusatif neutre singulier, destinataire au datif avec adjectif.","Ὁ διδάσκαλος δῶρον τῷ ἀγαθῷ μαθητῇ δίδωσιν."),
    ("Traduis : le discours est beau et l’élève écoute.","","Deux sujets nominatifs, deux verbes ; καλός attribué à λόγος ; ἀκούει présent.","Ὁ λόγος καλός ἐστιν καὶ ὁ μαθητὴς ἀκούει.")
    ],("Contrôler l’article, le cas, l’accord puis les accents dans la phrase complète.",))

add("grec-explication-texte","Approfondissement : début d’un récit de Xénophon",
    p("Xénophon, <i>Anabase</i>, I, 1, 1 (édition E. C. Marchant, 1904, domaine public), début :")+block("Δαρείου καὶ Παρυσάτιδος γίγνονται παῖδες δύο, πρεσβύτερος μὲν Ἀρταξέρξης, νεώτερος δὲ Κῦρος",gr)+
    p("Traduction personnelle : Darius et Parysatis ont deux enfants : l’aîné est Artaxerxès, le plus jeune Cyrus. Les deux génitifs signalent la filiation ; γίγνονται est un présent de γίγνομαι (forme moyenne, ici « naissent ») employé dans le récit ; παῖδες δύο est sujet nominatif pluriel. Les comparatifs πρεσβύτερος et νεώτερος distinguent les deux fils, tandis que μὲν… δὲ structure la présentation.")+
    table(["Élément","Fonction"],[[gr("Δαρείου καὶ Παρυσάτιδος"),"Filiation (génitifs)"],[gr("παῖδες δύο"),"Sujet et nombre"],[gr("μὲν … δὲ"),"Corrélation qui met les deux termes en parallèle"]])+
    p("Le début de récit introduit les personnages à travers une relation familiale et un contraste d’âge ; on ne déduit pas de ces seuls mots la suite de l’histoire."),
    [
    ("Identifie les deux génitifs et explique leur rôle.","Δαρείου καὶ Παρυσάτιδος","Les noms de Darius et Parysatis sont au génitif singulier, indiquant la filiation des deux enfants.",""),
    ("Analyse le verbe.","γίγνονται","Présent indicatif moyen, troisième personne du pluriel, de γίγνομαι ; sujet παῖδες δύο. Dans ce contexte historique, « naissent » ou « ont deux enfants ».",""),
    ("À quoi servent μὲν et δὲ dans l’extrait ?","","Ils construisent une corrélation entre les deux enfants : d’une part Artaxerxès, l’aîné ; d’autre part Cyrus, le plus jeune. Ils ne marquent pas nécessairement une opposition conflictuelle.",""),
    ("Rédige une phrase d’explication avec deux éléments précis du texte.","","Le narrateur présente d’abord une famille (les deux génitifs), puis individualise ses deux membres avec l’opposition structurée πρεσβύτερος / νεώτερος. La relation d’âge situe ainsi les personnages.","")
    ],("Traduire la corrélation μὲν…δὲ selon la progression du passage, pas mécaniquement par « mais ».",),ref=f'<a href="{XENO}">Xénophon, Anabase I.1.1, éd. E. C. Marchant (1904), Perseus</a> (court extrait classique, traduction originale).')

add("grec-scansion","Approfondissement : oral, césure et conventions",
    p("Dans le premier vers de l’Odyssée déjà cité, la limite de mot après μοῦσα se trouve dans le troisième pied, après la première syllabe brève du dactyle. Il s’agit d’une césure au troisième trochée, dite parfois féminine dans les études métriques. L’accent écrit n’indique pas à lui seul la durée de la syllabe.")+
    table(["Pied","Syllabes","Structure"],[["1",gr("ἄν-δρα-μοι"),"— ∪ ∪"],["2",gr("ἔν-νε-πε"),"— ∪ ∪"],["3",gr("μοῦ-σα-πο"),"— ∪ ∪"],["4",gr("λύ-τρο-πον"),"— ∪ ∪"],["5",gr("ὃς-μά-λα"),"— ∪ ∪"],["6",gr("πολ-λὰ"),"— ×"]])+
    p("En entraînement oral, prononcer le groupe selon la convention de classe, repérer les mots et les groupes syntaxiques, puis distinguer exercice de quantité et lecture expressive. Les conventions historiques de prononciation du grec sont variables ; l’objectif ici est de reconnaître la structure métrique."),
    [
    ("Trouve la césure du troisième pied dans le vers homérique étudié.","","Après μοῦσα ; le troisième pied est μοῦ-σα-πο. La limite de mot après σα tombe avant la seconde syllabe brève du pied.","μοῦσα | πολύτροπον"),
    ("Repère le deuxième et quatrième pieds et identifie leurs structures.","","ἔν-νε-πε et λύ-τρο-πον sont deux dactyles — ∪ ∪. Le νν fait position dans le deuxième pied, le groupe τρ est traité comme faisant position dans le quatrième.","ἔν-νε-πε | λύ-τρο-πον"),
    ("Découpe le schéma abstrait en six pieds : — — — ∪ ∪ — — — ∪ ∪ — ∪ ∪ — ×.","","Spondée, dactyle, spondée, dactyle, dactyle, final —×. Il s’agit d’une suite de quantités inventée, non d’un vers historique.","— — | — ∪ ∪ | — — | — ∪ ∪ | — ∪ ∪ | — ×"),
    ("Explique la différence entre quantité naturelle, quantité par position et correption avec les exemples étudiés.","","ω est longue par nature ; une syllabe peut être lourde devant deux consonnes comme ἔν devant ν de ἔννεπε ; μοι est abrégé devant ἔννεπε dans ce vers par correption épique. Le contexte métrique compte.","ω · ἔννεπε · μοι ἔννεπε")
    ],("Ne pas déplacer les limites des mots pour fabriquer une césure : vérifier leur position à l’intérieur des pieds.",))

from .premiere_classiques_russe_visuels import classiques as visuels_classiques
visuels_classiques(LATIN_L1)
visuels_classiques(GREC_L1A)
