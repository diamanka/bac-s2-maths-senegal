# -*- coding: utf-8 -*-
"""Dossiers originaux : lecture de documents géologiques, Première S1/S2.
Données fictives, aucun document d'examen ni nouvelle leçon réglementaire.
"""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def terrain():
    return fig(svg("Carnet de terrain : deux affleurements et une zone couverte", '''
<g font-size="12" fill="#203650">
<text x="180" y="19" text-anchor="middle" font-weight="800" font-size="15">Les trois stations du carnet</text>
<text x="64" y="40" text-anchor="middle" font-weight="800">A</text><text x="180" y="40" text-anchor="middle" font-weight="800">B</text><text x="296" y="40" text-anchor="middle" font-weight="800">C</text>
<rect x="14" y="48" width="100" height="73" rx="4" fill="#e1c49b" stroke="#75522c"/>
<path d="M15 68H113M15 91H113" stroke="#75522c" stroke-width="2"/>
<g fill="#75522c"><circle cx="27" cy="58" r="2"/><circle cx="47" cy="61" r="2"/><circle cx="81" cy="57" r="2"/><circle cx="96" cy="82" r="2"/><circle cx="56" cy="81" r="2"/><circle cx="30" cy="104" r="2"/><circle cx="76" cy="112" r="2"/></g>
<rect x="130" y="48" width="100" height="73" rx="4" fill="#f3e7ae" stroke="#8c7c40"/>
<path d="M136 68q12 -10 24 0t24 0t24 0M136 88q12 -10 24 0t24 0t24 0M136 108q12 -10 24 0t24 0t24 0" fill="none" stroke="#8c7c40" stroke-width="2"/>
<rect x="246" y="48" width="100" height="73" rx="4" fill="#c7d5dc" stroke="#526d7d"/>
<g fill="#fff" stroke="#526d7d"><path d="M254 56l10 -4 13 10 -7 12 -12 -4zM287 66l8 -13 14 8 -5 12zM316 52l12 12 11 -3 1 -11zM253 95l13 -13 12 8 -9 14zM286 102l8 -17 13 4 -3 14zM321 111l-5 -14 15 -7 7 11z"/></g>
<g text-anchor="middle"><text x="64" y="140" font-weight="800">Couches</text><text x="64" y="156">Grains visibles</text>
<text x="180" y="140" font-weight="800">Sable meuble</text><text x="180" y="156">Roche cachée</text>
<text x="296" y="140" font-weight="800">Cristaux</text><text x="296" y="156">Pas de lit visible</text></g>
<path d="M64 178H296" stroke="#475569" stroke-width="2"/><g stroke="#475569"><path d="M64 173v10M180 173v10M296 173v10"/></g>
<g text-anchor="middle"><text x="64" y="196">0</text><text x="180" y="196">100</text><text x="296" y="196">200 m</text>
<text x="180" y="219" font-weight="800">Le contact A–C n’est pas observé.</text><text x="180" y="237">Schéma fictif ; distance en surface.</text></g></g>''',248),"Carnet fictif inspiré d’une sortie scolaire au Sénégal, sans prétendre décrire un lieu réel. A et C sont des observations de roches ; B est une station couverte.")

def globe():
    # Valeurs simplifiées, pas de prétention à un modèle de référence mesuré.
    X=lambda d:54+280*d/4000
    Y=lambda v:190-11*v
    b='<g font-size="12" fill="#203650"><text x="180" y="18" text-anchor="middle" font-size="15" font-weight="800">Ondes et profondeur</text><text x="10" y="36">Vitesse (km/s)</text>'
    b+=f'<rect x="{X(2900)}" y="40" width="{X(4000)-X(2900)}" height="150" fill="#fef3c7"/><path d="M54 40V190H338" fill="none" stroke="#34495a" stroke-width="2"/>'
    for v in [0,4,8,12]:
        b+=f'<path d="M54 {Y(v)}H334" stroke="#cbd5e1" stroke-dasharray="3 3"/><text x="45" y="{Y(v)+4}" text-anchor="end">{v}</text>'
    for d in [0,1000,2000,2900,4000]:
        x=X(d)
        b+=f'<path d="M{x} 190v5" stroke="#34495a"/><text x="{x}" y="208" text-anchor="middle">{d}</text>'
    b+=f'<path d="M{X(0)} {Y(8)} L{X(2900)} {Y(12)} L{X(2900)} {Y(8)} L{X(4000)} {Y(9)}" fill="none" stroke="#155a78" stroke-width="3"/><path d="M54 {Y(4)}L{X(2900)} {Y(6)}" fill="none" stroke="#a34216" stroke-width="3" stroke-dasharray="7 4"/><path d="M{X(2900)} 40V190" stroke="#75522c" stroke-dasharray="4 3"/>'
    b+='<text x="85" y="90" fill="#155a78" font-weight="800">P</text><text x="85" y="157" fill="#a34216" font-weight="800">S</text><text x="294" y="135" text-anchor="middle" font-size="11" font-weight="800">S absentes</text><text x="180" y="228" text-anchor="middle">Profondeur (km)</text><text x="180" y="250" text-anchor="middle">Courbes fictives, non mesurées.</text></g>'
    return fig(svg("Vitesses sismiques fictives jusqu’à quatre mille kilomètres",b,262),"Lecture simplifiée : changement de vitesse des P et absence de propagation des S dans la couche profonde liquide. Le tracé schématique de 0 à 4 000 km omet les détails de la croûte et ne représente pas le noyau interne.")

def dorsale():
    # Demi-vitesse hypothétique : 2 cm/an = 20 km/Ma
    b='<g fill="#203650" text-anchor="middle" font-size="12"><text x="180" y="19" font-size="15" font-weight="800">Âge du plancher océanique</text><text x="180" y="37">Données fictives, profil perpendiculaire</text>'
    colors=['#dcebf7','#b8d7e5','#7aaabd']
    b+='<rect x="36" y="63" width="288" height="59" rx="3" fill="#e6edf1" stroke="#41637a"/>'
    for i,c in enumerate(colors):
        w=48
        b+=f'<rect x="{180-(i+1)*w}" y="65" width="{w}" height="55" fill="{c}" stroke="#41637a"/><rect x="{180+i*w}" y="65" width="{w}" height="55" fill="{c}" stroke="#41637a"/>'
        l='0–4' if i==0 else '4–8' if i==1 else '8–12'
        b+=f'<text x="{180-(i+.5)*w}" y="96" font-size="10.5" font-weight="800">{l}</text><text x="{180+(i+.5)*w}" y="96" font-size="10.5" font-weight="800">{l}</text>'
    b+='<path d="M180 50V140" stroke="#b91c1c" stroke-width="3"/><text x="180" y="48" font-weight="800">Dorsale</text><path d="M166 135H90m8 -5l-8 5 8 5M194 135H270m-8 -5l8 5 -8 5" fill="none" stroke="#34495a" stroke-width="2"/>'
    for x,d in [(36,240),(84,160),(132,80),(180,0),(228,80),(276,160),(324,240)]:
        b+=f'<path d="M{x} 151v5" stroke="#34495a"/><text x="{x}" y="172" font-size="11">{d}</text>'
    b+='<path d="M36 151H324" stroke="#34495a"/><text x="180" y="191">Distance à l’axe (km)</text><text x="180" y="211">Âges des bandes en Ma (millions d’années)</text><text x="180" y="232" font-weight="800">80 km en 4 Ma : 2 cm/an par flanc</text></g>'
    return fig(svg("Bandes d’âge symétriques du plancher océanique",b,244),"Exemple idéal : les limites entre bandes d’âge sont à 80, 160 et 240 km de l’axe. L’âge croît avec la distance ; la vitesse d’un flanc n’est pas la vitesse relative des deux plaques.")

def enrichir(c,serie):
    slug=c["slug"]
    if slug=="introduction-geologie":
        c["retenir"].append("<strong>Observation, hypothèse, vérification :</strong> une observation est décrite et localisée ; une hypothèse doit être confrontée à d’autres données.")
        c["sections"].extend([
            ("Carnet de terrain : observer et interpréter",p("On repère le lieu et la position des échantillons, décrit couleur, texture et structure, puis note les contacts visibles. Un bloc isolé peut avoir été transporté : on ne doit pas le confondre avec une roche en place. Le tableau distingue la donnée directement observable et une interprétation possible.")+terrain()+T(["Station","Observation","Suite de l’étude"],[["A","Grains et lits visibles dans une roche en place.","Pétrographie : identifier les grains ; stratigraphie : décrire les lits."],["B","Sable meuble en surface ; substrat inaccessible.","Comparer d’autres affleurements et données du sous-sol."],["C","Cristaux jointifs visibles ; pas de lit visible.","Pétrographie et minéralogie : identifier la roche et ses constituants."]])),
            ("Construire une conclusion géologique",p("Les deux roches décrites ne suffisent pas à dessiner le contact sous B. Sur un croquis, marquer en trait plein un contact observé et en pointillés un tracé supposé, avec une légende. La <strong>géologie de terrain</strong> fournit des observations ; les études de laboratoire et la géophysique complètent les données invisibles. Le raisonnement scientifique peut être révisé si un nouvel affleurement contredit la première hypothèse."))])
        c["exercices"].extend([
            ("Dans le carnet fictif, associer A et C à une observation descriptive et à une discipline utile. Peut-on donner avec certitude le nom des deux roches ?","A : grains et couches, stratigraphie et pétrographie ; C : cristaux jointifs, minéralogie et pétrographie. Non, la seule description ne suffit pas à identifier les roches avec certitude."),
            ("Une carte montre un contact hypothétique entre A et C sous le sable de B. Quel figuré employer ? Donner deux observations qui permettraient d’améliorer cette hypothèse.","Un <strong>trait discontinu ou pointillé</strong>, expliqué dans la légende. Rechercher un autre affleurement en place où le contact est visible, ou comparer les données de sondage/géophysique disponibles. L'hypothèse n'est pas assimilée à une observation.")])
        c["source"]+=' Référence méthodologique complémentaire : <a href="https://www.usgs.gov/special-topics/earth-mri/geologic-framework-mapping">USGS, Geologic Framework Mapping</a>. Dossier et schéma originaux fictifs.'
    elif serie=="s2" and slug=="structure-globe":
        c["retenir"].append("<strong>Discontinuité sismique :</strong> une variation brusque de vitesse ou de trajet des ondes révèle un changement de propriétés du milieu ; plusieurs types de données permettent d’en déduire la structure.")
        c["sections"].extend([
            ("Lire une courbe de vitesse en profondeur",p("Une onde P est une onde de compression, tandis qu’une onde S implique un cisaillement. Dans un liquide, l’onde de cisaillement S ne peut pas se propager comme onde de volume. Une variation de vitesse indique une modification des propriétés élastiques ou de la masse volumique : la vitesse seule ne suffit pas à identifier la nature chimique du milieu.")+globe()+p("Dans le modèle illustré, vers 2 900 km, la vitesse de P chute de 12 à 8 km/s et le tracé S s’arrête. Ces observations convergent vers une transition entre manteau solide et noyau externe liquide, à distinguer du Moho beaucoup plus proche de la surface. Les valeurs sont choisies pour l’entraînement, pas une série de mesures du globe.")),
            ("Relier calcul et interprétation",p("Dans un modèle où les deux ondes parcourent la même distance rectiligne d à vitesse constante, calculer une vitesse moyenne par v = d/t. Par exemple pour 120 km, P arrive après 20 s et S après 35 s : environ 6,0 km/s pour P et 3,4 km/s pour S. Dans le globe réel, les trajets se courbent, les vitesses changent et plusieurs phases existent ; le simple quotient ne suffit pas à reconstituer la profondeur d'une enveloppe."))])
        c["exercices"].extend([
            ("Dans le graphique fictif, que deviennent les vitesses P et S au passage de 2 900 km ? Déduire une propriété de la nouvelle couche et expliquer la limite de cette déduction.","P passe de 12 à 8 km/s ; les S ne se propagent plus comme ondes de cisaillement. C'est compatible avec un <strong>milieu liquide</strong> ; d'autres mesures et des modèles sont nécessaires pour confirmer sa composition et sa structure."),
            ("Dans un modèle homogène de roche, P parcourt 180 km en 30 s et S en 50 s. Calculer les deux vitesses moyennes et l’écart d’arrivée.",r"Pour P : \(v_P=\frac{180}{30}=6\ \mathrm{km/s}\). Pour S : \(v_S=\frac{180}{50}=3{,}6\ \mathrm{km/s}\). L’écart d’arrivée est \(50-30=20\ \mathrm{s}\). Dans ce modèle, l’onde P arrive la première.")])
        c["source"]+=' Référence complémentaire : <a href="https://www.usgs.gov/glossary/earthquake-hazards-program">USGS, glossaire des aléas sismiques</a> (ondes et zone d’ombre). Graphique et exercices originaux.'
    elif serie=="s2" and slug=="tectonique-plaques":
        c["retenir"].append("<strong>Vitesse d’ouverture :</strong> l’âge et la distance à une dorsale permettent d’estimer une vitesse moyenne d'un flanc ; additionner les deux vitesses si les mouvements sont opposés et perpendiculaires à l’axe.")
        c["sections"].extend([
            ("Tester l’expansion avec l’âge des fonds",p("Le plancher océanique se forme à la dorsale, puis se déplace de chaque côté. Dans un modèle d’expansion régulière, plus la roche est éloignée de l’axe, plus elle est ancienne. Comparer les âges de part et d’autre et les bandes d’anomalies magnétiques avant de conclure : une concordance d’indices soutient l’expansion.")+dorsale()+T(["Distance à l’axe","Âge modèle","Calcul"],[["80 km","4 Ma","80/4 = 20 km/Ma"],["160 km","8 Ma","160/8 = 20 km/Ma"],["240 km","12 Ma","240/12 = 20 km/Ma"]])+p("Un km/Ma vaut 0,1 cm/an. La vitesse de chaque flanc est donc 2 cm/an dans ce modèle ; l’ouverture relative des deux flancs opposés vaut 4 cm/an. Dans la réalité, l’expansion peut être asymétrique et changer de vitesse.")),
            ("Limiter une généralisation",p("Les mesures géodésiques modernes donnent une vitesse récente, tandis que les âges du plancher renseignent une vitesse moyenne sur des millions d’années. Une différence n'est pas une contradiction automatique : comparer périodes, directions et incertitudes."))])
        c["exercices"].extend([
            ("Dans un autre bassin fictif, une roche éloignée de 120 km de la dorsale a 6 Ma. Calculer la vitesse moyenne de ce flanc en km/Ma puis cm/an.",r"\(v=\frac{120}{6}=20\ \mathrm{km/Ma}\). Un km/Ma équivaut à 0,1 cm/an, soit <strong>2 cm/an</strong> pour ce flanc. Il s’agit d’une moyenne sur six millions d’années."),
            ("Deux flancs s’écartent perpendiculairement à l’axe, à 1,5 cm/an et 2,5 cm/an par rapport à celui-ci. Quelle est la vitesse relative d’ouverture ? Le bassin est-il symétrique dans ce modèle ?","<strong>4 cm/an</strong>, somme des vitesses opposées ; le modèle est asymétrique car les vitesses des deux flancs diffèrent."),
            ("Un dossier montre des âges croissants de part et d’autre d’une dorsale ainsi que des bandes magnétiques concordantes. Cette seule information donne-t-elle la vitesse actuelle au centimètre près ? Justifier.","Ces indices soutiennent l’expansion océanique et peuvent fournir des vitesses moyennes si les distances et âges sont chiffrés. Ils ne mesurent pas directement la vitesse actuelle ; les mesures géodésiques et leurs incertitudes sont utiles.")])
        c["source"]+=' Référence complémentaire : <a href="https://pubs.usgs.gov/gip/dynamic/developing.html">USGS, This Dynamic Earth : développement de la théorie</a>. Profil et exercices originaux fictifs.'
    else:
        return
    assert 5<=len(c["exercices"])<=10, (serie,slug,len(c["exercices"]))
