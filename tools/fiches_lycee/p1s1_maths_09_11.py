# -*- coding: utf-8 -*-
from .modele import hl, dt, fig, mk, svg_open, courbe, axes, txt, pt

# ---------- 9. Dérivation ----------
def svg_tangente():
    s = svg_open(640, 320, "Courbe de x³ − 3x + 1 et tangente en x = 2")
    ox, oy, kx, ky = 250, 230, 78, 28
    f = lambda x: x**3 - 3*x + 1
    s += axes(ox, oy, 20, 620, 20, 310)
    s += courbe(f, -1.95, 2.3, ox, oy, kx, ky, 120)
    tx = lambda x: 9*x - 15
    s += f'<line x1="{ox+kx*1.45:.1f}" y1="{oy-ky*tx(1.45):.1f}" x2="{ox+kx*2.3:.1f}" y2="{oy-ky*tx(2.3):.1f}" stroke="#c0392b" stroke-width="2.5"/>'
    s += pt(f"{ox+2*kx}", f"{oy-3*ky}", "#c0392b", 7) + txt(ox+2*kx-14, oy-3*ky-14, "(2 ; 3)", "#c0392b", "end")
    s += txt(ox+2*kx+20, oy-3*ky+52, "y = 9x − 15", "#c0392b", "start")
    s += pt(f"{ox-kx}", f"{oy-3*ky}", "#1b5fc4", 6) + txt(ox-kx-10, oy-3*ky-12, "max local 3", "#1b5fc4", "end")
    s += pt(f"{ox+kx}", f"{oy+ky}", "#1b5fc4", 6) + txt(ox+kx+10, oy+ky+32, "min local −1", "#1b5fc4", "middle")
    return s + "</svg>"

C9 = mk(9, slug="derivation", titre="Dérivation", ico="📉", c1="#a04000", c2="#eb984e",
    retenir=[
        f"Nombre dérivé : {hl('f′(a) = lim_{h→0} (f(a + h) − f(a))/h')} ; c’est le {hl('coefficient directeur de la tangente')} en a.",
        f"Tangente en a : {hl('y = f′(a)(x − a) + f(a)')}.",
        f"{hl('(u + v)′ = u′ + v′')} ; {hl('(uv)′ = u′v + uv′')} ; {hl('(u/v)′ = (u′v − uv′)/v²')} ; {hl('(uⁿ)′ = n uⁿ⁻¹ u′')}.",
        f"Dérivées usuelles : (xⁿ)′ = n xⁿ⁻¹ ; (√x)′ = 1/(2√x) ; (1/x)′ = −1/x² ; (sin x)′ = cos x ; (cos x)′ = −sin x.",
        f"Si f′ &gt; 0 sur I, f est {hl('strictement croissante')} ; si f′ &lt; 0, {hl('strictement décroissante')} ; un extremum local a lieu où f′ s’annule en changeant de signe.",
    ],
    formules=[[dt("Dérivée de la composée"), hl("(g∘u)′ = u′ × g′(u)")], [dt("(√u)′"), hl("u′/(2√u)")], [dt("(sin(ax + b))′"), hl("a cos(ax + b)")], [dt("(cos(ax + b))′"), hl("−a sin(ax + b)")], [dt("(1/u)′"), hl("−u′/u²")], [dt("Tangente"), hl("y = f′(a)(x − a) + f(a)")]],
    vocab=["<b>Dérivabilité</b> en a : la limite du taux d’accroissement existe.", "<b>Fonction dérivée</b> f′ : a ↦ f′(a).", "<b>Tangente</b> : droite qui approche au mieux la courbe en un point.", "<b>Extremum local</b> : maximum ou minimum au voisinage d’un point.", "<b>Tableau de variation</b>."],
    sections=[
        ("Nombre dérivé et tangente", "<p>Le taux d’accroissement (f(a + h) − f(a))/h est la pente de la sécante ; quand h tend vers 0, elle tend vers la pente de la tangente. Si f est dérivable en a, f est continue en a, mais la réciproque est fausse (valeur absolue en 0).</p>"),
        ("Calcul des dérivées", "<p>On combine les dérivées usuelles avec les règles de somme, produit, quotient et composition. On simplifie en factorisant : le signe de f′ doit être lisible.</p>"),
        ("Variations et extremums", "<p>On étudie le signe de f′, on dresse le tableau, puis on calcule les valeurs aux points où f′ change de signe.</p>" + fig(svg_tangente(), "Courbe de f(x) = x³ − 3x + 1, ses extremums locaux et sa tangente en x = 2.")),
    ],
    exemples=[
        ("Exemple résolu 1 : nombre dérivé par la définition", "<p>f(x) = x², a = 3 : (f(3 + h) − f(3))/h = (9 + 6h + h² − 9)/h = 6 + h → <span class=\"hl\">6</span> quand h → 0. Donc f′(3) = 6.</p>"),
        ("Exemple résolu 2 : étude complète", "<p>f(x) = x³ − 3x + 1. f′(x) = 3x² − 3 = 3(x − 1)(x + 1). f′ &gt; 0 pour x &lt; −1 et x &gt; 1, f′ &lt; 0 sur ]−1 ; 1[. Donc f croît jusqu’en −1 puis décroît jusqu’en 1, puis croît. Maximum local f(−1) = −1 + 3 + 1 = <span class=\"hl\">3</span> ; minimum local f(1) = 1 − 3 + 1 = <span class=\"hl\">−1</span>.</p><p>Tangente en 2 : f(2) = 3 et f′(2) = 9, donc <span class=\"hl\">y = 9(x − 2) + 3 = 9x − 15</span>.</p>"),
        ("Exemple résolu 3 : règles de dérivation", "<p>(2x + 1)/(x − 1) : dérivée = (2(x − 1) − (2x + 1))/(x − 1)² = <span class=\"hl\">−3/(x − 1)²</span>.</p><p>(3x² + 1)⁵ : dérivée = 5(3x² + 1)⁴ × 6x = <span class=\"hl\">30x(3x² + 1)⁴</span>.</p><p>√(2x + 1) : dérivée = 2/(2√(2x + 1)) = <span class=\"hl\">1/√(2x + 1)</span>. sin(2x) : dérivée <span class=\"hl\">2cos 2x</span>.</p>"),
    ],
    methode=["Dériver, puis factoriser f′ pour étudier son signe.", "Tableau de variation : flèches, valeurs aux extremums, limites aux bornes.", "Tangente : calculer f(a) et f′(a), puis appliquer la formule.", "Composée : identifier u dans g(u(x)) et multiplier par u′."],
    pieges=["Oublier le facteur <b>u′</b> dans la dérivée d’une composée.", "Dériver (uv) comme u′v′.", "Se tromper dans le numérateur (u′v − uv′) d’un quotient (ordre et signe).", "Annuler f′ sans étudier le changement de signe."],
    exercices=[
        ("Dériver g(x) = x²/(x + 1).", "<p>g′(x) = (2x(x + 1) − x²)/(x + 1)² = <b>(x² + 2x)/(x + 1)² = x(x + 2)/(x + 1)²</b>.</p>"),
        ("Dériver h(x) = (x² − 1)³.", "<p>h′(x) = 3(x² − 1)² × 2x = <b>6x(x² − 1)²</b>.</p>"),
        ("Équation de la tangente à la courbe de f(x) = 1/x au point d’abscisse 2.", "<p>f(2) = 1/2 et f′(x) = −1/x², donc f′(2) = −1/4. Tangente : y = −(1/4)(x − 2) + 1/2 = <b>−x/4 + 1</b>.</p>"),
    ])

# ---------- 10. Étude de fonctions et primitives ----------
def svg_xplus1sx():
    s = svg_open(640, 340, "Courbe de x + 1/x")
    ox, oy, k = 320, 172, 46
    f = lambda x: x + 1/x
    s += axes(ox, oy, 20, 620, 15, 325)
    s += f'<line x1="{ox-2.9*k}" y1="{oy+2.9*k}" x2="{ox+2.9*k}" y2="{oy-2.9*k}" stroke="#7d3c98" stroke-width="2" stroke-dasharray="7 5"/>'
    s += courbe(f, 0.36, 2.9, ox, oy, k, k, 100, "#0e6655") + courbe(f, -2.9, -0.36, ox, oy, k, k, 100, "#0e6655")
    s += pt(ox+k, oy-2*k) + pt(ox-k, oy+2*k)
    s += txt(20, 28, "minimum local f(1) = 2", "#c0392b", "start") + txt(20, 56, "maximum local f(−1) = −2", "#c0392b", "start")
    s += txt(ox+2.9*k+10, oy-2.9*k+8, "y = x", "#7d3c98", "start")
    return s + "</svg>"

C10 = mk(10, slug="etude-fonctions-primitives", titre="Étude de fonctions et primitives", ico="🧩", c1="#1f618d", c2="#7fb3d5",
    retenir=[
        f"Plan d’étude : {hl('domaine, parité/périodicité, limites, dérivée, tableau de variation, asymptotes, courbe')}.",
        f"Une {hl('primitive')} de f sur I est une fonction F dérivable avec {hl('F′ = f')} ; elle est unique à une constante près.",
        f"Primitives usuelles : xⁿ → xⁿ⁺¹/(n + 1) (n ≠ −1) ; 1/x² → −1/x ; 1/√x → 2√x ; cos x → sin x ; sin x → −cos x.",
        f"Formes composées : {hl('u′uⁿ → uⁿ⁺¹/(n + 1)')} ; {hl('u′/u² → −1/u')} ; {hl('u′/√u → 2√u')}.",
        f"Une primitive est entièrement déterminée par une {hl('condition')} F(x₀) = y₀.",
    ],
    formules=[[dt("Primitive de xⁿ"), hl("xⁿ⁺¹/(n + 1)")], [dt("Primitive de cos(ax + b)"), hl("sin(ax + b)/a")], [dt("Primitive de sin(ax + b)"), hl("−cos(ax + b)/a")], [dt("Primitive de (ax + b)ⁿ"), hl("(ax + b)ⁿ⁺¹ / (a(n + 1))")], [dt("Primitive de u′/u²"), hl("−1/u")], [dt("Asymptote oblique"), hl("y = ax + b") + " si f(x) − (ax + b) → 0"]],
    vocab=["<b>Tableau de variation</b>.", "<b>Branche infinie</b> : comportement de la courbe quand x → ±∞ ou près d’un point d’annulation du dénominateur.", "<b>Primitive</b> (ou antidérivée).", "<b>Constante d’intégration</b> C.", "<b>Condition initiale</b>."],
    sections=[
        ("Étudier une fonction", "<p>Pour une fonction rationnelle, on commence par le domaine et la parité, puis les limites aux bornes du domaine (asymptotes), puis f′ et son signe, enfin on rassemble tout dans un tableau de variation et on trace la courbe avec ses asymptotes et ses tangentes remarquables.</p>" + fig(svg_xplus1sx(), "Courbe de f(x) = x + 1/x : impaire, asymptotes x = 0 et y = x.")),
        ("Primitives", "<p>Chercher une primitive, c’est « dériver à l’envers ». On reconnaît la forme u′ × (fonction de u) pour corriger les coefficients : pour (2x + 1)⁴, la dérivée de (2x + 1)⁵ est 10(2x + 1)⁴, donc une primitive est (2x + 1)⁵/10.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : f(x) = x + 1/x", "<p>D = ℝ*, f impaire. f′(x) = 1 − 1/x² = (x² − 1)/x² : f′ &gt; 0 si |x| &gt; 1, f′ &lt; 0 sur ]−1 ; 0[ et ]0 ; 1[. Minimum local f(1) = 2, maximum local f(−1) = −2.</p><p>Limites : en 0⁺, f → +∞ ; en 0⁻, f → −∞ : asymptote verticale x = 0. Comme f(x) − x = 1/x → 0, la droite <span class=\"hl\">y = x</span> est asymptote oblique.</p>"),
        ("Exemple résolu 2 : primitives", "<p>3x² − 4x + 5 → <span class=\"hl\">x³ − 2x² + 5x</span> ; (2x + 1)⁴ → <span class=\"hl\">(2x + 1)⁵/10</span> ; cos 3x → <span class=\"hl\">sin 3x / 3</span> ; 2x/(x² + 1)² → <span class=\"hl\">−1/(x² + 1)</span>.</p>"),
        ("Exemple résolu 3 : primitive avec condition", "<p>f(x) = 3x² − 2x. F(x) = x³ − x² + C. Condition F(1) = 2 : 1 − 1 + C = 2, donc C = 2 et <span class=\"hl\">F(x) = x³ − x² + 2</span>.</p>"),
    ],
    methode=["Étude : suivre l’ordre domaine → parité → limites → dérivée → tableau → courbe.", "Asymptote oblique : calculer f(x) − (ax + b) et vérifier qu’il tend vers 0.", "Primitive : repérer la forme u′ × g(u), ajuster le coefficient, vérifier en dérivant.", "Condition F(x₀) = y₀ : déterminer C à la fin."],
    pieges=["Oublier la constante C.", "Se tromper de coefficient (ne pas diviser par a pour (ax + b)ⁿ).", "Oublier de préciser l’intervalle de validité d’une primitive (par exemple ]−1/2 ; +∞[ pour 1/(2x + 1)²).", "Tracer la courbe en traversant une asymptote verticale."],
    exercices=[
        ("Primitive de f(x) = 4x³ − x + 2 dont la courbe passe par (0 ; 1).", "<p>F(x) = x⁴ − x²/2 + 2x + C et F(0) = C = 1. <b>F(x) = x⁴ − x²/2 + 2x + 1</b>.</p>"),
        ("Étudier les variations de g(x) = x/(x² + 1).", "<p>D = ℝ, g impaire. g′(x) = (1 − x²)/(x² + 1)² : g croît sur [−1 ; 1] et décroît ailleurs. Maximum g(1) = 1/2, minimum g(−1) = −1/2. Comme g(x) → 0 en ±∞, <b>y = 0 est asymptote horizontale</b>.</p>"),
        ("Primitive de 1/(2x + 1)² sur ]−1/2 ; +∞[.", "<p>On cherche −1/(2(2x + 1)) : sa dérivée est (1/2)×2/(2x + 1)² = 1/(2x + 1)². <b>F(x) = −1/(2(2x + 1))</b>.</p>"),
    ])

# ---------- 11. Dénombrement ----------
def svg_pascal():
    s = svg_open(640, 290, "Triangle de Pascal", 21)
    rows = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1], [1, 6, 15, 20, 15, 6, 1]]
    for n, r in enumerate(rows):
        y = 34 + n * 38
        s += txt(30, y, f"n={n}", "#5b6785", "start", False).replace('<text', '<text font-size="15"')
        for k, v in enumerate(r):
            x = 320 + (k - n / 2) * 62
            col = "#c0392b" if (n, k) == (6, 2) else "#0e6655"
            s += f'<circle cx="{x}" cy="{y-7}" r="19" fill="#fcf3cf" stroke="{col}" stroke-width="2"/>' + txt(x, y, v, col)
    return s + "</svg>"

C11 = mk(11, slug="denombrement", titre="Dénombrement", ico="🎲", c1="#6c3483", c2="#c39bd3",
    retenir=[
        f"{hl('Principe multiplicatif')} : p choix successifs indépendants (n₁, …, n_p possibilités) donnent {hl('n₁ × … × n_p')} résultats.",
        f"{hl('Arrangements')} (ordre, sans répétition) : {hl('A_n^p = n!/(n − p)!')} ; {hl('Permutations')} : {hl('n!')}.",
        f"{hl('Combinaisons')} (sans ordre) : {hl('C(n ; p) = n!/(p!(n − p)!)')}, avec C(n ; p) = C(n ; n − p).",
        f"{hl('Pascal')} : C(n + 1 ; p + 1) = C(n ; p) + C(n ; p + 1). {hl('Binôme')} : (a + b)ⁿ = Σ C(n ; k) aⁿ⁻ᵏ bᵏ.",
        f"Avec <b>répétitions</b> autorisées et ordre : nᵖ listes de p éléments pris parmi n.",
    ],
    formules=[[dt("Nombre de parties de E (n éléments)"), hl("2ⁿ")], [dt("Arrangements"), hl("A_n^p = n(n − 1)…(n − p + 1)")], [dt("Combinaisons"), hl("C(n ; p) = A_n^p / p!")], [dt("Symétrie"), hl("C(n ; p) = C(n ; n − p)")], [dt("Somme"), hl("Σ C(n ; k) = 2ⁿ")], [dt("Anagrammes avec répétitions"), hl("n!/(n₁! n₂! …)")]],
    vocab=["<b>Factorielle</b> n! = 1 × 2 × … × n, avec 0! = 1.", "<b>Arrangement</b> : choix ordonné.", "<b>Combinaison</b> : choix non ordonné.", "<b>Tirage simultané</b> : combinaison ; <b>tirage successif sans remise</b> : arrangement ; <b>avec remise</b> : liste.", "<b>Coefficient binomial</b> C(n ; p)."],
    sections=[
        ("Principes de dénombrement", "<p>Pour dénombrer, on se demande : l’ordre compte-t-il ? les répétitions sont-elles permises ? Les cas disjoints s’additionnent, les choix successifs se multiplient. Le complémentaire aide pour « au moins un ».</p>"),
        ("Arrangements, permutations, combinaisons", "<p>Choisir p éléments parmi n : si l’ordre compte et sans répétition, A_n^p ; si l’ordre ne compte pas, C(n ; p). Ranger n éléments distincts : n!.</p>"),
        ("Triangle de Pascal et formule du binôme", "<p>Chaque nombre est la somme des deux nombres au-dessus de lui. La ligne n donne les coefficients de (a + b)ⁿ.</p>" + fig(svg_pascal(), "Triangle de Pascal : C(6 ; 2) = 15 est la somme de C(5 ; 1) = 5 et C(5 ; 2) = 10.")),
    ],
    exemples=[
        ("Exemple résolu 1 : formules de base", "<p>3 chemises et 4 pantalons : 3 × 4 = 12 tenues. Codes de 4 chiffres tous distincts : A₁₀⁴ = 10 × 9 × 8 × 7 = <span class=\"hl\">5040</span> ; avec répétitions : 10⁴ = 10 000. Choisir 2 parmi 6 : C(6 ; 2) = 15.</p>"),
        ("Exemple résolu 2 : « au moins un »", "<p>Comité de 3 personnes parmi 7 hommes et 5 femmes : C(12 ; 3) = 220 comités. Sans aucune femme : C(7 ; 3) = 35. Avec au moins une femme : 220 − 35 = <span class=\"hl\">185</span>.</p>"),
        ("Exemple résolu 3 : anagrammes et binôme", "<p>Anagrammes de SENEGAL (7 lettres dont deux E) : 7!/2! = <span class=\"hl\">2520</span>.</p><p>(x + 2)⁴ = x⁴ + 4×2x³ + 6×4x² + 4×8x + 16 = <span class=\"hl\">x⁴ + 8x³ + 24x² + 32x + 16</span>.</p>"),
    ],
    methode=["Identifier : ordre ? répétition ? simultané ?", "« Au moins un » : passer au complémentaire.", "Cas différents : additionner ; choix successifs : multiplier.", "Vérifier les petits cas ou les symétries."],
    pieges=["Confondre arrangement et combinaison.", "Oublier de diviser par les répétitions dans les anagrammes.", "Additionner au lieu de multiplier (ou inversement).", "Compter deux fois le même cas."],
    exercices=[
        ("De combien de façons peut-on aligner 6 personnes ? Avec deux personnes précises côte à côte ?", "<p>6! = <b>720</b>. Si A et B sont voisines : on les colle (2 ordres) et on place 5 « blocs » : 2 × 5! = <b>240</b>.</p>"),
        ("Une urne contient 10 boules dont 4 rouges. On tire 2 boules simultanément. Nombre de tirages, dont deux rouges ?", "<p>C(10 ; 2) = <b>45</b> tirages ; deux rouges : C(4 ; 2) = <b>6</b>.</p>"),
        ("Développer (1 + x)⁵ et en déduire Σ C(5 ; k).", "<p>(1 + x)⁵ = 1 + 5x + 10x² + 10x³ + 5x⁴ + x⁵. Avec x = 1 : la somme des coefficients vaut 2⁵ = <b>32</b>.</p>"),
    ])
