# -*- coding: utf-8 -*-
"""Ressources ciblées de Première : options anciennes L1a/L1b (latin) et L1a (grec)."""
from html import escape
from .modele import table

ORIENT='https://www.demarches-administratives.gouv.sn/storage/texte_references/brochure_troisieme_2004.pdf#page=10'
AJUST='https://www.scribd.com/document/471466163/REAJUSTEMENT-DES-PROGRAMMES-SCOLAIRES-Copie-pdf'
BAC='https://officedubac.sn/wp-content/uploads/2026/05/1-Calendrier-Bac-General-Series-L.pdf'
VIRGILE='https://beta.perseus.tufts.edu/urn%3Acts%3ALatinLit%3Aphi0690.phi001.perseus-lat2%3A1/'
HOMERE='https://atlas.perseus.tufts.edu/library/passage/urn%3Acts%3AGreekLit%3Atlg0012.tlg002.perseus-grc2%3A1.1-1.6/'
CSS="""
.classique{font-family:"Noto Serif",Georgia,"Times New Roman",serif;font-size:1.13em;line-height:1.75;unicode-bidi:isolate}
.classique-texte{padding:.5em .7em;background:#f4f1fb;border-radius:8px;overflow-wrap:anywhere}
:root[data-theme="dark"] .classique-texte{background:#29314a;color:#f0ecff}
:root[data-theme="dark"] .box h2,:root[data-theme="dark"] .box h3{color:#d4beff}
:root[data-theme="dark"] .piege h2{color:#ffb1aa}
:root[data-theme="dark"] .exo h2{color:#f7ce80}
:root[data-theme="dark"] summary{color:#9fe0c8}
:root[data-theme="dark"] .foot a{color:#a7d6ff}
.tbl td,.tbl th{overflow-wrap:anywhere}
@media(max-width:400px){.tbl td,.tbl th{padding:5px}.classique-texte{padding:.35em .45em}.classique{font-size:1.06em}}
"""
def lat(x): return '<span lang="la" class="classique">'+escape(x)+'</span>'
def gr(x): return '<span lang="grc" class="classique">'+escape(x)+'</span>'
def p(x): return '<p>'+x+'</p>'
def block(x,lang): return '<p class="classique-texte">'+lang(x)+'</p>'
def mk(lang,slug,title,ret,rows,words,sec,texte,exemple,method,pitfalls,exercises,extra=''):
    latin=lang==lat
    name='Latin' if latin else 'Grec ancien'
    option='L1a/L1b' if latin else 'L1a uniquement'
    source=('Ressource ciblée non officielle de Première, option '+name+' '+option+'. Le programme annuel intégral '
            'n’a pas été retrouvé : ce dossier n’est pas une liste officielle exhaustive. Repères : '
            f'<a href="{ORIENT}">CNOS, brochure Orientation après la 3e (2004), p. 10 PDF</a> ; '
            f'<a href="{AJUST}">MEN/SG/IGEF, réajustements du 22 juin 2020, circulaire 00001592, collège de Lettres classiques</a> '
            '(copie web secondaire, document exceptionnel de fin d’année ; non assimilable au programme annuel) ; '
            f'<a href="{BAC}">Office du Bac, calendrier séries L 2026</a> (confirmation des options au Bac, non du contenu annuel de Première). '
            'Énoncés, traductions et explications originaux sauf citations classiques signalées. '+extra)
    return dict(slug=('latin-' if latin else 'grec-')+slug,titre=name+' · '+title,ico='🏛️',c1='#5c3b90',c2='#255377',niveau='Première',
      sous='Ressource ciblée · Première · Option '+name+' '+option+' · 5 activités corrigées',
      source=source,plain_text=True,exo_anchor=True,repere_title='Repères linguistiques',repere_columns=['Repère','Forme ou exemple'],
      extra_css=CSS,retenir=ret,formules=[[x,lang(y)] for x,y in rows],vocab=[lang(x)+' : '+y for x,y in words],
      sections=sec+[('Texte original d’entraînement',block(texte,lang))],exemples=[('Exemple commenté',exemple)],
      methode=method,pieges=pitfalls,
      exercices=[(q+(' '+lang(raw) if raw else ''),p(sol)+(block(ans,lang) if ans else '')) for q,raw,sol,ans in exercises])

LATIN_L1 = [
mk(lat,'cas-fonctions','Version : les cas et les fonctions',
['Le nominatif marque typiquement le sujet et l’attribut ; l’accusatif, le complément direct.',
 'Le génitif marque souvent la dépendance nominale ; le datif, le destinataire ; l’ablatif, des circonstances.',
 'Le verbe conjugué est le point de départ de l’analyse.'],
[('Nominatif','puella / servi'),('Accusatif','puellam / servos'),('Génitif','puellae / servorum'),('Datif','puellae / servis'),('Ablatif','puella / servis'),('Vocatif','Marce')],
[('puella, -ae, f.','jeune fille'),('servus, -i, m.','serviteur'),('liber, libri, m.','livre'),('dare, do','donner'),('legere, lego','lire')],
[('Les cas',table(['Cas','Valeur habituelle'],[['Nominatif','Sujet, attribut'],['Accusatif','Objet direct, mouvement avec certaines prépositions'],['Génitif','Complément du nom'],['Datif','Destinataire'],['Ablatif','Moyen, origine, circonstance'],['Vocatif','Appel']])),
 ('Ambiguïtés',p(lat('puellae')+' peut être génitif ou datif singulier, nominatif/vocatif pluriel. Le contexte et le verbe permettent de départager les formes. '+lat('servi')+' peut être nominatif pluriel ou génitif singulier.'))],
'Magister pueris libros dat. Puella librum amici legit. Pueri in horto sedent.',
p(lat('Magister pueris libros dat.')+' Le sujet est magister, le verbe dat, le datif pueris désigne les destinataires, libros l’objet. Traduction : le maître donne des livres aux enfants.'),
['Entourer le verbe conjugué.','Identifier sujet et compléments selon les terminaisons.','Construire une traduction française naturelle puis contrôler chaque mot.'],
['Ne pas déduire le sujet de la première position.','Les terminaisons ambiguës exigent un examen du contexte.'],
[('Analyse et traduis.','Puella aquam portat.','Puella nominatif, aquam accusatif ; la jeune fille porte de l’eau.',''),
 ('Identifie le destinataire.','Magister puero librum dat.','Puero : datif singulier, à l’enfant.',''),
 ('Donne deux analyses possibles de puellae.','','Génitif singulier « de la jeune fille » et datif singulier « à la jeune fille » ; aussi nominatif pluriel.',''),
 ('Traduis.','Servi domini in horto laborant.','Servi est nominatif pluriel (accord avec laborant), domini génitif singulier ; les serviteurs du maître travaillent au jardin.',''),
 ('Réécris au pluriel.','Puella librum legit.','Les jeunes filles lisent des livres ; sujet, objet et verbe adaptés.','Puellae libros legunt.')]),
mk(lat,'version-propositions','Version : verbes, relatives et infinitives',
['Reconnaître le temps et la personne du verbe.',
 'Le relatif qui, quae, quod s’accorde avec l’antécédent en genre et nombre, mais son cas dépend de sa fonction.',
 'Dans une proposition infinitive après un verbe de parole ou de pensée, le sujet est généralement à l’accusatif.'],
[('Présent','legit'),('Imparfait','legebat'),('Parfait','legit'),('Relatif nominatif féminin','quae'),('Infinitive','dicit puerum legere')],
[('dicere, dico','dire'),('putare, puto','penser'),('audire, audio','entendre'),('legere, lego','lire'),('scribere, scribo','écrire')],
[('Verbe et temps',p('Sans marques de quantité, '+lat('legit')+' peut représenter le présent lĕgit ou le parfait lēgit. Le contexte temporel tranche. Le parfait de '+lat('scribere')+' donne '+lat('scripsit')+'.')),
 ('Relatives et infinitives',p(lat('Liber quem legis novus est.')+' : le livre que tu lis est nouveau. '+lat('quem')+' est accusatif masculin singulier, objet de legis. '+lat('Magister dicit pueros legere.')+' : le maître dit que les enfants lisent. Pueros est sujet accusatif de legere.'))],
'Puer librum legebat quem magister dederat. Amicus dixit puerum diligenter laborare.',
p('Le premier verbe '+lat('legebat')+' est à l’imparfait ; '+lat('dederat')+' est au plus-que-parfait. Traduction : l’enfant lisait le livre que le maître lui avait donné.'),
['Distinguer les verbes conjugués et les infinitifs.','Délimiter les propositions.','Repérer le référent du relatif et le sujet de chaque verbe.'],
['Ne pas traduire mécaniquement l’infinitif latin par un infinitif français.','Le cas du relatif dépend de sa proposition.'],
[('Traduis.','Puer heri epistulam scripsit.','Hier, l’enfant a écrit une lettre. Scripsit : parfait.',''),
 ('Quel est le cas de quam ?','Puella quam vides soror mea est.','Accusatif féminin singulier, objet de vides.',''),
 ('Traduis.','Puto amicum venire.','Je pense que mon ami vient. Amicum sujet accusatif de venire.',''),
 ('Analyse la relative.','Magister laudat puerum qui legit.','Qui est nominatif masculin singulier, sujet de legit ; le maître félicite l’enfant qui lit.',''),
 ('Traduis les deux propositions.','Mater dixit puellam domi manere.','La mère a dit que la jeune fille restait à la maison. Dixit est parfait ; puellam sujet de manere.','')]),
mk(lat,'theme','Thème : de la phrase française à la phrase latine',
['Analyser la phrase française avant de chercher les mots latins.',
 'Le cas dépend de la fonction ; le verbe s’accorde avec son sujet.',
 'Dans une phrase simple, sujet-objet-verbe est un ordre usuel, sans être obligatoire.'],
[('Sujet + objet','Puella librum legit.'),('Destinataire','Puero librum do.'),('En ville','in urbe'),('Vers la ville','in urbem'),('Adjectif accordé','puella bona / puellae bonae')],
[('bonus, -a, -um','bon'),('novus, -a, -um','nouveau'),('urbs, urbis, f.','ville'),('hortus, -i, m.','jardin'),('ambulare, ambulo','marcher')],
[('Prépositions',p(lat('in urbe')+' indique un lieu où l’on se trouve, avec ablatif. '+lat('in urbem')+' indique un mouvement vers l’intérieur de la ville, avec accusatif.')),
 ('Accords',p('L’adjectif s’accorde en genre, nombre et cas : '+lat('librum novum')+', masculin accusatif singulier ; '+lat('puellae bonae')+' peut être nominatif pluriel féminin.'))],
'Magister discipulos bonos laudat. Discipuli in horto ambulant. Deinde in urbem eunt.',
p('« Je donne un livre nouveau à la jeune fille » : '+lat('Puellae librum novum do.')+' Le datif puellae marque la destinataire, librum novum l’objet accusatif, do la première personne.'),
['Analyser sujet, objet, destinataire et circonstance.','Relever les entrées lexicales et choisir le cas.','Accorder adjectifs et verbes, puis relire.'],
['Ne pas conserver les prépositions françaises au hasard.','Ne pas utiliser systématiquement nominatif pour les noms.'],
[('Traduis en latin : l’enfant lit un livre nouveau.','','Puer nominatif, librum novum accusatif.','Puer librum novum legit.'),
 ('Traduis : le maître donne un livre aux enfants.','','Pueris datif pluriel.','Magister pueris librum dat.'),
 ('Traduis : les jeunes filles marchent dans le jardin.','','In + ablatif pour le lieu.','Puellae in horto ambulant.'),
 ('Traduis : nous allons en ville.','','In + accusatif pour la direction, imus première personne pluriel.','In urbem imus.'),
 ('Traduis : les bons élèves écoutent le maître.','','Discipuli boni nominatif pluriel ; magistrum accusatif.','Discipuli boni magistrum audiunt.')]),
mk(lat,'lecture-explication','Lire et expliquer un texte latin',
['Identifier situation, personnage, genre et mouvement du passage.',
 'Appuyer chaque idée sur une forme ou un mot présent dans le texte.',
 'Distinguer le texte classique cité d’un texte créé pour s’entraîner.'],
[('Verbe de perception','video'),('Opposition','sed'),('Cause','quia'),('Temps','postea'),('Nom de l’auteur','Vergilius')],
[('pastor, pastoris, m.','berger'),('silva, -ae, f.','forêt'),('umbra, -ae, f.','ombre'),('fagus, -i, f.','hêtre'),('requiescere','se reposer')],
[('Passage original à expliquer',p('Dans le texte ci-dessous, le narrateur présente un berger et son environnement. L’opposition sed permet d’introduire une deuxième idée, puis postea indique l’évolution.')),
 ('Repère littéraire',p('Virgile (70–19 av. J.-C.), auteur des Bucoliques, des Géorgiques et de l’Énéide, fait entendre des voix pastorales. Dans la première Bucolique, le vers initial évoque Tityre à l’ombre d’un hêtre. Il faut lire la suite pour interpréter le contraste entre les bergers, sans transformer un vers isolé en résumé du poème.'))],
'Pastor in umbra arboris sedet. Silvam videt et aves audit. Sed amicus eum vocat. Postea ambo ad villam eunt.',
p('Dans '+lat('Sed amicus eum vocat')+', sed marque une transition et eum désigne le berger. Le passage passe d’une scène calme à un déplacement.'),
['Situer le passage ; repérer personnages et lieux.','Découper le texte en mouvements et citer des mots précis.','Rédiger une interprétation suivie, sans prêter d’intentions non attestées.'],
['Ne pas attribuer le texte d’entraînement à Virgile.','Ne pas remplacer l’analyse par une traduction seule.'],
[('Qui est le personnage initial ?','','Le berger, pastor.',''),
 ('Donne deux éléments du paysage ou de la perception.','','L’arbre et son ombre, la forêt, les oiseaux ; video et audio indiquent les perceptions.',''),
 ('Quel connecteur annonce un changement ?','','Sed, « mais » ; un ami appelle le berger.',''),
 ('Quel est le mouvement final ?','','Les deux personnages vont ensuite vers la maison de campagne.','Postea ambo ad villam eunt.'),
 ('Rédige deux phrases d’explication du texte original.','','La première partie installe une scène paisible par umbra, silvam et aves. La seconde introduit l’appel de l’ami, puis le départ conjoint ad villam.','')],
extra=f'<a href="{VIRGILE}">Virgile, Bucoliques 1, texte latin édité par J. B. Greenough (1880), Perseus</a>.'),
mk(lat,'versification','Versification et scansion : l’hexamètre',
['L’hexamètre dactylique latin comporte six pieds.',
 'Le dactyle vaut — ∪ ∪, le spondée — — ; le cinquième est généralement dactylique, le sixième — ×.',
 'Une syllabe est longue par nature ou lourde par position ; la métrique n’est pas l’accent tonique.'],
[('Dactyle','— ∪ ∪'),('Spondée','— —'),('Sixième pied','— ×'),('Exemple de découpage','D | D | D | S | D | — ×')],
[('pes, pedis','pied'),('versus, -us','vers'),('syllaba','syllabe'),('caesura','césure')],
[('Longueurs et positions',p('Un macron indique une voyelle longue par nature ; une diphtongue est en principe longue. Une voyelle suivie de deux consonnes peut faire une syllabe lourde, même à la limite des mots ; les groupes occlusive + liquide peuvent varier.')),
 ('Composer le schéma',table(['Pieds','1','2','3','4','5','6'],[['Schéma usuel','D/S','D/S','D/S','D/S','D','— ×']])+p('L’élision intervient souvent lorsqu’une voyelle ou une voyelle + m termine un mot devant un autre mot à initiale vocalique ou h + voyelle. La césure est une limite de mot située à l’intérieur d’un pied.'))],
'Schéma d’entraînement : — ∪ ∪ | — — | — ∪ ∪ | — — | — ∪ ∪ | — ×',
p('Virgile, première Bucolique, v. 1 : ')+block('Tityre, tu patulae recubans sub tegmine fagi',lat)+p('Scansion : '+lat('Tī-ty-re | tū-pa-tu | lae-re-cu | bāns-sub | teg-mi-ne | fā-gī')+'. D D D S D —×. La syllabe teg est lourde devant gm ; sub devant t. La dernière quantité compte comme anceps.'),
['Lire en syllabes et marquer les quantités connues.','Isoler le sixième pied puis le cinquième.','Former les six pieds et rechercher une césure possible.'],
['Ne pas confondre longueur de voyelle et lourdeur syllabique.','La limite des pieds n’est pas forcément une limite de mots.'],
[('Identifie — ∪ ∪.','','Un dactyle.',''),
 ('Identifie — —.','','Un spondée.',''),
 ('Combien de pieds dans un hexamètre ?','','Six.',''),
 ('Relève le cinquième pied dans le vers de Virgile ci-dessus.','','Teg-mi-ne ; dactyle, teg lourd par position.','teg-mi-ne'),
 ('Compte les dactyles et spondées dans les cinq premiers pieds du schéma d’entraînement.','','Pieds 1, 3 et 5 dactyliques ; pieds 2 et 4 spondaïques.','D | S | D | S | D')],
extra=f'<a href="{VIRGILE}">Virgile, Bucoliques 1.1, J. B. Greenough (1880), Perseus</a> (un vers du domaine public ; découpage pédagogique original).')
]

GREC_L1A = [
mk(gr,'cas-articles','Version : article, cas et fonctions',
['L’article grec s’accorde avec son nom en genre, nombre et cas.',
 'Nominatif : sujet ; accusatif : objet ; génitif : dépendance ; datif : destinataire, moyen, lieu selon la construction.',
 'L’article et la flexion permettent de lire un ordre des mots souple.'],
[('Nominatif','ὁ λόγος, ἡ χώρα, τὸ δῶρον'),('Accusatif','τὸν λόγον, τὴν χώραν, τὸ δῶρον'),('Génitif','τοῦ λόγου, τῆς χώρας, τοῦ δώρου'),('Datif','τῷ λόγῳ, τῇ χώρᾳ, τῷ δώρῳ'),('Pluriels nominatifs','οἱ λόγοι, αἱ χῶραι, τὰ δῶρα')],
[('ὁ λόγος','parole, discours'),('ἡ γραφή','écriture'),('τὸ βιβλίον','livre'),('ὁ διδάσκαλος','maître'),('ὁ μαθητής','élève')],
[('Lire les marques',table(['Cas','Masculin','Féminin','Neutre'],[[x,gr(y),gr(z),gr(w)] for x,y,z,w in [('Nom. sing.','ὁ','ἡ','τό'),('Acc. sing.','τόν','τήν','τό'),('Gén. sing.','τοῦ','τῆς','τοῦ'),('Dat. sing.','τῷ','τῇ','τῷ'),('Nom. pl.','οἱ','αἱ','τά'),('Acc. pl.','τούς','τάς','τά')]])),
 ('Formes identiques',p('Au neutre, nominatif et accusatif sont identiques. '+gr('τὸ βιβλίον')+' peut désigner le livre sujet ou objet ; la syntaxe tranche. Les accents isolés du tableau peuvent se modifier dans une phrase (aigu final devenant grave dans certains contextes).'))],
'Ὁ διδάσκαλος τὸ βιβλίον τῷ μαθητῇ δίδωσιν. Ὁ μαθητὴς τοὺς λόγους γράφει.',
p(gr('Ὁ διδάσκαλος τὸ βιβλίον τῷ μαθητῇ δίδωσιν.')+' Le sujet est ὁ διδάσκαλος, le complément direct τὸ βιβλίον, le destinataire τῷ μαθητῇ : le maître donne le livre à l’élève.'),
['Repérer le verbe conjugué.','Lire article et nom ensemble.','Déterminer les cas et les fonctions, puis traduire.'],
['Le grec ancien ne s’analyse pas comme le grec moderne.','Ne pas supposer que le premier mot soit toujours sujet.'],
[('Identifie le cas.','τοῦ λόγου','Génitif masculin singulier.',''),
 ('Identifie le genre et les deux cas possibles.','τὸ βιβλίον','Neutre singulier, nominatif ou accusatif.',''),
 ('Traduis.','Ὁ μαθητὴς γράφει τὸν λόγον.','L’élève écrit le discours.',''),
 ('Quel est le destinataire ?','Ὁ διδάσκαλος τῷ μαθητῇ βιβλίον δίδωσιν.','τῷ μαθητῇ est datif singulier, à l’élève.',''),
 ('Écris au nominatif pluriel « les discours ».','','Masculin pluriel.','οἱ λόγοι')]),
mk(gr,'verbes-propositions','Version : temps, participes et propositions',
['Le présent et l’imparfait expriment notamment un procès en cours ou habituel ; l’aoriste le présente globalement.',
 'Le participe possède un genre, un nombre, un cas et des marques verbales.',
 'Le pronom relatif dépend de sa fonction dans la relative ; une infinitive peut avoir un sujet accusatif.'],
[('Présent','γράφει'),('Imparfait','ἔγραφεν'),('Aoriste','ἔγραψεν'),('Participe présent','γράφων, γράφουσα, γράφον'),('Infinitive','λέγει τὸν μαθητὴν γράφειν')],
[('γράφω','écrire'),('λέγω','dire'),('ἀκούω','écouter, entendre'),('βούλομαι','vouloir'),('λύω','délier')],
[('Temps et aspect',p(gr('ἔγραφεν')+' « il écrivait » (imparfait) ; '+gr('ἔγραψεν')+' « il écrivit / a écrit » (aoriste). Les deux ont un augment en indicatif, mais des marques aspectuelles différentes.')),
 ('Participe et relative',p(gr('Ὁ μαθητὴς γράφων τοὺς λόγους μένει.')+' : l’élève reste, en écrivant les mots. '+gr('γράφων')+' est participe présent actif nominatif masculin singulier. '+gr('Ὁ μαθητὴς ὃν βλέπεις γράφει.')+' : l’élève que tu vois écrit. '+gr('ὃν')+' est l’objet de βλέπεις.')),
 ('Infinitive',p(gr('Λέγει τὸν μαθητὴν γράφειν.')+' : il dit que l’élève écrit. τὸν μαθητήν, accusatif, est sujet de γράφειν.'))],
'Ὁ μαθητὴς χθὲς ἔγραψεν. Ὁ διδάσκαλος λέγει τὸν μαθητὴν καλῶς γράφειν. Ὁ φίλος ὃν βλέπεις ἀκούει.',
p(gr('χθὲς ἔγραψεν')+' : « hier, il a écrit ». L’aoriste avec un repère de passé présente l’écriture comme un fait.'),
['Trouver les verbes conjugués et leurs terminaisons.','Distinguer participe, infinitif et relative.','Identifier sujet de chaque proposition puis traduire.'],
['L’aoriste ne signifie pas toujours simplement « passé bref ».','Ne pas traduire tout participe par un gérondif français sans contexte.'],
[('Identifie le temps.','ἔγραφεν','Imparfait indicatif actif, troisième personne singulier.',''),
 ('Identifie le temps.','ἔγραψεν','Aoriste indicatif actif, troisième personne singulier.',''),
 ('Traduis.','Ὁ μαθητὴς ὃν βλέπεις γράφει.','L’élève que tu vois écrit. ὃν est accusatif.',''),
 ('Identifie et traduis le participe.','Ὁ μαθητὴς γράφων μένει.','γράφων : présent actif nominatif masculin singulier ; l’élève reste en écrivant.',''),
 ('Traduis.','Λέγει τὸν μαθητὴν γράφειν.','Il dit que l’élève écrit ; sujet accusatif devant infinitif.','')]),
mk(gr,'theme','Thème : écrire des phrases grecques simples',
['Choisir les cas selon les fonctions avant l’ordre des mots.',
 'L’article s’accorde avec le substantif ; l’adjectif épithète se place notamment entre article et nom.',
 'Les prépositions régissent des cas précis.'],
[('Sujet + objet','Ὁ μαθητὴς τὸ βιβλίον βλέπει.'),('Lieu','ἐν τῇ οἰκίᾳ'),('Direction','εἰς τὴν οἰκίαν'),('Épithète','ὁ ἀγαθὸς μαθητής'),('Destinataire','τῷ μαθητῇ')],
[('ἀγαθός, -ή, -όν','bon'),('καλός, -ή, -όν','beau'),('ἡ οἰκία','maison'),('μένω','rester'),('βαίνω','aller, marcher')],
[('Accord',p('Pour « le bon élève », '+gr('ὁ ἀγαθὸς μαθητής')+'. Pour « la belle maison », '+gr('ἡ καλὴ οἰκία')+'. L’épithète s’accorde en cas, genre et nombre.')),
 ('Lieu et mouvement',p(gr('ἐν τῇ οἰκίᾳ')+' : dans la maison, datif. '+gr('εἰς τὴν οἰκίαν')+' : vers/dans la maison, accusatif. Attention à l’esprit et aux accents, en particulier dans les mots commençant par une voyelle.'))],
'Ὁ ἀγαθὸς μαθητὴς τὸ βιβλίον βλέπει. Ὁ φίλος ἐν τῇ οἰκίᾳ μένει. Ὁ διδάσκαλος εἰς τὴν οἰκίαν βαίνει.',
p('« Le maître donne un livre à l’élève » : '+gr('Ὁ διδάσκαλος βιβλίον τῷ μαθητῇ δίδωσιν.')+' Le livre indéfini peut être sans article ; le destinataire est au datif.'),
['Distinguer les fonctions de la phrase française.','Choisir les articles, cas et accords.','Vérifier préposition et verbe, puis accents.'],
['Le grec n’a pas d’article indéfini comparable à un/une.','ἐν ne régit pas ici l’accusatif.'],
[('Traduis : le bon élève écrit.','','Sujet, adjectif, verbe au singulier.','Ὁ ἀγαθὸς μαθητὴς γράφει.'),
 ('Traduis : l’élève voit le livre.','','Neutre accusatif singulier.','Ὁ μαθητὴς τὸ βιβλίον βλέπει.'),
 ('Traduis : l’ami reste dans la maison.','','ἐν + datif.','Ὁ φίλος ἐν τῇ οἰκίᾳ μένει.'),
 ('Traduis : le maître va dans la maison.','','εἰς + accusatif.','Ὁ διδάσκαλος εἰς τὴν οἰκίαν βαίνει.'),
 ('Traduis : le maître donne le livre à l’élève.','','Accusatif pour l’objet et datif pour le destinataire.','Ὁ διδάσκαλος τὸ βιβλίον τῷ μαθητῇ δίδωσιν.')]),
mk(gr,'explication-texte','Explication : thèmes, formes et interprétation',
['Identifier le genre, le thème et le locuteur.',
 'Justifier chaque interprétation par un mot ou une construction réellement présent.',
 'Distinguer l’original pédagogique du classique historique.'],
[('Opposition','ἀλλά'),('Coordination','καί'),('Suite du récit','ἔπειτα'),('Négation','οὐ'),('Voyage','ὁ νόστος')],
[('ὁ φίλος','ami'),('ἡ θάλαττα','mer (attique)'),('ἡ νῆσος','île'),('ὁ νόστος','retour'),('ἡ μοῦσα','muse')],
[('Lire une progression',p('Dans le texte original, le premier mouvement décrit un voyage, le deuxième introduit un souci, le troisième un espoir. Les connecteurs '+gr('ἀλλά')+' et '+gr('ἔπειτα')+' contribuent au découpage.')),
 ('Repère littéraire : Homère',p('L’Odyssée est une épopée grecque ancienne traditionnellement attribuée à Homère ; elle raconte les épreuves et le retour d’Ulysse. L’invocation initiale à la Muse inscrit le récit dans une tradition poétique. Le premier vers est étudié dans la fiche de scansion.'))],
'Ὁ νεανίας τὴν θάλατταν βλέπει καὶ τὴν νῆσον ζητεῖ. Ἀλλὰ ὁ ἄνεμος μέγας ἐστίν. Ἔπειτα ὁ νεανίας ἐλπίζει εἰς τὴν νῆσον ἀφικέσθαι.',
p('Le premier mouvement présente le voyageur, la mer et l’île. '+gr('ἀλλά')+' introduit l’obstacle du vent ; '+gr('ἐλπίζει')+' fait apparaître l’espoir d’arriver.'),
['Situer le passage et identifier les mots lexicaux.','Délimiter les mouvements avec les connecteurs.','Interpréter puis justifier à partir des mots du texte.'],
['Le texte créé ici n’est pas extrait d’Homère.','Ne pas confondre une allusion littéraire et une preuve textuelle.'],
[('Qui est le personnage principal ?','','Le jeune homme, ὁ νεανίας.',''),
 ('Relève deux mots du champ lexical du voyage en mer.','','θάλατταν, la mer, et νῆσον, l’île.',''),
 ('Quel mot introduit le problème ?','','Ἀλλά, « mais » ; le vent est fort.',''),
 ('Qu’annonce la dernière phrase ?','','Le jeune homme espère arriver à l’île.',''),
 ('Rédige un bref commentaire sur le thème.','','Le passage évoque un voyage confronté à un obstacle naturel. L’opposition ἀλλά et le verbe ἐλπίζει font progresser le texte de la difficulté vers l’espoir.','')],
extra=f'<a href="{HOMERE}">Homère, Odyssée I, édition A. T. Murray (1919), Perseus</a>.'),
mk(gr,'scansion','Versification et scansion homériques',
['L’hexamètre est constitué de six pieds : dactyles et spondées, avec une fin — ×.',
 'En grec η et ω sont longues, ε et ο brèves par nature ; α, ι, υ varient.',
 'Les diphtongues sont généralement longues ; la poésie homérique admet des particularités (correption, quantités par position).'],
[('Dactyle','— ∪ ∪'),('Spondée','— —'),('Sixième pied','— ×'),('Longues naturelles','η, ω'),('Brèves naturelles','ε, ο')],
[('ἔπος','vers, parole épique'),('ἡ μοῦσα','Muse'),('ὁ ῥυθμός','rythme'),('ἡ συλλαβή','syllabe')],
[('Schéma du vers',table(['Pied','1','2','3','4','5','6'],[['Usuel','D/S','D/S','D/S','D/S','D','— ×']])+p('Une syllabe à voyelle brève peut être lourde par position devant plusieurs consonnes. Le groupe occlusive + liquide a parfois un traitement variable.')),
 ('Particularités',p('La correption épique permet à une voyelle longue ou diphtongue finale de compter brève devant une voyelle initiale, selon le vers. La césure est une limite de mot située à l’intérieur d’un pied. Le découpage métrique peut traverser les mots.'))],
'Schéma d’entraînement : — ∪ ∪ | — — | — ∪ ∪ | — ∪ ∪ | — ∪ ∪ | — ×',
p('Homère, Odyssée I, 1 : ')+block('ἄνδρα μοι ἔννεπε, μοῦσα, πολύτροπον, ὃς μάλα πολλὰ',gr)+p('Découpage : '+gr('ἄν-δρα-μοι | ἔν-νε-πε | μοῦ-σα-πο | λύ-τρο-πον | ὃς-μά-λα | πολ-λὰ')+'. Cinq dactyles et le pied final —×. μοι est abrégé devant ἔν par correption ; λύ est long par position devant τρ dans ce vers ; la syllabe ὃς est lourde devant μ.'),
['Découper le vers en syllabes.','Marquer les voyelles longues et les syllabes lourdes.','Constituer six pieds, vérifier les licences métriques.'],
['Ne pas déduire la quantité du seul accent grec.','Ne pas compter les mots plutôt que les pieds.','La correption ne s’applique pas mécaniquement à toute diphtongue devant voyelle.'],
[('Quel pied est formé de — ∪ ∪ ?','','Dactyle.',''),
 ('Nomme les deux voyelles longues par nature.','','Êta et oméga.','η, ω'),
 ('Combien de pieds possède l’hexamètre ?','','Six.',''),
 ('Pourquoi μοι est-il bref dans le premier pied du vers étudié ?','','La correption épique abrège la diphtongue finale devant la voyelle initiale du mot suivant.','μοι ἔννεπε'),
 ('Relève le cinquième pied et identifie sa structure.','','ὃς-μά-λα, un dactyle. ὃς est lourd devant μ ; les deux autres syllabes sont brèves.','ὃς-μά-λα')],
extra=f'<a href="{HOMERE}">Homère, Odyssée I.1, A. T. Murray (1919), Perseus</a> (un vers du domaine public ; découpage pédagogique original).')
]

for _c in LATIN_L1:
    _c['source'] += ' Grammaire de référence : <a href="https://grammars.alpheios.net/allen-greenough/quantity.htm">Allen &amp; Greenough (1903), quantité</a> ; <a href="https://grammars.alpheios.net/allen-greenough/inflection.htm">flexion</a>.'
for _c in GREC_L1A:
    _c['source'] += ' Grammaire de référence : <a href="https://ccel.org/ccel/smyth/grammar/html/smyth_1e_uni.htm">H. W. Smyth, Greek Grammar (1920)</a>.'
