# -*- coding: utf-8 -*-
"""H23 : construire un dossier sur l'économie sénégalaise (1914–1945).
Les deux sources sont des documents contemporains, lus avec esprit critique.
Les illustrations sont des créations pédagogiques à partir de données factuelles.
"""
from .modele import fig

CNUM = 'https://cnum.cnam.fr/pgi/redir.php?ident=8HY86.7&onglet=c'
WORMS = 'https://www.wormsetcie.com/en/archives/1939/19390605de-worms-et-cierapport-non-signe-sur-dakar'
PRICES = [('1928–1929',130,140),('1929–1930',80,100),('1930–1931',45,50)]
DAKAR = [(1933,65),(1934,122.5),(1935,76),(1936,95),(1937,173),(1938,133)]

def price_chart():
    # Même axe linéaire et même unité pour les trois fourchettes.
    x = lambda v: 80 + v * 1.65
    rows = []
    for i,(year,lo,hi) in enumerate(PRICES):
        y = 55 + i * 44
        rows.append(f'<text x="12" y="{y-7}" font-size="12" font-weight="700" fill="#203b56">{year}</text>'
                    f'<path d="M{x(lo):.2f} {y}H{x(hi):.2f}" stroke="#117b86" stroke-width="8" stroke-linecap="round"/>'
                    f'<circle cx="{x(lo):.2f}" cy="{y}" r="4" fill="#20566b"/><circle cx="{x(hi):.2f}" cy="{y}" r="4" fill="#20566b"/>'
                    f'<text x="{(x(lo)+x(hi))/2:.2f}" y="{y+17}" text-anchor="middle" font-size="12" font-weight="700" fill="#203b56">{lo}–{hi}</text>')
    ticks = ''.join(f'<path d="M{x(v):.2f} 174v5" stroke="#60788e"/><text x="{x(v):.2f}" y="193" text-anchor="middle" font-size="11" fill="#203b56">{v}</text>' for v in (0,50,100,150))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 207" role="img" aria-label="Fourchettes de prix offerts pour les arachides au Sénégal de 1928–1929 à 1930–1931" font-family="system-ui,sans-serif">'
           '<rect width="360" height="207" rx="8" fill="#fff"/><text x="12" y="18" font-size="14" font-weight="800" fill="#203b56">Prix offerts aux cultivateurs</text>'
           '<text x="12" y="34" font-size="11.5" fill="#203b56">Francs de l’époque pour 100 kg</text>'
           +''.join(rows)+f'<path d="M{x(0):.2f} 174H{x(150):.2f}" stroke="#60788e"/>'+ticks+'</svg>')
    return fig(svg,"Fourchettes citées dans une note de 1931 d’un fabricant de machines agricoles : valeurs rapportées, non un relevé exhaustif de tous les marchés. Les francs de l’époque ne sont pas des francs CFA.")

def table_prix():
    return '<div class="tbl"><table><tr><th>Campagne</th><th>Prix offerts (francs de l’époque/100 kg)</th></tr>'+''.join(f'<tr><td><strong>{a}</strong></td><td>{b} à {c}</td></tr>' for a,b,c in PRICES)+'</table></div>'

def table_dakar():
    return '<div class="tbl"><table><tr><th>Année</th><th>Exportations par Dakar (milliers de tonnes)</th></tr>'+''.join(f'<tr><td><strong>{a}</strong></td><td>{str(b).replace(".",",")}</td></tr>' for a,b in DAKAR)+'</table></div>'

def enrichir(hist):
    c=hist[22]
    c["retenir"] += [
       "La crise touche à la fois les prix agricoles et les échanges : ces indicateurs peuvent évoluer différemment.",
       "Les sources coloniales ou commerciales sont des points de vue situés : elles renseignent sur la filière mais doivent être confrontées à des sources sur les populations."
    ]
    c["vocab"] += [
      "<b>Prix nominal</b> : somme exprimée dans la monnaie de la période, sans correction de l’évolution générale des prix.",
      "<b>Recette brute</b> : quantité vendue multipliée par le prix de vente ; ne pas la confondre avec le revenu net.",
      "<b>Traite arachidière</b> : organisation de l’achat, du transport et de la vente des graines, notamment à travers les maisons de commerce et les intermédiaires."
    ]
    c["sections"].append(("La crise des années 1930 : des prix agricoles en baisse",
       "<p>Le développement des exportations avant 1929 ne garantit pas des revenus stables aux producteurs. La baisse des prix internationaux et les difficultés du commerce touchent les économies coloniales spécialisées. Les ménages ruraux peuvent être affectés par la diminution de la recette tirée d’une même quantité vendue, alors que certaines dépenses ou obligations ne diminuent pas dans la même proportion.</p>"
       "<p><strong class=\"study-key\">Document A.</strong> Une note émanant d’un fabricant français de matériel agricole, publiée lors de l’exposition coloniale de 1931, rapporte les fourchettes ci-dessous pour le Sénégal. Son objectif est notamment de présenter des possibilités de développement du marché des équipements. Elle ne constitue pas un témoignage direct des cultivateurs et ne prouve pas une cause unique de la crise.</p>"
       +price_chart()+ "<p><strong>Lecture.</strong> Le point milieu des fourchettes passe approximativement de 135 à 47,5 francs pour 100 kg. À titre d’illustration, cela représente une diminution d’environ 64,8 %. Le milieu n’est pas une moyenne statistique observée ; il sert uniquement à comparer les intervalles fournis.</p>"))
    c["sections"].append(("Le rôle des ports et les variations des exportations à la veille de la guerre",
       "<p>Les réseaux de collecte relient les zones productrices aux points d’expédition. Les ports de Dakar, Rufisque et Kaolack occupent une place variable selon la période. Le rail et les routes facilitent l’arrivée des marchandises, mais le trafic portuaire dépend également des conditions commerciales et de la demande extérieure. La spécialisation expose l’économie à des chocs venus de l’extérieur.</p>"
       "<p><strong class=\"study-key\">Document B.</strong> Un rapport de la maison de commerce maritime Worms &amp; Cie, daté du 5 juin 1939 et non signé, indique les tonnages d’arachides exportées par Dakar :</p>"
       +table_dakar()+
       "<p>La quantité passe de 65 000 t en 1933 à 173 000 t en 1937, puis baisse à 133 000 t en 1938. Ce n’est ni le total des exportations du Sénégal, ni la récolte totale. Certaines graines expédiées peuvent en outre provenir d’autres territoires de l’AOF. Le document étudie l’activité portuaire du point de vue d’une entreprise : on doit le confronter à d’autres archives pour étudier le travail, le commerce local et les conditions de vie.</p>"
       "<p><strong>Passage à la guerre.</strong> Une étude 1914–1945 ne doit pas s’arrêter à ce rapport de juin 1939 : pendant la Seconde Guerre mondiale, les circuits commerciaux, le transport maritime et le ravitaillement sont perturbés. Il faut rechercher pour 1939–1945 des rapports économiques, statistiques de trafic et témoignages distincts. Aucune valeur postérieure à 1938 n’est extrapolée à partir de cette série.</p>"))
    c["exercices"].append((
      '<div class="exercise-document"><p><strong>Exercice de commentaire — Prix et recette brute pendant la crise.</strong> Les valeurs rapportées dans le document A de 1931 sont données ci-dessous.</p>'+table_prix()+
      '<p><strong>1.</strong> Décris l’évolution des trois fourchettes. Compare les points milieux de la première et de la dernière.</p><p><strong>2.</strong> Un cultivateur fictif vend exactement 500 kg au point milieu de chaque fourchette extrême. Calcule ses recettes brutes et leur écart nominal.</p><p><strong>3.</strong> Pourquoi ne faut-il pas généraliser cette simulation à tous les cultivateurs ? Présente la nature et une limite de la source.</p></div>',
      '<p><strong>1.</strong> Les intervalles se déplacent nettement vers le bas : 130–140, 80–100 puis 45–50 francs/100 kg. Points milieux : (130+140)/2 = 135 ; (45+50)/2 = 47,5. Variation relative : (47,5−135)/135 × 100 ≈ −64,8 %.</p>'
      '<p><strong>2.</strong> 500 kg représentent cinq quintaux. La recette brute fictive passe de 5 × 135 = 675 francs à 5 × 47,5 = 237,5 francs, soit −437,5 francs (−64,8 %). La baisse relative reste identique car la quantité est maintenue constante.</p>'
      '<p><strong>3.</strong> Le prix individuel et la quantité réellement vendue sont inconnus ; il manque les autres recettes, les coûts et le niveau des prix des biens consommés. Le texte de 1931 est une source contemporaine produite dans un cadre colonial et commercial ; les points milieux ne sont pas des prix moyens constatés.</p>'))
    c["exercices"].append((
      '<div class="exercise-document"><p><strong>Sujet type — Commentaire croisé : production, prix et commerce.</strong> Utilise le document A sur les prix et les chiffres du rapport portuaire de 1939 (document B).</p>'+table_dakar()+
      '<p><strong>1.</strong> Calcule l’évolution des tonnages exportés par Dakar de 1933 à 1937, puis de 1937 à 1938.</p><p><strong>2.</strong> Est-il possible d’en déduire une hausse des revenus agricoles ou un retour au niveau des prix d’avant-crise ? Justifie.</p><p><strong>3.</strong> Propose un plan en trois parties pour prolonger le dossier jusqu’à 1945 en indiquant une source à rechercher pour chaque partie.</p></div>',
      '<p><strong>1.</strong> (173−65)/65 × 100 ≈ +166,2 % ; (133−173)/173 × 100 ≈ −23,1 %. Le trafic fluctue, malgré la progression entre les deux premiers repères.</p>'
      '<p><strong>2.</strong> Non : un volume portuaire ne renseigne à lui seul ni sur le prix payé au producteur, ni sur ses recettes nettes, ni sur l’origine de toutes les graines. Les documents A et B ont des dates et des unités différentes ; on ne peut pas multiplier leurs chiffres pour obtenir les recettes nationales.</p>'
      '<p><strong>3.</strong> <b>I. Avant et pendant la crise</b> : prix, production et réseaux, à confronter à des bulletins économiques contemporains. <b>II. Fin des années 1930</b> : activité des ports et limites de la reprise, à vérifier dans les statistiques portuaires et les rapports commerciaux. <b>III. Le temps de guerre</b> : ravitaillement, transports, transformations sociales, à étudier dans les rapports administratifs et les témoignages de 1939–1945. Les documents disponibles ne couvrent pas toute la période ; annoncer les lacunes au lieu d’inventer des données.</p>'))
    c["source"] += (' Références supplémentaires, facultatives : <a href="'+CNUM+'">Quinzaine nationale de la production agricole d’outre-mer, 1931, Le matériel agricole dans les colonies françaises, p. 16, Cnum</a> (note commerciale sur le Sénégal) ; <a href="'+WORMS+'">Worms &amp; Cie, rapport non signé sur Dakar du 5 juin 1939, partie V</a> (archives de l’entreprise, données factuelles et non reproduction du document).')
    return hist
