# -*- coding: utf-8 -*-
from .modele import hl, dt, fig
from .p1s1_maths_01 import _path

def _axes(ox, oy, w, h):
    return (f'<line x1="{ox-w}" y1="{oy}" x2="{ox+w}" y2="{oy}" stroke="#5b6785" stroke-width="1.5"/>'
            f'<line x1="{ox}" y1="{oy-h}" x2="{ox}" y2="{oy+30}" stroke="#5b6785" stroke-width="1.5"/>')

def svg_injective():
    s = '<svg viewBox="0 0 660 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Test de la droite horizontale" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="660" height="270" fill="#fff" rx="10"/>'
    ox, oy = 165, 215
    s += '<text x="165" y="30" text-anchor="middle" font-weight="700" fill="#1d2540">x ↦ x² sur ℝ</text>'
    s += _axes(ox, oy, 130, 170)
    s += f'<path d="{_path(lambda x: x*x, -1.95, 1.95, ox, oy, 60, 40)}" fill="none" stroke="#0e6655" stroke-width="3.5"/>'
    s += f'<line x1="{ox-130}" y1="{oy-40}" x2="{ox+130}" y2="{oy-40}" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 5"/>'
    for x in (-1, 1): s += f'<circle cx="{ox+60*x}" cy="{oy-40}" r="6" fill="#c0392b"/>'
    s += '<text x="165" y="258" text-anchor="middle" fill="#c0392b" font-weight="700">non injective</text>'
    ox2 = 495
    s += '<text x="495" y="30" text-anchor="middle" font-weight="700" fill="#1d2540">x ↦ x³ sur ℝ</text>'
    s += _axes(ox2, 150, 130, 110)
    s += f'<path d="{_path(lambda x: x**3, -1.45, 1.45, ox2, 150, 60, 30)}" fill="none" stroke="#0e6655" stroke-width="3.5"/>'
    s += f'<line x1="{ox2-130}" y1="120" x2="{ox2+130}" y2="120" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 5"/><circle cx="{ox2+60*1}" cy="120" r="6" fill="#c0392b"/>'
    s += '<text x="495" y="258" text-anchor="middle" fill="#0e6655" font-weight="700">bijective</text>'
    return s + "</svg>"

def svg_reciproque():
    s = '<svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Courbes de x² et racine de x symétriques par rapport à la droite y = x" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="320" fill="#fff" rx="10"/>'
    ox, oy, k = 120, 280, 62
    s += f'<line x1="{ox-20}" y1="{oy}" x2="620" y2="{oy}" stroke="#5b6785" stroke-width="1.5"/><line x1="{ox}" y1="{oy+15}" x2="{ox}" y2="20" stroke="#5b6785" stroke-width="1.5"/>'
    s += f'<line x1="{ox}" y1="{oy}" x2="{ox+k*4}" y2="{oy-k*4}" stroke="#7d3c98" stroke-width="2" stroke-dasharray="7 5"/>'
    s += f'<path d="{_path(lambda x: x*x, 0, 2.05, ox, oy, k, k)}" fill="none" stroke="#0e6655" stroke-width="3.5"/>'
    s += f'<path d="{_path(lambda x: x**0.5, 0, 4.0, ox, oy, k, k, 120)}" fill="none" stroke="#1b5fc4" stroke-width="3.5"/>'
    s += f'<circle cx="{ox+k}" cy="{oy-k}" r="6" fill="#c0392b"/><circle cx="{ox+k*2}" cy="{oy-k*4}" r="6" fill="#0e6655"/><circle cx="{ox+k*4}" cy="{oy-k*2}" r="6" fill="#1b5fc4"/>'
    s += f'<text x="{ox+k*2+14}" y="{oy-k*4+30}" fill="#0e6655" font-weight="700">f : (2 ; 4)</text><text x="{ox+k*4-8}" y="{oy-k*2-14}" text-anchor="end" fill="#1b5fc4" font-weight="700">f⁻¹ : (4 ; 2)</text>'
    s += f'<text x="{ox+k*4+8}" y="{oy-k*4-6}" fill="#7d3c98" font-weight="700">y = x</text>'
    s += '<text x="330" y="305" text-anchor="middle" fill="#5b6785" font-size="19">f(x) = x² sur [0 ; +∞[ et f⁻¹(x) = √x</text>'
    return s + "</svg>"

C = dict(
    slug="applications",
    niveau="Première S1",
    titre="Applications",
    ico="🔁", c1="#1b5fc4", c2="#5dade2",
    sous="Fiche leçon · Première S1 · Mathématiques · Chapitre 2",
    retenir=[
        f"Une application f : E → F associe à <b>chaque</b> élément x de E <b>un seul</b> élément f(x) de F, son {hl('image')}.",
        f"{hl('Injective')} : deux éléments distincts ont des images distinctes (f(x) = f(x′) ⇒ x = x′).",
        f"{hl('Surjective')} : tout élément de F a au moins un antécédent (f(E) = F).",
        f"{hl('Bijective')} = injective + surjective : tout y de F a <b>exactement un</b> antécédent ; on définit alors {hl('f⁻¹')}.",
        f"Composée : {hl('(g∘f)(x) = g(f(x))')}. En général g∘f ≠ f∘g.",
    ],
    formules=[
        [dt("Composée"), hl("(g∘f)(x) = g(f(x))") + " (on applique f d’abord)"],
        [dt("Image directe de A ⊂ E"), hl("f(A) = {f(x) ; x ∈ A}")],
        [dt("Image réciproque de B ⊂ F"), hl("f⁻¹(B) = {x ∈ E ; f(x) ∈ B}")],
        [dt("Bijection réciproque"), hl("f(x) = y ⇔ x = f⁻¹(y)")],
        [dt("Composées avec f⁻¹"), hl("f⁻¹∘f = id_E") + " et " + hl("f∘f⁻¹ = id_F")],
        [dt("Réciproque d’une composée"), hl("(g∘f)⁻¹ = f⁻¹∘g⁻¹")],
    ],
    vocab=[
        "<b>Ensemble de départ</b> E et <b>ensemble d’arrivée</b> F.",
        "<b>Image</b> de x : f(x). <b>Antécédent</b> de y : tout x tel que f(x) = y.",
        "<b>Application identité</b> id_E : x ↦ x.",
        "<b>Restriction</b> de f à A ⊂ E : f considérée seulement sur A.",
        "<b>Bijection réciproque</b> f⁻¹ : F → E, qui « défait » f.",
    ],
    sections=[
        ("Définition et vocabulaire",
         "<p>Une application f de E vers F (notée f : E → F) associe à tout x de E <b>exactement un</b> f(x) de F. Deux applications sont égales si elles ont le même ensemble de départ, le même ensemble d’arrivée et les mêmes images.</p>"
         "<p>Attention : « x ↦ 1/x » n’est pas une application de ℝ dans ℝ (0 n’a pas d’image), mais c’en est une de ℝ* dans ℝ.</p>"),
        ("Injection, surjection, bijection",
         "<p>Pour <b>montrer l’injectivité</b> : on suppose f(x) = f(x′) et on démontre x = x′. Pour la <b>surjectivité</b> : pour y quelconque de F, on résout f(x) = y d’inconnue x et on vérifie que la solution est dans E. Pour <b>réfuter</b>, un seul contre-exemple suffit.</p>"
         + fig(svg_injective(), "Test graphique : une droite horizontale coupe la courbe d’une application injective au plus une fois.") +
         "<p>En changeant l’ensemble de départ ou d’arrivée, on peut rendre bijective une application qui ne l’est pas.</p>"),
        ("Composition d’applications",
         "<p>Si f : E → F et g : F → G, alors g∘f : E → G, x ↦ g(f(x)). La composition est <b>associative</b> : h∘(g∘f) = (h∘g)∘f, mais <b>pas commutative</b>.</p>"
         "<ul><li>Si f et g sont injectives, g∘f est injective.</li><li>Si f et g sont surjectives, g∘f est surjective.</li><li>Si f et g sont bijectives, g∘f est bijective et (g∘f)⁻¹ = f⁻¹∘g⁻¹.</li></ul>"),
        ("Bijection réciproque",
         "<p>Si f : E → F est bijective, f⁻¹ : F → E associe à y son unique antécédent. Pour la trouver : on écrit y = f(x), on résout en x, et on lit x = f⁻¹(y).</p>"
         + fig(svg_reciproque(), "Dans un repère orthonormé, les courbes de f et de f⁻¹ sont symétriques par rapport à la droite y = x.")),
        ("Images directe et réciproque",
         "<p>f(A) est l’ensemble des images des éléments de A ; f⁻¹(B) est l’ensemble des x dont l’image est dans B. Notation : f⁻¹(B) existe même si f n’est pas bijective.</p>"),
    ],
    exemples=[
        ("Exemple résolu 1 : injective ? surjective ?",
         "<p><b>f : ℝ → ℝ, f(x) = x².</b> f(2) = f(−2) = 4 avec 2 ≠ −2 : f n’est pas injective. Et −1 n’a pas d’antécédent (x² ≥ 0) : f n’est pas surjective.</p>"
         "<p>Restreinte à [0 ; +∞[ vers [0 ; +∞[, f est bijective et <span class=\"hl\">f⁻¹(y) = √y</span>.</p>"
         "<p><b>g : ℝ → ℝ, g(x) = 2x + 3.</b> Si 2x + 3 = 2x′ + 3 alors x = x′ : injective. Pour y donné, 2x + 3 = y ⇔ x = (y − 3)/2 ∈ ℝ : surjective. Donc bijective, <span class=\"hl\">g⁻¹(y) = (y − 3)/2</span>.</p>"),
        ("Exemple résolu 2 : calculer une bijection réciproque",
         "<p>f : ℝ∖{2} → ℝ∖{1}, f(x) = (x + 1)/(x − 2).</p>"
         "<p>y = (x + 1)/(x − 2) ⇔ y(x − 2) = x + 1 ⇔ x(y − 1) = 2y + 1 ⇔ x = (2y + 1)/(y − 1) (y ≠ 1). Tout y ≠ 1 a donc un unique antécédent, et il est différent de 2 (sinon 2y + 1 = 2y − 2, impossible). Donc f est bijective et <span class=\"hl\">f⁻¹(y) = (2y + 1)/(y − 1)</span>.</p>"
         "<p>Contrôle : f(3) = 4 et f⁻¹(4) = 9/3 = 3.</p>"),
        ("Exemple résolu 3 : composées et images",
         "<p>f(x) = x + 1, g(x) = x². Alors <span class=\"hl\">(g∘f)(x) = (x + 1)²</span> et <span class=\"hl\">(f∘g)(x) = x² + 1</span> : g∘f ≠ f∘g (en x = 1 : 4 contre 2).</p>"
         "<p>Pour h(x) = x² et A = [−1 ; 2] : h(A) = [0 ; 4]. Pour B = [1 ; 4] : h⁻¹(B) = [−2 ; −1] ∪ [1 ; 2].</p>"),
    ],
    methode=[
        "Injectivité : partir de f(x) = f(x′), arriver à x = x′. Sinon, trouver deux éléments distincts de même image.",
        "Surjectivité : fixer y dans F, résoudre f(x) = y, contrôler que x est dans E.",
        "Bijection et réciproque : résoudre y = f(x) en x ; l’unicité de la solution prouve la bijectivité.",
        "Composée g∘f : remplacer x par f(x) dans g. Vérifier que l’image de f est dans l’ensemble de départ de g.",
    ],
    pieges=[
        "Confondre l’<b>ordre</b> : g∘f signifie « f d’abord, puis g ».",
        "Oublier de préciser les <b>ensembles</b> de départ et d’arrivée : la même formule peut être bijective ou non selon eux.",
        "Écrire f⁻¹(x) = 1/f(x) : f⁻¹ n’est <b>pas</b> l’inverse 1/f.",
        "Utiliser f⁻¹ alors que f n’est pas bijective (l’image réciproque d’un ensemble, elle, existe toujours).",
    ],
    exercices=[
        ("f : ℝ → ℝ, f(x) = x² − 2x. f est-elle injective ? surjective ? Donner un intervalle où elle est bijective vers son image.",
         "<p>f(0) = f(2) = 0 : non injective. f(x) = (x − 1)² − 1 ≥ −1 : non surjective (−5 n’a pas d’antécédent).</p><p>Sur [1 ; +∞[ vers [−1 ; +∞[, f est bijective : (x − 1)² = y + 1 avec x − 1 ≥ 0 donne <b>f⁻¹(y) = 1 + √(y + 1)</b>.</p>"),
        ("g(x) = 3x − 1 et h(x) = x². Calculer g∘h et h∘g, puis résoudre (g∘h)(x) = (h∘g)(x).",
         "<p>(g∘h)(x) = 3x² − 1 ; (h∘g)(x) = (3x − 1)² = 9x² − 6x + 1.</p><p>Égalité : 3x² − 1 = 9x² − 6x + 1 ⇔ 6x² − 6x + 2 = 0 ⇔ 3x² − 3x + 1 = 0. Δ = 9 − 12 = −3 &lt; 0 : <b>aucune solution</b>.</p>"),
        ("Montrer que f : ℝ∖{−1} → ℝ∖{3}, f(x) = 3x/(x + 1) est bijective et déterminer f⁻¹.",
         "<p>y = 3x/(x + 1) ⇔ y(x + 1) = 3x ⇔ x(y − 3) = −y ⇔ x = y/(3 − y), pour y ≠ 3. Cet x n’est jamais −1 (y = −(3 − y) donnerait 0 = −3).</p><p>Donc f est bijective et <b>f⁻¹(y) = y/(3 − y)</b>. Contrôle : f(1) = 3/2 et f⁻¹(3/2) = 1,5/1,5 = 1.</p>"),
    ],
    source="Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme officiel de ta série.",
)
