# -*- coding: utf-8 -*-
"""Enrichissement de Première L2 Économie : conserve le module historique et ses cinq activités par fiche.
Les nombres des nouvelles activités sont fictifs, les références sont conservées.
"""
from copy import deepcopy
import re
from .premiere_economie import ECO_L2 as BASE, para, tab, fig, p, svg_frame, svg_label

ECO_L2 = deepcopy(BASE)
by_slug={c["slug"]:c for c in ECO_L2}

def expand(slug, title, body, activities, methods=(), traps=(), ref=""):
    c=by_slug["economie-"+slug]
    c["sections"].append((title,body))
    c["exercices"].extend((re.sub(r"^\d+\. ", "", q),p(a)) for q,a in activities)
    c["methode"].extend(methods)
    c["pieges"].extend(traps)
    c["source"]+=" Les nouveaux dossiers et données sont fictifs et originaux ; référentiel non daté, consulté par copies secondaires."
    c["sous"]="Fiche leçon · Première L2 · Économie générale · "+str(len(c["exercices"]))+" exercices corrigés"
    if ref: c["source"]+=" "+ref

def price_shift():
    # Q horizontal, p vertical. p 0--40, Q 0--120. QO=20+2p ; QD=100-2p ; QD'=120-2p.
    x=lambda q:48+2.25*q
    y=lambda pp:220-4.4*pp
    out=[svg_frame(360,285,"Déplacement de la demande, deux équilibres")]
    for pp in range(0,41,10):
        out.extend([f'<path d="M48 {y(pp)} H318" stroke="#d7e0e8"/>',svg_label(40,y(pp)+4,pp,anchor="end",size=11)])
    for q in range(0,121,20):
        out.append(svg_label(x(q),239,q,size=11))
    out.append('<path d="M48 38 V220 H325" stroke="#20344a" stroke-width="2" fill="none"/>')
    for qs,qe,col,dash in [(20,100,"#995522",""),(100,20,"#1b5b95",""),(120,40,"#0e7955",' stroke-dasharray="6 3"')]:
        out.append(f'<path d="M{x(qs)} {y(0)} L{x(qe)} {y(40)}" stroke="{col}" stroke-width="3" fill="none"{dash}/>')
    for q,pp,dx,dy,num in [(60,20,-7,15,"E₀"),(70,25,11,-8,"E₁")]:
        out.append(f'<path d="M48 {y(pp)} H{x(q)} V220" stroke="#596c82" stroke-dasharray="3 4" fill="none"/><circle cx="{x(q)}" cy="{y(pp)}" r="4" fill="#20344a"/>')
        out.append(svg_label(x(q)+dx,y(pp)+dy,num,size=13))
    out += [svg_label(18,18,"Prix (centaines de F CFA)",anchor="start"),svg_label(182,259,"Quantité (sacs par jour)"),svg_label(182,278,"Offre orange · D₀ bleue · D₁ verte pointillée",size=11),"</svg>"]
    return fig("".join(out),"Hausse fictive de demande : de E₀(60 ; 20) à E₁(70 ; 25), offre inchangée.")

expand("prix-marches","Approfondissement : chocs de marché et lecture du profit",
    para("Un changement du prix seul ne change pas la demande au sens de la relation complète. En revanche, si les préférences changent, la demande peut être plus forte à tous les prix. Avec les fonctions fictives Qd = 100 − 2p, Qo = 20 + 2p, le premier équilibre est (Q = 60 ; p = 20). Une nouvelle demande Qd′ = 120 − 2p fait passer l’équilibre à (70 ; 25). Le prix unitaire est mesuré en centaines de F CFA.")+price_shift()+
    para("Pour déterminer un profit maximal, un tableau discret est suffisant : calculer RT et CT pour chaque quantité, puis comparer leurs différences. En entreprise, les quantités ne sont pas nécessairement continues. Le coût fixe moyen diminue avec la quantité si les coûts fixes restent constants.")+
    tab(["q","CF","CV","CT","RT (p = 400)","Profit"],[[0,300,0,300,0,-300],[1,300,120,420,400,-20],[2,300,300,600,800,200],[3,300,570,870,1200,330],[4,300,970,1270,1600,330],[5,300,1550,1850,2000,150]])+
    para("Le maximum sur les quantités testées est de 330 F CFA, atteint à q = 3 et q = 4. Entre 3 et 4, le coût marginal discret vaut 400 F CFA, égal au supplément de recette."),
    [
    ("6. Marché fictif : Qd = 160 − 4p et Qo = 40 + 2p, p en centaines de F CFA. Calcule le prix, les quantités à p = 10 et le rationnement éventuel.","Équilibre : p = 20, Q = 80. À p = 10, Qd = 120 et Qo = 60. Excès de demande de 60 ; au prix imposé, l’offre limite les transactions possibles."),
    ("7. Reprends le choc de demande du graphique. Calcule les variations relatives du prix et de la quantité d’équilibre.","Prix + (25−20)/20 = 25 %. Quantité + (70−60)/60 = 16,67 %. Ces valeurs dépendent des fonctions fictives."),
    ("8. Pour le tableau de production de l’approfondissement, calcule CF moyen, CV moyen, CT moyen et recette moyenne à q = 3.","CFM = 300/3 = 100 ; CVM = 570/3 = 190 ; CTM = 870/3 = 290 ; RM = 1200/3 = 400 F CFA. Profit unitaire = 110 F CFA."),
    ("9. Avec une recette totale 600q et CT = 500 + 200q + 40q², détermine le q continu optimal et le profit.","π = 400q − 40q² − 500 = 500 − 40(q−5)². Maximum à q = 5, profit 500 F CFA. Domaine q ≥ 0."),
    ("10. Deux acheteurs se disputent la récolte de nombreux vendeurs, dans un marché bien délimité. Un seul acheteur subsiste ensuite. Comment évolue la structure ? Explique un effet possible.","Oligopsone puis monopsone. Un pouvoir d’achat plus concentré peut affaiblir la négociation des vendeurs ; les possibilités de débouchés et règles de marché importent.")
    ],("Tracer une courbe d’offre et de demande à partir de deux points de chacune ; vérifier graphiquement les coordonnées à l’intersection.",),("Le coût moyen n’est défini que pour q strictement positif.",))

def budget():
    out=[svg_frame(360,285,"Droite de budget et courbe d’indifférence"),svg_label(15,18,"Bien y (unités)",anchor="start")]
    x=lambda q:44+31*q; y=lambda q:220-44*q
    out.append('<path d="M44 38 V220 H310" stroke="#20344a" stroke-width="2" fill="none"/>')
    for n in range(9): out.append(svg_label(x(n),239,n,size=11))
    for n in range(5): out.append(svg_label(36,y(n)+4,n,anchor="end",size=11))
    out.append(f'<path d="M{x(0)} {y(4)} L{x(8)} {y(0)}" stroke="#214f94" stroke-width="3"/>')
    pts=" ".join(f"{x(i/10):.3f},{y(8/(i/10)):.3f}" for i in range(20,81))
    out.append(f'<polyline points="{pts}" fill="none" stroke="#0e7955" stroke-width="3" stroke-dasharray="5 3"/>')
    out.append(f'<circle cx="{x(4)}" cy="{y(2)}" r="5" fill="#20344a"/>')
    out+= [svg_label(x(4)+8,y(2)-12,"A(4 ; 2)",anchor="start",size=12),svg_label(210,257,"Bien x (unités)"),svg_label(180,276,"Bleu : budget ; vert : utilité U = 8",size=11),"</svg>"]
    return fig("".join(out),"Budget 40 000 F CFA, prix x = 5 000 et y = 10 000. Le panier A maximise ici U = xy.")

expand("consommation-epargne","Approfondissement : utilité, budget et comportement",
    para("Représenter U(x,y)=xy par une courbe d’indifférence : chaque panier sur xy = 8 procure la même utilité dans le modèle choisi. Ainsi y = 8/x pour x > 0. La droite de budget 5 000x + 10 000y = 40 000 est décroissante. Le panier A (4 ; 2) est sur les deux courbes. Pour les paniers continus abordables avec prix positifs, U = 4x − 0,5x² au bord du budget, soit 8 − 0,5(x−4)² : maximum à x = 4. Les préférences sont modélisées, non observées.")+budget()+
    para("L’effet de démonstration relève notamment de l’imitation sociale. L’effet cliquet évoque les dépenses difficiles à réduire lorsque le revenu baisse, par exemple un abonnement ou une habitude durable. Les motifs d’épargne peuvent inclure la précaution, le financement d’un achat, un projet scolaire et le transfert de patrimoine. Épargne positive ne signifie pas nécessairement dépôt bancaire ; le désendettement peut aussi modifier le patrimoine."),
    [
    ("6. Un foyer fictif reçoit 240 000 F CFA et dépense 90 000 en alimentation, 50 000 au logement, 30 000 au transport et 30 000 ailleurs. Donne épargne, coefficients budgétaires et PMC.","C = 200 000 ; S = 40 000 F CFA. Coefficients des dépenses : 45 %, 25 %, 15 %, 15 %. PMC = 200/240 = 83,33 %."),
    ("7. Deux foyers ont un revenu de 300 000 F CFA. L’un possède 2 unités de consommation, l’autre 3. Calcule un niveau de vie par unité.","150 000 et 100 000 F CFA par unité de consommation. Le revenu total est identique mais le niveau de vie mesuré diffère ; unités déjà fournies par le modèle."),
    ("8. Sur le graphique budget, compare A(4;2), B(2;3), C(6;2). Quels paniers sont abordables et lequel maximise U parmi eux ?","A coûte 40 000, U = 8 ; B coûte 40 000, U = 6 ; C coûte 50 000, U = 12 mais n’est pas abordable. A est préféré parmi les accessibles."),
    ("9. Un revenu passe de 150 à 180 milliers de F CFA. Les dépenses alimentaires de 60 à 66, et toutes dépenses de 120 à 144. Calcule élasticité-revenu et poids alimentaire.","Revenu +20 %, alimentation +10 %, élasticité 0,5. Parts : 60/120 = 50 %, 66/144 = 45,83 %, soit −4,17 points. Montant alimentaire en hausse malgré part en baisse."),
    ("10. Le revenu baisse de 10 %, mais la consommation diminue seulement de 2 %. Explique l’effet cliquet possible et une limite de cette inference.","Dépenses habituelles ou engagements durablement difficiles à réduire. Les chiffres sont compatibles avec un effet cliquet mais ne le prouvent pas : transferts, prix, crédit ou stratégies de ménage peuvent aussi expliquer.")
    ],("Distinguer courbe d’indifférence et droite de budget ; vérifier le coût avant de comparer l’utilité.",))

def multiplier():
    vals=[80,40,20,10,5]
    out=[svg_frame(360,235,"Multiplicateur : cinq premières vagues"),svg_label(180,19,"Dépenses induites (M F CFA)",size=14),'<path d="M44 36 V185 H330" stroke="#20344a" stroke-width="2" fill="none"/>']
    for v in (0,20,40,60,80):
        yy=185-1.6*v
        out.extend([f'<path d="M44 {yy} H330" stroke="#d7e0e8"/>',svg_label(36,yy+4,v,anchor="end",size=11)])
    for i,v in enumerate(vals):
        x=60+i*54; h=1.6*v
        out.extend([f'<rect x="{x}" y="{185-h}" width="32" height="{h}" rx="2" fill="#386c9a"/>',svg_label(x+16,179-h,v,size=12),svg_label(x+16,205,i+1,size=12)])
    out += [svg_label(180,225,"Vague · données fictives",size=12),"</svg>"]
    return fig("".join(out),"ΔI = 80 M F CFA et pmc = 0,5. Les cinq vagues affichées totalisent 155 ; la somme théorique infinie vaut 160.")

expand("investissement","Approfondissement : mécanismes, financement et indicateurs",
    para("Le multiplicateur peut être compris par des vagues successives de revenu et consommation : 80 + 40 + 20 + 10 + 5 = 155, puis d’autres vagues de plus en plus faibles dans un modèle fermé sans impôts, pmc = 0,5. La dépense autonome initiale de 80 millions produit théoriquement 160 millions de revenu supplémentaire.")+multiplier()+
    para("L’accélérateur est différent : un besoin de capacité peut découler d’une augmentation durable de la demande. Le coefficient de capital exprime le capital nécessaire par unité annuelle de production dans un modèle. Un choc temporaire ne justifie pas automatiquement un investissement durable.")+
    tab(["Financement","Avantage possible","Contrainte"],[["Autofinancement","Pas de dette externe nouvelle","Ressources internes limitées"],["Emprunt","Fonds disponibles avant recettes","Intérêts et remboursement"],["Émission d’actions","Fonds propres supplémentaires","Partage des droits de propriété"],["Crédit-bail","Usage du bien sans achat immédiat","Loyers et obligations contractuels"],["Aide/subvention","Réduit le besoin de financement propre","Conditions d’éligibilité"]]),
    [
    ("6. PIB fictif de 1 800 à 2 000 Md F CFA ; FBCF de 270 à 320 Md. Calcule taux moyens, taux marginal, efficacité marginale.","15 %, 16 % ; taux marginal (50/200)×100 = 25 % ; efficacité marginale = 200/50 = 4 (ou 400 % selon convention de l’énoncé)."),
    ("7. Capital fixe acquis 95 M F CFA, vendu 10 M ; consommation de capital fixe 22 M. Donne FBCF et investissement net, selon les hypothèses simplifiées.","FBCF = 95−10 = 85 M ; investissement fixe net = 85−22 = 63 M F CFA."),
    ("8. Une menuiserie fictive prévoit 18 M de machines et 12 M de bâtiment. Elle a 11 M de ressources propres et une aide de 4 M. Quel financement manque ? Quelle est la part de fonds propres ?","Besoins 30 M, ressources 15 M, reste 15 M. Part des ressources propres = 11/30×100 ≈ 36,67 %. À distinguer d’un accord bancaire ou d’une rentabilité."),
    ("9. Une dépense autonome de 50 M F CFA avec pmc = 0,6 : premières trois vagues, somme théorique et différence.","Vagues 50, 30, 18 soit 98 M. k = 1/(1−0,6) = 2,5 donc 125 M au total ; 27 M correspondent aux vagues suivantes."),
    ("10. Si v = 2,5 et la production annuelle passe de 40 à 52 M, calcule le capital nécessaire en modèle simple avant et après. Explique si cela reste vrai avec 20 M de capacité inutilisée.","K initial 100 M, final 130 M, augmentation 30 M. La capacité inutilisée réduit le besoin éventuel ; une estimation réelle dépend de la capacité en réserve et de la demande durable.")
    ],("Pour un mécanisme dynamique, préciser si l’investissement est la cause (multiplicateur) ou la conséquence (accélérateur) d’une variation du revenu.",))

def money_stack():
    out=[svg_frame(360,170,"Composition de M2 sans double compte"),svg_label(180,18,"M2 = 800 milliards de F CFA",size=15)]
    for x,w,label,col in [(20,64,"Espèces 160","#386c9a"),(84,144,"Dépôts transférables 360","#0e7955"),(228,112,"Autres 280","#995522")]:
        out.append(f'<rect x="{x}" y="45" width="{w}" height="42" fill="{col}"/>')
        # compact labels; amounts in bar and categories below
        out.append(svg_label(x+w/2,71,label.split()[-1],color="#fff",size=13))
    out += ['<path d="M20 95 V105 H228 V95" stroke="#20344a" fill="none" stroke-width="2"/>',svg_label(124,121,"M1 = 520",size=13),svg_label(180,141,"Espèces bleu · dépôts transférables vert",size=11),svg_label(180,156,"Autres dépôts orange · données fictives",size=11),"</svg>"]
    return fig("".join(out),"Chaque segment est proportionnel à sa contribution. M1 étant déjà inclus dans M2, ne pas sommer M1 et M2.")

expand("monnaie-credit","Approfondissement : lecture des agrégats et nature des financements",
    para("Le tableau des composantes et celui des contreparties représentent deux décompositions du même total. Dans l’exemple pédagogique, M2 = 160 + 360 + 280 = 800 milliards de F CFA. M1 = 520. Les autres dépôts ne sont pas tous immédiatement transférables pour un paiement, mais constituent une partie de M2 selon la classification BCEAO. Les disponibilités monétaires correspondent ici à M1 ; le terme scolaire disponibilités quasi-monétaires désigne les autres dépôts inclus dans M2, moins directement mobilisables. Vérifier la définition exacte du tableau statistique étudié.")+money_stack()+
    para("Un crédit bancaire peut s’accompagner de la création d’un dépôt dans le système bancaire : une créance pour la banque, une dette pour l’emprunteur et un dépôt inscrit au passif de la banque. Le remboursement du principal réduit, toutes choses égales par ailleurs, ces postes. Ce modèle de bilan simplifié n’implique pas que la banque puisse prêter sans contraintes de réglementation, de liquidité ou de solvabilité.")+
    tab(["Exemple stylisé","Actif banque","Passif banque"],[["Crédit accordé","Créance +100","Dépôt +100"],["Remboursement du principal (simplifié)","Créance −100","Dépôt −100"]])+
    para("Le marché monétaire met en relation les besoins et capacités de financement à court terme ; le marché financier concerne notamment les titres de plus longue durée. Une action confère une participation au capital, une obligation constate une dette. Le risque du financement dépend du contrat et de l’émetteur."),
    [
    ("6. M1 = 350 Md F CFA, dépôts transférables = 240, M2 = 600. Calcule les espèces et autres dépôts inclus, puis la part des espèces dans M2.","Espèces = 350−240 = 110 Md. Autres dépôts = 600−350 = 250 Md. Part = 110/600×100 ≈ 18,33 %."),
    ("7. Contreparties fictives : avoirs extérieurs nets 160, créances intérieures 750, passifs non monétaires 80. M2 = 800 Md. Calcule autres postes nets dans la convention du cours.","Autres postes nets = 160+750−80−800 = 30 Md F CFA."),
    ("8. Prêt fictif de 300 000 F CFA à intérêt simple de 5 % l’an pendant neuf mois, sans frais. Calcule intérêt et montant théorique dû.","I = 300 000×0,05×9/12 = 11 250 F CFA ; total 311 250. Ce n’est pas une offre de crédit réelle."),
    ("9. Une banque accorde un prêt et crédite le compte de l’emprunteur de 80 000 F CFA dans un modèle sans frais. Quels postes augmentent et de combien ?","Actif bancaire : créance sur l’emprunteur +80 000 ; passif bancaire : dépôt +80 000. Pour l’emprunteur : actif dépôt et dette +80 000."),
    ("10. Compare monnaie commune et parité fixe. Un prix en euros est 40 ; calcule l’équivalent CFA à la parité indiquée, hors frais.","Une monnaie commune est partagée entre membres ; une parité fixe lie son taux de change à une autre monnaie. 40×655,957 = 26 238,28 F CFA hors frais et arrondis.")
    ],("Comparer les stocks à une date et calculer les parts à partir d’un total cohérent.",),("Ne pas transformer l’exemple de création d’un dépôt en description exhaustive de la politique monétaire.",))

expand("methodologie-documents","Approfondissement : dossier mixte, texte et statistiques",
    para("<b>Document A, texte fictif.</b> Dans une commune, un service de transport améliore son parc. Il réduit la consommation de carburant par trajet, mais le nombre de trajets augmente à la suite d’une hausse de la fréquentation. Les dépenses de carburant totales peuvent donc diminuer ou augmenter selon l'ampleur des deux évolutions.")+
    tab(["Document B — données fictives","Année A","Année B"],[["Trajets",1000,1500],["Carburant par trajet (litres)",8,6],["Carburant total (litres)",8000,9000]])+
    para("On observe l’amélioration de la consommation unitaire (−25 %), mais un accroissement du volume total (+12,5 %). Un commentaire distingue efficacité unitaire et résultat global. Il ne peut pas inférer les émissions exactes sans autre donnée."),
    [
    ("6. Présente le document B (nature, champ, unité et période), puis donne son idée principale.","Tableau de comparaison fictif d’un service de transport sur deux périodes A et B. Unités : trajets et litres. La consommation unitaire baisse alors que le total augmente."),
    ("7. Calcule le taux de hausse des trajets et le taux de baisse des litres par trajet.","Trajets +50 %, consommation par trajet −25 %. Produit des coefficients 1,5×0,75 = 1,125 ; total +12,5 %."),
    ("8. Un élève affirme que l’investissement a nécessairement augmenté la pollution. Justifie pourquoi le dossier ne suffit pas.","Le dossier indique des litres de carburant et des trajets, mais ne renseigne ni le carburant, ses émissions, la fréquentation par véhicule, les autres effets ni le scénario sans investissement."),
    ("9. Distingue dans le texte A un fait pédagogique et une condition à vérifier.","Le scénario rapporte la baisse de consommation par trajet et la hausse de fréquentation ; l’évolution du total dépend du produit des deux évolutions. Le tableau fictif permet ici de calculer le résultat."),
    ("10. Rédige une synthèse courte des documents : bénéfice, limite et piste d’investigation.","Le service consomme moins par trajet, signe d’efficacité unitaire dans le scénario. L’augmentation des trajets entraîne néanmoins une hausse de consommation totale. Il faudrait des données sur coûts, fréquentation et émissions pour évaluer l’impact global.")
    ],("Relier le texte et les valeurs du tableau sans transformer une hypothèse causale en conclusion démontrée.",))

def hist():
    out=[svg_frame(360,230,"Histogramme classes inégales"),svg_label(180,18,"Densité (effectif par unité)",size=14)]
    out.append('<path d="M48 32 V185 H330" stroke="#20344a" stroke-width="2" fill="none"/>')
    for v in (0,1,2,3):
        y=185-45*v
        out.extend([f'<path d="M48 {y} H318" stroke="#d7e0e8"/>',svg_label(39,y+4,v,size=11,anchor="end")])
    for a,b,n in [(0,10,20),(10,30,30),(30,40,10)]:
        x=48+6*a;w=6*(b-a);h=45*n/(b-a)
        out.append(f'<rect x="{x}" y="{185-h}" width="{w}" height="{h}" fill="#9ac8de" stroke="#214f94" stroke-width="1.5"/>')
        out.append(svg_label(x+w/2,180-h,n,size=12))
    out += [svg_label(48,204,0,size=11),svg_label(108,204,10,size=11),svg_label(228,204,30,size=11),svg_label(288,204,40,size=11),svg_label(180,221,"Revenus (milliers de F CFA) ; effectifs au-dessus",size=11),"</svg>"]
    return fig("".join(out),"Classes d’amplitudes 10, 20, 10 ; effectifs 20, 30, 10. Densités : 2, 1,5, 1. Les aires représentent les effectifs.")

expand("methodologie-calculs-graphiques","Approfondissement : données, indices et histogramme",
    para("Avant toute représentation, vérifier si l’on compare des catégories distinctes ou des classes contiguës, puis choisir l’échelle. Dans un histogramme, les effectifs sont rendus proportionnels aux aires. Si les classes n’ont pas la même largeur, employer des densités.")+hist()+
    tab(["Classe (milliers F CFA)","Effectif","Amplitude","Densité"],[["[0 ; 10[",20,10,2],["[10 ; 30[",30,20,1.5],["[30 ; 40[",10,10,1]])+
    para("La classe centrale est la plus nombreuse mais la première est la plus dense. Les deux questions ont donc des réponses différentes. Pour changer la base d’un indice, diviser chaque indice par celui de la nouvelle base, puis multiplier par 100."),
    [
    ("6. Indice base 2022 = 100 en 2022, 125 en 2023 et 150 en 2024. Rebase en 2023.","2022 = 80, 2023 = 100, 2024 = 120. Le taux de 2023 à 2024 est +20 % quelle que soit la base."),
    ("7. Une somme nominale passe de 200 à 240 M tandis que le déflateur passe de 100 à 125 (même base). Calcule hausse nominale et variation en volume.","Nominal +20 %. Volume final = 240/1,25 = 192 M aux prix de base. Variation réelle (192−200)/200 = −4 %."),
    ("8. À partir de l’histogramme, calcule les parts d’observations par classe et explique la différence entre classe la plus dense et classe la plus nombreuse.","Total 60. Parts : 33,33 %, 50 %, 16,67 %. Classe la plus nombreuse [10;30[, mais densité maximale 2 dans [0;10[."),
    ("9. Les dépenses annuelles fictives sont 125, 100, 75 M F CFA par catégorie. Calcule les angles d’un diagramme circulaire et indique les axes utiles pour un diagramme en barres.","Total 300 ; angles 150°, 120°, 90°. Barres : catégories sur un axe, montants en M F CFA sur l’autre, origine zéro."),
    ("10. Une part dans le PIB passe de 12 % à 15 %. Donne écart en points et variation relative de cette part ; rédige une phrase.","+3 points de pourcentage et +25 % relativement à 12 %. La part a progressé d’un quart par rapport à son niveau initial, sans information directe sur les montants.")
    ],("Vérifier somme, largeur et unité d’un histogramme ; noter la base dans chaque tableau d’indice.",))

expand("methodologie-question-analyse","Approfondissement : argumenter et apprécier une politique",
    para("La copie intégrale du curriculum atteste explicitement une méthodologie 3, consacrée au traitement de la question d’analyse, à la suite du chapitre 4 (section finale, absente du sommaire de la copie StudyLib). Cet atelier prépare une réponse construite ; il ne constitue pas un cinquième chapitre thématique. Partir d’un objectif, identifier le mécanisme, donner un exemple, examiner les conditions et les limites. Ne retenir un chiffre réel que si une source et une date sont disponibles.")+
    tab(["Verbe d’action","Production attendue"],[["Distinguer","Critères de comparaison"],["Calculer et interpréter","Formule, résultat, unité et sens"],["Analyser","Mécanisme, conditions et limites"],["Discuter","Arguments contrastés, jugement nuancé"]])+
    para("Exemple : un prix plafonné sous un prix d’équilibre théorique rend possible un excès de demande. Dans un contexte réel, les effets dépendent aussi de l’application du plafond, du coût de production et de la distribution. Le jugement porte donc sur des conditions concrètes, et non sur la seule formule."),
    [
    ("6. Sujet type : la croissance du revenu suffit-elle à améliorer le niveau de vie ? Propose un plan et un exemple.","I. Davantage de revenu rend davantage de biens accessibles à prix fixés. II. Prix, taille du foyer et composition du revenu changent le pouvoir d’achat. Exemple fictif : revenu +10 % et prix +10 % impliquent pouvoir d’achat stable dans ce modèle."),
    ("7. Sujet type : comment une aide à l’investissement peut-elle stimuler l’activité ? Écris un paragraphe argumenté et une limite.","Une aide peut réduire le coût de financement d’un équipement et rendre possible un nouveau projet. Ce projet accroît potentiellement capacité et commandes. Mais il faut vérifier l’utilité, la demande et les coûts futurs : une aide ne garantit pas la rentabilité."),
    ("8. Sujet type : différencie crédit et épargne, puis explique leur relation.","L’épargne correspond à une part de revenu non consommée ; le crédit est un financement à rembourser. Les dépôts peuvent contribuer aux ressources d’intermédiation financière, mais ne sont pas la seule contrainte des banques. Une même personne peut épargner et emprunter."),
    ("9. Sujet type : un prix très bas avantage-t-il toujours les consommateurs ? Rédige une conclusion argumentée.","Un prix inférieur réduit la dépense unitaire si le bien reste accessible. S’il provoque une offre insuffisante ou une dégradation des conditions de vente, cet avantage peut se réduire. Le volume disponible et la qualité comptent, avec l’objectif social éventuel."),
    ("10. Corrige ce raisonnement : « Notre FBCF augmente de 20 %, donc le PIB augmentera forcément de 20 %. »","La FBCF est une composante de la dépense et une mesure d’investissement fixe ; son taux de variation n’est pas celui du PIB. L’effet sur la production dépend des capacités, importations, autres dépenses et caractéristiques des projets. Le multiplicateur simple exige des hypothèses distinctes.")
    ],("Vérifier les verbes de consigne, choisir un mécanisme et donner une limite précise.",),ref="La méthodologie 3 (question d’analyse) est attestée dans la section finale de la copie Scribd du curriculum, même si le sommaire de la copie StudyLib s’arrête aux deux premières méthodes.")

# L’import n’altère pas les dictionnaires d’origine, les cinq exercices existants, leurs slugs ou leurs références.

from .premiere_eco_pc_visuels import economie as visuels_economie
visuels_economie(ECO_L2)

from .premiere_economie_dossiers_sn import enrich as enrich_dossiers_sn
enrich_dossiers_sn(ECO_L2)

from .premiere_economie_dossiers_sn2 import enrich_dossiers_sn2
enrich_dossiers_sn2(ECO_L2)

from .premiere_economie_dossiers_sn3 import enrich_dossiers_sn3
enrich_dossiers_sn3(ECO_L2)
