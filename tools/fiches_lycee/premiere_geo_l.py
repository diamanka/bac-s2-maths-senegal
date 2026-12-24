# -*- coding: utf-8 -*-
"""Parcours littéraire de géographie en Première, programme national.
Réutilise le socle commun des fiches de Première scientifiques et ajoute des activités
originales, des précisions, des graphiques et des titres de leçon contrôlés.
"""
from copy import deepcopy
from html import escape
from .modele import fig
from .premiere_geo_a import L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11
from .premiere_geo_b import GEO_B
from .premiere_geo_detail import enrichir as approfondir

SRC = ('Commission nationale d’histoire et de géographie, septembre 2004 ; programme publié par l’Office du Baccalauréat, '
       '<a href="https://officedubac.sn/wp-content/uploads/2026/01/Programme_Geographie_Tle.pdf#page=33">Première, PDF p. 33–34</a>. '
       'Fiche pédagogique non officielle, à faire relire par le professeur. Les données des activités sont fictives.')
SUJETS = [
  [
    "Comparer deux développements",
    "Deux pays fictifs ont les indicateurs suivants : A, revenu par habitant 8 000 unités, espérance de vie 72 ans, durée moyenne de scolarisation 9 ans ; B, 12 000 unités, 64 ans et 6 ans. Compare leurs dimensions du développement, propose une problématique et un plan.",
    "A présente de meilleurs indicateurs de santé et d’éducation malgré un revenu moindre ; B a un revenu plus élevé. Plan : I. Indicateurs économiques différents ; II. Les services et conditions de vie complètent la comparaison ; III. Les moyennes masquent des inégalités. On ne calcule pas l’IDH exact avec ces seules données."
  ],
  [
    "Population et diversité culturelle",
    "Sujet type : « La diversité des langues et des religions est-elle une frontière ou une richesse ? » Propose une introduction et deux axes d’analyse.",
    "Définir diversité culturelle, puis problématique : comment les pratiques coexistent-elles et évoluent-elles ? I. Histoire, migrations et échanges expliquent la diversité ; II. Plurilinguisme, dialogue et institutions inclusives favorisent la coexistence, tandis que discriminations et inégalités peuvent produire des tensions. Ne pas essentialiser un peuple ni généraliser une religion."
  ],
  [
    "Mesurer une évolution",
    "Dans une région fictive, population de 1,0 million en 2000, 1,2 en 2010 et 1,5 en 2020. Construis une courbe et calcule les deux taux d’accroissement décennaux.",
    "2000–2010 : (1,2 − 1,0)/1,0 × 100 = 20 %. 2010–2020 : (1,5 − 1,2)/1,2 × 100 = 25 %. Construire l’axe des dates et celui des millions, relier les trois points. Le taux décennal n’est pas un taux annuel. La croissance ne révèle pas à elle seule la part respective des naissances, décès et migrations."
  ],
  [
    "Commenter des flux",
    "Une région fictive reçoit 18 000 migrants et en voit partir 12 500 durant une année. Calcule le solde, distingue flux et stock puis explique deux facteurs possibles de migration.",
    "Solde migratoire = 18 000 − 12 500 = +5 500 personnes. Les flux sont des mouvements durant une période, le stock est un effectif à une date. Emploi, études, liens familiaux, sécurité et conditions environnementales peuvent influer, mais le seul solde ne démontre aucun facteur."
  ],
  [
    "Comparer deux structures",
    "Une région A compte 38 % de moins de 15 ans, 57 % de 15–64 ans et 5 % de 65 ans ou plus. Région B : 17 %, 63 %, 20 %. Calcule le rapport de dépendance démographique simplifié et discute les besoins.",
    "A : (38+5)/57 × 100 ≈ 75,4 pour 100 personnes d’âge actif ; B : (17+20)/63 × 100 ≈ 58,7. A : besoins élevés en école et emploi futur ; B : davantage de besoins de vieillissement. Il s’agit d’un indicateur d’âge, pas du nombre réel d’inactifs."
  ],
  [
    "Tracer une pyramide des âges",
    "Une population fictive de 1 000 personnes : 0–19 ans, 230 hommes et 220 femmes ; 20–59 ans, 230 hommes et 230 femmes ; 60 ans et plus, 40 hommes et 50 femmes. Calcule les six parts et indique le tracé.",
    "Les parts du total sont respectivement 23 %, 22 %, 23 %, 23 %, 4 % et 5 %. Placer les hommes à gauche, femmes à droite, avec la même échelle en points de pourcentage et trois bandes d’âge identifiées. Les groupes ont des amplitudes différentes ; ne pas comparer sans réserve les formes à une pyramide normalisée."
  ],
  [
    "Expliquer une répartition",
    "Sujet type : « Pourquoi certaines régions sont-elles beaucoup plus peuplées que d’autres ? » Propose deux axes et un exemple à chaque fois.",
    "I. Contraintes et ressources : eau, relief, possibilités agricoles, accessibilité (ex. vallée et zone aride) ; II. Construction historique et économique du peuplement : ports, opportunités de travail et réseaux urbains. Insister sur les évolutions, pas sur un déterminisme naturel."
  ],
  [
    "Cartographier la densité",
    "Deux territoires fictifs : A, 300 000 habitants et 1 500 km² ; B, 840 000 habitants et 12 000 km². Calcule les densités et propose une légende ordonnée.",
    "A = 200 hab./km² ; B = 70 hab./km². Une légende par classes, par exemple moins de 100, 100 à 199, 200 et plus, avec des teintes d’intensité croissante. B a plus d’habitants mais une densité plus faible. Les moyennes cachent la concentration interne."
  ],
  [
    "Comparer des systèmes de production",
    "Sujet type : « Les systèmes agricoles traditionnels sont-ils immobiles ? » Construis un plan et donne un exemple argumenté.",
    "I. Techniques et savoirs adaptés aux sols, aux saisons et aux moyens disponibles ; II. Les systèmes évoluent avec l’accès aux marchés, aux outils, à la formation et aux contraintes climatiques. Exemple : association de cultures et diversification en réponse aux risques, sans réduire tous les paysans à un seul modèle."
  ],
  [
    "Analyser les cultures de vente",
    "Un producteur fictif répartit 8 ha entre 5 hectares d’arachide destinée à la vente et 3 de céréales pour le ménage et le marché. Calcule la part de l’arachide et étudie avantages et risques.",
    "5/8 × 100 = 62,5 %. Les cultures commerciales fournissent des revenus, mais rendent parfois l’exploitation dépendante des prix et des acheteurs. La diversification peut contribuer à la sécurité alimentaire et à la réduction de certains risques, selon le contexte."
  ],
  [
    "Comprendre les transformations rurales",
    "Sujet type : « Les campagnes se transforment sous l’effet de l’urbanisation et des marchés. » Organise une argumentation.",
    "I. Routes, communication, mobilité et demande urbaine modifient activités et débouchés ; II. Les transformations créent emplois et services mais peuvent aussi accroître pression foncière, inégalités et pollution ; III. Les politiques d’aménagement et les initiatives locales nuancent ces effets."
  ],
  [
    "Comparer agriculture et environnement",
    "Deux exploitations fictives produisent 450 t sur 100 ha et 300 t sur 50 ha. Calcule les rendements et discute leurs limites.",
    "A : 4,5 t/ha ; B : 6 t/ha. B a un rendement supérieur, mais il faudrait connaître les coûts, l’eau, les intrants, les marges, le climat et les effets environnementaux avant de conclure à une meilleure performance globale."
  ],
  [
    "Interroger les « pays neufs »",
    "Sujet type : « Expliquez l’organisation de l’agriculture commerciale de grands espaces en Amérique et en Océanie, sans réduire leur histoire à la colonisation européenne. »",
    "I. Des exploitations de grandes superficies, des réseaux de transport et une forte intégration aux marchés ; II. Héritages historiques de l’appropriation des terres, diversité des populations, contextes fonciers et environnementaux ; III. Productivité, dépendance aux marchés et durabilité. Le terme historique « pays neufs » ne signifie pas que les terres étaient auparavant vides."
  ],
  [
    "Pêche et gestion durable",
    "Un port fictif débarque 9 000 t en année 1 et 7 200 t en année 2. Calcule l’évolution et explique pourquoi elle ne prouve pas, seule, une baisse du stock de poissons.",
    "(7 200−9 000)/9 000 × 100 = −20 %. Les prises varient avec l’effort de pêche, les conditions météorologiques, les règles, les techniques et l’état des stocks. Il faut donc plusieurs indicateurs ; discuter la gestion durable sans généraliser à un port réel."
  ],
  [
    "Comprendre les fonctions urbaines",
    "Propose une typologie des fonctions de trois villes fictives : port avec entrepôts, capitale administrative et centre universitaire. Certaines peuvent-elles cumuler les fonctions ?",
    "Port : transport, commerce et logistique ; capitale : administration et services ; ville universitaire : formation et recherche. Une même ville cumule souvent des fonctions. Une classification fonctionnelle ne doit pas être confondue avec la taille de population."
  ],
  [
    "Mesurer l’urbanisation",
    "Une région fictive compte 1,5 million d’urbains sur 5 millions d’habitants ; dix ans plus tard 2,1 sur 6 millions. Calcule les taux et explique la différence entre croissance et taux d’urbanisation.",
    "30 % puis 35 % : +5 points de pourcentage. La population urbaine augmente de (2,1−1,5)/1,5 ×100 = 40 %. Le taux est une part ; la croissance est une évolution. Les classifications urbaines peuvent également varier."
  ],
  [
    "Décrire des mutations industrielles",
    "Sujet type : « La transformation de l’industrie modifie-t-elle l’organisation de la ville ? » Propose un plan dialectique.",
    "I. Les entreprises attirent population, transports et logements ; II. Les changements de production ou de localisation redessinent l’emploi, les friches et les périphéries ; III. Reconversion et transports publics peuvent transformer ces territoires. Exemples illustratifs sans attribuer un changement à une seule cause."
  ],
  [
    "Commerce et services",
    "Une ville fictive a 600 emplois commerciaux, 900 dans d’autres services, 300 industriels, 200 dans le secteur primaire. Calcule la part de l’ensemble commerce-services et commente.",
    "Total 2 000 emplois ; 1 500/2 000 = 75 %. La ville est tertiarisée dans ce modèle, mais le chiffre seul ne renseigne ni sur la qualité des emplois ni sur la productivité. Distinguer services marchands et non marchands."
  ],
  [
    "Dynamiques et difficultés de ville",
    "Sujet type : « L’expansion urbaine est-elle toujours synonyme de développement ? » Rédige une problématique et deux axes.",
    "Comment transformer la croissance urbaine en amélioration des conditions de vie ? I. Concentration d’activités, services et échanges ; II. Pression sur le logement, transport, eau, déchets et vulnérabilité ; III. Aménagement et accès équitable aux services. La taille d’une ville n’est pas un indicateur suffisant de développement."
  ],
  [
    "Réseaux de communication",
    "Deux routes fictives relient deux villes : 180 km en 3 h, ou 210 km en 3 h 30. Compare les vitesses moyennes et explique la notion d’accessibilité.",
    "180/3 = 60 km/h ; 210/3,5 = 60 km/h. La première dure moins longtemps. L’accessibilité tient aussi à la fréquence, aux coûts, à la fiabilité et aux possibilités de connexion ; la vitesse seule ne suffit pas."
  ],
  [
    "Comparer les moyens d’échange",
    "Sujet type : « Quels problèmes la monnaie résout-elle par rapport au troc ? » Donne un exemple et distingue fonctions de la monnaie et bourse.",
    "Le troc exige une double coïncidence des besoins : A offre du mil et cherche un vêtement, mais B souhaite un autre bien. La monnaie facilite les échanges, mesure la valeur et peut conserver de la valeur. La bourse est un marché d’actifs financiers, pas une forme de troc."
  ],
  [
    "Interpréter les échanges",
    "Deux régions fictives : A exporte 160 milliards et importe 200 milliards ; B exporte 70 et importe 50. Calcule les soldes et explique ce que le tableau ne dit pas.",
    "A : −40 milliards ; B : +20 milliards. Un solde déficitaire ou excédentaire n’indique pas automatiquement la dépendance, la richesse ni la qualité des échanges. Examiner contenu des exportations, valeur ajoutée, prix, partenaires, services et contexte."
  ],
  [
    "Comparer les intégrations",
    "Sujet type : « Les regroupements économiques réduisent-ils les obstacles aux échanges ? » Compare deux dispositifs et formule des limites.",
    "I. Une zone de libre-échange réduit certaines barrières entre membres, une union douanière ajoute un tarif externe commun ; II. Des institutions, infrastructures et règles communes facilitent coopération et mobilité ; III. Les gains sont inégaux, les divergences et les tensions peuvent limiter l’intégration. Présenter CEDEAO, UEMOA et ACEUM comme ensembles distincts, sans confusion."
  ]
]

def frame(label, body, h=220):
    return '<svg viewBox="0 0 360 %s" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s" font-family="system-ui,sans-serif" font-size="12"><rect width="360" height="%s" rx="8" fill="#fff"/>%s</svg>' % (h, escape(label), h, body)

def text(x,y,label,anchor="middle",color="#203650",size=12):
    return '<text x="%s" y="%s" text-anchor="%s" fill="%s" font-size="%s">%s</text>' % (x,y,anchor,color,size,escape(label))

def bars(vals, labs, unit, hi, label):
    # All values nonnegative; common baseline, labelled values and units.
    base=165; top=32; maxh=base-top
    s='<path d="M47 25 V165 H337" fill="none" stroke="#30455b" stroke-width="1.5"/>'
    for k in range(5):
        val=hi*k/4; y=base-maxh*k/4
        s+='<path d="M47 %s H335" stroke="#cfdce8" stroke-dasharray="3 3"/>' % y + text(42,y+4,('%g'%val),"end")
    s+=text(48,17,unit,"start")
    for j,(v,l) in enumerate(zip(vals,labs)):
        x=72+j*81; y=base-v/hi*maxh
        s+='<rect x="%s" y="%s" width="46" height="%s" fill="#2677a0" rx="3"/>' % (x,y,base-y)+text(x+23,y-5,"%g"%v)+text(x+23,184,l)
    return fig(frame(label,s,208),"Document original : données fictives.")

def growth():
    s='<path d="M48 22 V174 H338" fill="none" stroke="#24364d" stroke-width="1.6"/>'
    for v in [0,.5,1,1.5,2]:
        y=174-v*72
        s+='<path d="M48 %s H338" stroke="#cfdae4" stroke-dasharray="4 3"/>'%y+text(43,y+4,('%g'%v).replace(".",","),"end")
    s+=text(52,17,"Population (millions)","start")
    pts=[]
    for year,x,v in [(2000,80,1),(2010,200,1.2),(2020,320,1.5)]:
        y=174-v*72;pts.append("%s,%s"%(x,y));s+='<circle cx="%s" cy="%s" r="4" fill="#0b6d59"/>'%(x,y)+text(x,y-8,("%g"%v).replace(".",","))+text(x,191,str(year))
    s+='<polyline points="%s" stroke="#0b6d59" fill="none" stroke-width="2.5"/>'%" ".join(pts)
    return fig(frame("Courbe de population fictive de 2000 à 2020",s,213),"Courbe d’évolution : données fictives, axe vertical en millions d’habitants.")

def pyramid():
    # percentages relative to total population; fixed bands, not standardized 5-year bins.
    s=text(100,18,"Hommes")+text(260,18,"Femmes")
    s+='<path d="M180 31 V173 M48 173 H312" stroke="#273c58" fill="none" stroke-width="1.2"/>'
    for j,(lab,m,f) in enumerate([("60+",4,5),("20–59",23,23),("0–19",23,22)]):
        y=42+j*43;x1=180-4.9*m;x2=180+4.9*f
        s+='<rect x="%s" y="%s" width="%s" height="22" fill="#2b7794"/><rect x="180" y="%s" width="%s" height="22" fill="#b46f25"/>'%(x1,y,4.9*m,y,4.9*f)
        s+=text(x1-4,y+15,str(m),"end")+text(x2+4,y+15,str(f),"start")+'<rect x="160" y="%s" width="40" height="15" fill="#fff"/>'%(y+24)+text(180,y+36,lab,size=11)
    s+=text(180,191,"Parts en % de la population totale")
    return fig(frame("Diagramme d’âges de trois classes, parts hommes femmes",s,210),"Modèle fictif : classes d’âge d’amplitudes différentes, non normalisé.")

def compare():
    s=text(180,17,"Part des urbains (%)")+ '<path d="M44 25 V165 H330" stroke="#273c58" fill="none" stroke-width="1.5"/>'
    for v in range(0,51,10):
        y=165-v*2.7;s+='<path d="M44 %s H330" stroke="#d4dfe8" stroke-dasharray="4 3"/>'%y+text(39,y+4,str(v),"end")
    for x,v,l in [(87,30,"Année 1"),(217,35,"Année 11")]:
        y=165-v*2.7;s+='<rect x="%s" y="%s" width="60" height="%s" fill="#256b86" rx="3"/>'%(x,y,v*2.7)+text(x+30,y-5,str(v)+" %")+text(x+30,185,l)
    return fig(frame("Comparaison de deux taux d’urbanisation fictifs",s,210),"30 % puis 35 % : +5 points de pourcentage.")

def balances():
    s=text(180,17,"Solde commercial (milliards)")+'<path d="M80 28 V166 M280 28 V166 M180 28 V166" stroke="#c0cfda" stroke-dasharray="4 3"/><path d="M50 166 H310" stroke="#273c58"/>'
    s+=text(80,184,"−50")+text(180,184,"0")+text(280,184,"+50")
    s+='<rect x="100" y="46" width="80" height="34" fill="#ad3d47"/><rect x="180" y="105" width="40" height="34" fill="#277667"/>'
    s+=text(95,67,"A −40","end")+text(225,126,"B +20","start")
    return fig(frame("Soldes commerciaux fictifs, A moins quarante, B plus vingt",s,210),"Solde négatif à gauche, positif à droite ; même unité.")

FIXES = {
1: [("PIB par habitant corrigé","RNB par habitant en parité de pouvoir d’achat"),("revenu par habitant en parité de pouvoir d’achat","RNB par habitant en parité de pouvoir d’achat"),("La croissance économique (augmentation du PIB) est nécessaire, mais elle ne suffit pas","La croissance économique (augmentation du PIB) peut contribuer au développement, mais elle ne suffit pas")],
6: [("une population jeune, à forte natalité et à faible espérance de vie","une population à forte proportion de jeunes ; l’espérance de vie ne peut pas être établie par la seule forme"),("Une population jeune, à forte natalité et à faible espérance de vie : type progressif.","Une population à forte proportion de jeunes (type progressif) ; ne pas déduire une espérance de vie exacte de la seule forme."),("pour une pyramide jeune, parlez de forte natalité ; pour une pyramide âgée, de faible natalité et de forte espérance de vie.","pour une pyramide jeune, évoquez l’effet possible des naissances ; pour une pyramide âgée, examinez les naissances, décès et migrations. La forme seule ne prouve pas une cause."),("agricole ou tertiaire ?","à forte part d’emplois primaires ou tertiaires ?"),("(agricole).","(agriculture, élevage, pêche ou autres activités primaires).")],
13: [("Les pays neufs sont des espaces peuplés récemment par des colons, peu densément peuplés, à grande disponibilité de terres","Dans le vocabulaire historique du programme, les « pays neufs » désignent certains espaces marqués par la colonisation de peuplement et l'expansion agricole ; ils étaient habités par des populations autochtones"),("territoire colonisé récemment, avec de vastes terres disponibles","expression historique associée à des espaces de colonisation de peuplement et d'expansion agricole, sans signifier qu'ils étaient inhabités"),("Dans les pays neufs, la terre est abondante et la main-d’œuvre rare.","Dans plusieurs régions de grande agriculture commerciale, la taille des exploitations et le coût relatif du travail ont favorisé la mécanisation. Les situations foncières et les histoires locales diffèrent.")],
23: [("L’intégration suppose de renoncer en partie à la souveraineté économique au profit d’institutions communes.","Selon les accords, les États coordonnent certaines décisions et peuvent déléguer des compétences à des institutions communes."),("L’Union européenne est allée le plus loin,","L’Union européenne illustre un niveau poussé d’intégration,")]
}

def _replace(x,repls):
    if isinstance(x,str):
        for a,b in repls:x=x.replace(a,b)
        return x
    if isinstance(x,list):return [_replace(e,repls) for e in x]
    if isinstance(x,tuple):return tuple(_replace(e,repls) for e in x)
    if isinstance(x,dict):return {k:_replace(v,repls) for k,v in x.items()}
    return x

GEO_L = []
for number, (base, (label, prompt, answer)) in enumerate(zip([L1,L2,L3,L4,L5,L6,L7,L8,L9,L10,L11]+GEO_B, SUJETS), 1):
    c=_replace(deepcopy(base),FIXES.get(number,[]))
    title=c["sous"].split(" · Leçon ",1)[0].replace("Programme officiel : ","")
    if number==3: title+=" (construction de courbes d’évolution)"
    c["titre"]="Géographie · "+title
    c["source"]=SRC
    c["exo_anchor"]=True
    c["plain_text"]=True
    c["repere_title"]="Repères et notions"
    c["repere_columns"]=["Notion","À retenir"]
    c["extra_css"]=".fig svg{max-width:460px;width:100%;height:auto}.box{overflow-wrap:break-word}:root[data-theme='dark'] .cap{color:#c4cce1}:root[data-theme='dark'] .box a,:root[data-theme='dark'] .foot a{color:#a6d2ff}:root[data-theme='dark'] .box h2,:root[data-theme='dark'] .hl{color:#f5cf8f}:root[data-theme='dark'] .dt{color:#9fcaff}"
    c["exercices"].append(("<b>"+label+".</b> "+prompt,"<p>"+answer+"</p>"))
    if number==1:
        c["source"]+=' <a href="https://hdr.undp.org/data-center/human-development-index">PNUD : méthode de l’IDH</a>.'
    if number==3:
        c["exercices"][-1]=(c["exercices"][-1][0],c["exercices"][-1][1]+growth())
    if number==6:
        c["exercices"][-1]=(c["exercices"][-1][0],c["exercices"][-1][1]+pyramid())
    if number==8:
        c["exercices"][-1]=(c["exercices"][-1][0],c["exercices"][-1][1]+bars([200,70],["A","B"],"hab./km²",200,"Densités des territoires fictifs A et B"))
    if number==16:
        c["exercices"][-1]=(c["exercices"][-1][0],c["exercices"][-1][1]+compare())
    if number==22:
        c["exercices"][-1]=(c["exercices"][-1][0],c["exercices"][-1][1]+balances())
    GEO_L.append(approfondir(c,number))
