# -*- coding: utf-8 -*-
"""Première S2 – SVT : les 28 leçons du référentiel national 2015, pp. 66-67, 69-86."""
from copy import deepcopy
from .modele import hl, dt, fig
from .premiere_svt_l2 import SVT_L2, make, svg, PROG
from .premiere_svt_s1 import SVT_S1, extend, caryotype
from .premiere_svt import SVT_ALL

def s2(c,n,h,p,slug=None,title=None):
    a=deepcopy(c)
    a.update(niveau="Première",sous=f"Fiche leçon · Première S2 · SVT · Leçon {n} · {h} h",
       titre=title or a['titre'],slug=slug or a['slug'],exo_anchor=True)
    extra=""
    if " Autres références institutionnelles" in a["source"]:
        extra=" Autres références institutionnelles"+a["source"].split(" Autres références institutionnelles",1)[1]
    a["source"]=f'Fiche non officielle, exercices originaux. <a href="{PROG}#page={p}">Programme national SVT, Inspection générale de l’Éducation et de la Formation, septembre 2015, p. {p}</a> (tableau global pp. 66–67).'+extra
    return a
def fresh(n,t,slug,h,p,**kw):
    return s2(make(n,t,slug,h,p,**kw),n,h,p)
def old(slug,n,h,p,title):
    c=next(x for x in SVT_ALL if x["slug"]==slug)
    a=s2(c,n,h,p,title=title)
    a["repere_title"]="Repères essentiels";a["repere_columns"]=["Notion","À connaître"]
    return a
MOUV=fresh(4,"Les mouvements cellulaires","mouvements-cellulaires",2,71,
retenir=["Les mouvements extracellulaires déplacent une cellule entière ou déplacent le milieu autour d’elle ; les cils et flagelles participent à ces mouvements.",
 "Le mouvement intracellulaire peut déplacer des constituants du cytoplasme : la cyclose en est un exemple.",
 "La direction et la vitesse observées dépendent du repère, et un mouvement peut nécessiter un apport d’énergie."],
reperes=[("Cils","Prolongements souvent courts et nombreux"),("Flagelle eucaryote","Prolongement généralement plus long"),("Cyclose","Circulation du cytoplasme et de certains organites"),("Vitesse moyenne","distance / durée")],
vocab=["<b>Motilité</b> : capacité de mouvement.","<b>Cytosquelette</b> : réseau interne de filaments.","<b>Cyclose</b> : mouvement cytoplasmique observable, notamment chez certaines cellules végétales."],
sections=[("Mouvements de cellules",fig(svg("Cils, flagelle et cyclose",'<ellipse cx="70" cy="58" rx="38" ry="25" fill="#dbeafe" stroke="#1d4ed8"/><g stroke="#1d4ed8" stroke-width="2"><path d="M37 46 L25 38 M49 34 L44 22 M68 33 V19 M86 35 L92 22 M103 45 L115 36 M38 72 L25 81 M55 80 L50 93 M75 82 V96 M95 75 L104 88"/></g><text x="19" y="115">Cils</text><ellipse cx="207" cy="58" rx="32" ry="21" fill="#dcfce7" stroke="#15803d"/><path d="M239 58 Q258 34 277 58 T315 58 T349 51" stroke="#15803d" stroke-width="3" fill="none"/><text x="201" y="115">Flagelle</text><rect x="15" y="130" width="330" height="70" rx="9" fill="#eef2ff" stroke="#64748b"/><path d="M50 173 Q35 141 103 144 H257 Q325 145 305 174 Q290 188 230 186 H106 Q62 186 50 173" stroke="#0f766e" stroke-width="2" fill="none"/><path d="M157 138 L168 144 L157 150 M190 180 L179 186 L190 192" stroke="#0f766e" fill="none" stroke-width="2"/><text x="149" y="168">Cyclose</text>',211),"Schémas cellulaires eucaryotes, non à l’échelle.")+"<p>Les cils battent de manière coordonnée et peuvent déplacer une cellule ou un fluide. Un flagelle eucaryote peut contribuer au déplacement, par exemple chez un spermatozoïde. Des cellules peuvent aussi se déplacer par déformations de leur contour. Il ne faut pas confondre ces structures avec les flagelles bactériens qui ont une organisation différente.</p>"),
 ("Mouvements internes","<p>Dans certaines cellules végétales, on observe des organites entraînés par des mouvements du cytoplasme (cyclose). Le cytosquelette participe à l’organisation et aux transports internes. Un déplacement apparent peut aussi venir du mouvement du document ou du repère ; l’analyse de positions successives doit tenir compte de l’échelle et du temps.</p>")],
exemples=[("Positions fictives","Un organite parcourt 24 µm en 12 s le long d’un trajet simple. Sa vitesse moyenne vaut <b>2 µm/s</b>.")],
methode=["Identifier la structure ou l’objet mobile.","Distinguer mouvement de cellule et mouvement intracellulaire.","Mesurer trajet et durée avec les unités adaptées."],
pieges=["Confondre cil et flagelle bactérien.","Déduire une vitesse instantanée à partir d’une distance totale.","Confondre mouvement de cytoplasme et déplacement de cellule entière."],
exercices=[("Un organite se déplace dans une cellule végétale sans que le contour bouge. Quel phénomène ?","Mouvement intracellulaire ; la <b>cyclose</b> peut l’expliquer."),
 ("Une cellule porte de nombreux courts prolongements mobiles. Quelle structure ?","<b>Cils</b> dans le modèle eucaryote."),
 ("Un objet parcourt 50 µm en 5 s. Vitesse moyenne ?","50/5 = <b>10 µm/s</b>."),
 ("Une vidéo montre 4 images espacées régulièrement de 2 s. Durée entre première et quatrième ?","3 intervalles de 2 s = <b>6 s</b>."),
 ("Une cellule entière avance pendant qu’un organite se déplace dans son cytoplasme. Les deux mouvements sont-ils identiques ?","Non : l’un est relatif au milieu extérieur et l’autre est intracellulaire."),
 ("Pourquoi une barre d’échelle est-elle indispensable à une mesure sur image agrandie ?","Elle relie les dimensions du document aux dimensions réelles.")])
DIV=s2(SVT_S1[5],7,4,73,slug="mitose",title="La division cellulaire")
# La fiche S2 distingue la division (leçon 7) des chromosomes (leçon 8).
DIV["sections"]=[DIV["sections"][0],DIV["sections"][-1]]
DIV["retenir"]=DIV["retenir"][:2]+["La mitose et la cytocinèse sont distinctes : séparation nucléaire puis partage cytoplasmique."]
DIV["formules"]=[x for x in DIV["formules"] if not any(w in x[0] for w in ["Caryotype","Autosome","Garniture"])]
DIV["exercices"]=[
("Classer télophase, anaphase, prophase, métaphase.","<b>Prophase → métaphase → anaphase → télophase</b>."),
("Une cellule 2n=6 termine S. Combien de chromosomes et chromatides ?","<b>6 chromosomes, 12 chromatides</b>."),
("Quantité d’ADN en G1 : 5 unités. Valeur en G2 et chez chaque fille ?","G2 : <b>10 unités</b> ; chaque cellule fille : <b>5 unités</b>."),
("Une cellule forme une cloison au centre plutôt qu’un sillon périphérique au cours du partage cytoplasmique. Que suggère-t-on ?","Une cytocinèse de <b>cellule végétale</b>, où une plaque cellulaire se forme."),
("Une cellule en métaphase possède quatre chromosomes doubles. Combien de chromatides ?","<b>8 chromatides</b>."),
("Sur 100 cellules observées, 12 sont en mitose. Indice mitotique ?","12/100 × 100 = <b>12 %</b>. Ce taux observé ne suffit pas à déterminer la durée absolue de la mitose."),
("Sur un document, la quantité d’ADN croît alors que les chromosomes ne sont pas encore condensés. Phase ?","Phase S de l’interphase, où l’ADN est répliqué.")]
DIV["methode"]=["Repérer la disposition des chromosomes et la phase.","Distinguer chromosomes dupliqués et chromatides.","Comparer les documents de cellules végétales et animales."]
DIV["pieges"]=["Doubler le nombre de chromosomes en phase S.","Inclure l’interphase parmi les phases de la mitose.","Confondre cytocinèse et séparation des noyaux."]
CHROM=fresh(8,"Les chromosomes","chromosomes",2,74,
retenir=["Les chromosomes sont constitués d’ADN associé à des protéines ; ils se condensent lors de la division.",
 "Le nombre de chromosomes se compte par centromères. Le caryotype les ordonne par taille et critères structuraux.",
 "Une anomalie de nombre ou de structure peut être visible au caryotype ; toutes les anomalies génétiques ne le sont pas."],
reperes=[("Chromosome simple","Une chromatide"),("Chromosome dupliqué","Deux chromatides sœurs reliées avant leur séparation"),("2n","Deux jeux chromosomiques dans une cellule diploïde typique"),("Trisomie / monosomie","Une copie supplémentaire / une copie manquante"),("Délétion / translocation","Perte de fragment / transfert de segment")],
vocab=["<b>Centromère</b> : région chromosome associée à la séparation.","<b>Caryotype</b> : classement des chromosomes.","<b>Gonosome</b> : chromosome sexuel ; autosome : autre chromosome."],
sections=[("La garniture",fig(caryotype,"Caryotypes fictifs : deux paires dans le modèle de référence, trois copies d’une paire dans le modèle anormal.")+"<p>Une cellule humaine somatique typique possède 46 chromosomes : 44 autosomes et deux gonosomes. Un chromosome dupliqué comporte deux chromatides ; le nombre de chromosomes ne double pas lors de la phase S.</p>"),
 ("Méthodes et anomalies","<p>Les documents de métaphase montrent des chromosomes condensés que l’on peut classer selon taille, aspect et centromère. Une trisomie modifie le nombre de copies, une délétion enlève un fragment et une translocation déplace un fragment. Un caryotype ne constitue pas un diagnostic complet ni une prédiction des caractéristiques d’une personne.</p>")],
exemples=[("Garniture fictive","Un modèle possède trois paires d’autosomes et une paire sexuelle : 2n = 8. Une trisomie d’une paire autosomique donne 9 chromosomes.")],
methode=["Compter les centromères.","Regrouper chromosomes homologues.","Identifier écarts de nombre ou de structure avec prudence."],
pieges=["Confondre paire homologue et chromatides sœurs.","Prendre ADN dupliqué pour deux chromosomes.","Interpréter excessivement un caryotype."],
exercices=[("Une cellule 2n=10 termine S. Chromosomes et chromatides ?","<b>10 chromosomes, 20 chromatides</b>."),
 ("Un modèle de 2n=6 possède une copie de plus de la paire 2. Combien ?","<b>7 chromosomes</b>, trisomie modèle."),
 ("Une cellule humaine typique 46,XX présente combien d’autosomes ?","<b>44</b>."),
 ("Distinguer délétion et translocation.","Une délétion perd un fragment ; une translocation implique un transfert de segment chromosomique."),
 ("Un caryotype sans anomalie visible garantit-il que chaque séquence d’ADN est identique à la référence ?","Non ; des variations moléculaires peuvent ne pas être visibles au caryotype."),
 ("Un chromosome est dédoublé et porte deux chromatides. Combien de chromosomes compte-t-on ?","<b>Un</b> chromosome dupliqué, compté par centromère.")])
FOOD=fresh(9,"Les aliments chez l’espèce humaine","aliments-humains",3,74,
retenir=["L’alimentation varie selon les régions, les saisons, les cultures et la disponibilité.",
 "Les aliments complexes apportent plusieurs constituants : glucides, lipides, protéines, vitamines, eau et sels minéraux.",
 "Une classification par constituants et rôles est un outil pédagogique ; un même aliment peut avoir plusieurs rôles."],
reperes=[("Glucides","Source d’énergie"),("Lipides","Énergie, membranes, certains précurseurs"),("Protéines","Acides aminés, structures et fonctions"),("Eau et minéraux","Milieu et fonctions physiologiques"),("Vitamines","Rôles régulateurs ; pas de calorie énergétique directe")],
vocab=["<b>Aliment</b> : produit consommé.","<b>Aliment simple</b> : constituant au sens scolaire.","<b>Régime alimentaire</b> : ensemble des habitudes alimentaires."],
sections=[("Diversité des aliments","<p>Au Sénégal, riz, mil, sorgho, poisson, niébé, arachides, légumes et fruits illustrent une diversité d’aliments disponibles selon les régions et les habitudes. Aucun aliment ne se résume à un seul constituant ; le niébé apporte notamment protéines et glucides. Les graphiques de composition doivent préciser les quantités et l’état cru ou cuit.</p>"),
 ("Composition fictive",fig(svg("Exemple fictif de composition massique d’un aliment",'<text x="13" y="20" font-weight="bold">Modèle pour 100 g d’aliment</text><g font-size="12"><text x="13" y="51">Eau</text><rect x="120" y="37" width="180" height="18" fill="#38bdf8"/><text x="305" y="51">60 g</text><text x="13" y="86">Glucides</text><rect x="120" y="72" width="75" height="18" fill="#f59e0b"/><text x="201" y="86">25 g</text><text x="13" y="121">Protéines</text><rect x="120" y="107" width="30" height="18" fill="#22c55e"/><text x="156" y="121">10 g</text><text x="13" y="156">Lipides</text><rect x="120" y="142" width="12" height="18" fill="#a78bfa"/><text x="139" y="156">4 g</text><text x="13" y="191">Minéraux</text><rect x="120" y="177" width="3" height="18" fill="#64748b"/><text x="132" y="191">1 g</text></g>',207),"Valeurs inventées uniquement pour apprendre à lire une composition (somme = 100 g).")+"<p>La composition peut être déterminée par des analyses et des tables nutritionnelles. Les documents scolaires associent des tests à des constituants, mais les résultats doivent être confrontés à des références et ne donnent pas automatiquement une quantité.</p>")],
exemples=[("Lire une étiquette fictive","10 g de protéines pour 100 g d’aliment ; dans 150 g, 10×150/100 = <b>15 g</b>.")],
methode=["Distinguer aliments et constituants.","Lire la quantité de référence et l’unité.","Classer sans dire qu’un aliment n’a qu’une fonction."],
pieges=["Comparer masses sans référence identique.","Confondre vitamine et source énergétique directe.","Prendre des chiffres fictifs pour une table réelle."],
exercices=[("Citer trois aliments consommés au Sénégal, en précisant que leur composition est multiple.","Exemples : mil, niébé, poisson."),
 ("Dans le graphique fictif, quel constituant est majoritaire ?","<b>L’eau (60 g)</b>."),
 ("Dans 200 g du modèle, masse de glucides ?","25×2 = <b>50 g</b>."),
 ("Calculer la somme des constituants représentés.","60+25+10+4+1 = <b>100 g</b>."),
 ("Pourquoi le niébé ne peut-il pas être classé uniquement comme protéine ?","Il contient plusieurs constituants, notamment glucides et protéines."),
 ("Citer deux constituants minéraux ou non énergétiques de l’alimentation.","Eau et sels minéraux ; vitamines également non énergétiques.")])
BESOINS=fresh(14,"Les besoins de l’organisme","besoins-organisme",2,77,
retenir=["Les besoins de l’organisme concernent matière et énergie : croissance, renouvellement, fonctionnement et activité.",
 "Les besoins énergétiques varient selon l’âge, la taille, l’activité, l’environnement et le contexte individuel.",
 "Un bilan énergétique scolaire compare apports et dépenses sur une durée commune ; un seul jour ne permet pas de juger la santé d’une personne."],
reperes=[("Glucides / protéines","≈ 17 kJ/g dans les exercices scolaires"),("Lipides","≈ 38 kJ/g"),("Bilan énergétique","Apports − dépenses"),("Débit énergétique","Énergie / durée"),("Eau, vitamines, sels minéraux","Nécessaires, mais pas de contribution énergétique dans le calcul")],
vocab=["<b>Apport énergétique</b> : énergie apportée par l’alimentation.","<b>Dépense énergétique</b> : énergie mobilisée par l’organisme.","<b>Bilan</b> : différence calculée sur la même durée."],
sections=[("Besoins en matière et énergie","<p>Les matières organiques apportent des éléments de construction et des ressources énergétiques ; eau et minéraux participent au fonctionnement de l’organisme. Le métabolisme de repos mobilise de l’énergie même sans activité physique. L’activité, la croissance et l’environnement modifient les besoins.</p>"),
 ("Modèle de bilan",fig(svg("Exemple fictif d’apports et dépenses énergétiques",'<text x="12" y="23">Énergie quotidienne (kJ)</text><path d="M37 33 V170 H340" stroke="#334155" fill="none" stroke-width="2"/><text x="6" y="169">0</text><text x="2" y="57">10 000</text><path d="M37 54 H340" stroke="#cbd5e1" stroke-dasharray="4 3"/><rect x="95" y="66" width="70" height="104" fill="#16a34a"/><rect x="215" y="78" width="70" height="92" fill="#d97706"/><text x="108" y="61">9 000</text><text x="229" y="73">8 000</text><text x="100" y="189">Apports</text><text x="211" y="189">Dépenses</text>',204),"Données fictives, non recommandations alimentaires : bilan +1 000 kJ.")+"<p>Pour les exercices, utiliser les coefficients approchés 17 kJ/g pour glucides et protéines, 38 kJ/g pour lipides. Les valeurs sont des modèles d’énergie métabolisable, non des mesures individuelles de besoins.</p>")],
exemples=[("Calcul fictif","300 g de glucides, 60 g de protéines et 50 g de lipides : 300×17 + 60×17 + 50×38 = <b>8 020 kJ</b>. Pour une dépense modélisée de 8 500 kJ, bilan −480 kJ.")],
methode=["Identifier la période et unités.","Multiplier masses par coefficients.","Comparer apports/dépenses sans tirer de diagnostic."],
pieges=["Mélanger kJ et kcal.","Attribuer une énergie calorique à l’eau.","Confondre bilan d’une journée avec diagnostic nutritionnel."],
exercices=[("100 g de glucides dans un modèle donnent combien d’énergie ?","100×17 = <b>1 700 kJ</b>."),
 ("20 g de lipides donnent combien ?","20×38 = <b>760 kJ</b>."),
 ("10 g de protéines et 30 g de glucides : énergie ?","40×17 = <b>680 kJ</b>."),
 ("Apports 9 000 kJ, dépenses 8 000 kJ. Bilan ?","<b>+1 000 kJ</b> dans ce modèle."),
 ("Une dépense est indiquée en kJ/j et l’apport en kJ pour 3 jours. Peut-on comparer directement ?","Non, ramener les deux à la même durée."),
 ("Pourquoi deux personnes n’ont-elles pas exactement le même besoin énergétique ?","Leur activité, âge, croissance, physiologie et autres facteurs diffèrent.")])
RATIONS=fresh(15,"Les rations alimentaires","rations-alimentaires",2,78,
retenir=["Une ration alimentaire est ce qui est consommé sur une période, souvent une journée.",
 "Une ration équilibrée vise à couvrir quantité d’énergie et qualité/diversité des nutriments adaptés aux besoins.",
 "Des apports durablement inadaptés peuvent avoir des effets sur la santé ; un dossier scolaire ne permet pas de diagnostiquer une personne."],
reperes=[("Ration équilibrée","Diversité et adéquation des quantités"),("Facteurs de variation","Âge, activité, croissance, disponibilité, contexte"),("Carence","Apport insuffisant durable d’un nutriment"),("Excès","Apport durablement excessif au regard des besoins")],
vocab=["<b>Ration</b> : ensemble des aliments consommés pendant une durée.","<b>Carence</b> : insuffisance d’un nutriment.","<b>Diversité</b> : variété d’aliments et constituants."],
sections=[("Analyse d’une ration","<p>La qualité nutritionnelle ne se résume pas à l’énergie : protéines, minéraux, vitamines, eau et autres constituants sont nécessaires. Des repas composés d’aliments disponibles localement peuvent être diversifiés. Les activités scolaires utilisent des données fictives et ne proposent aucun régime personnalisé.</p>"),
 ("Comparer des apports fictifs",fig(svg("Comparaison de deux rations fictives",'<text x="15" y="23" font-weight="bold">Ration A</text><rect x="15" y="34" width="225" height="28" fill="#f59e0b"/><rect x="240" y="34" width="50" height="28" fill="#22c55e"/><rect x="290" y="34" width="55" height="28" fill="#8b5cf6"/><text x="15" y="91" font-weight="bold">Ration B</text><rect x="15" y="103" width="183" height="28" fill="#f59e0b"/><rect x="198" y="103" width="64" height="28" fill="#22c55e"/><rect x="262" y="103" width="83" height="28" fill="#8b5cf6"/><rect x="15" y="155" width="12" height="12" fill="#f59e0b"/><text x="33" y="166">Glucides</text><rect x="135" y="155" width="12" height="12" fill="#22c55e"/><text x="153" y="166">Protéines</text><rect x="261" y="155" width="12" height="12" fill="#8b5cf6"/><text x="279" y="166">Lipides</text><text x="15" y="191">Parts d’énergie fictives, pas de cible à suivre</text>',207),"Les parts relatives ne montrent ni la quantité d’énergie totale ni les micronutriments.")+"<p>Des déficits ou excès prolongés peuvent affecter le fonctionnement. Par exemple, une carence en fer peut contribuer à certaines anémies, mais le diagnostic est médical. Une ration donnée doit être évaluée avec le contexte et plusieurs types de données, non une seule proportion.</p>")],
exemples=[("Calcul fictif","Une ration A contient 250 g de glucides, 80 g de protéines, 50 g de lipides. Modèle : 250×17 + 80×17 + 50×38 = <b>7 510 kJ</b>.")],
methode=["Calculer l’énergie totale sur la période.","Repérer les catégories d’aliments et nutriments.","Identifier les informations manquantes avant de conclure."],
pieges=["Assimiler ration à un menu imposé à tous.","Confondre part (%) et quantité.","Déduire une maladie d’un seul repas."],
exercices=[("Deux rations fournissent la même énergie mais l’une manque durablement de certains minéraux. Sont-elles équivalentes ?","Non : l’équilibre inclut la qualité et les micronutriments."),
 ("Pourquoi la ration d'un adolescent actif et celle d'un adulte sédentaire peuvent-elles différer ?","Croissance et activité influencent les besoins ; ils dépendent du contexte."),
 ("Avec 200 g de glucides, 60 g de protéines, 40 g de lipides, calculer l’énergie modèle.","200×17 + 60×17 + 40×38 = <b>5 940 kJ</b>."),
 ("En supposant 4 000 kJ apportés sous forme de glucides sur 8 000 kJ totaux, part ?","4 000/8 000×100 = <b>50 %</b>."),
 ("Un document fictif indique faible diversité alimentaire et manque d’un nutriment. Quel problème peut-on évoquer ?","Un risque d’apport insuffisant durable ; aucune conclusion clinique sans autre évaluation."),
 ("Le diagramme des parts énergétiques suffit-il à évaluer une ration ?","Non ; il manque quantité totale, eau, vitamines, minéraux et besoins de la personne.")])
MAP=fresh(17,"Étude de la carte géologique","carte-geologique",2,79,
retenir=["Une carte géologique représente la distribution des formations et structures géologiques en surface (ou sous couvert interprété).",
 "Échelle, courbes de niveau, points cotés, légende et symboles sont indispensables pour la lire.",
 "Une coupe s’appuie sur un profil topographique et les contacts géologiques ; l’interprétation du sous-sol doit rester cohérente avec les données."],
reperes=[("1:50 000","1 cm sur carte = 500 m réels"),("Courbe de niveau","Points de même altitude"),("Équidistance","Différence d’altitude entre courbes successives"),("Légende","Code des formations et structures"),("Coupe","Profil vertical interprété")],
vocab=["<b>Affleurement</b> : roche visible en surface.","<b>Pendage</b> : inclinaison d’une surface géologique.","<b>Point coté</b> : altitude indiquée numériquement."],
sections=[("Carte, échelle et profil",fig(svg("Carte géologique fictive et ligne de coupe A-B",'<rect x="12" y="12" width="336" height="112" rx="6" fill="#fde68a" stroke="#334155"/><path d="M106 12 L156 124 H244 L194 12Z" fill="#86efac" stroke="#334155"/><path d="M244 12 L295 124 H348 V12Z" fill="#93c5fd" stroke="#334155"/><path d="M12 41 Q150 18 348 49 M12 79 Q150 57 348 87" fill="none" stroke="#64748b" stroke-dasharray="4 3"/><text x="18" y="40">100 m</text><text x="18" y="78">120 m</text><path d="M28 105 L334 27" stroke="#7c2d12" stroke-width="2.5"/><text x="15" y="116">A</text><text x="335" y="24">B</text><text x="19" y="146" font-weight="bold">Légende</text><rect x="20" y="157" width="13" height="12" fill="#fde68a"/><text x="39" y="168">Formation 1</text><rect x="140" y="157" width="13" height="12" fill="#86efac"/><text x="159" y="168">Formation 2</text><rect x="260" y="157" width="13" height="12" fill="#93c5fd"/><text x="279" y="168">Form. 3</text><text x="20" y="195">Carte fictive : échelle donnée dans l’énoncé</text>',211),"Les couleurs indiquent les formations ; les courbes pointillées représentent des altitudes.")+"<p>Le profil topographique reporte les altitudes rencontrées le long de la ligne A–B. Sur la coupe, on ajoute les limites de formations et leur prolongement raisonné avec les indications de pendage. Les couleurs de ce schéma n’ont pas de signification universelle : consulter la légende de chaque carte.</p>"),
 ("Interpréter sans inventer","<p>Des courbes de niveau rapprochées indiquent une pente plus forte à équidistance identique. Un pendage figuré par un symbole donne une direction d’inclinaison ; sans pendage ni autres informations, plusieurs coupes peuvent être possibles. Une carte géologique ne suffit pas toujours à établir la forme des couches en profondeur.</p>")],
exemples=[("Calcul d’échelle","À 1:25 000, une distance cartographique de 4 cm donne 4×25 000 cm = 100 000 cm = <b>1 km</b>.")],
methode=["Lire orientation, échelle et légende.","Reporter points cotés et intersections avec courbes et contacts.","Proposer une coupe compatible avec les indices disponibles."],
pieges=["Confondre limite géologique et courbe de niveau.","Faire une coupe sans profil topographique.","Prétendre qu'une interprétation unique est certaine avec données insuffisantes."],
exercices=[("Carte 1:50 000, distance mesurée 6 cm. Distance réelle ?","6×50 000 cm = <b>3 km</b>."),
 ("Courbes 100, 120, 140 m : équidistance ?","<b>20 m</b>."),
 ("Deux courbes sont proches l’une de l’autre, avec même équidistance qu’ailleurs. Pente ?","Elle est <b>plus forte</b> dans la zone rapprochée."),
 ("Dans le schéma, combien de formations en légende ?","<b>Trois</b>; elles sont distinguées par des couleurs fictives."),
 ("Pourquoi la coupe commence-t-elle par le profil topographique ?","Il situe la surface et les altitudes le long du trajet."),
 ("Une carte montre un contact mais aucune indication de pendage ni sondage. Peut-on connaître avec certitude le prolongement profond ?","Non, plusieurs interprétations peuvent convenir.")])
SENGEOL=fresh(18,"La géologie du Sénégal","geologie-senegal",2,80,
retenir=["Les formations géologiques du Sénégal sont diverses : vaste bassin sédimentaire à l’ouest, formations de socle à l’est et sud-est, zone de transition.",
 "Le socle comprend des terrains anciens, souvent magmatiques ou métamorphiques ; le bassin sédimentaire résulte d’une histoire de dépôts.",
 "Les cartes et documents lithologiques permettent de relier roches, âge relatif, histoire et localisation ; ne pas confondre domaine géologique et ressource exploitée."],
reperes=[("Bassin sédimentaire sénégalo-mauritanien","Ouest et grande partie du territoire"),("Craton ouest-africain","Est/sud-est, terrains anciens"),("Zone de transition","Centre-sud, formations intermédiaires"),("Affleurements basaltiques","Certaines zones occidentales, notamment région de Dakar")],
vocab=["<b>Bassin sédimentaire</b> : domaine où se sont accumulés des sédiments.","<b>Socle</b> : ensemble rocheux ancien sous des couvertures plus récentes.","<b>Craton</b> : portion ancienne et relativement stable de continent."],
sections=[("Localisation schématique",fig(svg("Transect conceptuel ouest-est du Sénégal",'<text x="16" y="24" font-weight="bold">Ouest</text><text x="308" y="24" font-weight="bold">Est</text><rect x="13" y="38" width="155" height="95" rx="8" fill="#fde68a"/><text x="27" y="63" font-weight="bold">Bassin</text><text x="27" y="82">sédimentaire</text><text x="27" y="105">Dépôts stratifiés</text><rect x="173" y="38" width="81" height="95" rx="8" fill="#bae6fd"/><text x="184" y="62">Zone de</text><text x="179" y="82">transition</text><rect x="259" y="38" width="88" height="95" rx="8" fill="#bbf7d0"/><text x="271" y="63" font-weight="bold">Socle</text><text x="270" y="82">ancien</text><text x="267" y="104">Terrains</text><text x="267" y="120">anciens</text><path d="M15 157 H345 M337 151 L345 157 L337 163" stroke="#334155" stroke-width="2" fill="none"/><text x="15" y="184">Schéma conceptuel, pas une carte ni une coupe réelle</text>',200),"D’après les grandes unités décrites par le ministère ; limites et largeurs non géographiques.")+"<p>Le ministère de l’énergie, du pétrole et des mines distingue des domaines de socle, bassin sédimentaire et transition. Le bassin contient des successions de roches sédimentaires ; le socle oriental inclut notamment roches métamorphiques et magmatiques anciennes. Les formations basaltiques de l’ouest témoignent aussi d’épisodes magmatiques.</p>"),
 ("Caractères et histoire","<p>Les roches identifiées, leur structure, leur âge et leurs contacts permettent d’établir des étapes de l’histoire géologique. Les ressources d’une région dépendent de ces formations, mais les études de ressources sont distinctes : présence d’un minéral ne signifie pas automatiquement production commerciale.</p>")],
exemples=[("Interpréter un document","Un document de l’est montre un ensemble rocheux ancien avec roches métamorphiques et granitoïdes. Ce dossier est compatible avec un domaine de socle ; il ne suffit pas à définir précisément l’âge des unités.")],
methode=["Localiser la région avec une carte et sa légende.","Identifier les formations et indices lithologiques.","Distinguer observation, âge proposé et interprétation."],
pieges=["Prendre le schéma conceptuel pour une carte réelle.","Dire que tout l’ouest est uniquement sédimentaire.","Confondre domaine de socle et secteur minier actif."],
exercices=[("Quel grand ensemble domine l’ouest du Sénégal ?","Le <b>bassin sédimentaire sénégalo-mauritanien</b>."),
 ("Quel type de grand ensemble géologique trouve-t-on notamment vers l’est/sud-est ?","Le domaine de <b>socle ancien</b> lié au craton ouest-africain."),
 ("Quel ensemble assure une transition entre ces deux domaines ?","La <b>zone de transition</b> (située notamment au centre-sud)."),
 ("Une roche stratifiée est observée dans le bassin. Famille probable ?","Roche <b>sédimentaire</b>, à confirmer avec les autres critères."),
 ("Citer une preuve que la géologie de l’ouest n'est pas uniquement sédimentaire.","La présence d’affleurements basaltiques dans certaines zones de l’ouest."),
 ("Ce schéma permet-il de délimiter au kilomètre les trois domaines ?","Non : modèle conceptuel ; une carte géologique institutionnelle détaillée est nécessaire.")],
extra=' <a href="https://energie-mines.gouv.sn/geologie/">Ministère : géologie du Sénégal et domaines géologiques</a>.')
# L'adaptateur conserve aussi les références additionnelles géologiques.
SENGEOL["source"]+=' <a href="https://energie-mines.gouv.sn/geologie/">Ministère : géologie du Sénégal</a>.'
TYPES=fresh(19,"Les différents types de roches","types-roches",2,80,
retenir=["Les roches se classent selon leur genèse : magmatiques, sédimentaires, métamorphiques. Des roches résiduelles résultent de l’altération et de concentrations sur place.",
 "On distingue notamment roches endogènes formées en profondeur ou à partir de magma, et exogènes liées aux processus de surface.",
 "Texture, arrangement des minéraux, fossiles et structures aident à classer, mais plusieurs critères sont nécessaires."],
reperes=[("Magmatique","Solidification d’un magma"),("Plutonique","Refroidissement lent en profondeur"),("Volcanique","Refroidissement en surface ou près de celle-ci"),("Sédimentaire","Dépôt, précipitation ou accumulation biologique, puis consolidation éventuelle"),("Métamorphique","Transformation à l’état solide sous conditions nouvelles"),("Résiduelle","Produit d’altération et d’enrichissement local")],
vocab=["<b>Minéral</b> : constituant naturel défini notamment par composition et structure.","<b>Roche</b> : agrégat d’un ou plusieurs constituants.","<b>Texture</b> : organisation et dimensions des constituants."],
sections=[("Classer par genèse",fig(svg("Trois familles principales de roches",'<rect x="14" y="12" width="332" height="51" rx="8" fill="#fee2e2"/><text x="25" y="31" font-weight="bold">Magmatiques</text><text x="25" y="49">Solidification : granite, basalte</text><rect x="14" y="76" width="332" height="51" rx="8" fill="#fef3c7"/><text x="25" y="95" font-weight="bold">Sédimentaires</text><text x="25" y="113">Accumulation et consolidation : grès</text><rect x="14" y="140" width="332" height="51" rx="8" fill="#dbeafe"/><text x="25" y="159" font-weight="bold">Métamorphiques</text><text x="25" y="177">Transformation solide : gneiss</text>',204),"Familles selon le mode de formation.")+"<p>Les roches ne se classent pas simplement par couleur. Un granite et un basalte sont tous deux magmatiques, mais leurs textures et conditions diffèrent. Un gneiss issu d’une transformation solide témoigne d’un métamorphisme.</p>"),
 ("Critères et limites","<p>Une stratification, des grains cimentés ou des fossiles orientent vers une origine sédimentaire. Une foliation peut orienter vers le métamorphisme. Des cristaux jointifs peuvent caractériser des roches cristallines, mais ne permettent pas seuls d’opposer magmatisme et métamorphisme. Certaines roches résiduelles, comme des formations latéritiques, s’enrichissent en constituants peu mobiles lors de l’altération.</p>")],
exemples=[("Document fictif","A : grains arrondis cimentés, B : cristaux jointifs non orientés, C : bandes minérales orientées. A est compatible avec un grès sédimentaire ; B avec une roche cristalline dont l’origine doit être précisée ; C avec un métamorphisme.")],
methode=["Décrire texture et structure.","Comparer plusieurs critères.","Proposer famille et justifier en indiquant l’incertitude."],
pieges=["Identifier par couleur seule.","Confondre minéral et roche.","Assimiler toutes les roches cristallines à des roches magmatiques."],
exercices=[("Quel processus forme une roche magmatique ?","Solidification d’un <b>magma</b>."),
 ("Associer granite, grès, gneiss aux trois familles.","Granite : magmatique ; grès : sédimentaire ; gneiss : métamorphique."),
 ("Un échantillon contient des grains cimentés et des fossiles. Famille probable ?","<b>Sédimentaire</b>."),
 ("Pourquoi une foliation indique-t-elle une transformation possible ?","Elle peut résulter de la réorganisation de minéraux sous nouvelles conditions de pression/température."),
 ("Une roche est rouge. Sa famille est-elle déterminable ?","Non ; la couleur seule est insuffisante."),
 ("Comment un produit résiduel peut-il se former ?","Par altération de la roche et concentration relative de certains constituants demeurés sur place.")])
SED=fresh(21,"Étude des roches sédimentaires et résiduelles","roches-sedimentaires-residuelles",2,81,
retenir=["L’altération produit des particules ou substances dissoutes ; transport, dépôt et diagenèse peuvent former des roches sédimentaires.",
 "On distingue des origines détritique, chimique et biogène, parfois combinées.",
 "Les roches résiduelles résultent d’une altération et d’un enrichissement sur place, notamment certaines latérites."],
reperes=[("Altération","Transformation de roche en place"),("Érosion","Enlèvement des produits"),("Transport/dépôt","Déplacement puis accumulation"),("Diagenèse","Modifications après dépôt, dont compaction et cimentation"),("Roche résiduelle","Concentration et transformations sur place")],
vocab=["<b>Sédiment détritique</b> : particules issues d’autres roches.","<b>Cimentation</b> : liaison des grains par un ciment minéral.","<b>Latérite</b> : formation d’altération souvent relativement riche en oxydes de fer/aluminium."],
sections=[("Dépôt et consolidation",fig(svg("Étapes de formation d’une roche détritique",'<rect x="13" y="14" width="155" height="58" rx="8" fill="#dbeafe"/><text x="27" y="36" font-weight="bold">1. Altération</text><text x="27" y="54">Fragments et solutés</text><path d="M168 43 H193 M187 37 L193 43 L187 49" stroke="#334155" stroke-width="2" fill="none"/><rect x="194" y="14" width="153" height="58" rx="8" fill="#bae6fd"/><text x="208" y="36" font-weight="bold">2. Transport</text><text x="208" y="54">Eau, vent, gravité</text><path d="M268 73 V100 M262 94 L268 100 L274 94" stroke="#334155" stroke-width="2" fill="none"/><rect x="194" y="101" width="153" height="58" rx="8" fill="#fde68a"/><text x="208" y="123" font-weight="bold">3. Dépôt</text><text x="208" y="141">Sédiments</text><path d="M194 130 H168 M176 124 L168 130 L176 136" stroke="#334155" stroke-width="2" fill="none"/><rect x="13" y="101" width="155" height="58" rx="8" fill="#d6b78a"/><text x="27" y="123" font-weight="bold">4. Diagenèse</text><text x="27" y="141">Roche consolidée</text><text x="18" y="187">Une partie des produits reste sur place.</text>',202),"Schéma d’une voie détritique, sans prétendre couvrir tous les modes sédimentaires.")+"<p>Le grès résulte souvent de consolidation de grains de sable ; un calcaire peut être formé par précipitation ou contribution biologique. Les fossiles et structures de dépôt aident à reconstituer le milieu.</p>"),
 ("Formation résiduelle","<p>En climat favorable à l’altération intense, certains constituants sont entraînés par l’eau, tandis que d’autres restent ou s’enrichissent relativement. Des croûtes latéritiques peuvent se développer dans ces conditions. Ce processus ne suppose pas nécessairement un transport puis dépôt dans un bassin. Le degré d’altération dépend notamment des matériaux, de l’eau, du relief et de la durée.</p>")],
exemples=[("Masse fictive","100 g de roche altérée laissent 60 g de résidu après perte de constituants, sans apport : 40 g ont été perdus, soit <b>40 %</b>.")],
methode=["Identifier les produits d’altération.","Distinguer ce qui est transporté de ce qui reste.","Relier les caractéristiques observées à la genèse."],
pieges=["Confondre altération et érosion.","Dire que toutes les roches sédimentaires sont détritiques.","Assimiler une latérite à un dépôt obligatoirement transporté."],
exercices=[("Quel processus transforme une roche en fragments ou substances dissoutes sur place ?","<b>Altération</b>."),
 ("Remettre dans l’ordre : dépôt, transport, diagenèse, altération.","Altération → transport → dépôt → diagenèse."),
 ("Une roche est constituée de grains de sable cimentés. Nom plausible ?","<b>Grès</b>."),
 ("Dans un modèle, 80 g deviennent 52 g de résidu sans apport. Perte relative ?","(80−52)/80×100 = <b>35 %</b>."),
 ("Une roche est formée sur place par enrichissement relatif en oxydes de fer. Quelle formation possible ?","Une <b>formation latéritique</b>."),
 ("Pourquoi un calcaire n’est-il pas toujours détritique ?","Il peut résulter de précipitation chimique ou d’accumulation d’origine biologique.")])
CYCLE=fresh(23,"Le cycle des roches","cycle-roches",2,83,
retenir=["Une roche peut être transformée en une autre selon les processus géologiques et les conditions du milieu.",
 "Le cycle comporte notamment altération/érosion, transport, dépôt, diagenèse, métamorphisme, fusion et solidification.",
 "Le cycle n’est pas un circuit unique obligatoire : les trajectoires sont multiples et leurs durées variables."],
reperes=[("Magma → roche magmatique","Refroidissement et cristallisation"),("Roche → sédiments","Altération, érosion, transport"),("Sédiments → roche sédimentaire","Diagenèse"),("Roche → roche métamorphique","Transformation à l’état solide"),("Roche → magma","Fusion partielle ou totale selon conditions")],
vocab=["<b>Cycle</b> : ensemble de transformations possibles.","<b>Fusion</b> : passage d’une fraction à l’état liquide.","<b>Exhumation</b> : rapprochement de roches profondes de la surface."],
sections=[("Un réseau de transformations",fig(svg("Cycle simplifié des roches",'<rect x="111" y="12" width="138" height="36" rx="7" fill="#fed7aa"/><text x="154" y="34" font-weight="bold">Magma</text><rect x="12" y="79" width="140" height="38" rx="7" fill="#fee2e2"/><text x="25" y="103">Magmatiques</text><rect x="208" y="79" width="140" height="38" rx="7" fill="#dbeafe"/><text x="216" y="103">Métamorphiques</text><rect x="12" y="164" width="140" height="38" rx="7" fill="#fef3c7"/><text x="40" y="188">Sédiments</text><rect x="208" y="164" width="140" height="38" rx="7" fill="#dcfce7"/><text x="221" y="188">Sédimentaires</text><g stroke="#334155" stroke-width="2" fill="none"><path d="M145 48 L80 79 M88 69 L80 79 L92 78 M279 79 L215 48 M227 50 L215 48 L221 59 M82 117 V164 M76 156 L82 164 L88 156 M152 183 H208 M200 177 L208 183 L200 189 M278 164 V117 M272 125 L278 117 L284 125 M152 98 H208 M200 92 L208 98 L200 104"/></g><text x="16" y="63" font-size="11">Cristallisation</text><text x="249" y="63" font-size="11">Fusion</text><text x="15" y="145" font-size="11">Altération</text><text x="157" y="175" font-size="10">Diagenèse</text><text x="287" y="144" font-size="10">Métam.</text><text x="158" y="91" font-size="10">Métam.</text>',215),"Quelques transformations possibles, pas toutes : tout type de roche exposé peut s’altérer, et différents matériaux peuvent participer à la fusion.")+"<p>Un granite exposé peut se fragmenter et fournir des sédiments. La consolidation des sédiments forme une roche sédimentaire. Si celle-ci est enfouie et soumise à de nouvelles conditions de pression/température sans fusion, elle peut devenir métamorphique. Une fusion peut produire du magma qui cristallisera ensuite.</p>"),
 ("Durées et dynamique","<p>La tectonique, l’érosion et d’autres phénomènes permettent enfouissement et exhumation. Le cycle n’impose aucune durée fixe ni aucun trajet obligatoire. Une roche peut passer par plusieurs étapes ou rester longtemps dans un état donné.</p>")],
exemples=[("Trajectoire plausible","Granite → fragments → grès → quartzite : altération/érosion et transport, dépôt/diagenèse, métamorphisme.")],
methode=["Nommer les états successifs.","Associer à chaque flèche un mécanisme.","Justifier la trajectoire selon les conditions."],
pieges=["Dessiner une chaîne obligatoirement fermée pour chaque roche.","Assimiler métamorphisme et fusion.","Oublier l’exhumation ou altération de roches profondes exposées."],
exercices=[("Qu’est-ce qui transforme un magma en roche magmatique ?","<b>Refroidissement et cristallisation</b>."),
 ("Qu’est-ce qui transforme des sédiments en roche sédimentaire ?","<b>Diagenèse</b>."),
 ("Le métamorphisme exige-t-il une fusion ?","Non, il implique principalement des transformations <b>à l’état solide</b>."),
 ("Donner deux étapes pouvant relier un granite à un grès.","Altération/érosion du granite ; transport/dépôt de grains puis diagenèse."),
 ("Comment une roche métamorphique peut-elle contribuer à un magma ?","Si les conditions P–T permettent une <b>fusion</b> partielle ou totale."),
 ("Une roche doit-elle obligatoirement suivre toutes les étapes du dessin ?","Non. Le cycle est un réseau de transformations possibles.")])
PALEO=fresh(25,"La reconstitution des anciens milieux ou paléogéographie","paleogeographie",2,84,
retenir=["La paléogéographie reconstitue la distribution et l’environnement des milieux dans le passé.",
 "Les fossiles, faciès sédimentaires et structures de dépôt renseignent sur les conditions anciennes.",
 "Il faut comparer plusieurs indices et distinguer l’âge d’une couche de son milieu de dépôt."],
reperes=[("Faciès","Caractères d’une roche associés à un milieu ou conditions"),("Fossile de faciès","Indice d’un environnement"),("Fossile stratigraphique","Aide à corréler/dater relativement des couches"),("Paléogéographie","Reconstruction spatiale des milieux anciens")],
vocab=["<b>Paléoenvironnement</b> : environnement du passé.","<b>Corrélation</b> : mise en relation de couches.","<b>Transgression/régression</b> : avancée/retrait relatif de la mer sur les continents."],
sections=[("Indices de milieu",fig(svg("Dépôts fictifs d’un milieu continental à marin",'<rect x="12" y="12" width="336" height="55" rx="8" fill="#fef3c7"/><text x="24" y="33" font-weight="bold">Continent / rivière</text><text x="24" y="51">Grains, chenaux, restes végétaux</text><rect x="12" y="76" width="336" height="55" rx="8" fill="#bae6fd"/><text x="24" y="97" font-weight="bold">Littoral</text><text x="24" y="115">Sables, rides, coquilles selon contexte</text><rect x="12" y="140" width="336" height="55" rx="8" fill="#bfdbfe"/><text x="24" y="161" font-weight="bold">Milieu marin</text><text x="24" y="179">Fossiles marins, sédiments divers</text>',207),"Exemples d’indices, ni exclusifs ni suffisants isolément.")+"<p>Des restes d’organismes marins associés à des sédiments et structures compatibles peuvent indiquer un ancien milieu marin dans une région aujourd’hui continentale. Des rides, galets et fossiles végétaux offrent d’autres indices. L’état de conservation et un possible remaniement doivent être examinés.</p>"),
 ("Reconstituer l’évolution","<p>Une succession de faciès peut montrer un changement de conditions. La présence d’une couche marine au-dessus de dépôts continentaux, dans un contexte non perturbé, peut être compatible avec une transgression. Inversement, des dépôts continentaux au-dessus de couches marines peuvent évoquer une régression. Il faut prendre en compte la tectonique, le relief et la provenance des fossiles.</p>")],
exemples=[("Dossier fictif","Couche A : restes végétaux, grès de chenal ; couche B au-dessus : calcaire à fossiles marins. Cela suggère une évolution du milieu continental vers un milieu marin, à corroborer par d’autres données.")],
methode=["Décrire chaque couche et les fossiles.","Relever ordre et localisation des faciès.","Proposer un milieu ou changement, puis expliciter les indices et limites."],
pieges=["Utiliser un fossile sans connaître sa provenance.","Confondre âge et milieu.","Déduire une évolution du niveau marin de toute modification de roche."],
exercices=[("Que signifie paléogéographie ?","Reconstitution de la distribution des milieux et continents anciens."),
 ("Des coquilles d’organismes marins sont bien conservées dans une roche. Quel milieu est plausible ?","Ancien milieu <b>marin</b>, à confirmer avec contexte et sédiment."),
 ("Des dépôts marins recouvrent des dépôts continentaux dans une série non perturbée. Interprétation possible ?","Une <b>transgression marine</b> relative."),
 ("Différence entre fossile stratigraphique et fossile de faciès ?","Le premier aide à corréler l’âge relatif ; le second renseigne surtout sur le milieu."),
 ("Pourquoi un fossile remanié peut-il induire une erreur ?","Il peut provenir d’une formation plus ancienne ou d’un autre milieu que celui de la couche actuelle."),
 ("Deux sites contiennent des faciès semblables mais pas d’indices datants. Peut-on dire qu’ils ont exactement le même âge ?","Non ; des milieux similaires peuvent exister à des époques différentes.")])
from .schemas import couches
plaque_s2=svg("Trois types de limites de plaques",'<rect x="12" y="12" width="336" height="50" rx="8" fill="#dcfce7"/><text x="24" y="33" font-weight="bold">Divergence</text><text x="24" y="50">Écartement</text><path d="M190 38 H133 M143 30 L133 38 L143 46 M223 38 H280 M270 30 L280 38 L270 46" stroke="#15803d" stroke-width="3" fill="none"/><rect x="12" y="76" width="336" height="50" rx="8" fill="#ffedd5"/><text x="24" y="97" font-weight="bold">Convergence</text><text x="24" y="114">Rapprochement</text><path d="M135 101 H188 M178 93 L188 101 L178 109 M280 101 H227 M237 93 L227 101 L237 109" stroke="#b45309" stroke-width="3" fill="none"/><rect x="12" y="140" width="336" height="50" rx="8" fill="#dbeafe"/><text x="24" y="161" font-weight="bold">Coulissage</text><text x="24" y="178">Déplacement latéral</text><path d="M150 158 H285 M275 150 L285 158 L275 166 M285 173 H150 M160 165 L150 173 L160 181" stroke="#1d4ed8" stroke-width="3" fill="none"/>',202)
MAG=old("roches-magmatiques",20,2,81,"Étude des roches magmatiques : le granite et le basalte")
# Corriger l'erreur héritée : granite et basalte ne partagent pas une composition de base.
MAG["sections"]=[
("Comparaison des textures",fig(svg("Textures granitique et basaltique schématiques",'<text x="15" y="24" font-weight="bold">Granite</text><text x="190" y="24" font-weight="bold">Basalte</text><rect x="12" y="38" width="157" height="112" rx="6" fill="#ddd6c9" stroke="#64748b"/><g stroke="#64748b" stroke-width="1"><path d="M17 42 L61 42 L74 86 L35 107 L16 89Z" fill="#f3f4f6"/><path d="M64 42 L123 42 L117 86 L78 99 L74 86Z" fill="#e7a5a4"/><path d="M125 42 L164 42 L164 87 L117 86Z" fill="#cbd5e1"/><path d="M16 111 L37 108 L78 99 L90 145 H16Z" fill="#e7a5a4"/><path d="M81 98 L116 87 L164 87 L164 145 H91Z" fill="#f3f4f6"/></g><rect x="190" y="38" width="158" height="112" rx="6" fill="#334155"/><g stroke="#cbd5e1" stroke-width="3"><path d="M201 57 l12 4 M225 50 l10 5 M249 64 l9 -5 M276 49 l10 7 M307 54 l11 2 M201 88 l10 7 M233 82 l9 -5 M265 95 l12 1 M291 82 l11 8 M327 92 l10 -3 M207 126 l10 -6 M237 123 l7 5 M260 131 l9 2 M291 119 l13 -4 M321 126 l10 6"/></g><text x="16" y="170">Cristaux jointifs visibles</text><text x="192" y="170">Microlites, parfois verre</text><text x="16" y="193">Refroidissement lent</text><text x="192" y="193">Refroidissement rapide</text>',207),"Textures schématiques, non microphotographies. Granite : grenue ; basalte : microlitique usuelle.")+"<p>Le granite a généralement quartz, feldspaths et micas, et une composition plutôt riche en silice. Le basalte a souvent plagioclases, pyroxènes et éventuellement olivine, et une composition plus pauvre en silice. Ils ne sont pas les équivalents chimiques l’un de l’autre : la rhyolite correspond plus typiquement au granite, et le gabbro au basalte.</p>"),
("Genèse des deux roches","<p>Un refroidissement lent permet la croissance de cristaux visibles et explique habituellement la texture grenue du granite plutonique. Un refroidissement rapide près de la surface explique souvent la texture microlitique du basalte volcanique, qui peut contenir des cristaux formés auparavant. La texture est un indice du refroidissement mais la composition minéralogique est également déterminante.</p>")]
MAG["formules"]=[[dt("Granite"),hl("Texture grenue, quartz + feldspaths + micas (fréquents)")],[dt("Basalte"),hl("Texture microlitique, plagioclases et pyroxènes (fréquents)")]]
MAG["exercices"]=[
("Une roche montre quartz et feldspaths, avec des cristaux jointifs visibles. Nom plausible ?","<b>Granite</b>, à confirmer avec l’assemblage minéralogique."),
("Une roche sombre contient de petits cristaux et parfois du verre. Texture plausible ?","<b>Microlitique</b> (possible basalte, si composition compatible)."),
("Pourquoi le granite a-t-il souvent de gros cristaux ?","Refroidissement lent du magma en profondeur, permettant la croissance cristalline."),
("Quelle roche plutonique correspond généralement au basalte ?","<b>Gabbro</b>."),
("Granite et basalte diffèrent-ils seulement par leur texture ?","Non : leur composition minéralogique/chimique diffère aussi."),
("Une roche possède des gros cristaux et du verre. Peut-elle être volcanique ?","Oui : certains cristaux ont pu croître avant un refroidissement final rapide, à confirmer par les autres indices.")]
META=extend(old("roches-metamorphiques",22,2,82,"Étude des roches métamorphiques"),
 sections=[("Structures et types",fig(svg("Auréole de contact autour d'une intrusion",'<rect x="12" y="15" width="336" height="177" rx="8" fill="#dbeafe"/><path d="M12 72 H348 M12 128 H348" stroke="#93a6b0" stroke-width="2"/><ellipse cx="169" cy="106" rx="105" ry="78" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><ellipse cx="169" cy="106" rx="72" ry="51" fill="#fb923c" stroke="#9a3412" stroke-width="2"/><text x="126" y="111" font-weight="bold">Intrusion</text><text x="20" y="35">Roches encaissantes</text><path d="M270 65 L208 51" stroke="#334155" stroke-width="2"/><text x="255" y="52">Auréole</text><text x="255" y="68">de contact</text><text x="29" y="215">Chaleur vers les roches encaissantes</text>',226),"Schéma d’une auréole de métamorphisme de contact. L’épaisseur n’est pas à l’échelle.")+"<p>La foliation désigne une organisation planaire, la schistosité une aptitude de certaines roches à se débiter selon des plans. Le thermométamorphisme correspond notamment au contact d’une intrusion chaude. Le dynamométamorphisme souligne l’effet de déformation, et le thermodynamométamorphisme associe pression et température dans certaines séries régionales. La série métamorphique dépend de la roche de départ : une roche argileuse peut par exemple évoluer vers schiste, micaschiste ou gneiss selon conditions.</p>")],
 exercices=[("Une roche encaissante se transforme à proximité d'une intrusion. Type ?","Métamorphisme <b>de contact</b> (thermométamorphisme)."),
 ("Une roche présente des plans de minéraux orientés. Quelle structure possible ?","<b>Foliation</b>, éventuellement schistosité selon sa texture."),
 ("Une roche fond partiellement puis cristallise. Est-ce une transformation exclusivement métamorphique ?","Non, la fraction fondue implique aussi un processus magmatique."),
 ("Pourquoi deux roches différentes soumises aux mêmes P–T peuvent-elles donner des assemblages distincts ?","Leur composition initiale diffère ; elle influence les minéraux stables."),
 ("Une auréole est localisée autour d'une intrusion tandis qu'une vaste zone de montagnes est affectée. Comparer.","La première est liée surtout au contact thermique ; la seconde à un métamorphisme régional.")])
DATE=extend(old("chronologie-geologie",24,2,83,"Principes et méthodes de datation des événements en géologie"),
 sections=[("Principes complémentaires",fig(svg("Coupe modèle de datation relative",'<rect x="12" y="14" width="336" height="170" rx="6" fill="#e7c9a0"/><rect x="12" y="64" width="336" height="58" fill="#bbf7d0"/><rect x="12" y="122" width="336" height="62" fill="#cbd5e1"/><path d="M134 184 L230 14" stroke="#a16207" stroke-width="15"/><text x="25" y="39">Couche C</text><text x="25" y="95">Couche B</text><text x="25" y="153">Couche A</text><text x="245" y="116">Filon D</text><path d="M241 109 L179 112" stroke="#334155" stroke-width="1.5"/><text x="16" y="208">Ordre : A → B → C → D</text>',220),"Modèle fictif non renversé : superposition des couches puis recoupement par un filon.")+"<p>Le principe de continuité corrèle une même couche latéralement ; l’identité paléontologique rapproche des couches contenant des assemblages de fossiles stratigraphiques compatibles. Un fragment inclus est plus ancien que la roche hôte (sous les hypothèses du principe d’inclusion). Les subdivisions des temps géologiques incluent ères, périodes et époques.</p>"),
 ("Utiliser une demi-vie","<p>Dans un modèle où un isotope parent est conservé sauf désintégration, la fraction restante est 1/2 après une demi-vie, 1/4 après deux, 1/8 après trois. Une datation réelle suppose un système suffisamment fermé et des conditions initiales connues ou estimables.</p>")],
 exercices=[("Dans la coupe fictive, classer A, B, C et D du plus ancien au plus récent.","<b>A, B, C, D</b> : superposition puis recoupement."),
 ("Un fragment rocheux est inclus dans une roche hôte. Lequel est antérieur selon le principe d’inclusion ?","Le <b>fragment inclus</b>."),
 ("Il reste 25 % d’un isotope parent, demi-vie 1 million d'années, modèle fermé. Âge ?","25 % = 1/4 = deux demi-vies ; <b>2 millions d’années</b>."),
 ("Deux couches éloignées ont même assemblage de fossiles stratigraphiques dans des conditions compatibles. Que propose-t-on ?","Une <b>corrélation d’âge relatif</b> ; vérifier le remaniement et résolution des fossiles."),
 ("Une faille coupe deux couches mais est recouverte par une troisième intacte. Ordre ?","Les deux couches sont antérieures à la faille ; la couche qui la recouvre intacte est plus récente.")])
# Affiner le vocabulaire historique : constante de désintégration, quantité décroissante.
DATE["vocab"][-1]="<b>Isotope radioactif</b> : isotope instable caractérisé par une constante de désintégration (demi-vie)."
GLOBE=extend(old("structure-globe",26,2,84,"Structure interne du globe terrestre"),
 sections=[("Enveloppes",fig(couches(),"Structure interne, limites de profondeur approximatives et non à l’échelle.")+"<p>La Terre comporte une croûte et un manteau solide capable de déformation lente, un noyau externe liquide et un noyau interne solide. Les vitesses des ondes changent aux discontinuités. Les ondes S ne se propagent pas à travers le noyau externe liquide ; certaines conversions d’ondes peuvent toutefois être observées.</p>"),
 ("Énergie et volcanisme","<p>L’énergie interne provient notamment de chaleur résiduelle de formation et de désintégrations radioactives naturelles. Elle contribue aux flux géothermiques et aux phénomènes géodynamiques. Les volcans peuvent se situer aux dorsales, près des zones de subduction ou hors limites de plaques (points chauds). Les éruptions effusives émettent surtout des laves fluides ; les explosives impliquent une fragmentation et des projections importantes. Les expressions scolaires « volcan rouge » et « volcan noir/gris » décrivent des tendances et non une classification absolue.</p>")],
 exercices=[("Une onde S ne traverse pas une couche profonde alors que des ondes P sont réfractées. Conclusion compatible ?","Une couche <b>liquide</b>, à confirmer par l’ensemble des observations."),
 ("Quelle distinction entre croûte et lithosphère ?","La lithosphère comprend croûte et partie rigide du manteau supérieur."),
 ("D’où provient une partie de la chaleur interne ?","Chaleur résiduelle et désintégrations radioactives naturelles, notamment."),
 ("Un volcan est éloigné d’une limite de plaques. Quelle situation est possible ?","Un volcanisme intraplaque, par exemple de <b>point chaud</b>."),
 ("Comparer une éruption effusive et explosive.","Effusive : laves relativement fluides ; explosive : fragmentation et projections abondantes. Des cas mixtes existent.")])
TECT=extend(old("tectonique-plaques",27,2,85,"La tectonique des plaques et ses conséquences"),
 sections=[("Les indices de mobilité","<p>Wegener a proposé une dérive des continents à partir d’indices géographiques, lithologiques et paléontologiques, sans mécanisme pleinement satisfaisant à l’époque. Les âges des fonds océaniques, anomalies magnétiques et mesures géodésiques ont ensuite confirmé une dynamique de plaques. La convection du manteau contribue à cette dynamique avec d’autres forces, notamment la traction de plaques plongeantes.</p>"),
 ("Limites et conséquences",fig(plaque_s2,"Schéma simplifié des mouvements de plaques.")+"<p>La subduction enfouit une plaque ; la collision de continents peut édifier des chaînes ; l’obduction correspond au charriage de matériaux de lithosphère océanique sur une marge continentale. Les mouvements expliquent une grande part de la répartition des séismes et volcans. La tectonique peut influencer reliefs, ressources, circulation océanique et climat à long terme ; elle est aussi liée à des risques naturels. Les risques résultent également de l’exposition humaine et de la vulnérabilité.</p>")],
 exercices=[("Pourquoi les mêmes fossiles anciens sur continents aujourd'hui séparés constituent-ils un indice de mobilité ?","Ils sont compatibles avec une ancienne connexion ou répartition à expliquer par plusieurs indices."),
 ("À 1 cm/an de déplacement relatif, quelle distance théorique en 1 million d’années ?","1 000 000 cm = 10 000 m = <b>10 km</b>."),
 ("Définir l’obduction.","Charriage de matériaux de lithosphère océanique au-dessus d’une marge continentale."),
 ("Une zone continentale de collision présente hauts reliefs, plis et failles. Interprétation ?","Convergence continentale et déformation de la croûte, pouvant édifier des montagnes."),
 ("Pourquoi une carte des aléas sismiques n’est-elle pas identique à une carte des dommages ?","Les dommages dépendent aussi de l’exposition, des bâtiments et de la vulnérabilité ; l’aléa n’est pas le risque complet.")])
DIG=extend(s2(SVT_L2[5],10,4,75,slug="digestion"),
 sections=[("Comparer des données historiques","<p>Les travaux historiques de Réaumur et Spallanzani ont contribué à établir que la digestion comprend une transformation chimique, et pas seulement un broyage. Dans les documents scolaires, examiner le témoin et la variable comparée. Les expériences fournies servent à interpréter le rôle des sucs, et non à reproduire une manipulation.</p>")],
 exercices=[("Un document montre une diminution d’amidon sans changement de forme apparent de l’aliment. Peut-il s’agir d’une digestion chimique ?","Oui, une transformation moléculaire ne nécessite pas de fragmentation visible."),
 ("Un catalyseur chimique et une enzyme accélèrent une transformation. Quelle différence importante dans ce chapitre ?","L’enzyme est un catalyseur biologique à site actif et spécificité, dont l’activité dépend notamment du pH et de la température.")])
ABS=extend(s2(SVT_L2[6],11,2,75),
 exercices=[("Le sang quittant l’intestin s’enrichit en nutriments, mais le débit est inconnu. Peut-on calculer la quantité totale absorbée ?","Non. Il faut connaître le débit et la durée, ou un bilan massique complet."),
 ("Un nutriment passe contre son gradient via un transport couplé à un ion. Est-ce nécessairement une diffusion simple ?","Non : un transport couplé peut utiliser indirectement l’énergie d’un gradient.")])
SVT_S2=[
s2(SVT_S1[0],1,4,69),s2(SVT_S1[1],2,4,70),s2(SVT_S1[2],3,2,71),MOUV,
s2(SVT_S1[3],5,4,72),s2(SVT_S1[4],6,4,73),DIV,CHROM,FOOD,DIG,ABS,
s2(SVT_S1[6],12,4,76),s2(SVT_S1[7],13,2,77),BESOINS,RATIONS,
s2(SVT_S1[8],16,2,79),MAP,SENGEOL,TYPES,MAG,SED,META,CYCLE,DATE,PALEO,GLOBE,TECT,
s2(SVT_S1[9],28,2,86)]
# Les anciennes pages non canoniques restent accessibles comme compléments.
LEGACY_S2_MAP={
"cellule-organisation":"cellule-organisation",
"echanges-cellulaires":"echanges-cellulaires",
"constituants-matiere-vivante":"aliments-humains (complément de chimie du vivant)",
"enzymes":"digestion (complément enzymes)",
"mitose":"mitose",
"support-information-genetique":"synthese-proteines (complément ADN)",
"synthese-proteines":"synthese-proteines",
"digestion":"digestion",
"respiration-fermentations":"respiration + fermentation (ancien portail)",
"photosynthese":"hors programme 2015 ; complément",
"structure-globe":"structure-globe",
"tectonique-plaques":"tectonique-plaques",
"volcanisme":"structure-globe (complément volcanisme)",
"seismes":"structure-globe (complément séismes)",
"roches-magmatiques":"roches-magmatiques",
"roches-metamorphiques":"roches-metamorphiques",
"deformations-roches":"tectonique-plaques (complément déformations)",
"chronologie-geologie":"chronologie-geologie"
}
