# -*- coding: utf-8 -*-
"""Dossiers chiffrés sénégalais, trois fiches d'économie de Première L2.
Données statistiques publiées par ANSD/BCEAO, calculs et activités originaux.
À appliquer après les compléments visuels historiques.
"""
from html import escape
from .modele import fig
from .premiere_economie import table, svg_frame, svg_label, p

PRIX="https://www.ansd.sn/sites/default/files/2026-05/EVOLTION%20ANNUELLE%20IHPC%202025.pdf#page=6"
CN="https://www.ansd.sn/sites/default/files/2026-09/Note_analyse_CN_provisoire_2025_vf_1.pdf#page=12"
BCEAO="https://downloads.bceao.int/sites/default/files/2026-12/Bulletin%20Trimestriel%20des%20Statistiques%20-%20Septembre%202026.pdf#page=12"
def fr(x,n=1):
    return f"{x:,.{n}f}".replace(",","\u202f").replace(".",",")
def hist(title,labels,values,cap,unit,maxval,decimals=1):
    # Barres horizontales, origine zéro pour toutes les mesures
    h=95+len(labels)*44
    out=[svg_frame(360,h,title),svg_label(180,20,title,size=13),svg_label(180,40,unit,size=11)]
    for k,(label,value) in enumerate(zip(labels,values)):
        y=51+k*44; w=value/maxval*167
        out.extend([svg_label(121,y+16,label,anchor="end",size=11),
                    f'<rect x="126" y="{y}" width="{w:.2f}" height="26" rx="3" fill="#326891"/>',
                    svg_label(132+w,y+17,fr(value,decimals),anchor="start",size=11)])
    out.extend([f'<path d="M126 45 V{h-36}" stroke="#20344a" stroke-width="1.5"/>',
                svg_label(126,h-20,"0",size=11),svg_label(180,h-4,"Données ANSD, graphique pédagogique",size=11),"</svg>"])
    return fig("".join(out),cap)
def m2_graph():
    # 3T 2026: données publiées dans le bulletin, provisoires
    vals=[3405,5971,2874.5]; total=sum(vals)
    x=20; out=[svg_frame(360,165,"Sénégal : répartition de M2 à fin septembre 2026"),svg_label(180,19,"M2 Sénégal, fin septembre 2026",size=14),svg_label(180,38,"12 250,5 milliards F CFA (provisoire)",size=12)]
    for v,col in zip(vals,["#386c9a","#0e7955","#995522"]):
        w=320*v/total
        out.append(f'<rect x="{x:.2f}" y="48" width="{w:.2f}" height="36" fill="{col}"/>')
        out.append(svg_label(x+w/2,70,fr(100*v/total)+" %",color="#fff",size=12))
        x+=w
    endpoint=20+320*(vals[0]+vals[1])/total
    out.extend([f'<path d="M20 88 V100 H{endpoint:.2f} V88" stroke="#20344a" stroke-width="1.5" fill="none"/>',svg_label((20+endpoint)/2,116,"M1 : 9 376,0",size=12),svg_label(180,137,"Bleu : espèces · Vert : dépôts transférables",size=11),svg_label(180,152,"Orange : autres dépôts inclus",size=11),"</svg>"])
    return fig("".join(out),"Parts calculées à partir des chiffres BCEAO : le total des trois bandes est M2. M1 correspond aux bandes bleue et verte (76,5 % environ).")

def mark(c,title,body,exos,source):
    c["sections"].append((title,body))
    c["exercices"].extend((q,p(a)) for q,a in exos)
    c["sous"]="Fiche leçon · Première L2 · Économie générale · "+str(len(c["exercices"]))+" exercices corrigés"
    c["source"]+=" "+source

def enrich(courses):
    d={c["slug"]:c for c in courses}
    # Consommation, OP1 et OP3 : pouvoir d'achat et poids budgétaire.
    mark(d["economie-consommation-epargne"],"Dossier Sénégal — pouvoir d’achat et inflation annuelle (ANSD, 2025)",
        p("<strong>Document statistique réel.</strong> L’IHPC est l’indice harmonisé des prix à la consommation. Les données suivantes sont des variations de prix moyennes annuelles au Sénégal, non des variations de revenu ni des parts budgétaires.")+
        table(["Indicateur","Taux publié"],[["Inflation nationale, 2023","+5,9 %"],["Inflation nationale, 2024","+0,8 %"],["Inflation nationale, 2025","+1,4 %"],["Alimentation et boissons non alcoolisées, 2025","+2,2 %"],["Transport, 2025","+1,5 %"]])+
        hist("Inflation annuelle au Sénégal",["2023","2024","2025"],[5.9,.8,1.4],"Les barres sont les variations annuelles de l’indice général. La hausse de prix a ralenti de 2023 à 2024, puis légèrement accéléré en 2025 ; elle n’est pas devenue négative.","Taux annuel (%)",6.5)+
        p(f'Source : <a href="{PRIX}">ANSD, Évolution annuelle de l’IHPC 2025, pp. 5–6 imprimées</a> (publication 2026).')+
        p("<strong>Exemple résolu, revenu fictif.</strong> Supposons qu’un revenu nominal moyen augmente de 2,5 % entre 2024 et 2025. Avec l’inflation annuelle de 1,4 %, le coefficient de pouvoir d’achat est 1,025/1,014 ≈ 1,01085 : hausse réelle d’environ 1,08 %. Si le ménage consomme un panier différent du panier national de référence, sa propre évolution peut s’écarter de cette estimation. Le taux de +2,2 % de l’alimentation ne veut pas dire que sa part dans les dépenses est 2,2 %."),
        [
         ("Entre 2024 et 2025, calcule la variation du taux d’inflation en points, puis explique si les prix moyens ont baissé.","1,4 − 0,8 = +0,6 point de pourcentage. Les prix moyens ont augmenté dans les deux années ; la hausse annuelle s’est accélérée en 2025. Un taux d’inflation plus faible n’implique pas que le niveau des prix baisse."),
         ("Le revenu moyen d’un ménage fictif est inchangé entre 2024 et 2025. Estime la variation du pouvoir d’achat avec l’IHPC national, puis celle d’un budget fictif consacré exclusivement à l’alimentation.","Pour l’indice global : (1/1,014−1)×100 ≈ −1,38 %. Pour le panier exclusivement alimentaire : (1/1,022−1)×100 ≈ −2,15 %. Le second scénario est une illustration simplifiée, pas une mesure d’un ménage sénégalais réel.")
        ],
        f'Dossier supplémentaire réel : <a href="{PRIX}">ANSD, évolution annuelle IHPC 2025, pp. 5–6</a>, Sénégal, publication 2026. Revenu des exemples fictif ; chiffres d’inflation réels.')
    # Investissement, OP1 : taux moyen et marginal.
    years=["2023","2024","2025"]; pib=[20397.5,22512.8,24794.0]; fbcf=[6342.1,6120.3,5539.9]
    ratios=[100*f/y for f,y in zip(fbcf,pib)]
    mark(d["economie-investissement"],"Dossier Sénégal — taux d’investissement fixe (ANSD, base 2021)",
        p("<strong>Document statistique réel, comptes 2025 provisoires.</strong> Les valeurs annuelles ci-dessous sont toutes exprimées aux prix courants, en milliards de francs CFA. Le taux moyen se calcule en divisant la FBCF par le PIB de la même année. Ne pas mélanger ces données avec des volumes chaînés ou une publication de l’ancienne base 2014.")+
        table(["Année","PIB (Md F CFA)","FBCF (Md F CFA)","FBCF/PIB (%)"],[[y,fr(g),fr(f),fr(t,2)] for y,g,f,t in zip(years,pib,fbcf,ratios)])+
        hist("Sénégal : FBCF / PIB",years,ratios,"Taux moyens calculés sur la base de l’édition ANSD publiée en septembre 2026 ; les barres montrent des parts nominales, et non le taux de croissance de la FBCF.","Part du PIB (%)",35,2)+
        p(f'Source : <a href="{CN}">ANSD, Note d’analyse des comptes provisoires 2025, base 2021, tableau 7, p. 11 imprimée</a>. Données susceptibles de révision.')+
        p("<strong>Exemple résolu :</strong> en 2025, 5 539,9 / 24 794,0 × 100 ≈ 22,34 %. De 2024 à 2025, la variation de FBCF nominale est −580,4 Md F CFA ; celle du PIB nominal est +2 281,2 Md F CFA. Le taux marginal (convention du cours ΔFBCF/ΔPIB × 100) vaut environ −25,44 %. Il est négatif ici parce que les deux variations ont des signes opposés. Ce ratio n’est ni un taux de croissance ni un indicateur de causalité."),
        [
         ("Calcule la différence, en points, du taux moyen d’investissement entre 2023 et 2025. Interprète le résultat.","22,34 − 31,09 ≈ −8,75 points (calcul exact à partir des valeurs non arrondies). La part de FBCF dans le PIB nominal diminue entre les deux années. On ne peut pas attribuer ce recul à une cause à partir de ces seules données."),
         ("Calcule le taux de variation de la FBCF nominale entre 2024 et 2025. Compare ce taux au taux marginal d’investissement du dossier.","(5 539,9 − 6 120,3)/6 120,3 × 100 ≈ −9,48 %. Le taux marginal de −25,44 % divise la variation de FBCF par la variation de PIB ; les deux ratios répondent à des questions distinctes. Ni l’un ni l’autre ne mesure directement la variation réelle de volume.")
        ],
        f'Dossier supplémentaire réel : <a href="{CN}">ANSD, comptes provisoires 2025 (base 2021), tableau 7, p. 11</a>. Valeurs aux prix courants, ratios originaux.')
    # Monnaie, OP4 et OP5 : agrégats nationaux.
    mark(d["economie-monnaie-credit"],"Dossier Sénégal — lire M1 et M2 dans le bulletin BCEAO",
        p("<strong>Document statistique réel.</strong> Les chiffres de monnaie au sens large du Sénégal sont des encours en fin de trimestre, en milliards de F CFA. Septembre 2026 est provisoire. Il ne faut pas additionner des encours successifs pour mesurer une monnaie créée durant l’année.")+
        table(["Agrégat","Sept. 2025","Sept. 2026 (p)"],[["Circulation fiduciaire","3 117,2","3 405,0"],["Dépôts transférables","5 052,5","5 971,0"],["M1","8 169,7","9 376,0"],["Autres dépôts inclus dans M2","2 590,9","2 874,5"],["M2","10 760,6","12 250,5"]])+
        m2_graph()+
        p(f'Source : <a href="{BCEAO}">BCEAO, Bulletin trimestriel des statistiques, troisième trimestre 2026, tableau 2.2.g Sénégal, p. 11 imprimée</a> (p = provisoire).')+
        p("<strong>Exemple résolu :</strong> fin septembre 2026, M1 = 3 405,0 + 5 971,0 = 9 376,0 Md F CFA. M2 = 9 376,0 + 2 874,5 = 12 250,5 Md F CFA. La part de M1 dans M2 est 9 376,0/12 250,5 × 100 ≈ 76,54 %. Le reste correspond aux autres dépôts inclus dans M2 ; M1 n’est pas à ajouter une seconde fois."),
        [
         ("Calcule la variation absolue puis relative de M2 entre septembre 2025 et septembre 2026.","Variation absolue : 12 250,5 − 10 760,6 = 1 489,9 Md F CFA. Taux : 1 489,9/10 760,6 × 100 ≈ +13,85 %, cohérent avec le +13,8 % arrondi publié. C’est une comparaison des stocks à deux dates, non le total des transactions de l’année."),
         ("Calcule la part des dépôts transférables et celle des autres dépôts dans M2 fin septembre 2026 ; indique la plus grande catégorie.","5 971,0/12 250,5 × 100 ≈ 48,74 % ; 2 874,5/12 250,5 × 100 ≈ 23,46 %. La circulation fiduciaire représente environ 27,79 %. Les dépôts transférables sont la catégorie la plus importante. Les parts arrondies peuvent totaliser 99,99 %.")
        ],
        f'Dossier supplémentaire réel : <a href="{BCEAO}">BCEAO, Bulletin trimestriel 3T2026, tableau 2.2.g, p. 11</a>. Données 3T2026 provisoires, calculs originaux.')
