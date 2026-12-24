# -*- coding: utf-8 -*-
"""Fiches originales de Première L (Sénégal), communes aux séries L1/L2.

Référentiel : programmes de mathématiques du second cycle, octobre 2006,
classe de Première L, pages imprimées 88–94 (3 h par semaine).
La répartition en 11 fiches est pédagogique, pas une numérotation officielle.
"""
from .modele import hl, dt, fig, svg_open, txt, pt, axes, courbe

SRC = ('Support pédagogique original, non officiel, fondé sur le programme sénégalais '
       'de mathématiques des séries L, octobre 2006, chapitre Première L. '
       'Référence institutionnelle : <a href="https://www.apams.gouv.sn/node/91">APAMS</a> ; '
       '<a href="https://fr.scribd.com/document/919006876/Math-Series-l">copie web consultée du référentiel</a>. '
       'Le programme commun ne distingue pas L1 de L2. Fiches à faire relire par un professeur.')

def p(s):
    return '<p>' + s + '</p>'

def m(s):
    return r'\(' + s.replace('<','&lt;').replace('>','&gt;') + r'\)'

def table(headers, rows, caption=''):
    h = '<div class="tbl"><table>'
    if caption:
        h += '<caption>' + caption + '</caption>'
    h += '<thead><tr>' + ''.join('<th scope="col">'+a+'</th>' for a in headers) + '</tr></thead><tbody>'
    for row in rows:
        h += '<tr>' + ''.join('<td>'+str(a)+'</td>' for a in row) + '</tr>'
    return h + '</tbody></table></div>'

def mk(num, slug, titre, ico, color, retenir, formules, vocab, sections, exemples, methode, pieges, exercices, ref):
    c1,c2=color
    exercices=[(e[3:-4] if e.startswith('<p>') and e.endswith('</p>') and e.count('<p>')==1 else e, a) for e,a in exercices]
    return dict(slug=slug, titre=titre, ico=ico, c1=c1,c2=c2,niveau='Première L',
                sous=f'Fiche leçon · Première L1 et L2 · Mathématiques · Chapitre {num}',
                source=SRC+' Repère : '+ref+'.', retenir=retenir, formules=formules,
                vocab=vocab, sections=sections, exemples=exemples, methode=methode,
                pieges=pieges, exercices=exercices, exo_anchor=True)

BLUE=('#1b5b88','#65a5d6')
GREEN=('#166450','#63b69d')
PURPLE=('#614486','#b8a2dc')
AMBER=('#8a520f','#e9b367')
RED=('#a63830','#e88972')

def graph(title, label, xmax, ymin, ymax, kx, ky, x0, y0, x_ticks, y_ticks, plots, extras=''):
    """Axes et courbes originales; courbes limitées à l'intervalle de tracé."""
    s=svg_open(360,300,label,fs=15)
    s+=txt(180,22,title)
    for x in x_ticks:
        if x==0: continue
        px=x0+x*kx
        s+=f'<line x1="{px:.1f}" y1="34" x2="{px:.1f}" y2="264" stroke="#e1e6ef" stroke-width="1"/>'
        if 21<=px<=339:s+=txt(px,y0+17,str(x).replace('-', '−'),col="#526176",bold=False)
    for y in y_ticks:
        if y==0: continue
        py=y0-y*ky
        s+=f'<line x1="25" y1="{py:.1f}" x2="337" y2="{py:.1f}" stroke="#e1e6ef" stroke-width="1"/>'
        if 38<=py<=258:s+=txt(x0-8,py+5,str(y).replace('-', '−'),col="#526176",anchor="end",bold=False)
    s+=axes(x0,y0,25,337,34,264)
    s+=txt(344,y0-7,'x',col="#344563") + txt(x0+8,43,'y',col="#344563")
    s+=txt(x0-4,y0+16,'O',col="#344563",anchor="end",bold=False)
    s+='<defs><clipPath id="plotclip"><rect x="25" y="34" width="312" height="230"/></clipPath></defs><g clip-path="url(#plotclip)">'
    for f,a,b,col in plots:
        s+=courbe(f,a,b,x0,y0,kx,ky,n=140,col=col,w=2.8)
    s+='</g>'+extras
    return s+'</svg>'

def opt_svg():
    s=svg_open(360,310,'Domaine des contraintes et sommets du problème d’optimisation',fs=14)
    x0,y0,k=45,238,32
    s+=txt(180,20,'Domaine réalisable')
    for n in range(1,9):
        x=x0+n*k
        s+=f'<line x1="{x}" y1="41" x2="{x}" y2="{y0}" stroke="#e5e9f1"/>'
        s+=txt(x,y0+16,str(n),col="#536074",bold=False)
    for n in range(1,7):
        y=y0-n*k
        s+=f'<line x1="{x0}" y1="{y}" x2="320" y2="{y}" stroke="#e5e9f1"/>'
        s+=txt(x0-8,y+5,str(n),col="#536074",anchor="end",bold=False)
    s+=f'<polygon points="{x0},{y0} {x0+6*k},{y0} {x0+4*k},{y0-2*k} {x0},{y0-4*k}" fill="#b9e8d2" stroke="#176c58" stroke-width="2"/>'
    s+=f'<line x1="{x0}" y1="{y0-6*k}" x2="{x0+6*k}" y2="{y0}" stroke="#315f9b" stroke-width="2.5"/><line x1="{x0}" y1="{y0-4*k}" x2="{x0+8*k}" y2="{y0}" stroke="#a63830" stroke-width="2.5"/>'
    s+=axes(x0,y0,30,325,39,255)
    s+=txt(331,y0-6,'x',col="#344563")+txt(x0+9,43,'y',col="#344563")+txt(x0-6,y0+15,'0',col="#344563",anchor="end",bold=False)
    for x,y,lab,ox,oy in [(0,0,'O',-3,-8),(6,0,'B',1,-10),(4,2,'C',7,-11),(0,4,'D',15,-8)]:
        s+=pt(x0+x*k,y0-y*k,"#176c58",4)+txt(x0+x*k+ox,y0-y*k+oy,lab,col="#145846")
    s+=txt(180,279,'Bleu : x + y = 6',col="#315f9b",bold=False)
    s+=txt(180,297,'Rouge : x + 2y = 8',col="#a63830",bold=False)
    return s+'</svg>'

C1=mk(1,'systemes-equations-inequations','Systèmes d’équations, inéquations et optimisation','🧮',BLUE,
    retenir=[
        'Une solution vérifie simultanément toutes les équations ou inéquations.',
        'Le pivot de Gauss transforme un système linéaire en système échelonné équivalent ; on remonte ensuite les équations.',
        'Une inéquation affine à deux inconnues correspond à un demi-plan. Son intersection avec les autres contraintes forme le domaine réalisable.',
        'Dans un problème d’optimisation linéaire sur un polygone fermé et borné, au moins un sommet réalise le maximum (ou le minimum).',
    ],
    formules=[
        [dt('Élimination'), 'Multiplier une ligne par un nombre non nul ou ajouter à une ligne un multiple d’une autre.'],
        [dt('Frontière'),m(r'ax+by=c')],
        [dt('Objectif linéaire'),m(r'Z=ax+by')+' ; évaluer aux sommets du domaine réalisable.'],
    ],
    vocab=['<b>Pivot</b> : coefficient non nul choisi pour éliminer une inconnue.','<b>Contrainte</b> : condition imposée aux variables.','<b>Domaine réalisable</b> : ensemble des solutions communes.'],
    sections=[
        ('Résoudre un système de trois ou quatre inconnues',p('Choisir un pivot non nul. Éliminer la première inconnue dans les autres lignes ; répéter avec les inconnues restantes. Si une ligne devient 0 = c avec c non nul, il n’y a pas de solution. Une ligne 0 = 0 est redondante : vérifier les variables libres.')),
        ('Tracer les contraintes',p('Remplacer chaque inégalité par une égalité pour tracer sa droite frontière. Tester un point hors de la droite (souvent l’origine). Garder le demi-plan correct ; la frontière n’appartient à la solution que si l’inégalité est large.')),
        ('Optimiser sur une région fermée',p('Écrire les contraintes et la fonction objectif, repérer les sommets du polygone réalisable, calculer la valeur de l’objectif en chacun. Si les variables doivent être entières, ce critère continu ne suffit pas toujours : vérifier les points entiers admissibles.')),
    ],
    exemples=[
        ('Exemple 1 · Pivot de Gauss',p(m(r'x+y+z=6,\quad 2x-y+z=3,\quad x+2y-z=2'))+p('Soustraire la première équation de la troisième, et deux fois la première de la deuxième : '+m(r'y-2z=-4,\quad -3y-z=-9')+'. On trouve '+m(r'z=3,\ y=2,\ x=1')+'. Vérifier dans les trois équations.')),
        ('Exemple 2 · Production sous contraintes',p('Dans un modèle fictif, '+m(r'x,y\geq0,\quad x+y\leq6,\quad x+2y\leq8')+'. Le bénéfice est '+m(r'Z=3x+5y')+' en unités monétaires. Les sommets sont O(0 ; 0), B(6 ; 0), C(4 ; 2), D(0 ; 4).')+fig(opt_svg(),'Le domaine réalisable est la zone verte, frontières incluses.')+table(['Sommet','Z'],[['O','0'],['B','18'],['C','22'],['D','20']])+p('Le maximum est 22 pour x = 4 et y = 2.')),
    ],
    methode=['Écrire les conditions du problème sans omettre la non-négativité.','Au pivot, noter les opérations de ligne et remonter.','En optimisation, dresser le tableau des sommets et interpréter la réponse.'],
    pieges=['Changer une inégalité sans inverser son sens lors d’une multiplication par un nombre négatif.','Oublier les frontières strictes ou les contraintes de positivité.'],
    exercices=[
        (p(m(r'x+y=9,\quad x-y=3')+' : résoudre.'),p('Addition : 2x = 12, d’où x = 6 et y = 3.')),
        (p(m(r'x+y+z=9,\quad x-y+z=3,\quad x+y-z=1')+' : résoudre par élimination.'),p('Première moins deuxième : 2y = 6, donc y = 3. Première moins troisième : 2z = 8, donc z = 4. Il reste x = 2.')),
        (p(m(r'x+y+z+t=10,\quad y+z+t=9,\quad z+t=7,\quad t=4')+' : résoudre.'),p('Remontée : t = 4, z = 3, y = 2, x = 1.')),
        (p('Tracer '+m(r'x\geq0,\ y\geq0,\ x+y\leq5')+' et donner les sommets.'),p('Intersection des demi-plans : triangle fermé de sommets (0 ; 0), (5 ; 0), (0 ; 5).')),
        (p('Maximiser '+m(r'Z=4x+3y')+' sous '+m(r'x,y\geq0,\ x+y\leq5,\ x\leq3')+'.'),p('Sommets (0 ; 0), (3 ; 0), (3 ; 2), (0 ; 5). Valeurs 0, 12, 18, 15. Maximum 18 atteint en (3 ; 2).')),
    ],ref='p. 89, algèbre I')

C2=mk(2,'polynomes','Polynômes et signe','📐',GREEN,
    retenir=['Un polynôme est une somme finie de puissances de x à coefficients réels.','Le degré est le plus grand exposant de coefficient non nul ; on travaille ici jusqu’au degré 4.','Si P(a) = 0, P(x) est divisible par (x − a). La division euclidienne ou l’identification des coefficients donnent le quotient.','Le signe d’un produit se déduit des signes de ses facteurs. Une racine de multiplicité paire ne fait pas changer le signe.'],
    formules=[
        [dt('Trinôme'),m(r'P(x)=ax^2+bx+c,\quad a\neq0')],
        [dt('Discriminant'),m(r'\Delta=b^2-4ac')],
        [dt('Racines si Δ > 0'),m(r'x_{1,2}=\frac{-b\mp\sqrt{\Delta}}{2a}')],
        [dt('Division'),m(r'P(x)=(x-r)Q(x)+P(r)')],
    ],
    vocab=['<b>Racine</b> : réel qui annule le polynôme.','<b>Factoriser</b> : écrire un produit de facteurs.','<b>Coefficient dominant</b> : coefficient du terme de plus haut degré.'],
    sections=[
        ('Racines et factorisation',p('Pour un trinôme, si Δ est positif, deux racines distinctes ; si Δ = 0, une racine double ; si Δ est négatif, aucune racine réelle. Factoriser si possible. Pour un degré supérieur, tester des racines simples sur des exemples donnés (par exemple 0, 1, −1), puis diviser.')),
        ('Identification ou division euclidienne',p('Si l’on sait que (x − r) est un facteur, écrire '+m(r'P(x)=(x-r)(ax^{n-1}+\cdots+b)')+' puis développer et comparer les coefficients. Cela permet de factoriser entièrement les exemples simples.')),
        ('Tableau de signes et inéquations',p('Placer toutes les racines classées. Un facteur x − a est négatif avant a, nul en a, positif après a. Pour une inégalité large, garder les points où le produit est nul.')),
    ],
    exemples=[
        ('Exemple 1 · Trinôme',p(m(r'P(x)=2x^2-5x+2')+'. Δ = 25 − 16 = 9 ; racines 1/2 et 2. Ainsi '+m(r'P(x)=2(x-\frac12)(x-2)')+'. Signe positif avant 1/2 et après 2 ; négatif entre les deux.')),
        ('Exemple 2 · Polynôme de degré 3',p(m(r'P(x)=x^3-2x^2-5x+6')+'. P(1) = 0. Division par x − 1 : quotient '+m(r'x^2-x-6=(x+2)(x-3)')+'. Donc '+m(r'P(x)=(x-1)(x+2)(x-3)')+'.')+table(['x','avant −2','−2','entre −2 et 1','1','entre 1 et 3','3','après 3'],[['P(x)','−','0','+','0','−','0','+']],'Signe du produit')+p('Ainsi P(x) est positif ou nul pour '+m(r'x\in[-2,1]\cup[3,+\infty[')+'.')),
    ],
    methode=['Ordonner et réduire P(x).','Déterminer les racines, puis factoriser et vérifier par développement.','Étudier les signes des facteurs sans inverser les intervalles.'],
    pieges=['Diviser par x − r sans vérifier le reste.','Changer de signe à une racine double.','Confondre degré 4 et nombre de racines réelles.'],
    exercices=[
        (p(m(r'P(x)=3x^4-x^2+2')+' : donner son degré et P(−1).'),p('Degré 4 ; P(−1) = 3 − 1 + 2 = 4.')),
        (p('Factoriser '+m(r'x^2-7x+12')+'.'),p('Δ = 49 − 48 = 1. Racines 3 et 4 ; produit (x − 3)(x − 4).')),
        (p('Diviser '+m(r'x^3+2x^2-x-2')+' par x + 2.'),p('Le quotient est '+m(r'x^2-1')+', le reste est nul ; factorisation '+m(r'(x+2)(x-1)(x+1)')+'.')),
        (p('Résoudre '+m(r'(x-2)^2(x+1)<0')+'.'),p('Le carré est strictement positif sauf en 2 et x + 1 est négatif sur '+m(r']-\infty,-1[')+'. Les solutions sont exactement cet intervalle.')),
        (p('Résoudre '+m(r'x^4-5x^2+4\leq0')+'.'),p('Poser t = x². Le polynôme en t est (t − 1)(t − 4). Il faut '+m(r'1\leq x^2\leq4')+', soit '+m(r'x\in[-2,-1]\cup[1,2]')+'.')),
    ],ref='p. 89, algèbre II')

C3=mk(3,'notion-fonction','Notion de fonction numérique','📈',PURPLE,
    retenir=['Une fonction associe à chaque nombre de son domaine un seul nombre appelé image.','Résoudre f(x) = y revient à chercher les antécédents de y. Un nombre peut n’en avoir aucun ou en avoir plusieurs.','Le domaine exclut les valeurs qui rendent une expression impossible : dénominateur nul, racine d’un nombre négatif.','Pour étudier la parité, vérifier d’abord que x et −x appartiennent au domaine simultanément.'],
    formules=[
        [dt('Image'),m(r'x\longmapsto f(x)')],
        [dt('Fonction paire'),m(r'f(-x)=f(x)')],
        [dt('Fonction impaire'),m(r'f(-x)=-f(x)')],
        [dt('Domaine'),m(r'D_f=\{x\in\mathbb R: f(x)\text{ existe}\}')],
    ],
    vocab=['<b>Domaine</b> : valeurs de départ autorisées.','<b>Image</b> : résultat f(x).','<b>Antécédent</b> : nombre de départ qui donne une image fixée.'],
    sections=[
        ('Lire et construire une courbe',p('Un point de coordonnées (a ; b) appartient à la courbe exactement lorsque b = f(a). On peut lire une image sur la verticale passant par a, puis lire son ordonnée. Les intersections avec une horizontale donnent des antécédents.')),
        ('Déterminer le domaine',p('Les fonctions polynômes sont définies pour tout réel. Une fraction nécessite un dénominateur non nul. Une racine carrée nécessite un radicande positif ou nul. Combiner les conditions lorsqu’il y en a plusieurs.')),
        ('Parité et symétrie',p('La courbe d’une fonction paire est symétrique par rapport à l’axe des ordonnées. Celle d’une fonction impaire est symétrique par rapport à l’origine du repère. Si aucun test ne fonctionne, la fonction peut être ni paire ni impaire.')),
    ],
    exemples=[
        ('Exemple 1 · Lire la fonction carré',p('Pour f(x) = x², f(−2) = 4 : les deux antécédents de 4 sont −2 et 2. La fonction est paire, car le carré de −x est celui de x.')+fig(graph('Fonction carré','Parabole y = x², symétrique par rapport à l’axe des ordonnées',3,-1,6,46,34,180,236,[-3,-2,-1,1,2,3],[1,2,3,4,5],[(lambda x:x*x,-2.5,2.5,'#166450')],pt(88,100,'#a63830',4)+pt(272,100,'#a63830',4)+txt(180,86,'f(−2) = f(2) = 4',col='#a63830',bold=False)),'Deux antécédents pour une même image positive.')),
        ('Exemple 2 · Ensemble de définition',p(m(r'g(x)=\frac{\sqrt{x+2}}{x-1}')+'. On impose '+m(r'x+2\geq0')+' et '+m(r'x\neq1')+'. Donc '+m(r'D_g=[-2,1[\cup]1,+\infty[')+'.')),
    ],
    methode=['Étudier le domaine avant tout calcul.','Calculer l’image en remplaçant x par sa valeur.','Chercher des antécédents en résolvant une équation.','Tester la symétrie du domaine puis les égalités de parité.'],
    pieges=['Croire que chaque image a un seul antécédent.','Tester f(−x) sans vérifier le domaine.','Exclure par erreur zéro sous une racine carrée.'],
    exercices=[
        (p('Pour '+m(r'f(x)=2x-5')+', calculer f(3) et l’antécédent de 7.'),p('f(3) = 1. Résoudre 2x − 5 = 7 donne x = 6.')),
        (p('Déterminer le domaine de '+m(r'g(x)=\frac{3}{x^2-9}')+'.'),p('Le dénominateur s’annule en −3 et 3 ; tous les autres réels sont admis.')),
        (p('Déterminer le domaine de '+m(r'h(x)=\sqrt{5-2x}')+'.'),p('5 − 2x est positif ou nul si '+m(r'x\leq\frac52')+'. Domaine '+m(r']-\infty,\frac52]')+'.')),
        (p('Étudier la parité de '+m(r'f(x)=x^3-4x')+'.'),p('Domaine ℝ, et '+m(r'f(-x)=-x^3+4x=-f(x)')+'. La fonction est impaire.')),
        (p('Combien d’antécédents de 9, de 0 et de −4 la fonction x ↦ x² admet-elle ?'),p('Pour 9 : deux, −3 et 3. Pour 0 : un, 0. Pour −4 : aucun réel.')),
    ],ref='p. 89, analyse I-1')

C4=mk(4,'limites-continuite','Limites et continuité','∞',RED,
    retenir=['Une limite décrit la valeur approchée par f(x) quand x s’approche d’un nombre ou s’éloigne vers l’infini.','Une limite en un point peut exister même si la fonction n’est pas définie en ce point.','Pour une fonction définie autour de a, la continuité en a signifie que la limite est finie et égale à f(a).','Les polynômes sont continus sur ℝ ; les quotients de polynômes le sont là où leur dénominateur ne s’annule pas.'],
    formules=[
        [dt('Somme (limites finies)'),m(r'\lim(f+g)=\lim f+\lim g')],
        [dt('Quotient (lim g non nulle)'),m(r'\lim(f/g)=(\lim f)/(\lim g)')],
        [dt('Continuité en a'),m(r'\lim_{x\to a} f(x)=f(a)')],
        [dt('Limites unilatérales'),m(r'\lim_{x\to a^-}f(x),\quad\lim_{x\to a^+}f(x)')],
    ],
    vocab=['<b>Limite finie</b> : valeur réelle approchée.','<b>Forme indéterminée</b> : forme dont les limites séparées ne permettent pas de conclure.','<b>Continuité</b> : comportement sans rupture locale.'],
    sections=[
        ('Lire des limites',p('Sur un graphique, distinguer la valeur en a et ce qui se passe quand x se rapproche de a à gauche ou à droite. Les deux limites doivent coïncider pour obtenir une limite bilatérale.')),
        ('Calculs simples',p('Pour un polynôme, remplacer x par a lorsqu’on calcule en un point fini. Pour une fraction avec dénominateur non nul, faire de même. Si l’on obtient 0/0, chercher une factorisation ou une simplification valable dans un voisinage du point.')),
        ('Limites à l’infini',p('Pour un quotient de polynômes, diviser numérateur et dénominateur par la plus grande puissance du dénominateur. Examiner ensuite les termes qui tendent vers zéro. Si les degrés sont différents, tenir compte des signes et du sens de l’infini.')),
        ('Continuité et prolongement',p('Pour prolonger une fonction en un point où elle n’est pas définie mais admet une limite finie, on lui attribue la valeur de cette limite. La nouvelle fonction devient continue en ce point.')),
    ],
    exemples=[
        ('Exemple 1 · Lever une indétermination',p(m(r'f(x)=\frac{x^2-9}{x-3}')+'. Pour x différent de 3, '+m(r'f(x)=\frac{(x-3)(x+3)}{x-3}=x+3')+'. Donc la limite en 3 vaut 6. Définir f(3)=6 donnerait un prolongement continu.')),
        ('Exemple 2 · À l’infini',p(m(r'\frac{2x^2-1}{x^2+x}=\frac{2-1/x^2}{1+1/x}')+'. Quand x tend vers +∞ ou −∞, 1/x et 1/x² tendent vers 0, donc la limite est 2.')),
        ('Exemple 3 · Limites différentes',p('Soit f(x)=1/(x−2). À gauche de 2 le dénominateur est négatif et tend vers zéro ; à droite il est positif. Ainsi '+m(r'\lim_{x\to2^-}f(x)=-\infty')+' et '+m(r'\lim_{x\to2^+}f(x)=+\infty')+'.')),
    ],
    methode=['Identifier le point ou l’infini étudié et les valeurs permises du domaine.','Essayer un calcul direct ; factoriser si nécessaire.','Pour une limite à gauche/droite, étudier le signe avant de conclure.','Pour la continuité, comparer valeur et limite.'],
    pieges=['Écrire 0/0 = 0 ou 1.','Dire qu’une fonction est continue en un point où elle n’est pas définie.','Traiter +∞ et −∞ comme des nombres réels.'],
    exercices=[
        (p('Calculer '+m(r'\lim_{x\to2}(3x^2-x+1)')+'.'),p('Polynôme continu ; substitution : 12 − 2 + 1 = 11.')),
        (p('Calculer '+m(r'\lim_{x\to4}\frac{x^2-16}{x-4}')+'.'),p('Pour x différent de 4, simplification : x + 4. La limite vaut 8.')),
        (p('Calculer '+m(r'\lim_{x\to+\infty}\frac{5x^2+2x}{2x^2-1}')+'.'),p('Diviser par x² : numérateur → 5 ; dénominateur → 2 ; limite 5/2.')),
        (p('Calculer les limites à gauche et à droite de −1 de '+m(r'\frac{2}{x+1}')+'.'),p('Le numérateur est positif. Le dénominateur tend vers 0 négatif à gauche et positif à droite ; limites −∞ et +∞ respectivement.')),
        (p('On pose '+m(r'f(x)=x+1')+' pour x différent de 2, et f(2)=7. Est-elle continue en 2 ? Quelle valeur donner à f(2) ?'),p('La limite en 2 vaut 3 tandis que f(2)=7 : elle n’est pas continue. Fixer f(2)=3 la rend continue.')),
    ],ref='p. 90, analyse I-2')

def tangente_svg():
    x0,y0,kx,ky=160,174,42,30
    f=lambda x:x*x-3*x
    tangent=lambda x:x-4
    extras=pt(x0+2*kx,y0+2*ky,'#a63830',4)+'<line x1="244" y1="234" x2="255" y2="245" stroke="#a63830" stroke-width="1.2"/>'+txt(260,256,'A(2 ; −2)',col='#a63830',anchor='start',bold=False)
    extras+=txt(180,282,'Vert : y = x² − 3x',col='#166450',bold=False)+txt(180,297,'Rouge : tangente y = x − 4',col='#a63830',bold=False)
    return graph('Courbe et tangente','Courbe du trinôme et sa tangente en A',4,-4,4,kx,ky,x0,y0,[-3,-2,-1,1,2,3,4],[-2,-1,1,2,3],[(f,-2.8,4.2,'#166450'),(tangent,-2.8,4.2,'#a63830')],extras)

C5=mk(5,'derivabilite','Dérivabilité, nombre dérivé et tangente','📉',AMBER,
    retenir=['Le taux d’accroissement entre a et a+h compare les variations de f et de x.','Si ce taux a une limite réelle quand h tend vers 0, cette limite est le nombre dérivé f′(a).','Le nombre dérivé donne la pente de la tangente en a. La fonction dérivée associe à chaque x dérivable le nombre f′(x).','Les règles de dérivation usuelles permettent de calculer rapidement des dérivées ; leurs démonstrations ne sont pas exigées ici.'],
    formules=[
        [dt('Nombre dérivé'),m(r"f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h")],
        [dt('Tangente'),m(r"y=f'(a)(x-a)+f(a)")],
        [dt('Constante / affine'),m(r"(k)'=0,\quad (ax+b)'=a")],
        [dt('Puissance'),m(r"(x^n)'=nx^{n-1},\quad n\in\mathbb N^*")],
        [dt('Inverse / racine'),m(r"(1/x)'=-1/x^2")+' pour x non nul ; '+m(r"(\sqrt{x})'=\frac{1}{2\sqrt{x}}")+' pour x strictement positif.'],
        [dt('Opérations'),m(r"(u+v)'=u'+v'")+' ; '+m(r"(uv)'=u'v+uv'")+' ; '+m(r"(u/v)'=\frac{u'v-uv'}{v^2}")+' si v est non nul.'],
    ],
    vocab=['<b>Sécante</b> : droite passant par deux points de la courbe.','<b>Tangente</b> : droite locale dont la pente est le nombre dérivé.','<b>Nombre dérivé</b> : valeur f′(a) en un point.'],
    sections=[
        ('Du taux d’accroissement à la tangente',p('Pour h non nul, on forme le quotient des différences. La limite quand h devient très petit donne la pente de la tangente. La dérivée peut ne pas exister en un point (angle, pente non finie).')),
        ('Calculer une dérivée',p('Dériver terme à terme pour les polynômes, employer les règles du produit ou du quotient lorsque nécessaire. Écrire la dérivée uniquement sur les intervalles où elle existe.')),
        ('Trouver l’équation d’une tangente',p('Calculer f(a) et f′(a). Dans y = mx + b, la pente est m = f′(a) et le point (a ; f(a)) appartient à la droite. La forme point-pente évite de calculer séparément l’ordonnée à l’origine.')),
    ],
    exemples=[
        ('Exemple 1 · À partir de la définition',p('Pour f(x)=x² et a=3, le taux vaut '+m(r'\frac{(3+h)^2-9}{h}=\frac{6h+h^2}h=6+h')+'. La limite vaut 6, donc f′(3)=6.')),
        ('Exemple 2 · Tangente à un trinôme',p('Soit '+m(r'f(x)=x^2-3x')+'. On obtient f′(x)=2x−3, f(2)=−2 et f′(2)=1. La tangente en 2 a pour équation '+m(r'y=(x-2)-2=x-4')+'.')+fig(tangente_svg(),'La courbe et la tangente se touchent au point A(2 ; −2) et ont la même pente en ce point.')),
        ('Exemple 3 · Quotient',p('Pour '+m(r'g(x)=\frac{x+1}{x-2}')+' sur son domaine, '+m(r"g'(x)=\frac{(x-2)-(x+1)}{(x-2)^2}=-\frac3{(x-2)^2}")+'.')),
    ],
    methode=['Repérer la forme de la fonction et son domaine.','Appliquer la règle adaptée, vérifier les signes.','Pour une tangente, déterminer f(a), f′(a), puis remplacer dans l’équation.'],
    pieges=['Confondre valeur de la fonction et pente.','Dériver un produit comme u′v′.','Oublier le dénominateur au carré dans une dérivée de quotient.'],
    exercices=[
        (p('Dériver '+m(r'f(x)=5x^3-2x^2+7x-4')+'.'),p(m(r"f'(x)=15x^2-4x+7")+'.')),
        (p('Dériver '+m(r'g(x)=(x+1)(2x-3)')+'.'),p('Développer : 2x²−x−3, donc '+m(r"g'(x)=4x-1")+'.')),
        (p('Dériver '+m(r'h(x)=\frac{2x+3}{x+1}')+'.'),p(m(r"h'(x)=\frac{2(x+1)-(2x+3)}{(x+1)^2}=-\frac1{(x+1)^2}")+' pour x différent de −1.')),
        (p('Calculer le nombre dérivé en 4 de la fonction x ↦ 1/x.'),p('La dérivée vaut −1/x² ; en 4, elle vaut −1/16.')),
        (p('Déterminer la tangente en x = 1 à la courbe de f(x)=x²+2x.'),p('f(1)=3, f′(1)=4. Équation y = 4(x−1)+3 = 4x−1.')),
    ],ref='p. 91, analyse I-3')

def cubic_svg():
    x0,y0,kx,ky=180,151,47,37
    extras=pt(x0-kx,y0-2*ky,'#a63830',4)+txt(120,63,'(−1 ; 2)',col='#a63830',anchor='end',bold=False)
    extras+=pt(x0+kx,y0+2*ky,'#a63830',4)+txt(235,247,'(1 ; −2)',col='#a63830',anchor='start',bold=False)
    extras+=txt(180,284,'y = x³ − 3x',col='#166450',bold=False)
    return graph('Variation d’un polynôme cubique','Courbe de x³ − 3x, maximum local en −1, minimum local en 1',3,-3,3,kx,ky,x0,y0,[-3,-2,-1,1,2,3],[-3,-2,-1,1,2,3],[(lambda x:x**3-3*x,-2.2,2.2,'#166450')],extras)

C6=mk(6,'variations-etude-polynomes','Variations et étude des fonctions polynômes','📊',BLUE,
    retenir=['Sur un intervalle, une dérivée positive implique une fonction croissante ; une dérivée négative implique une fonction décroissante.','Lorsque la dérivée change de signe en s’annulant, on obtient un extremum local. Vérifier le sens du changement et la valeur de la fonction.','Le plan d’étude assemble le domaine, les limites, la parité, le signe de la dérivée, le tableau de variation, les intersections et le tracé.','On étudie en Première L des polynômes simples du second et du troisième degré, ainsi que des fonctions bicarrées.'],
    formules=[
        [dt('Croissance'),m(r"f'(x)>0")+' sur un intervalle.'],
        [dt('Décroissance'),m(r"f'(x)<0")+' sur un intervalle.'],
        [dt('Sommet du second degré'),m(r'x_s=-\frac b{2a}')+' pour '+m(r'f(x)=ax^2+bx+c')],
        [dt('Bicarrée'),m(r'f(x)=ax^4+bx^2+c')+' ; elle est paire.'],
    ],
    vocab=['<b>Extremum</b> : maximum ou minimum, local ou global.','<b>Tableau de variation</b> : résumé du sens des variations et des valeurs importantes.','<b>Bicarrée</b> : polynôme contenant seulement les puissances 4, 2 et 0.'],
    sections=[
        ('Déduire les variations',p('Calculer f′, la factoriser puis résoudre f′(x)=0. Faire un tableau de signes entre les zéros ; si f′ passe du positif au négatif, f présente un maximum local. Si elle passe du négatif au positif, f présente un minimum local.')),
        ('Organisation d’une étude',p('Étudier le domaine et une éventuelle parité. Déterminer les limites aux bornes du domaine, calculer la dérivée et dresser le tableau de variation. Résoudre f(x)=0 pour repérer les intersections avec l’axe des abscisses et calculer f(0) si possible.')),
        ('Polynômes du second et du quatrième degré',p('Une parabole de coefficient a positif possède un minimum au sommet ; si a est négatif elle a un maximum. Pour une bicarrée, la dérivée est de la forme '+m(r"4ax^3+2bx=2x(2ax^2+b)")+'. La factorisation permet de trouver facilement son signe.')),
    ],
    exemples=[
        ('Exemple 1 · Fonction du troisième degré',p(m(r'f(x)=x^3-3x')+'. Domaine ℝ, fonction impaire. '+m(r"f'(x)=3(x-1)(x+1)")+'. Limites −∞ en −∞ et +∞ en +∞.')+table(['x','−∞','','−1','','1','','+∞'],[['f′','','+','0','−','0','+',''],['f','−∞','↗','2','↘','−2','↗','+∞']],'Variations de f')+p('Maximum local f(−1)=2 ; minimum local f(1)=−2. Les zéros sont −√3, 0 et √3.')+fig(cubic_svg(),'Les deux extremums locaux et les trois intersections avec l’axe horizontal.')),
        ('Exemple 2 · Fonction bicarrée',p(m(r'g(x)=x^4-4x^2')+'. Elle est paire. Sa dérivée '+m(r"g'(x)=4x(x^2-2)")+' s’annule en −√2, 0 et √2. En utilisant les facteurs, g décroît sur '+m(r']-\infty,-\sqrt2]')+', croît sur '+m(r'[-\sqrt2,0]')+', décroît sur '+m(r'[0,\sqrt2]')+', puis croît sur '+m(r'[\sqrt2,+\infty[')+'. Les minimums valent −4 et il y a un maximum local de valeur 0 en x=0.')),
    ],
    methode=['Suivre le plan d’étude dans l’ordre.','Ne pas confondre tableau du signe de f′ et tableau de variation de f.','Placer points remarquables et axes de symétrie sur le graphique.'],
    pieges=['Conclure à un extremum dès que f′ est nulle : f(x)=x³ a f′(0)=0 mais reste croissante.','Lire la parité à partir de quelques valeurs seulement.'],
    exercices=[
        (p('Donner le minimum de '+m(r'f(x)=x^2-4x+5')+'.'),p('f′(x)=2x−4 ; décroissante avant 2, croissante après 2. Minimum f(2)=1.')),
        (p('Donner les variations de '+m(r'g(x)=-2x^2+8x-3')+'.'),p('g′(x)=−4x+8, positive avant 2 et négative après. Elle croît puis décroît ; maximum g(2)=5.')),
        (p('Étudier les variations de '+m(r'h(x)=x^3-12x')+'.'),p('h′(x)=3(x−2)(x+2). Croissante avant −2, décroissante de −2 à 2, croissante après 2. Maximum local h(−2)=16 ; minimum local h(2)=−16.')),
        (p('Étudier les zéros, la parité et les variations de '+m(r'k(x)=x^4-2x^2+1')+'.'),p('k=(x²−1)², zéros −1 et 1, fonction paire. k′=4x(x²−1) : décroît avant −1, croît jusqu’à 0, décroît jusqu’à 1, croît après 1. Minimums 0 en ±1, maximum local 1 en 0.')),
        (p('Un modèle de recette est '+m(r'R(x)=-x^2+20x')+' sur [0 ; 20]. Trouver la quantité de recette maximale et son montant.'),p('R′=−2x+20, positif avant 10, négatif après 10. Maximum R(10)=100 unités de recette pour x=10.')),
    ],ref='pp. 91–92, analyse I-4, I-5 et I-6')

def homographique_svg():
    x0,y0,kx,ky=130,181,30,27
    extras='<line x1="220" y1="34" x2="220" y2="264" stroke="#a63830" stroke-width="1.7" stroke-dasharray="6 4"/><line x1="25" y1="127" x2="337" y2="127" stroke="#a63830" stroke-width="1.7" stroke-dasharray="6 4"/>'
    extras+=pt(220,127,'#a63830',4)+txt(226,116,'I(3 ; 2)',col='#a63830',anchor='start',bold=False)
    extras+=txt(180,281,'y = 2 + 7/(x − 3)',col='#166450',bold=True)
    extras+=txt(180,297,'Asymptotes : x = 3 et y = 2',col='#a63830',bold=False)
    f=lambda x:2+7/(x-3)
    return graph('Fonction homographique','Courbe de 2 + 7/(x−3) avec asymptotes verticales et horizontales',7,-3,6,kx,ky,x0,y0,[-3,-2,-1,1,2,3,4,5,6],[-2,-1,1,2,3,4,5],[(f,-3.5,2.4,'#166450'),(f,3.6,6.8,'#166450')],extras)

C7=mk(7,'fonctions-homographiques','Fonctions inverses et homographiques','↔',GREEN,
    retenir=['La fonction x ↦ 1/x n’est pas définie en 0. Ses deux branches sont symétriques par rapport à l’origine du repère.','Pour f(x)=(ax+b)/(cx+d), avec c non nul, la valeur −d/c est exclue.','Dans le cas non constant (ad−bc non nul), les asymptotes sont x=−d/c et y=a/c. Leur intersection est le centre de symétrie.','La dérivée a un signe constant sur chacun des deux intervalles du domaine. Ne jamais réunir leurs variations comme si la fonction était continue entre eux.'],
    formules=[
        [dt('Inverse'),m(r"f(x)=1/x,\quad f'(x)=-1/x^2")],
        [dt('Fonction k/x'),m(r"f'(x)=-k/x^2,\quad k\neq0")],
        [dt('Domaine'),m(r'\mathbb R\setminus\{-d/c\}')],
        [dt('Dérivée'),m(r"f'(x)=\frac{ad-bc}{(cx+d)^2}")],
        [dt('Asymptotes (cas non constant)'),m(r'x=-d/c,\quad y=a/c')],
    ],
    vocab=['<b>Asymptote verticale</b> : droite x=a approchée lorsque la valeur de la fonction diverge.','<b>Asymptote horizontale</b> : droite y=b vers laquelle la fonction tend à l’infini.','<b>Centre de symétrie</b> : point autour duquel la courbe se superpose après un demi-tour.'],
    sections=[
        ('Inverse et multiple de l’inverse',p('Pour k positif, k/x est décroissante de part et d’autre de 0 ; pour k négatif, elle est croissante de chaque côté. Les droites x=0 et y=0 sont les asymptotes si k est non nul.')),
        ('Transformer une fonction homographique',p('Écrire la fraction comme une constante plus un multiple de 1/(cx+d). Si ad−bc est nul, elle vaut a/c partout où elle est définie : on a une droite horizontale avec un point absent, pas une asymptote verticale.')),
        ('Étudier les deux branches',p('Déterminer les limites en ±∞, puis à gauche et à droite de la valeur interdite. Calculer la dérivée, dont le dénominateur est un carré positif, puis dresser le tableau séparément.')),
    ],
    exemples=[
        ('Exemple 1 · Multiple de l’inverse',p('Soit f(x)=−4/x. Le domaine est ℝ sans 0 et f′(x)=4/x² est positive. Elle croît sur chacun des intervalles ouverts (de −∞ à 0, de 0 à +∞). La limite en 0⁻ est +∞, en 0⁺ elle vaut −∞. Les limites à l’infini sont nulles.')),
        ('Exemple 2 · Étude homographique',p(m(r'f(x)=\frac{2x+1}{x-3}=2+\frac7{x-3}')+'. Domaine ℝ sans 3. '+m(r"f'(x)=-\frac7{(x-3)^2}")+'. Les limites en 3 sont −∞ à gauche, +∞ à droite ; en ±∞ la limite vaut 2.')+table(['x','−∞','3⁻','3⁺','+∞'],[['f(x)','2 ↘','−∞','+∞ ↘','2']])+p('Asymptotes x=3 et y=2 ; centre I(3 ; 2).')+fig(homographique_svg(),'Les branches ne traversent pas la valeur interdite. Les droites pointillées sont les asymptotes.')),
    ],
    methode=['Déterminer et exclure la valeur interdite.','Simplifier ou décomposer la fraction pour lire les limites.','Calculer la dérivée et les quatre limites.','Tracer les asymptotes avant la courbe et vérifier les signes.'],
    pieges=['Tracer une courbe continue à travers une asymptote.','Associer systématiquement une asymptote verticale à tout dénominateur nul, sans examiner la simplification.'],
    exercices=[
        (p('Donner le domaine et les asymptotes de f(x)=3/x.'),p('Tout réel sauf 0 ; asymptotes x=0 et y=0.')),
        (p('Déterminer les variations de g(x)=−2/x.'),p('g′(x)=2/x² est strictement positive de chaque côté de 0 ; g croît sur chacun des deux intervalles.')),
        (p('Décomposer '+m(r'h(x)=\frac{3x-1}{x+2}')+' et donner les asymptotes.'),p(m(r'h(x)=3-\frac7{x+2}')+'. Asymptotes x=−2 et y=3.')),
        (p('Étudier le signe de la dérivée de '+m(r'k(x)=\frac{x+2}{2x-1}')+'.'),p(m(r"k'(x)=\frac{2x-1-2(x+2)}{(2x-1)^2}=-\frac5{(2x-1)^2}")+'. Décroissante sur chaque intervalle du domaine, x différent de 1/2.')),
        (p('La fonction '+m(r'q(x)=\frac{2x-4}{x-2}')+' admet-elle réellement une asymptote verticale en 2 ?'),p('Pour x différent de 2, q(x)=2. La limite en 2 est 2, finie. Le point (2 ; 2) est absent ; il n’y a pas d’asymptote verticale.')),
    ],ref='p. 92, analyse I-7')

def inverse_svg():
    x0,y0,k=48,242,48
    extras=txt(180,280,'Vert : y = x² sur x ≥ 0',col='#166450',bold=False)+txt(180,297,'Bleu : y = √x ; rouge : y = x',col='#315f9b',bold=False)
    return graph('Fonctions réciproques','Carré sur les réels positifs et racine carrée, symétriques par rapport à y=x',6,0,4,k,k,x0,y0,[1,2,3,4,5,6],[1,2,3,4],[(lambda x:x*x,0,2.05,'#166450'),(lambda x:x**.5,0,5.9,'#315f9b'),(lambda x:x,0,4.35,'#a63830')],extras)

C8=mk(8,'carre-racine-fonctions-reciproques','Fonctions réciproques : carré et racine carrée','√',PURPLE,
    retenir=['La fonction carré, restreinte aux nombres positifs ou nuls, est croissante et prend toutes les valeurs positives ou nulles.','La racine carrée est la valeur positive ou nulle dont le carré est le nombre donné.','Sur cet intervalle, carré et racine carrée sont réciproques : appliquer l’une puis l’autre redonne le nombre de départ.','Leurs courbes se correspondent par symétrie par rapport à la droite y=x. La restriction est essentielle : sur ℝ, x² ne distingue pas x de −x.'],
    formules=[
        [dt('Définition'),m(r'a\geq0\Rightarrow\sqrt a\geq0,\quad(\sqrt a)^2=a')],
        [dt('Carré puis racine'),m(r'\sqrt{x^2}=|x|')],
        [dt('Réciprocité'),m(r'x\geq0\Rightarrow\sqrt{x^2}=x')],
        [dt('Dérivée'),m(r"(\sqrt x)'=\frac1{2\sqrt x}")+' pour x strictement positif.'],
    ],
    vocab=['<b>Restriction</b> : limitation du domaine d’une fonction.','<b>Fonctions réciproques</b> : chaque fonction défait l’effet de l’autre sur les ensembles annoncés.','<b>Bissectrice</b> : droite y=x, axe de symétrie entre les deux courbes.'],
    sections=[
        ('Le carré sur les réels positifs',p('Sur [0 ; +∞[, la fonction x ↦ x² est strictement croissante, part de 0 et n’a pas de maximum. Tout nombre a positif ou nul a donc exactement un antécédent positif ou nul : √a.')),
        ('La racine carrée',p('Elle est définie sur [0 ; +∞[, continue et strictement croissante. En zéro, elle admet une limite finie mais pas de nombre dérivé fini ; sa dérivée s’utilise seulement pour x strictement positif.')),
        ('Symétrie des représentations',p('Si (a ; b) se trouve sur la courbe du carré avec a positif ou nul, alors (b ; a) se trouve sur celle de la racine carrée. Ce sont des points symétriques par rapport à la droite y=x.')+fig(inverse_svg(),'Les points (2 ; 4) et (4 ; 2) se correspondent ; le tracé du carré est restreint à x ≥ 0.')),
    ],
    exemples=[
        ('Exemple 1 · Reconnaître la restriction',p('√((−5)²) = √25 = 5, pas −5. On a en général '+m(r'\sqrt{x^2}=|x|')+'. La réciprocité avec x² vaut sur le domaine restreint x ≥ 0.')),
        ('Exemple 2 · Résoudre une équation',p(m(r'\sqrt{x+1}=3')+'. Imposer x≥−1, puis élever les deux membres au carré : x+1=9 d’où x=8. Vérifier √9=3.')),
    ],
    methode=['Vérifier que le radicande est non négatif.','Ne pas oublier que la racine carrée usuelle est non négative.','Pour construire la courbe réciproque, échanger abscisses et ordonnées des points.'],
    pieges=['Écrire √(x²)=x pour tout réel.','Élever au carré une équation sans vérifier les signes et les solutions.'],
    exercices=[
        (p('Calculer √81, '+m(r'(\sqrt7)^2')+' et '+m(r'\sqrt{(-6)^2}')+'.'),p('9 ; 7 ; 6.')),
        (p('Résoudre x²=25 sur ℝ et sur [0 ; +∞[.'),p('Sur ℝ, x=−5 ou x=5 ; sur [0 ; +∞[, x=5 uniquement.')),
        (p('Résoudre '+m(r'\sqrt{x-2}=4')+'.'),p('Il faut x≥2. En élevant au carré : x−2=16, donc x=18 ; vérification √16=4.')),
        (p('Un point de la courbe du carré est (3 ; 9) avec x≥0. Quel point de la courbe de la racine lui correspond ?'),p('(9 ; 3), car √9=3.')),
        (p('Calculer la dérivée de x ↦ √x en x=16.'),p(m(r"\frac{1}{2\sqrt{16}}=\frac18")+'.')),
    ],ref='p. 93, analyse I-8')

C9=mk(9,'suites-arithmetiques-geometriques','Suites arithmétiques et géométriques','🔢',BLUE,
    retenir=['Une suite numérique est une succession de nombres indexés par des entiers. Il faut distinguer le terme uₙ, le rang n et la suite (uₙ).','Une suite arithmétique ajoute toujours la même raison r. Une suite géométrique multiplie toujours par le même nombre q.','Le rang du premier terme compte : u₀ à uₙ représentent n+1 termes, tandis que u₁ à uₙ représentent n termes.','Les suites permettent de modéliser une croissance absolue régulière (arithmétique) ou proportionnelle régulière (géométrique).'],
    formules=[
        [dt('Arithmétique'),m(r'u_n=u_0+nr')],
        [dt('Somme arithmétique'),m(r'u_0+\cdots+u_n=(n+1)\frac{u_0+u_n}{2}')],
        [dt('Géométrique'),m(r'u_n=u_0q^n')],
        [dt('Somme géométrique si q ≠ 1'),m(r'u_0+\cdots+u_n=u_0\frac{1-q^{n+1}}{1-q}')],
        [dt('Si q = 1'),m(r'u_0+\cdots+u_n=(n+1)u_0')],
    ],
    vocab=['<b>Raison</b> : différence constante r ou facteur constant q.','<b>Terme général</b> : expression qui permet de calculer directement uₙ.','<b>Somme</b> : addition d’une liste déterminée de termes.'],
    sections=[
        ('Reconnaître le modèle',p('Si l’écart uₙ₊₁ − uₙ reste identique, la suite est arithmétique. Si le rapport des termes successifs est constant (lorsqu’il est défini), elle est géométrique. Une augmentation annuelle de 5 % correspond à q=1,05, une baisse de 5 % à q=0,95.')),
        ('Calculer un terme de rang donné',p('Pour une suite débutant à u₀, la formule générale vient après n additions ou multiplications. Débutant à u₁, on remplace n par n−1. Si un terme uₚ est connu, on peut partir de ce rang.')),
        ('Sommer des termes',p('La somme arithmétique est le nombre de termes multiplié par la moyenne du premier et du dernier. La somme géométrique est donnée par la formule ci-dessus, avec un cas particulier q=1.')),
    ],
    exemples=[
        ('Exemple 1 · Progression régulière',p('Une association collecte 4 milliers de FCFA au mois 0, puis 3 milliers supplémentaires chaque mois. uₙ=4+3n. Au mois 5, u₅=19. Le total des six mois est 6×(4+19)/2=69 milliers de FCFA.')+table(['Mois','0','1','2','3','4','5'],[['Collecte','4','7','10','13','16','19']])),
        ('Exemple 2 · Capital fictif',p('Un capital initial de 100 000 FCFA augmente de 10 % par période, sans retrait ni versement supplémentaire. q=1,1 et '+m(r'u_n=100000(1{,}1)^n')+'. Après trois périodes, u₃=133 100 FCFA. Ce modèle est un exercice mathématique, non une proposition financière.')),
    ],
    methode=['Identifier le rang du premier terme et le type de variation.','Calculer la raison (différence ou rapport) et écrire le terme général.','Pour une somme, compter d’abord le nombre de termes.'],
    pieges=['Confondre rajouter 10 % avec rajouter 10 unités.','Utiliser la formule géométrique avec un dénominateur nul lorsque q=1.'],
    exercices=[
        (p('Une suite arithmétique vérifie u₀=8 et r=−2. Calculer u₆.'),p('u₆=8+6×(−2)=−4.')),
        (p('Une suite arithmétique a u₁=5 et u₄=17. Trouver sa raison et u₁₀.'),p('Trois intervalles : r=(17−5)/3=4. u₁₀=5+9×4=41.')),
        (p('Calculer le total de 7+10+13+…+34.'),p('Raison 3 ; (34−7)/3=9 intervalles, donc 10 termes. Somme 10×(7+34)/2=205.')),
        (p('Une suite géométrique a u₀=320 et q=1/2. Calculer u₄ et u₀+u₁+u₂+u₃.'),p('u₄=320/16=20. Somme des quatre premiers : 320+160+80+40=600.')),
        (p('Une population fictive de 2 000 unités diminue de 5 % par an. Estimer sa taille au bout de 3 ans.'),p(m(r'u_3=2000\times0{,}95^3=1714{,}75')+', soit environ 1 715 unités dans le modèle.')),
    ],ref='p. 93, analyse II')

def mayer_svg():
    s=svg_open(360,300,'Nuage de points, deux points moyens, droite de Mayer',fs=14)
    s+=txt(180,20,'Ajustement par la méthode de Mayer')
    x0,y0,kx,ky=46,242,42,19
    for x in range(1,8):
        xx=x0+x*kx
        s+=f'<line x1="{xx}" y1="35" x2="{xx}" y2="{y0}" stroke="#e4e9f1"/>'
        s+=txt(xx,y0+16,str(x),col="#536074",bold=False)
    for y in (2,4,6,8,10):
        yy=y0-y*ky
        s+=f'<line x1="{x0}" y1="{yy}" x2="340" y2="{yy}" stroke="#e4e9f1"/>'
        s+=txt(x0-8,yy+5,str(y),col="#536074",anchor="end",bold=False)
    s+=axes(x0,y0,35,343,34,254)
    s+=txt(348,y0-7,'x',col="#344563")+txt(x0+10,43,'y',col="#344563")+txt(x0-5,y0+15,'0',col="#344563",anchor="end",bold=False)
    y=lambda x:4*(x+1)/3
    s+=f'<line x1="{x0+0.4*kx}" y1="{y0-y(0.4)*ky}" x2="{x0+7*kx}" y2="{y0-y(7)*ky}" stroke="#a63830" stroke-width="2.5"/>'
    for x,yv in [(1,3),(2,5),(3,4),(4,8),(5,7),(6,9)]:s+=pt(x0+x*kx,y0-yv*ky,"#315f9b",4.4)
    for x,yv,lab in [(2,4,'G₁'),(5,8,'G₂')]:s+=pt(x0+x*kx,y0-yv*ky,"#166450",6)+txt(x0+x*kx+10,y0-yv*ky-10,lab,col="#166450",anchor="start")
    s+=txt(180,278,'Bleu : données ; vert : points moyens',col="#315f9b",bold=False)
    s+=txt(180,296,'Rouge : droite de Mayer',col="#a63830",bold=False)
    return s+'</svg>'

C10=mk(10,'statistiques-deux-variables','Séries statistiques à deux variables','📊',GREEN,
    retenir=['Une série à deux variables est constituée de couples (xᵢ ; yᵢ). Chaque couple correspond à une même observation.','Le nuage de points aide à visualiser une tendance, mais ne prouve ni causalité ni exactitude d’un modèle.','On peut ajuster le nuage à main levée si les points sont assez alignés.','La méthode de Mayer utilise deux points moyens calculés à partir de deux groupes ordonnés selon x. Leur droite donne un ajustement approximatif.'],
    formules=[
        [dt('Point moyen'),m(r"G(\bar x;\bar y),\quad\bar x=\frac{\sum x_i}{n},\quad\bar y=\frac{\sum y_i}{n}")],
        [dt('Pente de Mayer'),m(r'a=\frac{\bar y_2-\bar y_1}{\bar x_2-\bar x_1}')+' si les abscisses des deux points moyens sont différentes.'],
        [dt('Ordonnée à l’origine'),m(r'b=\bar y_1-a\bar x_1')],
        [dt('Prévision'),m(r'\hat y=ax+b')],
    ],
    vocab=['<b>Nuage de points</b> : représentation de tous les couples.','<b>Ajustement</b> : droite ou modèle résumant approximativement la tendance.','<b>Point moyen</b> : point de coordonnées moyennes des observations d’un groupe.'],
    sections=[
        ('Représenter un nuage de points',p('Choisir des graduations adaptées, inscrire noms et unités des deux variables. Placer un point pour chaque couple et ne pas les relier automatiquement : il s’agit d’observations distinctes.')),
        ('Tracer une tendance à main levée',p('Si le nuage est grossièrement rectiligne, tracer une droite représentative en répartissant autant que possible les points de part et d’autre. Ne pas imposer une droite à un nuage sans tendance claire.')),
        ('Construire la droite de Mayer',p('Trier les couples suivant les valeurs de x en conservant chaque association x-y. Pour un nombre pair d’observations, constituer deux groupes de même effectif. Calculer leurs deux points moyens puis l’équation de la droite qui les relie. Si l’effectif est impair, suivre la convention de groupement précisée dans l’énoncé ou par le professeur.')),
        ('Interpréter et estimer',p('La pente exprime la variation approximative de y quand x augmente d’une unité ; l’ordonnée à l’origine n’a pas toujours de sens concret. Une estimation en dehors des valeurs observées (extrapolation) est moins fiable qu’une interpolation.')),
    ],
    exemples=[
        ('Exemple · Fréquentation fictive',p('Voici six observations : x est le numéro du mois, y une fréquentation moyenne en dizaines de lecteurs.')+table(['x','1','2','3','4','5','6'],[['y','3','5','4','8','7','9']])+p('Premier groupe : '+m(r'G_1(2;4)')+' ; second groupe : '+m(r'G_2(5;8)')+'. Pente '+m(r'a=\frac{8-4}{5-2}=\frac43')+', ordonnée à l’origine '+m(r'b=4-\frac43\times2=\frac43')+'. La droite vaut '+m(r'y=\frac43x+\frac43')+'.')+fig(mayer_svg(),'Le nuage est approximativement croissant ; la droite rouge passe par les deux points moyens verts.')+p('Mois 7 : prévision '+m(r'\hat y=\frac{32}3\approx10{,}67')+' dizaines de lecteurs, soit environ 107 lecteurs. Il s’agit d’une extrapolation incertaine.')),
        ('Exemple · Interprétation',p('Avec y en milliers de FCFA et x en mois, une pente 2,5 représente une hausse estimée de 2 500 FCFA par mois. La droite peut s’écarter des valeurs réelles.')),
    ],
    methode=['Classer les couples selon x et conserver les couples intacts.','Former les deux groupes de Mayer, calculer chaque couple moyen.','Calculer a et b, vérifier la droite avec les deux points moyens, interpréter avec les unités.'],
    pieges=['Trier les y indépendamment des x.','Confondre ajustement à main levée, Mayer et moindres carrés ; ce dernier sera approfondi en terminale.','Présenter une corrélation comme une causalité.'],
    exercices=[
        (p('Pour les couples (1 ; 5), (2 ; 7), (3 ; 9), calculer le point moyen.'),p('Moyennes : x̄=(1+2+3)/3=2 ; ȳ=(5+7+9)/3=7. Point G(2 ; 7).')),
        (p('Calculer la droite par G₁(2 ; 3) et G₂(6 ; 11).'),p('a=(11−3)/(6−2)=2 ; b=3−2×2=−1. Équation y=2x−1.')),
        (p('Ajuster par Mayer les couples (1 ; 2), (2 ; 4), (3 ; 6), (4 ; 8).'),p('G₁(1,5 ; 3), G₂(3,5 ; 7). a=2, b=0 ; y=2x.')),
        (p('Une droite d’ajustement est y=1,5x+4. Estimer y pour x=6 et expliquer le sens de la pente.'),p('y≈13. Lorsque x augmente d’une unité, la valeur ajustée augmente d’environ 1,5 unité de y.')),
        (p('Un nuage observé pour 2018 à 2023 fournit une droite. Estimer 2028 à partir de cette droite donne-t-il une certitude ? Justifier.'),p('Non : 2028 est en dehors de l’intervalle des données. C’est une extrapolation, sensible aux changements de tendance.')),
    ],ref='p. 94, statistique')

def arbre_svg():
    s=svg_open(360,255,'Arbre des choix de deux couleurs à chaque étape',fs=15)
    s+=txt(180,23,'Deux choix successifs avec répétition')
    links=[(65,128,165,73),(65,128,165,180),(165,73,285,45),(165,73,285,100),(165,180,285,153),(165,180,285,208)]
    for x1,y1,x2,y2 in links:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#70849a" stroke-width="2"/>'
    for x,y,lab,col in [(65,128,'Départ','#344563'),(165,73,'R','#a63830'),(165,180,'B','#315f9b'),(285,45,'RR','#a63830'),(285,100,'RB','#344563'),(285,153,'BR','#344563'),(285,208,'BB','#315f9b')]:
        if lab=='Départ':
            s+=f'<rect x="{x-32}" y="{y-15}" width="64" height="30" rx="8" fill="#eaf0f9" stroke="#71819c"/>'
        else:
            s+=f'<rect x="{x-22}" y="{y-14}" width="44" height="28" rx="7" fill="#fff" stroke="{col}" stroke-width="1.5"/>'
        s+=txt(x,y+5,lab,col=col)
    s+=txt(180,241,'2 × 2 = 4 listes ordonnées',col="#166450",bold=True)
    return s+'</svg>'

C11=mk(11,'denombrement','Dénombrement','🎲',PURPLE,
    retenir=['Dénombrer, c’est compter les possibilités sans les énumérer toutes. Un arbre ou un tableau évite les oublis.','Une liste de p choix ordonnés parmi n objets, avec répétition, a nᵖ possibilités.','Un arrangement contient p objets distincts et tient compte de l’ordre. Une combinaison contient p objets distincts, sans tenir compte de l’ordre.','Les coefficients du binôme de Newton sont ceux du triangle de Pascal. Les probabilités seront approfondies en Terminale.'],
    formules=[
        [dt('Listes avec répétitions'),m(r'n^p')],
        [dt('Factorielle'),m(r'n!=1\cdot2\cdots n,\quad0!=1')],
        [dt('Arrangements'),m(r'A_n^p=\frac{n!}{(n-p)!}')+' pour 0 ≤ p ≤ n.'],
        [dt('Combinaisons'),m(r'C_n^p=\frac{n!}{p!(n-p)!}')+' pour 0 ≤ p ≤ n.'],
        [dt('Binôme'),m(r'(a+b)^n=\sum_{k=0}^n C_n^k a^{n-k}b^k')],
    ],
    vocab=['<b>Liste</b> : suite ordonnée de choix.','<b>Arrangement</b> : choix ordonné sans répétition.','<b>Combinaison</b> : choix sans répétition et sans ordre.','<b>Permutation</b> : arrangement de tous les objets.'],
    sections=[
        ('Utiliser arbres et tableaux',p('Décomposer un choix en étapes. Si les nombres de possibilités successives sont a, b et c pour chaque chemin, le principe multiplicatif donne a×b×c. Si plusieurs cas disjoints sont possibles, additionner leurs effectifs.')+fig(arbre_svg(),'R et B désignent deux couleurs ; après le premier choix, les deux couleurs restent autorisées.')),
        ('Avec ou sans ordre et répétition',p('Pour déterminer la formule, poser deux questions : les objets peuvent-ils se répéter ? L’ordre a-t-il de l’importance ? Lorsque p objets distincts sont choisis sans ordre, chaque groupe compte p! arrangements : on divise donc le nombre d’arrangements par p!.')),
        ('Triangle de Pascal et binôme',p('Chaque coefficient intérieur est la somme des deux coefficients situés juste au-dessus. Les bords valent 1.')+table(['n','Coefficients de (a+b)ⁿ'],[['0','1'],['1','1, 1'],['2','1, 2, 1'],['3','1, 3, 3, 1'],['4','1, 4, 6, 4, 1']],'Premières lignes du triangle')+p('Par exemple '+m(r'(a+b)^3=a^3+3a^2b+3ab^2+b^3')+'.')),
    ],
    exemples=[
        ('Exemple 1 · Codes et classement',p('Un code de trois caractères parmi A, B, C, D avec répétition comporte 4³=64 possibilités. Si chaque caractère doit être distinct : 4×3×2=24.')),
        ('Exemple 2 · Sélection sans ordre',p('Un groupe de 3 élèves parmi 8 peut être formé de '+m(r'C_8^3=\frac{8\times7\times6}{3\times2\times1}=56')+' manières. On divise par 3! car l’ordre ne compte pas.')),
    ],
    methode=['Identifier les objets et le nombre choisi.','Préciser si l’ordre et la répétition comptent.','Utiliser arbre/tableau pour les petits cas puis appliquer la formule.','Vérifier que le résultat est un entier non négatif.'],
    pieges=['Utiliser une combinaison pour un podium : premier et deuxième sont différents.','Oublier les répétitions possibles dans un code.','Confondre p! et n!.'],
    exercices=[
        (p('Former un code de 4 chiffres de 0 à 9, zéros initiaux et répétitions autorisés. Combien de codes ?'),p('Dix choix indépendants à chaque position, donc '+m(r'10^4=10000')+' codes.')),
        (p('Un podium réunit 3 personnes distinctes parmi 7 : combien de classements ?'),p('Ordre important, sans répétition : 7×6×5=210.')),
        (p('Choisir 3 livres parmi 9, sans ordre. Combien de choix ?'),p(m(r'C_9^3=\frac{9\times8\times7}{6}=84')+'.')),
        (p('Combien de manières de ranger 5 livres différents sur une étagère ?'),p('5! = 5×4×3×2×1 = 120 permutations.')),
        (p('Développer '+m(r'(x+2)^4')+' avec les coefficients de Pascal.'),p('Ligne 4 : 1, 4, 6, 4, 1. Développement '+m(r'x^4+8x^3+24x^2+32x+16')+'.')),
    ],ref='p. 94, dénombrement')

MATHS_L = [C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11]
