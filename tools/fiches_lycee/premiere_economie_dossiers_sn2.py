# -*- coding: utf-8 -*-
"""Deux dossiers sénégalais supplémentaires : prix/marchés et exploitation de documents.
Données primaires ANSD, calculs, commentaires, graphiques et questions originaux.
À appliquer après le premier lot de dossiers sénégalais.
"""
from .premiere_economie import table, svg_frame, svg_label,p
from .premiere_economie_dossiers_sn import mark, fr
from .modele import fig

IHPC="https://www.ansd.sn/sites/default/files/2026-11/IHPC_base2023_Octobre-26_.pdf#page=8"
BDEF="https://www.ansd.sn/sites/default/files/2026-12/Rapport%20BDEF%202025.pdf#page=17"

def sector_bars(title,items,cap,unit,maxval,decimals):
    """Graphique autonome à barres horizontales, origine zéro, valeurs explicites."""
    h=78+len(items)*35
    out=[svg_frame(360,h,title),svg_label(180,18,title,size=13),svg_label(180,35,unit,size=11)]
    for k,(label,value) in enumerate(items):
        y=46+k*35;w=value/maxval*190
        out.extend([svg_label(111,y+15,label,anchor="end",size=12),
                    f'<rect x="116" y="{y}" width="{w:.2f}" height="22" rx="3" fill="#326891"/>',
                    svg_label(122+w,y+15,fr(value,decimals),anchor="start",size=11)])
    out.extend([f'<path d="M116 40 V{h-20}" stroke="#20344a" stroke-width="1.5"/>',
                svg_label(116,h-7,"0",size=11),svg_label(239,h-7,"Source ANSD",size=11),"</svg>"])
    return fig("".join(out),cap)

def enrich_dossiers_sn2(courses):
    d={c["slug"]:c for c in courses}
    # Chapitre 1, section 1 : formation des prix ; ne pas déduire une courbe d'offre de prix isolés.
    prix=[("Dakar",358,358),("Diourbel",350,350),("Kaolack",400,400),("Kolda",365,360),("Saint-Louis",350,350),("Thiès",450,450)]
    mark(d["economie-prix-marches"],"Dossier Sénégal — comparaisons de prix du riz sur les marchés (ANSD)",
        p("<strong>Document statistique réel.</strong> Le tableau sélectionne un produit comparable : le riz brisé ordinaire local vendu au détail. Les montants sont des <strong>prix moyens de détail</strong> par région et par mois, en F CFA par kilogramme. Ils ne constituent ni des prix obligatoires, ni une courbe d’offre ou de demande.")+
        table(["Région","Sept. 2026 (F CFA/kg)","Oct. 2026 (F CFA/kg)"],[[a,b,c] for a,b,c in prix])+
        sector_bars("Prix du riz local, octobre 2026",[(a,c) for a,b,c in prix],"Prix moyens du même produit en octobre 2026. La longueur des barres est proportionnelle au prix unitaire ; le graphique ne révèle pas les quantités échangées.","F CFA par kilogramme",500,0)+
        p(f'Source : <a href="{IHPC}">ANSD, IHPC d’octobre 2026, base 100 en 2023, tableau 5 (p. 8 imprimée)</a>. Les données sont réelles ; aucun prix de novembre n’est extrapolé.')+
        p("<strong>Exemple résolu.</strong> En octobre, le prix observé à Thiès vaut 450 F CFA/kg, celui de Diourbel 350 F CFA/kg. L’écart absolu est de 100 F CFA/kg et l’écart relatif par rapport à Diourbel est 100/350 × 100 ≈ 28,57 %. Un achat fictif de 5 kg coûterait ainsi 2 250 F CFA à Thiès contre 1 750 F CFA à Diourbel, hors transport et autres frais. Un seul prix moyen ne prouve pas une différence de concurrence : approvisionnement, coûts, périodes, conditions de vente et composition de la collecte peuvent jouer. Pour expliquer la formation d’un prix, il faut aussi des informations sur les quantités offertes et demandées."),
        [
         ("Calcule la différence absolue et le taux de variation du prix moyen à Kolda entre septembre et octobre 2026. Compare la variation à celle de Kaolack.","Kolda : 360−365 = −5 F CFA/kg. Taux = (−5/365)×100 ≈ −1,37 %. Kaolack : 400−400 = 0 F CFA/kg, soit 0 %. C’est une évolution mensuelle du prix moyen ; le tableau ne permet pas de déduire la variation des quantités achetées."),
         ("À partir du tableau, un élève affirme : « À Thiès, le riz est plus cher car les vendeurs sont en monopole. » Vérifie le constat de prix pour octobre et critique la conclusion.","450 F CFA/kg à Thiès est supérieur aux moyennes de chacune des cinq autres régions du tableau. Mais le document ne donne pas le nombre de vendeurs, leurs parts, les coûts ou les quantités. L’existence d’un monopole n’est pas établie. Distinguer une observation chiffrée d’une explication qui doit être vérifiée par d’autres données.")
        ],
        f'Dossier supplémentaire réel : <a href="{IHPC}">ANSD, IHPC octobre 2026, tableau 5, p. 8</a>. Données régionales de prix du riz ordinaire local ; calculs originaux et achat fictif explicitement signalé.')

    # Méthodologie 1 : document mixte, texte de commentaire original et données de tableaux.
    prod=[16186.9,17660.8]; ca=[22694.9,24115.9]; va=[4370.9,5718.7]
    taux=lambda v:100*(v[1]-v[0])/v[0]
    mark(d["economie-methodologie-documents"],"Dossier Sénégal — exploiter un texte et un tableau sur les entreprises (ANSD)",
        p("<strong>Document A : commentaire pédagogique original.</strong> Les indicateurs des entreprises suivies par la BDEF progressent entre 2024 et 2025, mais ne mesurent pas la même chose. La production comptabilise la valeur de l’activité de production ; le chiffre d’affaires correspond aux ventes ; la valeur ajoutée mesure la richesse créée après déduction des consommations intermédiaires. Comparer les variations permet d’identifier une évolution, sans expliquer à lui seul les causes de cette évolution.")+
        table(["Document B : agrégat","2024","2025","Variation calculée"],[[label,fr(x[0]),fr(x[1]),fr(taux(x),1)+" %"] for label,x in [("Production",prod),("Chiffre d’affaires",ca),("Valeur ajoutée",va)]])+
        p("<strong>Unité :</strong> milliards de F CFA aux valeurs publiées. Champ : entreprises formelles suivies par la BDEF (secteur moderne), millésime définitif 2024 et provisoire 2025. Les variations résultent des montants arrondis du tableau.")+
        sector_bars("Entreprises : évolution 2024–2025",[("Production",taux(prod)),("Chiffre d’affaires",taux(ca)),("Valeur ajoutée",taux(va))],"Taux de variation calculés sur les montants publiés. Le graphique compare des variations relatives et non des montants. Il ne prouve pas de lien causal entre les indicateurs.","Variation entre 2024 et 2025 (%)",35,1)+
        p(f'Source : <a href="{BDEF}">ANSD, Banque de données économiques et financières (BDEF), édition 2025, conclusion (p. 12 imprimée)</a>, publiée en décembre 2026 ; 2025 provisoire.')+
        p("<strong>Exemple de réponse rédigée.</strong> La valeur ajoutée passe de 4 370,9 à 5 718,7 milliards de F CFA, soit +1 347,8 milliards et environ +30,8 %. Le taux de valeur ajoutée (VA/production × 100) est d’environ 27,00 % en 2024 et 32,38 % en 2025. Ce changement de 5,38 points traduit une part plus élevée de richesse créée dans la production valorisée. On ne peut pas identifier une hausse de productivité en volume ou généraliser à toutes les entreprises du Sénégal à partir de ces données agrégées seules."),
        [
         ("Présente le document B (nature, champ, dates, unité et source), puis calcule le taux de hausse du chiffre d’affaires de 2024 à 2025.","Tableau statistique ANSD/BDEF des entreprises formelles suivies, millésimes 2024 définitif et 2025 provisoire, milliards F CFA. Écart 24 115,9−22 694,9 = 1 421,0 milliards. Taux 1 421,0/22 694,9 × 100 ≈ +6,26 % (ou +6,3 % à un chiffre décimal)."),
         ("Compare les taux de variation de production et de valeur ajoutée, puis propose une phrase d’interprétation et une limite.","Production : environ +9,1 % ; VA : environ +30,8 %, soit un écart de 21,7 points de pourcentage (sur les valeurs arrondies). La valeur ajoutée progresse relativement davantage que la production valorisée. Cela ne démontre ni hausse de production réelle en volume ni amélioration pour chaque entreprise : il faut d’autres données sur les prix et les entreprises.")
        ],
        f'Dossier supplémentaire réel : <a href="{BDEF}">ANSD, BDEF, édition 2025, conclusion p. 12, 2024 définitif et 2025 provisoire</a>. Texte original et calculs à partir des chiffres institutionnels.')
