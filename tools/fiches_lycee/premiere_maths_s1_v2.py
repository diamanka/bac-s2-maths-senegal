# -*- coding: utf-8 -*-
"""Deuxième lot Première S1 ; 69 exercices de la v1 préservés, 40 nouveaux.
Ajouts issus du référentiel 2006 et de PHARES 2025-26, exercices originaux."""
from copy import deepcopy
from .premiere_maths_s1 import S1 as BASE_S1, enrich, svg, line
from .modele import fig, dt, hl, txt, pt
S1=deepcopy(BASE_S1)
def feasible():
    X=lambda x:42+47*x;Y=lambda y:224-42*y
    b=line(42,20,42,224)+line(42,224,335,224)
    b+=f'<polygon points="{X(0)},{Y(0)} {X(3)},{Y(0)} {X(3)},{Y(2)} {X(1)},{Y(4)} {X(0)},{Y(4)}" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'
    b+=line(X(3),24,X(3),224,dash='d')+line(42,Y(4),326,Y(4),dash='d')+line(42,Y(5),X(5),224,dash='d')
    for x in range(1,6):b+=txt(X(x),243,x)
    for y in range(1,6):b+=txt(29,Y(y)+4,y)
    b+=pt(X(3),Y(2),'#b91c1c',5)+txt(X(3)+9,Y(2)-9,'(3 ; 2)','#b91c1c','start')
    return svg('Domaine des contraintes linéaires',b+txt(180,261,'Zone verte : solutions admissibles','#166534'),270)
c=S1[0];c['sections']=[(t,h.replace('>Δ < 0</text>','>Δ &lt; 0</text>')) for t,h in c['sections']]
enrich(c,'32–33','2–3',[
 'Avant de mettre une inéquation irrationnelle au carré, séparer les cas selon le signe de son membre de droite.',
 'Programmation linéaire : représenter les contraintes, trouver les sommets du domaine borné puis comparer l’objectif.'
],[[dt('Division euclidienne'),hl('P=DQ+R')+' ; deg R &lt; deg D ou R=0'],[dt('Équivalence'),hl('√A≤B')+' ⇔ A≥0, B≥0 et A≤B²'],[dt('Équivalence'),hl('√A≥B')+' ⇔ A≥0 et [B≤0 ou (B&gt;0 et A≥B²)]']],[
 ('Identification, systèmes et inéquations irrationnelles','<p>P=x³−2x²−x+2, P(1)=0. Écrire P=(x−1)(x²+ax+b), identifier : a−1=−2 donc a=−1 ; b−a=−1 donc b=−2. Ainsi P=(x−1)(x−2)(x+1). Dans Gauss, échanger des lignes si le pivot est nul ; remplacer une ligne par elle-même plus un multiple d’une autre, puis remonter et vérifier.</p><p>√(x+2)≥x : domaine x≥−2. Pour x≤0, vraie ; pour x&gt;0, carré : (x−2)(x+1)≤0. Solution [−2;2].</p>'),
 ('Programmation linéaire : modèle fictif','<p>x,y≥0, x+y≤5, x≤3, y≤4. Maximiser 3x+2y aux sommets : (0;0)→0 ; (3;0)→9 ; (3;2)→13 ; (1;4)→11 ; (0;4)→8. Maximum 13 pour (3;2). Si quantités entières, vérifier intégralité.</p>'+fig(feasible(),'Contraintes fictives ; maximum de l’objectif linéaire au sommet (3;2).'))
],[
 ('Factoriser P(x)=x³−4x²+x+6 sachant que 2 est racine.','<p>Horner (2) : 1,−2,−3, reste 0. P=(x−2)(x²−2x−3)=(x−2)(x−3)(x+1).</p>'),
 ('Résoudre √(x+1)=x−1.','<p>x≥1 ; x+1=(x−1)² ⇔ x(x−3)=0. Seul x=3 respecte le domaine et √4=2. <b>S={3}</b>.</p>'),
 ('Résoudre √(2x+3) ≤ x+1.','<p>x≥−1 implique 2x+3≥0. Au carré : x²≥2. Avec x≥−1, <b>S=[√2;+∞[</b>.</p>'),
 ('Résoudre par Gauss : x+y+z=6 ; 2x−y+z=3 ; 3x+y−z=2.','<p>L₂−2L₁ : −3y−z=−9. L₃−3L₁ : −2y−4z=−16. 4×première−seconde : −10y=−20 ; y=2, z=3, x=1. Les trois égalités sont vérifiées : <b>(1;2;3)</b>.</p>'),
 ('Pour les contraintes du polygone vert, maximiser 2x+4y.','<p>Aux sommets : 0,6,14,18,16. Maximum <b>18 en (1;4)</b>.</p>')
])
def mapping():
    b='<rect x="36" y="35" width="70" height="170" rx="28" fill="#dbeafe" stroke="#1d4ed8"/><rect x="244" y="35" width="70" height="170" rx="28" fill="#dcfce7" stroke="#15803d"/>'+txt(75,25,'E')+txt(280,25,'F')
    for i,(l,r) in enumerate(zip(['a','b','c'],['1','2','3'])):y=65+i*50;b+=txt(70,y+5,l,'#1e3a8a')+txt(279,y+5,r,'#166534')
    b+='<path d="M91 65H258 m-7 -4 l7 4 -7 4 M91 115L258 65 m-8 0 l8 0 -7 6 M91 165L258 115 m-7 -1 l7 1 -6 5" fill="none" stroke="#475569" stroke-width="2"/>'
    return svg('Application entre ensembles finis',b+txt(180,225,'1 a deux antécédents ; 3 n’en a aucun.','#334155'),248)
c=S1[1]
enrich(c,'32','4',[
 'Restriction à A⊂E : conserver les images sur A. Prolongement : application sur un ensemble contenant E et coïncidant avec f sur E.',
 'Sur des ensembles finis, une injection E→F impose card E≤card F ; une surjection impose card E≥card F.'
],[[dt('Restriction'),hl('f|A : A→F')+' ; x↦f(x)'],[dt('Prolongement'),hl('g|E=f')+' si E⊂Dg']],[
 ('Restriction, prolongement et diagrammes','<p>f(x)=x² sur [0;+∞[ est injective. La même expression sur ℝ est un prolongement g non injectif. Restreindre x² à ]−∞;0] vers [0;+∞[ donne la réciproque −√y. Pour des ensembles finis de même cardinal, injection ou surjection suffit à rendre une application bijective ; ce résultat ne se généralise pas automatiquement aux ensembles infinis.</p>'+fig(mapping(),'Non injective : a et b ont la même image ; non surjective : 3 n’a aucun antécédent.'))
],[
 ('Soit f : {a,b,c} → {1,2,3}, f(a)=1, f(b)=1, f(c)=2. Déterminer f(E), f⁻¹({1,3}), puis injection et surjection.','<p>f(E)={1,2}, f⁻¹({1,3})={a,b}. Ni injective ni surjective. L’image réciproque d’un ensemble existe même sans bijection.</p>'),
 ('Restreindre f(x)=x²−4 à ]−∞ ; 0] et choisir l’arrivée pour définir une bijection.','<p>Strictement décroissante, image [−4;+∞[. Réciproque : <b>f⁻¹(y)=−√(y+4)</b>, y≥−4.</p>'),
 ('Prolonger f(x)=2x−3 définie sur [0 ; 2] à ℝ, puis dire si le prolongement vers ℝ est bijectif.','<p>g(x)=2x−3 coïncide sur [0;2]. Pour tout y réel, antécédent unique x=(y+3)/2 : bijective.</p>'),
 ('Une application d’un ensemble de 5 éléments vers un ensemble de 3 éléments peut-elle être injective ? Peut-elle être surjective ?','<p>Injection impossible ; surjection possible, par exemple images 1,2,3,1,2.</p>'),
 ('f(x)=x+2, g(x)=3x sur ℝ. Calculer (g∘f)⁻¹ de deux façons.','<p>g∘f=3x+6, inverse (y−6)/3. Aussi f⁻¹∘g⁻¹(y)=y/3−2 ; identiques.</p>')
])
def arc():
    b='<circle cx="180" cy="120" r="85" fill="#fff" stroke="#94a3b8" stroke-dasharray="5 4"/><path d="M95 120A85 85 0 0 1 265 120" stroke="#15803d" stroke-width="4" fill="none"/><path d="M95 120H265 M180 35L95 120 M180 35L265 120" stroke="#1e40af" stroke-width="2" fill="none"/><path d="M170 45L180 55L190 45" stroke="#b91c1c" stroke-width="1.8" fill="none"/>'
    for x,y,n,dx,dy in [(95,120,'A',-13,9),(265,120,'B',13,9),(180,35,'M',0,-9),(180,120,'O',0,17)]:b+=pt(x,y,'#1e40af',4)+txt(x+dx,y+dy,n,'#1e40af')
    return svg('Arc capable d’un angle orienté π/2',b+txt(180,230,'Arc supérieur : angle orienté +π/2','#166534'))
c=S1[3];c['retenir'][1]+=' La tangente est définie si cos x≠0.'
enrich(c,'31','5–6',[
 'Angle orienté : (u,v)+(v,w) ≡ (u,w) modulo 2π, vecteurs non nuls.',
 'tan x=tan a ⇔ x=a+kπ, k entier, lorsque les tangentes existent.'
],[[dt('Tangente somme'),hl('tan(a+b)=(tan a+tan b)/(1−tan a tan b)')+' lorsque tout est défini'],[dt('Tangente différence'),hl('tan(a−b)=(tan a−tan b)/(1+tan a tan b)')+' lorsque tout est défini'],[dt('Tangente double'),hl('tan 2a=2tan a/(1−tan²a)')+' lorsque tout est défini']],[
 ('Angles inscrits et construction de l’arc capable','<p>Un angle inscrit intercepte un arc : sa mesure non orientée vaut la moitié de celle de l’arc ne contenant pas son sommet. Pour [AB], angle AMB=π/2 donne le cercle de diamètre AB privé de A et B. Pour l’angle orienté +π/2 modulo 2π, retenir le bon demi-cercle.</p>'+fig(arc(),'A à gauche et B à droite : le demi-cercle supérieur fournit (MA⃗;MB⃗)=π/2 modulo 2π.')+'<p>Pour 0&lt;θ&lt;π, tracer AB. Du même côté de AB, construire les demi-droites de A et B formant avec AB et BA un angle (π−θ)/2. Leur intersection M donne le triangle isocèle d’angle au sommet θ. Construire son cercle circonscrit et retenir l’arc AB contenant M, sans A ni B. Pour l’orientation, vérifier un point test.</p>'),
 ('Inéquations trigonométriques','<p>cos x≥1/2 : x∈[−π/3+2kπ;π/3+2kπ]. Pour tan x, exclure π/2+kπ et utiliser sa croissance sur chaque intervalle ]−π/2+kπ;π/2+kπ[. Pour ax, poser t=ax et diviser en tenant compte du signe de a.</p>')
],[
 ('Résoudre tan(2x)=√3 dans [0 ; π[.','<p>2x=π/3+kπ. <b>x∈{π/6;2π/3}</b>.</p>'),
 ('Résoudre cos x ≥ 1/2 dans [0 ; 2π[.','<p><b>[0;π/3]∪[5π/3;2π[</b>.</p>'),
 ('Résoudre sin(2x) ≤ 0 sur [0 ; π].','<p>2x∈[0;2π], sinus nul en 0,π,2π et négatif entre π et 2π. <b>{0}∪[π/2;π]</b>.</p>'),
 ('A(−1 ; 0), B(1 ; 0), M(0 ; 1). Vérifier que l’angle orienté (MA⃗ ; MB⃗) est π/2.','<p>MA⃗=(−1;−1), MB⃗=(1;−1), produit scalaire nul ; orientation directe car (−1)(−1)−(−1)(1)=2&gt;0. π/2 modulo 2π.</p>'),
 ('Calculer tan(π/12) à partir de π/4−π/6.','<p>(1−1/√3)/(1+1/√3)=(√3−1)/(√3+1)=<b>2−√3</b>.</p>')
])
def assoc():
    X=lambda x:180+50*x;Y=lambda y:142-50*y;b=line(24,142,336,142)+line(180,15,180,235)
    for x in [-2,-1,1,2]:b+=txt(X(x),157,x)
    for f,col,dash in [(lambda x:.5*x*x-1,'#1d4ed8','stroke-dasharray="5 4"'),(lambda x:abs(.5*x*x-1),'#b91c1c','')]:
        arr=[f'{X(-2.7+5.4*i/100):.1f},{Y(f(-2.7+5.4*i/100)):.1f}' for i in range(101)];b+=f'<path d="M{" L".join(arr)}" stroke="{col}" stroke-width="2.5" fill="none" {dash}/>'
    return svg('Fonction et valeur absolue',b+txt(180,246,'f pointillée ; |f| rouge','#334155'),265)
c=S1[4];c['retenir'][2]=c['retenir'][2].replace('f(x + T) = f(x).','T &gt; 0, domaine stable par translation de T et f(x+T)=f(x).')
enrich(c,'34–35','6–7',[
 'f(x−a) : translation horizontale de a ; f(x)+b, translation verticale de b.',
 '|f(x)| : réfléchir les parties négatives ; f(|x|) : reproduire la branche de droite par symétrie.'
],[[dt('Domaine g∘f'),hl('x∈Df et f(x)∈Dg')],[dt('Image réciproque'),hl('f⁻¹(J)={x∈Df : f(x)∈J}')]],[
 ('Fonctions associées et lecture graphique','<p>Pour f(x−a) translater de (a;0), pour f(x)+b de (0;b). Pour |f| garder les points au-dessus de Ox et réfléchir les autres. Pour f(|x|), le domaine est l’ensemble des x dont |x|∈Df ; la fonction est paire. Les intersections avec y=k donnent les antécédents de k.</p>'+fig(assoc(),'Exemple f(x)=x²/2−1 ; les parties négatives sont réfléchies pour |f|.')),
 ('Comparaison, bornes et composition','<p>Comparer f et g revient à étudier f−g. Un majorant peut ne pas être atteint : x sur ]0;1[ est majorée par 1 sans maximum. Deux fonctions monotones de même sens donnent une composée croissante ; de sens opposés, décroissante, en vérifiant les intervalles et les images intermédiaires.</p>')
],[
 ('Pour f(x)=x², comparer f et g(x)=2x sur ℝ.','<p>f−g=x(x−2), positif ou nul si x≤0 ou x≥2. f≥g sur ]−∞;0]∪[2;+∞[, f&lt;g sur ]0;2[.</p>'),
 ('Pour f(x)=x²/2−1, trouver les zéros de f et décrire la courbe de |f|.','<p>Zéros ±√2. Sur ]−√2;√2[, f&lt;0 : réfléchir cette partie par rapport à Ox ; ailleurs la courbe reste inchangée.</p>'),
 ('Soit g(x)=√(3−x²). Décomposer g et déterminer son domaine.','<p>u(x)=3−x², v(t)=√t ; g=v∘u. 3−x²≥0 : <b>D=[−√3;√3]</b>.</p>'),
 ('Pour f(x)=x² sur [−2 ; 3], déterminer f([−1 ; 2]) et f⁻¹([1 ; 4]) en respectant le domaine.','<p>f([−1;2])=[0;4]. 1≤|x|≤2 : <b>[−2;−1]∪[1;2]</b>.</p>'),
 ('La fonction f(x)=1/(1+x²) sur ℝ est-elle bornée ? Donne son maximum et indique si 0 est atteint.','<p>0&lt;f≤1 ; maximum 1 en 0. 0 minorant jamais atteint, donc aucun minimum.</p>')
])
def continuity():
    X=lambda x:60+65*x;Y=lambda y:210-43*y;b=line(24,210,336,210)+line(60,25,60,225)+line(X(0),Y(1),X(3.4),Y(4.4),'#0f766e')
    b+=f'<circle cx="{X(1)}" cy="{Y(2)}" r="5.5" fill="#fff" stroke="#b91c1c" stroke-width="2.5"/>'+line(X(1),Y(2)+8,X(1),210,dash='d')+line(60,Y(2),X(1)-8,Y(2),dash='d')+txt(X(1),226,'1')+txt(45,Y(2)+4,'2')+txt(220,154,'valeur à définir','#b91c1c')
    return svg('Trou dans la courbe et prolongement continu',b+txt(180,244,'limite en 1 = 2','#166534'))
c=S1[5];c['vocab'][3]='<b>Continuité</b> en a : f(a) existe et la limite de f en a égale f(a), avec limites latérales appropriées aux bornes.'
enrich(c,'35','9',[
 'En un point intérieur du domaine d’étude, limite ℓ si les limites latérales existent et égalent ℓ.',
 'Si f n’est pas définie en a mais admet une limite finie ℓ, définir le prolongement continu par f(a)=ℓ.'
],[[dt('Continuité à droite'),hl('lim_{x→a⁺} f(x)=f(a)')],[dt('Continuité à gauche'),hl('lim_{x→a⁻} f(x)=f(a)')]],[
 ('Continuité par morceaux et prolongement','<p>f(x)=(x²−1)/(x−1), x≠1 : f=x+1. Limite 2 en 1. Définir F(1)=2 et F=f ailleurs prolonge par continuité.</p>'+fig(continuity(),'Ajouter exactement le point (1;2).')+'<p>f=x+1 si x&lt;0, f=2+x si x≥0 : limites gauche 1 et droite 2. Continue à droite mais pas à gauche ni en 0.</p>'),
 ('Limites trigonométriques et valeurs intermédiaires','<p>En radians (sin x)/x→1 au voisinage de 0 ; sin(3x)/x→3. La continuité permet au moins un antécédent d’une valeur intermédiaire ; elle ne suffit pas à garantir l’unicité.</p>')
],[
 ('Calculer lim_{x→0} sin(4x)/(2x).','<p>2·sin(4x)/(4x)→<b>2</b>.</p>'),
 ('Prolonger par continuité f(x)=(x²−9)/(x−3) en 3.','<p>f=x+3 pour x≠3 ; limite 6, définir F(3)=6.</p>'),
 ('Soit f(x)=2x+1 pour x&lt;2, f(x)=x²+1 pour x≥2. Est-elle continue en 2 ?','<p>Limites gauche/droite 5 et f(2)=5 : continue.</p>'),
 ('Pour g(x)=x−√(x²+1), calculer la limite en +∞.','<p>g=−1/(x+√(x²+1))→<b>0</b> par valeurs négatives.</p>'),
 ('Montrer sans affirmer l’unicité que x³−4x+1=0 admet une racine dans ]0 ; 1[.','<p>Polynôme continu ; f(0)=1&gt;0, f(1)=−2&lt;0. TVI : au moins une racine ; ce raisonnement seul ne prouve pas l’unicité.</p>')
])
def cobweb():
    X=lambda x:47+105*x;Y=lambda y:220-105*y;b=line(30,220,336,220)+line(47,20,47,239)+line(X(0),Y(0),X(1.95),Y(1.95),dash='d')+line(X(0),Y(1),X(1.95),Y(1.975),'#0f766e')
    u=.5;arr=[(u,0)]
    for i in range(4):v=1+u/2;arr.extend([(u,v),(v,v)]);u=v
    b+='<path d="M'+' L'.join(f'{X(x):.1f},{Y(y):.1f}' for x,y in arr)+'" stroke="#b91c1c" stroke-width="2" fill="none"/>'
    return svg('Construction graphique d’une récurrence',b+txt(X(.5),238,'u₀','#b91c1c')+txt(255,35,'y = x')+txt(128,74,'f(x)=1+x/2','#0f766e')+txt(180,259,'Verticale vers f, horizontale vers y=x','#334155'),270)
c=S1[6];c['retenir'][-1]='qⁿ→0 si |q|&lt;1 ; q=1 donne une suite constante ; q=−1 oscille ; |q|&gt;1 diverge. Pour vₙ=v₀qⁿ, v₀=0 donne une suite constante.';c['sections'][2]=(c['sections'][2][0],c['sections'][2][1].replace('u_{n+1} = a u_n + b, on pose','u_{n+1} = a u_n + b avec a ≠ 1, on pose'))
enrich(c,'33–34','4–5',[
 'Suite récurrente : calculer uₙ₊₁=f(uₙ) en partant du terme initial. Conjecturer ne remplace pas une preuve.',
 'Suite croissante majorée ou décroissante minorée : convergence.'
],[[dt('Somme géométrique si q=1'),hl('N × premier terme')],[dt('Somme'),hl('1+q+…+qⁿ=(1−qⁿ⁺¹)/(1−q)')+' si q≠1']],[
 ('Représentation d’une récurrence','<p>u₀=1/2, uₙ₊₁=1+uₙ/2. Monter verticalement depuis u₀ jusqu’à la courbe de f, puis horizontalement jusqu’à y=x, recommencer. Termes 1/2,5/4,13/8,29/16,… ; le graphique suggère convergence vers 2, à prouver.</p>'+fig(cobweb(),'Quatre itérations de f(x)=1+x/2.')),
 ('Comparaison et limites de référence','<p>1/n, 1/√n (n≥1) tendent vers 0. Si 0≤uₙ≤1/n alors uₙ→0. Une suite périodique non constante telle (−1)ⁿ diverge. Si a=1 dans la récurrence affine, uₙ₊₁=uₙ+b est arithmétique.</p>')
],[
 ('On donne u₀=2 et uₙ₊₁=(uₙ+6)/2. Calculer u₁,u₂,u₃ puis conjecturer la limite.','<p>u₁=4,u₂=5,u₃=11/2. Conjecture : 6, sans preuve à ce stade.</p>'),
 ('Pour la même suite, montrer que uₙ&lt;6 et déterminer uₙ.','<p>2&lt;6. Si uₙ&lt;6 alors (uₙ+6)/2&lt;6. wₙ=uₙ−6, wₙ₊₁=wₙ/2, w₀=−4 ; <b>uₙ=6−4(1/2)ⁿ</b>→6.</p>'),
 ('Montrer par récurrence que 2ⁿ ≥ n+1 pour tout n≥0.','<p>n=0 : 1≥1. Si 2ⁿ≥n+1, 2ⁿ⁺¹≥2n+2≥n+2. Conclusion pour n≥0.</p>'),
 ('Calculer S = 5+10+20+…+160.','<p>Premier terme 5, raison 2. 160=5×2⁵ ; six termes, S=5(2⁶−1)=<b>315</b>.</p>'),
 ('Déterminer les limites ou la divergence de 1/√n, (−1)ⁿ et 4−3/n pour n≥1.','<p>0 ; divergence par alternance ; <b>4</b>.</p>')
])
def corner():
    X=lambda x:180+56*x;Y=lambda y:182-56*y;b=line(20,182,340,182)+line(180,20,180,218)+line(X(-2.6),Y(2.6),X(0),Y(0),'#1d4ed8')+line(X(0),Y(0),X(2.6),Y(2.6),'#1d4ed8')+pt(180,182,'#b91c1c',5)+txt(165,200,'O','#b91c1c')+txt(95,70,'pente −1','#1d4ed8')+txt(265,70,'pente +1','#1d4ed8')
    return svg('Demi-tangentes de la valeur absolue',b+txt(180,233,'Pas de tangente unique en O','#b91c1c'))
c=S1[8];c['vocab'][0]='<b>Dérivabilité</b> en a : le taux d’accroissement a une limite finie.'
enrich(c,'36–37','11–12',[
 'À un raccordement, examiner les taux gauche/droite ; deux nombres dérivés finis différents excluent la dérivabilité.',
 'Un point où f′ s’annule n’est pas nécessairement un extremum : étudier le signe de f′.'
],[[dt('Demi-tangente droite'),hl('f′d(a)=lim_{h→0⁺}(f(a+h)−f(a))/h')],[dt('Demi-tangente gauche'),hl('f′g(a)=lim_{h→0⁻}(f(a+h)−f(a))/h')]],[
 ('Dérivées latérales et valeur absolue','<p>f=|x| en 0 : taux |h|/h, à droite 1, à gauche −1. Continue mais non dérivable.</p>'+fig(corner(),'Deux demi-tangentes de pentes distinctes.')+'<p>Pour |g(x)| avec g dérivable et g(a)≠0, le signe de g est localement constant : dériver g ou −g. Si g(a)=0, étudier les deux taux. |x²|=x² est dérivable en 0.</p>'),
 ('Approximation affine et extrema','<p>f(a+h)≈f(a)+h f′(a) pour h petit. √(4,04)≈2+0,04/4=2,01, pas une égalité. f(x)=x³ : f′(0)=0 mais fonction strictement croissante, pas d’extremum local en 0.</p>')
],[
 ('Calculer par la définition le nombre dérivé de f(x)=x²+1 en a=−2.','<p>Taux ((−2+h)²+1−5)/h=−4+h→<b>−4</b>.</p>'),
 ('Étudier la dérivabilité en 1 de f(x)=|x−1|.','<p>f(1)=0, taux |h|/h. Limite gauche −1, droite 1, donc non dérivable.</p>'),
 ('Dériver f(x)=√(3x+1) et préciser l’intervalle de dérivabilité.','<p>D=[−1/3;+∞[ ; dérivable sur ]−1/3;+∞[, f′=<b>3/(2√(3x+1))</b>. Taux à droite du bord→+∞, pas de dérivée finie.</p>'),
 ('Étudier les variations de f(x)=x³−6x²+9x.','<p>f′=3(x−1)(x−3) ; positive avant 1 et après 3, négative entre 1 et 3. Maximum local f(1)=4 ; minimum local f(3)=0.</p>'),
 ('Avec f(x)=1/x, donner une approximation affine de f(2,02).','<p>f(2)=1/2, f′(2)=−1/4. f(2,02)≈1/2−0,02/4=<b>0,495</b>.</p>')
])
def venn():
    b='<rect x="20" y="19" width="320" height="185" fill="#f8fafc" stroke="#64748b" rx="10"/><circle cx="131" cy="111" r="72" fill="#bfdbfe" fill-opacity=".72" stroke="#1e40af" stroke-width="2"/><circle cx="229" cy="111" r="72" fill="#bbf7d0" fill-opacity=".66" stroke="#15803d" stroke-width="2"/>'
    b+=txt(106,45,'A','#1e40af')+txt(255,45,'B','#166534')+txt(91,116,'12','#1e40af')+txt(180,116,'6')+txt(269,116,'8','#166534')+txt(312,192,'4')
    return svg('Dénombrement de deux ensembles',b+txt(180,225,'A ∪ B : 26 ; univers : 30','#334155'),235)
c=S1[10];c['retenir'][0]=c['retenir'][0].replace('p choix successifs indépendants','p choix successifs dont le nombre de possibilités à chaque étape est fixé')
enrich(c,'29','8',[
 'Card(A∪B)=card A+card B−card(A∩B). Dans E fini, card(E∖A)=card E−card A.',
 'Pour E de p éléments, F de n éléments, nᵖ applications E→F ; les injections sont les arrangements de p parmi n (0 si p&gt;n).'
],[[dt('Réunion'),hl('card(A∪B)=card A+card B−card(A∩B)')],[dt('Applications'),hl('nᵖ')],[dt('Bijections entre deux ensembles à n éléments'),hl('n!')]],[
 ('Cardinal, réunion, complémentaire et tableau','<p>30 élèves fictifs, 18 pratiquent A, 14 B, 6 les deux. A seul 12, B seul 8, réunion 26, aucun 4. Les quatre catégories sont disjointes. Un tableau à double entrée fonctionne de la même façon : lignes A oui/non et colonnes B oui/non.</p>'+fig(venn(),'Effectifs fictifs ; compter une seule fois l’intersection.')),
 ('Applications, injections, bijections','<p>Application E→F : liste ordonnée de p images parmi n, répétitions autorisées, nᵖ. Injection : n(n−1)…(n−p+1) si p≤n. Bijections entre ensembles de même taille n : n!. Ces modèles diffèrent du choix non ordonné d’un sous-ensemble.</p>')
],[
 ('Dans un groupe de 30, card A=18, card B=14, card(A∩B)=6. Calculer card(A∪B) et le nombre dans aucun.','<p>18+14−6=26 ; aucun 30−26=4. <b>26 et 4</b>.</p>'),
 ('On affecte 3 élèves distincts à 4 ateliers, plusieurs élèves peuvent choisir le même. Combien d’affectations ? Et si les ateliers doivent être différents ?','<p>4³=64 ; injections 4×3×2=24. <b>64 et 24</b>.</p>'),
 ('Combien de bijections entre deux ensembles à cinq éléments ?','<p>5!=<b>120</b>.</p>'),
 ('Un ensemble E contient 6 éléments. Combien de sous-ensembles, et combien contiennent exactement 2 éléments ?','<p>2⁶=64 ; C(6;2)=15.</p>'),
 ('Un comité de 4 élèves est choisi parmi 6 filles et 5 garçons. Combien contiennent exactement deux filles ?','<p>C(6;2)×C(5;2)=15×10=<b>150</b>.</p>')
])

# 31 décembre 2026 : approfondissement de quatre chapitres, sans remplacer les anciens exercices.
from math import sqrt as _sqrt, cos as _cos, sin as _sin, pi as _pi
from .modele import courbe, axes

_REF = 'https://www.examens-concours.net/curricula/SEN-Maths-1er-S1-et-S3.pdf'
_BAC = 'https://officedubac.sn/wp-content/uploads/2025/02/EPREUVE-MATH-S1S3.pdf'

def _plus(c, ref, points, forms, section, examples, exercises, bac=''):
    c['source'] += (f' Approfondissement : <a href="{_REF}#page={ref}">référentiel national 2006, p. {22+ref}</a> ; '
                    'nouveaux exemples et exercices originaux, non officiels.')
    if bac:
        c['source'] += (f' Pour aller plus loin en Terminale : <a href="{_BAC}">Bac 2023 S1–S1A–S3, premier groupe (2023GS21NA0124)</a>, {bac}. '
                        'Les notions de logarithme sont réservées à la Terminale ; ce rapprochement ne change pas le programme de Première.')
    c['retenir'].extend(points); c['formules'].extend(forms)
    c['sections'].append(section); c['exemples'].extend(examples); c['exercices'].extend(exercises)
    c['sous']=c['sous'].rsplit(' · ',1)[0]+f' · {len(c["exercices"])} exercices corrigés'


def _radicals():
    X=lambda x:40+41*x; Y=lambda y:191-29*y
    b=axes(X(0),Y(0),30,335,15,202)
    for i in range(0,8):
        b+=line(X(i),Y(0),X(i),Y(0)+4)+txt(X(i),Y(0)+19,i,'#475569')
    for i in range(1,6):
        b+=line(X(0)-4,Y(i),X(0),Y(i))+txt(X(0)-10,Y(i)+4,i,'#475569')
    b+=courbe(lambda x:_sqrt(x+3)+_sqrt(x-1),1,7,X(0),Y(0),41,29,100,'#1d4ed8',2.8)
    b+=line(X(0),Y(4),X(7),Y(4),'#b91c1c','d')+line(X(13/4),Y(0),X(13/4),Y(4),'#64748b','d')
    b+=pt(X(13/4),Y(4),'#b91c1c',4)+txt(X(13/4)+7,Y(4)-18,'(13/4 ; 4)','#b91c1c','start')
    b+=txt(309,Y(4)+17,'y = 4','#b91c1c')+txt(330,206,'x')+txt(38,13,'y')
    return svg('Courbe de la somme des deux racines et droite horizontale',b+txt(180,233,'Bleu : somme des racines ; rouge : y=4','#334155'),245)

c=S1[0]
_plus(c,10,[
    '<b>Équation à deux radicaux :</b> vérifier les deux radicandes, isoler un radical et garder les conditions de signe à chaque élévation au carré.',
    '<b>Somme-produit :</b> deux nombres de somme S et de produit P vérifient X²−SX+P=0 ; les conditions du problème permettent d’écarter les valeurs inadmissibles.'
],[[dt('Deux radicaux'),hl('√A+√B=k')+' implique A≥0, B≥0 et k≥0.']],
 ('Équations avec deux radicaux et calculs de dimensions',
  '<p>Pour deux racines carrées, la mise au carré ne suffit pas : conserver les contraintes sur les expressions isolées. Les radicaux sont non négatifs. Pour résoudre √(x+3)+√(x−1)=4, on travaille sur [1 ; +∞[. Après un premier carré, isoler la racine du produit ; son membre de droite doit rester positif ou nul. La courbe croissante confirme qu’il y a au plus une solution.</p>'+fig(_radicals(),'L’intersection de la courbe croissante et de y=4 donne x=13/4. Les deux racines sont bien définies.')+'<p>Lorsque deux dimensions sont inconnues, le périmètre donne leur somme et l’aire leur produit. Avant d’accepter les racines, vérifier qu’elles sont strictement positives, puis réinterpréter les unités.</p>'),
 [('Exemple : isoler le radical avant le second carré','<p>√(x+3)+√(x−1)=4, x≥1. Le premier carré donne 2x+2+2√((x+3)(x−1))=16, soit √((x+3)(x−1))=7−x. Il faut donc x≤7. Un second carré donne x²+2x−3=(7−x)², d’où 16x=52 et x=13/4. Contrôle : √(25/4)+√(9/4)=5/2+3/2=4. <b>S = {13/4}</b>.</p>')],
 [('Résoudre dans ℝ : √(x+5)+√(x−3)=6. Justifier les solutions après les carrés.',
   '<p>Domaine x≥3. Carré : 2x+2+2√((x+5)(x−3))=36, donc √((x+5)(x−3))=17−x, ce qui impose x≤17. Second carré : x²+2x−15=(17−x)², donc 36x=304, x=76/9. Contrôle : x+5=121/9, x−3=49/9, somme 11/3+7/3=6. <b>S={76/9}</b>.</p>'),
  ('Un jardin rectangulaire fictif possède un périmètre de 34 m et une aire de 60 m². Calculer ses dimensions par la somme et le produit.',
   '<p>Longueur L et largeur l strictement positives : L+l=17 et Ll=60. Les deux nombres sont les racines de X²−17X+60=0, soit (X−5)(X−12)=0. <b>Largeur 5 m, longueur 12 m</b>. Vérification : 2×17=34 m et 5×12=60 m².</p>')])


def _restricted():
    X=lambda x:56+60*x;Y=lambda y:213-43*y
    b=axes(X(0),Y(0),40,330,24,226)
    for x in range(5): b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+19,x)
    for y in range(1,5):b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-13,Y(y)+4,y)
    b+=line(X(0),Y(2),X(2),Y(0),'#b45309','d')+line(X(2),Y(0),X(4),Y(2),'#1d4ed8')
    for x in (0,2,4):b+=pt(X(x),Y(abs(x-2)),'#1d4ed8' if x>=2 else '#b45309',4)
    b+=line(X(0),Y(1),X(4),Y(1),'#64748b','d')+pt(X(1),Y(1),'#b45309',4)+pt(X(3),Y(1),'#1d4ed8',4)
    b+=txt(X(1),Y(1)-8,'1','#b45309')+txt(X(3),Y(1)-8,'3','#1d4ed8')+txt(331,227,'x')+txt(47,20,'y')
    return svg('Deux branches de la valeur absolue, une seule pour la restriction',b+txt(180,253,'Branche bleue : bijection [2 ; 4] → [0 ; 2]','#1d4ed8'),265)

c=S1[1]
_plus(c,10,[
    '<b>Ensemble d’arrivée :</b> une même formule et un même départ peuvent donner des applications différentes selon l’arrivée choisie.',
    '<b>Réciproque :</b> fixer le domaine et l’arrivée avant de résoudre y=f(x). Une restriction peut supprimer les antécédents multiples.'
],[[dt('Composée avec domaines'),hl('D(g∘f) = {x∈D(f) : f(x)∈D(g)}')]],
 ('Choix de la branche et composition avec domaine',
  '<p>Sur [0 ; 4], f(x)=|x−2| atteint [0 ; 2]. Si l’arrivée est [0 ; 4], elle n’est ni surjective (3 n’est pas atteint), ni injective (1 et 3 ont la même image 1). Restreinte à [2 ; 4] vers [0 ; 2], elle devient bijective : f(x)=x−2 et f⁻¹(y)=y+2.</p>'+fig(_restricted(),'La droite horizontale y=1 coupe les deux branches ; garder la branche bleue fournit un seul antécédent.')+'<p>Une composée exige de vérifier deux domaines successivement : la première fonction doit exister au point x, puis son image doit appartenir au domaine de la seconde.</p>'),
 [('Exemple : inverse d’une racine carrée','<p>f : [−2 ; +∞[ → [0 ; +∞[, f(x)=√(x+2). Pour tout y≥0, y=√(x+2) équivaut à x=y²−2, unique et ≥−2. Ainsi f est bijective et <span class="hl">f⁻¹(y)=y²−2</span> pour y≥0. Contrôle dans les deux sens : f⁻¹(f(x))=x et f(f⁻¹(y))=√(y²)=y car y≥0.</p>')],
 [('Soit f : [0 ; 6] → [0 ; 6], f(x)=|x−3|. Justifier que f n’est ni injective ni surjective, puis choisir une restriction et une arrivée qui la rendent bijective.',
   '<p>f(2)=f(4)=1, donc non injective. f([0;6])=[0;3], donc 4 n’est pas atteint. Restriction [3;6] vers [0;3] : f(x)=x−3 strictement croissante ; tout y∈[0;3] correspond à x=y+3∈[3;6]. <b>f⁻¹(y)=y+3</b>.</p>'),
  ('On définit f(x)=√(x+1) et g(t)=1/(t−2) sur leurs domaines naturels. Déterminer le domaine et l’expression de g∘f.',
   '<p>Il faut x≥−1, puis √(x+1)≠2, ce qui équivaut à x≠3 sur ce domaine. <b>D=[−1;3[ ∪ ]3;+∞[</b>. (g∘f)(x)=1/(√(x+1)−2). Vérifier que x=−1 est admis et que 3 est exclu.</p>')],
 'problème A.3(b–c) et B.4 (bijection, réciproque et symétrie des courbes)')


def _cos_band():
    cx,cy,r=180,122,85; xx=lambda t:cx+r*_cos(t); yy=lambda t:cy-r*_sin(t)
    b=f'<rect x="{cx-r/2}" y="{cy-r}" width="{r}" height="{2*r}" fill="#dcfce7"/>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#64748b" stroke-width="2"/>'
    b+=axes(cx,cy,70,291,22,222)+line(cx-r/2,cy-r,cx-r/2,cy+r,'#15803d','d')+line(cx+r/2,cy-r,cx+r/2,cy+r,'#15803d','d')
    for a,d in [(_pi/3,2*_pi/3),(4*_pi/3,5*_pi/3)]:
        pts=[(xx(a+(d-a)*i/40),yy(a+(d-a)*i/40)) for i in range(41)]
        b+='<path d="M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'" fill="none" stroke="#15803d" stroke-width="5"/>'
        for t in (a,d):b+=pt(xx(t),yy(t),'#166534',4)
    b+=txt(231,39,'π/3','#166534')+txt(124,39,'2π/3','#166534')+txt(124,216,'4π/3','#166534')+txt(232,216,'5π/3','#166534')
    b+=txt(137,cy+18,'−1/2')+txt(223,cy+18,'1/2')+txt(304,cy+3,'cos t')
    return svg('Deux arcs de −1/2 à 1/2 pour le cosinus',b+txt(180,249,'Arcs verts : |cos t|≤1/2','#166534'),260)

c=S1[3]
_plus(c,9,[
    '<b>Changement de variable :</b> pour une équation ou inéquation en cos(ax), sin(ax) ou tan(ax), transformer l’intervalle en premier, puis revenir à x.',
    '<b>Transformation somme-produit :</b> soustraire ou additionner les formules d’addition pour factoriser deux sinus ou deux cosinus.'
],[[dt('Produit en somme'),hl('2sin a cos b = sin(a+b)+sin(a−b)')],[dt('Somme en produit'),hl('sin p−sin q = 2cos((p+q)/2) sin((p−q)/2)')]],
 ('Inéquation à argument multiple et factorisation trigonométrique',
  '<p>Sur le cercle, le cosinus est l’abscisse. Ainsi |cos t|≤1/2 signifie −1/2≤cos t≤1/2 : on conserve deux arcs, et pas un seul. Si t=2x et x∈[0;π], alors t∈[0;2π]. Lire les deux intervalles sur le cercle puis diviser toutes leurs bornes par 2.</p>'+fig(_cos_band(),'Les extrémités sont incluses ; le cosinus appartient à [−1/2 ; 1/2] sur chacun des deux arcs.')+'<p>Les formules d’addition donnent aussi les factorisations : en calculant sin(a+b)+sin(a−b), les termes cos a sin b s’annulent. Pour résoudre une équation, chercher un produit nul avant d’utiliser les solutions modulo 2π ou π.</p>'),
 [('Exemple : deux arcs et argument 2x','<p>|cos 2x|≤1/2 sur [0;π]. Poser t=2x, t∈[0;2π]. Le cercle donne t∈[π/3;2π/3]∪[4π/3;5π/3]. Donc <b>x∈[π/6;π/3]∪[2π/3;5π/6]</b>. Contrôle : x=π/4 vérifie cos(π/2)=0 ; x=π/2 ne convient pas, car |cos π|=1.</p>')],
 [('Résoudre |cos 3x|≤1/2 sur [0 ; 2π/3].',
   '<p>t=3x∈[0;2π]. Les deux arcs donnent t∈[π/3;2π/3]∪[4π/3;5π/3]. En divisant chaque borne par 3 : <b>S=[π/9;2π/9]∪[4π/9;5π/9]</b>.</p>'),
  ('Factoriser sin 3x−sin x, puis résoudre sin 3x=sin x dans [0 ; π].',
   '<p>sin 3x−sin x=2cos(2x)sin x. Donc sin x=0 ou cos 2x=0. Sur [0;π], le premier cas donne 0 et π ; 2x∈[0;2π], donc le second cas donne π/4 et 3π/4. <b>S={0;π/4;3π/4;π}</b>.</p>')])


def _absolute_graph():
    X=lambda x:180+42*x;Y=lambda y:165-32*y
    b=axes(X(0),Y(0),32,329,20,211)
    for x in range(-3,4):b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+16,x,'#475569')
    for y in [-1,1,2,3,4]:b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-12,Y(y)+4,y,'#475569')
    b+=courbe(lambda x:abs(x-1),-3,3,X(0),Y(0),42,32,120,'#1d4ed8',3)
    b+=courbe(lambda x:abs(x)-1,-3,3,X(0),Y(0),42,32,120,'#b91c1c',2).replace('<path ','<path stroke-dasharray="5 3" ',1)
    b+=pt(X(1),Y(0),'#1d4ed8',4)+pt(X(0),Y(-1),'#b91c1c',4)
    b+=txt(X(1)+22,Y(0)-10,'(1;0)','#1d4ed8')+txt(X(0)+28,Y(-1)+6,'(0;−1)','#b91c1c')+txt(338,179,'x')+txt(180,16,'y')
    return svg('Comparaison de deux fonctions associées',b+line(27,228,48,228,'#1d4ed8')+txt(53,233,'|f(x)|','#1d4ed8','start')+line(183,228,204,228,'#b91c1c','d')+txt(210,233,'f(|x|)','#b91c1c','start'),245)

c=S1[4]
_plus(c,12,[
    '<b>Fonctions associées :</b> |f| change le signe des ordonnées négatives ; f(|x|) recopie la partie droite de la courbe en miroir.',
    '<b>Symétrie centrale :</b> vérifier la stabilité du domaine par x↦2a−x puis l’égalité f(2a−x)+f(x)=2b.'
],[[dt('Domaine transformé'),hl('D(f(|x|))={x : |x|∈D(f)}')]],
 ('Distinguer valeur absolue de l’image et valeur absolue de l’antécédent',
  '<p>Pour f(x)=x−1, |f(x)|=|x−1| a pour sommet (1;0). En revanche f(|x|)=|x|−1 a pour sommet (0;−1) et est paire. Sur x≥1 les courbes coïncident ; sur x&lt;0 et sur 0≤x&lt;1, elles ne sont généralement pas égales. Il faut appliquer les transformations dans le bon ordre et ne jamais confondre une symétrie par rapport à Ox avec une symétrie par rapport à Oy.</p>'+fig(_absolute_graph(),'Les deux courbes ont des sommets distincts ; à x=−2, les ordonnées sont 3 et 1.')+'<p>Pour la symétrie centrale I(a;b), au point M(x;f(x)) doit correspondre M′(2a−x;2b−f(x)). Vérifier d’abord que 2a−x appartient au domaine, puis comparer les ordonnées.</p>'),
 [('Exemple : centre d’une courbe homographique','<p>f(x)=2+1/(x−1) sur ℝ∖{1}. Le domaine est stable par x↦2−x. Pour x≠1, f(2−x)=2+1/(1−x)=2−1/(x−1). Donc f(2−x)+f(x)=4. <b>I(1;2) est centre de symétrie</b>. La relation compare deux points de la courbe, même si I n’appartient pas à celle-ci.</p>')],
 [('Soit h(x)=−1+3/(x+2). Déterminer son domaine et justifier que I(−2;−1) est un centre de symétrie de sa courbe.',
   '<p>D=ℝ∖{−2}, stable par x↦−4−x. h(−4−x)=−1−3/(x+2), donc h(−4−x)+h(x)=−2=2(−1). <b>I(−2;−1)</b> est bien un centre de symétrie.</p>'),
  ('Soit u(x)=√(4−(x−1)²). Déterminer son domaine, son maximum et le domaine de v(x)=u(|x|).',
   '<p>Il faut (x−1)²≤4, donc −1≤x≤3. Le radicande est maximal pour x=1 et vaut 4, d’où <b>maximum 2</b>. Pour v, il faut |x|∈[−1;3], c’est-à-dire |x|≤3, donc <b>D(v)=[−3;3]</b>. La fonction v est paire.</p>')],
 'problème A.1–2 (domaine et parité) et B.4 (symétries)')

# 31 décembre 2026 : deuxième approfondissement des chapitres S1 restés à huit activités.
def _continuity_point():
    X=lambda x:70+73*x;Y=lambda y:192-55*y
    b=axes(X(0),Y(0),35,325,20,210)
    for x in range(4):b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+18,x)
    for y in range(1,4):b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-12,Y(y)+4,y)
    b+=line(X(-.45),Y(.55),X(1),Y(2),'#1d4ed8')+line(X(1),Y(2),X(3),Y(0),'#1d4ed8')
    b+=f'<circle cx="{X(1)}" cy="{Y(2)}" r="5" fill="white" stroke="#1d4ed8" stroke-width="2.5"/>'
    b+=pt(X(1),Y(0),'#b91c1c',4)+line(X(1),Y(0)+7,X(1),Y(2)+7,'#64748b','d')
    return svg('Limites égales mais valeur différente',b+txt(X(1)+13,Y(2)-10,'limite 2','#1d4ed8','start')+txt(X(1)+15,Y(0)-10,'f(1)=0','#b91c1c','start')+txt(338,Y(0)+12,'x')+txt(62,18,'y')+txt(180,237,'Cercle vide : valeur non prise','#334155'),247)

c=S1[5]
_plus(c,13,[
    '<b>Limite et valeur :</b> la limite en a peut exister même lorsque la valeur f(a) est différente ou inexistante.',
    '<b>Limites latérales :</b> calculer à gauche et à droite séparément ; si elles sont différentes, il n’y a pas de limite bilatérale.'
],[[dt('Quotient trigonométrique'),hl('sin(ax)/sin(bx) → a/b')+' quand x→0, angles en radians, b≠0.']],
 ('Lire une discontinuité et choisir un paramètre',
  '<p>La continuité en a exige trois informations : une valeur f(a) définie et deux limites latérales finies égales à cette valeur. On peut disposer de deux limites identiques sans être continu. Exemple : f(x)=x+1 pour x&lt;1, f(x)=3−x pour x&gt;1 et f(1)=0. Les deux branches tendent vers 2 mais f(1)=0 ; changer la valeur à 2 donnerait une fonction continue.</p>'+fig(_continuity_point(),'La limite 2 existe au point d’abscisse 1, mais le seul point plein a pour ordonnée 0.')+'<p>Lorsque la formule contient un paramètre, calculer d’abord les limites latérales et imposer leur égalité à la valeur au point. Pour un quotient de sinus près de 0, utiliser une fois la limite sin t/t=1 pour chaque argument.</p>'),
 [('Exemple : quotient de deux sinus','<p>Pour x voisin de 0, x≠0 : sin(3x)/sin(5x) = (3/5) × (sin(3x)/(3x)) ÷ (sin(5x)/(5x)). Chaque rapport entre parenthèses tend vers 1. La limite est <b>3/5</b>, même si le quotient initial n’est pas défini en 0.</p>')],
 [('Déterminer les limites à gauche et à droite en 2 de f(x)=1/(x−2). La limite bilatérale existe-t-elle ?',
   '<p>Pour x&lt;2, le dénominateur est négatif et tend vers 0 : f(x)→−∞. Pour x&gt;2, il est positif et tend vers 0 : f(x)→+∞. <b>Les limites latérales sont différentes ; aucune limite bilatérale</b>. La droite x=2 est une asymptote verticale.</p>'),
  ('Soit g(x)=(x²−4)/(x−2) pour x&lt;2 et g(x)=ax−1 pour x≥2. Déterminer a pour que g soit continue en 2.',
   '<p>À gauche, simplifier g(x)=x+2, donc la limite vaut 4. À droite, g(x)→2a−1, valeur aussi prise en 2. Continuité ⇔ 2a−1=4, donc <b>a=5/2</b>. Avec cette valeur, les deux expressions sont continues sur leurs intervalles et se raccordent en 2.</p>')],
 'problème A.2(b) (limites aux bornes d’un domaine)')


def _negative_sequence():
    X=lambda n:50+46*n;Y=lambda y:139-24*y
    b=axes(X(0),Y(0),35,335,15,211)
    for n in range(7):b+=line(X(n),Y(0),X(n),Y(0)+5)+txt(X(n),216,n)
    for y in [-2,1,2,3,4]:b+=line(X(0)-5,Y(y),X(0),Y(y))+txt(X(0)-13,Y(y)+4,y)
    for n in range(7):
        u=4*(-.5)**n;b+=line(X(n),Y(0),X(n),Y(u),'#94a3b8','d')+pt(X(n),Y(u),'#1d4ed8' if u>=0 else '#b91c1c',4)
    b+=txt(338,216,'n')+txt(50,15,'uₙ')
    return svg('Suite géométrique de raison négative',b+txt(180,233,'4 ; −2 ; 1 ; −1/2 ; … → 0','#334155'),245)

c=S1[6]
_plus(c,11,[
    '<b>Raison négative :</b> une suite géométrique non nulle de raison q&lt;0 alterne de signe ; si |q|&lt;1 elle converge vers 0 malgré l’absence de monotonie.',
    '<b>Somme à indices décalés :</b> du terme uₚ au terme u_q inclus, compter q−p+1 termes avant d’appliquer la formule.'
],[[dt('Terme général'),hl('uₙ=uₚrⁿ⁻ᵖ')+' pour suite géométrique, n≥p.'],[dt('Somme décalée'),hl('S=uₚ(1−rᴺ)/(1−r)')+' avec N nombre de termes, r≠1.']],
 ('Convergence sans monotonie et somme commençant après u₀',
  '<p>Une suite croissante majorée converge, mais une suite convergente n’est pas nécessairement monotone. Pour uₙ=4(−1/2)ⁿ, les signes alternent et |uₙ|=4(1/2)ⁿ→0. Les points se rapprochent de l’axe des abscisses, en passant successivement au-dessus et au-dessous.</p>'+fig(_negative_sequence(),'Les points sont discrets : aucune courbe continue n’est nécessaire entre les indices entiers.')+'<p>Pour une somme géométrique commençant à uₚ, factoriser le premier terme uₚ et compter N termes : 1+r+…+rᴺ⁻¹. Si r=1, la somme vaut seulement Nuₚ.</p>'),
 [('Exemple : somme sur plusieurs rangs','<p>uₙ=3×2ⁿ. Calculer u₃+u₄+u₅+u₆ : premier terme 24, N=6−3+1=4. S=24(2⁴−1)=<b>360</b>. Contrôle direct : 24+48+96+192=360.</p>')],
 [('On pose vₙ=6(−1/3)ⁿ pour n≥0. Calculer v₀,v₁,v₂,v₃, dire si la suite est monotone et déterminer sa limite.',
   '<p>v₀=6, v₁=−2, v₂=2/3, v₃=−2/9. Elle diminue puis augmente : non monotone. Comme |vₙ|=6(1/3)ⁿ→0, <b>vₙ→0</b>.</p>'),
  ('Une suite géométrique wₙ=5×3ⁿ est définie pour n≥0. Calculer w₂+w₃+w₄ sans oublier les bornes.',
   '<p>Premier terme w₂=45, raison 3, N=4−2+1=3. S=45(1+3+9)=<b>585</b>. Vérification : 45+135+405=585.</p>')])


def _area_optimum():
    X=lambda x:46+11.5*x;Y=lambda y:193-.49*y
    b=axes(X(0),Y(0),31,335,30,208)
    for x in [0,6,12,18,24]:b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+18,x)
    for y in [0,100,200,288]:b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-15,Y(y)+4,y)
    b+=courbe(lambda x:x*(48-2*x),0,24,X(0),Y(0),11.5,.49,100,'#1d4ed8',3)
    b+=line(X(12),Y(0),X(12),Y(288),'#b91c1c','d')+line(X(0),Y(288),X(12),Y(288),'#b91c1c','d')+pt(X(12),Y(288),'#b91c1c',4)
    b+=txt(158,Y(288)-12,'maximum 288 m²','#b91c1c')+txt(68,20,'A (m²)')+txt(310,222,'x (m)')
    return svg('Aire en fonction de la largeur fictive',b+txt(180,245,'Maximum atteint pour x=12 m','#334155'),255)

c=S1[8]
_plus(c,14,[
    '<b>Optimisation :</b> définir la variable et son intervalle admissible avant de dériver ; contrôler les bornes et les extrema intérieurs.',
    '<b>Composition affine :</b> si h(x)=f(ax+b), alors h′(x)=a f′(ax+b) sur son domaine de dérivabilité.'
],[[dt('Dérivée trigonométrique'),hl('(cos(ax+b))′=−a sin(ax+b)')+' ; angles en radians.']],
 ('De la dérivée à un maximum dans une situation concrète',
  '<p>Pour clôturer un jardin fictif rectangulaire le long d’un mur (trois côtés à clôturer), on dispose de 48 m de clôture. Si x est la largeur perpendiculaire au mur, la longueur vaut 48−2x. Le modèle d’aire A(x)=x(48−2x) s’étudie sur [0;24] (les bornes représentent une aire nulle, pas un vrai jardin). A′(x)=48−4x s’annule en 12, positive avant et négative après : l’aire maximale vaut 288 m².</p>'+fig(_area_optimum(),'Aire de 288 m² au sommet de la parabole ; la largeur correspondante est de 12 m.')+'<p>Dans un calcul de tangente, déterminer d’abord l’ordonnée et le nombre dérivé au point choisi. La règle de la chaîne avec une fonction affine impose le facteur a : dériver cos(ax+b) sans ce facteur donne une pente fausse.</p>'),
 [('Exemple : tangente à une courbe trigonométrique','<p>f(x)=cos(2x) et a=π/6. f(a)=cos(π/3)=1/2, f′(x)=−2sin(2x), donc f′(a)=−√3. L’équation de la tangente est <b>y=1/2−√3(x−π/6)</b>. Elle passe bien par (π/6;1/2).</p>')],
 [('Un autre jardin fictif doit être fermé sur trois côtés avec 60 m de clôture ; un mur constitue le quatrième côté. Trouver les dimensions maximisant l’aire.',
   '<p>x∈[0;30], longueur 60−2x ; A(x)=60x−2x². A′(x)=60−4x s’annule pour x=15 et change de signe de + à −. L’aire vaut 0 aux extrémités, 450 m² au maximum. <b>Largeur 15 m, longueur 30 m, aire 450 m²</b>.</p>'),
  ('Pour g(x)=cos(3x−π/6), calculer g′(x) puis l’équation de la tangente en a=π/6.',
   '<p>g′(x)=−3sin(3x−π/6). En a=π/6, l’argument vaut π/3, donc g(a)=1/2 et g′(a)=−3√3/2. <b>y=1/2−(3√3/2)(x−π/6)</b>.</p>')],
 'problème A.3 et B.2 (variations et tangente)')


def _tree_counts():
    b=pt(35,111,'#334155',4)
    for y,l,c,col in [(48,'A','2','#1d4ed8'),(111,'B','3','#0f766e'),(175,'C','1','#b45309')]:
        b+=line(35,111,125,y,col)+pt(125,y,col,4)+txt(111,y-10,l,col)
        n=int(c)
        for j in range(n):
            yy=y+(j-(n-1)/2)*24;b+=line(125,y,220,yy,col)+pt(220,yy,col,3)+txt(233,yy+5,str(j+1),col,'start')
        b+=txt(292,y+4,c+' choix',col)
    return svg('Arbre de choix dépendants',b+txt(180,226,'2 + 3 + 1 = 6 possibilités','#334155'),240)

c=S1[10]
_plus(c,7,[
    '<b>Arbre conditionnel :</b> si le nombre de possibilités dépend de la branche choisie, additionner les chemins complets ; ne pas multiplier des comptes différents indistinctement.',
    '<b>Pascal et binôme :</b> choisir le nombre de facteurs donnant x pour retrouver le coefficient recherché, en gardant les signes des autres facteurs.'
],[[dt('Coefficient de xᵖ'),hl('C(n;p) aᵖbⁿ⁻ᵖ')+' dans (ax+b)ⁿ.']],
 ('Arbres à branches inégales et coefficients du binôme',
  '<p>Un programme fictif propose trois types d’ateliers A, B ou C, respectivement avec 2, 3 et 1 horaires. Un élève choisit un seul type puis un seul horaire. Il y a 2+3+1=6 inscriptions possibles. Multiplier 3 par un nombre d’horaires n’est valable que si chaque type offre le même nombre.</p>'+fig(_tree_counts(),'Chaque feuille est une inscription distincte ; additionner les feuilles des trois branches.')+'<p>Dans (ax+b)ⁿ, choisir p facteurs parmi n dans lesquels on prend ax, et b dans les autres. Le coefficient de xᵖ est donc C(n;p) aᵖbⁿ⁻ᵖ. Avec b négatif, le signe dépend de la parité de n−p.</p>'),
 [('Exemple : trouver un seul coefficient','<p>Dans (2x−1)⁵, le coefficient de x³ est C(5;3)×2³×(−1)² = 10×8=<b>80</b>. Il est positif car il reste deux facteurs (−1).</p>')],
 [('Combien de nombres entiers à trois chiffres distincts peut-on former avec les chiffres 0 à 9 ? Aucun zéro en première position.',
   '<p>Premier chiffre : 9 choix (1 à 9). Deuxième : 9 choix parmi tous les chiffres sauf le premier. Troisième : 8 choix distincts des deux précédents. <b>9×9×8=648</b> nombres. On ne compte pas les codes qui commencent par 0.</p>'),
  ('Sans développer toute l’expression (2x−1)⁶, déterminer le coefficient de x⁴ et celui de x³.',
   '<p>Pour x⁴ : C(6;4)×2⁴×(−1)²=15×16=<b>240</b>. Pour x³ : C(6;3)×2³×(−1)³=20×8×(−1)=<b>−160</b>. Le signe dépend des facteurs −1, pas de la seule puissance de x.</p>')])

# 31 décembre 2026 : dernière passe des trois chapitres S1 à moins de dix exercices.
def _apollonius():
    X=lambda x:42+43*x;Y=lambda y:126-43*y
    b=axes(X(0),Y(0),27,335,15,223)
    for i in range(7):b+=line(X(i),Y(0)-4,X(i),Y(0)+4)+txt(X(i),Y(0)+20,i,'#475569')
    for y in [-2,-1,1,2]:b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-13,Y(y)+4,y,'#475569')
    b+=f'<circle cx="{X(4)}" cy="{Y(0)}" r="86" fill="#dbeafe" fill-opacity="0.35" stroke="#1d4ed8" stroke-width="2.5"/>'
    for x,label,col in [(0,'A','#475569'),(3,'B','#b45309'),(4,'G','#1d4ed8'),(6,'M','#b91c1c')]:
        b+=pt(X(x),Y(0),col,4)+txt(X(x),Y(0)-12,label,col)
    b+=txt(328,Y(0)-9,'x')+txt(X(0)+13,19,'y')
    return svg('Cercle du rapport de distances MA/MB égal à 2',b+txt(180,247,'Centre G(4 ; 0), rayon 2','#1d4ed8'),260)

c=S1[2]
_plus(c,3,[
    '<b>Rapport de distances :</b> MA/MB=k, M≠B et k&gt;0. Si A≠B, k=1 donne la médiatrice ; pour k≠1, l’ensemble est un cercle.',
    '<b>Somme des coefficients nulle :</b> 2MA⃗−2MB⃗=2BA⃗, quel que soit M. Il ne faut pas chercher un barycentre lorsque la somme est nulle.'
],[[dt('Rapport'),hl('MA²=k²MB²')+' avec M≠B et k&gt;0.'],[dt('Chasles'),hl('MA⃗−MB⃗=BA⃗')]],
 ('Rapport de distances et coefficients qui s’annulent',
  '<p>Pour A(0;0), B(3;0), déterminer le lieu MA=2MB. Les deux distances étant positives, on peut élever au carré : x²+y²=4[(x−3)²+y²]. Après réduction, x²−8x+y²+12=0, donc (x−4)²+y²=4. C’est le cercle de centre G(4;0) et de rayon 2 ; B n’est pas sur ce cercle. En M(6;0), MA=6 et MB=3 : le rapport est bien 2.</p>'+fig(_apollonius(),'Le point M(6;0) vérifie MA=2MB. Toute la circonférence, et non le disque, vérifie la même égalité.')+'<p>Lorsque la somme de deux poids est nulle, la différence de vecteurs issus du même point M est indépendante de M. Pour des expressions de distances au carré, les termes en x² et y² s’annulent également, et une droite peut apparaître.</p>'),
 [('Exemple : une ligne de niveau avec coefficients opposés','<p>A(0;0), B(4;0), MA²−MB²=8. On obtient x²+y²−[(x−4)²+y²]=8, donc 8x−16=8. Le lieu est la droite <b>x=3</b>, parallèle à la médiatrice et décalée vers B.</p>')],
 [('A(−3;0), B(3;0). Déterminer le lieu des M différents de B tels que MA/MB=2, en précisant centre et rayon.',
   '<p>(x+3)²+y²=4[(x−3)²+y²] donne x²−10x+y²+9=0, soit (x−5)²+y²=16. Le lieu est <b>le cercle de centre (5;0) et de rayon 4</b> ; B ne le vérifie pas. Contrôle : M(9;0) est à 12 unités de A et 6 de B.</p>'),
  ('A(2;1), B(5;−1). Réduire 3MA⃗−3MB⃗ et déterminer les M pour lesquels MA²−MB²=0.',
   '<p>Par Chasles, 3MA⃗−3MB⃗=3BA⃗=<b>(−9;6)</b>, constant. Pour les distances égales : (x−2)²+(y−1)²=(x−5)²+(y+1)², donc 6x−4y−21=0. <b>La médiatrice est 6x−4y=21</b> ; elle contient le milieu (7/2;0) et est perpendiculaire à AB⃗(3;−2).</p>')])


def _composition_center():
    X=lambda x:162+40*x;Y=lambda y:190-40*y
    b=axes(X(0),Y(0),30,335,18,215)
    for x in [-3,-2,-1,1,2,3,4]:b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+19,x)
    for y in [1,2,3,4]:b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-11,Y(y)+4,y)
    b+=line(X(-2),Y(1),X(2),Y(3),'#64748b','d')
    for x,y,label,col,off in [(-2,1,'C','#475569',-13),(0,2,'M','#1d4ed8',-13),(2,3,'M′','#b91c1c',-13)]:
        b+=pt(X(x),Y(y),col,4)+txt(X(x)+4,Y(y)+off,label,col)
    b+=txt(331,Y(0)-8,'x')+txt(X(0)+11,22,'y')
    return svg('Centre fixe de la composée homothétie puis translation',b+txt(180,241,'CM′ = 2 CM, sur la même demi-droite','#334155'),254)

c=S1[7]
_plus(c,3,[
    '<b>Homothétie ou translation :</b> une transformation M↦M′ dont les expressions sont x′=kx+a et y′=ky+b, avec k≠0, est une homothétie si k≠1, une translation si k=1.',
    '<b>Centre fixe :</b> pour k≠1, résoudre x′=x et y′=y.'
],[[dt('Centre'),hl('C(a/(1−k) ; b/(1−k))')+' pour k≠1.']],
 ('Reconnaître une composée de transformations par ses coordonnées',
  '<p>On applique l’homothétie de centre O et de rapport 2, puis la translation de vecteur (2;−1). On obtient x′=2x+2 et y′=2y−1. Le point fixe C vérifie x=2x+2 et y=2y−1, soit C(−2;1). Pour tout M, CM′⃗=2CM⃗ : la composée est une homothétie de centre C et de rapport 2. La translation change le centre, pas le rapport.</p>'+fig(_composition_center(),'Le point fixe C, M(0;2) et M′(2;3) sont alignés ; CM′=2 CM.')+'<p>Pour k=1, on obtient simplement une translation de vecteur (a;b), éventuellement l’identité si a=b=0. Une homothétie de rapport différent de ±1 n’est pas une isométrie car elle modifie les longueurs.</p>'),
 [('Exemple : identifier l’inverse','<p>Si x′=3x−4, y′=3y+2, le centre fixe est C(2;−1). L’inverse admet ce même centre et le rapport 1/3 : x=(x′+4)/3, y=(y′−2)/3. La composée des deux donne l’identité.</p>')],
 [('Soit h l’homothétie de centre O et de rapport 3, puis t la translation de vecteur (−4;6). Identifier t∘h et déterminer l’image du cercle de centre A(0;1), rayon 2.',
   '<p>t∘h : x′=3x−4 et y′=3y+6. Le point fixe vérifie 2x=4 et 2y=−6 : <b>C(2;−3)</b>. C’est l’homothétie de centre C et de rapport 3. Le centre A devient (−4;9), le rayon devient |3|×2=6. <b>Cercle image de centre (−4;9), rayon 6.</b></p>')])


def _primitive_variations():
    X=lambda x:47+69*x;Y=lambda y:101-34*y
    b=axes(X(0),Y(0),30,335,17,220)
    for x in range(5):b+=line(X(x),Y(0),X(x),Y(0)+4)+txt(X(x),Y(0)+18,x)
    for y in [-3,-2,-1,1]:b+=line(X(0)-4,Y(y),X(0),Y(y))+txt(X(0)-15,Y(y)+4,y)
    b+=courbe(lambda x:x*x-4*x+1,0,2,X(0),Y(0),69,34,60,'#b91c1c',3)
    b+=courbe(lambda x:x*x-4*x+1,2,4,X(0),Y(0),69,34,60,'#0f766e',3)
    b+=pt(X(2),Y(-3),'#1d4ed8',4)+line(X(2),Y(0)+4,X(2),Y(-3)-4,'#64748b','d')
    b+=txt(X(2)+12,Y(-3)+17,'min. −3','#1d4ed8','start')+txt(325,Y(0)-9,'x')+txt(60,17,'F(x)')
    return svg('Variations d’une primitive suivant le signe de sa dérivée',b+txt(180,245,'F décroît puis croît, minimum en x=2','#334155'),257)

c=S1[9]
_plus(c,15,[
    '<b>Facteur commun :</b> une simplification rationnelle conserve les valeurs interdites du domaine initial ; une limite finie en un point exclu ne définit pas d’asymptote verticale.',
    '<b>Signe et primitive :</b> si F′=f, c’est le signe de f (et non celui de F) qui détermine les variations de F.'
],[[dt('Primitive'),hl('F′=f')+' ; f≥0 implique F croissante, f≤0 implique F décroissante sur l’intervalle.']],
 ('Étudier un point exclu et les variations d’une primitive',
  '<p>Pour g(x)=(x²−1)/(x−1), le domaine exclut 1. On simplifie g(x)=x+1 pour x≠1 : la courbe est une droite privée de (1;2). La limite en 1 vaut 2, donc x=1 n’est pas une asymptote verticale. Poser g(1)=2 serait un autre objet, le prolongement continu.</p><p>Si f(x)=2x−4, une primitive est F(x)=x²−4x+C. La condition F(0)=1 donne C=1. F′ est négative avant 2 et positive après : F décroît sur ]−∞;2] puis croît sur [2;+∞[. F(2)=−3 est un minimum.</p>'+fig(_primitive_variations(),'Le signe de F′=2x−4 explique le changement de variation en 2. Les points du graphe montrent F(0)=1 et F(2)=−3.')+'<p>Une primitive sur un intervalle se vérifie en dérivant ; une condition initiale fixe ensuite la constante. La notation du calcul intégral n’est pas utilisée ici, conformément au programme de Première (p. 38).</p>'),
 [('Exemple : primitive trigonométrique avec condition initiale','<p>Si f(x)=5 sin(2x), alors F(x)=−(5/2) cos(2x)+C. Pour F(0)=0, prendre C=5/2. Vérification : F′(x)=5 sin(2x). Cette méthode fonctionne sans calcul intégral.</p>')],
 [('Soit p(x)=(x²−4)/(x+2). Déterminer son domaine, sa forme simplifiée, sa limite en −2 et dire si la droite x=−2 est une asymptote verticale.',
   '<p>Le domaine est ℝ privé de −2. Pour x≠−2, p(x)=x−2. La limite en −2 vaut −4 (finie). <b>Aucune asymptote verticale en −2.</b> Sa courbe est la droite y=x−2 sans le point (−2;−4). Un prolongement continu aurait p(−2)=−4.</p>'),
  ('Soit f(x)=3x²−3. Déterminer la primitive F vérifiant F(0)=2 ; établir ses variations et ses extrema locaux.',
   '<p>F(x)=x³−3x+C, donc C=2. <b>F(x)=x³−3x+2.</b> F′=3(x−1)(x+1), positive pour x&lt;−1 ou x&gt;1, négative pour −1&lt;x&lt;1. F croît jusqu’à −1, décroît de −1 à 1, puis croît à partir de 1. Maximum local F(−1)=4 et minimum local F(1)=0. Ces extrema ne sont pas globaux sur ℝ.</p>')],
 'problème A.2(b), A.3 et B.2 (domaine, limites, variations et tangente)')
c['source'] += ' Primitives et condition initiale : <a href="https://www.examens-concours.net/curricula/SEN-Maths-1er-S1-et-S3.pdf#page=16">référentiel national 2006, p. 38</a>.'
