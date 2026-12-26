# -*- coding: utf-8 -*-
"""G7 : répartition mondiale de la population, données WPP 2024 (ONU).
Effectifs en milliers, tableau 1 du Population and Vital Statistics Report.
"""
from .modele import fig
URL = "https://unstats.un.org/unsd/demographic-social/products/vitstats/Sets/Series_A_2026.pdf#page=7"
TOTAL = (8091735,8161973)
ZONES = [
    ("Asie",4778004,4806898),
    ("Afrique",1480771,1515141),
    ("Europe",745603,745084),
    ("Amérique latine et Caraïbes",658892,663466),
    ("Amérique septentrionale",382903,385295),
    ("Océanie",45563,46089),
]
assert sum(x[2] for x in ZONES) == TOTAL[1]

def fr_int(n):
    return f"{n:,}".replace(",","\u202f")

def pct(n,tot):
    return f"{100*n/tot:.2f}".replace(".",",")

def tableau():
    rs = ''.join(f'<tr><td><strong>{a}</strong></td><td>{fr_int(b)}</td><td>{fr_int(c)}</td></tr>' for a,b,c in ZONES)
    return ('<div class="tbl"><table><tr><th>Grande région ONU</th><th>2023 (milliers d’hab.)</th><th>2024 (milliers d’hab.)</th></tr>'
            +rs+f'<tr><td><strong>Monde</strong></td><td>{fr_int(TOTAL[0])}</td><td>{fr_int(TOTAL[1])}</td></tr></table></div>')

def chart():
    # Axe commun de 0 à 60 %, origine à zéro ; un seul jeu de données.
    x0=22; factor=4.8
    rows=[]
    for i,(label,_,v) in enumerate(ZONES):
        y=49+i*39; share=v/TOTAL[1]*100
        rows.append(f'<text x="{x0}" y="{y}" font-size="12" font-weight="700" fill="#203b56">{label}</text>'
                     f'<rect x="{x0}" y="{y+6}" width="{share*factor:.2f}" height="13" rx="2" fill="#1e6b88"/>'
                     f'<text x="{x0+share*factor+6:.2f}" y="{y+17}" font-size="12" font-weight="700" fill="#203b56">{pct(v,TOTAL[1])} %</text>')
    ticks=''.join(f'<path d="M{x0+n*factor:.1f} 269v5" stroke="#60788e"/><text x="{x0+n*factor:.1f}" y="290" text-anchor="middle" font-size="11" fill="#203b56">{n}</text>' for n in range(0,61,10))
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 307" role="img" aria-label="Parts des six grandes régions de l’ONU dans la population mondiale en 2024" font-family="system-ui,sans-serif"><rect width="360" height="307" rx="8" fill="#fff"/><text x="12" y="19" font-size="14" font-weight="800" fill="#203b56">Population mondiale par grande région</text><text x="12" y="34" font-size="11" fill="#203b56">Part en % de la population au milieu de 2024</text>'+''.join(rows)+f'<path d="M{x0} 269H{x0+60*factor}" stroke="#60788e"/>'+ticks+'<text x="350" y="303" text-anchor="end" font-size="11" fill="#203b56">%</text></svg>',
               "Graphique original à partir des estimations ONU WPP 2024, tableau 1, Population and Vital Statistics Report 2026, p. 4. Les pourcentages sont calculés avant arrondi ; leur somme affichée peut différer légèrement de 100 %.")

def enrichir(geo):
    c=geo[6]
    c["retenir"] += [
       "En 2024, selon les estimations de l’ONU, l’Asie regroupe environ 58,9 % de la population mondiale ; l’Afrique 18,6 %.",
       "Les effectifs et les parts de population ne disent pas à eux seuls où les habitants se concentrent à l’intérieur d’une région."
    ]
    c["vocab"] += [
       "<b>Effectif</b> : nombre de personnes dans un territoire à une date donnée.",
       "<b>Part relative</b> : proportion du total mondial représentée par un territoire ; elle se calcule en divisant son effectif par ce total puis en multipliant par 100.",
       "<b>Point de pourcentage</b> : unité de différence entre deux parts exprimées en pourcentage (à distinguer du taux de variation d’un effectif)."
    ]
    c["sections"].append(("La répartition mondiale en chiffres : lecture du tableau de l’ONU",
      "<p>Le tableau ci-dessous présente des estimations au milieu de l’année, exprimées en milliers d’habitants, par grande région géographique de l’ONU. Les six régions sont disjointes : ne pas ajouter les sous-régions à leur région mère. Ces regroupements statistiques ne sont pas exactement identiques à tous les découpages continentaux usuels.</p>"
      +tableau()+chart()+
      "<p><strong class=\"study-key\">Exemple travaillé.</strong> Pour l’Asie en 2024, 4 806 898 ÷ 8 161 973 × 100 ≈ 58,89 %. Pour l’Afrique, 1 515 141 ÷ 8 161 973 × 100 ≈ 18,56 %. Les deux réunies totalisent environ 77,46 % de la population mondiale. La faible part d’une grande région ne signifie pas que chaque espace de cette région est peu peuplé.</p>"
      "<p>Les plus grands foyers asiatiques se concentrent notamment en Asie orientale et en Asie centrale et méridionale : les deux regroupements ONU comptent ensemble 1 656 115 + 2 146 282 = 3 802 397 milliers d’habitants en 2024, soit environ 46,59 % du monde. Il reste nécessaire d’étudier les cartes de densité et les contrastes locaux. Le Sahara et les littoraux d’Afrique, ou les métropoles et espaces désertiques d’Océanie, illustrent cette différence d’échelle.</p>"
      "<p><strong>Erreur fréquente.</strong> Un histogramme des parts régionales ne représente pas des densités : il ne contient aucune superficie. Pour calculer une densité, il faut la population et la superficie correspondant exactement au même territoire et à la même définition. Une faible densité moyenne ne démontre pas qu’aucune ville importante n’existe dans la région.</p>"))
    c["exercices"].append((
       '<div class="exercise-document"><p><strong>Commentaire de tableau — Les grands foyers de peuplement en 2024.</strong> Estimations en milliers d’habitants, source ONU, tableau 1.</p>'+tableau()+
       '<p><strong>1.</strong> Calcule les parts de l’Asie, de l’Afrique et de l’Europe en 2024. Classe-les et calcule les parts cumulées des deux premières.</p><p><strong>2.</strong> À partir de ces données, peut-on conclure que l’Asie est partout la région la plus dense ? Justifie.</p><p><strong>3.</strong> Rédige une phrase de synthèse qui distingue les deux échelles mondiale et régionale.</p></div>',
       '<p><strong>1.</strong> Asie : 4 806 898 ÷ 8 161 973 × 100 ≈ 58,89 % ; Afrique : 1 515 141 ÷ 8 161 973 × 100 ≈ 18,56 % ; Europe : 745 084 ÷ 8 161 973 × 100 ≈ 9,13 %. L’Asie arrive devant l’Afrique puis l’Europe. Les deux premières représentent 77,46 % du total mondial (calcul sur les effectifs avant arrondi).</p>'
       '<p><strong>2.</strong> Non : le tableau donne des effectifs, pas des superficies ni la localisation fine des habitants. Une densité nécessite une superficie ; une carte de densité des sous-régions est indispensable pour étudier les contrastes internes.</p>'
       '<p><strong>3.</strong> À l’échelle mondiale, la population se concentre surtout en Asie et en Afrique ; à l’intérieur d’une même région, les densités varient considérablement en fonction des milieux, de l’histoire et des activités.</p>'))
    c["exercices"].append((
       '<div class="exercise-document"><p><strong>Exercice corrigé — Parts relatives et évolutions : attention aux unités.</strong> Réutilise les effectifs de 2023 et 2024 du tableau ONU.</p>'
       '<p><strong>1.</strong> Calcule l’augmentation nette de la population en Asie et en Afrique entre les deux années, en milliers puis en millions d’habitants.</p><p><strong>2.</strong> Compare le taux de variation des deux effectifs et l’évolution de leur part mondiale en points de pourcentage.</p><p><strong>3.</strong> Pourquoi ces deux années ne suffisent-elles pas à prouver la cause de ces évolutions ou à prévoir celles de la décennie suivante ?</p></div>',
       '<p><strong>1.</strong> Asie : 4 806 898 − 4 778 004 = 28 894 milliers, soit 28,894 millions. Afrique : 1 515 141 − 1 480 771 = 34 370 milliers, soit 34,370 millions.</p>'
       '<p><strong>2.</strong> Asie : (28 894 ÷ 4 778 004) × 100 ≈ 0,60 % ; Afrique : (34 370 ÷ 1 480 771) × 100 ≈ 2,32 %. La part de l’Asie passe de 59,05 % à 58,89 %, soit environ −0,16 point ; celle de l’Afrique de 18,30 % à 18,56 %, soit environ +0,26 point. Ainsi un effectif peut augmenter tandis que sa part dans le monde diminue.</p>'
       '<p><strong>3.</strong> Deux observations permettent de décrire un écart, mais pas de distinguer accroissement naturel, migrations et ajustements d’estimation. Il faut d’autres années et indicateurs de natalité, mortalité et migrations, puis une méthode de projection explicitant ses hypothèses. Les séries antérieures et les projections ne doivent pas être confondues.</p>'))
    # Le dossier ANSD déjà présent utilise des données réelles : préciser la portée.
    if "Les données des activités sont fictives." in c["source"]:
        c["source"] = c["source"].replace("Les données des activités sont fictives.","Les exemples explicitement fictifs se distinguent des tableaux réels ANSD et ONU, dont les dates et unités sont indiquées.")
    c["source"] += ' Référence complémentaire facultative : <a href="'+URL+'">ONU, Population and Vital Statistics Report 2026, tableau 1, p. 4 (PDF p. 7), estimations de milieu d’année 2023–2024 issues de WPP 2024</a>. Graphique et calculs pédagogiques originaux.'
    return geo
