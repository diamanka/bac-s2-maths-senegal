# -*- coding: utf-8 -*-
from .modele import hl, dt, fig, mk, svg_open, courbe, axes, txt, pt

# ---------- 6. Limites et continuité ----------
def svg_asympt():
    s = svg_open(640, 330, "Courbe de f avec asymptotes")
    ox, oy, k = 200, 190, 42
    f = lambda x: 2*x + 2 + 3/(x-1)
    s += axes(ox, oy, 10, 630, 30, 320)
    s += f'<line x1="{ox+k}" y1="30" x2="{ox+k}" y2="320" stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>'
    s += f'<line x1="{ox-4*k}" y1="{oy+6*k/6*(1)+0:.0f}" x2="{ox+5*k}" y2="{oy-12*k/6:.0f}" stroke="#7d3c98" stroke-width="2" stroke-dasharray="7 5"/>'
    s += courbe(f, 1.35, 4.4, ox, oy, k, k/6, 80) + courbe(f, -3.2, 0.62, ox, oy, k, k/6, 80)
    s += txt(ox+k+6, 46, "x = 1", "#c0392b", "start") + txt(590, 70, "y = 2x + 2", "#7d3c98", "end")
    return s + "</svg>"

C6 = mk(6, slug="limites-continuite", titre="Limites et continuité", ico="∞", c1="#c0392b", c2="#ec7063",
    retenir=[
        f"En ±∞, une fraction rationnelle a la même limite que le quotient de ses {hl('termes de plus haut degré')}.",
        f"{hl('lim sin x / x = 1')} et {hl('lim (1 − cos x)/x² = 1/2')} quand x → 0.",
        f"Théorème des gendarmes : si u ≤ f ≤ v et u, v tendent vers ℓ, alors f tend vers ℓ.",
        f"{hl('f continue en a')} ⇔ lim_{{x→a}} f(x) = f(a). Les polynômes, fractions rationnelles, racines sont continus sur leur domaine.",
        f"{hl('Théorème des valeurs intermédiaires')} : f continue sur [a ; b], k entre f(a) et f(b) ⇒ f(x) = k a une solution dans [a ; b] ; si f est de plus strictement monotone, la solution est unique.",
    ],
    formules=[[dt("Asymptote verticale"), "lim_{x→a} f(x) = ±∞ ⇒ " + hl("x = a")], [dt("Asymptote horizontale"), "lim_{x→±∞} f(x) = ℓ ⇒ " + hl("y = ℓ")], [dt("Asymptote oblique"), "lim [f(x) − (ax + b)] = 0 ⇒ " + hl("y = ax + b")], [dt("Formes indéterminées"), "∞ − ∞ ; 0 × ∞ ; ∞/∞ ; 0/0"], [dt("Quantité conjuguée"), hl("(√A − √B)(√A + √B) = A − B")], [dt("Limite de sin x / x"), hl("1") + " en 0"]],
    vocab=["<b>Limite finie ou infinie</b> en a ou en ±∞.", "<b>Forme indéterminée</b> : cas où l’on ne peut pas conclure directement.", "<b>Asymptote</b> : droite dont la courbe se rapproche à l’infini.", "<b>Continuité</b> : « on peut tracer la courbe sans lever le crayon ».", "<b>Valeur intermédiaire</b> : toute valeur entre f(a) et f(b) est atteinte."],
    sections=[
        ("Calculer une limite", "<p>On applique les limites usuelles et les opérations. En cas de forme indéterminée : factoriser par le terme dominant (en ±∞), simplifier (en un point), ou multiplier par la quantité conjuguée (racines).</p>"),
        ("Asymptotes", "<p>Pour une asymptote oblique d’une fraction rationnelle, on effectue la division euclidienne : f(x) = ax + b + r(x) avec r(x) → 0 en ±∞.</p>" + fig(svg_asympt(), "Courbe de f(x) = (2x² + 1)/(x − 1) avec ses deux asymptotes.")),
        ("Continuité et théorème des valeurs intermédiaires", "<p>Pour prouver qu’une équation f(x) = 0 a une solution unique dans [a ; b] : montrer que f est continue et strictement monotone, puis que f(a) et f(b) sont de signes contraires. On peut alors encadrer la solution par balayage.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : limites", "<p>lim_{x→+∞} (3x² − x + 1)/(x² + 2) = lim 3x²/x² = <span class=\"hl\">3</span>.</p><p>lim_{x→2} (x² − 4)/(x − 2) = lim (x + 2) = <span class=\"hl\">4</span>.</p><p>√(x² + 1) − x = 1/(√(x² + 1) + x) → <span class=\"hl\">0</span> en +∞ (quantité conjuguée).</p><p>|sin x / x| ≤ 1/x → 0 : lim_{x→+∞} sin x / x = 0 (gendarmes).</p>"),
        ("Exemple résolu 2 : asymptotes", "<p>f(x) = (2x² + 1)/(x − 1). On a 2x² + 1 = (x − 1)(2x + 2) + 3, donc <span class=\"hl\">f(x) = 2x + 2 + 3/(x − 1)</span>. Asymptote verticale x = 1 ; asymptote oblique y = 2x + 2 (car 3/(x − 1) → 0). Position : f(x) − (2x + 2) = 3/(x − 1) est positif pour x &gt; 1 (courbe au-dessus) et négatif pour x &lt; 1.</p>"),
        ("Exemple résolu 3 : théorème des valeurs intermédiaires", "<p>f(x) = x³ + x − 1. f est continue et strictement croissante (f′ = 3x² + 1 &gt; 0), f(0) = −1 &lt; 0 et f(1) = 1 &gt; 0 : il existe une unique solution α dans ]0 ; 1[. Balayage : f(0,6) = −0,184 &lt; 0 et f(0,7) = 0,043 &gt; 0, donc 0,6 &lt; α &lt; 0,7 ; f(0,68) ≈ −0,0056 et f(0,69) ≈ 0,0185 donnent <span class=\"hl\">0,68 &lt; α &lt; 0,69</span>.</p>"),
    ],
    methode=["Limite en ±∞ d’une fraction rationnelle : termes de plus haut degré.", "Forme 0/0 : factoriser et simplifier. Forme ∞ − ∞ avec racines : quantité conjuguée.", "Asymptote oblique : division euclidienne, puis étude du signe du reste.", "Solution unique d’une équation : continuité + stricte monotonie + changement de signe."],
    pieges=["Appliquer « ∞ − ∞ = 0 » ou « ∞/∞ = 1 » : ce sont des formes indéterminées.", "Oublier de justifier la <b>stricte monotonie</b> pour l’unicité.", "Confondre asymptote horizontale (limite finie) et oblique.", "Conclure avec le seul changement de signe sans continuité."],
    exercices=[
        ("Calculer lim_{x→+∞} (2x³ − x)/(x³ + 1).", "<p>On garde les termes dominants : 2x³/x³ = 2. <b>Limite = 2</b>.</p>"),
        ("Calculer lim_{x→1} (x² − 1)/(x² − 3x + 2).", "<p>x² − 1 = (x − 1)(x + 1) et x² − 3x + 2 = (x − 1)(x − 2). Pour x ≠ 1 le quotient vaut (x + 1)/(x − 2), de limite 2/(−1) = <b>−2</b>.</p>"),
        ("Montrer que x⁵ + x − 3 = 0 a une unique solution dans ]1 ; 2[.", "<p>f(x) = x⁵ + x − 3 est continue, f′ = 5x⁴ + 1 &gt; 0 donc strictement croissante ; f(1) = −1 &lt; 0 et f(2) = 31 &gt; 0. Par le TVI : <b>une unique solution</b> dans ]1 ; 2[.</p>"),
    ])

# ---------- 7. Suites ----------
def svg_suite():
    s = svg_open(640, 280, "Termes de la suite u_n = 2 − (1/2)^n")
    ox, oy, sx, sy = 70, 245, 58, 100
    s += axes(ox, oy, 40, 620, 20, 255)
    s += f'<line x1="{ox}" y1="{oy-2*sy}" x2="620" y2="{oy-2*sy}" stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>' + txt(600, oy-2*sy+26, "y = 2", "#c0392b", "end")
    for n in range(0, 9):
        u = 2 - 0.5**n
        s += pt(ox + sx*n + 20, f"{oy-sy*u:.1f}", "#0e6655", 7)
        s += f'<text x="{ox+sx*n+20}" y="{oy+22}" text-anchor="middle" font-size="16" fill="#5b6785">{n}</text>'
    s += txt(330, 24, "u₀ = 1, u₁ = 1,5, u₂ = 1,75, … → 2")
    return s + "</svg>"

C7 = mk(7, slug="suites-numeriques", titre="Suites numériques", ico="🔢", c1="#117a65", c2="#52be80",
    retenir=[
        f"{hl('Arithmétique')} (raison r) : u_{{n+1}} = u_n + r ; {hl('u_n = u_p + (n − p)r')} ; somme = {hl(r'\(N\times\dfrac{\text{premier terme}+\text{dernier terme}}{2}\)')} (N = nombre de termes).",
        f"{hl('Géométrique')} (raison q) : u_{{n+1}} = q u_n ; {hl('u_n = u_p q^{n−p}')} ; somme = {hl(r'\(\text{premier terme}\times\dfrac{1-q^{N}}{1-q}\)')} (q ≠ 1, N = nombre de termes).",
        f"Monotonie : étudier le signe de {hl('u_{n+1} − u_n')} (ou comparer u_{{n+1}}/u_n à 1 si u_n &gt; 0).",
        f"{hl('Raisonnement par récurrence')} : initialisation, hérédité, conclusion.",
        f"Suite géométrique de raison q : converge vers 0 si |q| &lt; 1 ; diverge si q &gt; 1 (u₀ &gt; 0).",
    ],
    formules=[[dt("Terme général arithmétique"), hl("u_n = u_0 + nr")], [dt("Somme 0 à n"), hl("(n + 1)(u_0 + u_n)/2")], [dt("Terme général géométrique"), hl("u_n = u_0 q^n")], [dt("Somme géométrique 0 à n"), hl("u_0 (1 − q^{n+1})/(1 − q)")], [dt("Somme des n premiers entiers"), hl("1 + 2 + … + n = n(n + 1)/2")], [dt("Suite bornée"), "m ≤ u_n ≤ M pour tout n"]],
    vocab=["<b>Suite</b> : fonction de ℕ dans ℝ, notée (u_n).", "<b>Raison</b> d’une suite arithmétique ou géométrique.", "<b>Suite monotone</b> : croissante ou décroissante.", "<b>Suite convergente</b> : a une limite finie.", "<b>Récurrence</b> : démonstration d’une propriété pour tous les entiers."],
    sections=[
        ("Suites arithmétiques et géométriques", "<p>Pour reconnaître une suite arithmétique, on montre que u_{n+1} − u_n est constant ; une suite géométrique, que u_{n+1}/u_n est constant (ou u_{n+1} = q u_n).</p>"),
        ("Monotonie, suites bornées et récurrence", "<p><b>Récurrence</b> : on prouve P(0) (ou P(n₀)), puis « P(n) ⇒ P(n + 1) » pour tout n ≥ n₀. On conclut que P(n) est vraie pour tout n ≥ n₀.</p>"),
        ("Convergence", "<p>Une suite croissante et majorée converge. Une suite géométrique (q^n) converge vers 0 si −1 &lt; q &lt; 1. Pour une suite du type u_{n+1} = a u_n + b, on pose w_n = u_n − ℓ où ℓ vérifie ℓ = aℓ + b : (w_n) est géométrique de raison a." + "</p>" + fig(svg_suite(), "La suite u_n = 2 − (1/2)ⁿ est croissante et converge vers 2.")),
    ],
    exemples=[
        ("Exemple résolu 1 : formules et sommes", "<p>Arithmétique u₀ = 3, r = 4 : u_n = 3 + 4n, u₉ = 39, et u₀ + … + u₉ = 10 × (3 + 39)/2 = <span class=\"hl\">210</span>.</p><p>Géométrique v₀ = 2, q = 3 : v₅ = 2 × 3⁵ = 486 et v₀ + … + v₅ = 2(3⁶ − 1)/(3 − 1) = <span class=\"hl\">728</span>.</p>"),
        ("Exemple résolu 2 : une récurrence", "<p>Démontrer que 1 + 2 + … + n = n(n + 1)/2. Initialisation : n = 1, 1 = 1×2/2. Hérédité : si 1 + … + n = n(n + 1)/2, alors 1 + … + n + (n + 1) = n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2. La propriété est donc vraie pour tout n ≥ 1.</p>"),
        ("Exemple résolu 3 : u_{n+1} = 2u_n + 1", "<p>u₀ = 0. Posons w_n = u_n + 1 : w_{n+1} = 2u_n + 2 = 2w_n, donc (w_n) est géométrique de raison 2 et w₀ = 1. Ainsi w_n = 2ⁿ et <span class=\"hl\">u_n = 2ⁿ − 1</span>. Contrôle : u₁ = 1, u₂ = 3, u₃ = 7.</p>"),
        ("Exemple résolu 4 : monotonie et limite", "<p>u_n = (n + 1)/(n + 2). Alors u_{n+1} − u_n = (n + 2)/(n + 3) − (n + 1)/(n + 2) = ((n + 2)² − (n + 1)(n + 3))/((n + 2)(n + 3)) = 1/((n + 2)(n + 3)) &gt; 0 : <span class=\"hl\">croissante</span>. De plus u_n &lt; 1, et u_n = 1 − 1/(n + 2) → 1.</p>"),
    ],
    methode=["Nature d’une suite : calculer u_{n+1} − u_n puis u_{n+1}/u_n.", "Suite auxiliaire : poser w_n = u_n − ℓ pour se ramener à une suite géométrique.", "Récurrence : rédiger initialisation, hérédité, conclusion.", "Limite : reconnaître une suite de référence ou un encadrement."],
    pieges=["Oublier l’<b>initialisation</b> dans une récurrence.", "Se tromper sur le <b>nombre de termes</b> d’une somme (de 0 à n : n + 1 termes).", "Écrire u_n = u₀ + n r avec le mauvais rang de départ.", "Confondre (−1)ⁿ (qui ne converge pas) et q^n avec |q| &lt; 1."],
    exercices=[
        ("(u_n) arithmétique avec u₃ = 11 et u₇ = 23. Déterminer r, u₀ et u_n.", "<p>4r = 23 − 11 = 12, donc <b>r = 3</b>. u₀ = 11 − 3×3 = <b>2</b>, et <b>u_n = 2 + 3n</b>.</p>"),
        ("(v_n) géométrique de termes positifs avec v₂ = 12 et v₄ = 48. Calculer q, v₀ et v₀ + … + v₅.", "<p>q² = 48/12 = 4 et q &gt; 0 : <b>q = 2</b>. v₀ = 12/4 = <b>3</b>. Somme = 3(2⁶ − 1) = <b>189</b>.</p>"),
        ("u₀ = 1 et u_{n+1} = u_n/2 + 1. Montrer que u_n &lt; 2, puis calculer u_n.", "<p>Initialisation : u₀ = 1 &lt; 2. Hérédité : si u_n &lt; 2, alors u_{n+1} &lt; 1 + 1 = 2.</p><p>Pour w_n = u_n − 2 : w_{n+1} = u_n/2 − 1 = w_n/2, géométrique de raison 1/2 avec w₀ = −1. Donc <b>u_n = 2 − (1/2)ⁿ</b>, de limite 2.</p>"),
    ])

# ---------- 8. Transformations ----------
def svg_rotation():
    s = svg_open(640, 320, "Triangle et son image par la rotation de centre O et d'angle 90°")
    ox, oy, k = 320, 170, 45
    s += axes(ox, oy, 20, 620, 15, 315)
    P = lambda x, y: (ox + k*x, oy - k*y)
    A, B, C = (1, 0.5), (3, 0.5), (1.5, 2.2)
    rot = lambda p: (-p[1], p[0])
    for pts, col, fill in (((A, B, C), "#0e6655", "#d5f5e3"), ((rot(A), rot(B), rot(C)), "#1b5fc4", "#d6eaf8")):
        d = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in pts) + " Z"
        s += f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="3.5" stroke-linejoin="round" opacity=".9"/>'
    s += pt(ox, oy, "#c0392b", 7) + txt(ox+14, oy+24, "O", "#c0392b")
    s += txt(P(*C)[0], P(*C)[1]-12, "ABC", "#0e6655") + txt(P(*rot(C))[0], P(*rot(C))[1]-12, "A′B′C′", "#1b5fc4")
    s += txt(320, 30, "(x ; y) ↦ (−y ; x)  : rotation d’un quart de tour", "#1d2540")
    return s + "</svg>"

C8 = mk(8, slug="transformations-isometries", titre="Transformations ponctuelles et isométries", ico="🔄", c1="#2874a6", c2="#85c1e9",
    retenir=[
        f"Une {hl('transformation')} du plan associe à chaque point M un unique point M′ ; elle est {hl('bijective')}.",
        f"Une {hl('isométrie')} conserve les distances (donc les angles non orientés, le parallélisme, les aires).",
        f"{hl('Translation')} de vecteur u(a ; b) : (x ; y) ↦ (x + a ; y + b). {hl('Symétrie centrale')} de centre I(a ; b) : (x ; y) ↦ (2a − x ; 2b − y).",
        f"{hl('Symétries axiales')} : axe Ox : (x ; −y) ; axe Oy : (−x ; y) ; axe y = x : (y ; x). {hl('Rotation')} de centre O, angle π/2 : (−y ; x).",
        f"{hl('Homothétie')} de centre O, rapport k : (x ; y) ↦ (kx ; ky) ; elle multiplie les longueurs par |k| et conserve les angles (ce n’est pas une isométrie si |k| ≠ 1).",
    ],
    formules=[[dt("Translation t_u"), hl("M′ = M + u")], [dt("Symétrie centrale s_I"), hl("M′ = 2I − M")], [dt("Rotation d’angle θ, centre O"), hl("x′ = x cos θ − y sin θ ; y′ = x sin θ + y cos θ")], [dt("Homothétie h(O ; k)"), hl("OM′⃗ = k OM⃗")], [dt("Composée s_J∘s_I"), "translation de vecteur " + hl("2 IJ⃗")], [dt("Effet sur les longueurs"), "isométrie : × 1 ; homothétie : × |k|"]],
    vocab=["<b>Transformation ponctuelle</b>.", "<b>Isométrie</b> : conserve les distances.", "<b>Point invariant</b> : M′ = M.", "<b>Image</b> d’une figure : ensemble des images de ses points.", "<b>Expression analytique</b> : formules donnant x′ et y′."],
    sections=[
        ("Les transformations usuelles", "<p>Translation, symétrie centrale, symétries axiales, rotations et homothéties s’expriment simplement dans un repère orthonormé. Pour une symétrie centrale de centre I, I est le milieu de [MM′]. Pour une rotation de centre O et d’angle θ, OM′ = OM et (OM⃗ ; OM′⃗) = θ.</p>" + fig(svg_rotation(), "Image d’un triangle par la rotation de centre O et d’angle π/2.")),
        ("Propriétés des isométries", "<p>Une isométrie conserve les distances, les angles, l’alignement, le milieu, les aires. L’image d’une droite est une droite, l’image d’un cercle de centre Ω et de rayon R est le cercle de centre Ω′ et de même rayon R.</p>"),
        ("Composition", "<p>La composée de deux isométries est une isométrie. La composée de deux symétries centrales de centres I et J est la translation de vecteur 2IJ⃗ : s_I(M) = 2I − M, puis s_J(2I − M) = 2J − 2I + M.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : images de points", "<p>Rotation de centre O et d’angle π/2 : A(3 ; 1) a pour image A′(−1 ; 3). Symétrie centrale de centre I(2 ; −1) : l’image de (5 ; 3) est (4 − 5 ; −2 − 3) = <span class=\"hl\">(−1 ; −5)</span>.</p>"),
        ("Exemple résolu 2 : image d’une droite", "<p>D : y = 2x + 1. Translation de vecteur (1 ; 3) : x′ = x + 1, y′ = y + 3, donc y′ − 3 = 2(x′ − 1) + 1 et <span class=\"hl\">y′ = 2x′ + 2</span>.</p><p>Symétrie d’axe Ox : (x ; y) ↦ (x ; −y), donc −y′ = 2x′ + 1 et <span class=\"hl\">y′ = −2x′ − 1</span>.</p><p>Rotation d’angle π/2 : x′ = −y, y′ = x, donc x = y′, y = −x′ et −x′ = 2y′ + 1, soit <span class=\"hl\">y′ = −x′/2 − 1/2</span>.</p>"),
        ("Exemple résolu 3 : image d’un cercle", "<p>Cercle de centre (1 ; 0) et de rayon 2, translation de vecteur (3 ; 1) : cercle de centre <span class=\"hl\">(4 ; 1)</span> et de rayon 2 : (x − 4)² + (y − 1)² = 4.</p>"),
    ],
    methode=["Exprimer la transformation en coordonnées : x′ et y′ en fonction de x et y.", "Image d’une courbe : exprimer x et y en fonction de x′ et y′, puis remplacer dans l’équation.", "Image d’un cercle par une isométrie : image du centre, même rayon.", "Composée : appliquer les transformations dans l’ordre, de droite à gauche."],
    pieges=["Inverser l’ordre dans une composée.", "Oublier de renommer x′ et y′ en x et y à la fin de l’image d’une courbe.", "Croire qu’une homothétie conserve les longueurs.", "Confondre symétrie centrale (rotation de π) et symétrie axiale."],
    exercices=[
        ("Rotation de centre O et d’angle −π/2 : (x ; y) ↦ (y ; −x). Image de (2 ; 5) ?", "<p>(5 ; −2). <b>Image : (5 ; −2)</b>.</p>"),
        ("Image du point (5 ; 3) par la symétrie centrale de centre (2 ; −1).", "<p>(2×2 − 5 ; 2×(−1) − 3) = <b>(−1 ; −5)</b>.</p>"),
        ("Image de la droite y = x + 1 par la translation de vecteur (2 ; 0).", "<p>x′ = x + 2 et y′ = y, donc y′ = (x′ − 2) + 1 : <b>y = x − 1</b>.</p>"),
    ])
