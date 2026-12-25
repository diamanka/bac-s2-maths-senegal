# -*- coding: utf-8 -*-
"""Dossiers originaux de géographie Première selon CNHG, données publiques ANSD."""
from .premiere_svt_complements import p, T, svg
from .premiere_hg_approfondir_types import dossier
from .modele import fig
from html import escape

RGPH='ANSD, RGPH-5, rapport définitif, thème I, tableau I-13 (p. 34) et graphique I-8 (p. 35)'
SES='ANSD, Situation économique et sociale nationale 2022–2023, section A, tableau II.3'
URB='ANSD, RGPH-5, rapport définitif, thème I, tableau I-8 (p. 28–29)'
RGPH_URL='https://www.ansd.sn/sites/default/files/recensements/rapport/rapport_national/Rapport-def-RGPH-5.pdf'
SES_URL='https://www.ansd.sn/sites/default/files/2025-02/Section-A_Territoire-population_SESN2022-2023.pdf'
P=[(1976,4997885),(1988,6896808),(2002,9858482),(2013,13508715),(2023,18126390)]
D=[('Dakar',4004426,535,22.1,0.3),('Diourbel',2080333,4860,11.5,2.5),('Tambacounda',987152,42613,5.4,21.7)]
U=[('2013',13508715,6144371,45.48),('2023',18126388,9922400,54.74)]
def fnum(n): return f'{n:,}'.replace(',',' ')
def fr(n,decimal=1):return f'{n:.{decimal}f}'.replace('.',',')
def text(x,y,s,size=12,weight=400,anchor='start',color='#203650'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(s))}</text>'
def population():
    b=text(16,19,'Sénégal : évolution de la population',15,800)+text(16,36,'Millions d’habitants · années de recensement',11)
    x=lambda a:40+(a-1976)/47*300
    y=lambda v:207-v/20_000_000*156
    for v in range(0,21,5):
        h=y(v*1_000_000);b+=f'<path d="M40 {h} H340" stroke="#d3dce4"/>'+text(34,h+4,v,11,400,'end')
    b+='<path d="M40 51 V207 H340" stroke="#52758b" fill="none" stroke-width="1.5"/>'
    b+='<polyline points="'+' '.join(f'{x(a):.2f},{y(v):.2f}' for a,v in P)+'" stroke="#215b95" stroke-width="3" fill="none"/>'
    for i,(a,v) in enumerate(P):
        xx,yy=x(a),y(v)
        b+=f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="4.5" fill="#215b95" stroke="#fff" stroke-width="1.2"/>'+text(xx,225,a,11,650,'middle')+text(xx-2 if i==4 else xx+2,yy-10,fr(v/1e6,2),11,800,'end' if i==4 else 'middle')
    return fig(svg('Sénégal, population résidente de 1976 à 2023 : hausse de 5,00 à 18,13 millions',b,239),'Graphique original d’après les effectifs du RGPH-5 (ANSD, tableau I-13). Axe des dates proportionnel au temps ; le trait relie des observations, il ne mesure pas les années intermédiaires.')
def densites():
    b=text(13,20,'Poids démographique et superficie',15,800)+text(13,35,'Trois régions du Sénégal, 2023 (%)',11)
    b+='<rect x="14" y="46" width="12" height="12" fill="#1e6688"/>'+text(31,56,'Population',11)+'<rect x="142" y="46" width="12" height="12" fill="#a96b2d"/>'+text(159,56,'Superficie',11)
    for i,(lab,pop,surf,part,aire) in enumerate(D):
        yy=70+i*59;b+=text(13,yy+12,lab,13,800)
        for j,(v,color) in enumerate(((part,'#1e6688'),(aire,'#a96b2d'))):
            w=v/25*242;h=yy+17+j*18
            b+=f'<rect x="13" y="{h}" width="{w:.2f}" height="13" rx="2" fill="{color}"/>'+text(18+w,h+11,fr(v)+' %',11,700)
    for v in (0,5,10,15,20,25):
        xx=13+v/25*242;b+=f'<path d="M{xx} 250 v4" stroke="#60788e"/>'+text(xx,267,v,10,400,'middle')
    b+='<path d="M13 250 H255" stroke="#60788e"/>'
    return fig(svg('Comparaison des parts de population et de superficie de Dakar, Diourbel et Tambacounda',b,283),'Graphique original d’après ANSD, SESN 2022–2023, tableau II.3. Ce sont deux parts du total national, pas des densités. Les superficies et effectifs du même tableau permettent de calculer en habitants/km².')
def urbanisation():
    b=text(14,20,'Sénégal : part de population urbaine',15,800)+text(14,35,'En % de la population totale',11)
    b+='<rect x="14" y="45" width="13" height="13" fill="#216b87"/>'+text(33,55,'Urbaine',11)+'<rect x="142" y="45" width="13" height="13" fill="#d9e5d5" stroke="#6b8870"/>'+text(161,55,'Rurale',11)
    for i,(a,tot,urb,q) in enumerate(U):
        yy=72+i*73; w=q/100*300
        b+=text(14,yy,a,14,800)
        b+=f'<rect x="14" y="{yy+8}" width="{w:.2f}" height="31" fill="#216b87"/><rect x="{14+w:.2f}" y="{yy+8}" width="{300-w:.2f}" height="31" fill="#d9e5d5" stroke="#6b8870"/>'
        b+=text(14+w/2,yy+28,fr(q,2)+' %',12,800,'middle','#fff')+text(14+w+(300-w)/2,yy+28,fr(100-q,2)+' %',12,800,'middle')
    b+=text(14,203,'0 %',11)+text(164,203,'50 %',11,400,'middle')+text(314,203,'100 %',11,400,'end')
    return fig(svg('Parts des populations urbaines et rurales : 45,48 % urbaine en 2013 et 54,74 % en 2023',b,219),'Graphique original à partir du total du tableau I-8 du RGPH-5. Les barres ont la même longueur car la part est rapportée à 100 % ; les effectifs totaux, eux, ont augmenté.')
def enrichir(G):
    # Leçon 3 — croissance : séries de recensement et méthode du taux.
    c=G[2];assert len(c['exercices'])==6
    c['sections']=[(t,s.replace('La croissance de la population dépend de deux mouvements : les naissances et les décès.', 'L’accroissement naturel résulte des naissances et des décès. À l’échelle d’un pays, le <strong>solde migratoire</strong> s’ajoute à cet accroissement pour expliquer la croissance totale.').replace('un ralentissement de la hausse du taux de croissance','une baisse du taux de croissance depuis les années 1960')) for t,s in c['sections']]
    c['sections'].append(('Étude du Sénégal : comparer les recensements',p('Le <strong>recensement</strong> mesure les effectifs à une date donnée. Le tableau national du RGPH-5 permet de comparer cinq dates distinctes. En 2023, la population totale résidente corrigée comprend aussi les personnes comptées à part. Il faut prendre des effectifs comparables dans la même source ; on ne mélange pas ces chiffres avec des projections démographiques.')+T(['Année','Habitants'],[[str(a),fnum(v)] for a,v in P])+population()+p('<strong>Méthode.</strong> Entre 2013 et 2023 : variation absolue = 18 126 390 − 13 508 715 = 4 617 675 habitants. Variation relative = 4 617 675 ÷ 13 508 715 × 100 ≈ 34,2 %. Il s’agit du changement sur la décennie, pas du taux annuel. Le rythme annuel composé qui reproduirait exactement cette variation en dix ans est proche de 3,0 %. Le rapport ANSD indique un taux intercensitaire de 2,9 % arrondi ; une convention de calcul peut produire un léger écart.')+p('Pour expliquer cette évolution et les besoins en services, il faut compléter la série par les naissances, décès, migrations et structures par âge. Une hausse de l’effectif n’identifie pas la contribution de chaque mécanisme.')))
    c['exercices'].append(dossier('Croissance réelle de la population sénégalaise','Données : ANSD, RGPH-5, rapport définitif, tableau I-13 ; population totale résidente, effectifs corrigés.',['Année','Population'],[['1976','4 997 885'],['2002','9 858 482'],['2023','18 126 390']],['Calcule la variation absolue de 2002 à 2023.','Calcule la variation relative et compare le résultat au doublement.','Peut-on déduire le solde migratoire de cette série seule ?'],[('Variation absolue','18 126 390 − 9 858 482 = 8 267 908 habitants.'),('Variation relative','8 267 908 ÷ 9 858 482 × 100 ≈ 83,9 %. Le nombre a fortement augmenté, mais n’a pas doublé depuis 2002.'),('Limite','Non, la variation totale combine accroissement naturel et solde migratoire ; il faut des données supplémentaires.')]))
    c['source']+=' Nouvelle étude de données réelles : '+RGPH+' ; <a href="'+RGPH_URL+'">rapport (référence facultative)</a>.'
    # Leçon 8 — densités : classes sans recoupement et comparaison réelle.
    c=G[7];assert len(c['exercices'])==5
    def classe(s):
        return s.replace('classes régulières','classes sans recouvrement').replace('0–10, 10–50, 50–100, plus de 100 hab/km²','moins de 10, de 10 à moins de 50, de 50 à moins de 100, et 100 ou plus hab/km²').replace('0–10, 10–50, plus de 50 hab/km²','moins de 10, de 10 à moins de 50, et 50 ou plus hab/km²').replace('classe 10–50','classe de 10 à moins de 50').replace('classe 0–10','classe de moins de 10')
    c['sections']=[(t,classe(s)) for t,s in c['sections']]
    c['exercices']=[(classe(q),classe(a)) for q,a in c['exercices']]
    c['formules']=[[classe(v.replace('environ 18 millions d’habitants pour 196 722 km²','environ 18,13 millions d’habitants pour 196 768 km² (ANSD, 2023)')) for v in row] for row in c['formules']]
    c['sections'].append(('Dossier sénégalais : poids, superficie et densité',p('Une région peut occuper une grande surface et représenter une faible part de la population. Les <strong>densités</strong> sont calculées à partir des données du même tableau ANSD, qui fournit une superficie pour chaque région. Les parts de population et de surface expriment deux informations distinctes. Compare ensuite la densité à la moyenne du pays (92 hab./km²).')+T(['Région','Habitants (2023)','Superficie (km²)','Densité (hab./km²)'],[[l,fnum(n),fnum(s),fnum(round(n/s))] for l,n,s,_,_ in D]+[['Sénégal','18 126 390','196 768','92']])+densites()+p('<strong>Exemple :</strong> Dakar, 4 004 426 ÷ 535 ≈ 7 485 hab./km² ; Tambacounda, 987 152 ÷ 42 613 ≈ 23 hab./km². La densité moyenne de Dakar est très supérieure à la moyenne nationale, mais cela ne veut pas dire que chaque habitant occupe la même surface ou que toute la région présente la même densité. La répartition des activités, le réseau des transports, l’urbanisation et l’histoire du peuplement aident à interpréter ces écarts.')))
    c['exercices'].append(dossier('Choisir une légende pour une carte des densités','Données réelles : ANSD, SESN 2022–2023, tableau II.3 ; sélection de quelques régions, 2023.',['Région','Population','Superficie (km²)'],[['Diourbel','2 080 333','4 860'],['Saint-Louis','1 202 441','19 010'],['Kédougou','245 147','16 904']],['Calcule et arrondis les trois densités à l’unité.','Classe-les : moins de 50, 50 à moins de 200, 200 ou plus hab./km².','Explique pourquoi une carte de population totale et une carte des densités ne répondent pas à la même question.'],[('Calcul','Diourbel ≈ 428 ; Saint-Louis ≈ 63 ; Kédougou ≈ 15 habitants/km².'),('Légende','Kédougou dans la classe claire (moins de 50), Saint-Louis intermédiaire (50 à moins de 200), Diourbel foncée (200 ou plus). Les classes ne se chevauchent pas.'),('Interprétation','La population totale mesure un effectif ; la densité le rapporte à une surface. Un territoire vaste peut compter beaucoup de personnes avec une faible densité moyenne.')]))
    c['source']+=' Nouvelle étude de données réelles : '+SES+' ; <a href="'+SES_URL+'">rapport (référence facultative)</a>.'
    # Leçon 16 — part urbaine, croissance des effectifs, périmètres.
    c=G[15];assert len(c['exercices'])==7
    c['retenir']=[s.replace('Elle résulte de la croissance naturelle, de l’exode rural et des migrations internationales.', 'Elle peut résulter de croissances démographiques différentes entre villes et campagnes, des migrations et de changements de classement des localités.') for s in c['retenir']]
    c['sections'].append(('Urbanisation au Sénégal : lire un taux et un effectif',p('Le tableau I-8 de l’ANSD (RGPH-5) fournit les populations urbaines et totales en 2013 et 2023. On conserve ici les totaux de ce même tableau, dont l’effectif 2023 diffère de deux personnes du total national global publié. Le <strong>taux d’urbanisation</strong> est un rapport entre l’effectif urbain et l’effectif total. Une augmentation de ce taux n’est pas le taux de croissance urbaine.')+T(['Année','Effectif total','Effectif urbain','Part urbaine'],[[a,fnum(t),fnum(u),fr(q,2)+' %'] for a,t,u,q in U])+urbanisation()+p('La proportion urbaine passe de 45,48 % à 54,74 %, soit <strong>+9,26 points de pourcentage</strong>. L’effectif urbain augmente de 3 778 029 personnes, soit environ 61,5 %. Le changement des périmètres et la classification des localités influencent les comparaisons. Par exemple, le rapport précise que le département de Keur Massar, créé en 2021, oblige à reconstituer des effectifs de 2013 pour les départements concernés ; cela ne correspond pas à un déplacement physique de tous ces habitants.')+p('Pour relier ces évolutions aux besoins des populations, comparer la localisation de l’habitat, les moyens de transport, la capacité des écoles et services, les densités et les ressources foncières. Le seul taux urbain ne démontre ni les causes de l’urbanisation ni l’état des infrastructures.')))
    c['exercices'].append(dossier('Interpréter le cas de trois régions sénégalaises','ANSD, SESN 2022–2023, graphique II.1, taux d’urbanisation 2023 (%). Les régions sont des unités administratives.',['Région','Part urbaine'],[['Dakar','100 %'],['Diourbel','66,9 %'],['Kaffrine','15,3 %']],['Calcule l’écart entre Dakar et Kaffrine en points de pourcentage.','Peut-on conclure que Dakar a une qualité de vie supérieure à celle de Diourbel ?','Quels éléments supplémentaires sont nécessaires pour expliquer ces contrastes ?'],[('Écart','100 − 15,3 = 84,7 points de pourcentage.'),('Limite','Non, le taux d’urbanisation mesure une proportion de résidents urbains, pas la qualité de vie, les revenus ou la satisfaction des habitants.'),('Analyse','Repérer les critères de classement, les limites régionales, la localisation des emplois et services, la démographie et les réseaux de transports ; comparer plusieurs sources.')]))
    c['source']+=' Nouvelles études de données réelles : '+URB+' et '+SES+', graphique II.1 ; <a href="'+RGPH_URL+'">rapport RGPH-5</a> et <a href="'+SES_URL+'">SESN</a> (références facultatives).'
    for n in (3,8,16):
        c=G[n-1]
        assert 5<=len(c['exercices'])<=10
        c['source']=c['source'].replace('Les données des activités sont fictives.','Les données fictives et les données officielles sont distinguées dans les activités.').replace('tous les exemples numériques sont fictifs','les exemples numériques non sourcés sont fictifs').replace('données fictives signalées, non anciennes épreuves','données fictives ou réelles sourcées, non anciennes épreuves')
