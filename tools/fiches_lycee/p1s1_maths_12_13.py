# -*- coding: utf-8 -*-
from .modele import hl, dt, fig, mk, svg_open, courbe, axes, txt, pt

# ---------- 12. Géométrie dans l'espace ----------
def svg_cube():
    s = svg_open(640, 330, "Cube ABCDEFGH et sa diagonale [AG]")
    a, dx, dy = 200, 130, 95
    P = lambda x, y, z: (110 + 190*x + dx*y, 290 - 190*z - dy*y)
    pts = {"A": (0, 0, 0), "B": (1, 0, 0), "C": (1, 1, 0), "D": (0, 1, 0), "E": (0, 0, 1), "F": (1, 0, 1), "G": (1, 1, 1), "H": (0, 1, 1)}
    edges = [("A","B",0),("B","C",0),("C","D",1),("D","A",1),("E","F",0),("F","G",0),("G","H",0),("H","E",0),("A","E",0),("B","F",0),("C","G",0),("D","H",1)]
    for u, v, hidden in edges:
        (x1, y1), (x2, y2) = P(*pts[u]), P(*pts[v])
        s += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#1f618d" stroke-width="3"' + (' stroke-dasharray="7 6" opacity=".7"' if hidden else '') + '/>'
    (x1, y1), (x2, y2) = P(*pts["A"]), P(*pts["G"])
    s += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#c0392b" stroke-width="3.5"/>'
    for n, p in pts.items():
        x, y = P(*p)
        dxl, dyl = {"A": (-16, 8), "B": (16, 8), "C": (16, 8), "D": (-16, 8), "E": (-16, -8), "F": (-16, -8), "G": (16, -8), "H": (-16, -8)}[n]
        s += pt(f"{x:.0f}", f"{y:.0f}", "#1d2540", 5) + txt(f"{x+dxl:.0f}", f"{y+dyl:.0f}", n)
    s += txt(540, 40, "AG = a√3", "#c0392b")
    return s + "</svg>"

C12 = mk(12, slug="geometrie-espace", titre="Géométrie dans l’espace", ico="🧊", c1="#1a5276", c2="#5dade2",
    retenir=[
        f"Repère orthonormé (O ; i⃗, j⃗, k⃗) : un point a trois coordonnées (x ; y ; z). {hl('AB = √((x_B − x_A)² + (y_B − y_A)² + (z_B − z_A)²)')}.",
        f"Produit scalaire : {hl('u·v = xx′ + yy′ + zz′')} ; orthogonaux ⇔ u·v = 0.",
        f"Droite de point A et de vecteur directeur u : {hl('M = A + t u')} (représentation paramétrique).",
        f"Plan de vecteur normal n(a ; b ; c) : {hl('ax + by + cz + d = 0')} ; distance d’un point : {hl('|ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²)')}.",
        f"Volumes : pyramide ou cône {hl('V = (1/3) × aire de la base × h')} ; sphère {hl('V = (4/3)πR³')}.",
    ],
    formules=[[dt("Distance"), hl("AB = √(Δx² + Δy² + Δz²)")], [dt("Milieu"), hl("((x_A + x_B)/2 ; (y_A + y_B)/2 ; (z_A + z_B)/2)")], [dt("Norme"), hl("‖u‖ = √(x² + y² + z²)")], [dt("Sphère"), hl("(x − a)² + (y − b)² + (z − c)² = R²")], [dt("Diagonale d’un cube d’arête a"), hl("a√3")], [dt("Coplanarité"), "w = αu + βv"]],
    vocab=["<b>Droites coplanaires</b> : contenues dans un même plan.", "<b>Vecteurs coplanaires</b> : l’un est combinaison linéaire des autres.", "<b>Vecteur normal</b> à un plan : orthogonal à tout vecteur du plan.", "<b>Droite orthogonale à un plan</b> : orthogonale à deux droites sécantes de ce plan.", "<b>Section plane</b>."],
    sections=[
        ("Positions relatives", "<p>Deux droites de l’espace sont soit coplanaires (sécantes ou parallèles), soit non coplanaires. Une droite et un plan : sécants, parallèles ou droite contenue. Deux plans : sécants suivant une droite, ou parallèles. Un plan est déterminé par trois points non alignés, ou une droite et un point extérieur, ou deux droites sécantes.</p>"),
        ("Coordonnées, vecteurs et produit scalaire", "<p>Les formules du plan se prolongent avec une coordonnée de plus : distances, milieu, colinéarité, produit scalaire, orthogonalité.</p>" + fig(svg_cube(), "Un cube d’arête a : toutes les arêtes valent a ; la diagonale [AG] vaut a√3.")),
        ("Droites, plans, sphères et volumes", "<p>Une droite se décrit par une représentation paramétrique ; un plan, par une équation cartésienne dont (a ; b ; c) est un vecteur normal ; une sphère, par son centre et son rayon.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : distance et orthogonalité", "<p>A(1 ; 2 ; 3), B(4 ; 6 ; 3) : AB = √(9 + 16 + 0) = <span class=\"hl\">5</span>, milieu (2,5 ; 4 ; 3).</p><p>u(1 ; 2 ; −1) et v(3 ; −1 ; 1) : u·v = 3 − 2 − 1 = 0, donc u ⊥ v.</p>"),
        ("Exemple résolu 2 : droite, plan, distance", "<p>Droite passant par A(1 ; 0 ; 2) de direction (2 ; −1 ; 3) : <span class=\"hl\">x = 1 + 2t, y = −t, z = 2 + 3t</span>.</p><p>Plan de vecteur normal n(1 ; 2 ; −1) passant par A(1 ; 0 ; 2) : x + 2y − z + d = 0, avec 1 − 2 + d = 0 donc d = 1 : <span class=\"hl\">x + 2y − z + 1 = 0</span>.</p><p>Distance de M(2 ; 1 ; 0) à ce plan : |2 + 2 − 0 + 1|/√6 = <span class=\"hl\">5/√6</span>.</p>"),
        ("Exemple résolu 3 : sphère et diagonale", "<p>Sphère de centre (1 ; −2 ; 0) et de rayon 3 : (x − 1)² + (y + 2)² + z² = 9. Cube d’arête 2 : diagonale = 2√3.</p>"),
    ],
    methode=["Choisir un repère adapté à la figure (origine en un sommet).", "Prouver une orthogonalité par un produit scalaire nul.", "Équation de plan : vecteur normal + un point ; vérifier avec le point.", "Volume : identifier la base, calculer son aire, trouver la hauteur."],
    pieges=["Oublier la coordonnée z.", "Penser que deux droites non parallèles sont sécantes (elles peuvent être non coplanaires).", "Oublier le facteur 1/3 pour une pyramide.", "Mal lire une perspective : les arêtes cachées sont en pointillés."],
    exercices=[
        ("A(0 ; 0 ; 0), B(2 ; 0 ; 0), C(0 ; 3 ; 0), D(0 ; 0 ; 4). Volume du tétraèdre ABCD ?", "<p>Base ABC : triangle rectangle d’aire (1/2) × 2 × 3 = 3 ; hauteur AD = 4. V = (1/3) × 3 × 4 = <b>4</b>.</p>"),
        ("Montrer que u(1 ; 1 ; 0), v(0 ; 1 ; 1) et w(1 ; 2 ; 1) sont coplanaires.", "<p>w = u + v : (1 + 0 ; 1 + 1 ; 0 + 1) = (1 ; 2 ; 1). <b>Les trois vecteurs sont coplanaires</b>.</p>"),
        ("Distance de O au plan 2x − y + 2z − 6 = 0.", "<p>|−6|/√(4 + 1 + 4) = 6/3 = <b>2</b>.</p>"),
    ])

# ---------- 13. Statistique ----------
def svg_histo():
    s = svg_open(640, 290, "Histogramme de la série regroupée en classes")
    ox, oy = 90, 230
    s += axes(ox, oy, 60, 620, 40, 245)
    for i, (lab, eff, col) in enumerate((("[0 ; 10[", 4, "#85c1e9"), ("[10 ; 20[", 6, "#5dade2"), ("[20 ; 30[", 10, "#2e86c1"))):
        x = ox + 40 + i * 160; h = eff * 18
        s += f'<rect x="{x}" y="{oy-h}" width="150" height="{h}" fill="{col}" stroke="#1b4f72" stroke-width="2"/>'
        s += txt(x+75, oy-h-8, eff, "#1b4f72") + txt(x+75, oy+26, lab, "#1d2540")
    s += txt(320, 28, "Effectif total N = 20 ; moyenne = 18", "#1d2540")
    return s + "</svg>"

C13 = mk(13, slug="statistique", titre="Statistique", ico="📊", c1="#cb4335", c2="#f1948a",
    retenir=[
        f"Moyenne : {hl('x̄ = (Σ nᵢxᵢ)/N')}. Médiane : valeur qui partage l’effectif en deux moitiés. Quartiles Q₁ et Q₃ : 25 % et 75 % de l’effectif.",
        f"Variance : {hl('V = (Σ nᵢxᵢ²)/N − x̄²')}. Écart type : {hl('σ = √V')}.",
        f"Série en classes : on utilise le {hl('centre')} de chaque classe pour la moyenne.",
        f"Changement affine y = ax + b : {hl('ȳ = a x̄ + b')} ; {hl('σ_y = |a| σ_x')}.",
        f"Moyenne de deux groupes : {hl('moyenne pondérée par les effectifs')}.",
    ],
    formules=[[dt("Moyenne"), hl("x̄ = (n₁x₁ + … + n_px_p)/N")], [dt("Variance"), hl("V = Σ nᵢ(xᵢ − x̄)²/N = Σ nᵢxᵢ²/N − x̄²")], [dt("Écart type"), hl("σ = √V")], [dt("Étendue"), "plus grande valeur − plus petite valeur"], [dt("Écart interquartile"), hl("Q₃ − Q₁")], [dt("Fréquence"), hl("fᵢ = nᵢ/N")]],
    vocab=["<b>Population</b>, <b>individu</b>, <b>caractère</b> (quantitatif ou qualitatif).", "<b>Effectif</b> nᵢ et <b>fréquence</b> fᵢ.", "<b>Effectifs cumulés croissants</b>.", "<b>Classe</b> : intervalle [a ; b[.", "<b>Paramètres de position</b> (moyenne, médiane) et de <b>dispersion</b> (variance, écart type, étendue)."],
    sections=[
        ("Séries statistiques à une variable", "<p>On dresse le tableau des effectifs, des fréquences et des effectifs cumulés. La médiane et les quartiles se lisent sur ces cumuls : pour N valeurs ordonnées, Q₁ est la première valeur dont le rang est au moins N/4, Q₃ celle dont le rang est au moins 3N/4.</p>"),
        ("Moyenne, variance et écart type", "<p>La variance mesure la dispersion autour de la moyenne ; l’écart type s’exprime dans l’unité de la série. Pour une série dont les valeurs sont toutes multipliées par a et augmentées de b, la moyenne devient a x̄ + b et l’écart type |a|σ.</p>"),
        ("Séries regroupées en classes", "<p>On remplace chaque classe par son centre. Pour la médiane, on interpole linéairement dans la classe qui contient l’effectif N/2.</p>" + fig(svg_histo(), "Histogramme d’une série en trois classes de même amplitude.")),
    ],
    exemples=[
        ("Exemple résolu 1 : série ordonnée", "<p>Série 2, 4, 4, 5, 7, 8, 10 (N = 7). Moyenne = 40/7 ≈ 5,71. Médiane = 4ᵉ valeur = <span class=\"hl\">5</span>. Q₁ : rang ⌈7/4⌉ = 2, soit <span class=\"hl\">4</span> ; Q₃ : rang ⌈21/4⌉ = 6, soit <span class=\"hl\">8</span>. Étendue = 8.</p>"),
        ("Exemple résolu 2 : variance et écart type", "<p>Valeurs 1, 2, 3, 4 d’effectifs 2, 3, 3, 2 (N = 10). Moyenne = (2 + 6 + 9 + 8)/10 = <span class=\"hl\">2,5</span>. Σ nᵢxᵢ² = 2 + 12 + 27 + 32 = 73, donc V = 7,3 − 2,5² = 7,3 − 6,25 = <span class=\"hl\">1,05</span> et σ = √1,05 ≈ 1,02.</p>"),
        ("Exemple résolu 3 : séries en classes", "<p>Classes [0 ; 10[, [10 ; 20[, [20 ; 30[ d’effectifs 4, 6, 10 (N = 20). Centres 5, 15, 25 : moyenne = (20 + 90 + 250)/20 = <span class=\"hl\">18</span>. Effectifs cumulés : 4, 10, 20. La médiane est atteinte à l’effectif 10, à la fin de la deuxième classe : <span class=\"hl\">médiane = 20</span> (interpolation : 10 + (10 − 4)/6 × 10 = 20).</p>"),
    ],
    methode=["Ordonner la série avant de chercher la médiane.", "Variance : préférer la formule Σ nᵢxᵢ²/N − x̄² pour les calculs.", "Classes : utiliser les centres.", "Comparer deux séries : position (moyenne, médiane) <b>et</b> dispersion (écart type, quartiles)."],
    pieges=["Oublier de multiplier par les effectifs.", "Prendre la racine de la variance trop tôt ou l’oublier.", "Utiliser la médiane d’une série non ordonnée.", "Confondre effectif et fréquence."],
    exercices=[
        ("Série 3, 5, 5, 6, 9 : moyenne, médiane, variance, écart type.", "<p>Moyenne = 28/5 = <b>5,6</b> ; médiane = <b>5</b> ; Σ xᵢ² = 9 + 25 + 25 + 36 + 81 = 176 ; V = 176/5 − 5,6² = 35,2 − 31,36 = <b>3,84</b> ; σ ≈ <b>1,96</b>.</p>"),
        ("10 élèves ont une moyenne de 12 et 20 autres une moyenne de 9. Moyenne des 30 élèves ?", "<p>(10 × 12 + 20 × 9)/30 = 300/30 = <b>10</b>.</p>"),
        ("On ajoute 3 à toutes les valeurs d’une série, puis on la multiplie par 2. Que deviennent la moyenne et l’écart type ?", "<p>y = 2(x + 3) = 2x + 6 : <b>ȳ = 2x̄ + 6</b> et <b>σ_y = 2σ_x</b> (la variance est multipliée par 4).</p>"),
    ])
