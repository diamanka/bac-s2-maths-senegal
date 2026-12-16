# Suivi de vérification des corrigés

Le dépôt est alimenté par plusieurs personnes et plusieurs IA. Un corrigé
« rédigé » sans relecture humaine identifiable reste donc **Rédigé non
vérifié**, même s'il semble juste. On ne promeut un corrigé en **Rédigé
vérifié** qu'après un contrôle effectif, consigné ici avec sa date.

## Grille de statuts (affichée aux élèves)

| Statut | Définition |
|---|---|
| Officiel | Corrigé de l'Office du Bac / UCAD, hébergé ici ou sur officedubac.sn |
| Rédigé vérifié | Rédigé pour le site, relu/vérifié question par question ; date affichée |
| Rédigé non vérifié | Rédigé pour le site (souvent par IA, calculs vérifiés), relecture par un enseignant non documentée |
| Partiel | Incomplet ou conditionnel ; ce qui manque est précisé |
| Externe | Hébergé chez un tiers ; disponibilité et contenu non garantis |

## Contrôle en 4 points avant promotion

1. Correspondance énoncé ↔ corrigé : même code d'épreuve, même groupe,
   toutes les questions traitées.
2. Recalcul indépendant des résultats numériques (ou vérification par
   ordinateur documentée).
3. Barème : points par question repris de l'officiel quand il existe.
4. Lisibilité : formules rendues, schémas présents ou décrits, aucun
   caractère illisible non signalé.

File de priorité : années décroissantes (2026 → 2024 d'abord), matières à
fort coefficient d'abord (maths, physique, SVT S1/S2), statuts non vérifiés
et externes d'abord.

## Journal

| Date | Épreuve / page | Contrôle effectué | Résultat |
|---|---|---|---|
| 2026-12-16 | Exercices, Limites et continuité, ex. 5 (`exercices/maths-tc-ch02.html`) | Recalcul du signe de f′, limites aux bornes et aux asymptotes, extrema | Tableau de variations ajouté (manquait sans être signalé) |
| 2026-12-16 | Sujet blanc Maths S2 (`exercices/sujet-maths-s2.html`) | Relecture des 3 parties (20 points, corrigés présents) ; recalcul partie B/C | Incohérence corrigée : f définie avec (2 ln x + 1)/x pour que f′ = g(x)/x², minimum f(1) = −1, zéros α ∈ ]0,5 ; 0,6[ et β ∈ ]2 ; 2,3[, aire = 5 cm² |
| 2026-12-16 | Index des corrigés (`corrections/Index-corriges-bac-general.html`) | Attribution des statuts d'après l'état documenté ; aucun corrigé promu « vérifié » dans cette passe | 322 lignes : 29 Officiel, 259 Rédigé non vérifié, 5 Partiel, 29 Externe ; 3 doublons retirés |

| 2026-12-16 | Maths S2 2026, 2e groupe (`corrections/maths-s2-2026-g2.html`) | Contrôle en 4 points, recalculs indépendants | Tous résultats exacts ; formulation du mois de conclusion (17e versement, mai 2027), notation Δ = i² et justifications complétées. **Promu Rédigé vérifié** |
| 2026-12-16 | Maths S2 2025, 2e groupe (`corrections/maths-s2-2025-g2.html`) | Contrôle en 4 points, énoncé lu en PDF et en image, recalculs indépendants | Tous calculs exacts. Conclusion de l'exercice 2 inversée : égalité au 20e jour en lecture « distance du jour » ; figure des points A, B, C ajoutée ; provenance du tableau de variations (absent du PDF officiel, reconstitué via MathsTD) explicitée. **Promu Rédigé vérifié** |
| 2026-12-16 | Maths S2 2025, remplacement 1er groupe (`corrections/maths-s2-2025-remplacement-g1.html`) | Contrôle en 4 points, recalculs indépendants | Moyenne de l'exercice 2 corrigée : 47/18 ≈ 2,61 jours (47/36 en remarque) ; unités de volume corrigées. Reste non vérifié : constructions, tableaux de variations, barème détaillé et numérotation à compléter ; doublon `maths-s2-2025-remplacement.html` à fusionner |
| 2026-12-16 | Maths S2 2024, 2e groupe (scan `sujets/g2/2024/c1.jpg`, version HTML `corrections/Corriges-bac-general-2024-2025.html#maths`) | Contrôle en 4 points, scan lu visuellement, recalculs indépendants | Résultats exacts mais démonstration de f″ = f fausse dans le scan ; la version HTML, correcte sur ce point, est promue **Rédigé vérifié** et signalée au catalogue. `maths/s2/2024_g2_corrige.pdf` est en réalité le corrigé officiel du 1er groupe, dupliqué sous un nom trompeur |
| 2026-12-16 | Maths S2 2024, remplacement 1er groupe (`corrections/maths-s2-2024-remplacement-g1.html`) | Contrôle en 4 points, recalculs indépendants | Aucune erreur de résultat ; « maximum local » corrigé. Reste non vérifié : tableaux de variations, cadre de figure, barème et numérotation à compléter ; doublon `maths-s2-2024-remplacement.html` à fusionner |
| 2026-12-16 | Maths S2 2024, remplacement 2e groupe (`corrections/maths-s2-2024-remplacement-g2.html`) | Contrôle en 4 points, recalculs indépendants | Tous résultats exacts ; condition M ≠ B ajoutée à l'exercice 3. **Promu Rédigé vérifié** ; ligne ajoutée à l'index des corrigés. L'énoncé lié, `maths/s1a-s2a/2024_g1_sujet.pdf`, est bien celui du 2e groupe malgré son nom |
| 2026-12-16 | Maths S1 2026, 2e groupe (scan `sujets/s1/g2/2026/c1.jpg`) | Contrôle en 4 points, scan lu visuellement, recalculs indépendants | Complet et mathématiquement correct. **Promu Rédigé vérifié** (badge index + note catalogue) |
| 2026-12-16 | Maths S1 2025, 2e groupe (scan `sujets/s1/g2/2025/c1.jpg`) | Contrôle en 4 points, scan lu visuellement, recalculs indépendants | Résultats justes ; reste non vérifié : tracé de la courbe absent, tableau de variations mal composé, affirmation fausse à la question 6, preuve de f′(0) = 0 à reprendre. `maths/s1/2025_g1_sujet.pdf` contient en fait l'énoncé du 2e groupe : à renommer |
| 2026-12-16 | Maths S1 2024, 2e groupe (scan `sujets/s1/g2/2024/c1.jpg`) | Contrôle en 4 points, scan lu visuellement, recalculs indépendants | Réponses justes ; reste non vérifié : justification « trois entiers consécutifs » fausse (exercice 2, question 2) et construction graphique absente |
| 2026-12-16 | Maths S1/S2 2024–2026, 1ers groupes | Cohérence des étiquettes seulement | Esquisses officielles UCAD/Office du Bac confirmées (en-têtes vérifiés) ; deux lignes S1 de l'index reclassées Officiel. Le corrigé S1 2024 remplacement (`maths/s1/2024_rempl_corrige.pdf`) n'a pas d'en-tête officiel : à vérifier comme un rédigé |

## À faire ensuite

- Compléter puis promouvoir : maths S2 remplacement 2025 et 2024 (1er
  groupe), scans maths S1 2025 et 2024 (2e groupe) après régénération
  corrigée ; vérifier le corrigé S1 2024 remplacement (PDF sans en-tête
  officiel). Fusionner les doublons `maths-s2-2025-remplacement.html` et
  `maths-s2-2024-remplacement.html` avec leurs versions `-g1`, et corriger
  le lien dans `sujets.html`. Renommer les PDF au nom trompeur
  (`maths/s2/2024_g2_corrige.pdf`, `maths/s1/2025_g1_sujet.pdf`,
  `maths/s1a-s2a/2024_g1_sujet.pdf`) en mettant à jour les références.
- Vérifier ensuite physique/SVT S1/S2, 2026 → 2024.
- Tester les liens externes, rapatrier ou réécrire ceux de 2023–2026.
- Généraliser badge de statut + « Signaler une erreur » à toutes les pages
  de corrigés (aujourd'hui : index + 3 corrigés récents à titre de modèle).
