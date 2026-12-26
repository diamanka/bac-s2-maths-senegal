# -*- coding: utf-8 -*-
"""Dossier G11 : mutations de l'agriculture tropicale, exemple sénégalais.
Données publiques MASAE/DAPSA dans le bulletin ANSD d'avril 2026 ; pas de causalité inférée.
"""
from .modele import fig
URL = "https://www.ansd.sn/sites/default/files/2026-07/BULLETIN_AVRIL_2026_VF.pdf#page=9"
SAED = "https://saed.sn/projet-ppri"

NATIONAL = [("2024/25 (révisée)",239977,3943,946209),("2025/26 (définitive)",254404,3741,951671)]
REGIONS = [("Saint-Louis",67141,5967,400630),("Kolda",94861,2830,268432),("Sénégal (total)",254404,3741,951671)]

def fmt(n): return f"{n:,}".replace(",", "\u202f")
def pct(a,b): return f"{100*(b-a)/a:+.1f}".replace(".",",").replace("-","−")
def part(n,t): return f"{100*n/t:.1f}".replace(".",",")

def table(rows,header):
    body=''.join(f'<tr><td><strong>{name}</strong></td><td>{fmt(s)}</td><td>{fmt(r)}</td><td>{fmt(p)}</td></tr>' for name,s,r,p in rows)
    return '<div class="tbl"><table><thead><tr><th>'+header+'</th><th>Superficie (ha)</th><th>Rendement (kg/ha)</th><th>Production (t)</th></tr></thead><tbody>'+body+'</tbody></table></div>'

def chart():
    # Comparaison de trois niveaux ; base commune zéro et axe gradué en kg/ha.
    x0=22; scale=0.042; ymax=207
    rows=[]
    for i,(name,_,r,_) in enumerate(REGIONS):
        y=49+i*51
        color="#257a60" if i<2 else "#3e5b7a"
        rows.append(f'<text x="{x0}" y="{y}" font-size="13" font-weight="700" fill="#203650">{name}</text>'
                    f'<rect x="{x0}" y="{y+6}" width="{r*scale:.2f}" height="18" rx="3" fill="{color}"/>'
                    f'<text x="{x0+r*scale+7:.2f}" y="{y+20}" font-size="12" font-weight="700" fill="#203650">{fmt(r)}</text>')
    ticks=''.join(f'<path d="M{x0+n*scale:.1f} {ymax}v5" stroke="#60788e"/><text x="{x0+n*scale:.1f}" y="224" text-anchor="middle" font-size="11" fill="#203650">{fmt(n)}</text>' for n in range(0,6001,2000))
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 245" role="img" aria-label="Rendement rizicole de Saint-Louis, Kolda et de l’ensemble du Sénégal, campagne 2025-2026" font-family="system-ui,sans-serif"><rect width="360" height="245" rx="8" fill="#fff"/><text x="12" y="19" font-size="14" font-weight="800" fill="#203650">Riz : des rendements contrastés</text><text x="12" y="35" font-size="11" fill="#203650">Campagne 2025/26, kg par hectare</text>'+''.join(rows)+f'<path d="M{x0} {ymax}H{x0+6500*scale}" stroke="#60788e"/>'+ticks+'<text x="350" y="240" text-anchor="end" font-size="11" fill="#203650">kg/ha</text></svg>',
               'Graphique original, d’après les données MASAE/DAPSA publiées par l’ANSD (tableau I.1-2, p. 8). Les valeurs régionales sont des moyennes ; la barre nationale représente toutes les régions et non une troisième région.')

def enrichir(geo):
    c=geo[10]
    c['retenir'] += [
        'La modernisation agricole peut modifier à la fois la surface, le rendement, les coûts, le calendrier des cultures et les débouchés ; une seule statistique ne mesure pas tous les effets.',
        'Au Sénégal, entre 2024/25 et 2025/26, le riz produit augmente légèrement (+0,6 %) alors que son rendement moyen diminue (−5,1 %), grâce à une superficie déclarée plus importante (+6,0 %).'
    ]
    c['vocab'] += [
        '<b>Rendement agricole</b> : production par unité de surface (ici kg/ha) ; il ne se confond pas avec le volume total produit.',
        '<b>Aménagement hydro-agricole</b> : organisation de terres et infrastructures permettant de conduire, répartir et évacuer l’eau pour l’agriculture.',
        '<b>Contre-saison</b> : période de culture en dehors de la campagne principale de pluies ; l’irrigation peut permettre certaines cultures durant cette période.'
    ]
    # Nuancer une ancienne formulation générale sans toucher les exercices déjà présents.
    title,body=c['sections'][0]
    c['sections'][0]=(title,body.replace('Ces changements augmentent les rendements là où ils sont appliqués.','Ces changements peuvent accroître les rendements lorsqu’ils sont adaptés au milieu, mais le résultat dépend aussi de la météo, du sol, de la conduite des cultures et de l’accès aux ressources.'))
    c['sections'].append(('Étude de cas : riziculture, surface et rendement au Sénégal',
        '<p><strong class="study-key">Question centrale :</strong> une augmentation de la récolte prouve-t-elle forcément que les techniques agricoles se sont améliorées ? Il faut séparer les surfaces cultivées, le rendement par hectare et le volume de production. Les statistiques suivantes concernent le riz de tous modes de culture (pluvial, irrigué et de contre-saison), non la seule riziculture irriguée.</p>'
        +table(NATIONAL,'Campagne au Sénégal')+
        '<p><strong>Calcul travaillé.</strong> Le rendement est la production en tonnes multipliée par 1 000 puis divisée par la superficie en hectares. Pour 2025/26 : 951 671 × 1 000 ÷ 254 404 ≈ 3 741 kg/ha, soit 3,74 t/ha. Les rendements du tableau sont arrondis ; un produit superficie × rendement arrondi peut légèrement différer du volume publié.</p>'
        '<p>La superficie progresse de 14 427 ha (environ '+pct(239977,254404)+' %) mais le rendement baisse de 202 kg/ha (environ '+pct(3943,3741)+' %). La production augmente seulement de 5 462 t ('+pct(946209,951671)+' %). L’effet arithmétique positif de la superficie compense la baisse de rendement ; ces deux années ne révèlent pas à elles seules la cause de ces changements.</p>'
        '<p><strong>Deux espaces de production.</strong> Saint-Louis se distingue par le rendement moyen observé, tandis que Kolda déclare une superficie rizicole plus grande. Dans les deux cas, les résultats varient entre exploitations et systèmes de culture.</p>'
        +table(REGIONS,'Espace, 2025/26')+chart()+
        '<p>Saint-Louis représente environ '+part(400630,951671)+' % de la récolte nationale pour '+part(67141,254404)+' % de la superficie ; Kolda '+part(268432,951671)+' % pour '+part(94861,254404)+' %. Le tableau ne permet pas de déduire la part irriguée de chaque région ni d’attribuer tous les écarts à une technique unique.</p>'))
    c['sections'].append(('Aménagement de la vallée : de la technique aux conditions de vie',
        '<p>Dans les départements de Dagana et de Podor, le projet de riziculture irriguée PPRI, prévu de 2021 à 2029 selon la SAED, combine remise en état des dispositifs hydrauliques, amélioration des équipements agricoles, conseil aux producteurs et suivi. Son but annoncé est d’améliorer la productivité ainsi que la sécurité alimentaire. Ces orientations ne constituent pas une preuve de réussite : l’évaluation exige des données avant et après intervention.</p>'
        '<div class="tbl"><table><thead><tr><th>Transformation</th><th>Effet attendu et indicateur à observer</th></tr></thead><tbody>'
        '<tr><td><strong>Irrigation et drainage</strong></td><td>Meilleure régularité de l’eau ; suivre rendement, eau utilisée et qualité des sols.</td></tr>'
        '<tr><td><strong>Matériel et entretien</strong></td><td>Opérations plus rapides ; examiner heures de travail, coûts et pannes.</td></tr>'
        '<tr><td><strong>Conseil et organisation</strong></td><td>Meilleure conduite des cultures et vente ; vérifier accès des petites exploitations, notamment des femmes et des jeunes.</td></tr>'
        '<tr><td><strong>Stockage et transformation</strong></td><td>Réduire les pertes et améliorer la commercialisation ; observer volumes vendus et marge nette.</td></tr></tbody></table></div>'
        '<p><strong class="study-key">Bilan.</strong> La croissance du volume récolté peut contribuer à la sécurité alimentaire, mais elle ne garantit ni la rentabilité d’une exploitation ni un meilleur accès de toutes les familles aux aliments. Il faut prendre en compte coûts, revenus, accès à la terre, risques environnementaux, prix de vente et achats des ménages.</p>'))
    c['exercices'].append((
        '<div class="exercise-document"><p><strong>Commentaire de tableau — La dynamique de la production de riz.</strong> Données MASAE/DAPSA, bulletin ANSD avril 2026, deux campagnes agricoles.</p>'+table(NATIONAL,'Campagne au Sénégal')+
        '<p><strong>1.</strong> Calcule les variations relatives de la superficie, du rendement et de la production entre les deux campagnes.</p><p><strong>2.</strong> Explique le paradoxe apparent : la production augmente alors que le rendement recule. Justifie à partir des données.</p><p><strong>3.</strong> Peut-on conclure que la productivité de la riziculture irriguée a diminué ? Indique deux informations supplémentaires nécessaires.</p></div>',
        '<p><strong>1.</strong> Superficie : (254 404 − 239 977) ÷ 239 977 × 100 ≈ '+pct(239977,254404)+' %. Rendement : (3 741 − 3 943) ÷ 3 943 × 100 ≈ '+pct(3943,3741)+' %. Production : (951 671 − 946 209) ÷ 946 209 × 100 ≈ '+pct(946209,951671)+' %.</p>'
        '<p><strong>2.</strong> Production = superficie × rendement (unités cohérentes). La hausse de surface compense le recul du rendement moyen. Cela décrit la variation nationale observée, non les décisions de chaque exploitant ni la cause du recul du rendement.</p>'
        '<p><strong>3.</strong> Non : les données réunissent riz pluvial, irrigué et de contre-saison. Pour étudier l’effet de l’irrigation il faudrait, par exemple, des superficies et rendements par système de culture, le niveau de pluies et d’accès à l’eau, ainsi que l’utilisation des intrants. Le rendement ne mesure d’ailleurs pas tous les aspects de la productivité économique.</p>'))
    c['exercices'].append((
        '<div class="exercise-document"><p><strong>Sujet type — Les mutations agricoles : des résultats inégalement répartis.</strong> Campagne 2025/26, statistiques MASAE/DAPSA du riz (Saint-Louis, Kolda et Sénégal).</p>'+table(REGIONS,'Espace')+
        '<p><strong>1.</strong> Calcule le rendement en t/ha pour Saint-Louis et Kolda, puis la part des deux régions dans la production nationale.</p><p><strong>2.</strong> Compare surfaces et rendements. Propose un facteur possible de différence et explique comment le vérifier.</p><p><strong>3.</strong> Rédige une courte argumentation : pourquoi des aménagements modernes doivent-ils être associés à des mesures économiques et sociales ?</p></div>',
        '<p><strong>1.</strong> Saint-Louis : 5 967 kg/ha = 5,967 t/ha ; Kolda : 2 830 kg/ha = 2,830 t/ha. Parts de production : 400 630 ÷ 951 671 × 100 ≈ '+part(400630,951671)+' % et 268 432 ÷ 951 671 × 100 ≈ '+part(268432,951671)+' %. Ensemble : (400 630 + 268 432) ÷ 951 671 × 100 ≈ '+part(400630+268432,951671)+' %.</p>'
        '<p><strong>2.</strong> Kolda déclare plus de superficie (94 861 contre 67 141 ha) mais Saint-Louis a un rendement moyen environ 2,11 fois plus élevé. Une hypothèse serait une différence de maîtrise de l’eau ; pour la vérifier, comparer des parcelles similaires, leur système de culture, la disponibilité de l’eau, les variétés, la météo, le sol et les intrants. On ne peut pas inférer cette cause du seul tableau.</p>'
        '<p><strong>3. Proposition de rédaction.</strong> Les aménagements hydrauliques et la mécanisation peuvent réduire certains risques et améliorer les récoltes. Cependant, une hausse de rendement peut aller de pair avec une hausse des charges ou une concentration des terres. Le conseil, les organisations de producteurs, l’accès équitable aux terres et marchés, le stockage et la gestion durable de l’eau rendent les transformations plus accessibles et plus durables. Les indicateurs pertinents sont donc la récolte mais aussi la marge nette, les pertes, l’accès aux ressources et la sécurité alimentaire.</p>'))
    c['source']=c['source'].replace('Les données des activités sont fictives.','Les exercices indiqués comme fictifs sont à distinguer des données réelles du dossier rizicole.').replace('tous les exemples numériques sont fictifs','les anciens exemples numériques sont fictifs')
    c['source']+=' Sources complémentaires facultatives : <a href="'+URL+'">ANSD, bulletin mensuel d’avril 2026, tableau I.1-2 p. 8 (PDF p. 9), résultats MASAE/DAPSA définitifs 2025/26 et révisés 2024/25</a> ; <a href="'+SAED+'">SAED, projet PPRI dans Dagana et Podor : objectifs et composantes</a>. Graphique, commentaire et exercices originaux.'
    return geo
