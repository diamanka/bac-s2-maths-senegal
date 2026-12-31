# -*- coding: utf-8 -*-
"""Première L1/L2 — supplément original conforme aux repères du programme APAMS 2006 pp. 88–94.
Les onze fiches, 55 activités et références historiques restent inchangées.
"""
from copy import deepcopy
from .premiere_maths_l import MATHS_L as BASE, p, m, table as base_table, fig, svg_open, txt, pt, axes, courbe
def table(headers, rows):
    return base_table([str(x) for x in headers], rows)

MATHS_L = deepcopy(BASE)
by_slug={c["slug"]:c for c in MATHS_L}

def add(slug,title,body,exos,method=(),traps=()):
    c=by_slug[slug]
    c["sections"].append((title,body))
    c["exercices"].extend((q,p(a)) for q,a in exos)
    c["methode"].extend(method)
    c["pieges"].extend(traps)
    c["sous"]+=" · "+str(len(c["exercices"]))+" exercices corrigés"
    c["source"]+=" Approfondissements et exercices supplémentaires originaux ; données contextualisées fictives."

def polysign():
    s=svg_open(360,125,"Signe de (x+2)(x−1)²",fs=13)
    s+=txt(180,19,"Signe de P(x) = (x + 2)(x − 1)²")
    for x,label in [(24,"−∞"),(116,"−2"),(247,"1"),(336,"+∞")]: s+=txt(x,42,label,bold=False)
    s+='<path d="M24 50 H336 M116 35 V100 M247 35 V100" stroke="#71819c" fill="none" stroke-width="1"/>'
    for x,label,color in [(67,"−","#a63830"),(116,"0","#344563"),(181,"+","#166450"),(247,"0","#344563"),(292,"+","#166450")]:
        s+=txt(x,77,label,col=color)
    s+=txt(180,113,"La racine 1 est double : pas de changement de signe.",bold=False,col="#465678")
    return s+"</svg>"

add("systemes-equations-inequations","Approfondissement : échelonnement, frontière et objectif",
    p("Après avoir supprimé une inconnue, une ligne nulle indique une équation redondante à cet étage ; elle ne permet pas à elle seule d’affirmer que toutes les solutions sont possibles. Par exemple, x+y=5 et 2x+2y=10 donnent y=5−x, donc une infinité de couples. Dans x+y=5 et 2x+2y=11, l’élimination donne 0=1 : contradiction.")+
    table(["Contraintes","Sommets admissibles","Objectif"],[["x≥0, y≥0, x+y≤7, y≤3","(0;0), (7;0), (4;3), (0;3)","Z = 2x + 5y"],["Valeurs aux sommets","0, 14, 23, 15","Maximum 23 en (4;3)"]])+
    p("Tester tous les sommets évite de confondre maximum d’une coordonnée et maximum d’un objectif. Si deux sommets voisins maximisent également un objectif linéaire, le segment qui les relie est lui aussi optimal."),
    [
    ("Résoudre "+m(r"x+y+z=8,\ 2x+y-z=3,\ x-2y+z=-1")+".","Première moins troisième : 3y=9, donc y=3. Alors x+z=5 et 2x−z=0. Ainsi x=5/3 et z=10/3."),
    ("Discuter le système "+m(r"x+2y=6,\ 3x+6y=18")+", puis remplacer 18 par 19.","La seconde équation est le triple de la première : x=6−2y, y libre. Pour 19, soustraction de trois fois la première donne 0=1 : aucune solution."),
    ("Tester (1;2) et (3;1) pour les contraintes "+m(r"x,y\geq0,\ 2x+y\leq5,\ x+y>2")+".","(1;2) donne 4≤5 et 3>2 : admissible. (3;1) donne 7>5 : non admissible."),
    ("Sous "+m(r"x,y\geq0,\ 2x+y\leq8,\ x+y\leq5")+", maximiser Z=5x+4y.","Sommets (0;0), (4;0), (3;2), (0;5). Valeurs 0,20,23,20. Maximum 23 au sommet (3;2).")
    ],("Quand un pivot est nul, échanger des lignes si un coefficient non nul existe dessous.",),("Un maximum sur des frontières strictes peut ne pas être atteint : vérifier si le sommet appartient au domaine.",))

add("polynomes","Approfondissement : racines multiples et quotient",
    p("Pour P(x)=(x+2)(x−1)², les racines −2 et 1 ont respectivement multiplicité 1 et 2. Le signe à gauche de −2 est négatif puisque le carré est positif et x+2<0 ; après −2, le signe reste positif sauf aux racines.")+fig(polysign(),"Une racine double annule le produit sans renverser son signe.")+
    p("Exemple de division : P(x)=x³+2x²−x−2 possède la racine 1. Par identification, P=(x−1)(x²+3x+2), donc P=(x−1)(x+1)(x+2). Développer est le contrôle final."),
    [
    ("Factoriser "+m(r"2x^3-3x^2-8x+12")+" sachant que 2 est racine.","Division par x−2 : quotient 2x²+x−6=(2x−3)(x+2). Produit (x−2)(2x−3)(x+2)."),
    ("Résoudre "+m(r"(x+2)^2(x-3)\geq0")+".","Le carré est nul en −2 et positif ailleurs. Solutions {−2} ∪ [3 ; +∞[."),
    ("Factoriser et résoudre "+m(r"x^4-10x^2+9<0")+".","Poser t=x² : (t−1)(t−9)<0. Donc 1<x²<9, soit ]−3;−1[ ∪ ]1;3[."),
    ("Calculer le reste de la division de "+m(r"P(x)=x^3+2x-5")+" par x+1. Est-ce un facteur ?","Reste P(−1)=−1−2−5=−8, non nul. x+1 n’est pas facteur.")
    ],("Noter les multiplicités des racines pour anticiper les changements de signe.",),("Une racine isolée doit être gardée si elle satisfait une inégalité large.",))

add("notion-fonction","Approfondissement : domaine, images et symétries",
    p("Plusieurs conditions peuvent se cumuler. Pour "+m(r"f(x)=\frac{\sqrt{x+2}}{x-1}")+", il faut x+2≥0 et x≠1 : domaine [−2;1[ ∪ ]1;+∞[. Une fonction peut être ni paire ni impaire. Avant de tester f(−x), vérifier que le domaine est symétrique par rapport à 0.")+
    table(["x","−2","−1","0","1","2"],[["f(x)=x²−1",3,0,-1,0,3]])+
    p("La table donne des images particulières et montre deux antécédents de 3, mais ne permet pas d’affirmer qu’il n’y en a pas d’autres sans argument algébrique."),
    [
    ("Donner le domaine de "+m(r"f(x)=\frac{1}{\sqrt{4-x}}")+".","Il faut 4−x>0 puisque la racine est au dénominateur, donc ]−∞;4[."),
    ("Déterminer les antécédents de 5 par "+m(r"f(x)=x^2+1")+".","x²+1=5, donc x²=4 et x=−2 ou x=2."),
    ("Étudier la parité de "+m(r"f(x)=\frac{x}{x^2+1}")+".","Domaine ℝ, f(−x)=−x/(x²+1)=−f(x). Fonction impaire."),
    ("Avec "+m(r"g(x)=x^2+2x")+", donner g(−1) et résoudre g(x)=3.","g(−1)=−1. x²+2x−3=(x+3)(x−1)=0. Antécédents −3 et 1.")
    ],("Pour un domaine contenant plusieurs contraintes, prendre leur intersection.",),("Une racine carrée au dénominateur exige un radicand strictement positif.",))

def discontinuity():
    s=svg_open(360,260,"Discontinuité en 1 : deux limites différentes",fs=13)
    ox,oy,k=140,203,44
    s+=axes(ox,oy,26,330,25,222)
    s+=txt(336,197,"x")+txt(150,28,"y")+txt(131,218,"O",bold=False)
    for x in [-2,-1,1,2,3]:
        s+=txt(ox+k*x,220,str(x),bold=False)
    for y in [1,2,3]:
        s+=txt(ox-10,oy-k*y+5,str(y),anchor="end",bold=False)
    s+=courbe(lambda x:x+1,-1,1,ox,oy,k,k,n=40,col="#315f9b")
    s+=courbe(lambda x:3,1,3.8,ox,oy,k,k,n=40,col="#166450")
    s+=pt(ox+k,oy-2*k,"#315f9b",5)
    s+=f'<circle cx="{ox+k}" cy="{oy-3*k}" r="5" fill="#fff" stroke="#166450" stroke-width="2"/>'
    s+=txt(180,244,"En 1 : f(1) = 2 ; limite à droite = 3.",col="#344563",bold=False)
    return s+"</svg>"

add("limites-continuite","Approfondissement : limites latérales et prolongement",
    p("Continuité en a signifie que la valeur existe et coïncide avec la limite finie des deux côtés (sur le domaine considéré). Même si les limites latérales sont finies, elles doivent être égales.")+
    fig(discontinuity(),"Fonction f(x)=x+1 pour x≤1 et f(x)=3 pour x>1. Pas de limite en 1.")+
    p("Pour "+m(r"\frac{x^2-9}{x-3}")+", on simplifie seulement pour x≠3. La limite vaut 6 ; définir f(3)=6 prolonge la fonction continûment. L’expression originale reste néanmoins non définie en 3."),
    [
    ("Calculer "+m(r"\lim_{x\to-2}\frac{x^2+5x+6}{x+2}")+".","Factoriser (x+2)(x+3), simplifier pour x≠−2. Limite = −2+3=1."),
    ("Calculer "+m(r"\lim_{x\to-\infty}\frac{3x-1}{2x^2+5}")+".","Diviser par x² : numérateur 3/x−1/x²→0, dénominateur 2+5/x²→2. Limite 0."),
    ("Calculer les limites latérales de "+m(r"\frac{-3}{x-4}")+" en 4.","À gauche, x−4→0 négatif : +∞. À droite, x−4→0 positif : −∞."),
    ("Soit f(x)=2x−1 si x<2 et f(x)=ax+1 si x≥2. Quel a rend f continue en 2 ?","Limite à gauche 3. À droite et en 2, 2a+1. Égalité 2a+1=3, donc a=1.")
    ],("Pour une forme 0/0, tenter une factorisation avant de calculer la limite.",),("La limite d’un quotient n’est pas automatiquement le quotient des limites si le dénominateur tend vers zéro.",))

add("derivabilite","Approfondissement : taux de variation et tangence",
    p("Le nombre dérivé en a est la limite, si elle existe, de "+m(r"\frac{f(a+h)-f(a)}{h}")+" quand h→0, h≠0. Pour f(x)=x²−1 et a=2, ce quotient vaut 4+h ; sa limite vaut 4. La tangente en (2;3) est donc y=4(x−2)+3=4x−5.")+
    table(["h","−0,1","−0,01","0,01","0,1"],[["Taux de variation",3.9,3.99,4.01,4.1]])+
    p("La dérivabilité en a implique la continuité en a, mais l’inverse n’est pas garanti. Par exemple, la fonction valeur absolue est continue en 0, où les taux latéraux valent −1 et 1."),
    [
    ("Calculer par la définition f′(2) pour f(x)=3x².","[3(2+h)²−12]/h=12+3h pour h≠0. Limite 12."),
    ("Dériver "+m(r"f(x)=(x^2+1)(x-3)")+".","f′=2x(x−3)+(x²+1)=3x²−6x+1."),
    ("Déterminer la tangente à "+m(r"f(x)=\frac{1}{x}")+" en x=2.","f(2)=1/2, f′(2)=−1/4. Tangente y=−(x−2)/4+1/2=−x/4+1."),
    ("Étudier la dérivabilité de x↦|x| en 0 par taux latéraux.","Pour h<0, |h|/h=−1 ; pour h>0, quotient 1. Limites différentes : non dérivable en 0.")
    ],("Évaluer f(a) et f′(a) séparément avant d'écrire l’équation de tangente.",),("Une tangente horizontale vérifie f′(a)=0 sans garantir un extremum.",))

add("variations-etude-polynomes","Approfondissement : signe de la dérivée et extrema",
    p("Pour f(x)=x³−3x², f′=3x(x−2). Le signe est + sur ]−∞;0[, − sur ]0;2[, + sur ]2;+∞[. Les points critiques donnent f(0)=0 et f(2)=−4. La factorisation f=x²(x−3) donne les intersections avec l’axe des abscisses.")+
    table(["x","−∞","0","2","+∞"],[["f′","+", "0 puis −","0 puis +","+"],["f","−∞ ↗","0 ↘","−4 ↗","+∞"]])+
    p("Une dérivée nulle en un point peut ne pas changer de signe : x³ a une tangente horizontale en 0 et reste croissante. Toujours regarder les signes avant et après le point."),
    [
    ("Étudier variations et zéro de f(x)=x²−6x+9.","f′=2(x−3). Décroissante avant 3, croissante après. Minimum f(3)=0, racine double 3."),
    ("Étudier la dérivée, variations et limites de "+m(r"g(x)=-x^3+3x")+".","g′=3(1−x²), négative hors [−1;1], positive à l’intérieur. Décroît jusqu’à −1 (g=−2), croît jusqu’à 1 (g=2), décroît ensuite. Limites +∞ à gauche, −∞ à droite."),
    ("Sur [0;5], donner maximum et minimum de "+m(r"h(x)=x^2-4x")+".","h′=2x−4 ; décroît puis croît autour de 2. h(0)=0, h(2)=−4, h(5)=5. Minimum −4 ; maximum 5."),
    ("Une exploitation fictive a une recette nette R(x)=−2x²+32x−60, x∈[0;16]. Donner le maximum.","R′=−4x+32 ; positif avant 8, négatif après. R(8)=−128+256−60=68 unités de recette.")
    ],("Pour un extremum absolu sur un segment, comparer les valeurs aux points critiques et aux extrémités.",))

add("fonctions-homographiques","Approfondissement : centre, asymptotes et domaine",
    p("Pour "+m(r"f(x)=\frac{ax+b}{cx+d}")+" avec c≠0, écrire "+m(r"f(x)=\frac ac+\frac{bc-ad}{c(cx+d)}")+". Si ad−bc≠0, les asymptotes sont x=−d/c et y=a/c. Leur intersection est le centre de symétrie du graphe. Le signe de la dérivée est celui de ad−bc sur chaque intervalle du domaine.")+
    p("Exemple : "+m(r"g(x)=\frac{2x+1}{x-3}=2+\frac7{x-3}")+". Les limites latérales en x=3 sont −∞ puis +∞, et les limites en ±∞ valent 2. g′=−7/(x−3)² : g décroît sur chacun des deux intervalles, sans être décroissante sur tout le domaine."),
    [
    ("Décomposer "+m(r"\frac{4x+1}{2x-3}")+" et trouver ses asymptotes.","2+7/(2x−3). Asymptotes x=3/2 et y=2."),
    ("Résoudre "+m(r"\frac{3x+2}{x-1}=5")+".","x≠1 ; 3x+2=5x−5 donc x=7/2, admissible."),
    ("Pour "+m(r"f(x)=\frac{x-4}{x+2}")+", calculer f′ et les limites latérales en −2.","f=1−6/(x+2). f′=6/(x+2)²>0. Limite gauche +∞, limite droite −∞."),
    ("Pour "+m(r"\frac{6x+9}{2x+3}")+", donner le domaine et expliquer l’allure.","Domaine ℝ sauf −3/2. Pour tout x admis, expression =3. Droite horizontale y=3 privée de (−3/2;3), pas d’asymptote verticale.")
    ],("Contrôler la non-annulation du dénominateur avant de résoudre une équation rationnelle.",))

add("carre-racine-fonctions-reciproques","Approfondissement : inverse et résolution contrôlée",
    p("La fonction carré est strictement croissante sur [0;+∞[ et y est inversible, sa fonction réciproque étant la racine carrée. La fonction carré sur ℝ tout entier n’est pas injective, puisque 2 et −2 ont même image.")+
    table(["x",0,1,4,9,16],[["√x",0,1,2,3,4],["(√x)²",0,1,4,9,16]])+
    p("Élever au carré une égalité peut introduire des solutions si les deux membres ne sont pas positifs. Pour √(x+3)=x−1, imposer x≥1. Le carré donne x+3=(x−1)², soit x²−3x−2=0 ; seule la racine (3+√17)/2 satisfait x≥1 et l’équation de départ."),
    [
    ("Simplifier "+m(r"\sqrt{(x-3)^2}")+" pour x∈ℝ.","|x−3| ; vaut 3−x si x≤3 et x−3 si x≥3."),
    ("Résoudre "+m(r"\sqrt{x+5}=x-1")+".","Condition x≥1. Carré : x²−3x−4=0=(x−4)(x+1). Seul x=4 ; √9=3."),
    ("Donner le domaine et les variations de "+m(r"f(x)=\sqrt{9-x}")+".","Domaine ]−∞;9]. 9−x décroît et √ est croissante ; f décroît sur ce domaine."),
    ("Dériver "+m(r"f(x)=\sqrt{2x+1}")+" et calculer f′(4).","Pour x>−1/2, f′(x)=1/√(2x+1). f′(4)=1/3.")
    ],("Avant de prendre les carrés, vérifier que les deux membres sont non négatifs.",))

def seq_svg():
    s=svg_open(360,245,"Suites arithmétique et géométrique : points discrets",fs=13)
    ox,oy,kx,ky=40,200,53,4
    s+=axes(ox,oy,25,330,22,214)+txt(338,196,"n")+txt(52,26,"uₙ")
    for v in [0,10,20,30,40]: 
        y=oy-v*ky
        s+=f'<path d="M40 {y} H318" stroke="#e1e6ef"/>'+txt(31,y+4,str(v),anchor="end",bold=False)
    for n in range(6):
        x=ox+n*kx
        s+=txt(x,218,str(n),bold=False)
        s+=pt(x,oy-(10+3*n)*ky,"#315f9b",4)
        s+=pt(x,oy-(10*1.3**n)*ky,"#a63830",4)
    s+=txt(180,238,"Bleu : 10+3n  ·  Rouge : 10×1,3ⁿ",col="#344563",bold=False)
    return s+"</svg>"

add("suites-arithmetiques-geometriques","Approfondissement : indices, sommes et modèles",
    p("Une suite est définie sur des indices entiers : on représente des points, pas une courbe continue. À partir du même terme initial 10, uₙ=10+3n et vₙ=10×1,3ⁿ coïncident à n=0 et 1 mais divergent ensuite. Le modèle arithmétique ajoute une quantité fixe, le géométrique multiplie par un facteur fixe.")+
    fig(seq_svg(),"Deux suites croissantes de même départ et de premier accroissement identique ; différences ensuite.")+
    table(["n",0,1,2,3],[["uₙ",10,13,16,19],["vₙ",10,13,16.9,21.97]])+
    p("Une somme de uₐ à u_b inclus comporte b−a+1 termes, même lorsque le premier indice n’est pas 0."),
    [
    ("Suite arithmétique u₂=12 et u₆=28. Calculer r, u₀ et u₁₂.","r=(28−12)/4=4 ; u₀=4 ; u₁₂=4+48=52."),
    ("Sommer les termes u₃ à u₈ d’une suite uₙ=2n+1.","u₃=7, u₈=17, 6 termes. Somme 6(7+17)/2=72."),
    ("Suite géométrique v₁=6, raison q=3. Calculer v₅ et v₁+…+v₄.","v₅=6×3⁴=486. Somme 6+18+54+162=240."),
    ("Deux tarifs fictifs démarrent à 1000 F CFA : A augmente de 100 par an, B de 10 %. Comparer après 3 ans.","A=1300 ; B=1000×1,1³=1331 F CFA. B dépasse A de 31 F CFA.")
    ],("Compter les intervalles entre deux indices et les termes d’une somme séparément.",))

add("statistiques-deux-variables","Approfondissement : ajustement de Mayer et prévision",
    p("La méthode de Mayer ordonne les couples selon x et partage le nuage en deux groupes comparables (convention annoncée en cas d’effectif impair). Elle calcule deux points moyens, puis la droite qui les relie si leurs abscisses diffèrent.")+
    table(["x",1,2,3,4,5,6],[["y",3,5,6,9,9,13]])+
    p("G₁(2 ; 14/3) et G₂(5 ; 31/3). Pente (31/3−14/3)/(5−2)=17/9, ordonnée à l’origine 14/3−34/9=8/9. Droite y=(17/9)x+8/9. Pour x=4, estimation 76/9 ≈ 8,44, alors que la mesure vaut 9. L’écart mesuré−ajusté vaut 5/9. Cela montre la différence entre observation et modèle."),
    [
    ("Calculer G pour les couples (2;4), (4;6), (6;13), (8;17).","x̄=(2+4+6+8)/4=5, ȳ=(4+6+13+17)/4=10. G=(5;10)."),
    ("Ajuster par Mayer les couples (1;1), (2;5), (3;7), (4;11).","G₁=(1,5;3), G₂=(3,5;9). a=6/2=3 ; b=3−4,5=−1,5 ; y=3x−1,5."),
    ("Pour y=2x+3, un point observé est (4;10). Calculer la valeur ajustée et l’écart observation−ajustement.","Valeur ajustée 11, écart 10−11=−1."),
    ("Dans un ajustement sur x∈[1;6], calculer la valeur pour x=5 puis x=10 si y=1,2x+2. Identifier interpolation et extrapolation.","y(5)=8 (interpolation), y(10)=14 (extrapolation hors données, moins fiable).")
    ],("Toujours distinguer point observé, point moyen et point estimé.",),("Si les deux points moyens ont la même abscisse, cette construction ne donne pas une droite de la forme y=ax+b.",))

add("denombrement","Approfondissement : ordre, répétition et raisonnement par complément",
    p("Le principe additif vaut pour des cas disjoints. Lorsqu’on compte les codes contenant au moins un symbole donné, il peut être plus simple d’enlever ceux qui n’en contiennent aucun. Pour trois lettres choisies parmi A, B, C, répétitions autorisées, les codes contenant au moins un A sont 3³−2³=19.")+
    table(["Question","Ordre","Répétition","Nombre"],[["Code de 3 lettres sur 4","Oui","Oui",64],["Podium de 3 sur 4","Oui","Non",24],["Groupe de 3 sur 4","Non","Non",4]])+
    p("Les cas exclus doivent correspondre exactement à l’événement contraire. Ici, ne pas avoir de A revient à n’utiliser que B ou C."),
    [
    ("Un mot de passe de 3 lettres parmi A à E, sans répétition, doit commencer par A. Combien ?","Premier choix fixé, deuxième 4 choix, troisième 3 : 12."),
    ("Combien de codes à 4 chiffres contiennent au moins un 0, zéros initiaux autorisés ?","10⁴−9⁴=10 000−6 561=3 439."),
    ("Un groupe de 4 élèves est choisi parmi 10. Deux élèves précis doivent faire partie du groupe. Combien de groupes ?","Les deux restants sont choisis parmi 8 : C₈²=8×7/2=28."),
    ("Développer "+m(r"(2x-1)^4")+" avec la ligne 4 du triangle de Pascal.","16x⁴−32x³+24x²−8x+1.")
    ],("Utiliser le complément quand le contraire est beaucoup plus facile à compter.",),("Le principe additif ne s’applique pas directement à deux cas qui se recouvrent.",))

# Approfondissements contextualisés : modèle de coût, épargne fictive, ajustement.
# Référentiel Première L d’octobre 2006 : analyse I-7 p. 92, II p. 93,
# statistique p. 94. Toutes les valeurs proposées sont fictives.
def moyenne_cout_svg():
    s=svg_open(360,255,"Coût moyen d’un atelier fictif en fonction du nombre de carnets",fs=13)
    ox,oy,kx,ky=47,200,7.2,.09
    s+=txt(180,18,"Coût moyen par carnet (F CFA)")
    for y in [500,1000,1500]:
        Y=oy-y*ky
        s+=f'<path d="M47 {Y} H335" stroke="#dbe4ed"/>'+txt(39,Y+4,str(y),anchor="end",bold=False)
    for x in [10,20,30,40]:
        X=ox+x*kx
        s+=f'<path d="M{X} 30 V200" stroke="#dbe4ed"/>'+txt(X,218,str(x),bold=False)
    s+=axes(ox,oy,35,343,29,203)+txt(43,217,"0",bold=False)
    s+=f'<path d="M47 {oy-500*ky} H335" stroke="#a63830" stroke-width="2" stroke-dasharray="5 4"/>'
    s+=courbe(lambda n:500+6000/n,5,40,ox,oy,kx,ky,n=100,col="#315f9b",w=2.8)
    for n,val in [(10,1100),(20,800),(30,700)]:
        s+=pt(ox+n*kx,oy-val*ky,"#315f9b",4)
    s+=txt(183,141,"y = 500 (asymptote)",col="#a63830",bold=False)
    s+=txt(180,241,"Nombre de carnets (n)",bold=False,col="#344563")
    return s+"</svg>"

def mayer_visuel():
    s=svg_open(360,285,"Nuage de six observations et ajustement par les deux points moyens",fs=13)
    ox,oy,kx,ky=48,221,43,13
    s+=txt(180,18,"Nuage et droite de Mayer")
    for y in [0,3,6,9,12,15]:
        Y=oy-y*ky
        s+=f'<path d="M48 {Y} H330" stroke="#dbe4ed"/>'+txt(40,Y+4,str(y),anchor="end",bold=False)
    for x in range(1,7):
        X=ox+x*kx
        s+=f'<path d="M{X} 26 V221" stroke="#dbe4ed"/>'+txt(X,239,str(x),bold=False)
    s+=axes(ox,oy,40,335,23,225)+txt(341,218,"x")+txt(57,27,"y")
    s+=courbe(lambda x:17*x/9+8/9,1,6.45,ox,oy,kx,ky,n=30,col="#166450",w=2.8)
    for x,y in enumerate([3,5,6,9,9,13],1):
        s+=pt(ox+x*kx,oy-y*ky,"#315f9b",4.8)
    for x,y,name,dy in [(2,14/3,"G₁",24),(5,31/3,"G₂",-12)]:
        X,Y=ox+x*kx,oy-y*ky
        s+=f'<rect x="{X-5:.2f}" y="{Y-5:.2f}" width="10" height="10" fill="#a63830" stroke="white" stroke-width="1"/>'
        s+=txt(X,Y+dy,name,col="#a63830")
    s+=txt(180,259,"● Observations  ■ Points moyens",bold=False,col="#344563")
    s+=txt(180,278,"Vert : droite d’ajustement",bold=False,col="#166450")
    return s+"</svg>"

def epargne_cumulee():
    s=svg_open(360,255,"Comparaison des montants cumulés sur quatre mois",fs=13)
    ox,oy=43,202
    s+=txt(180,18,"Montant cumulé (F CFA)")
    for y in [0,5000,10000,15000]:
        Y=oy-y*.010
        s+=f'<path d="M43 {Y} H340" stroke="#dbe4ed"/>'+txt(39,Y+4,str(y),anchor="end",bold=False)
    for n,a,b in [(1,2000,2000),(2,5000,5000),(3,9000,9500),(4,14000,16250)]:
        X=66+73*(n-1)
        for pos,val,col in [(X,a,"#315f9b"),(X+24,b,"#166450")]:
            h=val*.010
            s+=f'<rect x="{pos}" y="{oy-h:.1f}" width="20" height="{h:.1f}" fill="{col}" rx="2"/>'
        s+=txt(X+22,221,str(n),bold=False)
    s+=txt(180,238,"Bleu : A (+1 000 F) · Vert : B (×1,5)",bold=False,col="#344563")
    s+=txt(180,252,"Mois",bold=False,col="#344563")
    return s+"</svg>"

def dernier_dossier(slug,title,body,question,solution,method):
    c=by_slug[slug]
    assert len(c["exercices"])==9
    c["sections"].append((title,body))
    c["exercices"].append((question,solution))
    c["methode"].append(method)
    c["sous"]=c["sous"].replace("9 exercices corrigés","10 exercices corrigés")

dernier_dossier("fonctions-homographiques","Étudier le coût moyen : interpréter une asymptote",
    p("Un atelier fictif consacre 6 000 F CFA aux frais fixes et 500 F CFA à chaque carnet. Pour n carnets, le coût total vaut 6 000 + 500n. Le coût moyen par carnet, pour n>0, est "+m(r"C(n)=500+\frac{6000}{n}")+". Il diminue lorsque n augmente : sa dérivée vaut −6 000/n².")+
    table(["Nombre de carnets","10","20","30"],[["Coût moyen (F CFA)","1 100","800","700"]])+
    fig(moyenne_cout_svg(),"La courbe est une représentation continue du modèle ; seuls les nombres entiers positifs correspondent aux carnets réellement produits.")+
    p("<strong>Interprétation :</strong> le coût moyen se rapproche de 500 F CFA lorsque n devient grand, mais il lui reste supérieur. Une asymptote n’est pas nécessairement une valeur atteinte."),
    "Dossier fictif : une coopérative prépare n livrets, avec 4 800 F CFA de frais fixes et 400 F CFA de frais variables par livret. 1) Écrire le coût moyen A(n). 2) Étudier ses variations pour n>0. 3) Calculer A(12) et A(24). 4) À partir de combien de livrets le coût moyen est-il au plus égal à 600 F CFA ? 5) Interpréter la limite quand n tend vers +∞.",
    p("1) "+m(r"A(n)=\frac{4800+400n}{n}=400+\frac{4800}{n}")+", n>0.")+
    p("2) "+m(r"A'(n)=-\frac{4800}{n^2}<0")+". Le coût moyen est strictement décroissant.")+
    p("3) A(12)=400+400=800 F CFA ; A(24)=400+200=600 F CFA.")+
    p("4) "+m(r"400+\frac{4800}{n}\le 600")+" équivaut, pour n>0, à 4 800 ≤ 200n, donc n≥24. Le premier entier admissible est 24.")+
    p("5) La limite est 400 F CFA. Les frais fixes se répartissent sur un nombre croissant de livrets ; le coût variable par unité demeure. La droite y=400 est asymptote horizontale, sans être rencontrée pour n>0."),
    "Distinguer coût total et coût moyen ; préciser le domaine mathématique et les valeurs entières admissibles du contexte.")

dernier_dossier("suites-arithmetiques-geometriques","Versements successifs et total cumulé",
    p("Des élèves comparent deux plans fictifs de mise de côté pour un projet collectif, sans intérêt ni frais. Au premier mois, les deux versements valent 2 000 F CFA. Le plan A augmente chaque versement de 1 000 F CFA ; le plan B augmente chaque versement de 50 %. Attention : le <strong>montant du mois</strong> est un terme de la suite, tandis que le <strong>montant cumulé</strong> est une somme de termes.")+
    table(["Mois","1","2","3","4"],[["A : versement","2 000","3 000","4 000","5 000"],["B : versement","2 000","3 000","4 500","6 750"],["A : total","2 000","5 000","9 000","14 000"],["B : total","2 000","5 000","9 500","16 250"]])+
    fig(epargne_cumulee(),"Montants cumulés calculés à partir des versements, en francs CFA. Le plan B demande des versements plus importants, ce qui explique le total supérieur.")+
    p("Pour quatre mois, la différence des totaux vaut 16 250−14 000 = 2 250 F CFA. Il ne faut pas confondre une comparaison des sommes avec une comparaison des seuls derniers versements."),
    "Dossier fictif : un club prévoit six versements mensuels. Le premier vaut 3 000 F CFA. Le plan A augmente chaque versement de 600 F CFA, le plan B augmente chaque versement de 20 %. 1) Écrire aₙ et bₙ (n≥1). 2) Calculer le troisième versement des deux plans. 3) Calculer les sommes des trois premiers versements. 4) Déterminer le total du plan A après six mois et expliquer comment calculer celui du plan B.",
    p("1) "+m(r"a_n=3000+600(n-1)")+ " et "+m(r"b_n=3000\times 1{,}2^{n-1}")+". Les raisons sont 600 F CFA et 1,2.")+
    p("2) a₃=4 200 F CFA ; b₃=3 000×1,44=4 320 F CFA.")+
    p("3) A : 3 000+3 600+4 200=10 800 F CFA. B : 3 000+3 600+4 320=10 920 F CFA. Le second total dépasse le premier de 120 F CFA.")+
    p("4) a₆=6 000 F CFA. Somme arithmétique : 6(3 000+6 000)/2=27 000 F CFA. Pour B, la formule géométrique donne "+m(r"S_6=3000\frac{1{,}2^6-1}{1{,}2-1}")+" = 29 789,76 F CFA dans ce modèle théorique (arrondi final à 29 790 F CFA si l’on compte en francs entiers)."),
    "Repérer l’indice de départ, compter les mois inclus et arrondir seulement à la fin d’un calcul théorique.")

dernier_dossier("statistiques-deux-variables","Lire visuellement un ajustement : points, droite et écart",
    p("Le nuage montre les six couples de l’exemple de Mayer précédent. Les points moyens sont marqués en rouge et reliés par la droite verte. Les points bleus représentent des mesures ; ils ne sont pas obligés de se trouver sur la droite.")+
    fig(mayer_visuel(),"Deux points moyens G₁ et G₂ déterminent la droite. L’écart vertical d’une observation à la droite compare une mesure à la valeur ajustée.")+
    p("<strong>Vérification :</strong> pour x=4, la mesure vaut 9 et le modèle vaut 76/9, soit environ 8,44. Le point est donc au-dessus de la droite. Une droite tracée à main levée peut être utile pour se faire une idée ; la méthode de Mayer suit un calcul reproductible."),
    "Dossier fictif : les durées hebdomadaires de lecture x (en heures) et nombres de pages lues lors de cette activité y sont (1;8), (2;10), (3;12), (4;10), (5;16), (6;19). 1) Reporter les couples dans un repère. 2) Calculer les points moyens des deux groupes de trois. 3) Établir la droite de Mayer. 4) Estimer y pour x=6 et calculer l’écart observation−estimation. 5) Pourquoi une prévision à x=12 serait-elle moins fiable ?",
    p("1) Sur l’axe horizontal, reporter les heures de 1 à 6 ; sur l’axe vertical, les pages. Placer les six couples : il ne faut pas les relier comme une ligne continue.")+
    p("2) G₁(2;10) et G₂(5;15), car (8+10+12)/3=10 et (10+16+19)/3=15.")+
    p("3) La pente vaut (15−10)/(5−2)=5/3. L’ordonnée à l’origine vaut 10−(5/3)×2=20/3, donc "+m(r"y=\frac53x+\frac{20}3")+".")+
    p("4) Pour x=6, l’estimation vaut 50/3≈16,67 pages. La mesure est 19 ; l’écart vaut 19−50/3=7/3≈2,33 pages. La valeur estimée n’est pas une observation réelle.")+
    p("5) x=12 est en dehors de l’intervalle [1;6] : c’est une extrapolation. Il n’est pas justifié de supposer que la même tendance reste valable aussi loin des données."),
    "Dans un graphique statistique, indiquer les unités, distinguer mesures et ajustement, et expliciter les limites d’une estimation.")
