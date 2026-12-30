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

# ---- Enrichissement conforme au référentiel IGEN 2008 (Première S1 et S2) ----
from .modele import fig
_URL_S = "https://joobpc.yolasite.com/resources/PROGRAMME_DE_SC_PHY/Progr%201%C3%A8re%20S.pdf"
def _m(s):
    return r"\(" + s.replace("<","&lt;").replace(">","&gt;") + r"\)"
def _svg(label,body,h=205):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="{label}"><rect width="360" height="{h}" rx="8" fill="#fff"/><g font-family="Arial,sans-serif" font-size="12" fill="#203044">{body}</g></svg>'
def _add(c,n,pg,h,sections=(),reperes=(),retenir=(),exercices=(),exemples=(),methode=(),pieges=()):
    c["source"]=f'Fiche non officielle, exercices originaux et données fictives. <a href="{_URL_S}#page={pg[0]-99}">Programme national de sciences physiques, IGEN, août 2008, pp. {pg[0]}–{pg[1]}</a> (Première S1 et S2).'
    c["sous"]=f"Fiche leçon · Première S1 et S2 · Physique {n} · {h} h"
    c["exo_anchor"]=True
    c["sections"]+=list(sections)
    c["formules"] += [[dt(a),hl(b)] for a,b in reperes]
    c["retenir"]+=list(retenir)
    c["exercices"]+=list(exercices)
    c["exemples"]+=list(exemples)
    c["methode"]+=list(methode)
    c["pieges"]+=list(pieges)

_rot=_svg("Travail d’une force tangentielle et moment par rapport à un axe fixe",
'<circle cx="116" cy="111" r="63" fill="#e0f2fe" stroke="#1d4ed8" stroke-width="2"/><circle cx="116" cy="111" r="5" fill="#334155"/><path d="M116 111 H179" stroke="#334155" stroke-width="2"/><text x="139" y="103">R</text><path d="M179 111 V38 M172 46 L179 38 L186 46" stroke="#b45309" stroke-width="3" fill="none"/><text x="187" y="58" fill="#b45309" font-weight="bold">F</text><path d="M156 105 A41 41 0 0 0 115 70" fill="none" stroke="#0f766e" stroke-width="2"/><path d="M124 66 L115 70 L123 75" stroke="#0f766e" fill="none" stroke-width="2"/><text x="137" y="72">θ</text><text x="20" y="194">O : axe perpendiculaire au dessin</text><text x="215" y="105" font-weight="bold">Moment</text><text x="215" y="124">M = F × R</text><text x="215" y="148">Travail</text><text x="215" y="167">W = M × θ</text>')
_add(P1,1,(104,105),6,
sections=[("Travail du poids et d’un moment constant","<p>Sur un axe vertical orienté vers le haut, "+_m("W_P=mg(z_A-z_B)")+". Le poids est une force conservative : son travail dépend des altitudes, non de la longueur du trajet. Pour une rotation autour d’un axe fixe, si le moment algébrique M de la force reste constant, "+_m("W=M\\Delta\\theta")+" (angle en radians). La puissance correspondante vaut "+_m("P=M\\omega")+".</p>"+fig(_rot,"Force tangentielle et rotation autour de O ; moment M constant dans le modèle.")),
 ("Forces variables (expressions admises)","<p>Le calcul général du travail d’une force variable est hors programme. Pour la tension d’un ressort, "+_m("W_{1\\to2}=\\tfrac12 k(x_1^2-x_2^2)")+" ; pour un couple de torsion, "+_m("W_{1\\to2}=\\tfrac12 C(\\theta_1^2-\\theta_2^2)")+". Ces expressions sont données sans démonstration. La puissance caractérise le rythme du transfert : 1 cheval-vapeur vaut environ 736 W.</p>")],
reperes=[("Poids",_m("W_P=mg(z_A-z_B)")),("Rotation, moment constant",_m("W=M\\Delta\\theta")),("Puissance en rotation",_m("P=M\\omega"))],
retenir=["Le travail du poids dépend seulement du dénivelé ; pour un moment constant autour d’un axe fixe, travail = moment algébrique × angle (rad)."],
exercices=[("Une caisse descend de 1,5 m ; masse 8 kg, g = 10. Travail du poids ?","W = 8×10×1,5 = <b>120 J</b>."),
 ("Une force de 60 N inclinée de 60° sur un déplacement horizontal de 5 m. Travail ?","W = 60×5×0,5 = <b>150 J</b>."),
 ("Un moment moteur constant de 4 N·m agit sur une rotation de 3 rad. Travail et puissance à ω = 2 rad/s ?","W = 4×3 = <b>12 J</b> ; P = 4×2 = <b>8 W</b>."),
 ("Ressort de raideur 200 N/m : x₁=0,10 m, x₂=0,04 m. Calculer le travail de sa tension (formule fournie).","W = ½×200×(0,01−0,0016) = <b>0,84 J</b>."),
 ("Un moteur de 2 ch-vapeur développe quelle puissance approximative ?","2×736 = <b>1 472 W ≈ 1,47 kW</b>.")],
methode=["En rotation, vérifier que le moment est constant ; convertir l’angle en radians."],
pieges=["Utiliser W = Fd cos α pour une force variable sans vérifier son domaine d’application."])

_inertie=_svg("Comparaison des moments d'inertie, anneau et disque de mêmes masse et rayon",
'<text x="20" y="23" font-weight="bold">Anneau mince</text><text x="205" y="23" font-weight="bold">Disque plein</text><circle cx="88" cy="93" r="53" fill="none" stroke="#1d4ed8" stroke-width="8"/><circle cx="88" cy="93" r="4" fill="#334155"/><path d="M88 93 H141" stroke="#334155" stroke-width="2"/><text x="109" y="86">R</text><circle cx="267" cy="93" r="53" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/><circle cx="267" cy="93" r="4" fill="#334155"/><path d="M267 93 H320" stroke="#334155" stroke-width="2"/><text x="288" y="86">R</text><text x="37" y="164" font-weight="bold">J = MR²</text><text x="219" y="164" font-weight="bold">J = MR²/2</text><text x="20" y="189">Même axe central, masse M et rayon R identiques.</text>')
_add(P2,2,(105,106),5,
sections=[("Énergie d’un solide en rotation","<p>Pour un solide autour d’un axe fixe, "+_m("E_c=\\tfrac12J\\omega^2")+" ; J est le moment d’inertie en kg·m². Il dépend de l’axe et de la répartition des masses. Pour des solides homogènes usuels : cerceau "+_m("J=MR^2")+", disque ou cylindre plein autour de l’axe de symétrie "+_m("J=\\tfrac12MR^2")+", sphère pleine autour d’un diamètre "+_m("J=\\tfrac25MR^2")+". Le théorème de Huygens est hors programme.</p>"+fig(_inertie,"À rayon et masse identiques, la masse de l’anneau est plus éloignée de l’axe : son moment d’inertie est supérieur.")),
 ("Choix du référentiel et bilan","<p>L’énergie cinétique dépend du référentiel et est positive ou nulle. Le théorème s’applique entre deux états du solide : "+_m("\\Delta E_c=\\sum W(F_i)")+". La somme des travaux est algébrique. Pour une rotation, on utilise les travaux des forces ou couples appliqués selon leur effet sur le mouvement.</p>")],
reperes=[("Rotation",_m("E_c=\\tfrac12J\\omega^2")),("Anneau",_m("J=MR^2")),("Disque ou cylindre",_m("J=\\tfrac12MR^2")),("Sphère pleine",_m("J=\\tfrac25MR^2"))],
exercices=[("Un disque plein homogène M = 2 kg, R = 0,20 m. Calculer J.","J = ½×2×0,04 = <b>0,04 kg·m²</b>."),
 ("Le disque précédent tourne à 10 rad/s. Énergie cinétique ?","Ec = ½×0,04×100 = <b>2 J</b>."),
 ("Un anneau de même masse et rayon tourne à 10 rad/s. Comparer.","J = 2×0,04 = 0,08 kg·m² ; Ec = <b>4 J</b>, deux fois celle du disque."),
 ("Un chariot de 2 kg roule à 3 m/s. Somme des travaux +7 J. Vitesse finale ?","Ec initiale = 9 J ; finale = 16 J ; v = √(2×16/2) = <b>4 m/s</b>."),
 ("Une vitesse double à masse constante. Facteur de variation de Ec ?","<b>4</b> : l’énergie est proportionnelle au carré de la vitesse.")],
methode=["Choisir translation ou rotation ; identifier l’axe associé à J."],
pieges=["Confondre vitesse linéaire et vitesse angulaire."])

_pot=_svg("Énergie potentielle élastique selon la déformation",
'<path d="M43 22 V160 H340" stroke="#334155" stroke-width="2" fill="none"/><text x="9" y="19">Ep (J)</text><text x="300" y="199">x (m)</text><path d="M48 36 Q185 280 322 36" stroke="#0f766e" stroke-width="3" fill="none"/><path d="M43 83 H338" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/><text x="213" y="72">Em constante</text><circle cx="185" cy="158" r="4" fill="#0f766e"/><text x="195" y="149">minimum</text><path d="M78 83 V160 M292 83 V160" stroke="#64748b" stroke-dasharray="3 3"/><text x="71" y="180">−xm</text><text x="182" y="180">0</text><text x="284" y="180">xm</text>')
_add(P3,3,(106,107),6,
sections=[("Énergie élastique et de torsion","<p>On choisit une référence d’énergie potentielle : pesanteur "+_m("E_{pp}=mgz+C_0")+", ressort "+_m("E_{pe}=\\tfrac12 kx^2")+", torsion "+_m("E_{pt}=\\tfrac12 C\\theta^2")+". La variation d’énergie potentielle associée à une force conservative vaut l’opposé de son travail. Écrire la frontière du système pour distinguer forces intérieures et extérieures.</p>"),
 ("Puits et barrière d’énergie",fig(_pot,"Énergie potentielle d’un ressort. Pour Em fixée, seules les positions où Ep ≤ Em sont accessibles.")+"<p>La différence Em−Ep est l’énergie cinétique. Aux points de rebroussement, Ec=0. Un système conservatif reste dans son puits si son énergie est insuffisante pour atteindre la barrière. Avec des frottements, l’énergie mécanique diminue ; l’énergie totale est conservée en tenant compte des autres formes.</p>")],
reperes=[("Pesanteur et référence",_m("E_{pp}=mgz+C_0")),("Ressort",_m("E_{pe}=\\tfrac12kx^2")),("Torsion",_m("E_{pt}=\\tfrac12C\\theta^2")),("Théorème",_m("\\Delta E_p=-W_{cons}")+" ; "+_m("\\Delta E_m=\\sum W_{autres}"))],
exercices=[("Ressort k=200 N/m comprimé de 5 cm. Epe ?","½×200×0,05² = <b>0,25 J</b>."),
 ("Constante de torsion 0,40 N·m/rad ; θ=0,50 rad. Ept ?","½×0,40×0,25 = <b>0,05 J</b>."),
 ("Em initiale 30 J ; travail des frottements −8 J. Em finale ?","<b>22 J</b>."),
 ("Masse 0,50 kg gagne 2 m d’altitude, g=10. Variation Epp et travail poids ?","ΔEpp= <b>10 J</b> ; W poids = <b>−10 J</b>."),
 ("Une particule possède Em=12 J ; barrière 15 J, sans dissipation ni apport. Peut-elle l’atteindre ?","Non : Ec = Em−Ep deviendrait négative avant la barrière.")],
methode=["Définir l’état de référence et le système avant tout bilan."],
pieges=["Compter à la fois ΔEp et le travail de la force conservative associée dans le même bilan d’énergie mécanique."])

_therm=_svg("Bilan thermique entre deux corps dans un calorimètre idéal",
'<rect x="17" y="33" width="326" height="130" rx="14" fill="#edf2f7" stroke="#64748b" stroke-width="2"/><rect x="29" y="50" width="133" height="90" rx="8" fill="#fee2e2"/><rect x="198" y="50" width="133" height="90" rx="8" fill="#dbeafe"/><text x="44" y="72" font-weight="bold">Corps chaud</text><text x="44" y="101">T initiale haute</text><text x="44" y="123">Q &lt; 0</text><text x="212" y="72" font-weight="bold">Corps froid</text><text x="212" y="101">T initiale basse</text><text x="212" y="123">Q &gt; 0</text><path d="M160 87 H199 M188 78 L199 87 L188 96" stroke="#b45309" stroke-width="3" fill="none"/><text x="106" y="21">Système isolé idéal</text><text x="66" y="188">À l’équilibre : même température T</text>')
_add(P4,4,(107,109),6,
sections=[("Température, chaleur et transferts","<p>La température caractérise l’état thermique ; la chaleur est une énergie transférée à cause d’une différence de température. Conduction : échange dans la matière, sans transport macroscopique de matière ; convection : circulation d’un fluide ; rayonnement : transfert électromagnétique. Par convention, Q est positif pour un système qui reçoit de l’énergie et négatif s’il en cède.</p>"),
 ("Calorimètre et changements d’état",fig(_therm,"Bilan thermique : les échanges internes se compensent dans un calorimètre idéalisé.")+"<p>La capacité thermique C d’un corps vaut mc (J/K). Si le calorimètre intervient, inclure "+_m("Q_{cal}=C_{cal}(T_f-T_i)")+" dans la somme. Pour fusion/vaporisation, "+_m("Q=mL")+" positif ; pour solidification/liquéfaction, négatif. Une réaction exothermique fournit de l’énergie au milieu. Dans un modèle calorimétrique, on peut déduire le transfert de réaction des autres termes du bilan.</p>")],
reperes=[("Capacité thermique",_m("C=mc")),("Calorimètre",_m("Q_{cal}=C_{cal}\\Delta T")),("Réaction en système idéal",_m("Q_{reac}=-\\sum Q_{milieu}"))],
exercices=[("200 g d’eau à 80 °C et 300 g à 20 °C sont mélangés sans pertes, c identique. Température finale ?","(0,2×80+0,3×20)/0,5 = <b>44 °C</b>."),
 ("Un calorimètre de C=80 J/K passe de 20 à 25 °C. Q ?","80×5 = <b>400 J</b>."),
 ("0,5 kg d’eau refroidit de 35 à 25 °C. Q de l’eau ?","0,5×4180×(−10)= <b>−20,9 kJ</b>."),
 ("0,10 kg d’eau à 0 °C se solidifie ; Lfusion=334 kJ/kg. Q ?","Solidification libère l’énergie : Q=−0,1×334 = <b>−33,4 kJ</b>."),
 ("Dans un modèle, le milieu reçoit 5,0 kJ et le calorimètre 0,2 kJ. Quel transfert est associé à la réaction, sans pertes ?","Qréac=−(5,0+0,2)= <b>−5,2 kJ</b> ; exothermique.")],
methode=["Attribuer un signe à chaque échange et écrire ΣQ=0 avant de calculer T finale."],
pieges=["Confondre chaleur et température ; oublier l’énergie reçue par le calorimètre."])

_super=_svg("Superposition des champs créés en un point par deux charges positives",
'<circle cx="66" cy="145" r="13" fill="#fee2e2" stroke="#b91c1c"/><text x="60" y="150" font-weight="bold">+</text><circle cx="66" cy="48" r="13" fill="#fee2e2" stroke="#b91c1c"/><text x="60" y="53" font-weight="bold">+</text><text x="29" y="170">q₁</text><text x="29" y="36">q₂</text><circle cx="176" cy="96" r="4" fill="#334155"/><text x="167" y="116">M</text><path d="M66 145 L176 96 M66 48 L176 96" stroke="#94a3b8" stroke-dasharray="4 3"/><g stroke="#1d4ed8" stroke-width="2.5" fill="none"><path d="M176 96 L245 65 M235 64 L245 65 L239 74"/><path d="M176 96 L245 127 M239 118 L245 127 L235 127"/></g><text x="247" y="62">E₁</text><text x="247" y="142">E₂</text><path d="M176 96 H314 M304 88 L314 96 L304 104" stroke="#0f766e" stroke-width="3" fill="none"/><text x="252" y="86" fill="#0f766e">E résultant</text><text x="20" y="190">Charges identiques ; point M sur la médiatrice.</text>')
_add(P5,5,(109,110),6,
sections=[("Champ résultant et lignes de champ",fig(_super,"En M, deux champs de même intensité : composantes verticales opposées et horizontales de même sens.")+"<p>Le champ d’une charge positive est dirigé vers l’extérieur, celui d’une charge négative vers la charge. Une ligne de champ est tangente au vecteur champ ; son orientation suit celui-ci. Les lignes ne se coupent pas dans un domaine où le champ est défini et non nul. Entre deux plaques planes opposées et loin des bords, le champ est approximativement uniforme, de la plaque positive vers la négative.</p>"),
 ("Addition vectorielle","<p>Le champ résultant est la somme vectorielle "+_m("\\vec E=\\vec E_1+\\vec E_2+\\cdots")+". Pour des vecteurs perpendiculaires, la norme se calcule par Pythagore. Pour une charge-test négative, la force est opposée au champ ; le champ lui-même n’est pas inversé par le signe de cette charge-test.</p>")],
reperes=[("Superposition",_m("\\vec E=\\sum_i\\vec E_i")),("Force : norme",_m("F=|q|E"))],
exercices=[("q = −2 µC dans un champ uniforme de 3 000 N/C orienté à droite. Force ?","F = 2×10⁻⁶×3000 = <b>0,006 N vers la gauche</b>."),
 ("Une source ponctuelle positive de 4 µC ; point à 0,20 m. E ?","E = 9×10⁹×4×10⁻⁶/0,04 = <b>9×10⁵ N/C</b>, dirigé à l’opposé de la source."),
 ("Deux champs perpendiculaires ont pour intensités 300 et 400 N/C. Champ résultant ?","√(300²+400²) = <b>500 N/C</b>."),
 ("Deux charges positives identiques sont à égale distance d’un point situé entre elles sur leur axe. Champ résultant en ce point ?","<b>Nul</b> : champs de même norme et sens opposés."),
 ("Distance entre deux charges multipliée par 3, charges inchangées. Facteur de force ?","La norme est divisée par 3² = <b>9</b>.")],
methode=["Tracer les vecteurs avant de sommer les champs."],
pieges=["Additionner systématiquement leurs normes au lieu des vecteurs."])

_potentiel=_svg("Champ uniforme et équipotentielles",
'<rect x="22" y="24" width="13" height="135" fill="#fecaca" stroke="#991b1b"/><rect x="325" y="24" width="13" height="135" fill="#bfdbfe" stroke="#1d4ed8"/><text x="14" y="18">+100 V</text><text x="307" y="18">0 V</text><g stroke="#94a3b8" stroke-dasharray="4 3"><path d="M108 24 V159 M180 24 V159 M252 24 V159"/></g><g stroke="#0f766e" stroke-width="2" fill="none"><path d="M48 54 H307 M297 47 L307 54 L297 61 M48 94 H307 M297 87 L307 94 L297 101 M48 134 H307 M297 127 L307 134 L297 141"/></g><text x="94" y="177">75 V</text><text x="166" y="177">50 V</text><text x="238" y="177">25 V</text><text x="128" y="45" fill="#0f766e" font-weight="bold">E vers V décroissant</text><circle cx="108" cy="114" r="4" fill="#334155"/><text x="97" y="109">A</text><circle cx="252" cy="114" r="4" fill="#334155"/><text x="248" y="109">B</text>')
_add(P6,6,(111,112),5,
sections=[("Potentiel, tension et champ",fig(_potentiel,"Champ uniforme dirigé des potentiels élevés vers les faibles ; les lignes pointillées sont des équipotentielles.")+"<p>Dans un champ uniforme, "+_m("W_{AB}=q\\vec E\\cdot\\overrightarrow{AB}")+". Si AB est parallèle au champ dans son sens, "+_m("V_A-V_B=Ed")+". Plus généralement, W=q(VA−VB), indépendant du chemin. Une équipotentielle a V constant ; le travail entre deux points de cette surface est nul.</p>"),
 ("Énergie et électronvolt","<p>Le potentiel est défini à une constante additive près. Ep=qV est lié à ce choix, tandis que ΔEp est indépendant de la référence. L’électronvolt (eV) correspond à l’énergie acquise en valeur absolue par une charge élémentaire franchissant une tension de 1 V : 1 eV ≈ 1,6×10⁻¹⁹ J. Pour la force seule, une charge positive est accélérée vers les faibles potentiels si elle part du repos ; une charge négative vers les potentiels élevés.</p>")],
reperes=[("Champ uniforme",_m("W=q\\vec E\\cdot\\overrightarrow{AB}")),("Variation",_m("\\Delta E_p=-W")),("Électronvolt",_m("1\\,eV=1.6\\times10^{-19}\\,J"))],
exercices=[("q = +3 µC de A=80 V à B=20 V. Travail et ΔEp ?","W=3×10⁻⁶×60=<b>1,8×10⁻⁴ J</b> ; ΔEp=−1,8×10⁻⁴ J."),
 ("q=−2 µC de 0 V à 50 V. Travail ?","W=(−2×10⁻⁶)×(−50)= <b>+10⁻⁴ J</b>."),
 ("Deux points A et B ont le même potentiel. Travail électrostatique d’une charge entre A et B ?","<b>Nul</b>, quel que soit le chemin."),
 ("E=500 V/m ; déplacement de 4 cm dans le sens du champ, q=4 µC. Calculer UAB puis W.","U=500×0,04=20 V ; W=4×10⁻⁶×20 = <b>8×10⁻⁵ J</b>."),
 ("Une énergie de 5 eV vaut combien en J ?","5×1,6×10⁻¹⁹ = <b>8×10⁻¹⁹ J</b>.")],
pieges=["Utiliser E=U/d hors champ uniforme ou pour une distance non parallèle au champ."])
P6["sections"][0]=("Travail et tension","<p>La force électrique sur une charge positive est orientée vers les potentiels décroissants ; pour une charge négative, c’est l’inverse. Le mouvement effectif dépend aussi des autres forces et de la vitesse initiale.</p>")

_ener=_svg("Bilan de puissance d’un récepteur électrique actif",
'<rect x="15" y="25" width="330" height="42" rx="8" fill="#dbeafe"/><text x="28" y="43" font-weight="bold">Puissance reçue : U × I</text><text x="28" y="58">U = E′ + r′I (convention récepteur)</text><path d="M180 67 V89 H93 V107 M180 89 H267 V107" stroke="#334155" stroke-width="2" fill="none"/><rect x="15" y="107" width="152" height="65" rx="8" fill="#dcfce7"/><text x="27" y="127" font-weight="bold">Utile</text><text x="27" y="147">E′ × I</text><text x="27" y="162">Conversion autre forme</text><rect x="193" y="107" width="152" height="65" rx="8" fill="#ffedd5"/><text x="205" y="127" font-weight="bold">Dissipée</text><text x="205" y="147">r′ × I²</text><text x="205" y="162">Effet Joule</text><text x="20" y="194">Bilan du modèle : U I = E′I + r′I²</text>')
_add(P7,7,(112,114),6,
sections=[("Conventions et bilan d’un récepteur",fig(_ener,"Récepteur actif linéaire : une puissance utile, une puissance dissipée.")+"<p>Dans la convention récepteur, u et i sont orientés de sorte que p=ui est positive pour un dipôle qui reçoit de l’énergie. Un récepteur actif modélisé par E′ et r′ vérifie "+_m("U=E'+r'I")+". Puissance totale UI, puissance utile E′I, puissance dissipée r′I². Son rendement énergétique vaut η=E′/U sous les hypothèses du modèle.</p>"),
 ("Générateur et circuit complet","<p>Pour un générateur fournissant du courant I à un circuit, la tension disponible est "+_m("U=E-rI")+". Puissance engendrée EI, disponible UI, perte interne rI² ; rendement UI/(EI)=U/E. Si on conserve la convention récepteur, la puissance algébrique du générateur est négative. Dans un circuit série simple alimentant un récepteur E′, r′ en opposition, avec résistance R : "+_m("I=\\frac{E-E'}{R+r+r'}")+" dans le sens supposé si E&gt;E′. Les bilans expliquent les pertes ; les calculs sont des modèles scolaires à basse tension et non des instructions de câblage domestique.</p>")],
reperes=[("Générateur",_m("U=E-rI")+" ; "+_m("\\eta=U/E")),("Récepteur",_m("U=E'+r'I")+" ; "+_m("\\eta=E'/U")),("Loi de Pouillet, modèle série",_m("I=(E-E')/(R+r+r')"))],
exercices=[("Un générateur fictif E=12 V, r=1 Ω délivre 2 A. U et puissance utile extérieure ?","U=12−2=10 V ; UI = <b>20 W</b>."),
 ("Dans le même générateur, perte interne et rendement ?","rI²=4 W ; EI=24 W ; η=20/24≈ <b>83,3 %</b>."),
 ("Récepteur actif E′=6 V, r′=2 Ω, I=1 A. U, Pu et pertes ?","U=8 V, Pu=6 W, pertes=2 W, η=<b>75 %</b>."),
 ("Circuit série fictif : E=10 V, E′=4 V, r=1 Ω, r′=2 Ω, R=3 Ω. I ?","I=(10−4)/(1+2+3) = <b>1 A</b>."),
 ("Un appareil de 100 W fonctionne 3 h. Énergie en kWh et J ?","0,100×3=0,30 kWh ; 0,30×3,6×10⁶ = <b>1,08×10⁶ J</b>.")],
methode=["Identifier la convention et distinguer puissance totale, utile et pertes."],
pieges=["Employer E à la place de U aux bornes d’un générateur en charge."])
_charge=_svg("Charge d’un condensateur idéal en fonction de la tension",
'<path d="M48 18 V155 H342" stroke="#334155" stroke-width="2" fill="none"/><text x="8" y="15">Q (µC)</text><text x="305" y="199">U (V)</text><path d="M48 155 L300 29" stroke="#0f766e" stroke-width="3"/><path d="M174 155 V92 H48" stroke="#94a3b8" stroke-dasharray="4 3" fill="none"/><circle cx="174" cy="92" r="4" fill="#0f766e"/><text x="158" y="174">5</text><text x="290" y="174">10</text><text x="19" y="96">50</text><text x="16" y="34">100</text><circle cx="300" cy="29" r="4" fill="#0f766e"/><text x="68" y="44">Pente = C = 10 µF</text><text x="25" y="174">0</text>')
_add(P8,8,(114,115),4,
sections=[("Armatures, charge et tension","<p>Deux armatures conductrices sont séparées par un diélectrique isolant. Dans un modèle idéal et en convention récepteur, l’armature portant q est au potentiel supérieur si q est positif ; les charges des deux armatures sont opposées. La capacité est caractérisée par la proportionnalité q=Cu ; la pente de q en fonction de u est C. En phase de charge et décharge, la tension évolue, sans imposer l’étude des lois exponentielles (au programme de Terminale).</p>"+fig(_charge,"Données fictives d’un condensateur de 10 µF ; la pente q/u vaut sa capacité.")),
 ("Énergie et courant","<p>La puissance instantanée est ui et le courant est la vitesse de variation de charge : "+_m("i=\\frac{dq}{dt}=C\\frac{du}{dt}")+". L’énergie emmagasinée est "+_m("E=\\tfrac12Cu^2=\\tfrac12qu")+" dans le modèle idéal. Un condensateur réel présente aussi des pertes ; sa décharge peut transférer l’énergie à d’autres composants.</p>")],
reperes=[("Courant",_m("i=C\\frac{du}{dt}")),("Énergie",_m("E=\\tfrac12QU"))],
exercices=[("Dans le graphique, Q vaut 50 µC pour U=5 V. C ?","C=Q/U=<b>10 µF</b>."),
 ("C=20 µF, tension passe de 2 V à 6 V. Variation de charge ?","ΔQ=20×10⁻⁶×4= <b>80 µC</b>."),
 ("C=5 µF ; tension varie linéairement de 4 V en 0,20 s. Courant dans le modèle ?","i=5×10⁻⁶×20= <b>100 µA</b>."),
 ("C=100 µF et U=5 V. Énergie ?","½×100×10⁻⁶×25= <b>1,25 mJ</b>."),
 ("U augmente de 2 V à 6 V, C constante. Facteur de charge et d’énergie ?","Charge ×3 ; énergie ×<b>9</b>.")],
pieges=["Présenter les lois exponentielles de charge comme exigibles dans ce chapitre de Première."])
P8["retenir"][2] = "Un condensateur idéal stocke et restitue de l’énergie électrique ; les composants réels présentent aussi des pertes."

def _ao_symbol(in_cond=False):
    # Le schéma indique uniquement les composants idéalisés, sans connexions d'alimentation.
    r_in='<path d="M56 104 H72 M72 95 L80 113 L88 95 L96 113 L104 95 L112 113 L120 95 L128 104 H151" fill="none" stroke="#334155" stroke-width="2"/><text x="91" y="89">R</text>'
    c_in='<path d="M56 104 H94 M94 91 V117 M102 91 V117 M102 104 H151" stroke="#334155" stroke-width="2" fill="none"/><text x="90" y="85">C</text>'
    r_fb='<path d="M151 104 V42 H187 L195 33 L203 51 L211 33 L219 51 L227 33 L235 51 L243 42 H295 V121" stroke="#334155" stroke-width="2" fill="none"/><text x="209" y="26">R</text>'
    c_fb='<path d="M151 104 V42 H211 M211 29 V55 M219 29 V55 M219 42 H295 V121" stroke="#334155" stroke-width="2" fill="none"/><text x="210" y="23">C</text>'
    return _svg("Montage dérivateur inverseur" if in_cond else "Montage intégrateur inverseur",'<text x="17" y="108">uₑ</text>'+ (c_in if in_cond else r_in) + (r_fb if in_cond else c_fb) + '<path d="M151 104 H182 M151 138 H182 M151 138 V165 M137 165 H165 M141 171 H161 M145 177 H157" stroke="#334155" stroke-width="2" fill="none"/><path d="M182 83 V159 L253 121 Z" stroke="#1d4ed8" stroke-width="2" fill="#dbeafe"/><text x="187" y="108" font-weight="bold">−</text><text x="187" y="142" font-weight="bold">+</text><path d="M253 121 H331" stroke="#334155" stroke-width="2"/><circle cx="151" cy="104" r="3" fill="#334155"/><circle cx="295" cy="121" r="3" fill="#334155"/><text x="333" y="125">uₛ</text><text x="15" y="195">AO idéal ; alimentations non représentées</text>',207)
P9["retenir"][2]="Montage intégrateur : "+_m("u_s(t)=u_s(t_0)-\\frac1{RC}\\int_{t_0}^t u_e(\\tau)\\,d\\tau")+". La condition initiale compte."
P9["formules"][2]=[dt("Intégrateur"),hl(_m("\\Delta u_s=-\\frac1{RC}\\int_{t_0}^t u_e(\\tau)\\,d\\tau"))]
P9["exemples"][0]=("Exemple résolu 1 : intégrateur","<p>Avec R=10 kΩ, C=1 µF, RC=0,01 s. Si u_e=1 V pendant 0,01 s et u_s(0)=0, variation de sortie = −(1/0,01)×1×0,01=<b>−1 V</b>. La tension décroît linéairement dans le modèle non saturé.</p>")
P9["exercices"][1]=("Pour un intégrateur R=100 kΩ, C=1 µF, u_e=0,5 V pendant 0,2 s, u_s(0)=0, et fonctionnement linéaire. Quelle est u_s ?","RC=0,1 s ; u_s=−(1/0,1)×0,5×0,2=<b>−1 V</b>.")
_add(P9,9,(115,116),6,
sections=[("Montage dérivateur",fig(_ao_symbol(True),"Dérivateur inverseur : condensateur en entrée et résistance en rétroaction.")+"<p>L’entrée inverseuse est au potentiel de l’entrée non inverseuse dans le modèle linéaire idéal. Aucun courant ne pénètre dans les entrées. Le courant du condensateur d’entrée est donc égal au courant de rétroaction : "+_m("C\\frac{du_e}{dt}=-\\frac{u_s}{R}")+".</p>"),
 ("Montage intégrateur",fig(_ao_symbol(False),"Intégrateur inverseur : résistance en entrée et condensateur en rétroaction.")+"<p>Le même bilan nodal donne "+_m("\\frac{u_e}{R}=-C\\frac{du_s}{dt}")+". L’intégration entre deux instants conduit à "+_m("u_s(t)-u_s(0)=-\\frac1{RC}\\int_0^t u_e(\\tau)d\\tau")+". La tension de sortie ne peut pas dépasser les limites d’alimentation réelles. Un dérivateur peut mettre en évidence une variation rapide de signal ; un intégrateur transforme un signal constant en rampe.</p>")],
reperes=[("Intégrateur, dérivée",_m("\\frac{du_s}{dt}=-\\frac{u_e}{RC}")),("Intégrateur, entrée constante",_m("u_s(t)=u_s(0)-\\frac{u_e}{RC}t"))],
exercices=[("Quel montage place C en entrée et R en boucle de rétroaction ?","<b>Dérivateur inverseur</b>."),
 ("Dérivateur RC=0,02 s ; entrée constante 3 V, hors transition. Sortie ?","du_e/dt=0 ; <b>0 V</b>."),
 ("Dérivateur RC=0,01 s ; rampe u_e=−5t V. Sortie ?","−0,01×(−5)= <b>+0,05 V</b>."),
 ("Intégrateur RC=0,1 s, entrée 2 V constante pendant 0,05 s, sortie initiale +0,3 V. Sortie ?","0,3−(2/0,1)×0,05 = <b>−0,7 V</b>."),
 ("Sortie théorique −15 V, alimentation limitant la sortie à environ ±10 V. La formule linéaire convient-elle ?","Non : saturation probable vers la limite négative ; la relation idéale linéaire ne décrit plus la sortie.")],
pieges=["Oublier la tension de sortie initiale dans une intégration."])

_spatial=_svg("Représentations spatiale et temporelle d’une onde sinusoïdale",
'<text x="16" y="18" font-weight="bold">Instant fixé : y(x)</text><path d="M18 61 H343 M35 26 V93" stroke="#64748b" stroke-width="1.5"/><path d="M35 61 Q55 22 75 61 T115 61 T155 61 T195 61 T235 61 T275 61 T315 61" stroke="#0f766e" stroke-width="2.5" fill="none"/><path d="M35 96 H115 M35 92 V100 M115 92 V100" stroke="#334155" stroke-width="1.5"/><text x="65" y="110">λ</text><text x="332" y="75">x</text><text x="16" y="132" font-weight="bold">Point fixé : y(t)</text><path d="M18 174 H343 M35 138 V207" stroke="#64748b" stroke-width="1.5"/><path d="M35 174 Q55 135 75 174 T115 174 T155 174 T195 174 T235 174 T275 174 T315 174" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M35 211 H115 M35 207 V215 M115 207 V215" stroke="#334155" stroke-width="1.5"/><text x="67" y="225">T</text><text x="332" y="187">t</text>',235)
_add(P10,10,(116,118),6,
sections=[("Signal et propagation","<p>Un signal peut être un ébranlement ponctuel ; une onde progressive est la propagation d’une perturbation. Les ondes mécaniques nécessitent un milieu matériel, contrairement aux ondes électromagnétiques. Une onde transversale déplace localement le milieu perpendiculairement à la propagation, une longitudinale parallèlement ; une onde de torsion implique une déformation angulaire. Le signal est émis à un endroit et détecté après un retard "+_m("\\tau=d/v")+". L’amortissement peut diminuer l’amplitude ; la fréquence source reste imposée dans un milieu linéaire.</p>"),
 ("Représentations et phase",fig(_spatial,"En haut : distance entre deux points en même phase à un instant donné. En bas : durée entre deux états identiques au même point.")+"<p>La relation λ=vT permet de passer entre période temporelle et spatiale. À distance d, pour une propagation sans déformation, y_M(t)=y_S(t−d/v). Deux sources cohérentes en phase ont des interférences constructives pour δ=kλ et destructives pour δ=(k+½)λ. L’annulation est complète si les amplitudes sont égales ; sinon il reste un minimum non nul. Réflexion et réfraction sont d’autres comportements possibles des signaux mécaniques.</p>")],
reperes=[("Retard",_m("\\tau=d/v")),("État vibratoire (modèle)",_m("y_M(t)=y_S(t-\\tau)")),("Période",_m("T=1/f"))],
exercices=[("Un signal parcourt 12 m en 0,04 s. Célérité ?","12/0,04 = <b>300 m/s</b>."),
 ("Une onde de fréquence 5 Hz et célérité 2 m/s. Longueur d’onde et période ?","λ=2/5=0,40 m ; T=1/5=<b>0,20 s</b>."),
 ("Une source vibre à 10 Hz. Deux points distants de 0,60 m sur la direction de propagation, v=3 m/s : retard ?","τ=0,60/3= <b>0,20 s</b>, soit deux périodes."),
 ("Deux sources en phase ont λ=3 cm et distances à M de 12 et 18 cm. Interférence ?","δ=6 cm=2λ : <b>constructive</b>."),
 ("Deux ondes opposées en phase instantanée ont amplitudes 3 mm et 1 mm. Annulation complète ?","Non : dans le modèle linéaire, amplitude résultante au minimum = <b>2 mm</b>.")],
pieges=["Appliquer v=λf à un signal non périodique sans longueur d’onde définie."])
P10["retenir"][0]="Une onde progressive transporte de l’énergie sans transport global de matière ; pour une onde périodique, "+_m("v=\\lambda/T=\\lambda f")+"."

_divlens=_svg("Construction d’une image par lentille divergente",
'<path d="M12 102 H349" stroke="#64748b" stroke-dasharray="4 3"/><path d="M180 24 V176 M174 24 L180 33 L186 24 M174 176 L180 167 L186 176" stroke="#1d4ed8" stroke-width="2" fill="none"/><path d="M36 102 V52 L30 63 M36 52 L42 63 M132 102 V85.33 L127 92 M132 85.33 L137 92" stroke="#172b42" stroke-width="3" fill="none"/><path d="M36 52 H180 L252 2 M36 52 L324 152" stroke="#b45309" fill="none" stroke-width="2"/><path d="M180 52 L108 102" stroke="#b45309" stroke-dasharray="4 3" fill="none"/><text x="20" y="44">B</text><text x="19" y="118">A</text><text x="116" y="77">B′</text><text x="125" y="118">A′</text><text x="185" y="116">O</text><circle cx="108" cy="102" r="3"/><circle cx="252" cy="102" r="3"/><text x="102" y="118">F′</text><text x="247" y="118">F</text><text x="15" y="190">Prolongement arrière en pointillé</text>')
P11["vocab"][0]="<b>Foyer image</b> F′ : point de convergence des rayons parallèles à l’axe après la lentille convergente, ou point d’où semblent diverger les rayons pour une divergente."
_add(P11,11,(118,119),6,
sections=[("Lentille divergente, foyers et plans",fig(_divlens,"Lentille divergente : image virtuelle droite, réduite ; F′ du côté incident.")+"<p>Une lentille divergente a f′&lt;0, contrairement à une convergente. Le rayon parallèle à l’axe semble provenir de F′ après réfraction ; le rayon passant par O reste non dévié dans le modèle mince. Le foyer objet F vérifie OF=−OF′ ; les plans focaux sont perpendiculaires à l’axe principal. Une image virtuelle ne peut pas être recueillie directement sur un écran.</p>"),
 ("Association simple et instruments","<p>Pour deux lentilles minces accolées, la vergence équivalente est la somme des vergences. Pour deux lentilles séparées, en construction, l’image intermédiaire de la première devient l’objet de la seconde ; utiliser leurs repères distincts. L’œil est modélisé par un système convergent formant l’image sur la rétine. Une loupe (objet à l'intérieur de la distance focale) donne une image virtuelle agrandie ; un objectif et un oculaire constituent un microscope. Les verres correcteurs répondent à des défauts de vision : myopie généralement divergente, hypermétropie convergente.</p>")],
reperes=[("Vergence (accolées)",_m("V_{eq}=V_1+V_2")),("Image divergente","Pour un objet réel : virtuelle, droite, réduite (modèle mince)")],
exercices=[("Une lentille de f′=−20 cm : vergence ?","−20 cm=−0,20 m ; V=1/(−0,20)= <b>−5 δ</b>."),
 ("f′=−10 cm, OA=−20 cm. Calculer OA′ et γ.","1/OA′=−1/10−1/20=−3/20 ; OA′≈−6,67 cm ; γ≈+0,33 : <b>image virtuelle droite réduite</b>."),
 ("Convergente f′=10 cm, OA=−5 cm. OA′, γ ?","1/OA′=1/10−1/5=−1/10 ; OA′=−10 cm ; γ=+2 : <b>image virtuelle agrandie</b>."),
 ("Deux lentilles accolées +4 δ et −1 δ. Vergence et f′ équivalente ?","Veq=+3 δ, f′eq=1/3 m≈ <b>33,3 cm</b>, convergente."),
 ("Quel type de verre corrige généralement la myopie ?","<b>Divergent</b> ; la correction effective est déterminée par un professionnel de santé.")],
pieges=["Déduire une image projetable de toute solution de la conjugaison."])
P11["sections"][0]=("Construction et propriétés","<p>Le rayon passant par le centre optique n’est pas dévié pour une lentille mince. Pour une convergente, le rayon incident parallèle à l’axe ressort en passant par F′ ; pour une divergente, son prolongement arrière passe par F′.</p>")

from .premiere_pc_precision import enrichir as _precision_pc
for _c in PHYSIQUE:
    _precision_pc(_c)

# Deuxième passe mécanique : méthodes, bilans et illustrations chiffrées originales.
# Progression harmonisée IA Kaolack 2018–2019, p. 4 : P1 (6 h), P2 (5 h), P3 (6 h).
for _c in (P1, P2, P3):
    _c["source"] += " Intitulés et horaires confirmés par la progression harmonisée de l’Inspection d’Académie de Kaolack, Première S1/S2, 2018–2019, p. 4. Données des exemples et exercices : fictives."

P1["retenir"][0] = f"Travail d’une force constante sur un déplacement rectiligne : {hl('W = F × d × cos α')} (α : angle entre la force et le déplacement)."
P1["retenir"].append(f"Le travail est une grandeur {hl('algébrique')} : il peut être moteur (positif), résistant (négatif) ou nul. Le travail de la résultante est la somme algébrique des travaux individuels.")
P1["sections"][0] = ("Calcul du travail d’une force constante",
    "<p>Définir le système et le référentiel, puis représenter le déplacement et les forces. Pour une force constante entre A et B, le travail est le produit scalaire de la force et du vecteur déplacement AB. Si la trajectoire est rectiligne, la distance parcourue est sa longueur d. Sur un trajet courbe, ne pas utiliser la longueur parcourue à la place du déplacement pour une force constante.</p>"
    "<p><b>Travail moteur</b> : angle aigu ; <b>travail nul</b> : angle droit ; <b>travail résistant</b> : angle obtus. Un poids ou une réaction normale perpendiculaire au déplacement ne travaille pas.</p>")
_p1_schema = _svg("Bilan du travail de deux forces sur un chariot, déplacement horizontal",
    '<rect x="17" y="12" width="326" height="155" rx="8" fill="#f3f6fa"/>'
    '<path d="M25 121H335" stroke="#64748b" stroke-width="2"/>'
    '<rect x="134" y="91" width="56" height="28" rx="5" fill="#dae7f2" stroke="#315c7e"/>'
    '<circle cx="145" cy="122" r="6" fill="#315c7e"/><circle cx="180" cy="122" r="6" fill="#315c7e"/>'
    '<path d="M163 105H295m-10-6 10 6-10 6" fill="none" stroke="#176c45" stroke-width="3"/>'
    '<text x="237" y="94" fill="#176c45" font-weight="bold">F = 40 N</text>'
    '<path d="M162 105H85m10-6-10 6 10 6" fill="none" stroke="#a73724" stroke-width="3"/>'
    '<text x="23" y="87" fill="#a73724" font-weight="bold">f = 15 N</text>'
    '<path d="M163 91V38m-5 8 5-8 5 8M163 119V158m-5-8 5 8 5-8" fill="none" stroke="#486078" stroke-width="2.5"/>'
    '<text x="174" y="39" font-weight="bold">R</text><text x="174" y="156" font-weight="bold">P</text>'
    '<path d="M52 186H308m-8-5 8 5-8 5" stroke="#34495a" stroke-width="2" fill="none"/>'
    '<text x="180" y="183" text-anchor="middle" font-weight="bold">Déplacement : 6 m</text>'
    '<text x="180" y="209" text-anchor="middle">R et P : travail nul (90°)</text>',225)
P1["sections"].append(("Bilan des travaux : un chariot horizontal",
    fig(_p1_schema,"Schéma des forces : la traction et le frottement sont opposés ; poids et réaction normale perpendiculaires au déplacement. Vecteurs schématiques, pas à l’échelle.")
    + "<p>Le chariot se déplace de 6 m vers la droite. La traction horizontale de 40 N donne W = +240 J ; les frottements de 15 N donnent W = −90 J. Le poids et la réaction normale ne travaillent pas. Le <b>travail net</b> vaut donc +150 J. En 5 s, la puissance moyenne de la traction est 48 W, celle du frottement −18 W, et la puissance nette 30 W. Ces trois valeurs répondent à trois questions différentes.</p>"))
P1["methode"] += ["Établir le tableau des forces, du signe et du travail de chacune ; additionner seulement à la fin.", "Préciser la force dont on calcule la puissance, ou écrire explicitement « puissance nette »."]
P1["pieges"] += ["Ne pas multiplier la norme de la résultante par une distance sans vérifier l’angle.", "Un travail négatif n’est pas une énergie cinétique négative."]
P1["exercices"] += [
    ("Un chariot est tiré horizontalement par 55 N sur 8 m. Les frottements valent 20 N et s’opposent au déplacement. Le trajet dure 10 s. Calculer les deux travaux, le travail net et la puissance moyenne nette.",
     "<p>Traction : 55×8 = <b>440 J</b>. Frottements : −20×8 = <b>−160 J</b>. Poids et réaction verticale : 0 J. Total : <b>280 J</b>. Puissance moyenne nette : 280/10 = <b>28 W</b>.</p>"),
    ("Un élève monte un carton de 12 kg d’une hauteur de 2,5 m à vitesse constante en 5 s (g = 10 m/s²). Le mouvement est vertical ; on néglige l’air. Calculer le travail du poids, celui de la force exercée par l’élève et sa puissance moyenne.",
     "<p>W du poids = −12×10×2,5 = <b>−300 J</b>. À vitesse constante, le travail net est nul, donc W de l’élève = <b>+300 J</b>. Sa puissance moyenne vaut 300/5 = <b>60 W</b>.</p>")
]

P2["exemples"][0] = (P2["exemples"][0][0], P2["exemples"][0][1].replace("travail net des forces motrices", "travail net de toutes les forces"))
P2["sections"].append(("Vitesse et énergie : lire une courbe",
    "<p>Pour un chariot fictif de masse 2 kg, Ec = v² (en J, si v est exprimée en m/s). L’énergie évolue comme le carré de la vitesse, et non proportionnellement à la vitesse. Une même augmentation de vitesse exige donc des variations d’énergie différentes selon la vitesse de départ. Le théorème distingue la <b>variation d’énergie</b> du <b>travail d’une force isolée</b> : il utilise la somme de tous les travaux.</p>"
    + fig(_svg("Énergie cinétique d'un chariot de 2 kg selon sa vitesse",
        '<text x="15" y="19" font-weight="bold">Énergie cinétique Ec (J)</text>'
        '<path d="M49 32V172H330" fill="none" stroke="#34495a" stroke-width="2"/>'
        '<g stroke="#c5d4de" stroke-dasharray="3 3"><path d="M49 137H322M49 102H322M49 67H322M49 32H322"/></g>'
        '<g text-anchor="end"><text x="43" y="176">0</text><text x="43" y="141">4</text><text x="43" y="106">8</text><text x="43" y="71">12</text><text x="43" y="36">16</text></g>'
        '<path d="M49 172Q185.5 172 322 32" stroke="#176c45" stroke-width="3" fill="none"/>'
        '<g fill="#176c45"><circle cx="49" cy="172" r="3"/><circle cx="117.25" cy="163.25" r="3"/><circle cx="185.5" cy="137" r="3"/><circle cx="253.75" cy="93.25" r="3"/><circle cx="322" cy="32" r="3"/></g>'
        '<g text-anchor="middle"><text x="49" y="189">0</text><text x="117.25" y="189">1</text><text x="185.5" y="189">2</text><text x="253.75" y="189">3</text><text x="322" y="189">4</text><text x="185" y="212" font-weight="bold">Vitesse v (m/s)</text></g>',226),
        "Points calculés : (0 ; 0), (1 ; 1), (2 ; 4), (3 ; 9) et (4 ; 16). La courbe est une parabole ; axes gradués en unités SI.")
    + "<p>De 1 à 2 m/s, ΔEc = 4−1 = <b>3 J</b>. De 3 à 4 m/s, ΔEc = 16−9 = <b>7 J</b>. Si les travaux nets sont négatifs, Ec diminue mais reste positive ou nulle.</p>"))
P2["methode"] += ["Établir le bilan de toutes les forces et leurs travaux algébriques ; écrire Ec(B) − Ec(A) avant de remplacer les valeurs.", "La formule de translation utilise la vitesse du solide ; en rotation autour d’un axe fixe, utiliser J et ω."]
P2["pieges"] += ["Confondre Ec finale et ΔEc ; une variation négative est possible même si Ec reste positive.", "Oublier le travail résistant dans la somme des travaux."]
P2["exercices"] += [
    ("Un chariot de 4 kg se déplace initialement à 2 m/s. Sur 3 m, une force horizontale de 14 N le tire dans son sens de déplacement, et un frottement de 6 N s’y oppose. Déterminer le travail net, Ec finale et la vitesse finale.",
     "<p>Ec initiale = ½×4×2² = 8 J. Travail net = (14−6)×3 = 24 J. Le théorème donne Ec finale = <b>32 J</b>, puis v = √(2×32/4) = <b>4 m/s</b>.</p>"),
    ("Un disque de moment d’inertie 0,25 kg·m² tourne initialement à 8 rad/s autour d’un axe fixe. Les travaux cumulés des couples extérieurs valent −6 J. Calculer son énergie cinétique initiale, finale et la vitesse angulaire finale en valeur absolue.",
     "<p>Ec initiale = ½×0,25×64 = <b>8 J</b>. Ec finale = 8−6 = <b>2 J</b>. |ω| = √(2×2/0,25) = <b>4 rad/s</b>. L’énergie seule ne détermine pas le sens de rotation.</p>")
]

P3["retenir"][2] = f"Si seuls les travaux des forces conservatives déjà comptabilisées dans Ep interviennent, {hl('Em = constante')}. Le travail des autres forces modifie Em ; un frottement dissipatif la fait généralement diminuer."
P3["formules"][2] = [dt("Chute libre sans frottement, départ au repos"), hl("v = √(2 g h)")]
P3["sections"][1] = ("Conservation de l’énergie mécanique", "<p>Lors d’une chute sans frottement, si seul le poids travaille, Epp se transforme en Ec : la somme reste constante. Avec des frottements dissipatifs et sans apport extérieur, une partie de l’énergie mécanique devient de l’énergie interne. Le travail d’une autre force motrice peut au contraire augmenter Em.</p>")
_p3_bars = _svg("Bilan d'énergie lors d’une descente sans frottement",
    '<text x="15" y="18" font-weight="bold">Énergies (J) · modèle sans frottement</text>'
    '<path d="M44 32V157H334" stroke="#34495a" stroke-width="2" fill="none"/>'
    '<path d="M44 47H332M44 102H332" stroke="#c5d4de" stroke-dasharray="3 3"/>'
    '<g text-anchor="end"><text x="39" y="161">0</text><text x="39" y="106">20</text><text x="39" y="51">40</text></g>'
    '<g stroke="#fff"><rect x="65" y="47" width="47" height="110" fill="#e2b55b"/><rect x="155" y="102" width="47" height="55" fill="#8bc7e1"/><rect x="155" y="47" width="47" height="55" fill="#e2b55b"/><rect x="245" y="47" width="47" height="110" fill="#8bc7e1"/></g>'
    '<g fill="#203044" font-weight="bold" text-anchor="middle"><text x="88.5" y="104">40</text><text x="178.5" y="78">20</text><text x="178.5" y="134">20</text><text x="268.5" y="104">40</text></g>'
    '<g text-anchor="middle"><text x="88.5" y="174">z = 4 m</text><text x="178.5" y="174">z = 2 m</text><text x="268.5" y="174">z = 0 m</text></g>'
    '<rect x="42" y="190" width="14" height="14" fill="#e2b55b"/><text x="62" y="201">Epp</text>'
    '<rect x="153" y="190" width="14" height="14" fill="#8bc7e1"/><text x="173" y="201">Ec</text>'
    '<text x="180" y="225" text-anchor="middle" font-weight="bold">Em = Epp + Ec = 40 J</text>',240)
P3["sections"].append(("Bilan comparé : conservation ou dissipation",
    "<p>Une bille fictive de masse 1 kg est lâchée à 4 m au-dessus d’une référence horizontale ; g = 10 m/s². Sans frottement, son énergie mécanique est 40 J. La conservation explique les variations opposées de Ec et Epp au cours de la descente.</p>"
    + fig(_p3_bars,"Trois états du même système Terre–bille : l’énergie mécanique reste constante, même si les deux contributions changent. La hauteur de chaque segment est proportionnelle à son énergie.")
    + "<p>À z = 2 m, Epp = 20 J, Ec = 20 J, donc v = √40 ≈ <b>6,32 m/s</b>. Si entre 4 et 2 m, une force dissipative effectue un travail de −5 J, Em devient 35 J et Ec = 15 J ; v = √30 ≈ <b>5,48 m/s</b>. Il ne faut pas soustraire l’énergie potentielle deux fois : ΔEm = W des forces non incluses dans Ep.</p>"))
P3["methode"] += ["Délimiter le système (Terre–objet, ressort–objet) et choisir le zéro d'énergie potentielle.", "Vérifier si d’autres forces travaillent avant de conserver Em ; isoler Ec à l’arrivée puis calculer la vitesse."]
P3["pieges"] += ["La formule v = √(2gh) impose un départ au repos et une chute sans frottement ; sinon employer le bilan général.", "Un changement de référence modifie Epp et Em d’une constante, mais pas leurs variations."]
P3["exercices"] += [
    ("Une bille de 0,8 kg est lâchée sans vitesse à 5 m de hauteur (g = 10 m/s²). À 2 m, les travaux des forces dissipatives depuis le départ valent −4 J. Calculer Em initiale et finale, Epp finale, Ec finale et v finale.",
     "<p>Em initiale = 0,8×10×5 = 40 J. Em finale = 40−4 = <b>36 J</b>. Epp finale = 0,8×10×2 = 16 J. Ec finale = 36−16 = <b>20 J</b>. v = √(2×20/0,8) = √50 ≈ <b>7,07 m/s</b>.</p>"),
    ("Un chariot de 0,50 kg est relié à un ressort idéal de raideur 80 N/m sur un rail horizontal sans frottement. Il est lâché au repos lorsque le ressort est comprimé de 10 cm. Calculer Em et sa vitesse lorsque le ressort retrouve sa longueur naturelle.",
     "<p>Référence élastique à la longueur naturelle ; pesanteur sans variation. Em = ½×80×0,10² = <b>0,40 J</b>. À x = 0, Epe = 0 ; Ec = 0,40 J. v = √(2×0,40/0,50) = √1,60 ≈ <b>1,26 m/s</b>.</p>")
]

# Deuxième passe P4, P10, P11 — progression IA Kaolack, Première S1/S2, 2018–2019, p. 4 (6 h chacun).
for _c in (P4, P10, P11):
    _c["source"] += " Intitulés et horaires confirmés par la progression harmonisée de l’Inspection d’Académie de Kaolack, Première S1/S2, 2018–2019, p. 4. Données des nouveaux exemples : fictives."

_qmix = _svg("Recherche graphique de la température finale dans un calorimètre idéalisé",
    '<text x="14" y="19" font-weight="bold">Transferts en valeur absolue (kJ)</text>'
    '<path d="M52 35V182H330" fill="none" stroke="#34495a" stroke-width="2"/>'
    '<g stroke="#c5d4de" stroke-dasharray="3 3"><path d="M52 148H322M52 114H322M52 80H322M52 46H322"/></g>'
    '<g text-anchor="end"><text x="46" y="186">0</text><text x="46" y="152">20</text><text x="46" y="118">40</text><text x="46" y="84">60</text><text x="46" y="50">80</text></g>'
    '<path d="M52 118.05L322 182" stroke="#b04027" stroke-width="3" fill="none"/>'
    '<path d="M52 182L322 54.09" stroke="#176c45" stroke-width="3" fill="none"/>'
    '<path d="M52 139.36H142V182" stroke="#49667e" stroke-dasharray="5 3" fill="none"/>'
    '<circle cx="142" cy="139.36" r="4" fill="#203044"/><text x="151" y="130" font-weight="bold">Équilibre</text>'
    '<g text-anchor="middle"><text x="52" y="199">20</text><text x="142" y="199">40</text><text x="232" y="199">60</text><text x="322" y="199">80</text></g>'
    '<path d="M17 221h22" stroke="#b04027" stroke-width="3"/><text x="44" y="225">Eau chaude</text>'
    '<path d="M163 221h22" stroke="#176c45" stroke-width="3"/><text x="190" y="225">Eau froide + calorimètre</text>'
    '<text x="180" y="249" text-anchor="middle" font-weight="bold">Température finale T (°C)</text>',262)
P4["sections"].append(("Lire un bilan thermique sur un graphique",
    "<p>Exemple fictif : 150 g d’eau à 80 °C sont mélangés avec 250 g d’eau à 20 °C. Le calorimètre initialement à 20 °C a une capacité thermique C = 209 J/K. On suppose le système isolé et c = 4180 J/(kg·K), sans changement d’état.</p>"
    "<p>La valeur absolue du transfert cédé vaut 627(80−T) J ; le transfert reçu par l’eau froide et le calorimètre vaut (1045+209)(T−20) J. La première droite décroît avec T et la seconde croît. Leur intersection correspond à l’égalité des valeurs absolues.</p>"
    + fig(_qmix,"Énergie cédée (rouge, décroissante) et reçue (verte, croissante) en fonction de la température finale envisagée. Le point d’intersection donne T = 40 °C et Q = 25,08 kJ.")
    + "<p>627(80−T) = 1254(T−20), soit T = <b>40 °C</b>. Le contrôle des unités et des signes évite de confondre transfert cédé (négatif pour le corps chaud) et sa valeur absolue (positive sur le graphique).</p>"))
P4["methode"] += ["Quand une capacité est inconnue, écrire d’abord tous les termes avec leur signe et isoler la grandeur cherchée."]
P4["exercices"] += [
    ("Détermination indirecte de la capacité thermique du calorimètre : on mélange 200 g d’eau à 60 °C avec 200 g d’eau à 20 °C dans un calorimètre initialement à 20 °C. La température finale vaut 36 °C. Avec c = 4180 J/(kg·K), aucune perte ni changement d’état, calculer C du calorimètre.",
     "<p>Q chaud = 0,20×4180×(36−60) = −20 064 J. Q froid = 0,20×4180×(36−20) = +13 376 J. Q cal = +6 688 J. Donc C = 6688/16 = <b>418 J/K</b>. Sans capacité du récipient, la température finale aurait été 40 °C ; le résultat de 36 °C est cohérent.</p>")
]

_pulse = _svg("Signaux temporels fictifs à deux points d'une corde, séparés de 30 cm",
    '<text x="12" y="20" font-weight="bold">Déplacement transversal (mm)</text>'
    '<g fill="none" stroke="#64748b"><path d="M42 35V78H332"/><path d="M42 111V154H332"/></g>'
    '<g stroke="#c5d4de" stroke-dasharray="4 3"><path d="M42 52H332M42 128H332"/><path d="M122 32V164M242 32V164"/></g>'
    '<path d="M42 78H82L122 52L162 78H332" fill="none" stroke="#176c45" stroke-width="3"/>'
    '<path d="M42 154H202L242 128L282 154H332" fill="none" stroke="#1b65ad" stroke-width="3"/>'
    '<g text-anchor="end"><text x="36" y="56">4</text><text x="36" y="82">0</text><text x="36" y="132">4</text><text x="36" y="158">0</text></g>'
    '<text x="55" y="40" fill="#176c45" font-weight="bold">Au point A</text><text x="55" y="116" fill="#1b65ad" font-weight="bold">Au point B</text>'
    '<path d="M122 96H242m-7-5 7 5-7 5M129 91L122 96L129 101" stroke="#34495a" stroke-width="2" fill="none"/>'
    '<text x="182" y="91" text-anchor="middle" font-weight="bold">0,15 s</text>'
    '<g text-anchor="middle"><text x="42" y="173">0</text><text x="122" y="173">0,10</text><text x="202" y="173">0,20</text><text x="282" y="173">0,30</text></g>'
    '<text x="182" y="194" text-anchor="middle" font-weight="bold">Temps t (s)</text>',210)
P10["sections"].append(("Retard de propagation : comparer deux enregistrements",
    "<p>Sur une corde fictive, deux points A et B sont espacés de 30 cm. La même impulsion se propage de A vers B sans déformation. Le maximum apparaît à tA = 0,10 s puis tB = 0,25 s. Il faut comparer les mêmes repères du signal, pas le premier passage par zéro, qui peut être ambigu.</p>"
    + fig(_pulse,"Simulation de deux signaux transversaux : même amplitude maximale de 4 mm, maximum décalé de 0,15 s. Le temps est gradué en secondes.")
    + "<p>Le retard est 0,25−0,10 = 0,15 s, d’où v = 0,30/0,15 = <b>2,0 m/s</b>. Ce signal non périodique n’a pas de fréquence unique ni de longueur d’onde unique. La relation λ = v/f est réservée à l’onde périodique de fréquence f.</p>"))
P10["methode"] += ["Pour mesurer un retard, repérer un maximum ou un front identique sur deux courbes et soustraire les temps dans le sens de propagation."]
P10["exercices"] += [
    ("Deux capteurs sur une corde sont espacés de 0,45 m. Une même impulsion atteint son maximum au premier capteur à 0,08 s et au second à 0,26 s. Calculer le retard et la célérité, puis expliquer pourquoi on ne peut pas déduire une longueur d’onde unique.",
     "<p>τ = 0,26−0,08 = <b>0,18 s</b>. v = 0,45/0,18 = <b>2,5 m/s</b>. Une impulsion isolée n’est pas périodique et n’a donc pas de λ unique.</p>"),
    ("Deux sources cohérentes en phase émettent une onde de longueur d’onde 0,25 m. Les distances vers M diffèrent de 0,375 m ; celles vers N diffèrent de 0,50 m. Déterminer le type d’interférence aux deux points, en supposant les amplitudes égales.",
     "<p>δM/λ = 0,375/0,25 = 1,5 : <b>destructive</b>, annulation dans le modèle idéal. δN/λ = 0,50/0,25 = 2 : <b>constructive</b>, renforcement. Ces conditions supposent des sources initialement en phase.</p>")
]
_lensplot = _svg("Vérification graphique de la relation de conjugaison d'une lentille convergente",
    '<text x="14" y="18" font-weight="bold">1/OA′ (m⁻¹)</text>'
    '<path d="M52 39V174H330" fill="none" stroke="#34495a" stroke-width="2"/>'
    '<g stroke="#c5d4de" stroke-dasharray="3 3"><path d="M52 148H330M52 122H330M52 96H330M52 70H330M52 44H330"/></g>'
    '<g text-anchor="end"><text x="46" y="178">0</text><text x="46" y="152">2</text><text x="46" y="126">4</text><text x="46" y="100">6</text><text x="46" y="74">8</text><text x="46" y="48">10</text></g>'
    '<path d="M52 141.5L330 44" stroke="#176c45" stroke-width="3" fill="none"/>'
    '<g fill="#1b65ad"><circle cx="82.89" cy="130.67" r="4"/><circle cx="144.67" cy="109" r="4"/><circle cx="206.44" cy="87.33" r="4"/></g>'
    '<circle cx="330" cy="44" r="4" fill="#b04027"/><text x="236" y="35" font-weight="bold" fill="#b04027">1/f′ = 10</text>'
    '<g text-anchor="middle"><text x="52" y="191">−7,5</text><text x="144.67" y="191">−5</text><text x="237.33" y="191">−2,5</text><text x="330" y="191">0</text></g>'
    '<text x="185" y="215" text-anchor="middle" font-weight="bold">1/OA (m⁻¹)</text>',231)
P11["sections"].append(("Exploiter une série de mesures : la droite de conjugaison",
    "<p>On oriente l’axe dans le sens de propagation de la lumière. Pour une lentille mince convergente, OA est négatif pour l’objet réel situé avant O ; OA′ est positif pour une image réelle sur un écran. La relation de conjugaison s’écrit "+_m("\\frac{1}{OA'}=\\frac{1}{OA}+\\frac{1}{f'}")+". Les inverses sont exprimés en m⁻¹ si les distances sont en mètres.</p>"
    "<p>Données fictives, idéalisées : </p><div class=\"tbl\"><table><thead><tr><th>OA (cm)</th><th>OA′ (cm)</th><th>1/OA (m⁻¹)</th><th>1/OA′ (m⁻¹)</th></tr></thead><tbody><tr><td>−15</td><td>30</td><td>−6,67</td><td>3,33</td></tr><tr><td>−20</td><td>20</td><td>−5,00</td><td>5,00</td></tr><tr><td>−30</td><td>15</td><td>−3,33</td><td>6,67</td></tr></tbody></table></div>"
    + fig(_lensplot,"Graphique de données idéales : pente 1, ordonnée à l’origine 1/f′ = 10 m⁻¹. La distance focale déduite est 0,10 m.")
    + "<p>On vérifie pour chaque ligne que 1/OA′−1/OA ≈ 10 m⁻¹. Dans une expérience réelle, les écarts de mesure empêchent une coïncidence parfaite ; une droite d’ajustement permet d'estimer la vergence sans inventer une précision excessive.</p>"))
P11["methode"] += ["Sur un axe orienté, convertir les distances en mètres avant de calculer les inverses ; lire l’ordonnée à l’origine pour retrouver 1/f′."]
P11["exercices"] += [
    ("Une lentille convergente donne une image réelle à +24 cm pour un objet à −12 cm. À partir de ces valeurs algébriques, calculer la vergence, la distance focale et le grandissement.",
     "<p>V = 1/0,24−1/(−0,12) = 4,167+8,333 = <b>12,5 δ</b>. f′ = 1/12,5 = 0,08 m = <b>8 cm</b>. γ = 24/(−12) = <b>−2</b> : image réelle, renversée et deux fois plus grande.</p>"),
    ("Deux couples de mesures donnent OA = −25 cm et OA′ = +25 cm, puis OA = −50 cm et OA′ ≈ +16,7 cm. Vérifier si ces couples correspondent à la même lentille dans la limite de l’arrondi, déterminer sa distance focale.",
     "<p>Premier couple : V = 4−(−4) = 8 δ. Second : V ≈ 1/0,167−(−2) ≈ 7,99 δ. L’écart provient de l’arrondi. On retient <b>V ≈ +8 δ</b>, f′ ≈ 0,125 m = <b>12,5 cm</b>.</p>")
]
