# -*- coding: utf-8 -*-
"""G13 : deux filières mécanisées aux États-Unis, données USDA de 2024–2025."""
from .modele import fig
URL = "https://www.nass.usda.gov/Publications/Todays_Reports/reports/cropan26.pdf#page=96"
# USDA, NASS, Crop Production 2025 Summary, janvier 2026, tableaux métriques pp. 96–97.
DATA = [
    ("Maïs grain", 33607890, 36931200, 11.26, 11.71, 378268030, 432341860),
    ("Soja grain", 34887520, 32552050, 3.41, 3.56, 119046980, 115988770),
]
def fmt(n):
    return f"{n:,}".replace(",", " ") if isinstance(n,int) else f"{n:.2f}".replace(".",",")
def var(a,b):return 100*(b-a)/a
def pc(v):return f"{v:+.1f}".replace(".",",").replace("-","−")
def table():
    body=""
    for name,a,b,c,d,e,f in DATA:
        for year,s,y,p in [(2024,a,c,e),(2025,b,d,f)]:
            body+=f"<tr><td><strong>{name}, {year}</strong></td><td>{fmt(s)}</td><td>{fmt(y)}</td><td>{fmt(p)}</td></tr>"
    return '<div class="tbl"><table><thead><tr><th>Culture et année</th><th>Surface récoltée (ha)</th><th>Rendement (t/ha)</th><th>Production (t)</th></tr></thead><tbody>'+body+'</tbody></table></div>'
def chart():
    # Deux cultures, trois variables, pourcentages calculés sur la même base.
    rows=[]; x0=169;scale=8.2
    for i,(label,a,b,c,d,e,f) in enumerate(DATA):
        for j,(name,v) in enumerate([("Surface",var(a,b)),("Rendement",var(c,d)),("Production",var(e,f))]):
            y=58+i*113+j*28
            color="#287a5d" if v>=0 else "#bd5540"
            x=x0+min(0,v)*scale;w=max(1,abs(v)*scale)
            rows.append(f'<text x="12" y="{y+12}" font-size="12" fill="#22364c">{name}</text><rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="15" rx="2" fill="{color}"/><text x="{x0+v*scale+(5 if v>=0 else -5):.2f}" y="{y+12}" text-anchor="{"start" if v>=0 else "end"}" font-size="12" font-weight="700" fill="#22364c">{pc(v)} %</text>')
    svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 295" role="img" aria-label="Évolution des surfaces récoltées, rendements et productions du maïs grain et du soja aux États-Unis en 2025" font-family="system-ui,sans-serif"><rect width="360" height="295" rx="8" fill="#fff"/><text x="12" y="18" font-size="14" font-weight="700" fill="#22364c">Deux dynamiques agricoles</text><text x="12" y="34" font-size="11" fill="#22364c">États-Unis · variations 2024–2025 (%)</text><path d="M169 47V253" stroke="#516578" stroke-width="1.5"/><text x="12" y="51" font-size="13" font-weight="700" fill="#22364c">Maïs grain</text><text x="12" y="164" font-size="13" font-weight="700" fill="#22364c">Soja grain</text>'+''.join(rows)+'<path d="M87 255H333" stroke="#516578"/>'+''.join(f'<path d="M{x0+v*scale:.1f} 255v5" stroke="#516578"/><text x="{x0+v*scale:.1f}" y="274" text-anchor="middle" font-size="11" fill="#22364c">{v}</text>' for v in (-10,0,10,20))+'<text x="347" y="290" text-anchor="end" font-size="11" fill="#22364c">Variation en %</text></svg>'
    return fig(svg,"Graphique original d’après USDA/NASS, janvier 2026, tableaux métriques des pages 96–97. Les signes et les valeurs indiquent les variations, même sans les couleurs.")
def enrichir(geo):
    c=geo[12]
    c["retenir"] += [
       "Une activité agricole fortement mécanisée est aussi soumise aux choix de surfaces, aux rendements, aux intrants, aux aléas et aux débouchés.",
       "Aux États-Unis en 2025, la récolte de maïs grain augmente fortement par rapport à 2024 ; celle de soja diminue malgré la hausse de son rendement.",
    ]
    c["vocab"] += ["<b>Surface récoltée</b> : surface ayant donné lieu à récolte, à distinguer de la surface semée.", "<b>Culture commerciale</b> : culture destinée principalement à la vente, sans exclure les usages alimentaires locaux."]
    c["sections"].append(("Étude de cas : deux grandes cultures aux États-Unis", 
      "<p><strong class='study-key'>Comment expliquer des évolutions différentes dans deux filières mécanisées ?</strong> Le maïs grain et le soja alimentent notamment des filières de transformation, d’alimentation animale et d’exportation. Les données nationales du ministère américain de l’Agriculture distinguent surface récoltée, rendement et production.</p>"
      +table()+chart()+
      "<p><strong>Calcul travaillé.</strong> Pour le maïs, la surface récoltée augmente d’environ "+pc(var(DATA[0][1],DATA[0][2]))+" %, le rendement de "+pc(var(DATA[0][3],DATA[0][4]))+" % et le volume de production de "+pc(var(DATA[0][5],DATA[0][6]))+" %. Pour le soja, la surface varie de "+pc(var(DATA[1][1],DATA[1][2]))+" % tandis que le rendement augmente de "+pc(var(DATA[1][3],DATA[1][4]))+" % ; le volume varie de "+pc(var(DATA[1][5],DATA[1][6]))+" %. Le produit surface × rendement explique le sens des écarts. Les rendements publiés sont arrondis.</p>"
      "<p>Les choix de culture dépendent aussi de facteurs comme le marché, la météo, la rotation des cultures, les coûts et les possibilités de stockage et de vente. Le tableau national ne démontre ni que les mêmes parcelles ont changé de culture, ni que toutes les exploitations sont de grande taille. Il ne permet pas non plus de mesurer directement le revenu de celles-ci.</p>"))
    c["exercices"].append(("<div class='exercise-document'><p><strong>Commentaire de documents — Deux filières de grande agriculture commerciale.</strong> Données USDA pour les États-Unis, récoltes 2024 et 2025.</p>"+table()+"<p>1. Calcule les variations relatives des surfaces récoltées, des rendements et des productions pour chaque culture.</p><p>2. Explique pourquoi le rendement du soja augmente alors que le volume récolté diminue.</p><p>3. Le tableau permet-il de conclure que toutes les exploitations ont choisi le maïs au détriment du soja ? Justifie.</p></div>",
       "<p><strong>1.</strong> Formule : (valeur 2025 − valeur 2024) ÷ valeur 2024 × 100. Maïs : "+", ".join(pc(var(a,b))+" %" for a,b in [(DATA[0][1],DATA[0][2]),(DATA[0][3],DATA[0][4]),(DATA[0][5],DATA[0][6])])+". Soja : "+", ".join(pc(var(a,b))+" %" for a,b in [(DATA[1][1],DATA[1][2]),(DATA[1][3],DATA[1][4]),(DATA[1][5],DATA[1][6])])+".</p><p><strong>2.</strong> Pour le soja, la contraction des surfaces est plus forte que le gain de rendement ; le produit surface × rendement diminue. La variation obtenue à partir des rendements arrondis est proche de la variation publiée.</p><p><strong>3.</strong> Non : ce sont des agrégats nationaux. Il faudrait des données par exploitation et par région, ainsi que l’usage des parcelles et les conditions du marché. Des cultures peuvent évoluer différemment sans qu’il s’agisse des mêmes terres.</p>"))
    c["exercices"].append(("<p><strong>Sujet type.</strong> À partir de l’exemple américain et de tes connaissances, explique pourquoi la modernisation de l’agriculture commerciale ne garantit pas une augmentation générale de la production et du revenu des agriculteurs. Organise ta réponse en deux parties et mobilise au moins deux valeurs du document.</p>",
       "<p><strong>Problématique :</strong> les techniques modernes rendent-elles les exploitations indépendantes des autres facteurs de production ?</p><p><strong>I. Des possibilités accrues.</strong> La mécanisation et les équipements améliorent la capacité de travail, la conduite des cultures et l’accès aux marchés ; le rendement du maïs augmente de "+pc(var(DATA[0][3],DATA[0][4]))+" % et celui du soja de "+pc(var(DATA[1][3],DATA[1][4]))+" % en 2025.</p><p><strong>II. Des résultats dépendants des conditions et des choix.</strong> Le volume du soja diminue malgré son meilleur rendement, du fait de surfaces récoltées moindres. Les marges dépendent aussi des prix, des charges, de l’énergie et des aléas. Les données de deux années ne prouvent pas qu’une technique particulière explique les changements.</p><p><strong>Conclusion.</strong> La modernisation offre des capacités nouvelles, mais ses effets doivent être appréciés à partir d’indicateurs distincts : rendement, volume, coûts, revenus et impacts sur les milieux.</p>"))
    c["source"] += ' ; <a href="'+URL+'">USDA/NASS, Crop Production 2025 Summary (janvier 2026), tableaux métriques, pp. 96–97</a>. Dossier, figure et activités originaux.'
    return geo
