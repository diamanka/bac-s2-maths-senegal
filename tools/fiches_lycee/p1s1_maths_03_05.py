# -*- coding: utf-8 -*-
import math
from .modele import hl, dt, fig, mk, svg_open, courbe, axes, txt, pt

# ---------- 3. Calcul vectoriel ----------
def svg_bary():
    s = svg_open(640, 230, "Barycentre G de A(2) et B(1)")
    s += '<line x1="70" y1="130" x2="570" y2="130" stroke="#5b6785" stroke-width="3"/>'
    s += pt(70, 130, "#1d2540", 8) + pt(570, 130, "#1d2540", 8) + pt(237, 130, "#c0392b", 9)
    s += txt(70, 175, "A (coef. 2)") + txt(570, 175, "B (coef. 1)") + txt(237, 100, "G", "#c0392b")
    s += txt(320, 40, "G = barycentre de (A, 2) et (B, 1) : 3AG = AB") + txt(320, 205, "plus proche du point le plus « lourd »", "#5b6785", "middle", False)
    return s + "</svg>"

C3 = mk(3, slug="calcul-vectoriel", titre="Compléments sur le calcul vectoriel", ico="➡️", c1="#b9770e", c2="#f5b041",
    retenir=[
        f"Barycentre de (A, α) et (B, β) avec α + β ≠ 0 : {hl('G = (αA + βB)/(α + β)')}, c’est-à-dire {hl('αGA⃗ + βGB⃗ = 0⃗')}.",
        f"Coordonnées : {hl('x_G = (αx_A + βx_B)/(α + β)')}, de même pour y.",
        f"Produit scalaire : {hl('u·v = xx′ + yy′ = ‖u‖‖v‖cos θ')} ; orthogonaux ⇔ u·v = 0.",
        f"Théorème de la médiane : {hl('MA² + MB² = 2MI² + AB²/2')} (I milieu de [AB]).",
        f"Al-Kashi : {hl('a² = b² + c² − 2bc cos Â')}.",
    ],
    formules=[
        [dt("Barycentre"), hl("G = (αA + βB)/(α + β)") + ", α + β ≠ 0"],
        [dt("Associativité"), "on peut remplacer des points pondérés par leur barycentre partiel"],
        [dt("Produit scalaire"), hl("xx′ + yy′")],
        [dt("Angle"), hl("cos θ = u·v / (‖u‖‖v‖)")],
        [dt("Médiane"), hl("MA² + MB² = 2MI² + AB²/2")],
        [dt("Al-Kashi"), hl("BC² = AB² + AC² − 2 AB·AC cos Â")],
    ],
    vocab=["<b>Point pondéré</b> (A, α) : le point A affecté du coefficient α.", "<b>Barycentre</b> : point d’équilibre de masses placées en A et B.", "<b>Isobarycentre</b> : tous les coefficients sont égaux (milieu pour deux points).", "<b>Lieu géométrique</b> : ensemble des points M vérifiant une condition.", "<b>Orthogonalité</b> : u·v = 0."],
    sections=[
        ("Barycentre de deux ou trois points",
         "<p>Si α + β ≠ 0, il existe un unique point G tel que αGA⃗ + βGB⃗ = 0⃗. Il est sur la droite (AB) et vérifie AG⃗ = β/(α + β) · AB⃗. Pour trois points pondérés (A, α), (B, β), (C, γ) avec α + β + γ ≠ 0, G = (αA + βB + γC)/(α + β + γ).</p>"
         + fig(svg_bary(), "Le barycentre est plus proche du point qui a le plus grand coefficient.") +
         "<p><b>Associativité</b> : si H est le barycentre de (A, α) et (B, β) avec α + β ≠ 0, alors le barycentre de (A, α), (B, β), (C, γ) est celui de (H, α + β) et (C, γ).</p>"),
        ("Produit scalaire et applications",
         "<p>Dans un repère orthonormé, u·v = xx′ + yy′. Autres écritures : u·v = ‖u‖‖v‖cos(u ; v) et, avec un projeté orthogonal H de C sur (AB), AB⃗·AC⃗ = AB⃗·AH⃗. Propriétés : u·v = v·u, u·(v + w) = u·v + u·w, (ku)·v = k(u·v), u·u = ‖u‖².</p>"),
        ("Lieux géométriques",
         "<ul><li>MA⃗·MB⃗ = 0 : le cercle de diamètre [AB].</li><li>MA = MB : la médiatrice de [AB].</li><li>MA² + MB² = k : un cercle de centre I (milieu de [AB]) ou l’ensemble vide ou {I}, grâce au théorème de la médiane.</li></ul>"),
    ],
    exemples=[
        ("Exemple résolu 1 : coordonnées d’un barycentre",
         "<p>A(1 ; 2), B(4 ; −1), G = bar{(A, 2), (B, 1)}. Alors x_G = (2×1 + 4)/3 = 2 et y_G = (2×2 − 1)/3 = 1 : <span class=\"hl\">G(2 ; 1)</span>. Contrôle : AB⃗ = (3 ; −3) et AG⃗ = (1 ; −1) = (1/3)AB⃗.</p>"),
        ("Exemple résolu 2 : angle et Al-Kashi",
         "<p>u(2 ; 1) et v(−1 ; 3) : u·v = −2 + 3 = 1, ‖u‖ = √5, ‖v‖ = √10, donc cos θ = 1/√50 = √2/10 ≈ 0,141 et θ ≈ 82°.</p>"
         "<p>Triangle avec AB = 5, AC = 7, Â = 60° : BC² = 25 + 49 − 2×5×7×(1/2) = 39, donc <span class=\"hl\">BC = √39</span>.</p>"),
        ("Exemple résolu 3 : un lieu géométrique",
         "<p>A(−1 ; 0), B(1 ; 0). Trouver l’ensemble des points M tels que MA² + MB² = 10. Le milieu de [AB] est O et AB = 2, donc MA² + MB² = 2MO² + 1·2 = 2MO² + 2. L’égalité devient 2MO² + 2 = 10, soit MO² = 4 : <span class=\"hl\">le cercle de centre O et de rayon 2</span>. Contrôle : M(2 ; 0) donne 9 + 1 = 10.</p>"),
    ],
    methode=["Barycentre : écrire la relation vectorielle ou la formule des coordonnées, vérifier α + β ≠ 0.", "Orthogonalité ou angle : passer par le produit scalaire en coordonnées.", "Lieu : traduire la condition en coordonnées (x, y), simplifier, reconnaître une droite ou un cercle.", "Longueur dans un triangle : Al-Kashi ou théorème de la médiane."],
    pieges=["Oublier de vérifier que la somme des coefficients est <b>non nulle</b>.", "Prendre le coefficient de l’autre point dans AG⃗ = β/(α + β)·AB⃗ : le coefficient de B donne la position depuis A.", "Écrire u·v comme un vecteur : c’est un <b>nombre</b>.", "Oublier le carré dans ‖u‖² = x² + y²."],
    exercices=[
        ("A(1 ; 1), B(3 ; 0). Calculer les coordonnées de G = bar{(A, 3), (B, −1)}.", "<p>3 − 1 = 2 ≠ 0. x_G = (3×1 − 3)/2 = 0 et y_G = (3×1 − 0)/2 = 3/2. <b>G(0 ; 3/2)</b>.</p>"),
        ("Les vecteurs u(3 ; −2) et v(4 ; 6) sont-ils orthogonaux ?", "<p>u·v = 12 − 12 = 0 : <b>oui</b>.</p>"),
        ("A(0 ; 0), B(4 ; 0). Déterminer l’ensemble des points M(x ; y) tels que MA² − MB² = 0.", "<p>MA² − MB² = x² + y² − ((x − 4)² + y²) = 8x − 16. Il s’annule pour x = 2 : <b>la médiatrice de [AB], la droite x = 2</b>.</p>"),
    ])

# ---------- 4. Trigonométrie ----------
def svg_cercle():
    s = svg_open(640, 350, "Cercle trigonométrique et valeurs remarquables")
    ox, oy, R = 320, 172, 125
    s += f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="#fcf3cf" stroke="#b9770e" stroke-width="3"/>' + axes(ox, oy, ox-R-25, ox+R+25, oy-R-20, oy+R+20)
    for deg, lab in ((0, "0"), (30, "π/6"), (45, "π/4"), (60, "π/3"), (90, "π/2"), (120, "2π/3"), (135, "3π/4"), (150, "5π/6"), (180, "π"), (210, "7π/6"), (225, "5π/4"), (240, "4π/3"), (270, "3π/2"), (300, "5π/3"), (315, "7π/4"), (330, "11π/6")):
        a = math.radians(deg); x = ox + R * math.cos(a); y = oy - R * math.sin(a)
        lx = ox + (R + 30) * math.cos(a); ly = oy - (R + 30) * math.sin(a) + 6
        s += pt(f"{x:.1f}", f"{y:.1f}", "#c0392b", 5)
        if "/" in lab:
            nu, de = lab.split("/"); w = 9 * max(len(nu), len(de)) + 4
            cy = ly - 6
            s += (f'<text x="{lx:.1f}" y="{cy-4:.1f}" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">{nu}</text>'
                  f'<line x1="{lx-w/2:.1f}" y1="{cy:.1f}" x2="{lx+w/2:.1f}" y2="{cy:.1f}" stroke="#1d2540" stroke-width="1.6"/>'
                  f'<text x="{lx:.1f}" y="{cy+14:.1f}" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">{de}</text>')
        else:
            s += f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="17" fill="#1d2540" font-weight="700">{lab}</text>'
    s += txt(ox + R + 12, oy - 8, "cos", "#1b5fc4", "start") + txt(ox + 12, oy - R - 6, "sin", "#1b5fc4", "start")
    return s + "</svg>"

C4 = mk(4, slug="angles-orientes-trigonometrie", titre="Angles orientés et trigonométrie", ico="🧭", c1="#7d3c98", c2="#bb8fce",
    retenir=[
        f"{hl('π rad = 180°')} ; un angle orienté est défini modulo {hl('2π')}. La mesure principale est dans {hl(']−π ; π]')}.",
        f"{hl('cos²x + sin²x = 1')} ; {hl('tan x = (sin x)/(cos x)')}.",
        f"{hl('cos(a + b) = cos a cos b − sin a sin b')} ; {hl('sin(a + b) = sin a cos b + cos a sin b')}.",
        f"Duplication : {hl('cos 2a = 2cos²a − 1 = 1 − 2sin²a')} ; {hl('sin 2a = 2 sin a cos a')}.",
        f"cos x = cos a ⇔ x = ±a + 2kπ ; sin x = sin a ⇔ x = a + 2kπ ou x = π − a + 2kπ.",
    ],
    formules=[
        [dt("Parité"), "cos(−x) = cos x ; sin(−x) = −sin x"],
        [dt("Angles associés"), "cos(π − x) = −cos x ; sin(π − x) = sin x ; cos(π/2 − x) = sin x"],
        [dt("Addition"), hl("cos(a − b) = cos a cos b + sin a sin b")],
        [dt("Duplication"), hl("sin 2a = 2 sin a cos a")],
        [dt("Valeurs remarquables"), "cos(π/6) = √3/2 ; cos(π/4) = √2/2 ; cos(π/3) = 1/2"],
        [dt("Linéarisation"), hl("cos²a = (1 + cos 2a)/2") + " ; " + hl("sin²a = (1 − cos 2a)/2")],
    ],
    vocab=["<b>Radian</b> : mesure d’un angle interceptant un arc de longueur égale au rayon.", "<b>Cercle trigonométrique</b> : cercle de rayon 1 orienté dans le sens direct.", "<b>Mesure principale</b> : l’unique mesure dans ]−π ; π].", "<b>Angle orienté</b> (u⃗ ; v⃗) : défini à 2π près.", "<b>Périodicité</b> : cos et sin sont 2π-périodiques."],
    sections=[
        ("Radian, cercle trigonométrique et mesure principale",
         "<p>Pour trouver la mesure principale de α : on retranche ou ajoute des multiples de 2π jusqu’à tomber dans ]−π ; π]. Le point du cercle associé à x a pour coordonnées (cos x ; sin x).</p>"
         + fig(svg_cercle(), "Valeurs usuelles de x sur le cercle trigonométrique.")),
        ("Formules usuelles",
         "<p>À partir de cos(a + b), on obtient toutes les autres : cos(a − b) (remplacer b par −b), cos 2a (prendre b = a), et les formules de linéarisation.</p>"),
        ("Équations trigonométriques",
         "<p>On se ramène à cos x = cos a ou sin x = sin a. Pour une équation de second degré en cos x ou sin x, on pose X = cos x (resp. sin x) avec <b>−1 ≤ X ≤ 1</b>, puis on revient à x.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : mesures principales", "<p>25π/3 = 8π + π/3 donc la mesure principale est <span class=\"hl\">π/3</span>. −17π/4 + 4π = −π/4, donc la mesure principale est <span class=\"hl\">−π/4</span>.</p>"),
        ("Exemple résolu 2 : valeur exacte de cos(π/12)", "<p>π/12 = π/3 − π/4. Donc cos(π/12) = cos(π/3)cos(π/4) + sin(π/3)sin(π/4) = (1/2)(√2/2) + (√3/2)(√2/2) = <span class=\"hl\">(√2 + √6)/4</span>.</p>"),
        ("Exemple résolu 3 : équations",
         "<p>2cos x = √3 ⇔ cos x = √3/2 = cos(π/6) ⇔ x = ±π/6 + 2kπ.</p>"
         "<p>2cos²x − cos x − 1 = 0 : avec X = cos x, 2X² − X − 1 = 0, Δ = 9, X = 1 ou X = −1/2. Donc cos x = 1 (x = 2kπ) ou cos x = −1/2 (x = ±2π/3 + 2kπ). Dans [0 ; 2π[ : <span class=\"hl\">S = {0 ; 2π/3 ; 4π/3}</span>.</p>"),
        ("Exemple résolu 4 : duplication", "<p>cos a = 3/5 avec a ∈ ]0 ; π/2[. Alors sin a = 4/5 (positif), sin 2a = 2×(4/5)×(3/5) = 24/25 et cos 2a = 2×9/25 − 1 = −7/25. Contrôle : (24/25)² + (7/25)² = 1.</p>"),
    ],
    methode=["Mesure principale : ajouter ou retrancher 2π jusqu’à ]−π ; π].", "Valeur exacte : décomposer l’angle en somme ou différence d’angles remarquables.", "Équation : ramener à cos x = cos a ou sin x = sin a, écrire toutes les solutions, puis les ranger dans l’intervalle demandé.", "Si une valeur de X = cos x sort de [−1 ; 1], elle est à rejeter."],
    pieges=["Oublier le « + 2kπ ».", "Oublier la deuxième famille de solutions de sin x = sin a (π − a).", "Mélanger degrés et radians dans la calculatrice.", "Garder X = 2 pour cos x = 2 : impossible."],
    exercices=[
        ("Mesure principale de 47π/6.", "<p>47π/6 = 8π − π/6 (car 8π = 48π/6). Mesure principale : <b>−π/6</b>.</p>"),
        ("Résoudre dans ]−π ; π] : sin x = √2/2.", "<p>sin x = sin(π/4) ⇔ x = π/4 ou x = π − π/4 = 3π/4. <b>S = {π/4 ; 3π/4}</b>.</p>"),
        ("Démontrer que cos 3x = 4cos³x − 3cos x.", "<p>cos 3x = cos(2x + x) = cos 2x cos x − sin 2x sin x = (2c² − 1)c − 2s²c avec c = cos x, s = sin x. Or s² = 1 − c², donc = 2c³ − c − 2c + 2c³ = <b>4c³ − 3c</b>.</p>"),
    ])

# ---------- 5. Fonctions : généralités ----------
def svg_symetries():
    s = svg_open(660, 260, "Parité et symétries")
    ox, oy = 165, 150
    s += txt(165, 28, "f(x) = x² − 4x + 1 : axe x = 2")
    ox = 120
    s += axes(ox, 160, 10, 300, 45, 235)
    s += courbe(lambda x: x*x-4*x+1, -0.3, 4.3, ox, 160, 55, 22, 100)
    s += f'<line x1="{ox+110}" y1="45" x2="{ox+110}" y2="235" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 5"/>' + txt(ox+110, 252, "x = 2", "#c0392b")
    s += txt(500, 28, "g(x) = x³ − x : centre O")
    s += axes(500, 140, 380, 640, 45, 235) + courbe(lambda x: x**3-x, -1.55, 1.55, 500, 140, 70, 30, 100)
    s += pt(500, 140, "#c0392b", 7) + txt(520, 165, "O", "#c0392b")
    return s + "</svg>"

C5 = mk(5, slug="fonctions-generalites", titre="Fonction numérique d’une variable réelle : généralités", ico="📈", c1="#16a085", c2="#76d7c4",
    retenir=[
        f"Ensemble de définition D_f : ensemble des x pour lesquels f(x) existe (dénominateur ≠ 0, radicande ≥ 0).",
        f"{hl('Paire')} : D_f symétrique et f(−x) = f(x) (courbe symétrique par rapport à l’axe des ordonnées). {hl('Impaire')} : f(−x) = −f(x) (centre O).",
        f"{hl('Périodique')} de période T : f(x + T) = f(x).",
        f"{hl('Croissante')} sur I : x₁ &lt; x₂ ⇒ f(x₁) ≤ f(x₂). Pour l’étudier, on regarde le signe de {hl('f(x₂) − f(x₁)')}.",
        f"Axe de symétrie x = a : {hl('f(2a − x) = f(x)')}.",
    ],
    formules=[[dt("Composée"), hl("(g∘f)(x) = g(f(x))")], [dt("Taux d’accroissement"), hl("(f(x₂) − f(x₁))/(x₂ − x₁)")], [dt("Axe x = a"), hl("f(2a − x) = f(x)")], [dt("Centre I(a ; b)"), hl("f(2a − x) + f(x) = 2b")], [dt("Fonction bornée"), "m ≤ f(x) ≤ M pour tout x de I"], [dt("Extremum"), "maximum f(x₀) : f(x) ≤ f(x₀) sur I"]],
    vocab=["<b>Ensemble de définition</b> D_f.", "<b>Courbe représentative</b> C_f : points (x ; f(x)).", "<b>Parité, imparité</b>, <b>périodicité</b> : réduisent le domaine d’étude.", "<b>Extremum</b> : maximum ou minimum.", "<b>Fonction monotone</b> : croissante ou décroissante sur un intervalle."],
    sections=[
        ("Ensemble de définition", "<p>On exclut les valeurs qui annulent un dénominateur et celles qui rendent un radicande négatif. Pour √(u(x)) / v(x) : u(x) ≥ 0 et v(x) ≠ 0.</p>"),
        ("Parité, périodicité et symétries", "<p>Une fonction paire ou impaire s’étudie sur D_f ∩ [0 ; +∞[. Une fonction T-périodique s’étudie sur un intervalle de longueur T.</p>" + fig(svg_symetries(), "À gauche : axe de symétrie d’une parabole ; à droite : centre de symétrie d’une fonction impaire.")),
        ("Sens de variation", "<p>Pour montrer que f est croissante sur I, on prend x₁ &lt; x₂ dans I et on étudie le signe de f(x₂) − f(x₁), souvent après factorisation par (x₂ − x₁).</p>"),
        ("Composition et extremums", "<p>Si u est croissante sur I et v croissante sur u(I), alors v∘u est croissante sur I. Si u est décroissante et v croissante, v∘u est décroissante.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : ensembles de définition", "<p>f(x) = √(x − 1)/(x − 3) : x ≥ 1 et x ≠ 3, donc <span class=\"hl\">D_f = [1 ; 3[ ∪ ]3 ; +∞[</span>. g(x) = √(x² − 4) : x² ≥ 4, donc <span class=\"hl\">D_g = ]−∞ ; −2] ∪ [2 ; +∞[</span>.</p>"),
        ("Exemple résolu 2 : parité et périodicité", "<p>f(x) = x³ − x : D = ℝ, f(−x) = −x³ + x = −f(x) : impaire. g(x) = x²/(x² + 1) : g(−x) = g(x) : paire. h(x) = cos 2x : h(x + π) = cos(2x + 2π) = h(x) : période π.</p>"),
        ("Exemple résolu 3 : variation et axe de symétrie", "<p>f(x) = x² − 4x + 1. Pour x₁ &lt; x₂ ≤ 2 : f(x₂) − f(x₁) = (x₂ − x₁)(x₂ + x₁ − 4) &lt; 0 car x₁ + x₂ &lt; 4 : f est décroissante sur ]−∞ ; 2]. Son minimum est f(2) = 4 − 8 + 1 = <span class=\"hl\">−3</span>.</p><p>Axe x = 2 : f(4 − x) = (4 − x)² − 4(4 − x) + 1 = x² − 4x + 1 = f(x).</p>"),
    ],
    methode=["Domaine : lister toutes les conditions (≠ 0, ≥ 0) puis les intersecter.", "Parité : calculer f(−x) et comparer à f(x) ou −f(x), après avoir vérifié la symétrie du domaine.", "Variation par définition : factoriser f(x₂) − f(x₁) et étudier son signe.", "Extremum : le prouver par une inégalité valable pour tout x."],
    pieges=["Oublier de vérifier que le domaine est <b>symétrique</b> avant de parler de parité.", "Écrire f(x₂) − f(x₁) &gt; 0 sans justifier le signe du facteur restant.", "Confondre « pas paire » et « impaire » : une fonction peut n’être ni l’une ni l’autre."],
    exercices=[
        ("Ensemble de définition de f(x) = √(2 − x)/(x + 1).", "<p>2 − x ≥ 0 et x ≠ −1 : <b>D = ]−∞ ; −1[ ∪ ]−1 ; 2]</b>.</p>"),
        ("Parité de h(x) = x/(x² + 1).", "<p>D = ℝ (x² + 1 &gt; 0) et h(−x) = −x/(x² + 1) = −h(x) : <b>impaire</b>.</p>"),
        ("Montrer que f(x) = (2x + 1)/(x − 1) est décroissante sur ]1 ; +∞[.", "<p>f(x) = 2 + 3/(x − 1). Pour 1 &lt; x₁ &lt; x₂ : f(x₂) − f(x₁) = 3(x₁ − x₂)/((x₁ − 1)(x₂ − 1)) &lt; 0. <b>f est décroissante</b>.</p>"),
    ])
