# -*- coding: utf-8 -*-
"""Économie générale, Première L2 : quatre chapitres et trois ateliers méthodologiques.
Repères du curriculum MEN/IGEN/CNE (copies secondaires, édition non datée).
Cours, tableaux, figures, exemples et exercices originaux; aucune annale recopiée.
"""
from html import escape
from .modele import table, fig, dt, hl

SRC = ('Référentiel : MEN/IGEN/Commission nationale d’économie, <i>Curriculum d’économie générale, Première L2</i>, '
       'sans date d’édition relevée, <a href="https://fr.scribd.com/document/687473292/Programme-enseignement1370717144-1">copie web (7 p.)</a> ; '
       '<a href="https://studylibfr.com/doc/10213400/programme-e-g--1ere-l2">autre copie publique</a>. '
       'Corroboration : <a href="https://fr.scribd.com/document/962336231/PHar-ECO-gen-1L-2022-2023">progressions IA Kolda 2022–2023 (copie web)</a> ; '
       '<a href="https://fr.scribd.com/document/891195239/22-Fascicule-Economie-1ere-L2-IA-PG-CDC-Fevrier-2020-VF-1">fascicule IA Pikine-Guédiawaye, février 2020 (copie web)</a>. '
       'Original ministériel hébergé non retrouvé. Fiche pédagogique non officielle, à faire relire par le professeur.')
BCEAO = (' Références institutionnelles : <a href="https://www.bceao.int/fr/content/presentation-de-lumoa">UMOA</a>, '
         '<a href="https://www.bceao.int/fr/content/histoire-du-franc-cfa">histoire du CFA</a>, '
         '<a href="https://www.bceao.int/fr/communique-presse/communique-de-presse-reforme-du-franc-cfa">réforme de 2019</a>, '
         '<a href="https://downloads.bceao.int/sites/default/files/2026-02/Bulletin%20Trimestriel%20des%20Statistiques_3T2025.pdf#page=8">agrégats de monnaie, bulletin 3T2025 (tableau 2.1)</a>.')
CSS = (":root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#bad1ff}"
       ":root[data-theme='dark'] summary{color:#86e1d3}:root[data-theme='dark'] .foot a{color:#bccdff}.foot a{overflow-wrap:anywhere}")
def p(s): return '<p>' + s + '</p>'
def para(*items): return ''.join(p(x) for x in items)
def tab(head, rows): return table(head, rows)
def exercise(q, a): return q, p(a)
def svg_frame(w,h,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(title)}" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif"><rect width="{w}" height="{h}" rx="12" fill="#ffffff"/>'
def svg_label(x,y,s,anchor="middle",color="#20344a",size=13):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{escape(str(s))}</text>'
def graph_price():
    out=[svg_frame(360,285,"Offre et demande : équilibre de marché fictif"), svg_label(16,18,"Prix (centaines de F CFA)",anchor="start")]
    x0,y0=49,218
    for v in range(0,41,10):
        y=y0-v*4.25
        out.extend([f'<path d="M49 {y:g} H329" stroke="#d7e0e8" stroke-width="1"/>',svg_label(40,y+4,v,anchor="end",size=11)])
    for v in range(0,101,20):
        x=x0+v*2.7
        out.append(svg_label(x,236,v,size=11))
    out.append('<path d="M49 32 V218 H329" stroke="#20344a" stroke-width="2" fill="none"/>')
    out.append('<polyline points="319,218 103,48" fill="none" stroke="#1b5b95" stroke-width="3"/><polyline points="103,218 319,48" fill="none" stroke="#995522" stroke-width="3"/>')
    out.append('<path d="M49 133 H211 V218" stroke="#394857" stroke-width="1.5" stroke-dasharray="4 4" fill="none"/><circle cx="211" cy="133" r="5" fill="#1d2535"/>')
    out.extend([svg_label(217,118,"E (60 ; 20)",anchor="start",size=11),svg_label(112,38,"Demande",color="#1b5b95"),svg_label(307,38,"Offre",color="#995522"),svg_label(180,259,"Quantité (sacs par jour)"),svg_label(180,275,"Données fictives",size=11),"</svg>"])
    return fig("".join(out),"Axes en unités différentes ; prix d’équilibre 2 000 F CFA, quantité 60 sacs.")
def bars(title, labels, vals, unit, top):
    h=78+len(labels)*48
    out=[svg_frame(360,h,title),svg_label(180,22,title,size=14),f'<path d="M125 34 V{h-38}" stroke="#20344a" stroke-width="1.5"/>']
    colors=["#386c9a","#9a5c2f","#508060","#715891"]
    for i,(l,v) in enumerate(zip(labels,vals)):
        y=40+i*48; w=188*v/top
        out.extend([svg_label(116,y+17,l,anchor="end",size=12),f'<rect x="125" y="{y}" width="{w:.1f}" height="28" rx="3" fill="{colors[i%4]}"/>',svg_label(125+w+5,y+18,v,anchor="start",size=12)])
    out.extend([svg_label(125,h-21,"0",size=11),svg_label(180,h-6,unit+" · données fictives",size=11),"</svg>"])
    return fig("".join(out),"La longueur des barres est proportionnelle aux valeurs, à partir de zéro.")
def growth_graph():
    # Valeurs fictives 100, 120, 108; axe vertical part de zéro.
    return fig(svg_frame(360,250,"Production fictive, 100 puis 120 puis 108")+
        '<path d="M46 35 V190 H330" stroke="#24374c" stroke-width="2" fill="none"/>'
        +''.join(f'<path d="M46 {190-1.2*v:g} H330" stroke="#d6e0e9"/>'+svg_label(39,194-1.2*v,v,anchor="end",size=11) for v in (0,25,50,75,100,125))
        +'<polyline points="65,70 181,46 297,60.4" stroke="#1b5b95" stroke-width="3" fill="none"/>'
        +''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#1b5b95"/>'+svg_label(x,y-9,v,size=11)+svg_label(x,210,l,size=12) for x,y,v,l in ((65,70,100,"2023"),(181,46,120,"2024"),(297,60.4,108,"2025")))
        +svg_label(12,18,"Production (millions de F CFA)",anchor="start")+svg_label(180,232,"Année · données fictives",size=12)+"</svg>","Courbe chronologique ; unités constantes et intervalles d’un an.")
def mk(slug,title,repere,retain,vocab,sections,example,method,pitfalls,exercises,source=SRC):
    return dict(slug="economie-"+slug,titre="Économie · "+title,ico="📊",c1="#314c61",c2="#426e87",niveau="Première",
                sous="Fiche leçon · Première L2 · Économie générale · "+str(len(exercises))+" exercices corrigés",
                source=source,plain_text=True,exo_anchor=True,repere_title="Repères et formules",repere_columns=["Notion","Relation ou définition"],extra_css=CSS,
                retenir=retain,formules=repere,vocab=vocab,sections=sections,exemples=[example],methode=method,pieges=pitfalls,
                exercices=[exercise(q,a) for q,a in exercises])
MARKETS=mk("prix-marches","Prix et marchés",
 [["Équilibre","Quantité offerte = quantité demandée"],["Recette totale (RT)","Prix × quantité"],["Coût total (CT)","Coût fixe + coût variable"],["Coûts moyens","CT/q, CF/q, CV/q, pour q > 0"],["Coût et recette marginaux","Variation de CT ou RT / variation de q"],["Profit (π)","RT − CT"]],
 ["Un prix d'équilibre rend compatibles les quantités offertes et demandées dans le modèle.","Le nombre de vendeurs et d’acheteurs renseigne sur la structure d’un marché; la concurrence parfaite exige aussi des hypothèses.","Le producteur recherche le plus grand profit dans les contraintes du problème, non la plus grande recette."],
 ["<b>Prix</b> : somme échangée par unité de bien.","<b>Offre</b> : quantité proposée à la vente à un prix donné.","<b>Demande</b> : quantité que les acheteurs veulent et peuvent acheter à ce prix.","<b>Coût fixe</b> : coût indépendant de la quantité à court terme; <b>coût variable</b> : varie avec cette quantité.","<b>Monopole</b> : vendeur unique sur le marché défini."],
 [
 ("Valeur, prix et formation de l’équilibre",para("La notion de valeur est un débat économique. Marx étudie la valeur des marchandises à partir du travail socialement nécessaire à leur production. L’approche néoclassique explique les choix et les échanges par les préférences, l’utilité marginale, la rareté et les contraintes. Ni l’une ni l’autre ne signifie qu’un objet a toujours un prix égal au coût d’un travail individuel.", 
 "Toutes choses égales par ailleurs, une hausse du prix réduit généralement la quantité demandée et encourage l’offre. Une variation du prix fait se déplacer le long des courbes; un changement du revenu, des goûts, de la technique ou du coût des intrants peut déplacer une courbe entière.",
 "Marché fictif de sacs : avec p mesuré en centaines de F CFA, Qd = 100 − 2p et Qo = 20 + 2p. À l’équilibre, 100 − 2p = 20 + 2p, donc p = 20 et Q = 60.")+graph_price()),
 ("Les formes de marché",para("Selon le nombre de vendeurs et d’acheteurs, le tableau attribué à Stackelberg distingue neuf structures théoriques. On raisonne sur un marché précisément délimité : un vendeur unique dans un village n’est pas automatiquement monopoliste à l’échelle nationale.")+
 tab(["Acheteurs / vendeurs","Un","Quelques","Nombreux"],[
 ["Un","Monopole bilatéral","Monopsone contrarié","Monopsone"],["Quelques","Monopole contrarié","Oligopole bilatéral","Oligopsone"],["Nombreux","Monopole","Oligopole","Concurrence"]])+
 para("La concurrence pure et parfaite suppose notamment des acteurs nombreux, un produit homogène, une entrée et sortie libres, une information accessible et une mobilité des facteurs. Elle est un modèle, non la description de tout marché réel. Un oligopole implique quelques offreurs. Un monopole peut choisir sa quantité ou son prix, mais reste contraint par la demande.")),
 ("Coûts, recettes et choix du producteur",para("Pour q unités produites, le coût total cumule coût fixe et variable. Le coût total moyen se rapporte à une unité. Un coût marginal mesure le coût supplémentaire d'une unité (ou d'une variation donnée). La recette moyenne RT/q vaut le prix unitaire lorsque toutes les unités sont vendues au même prix.",
 "En concurrence, l'entreprise suppose un prix de marché donné; en monopole, vendre davantage exige généralement une baisse de prix le long de la demande. Pour un choix continu intérieur, le candidat au profit maximal vérifie recette marginale = coût marginal. Il faut encore contrôler la variation du profit et les limites de quantité; sur un tableau discret, choisir directement le plus grand profit, y compris q = 0."))
 ],
 ("Exemple résolu : producteur concurrent",para("Prix unitaire 340 F CFA; CT(q) = 300 + 100q + 20q². Le coût marginal est 100 + 40q. Résoudre 340 = 100 + 40q donne q = 6. À cette quantité, RT = 2 040, CT = 1 620, profit = 420 F CFA. Le profit est une parabole concave : ce point est maximal. Si la quantité est entière, le tableau confirme :")+tab(["q","RT (F CFA)","CT (F CFA)","Profit"],[[5,1700,1300,400],[6,2040,1620,420],[7,2380,1980,400]])),
 ["Identifier unités et hypothèses; résoudre offre = demande puis remplacer le prix trouvé dans les deux expressions.","Pour un producteur, compléter coûts et recettes, calculer chaque profit et choisir le maximum; vérifier les bornes.","Pour une variation, écrire la formule, calculer puis interpréter avec le contexte."],
 ["Ne pas confondre déplacement de la courbe et mouvement le long d’une courbe.","Ne pas assimiler recette totale à bénéfice, ni coût marginal à coût moyen.","Un monopole ne fixe pas librement les quantités vendues et le prix simultanément."],
 [
 ("Explique en deux phrases les différences entre la conception marxienne de la valeur et l’approche néoclassique.", "Marx analyse la valeur par le travail socialement nécessaire; l’approche néoclassique examine les décisions à la marge, selon préférences, rareté et prix. Le prix réel est une quantité monétaire d’échange, pas une définition uniforme de la valeur."),
 ("Qd = 90 − 3p, Qo = 10 + p. p en centaines de F CFA, Q en kg. Calcule l’équilibre; indique le déséquilibre à p = 15.", "90 − 3p = 10 + p donne p = 20, soit 2 000 F CFA, et Q = 30 kg. À 1 500 F CFA, Qd = 45 kg et Qo = 25 kg, donc excès de demande de 20 kg."),
 ("Identifie les marchés : un acheteur de lait face à de nombreux éleveurs; trois vendeurs face à beaucoup de clients; vendeur unique face à beaucoup de clients.", "Monopsone; oligopole; monopole, sous réserve de la bonne définition géographique et économique du marché."),
 ("Un atelier en concurrence vend chaque unité 700 F CFA. Ses coûts fixes valent 600 et ses coûts variables sont 300, 650, 1 100 et 1 800 F CFA pour q = 1, 2, 3 et 4. Calcule les profits et choisis q dans cette liste en incluant q = 0.", "Profits (F CFA) pour q = 0,1,2,3,4 : −600, −200, 150, 400, 400. Les deux quantités 3 et 4 maximisent le profit dans les choix proposés; la quatrième unité a un coût marginal égal au prix."),
 ("Monopole : P = 600 − 30q, CT = 300 + 120q + 10q². Calcule la quantité optimale, le prix et le profit (q entre 0 et 20).", "RT = 600q − 30q². Recette marginale = 600 − 60q, coût marginal = 120 + 20q. Égalité à q = 6; le profit concave est maximal. P = 420; RT = 2 520; CT = 1 380; profit = 1 140 F CFA.")
 ])

SAVING=mk("consommation-epargne","Consommation et épargne des ménages",
 [["Revenu disponible R","Dans le modèle simplifié, R = C + S"],["Propension moyenne à consommer","PMC = C/R"],["Propension moyenne à épargner","PME = S/R"],["Propensions marginales","pmc = ΔC/ΔR ; pme = ΔS/ΔR"],["Coefficient budgétaire","Dépense du poste / dépenses totales × 100"],["Élasticité-revenu","Taux de variation de la consommation du bien / taux de variation du revenu, pour une variation de revenu non nulle"],["Contrainte budgétaire","pₓx + pᵧy ≤ R"]],
 ["La consommation satisfait des besoins; l’épargne est la fraction non consommée du revenu disponible dans le modèle.","Le pouvoir d’achat dépend à la fois du revenu nominal et des prix : il mesure ce que ce revenu permet réellement d’acquérir.","Une élasticité ou une propension doit être interprétée, pas seulement calculée."],
 ["<b>Consommation finale</b> : usage de biens et services pour satisfaire des besoins.","<b>Niveau de vie</b> : ressources disponibles rapportées à la taille et à la composition du ménage; le revenu brut du ménage seul ne suffit pas.","<b>Épargne</b> : revenu disponible non consommé sur une période.","<b>Utilité</b> : représentation de la satisfaction ou du classement des préférences.","<b>Effet de démonstration</b> : comportements de consommation influencés par les groupes sociaux; <b>effet cliquet</b> : difficulté à réduire des habitudes de dépenses après une baisse du revenu."],
 [
 ("Mesurer la consommation",para("Une dépense est le produit du prix et de la quantité. Un budget décrit sa répartition entre alimentation, logement, déplacement, soins, études et autres postes. Les coefficients budgétaires se rapportent aux dépenses et leur somme vaut 100 % lorsque la liste est exhaustive. Une hausse du revenu nominal ne signifie pas automatiquement une hausse égale du pouvoir d’achat.",
 "Quand le revenu disponible croît, la consommation de certains biens augmente plus lentement que le revenu et celle d’autres biens plus vite. Les lois d’Engel décrivent notamment une baisse tendancielle de la part de l’alimentation dans le budget quand le revenu s’élève; ce n’est pas une loi mécanique pour chaque famille.",
 "Exemple fictif d’un ménage : budget de 100 000 F CFA, réparti en alimentation 45 000, logement 30 000, transport 15 000 et autres 10 000. Le poids de l’alimentation vaut 45 %.")+bars("Budget par poste",["Alimentation","Logement","Transport","Autres"],[45,30,15,10],"milliers de F CFA",50)),
 ("Comprendre les décisions du consommateur",para("Si les prix restent fixes, la droite budgétaire représente les paniers qui épuisent le revenu. Les paniers en dessous de la droite restent abordables. Le consommateur choisit le panier le mieux classé selon sa fonction d’utilité sous cette contrainte. Il ne faut pas supposer que tous les consommateurs ont les mêmes préférences.",
 "Modèle : revenu 40 000 F CFA, prix du bien x de 5 000 et du bien y de 10 000. Les intercepts sont x = 8 si y = 0 et y = 4 si x = 0. Si l’on suppose U = x × y, les paniers entiers qui épuisent le budget sont :")+
 tab(["x","y","U = x×y"],[[0,4,0],[2,3,6],[4,2,8],[6,1,6],[8,0,0]])+para("Le meilleur panier dans ce tableau est (4 ; 2). Dans cet exemple précis, le partage du budget en deux parts égales est optimal; ce résultat ne vaut pas pour toutes les préférences.")),
 ("Épargne, propensions et déterminants",para("L’épargne peut être conservée sous forme de monnaie, placée sur un compte rémunéré ou détenue sous d’autres formes d’actifs. Les ménages peuvent épargner pour la précaution, des projets futurs ou la transmission. Le niveau du revenu, la confiance, les taux d’intérêt, les dépenses attendues et l’accès aux services financiers influencent les décisions.",
 "Dans le modèle R = C + S, PMC + PME = 1 et pmc + pme = 1. La propension moyenne décrit une part du revenu à une date; la marginale décrit la part d’une variation du revenu. L’élasticité-revenu n’est pas une propension marginale : elle divise deux variations relatives."))
 ],
 ("Exemple résolu : revenu, consommation et épargne",tab(["Période","R (F CFA)","C (F CFA)","S (F CFA)"],[["A",150000,120000,30000],["B",200000,155000,45000]])+
 para("PMC en B = 155 000 / 200 000 = 0,775, soit 77,5 %. PME en B = 22,5 %. Entre A et B, pmc = 35 000 / 50 000 = 0,7; pme = 15 000 / 50 000 = 0,3. Chaque hausse de 1 000 F CFA de revenu s’accompagne ici de 700 de consommation supplémentaire et 300 d’épargne supplémentaire, sans présumer une relation causale générale.")),
 ["Séparer revenu, dépenses et épargne dans le tableau.","Pour une variation marginale, soustraire la période de départ de la période d’arrivée avant de diviser.","Interpréter les résultats en F CFA, en pourcentage ou comme rapport sans unité suivant la formule."],
 ["Le coefficient budgétaire divise par les dépenses totales, et non par le revenu.","Ne pas confondre part moyenne, variation absolue et propension marginale.","Une hausse de prix différée ou limitée à un produit n’a pas forcément la même incidence que l’inflation générale."],
 [
 ("Revenu disponible 180 000 F CFA, consommation 153 000. Calcule l’épargne, PMC et PME.","S = 27 000 F CFA. PMC = 153 000/180 000 = 0,85, soit 85 %. PME = 15 %."),
 ("Un ménage passe de R = 120 000 et C = 100 000 à R = 160 000 et C = 124 000 F CFA. Calcule pmc et pme.","ΔR = 40 000, ΔC = 24 000 et ΔS = 16 000. pmc = 0,6; pme = 0,4. Les deux parts de la variation totalisent 1."),
 ("Le revenu augmente de 25 %, la consommation alimentaire de 10 %. Calcule l’élasticité-revenu et interprète.","10/25 = 0,4; la consommation alimentaire augmente moins vite que le revenu. Cela ne démontre pas à lui seul la baisse de sa part dans les dépenses totales; il faudrait comparer avec l’évolution de ces dépenses."),
 ("Budget de 30 000 F CFA, prix x = 3 000 F CFA, prix y = 6 000 F CFA. Donne les intercepts et vérifie si le panier (4 ; 3) est abordable.","Intercept x = 10, intercept y = 5. Coût du panier = 4×3 000 + 3×6 000 = 30 000 F CFA : il est abordable et utilise tout le budget."),
 ("Un revenu nominal croît de 10 % et l’indice général des prix de 5 %. Quel est le changement approximatif de pouvoir d’achat et le calcul exact dans ce modèle ?","Le calcul exact est 1,10 / 1,05 − 1 ≈ 4,76 %. La soustraction 10 % − 5 % = 5 points donne seulement une approximation pour des taux faibles.")
 ])

INVEST=mk("investissement","L’investissement",
 [["Investissement net","Investissement brut − consommation de capital fixe"],["Taux moyen","FBCF/PIB × 100 (même période)"],["Taux marginal","ΔFBCF/ΔPIB × 100 (deux périodes)"],["Efficacité marginale (convention scolaire)","ΔPIB/ΔFBCF ; × 100 si exprimée en %"],["Multiplicateur simple","k = 1/(1 − pmc) ; ΔY = k × ΔI"],["Accélérateur simple","I net induit = v × ΔY (coefficient de capital v constant)"]],
 ["L’investissement augmente ou renouvelle le capital productif. Dépenser pour un produit à usage immédiat n’est pas investir.","Identifier l’objet, la mesure, le financement et les effets d’un investissement.","Les effets positifs dépendent de la qualité des projets, de leur utilisation, du financement et des capacités disponibles."],
 ["<b>FBCF</b> : formation brute de capital fixe — acquisitions moins cessions d’actifs fixes produits, utilisés durablement.","<b>Amortissement économique</b> : perte de valeur liée à l’usure et à l’obsolescence du capital; dans la comptabilité nationale, consommation de capital fixe.","<b>Autofinancement</b> : financement sur ressources internes.","<b>Multiplicateur</b> : amplification du revenu dans un modèle de dépenses induites.","<b>Accélérateur</b> : investissement induit par la variation de la production ou de la demande, sous hypothèses."],
 [
 ("Typologie et mesure",para("Classer un projet selon sa forme (bâtiment, machine, actif immatériel durable) et son objectif : remplacement d’équipement usé, capacité pour produire davantage, modernisation de la méthode ou réhabilitation lourde. Un simple entretien courant n’est en principe pas un investissement fixe; une réparation majeure qui prolonge la durée de vie peut l’être. L’achat de titres financiers est un placement, distinct de la FBCF.",
 "Le taux moyen rapporte l’investissement à la production annuelle; le taux marginal rapporte les variations sur la même période. Dans la convention de mesure scolaire du fascicule IA Pikine-Guédiawaye, l’efficacité marginale compare ΔPIB à ΔFBCF; elle est le rapport inverse du taux marginal non multiplié par 100. Ce ratio ex post ne doit pas être confondu avec la rentabilité financière anticipée d’un projet ou interprété comme causalité prouvée."),
 ),
 ("Le financement des investissements",para("Les ressources propres (bénéfices conservés ou autres ressources internes) permettent l’autofinancement. Des ressources externes peuvent venir d’un emprunt, d’une émission d’actions ou d’obligations, d’une subvention d’équipement ou d’un contrat de crédit-bail. Chaque mode a des contraintes : remboursement et intérêts, partage de propriété, conditions d’aide ou engagement contractuel.",
 "Exemple de plan de financement fictif d’un atelier (millions de F CFA) : 30 de ressources propres, 50 d’emprunt, 20 de subvention. L’objectif total de 100 est financé; cela ne démontre pas que le projet soit viable.")+bars("Plan de financement",["Autofinanc.","Emprunt","Subvention"],[30,50,20],"millions de F CFA",60)),
 ("Production, emploi, revenus et développement",para("Une nouvelle capacité productive peut accroître le volume offert; la modernisation peut augmenter la productivité et réduire certains coûts. Les emplois peuvent augmenter à court ou à long terme, mais certains investissements substituent des machines à des tâches humaines. Les effets environnementaux et sociaux doivent aussi être évalués.",
 "Dans le modèle keynésien très simple d'une économie fermée sans impôt, avec propension marginale à consommer constante et capacités disponibles, une dépense d'investissement génère un revenu puis des dépenses successives. Si pmc = 0,75, k = 4. Une hausse autonome de 50 millions de F CFA d’investissement peut produire une hausse théorique du revenu de 200 millions. Les impôts, importations et contraintes de production réduisent ou modifient cet effet.",
 "L’accélérateur repose sur une autre direction du lien : si le capital nécessaire est K = vY et si v est constant, une hausse de production de 40 avec v = 2 implique un besoin de capital supplémentaire de 80. Cette relation suppose notamment une utilisation appropriée des capacités existantes."))
 ],
 ("Exemple résolu : indicateurs d’investissement",tab(["Année","PIB (Md F CFA)","FBCF (Md F CFA)"],[[1,1000,200],[2,1500,300]])+
 para("Taux moyen année 2 = 300/1 500 × 100 = 20 %. Entre les deux années, ΔI = 100 et ΔY = 500. Taux marginal = 100/500 × 100 = 20 %. Efficacité marginale = 500/100 = 5, soit 5 unités de hausse de production observée pour 1 unité supplémentaire de FBCF (500 % si exprimée en pourcentage selon l’énoncé). Ce résultat n’identifie pas un effet causal à lui seul.")),
 ["Préciser l’année et les unités; utiliser les deux valeurs de même période pour le taux moyen.","Pour les ratios marginaux, calculer les différences. Si le dénominateur est nul, le rapport n’est pas défini.","Pour un plan de financement, vérifier que les ressources et les dépenses correspondent; expliquer les effets sans les présumer."],
 ["Ne pas interpréter un taux moyen de 20 % comme une croissance de 20 %.","Ne pas confondre investissement net et financement net; ni le multiplicateur avec l’accélérateur.","Les coefficients du modèle théorique ne sont pas des prévisions de croissance du Sénégal."],
 [
 ("Classe : remplacement d’un four usé; agrandissement d’un hangar; installation d’un logiciel productif durable; rénovation lourde d’une machine.","Remplacement; capacité; investissement immatériel et potentiellement modernisation; réhabilitation. Les catégories par forme et par objectif peuvent se cumuler."),
 ("PIB fictif : 800 puis 1 000 milliards de F CFA; FBCF : 120 puis 180. Calcule les deux taux moyens, le taux marginal et l’efficacité marginale.","15 % puis 18 %. ΔI = 60 et ΔY = 200 : taux marginal 30 %; efficacité marginale = 200/60 ≈ 3,33 unités de production observée par unité de variation de FBCF."),
 ("Investissement brut 75 millions et consommation de capital fixe 22 millions. L’entreprise mobilise 20 millions propres, 35 d’emprunt et 20 de subvention. Calcule l’investissement net et vérifie le financement.","Investissement net = 53 millions; les ressources totalisent 75 millions et couvrent la dépense brute (pas seulement nette)."),
 ("Dans le modèle simple, pmc = 0,8 et ΔI = 12 millions de F CFA. Calcule k et ΔY.","k = 1/(1 − 0,8) = 5; ΔY = 5 × 12 = 60 millions. Il s’agit d’un résultat conditionné par les hypothèses, pas d’une prévision."),
 ("Le coefficient v vaut 3 et la demande supplémentaire durable représente 8 millions de F CFA. Dans le modèle de l’accélérateur, calcule I net induit. Explique une limite.","I net induit = 3×8 = 24 millions. Si des capacités inutilisées suffisent déjà à répondre à la demande, l’investissement effectivement nécessaire peut être plus petit.")
 ])

MONEY=mk("monnaie-credit","Monnaie et crédit",
 [["Fonctions de la monnaie","Intermédiaire d’échange, unité de compte, réserve de valeur"],["M1","Circulation fiduciaire + dépôts transférables"],["M2 (UEMOA)","M1 + autres dépôts compris dans la masse monétaire"],["Contreparties M2","Actifs extérieurs nets + créances intérieures − passifs non monétaires − autres postes nets"],["Intérêt simple (modèle)","Capital × taux annuel décimal × durée en années"],["Parité CFA (UMOA)","1 euro = 655,957 F CFA; repère institutionnel vérifié BCEAO"]],
 ["La monnaie permet les transactions et exprime les prix dans une unité partagée.","Les agrégats regroupent les moyens de paiement et certains dépôts selon leur liquidité; il ne faut pas additionner M1 et M2.","Le crédit est une relation de financement remboursable; les acteurs de l’UMOA exercent des fonctions distinctes."],
 ["<b>Troc</b> : échange direct d’un bien ou d’un service contre un autre.","<b>Monnaie fiduciaire</b> : billets et pièces.","<b>Monnaie scripturale</b> : montants enregistrés sur des comptes, mobilisables pour payer selon les conditions.","<b>Liquidité</b> : facilité de convertir un actif en moyen de paiement sans délai ni forte perte.","<b>Créance</b> : droit du prêteur de recevoir un remboursement; <b>dette</b> : obligation de l’emprunteur.","<b>BCEAO</b> : banque centrale commune des États membres de l’UMOA, dont le Sénégal."],
 [
 ("Les formes et les fonctions de la monnaie",para("Le troc rend parfois difficiles les échanges parce que chacun doit rechercher ce que l’autre accepte. Des objets, des métaux puis des monnaies métalliques et des billets ont été utilisés selon les sociétés et les périodes; cette évolution n’a pas été identique partout.",
 "Le prix d'un bien exprimé en F CFA illustre l’unité de compte; régler un achat montre l’intermédiaire d’échange; conserver du pouvoir d’achat pour plus tard correspond à la réserve de valeur, laquelle peut être affectée par l’inflation. Un virement, une carte et un chèque sont des instruments de paiement, non des unités monétaires différentes.")),
 ("Agrégats et contreparties",para("La BCEAO publie M1, constitué de la monnaie fiduciaire en circulation et des dépôts transférables. M2 ajoute notamment certains dépôts à terme et comptes d’épargne. Cette classification est celle de l’espace UEMOA; les définitions de M2 et M3 ne sont pas universelles.",
 "Les contreparties expliquent le bilan agrégé : créances intérieures (sur l’administration centrale et les autres secteurs) et avoirs extérieurs nets apparaissent avec les autres postes du bilan. Le bulletin BCEAO distingue aussi les passifs non monétaires et autres postes nets, à soustraire pour reconstituer M2. Le modèle fictif suivant montre les composantes, à ne pas confondre avec leurs contreparties.")+
 tab(["Composante","Md F CFA"],[["Circulation fiduciaire",120],["Dépôts transférables",380],["M1",500],["Autres dépôts inclus",200],["M2",700]])+
 bars("Composantes exclusives de M2",["Espèces","Dépôts transf.","Autres dépôts"],[120,380,200],"milliards de F CFA",450)+
 para("La ligne M1 est déjà comprise dans M2. La mesure est un stock à une date; les transactions effectuées au cours d’un mois constituent un flux.")),
 ("Crédit, institutions et marchés",para("Le crédit fournit des fonds maintenant contre une promesse de remboursement. Il peut financer la consommation, le fonds de roulement ou l’investissement. On distingue notamment découvert, prêt à court terme et financements de plus longue durée. Une obligation constitue un titre de dette; une action apporte des fonds propres et ne constitue pas un crédit.",
 "Les banques et systèmes financiers décentralisés exercent des activités de financement ou de dépôt dans le cadre réglementaire de leur catégorie. La BCEAO assure l’émission monétaire commune et met en œuvre la politique monétaire. Le marché monétaire concerne principalement des financements de court terme; le marché financier concerne notamment les titres de plus longue durée, comme certaines obligations et actions.",
 "Un emprunt peut entraîner des intérêts, des frais et un risque de défaut. En exercice, ne calculer un intérêt simple que si l’énoncé le précise; les crédits réels peuvent prévoir un échéancier et d’autres modalités.")),
 ("La zone franc et l’UMOA",para("Le franc CFA a été créé en 1945. Le Sénégal appartient à l’UMOA, dont la monnaie est émise par la BCEAO. Après la dévaluation de 1994, le changement de monnaie de référence vers l’euro en 1999 conduit à la parité de 655,957 F CFA pour 1 euro. Le franc CFA de l’Afrique de l’Ouest et son homonyme d’Afrique centrale ont des banques centrales distinctes.",
 "La réforme annoncée par la BCEAO le 21 décembre 2019 prévoit notamment la fin de la centralisation des réserves de change auprès du Trésor français et le retrait des représentants français des organes de l’UMOA, tout en conservant la parité fixe et la garantie de convertibilité. Ne pas confondre le projet de monnaie ECO avec une mise en circulation effective. Le cours officiel de l’euro affiché par la BCEAO le 24 décembre 2026 demeure à 655,957 F CFA.",
 "Une monnaie commune peut réduire les frais et l’incertitude de change entre membres. Une parité fixe peut stabiliser le taux de change face à la monnaie de référence, mais limite aussi l’usage de ce taux comme instrument propre de politique économique. Ces avantages et contraintes sont à analyser, pas à présenter comme un jugement politique obligatoire."))
 ],
 ("Exemple résolu : compléter un bilan monétaire",tab(["Contrepartie (données fictives)","Md F CFA"],[["Actifs extérieurs nets",150],["Créances intérieures",600],["Passifs non monétaires",40],["Autres postes nets",10]])+
 para("M2 = 150 + 600 − 40 − 10 = 700 milliards de F CFA. Cette valeur correspond aussi à la composition 120 + 380 + 200 = 700. Les deux approches décrivent le même agrégat; on ne doit pas les additionner.")),
 ["Identifier chaque poste comme composante de la monnaie ou contrepartie.","Lire unités et date d’encours; appliquer les signes définis par le tableau BCEAO.","Dans une analyse institutionnelle, distinguer UMOA, BCEAO, banques, marchés et espace africain du franc CFA."],
 ["Détenir une carte de paiement n’est pas détenir une nouvelle monnaie.","Ne pas assimiler action et obligation, ni M1 et l’ensemble M2.","La réforme annoncée en 2019 et un projet de monnaie ne sont pas une preuve d’une circulation effective de l’ECO."],
 [
 ("Un enfant paie un cahier 400 F CFA, compare deux cahiers et conserve 500 F CFA pour demain. Associe chaque acte à une fonction de la monnaie.","Paiement : échange; comparaison des prix : unité de compte; somme conservée : réserve de valeur."),
 ("Circulation fiduciaire 80, dépôts transférables 220, autres dépôts inclus 100, en milliards de F CFA. Calcule M1, M2 et la part de M1 dans M2.","M1 = 300; M2 = 400 milliards; M1/M2 × 100 = 75 %."),
 ("Avoirs extérieurs nets 90, créances intérieures 520, passifs non monétaires 35 et autres postes nets 15, en milliards de F CFA. Détermine M2.","90 + 520 − 35 − 15 = 560 milliards de F CFA."),
 ("Dans un modèle d’intérêt simple, un prêt de 200 000 F CFA porte un taux annuel de 6 % durant six mois. Calcule les intérêts sans frais.","200 000 × 0,06 × 0,5 = 6 000 F CFA. Le remboursement théorique vaut 206 000 F CFA; le modèle ne décrit pas nécessairement les conditions d’un contrat réel."),
 ("Explique le rôle distinct de la BCEAO et d’une banque commerciale, puis donne la valeur théorique en F CFA de 100 euros à la parité institutionnelle.","BCEAO : émission et politique monétaire commune, notamment. Banque commerciale : opérations bancaires, dépôts et financement selon son autorisation. 100 × 655,957 = 65 595,7 F CFA, avant frais et arrondis.")
 ],source=SRC+BCEAO)

METH_DOC=mk("methodologie-documents","Méthodologie 1 — texte et tableau statistique",
 [["Thème","Question générale abordée par le document"],["Thèse (texte argumentatif)","Position soutenue par l’auteur"],["Donnée statistique","Valeur + unité + période + champ"],["Part relative","Valeur d’un poste/total × 100"]],
 ["Lire le document avant de rédiger et identifier la question posée.","Un tableau montre des valeurs; une explication mobilise aussi le cours et doit distinguer observation et hypothèse.","Citer une donnée précise et l’interpréter dans son contexte."],
 ["<b>Source</b> : organisme ou auteur d’origine, distinct de l’endroit où la copie est trouvée.","<b>Champ</b> : population, territoire ou activité étudiée.","<b>Tendance</b> : mouvement général observé.","<b>Comparaison en points</b> : soustraction de pourcentages calculés sur des bases comparables."],
 [
 ("Analyser un texte économique",para("Commencer par le titre, la date, l’auteur et le thème. Repérer le vocabulaire technique, la question, puis l’idée défendue. Distinguer les arguments des exemples. Reformuler avec ses mots et justifier chaque réponse par un élément précis, sans inventer des informations absentes.",
 "Document original : « Dans une commune fictive, deux petites entreprises ont investi dans des équipements moins énergivores. L’une réduit ses coûts, l’autre ferme temporairement pour former ses salariés. Leurs situations rappellent que les effets d’un investissement dépendent de sa mise en œuvre. » L’idée directrice est la diversité des effets d’un investissement; le texte donne deux exemples et ne prétend pas mesurer l’économie nationale.")),
 ("Exploiter un tableau",para("Lire le titre, les unités, les années et les catégories. Calculer s’il manque un indicateur. Employer des phrases comme « entre A et B, la quantité passe de x à y » et préciser si l’on compare une valeur, un rapport ou une part. Pour expliquer, formuler une hypothèse économique sans la transformer en fait prouvé.")+
 tab(["Ménages fictifs","Budget (F CFA)","Alimentation (F CFA)"],[["A",100000,50000],["B",160000,64000]])+
 para("L’alimentation coûte davantage en B (64 000 contre 50 000), mais représente une part plus faible : 40 % contre 50 %. Cela illustre la différence entre montant et poids relatif."))
 ],
 ("Sujet type résolu",para("À partir du tableau ci-dessus, présente le document, compare les dépenses alimentaires et explique le sens des deux coefficients. Réponse possible : le tableau pédagogique compare deux ménages fictifs. L’alimentation augmente de 14 000 F CFA entre A et B, mais sa part recule de 10 points, de 50 % à 40 %. Le budget global de B est plus élevé; on ne peut pas inférer les préférences ni la qualité alimentaire à partir de ces seules données.")),
 ["Rédiger une phrase introductive : nature, titre, unité, champ et période.","Répondre d’abord par une donnée ou un argument précis du document.","Expliquer ensuite avec la leçon et préciser la limite de l’information."],
 ["Ne pas inventer de source réelle pour un dossier fictif.","Le titre ne suffit pas pour donner la thèse d'un texte.","Ne pas confondre hausse de montant et hausse de part."],
 [
 ("Sujet type 1. En te fondant sur le texte original sur l’investissement, formule son thème et son idée principale.","Thème : l’investissement des entreprises. Idée générale : son effet dépend de la manière dont il est réalisé; les deux exemples ne se généralisent pas."),
 ("Sujet type 2. Dans le tableau de ménages, calcule le taux de hausse des dépenses alimentaires entre A et B puis la variation de leur part.","(64 000 − 50 000)/50 000 × 100 = 28 %. La part, de 50 % à 40 %, baisse de 10 points de pourcentage."),
 ("Sujet type 3. Rédige une conclusion en deux phrases répondant à : « L’alimentation est-elle nécessairement moins coûteuse quand son poids dans un budget baisse ? »","Non. Dans les données proposées, elle coûte davantage en B mais le budget total progresse plus fortement; les deux indicateurs ne racontent pas la même chose."),
 ("Sujet type 4. Données fictives : une entreprise emploie 8 personnes en année A et 10 en B, après un investissement. Quel résultat est certain, et quelle affirmation excède le tableau ?","L’emploi augmente de 2 personnes, soit 25 %. Le tableau ne suffit pas pour attribuer avec certitude ces deux embauches à l’investissement : d’autres facteurs peuvent intervenir."),
 ("Sujet type 5. Organise en deux parties une réponse à la proposition « Investir réduit toujours l’emploi », en mobilisant le cours.","I. Des équipements peuvent automatiser des tâches et remplacer certains emplois. II. Ils peuvent aussi créer de nouvelles activités ou accroître la production et les emplois induits. Conclusion nuancée selon le type de projet.")
 ])

METH_CALC=mk("methodologie-calculs-graphiques","Méthodologie 2 — calculs et graphiques",
 [["Variation absolue","VA = valeur finale − valeur initiale"],["Taux de variation","(VA / valeur initiale) × 100"],["Coefficient multiplicateur","Valeur finale / valeur initiale"],["Indice base 100","Valeur courante / valeur de base × 100"],["Part relative","Sous-ensemble / ensemble × 100"],["Valeur en volume","Valeur courante / indice des prix base 100 × 100"]],
 ["Toujours écrire l’indicateur, les valeurs utilisées et les unités.","Utiliser une courbe pour une série chronologique, des barres pour comparer des catégories et un diagramme circulaire pour des parts d'un ensemble.","Un histogramme représente une distribution par classes : avec classes inégales, l’aire, et non la hauteur seule, représente l’effectif."],
 ["<b>Indice</b> : valeur relative à une base 100.","<b>Valeur courante</b> : montant aux prix de la période.","<b>Volume</b> : montant corrigé de la variation des prix avec un indice adapté.","<b>Histogramme</b> : rectangles contigus pour classes d’une variable quantitative continue."],
 [
 ("Calculs de variation et d’indice",para("Pour un taux de variation, le dénominateur est la valeur initiale, si elle n’est pas nulle. Un coefficient de 1,20 correspond à une hausse de 20 %. Une baisse de 10 % après une hausse de 20 % ne s'annule pas : 1,20 × 0,90 = 1,08, soit une hausse totale de 8 %.",
 "Pour comparer en volume, préciser la période de base de l’indice des prix. Dans le modèle où cet indice vaut 120 et la valeur courante 600 millions, la valeur aux prix de base est 600/1,20 = 500 millions. Utiliser un indice adapté, par exemple un déflateur pour un agrégat de production plutôt qu’un indice des prix à la consommation par défaut.")),
 ("Choisir une représentation",growth_graph()+
 tab(["Graphique","Utilité","Précaution"],[["Courbe","Évolution datée","Dates et unités"],["Barres séparées","Comparer des catégories","Axe zéro"],["Circulaire","Parts du total","Total 100 %, angle = part × 360°"],["Bâtons","Valeurs discrètes","Échelle et effectifs"],["Histogramme","Classes contiguës","Aire proportionnelle à l’effectif"]])+
 para("Pour un diagramme circulaire, 25 % correspond à 90°. Pour un histogramme à classes de largeurs différentes, on peut employer la densité effectif/largeur comme hauteur, en indiquant l’unité. Titre, source, légende et échelle sont indispensables. Le diagramme polaire utilise des angles et des rayons; si l’on représente une quantité par l’aire d’un secteur, la surface doit être proportionnelle à cette quantité, pas nécessairement le rayon."))
 ],
 ("Exemple résolu : croissance et volume",tab(["Année","Valeur courante (M F CFA)","Indice des prix base 2023"],[[2023,100,100],[2024,120,110]])+
 para("Croissance en valeur = (120 − 100)/100 = 20 %. Volume en 2024 = 120/1,10 ≈ 109,09 M F CFA aux prix de 2023. Croissance en volume ≈ 9,09 %; la hausse de prix explique une partie de la hausse nominale.")),
 ["Sélectionner la formule et inscrire la base; arrondir en dernier.","Choisir la figure en fonction de la question; étiqueter les axes avant de placer les valeurs.","Interpréter évolution et grandeur avec un verbe, une unité et une période."],
 ["Jamais un taux de variation avec valeur de départ nulle.","Ne pas additionner les taux successifs; multiplier les coefficients.","Une échelle tronquée peut exagérer visuellement une différence; annoncer clairement toute rupture d’axe."],
 [
 ("La production passe de 250 à 300 millions de F CFA. Calcule variation absolue, croissance, coefficient et indice base 100.","+50 millions, +20 %, coefficient 1,2, indice 120."),
 ("Une dépense baisse de 30 % puis augmente de 30 %. Calcule le changement total.","0,7 × 1,3 = 0,91, donc baisse totale de 9 %."),
 ("Valeur nominale = 480 M F CFA et indice des prix = 120 (base 100). Calcule la valeur en volume.","480/1,20 = 400 M F CFA aux prix de l’année de base."),
 ("Sujet type. Un budget total de 80 000 F CFA comporte 20 000 de transport, 40 000 d’alimentation et 20 000 d’autres dépenses. Construis le diagramme circulaire.","Parts 25, 50, 25 %. Angles 90°, 180°, 90°. Légender chaque secteur et préciser que les données sont fictives."),
 ("Histogramme : classe de revenus 0–10 milliers de F CFA, 12 observations; 10–30 milliers, 20 observations. Donne les hauteurs pour des aires proportionnelles.","Largeurs 10 et 20. Densités respectives 12/10 = 1,2 et 20/20 = 1 observation par millier de F CFA. Utiliser ces hauteurs, pas 12 et 20 avec des largeurs différentes.")
 ])

METH_ANALYSE=mk("methodologie-question-analyse","Méthodologie 3 — question d’analyse",
 [["Introduction","Contexte précis, définitions utiles, problème, plan"],["Développement","Idée, justification, exemple, liaison"],["Conclusion","Réponse à la question, limite ou perspective pertinente"]],
 ["La question d'analyse demande une réponse raisonnée : ne pas réciter tout le chapitre.","Une introduction explique le problème à résoudre; les parties construisent une réponse progressive.","Une conclusion apporte une réponse explicite, et ne lance pas un autre développement."],
 ["<b>Problématique</b> : question précise qui organise l’argumentation.","<b>Argument</b> : raison qui soutient une idée.","<b>Illustration</b> : exemple ou donnée justifiant l’argument.","<b>Nuance</b> : condition ou limite qui évite une généralisation."],
 [
 ("Décomposer la consigne",para("Identifier les mots-clés, l’objet exact et le verbe de consigne. Définir les concepts dont dépend la réponse. Pour « dans quelle mesure », chercher les mécanismes et leurs conditions ou limites. Pour « distinguez », comparer des critères; pour « montrez », construire les arguments pertinents."),
 ),
 ("Construire, justifier et organiser",para("Choisir deux ou trois grandes idées selon la question, plutôt que suivre un plan automatique. Dans chaque paragraphe, annoncer l’idée, développer son mécanisme économique, donner un exemple pertinent, puis faire le lien avec le sujet.")+
 tab(["Sujet type","Plan possible"],[["Pourquoi la hausse du revenu ne se traduit-elle pas toujours par la même hausse de consommation ?","1. Revenu et propensions. 2. Prix, préférences et autres déterminants."],["Quels effets peut avoir l’investissement sur l’emploi ?","1. Capacité et activités nouvelles. 2. Modernisation et effets variables sur les tâches."]])+
 para("Ces plans sont des exemples, non des plans uniques. Éviter les exemples fabriqués présentés comme des statistiques réelles; les cas pédagogiques peuvent être explicitement fictifs."))
 ],
 ("Sujet type résolu : l'investissement favorise-t-il toujours l'emploi ?",para("<b>Introduction.</b> Investir implique de renouveler ou d’augmenter les moyens durables de production. Une entreprise peut chercher à produire davantage, mais également à économiser des coûts. On s’interroge donc sur les conditions dans lesquelles l’investissement accroît l’emploi.",
 "<b>Développement.</b> L’accroissement de capacité peut exiger plus de salariés et stimuler des commandes auprès d’autres entreprises. Les revenus associés peuvent soutenir la demande. Exemple fictif : un atelier ouvre un deuxième espace de production et doit recruter. Toutefois, la modernisation peut remplacer certaines tâches ou requérir des compétences nouvelles. L’effet dépend aussi de la demande réelle et des capacités inutilisées.",
 "<b>Conclusion.</b> L’investissement peut contribuer à l’emploi, notamment par la hausse de l’activité, mais le résultat n’est pas automatique; son type, les compétences et l’environnement économique comptent.")),
 ["Préparer un brouillon avec concepts et arguments, sélectionner un exemple pour chaque grande idée.","Rédiger les liens logiques; expliquer pourquoi chaque exemple soutient l'argument.","Vérifier que la conclusion répond au sujet, sans remplacer la réponse par une formule passe-partout."],
 ["Ne pas confondre description et explication.","Une affirmation telle que « toujours » ou « jamais » doit être justifiée ou nuancée.","Ne pas attribuer à un auteur une citation non vérifiée."],
 [
 ("Sujet type 1. La baisse du prix suffit-elle toujours à faire augmenter la demande ? Écris problématique et plan.","Problématique : le prix explique-t-il à lui seul les choix des acheteurs ? I. Sous hypothèses, une baisse du prix accroît normalement la quantité demandée. II. Revenu, goûts, autres prix et anticipations déplacent la demande."),
 ("Sujet type 2. Les modes de financement de l’investisseur se valent-ils ? Donne deux arguments contrastés.","Ressources propres : pas de dette nouvelle, mais fonds limités. Dette : permet de mobiliser des ressources externes mais implique remboursement et coût. Actions et subventions comportent aussi des contreparties ou des conditions spécifiques."),
 ("Sujet type 3. Montre comment le prix d’équilibre se forme et explique une limite du modèle concurrentiel.","L'offre et la demande se rencontrent au prix pour lequel leurs quantités sont égales. À prix bas, une demande excédentaire peut apparaître, à prix élevé une offre excédentaire; le modèle suppose notamment acteurs et règles définis. Un pouvoir de marché important peut modifier ce mécanisme."),
 ("Sujet type 4. Rédige une conclusion nuancée pour « Le crédit est-il toujours favorable au développement ? »","Le crédit peut financer des capacités et des activités utiles, mais la qualité des projets et les capacités de remboursement conditionnent cet effet. Un financement inadapté peut accroître les difficultés."),
 ("Sujet type 5. Rédige un paragraphe argumenté sur une monnaie commune.","Une monnaie partagée peut faciliter les échanges des membres en évitant les conversions de monnaie entre eux. Cependant, le cadre commun impose une politique monétaire coordonnée qui ne coïncide pas nécessairement avec tous les besoins nationaux. Distinguer bénéfices et contraintes permet d’éviter une conclusion générale non justifiée.")
 ])

# Ordre proposé d'étude : calendrier du curriculum, puis atelier de synthèse.
ECO_L2 = [MARKETS,METH_DOC,SAVING,METH_CALC,INVEST,MONEY,METH_ANALYSE]
