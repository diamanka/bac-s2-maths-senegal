# -*- coding: utf-8 -*-
"""CNHG, leçon G20 — réseaux de transport : étude de données sénégalaises."""
from .premiere_svt_complements import p, T, svg
from .premiere_hg_approfondir_types import dossier
from .premiere_geo_filieres_2026 import tx, refs
from .modele import fig

ANSD='https://www.ansd.sn/sites/default/files/2026-02/SESN%202024.pdf'
ROADS=[(2014,66.0),(2016,76.8),(2018,80.9),(2020,83.4),(2022,84.2),(2023,82.0),(2024,79.0)]
AIR=[('Mouvements des avions',31650,29933),('Passagers',3088018,3011067),('Fret (tonnes)',38624,39922)]
def fr(v,n=1):
    return f'{v:,.{n}f}'.replace(',',' ').replace('.',',')
def change(a,b):
    return (b-a)*100/a

def roads():
    b=tx(12,21,'État des routes revêtues au Sénégal',14,800)+tx(12,39,'Part en bon ou moyen état (%)',12)
    xf=lambda yr: 44+(yr-2014)*28
    yf=lambda v: 206-v*1.50
    for v in range(0,101,20):
        y=yf(v)
        b+=f'<path d="M44 {y}H324" stroke="#cad6df" stroke-dasharray="3 3"/>'+tx(36,y+4,str(v),12,500,'end')
    b+='<path d="M44 56V206H324" stroke="#30455b" stroke-width="1.5" fill="none"/>'
    b+='<polyline points="'+ ' '.join(f'{xf(yr):.1f},{yf(v):.1f}' for yr,v in ROADS)+'" fill="none" stroke="#216d8b" stroke-width="3"/>'
    for yr,v in ROADS:
        b+=f'<circle cx="{xf(yr)}" cy="{yf(v):.1f}" r="3.5" fill="#216d8b"/>'
    for yr in [2014,2016,2018,2020,2022,2024]:
        b+=tx(xf(yr),224,str(yr),11,600,'middle')
    b+=tx(xf(2014)+8,yf(66.)+15,'66,0 %',12,800,'start')
    for yr,v,offset in [(2022,84.2,-11),(2024,79.,17)]:
        b+=tx(xf(yr),yf(v)+offset,fr(v)+' %',12,800,'middle')
    return fig(svg('Sénégal : part des routes revêtues en bon ou moyen état, 66 % en 2014, 84,2 % en 2022 et 79 % en 2024.',b,240),'Graphique original à partir de la SES nationale 2024, graphique XXIII.1, source AGEROUTE. Les points sélectionnés sont espacés suivant les années réelles ; la courbe ne mesure pas les kilomètres de route.')

def air():
    b=tx(12,21,'Trafic aérien : évolution 2024/2023',14,800)+tx(12,39,'Taux de variation (%)',12)
    zero=190; scale=24
    for i,(l,a,c) in enumerate(AIR):
        y=57+i*50; v=change(a,c); d=v*scale
        b+=tx(12,y,l,13,800)+f'<rect x="{zero+min(d,0):.2f}" y="{y+8}" width="{abs(d):.2f}" height="20" rx="3" fill="{("#216d8b" if v>0 else "#9d5027")}"/>'
        b+=tx(zero+d+(6 if v>0 else -6),y+23,('+' if v>0 else '−')+fr(abs(v))+' %',12,800,'start' if v>0 else 'end')
        b+=f'<path d="M{zero} {y+5}v25" stroke="#30455b" stroke-width="1.5"/>'
    b+='<path d="M46 196H286" stroke="#30455b"/>'
    for v in [-6,-4,-2,0,2,4]:
        x=zero+v*scale
        b+=f'<path d="M{x} 196v4" stroke="#30455b"/>'+tx(x,213,str(v).replace('-','−'),12,500,'middle')
    return fig(svg('Trafic aérien : mouvements −5,4 %, passagers −2,5 %, fret +3,4 % en 2024 par rapport à 2023.',b,227),'Graphique original d’après le tableau XXIII.2 (ANSD, SES 2024, données AIBD). Il présente des variations relatives et non des volumes de même unité.')

def enrichir(G):
    c=G[19]
    assert c['slug']=='geo-20' and len(c['exercices'])==7
    c['retenir']=[s.replace('Les réseaux sont inégalement répartis : ils sont denses dans les pays riches et autour des grandes villes, plus rares dans les zones rurales des pays pauvres.','Les réseaux sont inégalement répartis : leur densité et leur qualité dépendent notamment du relief, de la population, des investissements publics et privés et des activités desservies. Un tracé routier ne garantit pas une bonne accessibilité.') for s in c['retenir']]
    c['sections'].append(('Étude de cas : routes et accessibilité au Sénégal',p('Un réseau est un ensemble de <strong>nœuds</strong> (carrefours, gares, ports) et de <strong>liaisons</strong>. Sa longueur décrit l’étendue des infrastructures ; leur état, le temps de trajet, la fréquence et le prix des transports renseignent sur la qualité de l’accès. Selon l’ANSD, le réseau routier classé comptait 16 481 km en 2024. Il comprenait 6 569 km de routes revêtues et 9 912 km de routes non revêtues.')+roads()+T(['Qualité du réseau','2023','2024'],[['Routes revêtues en bon ou moyen état','82 %','79 %'],['Routes non revêtues en bon ou moyen état','56 %','50 %']])+p('La part des routes revêtues en bon ou moyen état a augmenté de 2014 à 2022 puis reculé de <strong>5,2 points de pourcentage</strong> entre 2022 et 2024. En 2024, les deux types de routes n’ont pas le même niveau de service. L’entretien importe autant que l’extension : une route dégradée peut ralentir la circulation et renchérir le coût du transport. Comparer les territoires exige aussi des données régionales sur distances, dessertes et coûts.')))
    c['sections'].append(('Étude de cas : distinguer flux, qualité et vitesse',p('Un même nœud peut relier des personnes et des marchandises : les aéroports assurent des déplacements et des échanges de fret, tandis que les ports et les gares s’insèrent dans des chaînes multimodales. Le volume de personnes et celui des marchandises ne s’expriment pas dans la même unité.')+T(['Trafic aérien','2023','2024'],[[l,fr(a,0),fr(b,0)] for l,a,b in AIR])+air()+p('La fréquentation aérienne et les mouvements d’avions ont reculé en 2024 alors que le tonnage du fret a augmenté. Ce contraste montre que la demande de transport de marchandises et celle de passagers peuvent évoluer différemment. Les variations n’établissent pas, à elles seules, une cause ni la rentabilité d’une infrastructure. Une hausse du fret en tonnes ne renseigne pas directement sur sa valeur marchande.')))
    c['exercices'].append(dossier('État des routes et accessibilité','Données réelles : ANSD, SES nationale 2024, chapitre XXIII, graphique XXIII.1 et texte p. 184.', ['Part en bon ou moyen état','2023','2024'],[['Routes revêtues','82 %','79 %'],['Routes non revêtues','56 %','50 %']],['Calcule la différence 2024–2023 en points pour chaque catégorie.','Compare les deux catégories en 2024.','Propose deux autres indicateurs qui permettraient d’apprécier l’accessibilité d’un village.'],[('Variation','Routes revêtues : 79 − 82 = −3 points. Non revêtues : 50 − 56 = −6 points. Ce sont des points de pourcentage, pas des taux de recul.'),('Comparaison','La part en bon ou moyen état est de 29 points plus élevée pour le réseau revêtu (79 − 50). Les deux catégories ont des longueurs différentes ; ces parts ne s’additionnent pas.'),('Compléments','Temps de déplacement vers les services de santé ou les marchés, fréquence des véhicules, coût du trajet, accessibilité pendant l’hivernage. Ces données précisent les conditions réelles de mobilité.')]))
    c['exercices'].append(dossier('Comparer les flux aériens','Données réelles : ANSD, SES nationale 2024, tableau XXIII.2, AIBD. Les volumes de fret sont exprimés en tonnes.', ['Indicateur','2023','2024'],[[l,fr(a,0),fr(b,0)] for l,a,b in AIR],['Calcule les évolutions annuelles des passagers et du fret.','Explique pourquoi additionner passagers et tonnes serait incorrect.','Rédige un bref commentaire nuancé des résultats.'],[('Calcul','Passagers : (3 011 067 − 3 088 018) ÷ 3 088 018 × 100 ≈ −2,5 %. Fret : (39 922 − 38 624) ÷ 38 624 × 100 ≈ +3,4 %.'),('Unités','Les passagers sont dénombrés, le fret est une masse. Les variations relatives permettent de comparer leurs dynamiques ; les niveaux ne s’additionnent pas.'),('Commentaire','Entre 2023 et 2024, le transport de personnes recule tandis que le transport de marchandises, mesuré en masse, se développe. Les motifs de voyage, les types de marchandises et les coûts sont nécessaires pour expliquer le contraste.')]))
    refs(c,'ANSD, Situation économique et sociale du Sénégal, édition 2024, chap. XXIII, p. 184–185 (graphiques XXIII.1–2, tableau XXIII.2)',ANSD)
    c['source']=c['source'].replace('tous les exemples numériques sont fictifs','les anciens exemples fictifs sont conservés ; les nouveaux dossiers indiquent leur source réelle')
