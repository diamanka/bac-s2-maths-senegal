# -*- coding: utf-8 -*-
"""Première S1 : les 13 fiches historiques sont conservées et 5 priorités approfondies.
Programme national 2006 (copie documentaire) et PHARES 2025-26 ; exercices originaux."""
from copy import deepcopy
from . import p1s1_maths_01 as m1, p1s1_maths_02 as m2, p1s1_maths_03_05 as m35, p1s1_maths_06_08 as m68, p1s1_maths_09_11 as m911, p1s1_maths_12_13 as m1213
from .modele import fig, dt, hl, svg_open, txt, pt
S1=deepcopy([m1.C,m2.C,m35.C3,m35.C4,m35.C5,m68.C6,m68.C7,m68.C8,m911.C9,m911.C10,m911.C11,m1213.C12,m1213.C13])
REFERENTIEL='https://www.examens-concours.net/curricula/SEN-Maths-1er-S1-et-S3.pdf'
PHARES='https://fr.scribd.com/document/955976852/Phares-1s1-Math'
def enrich(c,pages,ph,summary,formulas,sections,exs):
    c['source'] += (f' Références du complément : <a href="{REFERENTIEL}">Programme national du second cycle, Première S1/S3 (2006)</a>, p. {pages} (copie documentaire publique) ; '
                    f'<a href="{PHARES}">PHARES interacadémiques Dakar–Pikine-Guédiawaye–Rufisque 2025-2026</a>, p. {ph} (copie web secondaire). '
                    'Exemples et exercices pédagogiques originaux, non officiels.')
    c['retenir'].extend(summary);c['formules'].extend(formulas);c['sections'].extend(sections)
    c['exercices'].extend(exs);c['exo_anchor']=True
    c['sous']+=f" · {len(c['exercices'])} exercices corrigés"
    return c
def svg(label,body,h=250):return svg_open(360,h,label,14)+body+'</svg>'
def line(x,y,u,v,col='#52647a',dash=''):
    return f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{col}" stroke-width="2" '+('stroke-dasharray="5 4" ' if dash else '')+'/>'
def bary():
    body='<rect x="48" y="34" width="240" height="180" fill="#eff6ff" stroke="#64748b" stroke-dasharray="5 4"/>'+line(168,34,168,214,dash='d')
    for n,x,y,dx,dy in [('A (1)',48,214,10,20),('B (1)',288,214,0,20),('C (2)',48,34,10,-10),('D (2)',288,34,0,-10),('G',168,94,12,-8)]:
        col='#b91c1c' if n=='G' else '#164e63';body+=pt(x,y,col,5)+txt(x+dx,y+dy,n,col)
    return svg('Barycentre de quatre points',body+txt(180,259,'G(2 ; 8/3), poids 6','#166534'),270)
c=S1[2]
t,h=c['sections'][0];c['sections'][0]=(t,h.replace('Le barycentre est plus proche du point qui a le plus grand coefficient.','Pour deux coefficients strictement positifs, le barycentre est plus proche du point de coefficient le plus grand.'))
c['vocab'][1]='<b>Barycentre</b> : point défini par une somme vectorielle nulle ; image d’un point d’équilibre si les masses sont positives.'
c['retenir'][2]=c['retenir'][2].replace(' ; orthogonaux',' (angle défini si les deux vecteurs sont non nuls) ; orthogonaux')
enrich(c,'25','3',[
 'Pour quatre points pondérés, vérifier la somme S = α + β + γ + δ. Si S ≠ 0, réduire la somme vectorielle en S MG⃗.',
 'Pour a + b ≠ 0, a MA² + b MB² = (a + b)MG² + a GA² + b GB² ; le signe du rayon au carré permet de conclure.'
],[[dt('Barycentre général'),hl('G = (αA + βB + γC + δD)/S')+', S ≠ 0'],[dt('Réduction'),hl('αMA⃗ + βMB⃗ + γMC⃗ + δMD⃗ = S MG⃗')],[dt('Distance point–droite'),hl('|ax₀ + by₀ + c| / √(a² + b²)')+' dans un repère orthonormé'],[dt('Ligne de niveau'),hl('MA⃗·MB⃗ = MI² − AB²/4')]],[
 ('Barycentre de quatre points et associativité','<p>Par Chasles, MA⃗ = MG⃗ + GA⃗ ; sommer les quatre relations et utiliser αGA⃗ + βGB⃗ + γGC⃗ + δGD⃗ = 0⃗. Si S=0, la somme vectorielle est indépendante de M ; on ne définit pas de barycentre général. Regroupement autorisé si la somme des coefficients du sous-groupe est non nulle.</p><p>Exemple A(0;0), B(4;0), C(0;4), D(4;4), poids 1,1,2,2 : G(12/6 ; 16/6)=G(2;8/3).</p>'+fig(bary(),'G appartient à la droite joignant les milieux des côtés horizontaux.')),
 ('Lignes de niveau et distance','<p>Si u est non nul, u·OM⃗=k définit une droite perpendiculaire à u. Pour I milieu de [AB], MA⃗·MB⃗=MI²−AB²/4. Ainsi MI²=k+AB²/4 : cercle, point I ou ensemble vide selon le signe. Si a+b≠0, développer les carrés avec G barycentre : a MA²+b MB²=(a+b)MG²+a GA²+b GB². Si a+b=0, la différence de carrés devient une expression affine. Distance de O à 3x+4y−10=0 : 10/5=2.</p>')
],[
 ('Calculer le barycentre de A(0 ; 0), B(3 ; 0), C(0 ; 3), D(3 ; 3) affectés des coefficients 1, 2, 3, 0.','<p>S=6. G((0+6+0+0)/6 ; (0+0+9+0)/6). Donc <b>G(1 ; 3/2)</b>.</p>'),
 ('Pour A(0 ; 0), B(4 ; 0), C(0 ; 4), D(4 ; 4) de coefficients 1,1,2,2, réduire MA⃗ + MB⃗ + 2MC⃗ + 2MD⃗.','<p>G(2 ; 8/3), somme des poids 6. Chasles et définition donnent <b>6MG⃗</b>.</p>'),
 ('Dans un repère orthonormé, déterminer la ligne de niveau u·OM⃗ = 6 pour u(2 ; 3), puis la distance de O à cette droite.','<p>2x+3y=6. La droite est perpendiculaire à u. Distance <b>6/√13</b>.</p>'),
 ('A(−2 ; 0), B(2 ; 0). Déterminer le lieu MA⃗·MB⃗ = 5.','<p>I=O et AB=4. MA⃗·MB⃗=MO²−4. Donc MO²=9 : <b>cercle de centre O et rayon 3</b>.</p>'),
 ('A(0 ; 0), B(3 ; 0). Déterminer le lieu 2MA² + MB² = 18.','<p>G(1;0), 2GA²+GB²=6. Alors 3MG²+6=18 : <b>cercle de centre G et rayon 2</b>.</p>')
])
def mirrors():
    body=line(120,32,120,218,'#2563eb','d')+line(210,32,210,218,'#2563eb','d')+txt(120,25,'d₁')+txt(210,25,'d₂')
    for x,label,col in [(68,'M','#0f766e'),(172,'M₁','#c2410c'),(248,'M₂','#166534')]:body+=pt(x,130,col,5)+txt(x,118,label,col)
    body+='<path d="M68 148H172 m-8 -5 l8 5 -8 5 M172 165H248 m-8 -5 l8 5 -8 5" stroke="#64748b" stroke-width="2" fill="none"/>'
    return svg('Deux réflexions orthogonales d’axes parallèles',body+txt(180,234,'Translation M → M₂','#166534'))
c=S1[7];c['retenir'][-1]=c['retenir'][-1].replace('rapport k :','rapport k non nul :');c['formules'][3][0]=dt("Homothétie h(O ; k), k ≠ 0")
c['sections'][1]=(c['sections'][1][0],c['sections'][1][1].replace('les distances, les angles,','les distances, les angles non orientés,'))
enrich(c,'25–26','9–10',[
 'Un déplacement conserve les angles orientés ; un antidéplacement les change en leurs opposés.',
 'Deux réflexions d’axes parallèles donnent une translation ; deux réflexions d’axes sécants donnent une rotation.'
],[[dt('Axes parallèles'),hl('s₂ ∘ s₁ = translation')+' de vecteur 2HH′, H′ projeté de H∈d₁ sur d₂'],[dt('Axes sécants'),hl('s₂ ∘ s₁ = rotation')+' de centre leur intersection, angle double de d₁ vers d₂'],[dt('Réciproques'),'Translation (−u), rotation (−θ), homothétie de rapport 1/k ; réflexions involutives']],[
 ('Composition de réflexions et points invariants','<p>Sur x=a, x=b : (x,y)→(2a−x,y)→(x+2(b−a),y), l’ordre influe sur le sens.</p>'+fig(mirrors(),'Le déplacement total est deux fois l’écart orienté entre les axes parallèles.')+'<p>Pour des axes se coupant en O de directions θ₁ et θ₂, le rayon d’angle α devient α+2(θ₂−θ₁). Une rotation non triviale fixe son centre ; une réflexion fixe son axe ; une translation non nulle n’a aucun point fixe.</p>'),
 ('Équations analytiques, inverses et lieux','<p>Homothétie de centre C(a;b) et rapport k≠0 : (a+k(x−a); b+k(y−b)). Une réflexion x=a donne (2a−x;y). Appliquer la transformation à chaque point puis traduire la condition du lieu.</p>'),
 ('Critères d’isométrie de triangles','<p>Trois côtés correspondants égaux ; deux côtés et l’angle compris égaux ; ou un côté et ses deux angles adjacents égaux. Les correspondances des sommets doivent être respectées.</p>')
],[
 ('Composer les réflexions d’axes x = 1 puis x = 4, appliquées à M(x ; y).','<p>(x;y)→(2−x;y)→(8−(2−x);y)=(x+6;y) : <b>translation (6;0)</b>.</p>'),
 ('Composer la réflexion d’axe Ox puis la réflexion d’axe y = x. Identifier.','<p>(x;y)→(x;−y)→(−y;x) : <b>rotation de centre O et angle π/2</b>.</p>'),
 ('Déterminer l’image de A(4 ; −1) par h de centre C(1 ; 2) et de rapport −2, puis le rapport de la transformation réciproque.','<p>CA⃗=(3;−3), CA′⃗=(−6;6), A′(−5;8). Réciproque : <b>h de centre C, rapport −1/2</b>.</p>'),
 ('Une isométrie f(x ; y) = (x ; −y + 3) est-elle un déplacement ? Quels sont ses points invariants ?','<p>Réflexion d’axe y=3/2. Antidéplacement ; tous les points de y=3/2 sont fixes.</p>'),
 ('L’image d’un cercle de centre A(2 ; 1), rayon 3, par h(O ; −2) ?','<p>A′(−4;−2), rayon 6. <b>(x+4)²+(y+2)²=36</b>.</p>'),
 ('AB = DE = 4, AC = DF = 6 et BÂC = EDF = 60°. Les triangles ABC et DEF sont-ils isométriques ?','<p>Deux côtés correspondants et angle compris égaux. Critère côté-angle-côté : <b>triangles isométriques</b>, A correspond à D.</p>')
])
def graph_function():
    OX,OY,K=145,142,24; X=lambda x:OX+K*x;Y=lambda y:OY-K*y
    body='<defs><clipPath id="s1p10plot"><rect x="28" y="12" width="304" height="222"/></clipPath></defs><g clip-path="url(#s1p10plot)">'
    for i in range(-4,8):body+=line(X(i),12,X(i),234,'#e2e8f0')
    for j in range(-4,6):body+=line(28,Y(j),332,Y(j),'#e2e8f0')
    body+=line(28,Y(0),332,Y(0))+line(X(0),12,X(0),234)+line(X(1),12,X(1),234,'#b45309','d')+line(X(-5),Y(-4),X(8),Y(9),'#b45309','d')
    for a,b in [(-5,.96),(1.04,8)]:
        arr=[]
        for i in range(121):
            x=a+(b-a)*i/120;y=x+1+2/(x-1);arr.append(f'{X(x):.2f},{Y(y):.2f}')
        body+=f'<path d="M{" L".join(arr)}" stroke="#0f766e" stroke-width="2.6" fill="none"/>'
    body+=pt(X(1),Y(2),'#b91c1c',4)+'</g>'+txt(X(1)+9,Y(2)+5,'I','#b91c1c','start')+txt(X(1)-6,24,'x = 1','#92400e','end')+txt(247,59,'y = x + 1','#92400e')+txt(X(0)-8,45,'y','#334155','end')+txt(328,Y(0)-7,'x','#334155')
    return svg('Courbe rationnelle et asymptotes',body+txt(180,252,'Asymptotes pointillées ; I(1 ; 2)','#334155'),270)
c=S1[9];c['retenir'][2]=c['retenir'][2].replace('(n ≠ −1)','(n entier ≠ −1, sur un intervalle de définition)').replace('1/√x → 2√x','1/√x → 2√x sur ]0 ; +∞[');c['retenir'][3]+=' Conditions : u dérivable, u ≠ 0 au dénominateur, u > 0 sous une racine au dénominateur.'
for i in [1,2,3]:c['formules'][i][1]+=' (a ≠ 0)'
enrich(c,'37–38','11–12 et 15',[
 'Centre I(a;b) : domaine stable par x↦2a−x et f(a+h)+f(a−h)=2b.',
 'Axe x=a : domaine stable par x↦2a−x et f(a+h)=f(a−h). Deux primitives sur un intervalle diffèrent d’une constante.'
],[[dt('Axe'),hl('f(2a−x)=f(x)')],[dt('Centre'),hl('f(2a−x)+f(x)=2b')],[dt('Primitive sur I'),hl('F(x)+C')+' ; C indépendant de x']],[
 ('Symétries et étude complète','<p>f(x)=(x²+1)/(x−1)=x+1+2/(x−1). D=ℝ privé de 1. f(1+h)=2+h+2/h et f(1−h)=2−h−2/h, donc I(1;2) est centre de symétrie. x=1 est asymptote verticale (−∞ à gauche, +∞ à droite) ; y=x+1 est oblique aux deux infinis. f′=1−2/(x−1)², positive si |x−1|&gt;√2, négative si 0&lt;|x−1|&lt;√2. Maximum local 2−2√2, minimum local 2+2√2.</p>'+fig(graph_function(),'Les branches sont symétriques autour de I, qui n’est pas un point de la courbe.')),
 ('Primitives : existence et condition initiale','<p>Toute fonction continue sur un intervalle admet une primitive. Si F et G ont même dérivée sur I, (F−G)′=0 donc F−G est constante sur I. Sur des intervalles distincts, les constantes peuvent être différentes. Vérifier par dérivation ; pas de notation intégrale en Première.</p>')
],[
 ('Soit f(x) = (x² + 3)/(x − 2). Déterminer ses asymptotes.','<p>f=x+2+7/(x−2). En 2 la limite est infinie : x=2 ; aux infinis f−(x+2)→0 : <b>y=x+2</b>.</p>'),
 ('Montrer que I(2 ; 4) est centre de symétrie de la courbe précédente.','<p>f(2+h)=4+h+7/h et f(2−h)=4−h−7/h. Domaine stable, somme 8 = 2×4 : <b>I(2;4)</b>.</p>'),
 ('Déterminer l’axe de symétrie de g(x) = (x − 3)² − 4, puis ses variations.','<p>g(3+h)=h²−4=g(3−h), axe x=3. g′=2(x−3), décroissante jusqu’à 3, croissante ensuite, minimum −4.</p>'),
 ('Trouver la primitive de f(x) = 6x² + 2 cos(2x) qui s’annule en 0.','<p>F=2x³+sin(2x)+C. F(0)=C=0, donc <b>F(x)=2x³+sin(2x)</b>.</p>'),
 ('Déterminer toutes les primitives de f(x) = 1/x² sur chacun des intervalles ]−∞ ; 0[ et ]0 ; +∞[.','<p>F=−1/x+C₁ sur le premier intervalle, F=−1/x+C₂ sur le second. Les constantes peuvent être indépendantes.</p>')
])
def cube_safe():
    p=lambda x,y,z:(52+138*x+72*y,222-138*z-56*y)
    pts=dict(A=(0,0,0),B=(1,0,0),C=(1,1,0),D=(0,1,0),E=(0,0,1),F=(1,0,1),G=(1,1,1),H=(0,1,1));body=''
    for a,b in [('A','B'),('B','C'),('C','D'),('D','A'),('E','F'),('F','G'),('G','H'),('H','E'),('A','E'),('B','F'),('C','G'),('D','H')]:body+=line(*p(*pts[a]),*p(*pts[b]),'#1d4ed8','d' if (a,b) in [('C','D'),('D','A'),('D','H')] else '')
    body+=line(*p(*pts['A']),*p(*pts['G']),'#b91c1c')
    for n,v in pts.items():
        x,y=p(*v);dx,dy={'A':(-14,12),'B':(10,12),'C':(14,10),'D':(-12,10),'E':(-14,-7),'F':(9,-7),'G':(14,-7),'H':(-14,-7)}[n];body+=pt(x,y,'#1e3a8a',3.5)+txt(x+dx,y+dy,n,'#1e3a8a')
    return svg('Cube ABCDEFGH ; diagonale [AG]',body+txt(180,255,'AG = a√3','#b91c1c'),270)
def sphere_section():
    body='<circle cx="180" cy="111" r="85" fill="#ecfeff" stroke="#0f766e" stroke-width="2"/><ellipse cx="180" cy="75" rx="77" ry="25" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><path d="M180 111V75H257 M180 111L257 75 M180 83h8v-8" stroke="#92400e" stroke-width="2" fill="none"/>'
    for x,y,n,dx,dy in [(180,111,'O',-12,11),(180,75,'H',-13,-12),(257,75,'M',15,-4)]:body+=pt(x,y,'#1d4ed8',4)+txt(x+dx,y+dy,n)
    body+=txt(164,96,'d','#92400e')+txt(220,67,'r','#1d4ed8')+txt(224,108,'R','#92400e')
    return svg('Section d’une sphère par un plan',body+txt(180,218,'r² = R² − d²','#166534')+txt(180,235,'Schéma en perspective','#334155'))
c=S1[11];c['sections'][1]=(c['sections'][1][0],'<p>Les formules du plan se prolongent avec une coordonnée de plus : distances, milieu, colinéarité, produit scalaire, orthogonalité.</p>'+fig(cube_safe(),'Un cube d’arête a ; la diagonale [AG] vaut a√3.'));c['vocab'][1]='<b>Vecteurs coplanaires</b> : trois vecteurs appartiennent à un même plan vectoriel. Si u et v ne sont pas colinéaires, w = αu + βv.';c['formules'][-1][1]='w = αu + βv si u et v sont non colinéaires'
enrich(c,'26–28','12–14',[
 'u·n≠0 implique une unique intersection droite-plan ; u·n=0 implique droite parallèle ou contenue.',
 'Sphère de rayon R, plan à distance d : vide si d&gt;R, point si d=R, cercle de rayon √(R²−d²) si d&lt;R.'
],[[dt('Plans orthogonaux'),hl('n₁·n₂=0')],[dt('Plan médiateur'),hl('MA²=MB²')+' avec A≠B'],[dt('Section'),hl('r=√(R²−d²)')+' pour 0≤d&lt;R']],[
 ('Intersection droite-plan, projection et plan médiateur','<p>Substituer les coordonnées paramétriques dans l’équation du plan : coefficient de t non nul, solution unique ; s’il est nul, droite contenue si la constante s’annule, parallèle stricte sinon. Pour projeter A, intersecter la droite par A de direction n avec le plan. Plan médiateur de [AB] : normal AB⃗ et milieu I. Les points équidistants de trois points non alignés forment la droite perpendiculaire au plan par le centre du cercle circonscrit.</p>'),
 ('Sphère, sections et surfaces de niveau',fig(sphere_section(),'H projeté de O ; triangle OHM rectangle en H.')+'<p>MA⃗·MB⃗=MI²−AB²/4. Selon le signe du rayon au carré : sphère, point ou vide. Pour a+b≠0, utiliser a MA²+b MB²=(a+b)MG²+a GA²+b GB² ; pour a+b=0, équation affine à examiner. MA/MB=k, M≠B : k=1, plan médiateur ; k&gt;0 et k≠1, sphère d’Apollonius ; k=0, point A si A≠B ; k&lt;0 impossible. u·OM⃗=k définit un plan si u≠0.</p>'),
 ('Barycentres et normales dans l’espace','<p>Appliquer la formule du barycentre n≤4 pour chacune des trois coordonnées si S≠0. Normal à (ABC) : résoudre n·AB⃗=0 et n·AC⃗=0 avec n≠0, sans déterminant d’ordre 3. Deux plans non parallèles se coupent selon une droite obtenue par résolution simultanée.</p>')
],[
 ('Droite M(1 + t ; 2t ; 3 − t), plan x + y + z − 8 = 0. Déterminer l’intersection.','<p>2t−4=0 donc t=2 : <b>M(3;4;1)</b>.</p>'),
 ('Calculer le projeté orthogonal de A(1 ; 2 ; 3) sur P : z = 1, puis la distance.','<p>Droite normale (1;2;3+t). t=−2, H(1;2;1), AH=<b>2</b>.</p>'),
 ('Sphère de centre O et rayon 5 ; plan z = 3. Déterminer la section.','<p>d=3, H(0;0;3), d&lt;R. <b>Cercle de centre H, rayon √(25−9)=4</b> dans z=3.</p>'),
 ('A(0 ; 0 ; 0), B(4 ; 0 ; 0). Déterminer le plan médiateur.','<p>MA²=MB² donne x²=(x−4)² donc 8x−16=0 : <b>x=2</b>.</p>'),
 ('A(−1 ; 0 ; 0), B(1 ; 0 ; 0). Déterminer le lieu MA⃗·MB⃗ = 8.','<p>MO²−1=8, donc MO²=9 : <b>sphère de centre O, rayon 3</b>.</p>'),
 ('A(0 ; 0 ; 0), B(3 ; 0 ; 0). Déterminer le lieu MA = 2 MB, M ≠ B.','<p>x²+y²+z²=4[(x−3)²+y²+z²]. Simplifier : <b>(x−4)²+y²+z²=4</b>. B n’y appartient pas.</p>'),
 ('A(0 ; 0 ; 0), B(2 ; 0 ; 0), C(0 ; 2 ; 0), D(0 ; 0 ; 4). Calculer G = bar{(A,1),(B,1),(C,1),(D,1)}. Déterminer une normale à (ABC) et l’intersection des plans z=0 et x+y=1.','<p>G(1/2;1/2;1). AB⃗=(2;0;0), AC⃗=(0;2;0), n(0;0;1). Intersection <b>M(t;1−t;0)</b>, t réel.</p>')
])
def stats_graph():
    X=lambda x:42+47*x;Y=lambda y:250-33*y;body=''
    for x in range(1,7):body+=line(X(x),33,X(x),250,'#e2e8f0')+txt(X(x),266,x,'#334155')
    for y in range(1,7):body+=line(42,Y(y),324,Y(y),'#e2e8f0')+txt(31,Y(y)+4,y,'#334155')
    body+=line(42,25,42,250)+line(42,250,325,250)+line(X(0),Y(1.6),X(6),Y(6.4),'#0f766e')
    for x,y in [(1,2),(2,4),(3,3),(4,6),(5,5)]:body+=pt(X(x),Y(y),'#1e40af',5)
    gx,gy=X(3),Y(4);body+=f'<path d="M{gx-7} {gy}h14 m-7 -7v14" stroke="#b91c1c" stroke-width="2.5"/>'+txt(gx+10,gy-8,'G(3 ; 4)','#b91c1c','start')+txt(339,256,'x')+txt(31,20,'y')
    return svg('Nuage des couples ; point moyen et droite Y/X',body+txt(180,289,'y = 0,8x + 1,6','#0f766e'),300)
def hist_safe():
    body=line(38,20,38,192)+line(38,192,335,192)
    for i,(l,n) in enumerate([('[0 ; 10[',4),('[10 ; 20[',6),('[20 ; 30[',10)]):
        x=44+i*94;h=n*14;body+=f'<rect x="{x}" y="{192-h}" width="94" height="{h}" fill="{["#bfdbfe","#93c5fd","#60a5fa"][i]}" stroke="#1e40af"/>'+txt(x+47,192-h-5,n,'#1e40af')+txt(x+47,208,l,'#334155')
    return svg('Histogramme des effectifs',body+txt(190,230,'N = 20 ; moyenne estimée 18','#334155'))
c=S1[12];c['sections'][2]=(c['sections'][2][0],'<p>On remplace chaque classe par son centre pour estimer les paramètres. Pour la médiane, on interpole dans la classe contenant N/2 : estimation lorsque les valeurs individuelles sont inconnues.</p>'+fig(hist_safe(),'Rectangles contigus de même amplitude ; effectifs représentés par les hauteurs ici.'));c['exemples'][2]=(c['exemples'][2][0],c['exemples'][2][1].replace('moyenne =','moyenne estimée =').replace('médiane = 20','médiane estimée = 20'))
enrich(c,'30','15',[
 'Série double : nuage des couples, point moyen G(x̄;ȳ), covariance C = moyenne des produits − x̄ȳ.',
 'Y/X : y=ax+b, a=C/Vₓ, b=ȳ−a x̄, Vₓ&gt;0. X/Y : x=a′y+b′, a′=C/Vᵧ, Vᵧ&gt;0.',
 'r=C/(σₓσᵧ), si écarts types non nuls. −1≤r≤1, corrélation ne prouve pas causalité.'
],[[dt('Covariance'),hl('C=Σ(xᵢ−x̄)(yᵢ−ȳ)/n=Σxᵢyᵢ/n−x̄ȳ')],[dt('Y/X'),hl('a=C/Vₓ ; b=ȳ−a x̄')],[dt('X/Y'),hl('a′=C/Vᵧ ; b′=x̄−a′ȳ')],[dt('Corrélation'),hl('r=C/(σₓσᵧ)')]],[
 ('Série double : nuage, covariance, méthode de Mayer','<p>Placer les couples distincts (xᵢ;yᵢ), puis G(x̄;ȳ). Main levée : approximation. Mayer : classer selon x, séparer en deux groupes de tailles égales si nombre pair, joindre les deux points moyens si leurs abscisses sont distinctes. Exemple (1;2),(2;3),(3;5),(4;6) : G₁(1,5;2,5), G₂(3,5;5,5), pente 1,5 et ordonnée 0,25 : y=1,5x+0,25.</p>'),
 ('Régression par les moindres carrés','<p>Prévoir y connaissant x : minimiser la somme des carrés des écarts verticaux yᵢ−(axᵢ+b). Formules avec facteur 1/n. Pour prévoir x connaissant y, minimiser les écarts horizontaux. Les deux droites passent par G et ne sont généralement pas inverses.</p><p>Exemple (1;2),(2;4),(3;3),(4;6),(5;5) : x̄=3, ȳ=4, Vₓ=Vᵧ=2. Produits centrés 4,0,0,2,2 donc C=8/5=1,6. Y/X : y=0,8x+1,6. X/Y : x=0,8y−0,2. r=1,6/2=0,8.</p>'+fig(stats_graph(),'Couples fictifs bleus ; G rouge ; droite Y/X verte.')),
 ('Interpréter et extrapoler avec prudence','<p>r proche de ±1 traduit un alignement linéaire positif ou négatif marqué. r proche de 0 n’exclut pas une relation non linéaire. Pour x=2,5, ŷ=3,6 : interpolation. Pour x=8, ŷ=8 : extrapolation hors [1;5], donc fiabilité plus incertaine.</p>')
],[
 ('Pour les couples (1 ; 2), (2 ; 4), (3 ; 3), (4 ; 6), (5 ; 5), déterminer G, Vₓ et Vᵧ.','<p>x̄=3, ȳ=4. Vₓ=(4+1+0+1+4)/5=2. Vᵧ=(4+0+1+4+1)/5=2. <b>G(3;4)</b>.</p>'),
 ('Pour la même série, calculer Σxᵢyᵢ puis la covariance et la droite de régression y en x.','<p>Σxᵢyᵢ=2+8+9+24+25=68. C=68/5−3×4=1,6. a=0,8, b=1,6 : <b>y=0,8x+1,6</b>.</p>'),
 ('Déterminer la droite de régression x en y de la même série. Coïncide-t-elle avec l’inverse de la première ?','<p>a′=0,8, b′=−0,2. <b>x=0,8y−0,2</b>. Inverse de la première : x=1,25y−2, différent.</p>'),
 ('Calculer et interpréter le coefficient de corrélation. Peut-on déduire une causalité ?','<p>σₓ=σᵧ=√2, r=1,6/2=<b>0,8</b>. Liaison positive assez marquée, sans preuve de causalité.</p>'),
 ('Estimer y pour x = 3,5 puis x = 10 ; indiquer interpolation ou extrapolation.','<p>ŷ(3,5)=<b>4,4</b>, interpolation ; ŷ(10)=9,6, extrapolation plus incertaine.</p>'),
 ('Méthode de Mayer : couples (0 ; 1), (2 ; 2), (4 ; 5), (6 ; 7). Trouver la droite d’ajustement.','<p>G₁(1;1,5), G₂(5;6), pente 9/8, b=3/8. <b>y=(9/8)x+3/8</b>.</p>'),
 ('Un ensemble fictif de mesures donne Vₓ = 4, Vᵧ = 9 et C = −3. Calculer r ; interpréter le signe.','<p>r=−3/(2×3)=<b>−0,5</b> : liaison linéaire négative, ni parfaite ni nulle.</p>')
])
