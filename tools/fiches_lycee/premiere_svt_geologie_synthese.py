# -*- coding: utf-8 -*-
"""Première : lecture critique de documents géologiques (MEN/IGEF 2015)."""
from .premiere_svt_complements import T, p, svg
from .modele import fig


def affleurements():
    return fig(svg("Deux affleurements en place et un sondage sous une couverture", '''
<g fill="#203650" font-size="13" text-anchor="middle">
<text x="180" y="20" font-weight="800" font-size="16">Trois observations d'un terrain</text>
<path d="M20 74 H340" stroke="#334155" stroke-width="2"/>
<g fill="#d9a85d" stroke="#92400e" stroke-width="1.5"><rect x="20" y="75" width="70" height="50"/><rect x="270" y="75" width="70" height="50"/></g>
<path d="M20 86 H90 M20 100 H90 M20 114 H90 M270 86 H340 M270 100 H340 M270 114 H340" stroke="#92400e"/>
<rect x="90" y="75" width="180" height="23" fill="#d4ddc4" stroke="#647d52"/>
<path d="M90 100 H270 V125 H90Z" fill="#e2e8f0" stroke="#64748b" stroke-dasharray="5 3"/>
<text x="55" y="61" font-weight="800">A</text><text x="180" y="61" font-weight="800">B</text><text x="305" y="61" font-weight="800">C</text>
<path d="M180 98 V157" stroke="#334155" stroke-width="2"/>
<rect x="171" y="100" width="18" height="50" fill="#d9a85d" stroke="#92400e"/><path d="M171 111 H189 M171 123 H189 M171 135 H189" stroke="#92400e"/>
<text x="180" y="174">Carotte B : grès</text>
<g text-anchor="start"><rect x="20" y="191" width="21" height="12" fill="#d9a85d" stroke="#92400e"/><text x="50" y="202">Grès identifié</text><rect x="20" y="212" width="21" height="12" fill="#d4ddc4" stroke="#647d52"/><text x="50" y="223">Couverture meuble</text><rect x="20" y="233" width="21" height="12" fill="#e2e8f0" stroke="#64748b" stroke-dasharray="4 2"/><text x="50" y="244">Zone non observée directement</text></g>
<text x="180" y="263" font-size="11">Coupe conceptuelle (sans échelle)</text>
</g>''',276),"Coupe fictive : A et C sont des affleurements de grès en place ; une couverture meuble masque le sous-sol entre eux. La carotte du sondage B identifie également du grès sous cette couverture. Les zones grises restent non observées directement.")


def aureole():
    return fig(svg("Distances à un contact et indices de recristallisation d'une roche encaissante", '''
<g fill="#203650" font-size="12" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Un transect dans l'auréole</text>
<rect x="20" y="45" width="62" height="104" fill="#f2a5a0" stroke="#9f1239" stroke-width="1.5"/>
<rect x="82" y="45" width="85" height="104" fill="#f6ca92" stroke="#9a3412"/>
<rect x="167" y="45" width="67" height="104" fill="#fef0bf" stroke="#a16207"/>
<rect x="234" y="45" width="106" height="104" fill="#e2e8f0" stroke="#64748b"/>
<path d="M82 45 V149" stroke="#9f1239" stroke-width="3"/>
<text x="51" y="85" font-weight="800">Intrusion</text><text x="51" y="102">solidifiée</text>
<g fill="#203650"><circle cx="99" cy="97" r="5"/><circle cx="184" cy="97" r="5"/><circle cx="303" cy="97" r="5"/></g>
<g font-weight="800"><text x="99" y="79">A</text><text x="184" y="79">B</text><text x="303" y="79">C</text></g>
<path d="M82 150 H340 M82 146 V155 M99 146 V155 M184 146 V155 M303 146 V155" stroke="#334155" stroke-width="1.5"/>
<g font-size="11"><text x="82" y="168" text-anchor="end">0</text><text x="99" y="168">10</text><text x="184" y="168">60</text><text x="303" y="168">130</text></g>
<text x="211" y="185">Distance au contact (m)</text>
<g text-anchor="start"><rect x="20" y="202" width="18" height="13" fill="#f6ca92" stroke="#9a3412"/><text x="45" y="213">Recristallisation forte</text><rect x="20" y="223" width="18" height="13" fill="#fef0bf" stroke="#a16207"/><text x="45" y="234">Recristallisation faible</text><rect x="20" y="244" width="18" height="13" fill="#e2e8f0" stroke="#64748b"/><text x="45" y="255">Pas d'indice visible</text></g>
<text x="180" y="277" font-size="11">Modèle fictif, distances indicatives.</text>
</g>''',287),"Dans ce modèle fictif, la roche encaissante de même composition initiale présente une recristallisation forte à A (10 m du contact), faible à B (60 m), et aucun indice visible à C (130 m). Les couleurs sont associées à des observations, non à une mesure directe de température.")


def encadrement():
    return fig(svg("Coupe fictive non renversée avec deux niveaux de cendres datés encadrant un fossile", '''
<g fill="#203650" font-size="13" text-anchor="middle">
<text x="180" y="20" font-size="16" font-weight="800">Encadrer l'âge d'une couche</text>
<rect x="22" y="38" width="316" height="45" fill="#e5e7eb" stroke="#475569"/>
<rect x="22" y="83" width="316" height="23" fill="#c7d2fe" stroke="#4338ca"/>
<rect x="22" y="106" width="316" height="92" fill="#f5deb3" stroke="#92400e"/>
<rect x="22" y="198" width="316" height="23" fill="#c7d2fe" stroke="#4338ca"/>
<rect x="22" y="221" width="316" height="38" fill="#e5e7eb" stroke="#475569"/>
<text x="180" y="65">Couche supérieure</text><text x="180" y="99" font-weight="800">Cendre B : 92 Ma</text>
<g transform="translate(180 139)" stroke="#92400e" fill="none" stroke-width="2"><ellipse rx="18" ry="13"/><path d="M16 0 C8 -10 -10 -8 -9 2 C-9 11 8 8 7 0 C6 -4 0 -4 -1 1"/></g>
<text x="180" y="175" font-weight="800">Couche à fossile en place</text>
<text x="180" y="214" font-weight="800">Cendre A : 100 Ma</text><text x="180" y="245">Couche inférieure</text>
<text x="180" y="278" font-size="12">Dépôts non renversés · valeurs fictives</text>
</g>''',288),"Le niveau A, sous la couche fossilifère, a un âge de 100 Ma ; le niveau B, au-dessus, de 92 Ma. On suppose que les deux cendres datent leur dépôt et que le fossile n'a pas été remanié. Ma = million d'années.")


def enrichir(c, serie):
    slug=c['slug']
    if slug=='introduction-geologie':
        c['sections'].append(("Confronter un affleurement à un sondage",affleurements()+p("Une <strong>carotte de sondage</strong> est un échantillon de roche prélevé en profondeur qui renseigne sur une colonne localisée du sous-sol. Elle complète les observations d'affleurement et les analyses pétrographiques. Reconnaître la même roche en plusieurs points renforce une hypothèse de continuité, mais ne démontre ni l'absence de faille ni l'épaisseur constante du niveau partout entre eux.")+p("Le géologue distingue trois niveaux : le <strong>fait observé</strong>, l'interprétation compatible et la donnée supplémentaire nécessaire pour tester cette interprétation. Une coupe est une représentation argumentée, non une photographie du sous-sol.")))
        c['exercices'].append(("Dans la coupe à trois observations, quelle information supplémentaire fournit la carotte B par rapport aux affleurements A et C ? Peut-on certifier que le grès forme une seule couche continue entre A et C ? Justifier.","B établit que le grès existe aussi <strong>sous la couverture au point B</strong>. L'hypothèse de continuité est renforcée, mais non démontrée : une faille, une interruption ou une variation d'épaisseur peut être masquée entre les trois observations. D'autres données de terrain, de sondage ou de géophysique aideraient à la tester."))
        c['pieges'].append("Confondre des observations en trois points avec une connaissance continue de tout le sous-sol.")
        c['source']+=" Dossier original sur coupe fictive : MEN/IGEF 2015, L9 p.65 (S1) et L16 p.79 (S2)."
    elif serie=='s2' and slug=='roches-metamorphiques':
        c['sections'].append(("Lire un transect dans une auréole de contact",aureole()+p("Une intrusion chaude peut modifier les roches encaissantes à l'état solide. Dans une <strong>auréole métamorphique</strong>, les assemblages ou textures peuvent varier selon la distance au contact. À composition initiale comparable, des indices décroissants à mesure qu'on s'en éloigne appuient une origine thermique. La largeur et les limites d'une auréole dépendent cependant de l'histoire thermique, des fluides et des propriétés des roches.")+p("L'absence de changement visible à l'œil nu ne prouve pas l'absence de transformation. Une étude minéralogique ou microscopique peut apporter d'autres indices. On n'attribue pas une température précise à une couleur de ce schéma.")))
        c['exercices'].append(("À partir du transect A–B–C, décrire la variation des indices de recristallisation et proposer un type de métamorphisme. La carte suffit-elle pour déduire une température exacte à 60 m ?","Les indices diminuent quand la distance à l'intrusion augmente : forts à 10 m, faibles à 60 m, non visibles à 130 m. Cette répartition est compatible avec un <strong>métamorphisme de contact</strong>, principalement thermique. Le schéma ne fournit pas de température ; il faut des assemblages minéraux caractérisés et des données pétrologiques adaptées."))
        c['pieges'].append("Déduire une température exacte à partir de la seule couleur d'une auréole schématique.")
        c['source']+=" Dossier original sur transect fictif : MEN/IGEF 2015, L22 p.82."
    elif serie=='s2' and slug=='chronologie-geologie':
        c['sections'].append(("Encadrer un âge sans prétendre le dater exactement",encadrement()+p("Lorsque les couches ne sont pas renversées, un niveau est plus récent que celui qu'il recouvre et plus ancien que celui qui le recouvre. Les cendres volcaniques dont les minéraux donnent un âge de dépôt fiable peuvent fournir deux <strong>bornes chronologiques</strong> à une couche intermédiaire. Les âges en Ma avant le présent s'écrivent dans l'ordre numérique inverse de la succession temporelle.")+p("Dans le modèle, la couche fossilifère est plus récente que 100 Ma et plus ancienne que 92 Ma : son dépôt est encadré par ces deux âges. Sans autre donnée, on n'a pas le droit de prendre la moyenne 96 Ma comme âge réel. Dans une étude réelle, considérer les incertitudes de mesure et les indices de remaniement.")))
        c['exercices'].append(("La figure donne les âges 100 Ma sous le fossile et 92 Ma au-dessus. Encadrer l'âge de dépôt de la couche fossilifère et expliquer pourquoi 96 Ma n'est pas une datation démontrée.","Le dépôt a eu lieu après celui du niveau A, daté de 100 Ma, et avant celui du niveau B, daté de 92 Ma. Sous les hypothèses du schéma, son âge se situe <strong>entre 92 et 100 Ma</strong> (intervalle de 8 Ma). Le milieu numérique de cet intervalle n'est pas une mesure de l'âge de la couche ; le dépôt a pu survenir à n'importe quel moment compatible avec ces bornes."))
        c['pieges'].append("Prendre la moyenne de deux âges encadrants pour une datation absolue de la couche intermédiaire.")
        c['source']+=" Dossier original sur coupe fictive : MEN/IGEF 2015, L24 p.84."
    else:
        return
    assert len(c['exercices'])==10, (serie,slug,len(c['exercices']))
