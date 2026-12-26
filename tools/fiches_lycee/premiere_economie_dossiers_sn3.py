# -*- coding: utf-8 -*-
"""Deux derniers ateliers : graphique de structure ANSD et question d'analyse.
Exemples originaux, données publiques agrégées ou scénario fictif déclaré.
"""
from math import cos, sin, pi
from .premiere_economie import table, svg_frame, svg_label,p
from .premiere_economie_dossiers_sn import mark, fr
from .modele import fig

ENES="https://www.ansd.sn/sites/default/files/2026-03/Rapport_ENES_T4_2025_VF.pdf#page=7"
SECTEURS=[("Agriculture",21.5,"#087d55"),("Industrie",18.5,"#995522"),("Commerce et réparation",26.1,"#356da1"),("Services",33.9,"#694e9c")]

def cercle():
    out=[svg_frame(360,270,"Répartition des actifs occupés au Sénégal, T4 2025"),svg_label(180,18,"Actifs occupés : secteurs (T4 2025)",size=13)]
    cx,cy,r=100,125,78
    a=-pi/2
    for i,(label,v,col) in enumerate(SECTEURS):
        b=a+2*pi*v/100
        x1,y1=cx+r*cos(a),cy+r*sin(a)
        x2,y2=cx+r*cos(b),cy+r*sin(b)
        out.append(f'<path d="M{cx} {cy} L{x1:.2f} {y1:.2f} A{r} {r} 0 {int(b-a>pi)} 1 {x2:.2f} {y2:.2f} Z" fill="{col}" stroke="white" stroke-width="1"/>')
        m=(a+b)/2
        out.append(svg_label(cx+52*cos(m),cy+52*sin(m)+4,fr(v)+" %",size=12,color="white"))
        y=65+i*43
        out.append(f'<rect x="194" y="{y-11}" width="12" height="12" fill="{col}"/>')
        # Legend wraps long label deliberately.
        if label=="Commerce et réparation":
            out += [svg_label(212,y,"Commerce et",size=11,anchor="start"),svg_label(212,y+14,"réparation",size=11,anchor="start")]
        else:
            out.append(svg_label(212,y,label,size=11,anchor="start"))
        a=b
    out.extend([svg_label(180,237,"Source ANSD, ENES T4 2025",size=11),svg_label(180,254,"Total : 100 % des actifs occupés",size=11),"</svg>"])
    return fig("".join(out),"Diagramme circulaire original d'après les parts publiées par l'ANSD : chaque angle est proportionnel à la part du secteur. Les pourcentages ne mesurent ni les valeurs ajoutées ni les parts de chômeurs.")

def enrich_dossiers_sn3(courses):
    d={c["slug"]:c for c in courses}
    mark(d["economie-methodologie-calculs-graphiques"],"Dossier Sénégal — construire un graphique de structure (ANSD, emploi)",
      p("<strong>Document statistique réel.</strong> L’ENES du quatrième trimestre 2025 présente la répartition des actifs occupés du Sénégal entre quatre secteurs d’activité. Les parts totalisent 100 %. Il est donc pertinent de tracer un diagramme circulaire. Les catégories sectorielles sont distinctes : un histogramme de classes contiguës ne convient pas.")+
      table(["Secteur d’activité","Part (%)","Angle (°)"],[[label,fr(v),fr(v*3.6,2)] for label,v,col in SECTEURS])+
      cercle()+
      p(f'Source : <a href="{ENES}">ANSD, ENES, quatrième trimestre 2025, graphique 5, p. 6 imprimée</a>. Données agrégées publiées ; angles et figure calculés pour cette fiche.')+
      p("<strong>Exemple résolu.</strong> Les services représentent 33,9 % des actifs occupés ; l’angle correspondant vaut 33,9 × 360/100 = 122,04°. L'agriculture représente 21,5 %, soit 77,40°. Les quatre angles totalisent 360°. La part des services est la plus élevée des quatre, mais ne constitue pas une majorité absolue. La distribution des personnes occupées est différente de celle de la richesse créée : il faudrait d’autres données pour comparer les contributions au PIB."),
      [
       ("Calcule les angles des secteurs commerce et réparation puis industrie. Vérifie le total des quatre angles et précise le sens des deux secteurs réunis.","Commerce et réparation : 26,1 × 3,6 = 93,96°. Industrie : 18,5 × 3,6 = 66,60°. Total 77,40 + 66,60 + 93,96 + 122,04 = 360°. Les deux secteurs réunis représentent 44,6 % des actifs occupés (160,56°), non 44,6 % du PIB."),
       ("Un élève affirme que les services emploient 1,58 fois autant de personnes que l’agriculture et produisent donc 1,58 fois sa valeur ajoutée. Vérifie le premier calcul et explique la limite du second.","33,9/21,5 ≈ 1,58 : c’est bien le rapport approximatif des effectifs occupés des deux catégories puisque leur total de référence est commun. Le rapport des valeurs ajoutées dépend aussi de la richesse créée par personne, non fournie. Le graphique de structure ne permet pas de confirmer le second raisonnement.")
      ],
      f'Dossier supplémentaire réel : <a href="{ENES}">ANSD, ENES, T4 2025, graphique 5, p. 6</a>. Diagramme et calculs originaux.')
    mark(d["economie-methodologie-question-analyse"],"Sujet type Sénégal — comparer achat immédiat et paiement échelonné",
      p("<strong>Cas pédagogique fictif, non offre commerciale.</strong> Un ménage dispose de 110 000 F CFA d’épargne. Il souhaite acheter un équipement ménager proposé à 90 000 F CFA au comptant ou en trois paiements de 32 000 F CFA. Il souhaite garder une réserve de 35 000 F CFA. Les trois versements interviennent aujourd'hui, dans un mois et dans deux mois ; les autres ressources et dépenses ne sont pas connues.")+
      table(["Mode","Coût total","Épargne restante aujourd’hui"],[["Comptant","90 000", "20 000"],["Échelonné","96 000","78 000"]])+
      p("<strong>Consigne type.</strong> Le paiement échelonné constitue-t-il nécessairement la meilleure décision pour ce ménage ? Distinguer coût total, trésorerie immédiate et capacité de paiement future.")+
      p("<strong>Proposition rédigée.</strong> Le choix d’un financement dépend du prix mais aussi de la possibilité de payer à chaque date. L'achat comptant économise 6 000 F CFA, soit 6,67 % du prix comptant : il est donc moins coûteux au total. Mais il ne laisse aujourd'hui que 20 000 F CFA, en dessous de la réserve souhaitée. Le paiement échelonné maintient une réserve initiale de 78 000 F CFA, mais crée deux échéances futures pour 64 000 F CFA. Sans recettes nouvelles ni autres dépenses, il resterait finalement 14 000 F CFA : la réserve souhaitée ne serait pas atteinte. Pour préserver les 35 000 F CFA à terme, le ménage doit obtenir au moins 21 000 F CFA de ressources nettes supplémentaires dans ce scénario. Il faut donc considérer l’intérêt de reporter l’achat, d’épargner davantage ou de rechercher une solution moins coûteuse. Le paiement échelonné améliore temporairement la trésorerie, mais ne garantit ni la solvabilité ni l’épargne finale.")+
      p("<strong>À retenir.</strong> Le surcoût de 6,67 % est calculé par rapport au prix comptant ; ce n’est pas un taux annuel effectif de crédit. Un tel taux demanderait les dates précises et tous les frais."),
      [
       ("Le ménage peut maintenant acheter comptant pour 75 000 F CFA dans un autre magasin, à qualité identique et sans coût supplémentaire. Rédige une réponse argumentée tenant compte de la réserve souhaitée.","Le nouvel achat coûte 75 000 F CFA et laisse 35 000 F CFA d’épargne, exactement la réserve visée. Il évite des échéances futures et économise 21 000 F CFA par rapport au premier paiement échelonné. Sous les hypothèses annoncées, il satisfait mieux les deux critères. Vérifier toutefois la qualité, les garanties et les éventuels frais avant une comparaison réelle."),
       ("Critique l’affirmation : « Un paiement de 32 000 F CFA est inférieur à 90 000 F CFA ; le paiement échelonné est donc moins cher. » Rédige un bref paragraphe avec mécanisme et limite.","32 000 F CFA est une échéance, non le coût total. Les trois versements coûtent 96 000 F CFA, donc 6 000 de plus que le comptant. L’avantage potentiel est de répartir les sorties d’argent dans le temps, pas de diminuer le prix. Sans ressources futures suffisantes, cet avantage peut se retourner contre le ménage. Les modalités réelles et tous les frais doivent être vérifiés ; les chiffres donnés sont fictifs.")
      ],
      "Sujet type et données budgétaires fictifs, conçus pour l’atelier « traitement de la question d’analyse » ; ils ne décrivent ni une enquête réelle ni une offre de crédit.")
