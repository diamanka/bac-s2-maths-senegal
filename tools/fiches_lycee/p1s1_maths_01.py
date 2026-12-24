# -*- coding: utf-8 -*-
from .modele import hl, dt, fig

def _path(f, x0, x1, ox, oy, sx, sy, n=80):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f"{ox + sx * x:.1f},{oy - sy * f(x):.1f}")
    return "M" + " L".join(pts)

def svg_trinome():
    s = '<svg viewBox="0 0 660 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Les trois positions d\'une parabole selon le signe de delta" font-family="Spectral, system-ui, sans-serif" font-size="24"><rect width="660" height="260" fill="#fff" rx="10"/>'
    cas = [("Δ > 0", "x² − 1", lambda x: x * x - 1, "2 racines"), ("Δ = 0", "x²", lambda x: x * x, "1 racine double"), ("Δ < 0", "x² + 1", lambda x: x * x + 1, "aucune racine")]
    for k, (t, e, f, r) in enumerate(cas):
        ox = 110 + 220 * k; oy = 160
        s += f'<text x="{ox}" y="32" text-anchor="middle" font-weight="700" fill="#1d2540">{t}</text>'
        s += f'<line x1="{ox-100}" y1="{oy}" x2="{ox+100}" y2="{oy}" stroke="#5b6785" stroke-width="1.5"/><line x1="{ox}" y1="{oy-105}" x2="{ox}" y2="{oy+30}" stroke="#5b6785" stroke-width="1.5"/>'
        s += f'<path d="{_path(f, -1.55, 1.55, ox, oy, 55, 36)}" fill="none" stroke="#0e6655" stroke-width="3.5"/>'
        if k == 0:
            for x in (-1, 1): s += f'<circle cx="{ox+55*x}" cy="{oy}" r="6" fill="#c0392b"/>'
        if k == 1: s += f'<circle cx="{ox}" cy="{oy}" r="6" fill="#c0392b"/>'
        s += f'<text x="{ox}" y="212" text-anchor="middle" fill="#1d2540">{e}</text><text x="{ox}" y="244" text-anchor="middle" fill="#c0392b" font-weight="700">{r}</text>'
    return s + "</svg>"

def svg_cubique():
    f = lambda x: 2 * x ** 3 - 3 * x ** 2 - 11 * x + 6
    ox, oy, sx, sy = 190, 165, 62, 4.2
    s = '<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Courbe de P(x) = 2x³ − 3x² − 11x + 6 coupant l\'axe aux abscisses −2, 1/2 et 3" font-family="Spectral, system-ui, sans-serif" font-size="24"><rect width="640" height="300" fill="#fff" rx="10"/>'
    s += '<text x="320" y="30" text-anchor="middle" font-weight="700" fill="#1d2540">P(x) = (x − 3)(2x − 1)(x + 2)</text>'
    s += f'<line x1="20" y1="{oy}" x2="620" y2="{oy}" stroke="#5b6785" stroke-width="1.5"/><line x1="{ox}" y1="50" x2="{ox}" y2="290" stroke="#5b6785" stroke-width="1.5"/>'
    s += f'<path d="{_path(f, -2.5, 3.5, ox, oy, sx, sy, 160)}" fill="none" stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/>'
    for x, lab, dy in ((-2, "−2", 30), (0.5, "0,5", 32), (3, "3", 30)):
        s += f'<circle cx="{ox+sx*x:.1f}" cy="{oy}" r="6.5" fill="#c0392b"/><text x="{ox+sx*x:.1f}" y="{oy+dy}" text-anchor="middle" fill="#c0392b" font-weight="700">{lab}</text>'
    s += '<text x="560" y="100" text-anchor="middle" fill="#0e6655" font-weight="700">P &gt; 0</text><text x="85" y="250" text-anchor="middle" fill="#0e6655" font-weight="700">P &lt; 0</text>'
    return s + "</svg>"

C = dict(
    slug="polynomes-equations-inequations-systemes",
    niveau="Première S1",
    titre="Polynômes, équations, inéquations et systèmes",
    ico="🧮", c1="#0e6655", c2="#48c9b0",
    sous="Fiche leçon · Première S1 · Mathématiques · Chapitre 1",
    retenir=[
        f"Un polynôme P est divisible par {hl('(x − a)')} si et seulement si {hl('P(a) = 0')} : a est alors une <b>racine</b>.",
        f"Trinôme {hl('ax² + bx + c')} (a ≠ 0) : {hl('Δ = b² − 4ac')}. Si Δ &gt; 0 : {hl('x = (−b ± √Δ) / 2a')} ; si Δ = 0 : {hl('x = −b / 2a')} ; si Δ &lt; 0 : pas de racine réelle.",
        f"Somme et produit des racines : {hl('S = −b/a')} et {hl('P = c/a')}.",
        f"Signe du trinôme : {hl('signe de a')} à l’extérieur des racines, {hl('signe de −a')} entre les racines.",
        "Un système linéaire se résout par <b>substitution</b>, <b>combinaison</b> ou <b>pivot de Gauss</b> ; toujours vérifier la solution dans chaque équation.",
    ],
    formules=[
        [dt("Forme canonique"), hl("a[(x + b/2a)² − Δ/4a²]")],
        [dt("Discriminant"), hl("Δ = b² − 4ac") + " (ou Δ′ = b′² − ac avec b = 2b′)"],
        [dt("Racines"), hl("x₁,₂ = (−b ± √Δ) / 2a")],
        [dt("Factorisation"), hl("a(x − x₁)(x − x₂)") + " si Δ ≥ 0"],
        [dt("Somme / produit"), hl("x₁ + x₂ = −b/a") + " ; " + hl("x₁x₂ = c/a")],
        [dt("Deux nombres de somme S et de produit P"), "racines de " + hl("X² − SX + P = 0")],
    ],
    vocab=[
        "<b>Degré</b> d’un polynôme : plus grand exposant de x dont le coefficient est non nul.",
        "<b>Racine</b> (ou zéro) de P : réel a tel que P(a) = 0.",
        "<b>Discriminant</b> : nombre Δ = b² − 4ac qui décide du nombre de racines.",
        "<b>Équation bicarrée</b> : ax⁴ + bx² + c = 0 ; on pose X = x².",
        "<b>Système linéaire</b> : plusieurs équations du premier degré en plusieurs inconnues.",
    ],
    sections=[
        ("Polynômes : racines et factorisation",
         "<p>Soit P(x) = aₙxⁿ + … + a₁x + a₀ avec aₙ ≠ 0 ; n est son <b>degré</b>. Si <b>P(a) = 0</b>, on peut écrire <b>P(x) = (x − a)Q(x)</b>, où Q est un polynôme de degré n − 1. On obtient Q par la <b>division euclidienne</b> ou par le <b>schéma de Horner</b>.</p>"
         "<p><b>Horner</b> pour diviser par (x − a) : on recopie le premier coefficient, puis chaque nouveau coefficient est <i>(coefficient de P) + a × (résultat précédent)</i>. Le dernier résultat est le reste (il vaut 0 si a est racine).</p>"
         + fig(svg_cubique(), "Les trois racines de P sont les abscisses des points où la courbe coupe l’axe horizontal.") +
         "<p>Un polynôme de degré n a <b>au plus n racines</b> réelles.</p>"),
        ("Le trinôme du second degré",
         "<p>Pour ax² + bx + c avec a ≠ 0, on calcule Δ = b² − 4ac. La <b>forme canonique</b> a[(x + b/2a)² − Δ/4a²] explique la formule des racines : elle montre que l’équation équivaut à (x + b/2a)² = Δ/4a².</p>"
         + fig(svg_trinome(), "Position de la parabole par rapport à l’axe des abscisses selon le signe de Δ (cas a &gt; 0).") +
         "<h3>Signe du trinôme</h3>"
         "<ul><li>Δ &gt; 0 : ax² + bx + c a le signe de <b>a</b> à l’extérieur des racines, le signe de <b>−a</b> entre les racines.</li>"
         "<li>Δ = 0 : signe de a partout, sauf en la racine double où il s’annule.</li>"
         "<li>Δ &lt; 0 : signe de a pour tout x réel.</li></ul>"
         "<h3>Somme et produit</h3>"
         "<p>Si x₁ et x₂ sont les racines : x₁ + x₂ = −b/a et x₁x₂ = c/a. Réciproquement, deux nombres de somme S et de produit P sont les racines de X² − SX + P = 0 (si elle en a).</p>"),
        ("Équations et inéquations ramenées au second degré",
         "<ul><li><b>Bicarrée</b> ax⁴ + bx² + c = 0 : poser X = x² (avec X ≥ 0), résoudre en X, puis revenir à x = ±√X.</li>"
         "<li><b>Irrationnelle</b> √(f(x)) = g(x) : exiger d’abord f(x) ≥ 0 et g(x) ≥ 0, puis élever au carré et <b>vérifier</b> les solutions trouvées.</li>"
         "<li><b>Quotient</b> : on se ramène à un seul quotient (A/B ≥ 0), on étudie le signe de A et de B dans un tableau, et on exclut les valeurs qui annulent B.</li></ul>"),
        ("Systèmes d’équations",
         "<ul><li><b>Substitution</b> : on exprime une inconnue avec une équation et on la remplace dans l’autre.</li>"
         "<li><b>Combinaison</b> : on multiplie les équations pour éliminer une inconnue par addition.</li>"
         "<li><b>Pivot de Gauss</b> (3 inconnues) : on élimine x, puis y, pour obtenir un système « en escalier » qu’on remonte.</li>"
         "<li><b>Système somme-produit</b> : x + y = S et xy = P ⇒ x et y sont les racines de X² − SX + P = 0.</li></ul>"),
    ],
    exemples=[
        ("Exemple résolu 1 : factoriser un polynôme de degré 3",
         "<p>P(x) = 2x³ − 3x² − 11x + 6. On teste : P(3) = 54 − 27 − 33 + 6 = 0, donc 3 est racine.</p>"
         "<p>Horner avec a = 3 sur les coefficients 2, −3, −11, 6 : 2 ; −3 + 3×2 = 3 ; −11 + 3×3 = −2 ; 6 + 3×(−2) = 0. Donc <span class=\"hl\">P(x) = (x − 3)(2x² + 3x − 2)</span>.</p>"
         "<p>Pour 2x² + 3x − 2 : Δ = 9 + 16 = 25, racines (−3 ± 5)/4, soit 1/2 et −2. Ainsi <span class=\"hl\">P(x) = (x − 3)(2x − 1)(x + 2)</span> et les solutions de P(x) = 0 sont −2, 1/2 et 3.</p>"
         "<p>Signe de P (coefficient dominant positif) : P(x) &gt; 0 sur ]−2 ; 1/2[ et sur ]3 ; +∞[ ; P(x) &lt; 0 ailleurs (hors racines). Contrôle : P(0) = 6 &gt; 0 et 0 ∈ ]−2 ; 1/2[.</p>"),
        ("Exemple résolu 2 : un trinôme avec paramètre",
         "<p>Pour quelles valeurs de m l’équation x² − 2mx + m + 2 = 0 a-t-elle deux racines distinctes ?</p>"
         "<p>Ici b = −2m, donc b′ = −m et <span class=\"hl\">Δ′ = m² − (m + 2) = m² − m − 2 = (m − 2)(m + 1)</span>. Il faut Δ′ &gt; 0 : <span class=\"hl\">m &lt; −1 ou m &gt; 2</span>.</p>"
         "<p>Pour que ces deux racines soient de plus <b>positives</b> : S = 2m &gt; 0 et P = m + 2 &gt; 0, ce qui avec Δ′ &gt; 0 donne <span class=\"hl\">m &gt; 2</span>.</p>"),
        ("Exemple résolu 3 : équation bicarrée et inéquation quotient",
         "<p><b>x⁴ − 5x² + 4 = 0.</b> Avec X = x² : X² − 5X + 4 = 0, soit X = 1 ou X = 4. Donc x = ±1 ou x = ±2 : S = {−2 ; −1 ; 1 ; 2}.</p>"
         "<p><b>(2x − 1)/(x + 3) ≤ 1.</b> On a (2x − 1)/(x + 3) − 1 = (x − 4)/(x + 3) ≤ 0, avec x ≠ −3. Le quotient est négatif ou nul pour −3 &lt; x ≤ 4 : <span class=\"hl\">S = ]−3 ; 4]</span>.</p>"),
        ("Exemple résolu 4 : deux systèmes",
         "<p><b>2x + 3y = 7 et 5x − 2y = 8.</b> On multiplie la première par 2 et la seconde par 3 : 4x + 6y = 14 et 15x − 6y = 24. En additionnant : 19x = 38, donc x = 2, puis y = 1. Vérification : 4 + 3 = 7 et 10 − 2 = 8. <span class=\"hl\">S = {(2 ; 1)}</span>.</p>"
         "<p><b>x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2.</b> En ajoutant les équations 2 et 3 : 3x + y = 5. En ajoutant les équations 1 et 3 : 2x + 3y = 8. De y = 5 − 3x : 2x + 15 − 9x = 8, donc x = 1, y = 2, puis z = 6 − 1 − 2 = 3. Vérification dans l’équation 2 : 2 − 2 + 3 = 3. <span class=\"hl\">S = {(1 ; 2 ; 3)}</span>.</p>"),
    ],
    methode=[
        "Un polynôme de degré 3 : chercher une <b>racine évidente</b> (essayer 0, ±1, ±2, ±1/2…), puis diviser par (x − a) et traiter le quotient.",
        "Un trinôme : calculer Δ, conclure sur le nombre de racines, factoriser, dresser le tableau de signes.",
        "Une inéquation : tout ramener d’un seul côté de 0, factoriser, puis tableau de signes ; écrire l’ensemble solution en intervalles.",
        "Une équation irrationnelle : conditions d’existence, carré, puis <b>vérification</b>.",
        "Un système : choisir la méthode la plus courte, puis <b>vérifier</b> dans toutes les équations.",
    ],
    pieges=[
        "Oublier de <b>vérifier</b> les solutions d’une équation irrationnelle (le carré en crée de fausses).",
        "Se tromper de signe en passant de Δ à b′ : <span class=\"hl\">Δ′ = b′² − ac</span> avec b = 2b′.",
        "Écrire « solution » pour une valeur qui annule le dénominateur.",
        "Multiplier une inéquation par une expression dont le signe est inconnu.",
        "Oublier que X = x² impose <span class=\"hl\">X ≥ 0</span> dans une équation bicarrée.",
    ],
    exercices=[
        ("Résoudre dans ℝ : x³ − x² − 4x + 4 = 0.",
         "<p>x³ − x² − 4x + 4 = x²(x − 1) − 4(x − 1) = (x − 1)(x² − 4) = (x − 1)(x − 2)(x + 2).</p><p><b>S = {−2 ; 1 ; 2}</b>.</p>"),
        ("Résoudre dans ℝ : 3x² − x − 2 ≤ 0.",
         "<p>Δ = 1 + 24 = 25, racines (1 ± 5)/6, soit 1 et −2/3. Le coefficient 3 est positif : le trinôme est négatif entre les racines.</p><p><b>S = [−2/3 ; 1]</b>.</p>"),
        ("Résoudre dans ℝ² : x − y = 1 et x² + y² = 13.",
         "<p>x = y + 1, donc (y + 1)² + y² = 13, soit 2y² + 2y − 12 = 0, ou y² + y − 6 = 0. Δ = 25 : y = 2 ou y = −3.</p><p>Si y = 2, x = 3 ; si y = −3, x = −2.</p><p><b>S = {(3 ; 2), (−2 ; −3)}</b>. Vérification : 9 + 4 = 13 et 4 + 9 = 13.</p>"),
    ],
    source="Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme officiel de ta série.",
)
