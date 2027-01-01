# -*- coding: utf-8 -*-
"""Trois approfondissements originaux de géologie Première S2 (MEN 2015)."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def profil():
    data = '''
<g font-size="13" fill="#203650">
<text x="180" y="20" text-anchor="middle" font-size="16" font-weight="800">Profil topographique fictif</text>
<text x="14" y="39" font-weight="700">Altitude (m)</text>
<g stroke="#cbd5e1" fill="none"><path d="M53 51H335 M53 91H335 M53 131H335 M53 171H335"/></g>
<path d="M53 49 V174 H338" stroke="#334155" stroke-width="2" fill="none"/>
<g text-anchor="end"><text x="45" y="56">200</text><text x="45" y="96">160</text><text x="45" y="136">120</text><text x="45" y="176">80</text></g>
<path d="M53 151 L213 111 L333 51" fill="none" stroke="#1d4ed8" stroke-width="3"/>
<g fill="#1d4ed8"><circle cx="53" cy="151" r="4.5"/><circle cx="213" cy="111" r="4.5"/><circle cx="333" cy="51" r="4.5"/></g>
<g font-weight="700"><text x="66" y="137">A (100)</text><text x="213" y="103" text-anchor="middle">B (140)</text><text x="310" y="43" text-anchor="end">C (200)</text></g>
<g text-anchor="middle"><text x="53" y="190">0</text><text x="213" y="190">400</text><text x="333" y="190">700</text></g>
<text x="195" y="211" text-anchor="middle" font-weight="700">Distance horizontale (m)</text>
<text x="180" y="231" text-anchor="middle">A–B : 400 m ; B–C : 300 m</text>
</g>'''
    return fig(svg("Profil fictif A 100 m à 0 m, B 140 m à 400 m, C 200 m à 700 m",data,242),
               "Les abscisses sont des distances horizontales, non des longueurs sur la pente. L'axe vertical débute à 80 m ; les échelles graphique et verticale sont distinctes.")

def calcites():
    data = '''
<g fill="#203650" font-size="13">
<text x="180" y="16" text-anchor="middle" font-size="15" font-weight="800">Même minéral dominant</text>
<text x="180" y="33" text-anchor="middle" font-weight="700">Deux textures différentes</text>
<rect x="12" y="40" width="160" height="112" rx="8" fill="#f3e8cc" stroke="#64748b"/>
<rect x="188" y="40" width="160" height="112" rx="8" fill="#eff6ff" stroke="#64748b"/>
<g fill="none" stroke="#826344" stroke-width="2">
<ellipse cx="46" cy="70" rx="20" ry="12"/><path d="M29 70 Q46 57 63 70 M46 58V82"/>
<ellipse cx="126" cy="110" rx="22" ry="13"/><path d="M106 110 Q126 97 146 110 M126 97V123"/>
<circle cx="89" cy="66" r="6"/><circle cx="58" cy="118" r="5"/><circle cx="147" cy="68" r="4"/><circle cx="99" cy="131" r="4"/>
</g>
<g stroke="#64748b" stroke-width="1.7" fill="#dbeafe">
<path d="M190 42H229L242 70L222 93H190Z"/><path d="M229 42H272L292 70L265 94L242 70Z" fill="#f8fafc"/>
<path d="M272 42H346V83L317 99L292 70Z"/><path d="M190 93H222L246 119L226 150H190Z" fill="#f8fafc"/>
<path d="M222 93L242 70L265 94L278 125L246 119Z" fill="#e0e7ff"/><path d="M265 94L292 70L317 99L313 132L278 125Z"/>
<path d="M317 99L346 83V150H314L313 132Z" fill="#f8fafc"/><path d="M226 150L246 119L278 125L290 150Z"/><path d="M278 125L313 132L314 150H290Z" fill="#e0e7ff"/>
</g>
<g text-anchor="middle" font-weight="700"><text x="92" y="175">A. Calcaire fossilifère</text><text x="268" y="175">B. Marbre</text></g>
<g text-anchor="middle"><text x="92" y="195">Restes de coquilles</text><text x="92" y="211">dans une matrice</text><text x="268" y="195">Cristaux de calcite</text><text x="268" y="211">jointifs recristallisés</text></g>
<text x="180" y="236" text-anchor="middle" font-size="12">Schémas de texture, sans échelle ni photo réelle.</text>
</g>'''
    return fig(svg("Deux textures schématiques : calcaire fossilifère et marbre à cristaux jointifs de calcite",data,245),
               "Exemple conceptuel : la calcite peut dominer dans les deux roches, mais les structures et l'histoire géologique diffèrent.")

def trajet():
    data = '''
<g font-size="13" fill="#203650" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Deux itinéraires d’une roche calcaire</text>
<rect x="106" y="37" width="148" height="43" rx="7" stroke="#64748b" fill="#fef3c7"/>
<text x="180" y="54" font-weight="750">Calcaire</text><text x="180" y="71">Roche sédimentaire</text>
<path d="M180 80 V93 H90 V112 m-5 -7 5 7 5 -7 M180 93 H270 V112 m-5 -7 5 7 5 -7" stroke="#475569" stroke-width="2" fill="none"/>
<rect x="10" y="112" width="160" height="49" rx="7" fill="#e0f2fe" stroke="#64748b"/>
<text x="90" y="132" font-weight="700">Dissolution</text><text x="90" y="149">Espèces dissoutes</text>
<rect x="190" y="112" width="160" height="49" rx="7" fill="#ede9fe" stroke="#64748b"/>
<text x="270" y="132" font-weight="700">Métamorphisme</text><text x="270" y="149">À l’état solide</text>
<path d="M90 161 V186 m-5 -7 5 7 5 -7 M270 161 V186 m-5 -7 5 7 5 -7" stroke="#475569" stroke-width="2" fill="none"/>
<rect x="10" y="186" width="160" height="57" rx="7" fill="#e0f2fe" stroke="#64748b"/>
<text x="90" y="203" font-weight="700">Transport par l’eau</text><text x="90" y="219">Précipitation possible</text><text x="90" y="235">de carbonates</text>
<rect x="190" y="186" width="160" height="57" rx="7" fill="#ede9fe" stroke="#64748b"/>
<text x="270" y="203" font-weight="700">Marbre</text><text x="270" y="219">Roche métamorphique</text><text x="270" y="235">Exhumation possible</text>
<text x="180" y="268" font-weight="700">Pas de trajet unique ou obligatoire</text>
<text x="180" y="286" font-size="12">Schéma conceptuel, selon les conditions.</text>
</g>'''
    return fig(svg("Deux trajectoires : dissolution et précipitation éventuelle de carbonates ou métamorphisme en marbre",data,296),
               "Le devenir dépend des conditions de surface ou de profondeur. Le marbre n'est pas le résultat de la précipitation directe de carbonates dissous.")

def enrichir(c):
    slug=c["slug"]
    if slug not in {"carte-geologique","types-roches","cycle-roches"}:return
    assert len(c["exercices"])==8
    if slug=="carte-geologique":
        c["retenir"].append("<strong>Pente moyenne :</strong> le dénivelé rapporté à une distance horizontale permet de comparer deux portions de profil, même si les échelles verticale et horizontale du dessin diffèrent.")
        c["vocab"].extend(["<strong>Dénivelé signé</strong> : altitude d’arrivée moins altitude de départ.", "<strong>Exagération verticale</strong> : rapport entre l’échelle de distance horizontale et l’échelle d'altitude, lorsque toutes deux sont exprimées en mètres réels par centimètre de dessin."])
        c["sections"].append(("Comparer des pentes et lire l’échelle verticale",
            p("Une pente moyenne signée s’exprime en pourcentage : \\(p=\\frac{z_{fin}-z_{début}}{d_{horiz}}\\times100\\). Elle est positive pour une montée et négative pour une descente dans le sens choisi. Le dénominateur est la distance horizontale réelle ; la longueur du trait incliné sur le croquis n’est pas cette distance.")+
            profil()+T(["Point","Distance horizontale (m)","Altitude (m)"],[["A","0","100"],["B","400","140"],["C","700","200"]])+
            p("Il peut être utile de dessiner les hauteurs avec une échelle verticale différente pour rendre le relief plus visible. Si 1 cm horizontal représente 100 m et 1 cm vertical représente 20 m, le relief est amplifié par 5. Les altitudes et les distances lues sur les axes restent utilisables ; un angle mesuré sur la figure amplifiée ne représente pas nécessairement la pente réelle.")))
        c["exemples"].append(("Distinguer relief et représentation","Sur un autre profil, une montée de 30 m sur 600 m horizontaux donne \\(\\frac{30}{600}\\times100=5\\,\\%\\). Changer l’échelle du dessin ne modifie pas cette pente réelle."))
        c["methode"].append("Pour lire une pente, relever deux altitudes et la distance horizontale, calculer le dénivelé signé, puis diviser et multiplier par 100.")
        c["pieges"].append("Mesurer une inclinaison sur un profil dont les échelles verticale et horizontale sont différentes et la présenter comme l'angle réel.")
        c["exercices"].extend([
           ("À partir du profil fictif A–B–C, calculer les pentes moyennes de A vers B et de B vers C. Quelle portion est la plus raide ?",
            "A–B : \\(\\frac{140-100}{400}\\times100=10\\,\\%\\). B–C : \\(\\frac{200-140}{300}\\times100=20\\,\\%\\). La portion B–C est deux fois plus pentue en moyenne. On compare les dénivelés relativement aux distances horizontales."),
           ("Un autre profil est dessiné avec 1 cm horizontal pour 200 m réels et 1 cm vertical pour 50 m réels. Quel est le facteur d’exagération verticale ? L’angle tracé est-il l’angle réel de la pente ?",
            "Facteur : \\(\\frac{200}{50}=4\\). Les hauteurs sont amplifiées quatre fois relativement aux distances horizontales. Un angle mesuré directement sur ce dessin n'est donc pas l'angle véritable ; il faut utiliser les valeurs réelles.")
        ])
    elif slug=="types-roches":
        c["retenir"].append("Deux roches de <strong>composition minéralogique proche</strong> peuvent avoir des genèses différentes : croiser texture, structures, composition et contexte.")
        c["sections"].append(("Un même constituant, plusieurs histoires",calcites()+
            p("Un calcaire fossilifère est une roche sédimentaire qui conserve parfois des restes d'organismes. Un marbre peut résulter de la recristallisation du calcaire à l’état solide ; la recristallisation modifie la texture et peut effacer les structures fossiles. Ces critères sont enrichis par le contexte géologique : une roche riche en calcite n’est pas nécessairement un calcaire sédimentaire.")+
            T(["Observation","Interprétation possible","À compléter par"],[["Fossiles et matrice carbonatée","Origine sédimentaire","Position des couches"],["Calcite recristallisée en cristaux jointifs","Métamorphisme possible","Contact et contexte métamorphique"],["Verre et vacuoles dans une lave solidifiée","Refroidissement rapide et bulles de gaz","Minéralogie et contexte volcanique"]])+
            p("Une <strong>vacuole</strong> est une cavité pouvant correspondre à une ancienne bulle de gaz dans une lave solidifiée. Dans le dossier ci-dessus, verre, vacuoles et contexte volcanique constituent des indices convergents. Un trou isolé dans une roche peut cependant avoir d’autres origines, notamment l’altération.")))
        c["methode"].append("En cas de composition proche, rechercher les textures : grains cimentés, structures fossiles, cristaux jointifs ou orientés, verre et vacuoles ; confronter ensuite au contexte.")
        c["pieges"].append("Déduire la genèse d'une roche de son minéral dominant sans examiner sa texture ni son contexte.")
        c["exercices"].extend([
           ("A contient surtout de la calcite et des fragments de coquilles dans une matrice. B contient aussi de la calcite, mais sous forme de cristaux recristallisés jointifs ; B provient d'une zone métamorphique. Classer A et B et expliquer pourquoi la composition ne suffit pas.",
            "A est compatible avec un <strong>calcaire sédimentaire fossilifère</strong> ; B avec un <strong>marbre métamorphique</strong>. Leur composition dominante est semblable, mais la texture, les restes de coquilles et le contexte métamorphique révèlent des histoires différentes."),
           ("Dans une coulée ancienne, un échantillon présente une matrice en partie vitreuse, de très petits cristaux et des cavités arrondies. Proposer une famille et deux indices utiles. Ces cavités suffisent-elles à identifier la composition exacte ?",
            "Une roche <strong>magmatique volcanique</strong> est compatible avec le contexte de coulée et une matrice vitreuse à petits cristaux, indice d'un refroidissement rapide. Les cavités peuvent être des vacuoles formées par des bulles de gaz. Elles ne suffisent pas à déterminer la composition ni le nom précis de la roche.")
        ])
    else:
        c["retenir"].append("Les <strong>processus de surface</strong> peuvent transporter non seulement des fragments solides, mais aussi des espèces dissoutes ; leur devenir dépend du milieu.")
        c["sections"].append(("Trajectoires distinctes et indices géologiques",trajet()+
            p("En surface, une partie du calcaire peut se dissoudre et être transportée sous forme d’espèces dissoutes. Lorsque les conditions physico-chimiques sont favorables, des carbonates peuvent précipiter et participer à la formation de nouveaux dépôts carbonatés. Dans un autre contexte, le calcaire peut se recristalliser en marbre à l’état solide. S’il est exhumé et érodé, le marbre peut à son tour fournir des fragments ou des espèces dissoutes.")+
            T(["Indice dans un document","Processus à relier"],[["Fragments et grains classés dans un dépôt","Altération, transport, dépôt"],["Carbonates précipités à partir d'une eau chargée","Dissolution, transport en solution, précipitation"],["Recristallisation du calcaire au contact d’une intrusion","Métamorphisme de contact"],["Fragments de marbre dans un dépôt récent","Exhumation et érosion du marbre, puis transport et dépôt"]])+
            p("Ces observations permettent de proposer des relations et un ordre relatif, sans attribuer une durée fixe à chaque étape et sans supposer que toutes les roches suivent la totalité du cycle.")))
        c["methode"].append("Distinguer les indices de transport en solution, de dépôt de fragments, d'une transformation solide et d'une cristallisation à partir d'un magma.")
        c["pieges"].append("Croire que le seul transport possible est celui de grains solides ou que toutes les roches doivent passer par le magma.")
        c["exercices"].extend([
           ("Une roche calcaire est altérée ; des espèces dissoutes sont transportées par l'eau, puis des carbonates précipitent en aval. Identifier les processus et dire si le passage par un magma est nécessaire.",
            "Il s'agit de <strong>dissolution</strong>, de transport en solution puis de <strong>précipitation</strong> de carbonates. L'accumulation et la consolidation peuvent contribuer à une nouvelle roche sédimentaire. Aucun magma n'est nécessaire dans cette trajectoire."),
           ("Dossier fictif : des couches calcaires sont recoupées par une intrusion ; au contact, elles ont recristallisé en marbre. Des fragments de ce marbre se retrouvent ensuite dans un dépôt de graviers. Reconstituer l'ordre des événements en justifiant les relations entre familles de roches.",
            "1. Dépôt puis consolidation des sédiments carbonatés en calcaire. 2. Mise en place de l'intrusion qui recoupe les couches déjà présentes, et chaleur entraînant le métamorphisme du calcaire en marbre. 3. Exhumation, érosion du marbre, transport et dépôt des fragments : le dépôt est postérieur au marbre. Cette succession relie des roches sédimentaires, magmatiques et métamorphiques sans imposer leur fusion.")
        ])
    c["source"]+=" Approfondissement original : schémas et données pédagogiques fictifs ; compétences documentaires du programme MEN/IGEF 2015."
    assert len(c["exercices"])==10
