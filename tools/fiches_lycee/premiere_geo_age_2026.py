# -*- coding: utf-8 -*-
"""Leçons CNHG 5–6 : structure démographique, diagrammes et données RGPH-5 définitives."""
from html import escape as E
from .premiere_svt_complements import p,T,svg
from .premiere_hg_approfondir_types import dossier
from .modele import fig
SRC='https://www.ansd.sn/sites/default/files/recensements/rapport/Chapitre-1_ETAT-STRUCTURE-POPULATION-Rapport-def-RGPH-5.pdf'
def tx(x,y,txt,size=12,weight=400,anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="#203650">{E(txt)}</text>'
def fmt(n):return f'{n:,}'.replace(',', ' ')
def dec(n):return f'{n:.1f}'.replace('.',',')
def dependance():
    b=tx(12,21,'Rapport de dépendance démographique',14,800)+tx(12,39,'Sénégal, RGPH-5 (2023)',12)
    vals=[('Urbain',63.0,'#1c7189'),('Rural',92.7,'#a25125'),('National',75.2,'#35714a')]
    for i,(l,v,col) in enumerate(vals):
        y=60+i*49;w=v/100*225
        b+=tx(12,y+16,l,13,700)+f'<rect x="76" y="{y}" width="{w:.2f}" height="22" rx="4" fill="{col}"/>'+tx(350,y+16,dec(v),13,800,'end')
    b+='<path d="M76 205 H301" stroke="#60788e" stroke-width="1.5"/>'
    for v in range(0,101,25):
        x=76+v*2.25;b+=f'<path d="M{x} 205 v5" stroke="#60788e"/>'+tx(x,225,str(v),12,500,'middle')
    b+=tx(180,245,'Personnes de 0–14 ou 65+ pour 100 de 15–64 ans',11,600,'middle')
    return fig(svg('Rapport de dépendance démographique : urbain 63,0 ; rural 92,7 ; Sénégal 75,2',b,255),'Graphique original à partir de l’ANSD, RGPH-5, rapport définitif, tableau I-20, p. 43. Indicateur démographique, non mesure de l’emploi ou des transferts réels.')
# Agrégation de classes quinquennales du tableau I-14 (p. 36–37). 80 ans et plus est une classe ouverte.
AGE=[('0–9',2447230,2237878),('10–19',2372208,2170314),('20–29',1525093,1608555),('30–39',1105139,1157283),('40–49',744702,720042),('50–59',462502,494922),('60–69',318116,330850),('70–79',147873,158802),('80+',56032,68849)]
def pyramide():
    b=tx(180,18,'Sénégal : structure par âge et sexe',15,800,'middle')+tx(180,34,'RGPH-5, population résidente (2023)',12,600,'middle')
    b+=tx(85,57,'Hommes',14,800,'middle')+tx(275,57,'Femmes',14,800,'middle')
    l0,r0,scale=153,207,52/1_000_000
    for side in [l0,r0]:
        b+=f'<path d="M{side} 64V306" stroke="#203650" stroke-width="1.5"/>'
    for i,(age,h,f) in enumerate(reversed(AGE)):
        y=68+i*26;wh,wf=h*scale,f*scale
        b+=f'<rect x="{l0-wh:.2f}" y="{y}" width="{wh:.2f}" height="19" rx="2" fill="#24748b"/><rect x="{r0}" y="{y}" width="{wf:.2f}" height="19" rx="2" fill="#ae6136"/>'+tx(180,y+14,age,12,700,'middle')
    for v in [0,1,2]:
        xl=l0-v*52;xr=r0+v*52
        for x in [xl,xr]:
            b+=f'<path d="M{x} 306v5" stroke="#60788e"/>'+tx(x,326,str(v),12,500,'middle')
    b+='<path d="M23 306H153 M207 306H337" stroke="#60788e" stroke-width="1.5"/>'
    b+=tx(180,346,'Effectifs (millions de personnes), échelles identiques',11,600,'middle')
    return fig(svg('Pyramide des âges réelle du Sénégal : barres hommes à gauche, femmes à droite, neuf groupes de 0–9 à 80 ans et plus, base large et sommet étroit.',b,356),'Pyramide originale (ANSD, RGPH-5, tableau I-14, pp. 36–37). Classes décennales agrégées à partir des groupes quinquennaux ; 80 ans et plus est une classe ouverte. Les barres donnent des effectifs, non des taux.')
def triangle():
    P,S,R=(180,48),(32,304),(328,304)
    def mix(a,b,t):return (a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t)
    b=tx(180,16,'Diagramme triangulaire : exemple',15,800,'middle')+tx(180,34,'Primaire (P) = 100 %',12,700,'middle')
    # Les lignes parallèles à chaque côté matérialisent les isovaleurs 25, 50, 75 %.
    for a,c,d in [(P,S,R),(S,P,R),(R,P,S)]:
        for t in (0.25,0.5,0.75):
            x1,y1=mix(c,a,t);x2,y2=mix(d,a,t)
            b+=f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" stroke="#c7d6df" stroke-width="1.2"/>'
    b+=f'<path d="M{P[0]} {P[1]}L{S[0]} {S[1]}L{R[0]} {R[1]}Z" fill="none" stroke="#203650" stroke-width="2"/>'
    b+=tx(12,322,'Secondaire (S)',12,700)+tx(12,339,'100 %',12,700)+tx(348,322,'Tertiaire (T)',12,700,'end')+tx(348,339,'100 %',12,700,'end')
    for label,vals,col in [('A',(50,30,20),'#1c7189'),('B',(20,20,60),'#a25125')]:
        x=sum(v*xy[0]/100 for v,xy in zip(vals,[P,S,R]));y=sum(v*xy[1]/100 for v,xy in zip(vals,[P,S,R]))
        b+=f'<circle cx="{x}" cy="{y}" r="6.5" stroke="#fff" stroke-width="2" fill="{col}"/>'+tx(x+12,y-8,label,15,800)
    b+=tx(14,363,'A : P 50 %, S 30 %, T 20 %',12,700)+tx(14,382,'B : P 20 %, S 20 %, T 60 %',12,700)+tx(14,402,'Grille : 25, 50 et 75 % par composante.',12)
    return fig(svg('Diagramme triangulaire fictif : sommets primaire, secondaire, tertiaire. Point A 50/30/20, point B 20/20/60.',b,412),'Schéma de construction original, données fictives. Chaque point est l’intersection des parallèles aux côtés opposés aux trois sommets : deux proportions suffisent, la troisième complète à 100 %.')
def source(c,part):
    c['source']=c['source'].replace('Les données des activités sont fictives.','Données réelles et fictives distinguées dans les consignes.').replace('données fictives signalées, non anciennes épreuves','données réelles ou fictives signalées, non anciennes épreuves')
    c['source']=c['source'].replace('ANSD, RGPH-5 rapport global provisoire, juillet 2024, tableau I-13','ANSD, RGPH-5 rapport définitif, thème I, tableau I-20 (p. 43)')
    c['source']+=' Références facultatives : <a href="'+SRC+'">'+part+'</a>.'
def enrichir(G):
    c=G[4];assert c['slug']=='geo-05' and len(c['exercices'])==5
    c['retenir']=[s.replace('adultes en âge de travailler (15-64 ans)','personnes de 15 à 64 ans (convention d’âge d’activité)').replace('personnes âgées (65 ans et plus)','personnes de 65 ans et plus') for s in c['retenir']]
    c['methode']=[s.replace('Relier la structure à un niveau de développement.','Croiser les structures avec d’autres indicateurs pour discuter les besoins et le développement.') for s in c['methode']]
    rows=[['0–14 ans','34,7 %','44,5 %','39,1 %'],['15–64 ans','61,4 %','51,9 %','57,1 %'],['65 ans et plus','4,0 %','3,6 %','3,8 %'],['Rapport de dépendance','63,0','92,7','75,2']]
    text=p('D’après les résultats définitifs de l’ANSD (RGPH-5, 2023), le Sénégal présente une structure jeune. Les moyennes nationales cachent cependant de nets écarts selon le milieu de résidence. Les parts ci-dessous ont pour dénominateur la population de chaque milieu ; elles sont arrondies à un chiffre décimal et leur somme peut différer légèrement de 100 %.')+T(['Groupe','Urbain','Rural','National'],rows)+dependance()+p('Dans le tableau définitif I-20, l’effectif national des 0–14 ans est de 7 091 128, celui des 65 ans et plus de 690 496 et celui des 15–64 ans de 10 344 767. Le rapport se calcule ainsi : <strong>(7 091 128 + 690 496) ÷ 10 344 767 × 100 ≈ 75,2</strong>. Avec les seules parts arrondies de 39,1 %, 57,1 % et 3,8 %, on obtient environ 75,1 ; l’écart vient des arrondis.')+p('Le milieu rural a une part de 0–14 ans supérieure de <strong>9,8 points de pourcentage</strong> à celle du milieu urbain. Le nombre d’enfants ruraux est aussi plus élevé dans ce relevé (3 651 871 contre 3 439 257). Pour planifier les classes et centres de santé, il faut en plus les effectifs par localité, la distance et la capacité des services. Une structure jeune ne détermine pas automatiquement la situation économique individuelle.')
    c['sections']=[(t,text if t=='Étude de données sénégalaises : RGPH-5' else s) for t,s in c['sections']]
    c['exemples']=[(t,p('Le RGPH-5 définitif indique que l’âge médian national est de <strong>19 ans</strong> : environ la moitié de la population se situe au-dessous de ce repère et l’autre moitié au-dessus. Cela ne doit pas être confondu avec l’âge moyen (23,6 ans). Les priorités d’éducation, de qualification, d’emploi et de santé demandent une analyse territoriale.') if t=='Structure au Sénégal' else s) for t,s in c['exemples']]
    c['exercices']=[(q,a.replace('Ce n’est ni le nombre d’inactifs ni le nombre de chômeurs.','Ce résultat est approché à partir de parts arrondies ; avec les effectifs du tableau définitif, l’ANSD obtient 75,2. Ce n’est ni le nombre d’inactifs ni le nombre de chômeurs.') if 'Calcule le rapport de dépendance démographique à partir des parts' in q else a) for q,a in c['exercices']]
    c['exercices'].append(dossier('Comparer les structures urbaine et rurale','Données réelles : ANSD, RGPH-5, tableau I-20, p. 43. Effectifs de population résidente en 2023.',['Classe d’âge','Urbain','Rural'],[['0–14 ans','3 439 257','3 651 871'],['15–64 ans','6 087 963','4 256 804'],['65 ans et plus','395 179','295 317']],['Calcule le rapport de dépendance démographique pour chaque milieu, à un chiffre décimal.','Calcule l’écart entre les deux rapports.','Explique pourquoi ces rapports ne mesurent pas la proportion de chômeurs.'],[('Calculs','Urbain : (3 439 257 + 395 179) ÷ 6 087 963 × 100 ≈ 63,0. Rural : (3 651 871 + 295 317) ÷ 4 256 804 × 100 ≈ 92,7.'),('Comparaison','92,7 − 63,0 = 29,7 points. La charge démographique conventionnelle est plus élevée en milieu rural.'),('Limite','Le dénominateur est une tranche d’âge, pas le nombre de personnes en emploi. Le chômage nécessite des données sur la population active et les critères de recherche d’emploi.')]))
    c['exercices'].append(dossier('Distinguer écart temporel et besoins','Données réelles : ANSD, rapport définitif RGPH-5, § I.3.4.5.',['Indicateur','2013','2023'],[['Rapport de dépendance national','83,8','75,2']],['Mesure la variation du rapport entre les deux dates.','Que signifie cette évolution d’un point de vue démographique ?','Quels éléments supplémentaires sont nécessaires pour conclure à une amélioration des conditions de vie ?'],[('Variation','75,2 − 83,8 = −8,6 points. La baisse est absolue en points, non de 8,6 % en variation relative.'),('Interprétation','Il y a relativement moins de personnes des groupes 0–14 et 65+ par rapport aux 15–64 ans selon la convention statistique.'),('Limites','Il faut notamment des données sur l’emploi, les revenus, l’éducation et la santé. Une baisse du rapport peut offrir un potentiel ; elle ne garantit pas seule un dividende démographique.')]))
    source(c,'ANSD, rapport définitif RGPH-5, thème I, tableau I-20 (p. 43) et § I.3.4.5')
    c=G[5];assert c['slug']=='geo-06' and len(c['exercices'])==5
    c['sections']=[(t,s+triangle()+p('Pour placer une valeur de P, tracer une parallèle à ST à la distance proportionnelle correspondante depuis ST vers P. Procéder de même pour S en utilisant le côté PT, puis T depuis le côté PS. Les trois lignes doivent se rencontrer. Les graduations d’un diagramme triangulaire peuvent être orientées différemment : toujours lire les unités et les sommets avant de placer le point.') if t=='Construire un diagramme triangulaire' else s.replace('Pour une pyramide jeune, parlez de forte natalité ; pour une pyramide âgée, de faible natalité et de forte espérance de vie.','Une base large peut notamment refléter des effectifs récents élevés ; la structure résulte aussi de la mortalité, des migrations et de la méthode de dénombrement. Croiser les indicateurs avant d’expliquer.') ) for t,s in c['sections']]
    c['sections'].append(('Construire une pyramide à partir du recensement sénégalais',p('Le tableau I-14 du rapport définitif RGPH-5 présente les effectifs par sexe et groupes de cinq ans. Nous avons regroupé deux classes successives pour former des tranches décennales ; ce choix facilite la lecture sur téléphone. La dernière classe, 80 ans et plus, est ouverte. Les données permettent également de construire des barres en pourcentage de la population totale (18 126 390), à condition d’utiliser ce même dénominateur pour les deux sexes.')+T(['Âge (ans)','Hommes','Femmes'],[[age,fmt(h),fmt(f)] for age,h,f in AGE])+pyramide()+p('La base est large, avec des effectifs élevés jusqu’à 19 ans. Les barres deviennent nettement plus courtes aux âges élevés. Les femmes sont plus nombreuses que les hommes dans certains groupes, dont 20–29 ans. La figure seule ne permet pas de quantifier séparément les effets de la fécondité, de la mortalité ou des migrations.')) )
    c['methode']=[s.replace('Garder la même échelle et le même ordre des classes d’âge.','Utiliser un axe commun, des classes d’âge comparables, une même unité et un seul dénominateur si les barres sont en pourcentage du total.') for s in c['methode']]
    c['exercices'].append(dossier('Construire les premières barres d’une pyramide','Données réelles : ANSD, RGPH-5, tableau I-14, groupes quinquennaux agrégés. Population totale : 18 126 390.',['Âge','Hommes','Femmes'],[['0–9 ans','2 447 230','2 237 878'],['10–19 ans','2 372 208','2 170 314']],['Calcule la part des hommes et des femmes de 0–9 ans dans la population totale (à 0,1 point près).','Calcule la part totale des 0–9 ans.','Indique la méthode de tracé et une limite à l’interprétation du profil.'],[('Calcul','Hommes : 2 447 230 ÷ 18 126 390 × 100 ≈ 13,5 %. Femmes : 2 237 878 ÷ 18 126 390 × 100 ≈ 12,3 %.'),('Somme','(2 447 230 + 2 237 878) ÷ 18 126 390 × 100 ≈ 25,8 %. Le résultat est calculé avant arrondissement.'),('Tracé','De part et d’autre de l’axe des âges, même échelle en points de pourcentage, même largeur de bandes. Une pyramide décrit une structure ; des données complémentaires sont nécessaires pour expliquer ses causes.')]))
    c['exercices'].append(dossier('Placer et interpréter un point triangulaire','Données fictives : personnes en emploi selon leur secteur d’activité dans deux territoires à une même date et selon la même définition.',['Territoire','Primaire','Secondaire','Tertiaire'],[['C','25 %','35 %','40 %'],['D','42 %','28 %','30 %']],['Vérifie si les données s’appliquent à un diagramme triangulaire.','Explique comment placer C à partir des deux premières proportions.','Quel territoire a la plus forte part d’emploi primaire ? Peut-on en déduire le nombre de personnes concernées ?'],[('Contrôle','25 + 35 + 40 = 100 ; 42 + 28 + 30 = 100. Les deux triplets sont valides.'),('Construction','Repère la parallèle au côté opposé au sommet P correspondant à 25 %, puis la parallèle au côté opposé au sommet S correspondant à 35 %. Leur intersection représente C : 40 % sur la troisième échelle.'),('Comparaison','D, avec 42 % contre 25 % pour C (écart 17 points). Les effectifs totaux de personnes en emploi sont nécessaires au calcul du nombre de personnes.')]))
    source(c,'ANSD, rapport définitif RGPH-5, thème I, tableau I-14 (pp. 36–37)')
