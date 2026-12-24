# -*- coding: utf-8 -*-
"""Supports historiques autonomes pour les deux leçons cartographiques.
Les cartes sont hébergées une seule fois dans assets/cartes-histoire, sans appel externe.
"""
from .modele import table, fig

BASE="../../assets/cartes-histoire/"

def carte(name, width, height, alt, credit, zoom):
    url=BASE+name
    return fig(f'<a href="{url}" aria-label="{zoom}"><img src="{url}" width="{width}" height="{height}" alt="{alt}" style="display:block;max-width:100%;height:auto;margin:8px auto;border:1px solid #8794a2;border-radius:8px;background:#fff" decoding="async"></a>',
               credit+f'<br><a href="{url}">🔎 Agrandir la carte (sur notre site)</a>')

C1870=carte('afrique-1870.webp',2100,1709,
  'Carte ancienne de l’Afrique en 1870, avec contours politiques colorés et détail de la colonie du Cap. Les principaux repères sont expliqués dans le tableau ci-dessous.',
  'Document d’époque : Heinrich Kiepert, Africa, Neuer Handatlas nº 33, Berlin, Dietrich Reimer, 1870. Collection du Leibniz-Institut für Länderkunde, numérisation CC0. Version WebP allégée, carte entière.',
  'Agrandir la carte historique de 1870')
C1914=carte('afrique-1914.webp',2000,1889,
  'Carte en français des possessions européennes et des territoires indépendants en Afrique vers 1914. France en violet, Royaume-Uni en rose, Allemagne en bleu, Belgique en jaune-orangé, Portugal en vert foncé, Italie en vert clair, Espagne en jaune. Les principaux territoires sont détaillés dans le tableau ci-dessous.',
  'Carte de synthèse rétrospective, non document d’époque : Hogweard, Carte de l’Afrique en 1914, 1er octobre 2024, Wikimedia Commons, domaine public déclaré. Conversion WebP ; couleurs et légende conservées.',
  'Agrandir la carte de 1914')

REGIONS_1870=[
 ['Nord','Algérie : présence française depuis 1830. Maroc indépendant ; Tunisie et Tripolitaine liées à l’Empire ottoman à des degrés différents. Égypte sous dynastie khédiviale, dans le cadre ottoman.'],
 ['Ouest','Implantations françaises à Saint-Louis, Gorée, Dakar et extension inégale au Sénégal ; britanniques en Gambie, Sierra Leone et sur la Côte-de-l’Or. Nombreuses puissances africaines autonomes (par exemple Asante, Sokoto, royaumes wolofs).'],
 ['Centre et est','Présences commerciales sur certains littoraux ; de nombreux États et sociétés africains contrôlent l’intérieur. Le sultanat de Zanzibar anime des réseaux commerciaux ; l’Éthiopie conserve son autonomie.'],
 ['Sud','Colonie britannique du Cap et Natal ; républiques boers du Transvaal et de l’État libre d’Orange, sociétés et royaumes africains. Implantations portugaises sur les littoraux de l’Angola et du Mozambique.']
]
REGIONS_1914=[
 ['France (violet)','Algérie, protectorats de Tunisie et d’une grande partie du Maroc ; AOF (dont Sénégal), AEF, Madagascar.'],
 ['Royaume-Uni (rose)','Gambie, Sierra Leone, Côte-de-l’Or (Ghana actuel), Nigeria, Afrique orientale britannique, Ouganda, Rhodésies, Union sud-africaine. Soudan anglo-égyptien ; Égypte occupée depuis 1882.'],
 ['Allemagne (bleu)','Togo, Cameroun, Afrique orientale allemande et Sud-Ouest africain allemand.'],
 ['Belgique (jaune-orangé)','Congo belge : annexé par la Belgique en 1908.'],
 ['Portugal (vert foncé)','Angola, Mozambique, Guinée portugaise et îles du Cap-Vert.'],
 ['Italie (vert clair)','Libye, Érythrée, Somalie italienne.'],
 ['Espagne (jaune vif)','Sahara espagnol, Guinée espagnole et zones du protectorat marocain.'],
 ['Indépendance (beige)','Liberia, indépendant depuis 1847 ; Éthiopie (Abyssinie sur la carte), qui préserve son indépendance après Adoua en 1896.']
]

POWER_COLORS={
 'France (violet)':('France','Violet','#b993d6'),
 'Royaume-Uni (rose)':('Royaume-Uni','Rose','#ffb3bb'),
 'Allemagne (bleu)':('Allemagne','Bleu','#1517e9'),
 'Belgique (jaune-orangé)':('Belgique','Jaune-orangé','#ffcc00'),
 'Portugal (vert foncé)':('Portugal','Vert foncé','#008000'),
 'Italie (vert clair)':('Italie','Vert clair','#92ff43'),
 'Espagne (jaune vif)':('Espagne','Jaune vif','#ffe900'),
 'Indépendance (beige)':('Indépendance','Beige','#e8dcb3')
}

def power_table(rows):
    result=[]
    for key,explanation in rows:
        name,color,swatch=POWER_COLORS[key]
        label=f'<strong class="map-key" style="display:block;font-size:1.16em;line-height:1.25;font-weight:800">{name}</strong><span style="display:inline-flex;align-items:center;gap:5px;font-size:.88em;margin-top:3px"><span aria-hidden="true" style="display:inline-block;flex:0 0 .85em;width:.85em;height:.85em;border:1px solid #6b7280;border-radius:2px;background:{swatch}"></span>{color}</span>'
        result.append((label,explanation))
    return '<div id="legende-1914" style="scroll-margin-top:12px">'+table(['Puissance / couleur','Territoires et repères'],result)+'</div>'

COMMON_REF='Programme CNHG, septembre 2004, Première, histoire, leçons 6 et 8 (Office du Baccalauréat, PDF du programme p. 24–25). UNESCO, Histoire générale de l’Afrique, vol. VI–VII. Fiche pédagogique non officielle ; les supports de travail sont intégralement intégrés à la page.'

def enrichir(c,n):
    """Préserve intitulé, slug et progression ; remplace les anciennes tâches dépendantes de sites externes."""
    c['formules']=[["1870", "Implantations européennes encore inégales ; nombreuses souverainetés africaines."], ["1884–1885", "Conférence de Berlin : règles internationales concernant commerce, navigation et nouvelles possessions côtières."], ["1914", "Extension du partage colonial ; Liberia et Éthiopie restent formellement indépendants."]]
    c['vocab']=["<b>Comptoir</b> : établissement commercial, sans nécessairement dominer tout l’arrière-pays.","<b>Colonie</b> : territoire placé sous administration et domination d’une puissance extérieure.","<b>Protectorat</b> : autorité locale maintenue en principe, mais souveraineté limitée par une puissance protectrice.","<b>Souveraineté</b> : autorité politique d’un État sur un territoire.","<b>Zone d’influence</b> : espace soumis à des pressions ou privilèges, sans équivalence automatique avec une colonie."]
    c['methode']=["Présente le document : nature, auteur ou créateur, titre, date de production et date représentée.","Repère l’orientation, l’échelle et les figurés ; distingue noms historiques et noms actuels.","Localise deux exemples précis, puis explique le contraste entre régions.","Interprète les couleurs et les limites sans confondre revendication, statut juridique et contrôle effectif.","Conclue par une phrase nuancée et compare, si nécessaire, les deux cartes présentes sur notre site."]
    c['pieges']=["Projeter les frontières et noms actuels sur 1870 ou 1914.","Traiter les territoires non colorés comme des espaces vides ou sans organisation politique.","Assimiler comptoir, protectorat et colonie ou couleur et contrôle total.","Attribuer à la conférence de Berlin le tracé instantané de toutes les frontières.","Confondre une carte historique produite en 1870 et une carte pédagogique moderne représentant 1914."]
    if n==6:
        c['source']=COMMON_REF+' Carte : H. Kiepert, Africa, Neuer Handatlas nº 33 (1870), collection Leibniz-Institut für Länderkunde, Wikimedia Commons (CC0).'
        c['sections']=[
          ('Carte historique de 1870', C1870+'<p>Cette carte originale de 1870, en allemand, représente aussi le relief et les cours d’eau. Les contours colorés et les noms d’époque sont à analyser comme des indications historiques ; les zones intérieures ne sont pas forcément des espaces sans États ni pouvoirs. Le tableau traduit et contextualise l’information pour étudier sans consulter un autre site.</p>'),
          ('Un continent aux situations politiques multiples','<p>À la veille de la forte accélération des conquêtes coloniales, l’implantation européenne demeure très inégale. Dans certaines régions, des comptoirs relient le commerce intérieur aux marchés extérieurs. D’autres territoires, comme l’Algérie et le Cap, sont déjà soumis à une colonisation plus étendue. De nombreux États, royaumes et sociétés africains organisent leurs propres activités, alliances, échanges et institutions.</p>'+table(['Région','Repères vers 1870'],[(f'<strong class="map-key" style="display:block;font-size:1.16em;line-height:1.25;font-weight:800">{a}</strong>',b) for a,b in REGIONS_1870])),
          ('Le Sénégal et l’Afrique occidentale','<p>Saint-Louis et Gorée constituent des points anciens de présence française ; Dakar connaît un essor à partir du milieu du XIXe siècle. Les autorités françaises étendent leur influence, notamment dans la vallée du Sénégal, mais les royaumes et pouvoirs locaux continuent d’agir, de négocier et de résister. Une implantation sur la côte ne signifie donc pas que tout le territoire du Sénégal actuel est déjà conquis.</p>'),
          ('Du commerce au partage territorial','<p>Les rivalités commerciales, les intérêts stratégiques et la recherche de prestige s’accentuent au cours de la seconde moitié du XIXe siècle. Les transformations aboutissent, entre autres, à la conférence de Berlin (1884–1885), puis aux conquêtes, accords et résistances qui modifient progressivement les frontières. Compare avec <a href="hist-p08.html">la carte de 1914 intégrée à la leçon 8</a>.</p>')]
        c['exemples']=[('Commentaire guidé, entièrement sur cette page','<p><b>Observation :</b> des zones littorales apparaissent clairement sur le document, alors que le statut de nombreux espaces intérieurs reste difficile à déduire. <b>Explication :</b> les implantations européennes sont localisées et inégales ; les États africains jouent toujours un rôle majeur. <b>Limite :</b> la carte est conçue par un cartographe européen ; elle n’est ni un recensement de tous les États africains ni une photographie uniforme du contrôle territorial.</p>')]
        c['exercices']=[
           ("Pourquoi ne faut-il pas projeter les frontières d’aujourd’hui sur 1870 ?","<p>Les États, royaumes et limites politiques ont changé. Les cartes anciennes emploient des catégories et représentations propres à leur époque.</p>"),
           ("Distingue comptoir et colonie, puis donne un exemple dans le tableau.","<p>Le comptoir est un établissement d’échange ; la colonie implique une domination politique et administrative. Les implantations littorales et la colonie du Cap illustrent cette différence, sans supposer un statut identique pour tous les comptoirs.</p>"),
           ("Commentaire : compare une implantation de l’Afrique occidentale à un espace intérieur à partir de la carte et du tableau.","<p>Présente Kiepert, 1870. Les lieux côtiers, par exemple Saint-Louis, sont reliés à des activités commerciales et à une présence européenne. À l’intérieur, Asante ou Sokoto illustrent la persistance de pouvoirs africains autonomes. La carte ne suffit pas à démontrer leur administration exacte.</p>"),
           ("Présente le document : titre, date, nature, auteur, intérêt et une limite.","<p>Africa, 1870, carte d’atlas de Heinrich Kiepert. Elle situe géographiquement des lieux, limites et implantations ; sa langue, ses catégories et le point de vue du cartographe limitent certaines interprétations.</p>"),
           ("Sujet type : « Expliquez l’inégalité de la présence européenne en Afrique vers 1870. » Propose une problématique et un plan.","<p>Comment le contraste entre implantations européennes et pouvoirs africains structure-t-il l’Afrique vers 1870 ? I. Présences littorales et commerciales ; II. Formes de colonisation plus étendues au nord et au sud ; III. Souverainetés africaines et limites d’une lecture uniquement européenne. Conclus sur la diversité des situations.</p>")]
    else:
        c['source']=COMMON_REF+' Carte de synthèse : Hogweard, Carte de l’Afrique en 1914 (1er octobre 2024), Wikimedia Commons, domaine public déclaré ; fichier original SHA-1 94133dba20685ea12521331f0f8ae95241967673. Référence historique complémentaire : Wagner & Debes, Africa, 1914, Library of Congress (notice 2021668660).'
        c['sections']=[
          ('Carte commentée de l’Afrique vers 1914',C1914+'<p>La carte représente les principales possessions et zones de domination à la veille de la Première Guerre mondiale. Les couleurs signalent les puissances coloniales ou les situations d’indépendance, non un contrôle identique dans chaque région. L’occupation britannique de l’Égypte date de 1882 ; le protectorat britannique formel est proclamé en décembre 1914, après le début du conflit.</p>'),
          ('Les principales puissances et leurs territoires',power_table(REGIONS_1914)+'<p>Les protectorats, colonies et dépendances ne présentent pas tous le même statut juridique. L’AOF et l’AEF sont des fédérations coloniales françaises : les anciennes dénominations (Côte-de-l’Or, Haut-Sénégal et Niger, Rhodésies, etc.) ne coïncident pas toujours avec les États actuels.</p>'),
          ('Le Sénégal dans l’Afrique occidentale française','<p>L’Afrique occidentale française est constituée en 1895 et Dakar devient sa capitale en 1902. Le Sénégal est intégré à cette organisation régionale, qui comprend plusieurs colonies ; les limites et structures administratives évoluent. Les activités, notamment l’arachide, les transports et les villes portuaires, sont insérées dans les circuits coloniaux. Les populations ne sont pas de simples objets de la domination : elles négocient, travaillent, organisent leurs communautés et opposent des résistances.</p>'),
          ('Comparer 1870 et 1914 : un changement majeur','<p>En 1870, la présence coloniale européenne reste concentrée dans des noyaux de domination et de nombreux ports, tandis que des puissances africaines contrôlent d’importants espaces. Entre 1870 et 1914, l’impérialisme européen s’accélère : rivalités politiques, commerciales et stratégiques, conférences, accords et conquêtes. La conférence de Berlin (1884–1885) favorise la compétition sans partager elle-même chaque territoire. En 1914, la quasi-totalité de l’Afrique est revendiquée ou administrée par des puissances coloniales, à l’exception notable de l’Éthiopie et du Liberia.</p>'+table(['Vers 1870','Vers 1914'],[['Implantations inégales et souverainetés africaines nombreuses.','Territoires coloniaux beaucoup plus étendus, statuts divers.'],['Comptoirs, commerce, premières colonisations.','Fédérations coloniales, administrations, exportations et infrastructures.'],['Autonomie de nombreux États et sociétés.','Indépendance du Liberia et de l’Éthiopie ; résistances et négociations continuent.']])+'<p>Voir aussi <a href="hist-p06.html">la carte d’époque de 1870, sur notre site</a>.</p>'),
          ('Limites du document','<p>Une carte de synthèse réalisée de nos jours aide à visualiser les statuts et les lieux. Elle simplifie nécessairement les situations historiques, ne démontre ni les conditions de vie ni l’étendue concrète de l’autorité dans chaque localité. Elle doit être distinguée d’un document d’époque et complétée par des connaissances historiques.</p>')]
        c['exemples']=[('Exemple de commentaire rédigé','<p><b>Présentation.</b> La carte rétrospective de Hogweard représente l’Afrique vers 1914, avec des couleurs correspondant aux principales puissances. <b>Analyse.</b> Le Sénégal et le Haut-Sénégal-Niger figurent dans les espaces français, tandis que le Nigeria appartient au groupe britannique et le Congo au groupe belge. L’Afrique orientale allemande montre que les possessions s’étendent aussi à l’est du continent. <b>Interprétation.</b> Par rapport à 1870, le partage colonial s’est donc considérablement accru. Le Liberia et l’Éthiopie conservent leur indépendance formelle. <b>Limite.</b> Les couleurs ne signifient pas que chaque zone est contrôlée de manière effective ou uniforme.</p>')]
        c['exercices']=[
           ("Identifie deux États qui n’étaient pas formellement colonies européennes en 1914.","<p>Le Liberia (indépendant depuis 1847) et l’Éthiopie, appelée Abyssinie sur la carte.</p>"),
           ("Que révèle la comparaison des positions de 1870 et de 1914 ?","<p>Elle montre l’extension très importante de la domination européenne, qui passe de positions inégales à des territoires revendiqués ou administrés de manière beaucoup plus étendue. Le contrôle réel reste variable et les résistances ne disparaissent pas.</p>"),
           ("Associe Sénégal, Nigeria, Congo belge, Angola, Togo, Libye et Sahara espagnol à leurs puissances vers 1914.","<p>Sénégal : France ; Nigeria : Royaume-Uni ; Congo belge : Belgique ; Angola : Portugal ; Togo : Allemagne ; Libye : Italie ; Sahara espagnol : Espagne.</p>"),
           ("Commentaire : explique la phrase « une couleur ne suffit pas à établir un contrôle uniforme ».","<p>La couleur code un statut ou une revendication. Dans un protectorat, l’autorité locale peut subsister formellement ; dans de nombreux territoires, les administrations restent inégalement implantées et les populations conservent des formes d’autonomie ou de résistance. Il faut donc distinguer carte politique et réalité du pouvoir.</p>"),
           ("Sujet type : « Comparez les positions européennes en Afrique en 1870 et en 1914. » Rédige une introduction et propose un plan.","<p>Au XIXe siècle, les relations entre l’Europe et l’Afrique se transforment profondément : les implantations commerciales et colonisations inégales s’étendent en quelques décennies. Comment expliquer ce passage à une domination territoriale étendue ? I. Diversité des positions vers 1870 ; II. Rivalités, Berlin et expansion coloniale ; III. Afrique vers 1914 : statuts, indépendances, résistances et limites du partage. La conclusion doit souligner que l’évolution est majeure mais que la souveraineté et la maîtrise effective ne coïncident pas partout.</p>")]
    termes = ["implantations européennes", "comptoirs", "colonisation", "souveraineté", "royaumes", "conférence de Berlin", "Liberia", "Éthiopie", "Afrique occidentale française", "Afrique équatoriale française", "protectorat", "contrôle effectif", "résistances", "carte de synthèse", "document d’époque"]
    import re
    def relief(texte):
        # Un terme est signalé au plus une fois par passage. Ne jamais modifier les balises ou liens.
        chunks=re.split(r'(<[^>]*>)',texte)
        seen=set();depth=0
        for i,chunk in enumerate(chunks):
            if i%2:
                if re.match(r'<(?:strong|b|a|svg)\b',chunk,flags=re.I):depth+=1
                if re.match(r'</(?:strong|b|a|svg)\b',chunk,flags=re.I):depth=max(0,depth-1)
                continue
            if depth:continue
            for term in termes:
                if term in seen:continue
                pattern=re.compile(r'(?<![\w])'+re.escape(term)+r'(?![\w])',re.I)
                if pattern.search(chunk):
                    chunk=pattern.sub(lambda m:'<strong class="map-key">'+m.group(0)+'</strong>',chunk,count=1);seen.add(term)
            chunks[i]=chunk
        return ''.join(chunks)
    c['retenir']=[relief(t) for t in c['retenir']]
    c['sections']=[(t,relief(h)) for t,h in c['sections']]
    c['exemples']=[(t,relief(h)) for t,h in c['exemples']]
    return c
