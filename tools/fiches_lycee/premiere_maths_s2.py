# -*- coding: utf-8 -*-
"""Parcours spécifique Première S2, 13 adresses historiques préservées."""
from copy import deepcopy
from math import sqrt
from .modele import table, fig, svg_open, txt, pt, axes, courbe, hl, dt
# Données historiques figées, indépendantes des évolutions S1.
MATHS_S2 = [{'slug': 'polynomes-equations-inequations-systemes',
  'niveau': 'Première S1',
  'titre': 'Polynômes, équations, inéquations et systèmes',
  'ico': '🧮',
  'c1': '#0e6655',
  'c2': '#48c9b0',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 1',
  'retenir': ['Un polynôme P est divisible par <span class="hl">(x − a)</span> si et seulement si <span '
              'class="hl">P(a) = 0</span> : a est alors une <b>racine</b>.',
              'Trinôme <span class="hl">ax² + bx + c</span> (a ≠ 0) : <span class="hl">Δ = b² − 4ac</span>. Si Δ &gt; '
              '0 : <span class="hl">x = (−b ± √Δ) / 2a</span> ; si Δ = 0 : <span class="hl">x = −b / 2a</span> ; si Δ '
              '&lt; 0 : pas de racine réelle.',
              'Somme et produit des racines : <span class="hl">S = −b/a</span> et <span class="hl">P = c/a</span>.',
              'Signe du trinôme : <span class="hl">signe de a</span> à l’extérieur des racines, <span class="hl">signe '
              'de −a</span> entre les racines.',
              'Un système linéaire se résout par <b>substitution</b>, <b>combinaison</b> ou <b>pivot de Gauss</b> ; '
              'toujours vérifier la solution dans chaque équation.'],
  'formules': [['<span class="dt">Forme canonique</span>', '<span class="hl">a[(x + b/2a)² − Δ/4a²]</span>'],
               ['<span class="dt">Discriminant</span>',
                '<span class="hl">Δ = b² − 4ac</span> (ou Δ′ = b′² − ac avec b = 2b′)'],
               ['<span class="dt">Racines</span>', '<span class="hl">x₁,₂ = (−b ± √Δ) / 2a</span>'],
               ['<span class="dt">Factorisation</span>', '<span class="hl">a(x − x₁)(x − x₂)</span> si Δ ≥ 0'],
               ['<span class="dt">Somme / produit</span>',
                '<span class="hl">x₁ + x₂ = −b/a</span> ; <span class="hl">x₁x₂ = c/a</span>'],
               ['<span class="dt">Deux nombres de somme S et de produit P</span>',
                'racines de <span class="hl">X² − SX + P = 0</span>']],
  'vocab': ['<b>Degré</b> d’un polynôme : plus grand exposant de x dont le coefficient est non nul.',
            '<b>Racine</b> (ou zéro) de P : réel a tel que P(a) = 0.',
            '<b>Discriminant</b> : nombre Δ = b² − 4ac qui décide du nombre de racines.',
            '<b>Équation bicarrée</b> : ax⁴ + bx² + c = 0 ; on pose X = x².',
            '<b>Système linéaire</b> : plusieurs équations du premier degré en plusieurs inconnues.'],
  'sections': [('Polynômes : racines et factorisation',
                '<p>Soit P(x) = aₙxⁿ + … + a₁x + a₀ avec aₙ ≠ 0 ; n est son <b>degré</b>. Si <b>P(a) = 0</b>, on peut '
                'écrire <b>P(x) = (x − a)Q(x)</b>, où Q est un polynôme de degré n − 1. On obtient Q par la '
                '<b>division euclidienne</b> ou par le <b>schéma de Horner</b>.</p><p><b>Horner</b> pour diviser par '
                '(x − a) : on recopie le premier coefficient, puis chaque nouveau coefficient est <i>(coefficient de '
                'P) + a × (résultat précédent)</i>. Le dernier résultat est le reste (il vaut 0 si a est '
                'racine).</p><div class="fig"><svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" role="img" '
                'aria-label="Courbe de P(x) = 2x³ − 3x² − 11x + 6 coupant l\'axe aux abscisses −2, 1/2 et 3" '
                'font-family="Spectral, system-ui, sans-serif" font-size="24"><rect width="640" height="300" '
                'fill="#fff" rx="10"/><text x="320" y="30" text-anchor="middle" font-weight="700" fill="#1d2540">P(x) '
                '= (x − 3)(2x − 1)(x + 2)</text><line x1="20" y1="165" x2="620" y2="165" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="190" y1="50" x2="190" y2="290" stroke="#5b6785" '
                'stroke-width="1.5"/><path d="M35.0,234.3 L37.3,227.9 L39.7,221.6 L42.0,215.6 L44.3,209.8 L46.6,204.2 '
                'L49.0,198.8 L51.3,193.6 L53.6,188.6 L55.9,183.8 L58.2,179.1 L60.6,174.7 L62.9,170.4 L65.2,166.3 '
                'L67.5,162.4 L69.9,158.7 L72.2,155.1 L74.5,151.7 L76.9,148.5 L79.2,145.5 L81.5,142.6 L83.8,139.8 '
                'L86.1,137.2 L88.5,134.8 L90.8,132.5 L93.1,130.4 L95.5,128.4 L97.8,126.6 L100.1,124.9 L102.4,123.4 '
                'L104.8,121.9 L107.1,120.6 L109.4,119.5 L111.7,118.5 L114.0,117.6 L116.4,116.8 L118.7,116.1 '
                'L121.0,115.6 L123.4,115.1 L125.7,114.8 L128.0,114.6 L130.3,114.5 L132.7,114.5 L135.0,114.6 '
                'L137.3,114.8 L139.6,115.1 L141.9,115.5 L144.3,116.0 L146.6,116.5 L148.9,117.2 L151.2,117.9 '
                'L153.6,118.7 L155.9,119.6 L158.2,120.6 L160.5,121.6 L162.9,122.7 L165.2,123.9 L167.5,125.1 '
                'L169.8,126.4 L172.2,127.8 L174.5,129.2 L176.8,130.6 L179.2,132.1 L181.5,133.7 L183.8,135.3 '
                'L186.1,137.0 L188.5,138.7 L190.8,140.4 L193.1,142.1 L195.4,143.9 L197.8,145.8 L200.1,147.6 '
                'L202.4,149.5 L204.7,151.4 L207.0,153.3 L209.4,155.2 L211.7,157.2 L214.0,159.1 L216.3,161.1 '
                'L218.7,163.0 L221.0,165.0 L223.3,167.0 L225.7,168.9 L228.0,170.9 L230.3,172.8 L232.6,174.8 '
                'L234.9,176.7 L237.3,178.6 L239.6,180.5 L241.9,182.4 L244.2,184.2 L246.6,186.1 L248.9,187.9 '
                'L251.2,189.6 L253.6,191.3 L255.9,193.0 L258.2,194.7 L260.5,196.3 L262.9,197.9 L265.2,199.4 '
                'L267.5,200.8 L269.8,202.2 L272.1,203.6 L274.5,204.9 L276.8,206.1 L279.1,207.3 L281.4,208.4 '
                'L283.8,209.4 L286.1,210.4 L288.4,211.3 L290.8,212.1 L293.1,212.8 L295.4,213.5 L297.7,214.0 '
                'L300.1,214.5 L302.4,214.9 L304.7,215.2 L307.0,215.4 L309.4,215.5 L311.7,215.5 L314.0,215.4 '
                'L316.3,215.2 L318.6,214.9 L321.0,214.4 L323.3,213.9 L325.6,213.2 L327.9,212.4 L330.3,211.5 '
                'L332.6,210.5 L334.9,209.4 L337.2,208.1 L339.6,206.6 L341.9,205.1 L344.2,203.4 L346.6,201.6 '
                'L348.9,199.6 L351.2,197.5 L353.5,195.2 L355.9,192.8 L358.2,190.2 L360.5,187.4 L362.8,184.5 '
                'L365.1,181.5 L367.5,178.3 L369.8,174.9 L372.1,171.3 L374.4,167.6 L376.8,163.7 L379.1,159.6 '
                'L381.4,155.3 L383.8,150.9 L386.1,146.2 L388.4,141.4 L390.7,136.4 L393.1,131.2 L395.4,125.8 '
                'L397.7,120.2 L400.0,114.4 L402.4,108.4 L404.7,102.1 L407.0,95.7" fill="none" stroke="#0e6655" '
                'stroke-width="3.5" stroke-linejoin="round"/><circle cx="66.0" cy="165" r="6.5" fill="#c0392b"/><text '
                'x="66.0" y="195" text-anchor="middle" fill="#c0392b" font-weight="700">−2</text><circle cx="221.0" '
                'cy="165" r="6.5" fill="#c0392b"/><text x="221.0" y="197" text-anchor="middle" fill="#c0392b" '
                'font-weight="700">0,5</text><circle cx="376.0" cy="165" r="6.5" fill="#c0392b"/><text x="376.0" '
                'y="195" text-anchor="middle" fill="#c0392b" font-weight="700">3</text><text x="560" y="100" '
                'text-anchor="middle" fill="#0e6655" font-weight="700">P &gt; 0</text><text x="85" y="250" '
                'text-anchor="middle" fill="#0e6655" font-weight="700">P &lt; 0</text></svg><p class="cap">Les trois '
                'racines de P sont les abscisses des points où la courbe coupe l’axe horizontal.</p></div><p>Un '
                'polynôme de degré n a <b>au plus n racines</b> réelles.</p>'),
               ('Le trinôme du second degré',
                '<p>Pour ax² + bx + c avec a ≠ 0, on calcule Δ = b² − 4ac. La <b>forme canonique</b> a[(x + b/2a)² − '
                'Δ/4a²] explique la formule des racines : elle montre que l’équation équivaut à (x + b/2a)² = '
                'Δ/4a².</p><div class="fig"><svg viewBox="0 0 660 260" xmlns="http://www.w3.org/2000/svg" role="img" '
                'aria-label="Les trois positions d\'une parabole selon le signe de delta" font-family="Spectral, '
                'system-ui, sans-serif" font-size="24"><rect width="660" height="260" fill="#fff" rx="10"/><text '
                'x="110" y="32" text-anchor="middle" font-weight="700" fill="#1d2540">Δ > 0</text><line x1="10" '
                'y1="160" x2="210" y2="160" stroke="#5b6785" stroke-width="1.5"/><line x1="110" y1="55" x2="110" '
                'y2="190" stroke="#5b6785" stroke-width="1.5"/><path d="M24.8,109.5 L26.9,113.8 L29.0,117.9 '
                'L31.1,122.0 L33.3,125.9 L35.4,129.8 L37.5,133.5 L39.7,137.1 L41.8,140.6 L43.9,144.1 L46.1,147.3 '
                'L48.2,150.5 L50.3,153.6 L52.5,156.6 L54.6,159.5 L56.7,162.2 L58.8,164.9 L61.0,167.4 L63.1,169.8 '
                'L65.2,172.2 L67.4,174.4 L69.5,176.5 L71.6,178.5 L73.8,180.4 L75.9,182.2 L78.0,183.8 L80.2,185.4 '
                'L82.3,186.9 L84.4,188.2 L86.6,189.5 L88.7,190.6 L90.8,191.6 L92.9,192.5 L95.1,193.4 L97.2,194.1 '
                'L99.3,194.6 L101.5,195.1 L103.6,195.5 L105.7,195.8 L107.9,195.9 L110.0,196.0 L112.1,195.9 '
                'L114.3,195.8 L116.4,195.5 L118.5,195.1 L120.7,194.6 L122.8,194.1 L124.9,193.4 L127.1,192.5 '
                'L129.2,191.6 L131.3,190.6 L133.4,189.5 L135.6,188.2 L137.7,186.9 L139.8,185.4 L142.0,183.8 '
                'L144.1,182.2 L146.2,180.4 L148.4,178.5 L150.5,176.5 L152.6,174.4 L154.8,172.2 L156.9,169.8 '
                'L159.0,167.4 L161.2,164.9 L163.3,162.2 L165.4,159.5 L167.5,156.6 L169.7,153.6 L171.8,150.5 '
                'L173.9,147.3 L176.1,144.1 L178.2,140.6 L180.3,137.1 L182.5,133.5 L184.6,129.8 L186.7,125.9 '
                'L188.9,122.0 L191.0,117.9 L193.1,113.8 L195.2,109.5" fill="none" stroke="#0e6655" '
                'stroke-width="3.5"/><circle cx="55" cy="160" r="6" fill="#c0392b"/><circle cx="165" cy="160" r="6" '
                'fill="#c0392b"/><text x="110" y="212" text-anchor="middle" fill="#1d2540">x² − 1</text><text x="110" '
                'y="244" text-anchor="middle" fill="#c0392b" font-weight="700">2 racines</text><text x="330" y="32" '
                'text-anchor="middle" font-weight="700" fill="#1d2540">Δ = 0</text><line x1="230" y1="160" x2="430" '
                'y2="160" stroke="#5b6785" stroke-width="1.5"/><line x1="330" y1="55" x2="330" y2="190" '
                'stroke="#5b6785" stroke-width="1.5"/><path d="M244.8,73.5 L246.9,77.8 L249.0,81.9 L251.1,86.0 '
                'L253.3,89.9 L255.4,93.8 L257.5,97.5 L259.7,101.1 L261.8,104.6 L263.9,108.1 L266.1,111.3 L268.2,114.5 '
                'L270.3,117.6 L272.5,120.6 L274.6,123.5 L276.7,126.2 L278.9,128.9 L281.0,131.4 L283.1,133.8 '
                'L285.2,136.2 L287.4,138.4 L289.5,140.5 L291.6,142.5 L293.8,144.4 L295.9,146.2 L298.0,147.8 '
                'L300.2,149.4 L302.3,150.9 L304.4,152.2 L306.6,153.5 L308.7,154.6 L310.8,155.6 L312.9,156.5 '
                'L315.1,157.4 L317.2,158.1 L319.3,158.6 L321.5,159.1 L323.6,159.5 L325.7,159.8 L327.9,159.9 '
                'L330.0,160.0 L332.1,159.9 L334.3,159.8 L336.4,159.5 L338.5,159.1 L340.7,158.6 L342.8,158.1 '
                'L344.9,157.4 L347.1,156.5 L349.2,155.6 L351.3,154.6 L353.4,153.5 L355.6,152.2 L357.7,150.9 '
                'L359.8,149.4 L362.0,147.8 L364.1,146.2 L366.2,144.4 L368.4,142.5 L370.5,140.5 L372.6,138.4 '
                'L374.8,136.2 L376.9,133.8 L379.0,131.4 L381.1,128.9 L383.3,126.2 L385.4,123.5 L387.5,120.6 '
                'L389.7,117.6 L391.8,114.5 L393.9,111.3 L396.1,108.1 L398.2,104.6 L400.3,101.1 L402.5,97.5 L404.6,93.8 '
                'L406.7,89.9 L408.9,86.0 L411.0,81.9 L413.1,77.8 L415.2,73.5" fill="none" stroke="#0e6655" '
                'stroke-width="3.5"/><circle cx="330" cy="160" r="6" fill="#c0392b"/><text x="330" y="212" '
                'text-anchor="middle" fill="#1d2540">x²</text><text x="330" y="244" text-anchor="middle" '
                'fill="#c0392b" font-weight="700">1 racine double</text><text x="550" y="32" text-anchor="middle" '
                'font-weight="700" fill="#1d2540">Δ < 0</text><line x1="450" y1="160" x2="650" y2="160" '
                'stroke="#5b6785" stroke-width="1.5"/><line x1="550" y1="55" x2="550" y2="190" stroke="#5b6785" '
                'stroke-width="1.5"/><path d="M464.8,37.5 L466.9,41.8 L469.0,45.9 L471.1,50.0 L473.3,53.9 L475.4,57.8 '
                'L477.5,61.5 L479.7,65.1 L481.8,68.6 L483.9,72.1 L486.1,75.3 L488.2,78.5 L490.3,81.6 L492.5,84.6 '
                'L494.6,87.5 L496.7,90.2 L498.9,92.9 L501.0,95.4 L503.1,97.8 L505.2,100.2 L507.4,102.4 L509.5,104.5 '
                'L511.6,106.5 L513.8,108.4 L515.9,110.2 L518.0,111.8 L520.2,113.4 L522.3,114.9 L524.4,116.2 '
                'L526.6,117.5 L528.7,118.6 L530.8,119.6 L533.0,120.5 L535.1,121.4 L537.2,122.1 L539.3,122.6 '
                'L541.5,123.1 L543.6,123.5 L545.7,123.8 L547.9,123.9 L550.0,124.0 L552.1,123.9 L554.3,123.8 '
                'L556.4,123.5 L558.5,123.1 L560.7,122.6 L562.8,122.1 L564.9,121.4 L567.0,120.5 L569.2,119.6 '
                'L571.3,118.6 L573.4,117.5 L575.6,116.2 L577.7,114.9 L579.8,113.4 L582.0,111.8 L584.1,110.2 '
                'L586.2,108.4 L588.4,106.5 L590.5,104.5 L592.6,102.4 L594.8,100.2 L596.9,97.8 L599.0,95.4 L601.1,92.9 '
                'L603.3,90.2 L605.4,87.5 L607.5,84.6 L609.7,81.6 L611.8,78.5 L613.9,75.3 L616.1,72.1 L618.2,68.6 '
                'L620.3,65.1 L622.5,61.5 L624.6,57.8 L626.7,53.9 L628.9,50.0 L631.0,45.9 L633.1,41.8 L635.2,37.5" '
                'fill="none" stroke="#0e6655" stroke-width="3.5"/><text x="550" y="212" text-anchor="middle" '
                'fill="#1d2540">x² + 1</text><text x="550" y="244" text-anchor="middle" fill="#c0392b" '
                'font-weight="700">aucune racine</text></svg><p class="cap">Position de la parabole par rapport à '
                'l’axe des abscisses selon le signe de Δ (cas a &gt; 0).</p></div><h3>Signe du trinôme</h3><ul><li>Δ '
                '&gt; 0 : ax² + bx + c a le signe de <b>a</b> à l’extérieur des racines, le signe de <b>−a</b> entre '
                'les racines.</li><li>Δ = 0 : signe de a partout, sauf en la racine double où il s’annule.</li><li>Δ '
                '&lt; 0 : signe de a pour tout x réel.</li></ul><h3>Somme et produit</h3><p>Si x₁ et x₂ sont les '
                'racines : x₁ + x₂ = −b/a et x₁x₂ = c/a. Réciproquement, deux nombres de somme S et de produit P sont '
                'les racines de X² − SX + P = 0 (si elle en a).</p>'),
               ('Équations et inéquations ramenées au second degré',
                '<ul><li><b>Bicarrée</b> ax⁴ + bx² + c = 0 : poser X = x² (avec X ≥ 0), résoudre en X, puis revenir à '
                'x = ±√X.</li><li><b>Irrationnelle</b> √(f(x)) = g(x) : exiger d’abord f(x) ≥ 0 et g(x) ≥ 0, puis '
                'élever au carré et <b>vérifier</b> les solutions trouvées.</li><li><b>Quotient</b> : on se ramène à '
                'un seul quotient (A/B ≥ 0), on étudie le signe de A et de B dans un tableau, et on exclut les valeurs '
                'qui annulent B.</li></ul>'),
               ('Systèmes d’équations',
                '<ul><li><b>Substitution</b> : on exprime une inconnue avec une équation et on la remplace dans '
                'l’autre.</li><li><b>Combinaison</b> : on multiplie les équations pour éliminer une inconnue par '
                'addition.</li><li><b>Pivot de Gauss</b> (3 inconnues) : on élimine x, puis y, pour obtenir un système '
                '« en escalier » qu’on remonte.</li><li><b>Système somme-produit</b> : x + y = S et xy = P ⇒ x et y '
                'sont les racines de X² − SX + P = 0.</li></ul>')],
  'exemples': [('Exemple résolu 1 : factoriser un polynôme de degré 3',
                '<p>P(x) = 2x³ − 3x² − 11x + 6. On teste : P(3) = 54 − 27 − 33 + 6 = 0, donc 3 est '
                'racine.</p><p>Horner avec a = 3 sur les coefficients 2, −3, −11, 6 : 2 ; −3 + 3×2 = 3 ; −11 + 3×3 = '
                '−2 ; 6 + 3×(−2) = 0. Donc <span class="hl">P(x) = (x − 3)(2x² + 3x − 2)</span>.</p><p>Pour 2x² + 3x − '
                '2 : Δ = 9 + 16 = 25, racines (−3 ± 5)/4, soit 1/2 et −2. Ainsi <span class="hl">P(x) = (x − 3)(2x − '
                '1)(x + 2)</span> et les solutions de P(x) = 0 sont −2, 1/2 et 3.</p><p>Signe de P (coefficient '
                'dominant positif) : P(x) &gt; 0 sur ]−2 ; 1/2[ et sur ]3 ; +∞[ ; P(x) &lt; 0 ailleurs (hors racines). '
                'Contrôle : P(0) = 6 &gt; 0 et 0 ∈ ]−2 ; 1/2[.</p>'),
               ('Exemple résolu 2 : un trinôme avec paramètre',
                '<p>Pour quelles valeurs de m l’équation x² − 2mx + m + 2 = 0 a-t-elle deux racines distinctes '
                '?</p><p>Ici b = −2m, donc b′ = −m et <span class="hl">Δ′ = m² − (m + 2) = m² − m − 2 = (m − 2)(m + '
                '1)</span>. Il faut Δ′ &gt; 0 : <span class="hl">m &lt; −1 ou m &gt; 2</span>.</p><p>Pour que ces deux '
                'racines soient de plus <b>positives</b> : S = 2m &gt; 0 et P = m + 2 &gt; 0, ce qui avec Δ′ &gt; 0 '
                'donne <span class="hl">m &gt; 2</span>.</p>'),
               ('Exemple résolu 3 : équation bicarrée et inéquation quotient',
                '<p><b>x⁴ − 5x² + 4 = 0.</b> Avec X = x² : X² − 5X + 4 = 0, soit X = 1 ou X = 4. Donc x = ±1 ou x = ±2 '
                ': S = {−2 ; −1 ; 1 ; 2}.</p><p><b>(2x − 1)/(x + 3) ≤ 1.</b> On a (2x − 1)/(x + 3) − 1 = (x − 4)/(x + '
                '3) ≤ 0, avec x ≠ −3. Le quotient est négatif ou nul pour −3 &lt; x ≤ 4 : <span class="hl">S = ]−3 ; '
                '4]</span>.</p>'),
               ('Exemple résolu 4 : deux systèmes',
                '<p><b>2x + 3y = 7 et 5x − 2y = 8.</b> On multiplie la première par 2 et la seconde par 3 : 4x + 6y = '
                '14 et 15x − 6y = 24. En additionnant : 19x = 38, donc x = 2, puis y = 1. Vérification : 4 + 3 = 7 et '
                '10 − 2 = 8. <span class="hl">S = {(2 ; 1)}</span>.</p><p><b>x + y + z = 6, 2x − y + z = 3, x + 2y − z '
                '= 2.</b> En ajoutant les équations 2 et 3 : 3x + y = 5. En ajoutant les équations 1 et 3 : 2x + 3y = '
                '8. De y = 5 − 3x : 2x + 15 − 9x = 8, donc x = 1, y = 2, puis z = 6 − 1 − 2 = 3. Vérification dans '
                'l’équation 2 : 2 − 2 + 3 = 3. <span class="hl">S = {(1 ; 2 ; 3)}</span>.</p>')],
  'methode': ['Un polynôme de degré 3 : chercher une <b>racine évidente</b> (essayer 0, ±1, ±2, ±1/2…), puis diviser '
              'par (x − a) et traiter le quotient.',
              'Un trinôme : calculer Δ, conclure sur le nombre de racines, factoriser, dresser le tableau de signes.',
              'Une inéquation : tout ramener d’un seul côté de 0, factoriser, puis tableau de signes ; écrire '
              'l’ensemble solution en intervalles.',
              'Une équation irrationnelle : conditions d’existence, carré, puis <b>vérification</b>.',
              'Un système : choisir la méthode la plus courte, puis <b>vérifier</b> dans toutes les équations.'],
  'pieges': ['Oublier de <b>vérifier</b> les solutions d’une équation irrationnelle (le carré en crée de fausses).',
             'Se tromper de signe en passant de Δ à b′ : <span class="hl">Δ′ = b′² − ac</span> avec b = 2b′.',
             'Écrire « solution » pour une valeur qui annule le dénominateur.',
             'Multiplier une inéquation par une expression dont le signe est inconnu.',
             'Oublier que X = x² impose <span class="hl">X ≥ 0</span> dans une équation bicarrée.'],
  'exercices': [('Résoudre dans ℝ : x³ − x² − 4x + 4 = 0.',
                 '<p>x³ − x² − 4x + 4 = x²(x − 1) − 4(x − 1) = (x − 1)(x² − 4) = (x − 1)(x − 2)(x + 2).</p><p><b>S = '
                 '{−2 ; 1 ; 2}</b>.</p>'),
                ('Résoudre dans ℝ : 3x² − x − 2 ≤ 0.',
                 '<p>Δ = 1 + 24 = 25, racines (1 ± 5)/6, soit 1 et −2/3. Le coefficient 3 est positif : le trinôme est '
                 'négatif entre les racines.</p><p><b>S = [−2/3 ; 1]</b>.</p>'),
                ('Résoudre dans ℝ² : x − y = 1 et x² + y² = 13.',
                 '<p>x = y + 1, donc (y + 1)² + y² = 13, soit 2y² + 2y − 12 = 0, ou y² + y − 6 = 0. Δ = 25 : y = 2 ou '
                 'y = −3.</p><p>Si y = 2, x = 3 ; si y = −3, x = −2.</p><p><b>S = {(3 ; 2), (−2 ; −3)}</b>. '
                 'Vérification : 9 + 4 = 13 et 4 + 9 = 13.</p>')],
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'applications',
  'niveau': 'Première S1',
  'titre': 'Applications',
  'ico': '🔁',
  'c1': '#1b5fc4',
  'c2': '#5dade2',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 2',
  'retenir': ['Une application f : E → F associe à <b>chaque</b> élément x de E <b>un seul</b> élément f(x) de F, son '
              '<span class="hl">image</span>.',
              '<span class="hl">Injective</span> : deux éléments distincts ont des images distinctes (f(x) = f(x′) ⇒ x '
              '= x′).',
              '<span class="hl">Surjective</span> : tout élément de F a au moins un antécédent (f(E) = F).',
              '<span class="hl">Bijective</span> = injective + surjective : tout y de F a <b>exactement un</b> '
              'antécédent ; on définit alors <span class="hl">f⁻¹</span>.',
              'Composée : <span class="hl">(g∘f)(x) = g(f(x))</span>. En général g∘f ≠ f∘g.'],
  'formules': [['<span class="dt">Composée</span>',
                '<span class="hl">(g∘f)(x) = g(f(x))</span> (on applique f d’abord)'],
               ['<span class="dt">Image directe de A ⊂ E</span>', '<span class="hl">f(A) = {f(x) ; x ∈ A}</span>'],
               ['<span class="dt">Image réciproque de B ⊂ F</span>',
                '<span class="hl">f⁻¹(B) = {x ∈ E ; f(x) ∈ B}</span>'],
               ['<span class="dt">Bijection réciproque</span>', '<span class="hl">f(x) = y ⇔ x = f⁻¹(y)</span>'],
               ['<span class="dt">Composées avec f⁻¹</span>',
                '<span class="hl">f⁻¹∘f = id_E</span> et <span class="hl">f∘f⁻¹ = id_F</span>'],
               ['<span class="dt">Réciproque d’une composée</span>', '<span class="hl">(g∘f)⁻¹ = f⁻¹∘g⁻¹</span>']],
  'vocab': ['<b>Ensemble de départ</b> E et <b>ensemble d’arrivée</b> F.',
            '<b>Image</b> de x : f(x). <b>Antécédent</b> de y : tout x tel que f(x) = y.',
            '<b>Application identité</b> id_E : x ↦ x.',
            '<b>Restriction</b> de f à A ⊂ E : f considérée seulement sur A.',
            '<b>Bijection réciproque</b> f⁻¹ : F → E, qui « défait » f.'],
  'sections': [('Définition et vocabulaire',
                '<p>Une application f de E vers F (notée f : E → F) associe à tout x de E <b>exactement un</b> f(x) de '
                'F. Deux applications sont égales si elles ont le même ensemble de départ, le même ensemble d’arrivée '
                'et les mêmes images.</p><p>Attention : « x ↦ 1/x » n’est pas une application de ℝ dans ℝ (0 n’a pas '
                'd’image), mais c’en est une de ℝ* dans ℝ.</p>'),
               ('Injection, surjection, bijection',
                '<p>Pour <b>montrer l’injectivité</b> : on suppose f(x) = f(x′) et on démontre x = x′. Pour la '
                '<b>surjectivité</b> : pour y quelconque de F, on résout f(x) = y d’inconnue x et on vérifie que la '
                'solution est dans E. Pour <b>réfuter</b>, un seul contre-exemple suffit.</p><div class="fig"><svg '
                'viewBox="0 0 660 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Test de la droite '
                'horizontale" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="660" '
                'height="270" fill="#fff" rx="10"/><text x="165" y="30" text-anchor="middle" font-weight="700" '
                'fill="#1d2540">x ↦ x² sur ℝ</text><line x1="35" y1="215" x2="295" y2="215" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="165" y1="45" x2="165" y2="245" stroke="#5b6785" '
                'stroke-width="1.5"/><path d="M48.0,62.9 L50.9,70.4 L53.8,77.7 L56.8,84.9 L59.7,91.8 L62.6,98.5 '
                'L65.5,105.1 L68.5,111.5 L71.4,117.7 L74.3,123.6 L77.2,129.4 L80.2,135.1 L83.1,140.5 L86.0,145.7 '
                'L88.9,150.7 L91.9,155.6 L94.8,160.2 L97.7,164.7 L100.7,169.0 L103.6,173.1 L106.5,177.0 L109.4,180.7 '
                'L112.3,184.2 L115.3,187.5 L118.2,190.7 L121.1,193.6 L124.0,196.4 L127.0,198.9 L129.9,201.3 '
                'L132.8,203.5 L135.8,205.5 L138.7,207.3 L141.6,208.9 L144.5,210.3 L147.4,211.6 L150.4,212.6 '
                'L153.3,213.5 L156.2,214.1 L159.1,214.6 L162.1,214.9 L165.0,215.0 L167.9,214.9 L170.8,214.6 '
                'L173.8,214.1 L176.7,213.5 L179.6,212.6 L182.6,211.6 L185.5,210.3 L188.4,208.9 L191.3,207.3 '
                'L194.2,205.5 L197.2,203.5 L200.1,201.3 L203.0,198.9 L205.9,196.4 L208.9,193.6 L211.8,190.7 '
                'L214.7,187.5 L217.6,184.2 L220.6,180.7 L223.5,177.0 L226.4,173.1 L229.3,169.0 L232.3,164.7 '
                'L235.2,160.2 L238.1,155.6 L241.1,150.7 L244.0,145.7 L246.9,140.5 L249.8,135.1 L252.8,129.4 '
                'L255.7,123.6 L258.6,117.7 L261.5,111.5 L264.4,105.1 L267.4,98.5 L270.3,91.8 L273.2,84.9 L276.1,77.7 '
                'L279.1,70.4 L282.0,62.9" fill="none" stroke="#0e6655" stroke-width="3.5"/><line x1="35" y1="175" '
                'x2="295" y2="175" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 5"/><circle cx="105" cy="175" '
                'r="6" fill="#c0392b"/><circle cx="225" cy="175" r="6" fill="#c0392b"/><text x="165" y="258" '
                'text-anchor="middle" fill="#c0392b" font-weight="700">non injective</text><text x="495" y="30" '
                'text-anchor="middle" font-weight="700" fill="#1d2540">x ↦ x³ sur ℝ</text><line x1="365" y1="150" '
                'x2="625" y2="150" stroke="#5b6785" stroke-width="1.5"/><line x1="495" y1="40" x2="495" y2="180" '
                'stroke="#5b6785" stroke-width="1.5"/><path d="M408.0,241.5 L410.2,234.8 L412.4,228.4 L414.5,222.4 '
                'L416.7,216.7 L418.9,211.3 L421.1,206.2 L423.2,201.4 L425.4,196.8 L427.6,192.6 L429.8,188.6 '
                'L431.9,184.9 L434.1,181.4 L436.3,178.1 L438.4,175.1 L440.6,172.3 L442.8,169.8 L445.0,167.4 '
                'L447.1,165.2 L449.3,163.2 L451.5,161.4 L453.7,159.8 L455.9,158.3 L458.0,157.0 L460.2,155.9 '
                'L462.4,154.8 L464.6,153.9 L466.7,153.1 L468.9,152.5 L471.1,151.9 L473.2,151.4 L475.4,151.0 '
                'L477.6,150.7 L479.8,150.5 L481.9,150.3 L484.1,150.2 L486.3,150.1 L488.5,150.0 L490.6,150.0 '
                'L492.8,150.0 L495.0,150.0 L497.2,150.0 L499.4,150.0 L501.5,150.0 L503.7,149.9 L505.9,149.8 '
                'L508.1,149.7 L510.2,149.5 L512.4,149.3 L514.6,149.0 L516.8,148.6 L518.9,148.1 L521.1,147.5 '
                'L523.3,146.9 L525.5,146.1 L527.6,145.2 L529.8,144.1 L532.0,143.0 L534.1,141.7 L536.3,140.2 '
                'L538.5,138.6 L540.7,136.8 L542.9,134.8 L545.0,132.6 L547.2,130.2 L549.4,127.7 L551.5,124.9 '
                'L553.7,121.9 L555.9,118.6 L558.1,115.1 L560.2,111.4 L562.4,107.4 L564.6,103.2 L566.8,98.6 L569.0,93.8 '
                'L571.1,88.7 L573.3,83.3 L575.5,77.6 L577.6,71.6 L579.8,65.2 L582.0,58.5" fill="none" stroke="#0e6655" '
                'stroke-width="3.5"/><line x1="365" y1="120" x2="625" y2="120" stroke="#c0392b" stroke-width="2" '
                'stroke-dasharray="6 5"/><circle cx="555" cy="120" r="6" fill="#c0392b"/><text x="495" y="258" '
                'text-anchor="middle" fill="#0e6655" font-weight="700">bijective</text></svg><p class="cap">Test '
                'graphique : une droite horizontale coupe la courbe d’une application injective au plus une '
                'fois.</p></div><p>En changeant l’ensemble de départ ou d’arrivée, on peut rendre bijective une '
                'application qui ne l’est pas.</p>'),
               ('Composition d’applications',
                '<p>Si f : E → F et g : F → G, alors g∘f : E → G, x ↦ g(f(x)). La composition est <b>associative</b> : '
                'h∘(g∘f) = (h∘g)∘f, mais <b>pas commutative</b>.</p><ul><li>Si f et g sont injectives, g∘f est '
                'injective.</li><li>Si f et g sont surjectives, g∘f est surjective.</li><li>Si f et g sont bijectives, '
                'g∘f est bijective et (g∘f)⁻¹ = f⁻¹∘g⁻¹.</li></ul>'),
               ('Bijection réciproque',
                '<p>Si f : E → F est bijective, f⁻¹ : F → E associe à y son unique antécédent. Pour la trouver : on '
                'écrit y = f(x), on résout en x, et on lit x = f⁻¹(y).</p><div class="fig"><svg viewBox="0 0 640 320" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Courbes de x² et racine de x symétriques '
                'par rapport à la droite y = x" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect '
                'width="640" height="320" fill="#fff" rx="10"/><line x1="100" y1="280" x2="620" y2="280" '
                'stroke="#5b6785" stroke-width="1.5"/><line x1="120" y1="295" x2="120" y2="20" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="120" y1="280" x2="368" y2="32" stroke="#7d3c98" stroke-width="2" '
                'stroke-dasharray="7 5"/><path d="M120.0,280.0 L121.6,280.0 L123.2,279.8 L124.8,279.6 L126.4,279.3 '
                'L127.9,279.0 L129.5,278.5 L131.1,278.0 L132.7,277.4 L134.3,276.7 L135.9,275.9 L137.5,275.1 '
                'L139.1,274.1 L140.7,273.1 L142.2,272.0 L143.8,270.8 L145.4,269.6 L147.0,268.2 L148.6,266.8 '
                'L150.2,265.3 L151.8,263.7 L153.4,262.0 L155.0,260.3 L156.5,258.5 L158.1,256.6 L159.7,254.6 '
                'L161.3,252.5 L162.9,250.3 L164.5,248.1 L166.1,245.8 L167.7,243.4 L169.3,240.9 L170.8,238.3 '
                'L172.4,235.7 L174.0,232.9 L175.6,230.1 L177.2,227.2 L178.8,224.3 L180.4,221.2 L182.0,218.1 '
                'L183.6,214.9 L185.1,211.6 L186.7,208.2 L188.3,204.7 L189.9,201.2 L191.5,197.6 L193.1,193.9 '
                'L194.7,190.1 L196.3,186.2 L197.8,182.3 L199.4,178.2 L201.0,174.1 L202.6,169.9 L204.2,165.6 '
                'L205.8,161.3 L207.4,156.8 L209.0,152.3 L210.6,147.7 L212.1,143.0 L213.7,138.3 L215.3,133.4 '
                'L216.9,128.5 L218.5,123.5 L220.1,118.4 L221.7,113.2 L223.3,108.0 L224.9,102.7 L226.4,97.2 L228.0,91.7 '
                'L229.6,86.2 L231.2,80.5 L232.8,74.8 L234.4,69.0 L236.0,63.0 L237.6,57.1 L239.2,51.0 L240.7,44.8 '
                'L242.3,38.6 L243.9,32.3 L245.5,25.9 L247.1,19.4" fill="none" stroke="#0e6655" '
                'stroke-width="3.5"/><path d="M120.0,280.0 L122.1,268.7 L124.1,264.0 L126.2,260.4 L128.3,257.4 '
                'L130.3,254.7 L132.4,252.3 L134.5,250.1 L136.5,248.0 L138.6,246.0 L140.7,244.2 L142.7,242.5 '
                'L144.8,240.8 L146.9,239.2 L148.9,237.6 L151.0,236.2 L153.1,234.7 L155.1,233.3 L157.2,232.0 '
                'L159.3,230.7 L161.3,229.4 L163.4,228.1 L165.5,226.9 L167.5,225.7 L169.6,224.5 L171.7,223.4 '
                'L173.7,222.3 L175.8,221.2 L177.9,220.1 L179.9,219.0 L182.0,218.0 L184.1,217.0 L186.1,216.0 '
                'L188.2,215.0 L190.3,214.0 L192.3,213.0 L194.4,212.1 L196.5,211.1 L198.5,210.2 L200.6,209.3 '
                'L202.7,208.4 L204.7,207.5 L206.8,206.6 L208.9,205.8 L210.9,204.9 L213.0,204.1 L215.1,203.2 '
                'L217.1,202.4 L219.2,201.6 L221.3,200.8 L223.3,200.0 L225.4,199.2 L227.5,198.4 L229.5,197.6 '
                'L231.6,196.8 L233.7,196.1 L235.7,195.3 L237.8,194.5 L239.9,193.8 L241.9,193.1 L244.0,192.3 '
                'L246.1,191.6 L248.1,190.9 L250.2,190.2 L252.3,189.4 L254.3,188.7 L256.4,188.0 L258.5,187.3 '
                'L260.5,186.7 L262.6,186.0 L264.7,185.3 L266.7,184.6 L268.8,184.0 L270.9,183.3 L272.9,182.6 '
                'L275.0,182.0 L277.1,181.3 L279.1,180.7 L281.2,180.0 L283.3,179.4 L285.3,178.8 L287.4,178.1 '
                'L289.5,177.5 L291.5,176.9 L293.6,176.3 L295.7,175.6 L297.7,175.0 L299.8,174.4 L301.9,173.8 '
                'L303.9,173.2 L306.0,172.6 L308.1,172.0 L310.1,171.4 L312.2,170.8 L314.3,170.3 L316.3,169.7 '
                'L318.4,169.1 L320.5,168.5 L322.5,167.9 L324.6,167.4 L326.7,166.8 L328.7,166.2 L330.8,165.7 '
                'L332.9,165.1 L334.9,164.6 L337.0,164.0 L339.1,163.5 L341.1,162.9 L343.2,162.4 L345.3,161.8 '
                'L347.3,161.3 L349.4,160.7 L351.5,160.2 L353.5,159.7 L355.6,159.1 L357.7,158.6 L359.7,158.1 '
                'L361.8,157.6 L363.9,157.0 L365.9,156.5 L368.0,156.0" fill="none" stroke="#1b5fc4" '
                'stroke-width="3.5"/><circle cx="182" cy="218" r="6" fill="#c0392b"/><circle cx="244" cy="32" r="6" '
                'fill="#0e6655"/><circle cx="368" cy="156" r="6" fill="#1b5fc4"/><text x="258" y="62" fill="#0e6655" '
                'font-weight="700">f : (2 ; 4)</text><text x="360" y="142" text-anchor="end" fill="#1b5fc4" '
                'font-weight="700">f⁻¹ : (4 ; 2)</text><text x="376" y="26" fill="#7d3c98" font-weight="700">y = '
                'x</text><text x="330" y="305" text-anchor="middle" fill="#5b6785" font-size="19">f(x) = x² sur [0 ; '
                '+∞[ et f⁻¹(x) = √x</text></svg><p class="cap">Dans un repère orthonormé, les courbes de f et de f⁻¹ '
                'sont symétriques par rapport à la droite y = x.</p></div>'),
               ('Images directe et réciproque',
                '<p>f(A) est l’ensemble des images des éléments de A ; f⁻¹(B) est l’ensemble des x dont l’image est '
                'dans B. Notation : f⁻¹(B) existe même si f n’est pas bijective.</p>')],
  'exemples': [('Exemple résolu 1 : injective ? surjective ?',
                '<p><b>f : ℝ → ℝ, f(x) = x².</b> f(2) = f(−2) = 4 avec 2 ≠ −2 : f n’est pas injective. Et −1 n’a pas '
                'd’antécédent (x² ≥ 0) : f n’est pas surjective.</p><p>Restreinte à [0 ; +∞[ vers [0 ; +∞[, f est '
                'bijective et <span class="hl">f⁻¹(y) = √y</span>.</p><p><b>g : ℝ → ℝ, g(x) = 2x + 3.</b> Si 2x + 3 = '
                '2x′ + 3 alors x = x′ : injective. Pour y donné, 2x + 3 = y ⇔ x = (y − 3)/2 ∈ ℝ : surjective. Donc '
                'bijective, <span class="hl">g⁻¹(y) = (y − 3)/2</span>.</p>'),
               ('Exemple résolu 2 : calculer une bijection réciproque',
                '<p>f : ℝ∖{2} → ℝ∖{1}, f(x) = (x + 1)/(x − 2).</p><p>y = (x + 1)/(x − 2) ⇔ y(x − 2) = x + 1 ⇔ x(y − 1) '
                '= 2y + 1 ⇔ x = (2y + 1)/(y − 1) (y ≠ 1). Tout y ≠ 1 a donc un unique antécédent, et il est différent '
                'de 2 (sinon 2y + 1 = 2y − 2, impossible). Donc f est bijective et <span class="hl">f⁻¹(y) = (2y + '
                '1)/(y − 1)</span>.</p><p>Contrôle : f(3) = 4 et f⁻¹(4) = 9/3 = 3.</p>'),
               ('Exemple résolu 3 : composées et images',
                '<p>f(x) = x + 1, g(x) = x². Alors <span class="hl">(g∘f)(x) = (x + 1)²</span> et <span '
                'class="hl">(f∘g)(x) = x² + 1</span> : g∘f ≠ f∘g (en x = 1 : 4 contre 2).</p><p>Pour h(x) = x² et A = '
                '[−1 ; 2] : h(A) = [0 ; 4]. Pour B = [1 ; 4] : h⁻¹(B) = [−2 ; −1] ∪ [1 ; 2].</p>')],
  'methode': ['Injectivité : partir de f(x) = f(x′), arriver à x = x′. Sinon, trouver deux éléments distincts de même '
              'image.',
              'Surjectivité : fixer y dans F, résoudre f(x) = y, contrôler que x est dans E.',
              'Bijection et réciproque : résoudre y = f(x) en x ; l’unicité de la solution prouve la bijectivité.',
              'Composée g∘f : remplacer x par f(x) dans g. Vérifier que l’image de f est dans l’ensemble de départ de '
              'g.'],
  'pieges': ['Confondre l’<b>ordre</b> : g∘f signifie « f d’abord, puis g ».',
             'Oublier de préciser les <b>ensembles</b> de départ et d’arrivée : la même formule peut être bijective ou '
             'non selon eux.',
             'Écrire f⁻¹(x) = 1/f(x) : f⁻¹ n’est <b>pas</b> l’inverse 1/f.',
             'Utiliser f⁻¹ alors que f n’est pas bijective (l’image réciproque d’un ensemble, elle, existe toujours).'],
  'exercices': [('f : ℝ → ℝ, f(x) = x² − 2x. f est-elle injective ? surjective ? Donner un intervalle où elle est '
                 'bijective vers son image.',
                 '<p>f(0) = f(2) = 0 : non injective. f(x) = (x − 1)² − 1 ≥ −1 : non surjective (−5 n’a pas '
                 'd’antécédent).</p><p>Sur [1 ; +∞[ vers [−1 ; +∞[, f est bijective : (x − 1)² = y + 1 avec x − 1 ≥ 0 '
                 'donne <b>f⁻¹(y) = 1 + √(y + 1)</b>.</p>'),
                ('g(x) = 3x − 1 et h(x) = x². Calculer g∘h et h∘g, puis résoudre (g∘h)(x) = (h∘g)(x).',
                 '<p>(g∘h)(x) = 3x² − 1 ; (h∘g)(x) = (3x − 1)² = 9x² − 6x + 1.</p><p>Égalité : 3x² − 1 = 9x² − 6x + 1 '
                 '⇔ 6x² − 6x + 2 = 0 ⇔ 3x² − 3x + 1 = 0. Δ = 9 − 12 = −3 &lt; 0 : <b>aucune solution</b>.</p>'),
                ('Montrer que f : ℝ∖{−1} → ℝ∖{3}, f(x) = 3x/(x + 1) est bijective et déterminer f⁻¹.',
                 '<p>y = 3x/(x + 1) ⇔ y(x + 1) = 3x ⇔ x(y − 3) = −y ⇔ x = y/(3 − y), pour y ≠ 3. Cet x n’est jamais −1 '
                 '(y = −(3 − y) donnerait 0 = −3).</p><p>Donc f est bijective et <b>f⁻¹(y) = y/(3 − y)</b>. Contrôle : '
                 'f(1) = 3/2 et f⁻¹(3/2) = 1,5/1,5 = 1.</p>')],
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'calcul-vectoriel',
  'titre': 'Compléments sur le calcul vectoriel',
  'ico': '➡️',
  'c1': '#b9770e',
  'c2': '#f5b041',
  'retenir': ['Barycentre de (A, α) et (B, β) avec α + β ≠ 0 : <span class="hl">G = (αA + βB)/(α + β)</span>, '
              'c’est-à-dire <span class="hl">αGA⃗ + βGB⃗ = 0⃗</span>.',
              'Coordonnées : <span class="hl">x_G = (αx_A + βx_B)/(α + β)</span>, de même pour y.',
              'Produit scalaire : <span class="hl">u·v = xx′ + yy′ = ‖u‖‖v‖cos θ</span> ; orthogonaux ⇔ u·v = 0.',
              'Théorème de la médiane : <span class="hl">MA² + MB² = 2MI² + AB²/2</span> (I milieu de [AB]).',
              'Al-Kashi : <span class="hl">a² = b² + c² − 2bc cos Â</span>.'],
  'formules': [['<span class="dt">Barycentre</span>', '<span class="hl">G = (αA + βB)/(α + β)</span>, α + β ≠ 0'],
               ['<span class="dt">Associativité</span>',
                'on peut remplacer des points pondérés par leur barycentre partiel'],
               ['<span class="dt">Produit scalaire</span>', '<span class="hl">xx′ + yy′</span>'],
               ['<span class="dt">Angle</span>', '<span class="hl">cos θ = u·v / (‖u‖‖v‖)</span>'],
               ['<span class="dt">Médiane</span>', '<span class="hl">MA² + MB² = 2MI² + AB²/2</span>'],
               ['<span class="dt">Al-Kashi</span>', '<span class="hl">BC² = AB² + AC² − 2 AB·AC cos Â</span>']],
  'vocab': ['<b>Point pondéré</b> (A, α) : le point A affecté du coefficient α.',
            '<b>Barycentre</b> : point d’équilibre de masses placées en A et B.',
            '<b>Isobarycentre</b> : tous les coefficients sont égaux (milieu pour deux points).',
            '<b>Lieu géométrique</b> : ensemble des points M vérifiant une condition.',
            '<b>Orthogonalité</b> : u·v = 0.'],
  'sections': [('Barycentre de deux ou trois points',
                '<p>Si α + β ≠ 0, il existe un unique point G tel que αGA⃗ + βGB⃗ = 0⃗. Il est sur la droite (AB) et '
                'vérifie AG⃗ = β/(α + β) · AB⃗. Pour trois points pondérés (A, α), (B, β), (C, γ) avec α + β + γ ≠ 0, '
                'G = (αA + βB + γC)/(α + β + γ).</p><div class="fig"><svg viewBox="0 0 640 230" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Barycentre G de A(2) et B(1)" '
                'font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="230" '
                'fill="#fff" rx="10"/><line x1="70" y1="130" x2="570" y2="130" stroke="#5b6785" '
                'stroke-width="3"/><circle cx="70" cy="130" r="8" fill="#1d2540"/><circle cx="570" cy="130" r="8" '
                'fill="#1d2540"/><circle cx="237" cy="130" r="9" fill="#c0392b"/><text x="70" y="175" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">A (coef. 2)</text><text x="570" y="175" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">B (coef. 1)</text><text x="237" y="100" '
                'text-anchor="middle" fill="#c0392b" font-weight="700">G</text><text x="320" y="40" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">G = barycentre de (A, 2) et (B, 1) : 3AG = '
                'AB</text><text x="320" y="205" text-anchor="middle" fill="#5b6785">plus proche du point le plus « '
                'lourd »</text></svg><p class="cap">Le barycentre est plus proche du point qui a le plus grand '
                'coefficient.</p></div><p><b>Associativité</b> : si H est le barycentre de (A, α) et (B, β) avec α + β '
                '≠ 0, alors le barycentre de (A, α), (B, β), (C, γ) est celui de (H, α + β) et (C, γ).</p>'),
               ('Produit scalaire et applications',
                '<p>Dans un repère orthonormé, u·v = xx′ + yy′. Autres écritures : u·v = ‖u‖‖v‖cos(u ; v) et, avec un '
                'projeté orthogonal H de C sur (AB), AB⃗·AC⃗ = AB⃗·AH⃗. Propriétés : u·v = v·u, u·(v + w) = u·v + u·w, '
                '(ku)·v = k(u·v), u·u = ‖u‖².</p>'),
               ('Lieux géométriques',
                '<ul><li>MA⃗·MB⃗ = 0 : le cercle de diamètre [AB].</li><li>MA = MB : la médiatrice de '
                '[AB].</li><li>MA² + MB² = k : un cercle de centre I (milieu de [AB]) ou l’ensemble vide ou {I}, grâce '
                'au théorème de la médiane.</li></ul>')],
  'exemples': [('Exemple résolu 1 : coordonnées d’un barycentre',
                '<p>A(1 ; 2), B(4 ; −1), G = bar{(A, 2), (B, 1)}. Alors x_G = (2×1 + 4)/3 = 2 et y_G = (2×2 − 1)/3 = 1 '
                ': <span class="hl">G(2 ; 1)</span>. Contrôle : AB⃗ = (3 ; −3) et AG⃗ = (1 ; −1) = (1/3)AB⃗.</p>'),
               ('Exemple résolu 2 : angle et Al-Kashi',
                '<p>u(2 ; 1) et v(−1 ; 3) : u·v = −2 + 3 = 1, ‖u‖ = √5, ‖v‖ = √10, donc cos θ = 1/√50 = √2/10 ≈ 0,141 '
                'et θ ≈ 82°.</p><p>Triangle avec AB = 5, AC = 7, Â = 60° : BC² = 25 + 49 − 2×5×7×(1/2) = 39, donc '
                '<span class="hl">BC = √39</span>.</p>'),
               ('Exemple résolu 3 : un lieu géométrique',
                '<p>A(−1 ; 0), B(1 ; 0). Trouver l’ensemble des points M tels que MA² + MB² = 10. Le milieu de [AB] '
                'est O et AB = 2, donc MA² + MB² = 2MO² + 1·2 = 2MO² + 2. L’égalité devient 2MO² + 2 = 10, soit MO² = '
                '4 : <span class="hl">le cercle de centre O et de rayon 2</span>. Contrôle : M(2 ; 0) donne 9 + 1 = '
                '10.</p>')],
  'methode': ['Barycentre : écrire la relation vectorielle ou la formule des coordonnées, vérifier α + β ≠ 0.',
              'Orthogonalité ou angle : passer par le produit scalaire en coordonnées.',
              'Lieu : traduire la condition en coordonnées (x, y), simplifier, reconnaître une droite ou un cercle.',
              'Longueur dans un triangle : Al-Kashi ou théorème de la médiane.'],
  'pieges': ['Oublier de vérifier que la somme des coefficients est <b>non nulle</b>.',
             'Prendre le coefficient de l’autre point dans AG⃗ = β/(α + β)·AB⃗ : le coefficient de B donne la position '
             'depuis A.',
             'Écrire u·v comme un vecteur : c’est un <b>nombre</b>.',
             'Oublier le carré dans ‖u‖² = x² + y².'],
  'exercices': [('A(1 ; 1), B(3 ; 0). Calculer les coordonnées de G = bar{(A, 3), (B, −1)}.',
                 '<p>3 − 1 = 2 ≠ 0. x_G = (3×1 − 3)/2 = 0 et y_G = (3×1 − 0)/2 = 3/2. <b>G(0 ; 3/2)</b>.</p>'),
                ('Les vecteurs u(3 ; −2) et v(4 ; 6) sont-ils orthogonaux ?', '<p>u·v = 12 − 12 = 0 : <b>oui</b>.</p>'),
                ('A(0 ; 0), B(4 ; 0). Déterminer l’ensemble des points M(x ; y) tels que MA² − MB² = 0.',
                 '<p>MA² − MB² = x² + y² − ((x − 4)² + y²) = 8x − 16. Il s’annule pour x = 2 : <b>la médiatrice de '
                 '[AB], la droite x = 2</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 3',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'angles-orientes-trigonometrie',
  'titre': 'Angles orientés et trigonométrie',
  'ico': '🧭',
  'c1': '#7d3c98',
  'c2': '#bb8fce',
  'retenir': ['<span class="hl">π rad = 180°</span> ; un angle orienté est défini modulo <span class="hl">2π</span>. '
              'La mesure principale est dans <span class="hl">]−π ; π]</span>.',
              '<span class="hl">cos²x + sin²x = 1</span> ; <span class="hl">tan x = (sin x)/(cos x)</span>.',
              '<span class="hl">cos(a + b) = cos a cos b − sin a sin b</span> ; <span class="hl">sin(a + b) = sin a '
              'cos b + cos a sin b</span>.',
              'Duplication : <span class="hl">cos 2a = 2cos²a − 1 = 1 − 2sin²a</span> ; <span class="hl">sin 2a = 2 '
              'sin a cos a</span>.',
              'cos x = cos a ⇔ x = ±a + 2kπ ; sin x = sin a ⇔ x = a + 2kπ ou x = π − a + 2kπ.'],
  'formules': [['<span class="dt">Parité</span>', 'cos(−x) = cos x ; sin(−x) = −sin x'],
               ['<span class="dt">Angles associés</span>',
                'cos(π − x) = −cos x ; sin(π − x) = sin x ; cos(π/2 − x) = sin x'],
               ['<span class="dt">Addition</span>', '<span class="hl">cos(a − b) = cos a cos b + sin a sin b</span>'],
               ['<span class="dt">Duplication</span>', '<span class="hl">sin 2a = 2 sin a cos a</span>'],
               ['<span class="dt">Valeurs remarquables</span>', 'cos(π/6) = √3/2 ; cos(π/4) = √2/2 ; cos(π/3) = 1/2'],
               ['<span class="dt">Linéarisation</span>',
                '<span class="hl">cos²a = (1 + cos 2a)/2</span> ; <span class="hl">sin²a = (1 − cos 2a)/2</span>']],
  'vocab': ['<b>Radian</b> : mesure d’un angle interceptant un arc de longueur égale au rayon.',
            '<b>Cercle trigonométrique</b> : cercle de rayon 1 orienté dans le sens direct.',
            '<b>Mesure principale</b> : l’unique mesure dans ]−π ; π].',
            '<b>Angle orienté</b> (u⃗ ; v⃗) : défini à 2π près.',
            '<b>Périodicité</b> : cos et sin sont 2π-périodiques.'],
  'sections': [('Radian, cercle trigonométrique et mesure principale',
                '<p>Pour trouver la mesure principale de α : on retranche ou ajoute des multiples de 2π jusqu’à tomber '
                'dans ]−π ; π]. Le point du cercle associé à x a pour coordonnées (cos x ; sin x).</p><div '
                'class="fig"><svg viewBox="0 0 640 350" xmlns="http://www.w3.org/2000/svg" role="img" '
                'aria-label="Cercle trigonométrique et valeurs remarquables" font-family="Spectral, system-ui, '
                'sans-serif" font-size="22"><rect width="640" height="350" fill="#fff" rx="10"/><circle cx="320" '
                'cy="172" r="125" fill="#fcf3cf" stroke="#b9770e" stroke-width="3"/><line x1="170" y1="172" x2="470" '
                'y2="172" stroke="#5b6785" stroke-width="1.5"/><line x1="320" y1="27" x2="320" y2="317" '
                'stroke="#5b6785" stroke-width="1.5"/><circle cx="445.0" cy="172.0" r="5" fill="#c0392b"/><text '
                'x="475.0" y="178.0" text-anchor="middle" font-size="17" fill="#1d2540" '
                'font-weight="700">0</text><circle cx="428.3" cy="109.5" r="5" fill="#c0392b"/><text x="454.2" '
                'y="90.5" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">π</text><line '
                'x1="447.7" y1="94.5" x2="460.7" y2="94.5" stroke="#1d2540" stroke-width="1.6"/><text x="454.2" '
                'y="108.5" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">6</text><circle '
                'cx="408.4" cy="83.6" r="5" fill="#c0392b"/><text x="429.6" y="58.4" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">π</text><line x1="423.1" y1="62.4" x2="436.1" '
                'y2="62.4" stroke="#1d2540" stroke-width="1.6"/><text x="429.6" y="76.4" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">4</text><circle cx="382.5" cy="63.7" r="5" '
                'fill="#c0392b"/><text x="397.5" y="33.8" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">π</text><line x1="391.0" y1="37.8" x2="404.0" y2="37.8" stroke="#1d2540" '
                'stroke-width="1.6"/><text x="397.5" y="51.8" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">3</text><circle cx="320.0" cy="47.0" r="5" fill="#c0392b"/><text x="320.0" y="13.0" '
                'text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">π</text><line x1="313.5" '
                'y1="17.0" x2="326.5" y2="17.0" stroke="#1d2540" stroke-width="1.6"/><text x="320.0" y="31.0" '
                'text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">2</text><circle cx="257.5" '
                'cy="63.7" r="5" fill="#c0392b"/><text x="242.5" y="33.8" text-anchor="middle" font-size="16" '
                'fill="#1d2540" font-weight="700">2π</text><line x1="231.5" y1="37.8" x2="253.5" y2="37.8" '
                'stroke="#1d2540" stroke-width="1.6"/><text x="242.5" y="51.8" text-anchor="middle" font-size="16" '
                'fill="#1d2540" font-weight="700">3</text><circle cx="231.6" cy="83.6" r="5" fill="#c0392b"/><text '
                'x="210.4" y="58.4" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">3π</text><line x1="199.4" y1="62.4" x2="221.4" y2="62.4" stroke="#1d2540" '
                'stroke-width="1.6"/><text x="210.4" y="76.4" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">4</text><circle cx="211.7" cy="109.5" r="5" fill="#c0392b"/><text x="185.8" '
                'y="90.5" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">5π</text><line '
                'x1="174.8" y1="94.5" x2="196.8" y2="94.5" stroke="#1d2540" stroke-width="1.6"/><text x="185.8" '
                'y="108.5" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">6</text><circle '
                'cx="195.0" cy="172.0" r="5" fill="#c0392b"/><text x="165.0" y="178.0" text-anchor="middle" '
                'font-size="17" fill="#1d2540" font-weight="700">π</text><circle cx="211.7" cy="234.5" r="5" '
                'fill="#c0392b"/><text x="185.8" y="245.5" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">7π</text><line x1="174.8" y1="249.5" x2="196.8" y2="249.5" stroke="#1d2540" '
                'stroke-width="1.6"/><text x="185.8" y="263.5" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">6</text><circle cx="231.6" cy="260.4" r="5" fill="#c0392b"/><text x="210.4" '
                'y="277.6" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">5π</text><line '
                'x1="199.4" y1="281.6" x2="221.4" y2="281.6" stroke="#1d2540" stroke-width="1.6"/><text x="210.4" '
                'y="295.6" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">4</text><circle '
                'cx="257.5" cy="280.3" r="5" fill="#c0392b"/><text x="242.5" y="302.2" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">4π</text><line x1="231.5" y1="306.2" x2="253.5" '
                'y2="306.2" stroke="#1d2540" stroke-width="1.6"/><text x="242.5" y="320.2" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">3</text><circle cx="320.0" cy="297.0" r="5" '
                'fill="#c0392b"/><text x="320.0" y="323.0" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">3π</text><line x1="309.0" y1="327.0" x2="331.0" y2="327.0" stroke="#1d2540" '
                'stroke-width="1.6"/><text x="320.0" y="341.0" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">2</text><circle cx="382.5" cy="280.3" r="5" fill="#c0392b"/><text x="397.5" '
                'y="302.2" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">5π</text><line '
                'x1="386.5" y1="306.2" x2="408.5" y2="306.2" stroke="#1d2540" stroke-width="1.6"/><text x="397.5" '
                'y="320.2" text-anchor="middle" font-size="16" fill="#1d2540" font-weight="700">3</text><circle '
                'cx="408.4" cy="260.4" r="5" fill="#c0392b"/><text x="429.6" y="277.6" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">7π</text><line x1="418.6" y1="281.6" x2="440.6" '
                'y2="281.6" stroke="#1d2540" stroke-width="1.6"/><text x="429.6" y="295.6" text-anchor="middle" '
                'font-size="16" fill="#1d2540" font-weight="700">4</text><circle cx="428.3" cy="234.5" r="5" '
                'fill="#c0392b"/><text x="454.2" y="245.5" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">11π</text><line x1="438.7" y1="249.5" x2="469.7" y2="249.5" stroke="#1d2540" '
                'stroke-width="1.6"/><text x="454.2" y="263.5" text-anchor="middle" font-size="16" fill="#1d2540" '
                'font-weight="700">6</text><text x="457" y="164" text-anchor="start" fill="#1b5fc4" '
                'font-weight="700">cos</text><text x="332" y="41" text-anchor="start" fill="#1b5fc4" '
                'font-weight="700">sin</text></svg><p class="cap">Valeurs usuelles de x sur le cercle '
                'trigonométrique.</p></div>'),
               ('Formules usuelles',
                '<p>À partir de cos(a + b), on obtient toutes les autres : cos(a − b) (remplacer b par −b), cos 2a '
                '(prendre b = a), et les formules de linéarisation.</p>'),
               ('Équations trigonométriques',
                '<p>On se ramène à cos x = cos a ou sin x = sin a. Pour une équation de second degré en cos x ou sin '
                'x, on pose X = cos x (resp. sin x) avec <b>−1 ≤ X ≤ 1</b>, puis on revient à x.</p>')],
  'exemples': [('Exemple résolu 1 : mesures principales',
                '<p>25π/3 = 8π + π/3 donc la mesure principale est <span class="hl">π/3</span>. −17π/4 + 4π = −π/4, '
                'donc la mesure principale est <span class="hl">−π/4</span>.</p>'),
               ('Exemple résolu 2 : valeur exacte de cos(π/12)',
                '<p>π/12 = π/3 − π/4. Donc cos(π/12) = cos(π/3)cos(π/4) + sin(π/3)sin(π/4) = (1/2)(√2/2) + '
                '(√3/2)(√2/2) = <span class="hl">(√2 + √6)/4</span>.</p>'),
               ('Exemple résolu 3 : équations',
                '<p>2cos x = √3 ⇔ cos x = √3/2 = cos(π/6) ⇔ x = ±π/6 + 2kπ.</p><p>2cos²x − cos x − 1 = 0 : avec X = '
                'cos x, 2X² − X − 1 = 0, Δ = 9, X = 1 ou X = −1/2. Donc cos x = 1 (x = 2kπ) ou cos x = −1/2 (x = ±2π/3 '
                '+ 2kπ). Dans [0 ; 2π[ : <span class="hl">S = {0 ; 2π/3 ; 4π/3}</span>.</p>'),
               ('Exemple résolu 4 : duplication',
                '<p>cos a = 3/5 avec a ∈ ]0 ; π/2[. Alors sin a = 4/5 (positif), sin 2a = 2×(4/5)×(3/5) = 24/25 et cos '
                '2a = 2×9/25 − 1 = −7/25. Contrôle : (24/25)² + (7/25)² = 1.</p>')],
  'methode': ['Mesure principale : ajouter ou retrancher 2π jusqu’à ]−π ; π].',
              'Valeur exacte : décomposer l’angle en somme ou différence d’angles remarquables.',
              'Équation : ramener à cos x = cos a ou sin x = sin a, écrire toutes les solutions, puis les ranger dans '
              'l’intervalle demandé.',
              'Si une valeur de X = cos x sort de [−1 ; 1], elle est à rejeter.'],
  'pieges': ['Oublier le « + 2kπ ».',
             'Oublier la deuxième famille de solutions de sin x = sin a (π − a).',
             'Mélanger degrés et radians dans la calculatrice.',
             'Garder X = 2 pour cos x = 2 : impossible.'],
  'exercices': [('Mesure principale de 47π/6.',
                 '<p>47π/6 = 8π − π/6 (car 8π = 48π/6). Mesure principale : <b>−π/6</b>.</p>'),
                ('Résoudre dans ]−π ; π] : sin x = √2/2.',
                 '<p>sin x = sin(π/4) ⇔ x = π/4 ou x = π − π/4 = 3π/4. <b>S = {π/4 ; 3π/4}</b>.</p>'),
                ('Démontrer que cos 3x = 4cos³x − 3cos x.',
                 '<p>cos 3x = cos(2x + x) = cos 2x cos x − sin 2x sin x = (2c² − 1)c − 2s²c avec c = cos x, s = sin x. '
                 'Or s² = 1 − c², donc = 2c³ − c − 2c + 2c³ = <b>4c³ − 3c</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 4',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'fonctions-generalites',
  'titre': 'Fonction numérique d’une variable réelle : généralités',
  'ico': '📈',
  'c1': '#16a085',
  'c2': '#76d7c4',
  'retenir': ['Ensemble de définition D_f : ensemble des x pour lesquels f(x) existe (dénominateur ≠ 0, radicande ≥ '
              '0).',
              '<span class="hl">Paire</span> : D_f symétrique et f(−x) = f(x) (courbe symétrique par rapport à l’axe '
              'des ordonnées). <span class="hl">Impaire</span> : f(−x) = −f(x) (centre O).',
              '<span class="hl">Périodique</span> de période T : f(x + T) = f(x).',
              '<span class="hl">Croissante</span> sur I : x₁ &lt; x₂ ⇒ f(x₁) ≤ f(x₂). Pour l’étudier, on regarde le '
              'signe de <span class="hl">f(x₂) − f(x₁)</span>.',
              'Axe de symétrie x = a : <span class="hl">f(2a − x) = f(x)</span>.'],
  'formules': [['<span class="dt">Composée</span>', '<span class="hl">(g∘f)(x) = g(f(x))</span>'],
               ['<span class="dt">Taux d’accroissement</span>', '<span class="hl">(f(x₂) − f(x₁))/(x₂ − x₁)</span>'],
               ['<span class="dt">Axe x = a</span>', '<span class="hl">f(2a − x) = f(x)</span>'],
               ['<span class="dt">Centre I(a ; b)</span>', '<span class="hl">f(2a − x) + f(x) = 2b</span>'],
               ['<span class="dt">Fonction bornée</span>', 'm ≤ f(x) ≤ M pour tout x de I'],
               ['<span class="dt">Extremum</span>', 'maximum f(x₀) : f(x) ≤ f(x₀) sur I']],
  'vocab': ['<b>Ensemble de définition</b> D_f.',
            '<b>Courbe représentative</b> C_f : points (x ; f(x)).',
            '<b>Parité, imparité</b>, <b>périodicité</b> : réduisent le domaine d’étude.',
            '<b>Extremum</b> : maximum ou minimum.',
            '<b>Fonction monotone</b> : croissante ou décroissante sur un intervalle.'],
  'sections': [('Ensemble de définition',
                '<p>On exclut les valeurs qui annulent un dénominateur et celles qui rendent un radicande négatif. '
                'Pour √(u(x)) / v(x) : u(x) ≥ 0 et v(x) ≠ 0.</p>'),
               ('Parité, périodicité et symétries',
                '<p>Une fonction paire ou impaire s’étudie sur D_f ∩ [0 ; +∞[. Une fonction T-périodique s’étudie sur '
                'un intervalle de longueur T.</p><div class="fig"><svg viewBox="0 0 660 260" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Parité et symétries" font-family="Spectral, '
                'system-ui, sans-serif" font-size="22"><rect width="660" height="260" fill="#fff" rx="10"/><text '
                'x="165" y="28" text-anchor="middle" fill="#1d2540" font-weight="700">f(x) = x² − 4x + 1 : axe x = '
                '2</text><line x1="10" y1="160" x2="300" y2="160" stroke="#5b6785" stroke-width="1.5"/><line x1="120" '
                'y1="45" x2="120" y2="235" stroke="#5b6785" stroke-width="1.5"/><path d="M103.5,109.6 L106.0,114.2 '
                'L108.6,118.7 L111.1,123.2 L113.6,127.5 L116.2,131.7 L118.7,135.9 L121.2,139.9 L123.7,143.9 '
                'L126.3,147.7 L128.8,151.5 L131.3,155.2 L133.9,158.8 L136.4,162.3 L138.9,165.7 L141.4,169.0 '
                'L144.0,172.2 L146.5,175.3 L149.0,178.3 L151.6,181.3 L154.1,184.1 L156.6,186.8 L159.2,189.5 '
                'L161.7,192.1 L164.2,194.5 L166.8,196.9 L169.3,199.2 L171.8,201.4 L174.3,203.5 L176.9,205.5 '
                'L179.4,207.4 L181.9,209.2 L184.5,210.9 L187.0,212.5 L189.5,214.1 L192.1,215.5 L194.6,216.9 '
                'L197.1,218.1 L199.6,219.3 L202.2,220.4 L204.7,221.3 L207.2,222.2 L209.8,223.0 L212.3,223.7 '
                'L214.8,224.3 L217.3,224.8 L219.9,225.3 L222.4,225.6 L224.9,225.8 L227.5,226.0 L230.0,226.0 '
                'L232.5,226.0 L235.1,225.8 L237.6,225.6 L240.1,225.3 L242.7,224.8 L245.2,224.3 L247.7,223.7 '
                'L250.2,223.0 L252.8,222.2 L255.3,221.3 L257.8,220.4 L260.4,219.3 L262.9,218.1 L265.4,216.9 '
                'L268.0,215.5 L270.5,214.1 L273.0,212.5 L275.5,210.9 L278.1,209.2 L280.6,207.4 L283.1,205.5 '
                'L285.7,203.5 L288.2,201.4 L290.7,199.2 L293.2,196.9 L295.8,194.5 L298.3,192.1 L300.8,189.5 '
                'L303.4,186.8 L305.9,184.1 L308.4,181.3 L311.0,178.3 L313.5,175.3 L316.0,172.2 L318.5,169.0 '
                'L321.1,165.7 L323.6,162.3 L326.1,158.8 L328.7,155.2 L331.2,151.5 L333.7,147.7 L336.3,143.9 '
                'L338.8,139.9 L341.3,135.9 L343.8,131.7 L346.4,127.5 L348.9,123.2 L351.4,118.7 L354.0,114.2 '
                'L356.5,109.6" fill="none" stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/><line x1="230" '
                'y1="45" x2="230" y2="235" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 5"/><text x="230" '
                'y="252" text-anchor="middle" fill="#c0392b" font-weight="700">x = 2</text><text x="500" y="28" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">g(x) = x³ − x : centre O</text><line x1="380" '
                'y1="140" x2="640" y2="140" stroke="#5b6785" stroke-width="1.5"/><line x1="500" y1="45" x2="500" '
                'y2="235" stroke="#5b6785" stroke-width="1.5"/><path d="M391.5,205.2 L393.7,199.6 L395.8,194.2 '
                'L398.0,189.1 L400.2,184.2 L402.4,179.6 L404.5,175.2 L406.7,171.1 L408.9,167.2 L411.0,163.5 '
                'L413.2,160.0 L415.4,156.7 L417.5,153.7 L419.7,150.9 L421.9,148.2 L424.1,145.8 L426.2,143.5 '
                'L428.4,141.4 L430.6,139.5 L432.7,137.8 L434.9,136.2 L437.1,134.8 L439.2,133.6 L441.4,132.5 '
                'L443.6,131.5 L445.8,130.7 L447.9,130.0 L450.1,129.5 L452.3,129.1 L454.4,128.7 L456.6,128.5 '
                'L458.8,128.5 L460.9,128.5 L463.1,128.6 L465.3,128.8 L467.4,129.1 L469.6,129.4 L471.8,129.9 '
                'L474.0,130.4 L476.1,131.0 L478.3,131.6 L480.5,132.3 L482.6,133.0 L484.8,133.8 L487.0,134.6 '
                'L489.1,135.5 L491.3,136.3 L493.5,137.2 L495.7,138.1 L497.8,139.1 L500.0,140.0 L502.2,140.9 '
                'L504.3,141.9 L506.5,142.8 L508.7,143.7 L510.9,144.5 L513.0,145.4 L515.2,146.2 L517.4,147.0 '
                'L519.5,147.7 L521.7,148.4 L523.9,149.0 L526.0,149.6 L528.2,150.1 L530.4,150.6 L532.5,150.9 '
                'L534.7,151.2 L536.9,151.4 L539.1,151.5 L541.2,151.5 L543.4,151.5 L545.6,151.3 L547.7,150.9 '
                'L549.9,150.5 L552.1,150.0 L554.2,149.3 L556.4,148.5 L558.6,147.5 L560.8,146.4 L562.9,145.2 '
                'L565.1,143.8 L567.3,142.2 L569.4,140.5 L571.6,138.6 L573.8,136.5 L576.0,134.2 L578.1,131.8 '
                'L580.3,129.1 L582.5,126.3 L584.6,123.3 L586.8,120.0 L589.0,116.5 L591.1,112.8 L593.3,108.9 '
                'L595.5,104.8 L597.6,100.4 L599.8,95.8 L602.0,90.9 L604.2,85.8 L606.3,80.4 L608.5,74.8" fill="none" '
                'stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/><circle cx="500" cy="140" r="7" '
                'fill="#c0392b"/><text x="520" y="165" text-anchor="middle" fill="#c0392b" '
                'font-weight="700">O</text></svg><p class="cap">À gauche : axe de symétrie d’une parabole ; à droite : '
                'centre de symétrie d’une fonction impaire.</p></div>'),
               ('Sens de variation',
                '<p>Pour montrer que f est croissante sur I, on prend x₁ &lt; x₂ dans I et on étudie le signe de f(x₂) '
                '− f(x₁), souvent après factorisation par (x₂ − x₁).</p>'),
               ('Composition et extremums',
                '<p>Si u est croissante sur I et v croissante sur u(I), alors v∘u est croissante sur I. Si u est '
                'décroissante et v croissante, v∘u est décroissante.</p>')],
  'exemples': [('Exemple résolu 1 : ensembles de définition',
                '<p>f(x) = √(x − 1)/(x − 3) : x ≥ 1 et x ≠ 3, donc <span class="hl">D_f = [1 ; 3[ ∪ ]3 ; +∞[</span>. '
                'g(x) = √(x² − 4) : x² ≥ 4, donc <span class="hl">D_g = ]−∞ ; −2] ∪ [2 ; +∞[</span>.</p>'),
               ('Exemple résolu 2 : parité et périodicité',
                '<p>f(x) = x³ − x : D = ℝ, f(−x) = −x³ + x = −f(x) : impaire. g(x) = x²/(x² + 1) : g(−x) = g(x) : '
                'paire. h(x) = cos 2x : h(x + π) = cos(2x + 2π) = h(x) : période π.</p>'),
               ('Exemple résolu 3 : variation et axe de symétrie',
                '<p>f(x) = x² − 4x + 1. Pour x₁ &lt; x₂ ≤ 2 : f(x₂) − f(x₁) = (x₂ − x₁)(x₂ + x₁ − 4) &lt; 0 car x₁ + '
                'x₂ &lt; 4 : f est décroissante sur ]−∞ ; 2]. Son minimum est f(2) = 4 − 8 + 1 = <span '
                'class="hl">−3</span>.</p><p>Axe x = 2 : f(4 − x) = (4 − x)² − 4(4 − x) + 1 = x² − 4x + 1 = '
                'f(x).</p>')],
  'methode': ['Domaine : lister toutes les conditions (≠ 0, ≥ 0) puis les intersecter.',
              'Parité : calculer f(−x) et comparer à f(x) ou −f(x), après avoir vérifié la symétrie du domaine.',
              'Variation par définition : factoriser f(x₂) − f(x₁) et étudier son signe.',
              'Extremum : le prouver par une inégalité valable pour tout x.'],
  'pieges': ['Oublier de vérifier que le domaine est <b>symétrique</b> avant de parler de parité.',
             'Écrire f(x₂) − f(x₁) &gt; 0 sans justifier le signe du facteur restant.',
             'Confondre « pas paire » et « impaire » : une fonction peut n’être ni l’une ni l’autre.'],
  'exercices': [('Ensemble de définition de f(x) = √(2 − x)/(x + 1).',
                 '<p>2 − x ≥ 0 et x ≠ −1 : <b>D = ]−∞ ; −1[ ∪ ]−1 ; 2]</b>.</p>'),
                ('Parité de h(x) = x/(x² + 1).',
                 '<p>D = ℝ (x² + 1 &gt; 0) et h(−x) = −x/(x² + 1) = −h(x) : <b>impaire</b>.</p>'),
                ('Montrer que f(x) = (2x + 1)/(x − 1) est décroissante sur ]1 ; +∞[.',
                 '<p>f(x) = 2 + 3/(x − 1). Pour 1 &lt; x₁ &lt; x₂ : f(x₂) − f(x₁) = 3(x₁ − x₂)/((x₁ − 1)(x₂ − 1)) &lt; '
                 '0. <b>f est décroissante</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 5',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'limites-continuite',
  'titre': 'Limites et continuité',
  'ico': '∞',
  'c1': '#c0392b',
  'c2': '#ec7063',
  'retenir': ['En ±∞, une fraction rationnelle a la même limite que le quotient de ses <span class="hl">termes de plus '
              'haut degré</span>.',
              '<span class="hl">lim (sin x)/x = 1</span> et <span class="hl">lim (1 − cos x)/x² = 1/2</span> quand x → '
              '0.',
              'Théorème des gendarmes : si u ≤ f ≤ v et u, v tendent vers ℓ, alors f tend vers ℓ.',
              '<span class="hl">f continue en a</span> ⇔ lim_{x→a} f(x) = f(a). Les polynômes, fractions rationnelles, '
              'racines sont continus sur leur domaine.',
              '<span class="hl">Théorème des valeurs intermédiaires</span> : f continue sur [a ; b], k entre f(a) et '
              'f(b) ⇒ f(x) = k a une solution dans [a ; b] ; si f est de plus strictement monotone, la solution est '
              'unique.'],
  'formules': [['<span class="dt">Asymptote verticale</span>', 'lim_{x→a} f(x) = ±∞ ⇒ <span class="hl">x = a</span>'],
               ['<span class="dt">Asymptote horizontale</span>', 'lim_{x→±∞} f(x) = ℓ ⇒ <span class="hl">y = ℓ</span>'],
               ['<span class="dt">Asymptote oblique</span>',
                'lim [f(x) − (ax + b)] = 0 ⇒ <span class="hl">y = ax + b</span>'],
               ['<span class="dt">Formes indéterminées</span>', '∞ − ∞ ; 0 × ∞ ; ∞/∞ ; 0/0'],
               ['<span class="dt">Quantité conjuguée</span>', '<span class="hl">(√A − √B)(√A + √B) = A − B</span>'],
               ['<span class="dt">Limite de (sin x)/x</span>', '<span class="hl">1</span> en 0']],
  'vocab': ['<b>Limite finie ou infinie</b> en a ou en ±∞.',
            '<b>Forme indéterminée</b> : cas où l’on ne peut pas conclure directement.',
            '<b>Asymptote</b> : droite dont la courbe se rapproche à l’infini.',
            '<b>Continuité</b> : « on peut tracer la courbe sans lever le crayon ».',
            '<b>Valeur intermédiaire</b> : toute valeur entre f(a) et f(b) est atteinte.'],
  'sections': [('Calculer une limite',
                '<p>On applique les limites usuelles et les opérations. En cas de forme indéterminée : factoriser par '
                'le terme dominant (en ±∞), simplifier (en un point), ou multiplier par la quantité conjuguée '
                '(racines).</p>'),
               ('Asymptotes',
                '<p>Pour une asymptote oblique d’une fraction rationnelle, on effectue la division euclidienne : f(x) '
                '= ax + b + r(x) avec r(x) → 0 en ±∞.</p><div class="fig"><svg viewBox="0 0 640 330" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Courbe de f avec asymptotes" '
                'font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="330" '
                'fill="#fff" rx="10"/><line x1="10" y1="190" x2="630" y2="190" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="200" y1="30" x2="200" y2="320" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="242" y1="30" x2="242" y2="320" stroke="#c0392b" stroke-width="2" '
                'stroke-dasharray="7 5"/><line x1="32" y1="232" x2="410" y2="106" stroke="#7d3c98" stroke-width="2" '
                'stroke-dasharray="7 5"/><path d="M256.7,97.1 L258.3,102.5 L259.9,106.8 L261.5,110.3 L263.1,113.2 '
                'L264.7,115.6 L266.3,117.6 L267.9,119.3 L269.5,120.8 L271.1,122.0 L272.7,123.0 L274.3,123.9 '
                'L275.9,124.7 L277.5,125.3 L279.1,125.9 L280.7,126.3 L282.3,126.7 L283.9,127.0 L285.5,127.2 '
                'L287.1,127.4 L288.7,127.5 L290.3,127.6 L291.9,127.7 L293.5,127.7 L295.1,127.7 L296.7,127.6 '
                'L298.3,127.6 L299.9,127.5 L301.5,127.3 L303.1,127.2 L304.7,127.0 L306.3,126.8 L307.9,126.6 '
                'L309.5,126.4 L311.1,126.2 L312.7,126.0 L314.3,125.7 L315.9,125.4 L317.5,125.1 L319.1,124.9 '
                'L320.8,124.5 L322.4,124.2 L324.0,123.9 L325.6,123.6 L327.2,123.3 L328.8,122.9 L330.4,122.6 '
                'L332.0,122.2 L333.6,121.8 L335.2,121.5 L336.8,121.1 L338.4,120.7 L340.0,120.3 L341.6,120.0 '
                'L343.2,119.6 L344.8,119.2 L346.4,118.8 L348.0,118.4 L349.6,117.9 L351.2,117.5 L352.8,117.1 '
                'L354.4,116.7 L356.0,116.3 L357.6,115.8 L359.2,115.4 L360.8,115.0 L362.4,114.5 L364.0,114.1 '
                'L365.6,113.7 L367.2,113.2 L368.8,112.8 L370.4,112.3 L372.0,111.9 L373.6,111.4 L375.2,111.0 '
                'L376.8,110.5 L378.4,110.1 L380.0,109.6 L381.6,109.1 L383.2,108.7 L384.8,108.2" fill="none" '
                'stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/><path d="M65.6,225.8 L67.6,225.2 '
                'L69.6,224.6 L71.6,224.0 L73.6,223.4 L75.6,222.8 L77.6,222.2 L79.6,221.6 L81.6,221.0 L83.6,220.4 '
                'L85.7,219.8 L87.7,219.2 L89.7,218.6 L91.7,218.0 L93.7,217.4 L95.7,216.8 L97.7,216.2 L99.7,215.6 '
                'L101.7,215.1 L103.7,214.5 L105.7,213.9 L107.7,213.3 L109.7,212.8 L111.7,212.2 L113.7,211.6 '
                'L115.7,211.1 L117.7,210.5 L119.7,210.0 L121.8,209.4 L123.8,208.9 L125.8,208.3 L127.8,207.8 '
                'L129.8,207.3 L131.8,206.7 L133.8,206.2 L135.8,205.7 L137.8,205.2 L139.8,204.7 L141.8,204.2 '
                'L143.8,203.7 L145.8,203.2 L147.8,202.8 L149.8,202.3 L151.8,201.8 L153.8,201.4 L155.8,201.0 '
                'L157.9,200.5 L159.9,200.1 L161.9,199.7 L163.9,199.3 L165.9,199.0 L167.9,198.6 L169.9,198.3 '
                'L171.9,198.0 L173.9,197.7 L175.9,197.4 L177.9,197.1 L179.9,196.9 L181.9,196.7 L183.9,196.5 '
                'L185.9,196.4 L187.9,196.3 L189.9,196.3 L191.9,196.3 L194.0,196.4 L196.0,196.5 L198.0,196.7 '
                'L200.0,197.0 L202.0,197.4 L204.0,197.9 L206.0,198.5 L208.0,199.3 L210.0,200.2 L212.0,201.4 '
                'L214.0,202.8 L216.0,204.6 L218.0,206.8 L220.0,209.5 L222.0,212.8 L224.0,217.1 L226.0,222.6" '
                'fill="none" stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/><text x="248" y="46" '
                'text-anchor="start" fill="#c0392b" font-weight="700">x = 1</text><text x="590" y="70" '
                'text-anchor="end" fill="#7d3c98" font-weight="700">y = 2x + 2</text></svg><p class="cap">Courbe de '
                'f(x) = (2x² + 1)/(x − 1) avec ses deux asymptotes.</p></div>'),
               ('Continuité et théorème des valeurs intermédiaires',
                '<p>Pour prouver qu’une équation f(x) = 0 a une solution unique dans [a ; b] : montrer que f est '
                'continue et strictement monotone, puis que f(a) et f(b) sont de signes contraires. On peut alors '
                'encadrer la solution par balayage.</p>')],
  'exemples': [('Exemple résolu 1 : limites',
                '<p>lim_{x→+∞} (3x² − x + 1)/(x² + 2) = lim 3x²/x² = <span class="hl">3</span>.</p><p>lim_{x→2} (x² − '
                '4)/(x − 2) = lim (x + 2) = <span class="hl">4</span>.</p><p>√(x² + 1) − x = 1/(√(x² + 1) + x) → <span '
                'class="hl">0</span> en +∞ (quantité conjuguée).</p><p>|(sin x)/x| ≤ 1/x → 0 : lim_{x→+∞} (sin x)/x = '
                '0 (gendarmes).</p>'),
               ('Exemple résolu 2 : asymptotes',
                '<p>f(x) = (2x² + 1)/(x − 1). On a 2x² + 1 = (x − 1)(2x + 2) + 3, donc <span class="hl">f(x) = 2x + 2 '
                '+ 3/(x − 1)</span>. Asymptote verticale x = 1 ; asymptote oblique y = 2x + 2 (car 3/(x − 1) → 0). '
                'Position : f(x) − (2x + 2) = 3/(x − 1) est positif pour x &gt; 1 (courbe au-dessus) et négatif pour x '
                '&lt; 1.</p>'),
               ('Exemple résolu 3 : théorème des valeurs intermédiaires',
                '<p>f(x) = x³ + x − 1. f est continue et strictement croissante (f′ = 3x² + 1 &gt; 0), f(0) = −1 &lt; '
                '0 et f(1) = 1 &gt; 0 : il existe une unique solution α dans ]0 ; 1[. Balayage : f(0,6) = −0,184 &lt; '
                '0 et f(0,7) = 0,043 &gt; 0, donc 0,6 &lt; α &lt; 0,7 ; f(0,68) ≈ −0,0056 et f(0,69) ≈ 0,0185 donnent '
                '<span class="hl">0,68 &lt; α &lt; 0,69</span>.</p>')],
  'methode': ['Limite en ±∞ d’une fraction rationnelle : termes de plus haut degré.',
              'Forme 0/0 : factoriser et simplifier. Forme ∞ − ∞ avec racines : quantité conjuguée.',
              'Asymptote oblique : division euclidienne, puis étude du signe du reste.',
              'Solution unique d’une équation : continuité + stricte monotonie + changement de signe.'],
  'pieges': ['Appliquer « ∞ − ∞ = 0 » ou « ∞/∞ = 1 » : ce sont des formes indéterminées.',
             'Oublier de justifier la <b>stricte monotonie</b> pour l’unicité.',
             'Confondre asymptote horizontale (limite finie) et oblique.',
             'Conclure avec le seul changement de signe sans continuité.'],
  'exercices': [('Calculer lim_{x→+∞} (2x³ − x)/(x³ + 1).',
                 '<p>On garde les termes dominants : 2x³/x³ = 2. <b>Limite = 2</b>.</p>'),
                ('Calculer lim_{x→1} (x² − 1)/(x² − 3x + 2).',
                 '<p>x² − 1 = (x − 1)(x + 1) et x² − 3x + 2 = (x − 1)(x − 2). Pour x ≠ 1 le quotient vaut (x + 1)/(x − '
                 '2), de limite 2/(−1) = <b>−2</b>.</p>'),
                ('Montrer que x⁵ + x − 3 = 0 a une unique solution dans ]1 ; 2[.',
                 '<p>f(x) = x⁵ + x − 3 est continue, f′ = 5x⁴ + 1 &gt; 0 donc strictement croissante ; f(1) = −1 &lt; '
                 '0 et f(2) = 31 &gt; 0. Par le TVI : <b>une unique solution</b> dans ]1 ; 2[.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 6',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'suites-numeriques',
  'titre': 'Suites numériques',
  'ico': '🔢',
  'c1': '#117a65',
  'c2': '#52be80',
  'retenir': ['<span class="hl">Arithmétique</span> (raison r) : u_{n+1} = u_n + r ; <span class="hl">u_n = u_p + (n − '
              'p)r</span> ; somme = <span class="hl">\\(N\\times\\dfrac{\\text{premier terme}+\\text{dernier '
              'terme}}{2}\\)</span> (N = nombre de termes).',
              '<span class="hl">Géométrique</span> (raison q) : u_{n+1} = q u_n ; <span class="hl">u_n = u_p '
              'q^{n−p}</span> ; somme = <span class="hl">\\(\\text{premier '
              'terme}\\times\\dfrac{1-q^{N}}{1-q}\\)</span> (q ≠ 1, N = nombre de termes).',
              'Monotonie : étudier le signe de <span class="hl">u_{n+1} − u_n</span> (ou comparer u_{n+1}/u_n à 1 si '
              'u_n &gt; 0).',
              '<span class="hl">Raisonnement par récurrence</span> : initialisation, hérédité, conclusion.',
              'Suite géométrique de raison q : converge vers 0 si |q| &lt; 1 ; diverge si q &gt; 1 (u₀ &gt; 0).'],
  'formules': [['<span class="dt">Terme général arithmétique</span>', '<span class="hl">u_n = u_0 + nr</span>'],
               ['<span class="dt">Somme 0 à n</span>', '<span class="hl">(n + 1)(u_0 + u_n)/2</span>'],
               ['<span class="dt">Terme général géométrique</span>', '<span class="hl">u_n = u_0 q^n</span>'],
               ['<span class="dt">Somme géométrique 0 à n</span>', '<span class="hl">u_0 (1 − q^{n+1})/(1 − q)</span>'],
               ['<span class="dt">Somme des n premiers entiers</span>',
                '<span class="hl">1 + 2 + … + n = n(n + 1)/2</span>'],
               ['<span class="dt">Suite bornée</span>', 'm ≤ u_n ≤ M pour tout n']],
  'vocab': ['<b>Suite</b> : fonction de ℕ dans ℝ, notée (u_n).',
            '<b>Raison</b> d’une suite arithmétique ou géométrique.',
            '<b>Suite monotone</b> : croissante ou décroissante.',
            '<b>Suite convergente</b> : a une limite finie.',
            '<b>Récurrence</b> : démonstration d’une propriété pour tous les entiers.'],
  'sections': [('Suites arithmétiques et géométriques',
                '<p>Pour reconnaître une suite arithmétique, on montre que u_{n+1} − u_n est constant ; une suite '
                'géométrique, que u_{n+1}/u_n est constant (ou u_{n+1} = q u_n).</p>'),
               ('Monotonie, suites bornées et récurrence',
                '<p><b>Récurrence</b> : on prouve P(0) (ou P(n₀)), puis « P(n) ⇒ P(n + 1) » pour tout n ≥ n₀. On '
                'conclut que P(n) est vraie pour tout n ≥ n₀.</p>'),
               ('Convergence',
                '<p>Une suite croissante et majorée converge. Une suite géométrique (q^n) converge vers 0 si −1 &lt; q '
                '&lt; 1. Pour une suite du type u_{n+1} = a u_n + b, on pose w_n = u_n − ℓ où ℓ vérifie ℓ = aℓ + b : '
                '(w_n) est géométrique de raison a.</p><div class="fig"><svg viewBox="0 0 640 280" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Termes de la suite u_n = 2 − (1/2)^n" '
                'font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="280" '
                'fill="#fff" rx="10"/><line x1="40" y1="245" x2="620" y2="245" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="70" y1="20" x2="70" y2="255" stroke="#5b6785" stroke-width="1.5"/><line '
                'x1="70" y1="45" x2="620" y2="45" stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/><text '
                'x="600" y="71" text-anchor="end" fill="#c0392b" font-weight="700">y = 2</text><circle cx="90" '
                'cy="145.0" r="7" fill="#0e6655"/><text x="90" y="267" text-anchor="middle" font-size="16" '
                'fill="#5b6785">0</text><circle cx="148" cy="95.0" r="7" fill="#0e6655"/><text x="148" y="267" '
                'text-anchor="middle" font-size="16" fill="#5b6785">1</text><circle cx="206" cy="70.0" r="7" '
                'fill="#0e6655"/><text x="206" y="267" text-anchor="middle" font-size="16" '
                'fill="#5b6785">2</text><circle cx="264" cy="57.5" r="7" fill="#0e6655"/><text x="264" y="267" '
                'text-anchor="middle" font-size="16" fill="#5b6785">3</text><circle cx="322" cy="51.2" r="7" '
                'fill="#0e6655"/><text x="322" y="267" text-anchor="middle" font-size="16" '
                'fill="#5b6785">4</text><circle cx="380" cy="48.1" r="7" fill="#0e6655"/><text x="380" y="267" '
                'text-anchor="middle" font-size="16" fill="#5b6785">5</text><circle cx="438" cy="46.6" r="7" '
                'fill="#0e6655"/><text x="438" y="267" text-anchor="middle" font-size="16" '
                'fill="#5b6785">6</text><circle cx="496" cy="45.8" r="7" fill="#0e6655"/><text x="496" y="267" '
                'text-anchor="middle" font-size="16" fill="#5b6785">7</text><circle cx="554" cy="45.4" r="7" '
                'fill="#0e6655"/><text x="554" y="267" text-anchor="middle" font-size="16" '
                'fill="#5b6785">8</text><text x="330" y="24" text-anchor="middle" fill="#1d2540" font-weight="700">u₀ '
                '= 1, u₁ = 1,5, u₂ = 1,75, … → 2</text></svg><p class="cap">La suite u_n = 2 − (1/2)ⁿ est croissante '
                'et converge vers 2.</p></div>')],
  'exemples': [('Exemple résolu 1 : formules et sommes',
                '<p>Arithmétique u₀ = 3, r = 4 : u_n = 3 + 4n, u₉ = 39, et u₀ + … + u₉ = 10 × (3 + 39)/2 = <span '
                'class="hl">210</span>.</p><p>Géométrique v₀ = 2, q = 3 : v₅ = 2 × 3⁵ = 486 et v₀ + … + v₅ = 2(3⁶ − '
                '1)/(3 − 1) = <span class="hl">728</span>.</p>'),
               ('Exemple résolu 2 : une récurrence',
                '<p>Démontrer que 1 + 2 + … + n = n(n + 1)/2. Initialisation : n = 1, 1 = 1×2/2. Hérédité : si 1 + … + '
                'n = n(n + 1)/2, alors 1 + … + n + (n + 1) = n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2. La propriété est '
                'donc vraie pour tout n ≥ 1.</p>'),
               ('Exemple résolu 3 : u_{n+1} = 2u_n + 1',
                '<p>u₀ = 0. Posons w_n = u_n + 1 : w_{n+1} = 2u_n + 2 = 2w_n, donc (w_n) est géométrique de raison 2 '
                'et w₀ = 1. Ainsi w_n = 2ⁿ et <span class="hl">u_n = 2ⁿ − 1</span>. Contrôle : u₁ = 1, u₂ = 3, u₃ = '
                '7.</p>'),
               ('Exemple résolu 4 : monotonie et limite',
                '<p>u_n = (n + 1)/(n + 2). Alors u_{n+1} − u_n = (n + 2)/(n + 3) − (n + 1)/(n + 2) = ((n + 2)² − (n + '
                '1)(n + 3))/((n + 2)(n + 3)) = 1/((n + 2)(n + 3)) &gt; 0 : <span class="hl">croissante</span>. De plus '
                'u_n &lt; 1, et u_n = 1 − 1/(n + 2) → 1.</p>')],
  'methode': ['Nature d’une suite : calculer u_{n+1} − u_n puis u_{n+1}/u_n.',
              'Suite auxiliaire : poser w_n = u_n − ℓ pour se ramener à une suite géométrique.',
              'Récurrence : rédiger initialisation, hérédité, conclusion.',
              'Limite : reconnaître une suite de référence ou un encadrement.'],
  'pieges': ['Oublier l’<b>initialisation</b> dans une récurrence.',
             'Se tromper sur le <b>nombre de termes</b> d’une somme (de 0 à n : n + 1 termes).',
             'Écrire u_n = u₀ + n r avec le mauvais rang de départ.',
             'Confondre (−1)ⁿ (qui ne converge pas) et q^n avec |q| &lt; 1.'],
  'exercices': [('(u_n) arithmétique avec u₃ = 11 et u₇ = 23. Déterminer r, u₀ et u_n.',
                 '<p>4r = 23 − 11 = 12, donc <b>r = 3</b>. u₀ = 11 − 3×3 = <b>2</b>, et <b>u_n = 2 + 3n</b>.</p>'),
                ('(v_n) géométrique de termes positifs avec v₂ = 12 et v₄ = 48. Calculer q, v₀ et v₀ + … + v₅.',
                 '<p>q² = 48/12 = 4 et q &gt; 0 : <b>q = 2</b>. v₀ = 12/4 = <b>3</b>. Somme = 3(2⁶ − 1) = '
                 '<b>189</b>.</p>'),
                ('u₀ = 1 et u_{n+1} = u_n/2 + 1. Montrer que u_n &lt; 2, puis calculer u_n.',
                 '<p>Initialisation : u₀ = 1 &lt; 2. Hérédité : si u_n &lt; 2, alors u_{n+1} &lt; 1 + 1 = '
                 '2.</p><p>Pour w_n = u_n − 2 : w_{n+1} = u_n/2 − 1 = w_n/2, géométrique de raison 1/2 avec w₀ = −1. '
                 'Donc <b>u_n = 2 − (1/2)ⁿ</b>, de limite 2.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 7',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'transformations-isometries',
  'titre': 'Transformations ponctuelles et isométries',
  'ico': '🔄',
  'c1': '#2874a6',
  'c2': '#85c1e9',
  'retenir': ['Une <span class="hl">transformation</span> du plan associe à chaque point M un unique point M′ ; elle '
              'est <span class="hl">bijective</span>.',
              'Une <span class="hl">isométrie</span> conserve les distances (donc les angles non orientés, le '
              'parallélisme, les aires).',
              '<span class="hl">Translation</span> de vecteur u(a ; b) : (x ; y) ↦ (x + a ; y + b). <span '
              'class="hl">Symétrie centrale</span> de centre I(a ; b) : (x ; y) ↦ (2a − x ; 2b − y).',
              '<span class="hl">Symétries axiales</span> : axe Ox : (x ; −y) ; axe Oy : (−x ; y) ; axe y = x : (y ; '
              'x). <span class="hl">Rotation</span> de centre O, angle π/2 : (−y ; x).',
              '<span class="hl">Homothétie</span> de centre O, rapport k : (x ; y) ↦ (kx ; ky) ; elle multiplie les '
              'longueurs par |k| et conserve les angles (ce n’est pas une isométrie si |k| ≠ 1).'],
  'formules': [['<span class="dt">Translation t_u</span>', '<span class="hl">M′ = M + u</span>'],
               ['<span class="dt">Symétrie centrale s_I</span>', '<span class="hl">M′ = 2I − M</span>'],
               ['<span class="dt">Rotation d’angle θ, centre O</span>',
                '<span class="hl">x′ = x cos θ − y sin θ ; y′ = x sin θ + y cos θ</span>'],
               ['<span class="dt">Homothétie h(O ; k)</span>', '<span class="hl">OM′⃗ = k OM⃗</span>'],
               ['<span class="dt">Composée s_J∘s_I</span>', 'translation de vecteur <span class="hl">2 IJ⃗</span>'],
               ['<span class="dt">Effet sur les longueurs</span>', 'isométrie : × 1 ; homothétie : × |k|']],
  'vocab': ['<b>Transformation ponctuelle</b>.',
            '<b>Isométrie</b> : conserve les distances.',
            '<b>Point invariant</b> : M′ = M.',
            '<b>Image</b> d’une figure : ensemble des images de ses points.',
            '<b>Expression analytique</b> : formules donnant x′ et y′.'],
  'sections': [('Les transformations usuelles',
                '<p>Translation, symétrie centrale, symétries axiales, rotations et homothéties s’expriment simplement '
                'dans un repère orthonormé. Pour une symétrie centrale de centre I, I est le milieu de [MM′]. Pour une '
                'rotation de centre O et d’angle θ, OM′ = OM et (OM⃗ ; OM′⃗) = θ.</p><div class="fig"><svg viewBox="0 '
                '0 640 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Triangle et son image par la '
                'rotation de centre O et d\'angle 90°" font-family="Spectral, system-ui, sans-serif" '
                'font-size="22"><rect width="640" height="320" fill="#fff" rx="10"/><line x1="20" y1="170" x2="620" '
                'y2="170" stroke="#5b6785" stroke-width="1.5"/><line x1="320" y1="15" x2="320" y2="315" '
                'stroke="#5b6785" stroke-width="1.5"/><path d="M365.0,147.5 L455.0,147.5 L387.5,71.0 Z" fill="#d5f5e3" '
                'stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round" opacity=".9"/><path d="M297.5,125.0 '
                'L297.5,35.0 L221.0,102.5 Z" fill="#d6eaf8" stroke="#1b5fc4" stroke-width="3.5" '
                'stroke-linejoin="round" opacity=".9"/><circle cx="320" cy="170" r="7" fill="#c0392b"/><text x="334" '
                'y="194" text-anchor="middle" fill="#c0392b" font-weight="700">O</text><text x="387.5" '
                'y="58.999999999999986" text-anchor="middle" fill="#0e6655" font-weight="700">ABC</text><text '
                'x="221.0" y="90.5" text-anchor="middle" fill="#1b5fc4" font-weight="700">A′B′C′</text><text x="320" '
                'y="30" text-anchor="middle" fill="#1d2540" font-weight="700">(x ; y) ↦ (−y ; x)  : rotation d’un '
                'quart de tour</text></svg><p class="cap">Image d’un triangle par la rotation de centre O et d’angle '
                'π/2.</p></div>'),
               ('Propriétés des isométries',
                '<p>Une isométrie conserve les distances, les angles, l’alignement, le milieu, les aires. L’image '
                'd’une droite est une droite, l’image d’un cercle de centre Ω et de rayon R est le cercle de centre Ω′ '
                'et de même rayon R.</p>'),
               ('Composition',
                '<p>La composée de deux isométries est une isométrie. La composée de deux symétries centrales de '
                'centres I et J est la translation de vecteur 2IJ⃗ : s_I(M) = 2I − M, puis s_J(2I − M) = 2J − 2I + '
                'M.</p>')],
  'exemples': [('Exemple résolu 1 : images de points',
                '<p>Rotation de centre O et d’angle π/2 : A(3 ; 1) a pour image A′(−1 ; 3). Symétrie centrale de '
                'centre I(2 ; −1) : l’image de (5 ; 3) est (4 − 5 ; −2 − 3) = <span class="hl">(−1 ; −5)</span>.</p>'),
               ('Exemple résolu 2 : image d’une droite',
                '<p>D : y = 2x + 1. Translation de vecteur (1 ; 3) : x′ = x + 1, y′ = y + 3, donc y′ − 3 = 2(x′ − 1) + '
                '1 et <span class="hl">y′ = 2x′ + 2</span>.</p><p>Symétrie d’axe Ox : (x ; y) ↦ (x ; −y), donc −y′ = '
                '2x′ + 1 et <span class="hl">y′ = −2x′ − 1</span>.</p><p>Rotation d’angle π/2 : x′ = −y, y′ = x, donc '
                'x = y′, y = −x′ et −x′ = 2y′ + 1, soit <span class="hl">y′ = −x′/2 − 1/2</span>.</p>'),
               ('Exemple résolu 3 : image d’un cercle',
                '<p>Cercle de centre (1 ; 0) et de rayon 2, translation de vecteur (3 ; 1) : cercle de centre <span '
                'class="hl">(4 ; 1)</span> et de rayon 2 : (x − 4)² + (y − 1)² = 4.</p>')],
  'methode': ['Exprimer la transformation en coordonnées : x′ et y′ en fonction de x et y.',
              'Image d’une courbe : exprimer x et y en fonction de x′ et y′, puis remplacer dans l’équation.',
              'Image d’un cercle par une isométrie : image du centre, même rayon.',
              'Composée : appliquer les transformations dans l’ordre, de droite à gauche.'],
  'pieges': ['Inverser l’ordre dans une composée.',
             'Oublier de renommer x′ et y′ en x et y à la fin de l’image d’une courbe.',
             'Croire qu’une homothétie conserve les longueurs.',
             'Confondre symétrie centrale (rotation de π) et symétrie axiale.'],
  'exercices': [('Rotation de centre O et d’angle −π/2 : (x ; y) ↦ (y ; −x). Image de (2 ; 5) ?',
                 '<p>(5 ; −2). <b>Image : (5 ; −2)</b>.</p>'),
                ('Image du point (5 ; 3) par la symétrie centrale de centre (2 ; −1).',
                 '<p>(2×2 − 5 ; 2×(−1) − 3) = <b>(−1 ; −5)</b>.</p>'),
                ('Image de la droite y = x + 1 par la translation de vecteur (2 ; 0).',
                 '<p>x′ = x + 2 et y′ = y, donc y′ = (x′ − 2) + 1 : <b>y = x − 1</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 8',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'derivation',
  'titre': 'Dérivation',
  'ico': '📉',
  'c1': '#a04000',
  'c2': '#eb984e',
  'retenir': ['Nombre dérivé : <span class="hl">f′(a) = lim_{h→0} (f(a + h) − f(a))/h</span> ; c’est le <span '
              'class="hl">coefficient directeur de la tangente</span> en a.',
              'Tangente en a : <span class="hl">y = f′(a)(x − a) + f(a)</span>.',
              '<span class="hl">(u + v)′ = u′ + v′</span> ; <span class="hl">(uv)′ = u′v + uv′</span> ; <span '
              'class="hl">(u/v)′ = (u′v − uv′)/v²</span> ; <span class="hl">(uⁿ)′ = n uⁿ⁻¹ u′</span>.',
              'Dérivées usuelles : (xⁿ)′ = n xⁿ⁻¹ ; (√x)′ = 1/(2√x) ; (1/x)′ = −1/x² ; (sin x)′ = cos x ; (cos x)′ = '
              '−sin x.',
              'Si f′ &gt; 0 sur I, f est <span class="hl">strictement croissante</span> ; si f′ &lt; 0, <span '
              'class="hl">strictement décroissante</span> ; un extremum local a lieu où f′ s’annule en changeant de '
              'signe.'],
  'formules': [['<span class="dt">Dérivée de la composée</span>', '<span class="hl">(g∘u)′ = u′ × g′(u)</span>'],
               ['<span class="dt">(√u)′</span>', '<span class="hl">u′/(2√u)</span>'],
               ['<span class="dt">(sin(ax + b))′</span>', '<span class="hl">a cos(ax + b)</span>'],
               ['<span class="dt">(cos(ax + b))′</span>', '<span class="hl">−a sin(ax + b)</span>'],
               ['<span class="dt">(1/u)′</span>', '<span class="hl">−u′/u²</span>'],
               ['<span class="dt">Tangente</span>', '<span class="hl">y = f′(a)(x − a) + f(a)</span>']],
  'vocab': ['<b>Dérivabilité</b> en a : la limite du taux d’accroissement existe.',
            '<b>Fonction dérivée</b> f′ : a ↦ f′(a).',
            '<b>Tangente</b> : droite qui approche au mieux la courbe en un point.',
            '<b>Extremum local</b> : maximum ou minimum au voisinage d’un point.',
            '<b>Tableau de variation</b>.'],
  'sections': [('Nombre dérivé et tangente',
                '<p>Le taux d’accroissement (f(a + h) − f(a))/h est la pente de la sécante ; quand h tend vers 0, elle '
                'tend vers la pente de la tangente. Si f est dérivable en a, f est continue en a, mais la réciproque '
                'est fausse (valeur absolue en 0).</p>'),
               ('Calcul des dérivées',
                '<p>On combine les dérivées usuelles avec les règles de somme, produit, quotient et composition. On '
                'simplifie en factorisant : le signe de f′ doit être lisible.</p>'),
               ('Variations et extremums',
                '<p>On étudie le signe de f′, on dresse le tableau, puis on calcule les valeurs aux points où f′ '
                'change de signe.</p><div class="fig"><svg viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg" '
                'role="img" aria-label="Courbe de x³ − 3x + 1 et tangente en x = 2" font-family="Spectral, system-ui, '
                'sans-serif" font-size="22"><rect width="640" height="320" fill="#fff" rx="10"/><line x1="20" y1="230" '
                'x2="620" y2="230" stroke="#5b6785" stroke-width="1.5"/><line x1="250" y1="20" x2="250" y2="310" '
                'stroke="#5b6785" stroke-width="1.5"/><path d="M97.9,245.8 L100.7,237.7 L103.4,230.0 L106.2,222.6 '
                'L108.9,215.7 L111.7,209.1 L114.5,202.9 L117.2,197.1 L120.0,191.6 L122.8,186.5 L125.5,181.7 '
                'L128.3,177.3 L131.1,173.2 L133.8,169.4 L136.6,165.9 L139.3,162.8 L142.1,159.9 L144.9,157.3 '
                'L147.6,155.1 L150.4,153.0 L153.1,151.3 L155.9,149.8 L158.7,148.6 L161.4,147.6 L164.2,146.9 '
                'L167.0,146.4 L169.7,146.1 L172.5,146.0 L175.2,146.1 L178.0,146.5 L180.8,147.0 L183.5,147.7 '
                'L186.3,148.7 L189.1,149.7 L191.8,151.0 L194.6,152.4 L197.3,153.9 L200.1,155.6 L202.9,157.4 '
                'L205.6,159.4 L208.4,161.4 L211.2,163.6 L213.9,165.9 L216.7,168.3 L219.4,170.8 L222.2,173.3 '
                'L225.0,176.0 L227.7,178.7 L230.5,181.4 L233.3,184.3 L236.0,187.1 L238.8,190.0 L241.5,192.9 '
                'L244.3,195.9 L247.1,198.9 L249.8,201.8 L252.6,204.8 L255.4,207.8 L258.1,210.7 L260.9,213.6 '
                'L263.6,216.5 L266.4,219.4 L269.2,222.2 L271.9,225.0 L274.7,227.7 L277.5,230.4 L280.2,232.9 '
                'L283.0,235.4 L285.8,237.8 L288.5,240.1 L291.3,242.3 L294.0,244.4 L296.8,246.4 L299.6,248.2 '
                'L302.3,249.9 L305.1,251.5 L307.9,252.9 L310.6,254.1 L313.4,255.2 L316.1,256.2 L318.9,256.9 '
                'L321.7,257.5 L324.4,257.8 L327.2,258.0 L330.0,257.9 L332.7,257.7 L335.5,257.2 L338.2,256.5 '
                'L341.0,255.5 L343.8,254.3 L346.5,252.9 L349.3,251.2 L352.1,249.2 L354.8,246.9 L357.6,244.4 '
                'L360.3,241.6 L363.1,238.4 L365.9,235.0 L368.6,231.3 L371.4,227.2 L374.1,222.8 L376.9,218.1 '
                'L379.7,213.0 L382.4,207.6 L385.2,201.8 L388.0,195.6 L390.7,189.1 L393.5,182.2 L396.2,174.9 '
                'L399.0,167.2 L401.8,159.2 L404.5,150.7 L407.3,141.8 L410.1,132.4 L412.8,122.6 L415.6,112.4 '
                'L418.4,101.8 L421.1,90.7 L423.9,79.1 L426.6,67.0 L429.4,54.5" fill="none" stroke="#0e6655" '
                'stroke-width="3.5" stroke-linejoin="round"/><line x1="363.1" y1="284.6" x2="429.4" y2="70.4" '
                'stroke="#c0392b" stroke-width="2.5"/><circle cx="406" cy="146" r="7" fill="#c0392b"/><text x="392" '
                'y="132" text-anchor="end" fill="#c0392b" font-weight="700">(2 ; 3)</text><text x="426" y="198" '
                'text-anchor="start" fill="#c0392b" font-weight="700">y = 9x − 15</text><circle cx="172" cy="146" '
                'r="6" fill="#1b5fc4"/><text x="162" y="134" text-anchor="end" fill="#1b5fc4" font-weight="700">max '
                'local 3</text><circle cx="328" cy="258" r="6" fill="#1b5fc4"/><text x="338" y="290" '
                'text-anchor="middle" fill="#1b5fc4" font-weight="700">min local −1</text></svg><p class="cap">Courbe '
                'de f(x) = x³ − 3x + 1, ses extremums locaux et sa tangente en x = 2.</p></div>')],
  'exemples': [('Exemple résolu 1 : nombre dérivé par la définition',
                '<p>f(x) = x², a = 3 : (f(3 + h) − f(3))/h = (9 + 6h + h² − 9)/h = 6 + h → <span class="hl">6</span> '
                'quand h → 0. Donc f′(3) = 6.</p>'),
               ('Exemple résolu 2 : étude complète',
                '<p>f(x) = x³ − 3x + 1. f′(x) = 3x² − 3 = 3(x − 1)(x + 1). f′ &gt; 0 pour x &lt; −1 et x &gt; 1, f′ '
                '&lt; 0 sur ]−1 ; 1[. Donc f croît jusqu’en −1 puis décroît jusqu’en 1, puis croît. Maximum local '
                'f(−1) = −1 + 3 + 1 = <span class="hl">3</span> ; minimum local f(1) = 1 − 3 + 1 = <span '
                'class="hl">−1</span>.</p><p>Tangente en 2 : f(2) = 3 et f′(2) = 9, donc <span class="hl">y = 9(x − 2) '
                '+ 3 = 9x − 15</span>.</p>'),
               ('Exemple résolu 3 : règles de dérivation',
                '<p>(2x + 1)/(x − 1) : dérivée = (2(x − 1) − (2x + 1))/(x − 1)² = <span class="hl">−3/(x − '
                '1)²</span>.</p><p>(3x² + 1)⁵ : dérivée = 5(3x² + 1)⁴ × 6x = <span class="hl">30x(3x² + '
                '1)⁴</span>.</p><p>√(2x + 1) : dérivée = 2/(2√(2x + 1)) = <span class="hl">1/√(2x + 1)</span>. sin(2x) '
                ': dérivée <span class="hl">2cos 2x</span>.</p>')],
  'methode': ['Dériver, puis factoriser f′ pour étudier son signe.',
              'Tableau de variation : flèches, valeurs aux extremums, limites aux bornes.',
              'Tangente : calculer f(a) et f′(a), puis appliquer la formule.',
              'Composée : identifier u dans g(u(x)) et multiplier par u′.'],
  'pieges': ['Oublier le facteur <b>u′</b> dans la dérivée d’une composée.',
             'Dériver (uv) comme u′v′.',
             'Se tromper dans le numérateur (u′v − uv′) d’un quotient (ordre et signe).',
             'Annuler f′ sans étudier le changement de signe.'],
  'exercices': [('Dériver g(x) = x²/(x + 1).',
                 '<p>g′(x) = (2x(x + 1) − x²)/(x + 1)² = <b>(x² + 2x)/(x + 1)² = x(x + 2)/(x + 1)²</b>.</p>'),
                ('Dériver h(x) = (x² − 1)³.', '<p>h′(x) = 3(x² − 1)² × 2x = <b>6x(x² − 1)²</b>.</p>'),
                ('Équation de la tangente à la courbe de f(x) = 1/x au point d’abscisse 2.',
                 '<p>f(2) = 1/2 et f′(x) = −1/x², donc f′(2) = −1/4. Tangente : y = −(1/4)(x − 2) + 1/2 = <b>−x/4 + '
                 '1</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 9',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'etude-fonctions-primitives',
  'titre': 'Étude de fonctions et primitives',
  'ico': '🧩',
  'c1': '#1f618d',
  'c2': '#7fb3d5',
  'retenir': ['Plan d’étude : <span class="hl">domaine, parité/périodicité, limites, dérivée, tableau de variation, '
              'asymptotes, courbe</span>.',
              'Une <span class="hl">primitive</span> de f sur I est une fonction F dérivable avec <span class="hl">F′ '
              '= f</span> ; elle est unique à une constante près.',
              'Primitives usuelles : xⁿ → xⁿ⁺¹/(n + 1) (n ≠ −1) ; 1/x² → −1/x ; 1/√x → 2√x ; cos x → sin x ; sin x → '
              '−cos x.',
              'Formes composées : <span class="hl">u′uⁿ → uⁿ⁺¹/(n + 1)</span> ; <span class="hl">u′/u² → −1/u</span> ; '
              '<span class="hl">u′/√u → 2√u</span>.',
              'Une primitive est entièrement déterminée par une <span class="hl">condition</span> F(x₀) = y₀.'],
  'formules': [['<span class="dt">Primitive de xⁿ</span>', '<span class="hl">xⁿ⁺¹/(n + 1)</span>'],
               ['<span class="dt">Primitive de cos(ax + b)</span>', '<span class="hl">sin(ax + b)/a</span>'],
               ['<span class="dt">Primitive de sin(ax + b)</span>', '<span class="hl">−cos(ax + b)/a</span>'],
               ['<span class="dt">Primitive de (ax + b)ⁿ</span>', '<span class="hl">(ax + b)ⁿ⁺¹ / (a(n + 1))</span>'],
               ['<span class="dt">Primitive de u′/u²</span>', '<span class="hl">−1/u</span>'],
               ['<span class="dt">Asymptote oblique</span>',
                '<span class="hl">y = ax + b</span> si f(x) − (ax + b) → 0']],
  'vocab': ['<b>Tableau de variation</b>.',
            '<b>Branche infinie</b> : comportement de la courbe quand x → ±∞ ou près d’un point d’annulation du '
            'dénominateur.',
            '<b>Primitive</b> (ou antidérivée).',
            '<b>Constante d’intégration</b> C.',
            '<b>Condition initiale</b>.'],
  'sections': [('Étudier une fonction',
                '<p>Pour une fonction rationnelle, on commence par le domaine et la parité, puis les limites aux '
                'bornes du domaine (asymptotes), puis f′ et son signe, enfin on rassemble tout dans un tableau de '
                'variation et on trace la courbe avec ses asymptotes et ses tangentes remarquables.</p><div '
                'class="fig"><svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" '
                'aria-label="Courbe de x + 1/x" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect '
                'width="640" height="340" fill="#fff" rx="10"/><line x1="20" y1="172" x2="620" y2="172" '
                'stroke="#5b6785" stroke-width="1.5"/><line x1="320" y1="15" x2="320" y2="325" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="186.6" y1="305.4" x2="453.4" y2="38.599999999999994" stroke="#7d3c98" '
                'stroke-width="2" stroke-dasharray="7 5"/><path d="M336.6,27.7 L337.7,34.9 L338.9,41.1 L340.1,46.5 '
                'L341.2,51.1 L342.4,55.1 L343.6,58.7 L344.7,61.7 L345.9,64.4 L347.1,66.8 L348.2,68.8 L349.4,70.6 '
                'L350.6,72.2 L351.7,73.6 L352.9,74.8 L354.1,75.8 L355.3,76.7 L356.4,77.5 L357.6,78.1 L358.8,78.6 '
                'L359.9,79.1 L361.1,79.4 L362.3,79.7 L363.4,79.8 L364.6,80.0 L365.8,80.0 L366.9,80.0 L368.1,79.9 '
                'L369.3,79.8 L370.4,79.6 L371.6,79.4 L372.8,79.1 L373.9,78.8 L375.1,78.5 L376.3,78.1 L377.5,77.7 '
                'L378.6,77.3 L379.8,76.8 L381.0,76.3 L382.1,75.8 L383.3,75.3 L384.5,74.7 L385.6,74.1 L386.8,73.5 '
                'L388.0,72.9 L389.1,72.3 L390.3,71.6 L391.5,70.9 L392.6,70.2 L393.8,69.5 L395.0,68.8 L396.1,68.1 '
                'L397.3,67.3 L398.5,66.6 L399.7,65.8 L400.8,65.0 L402.0,64.2 L403.2,63.4 L404.3,62.6 L405.5,61.8 '
                'L406.7,60.9 L407.8,60.1 L409.0,59.2 L410.2,58.4 L411.3,57.5 L412.5,56.6 L413.7,55.7 L414.8,54.8 '
                'L416.0,53.9 L417.2,53.0 L418.3,52.1 L419.5,51.2 L420.7,50.3 L421.9,49.4 L423.0,48.4 L424.2,47.5 '
                'L425.4,46.6 L426.5,45.6 L427.7,44.7 L428.9,43.7 L430.0,42.7 L431.2,41.8 L432.4,40.8 L433.5,39.8 '
                'L434.7,38.8 L435.9,37.9 L437.0,36.9 L438.2,35.9 L439.4,34.9 L440.5,33.9 L441.7,32.9 L442.9,31.9 '
                'L444.1,30.9 L445.2,29.9 L446.4,28.9 L447.6,27.9 L448.7,26.8 L449.9,25.8 L451.1,24.8 L452.2,23.8 '
                'L453.4,22.7" fill="none" stroke="#0e6655" stroke-width="3.5" stroke-linejoin="round"/><path '
                'd="M186.6,321.3 L187.8,320.2 L188.9,319.2 L190.1,318.2 L191.3,317.2 L192.4,316.1 L193.6,315.1 '
                'L194.8,314.1 L195.9,313.1 L197.1,312.1 L198.3,311.1 L199.5,310.1 L200.6,309.1 L201.8,308.1 '
                'L203.0,307.1 L204.1,306.1 L205.3,305.2 L206.5,304.2 L207.6,303.2 L208.8,302.2 L210.0,301.3 '
                'L211.1,300.3 L212.3,299.3 L213.5,298.4 L214.6,297.4 L215.8,296.5 L217.0,295.6 L218.1,294.6 '
                'L219.3,293.7 L220.5,292.8 L221.7,291.9 L222.8,291.0 L224.0,290.1 L225.2,289.2 L226.3,288.3 '
                'L227.5,287.4 L228.7,286.5 L229.8,285.6 L231.0,284.8 L232.2,283.9 L233.3,283.1 L234.5,282.2 '
                'L235.7,281.4 L236.8,280.6 L238.0,279.8 L239.2,279.0 L240.3,278.2 L241.5,277.4 L242.7,276.7 '
                'L243.9,275.9 L245.0,275.2 L246.2,274.5 L247.4,273.8 L248.5,273.1 L249.7,272.4 L250.9,271.7 '
                'L252.0,271.1 L253.2,270.5 L254.4,269.9 L255.5,269.3 L256.7,268.7 L257.9,268.2 L259.0,267.7 '
                'L260.2,267.2 L261.4,266.7 L262.5,266.3 L263.7,265.9 L264.9,265.5 L266.1,265.2 L267.2,264.9 '
                'L268.4,264.6 L269.6,264.4 L270.7,264.2 L271.9,264.1 L273.1,264.0 L274.2,264.0 L275.4,264.0 '
                'L276.6,264.2 L277.7,264.3 L278.9,264.6 L280.1,264.9 L281.2,265.4 L282.4,265.9 L283.6,266.5 '
                'L284.7,267.3 L285.9,268.2 L287.1,269.2 L288.3,270.4 L289.4,271.8 L290.6,273.4 L291.8,275.2 '
                'L292.9,277.2 L294.1,279.6 L295.3,282.3 L296.4,285.3 L297.6,288.9 L298.8,292.9 L299.9,297.5 '
                'L301.1,302.9 L302.3,309.1 L303.4,316.3" fill="none" stroke="#0e6655" stroke-width="3.5" '
                'stroke-linejoin="round"/><circle cx="366" cy="80" r="6" fill="#c0392b"/><circle cx="274" cy="264" '
                'r="6" fill="#c0392b"/><text x="20" y="28" text-anchor="start" fill="#c0392b" '
                'font-weight="700">minimum local f(1) = 2</text><text x="20" y="56" text-anchor="start" fill="#c0392b" '
                'font-weight="700">maximum local f(−1) = −2</text><text x="463.4" y="46.599999999999994" '
                'text-anchor="start" fill="#7d3c98" font-weight="700">y = x</text></svg><p class="cap">Courbe de f(x) '
                '= x + 1/x : impaire, asymptotes x = 0 et y = x.</p></div>'),
               ('Primitives',
                '<p>Chercher une primitive, c’est « dériver à l’envers ». On reconnaît la forme u′ × (fonction de u) '
                'pour corriger les coefficients : pour (2x + 1)⁴, la dérivée de (2x + 1)⁵ est 10(2x + 1)⁴, donc une '
                'primitive est (2x + 1)⁵/10.</p>')],
  'exemples': [('Exemple résolu 1 : f(x) = x + 1/x',
                '<p>D = ℝ*, f impaire. f′(x) = 1 − 1/x² = (x² − 1)/x² : f′ &gt; 0 si |x| &gt; 1, f′ &lt; 0 sur ]−1 ; '
                '0[ et ]0 ; 1[. Minimum local f(1) = 2, maximum local f(−1) = −2.</p><p>Limites : en 0⁺, f → +∞ ; en '
                '0⁻, f → −∞ : asymptote verticale x = 0. Comme f(x) − x = 1/x → 0, la droite <span class="hl">y = '
                'x</span> est asymptote oblique.</p>'),
               ('Exemple résolu 2 : primitives',
                '<p>3x² − 4x + 5 → <span class="hl">x³ − 2x² + 5x</span> ; (2x + 1)⁴ → <span class="hl">(2x + '
                '1)⁵/10</span> ; cos 3x → <span class="hl">sin 3x / 3</span> ; 2x/(x² + 1)² → <span class="hl">−1/(x² '
                '+ 1)</span>.</p>'),
               ('Exemple résolu 3 : primitive avec condition',
                '<p>f(x) = 3x² − 2x. F(x) = x³ − x² + C. Condition F(1) = 2 : 1 − 1 + C = 2, donc C = 2 et <span '
                'class="hl">F(x) = x³ − x² + 2</span>.</p>')],
  'methode': ['Étude : suivre l’ordre domaine → parité → limites → dérivée → tableau → courbe.',
              'Asymptote oblique : calculer f(x) − (ax + b) et vérifier qu’il tend vers 0.',
              'Primitive : repérer la forme u′ × g(u), ajuster le coefficient, vérifier en dérivant.',
              'Condition F(x₀) = y₀ : déterminer C à la fin.'],
  'pieges': ['Oublier la constante C.',
             'Se tromper de coefficient (ne pas diviser par a pour (ax + b)ⁿ).',
             'Oublier de préciser l’intervalle de validité d’une primitive (par exemple ]−1/2 ; +∞[ pour 1/(2x + 1)²).',
             'Tracer la courbe en traversant une asymptote verticale.'],
  'exercices': [('Primitive de f(x) = 4x³ − x + 2 dont la courbe passe par (0 ; 1).',
                 '<p>F(x) = x⁴ − x²/2 + 2x + C et F(0) = C = 1. <b>F(x) = x⁴ − x²/2 + 2x + 1</b>.</p>'),
                ('Étudier les variations de g(x) = x/(x² + 1).',
                 '<p>D = ℝ, g impaire. g′(x) = (1 − x²)/(x² + 1)² : g croît sur [−1 ; 1] et décroît ailleurs. Maximum '
                 'g(1) = 1/2, minimum g(−1) = −1/2. Comme g(x) → 0 en ±∞, <b>y = 0 est asymptote horizontale</b>.</p>'),
                ('Primitive de 1/(2x + 1)² sur ]−1/2 ; +∞[.',
                 '<p>On cherche −1/(2(2x + 1)) : sa dérivée est (1/2)×2/(2x + 1)² = 1/(2x + 1)². <b>F(x) = −1/(2(2x + '
                 '1))</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 10',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'denombrement',
  'titre': 'Dénombrement',
  'ico': '🎲',
  'c1': '#6c3483',
  'c2': '#c39bd3',
  'retenir': ['<span class="hl">Principe multiplicatif</span> : p choix successifs indépendants (n₁, …, n_p '
              'possibilités) donnent <span class="hl">n₁ × … × n_p</span> résultats.',
              '<span class="hl">Arrangements</span> (ordre, sans répétition) : <span class="hl">A_n^p = n!/(n − '
              'p)!</span> ; <span class="hl">Permutations</span> : <span class="hl">n!</span>.',
              '<span class="hl">Combinaisons</span> (sans ordre) : <span class="hl">C(n ; p) = n!/(p!(n − p)!)</span>, '
              'avec C(n ; p) = C(n ; n − p).',
              '<span class="hl">Pascal</span> : C(n + 1 ; p + 1) = C(n ; p) + C(n ; p + 1). <span '
              'class="hl">Binôme</span> : (a + b)ⁿ = Σ C(n ; k) aⁿ⁻ᵏ bᵏ.',
              'Avec <b>répétitions</b> autorisées et ordre : nᵖ listes de p éléments pris parmi n.'],
  'formules': [['<span class="dt">Nombre de parties de E (n éléments)</span>', '<span class="hl">2ⁿ</span>'],
               ['<span class="dt">Arrangements</span>', '<span class="hl">A_n^p = n(n − 1)…(n − p + 1)</span>'],
               ['<span class="dt">Combinaisons</span>', '<span class="hl">C(n ; p) = A_n^p / p!</span>'],
               ['<span class="dt">Symétrie</span>', '<span class="hl">C(n ; p) = C(n ; n − p)</span>'],
               ['<span class="dt">Somme</span>', '<span class="hl">Σ C(n ; k) = 2ⁿ</span>'],
               ['<span class="dt">Anagrammes avec répétitions</span>', '<span class="hl">n!/(n₁! n₂! …)</span>']],
  'vocab': ['<b>Factorielle</b> n! = 1 × 2 × … × n, avec 0! = 1.',
            '<b>Arrangement</b> : choix ordonné.',
            '<b>Combinaison</b> : choix non ordonné.',
            '<b>Tirage simultané</b> : combinaison ; <b>tirage successif sans remise</b> : arrangement ; <b>avec '
            'remise</b> : liste.',
            '<b>Coefficient binomial</b> C(n ; p).'],
  'sections': [('Principes de dénombrement',
                '<p>Pour dénombrer, on se demande : l’ordre compte-t-il ? les répétitions sont-elles permises ? Les '
                'cas disjoints s’additionnent, les choix successifs se multiplient. Le complémentaire aide pour « au '
                'moins un ».</p>'),
               ('Arrangements, permutations, combinaisons',
                '<p>Choisir p éléments parmi n : si l’ordre compte et sans répétition, A_n^p ; si l’ordre ne compte '
                'pas, C(n ; p). Ranger n éléments distincts : n!.</p>'),
               ('Triangle de Pascal et formule du binôme',
                '<p>Chaque nombre est la somme des deux nombres au-dessus de lui. La ligne n donne les coefficients de '
                '(a + b)ⁿ.</p><div class="fig"><svg viewBox="0 0 640 290" xmlns="http://www.w3.org/2000/svg" '
                'role="img" aria-label="Triangle de Pascal" font-family="Spectral, system-ui, sans-serif" '
                'font-size="21"><rect width="640" height="290" fill="#fff" rx="10"/><text font-size="15" x="30" y="34" '
                'text-anchor="start" fill="#5b6785">n=0</text><circle cx="320.0" cy="27" r="19" fill="#fcf3cf" '
                'stroke="#0e6655" stroke-width="2"/><text x="320.0" y="34" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="72" text-anchor="start" '
                'fill="#5b6785">n=1</text><circle cx="289.0" cy="65" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="289.0" y="72" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="351.0" cy="65" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="351.0" y="72" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="110" text-anchor="start" '
                'fill="#5b6785">n=2</text><circle cx="258.0" cy="103" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="258.0" y="110" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="320.0" cy="103" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="320.0" y="110" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">2</text><circle cx="382.0" cy="103" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="382.0" y="110" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="148" text-anchor="start" '
                'fill="#5b6785">n=3</text><circle cx="227.0" cy="141" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="227.0" y="148" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="289.0" cy="141" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="289.0" y="148" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">3</text><circle cx="351.0" cy="141" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="351.0" y="148" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">3</text><circle cx="413.0" cy="141" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="413.0" y="148" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="186" text-anchor="start" '
                'fill="#5b6785">n=4</text><circle cx="196.0" cy="179" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="196.0" y="186" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="258.0" cy="179" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="258.0" y="186" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">4</text><circle cx="320.0" cy="179" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="320.0" y="186" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">6</text><circle cx="382.0" cy="179" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="382.0" y="186" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">4</text><circle cx="444.0" cy="179" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="444.0" y="186" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="224" text-anchor="start" '
                'fill="#5b6785">n=5</text><circle cx="165.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="165.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="227.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="227.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">5</text><circle cx="289.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="289.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">10</text><circle cx="351.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="351.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">10</text><circle cx="413.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="413.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">5</text><circle cx="475.0" cy="217" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="475.0" y="224" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><text font-size="15" x="30" y="262" text-anchor="start" '
                'fill="#5b6785">n=6</text><circle cx="134.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="134.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text><circle cx="196.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="196.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">6</text><circle cx="258.0" cy="255" r="19" fill="#fcf3cf" stroke="#c0392b" '
                'stroke-width="2"/><text x="258.0" y="262" text-anchor="middle" fill="#c0392b" '
                'font-weight="700">15</text><circle cx="320.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="320.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">20</text><circle cx="382.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="382.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">15</text><circle cx="444.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="444.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">6</text><circle cx="506.0" cy="255" r="19" fill="#fcf3cf" stroke="#0e6655" '
                'stroke-width="2"/><text x="506.0" y="262" text-anchor="middle" fill="#0e6655" '
                'font-weight="700">1</text></svg><p class="cap">Triangle de Pascal : C(6 ; 2) = 15 est la somme de C(5 '
                '; 1) = 5 et C(5 ; 2) = 10.</p></div>')],
  'exemples': [('Exemple résolu 1 : formules de base',
                '<p>3 chemises et 4 pantalons : 3 × 4 = 12 tenues. Codes de 4 chiffres tous distincts : A₁₀⁴ = 10 × 9 '
                '× 8 × 7 = <span class="hl">5040</span> ; avec répétitions : 10⁴ = 10 000. Choisir 2 parmi 6 : C(6 ; '
                '2) = 15.</p>'),
               ('Exemple résolu 2 : « au moins un »',
                '<p>Comité de 3 personnes parmi 7 hommes et 5 femmes : C(12 ; 3) = 220 comités. Sans aucune femme : '
                'C(7 ; 3) = 35. Avec au moins une femme : 220 − 35 = <span class="hl">185</span>.</p>'),
               ('Exemple résolu 3 : anagrammes et binôme',
                '<p>Anagrammes de SENEGAL (7 lettres dont deux E) : 7!/2! = <span class="hl">2520</span>.</p><p>(x + '
                '2)⁴ = x⁴ + 4×2x³ + 6×4x² + 4×8x + 16 = <span class="hl">x⁴ + 8x³ + 24x² + 32x + 16</span>.</p>')],
  'methode': ['Identifier : ordre ? répétition ? simultané ?',
              '« Au moins un » : passer au complémentaire.',
              'Cas différents : additionner ; choix successifs : multiplier.',
              'Vérifier les petits cas ou les symétries.'],
  'pieges': ['Confondre arrangement et combinaison.',
             'Oublier de diviser par les répétitions dans les anagrammes.',
             'Additionner au lieu de multiplier (ou inversement).',
             'Compter deux fois le même cas.'],
  'exercices': [('De combien de façons peut-on aligner 6 personnes ? Avec deux personnes précises côte à côte ?',
                 '<p>6! = <b>720</b>. Si A et B sont voisines : on les colle (2 ordres) et on place 5 « blocs » : 2 × '
                 '5! = <b>240</b>.</p>'),
                ('Une urne contient 10 boules dont 4 rouges. On tire 2 boules simultanément. Nombre de tirages, dont '
                 'deux rouges ?',
                 '<p>C(10 ; 2) = <b>45</b> tirages ; deux rouges : C(4 ; 2) = <b>6</b>.</p>'),
                ('Développer (1 + x)⁵ et en déduire Σ C(5 ; k).',
                 '<p>(1 + x)⁵ = 1 + 5x + 10x² + 10x³ + 5x⁴ + x⁵. Avec x = 1 : la somme des coefficients vaut 2⁵ = '
                 '<b>32</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 11',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'geometrie-espace',
  'titre': 'Géométrie dans l’espace',
  'ico': '🧊',
  'c1': '#1a5276',
  'c2': '#5dade2',
  'retenir': ['Repère orthonormé (O ; i⃗, j⃗, k⃗) : un point a trois coordonnées (x ; y ; z). <span class="hl">AB = '
              '√((x_B − x_A)² + (y_B − y_A)² + (z_B − z_A)²)</span>.',
              'Produit scalaire : <span class="hl">u·v = xx′ + yy′ + zz′</span> ; orthogonaux ⇔ u·v = 0.',
              'Droite de point A et de vecteur directeur u : <span class="hl">M = A + t u</span> (représentation '
              'paramétrique).',
              'Plan de vecteur normal n(a ; b ; c) : <span class="hl">ax + by + cz + d = 0</span> ; distance d’un '
              'point : <span class="hl">|ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²)</span>.',
              'Volumes : pyramide ou cône <span class="hl">V = (1/3) × aire de la base × h</span> ; sphère <span '
              'class="hl">V = (4/3)πR³</span>.'],
  'formules': [['<span class="dt">Distance</span>', '<span class="hl">AB = √(Δx² + Δy² + Δz²)</span>'],
               ['<span class="dt">Milieu</span>',
                '<span class="hl">((x_A + x_B)/2 ; (y_A + y_B)/2 ; (z_A + z_B)/2)</span>'],
               ['<span class="dt">Norme</span>', '<span class="hl">‖u‖ = √(x² + y² + z²)</span>'],
               ['<span class="dt">Sphère</span>', '<span class="hl">(x − a)² + (y − b)² + (z − c)² = R²</span>'],
               ['<span class="dt">Diagonale d’un cube d’arête a</span>', '<span class="hl">a√3</span>'],
               ['<span class="dt">Coplanarité</span>', 'w = αu + βv']],
  'vocab': ['<b>Droites coplanaires</b> : contenues dans un même plan.',
            '<b>Vecteurs coplanaires</b> : l’un est combinaison linéaire des autres.',
            '<b>Vecteur normal</b> à un plan : orthogonal à tout vecteur du plan.',
            '<b>Droite orthogonale à un plan</b> : orthogonale à deux droites sécantes de ce plan.',
            '<b>Section plane</b>.'],
  'sections': [('Positions relatives',
                '<p>Deux droites de l’espace sont soit coplanaires (sécantes ou parallèles), soit non coplanaires. Une '
                'droite et un plan : sécants, parallèles ou droite contenue. Deux plans : sécants suivant une droite, '
                'ou parallèles. Un plan est déterminé par trois points non alignés, ou une droite et un point '
                'extérieur, ou deux droites sécantes.</p>'),
               ('Coordonnées, vecteurs et produit scalaire',
                '<p>Les formules du plan se prolongent avec une coordonnée de plus : distances, milieu, colinéarité, '
                'produit scalaire, orthogonalité.</p><div class="fig"><svg viewBox="0 0 640 330" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cube ABCDEFGH et sa diagonale [AG]" '
                'font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="330" '
                'fill="#fff" rx="10"/><line x1="110" y1="290" x2="300" y2="290" stroke="#1f618d" '
                'stroke-width="3"/><line x1="300" y1="290" x2="430" y2="195" stroke="#1f618d" stroke-width="3"/><line '
                'x1="430" y1="195" x2="240" y2="195" stroke="#1f618d" stroke-width="3" stroke-dasharray="7 6" '
                'opacity=".7"/><line x1="240" y1="195" x2="110" y2="290" stroke="#1f618d" stroke-width="3" '
                'stroke-dasharray="7 6" opacity=".7"/><line x1="110" y1="100" x2="300" y2="100" stroke="#1f618d" '
                'stroke-width="3"/><line x1="300" y1="100" x2="430" y2="5" stroke="#1f618d" stroke-width="3"/><line '
                'x1="430" y1="5" x2="240" y2="5" stroke="#1f618d" stroke-width="3"/><line x1="240" y1="5" x2="110" '
                'y2="100" stroke="#1f618d" stroke-width="3"/><line x1="110" y1="290" x2="110" y2="100" '
                'stroke="#1f618d" stroke-width="3"/><line x1="300" y1="290" x2="300" y2="100" stroke="#1f618d" '
                'stroke-width="3"/><line x1="430" y1="195" x2="430" y2="5" stroke="#1f618d" stroke-width="3"/><line '
                'x1="240" y1="195" x2="240" y2="5" stroke="#1f618d" stroke-width="3" stroke-dasharray="7 6" '
                'opacity=".7"/><line x1="110" y1="290" x2="430" y2="5" stroke="#c0392b" stroke-width="3.5"/><circle '
                'cx="110" cy="290" r="5" fill="#1d2540"/><text x="94" y="298" text-anchor="middle" fill="#1d2540" '
                'font-weight="700">A</text><circle cx="300" cy="290" r="5" fill="#1d2540"/><text x="316" y="298" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">B</text><circle cx="430" cy="195" r="5" '
                'fill="#1d2540"/><text x="446" y="203" text-anchor="middle" fill="#1d2540" '
                'font-weight="700">C</text><circle cx="240" cy="195" r="5" fill="#1d2540"/><text x="224" y="203" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">D</text><circle cx="110" cy="100" r="5" '
                'fill="#1d2540"/><text x="94" y="92" text-anchor="middle" fill="#1d2540" '
                'font-weight="700">E</text><circle cx="300" cy="100" r="5" fill="#1d2540"/><text x="284" y="92" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">F</text><circle cx="430" cy="5" r="5" '
                'fill="#1d2540"/><text x="446" y="-3" text-anchor="middle" fill="#1d2540" '
                'font-weight="700">G</text><circle cx="240" cy="5" r="5" fill="#1d2540"/><text x="224" y="-3" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">H</text><text x="540" y="40" '
                'text-anchor="middle" fill="#c0392b" font-weight="700">AG = a√3</text></svg><p class="cap">Un cube '
                'd’arête a : toutes les arêtes valent a ; la diagonale [AG] vaut a√3.</p></div>'),
               ('Droites, plans, sphères et volumes',
                '<p>Une droite se décrit par une représentation paramétrique ; un plan, par une équation cartésienne '
                'dont (a ; b ; c) est un vecteur normal ; une sphère, par son centre et son rayon.</p>')],
  'exemples': [('Exemple résolu 1 : distance et orthogonalité',
                '<p>A(1 ; 2 ; 3), B(4 ; 6 ; 3) : AB = √(9 + 16 + 0) = <span class="hl">5</span>, milieu (2,5 ; 4 ; '
                '3).</p><p>u(1 ; 2 ; −1) et v(3 ; −1 ; 1) : u·v = 3 − 2 − 1 = 0, donc u ⊥ v.</p>'),
               ('Exemple résolu 2 : droite, plan, distance',
                '<p>Droite passant par A(1 ; 0 ; 2) de direction (2 ; −1 ; 3) : <span class="hl">x = 1 + 2t, y = −t, z '
                '= 2 + 3t</span>.</p><p>Plan de vecteur normal n(1 ; 2 ; −1) passant par A(1 ; 0 ; 2) : x + 2y − z + d '
                '= 0, avec 1 − 2 + d = 0 donc d = 1 : <span class="hl">x + 2y − z + 1 = 0</span>.</p><p>Distance de '
                'M(2 ; 1 ; 0) à ce plan : |2 + 2 − 0 + 1|/√6 = <span class="hl">5/√6</span>.</p>'),
               ('Exemple résolu 3 : sphère et diagonale',
                '<p>Sphère de centre (1 ; −2 ; 0) et de rayon 3 : (x − 1)² + (y + 2)² + z² = 9. Cube d’arête 2 : '
                'diagonale = 2√3.</p>')],
  'methode': ['Choisir un repère adapté à la figure (origine en un sommet).',
              'Prouver une orthogonalité par un produit scalaire nul.',
              'Équation de plan : vecteur normal + un point ; vérifier avec le point.',
              'Volume : identifier la base, calculer son aire, trouver la hauteur.'],
  'pieges': ['Oublier la coordonnée z.',
             'Penser que deux droites non parallèles sont sécantes (elles peuvent être non coplanaires).',
             'Oublier le facteur 1/3 pour une pyramide.',
             'Mal lire une perspective : les arêtes cachées sont en pointillés.'],
  'exercices': [('A(0 ; 0 ; 0), B(2 ; 0 ; 0), C(0 ; 3 ; 0), D(0 ; 0 ; 4). Volume du tétraèdre ABCD ?',
                 '<p>Base ABC : triangle rectangle d’aire (1/2) × 2 × 3 = 3 ; hauteur AD = 4. V = (1/3) × 3 × 4 = '
                 '<b>4</b>.</p>'),
                ('Montrer que u(1 ; 1 ; 0), v(0 ; 1 ; 1) et w(1 ; 2 ; 1) sont coplanaires.',
                 '<p>w = u + v : (1 + 0 ; 1 + 1 ; 0 + 1) = (1 ; 2 ; 1). <b>Les trois vecteurs sont '
                 'coplanaires</b>.</p>'),
                ('Distance de O au plan 2x − y + 2z − 6 = 0.', '<p>|−6|/√(4 + 1 + 4) = 6/3 = <b>2</b>.</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 12',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'},
 {'slug': 'statistique',
  'titre': 'Statistique',
  'ico': '📊',
  'c1': '#cb4335',
  'c2': '#f1948a',
  'retenir': ['Moyenne : <span class="hl">x̄ = (Σ nᵢxᵢ)/N</span>. Médiane : valeur qui partage l’effectif en deux '
              'moitiés. Quartiles Q₁ et Q₃ : 25 % et 75 % de l’effectif.',
              'Variance : <span class="hl">V = (Σ nᵢxᵢ²)/N − x̄²</span>. Écart type : <span class="hl">σ = √V</span>.',
              'Série en classes : on utilise le <span class="hl">centre</span> de chaque classe pour la moyenne.',
              'Changement affine y = ax + b : <span class="hl">ȳ = a x̄ + b</span> ; <span class="hl">σ_y = |a| '
              'σ_x</span>.',
              'Moyenne de deux groupes : <span class="hl">moyenne pondérée par les effectifs</span>.'],
  'formules': [['<span class="dt">Moyenne</span>', '<span class="hl">x̄ = (n₁x₁ + … + nₚxₚ)/N</span>'],
               ['<span class="dt">Variance</span>', '<span class="hl">V = Σ nᵢ(xᵢ − x̄)²/N = Σ nᵢxᵢ²/N − x̄²</span>'],
               ['<span class="dt">Écart type</span>', '<span class="hl">σ = √V</span>'],
               ['<span class="dt">Étendue</span>', 'plus grande valeur − plus petite valeur'],
               ['<span class="dt">Écart interquartile</span>', '<span class="hl">Q₃ − Q₁</span>'],
               ['<span class="dt">Fréquence</span>', '<span class="hl">fᵢ = nᵢ/N</span>']],
  'vocab': ['<b>Population</b>, <b>individu</b>, <b>caractère</b> (quantitatif ou qualitatif).',
            '<b>Effectif</b> nᵢ et <b>fréquence</b> fᵢ.',
            '<b>Effectifs cumulés croissants</b>.',
            '<b>Classe</b> : intervalle [a ; b[.',
            '<b>Paramètres de position</b> (moyenne, médiane) et de <b>dispersion</b> (variance, écart type, '
            'étendue).'],
  'sections': [('Séries statistiques à une variable',
                '<p>On dresse le tableau des effectifs, des fréquences et des effectifs cumulés. La médiane et les '
                'quartiles se lisent sur ces cumuls : pour N valeurs ordonnées, Q₁ est la première valeur dont le rang '
                'est au moins N/4, Q₃ celle dont le rang est au moins 3N/4.</p>'),
               ('Moyenne, variance et écart type',
                '<p>La variance mesure la dispersion autour de la moyenne ; l’écart type s’exprime dans l’unité de la '
                'série. Pour une série dont les valeurs sont toutes multipliées par a et augmentées de b, la moyenne '
                'devient a x̄ + b et l’écart type |a|σ.</p>'),
               ('Séries regroupées en classes',
                '<p>On remplace chaque classe par son centre. Pour la médiane, on interpole linéairement dans la '
                'classe qui contient l’effectif N/2.</p><div class="fig"><svg viewBox="0 0 640 290" '
                'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Histogramme de la série regroupée en '
                'classes" font-family="Spectral, system-ui, sans-serif" font-size="22"><rect width="640" height="290" '
                'fill="#fff" rx="10"/><line x1="60" y1="230" x2="620" y2="230" stroke="#5b6785" '
                'stroke-width="1.5"/><line x1="90" y1="40" x2="90" y2="245" stroke="#5b6785" stroke-width="1.5"/><rect '
                'x="130" y="158" width="150" height="72" fill="#85c1e9" stroke="#1b4f72" stroke-width="2"/><text '
                'x="205" y="150" text-anchor="middle" fill="#1b4f72" font-weight="700">4</text><text x="205" y="256" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">[0 ; 10[</text><rect x="290" y="122" '
                'width="150" height="108" fill="#5dade2" stroke="#1b4f72" stroke-width="2"/><text x="365" y="114" '
                'text-anchor="middle" fill="#1b4f72" font-weight="700">6</text><text x="365" y="256" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">[10 ; 20[</text><rect x="450" y="50" '
                'width="150" height="180" fill="#2e86c1" stroke="#1b4f72" stroke-width="2"/><text x="525" y="42" '
                'text-anchor="middle" fill="#1b4f72" font-weight="700">10</text><text x="525" y="256" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">[20 ; 30[</text><text x="320" y="28" '
                'text-anchor="middle" fill="#1d2540" font-weight="700">Effectif total N = 20 ; moyenne = '
                '18</text></svg><p class="cap">Histogramme d’une série en trois classes de même amplitude.</p></div>')],
  'exemples': [('Exemple résolu 1 : série ordonnée',
                '<p>Série 2, 4, 4, 5, 7, 8, 10 (N = 7). Moyenne = 40/7 ≈ 5,71. Médiane = 4ᵉ valeur = <span '
                'class="hl">5</span>. Q₁ : rang ⌈7/4⌉ = 2, soit <span class="hl">4</span> ; Q₃ : rang ⌈21/4⌉ = 6, soit '
                '<span class="hl">8</span>. Étendue = 8.</p>'),
               ('Exemple résolu 2 : variance et écart type',
                '<p>Valeurs 1, 2, 3, 4 d’effectifs 2, 3, 3, 2 (N = 10). Moyenne = (2 + 6 + 9 + 8)/10 = <span '
                'class="hl">2,5</span>. Σ nᵢxᵢ² = 2 + 12 + 27 + 32 = 73, donc V = 7,3 − 2,5² = 7,3 − 6,25 = <span '
                'class="hl">1,05</span> et σ = √1,05 ≈ 1,02.</p>'),
               ('Exemple résolu 3 : séries en classes',
                '<p>Classes [0 ; 10[, [10 ; 20[, [20 ; 30[ d’effectifs 4, 6, 10 (N = 20). Centres 5, 15, 25 : moyenne '
                '= (20 + 90 + 250)/20 = <span class="hl">18</span>. Effectifs cumulés : 4, 10, 20. La médiane est '
                'atteinte à l’effectif 10, à la fin de la deuxième classe : <span class="hl">médiane = 20</span> '
                '(interpolation : 10 + (10 − 4)/6 × 10 = 20).</p>')],
  'methode': ['Ordonner la série avant de chercher la médiane.',
              'Variance : préférer la formule Σ nᵢxᵢ²/N − x̄² pour les calculs.',
              'Classes : utiliser les centres.',
              'Comparer deux séries : position (moyenne, médiane) <b>et</b> dispersion (écart type, quartiles).'],
  'pieges': ['Oublier de multiplier par les effectifs.',
             'Prendre la racine de la variance trop tôt ou l’oublier.',
             'Utiliser la médiane d’une série non ordonnée.',
             'Confondre effectif et fréquence.'],
  'exercices': [('Série 3, 5, 5, 6, 9 : moyenne, médiane, variance, écart type.',
                 '<p>Moyenne = 28/5 = <b>5,6</b> ; médiane = <b>5</b> ; Σ xᵢ² = 9 + 25 + 25 + 36 + 81 = 176 ; V = '
                 '176/5 − 5,6² = 35,2 − 31,36 = <b>3,84</b> ; σ ≈ <b>1,96</b>.</p>'),
                ('10 élèves ont une moyenne de 12 et 20 autres une moyenne de 9. Moyenne des 30 élèves ?',
                 '<p>(10 × 12 + 20 × 9)/30 = 300/30 = <b>10</b>.</p>'),
                ('On ajoute 3 à toutes les valeurs d’une série, puis on la multiplie par 2. Que deviennent la moyenne '
                 'et l’écart type ?',
                 '<p>y = 2(x + 3) = 2x + 6 : <b>ȳ = 2x̄ + 6</b> et <b>σ_y = 2σ_x</b> (la variance est multipliée par '
                 '4).</p>')],
  'niveau': 'Première S1',
  'sous': 'Fiche leçon · Première S1 · Mathématiques · Chapitre 13',
  'source': 'Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; '
            'exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme '
            'officiel de ta série.'}]
M1,M2,M3,M4,M5,M6,M7,M8,M9,M10,M11,M12,M13=MATHS_S2
DOC='https://examens-concours.net/curricula/SEN-Maths-1er-S2-et-S4.pdf'
APAMS='https://www.apams.gouv.sn/content/programme-de-math%C3%A9matiques-premi%C3%A8res-s2-et-s4-octobre-2006'
PHARES='https://fr.scribd.com/document/1100558462/phares-maths-1S2-IALG-ok-pdf'
CSS="""
:root[data-theme='dark'] .box h2,:root[data-theme='dark'] .box h3,:root[data-theme='dark'] .hl,:root[data-theme='dark'] .dt{color:#b4d7ff}
:root[data-theme='dark'] .piege h2{color:#ffb1aa}:root[data-theme='dark'] summary{color:#9fe0c8}
:root[data-theme='dark'] .foot a{color:#a7d6ff}.tbl th,.tbl td{overflow-wrap:anywhere}
.s2-note{border-left:4px solid #ba8b29;padding:.6em;background:#fff8e4;color:#463812;border-radius:4px}
:root[data-theme='dark'] .s2-note{background:#43381f;color:#fff4ce}
"""
PAGES=[(49,50),(49,50),(51,52),(52,53),(41,41),(42,43),(47,47),(54,54),(44,45),(46,46),(48,48),(51,55),(49,49)]
PH=[1,4,'2 et 3',5,6,7,10,13,8,9,11,14,12]
def p(s):return '<p>'+s+'</p>'
def ex(q,s):return q,p(s)
def note(s):return '<p class="s2-note"><strong>Repère Première S2 :</strong> '+s+'</p>'
def add(x,sec,exos,ret=(),form=(),meth=()):
    x['sections'].extend(sec);x['exercices'].extend(ex(*z) for z in exos);x['retenir'].extend(ret)
    x['formules'].extend([dt(k),hl(v)] for k,v in form);x['methode'].extend(meth)
for i,x in enumerate(MATHS_S2):
    lo,hi=PAGES[i]; pages=str(lo) if lo==hi else f'{lo}–{hi}'
    x['niveau']='Première S2';x['sous']=f'Fiche leçon · Première S2 · Mathématiques · Chapitre {i+1}'
    x['extra_css']=x.get('extra_css','')+CSS
    x['source']=(f'Fiche originale non officielle. Référentiel national de mathématiques, second cycle, Première S2 et S4 (octobre 2006), '
       f'<a href="{DOC}#page={lo-38}">p. imprimée(s) {pages}</a> (copie consultable du document national), '
       f'<a href="{APAMS}">catalogue APAMS Sénégal</a> ; <a href="{PHARES}">PHARES 2025–2026 de l’IA de Louga</a> '
       f'(copie web secondaire, leçon(s) {PH[i]}). Numérotation de ce site indépendante de la progression locale.')
    x['exo_anchor']=True
    x['sections']=[(t,h.replace('>Δ < 0</text>','>Δ &lt; 0</text>')) for t,h in x['sections']]

# Statistique : série à deux variables, classes inégales, Mayer (pas moindres carrés).
def scatter():
    s=svg_open(500,340,'Six points (1,3), (2,4), (3,6), (4,7), (5,9), (6,10), droite de Mayer',16)
    X=lambda x:55+65*x; Y=lambda y:288-23*y
    s+=axes(X(0),Y(0),X(0),X(6.7),Y(11),Y(0))
    for k in range(1,7):s+=txt(X(k),Y(0)+21,str(k),bold=False)
    for k in range(2,11,2):s+=txt(X(0)-15,Y(k)+5,str(k),anchor='end',bold=False)
    s+=f'<line x1="{X(.5)}" y1="{Y(13/9*.5+13/9)}" x2="{X(6.4)}" y2="{Y(13/9*6.4+13/9)}" stroke="#1b5fc4" stroke-width="2.8"/>'
    for x,y in [(1,3),(2,4),(3,6),(4,7),(5,9),(6,10)]:s+=pt(X(x),Y(y),'#284f6d',4)
    for x,y,label in [(2,13/3,'G₁'),(5,26/3,'G₂')]:s+=pt(X(x),Y(y),'#c0392b',6)+txt(X(x)+18,Y(y)-12,label,'#c0392b')
    return s+txt(470,313,'x')+txt(25,33,'y')+txt(260,20,'Droite de Mayer','#1b5fc4')+'</svg>'
def hist():
    s=svg_open(480,270,'Histogramme : classes d’amplitudes 2, 3 et 8 ; effectifs 4, 9 et 8',16)
    X=lambda z:56+30*z;Y=lambda z:216-50*z
    s+=axes(X(0),Y(0),X(0),X(14),Y(3.5),Y(0))
    for l,r,n,col in [(0,2,4,'#85c1e9'),(2,5,9,'#52be80'),(5,13,8,'#f5b041')]:
        h=n/(r-l);s+=f'<rect x="{X(l)}" y="{Y(h)}" width="{X(r)-X(l)}" height="{50*h}" fill="{col}" stroke="#284f6d" stroke-width="2"/>'+txt((X(l)+X(r))/2,Y(h)-8,f'{h:g}')
    for k in (0,2,5,13):s+=txt(X(k),Y(0)+22,k,bold=False)
    return s+txt(225,252,'Classe (valeur mesurée)')+txt(25,25,'d')+'</svg>'
def hist_equal():
    s=svg_open(360,236,'Histogramme de trois classes d’amplitude égale, effectifs 4, 6, 10',14)
    s+=txt(180,17,'Effectif total : 20')+txt(180,34,'Moyenne estimée : 18',bold=False)
    s+=axes(48,195,48,337,45,195)
    for i,(l,r,n,col) in enumerate([(0,10,4,'#85c1e9'),(10,20,6,'#5dade2'),(20,30,10,'#2e86c1')]):
        x=60+i*88; h=12*n; y=195-h
        s+=f'<rect x="{x}" y="{y}" width="88" height="{h}" fill="{col}" stroke="#1b4f72" stroke-width="1.5"/>'
        s+=txt(x+44,y-6,str(n),col='#1b4f72')+txt(x+44,213,f'[{l};{r}[',bold=False)
    return s+txt(180,230,'Classes d’amplitude égale (hauteurs ∝ effectifs)',bold=False)+'</svg>'
import re as _re_hist
M13['retenir'][2]='Série regroupée en classes : les centres permettent d’estimer une moyenne ; avec classes inégales, les aires des rectangles représentent les effectifs.'
M13['sections'][2]=(M13['sections'][2][0],_re_hist.sub(r'<svg\b.*?</svg>',hist_equal(),M13['sections'][2][1].replace('On remplace chaque classe par son centre.', 'On utilise les centres de classes pour estimer la moyenne.'),count=1,flags=_re_hist.S))
M13['exemples'][2]=(M13['exemples'][2][0],M13['exemples'][2][1].replace('moyenne = (20 + 90 + 250)/20','moyenne estimée = (20 + 90 + 250)/20').replace('La médiane est atteinte','Sous l’hypothèse d’une répartition uniforme dans les classes, la médiane estimée est atteinte'))
add(M13,[
 ('Histogrammes d’amplitudes inégales',p('Pour une classe d’amplitude a et d’effectif n, le rectangle a largeur a et hauteur n/a : son aire vaut n. Une hauteur seule n’indique pas l’effectif si les amplitudes diffèrent.')+fig(hist(),'Classes [0 ; 2[, [2 ; 5[, [5 ; 13[, effectifs 4, 9, 8 : densités 2, 3, 1.')),
 ('Tableaux à deux caractères',table(['Activité / Groupe','A','B','Total'],[['Sport','8','12','20'],['Autre','2','18','20'],['Total','10','30','40']])+p('Effectif marginal de A : 10 ; fréquence marginale A : 10/40 = 25 %. Parmi A, 8/10 = 80 % pratiquent le sport ; parmi les sportifs, 8/20 = 40 % appartiennent à A. Le dénominateur dépend de la condition.')),
 ('Ajustement affine par Mayer',table(['x','1','2','3','4','5','6'],[['y','3','4','6','7','9','10']])+p('Partager en deux groupes après avoir ordonné selon x. G₁(2 ; 13/3), G₂(5 ; 26/3). a=(26/3−13/3)/(5−2)=13/9 ; b=13/3−2×13/9=13/9. Droite y=(13/9)x+13/9. G(3,5 ; 6,5) est sur la droite (groupes de même taille).')+fig(scatter(),'Nuage et droite de Mayer. Ne pas confondre ajustement et relation exacte.')+note('Les moindres carrés ne sont pas au programme S2/S4.'))],
 [('Une classe [0;4[ contient 12 valeurs ; [4;10[ en contient 18. Densités ?','Amplitudes 4 et 6 ; densités 12/4=3 et 18/6=3. Hauteurs égales mais aires 12 et 18.'),
 ('Dans le tableau sport/groupe, fréquence marginale des sportifs et fréquence de B parmi « Autre » ?','20/40=50 %. Parmi les 20 « Autre », 18 sont en B : 90 %.'),
 ('x : 0,2,4,6 ; y : 1,3,6,8. Point moyen et droite de Mayer ?','G(3;4,5), G₁(1;2), G₂(5;7). a=5/4, b=3/4. y=(5/4)x+3/4.'),
 ('Avec cette droite, estime y pour x=3 et x=8. Quelle est une extrapolation ?','4,5 et 10,75 ; seconde hors [0;6], moins fiable.'),
 ('Classes [10;20[ d’effectif 6 et [20;40[ d’effectif 10. Estime la moyenne.','(6×15+10×30)/16=24,375. Les valeurs exactes à l’intérieur des classes sont inconnues.')],
 ['Deux variables : effectifs conjoints, marginaux, fréquences conditionnelles.','Nuage, point moyen, droite à main levée et méthode de Mayer.'],
 [('Fréquence conditionnelle','f(B|A)=n(A∩B)/n(A)'),('Mayer','a=(ȳ₂−ȳ₁)/(x̄₂−x̄₁), b=ȳ₁−ax̄₁'),('Densité','effectif/amplitude')],
 ['Identifier le dénominateur conditionnel.','Ordonner les valeurs de x avant Mayer et vérifier les deux points moyens.'])

# Géométrie espace : coupes de solides et produit vectoriel, propres au S2.
def cube():
    s=svg_open(500,330,'Cube, section IJKL parallèle aux faces horizontales',17)
    P=lambda x,y,z:(75+205*x+95*y,290-185*z-65*y);pts=[(0,0),(1,0),(1,1),(0,1)]
    for z,col in ((0,'#1f618d'),(1,'#1f618d'),(.55,'#13856c')):
        xy=[P(x,y,z) for x,y in pts];s+='<polygon points="'+' '.join(f'{x},{y}' for x,y in xy)+'" fill="'+('#a6e5d6' if z==.55 else 'none')+'" fill-opacity=".72" stroke="'+col+'" stroke-width="2.5"/>'
    for x,y in pts:
        x1,y1=P(x,y,0);x2,y2=P(x,y,1);s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1f618d" stroke-width="2.5"/>'
    for lab,(x,y) in zip('IJKL',pts):
        u,v=P(x,y,.55);s+=pt(u,v,'#0e6655',4)+txt(u+(12 if x else -12),v-10,lab,'#0e6655')
    return s+txt(255,24,'Section plane IJKL','#0e6655')+txt(254,318,'z = 0,55 a ; côté = a')+'</svg>'
def sphere():
    s=svg_open(480,320,'Coupe d’une sphère, rayon R, distance d entre centre et plan, rayon r du disque',17)
    ox,oy,R=230,165,115;dy=65;r=sqrt(R**2-dy**2)
    s+=f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="#f3f5ff" stroke="#1f618d" stroke-width="2.5"/><line x1="{ox-r}" y1="{oy-dy}" x2="{ox+r}" y2="{oy-dy}" stroke="#0e6655" stroke-width="3"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-dy}" stroke="#c0392b" stroke-dasharray="6 4" stroke-width="2"/><line x1="{ox}" y1="{oy}" x2="{ox+r}" y2="{oy-dy}" stroke="#1b5fc4" stroke-width="2.6"/>'
    return s+pt(ox,oy,'#1d2540',5)+pt(ox,oy-dy,'#c0392b',5)+txt(ox-14,oy+17,'O')+txt(ox-18,oy-dy-12,'H')+txt(ox-17,oy-dy/2,'d','#c0392b')+txt(ox+r/2+8,oy-dy-12,'r','#0e6655')+txt(ox+r/2+15,oy-dy/2+13,'R','#1b5fc4')+txt(240,302,'r² = R² − d²')+'</svg>'
def cross():
    s=svg_open(430,300,'Projection en perspective du repère orthonormé direct i,j,k',16)
    O=(105,235);I=(292,235);J=(210,170);K=(105,45)
    s+='<polygon points="105,235 292,235 397,170 210,170" fill="#c6e4ff" fill-opacity=".55" stroke="#5486af" stroke-width="1.5"/>'
    for end,lab,col,off in [(I,'i','#1b5fc4',(14,7)),(J,'j','#0e6655',(16,-3)),(K,'k','#c0392b',(-10,-9))]:
        x,y=end;s+=f'<line x1="105" y1="235" x2="{x}" y2="{y}" stroke="{col}" stroke-width="3.3"/>'+pt(x,y,col,5)+txt(x+off[0],y+off[1],lab,col)
    return s+pt(*O,'#1d2540',4)+txt(87,251,'O')+txt(210,282,'i × j = k (repère direct)')+'</svg>'
M12['sections'][1]=('Coordonnées, vecteurs et produit scalaire',p('Dans un repère orthonormé, les formules du plan se prolongent avec trois coordonnées : norme, distance, milieu et produit scalaire. Dans un cube d’arête a, la grande diagonale mesure a√3.'))
M12['formules'][-1]=[dt('Coplanarité'),'Si u et v ne sont pas colinéaires : w=αu+βv.']
add(M12,[
 ('Plan médiateur et sections',p('Le plan médiateur de [AB] avec A≠B passe par le milieu I et a pour normal AB. Un point M lui appartient si MA=MB ou IM·AB=0. Une section de cube parallèle à une face est un carré de même côté ; un prisme droit coupé parallèlement à sa base donne une section de même forme et aire.')+fig(cube(),'Section parallèle à la base d’un cube : carré représenté en perspective.')),
 ('Sphère et plan',p('Soit H le projeté du centre O sur un plan et d=OH. Si d<R, les points M de la section vérifient HM²=R²−d² et le cercle a centre H. Si d=R, un point ; si d>R, aucun point.')+fig(sphere(),'Coupe méridienne : triangle rectangle OHM.')),
 ('Produit vectoriel',p('Dans un repère orthonormé direct, u×v=(yz′−zy′,zx′−xz′,xy′−yx′). Ce vecteur est orthogonal à u et v, nul exactement lorsque u et v sont colinéaires. v×u=−u×v. L’aire du parallélogramme vaut ‖u×v‖, celle du triangle la moitié.')+fig(cross(),'i et j engendrent le plan ; k lui est orthogonal dans l’espace réel.'))],
 [('A(0;0;0), B(4;0;0). Plan médiateur ?','I(2;0;0), normal AB=(4;0;0), donc x=2.'),
 ('Une sphère de rayon 5 est coupée à distance 3 du centre. Rayon et aire de la section ?','r²=25−9=16 ; r=4 ; aire du disque 16π.'),
 ('u=(1;2;0), v=(0;1;3). Calculer u×v, vérifier orthogonalité.','u×v=(6;−3;1). u·(u×v)=6−6=0 ; v·(u×v)=−3+3=0.'),
 ('Aire du triangle engendré par les deux vecteurs précédents ?','‖u×v‖=√46 ; aire = √46/2.'),
 ('Cube d’arête 6 coupé par le plan z=2 parallèle à la base. Section et aire ?','Carré de côté 6, aire 36.')],
 ['Le produit vectoriel est un vecteur, non un réel ; dans un repère direct il est orthogonal aux deux facteurs.','Section sphère/plan : r²=R²−d² pour d<R.'],
 [('Produit vectoriel','u×v=(yz′−zy′;zx′−xz′;xy′−yx′)'),('Aire parallélogramme','‖u×v‖'),('Sphère-plane','r²=R²−d²')],
 ['Utiliser milieu et normal pour le plan médiateur.','Vérifier le produit vectoriel par deux produits scalaires nuls.'])

# Barycentre, plaque évidée et lignes de niveau.
def disk():
    # Géométrie principale à l'échelle ; inset étiqueté pour distinguer O et G.
    s=svg_open(460,360,'Disque rayon 4 avec trou de rayon 1 centré en x=2, centre G décalé à gauche',16)
    X=lambda x:220+26*x;Y=lambda y:144-26*y
    s+=f'<circle cx="{X(0)}" cy="{Y(0)}" r="104" fill="#b9ddf5" stroke="#1b5fc4" stroke-width="2.5"/><circle cx="{X(2)}" cy="{Y(0)}" r="26" fill="#fff" stroke="#c0392b" stroke-width="2.5"/><line x1="{X(-4.5)}" y1="{Y(0)}" x2="{X(4.5)}" y2="{Y(0)}" stroke="#445a7e" stroke-dasharray="6 4"/>'
    s+=f'<circle cx="{X(0)}" cy="{Y(0)}" r="2" fill="#1d2540"/><circle cx="{X(-2/15)}" cy="{Y(0)}" r="2" fill="#0e6655"/><rect x="208" y="134" width="22" height="20" fill="none" stroke="#0e6655" stroke-dasharray="3 2"/>'
    s+=pt(X(2),Y(0),'#c0392b',4)+txt(X(2),125,'C','#c0392b')+txt(230,28,'Plaque évidée : G à gauche de O')
    s+='<path d="M208 154 L155 267 M230 154 L305 267" stroke="#64748b" stroke-dasharray="4 4" fill="none"/><rect x="72" y="267" width="316" height="78" rx="8" fill="#f3f6fa" stroke="#c8d4e5"/>'
    s+='<path d="M115 304 H345" stroke="#445a7e" stroke-width="1.8"/>'
    s+=pt(175,304,'#0e6655',5)+pt(270,304,'#1d2540',5)+txt(175,291,'G','#0e6655')+txt(270,291,'O')+txt(175,325,'−2/15','#0e6655')+txt(270,325,'0')
    s+=txt(230,341,'Grossissement (non à l’échelle)',col='#5b6785',bold=False)
    return s+'</svg>'
M3['sections'][0]=(M3['sections'][0][0],M3['sections'][0][1].replace('Le barycentre est plus proche du point qui a le plus grand coefficient.','Pour deux points distincts à coefficients strictement positifs, G est plus proche du point de coefficient le plus grand. Avec un coefficient négatif, G peut être extérieur au segment.'))
add(M3,[
 ('Quatre points et calcul vectoriel dans l’espace',p('Pour A,B,C,D de coefficients a,b,c,d, somme S non nulle, G vérifie aGA+bGB+cGC+dGD=0. Pour tout M, aMA+bMB+cMC+dMD=S·MG. Si S=0 la somme est indépendante de M ; pas de barycentre unique. Multiplier les coefficients par une constante non nulle laisse G inchangé. Grouper des points si leur somme partielle est non nulle. Exemple : A(0;0;0), B(4;0;0), C(0;2;0), D(0;0;6), coefficients tous 1 : G(1;0,5;1,5).')),
 ('Centre d’inertie de plaque évidée',p('Disque de rayon 4 centré en O(0;0), trou rayon 1 centré en C(2;0). Densité uniforme. Aires 16π et −π : xG=−2π/(15π)=−2/15, yG=0.')+fig(disk(),'Le centre se déplace à l’opposé du trou.')),
 ('Lignes de niveau et distance',p('A(−1;0), B(1;0) : MA·MB=x²+y²−1. MA·MB=k équivaut à x²+y²=k+1. Rayon au carré négatif : vide ; zéro : O ; positif : cercle. Pour aMA²+bMB²=k avec a+b≠0, réduire par le barycentre. Pour u·OM=k avec u non nul, droite de normal u. Distance de A(2;1) à 3x+4y−5=0 : |6+4−5|/5=1.'))],
 [('A(0;0), B(4;0), C(0;2), D(4;2), coefficients 1,2,1,2. G ?','Somme 6 ; G(16/6;6/6)=(8/3;1).'),
 ('A(1;0), B(−1;2), coefficients 2 et −2. Barycentre ? 2MA−2MB ?','Somme nulle : pas de barycentre unique. 2(MA−MB)=2BA=(4;−4).'),
 ('Plaque aire 20, centre (0;0), trou aire 4, centre (2;1). Centre ?','Somme signée 16. G(−8/16;−4/16)=(−1/2;−1/4).'),
 ('Lieu MA·MB=3 pour A(−1;0), B(1;0).','x²+y²−1=3 ⇒ cercle de centre O et rayon 2.'),
 ('Distance M(1;2) à 3x−4y+1=0 ?','|3−8+1|/5=4/5.')],
 ['Barycentre de quatre points : somme des coefficients non nulle.','Plaque homogène : pondérer les centres par leurs aires, aire algébrique négative pour un trou.'],
 [('Barycentre','∑αᵢGAᵢ=0, ∑αᵢ≠0'),('Réduction','∑αᵢMAᵢ=(∑αᵢ)MG'),('Distance point-droite','|aα+bβ+c|/√(a²+b²)')],
 ['Vérifier la somme des coefficients avant division.','Dessiner la plaque et identifier les aires signées.'])

# Études de fonctions : conserver les primitives historiques en complément facultatif.
M10['titre']='Étude et représentation graphique des fonctions'
old_ex=M10['exercices'];old_examples=deepcopy(M10['exemples'])
M10['retenir']=[M10['retenir'][0],'Étudier des polynômes (degré ≤3), rationnelles (numérateur et dénominateur degré ≤2), irrationnelles simples et sinus/cosinus/tangente.','Justifier une asymptote oblique proposée y=ax+b en montrant que f(x)−(ax+b) tend vers zéro.','Résoudre graphiquement f(x)=g(x), f(x)>g(x) et f(x)=m.']
M10['formules']=[[dt('Verticale'),hl('lim f(x)=±∞ en a ; x=a')],[dt('Oblique'),hl('lim[f(x)−(ax+b)]=0')],[dt('Axe'),hl('f(2a−x)=f(x)')],[dt('Centre'),hl('f(2a−x)+f(x)=2b')]]
M10['sections']=M10['sections'][:1]
M10['vocab']=['Domaine de définition.','Fonction de raccordement : expressions différentes selon l’intervalle.','Asymptote, tangente, extremum.']
M10['exemples']=[z for z in old_examples if 'primitive' not in z[0].lower() and 'primitive' not in z[1].lower()]
M10['exercices']=[old_ex[1]]
M10['methode']=['Domaine et symétries.','Limites aux bornes, asymptotes.','Dériver, étudier le signe de f′ et établir le tableau de variations.','Tracer et résoudre graphiquement les équations demandées.']
M10['pieges']=['Ne pas tracer la courbe au-delà du domaine.','Une asymptote peut être traversée ailleurs.','La recherche systématique d’asymptotes obliques n’est pas demandée en S2 : justifier la droite proposée.']
def raccord():
    s=svg_open(440,300,'Fonction x² à gauche de 1 et 2x−1 à droite, raccord en (1,1)',15)
    X=lambda x:180+65*x;Y=lambda y:238-40*y
    s+=axes(X(0),Y(0),X(-2.2),X(3.6),22,260)
    for k in (-2,-1,1,2,3):s+=txt(X(k),Y(0)+20,str(k),bold=False)
    for k in (1,2,3,4,5):s+=txt(X(0)-15,Y(k)+5,str(k),anchor='end',bold=False)
    s+=courbe(lambda x:x*x,-2,1,X(0),Y(0),65,40,col='#1b5fc4',w=3)+courbe(lambda x:2*x-1,1,3,X(0),Y(0),65,40,col='#0e6655',w=3)
    return s+pt(X(1),Y(1),'#c0392b',5)+txt(X(1)+25,Y(1)-13,'(1,1)','#c0392b')+txt(80,40,'x²','#1b5fc4')+txt(370,50,'2x−1','#0e6655')+'</svg>'
add(M10,[
 ('Étudier les fonctions par type',table(['Type','Méthode spécifique'],[['Polynôme degré 2 ou 3','Domaine R, limites des termes dominants, dérivée.'],['Rationnelle p/q','Exclure les zéros de q, limites latérales et asymptotes proposées.'],['Irrationnelle','Radicande ≥0 ; attention aux bornes et demi-tangentes.'],['Circulaire','Période, parité, valeurs usuelles.'],['Raccordement','Contrôler chaque expression puis continuité et dérivabilité au point de jonction.']])),
 ('Exemple complet : raccordement',p('f(x)=x² si x≤1 et f(x)=2x−1 sinon. Domaine R. En 1, limites gauche/droite=1=f(1), donc continuité. Dérivées 2x et 2 ; en 1, nombres dérivés égaux à 2. Décroissante jusqu’à 0, puis croissante ; minimum f(0)=0. Tangente au raccord : y=2x−1.')+fig(raccord(),'Courbe de raccordement continue et dérivable au point (1,1).')),
 ('Complément historique : primitives, hors programme Première S2',note('Les primitives sont au programme de Première S1, non à celui de Première S2/S4. Cette partie et les deux anciens exercices sont conservés à titre d’approfondissement facultatif pour la Terminale ; ils ne sont pas exigibles.')+p('Une primitive F de f vérifie F′=f sur un intervalle. Deux primitives diffèrent d’une constante. Exemple : une primitive de (2x+1)⁴ est (2x+1)⁵/10. Préciser le domaine et distinguer l’exposant −1.'))],
 [('Étudier f(x)=x³−3x : domaine, dérivée, variations et extremums.','D=R ; f′=3(x−1)(x+1). Croissante sur ]−∞;−1], décroissante sur [−1;1], croissante sur [1;+∞[. Maximum local 2 en −1, minimum local −2 en 1.'),
 ('f(x)=(x²+2)/(x−1) : justifier l’asymptote y=x+1 et déterminer la verticale.','f=x+1+3/(x−1) ; reste →0 à l’infini. x=1 verticale car numérateur tend vers 3 et dénominateur vers 0.'),
 ('h(x)=√(x−1) : domaine, limite en 1 à droite et variations.','D=[1;+∞[, limite 0=h(1), h′>0 pour x>1 ; croissante, demi-tangente verticale en 1.'),
 ('f(x)=sin(2x). Donner une période, sa parité, et résoudre f(x)=0 sur [0;π].','Période π, impaire. 2x=kπ, donc solutions 0, π/2, π.'),
 ('f=x² pour x≤1, 2x−1 sinon. Résoudre f(x)=4.','Sur x≤1 : x=−2 ; sur x>1 : x=5/2. S={−2;5/2}.')])
M10['exercices'] += [(('<strong>Facultatif – hors programme Première S2.</strong> '+old_ex[i][0]),old_ex[i][1]) for i in [0,2]]

# Limites, continuité et prolongement.
def hole():
    s=svg_open(440,270,'Courbe y=x+1 avec trou en (1,2)',16)
    X=lambda x:105+85*x;Y=lambda y:215-42*y
    s+=axes(X(0),Y(0),40,420,32,237)
    for k in (0,1,2,3):s+=txt(X(k),Y(0)+19,k,bold=False)
    for k in (1,2,3,4):s+=txt(X(0)-13,Y(k)+5,k,anchor='end',bold=False)
    return s+f'<line x1="{X(-.6)}" y1="{Y(.4)}" x2="{X(3.2)}" y2="{Y(4.2)}" stroke="#1b5fc4" stroke-width="3"/><circle cx="{X(1)}" cy="{Y(2)}" r="7" stroke="#c0392b" fill="white" stroke-width="3"/>'+txt(X(1)+65,Y(2)+22,'trou (1,2)','#c0392b')+txt(240,22,'f(x) = (x²−1)/(x−1)')+'</svg>'
add(M6,[
 ('Limites latérales',p('Pour f(x)=|x|/x, f(x)=−1 à gauche de 0 et f(x)=1 à droite. Les limites diffèrent : aucune limite en 0. Pour 1/x, limites −∞ à gauche et +∞ à droite ; x=0 verticale.')),
 ('Prolongement par continuité',p('g(x)=(x²−1)/(x−1) vaut x+1 pour x≠1. Limite 2 en 1. Poser g(1)=2 rend g continue. Un trou n’est pas une asymptote.')+fig(hole(),'Le prolongement consiste à ajouter le point manquant.')),
 ('Continuité et bijection',p('Une fonction continue et strictement monotone sur I est bijective de I sur f(I). Par exemple x↦x² sur [0;2] est bijective sur [0;4] ; réciproque √y.'))],
 [('Limites en 0 de |x|/x ?','Gauche −1, droite 1 ; pas de limite.'),
 ('lim(x→4) (√x−2)/(x−4) ?','Pour x≠4, multiplier par le conjugué : 1/(√x+2) →1/4.'),
 ('Quelle valeur a rend continue f=x² si x<2, a si x=2, 3x−2 si x>2 ?','Limites gauche et droite valent 4 ; a=4.'),
 ('Prolonger g(x)=(x²−9)/(x−3) en 3.','g=x+3 pour x≠3 ; limite 6, poser g(3)=6.'),
 ('Justifier que x↦x²+1 est bijective de [0;3] sur un intervalle à préciser.','Continue strictement croissante ; image [1;10].')],
 ['Comparer limites gauche/droite, puis valeur en a.','Prolongement : attribuer la limite finie au point manquant.','Continue et strictement monotone ⇒ bijection vers son image.'],
 [],['Vérifier le domaine avant simplification ou multiplication par un conjugué.'])

# Algèbre.
add(M1,[
 ('Équations ramenées au second degré',p('x⁴−5x²+4=0 : X=x²≥0 donne X=1 ou 4, puis x=±1 ou ±2. Pour x²−2mx+1, Δ=4(m²−1) ; deux racines si |m|>1, double si |m|=1, aucune sinon.')+note('Les inéquations irrationnelles ne sont pas exigibles en S2/S4 ; les équations irrationnelles et paramètres simples le sont.')),
 ('Gauss R³',p('x+y+z=6, 2x−y+z=3, x+2y−z=2. L₂−2L₁ donne −3y−z=−9 ; L₃−L₁ donne y−2z=−4 ; donc z=3, y=2, x=1.')),
 ('Programmation linéaire',p('Si x,y≥0, x+y≤6, x≤4,y≤3, sommets (0,0),(4,0),(4,2),(3,3),(0,3). P=3x+2y donne 0,12,16,15,6 ; maximum 16 en (4,2). Un objectif affine atteint un maximum à un sommet au moins du polygone borné.'))],
 [('Résoudre √(x+3)=x−1.','x≥1. x+3=(x−1)² ⇒ x²−3x−2=0 ; seule (3+√17)/2 satisfait x≥1.'),
 ('Gauss : x+y+z=6, x−y+z=2, x+y−z=0.','2y=4, 2z=6 ⇒ y=2,z=3,x=1.'),
 ('Nombre de racines de x²−2mx+4=0 selon m ?','Δ=4m²−16 ; deux si |m|>2, double si |m|=2, aucune si |m|<2.'),
 ('Maximiser P=2x+3y avec x,y≥0,x+y≤5,y≤3.','Sommets (0,0),(5,0),(2,3),(0,3) donnent 0,10,13,9. Max 13 en (2,3).')],
 ['Résoudre des systèmes de trois inconnues avec le pivot de Gauss.','Programmer graphiquement les contraintes et tester les sommets.'])
add(M2,[
 ('Restriction et lecture graphique',p('Pour f:R→R, f(x)=x², la restriction à [0;+∞[ devient bijective en choisissant aussi l’ensemble d’arrivée [0;+∞[. Restriction et changement de codomaine sont distincts. f([−1;2])=[0;4] ; f⁻¹([1;4])=[−2;−1]∪[1;2].')),
 ('Image réciproque',p('La courbe d’une bijection réciproque est symétrique de celle de f par rapport à y=x dans un repère orthonormé. La préimage f⁻¹(B) comme ensemble existe aussi si f n’est pas bijective.'))],
 [('f(x)=x² : f([−2;1]) et f⁻¹([0;1]) ?','[0;4] et [−1;1].'),
 ('Restriction de x² à ]−∞;0] vers [0;+∞[ : bijection et réciproque ?','Strictement décroissante et surjective ; inverse y↦−√y.'),
 ('f(x)=2x−3 : réciproque, image de [0;4] ?','(y+3)/2 et [−3;5].')],
 ['Restriction : conserver la règle de calcul sur un sous-ensemble du domaine.'])
add(M4,[
 ('Tangente et inéquations',p('La tangente est définie si cos x≠0, π-périodique, strictement croissante sur ]−π/2;π/2[. Pour une inéquation, placer les solutions de l’égalité sur le cercle puis sélectionner les arcs qui vérifient l’inégalité.')),
 ('Chasles et linéarisation',p('(u,v)=π/3 et (v,w)=−π/6 ⇒ (u,w)=π/6 modulo 2π. Cos²x=(1+cos2x)/2 et sin²x=(1−cos2x)/2. Les transformations générales somme/produit ne sont pas exigibles en S2.'))],
 [('tan x=1 sur ]−π;π] ?','x=π/4+kπ ; −3π/4 et π/4.'),
 ('sin x≥1/2 sur [0;2π] ?','[π/6;5π/6].'),
 ('Linéariser 3cos²x−sin²x.','1+2cos2x.'),
 ('(u,v)=5π/6, (v,w)=π/2. Mesure principale de (u,w) ?','4π/3−2π=−2π/3.')],
 ['Chasles, équations et inéquations de tangente, linéarisation de cos² et sin².'],
 [('Tangente','tan(a+b)=(tan a+tan b)/(1−tan a tan b)'),('Linéarisation','cos²x=(1+cos2x)/2 ; sin²x=(1−cos2x)/2')])
add(M5,[
 ('Fonctions associées',table(['Fonction','Construction'],[['f(x−a)','Translation horizontale de a.'],['f(x)+b','Translation verticale de b.'],['|f(x)|','Replier au-dessus de l’axe les portions négatives.'],['f(|x|)','Conserver la partie d’abscisse positive ou nulle et la refléter.'],['f⁻¹, si bijective','Symétrie y=x.']])),
 ('Axes et centres quelconques',p('f(x)=1/(x−2)+3 : domaine stable en x↦4−x et f(4−x)+f(x)=6. I(2;3) centre. Pour (x−2)²+1, f(4−x)=f(x), axe x=2.'))],
 [('À partir de y=x², construire g=(x−2)²−3.','Translation (2;−3), sommet (2;−3), axe x=2.'),
 ('f=x² : f([−1;3]), f⁻¹([4;9]) ?','[0;9] et [−3;−2]∪[2;3].'),
 ('Montrer que I(1;−2) est centre de h(x)=1/(x−1)−2.','Domaine stable en 2−x ; h(2−x)+h(x)=−4.'),
 ('Décrire la courbe de |x²−1|.','Garder les portions x≤−1 ou x≥1, refléter la partie négative entre −1 et 1 au-dessus de l’axe.')],
 ['Fonctions associées : translations et symétries.','Centre I(a;b) si domaine stable sous 2a−x et f(2a−x)+f(x)=2b.'])

# Suites.
M7['sections'][2]=(M7['sections'][2][0],M7['sections'][2][1].replace('où ℓ vérifie ℓ = aℓ + b','où ℓ vérifie ℓ = aℓ + b (si a ≠ 1)'))
add(M7,[
 ('Représentation et bornes',p('Une suite se représente par les points (n;uₙ), sans joindre automatiquement les points : l’indice est entier. Une suite est majorée s’il existe M avec uₙ≤M pour tout n, minorée de manière analogue. Pour uₙ₊₁=f(uₙ), on peut lire les termes successifs en passant de la courbe y=f(x) à la droite y=x.')),
 ('Convergence et périodicité',p('1/n et 1/√n (n≥1) tendent vers zéro. (−1)ⁿ est périodique de période 2, bornée, mais divergente : ses sous-suites paires et impaires ont des valeurs différentes. Utiliser les règles sur les sommes, produits et quotients de limites sous leurs conditions.'))],
 [('uₙ=(−1)ⁿ+2. Bornes, période, convergence ?','1 et 3 ; période 2, ne converge pas.'),
 ('Somme des 8 premiers termes géométriques constants égaux à 5 ?','q=1, somme 8×5=40.'),
 ('u₀=4 et uₙ₊₁=uₙ+3. Expression et variations ?','Arithmétique, uₙ=4+3n croissante, tend vers +∞.'),
 ('Limite de (3n+1)/(2n+5) ?','Diviser par n ; limite 3/2.')],
 ['Cas q=1 : somme de N termes = Nu₀.','Une suite périodique peut être bornée sans converger.','uₙ₊₁=uₙ+b est arithmétique ; ne pas chercher de point fixe si b≠0.'])
# Transformations.
M8['retenir'][4]=M8['retenir'][4].replace('rapport k :','rapport k ≠ 0 :')
add(M8,[
 ('Transformations et points fixes',p('L’identité fixe tous les points ; une rotation non identique son centre ; une symétrie axiale les points de l’axe ; translation non nulle aucun point invariant. Une homothétie de rapport k≠0,1 fixe son centre. Le rapport 0 n’est pas bijectif.')),
 ('Compositions utiles',p('Rotations de même centre d’angles α et β : rotation d’angle α+β. Homothétie et rotation de même centre commutent. Symétries d’axes x=0 puis x=2 : x→−x→x+4, translation (4;0).'))],
 [('Deux rotations de centre O et angles π/3, −π/6 : composée ?','Rotation de centre O, angle π/6.'),
 ('Symétries d’axes y=0 puis y=3 : composée ?','y→−y→y+6 : translation (0;6).'),
 ('Rotation de centre O, angle π/2 puis homothétie de rapport 2 : image de (3;1) ?','(−1;3) puis (−2;6).'),
 ('Points invariants de la symétrie d’axe y=x et de la translation (0;2) ?','Tous les points x=y pour la symétrie ; aucun pour la translation.')],
 ['Rotation O d’angle θ : (x;y)↦(x cosθ−y sinθ;x sinθ+y cosθ).','Compositions, points invariants et reconnaissance analytique.'])
# Dérivation.
M9['retenir'][3]=M9['retenir'][3].replace('(√x)′ = 1/(2√x)','(√x)′ = 1/(2√x) pour x>0').replace('(1/x)′ = −1/x²','(1/x)′ = −1/x² pour x≠0')
add(M9,[
 ('Demi-tangentes et raccords',p('f(x)=|x| est continue en 0. Le taux f(h)/h vaut −1 pour h<0 et 1 pour h>0 : nombres dérivés distincts, non-dérivabilité et deux demi-tangentes.')),
 ('Approximation affine et optimisation',p('Près de x=4, f(x)=√x a f(4)=2 et f′(4)=1/4 ; √4,04≈2,01. Rectangle de périmètre 20 : A=x(10−x), dérivée 10−2x, maximum 25 pour x=5.'))],
 [('Dériver cos(3x−1).','−3 sin(3x−1), domaine R.'),
 ('|x−2| est-elle dérivable en 2 ?','Dérivées à gauche −1, à droite 1. Non dérivable ; demi-tangentes y=−(x−2) et y=x−2.'),
 ('Approcher √9,06 en 9.','3+0,06/6=3,01.'),
 ('Rectangle de périmètre 24, côtés x et 12−x. Aire maximale ?','A=12x−x² ; A′=12−2x ; maximum 36 pour x=6.')],
 ['Dérivée de f(ax+b)=a f′(ax+b) aux points de dérivabilité.','Approximation affine f(a+h)≈f(a)+h f′(a).','Dérivées latérales égales et finies ⇒ dérivabilité.'])
# Dénombrement.
add(M11,[
 ('Ensembles, arbres et tableaux',p('18 élèves aiment le sport, 12 aiment la lecture et 7 les deux. Union=18+12−7=23 ; dans une classe de 30, 7 n’aiment ni l’un ni l’autre.')+table(['Type','Modèle','Nombre'],[['2 choix successifs avec remise parmi 5 objets distincts','p-listes','25'],['2 choix successifs sans remise','arrangements','20'],['2 choix simultanés','combinaisons','10']])+p('L’ordre ne compte pas dans un tirage simultané. Pour des catégories croisées, un tableau évite de compter deux fois.'))],
 [('35 élèves, 18 étudient A, 16 B, 8 les deux. Union et aucun ?','18+16−8=26 ; aucun 9.'),
 ('Code de 3 positions parmi 5 chiffres, répétition autorisée. Nombre ?','5³=125.'),
 ('Six élèves : président et secrétaire, puis équipe non ordonnée de deux. Nombre ?','6×5=30 ; C(6;2)=15.'),
 ('Urne avec 3 rouges distinctes et 2 bleues distinctes : tirages successifs sans remise de deux couleurs différentes ?','3×2+2×3=12.')],
 ['Cardinal de l’union : n(E∪F)=n(E)+n(F)−n(E∩F).','Produit cartésien |E×F|=|E||F|.'])

# 31 décembre 2026 : trois compléments ciblés du référentiel S2/S4 (pp.47, 48, 52–53).
# Les exercices historiques et les adresses des fiches sont conservés.

def _cercle_angle_auxiliaire():
    s=svg_open(390,310,'Cercle unité : les deux points d’abscisse 1/2 forment les angles plus et moins pi sur trois',17)
    ox,oy,r=170,147,104
    x=ox+r/2; y=oy-r*sqrt(3)/2
    s+=axes(ox,oy,35,327,26,267)
    s+=f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="#1b5fc4" stroke-width="2.5"/><line x1="{x}" y1="48" x2="{x}" y2="247" stroke="#7d3c98" stroke-dasharray="6 4" stroke-width="2"/>'
    for yy in (y,2*oy-y):
        s+=f'<line x1="{ox}" y1="{oy}" x2="{x}" y2="{yy}" stroke="#0e6655" stroke-width="3"/>'+pt(x,yy,'#0e6655',5)
    s+=txt(305,65,'θ = π/3','#0e6655')+txt(305,235,'θ = −π/3','#0e6655')
    s+=txt(ox-10,oy+21,'O')+txt(x,oy+23,'1/2','#7d3c98')+txt(ox+r,oy+23,'1',bold=False)
    s+=txt(335,oy-7,'cos θ',bold=False)+txt(ox+5,22,'sin θ',bold=False)
    s+=txt(195,290,'Deux angles, même cosinus : 1/2','#7d3c98')+'</svg>'
    return s

add(M4,[('Angle auxiliaire : ramener une somme à un cosinus',
    p('Pour résoudre <b>a cos x + b sin x = c</b> lorsque a et b ne sont pas tous deux nuls, on pose R = √(a²+b²). On choisit φ tel que cos φ=a/R et sin φ=b/R. Les formules d’addition donnent alors a cos x+b sin x = R cos(x−φ). Le choix de φ dépend des deux signes, pas seulement de la tangente.')+
    p('<b>Exemple résolu.</b> √3 cos x+sin x=1 sur [0;2π[. Ici R=2, φ=π/6. Donc cos(x−π/6)=1/2. Les deux familles sont x−π/6=π/3+2kπ ou −π/3+2kπ (k entier). Dans l’intervalle demandé, <span class="hl">x=π/2 ou x=11π/6</span>.')+
    fig(_cercle_angle_auxiliaire(),'Sur le cercle unité, la droite d’abscisse 1/2 coupe le cercle en deux points. Ici θ=x−π/6 ; il faut ensuite ajouter π/6 et ramener les solutions dans l’intervalle.')+
    p('Avant de chercher un angle, contrôler |c/R| : au-delà de 1, aucun point du cercle ne convient.'))],
    [('Résoudre cos x+√3 sin x=√3 dans [0;2π[.','R=2 et on choisit φ=π/3. Alors cos(x−π/3)=√3/2, d’où x−π/3=±π/6+2kπ. Dans l’intervalle : <b>S={π/6 ; π/2}</b>. Vérification : aux deux valeurs, le membre de gauche vaut √3.'),
     ('Résoudre 2cos² x−1=−1/2 dans [0;π[.','La formule de duplication donne cos(2x)=−1/2. Comme 0≤2x&lt;2π, les solutions sont 2x=2π/3 et 4π/3. Ainsi <b>S={π/3 ; 2π/3}</b>.')],
    ['Angle auxiliaire : normaliser les coefficients avec R=√(a²+b²) avant de chercher les deux familles.'],
    [],['Après un changement θ=ax+b, revenir à x et vérifier l’intervalle initial.'])
M4['pieges'].append('Ne pas employer uniquement tan φ=b/a : la tangente ne distingue pas deux angles séparés de π, et a peut être nul.')


def _suite_discrete():
    s=svg_open(400,295,'Suite de volumes en litres, du rang zéro à six, points croissants de zéro vers la limite 48 litres',16)
    X=lambda n:55+47*n; Y=lambda u:245-3.9*u
    for u in (0,12,24,36,48):
        s+=f'<line x1="55" y1="{Y(u)}" x2="355" y2="{Y(u)}" stroke="#d5daea" stroke-width="1"/>'+txt(48,Y(u)+5,u,anchor='end',bold=False)
    s+=axes(X(0),Y(0),55,367,32,250)
    s+=f'<line x1="55" y1="{Y(48)}" x2="355" y2="{Y(48)}" stroke="#7d3c98" stroke-width="2.5" stroke-dasharray="6 4"/>'+txt(355,Y(48)-9,'limite 48 L','#7d3c98','end')
    for n in range(7):
        u=48*(1-(3/4)**n)
        s+=txt(X(n),266,n,bold=False)+pt(X(n),Y(u),'#0e6655',5)
    s+=txt(24,22,'uₙ (L)',anchor='start')+txt(373,282,'n',anchor='end')
    s+=txt(150,Y(21)+19,'21 L','#0e6655')+txt(336,Y(48)-29,'rang entier',bold=False)+'</svg>'
    return s

add(M7,[('Modéliser une évolution par récurrence',
    p('Modèle fictif : un réservoir idéal contient uₙ litres à la fin de l’étape n. À chaque étape, il conserve les trois quarts du volume précédent puis reçoit 12 L. On suppose le réservoir assez grand. On part de u₀=0 : <b>uₙ₊₁=(3/4)uₙ+12</b>. Les premiers termes sont 0 ; 12 ; 21 ; 27,75 ; 32,8125. Le gain n’est pas constant : ce n’est pas une suite arithmétique.')+
    p('Le volume d’équilibre satisfait ℓ=(3/4)ℓ+12, donc ℓ=48. La suite auxiliaire wₙ=uₙ−48 vérifie wₙ₊₁=(3/4)wₙ et w₀=−48. Par conséquent <span class="hl">uₙ=48[1−(3/4)ⁿ]</span>. Comme (3/4)ⁿ diminue vers zéro, uₙ croît vers 48 L ; il reste strictement inférieur à 48 pour tout rang fini.')+
    fig(_suite_discrete(),'Les points (n;uₙ) ne sont pas reliés : le modèle ne décrit que les rangs entiers. La droite pointillée est la limite, non un terme atteint.')+
    p('Une limite n’est pas forcément atteinte. Pour prouver une monotonie, étudier le signe de uₙ₊₁−uₙ au lieu de s’appuyer seulement sur le dessin.'))],
    [('Dans un modèle de volume fictif, v₀=64 et vₙ₊₁=vₙ/2+16. Calculer v₃, donner vₙ, le sens de variation et la limite.','v₁=48, v₂=40, <b>v₃=36</b>. Le point fixe est ℓ=32. Pour wₙ=vₙ−32, wₙ₊₁=wₙ/2 et w₀=32. Donc vₙ=32+32(1/2)ⁿ : suite strictement décroissante, minorée par 32, de limite <b>32</b>.'),
     ('Une association fictive reçoit 2400 F CFA le premier jour puis 150 F de moins chaque jour. Calculer les recettes du 9e jour et le total des 9 premiers jours.','Prendre u₀=2400 et r=−150. Le 9e jour correspond à n=8 : u₈=2400−8×150. La recette vaut <b>1200 F CFA</b>. Il y a 9 termes, donc S=9(2400+1200)/2, soit <b>16 200 F CFA</b>.')],
    ['Pour uₙ₊₁=auₙ+b avec a≠1, soustraire la solution ℓ=b/(1−a) pour obtenir une suite géométrique.'],
    [],['Après avoir conjecturé la limite sur un graphe discret, justifier algébriquement la formule et la convergence.'])
M7['methode'][0]='Nature d’une suite : calculer uₙ₊₁−uₙ ; pour le quotient uₙ₊₁/uₙ, vérifier d’abord que uₙ n’est pas nul.'


def _choix_comite():
    s=svg_open(380,255,'Deux cas disjoints pour choisir trois personnes parmi six : avec A, choisir deux parmi cinq ; sans A, choisir trois parmi cinq',17)
    s+='<rect x="77" y="17" width="226" height="42" rx="8" fill="#eef4ff" stroke="#1b5fc4"/>'+txt(190,44,'3 personnes parmi 6','#1b5fc4')
    s+='<path d="M190 60 V79 H104 V101 M190 79 H276 V101" fill="none" stroke="#5b6785" stroke-width="2.5"/>'
    for x,label,k in [(104,'Avec A','2 parmi 5'),(276,'Sans A','3 parmi 5')]:
        s+=f'<rect x="{x-75}" y="101" width="150" height="77" rx="8" fill="#effaf5" stroke="#0e6655"/>'+txt(x,124,label,'#0e6655')+txt(x,146,k,bold=False)+txt(x,166,'10 comités','#0e6655')
    s+='<path d="M104 179 V198 H276 V179 M190 198 V213" fill="none" stroke="#5b6785" stroke-width="2.5"/>'+txt(190,240,'Total : 10 + 10 = 20','#7d3c98')+'</svg>'
    return s

add(M11,[('Choisir en distinguant des cas disjoints',
    p('On veut former un comité de trois personnes parmi six, sans attribuer de rôles. Le choix n’est pas ordonné. Avec une personne repère A, il existe deux cas : A appartient au comité (choisir deux parmi les cinq autres) ou A n’y appartient pas (choisir trois parmi les cinq autres). Ces cas ne se recouvrent pas.')+
    fig(_choix_comite(),'Cas disjoints : C(5;2)+C(5;3)=10+10=20=C(6;3). C’est la relation de Pascal illustrée sur un choix réel de personnes.')+
    p('La règle <span class="hl">C(n;p)=C(n−1;p−1)+C(n−1;p)</span> vient de cette distinction. Dans un problème « au moins un », on peut aussi dénombrer tous les choix puis enlever ceux qui ne remplissent jamais la condition.')+
    p('Pour un binôme (a+b)ⁿ, le coefficient de aⁿ⁻ᵏbᵏ est C(n;k). Il compte les façons de choisir les k facteurs qui fournissent le terme b.'))],
    [('Huit élèves dont deux délégués veulent former un comité de quatre, sans rôles distincts. Combien de comités avec au moins un délégué ? Vérifier en séparant les cas.','Tous les comités : C(8;4)=70. Sans délégué : C(6;4)=15. Résultat <b>55</b>. Vérification : exactement un délégué donne 2×C(6;3)=40 ; les deux donnent C(6;2)=15 ; total 40+15=55.'),
     ('Dans le développement de (2+x)⁵, déterminer le coefficient de x³ et la somme de tous les coefficients.','Le terme en x³ est C(5;3)×2²×x³=10×4×x³ : coefficient <b>40</b>. Pour la somme des coefficients, prendre x=1 : (2+1)⁵. On obtient <b>243</b>.')],
    ['Relation de Pascal : C(n;p)=C(n−1;p−1)+C(n−1;p), pour 1≤p≤n−1.'],
    [],['Pour des cas disjoints, additionner leurs cardinaux ; pour « au moins un », vérifier par le complémentaire.'])
M11['pieges'].append('Ne pas compter les mêmes comités deux fois : séparer « exactement un » de « les deux » ou utiliser le complémentaire.')

# Repères facultatifs : les applications en Terminale sont distinctes du programme de Première.
M4['source'] += ' Repère pour la Terminale : <a href="../../maths/s2/2023_g2_sujet.pdf">Bac sciences 2023, 2e groupe, exercice 1 question 1</a> (forme trigonométrique d’un complexe, réutilisation des angles et des valeurs exactes). Copie web vérifiée.'
M7['source'] += ' Repère pour la Terminale : <a href="../../maths/s2/2020_g2_sujet.pdf">Bac sciences 2020, 2e groupe, exercice 1 question 2</a> (suite auxiliaire géométrique à partir d’une récurrence affine). Copie web vérifiée.'

# Formule condensée pour tenir sur 320 px ; mêmes termes et même somme.
M7['retenir'][0] = M7['retenir'][0].replace(r"\(N\times\dfrac{\text{premier terme}+\text{dernier terme}}{2}\)</span> (N = nombre de termes)", r"\(S=\dfrac{N(a+b)}{2}\)</span> (a = premier terme, b = dernier terme, N = nombre de termes)")

# Approfondissements ciblés : Première S2/S4, référentiel 2006 pp. 41, 49–50.
# Figures originales, situations fictives, aucune reprise d'un corrigé d'annale.
def _region_optimisation():
    s=svg_open(350,318,'Région admissible : premier quadrant, sous les droites 2x+y=10 et x+2y=8, quatre sommets O(0;0), A(5;0), B(4;2), C(0;4)',16)
    X,Y=lambda x:48+43*x,lambda y:249-43*y
    s+=txt(175,22,'Région des solutions','#1d2540')
    for i in range(1,7):
        s+=f'<path d="M{X(i)} {Y(0)} V{Y(5)}" stroke="#e6edf2"/>'+txt(X(i),Y(0)+21,str(i),bold=False)
    for i in range(1,6):
        s+=f'<path d="M{X(0)} {Y(i)} H{X(6)}" stroke="#e6edf2"/>'+txt(X(0)-15,Y(i)+5,str(i),bold=False)
    s+=f'<polygon points="{X(0)},{Y(0)} {X(5)},{Y(0)} {X(4)},{Y(2)} {X(0)},{Y(4)}" fill="#c5e9d8" stroke="#126b46" stroke-width="2.5"/>'
    s+=f'<path d="M{X(2.5)} {Y(5)} L{X(5)} {Y(0)}" stroke="#a7451b" stroke-width="2.5" stroke-dasharray="6 4"/>'
    s+=f'<path d="M{X(0)} {Y(4)} L{X(6)} {Y(1)}" stroke="#1b5fc4" stroke-width="2.5" stroke-dasharray="6 4"/>'
    s+=f'<path d="M{X(0)} {Y(5.2)} V{Y(0)} H{X(6.3)}" fill="none" stroke="#22344c" stroke-width="2"/>'
    for x,y,label,dx,dy in [(0,0,'O',-10,15),(5,0,'A',0,-11),(4,2,'B',17,-9),(0,4,'C',-15,-9)]:
        s+=f'<circle cx="{X(x)}" cy="{Y(y)}" r="4.5" fill="#126b46"/>'+txt(X(x)+dx,Y(y)+dy,label,'#126b46')
    s+=txt(X(6.45),Y(0)+5,'x')+txt(X(0)-2,Y(5.35),'y')
    s+='<path d="M20 282 H54" stroke="#a7451b" stroke-width="3" stroke-dasharray="6 4"/>'+txt(66,287,'2x+y=10','#85401c',anchor='start')
    s+='<path d="M185 282 H215" stroke="#1b5fc4" stroke-width="3" stroke-dasharray="6 4"/>'+txt(226,287,'x+2y=8','#1b5fc4',anchor='start')
    s+=txt(175,309,'Zone verte : contraintes simultanées','#126b46')+'</svg>'
    return s

add(M1,[('Paramètre et programmation linéaire : justifier chaque cas',
    p('Une équation à paramètre peut cesser d’être du second degré. Dans <span class="hl">(m−1)x²−2x+1=0</span>, commencer par m=1 : l’équation devient −2x+1=0 et a une seule solution. Pour m≠1, calculer Δ=4(2−m) et distinguer Δ positif, nul et négatif. Ne pas appliquer la formule des racines en divisant par m−1 lorsque m=1.')+
    p('Exemple de programmation linéaire : un atelier scolaire fictif prépare x lots de cahiers et y lots de feuilles. Deux réserves imposent 2x+y≤10 et x+2y≤8, avec x≥0 et y≥0. Chaque lot rapporte respectivement 3 ou 4 points à un projet. Chercher le maximum de P=3x+4y.')+
    fig(_region_optimisation(),'Les deux demi-plans et le premier quadrant se rencontrent dans le polygone OABC. Le point B est l’intersection des droites frontières.')+
    p('Le système 2x+y=10, x+2y=8 donne B(4;2). Sur les axes, A(5;0) et C(0;4).')+
    table(['Sommet','x','y','P'],[['O','0','0','0'],['A','5','0','15'],['B','4','2','20'],['C','0','4','16']])+
    p('L’objectif étant affine sur un polygone convexe borné, un maximum est atteint en au moins un sommet. Le résultat est <span class="hl">20 points au sommet B(4;2)</span>. Ici les coordonnées optimales sont entières, donc la solution convient aussi à des lots indivisibles. Un optimum du problème continu n’est pas toujours entier.'))],
    [('Résoudre selon m : (m−1)x²−2x+1=0. Préciser le nombre de racines réelles et donner la racine pour m=1 puis m=2.',
      'm=1 : −2x+1=0, donc <b>x=1/2</b>. Pour m≠1, Δ=4(2−m). Si m&lt;2 et m≠1, deux racines distinctes. Si m=2, l’équation est x²−2x+1=0, donc <b>x=1</b>, racine double. Si m&gt;2, aucune racine réelle. Pour m&lt;2 et m≠1, les racines valent (1±√(2−m))/(m−1).'),
     ('Un autre atelier fictif dispose des contraintes x≥0, y≥0, x+y≤7, 2x+y≤10. Maximiser P=4x+2y. Dessiner la région et discuter l’unicité.',
      'Les sommets sont (0;0), (5;0), (3;4), (0;7). Les scores sont 0, 20, 20 et 14. Comme P=2(2x+y), P≤20. <b>Tout point du segment reliant (5;0) à (3;4)</b> maximise P. Pour des lots entiers, les solutions sont (5;0), (4;2) et (3;4). Un optimum peut être atteint sur un côté entier du polygone.')],
    [],[],['Séparer d’abord les valeurs de paramètre qui annulent le coefficient dominant ; puis seulement utiliser le discriminant. Pour un objectif affine, contrôler les sommets et les éventuels côtés optimaux.'])
M1['pieges'].append('Conclure à un optimum unique sans vérifier si deux sommets voisins donnent la même valeur de l’objectif.')

def _application_fleches():
    s=svg_open(350,270,'Application injective de E={1,2,3} vers F={a,b,c,d} : 1 vers b, 2 vers c, 3 vers a ; d sans antécédent',17)
    s+=txt(89,25,'Départ E','#1b5fc4')+txt(261,25,'Arrivée F','#126b46')
    s+='<rect x="34" y="39" width="110" height="173" rx="13" fill="#edf5ff" stroke="#1b5fc4" stroke-width="2"/><rect x="206" y="39" width="110" height="224" rx="13" fill="#eff9f3" stroke="#126b46" stroke-width="2"/>'
    for y,a,b in [(73,'1','b'),(125,'2','c'),(177,'3','a')]:
        s+=f'<circle cx="89" cy="{y}" r="17" fill="#fff" stroke="#1b5fc4"/><circle cx="261" cy="{y}" r="17" fill="#fff" stroke="#126b46"/>'+txt(89,y+6,a,'#1b5fc4')+txt(261,y+6,b,'#126b46')
        s+=f'<path d="M108 {y} H239 L232 {y-5} M239 {y} L232 {y+5}" stroke="#43576e" stroke-width="2.6" fill="none"/>'
    s+='<circle cx="261" cy="229" r="17" fill="#fff4e8" stroke="#9e4d14" stroke-width="2" stroke-dasharray="4 3"/>'+txt(261,235,'d','#9e4d14')+txt(187,235,'Sans antécédent','#9e4d14',anchor='end')+'</svg>'
    return s

add(M2,[('Distinguer le codomaine de l’image, puis choisir une restriction',
    p('Considérons E={1;2;3} et F={a;b;c;d}. Une application est définie par f(1)=b, f(2)=c et f(3)=a. Chaque élément de E possède une seule image. Les trois images sont distinctes : f est injective. Mais d n’a aucun antécédent, donc f n’est pas surjective sur F.')+
    fig(_application_fleches(),'L’image effective est {a;b;c}. Il suffit ici de changer l’ensemble d’arrivée pour rendre f bijective ; le domaine E n’est pas modifié.')+
    p('Si on prend comme arrivée F′={a;b;c}, la même règle devient bijective. Sa réciproque échange chaque flèche : b→1, c→2, a→3. À l’inverse, pour une fonction qui prend deux fois la même valeur, il faut parfois restreindre le domaine. Pour u(x)=(x+2)²−3, la restriction à ]−∞;−2] est décroissante et bijective vers [−3;+∞[. En résolvant y=(x+2)²−3 avec x+2≤0, on obtient u⁻¹(y)=−2−√(y+3).')+
    p('Contrôle : u(−4)=1 et u⁻¹(1)=−4. Sur la branche croissante, on aurait choisi le signe positif devant la racine.'))],
    [('Soit E={a;b;c}, F={1;2;3}, f(a)=2, f(b)=1, f(c)=2. Est-ce une injection ou une surjection ? Choisir une restriction bijective et écrire sa réciproque.',
      'Non injective : a et c ont la même image 2. Non surjective : 3 n’est pas atteint. La restriction à {a;b}, en prenant {1;2} comme arrivée, est bijective. <b>f⁻¹(1)=b et f⁻¹(2)=a</b>. La restriction à {b;c} fonctionnerait aussi, avec f⁻¹(2)=c.'),
     ('g : [1;+∞[ → [0;+∞[, g(x)=√(x−1), h : ℝ → ℝ, h(x)=3−x. Trouver les domaines naturels et expressions de g∘h et h∘g.',
      'Pour g∘h, il faut h(x)≥1 : 3−x≥1, donc x≤2. <b>(g∘h)(x)=√(2−x)</b> sur ]−∞;2]. Pour h∘g, il faut x≥1 ; le résultat est <b>3−√(x−1)</b> sur [1;+∞[. Dans le premier cas on restreint le domaine de h pour que sa sortie appartienne au domaine de g.'),
     ('Soit v(x)=(x−3)²+4, définie sur ]−∞;3]. Préciser son image, justifier sa bijection vers cette image et déterminer v⁻¹(8).',
      'v est continue, strictement décroissante sur ]−∞;3] et son minimum est 4 en x=3. Son image est [4;+∞[. Elle y est bijective. Comme x−3≤0, <b>v⁻¹(y)=3−√(y−4)</b>. Pour y=8, v⁻¹(8)=1 ; contrôle v(1)=4+4=8.')],
    [],[],['Avant de parler de bijection, écrire explicitement le départ et l’arrivée. Pour une branche quadratique, le signe de la racine est déterminé par le domaine retenu.'])
M2['pieges'].append('Changer seulement l’ensemble d’arrivée ne rend pas une application injective si deux antécédents partagent déjà la même image.')

def _valeurs_absolues():
    s=svg_open(350,466,'Deux courbes distinctes : |x−1| a son sommet en (1;0) ; |x|−1 a son sommet en (0;−1), sur mêmes échelles',17)
    # Repères de mêmes unités ; valeurs calculées aux points d'angle.
    for top,lab,color,points in [
        (14,'A : |f(x)|','#9c361c',[(-2,3),(1,0),(3,2)]),
        (239,'B : f(|x|)','#1768ac',[(-2,1),(0,-1),(3,2)])
    ]:
        X=lambda x:154+36*x
        Y=lambda y:top+176-36*(y+1)
        s+=txt(14,top+19,lab,color,anchor='start')
        for t in range(-2,4):
            s+=f'<path d="M{X(t)} {Y(3)} V{Y(-1)}" stroke="#e0e9ee"/>'+txt(X(t),Y(0)+17,str(t) if t!=0 else '',bold=False)
        for t in [-1,1,2,3]:
            s+=f'<path d="M{X(-2)} {Y(t)} H{X(3)}" stroke="#e0e9ee"/>'+txt(X(0)-12,Y(t)+5,str(t),anchor='end',bold=False)
        s+=f'<path d="M{X(-2)-8} {Y(0)} H{X(3)+10} M{X(0)} {Y(-1)+8} V{Y(3)-9}" stroke="#27364e" stroke-width="1.8" fill="none"/>'
        s+=f'<path d="M{X(0)} {Y(-1)} L{X(3)} {Y(2)}" stroke="#8593a0" stroke-width="2.5" stroke-dasharray="5 4" fill="none"/>'
        s+='<polyline points="'+ ' '.join(f'{X(x)},{Y(y)}' for x,y in points)+f'" stroke="{color}" stroke-width="3.2" fill="none"/>'
        vx,vy=points[1]
        s+=f'<circle cx="{X(vx)}" cy="{Y(vy)}" r="5" fill="{color}"/>'+txt(X(vx)+10,Y(vy)+(34 if vy==0 else 20),f'({vx};{vy})',color,anchor='start')
        s+=txt(X(3)+19,Y(0)+5,'x')+txt(X(0)+10,Y(3)+4,'y')
    s+=txt(175,455,'Même échelle dans les deux repères','#1d2540',bold=False)+'</svg>'
    return s

add(M5,[('Reconnaître les courbes associées sans confondre deux valeurs absolues',
    p('Partons de f(x)=x−1. La courbe de <span class="hl">|f(x)|</span> garde la partie de f située au-dessus de l’axe des abscisses et renvoie la partie négative au-dessus. Son sommet est (1;0). La courbe de <span class="hl">f(|x|)</span> se construit autrement : conserver seulement la moitié droite de f, puis la réfléchir par rapport à l’axe des ordonnées. Son sommet est (0;−1).')+
    fig(_valeurs_absolues(),'Le tracé orange est |x−1| ; le tracé bleu est |x|−1. Les deux courbes ne sont pas égales. Les axes et les unités sont identiques dans les deux repères. Les pointillés gris rappellent la partie droite de la courbe de f.')+
    p('Une vérification simple évite une erreur de construction : pour x=0, |f(0)|=1 alors que f(|0|)=−1. De plus, f(|x|) est paire lorsque f est définie sur tous les |x| considérés, alors que |f(x)| ne l’est pas nécessairement.')+
    p('Pour une fonction homographique, les mêmes outils servent à lire une symétrie. Avec h(x)=2/(x+2)+1, écrire le domaine x≠−2 ; le centre est I(−2;1). Vérifier que h(−4−x)+h(x)=2. Si h est considérée de ℝ∖{−2} vers ℝ∖{1}, elle est bijective. La courbe de h⁻¹ est le reflet de la courbe de h sur la droite y=x ; ses asymptotes sont donc x=1 et y=−2.'))],
    [('Pour f(x)=x−2, comparer g(x)=|f(x)| et k(x)=f(|x|). Donner les zéros, les axes de symétrie et les valeurs en x=−3 puis x=0.',
      'g(x)=|x−2| : zéro 2, axe x=2, g(−3)=5 et g(0)=2. k(x)=|x|−2 : zéros −2 et 2, axe x=0, k(−3)=1 et k(0)=−2. <b>Les courbes sont différentes</b> : l’une replie les ordonnées négatives, l’autre réfléchit la partie droite.'),
     ('Soit f : ℝ∖{3} → ℝ∖{−1}, f(x)=−1+4/(x−3). Déterminer le centre de sa courbe, vérifier la bijection, puis donner la réciproque et son centre.',
      'Le domaine est stable par x↦6−x et f(6−x)+f(x)=−2 : <b>I(3;−1)</b>. Pour y≠−1, y+1=4/(x−3) donne un unique x=3+4/(y+1), qui n’est pas 3. Donc f est bijective et f⁻¹(y)=3+4/(y+1). La courbe réciproque est symétrique de celle de f par rapport à y=x : son centre est <b>J(−1;3)</b>.')],[],[],['Pour construire une courbe associée, suivre un point repère et contrôler une valeur numérique ; pour le reflet de la réciproque, garder la même unité sur les deux axes.'])
M5['pieges'].append('Confondre |f(x)| (agir sur l’ordonnée) et f(|x|) (agir sur l’abscisse avant d’appliquer f).')

M1['source'] += ' Repère pour la Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, exercice 1 question 1</a> : factorisation d’un polynôme dans ℂ (prolongement étudié en Terminale, pas au programme de Première).'
M2['source'] += ' Repère pour la Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, problème C</a> : restriction bijective et représentation de la réciproque.'
M5['source'] += ' Repère pour la Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, problème B, question 3 et partie C</a> : domaine, valeur absolue et courbe réciproque, avec de nouvelles fonctions au programme de Terminale.'

# Analyse : limites, dérivation et discussion graphique, référentiel Première S2/S4 pp. 42–46.
def _trou_ou_asymptote():
    s=svg_open(350,480,'Deux types de discontinuité en 2 : f égale x+3 sauf le point manquant (2;5) ; g égale 1−3/(x−2) avec asymptote verticale x=2 et horizontale y=1',16)
    # Panneaux sur les mêmes limites en abscisse ; échelles verticales propres et graduées.
    for top,lab,ymin,ymax in [(12,'A : un point manquant',0,8),(245,'B : une asymptote verticale',-4,6)]:
        X=lambda x:40+52*(x+1)
        Y=lambda y:top+195-(y-ymin)*154/(ymax-ymin)
        s+=txt(175,top+19,lab,'#1d2540')
        step=2
        for x in range(-1,5):
            s+=f'<path d="M{X(x)} {Y(ymin)} V{Y(ymax)}" stroke="#e6edf2"/>'+txt(X(x),Y(ymin)+18,str(x),bold=False)
        for y in range(ymin,ymax+1,step):
            s+=f'<path d="M{X(-1)} {Y(y)} H{X(4)}" stroke="#e6edf2"/>'+txt(X(-1)-9,Y(y)+5,str(y),anchor='end',bold=False)
        s+=f'<path d="M{X(-1)} {Y(0)} H{X(4)+8} M{X(0)} {Y(ymin)} V{Y(ymax)-7}" stroke="#27364e" stroke-width="1.7" fill="none"/>'
        if top==12:
            s+=f'<path d="M{X(-1)} {Y(2)} L{X(4)} {Y(7)}" stroke="#126b46" stroke-width="3.3" fill="none"/><circle cx="{X(2)}" cy="{Y(5)}" r="6" fill="#fff" stroke="#126b46" stroke-width="3"/>'+txt(X(2)+12,Y(5)+18,'(2;5)','#126b46',anchor='start')
        else:
            s+=f'<path d="M{X(2)} {Y(ymin)} V{Y(ymax)} M{X(-1)} {Y(1)} H{X(4)}" stroke="#a34520" stroke-width="2.1" stroke-dasharray="6 4" fill="none"/>'
            # Draw only values visible inside the plotted domain.
            for a,b in [(-1,1.4),(2.6,4)]:
                points=[]
                for i in range(121):
                    x=a+(b-a)*i/120;y=1-3/(x-2)
                    if ymin<=y<=ymax:points.append(f'{X(x):.1f},{Y(y):.1f}')
                s+=f'<polyline points="{" ".join(points)}" stroke="#1768ac" stroke-width="3.2" fill="none"/>'
            s+=txt(X(2)+7,Y(ymax)-8,'x=2','#a34520',anchor='start')+txt(X(3.9),Y(1)-8,'y=1','#a34520',anchor='end')
        s+=txt(X(4)+16,Y(0)+5,'x')+txt(X(0)+9,Y(ymax)-4,'y')
    s+='</svg>'
    return s

add(M6,[('Un trou dans une courbe n’est pas une asymptote',
    p('Pour f(x)=(x²+x−6)/(x−2), le domaine exclut 2. Comme le numérateur vaut (x−2)(x+3), on a f(x)=x+3 pour x≠2. Les deux limites en 2 valent 5 ; il suffit de poser f(2)=5 pour prolonger la fonction par continuité.')+
    p('Comparons avec g(x)=(x−5)/(x−2)=1−3/(x−2). Le numérateur vaut −3 en 2 : impossible de supprimer le dénominateur. Quand x approche 2 par la gauche, g tend vers +∞ ; par la droite, g tend vers −∞. La verticale x=2 est une asymptote, non un point manquant. Comme g tend vers 1 en ±∞, y=1 est une asymptote horizontale.')+
    fig(_trou_ou_asymptote(),'Dans A, le cercle vide signale une valeur absente mais une limite finie ; dans B, les pointillés sont les deux asymptotes. Une factorisation et les signes près du dénominateur permettent de distinguer les situations.')+
    p('L’étude d’une limite utilise les valeurs voisines ; elle ne suppose pas que la fonction est définie au point. Pour un prolongement continu, il faut et il suffit ici que les limites latérales existent, soient finies et égales.'))],
    [('Pour x≠−1, soit f(x)=(x²+mx+2)/(x+1). Quelle valeur de m permet une limite finie en −1 ? Donner sa valeur et le prolongement.',
      'Le numérateur en −1 vaut 3−m. Pour une limite finie, il faut m=3, sinon le quotient diverge près de −1. Avec m=3, x²+3x+2=(x+1)(x+2). Pour x≠−1, f(x)=x+2 et la limite en −1 vaut <b>1</b>. On pose f(−1)=1.'),
     ('Soit g(x)=3+2/(x+4). Donner le domaine, les limites à gauche et à droite de −4, puis les limites en ±∞ et les asymptotes.',
      'D=ℝ∖{−4}. Pour x&lt;−4, le dénominateur est négatif et tend vers 0 : limite −∞. Pour x&gt;−4, il est positif : limite +∞. Aux deux infinis, le quotient tend vers 0, donc g tend vers 3. Asymptotes : <b>x=−4</b> et <b>y=3</b>. Aucun prolongement continu réel en −4.')],
    [],[],['En un zéro du dénominateur, examiner d’abord le numérateur. Si les deux s’annulent, chercher une simplification ; sinon examiner le signe du dénominateur de chaque côté.'])

def _tangente_mouvement():
    s=svg_open(350,294,'Position du cycliste s(t)=t²+2t de 1 à 4 secondes et tangente y=8t−9 en t=3 : point (3;15) et pente 8 m/s',16)
    X,Y=lambda t:37+65*(t-1),lambda v:240-7.4*v
    s+=txt(175,22,'Position et tangente','#1d2540')
    for t in range(1,5):
        s+=f'<path d="M{X(t)} {Y(0)} V{Y(26)}" stroke="#e6edf2"/>'+txt(X(t),Y(0)+19,str(t),bold=False)
    for v in range(0,26,5):
        s+=f'<path d="M{X(1)} {Y(v)} H{X(4.5)}" stroke="#e6edf2"/>'+txt(X(1)-9,Y(v)+5,str(v),anchor='end',bold=False)
    s+=f'<path d="M{X(1)} {Y(26)} V{Y(0)} H{X(4.5)+15}" fill="none" stroke="#27364e" stroke-width="1.8"/>'
    pts=[(1+i/40, (1+i/40)**2+2*(1+i/40)) for i in range(121)]
    s+='<polyline points="'+' '.join(f'{X(t):.2f},{Y(v):.2f}' for t,v in pts)+'" stroke="#126b46" stroke-width="3.4" fill="none"/>'
    s+=f'<path d="M{X(1.125)} {Y(0)} L{X(4.25)} {Y(25)}" stroke="#a34520" stroke-width="2.7" stroke-dasharray="7 4" fill="none"/><circle cx="{X(3)}" cy="{Y(15)}" r="5.5" fill="#126b46"/>'+txt(X(3)-9,Y(15)-11,'A(3;15)','#126b46',anchor='end')
    s+=txt(X(4.49)+8,Y(0)+19,'t (s)',anchor='start')+txt(X(1)+4,Y(26)-6,'s (m)',anchor='start')
    s+='<path d="M15 277 H40" stroke="#126b46" stroke-width="3"/>'+txt(48,282,'Position','#126b46',anchor='start')+'<path d="M160 277 H188" stroke="#a34520" stroke-width="3" stroke-dasharray="6 4"/>'+txt(196,282,'Tangente','#a34520',anchor='start')+'</svg>'
    return s

add(M9,[('Du taux de variation à la vitesse instantanée',
    p('Modèle fictif : la position d’un cycliste sur une ligne est s(t)=t²+2t, en mètres, avec t en secondes. Entre t=2 et t=3, le taux de variation est (s(3)−s(2))/(3−2)=7 m/s : c’est la vitesse moyenne sur une seconde.')+
    p('La vitesse instantanée à t=3 est le nombre dérivé s′(3). On calcule s′(t)=2t+2, donc s′(3)=8 m/s. La tangente au point A(3;15) a pour équation y=15+8(t−3), soit y=8t−9.')+
    fig(_tangente_mouvement(),'Le coefficient directeur de la tangente vaut 8 m/s. Les axes étant de grandeurs différentes, la pente doit être lue en unités, non seulement à l’œil.')+
    p('Près de t=3, la tangente fournit l’approximation s(3+h)≈15+8h. Ainsi pour h=0,1, on obtient 15,8 m ; le modèle exact donne 15,81 m. L’écart 0,01 m vient du terme h². L’approximation n’est pas une égalité valable loin du point.'))],
    [('Une position fictive est s(t)=2t²+t (m) pour 0≤t≤4 (s). Calculer la vitesse instantanée à t=2, la vitesse moyenne sur [2;3] et une approximation de s(2,05).',
      's′(t)=4t+1, donc <b>v(2)=9 m/s</b>. s(2)=10, s(3)=21 : vitesse moyenne 11 m/s. Approximation affine : s(2,05)≈10+9×0,05=<b>10,45 m</b>. La valeur exacte est 10,455 m, soit un écart de 0,005 m.'),
     ('Soit f(x)=x²−1 si x≤1, et a(x−1)+(x−1)² si x&gt;1. Montrer que f est continue en 1, puis déterminer a pour qu’elle soit dérivable et donner la tangente.',
      'f(1)=0, limite droite 0 : continuité pour tout a. Le taux à gauche tend vers 2 ; le taux à droite est a+(x−1), de limite a. La dérivabilité exige <b>a=2</b>. Alors f′(1)=2 et la tangente est y=2(x−1).')],[],[],['Dans un problème de mouvement, indiquer l’unité du nombre dérivé (m/s si la position est en m et le temps en s). Distinguer vitesse moyenne et instantanée.'])
M9['pieges'].append('Utiliser l’approximation affine comme une égalité exacte : vérifier la proximité du point de tangence et conserver les unités.')

def _discussion_m():
    s=svg_open(350,320,'Courbe f(x)=x³−6x²+9x, maximum local (1;4), minimum local (3;0). Horizontale y=2 croise trois fois la courbe',16)
    X,Y=lambda x:48+60*x,lambda y:214-34*y
    s+=txt(175,24,'Combien de solutions à f(x)=m ?','#1d2540')
    for x in range(0,5):
        s+=f'<path d="M{X(x)} {Y(-1)} V{Y(5)}" stroke="#e6edf2"/>'+txt(X(x),Y(0)+17,str(x),bold=False)
    for y in range(0,6):
        s+=f'<path d="M{X(-0.2)} {Y(y)} H{X(4.25)}" stroke="#e6edf2"/>'+txt(X(0)-13,Y(y)+5,str(y) if y else '',anchor='end',bold=False)
    s+=f'<path d="M{X(-0.2)} {Y(0)} H{X(4.5)} M{X(0)} {Y(-1)} V{Y(5.1)}" fill="none" stroke="#27364e" stroke-width="1.8"/>'
    s+=f'<path d="M{X(-0.1)} {Y(2)} H{X(4.2)}" stroke="#a34520" stroke-width="2.8" stroke-dasharray="6 4"/>'
    pts=[]
    for i in range(301):
        x=-.09+i*4.18/300;y=x**3-6*x*x+9*x
        if -1<=y<=5:pts.append(f'{X(x):.2f},{Y(y):.2f}')
    s+='<polyline points="'+' '.join(pts)+'" stroke="#126b46" stroke-width="3.4" fill="none"/>'
    for x,y,label,dx,dy in [(1,4,'(1;4)',10,-8),(3,0,'(3;0)',8,28)]:
        s+=f'<circle cx="{X(x)}" cy="{Y(y)}" r="5" fill="#126b46"/>'+txt(X(x)+dx,Y(y)+dy,label,'#126b46',anchor='start')
    for x in [2-sqrt(3),2,2+sqrt(3)]:
        s+=f'<circle cx="{X(x)}" cy="{Y(2)}" r="4.3" fill="#a34520" stroke="#fff" stroke-width="1"/>'
    s+=txt(X(4.18),Y(2)-9,'m=2','#a34520',anchor='end')+txt(X(4.58),Y(0)+5,'x')+txt(X(0)+8,Y(5.0)-4,'y')
    s+=txt(175,289,'Trois intersections si 0 &lt; m &lt; 4','#a34520')+txt(175,310,'Sur l’ensemble de la courbe réelle','#1d2540',bold=False)+'</svg>'
    return s

add(M10,[('Discussion graphique d’une équation à paramètre',
    p('Pour f(x)=x³−6x²+9x, on a D=ℝ et f′(x)=3(x−1)(x−3). La fonction croît sur ]−∞;1], décroît sur [1;3], puis croît sur [3;+∞[. Les niveaux des deux extremums locaux sont f(1)=4 et f(3)=0. Le terme x³ donne les limites −∞ à gauche et +∞ à droite.')+
    fig(_discussion_m(),'La droite horizontale d’ordonnée m=2 traverse la courbe trois fois. Les points extrêmes d’ordonnées 0 et 4 déterminent les cas limites.')+
    p('Une solution distincte de f(x)=m correspond à une intersection de la courbe avec y=m. Lire la totalité de chaque branche monotone, y compris les prolongements hors du dessin.')+
    table(['Niveau m','Nombre de solutions distinctes'],[['m&lt;0','1'],['m=0','2 (dont x=3 au minimum)'],['0&lt;m&lt;4','3'],['m=4','2 (dont x=1 au maximum)'],['m&gt;4','1']])+
    p('À m=0 et m=4, la droite est tangente à la courbe en un extremum : une même abscisse ne doit pas être comptée deux fois. Pour vérifier exactement une lecture, on peut résoudre l’équation algébrique lorsque c’est possible.'))],
    [('Avec f(x)=x³−6x²+9x, déterminer les trois solutions exactes de f(x)=2, puis vérifier le nombre d’intersections.',
      'x³−6x²+9x−2=(x−2)(x²−4x+1). Le premier facteur donne x=2. Le trinôme a discriminant 12, donc racines 2−√3 et 2+√3. <b>S={2−√3;2;2+√3}</b>. Cela concorde avec les trois intersections prévues lorsque 0&lt;m&lt;4.'),
     ('Étudier g(x)=x²/(x−1) : domaine, dérivée, variations, asymptotes et résolution de g(x)≤0.',
      'D=ℝ∖{1}. Dérivée : g′(x)=x(x−2)/(x−1)². g croît sur ]−∞;0] et [2;+∞[, décroît sur [0;1[ et ]1;2]. En 0, g(0)=0 (maximum local) ; en 2, g(2)=4 (minimum local). Le numérateur tend vers 1 en x=1 : limites −∞ à gauche, +∞ à droite, asymptote x=1. Division : g(x)=x+1+1/(x−1), asymptote y=x+1 aux infinis. Pour x&lt;1, le quotient est négatif ou nul ; pour x&gt;1, positif. <b>S=]−∞;1[</b>.')],[],[],['Dans une discussion f(x)=m, tracer les horizontales aux niveaux extrêmes et compter les intersections distinctes sur les branches monotones.'])
M10['pieges'].append('Confondre nombre de racines distinctes et multiplicité algébrique au point de tangence.')

M6['source'] += ' Repère Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, problème B.2 et B.6–7</a> : continuité, limites et asymptotes avec des fonctions avancées.'
M9['source'] += ' Repère Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, problème B.4 et B.8–9</a> : dérivées latérales, variations et tangentes.'
M10['source'] += ' Repère Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, problème B.9–10</a> : tableau de variations et représentation graphique ; la discussion f(x)=m est ici un entraînement propre à Première.'

# Les deux exercices historiques facultatifs et leur section restent à la fin,
# après tous les exercices du programme (énoncés et corrections inchangés).
assert 'Complément historique' in M10['sections'][-2][0]
M10['sections'][-2:] = [M10['sections'][-1], M10['sections'][-2]]
assert all('Facultatif' in q for q,_ in M10['exercices'][-4:-2])
M10['exercices'][-4:] = M10['exercices'][-2:] + M10['exercices'][-4:-2]

# 31 décembre : approfondissements des quatre chapitres géométriques/statistiques.
def _niveau_pondere():
    s=svg_open(360,270,'Cercle de centre G(3;0), rayon 2 ; A(0;0), B(4;0). Pondération 1 et 3.',14)
    X=lambda x:40+42*x;Y=lambda y:133-42*y
    for y in (-2,-1,0,1,2):s+=f'<path d="M{X(-.6)} {Y(y)} H{X(5.5)}" stroke="#e3eaf0"/>'
    for x in range(6):
        s+=f'<path d="M{X(x)} {Y(-2.2)} V{Y(2.2)}" stroke="#e3eaf0"/>'
        s+=txt(X(x),Y(0)+18,str(x),bold=False)
    s+=axes(X(0),Y(0),X(-.6),X(5.5),Y(2.2),Y(-2.2))
    s+=f'<circle cx="{X(3)}" cy="{Y(0)}" r="84" fill="#d5f3e8" fill-opacity=".35" stroke="#126b46" stroke-width="3"/><path d="M{X(3)} {Y(0)} V{Y(2)}" stroke="#a34520" stroke-dasharray="5 4" stroke-width="2.5"/>'
    for x,label,col in [(0,'A','#1b5fc4'),(3,'G','#126b46'),(4,'B','#1b5fc4')]:s+=pt(X(x),Y(0),col,4)+txt(X(x),Y(0)-12,label,col)
    s+=txt(X(3)+13,Y(1),'r=2','#a34520',anchor='start')+txt(180,18,'MA² + 3MB² = 28','#126b46')+txt(180,253,'G(3;0) ; rayon = 2','#126b46')+'</svg>'
    return s

add(M3,[('Réduire une somme de carrés pondérés',p('Soient A et B distincts, a+b≠0, et G leur barycentre. Développer MA⃗=MG⃗+GA⃗ et MB⃗=MG⃗+GB⃗. Les termes croisés disparaissent car aGA⃗+bGB⃗=0. On obtient <span class="hl">aMA²+bMB²=(a+b)MG²+aGA²+bGB²</span>. Cette identité reste vraie avec des coefficients négatifs si la somme est non nulle.')+p('Exemple : A(0;0), B(4;0), a=1 et b=3. G(3;0) ; GA²+3GB²=9+3=12. Le niveau 28 donne MG²=4 : cercle de centre G, rayon 2.')+fig(_niveau_pondere(),'Le centre du cercle de niveau est G, pas le milieu de AB. Le rayon est lu avec les mêmes unités sur les deux axes.')+p('Si le carré du rayon obtenu est négatif, le lieu est vide ; s’il vaut zéro, le lieu est un seul point. Si a+b=0, ne pas appliquer la formule barycentrique : développer la différence de carrés directement.'))],
 [('A(0;0), B(4;0). Déterminer le lieu des niveaux MA²+3MB²=16 puis =8.', 'G(3;0) et MA²+3MB²=4MG²+12. Pour 16 : MG²=1, cercle de centre G et rayon 1. Pour 8 : MG²=−1, ensemble vide.'),
  ('Dans l’espace, A(0;0;0), B(6;0;0), C(0;6;0), D(0;0;6) ont pour coefficients 1,2,2,1. Calculer G, puis réduire MA⃗+2MB⃗+2MC⃗+MD⃗.', 'La somme des coefficients est 6. G((0+12+0+0)/6;(0+0+12+0)/6;(0+0+0+6)/6) = <b>G(2;2;1)</b>. Pour tout M, la somme vectorielle vaut 6MG⃗.')],
 ['Une somme pondérée de distances au carré se réduit au barycentre lorsque la somme des coefficients n’est pas nulle.'],
 [('Somme de carrés','aMA²+bMB²=(a+b)MG²+aGA²+bGB²')],['Calculer d’abord le point G et la constante, puis isoler MG².'])
M3['pieges'].append('Avec des poids négatifs, vérifier le signe du carré du rayon après division ; ne pas supposer que le barycentre reste dans le segment.')
M3['source']+=' Repère Terminale : <a href="../../maths/s2/2026_g1_sujet.pdf">Bac sciences 2026, 1er groupe, exercice 1.2</a> : barycentre à coefficients signés dans le plan complexe (prolongement, non exigible en Première).'

def _deux_reflexions():
    s=svg_open(360,310,'Deux symétries : P(2;1), P1(2;−1), P2(−1;2) ; rotation finale de +90 degrés.',14)
    X=lambda x:180+43*x;Y=lambda y:150-43*y
    for i in (-2,-1,0,1,2):
        s+=f'<path d="M{X(-2.65)} {Y(i)} H{X(2.65)} M{X(i)} {Y(-2.65)} V{Y(2.65)}" stroke="#e3eaf0"/>'
        if i:s+=txt(X(i),Y(0)+17,str(i),bold=False)+txt(X(0)-13,Y(i)+4,str(i),anchor='end',bold=False)
    s+=axes(X(0),Y(0),X(-2.65),X(2.65),Y(2.65),Y(-2.65))
    s+=f'<path d="M{X(-2.5)} {Y(-2.5)} L{X(2.5)} {Y(2.5)}" stroke="#126b46" stroke-width="2.2" stroke-dasharray="5 4"/>'
    s+=f'<path d="M{X(-2.5)} {Y(0)} H{X(2.5)}" stroke="#1b5fc4" stroke-width="2.2"/>'
    s+=f'<path d="M{X(2)} {Y(1)} V{Y(-1)}" stroke="#1b5fc4" stroke-width="2.8" stroke-dasharray="5 3"/><path d="M{X(2)} {Y(-1)} L{X(-1)} {Y(2)}" stroke="#126b46" stroke-width="2.8" stroke-dasharray="5 3"/>'
    for x,y,t,c,dx,dy in [(2,1,'P','#1b5fc4',16,-9),(2,-1,'P₁','#1b5fc4',15,18),(-1,2,'P₂','#126b46',-17,-12)]:s+=pt(X(x),Y(y),c,5)+txt(X(x)+dx,Y(y)+dy,t,c)
    s+=pt(X(0),Y(0),'#1d2540',4)+txt(X(0)+10,Y(0)-10,'O')+txt(180,19,'s₂ ∘ s₁ : rotation +90°')+txt(180,278,'s₁ : axe y=0','#1b5fc4')+txt(180,297,'s₂ : axe y=x','#126b46')+'</svg>'
    return s

add(M8,[('Deux réflexions d’axes sécants : ordre et angle',p('Soient s₁ la symétrie par rapport à l’axe des abscisses et s₂ la symétrie par rapport à la droite y=x. On a s₁(x;y)=(x;−y) et s₂(x;y)=(y;x). Ainsi s₂∘s₁(x;y)=(−y;x), rotation de centre O et d’angle +π/2. En ordre inverse, s₁∘s₂(x;y)=(y;−x), angle −π/2.')+fig(_deux_reflexions(),'La composition s₂∘s₁ envoie P sur P₁ puis P₂. Le signe de l’angle dépend de l’ordre.')+p('Lorsque deux axes se coupent en I, la composition de leurs symétries est une rotation de centre I et d’angle double de l’angle orienté entre les axes pris dans l’ordre ; s’ils sont parallèles, la composition est une translation.')),
 ('Reconnaître le centre d’une homothétie',p('Une application f(x;y)=(kx+a;ky+b), avec k≠0 et k≠1, est une homothétie. Son point fixe I(x₀;y₀) vérifie x₀=kx₀+a et y₀=ky₀+b. Donc I(a/(1−k);b/(1−k)). Un rapport négatif place le point image de l’autre côté du centre ; la distance au centre est multipliée par |k|. Si |k|≠1, les distances ne sont pas conservées.'))],
 [('Avec s₁ d’axe y=0 et s₂ d’axe y=x, calculer s₂∘s₁(1;−3) puis s₁∘s₂(1;−3). Identifier les deux rotations.', 's₁(1;−3)=(1;3), s₂(1;3)=(3;1) : rotation +π/2. Dans l’ordre inverse, s₂(1;−3)=(−3;1), s₁(−3;1)=(−3;−1) : rotation −π/2.'),
  ('Reconnaître f(x;y)=(−2x+6;−2y−3). Déterminer son centre, son rapport et l’image de A(3;1).', 'k=−2 ; I(6/3;−3/3)=(2;−1). f(3;1)=(0;−5). Vérification : IA⃗=(1;2) et IA′⃗=(−2;−4)=−2IA⃗. Homothétie non isométrique.'),
  ('Rotation de centre O et d’angle π/2 suivie d’une homothétie de même centre, rapport −2 : calculer l’expression et l’image de A(2;−1).', 'La rotation donne (−y;x), puis le rapport −2 donne (2y;−2x). A′(−2;−4). Cette composée fixe O et multiplie les longueurs par 2 ; elle combine une rotation d’angle −π/2 et une homothétie de rapport positif 2.')],
 ['Composer les symétries dans l’ordre ; résoudre f(I)=I pour reconnaître le centre d’une homothétie.'],[],['Écrire les deux expressions analytiques, puis substituer la première dans la seconde.'])
M8['pieges'].append('Une transformation à point fixe n’est pas nécessairement une isométrie : contrôler le facteur de longueur.')

def _triangle_espace():
    s=svg_open(360,310,'Triangle ABC dans un plan, intersection Q avec la droite passant par O, perspective non métrique.',14)
    P=lambda x,y,z:(155+105*x-40*y,245-24*y-80*z)
    O=P(0,0,0);A=P(1,0,0);B=P(0,2,0);C=P(0,0,2);Q=P(2/3,2/3,0)
    s+='<polygon points="'+' '.join(f'{x},{y}' for x,y in (A,B,C))+'" fill="#c6e8df" stroke="#126b46" stroke-width="2.5" fill-opacity=".8"/>'
    for end,lab,off in [(P(1.45,0,0),'x',(4,17)),(P(0,2.7,0),'y',(-7,-8)),(P(0,0,2.6),'z',(10,5))]:
        s+=f'<path d="M{O[0]} {O[1]} L{end[0]} {end[1]}" stroke="#334155" stroke-width="1.7"/>'+txt(end[0]+off[0],end[1]+off[1],lab)
    E=P(1.1,1.1,0);s+=f'<path d="M{O[0]} {O[1]} L{E[0]} {E[1]}" stroke="#a34520" stroke-width="3" stroke-dasharray="5 3"/>'
    for (x,y),label,col,dx,dy in [(O,'O','#334155',-13,15),(A,'A','#126b46',6,20),(B,'B','#126b46',-12,-9),(C,'C','#126b46',-13,-8),(Q,'Q','#a34520',9,-11)]:s+=pt(x,y,col,5)+txt(x+dx,y+dy,label,col)
    s+=txt(180,18,'Plan 2x+y+z=2','#126b46')+txt(180,284,'Q(2/3; 2/3; 0) : intersection','#a34520')+txt(180,303,'Perspective : longueurs non à l’échelle',bold=False)+'</svg>'
    return s

add(M12,[('Intersection droite-plan et aire d’un triangle',p('Exemple : A(1;0;0), B(0;2;0), C(0;0;2). AB⃗=(−1;2;0), AC⃗=(−1;0;2). Leur produit vectoriel est (4;2;2), non nul : les trois points ne sont pas alignés. Un normal simplifié est n=(2;1;1). Comme A appartient au plan, son équation est 2x+y+z=2. L’aire vaut ‖AB⃗×AC⃗‖/2=√6.')+p('La droite passant par O de direction (1;1;0) se paramètre par (t;t;0). On substitue dans le plan : 3t=2. Un seul point d’intersection, Q(2/3;2/3;0). Vérification : Q=A+(1/3)AB⃗, donc Q appartient même au segment AB.')+fig(_triangle_espace(),'Le produit vectoriel donne un normal au plan ABC ; le point Q vérifie à la fois les coordonnées de la droite et l’équation du plan.'))],
 [('A(2;0;0), B(0;3;0), C(0;0;3). Déterminer le plan ABC, l’aire du triangle et l’intersection avec la droite (t;t;0).', 'AB⃗=(−2;3;0), AC⃗=(−2;0;3). AB⃗×AC⃗=(9;6;6)=3(3;2;2), donc plan 3x+2y+2z=6. Aire = √(81+36+36)/2 = 3√17/2. Sur la droite, 5t=6, donc Q(6/5;6/5;0).'),
  ('La sphère de centre O(0;0;0) et rayon 5 est coupée par P : x+2y+2z=6. Calculer la distance de O au plan, le centre et le rayon du cercle de section.', 'Normal n=(1;2;2), ‖n‖=3. Distance d=|−6|/3=2&lt;5. Le projeté H est de la forme λn ; 9λ=6 ⇒ λ=2/3, H(2/3;4/3;4/3). Rayon de section √(25−4)=<b>√21</b>.')],
 ['Pour couper une droite par un plan, remplacer les coordonnées paramétriques dans l’équation du plan.'],[],['Vérifier que les deux vecteurs choisis dans le plan ne sont pas colinéaires avant de déterminer un normal.'])
M12['pieges'].append('Ne pas calculer l’aire d’un triangle avec le produit scalaire : utiliser la moitié de la norme du produit vectoriel.')

def _freq_conditionnelles():
    s=svg_open(360,232,'Fréquences du trajet à pied dans les classes A (60 %) et B (20 %) ; données fictives.',14)
    X=lambda v:115+2.06*v
    for val in (0,20,40,60,80,100):
        s+=f'<path d="M{X(val)} 36 V171" stroke="#e0e8ef"/>'+txt(X(val),187,str(val),bold=False)
    for lab,v,y,col in [('Classe A',60,68,'#126b46'),('Classe B',20,123,'#1b5fc4')]:
        s+=txt(105,y+16,lab,anchor='end')+f'<rect x="{X(0)}" y="{y}" width="{X(v)-X(0)}" height="26" rx="4" fill="{col}"/>'+txt(X(v)+11,y+17,str(v)+' %',col,anchor='start')
    return s+txt(180,19,'Part des élèves venant à pied')+txt(219,212,'Fréquence dans chaque classe (%)',bold=False)+txt(180,227,'Exemple fictif, deux groupes de 30',bold=False)+'</svg>'

add(M13,[('Comparer les fréquences conditionnelles',table(['Trajet / Classe','A','B','Total'],[['À pied','18','6','24'],['Autre','12','24','36'],['Total','30','30','60']])+p('Exemple fictif de deux classes dans un établissement au Sénégal : parmi les élèves de A, la fréquence de ceux qui viennent à pied est 18/30=60 %. En B, c’est 6/30=20 %. En revanche, parmi les élèves qui viennent à pied, la part de la classe A vaut 18/24=75 %.')+fig(_freq_conditionnelles(),'Les deux barres comparent la même condition : la classe de l’élève. Les données fictives ne représentent pas une enquête réelle.')+p('L’écart entre 60 % et 20 % est de 40 points de pourcentage. Une différence de fréquences signale une association dans ces données ; elle ne permet pas, à elle seule, de conclure à une causalité.'))],
 [('Des durées (en minutes) sont regroupées par classes [0;2[, [2;6[, [6;10[ avec effectifs 8, 12, 4. Calculer les densités, estimer la moyenne et la médiane en supposant une répartition uniforme dans la classe médiane.', 'Densités 8/2=4, 12/4=3, 4/4=1 élève par minute. Effectif total 24 ; moyenne estimée aux centres 1,4,8 : (8×1+12×4+4×8)/24=88/24=11/3 min. Le demi-effectif 12 appartient à [2;6[ ; par interpolation 2+4×(12−8)/12=10/3 min. Ces estimations ne sont pas des valeurs exactes.'),
  ('D’après le tableau des trajets, calculer la fréquence marginale « à pied », la fréquence de A parmi les élèves à pied, et l’écart des fréquences à pied entre A et B. Peut-on déduire une cause ?', 'Fréquence marginale 24/60=40 %. Parmi les 24 élèves à pied, 18 en A : 75 %. Parmi A : 18/30=60 %, parmi B : 6/30=20 %. Écart 40 points. Non, une association observée ne suffit pas à démontrer une cause.')],
 ['Une différence entre deux fréquences s’exprime en points de pourcentage.'],[],['Pour chaque fréquence conditionnelle, entourer le groupe de référence avant de diviser.'])
M13['pieges'].append('Ne pas confondre association statistique et causalité ; éviter aussi une extrapolation très éloignée du nuage de points.')
M13['source']+=' Repère Terminale : <a href="../../maths/s2/2024_g2_sujet.pdf">Bac sciences 2024, 2e groupe, exercice 1</a> : corrélation et estimation hors domaine observé (prolongement Terminale, la méthode des moindres carrés n’est pas exigible en Première S2/S4).'
