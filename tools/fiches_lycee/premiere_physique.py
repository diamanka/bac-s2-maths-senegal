# -*- coding: utf-8 -*-
# Première S1 et S2 : physique. Même contenu pour les deux séries (programme commun S1/S2).
# Fiches rédigées par nous, en nos mots. Exemples calculés et vérifiés à la main.
from .modele import hl, dt

SRC = ("Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première (physique-chimie). "
       "Exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme officiel.")

def mkp(num, titre, ico, c1, c2, **kw):
    d = dict(slug=kw.pop("slug"), titre="Physique · " + titre, ico=ico, c1=c1, c2=c2,
             niveau="Première", sous=f"Fiche leçon · Première · Physique-chimie · Physique {num}", source=SRC)
    d.update(kw)
    return d

P1 = mkp(1, "Travail et puissance", "⚙️", "#b9770e", "#f8c471", slug="travail-puissance",
    retenir=[
        f"Travail d’une force constante : {hl('W = F × d × cos α')} (α : angle entre la force et le déplacement).",
        f"Si la force est dans le sens du déplacement, {hl('W = F × d')} ; si elle lui est perpendiculaire, W = 0.",
        f"Puissance moyenne : {hl('P = W / Δt')}, en watts (W) ; 1 W = 1 J/s.",
        f"Puissance instantanée d’une force : {hl('P = F × v × cos α')} (α : angle entre la force et la vitesse).",
        "Le travail est positif si la force aide le mouvement, négatif si elle s’y oppose (freinage, frottements).",
    ],
    formules=[
        [dt("Travail"), hl("W = F × d × cos α") + " (en joules, J)"],
        [dt("Puissance moyenne"), hl("P = W / Δt") + " (en watts, W)"],
        [dt("Puissance instantanée"), hl("P = F × v × cos α") + " ; si la force est dans le sens de la vitesse : P = F × v."],
    ],
    vocab=["<b>Travail</b> : énergie transférée par une force lors d’un déplacement.",
           "<b>Joule (J)</b> : unité d’énergie et de travail.",
           "<b>Puissance</b> : vitesse à laquelle le travail est fourni."],
    sections=[
        ("Calcul du travail d’une force constante",
         "<p>Le travail dépend de la force, du déplacement et de l’angle entre les deux. Un poids ou une tension perpendiculaire au mouvement ne travaille pas.</p>"),
        ("Puissance",
         "<p>La puissance moyenne est le travail divisé par la durée. La puissance instantanée d’une force est le produit scalaire de la force par la vitesse : P = F × v × cos α. Elle est positive pour une force motrice, négative pour une force résistante et nulle si la force est perpendiculaire à la vitesse.</p><p>Un moteur plus puissant effectue le même travail en moins de temps.</p>"),
    ],
    exemples=[("Exemple résolu 1 : tirer une caisse", "<p>Une force de 200 N, inclinée de 60° par rapport au sol, tire une caisse sur 10 m. "
        "Travail : W = 200 × 10 × cos 60° = 200 × 10 × 0,5 = <b>1000 J</b>. Si ce travail est effectué en 20 s : P (moyenne) = 1000 / 20 = <b>50 W</b>.</p><p>Si la vitesse est constante, v = 10 / 20 = 0,5 m/s. La puissance de cette force vaut aussi P = 200 × 0,5 × cos 60° = <b>50 W</b>.</p>")],
    methode=["Identifier la force, le déplacement et l’angle entre eux.", "Calculer W = F × d × cos α, puis convertir le temps en secondes pour la puissance.", "Vérifier le signe : positif si la force aide le mouvement."],
    pieges=["Oublier le cosinus de l’angle dans le calcul du travail ou de la puissance instantanée.", "Confondre travail (J) et puissance (W), ou puissance moyenne et instantanée."],
    exercices=[
        ("Un moteur fournit un travail de 4,5 kJ en 15 s. Quelle est sa puissance ?", "P = 4500 / 15 = <b>300 W</b>."),
        ("Un objet de poids 10 N se déplace horizontalement de 5 m. Quel est le travail de son poids ?", "Le poids est vertical, le déplacement horizontal : cos 90° = 0, donc <b>W = 0 J</b>."),
        ("Un mobile se déplace à 3 m/s. Une force de freinage de 12 N est dirigée en sens opposé à sa vitesse. Calculer la puissance de cette force.", "α = 180° ; cos 180° = −1. P = 12 × 3 × (−1) = <b>−36 W</b>. Le signe négatif signifie que la force retire de l’énergie au mobile."),
    ])

P2 = mkp(2, "Énergie cinétique", "🏃", "#b9770e", "#f8c471", slug="energie-cinetique",
    retenir=[
        f"Énergie cinétique d’un solide de masse m animé de la vitesse v : {hl('Ec = ½ m v²')} (en joules, avec v en m/s et m en kg).",
        f"Théorème de l’énergie cinétique : {hl('ΔEc = Σ W')} (la variation d’énergie cinétique est égale à la somme des travaux des forces).",
        "L’énergie cinétique ne dépend que de la masse et de la vitesse, et jamais du sens du mouvement.",
    ],
    formules=[
        [dt("Énergie cinétique"), hl("Ec = ½ m v²")],
        [dt("Variation"), hl("ΔEc = Ec(final) − Ec(initial)")],
        [dt("Théorème"), hl("ΔEc = Σ W(forces)")],
    ],
    vocab=["<b>Énergie cinétique</b> : énergie liée au mouvement.", "<b>Théorème de l’énergie cinétique</b> : relie variation d’énergie et travaux.", "<b>Freinage</b> : travail négatif des forces qui réduisent la vitesse."],
    sections=[
        ("Définition et unités", "<p>L’énergie cinétique est exprimée en joules. Doubler la vitesse multiplie Ec par 4, car elle dépend de v².</p>"),
        ("Théorème de l’énergie cinétique", "<p>Il permet de relier les vitesses et les forces sans calculer l’accélération. Si les forces travaillent négativement, la vitesse diminue.</p>"),
    ],
    exemples=[("Exemple résolu 1 : une voiture qui accélère", "<p>Une voiture de 1200 kg passe de 10 m/s à 20 m/s. "
        "Ec₁ = ½ × 1200 × 10² = 60 000 J ; Ec₂ = ½ × 1200 × 20² = 240 000 J. Donc <b>ΔEc = 180 kJ</b>, ce qui correspond au travail net des forces motrices.</p>")],
    methode=["Convertir les vitesses en m/s.", "Calculer Ec initiale et finale, puis leur différence.", "Relier la différence au travail des forces."],
    pieges=["Oublier le carré de la vitesse.", "Utiliser des km/h sans conversion."],
    exercices=[
        ("Quelle est l’énergie cinétique d’un ballon de 0,4 kg lancé à 15 m/s ?", "Ec = ½ × 0,4 × 15² = <b>45 J</b>."),
        ("Une voiture de 1000 kg ralentit de 25 m/s à 15 m/s. Quelle est la variation de son énergie cinétique ?", "Ec₁ = 312,5 kJ ; Ec₂ = 112,5 kJ ; <b>ΔEc = −200 kJ</b>."),
    ])

P3 = mkp(3, "Énergie potentielle. Énergie mécanique", "⛰️", "#b9770e", "#f8c471", slug="energie-potentielle-mecanique",
    retenir=[
        f"Énergie potentielle de pesanteur : {hl('Epp = m g z')} (z : altitude, g ≈ 9,8 m/s²).",
        f"Énergie mécanique : {hl('Em = Ec + Epp')}.",
        f"Sans frottements, l’énergie mécanique se conserve : {hl('Em = constante')} ; avec frottements, elle diminue.",
    ],
    formules=[
        [dt("Énergie potentielle"), hl("Epp = m g z")],
        [dt("Énergie mécanique"), hl("Em = ½ m v² + m g z")],
        [dt("Chute libre sans frottement"), hl("v = √(2 g h)")],
    ],
    vocab=["<b>Énergie potentielle</b> : énergie stockée selon la position.", "<b>Référence</b> : niveau où l’on choisit z = 0.", "<b>Conservation</b> : Em reste constante si seules des forces conservatives agissent."],
    sections=[
        ("Énergie potentielle de pesanteur", "<p>Elle dépend de l’altitude choisie par rapport à une référence. Seule la variation a un sens physique.</p>"),
        ("Conservation de l’énergie mécanique", "<p>Lors d’une chute sans frottement, Epp se transforme en Ec : la somme reste constante. Avec frottements, une partie de l’énergie part en chaleur.</p>"),
    ],
    exemples=[("Exemple résolu 1 : une bille qui tombe", "<p>Une bille de 2 kg lâchée d’une hauteur de 5 m, sans frottement. Au sol : Em = Ec + Epp = ½mv² + 0, et au départ Em = m g h = 2 × 9,8 × 5 = 98 J. "
        "Donc ½ × 2 × v² = 98 : <b>v = √98 ≈ 9,9 m/s</b>.</p>")],
    methode=["Choisir la référence z = 0.", "Écrire Em au départ et à l’arrivée.", "Appliquer la conservation si pas de frottement."],
    pieges=["Oublier que la référence est arbitraire.", "Appliquer la conservation en présence de frottements."],
    exercices=[
        ("Un objet de 3 kg est à 4 m de hauteur. Quelle est son énergie potentielle (g = 9,8 m/s²) ?", "Epp = 3 × 9,8 × 4 = <b>117,6 J</b>."),
        ("Avec les mêmes données, quelle est sa vitesse en touchant le sol, sans frottement ?", "v = √(2 × 9,8 × 4) = √78,4 ≈ <b>8,9 m/s</b>."),
    ])

P4 = mkp(4, "Calorimétrie", "🔥", "#c0392b", "#f5b7b1", slug="calorimetrie",
    retenir=[
        f"Transfert thermique lors d’une variation de température : {hl('Q = m c ΔT')} (c : capacité thermique massique, en J·kg⁻¹·K⁻¹).",
        "Pour l’eau liquide : c ≈ 4,18 × 10³ J·kg⁻¹·K⁻¹.",
        f"Changement d’état à température constante : {hl('Q = m L')} (L : chaleur latente).",
    ],
    formules=[
        [dt("Échauffement"), hl("Q = m c ΔT")],
        [dt("Changement d’état"), hl("Q = m L")],
        [dt("Bilan (système isolé)"), hl("Σ Q = 0")],
    ],
    vocab=["<b>Capacité thermique massique</b> : énergie pour élever de 1 K un kilogramme.", "<b>Chaleur latente</b> : énergie par kilogramme pour changer d’état.", "<b>Système isolé</b> : aucun échange avec l’extérieur."],
    sections=[
        ("Échauffement sans changement d’état", "<p>La quantité de chaleur reçue est proportionnelle à la masse et à l’élévation de température.</p>"),
        ("Bilan calorimétrique", "<p>Dans un système isolé, la chaleur cédée par un corps chaud est reçue par un corps froid : la somme des transferts est nulle.</p>"),
    ],
    exemples=[("Exemple résolu 1 : chauffer de l’eau", "<p>0,5 kg d’eau passe de 20 °C à 70 °C : ΔT = 50 K, donc Q = 0,5 × 4180 × 50 = <b>104 500 J ≈ 105 kJ</b>.</p>")],
    methode=["Identifier le corps et sa masse.", "Calculer ΔT en kelvins (même écart qu’en degrés Celsius).", "Appliquer Q = m c ΔT, ou Q = m L pour un changement d’état."],
    pieges=["Confondre ΔT et la température finale.", "Oublier la masse en kilogrammes (500 g = 0,5 kg)."],
    exercices=[
        ("Quelle énergie faut-il pour chauffer 2 kg d’eau de 10 °C à 30 °C ?", "Q = 2 × 4180 × 20 = <b>167 kJ</b>."),
        ("Quelle énergie faut-il pour faire fondre 0,2 kg de glace, si L = 3,34 × 10⁵ J/kg ?", "Q = 0,2 × 3,34 × 10⁵ = <b>66,8 kJ</b>."),
    ])

P5 = mkp(5, "Force et champ électrostatiques", "⚡", "#1b5fc4", "#aed6f1", slug="force-champ-electrostatiques",
    retenir=[
        f"Loi de Coulomb : {hl('F = k |q₁ q₂| / d²')} avec k ≈ 9,0 × 10⁹ N·m²·C⁻².",
        f"Champ électrostatique : {hl('E⃗ = F⃗ / q')} (en V/m ou N/C).",
        f"Champ uniforme entre deux plaques : {hl('E = U / d')}.",
    ],
    formules=[
        [dt("Coulomb"), hl("F = k |q₁ q₂| / d²")],
        [dt("Champ créé par q"), hl("E = k |q| / d²")],
        [dt("Champ uniforme"), hl("E = U / d")],
        [dt("Force sur une charge"), hl("F⃗ = q E⃗")],
    ],
    vocab=["<b>Charge</b> : grandeur en coulombs (C).", "<b>Champ électrostatique</b> : région où une charge subit une force.", "<b>Attraction / répulsion</b> : charges de signes opposés / de même signe."],
    sections=[
        ("Force entre deux charges ponctuelles", "<p>La force est portée par la droite qui joint les deux charges. Elle est attractive si les charges sont de signes contraires, répulsive sinon.</p>"),
        ("Champ électrostatique", "<p>Le champ en un point ne dépend que de la source. Une charge placée dans ce champ subit la force F = qE.</p>"),
    ],
    exemples=[("Exemple résolu 1 : une charge dans un champ", "<p>Une charge q = 2 × 10⁻⁶ C placée dans un champ E = 5 × 10³ V/m subit F = qE = 2 × 10⁻⁶ × 5 × 10³ = <b>0,01 N</b>.</p>")],
    methode=["Repérer les charges, leurs signes et la distance.", "Calculer la norme avec la loi de Coulomb ou F = qE.", "Donner la direction (sur la droite joignant les charges) et le sens (attraction ou répulsion)."],
    pieges=["Oublier de convertir les µC ou les cm.", "Mélanger les signes : on prend la valeur absolue dans la norme."],
    exercices=[
        ("Deux charges de 1 µC et 2 µC sont à 0,1 m l’une de l’autre. Quelle est la norme de la force ?", "F = 9 × 10⁹ × 10⁻⁶ × 2 × 10⁻⁶ / 0,01 = <b>1,8 N</b>."),
        ("Un champ uniforme de 2000 V/m règne entre deux plaques distantes de 5 cm. Quelle est la tension U ?", "U = E × d = 2000 × 0,05 = <b>100 V</b>."),
    ])

P6 = mkp(6, "Travail de la force électrostatique. Énergie potentielle électrostatique", "🧲", "#1b5fc4", "#aed6f1", slug="travail-energie-potentielle-electrostatique",
    retenir=[
        f"Travail de la force électrostatique de A à B : {hl('W_AB = q U_AB = q (V_A − V_B)')}.",
        f"Énergie potentielle électrostatique : {hl('Ep = q V')}, donc {hl('W_AB = Ep_A − Ep_B')}.",
        "Le travail ne dépend pas du chemin suivi : la force électrostatique est conservative.",
    ],
    formules=[
        [dt("Tension"), hl("U_AB = V_A − V_B")],
        [dt("Travail"), hl("W_AB = q U_AB")],
        [dt("Énergie potentielle"), hl("Ep = q V")],
    ],
    vocab=["<b>Potentiel</b> V : grandeur en volts (V).", "<b>Tension</b> U_AB : différence de potentiel entre A et B.", "<b>Force conservative</b> : travail indépendant du chemin."],
    sections=[
        ("Travail et tension", "<p>Une charge positive se déplace spontanément vers les potentiels décroissants. Pour une charge négative, c’est l’inverse.</p>"),
        ("Énergie potentielle", "<p>Le travail fourni par la force électrostatique est égal à la baisse de son énergie potentielle.</p>"),
    ],
    exemples=[("Exemple résolu 1 : charge négative", "<p>Une charge q = −1 × 10⁻⁶ C va de A (V_A = 100 V) à B (V_B = 40 V). U_AB = 60 V, donc "
        "<b>W_AB = −1 × 10⁻⁶ × 60 = −6 × 10⁻⁵ J</b>. Le travail est négatif : la force s’oppose au déplacement.</p>")],
    methode=["Calculer U_AB = V_A − V_B.", "Multiplier par la charge (avec son signe).", "Interpréter le signe du travail."],
    pieges=["Inverser l’ordre de la différence de potentiel.", "Oublier le signe de la charge."],
    exercices=[
        ("Une charge de 2 µC passe d’un point de potentiel 30 V à un point de potentiel 10 V. Quel est le travail de la force ?", "U = 20 V, W = 2 × 10⁻⁶ × 20 = <b>4 × 10⁻⁵ J</b>."),
        ("Un électron (q = −1,6 × 10⁻¹⁹ C) va d’un point à 0 V vers un point à 5 V. Quelle est la variation de son énergie potentielle ?", "ΔEp = q(V_fin − V_déb) = −1,6 × 10⁻¹⁹ × 5 = <b>−8 × 10⁻¹⁹ J</b>."),
    ])

P7 = mkp(7, "Énergie électrique mise en jeu dans un circuit électrique", "🔌", "#1d8348", "#abebc6", slug="energie-electrique-circuit",
    retenir=[
        f"Puissance reçue par un dipôle : {hl('P = U I')} (en watts).",
        f"Énergie électrique : {hl('E = P Δt = U I Δt')} (en joules, ou en kWh : 1 kWh = 3,6 × 10⁶ J).",
        f"Dipôle ohmique : {hl('U = R I')}, donc {hl('P = R I²')} (effet Joule).",
    ],
    formules=[
        [dt("Puissance"), hl("P = U I")],
        [dt("Énergie"), hl("E = P Δt")],
        [dt("Effet Joule"), hl("P = R I² = U² / R")],
    ],
    vocab=["<b>Dipôle</b> : composant à deux bornes.", "<b>Effet Joule</b> : échauffement d’un conducteur parcouru par un courant.", "<b>Kilowattheure (kWh)</b> : énergie consommée par une puissance de 1 kW pendant 1 h."],
    sections=[
        ("Puissance et énergie électrique", "<p>Un appareil qui reçoit une tension U et un courant I consomme une énergie proportionnelle au temps de fonctionnement.</p>"),
        ("Effet Joule", "<p>Dans une résistance, toute l’énergie électrique est convertie en chaleur. C’est le principe des radiateurs et des fusibles.</p>"),
    ],
    exemples=[("Exemple résolu 1 : une lampe", "<p>Une lampe de 60 W fonctionne 2 h : E = 60 × 7200 = 432 000 J = <b>0,12 kWh</b>.</p>")],
    methode=["Identifier U, I ou R selon les données.", "Calculer P, puis E = P × t en secondes.", "Convertir en kWh si nécessaire."],
    pieges=["Oublier de convertir les heures en secondes.", "Confondre énergie (J, kWh) et puissance (W)."],
    exercices=[
        ("Un chauffe-eau de 2000 W fonctionne 30 min. Quelle énergie consomme-t-il en kWh ?", "E = 2 kW × 0,5 h = <b>1 kWh</b>."),
        ("Une résistance de 10 Ω est parcourue par 2 A. Quelle est sa puissance ?", "P = R I² = 10 × 4 = <b>40 W</b>."),
    ])

P8 = mkp(8, "Condensateurs : capacité, énergie emmagasinée", "🔋", "#1d8348", "#abebc6", slug="condensateurs",
    retenir=[
        f"Charge d’un condensateur : {hl('Q = C U')}, avec C en farads (F).",
        f"Énergie emmagasinée : {hl('E = ½ C U² = ½ Q² / C')}.",
        "Un condensateur se charge et se décharge : il stocke de l’énergie électrique sans la transformer en chaleur.",
    ],
    formules=[
        [dt("Charge"), hl("Q = C U")],
        [dt("Énergie"), hl("E = ½ C U²")],
        [dt("Autre écriture"), hl("E = ½ Q² / C")],
    ],
    vocab=["<b>Capacité</b> C : grandeur en farads (F), souvent en µF ou nF.", "<b>Armatures</b> : deux conducteurs séparés par un isolant.", "<b>Décharge</b> : restitution de l’énergie stockée."],
    sections=[
        ("Capacité et charge", "<p>Plus la capacité est grande, plus le condensateur stocke de charge pour une même tension.</p>"),
        ("Énergie stockée", "<p>L’énergie croît avec le carré de la tension : doubler U multiplie E par 4.</p>"),
    ],
    exemples=[("Exemple résolu 1 : flash", "<p>Un condensateur de C = 100 µF est chargé sous U = 12 V : Q = 100 × 10⁻⁶ × 12 = <b>1,2 mC</b> et E = ½ × 100 × 10⁻⁶ × 144 = <b>7,2 mJ</b>.</p>")],
    methode=["Convertir les unités (µF = 10⁻⁶ F).", "Calculer Q, puis E.", "Vérifier que l’énergie est en joules."],
    pieges=["Oublier le facteur ½.", "Confondre µF et mF."],
    exercices=[
        ("Quelle est la charge d’un condensateur de 4,7 µF sous 5 V ?", "Q = 4,7 × 10⁻⁶ × 5 = <b>23,5 µC</b>."),
        ("Quelle énergie stocke un condensateur de 2 mF sous 10 V ?", "E = ½ × 2 × 10⁻³ × 100 = <b>0,1 J</b>."),
    ])

P9 = mkp(9, "Amplificateur opérationnel : montages dérivateur et intégrateur ; applications", "📈", "#7d3c98", "#d7bde2", slug="amplificateur-operationnel",
    retenir=[
        "Amplificateur opérationnel idéal : les courants d’entrée sont nuls et, en régime linéaire (rétroaction négative), ε = V₊ − V₋ = 0.",
        f"Montage dérivateur : {hl('u_s = − R C du_e/dt')}.",
        f"Montage intégrateur : {hl('u_s = − (1 / RC) ∫ u_e dt')}.",
    ],
    formules=[
        [dt("Régime linéaire"), hl("ε = V₊ − V₋ = 0")],
        [dt("Dérivateur"), hl("u_s = − R C du_e / dt")],
        [dt("Intégrateur"), hl("u_s = − (1/RC) ∫ u_e dt")],
    ],
    vocab=["<b>Rétroaction négative</b> : la sortie est reliée à l’entrée inverseuse.", "<b>Régime linéaire</b> : l’AO fonctionne sans saturation.", "<b>Saturation</b> : la tension de sortie atteint la limite d’alimentation."],
    sections=[
        ("Principe de l’AO idéal", "<p>Dans un montage avec rétroaction négative, l’AO impose V₊ = V₋. Les courants d’entrée étant nuls, les lois des résistances et des condensateurs s’appliquent directement.</p>"),
        ("Dérivateur et intégrateur", "<p>Le dérivateur donne une tension proportionnelle à la variation de u_e. L’intégrateur donne une tension proportionnelle à l’aire sous u_e.</p>"),
    ],
    exemples=[("Exemple résolu 1 : intégrateur", "<p>Avec R = 10 kΩ et C = 1 µF, RC = 10⁻² s. Si u_e = 1 V constante pendant 0,01 s, u_s = −(1/0,01) × 1 × 0,01 = <b>−1 V</b> (la sortie décroît linéairement).</p>")],
    methode=["Repérer le type de montage (R en entrée et C en sortie, ou l’inverse).", "Écrire la relation entrée-sortie.", "Vérifier le signe (la sortie est inversée)."],
    pieges=["Oublier le signe moins.", "Appliquer les formules en régime saturé."],
    exercices=[
        ("Un dérivateur avec R = 1 kΩ et C = 10 µF reçoit u_e = 2 t (en volts). Quelle est u_s ?", "du_e/dt = 2 ; u_s = −RC × 2 = −10⁻² × 2 = <b>−0,02 V</b>, constant."),
        ("Pour un intégrateur R = 100 kΩ, C = 1 µF, u_e = 0,5 V pendant 0,2 s. Quelle est u_s ?", "RC = 0,1 s ; u_s = −(1/0,1) × 0,5 × 0,2 = <b>−1 V</b>."),
    ])

P10 = mkp(10, "Propagation des signaux, ondes progressives, interférences mécaniques", "🌊", "#1a5276", "#aed6f1", slug="ondes-progressives-interferences",
    retenir=[
        f"Une onde progressive transporte de l’énergie, sans transport de matière : célérité {hl('v = λ / T = λ f')}.",
        f"Interférences entre deux sources en phase : différence de marche {hl('δ = d₂ − d₁')}.",
        f"Interférences constructives si {hl('δ = k λ')} ; destructives si {hl('δ = (k + ½) λ')} (k entier).",
    ],
    formules=[
        [dt("Relation de l’onde"), hl("v = λ f = λ / T")],
        [dt("Différence de marche"), hl("δ = d₂ − d₁")],
        [dt("Maximum / minimum"), hl("δ = k λ / δ = (k + ½) λ")],
    ],
    vocab=["<b>Longueur d’onde</b> λ : distance parcourue en une période.", "<b>Célérité</b> v : vitesse de propagation de l’onde.", "<b>Interférences</b> : superposition d’ondes qui crée des zones de renforcement et d’annulation."],
    sections=[
        ("Onde progressive", "<p>Un ébranlement se propage sans transport de matière. La période T est celle de la source ; la fréquence f = 1/T ne change pas quand l’onde change de milieu.</p>"),
        ("Interférences", "<p>Deux sources en phase produisent des franges d’interférence. Les points où l’on a des maxima sont ceux où les deux ondes arrivent en phase.</p>"),
    ],
    exemples=[("Exemple résolu 1 : longueur d’onde", "<p>Une source de f = 20 Hz produit une onde de célérité v = 0,4 m/s. λ = v / f = 0,4 / 20 = <b>0,02 m = 2 cm</b>.</p>")],
    methode=["Identifier v, f (ou T) et λ.", "Utiliser λ = v / f.", "Pour les interférences, calculer δ puis comparer à kλ ou (k + ½)λ."],
    pieges=["Confondre fréquence et période.", "Oublier de convertir les centimètres en mètres."],
    exercices=[
        ("Une onde de période 0,05 s se propage à 10 m/s. Quelle est sa longueur d’onde ?", "f = 20 Hz ; λ = 10 / 20 = <b>0,5 m</b>."),
        ("Deux sources en phase sont distantes d’un écart tel que δ = 3 cm, avec λ = 2 cm. Interférence constructive ou destructive ?", "δ / λ = 1,5 : c’est k + ½ avec k = 1, donc <b>destructive</b>."),
    ])

P11 = mkp(11, "Étude expérimentale des lentilles minces", "🔍", "#117a65", "#a3e4d7", slug="lentilles-minces",
    retenir=[
        f"Relation de conjugaison (convention algébrique) : {hl('1/OA′ − 1/OA = 1/f′')}, avec O le centre optique.",
        f"Grandissement : {hl('γ = A′B′ / AB = OA′ / OA')} ; γ < 0 : image renversée.",
        "Une lentille convergente a f′ > 0 ; elle forme une image réelle si l’objet est au-delà du foyer.",
    ],
    formules=[
        [dt("Conjugaison"), hl("1/OA′ − 1/OA = 1/f′")],
        [dt("Grandissement"), hl("γ = OA′ / OA")],
        [dt("Vergence"), hl("V = 1 / f′") + " (en dioptries, f′ en mètres)"],
    ],
    vocab=["<b>Foyer image</b> F′ : point où convergent les rayons parallèles à l’axe.", "<b>Distance focale</b> f′ = OF′.", "<b>Image réelle</b> : image que l’on peut recueillir sur un écran."],
    sections=[
        ("Construction et propriétés", "<p>Le rayon passant par le centre optique n’est pas dévié. Le rayon parallèle à l’axe passe par F′ après réfraction.</p>"),
        ("Mesures expérimentales", "<p>On place l’objet, on cherche l’image nette sur l’écran, puis on relève OA et OA′ pour vérifier la relation de conjugaison.</p>"),
    ],
    exemples=[("Exemple résolu 1 : objet à 30 cm", "<p>f′ = 10 cm, OA = −30 cm. 1/OA′ = 1/f′ + 1/OA = 0,1 − 1/30 = 1/15, donc <b>OA′ = 15 cm</b>. "
        "γ = 15 / (−30) = <b>−0,5</b> : image réelle, renversée et réduite de moitié.</p>")],
    methode=["Choisir le sens positif (celui de la lumière).", "Écrire les grandeurs algébriques avec leur signe.", "Calculer OA′ puis γ."],
    pieges=["Oublier les signes des distances.", "Confondre f′ et la distance objet-lentille."],
    exercices=[
        ("Une lentille de distance focale 20 cm donne d’un objet placé à 40 cm une image à quelle distance ?", "OA = −40 cm : 1/OA′ = 1/20 − 1/40 = 1/40, donc <b>OA′ = 40 cm</b>."),
        ("Avec la même lentille et OA = −40 cm, quel est le grandissement ?", "γ = 40 / (−40) = <b>−1</b> : image renversée, de même taille."),
    ])

PHYSIQUE = [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11]
