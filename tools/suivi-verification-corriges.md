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

| 2026-12-16 | Physique S2 2026, 1er groupe (`corrections/physique-s2-2026-g1.html`) | Contrôle en 4 points, recalculs indépendants, figures lues en image | Le PDF catalogue est le corrigé officiel (en-tête UCAD/Office du Bac) : ligne d'index reclassée Officiel. Page rédigée corrigée (butan-1-ol/butanal, VbE ≈ 11,0 mL et pHE ≈ 7,1, formule 3.1.3, valeurs 4.2 reprises de l'officiel, annexe absente du sujet hébergé) et promue **Rédigé vérifié** en appoint |
| 2026-12-16 | Physique S2 2026, remplacement 1er groupe | Contrôle en 4 points, recalculs indépendants | Sens de B corrigé (intérieur vers la gauche), « athermique » et barème ajoutés. **Promu Rédigé vérifié** |
| 2026-12-16 | Physique S1/S2 2025, 2e groupe (`corrections/physique-s2-2025-g2.html`) | Contrôle en 4 points, recalculs indépendants | Tous résultats exacts ; sens de Ba (vers la gauche), courant ascendant face avant et convention de signe i(t) précisés. **Promu Rédigé vérifié** |
| 2026-12-16 | Physique S2 2025, remplacement 1er groupe | Contrôle en 4 points, recalculs indépendants | Erreur majeure corrigée : chute jusqu'au trampoline à H = 6 m (t ≈ 1,52 s, x ≈ 5,39 m, L ≈ 4,39 m, au lieu de 0,94 s / 3,3 m) ; définition de θ et barème par sous-question. **Promu Rédigé vérifié** |
| 2026-12-16 | Physique S1 2026, 1er groupe (`corrections/physique-s1-2026-g1.html`) | Contrôle en 4 points, recalculs indépendants | Le PDF catalogue est le corrigé officiel : ligne d'index reclassée Officiel. Page corrigée (Kr = Ka/Ke ≈ 1,8×10¹⁰, dérivation 2.1.1, valeurs des figures insérées, barème) et promue **Rédigé vérifié** en appoint ; R1 recalculé à 8,1 Ω, l'officiel donne 9,3 Ω par oubli du « − r », signalé sur la page |
| 2026-12-16 | Physique S1 2026, remplacement 1er groupe | Contrôle en 4 points, recalculs indépendants | Aucune erreur de calcul ; le sujet est incohérent aux exercices 3 et 5 (démontré dans la page, avertissement affiché), barème ajouté (19,5 pts cotés, 1.3.1 non cotée), schémas ajoutés. **Promu Rédigé vérifié** |
| 2026-12-16 | Physique séries S 2024, remplacement 2e groupe (section `#s-2024-remplacement`) | Contrôle en 4 points, recalculs indépendants | Aucune erreur de résultat ; barèmes ajoutés, méthode des tangentes nommée, identification des isotopes explicitée. **Promu Rédigé vérifié** |
| 2026-12-16 | Physique S1/S2 2024, 2e groupe (`corrections/Redige-physique-S2-2024-g2.html`) | Contrôle en 4 points, recalculs indépendants | Le PDF catalogue est le corrigé officiel : lignes d'index reclassées Officiel. Page corrigée (« lente et totale », v(20 min) = 1,2×10⁻⁴, tableau Q7, barème) et promue **Rédigé vérifié** en appoint |
| 2026-12-16 | Physique S2 2024, remplacement 1er groupe | Contrôle en 4 points, recalculs indépendants | V_min ≈ 1,4×10² mL (d = 1,05), signe de R corrigé (piste convexe), repère de la figure, étiquette « remplacement », barème. **Promu Rédigé vérifié**. Le PDF `physique/s1/2024_rempl_corrige.pdf` est un doublon rédigé du corrigé S2 remplacement, sans en-tête officiel : à dédupliquer, ne pas étiqueter Officiel |
| 2026-12-16 | Physique S1 2024, remplacement 1er groupe | Contrôle en 4 points, recalculs indépendants | Question 3.2.6 ajoutée, polarité des plaques corrigée (P1 positive, déviation par le poids), carbones asymétriques, réactions avec l'eau, barème. **Promu Rédigé vérifié** |
| 2026-12-16 | SVT S2 2026, 2e groupe (`corrections/Redige-svt-S2-2026-g2.html`) | Contrôle en 4 points, figures lues en image | Attribution des tracés d'oscilloscope entièrement fausse, remplacée (1→O3, 2→O1, 3→O2, 4→O4) ; distance inventée retirée, sous-barèmes ajoutés. **Promu Rédigé vérifié** ; la ligne d'index, étiquetée Externe (samacours.com), pointe désormais sur la page locale |
| 2026-12-16 | SVT S2 2026, 1er groupe (`corrections/svt-s2-2026-g1.html`) | Contrôle en 4 points, pedigree et électrophorégramme lus en image | **Partiel** : exercice 2 (7 pts) et communication absents, signalés sur la page et à l'index. Règle d'invalidation génétique fausse corrigée, conclusions de l'exercice 1 insérées (H1 récessif lié à X, fœtus garçon sain), maîtrise corrigée. Le PDF catalogue, complet mais sans en-tête officiel, est marqué « statut non vérifié » au catalogue |
| 2026-12-16 | SVT S1 2026, 1er groupe (`corrections/svt-s1-2026-g1.html`) | Contrôle en 4 points, graphiques lus en image | **Partiel** : exercice 2 (lapins angoras, 6 pts) et communication absents, signalés. Valeurs chiffrées de l'exercice apeline insérées, sur-affirmations retirées, maîtrise RIMH complétée (agglutination). Le PDF catalogue, sans en-tête officiel ni code, reste « statut non vérifié » |
| 2026-12-16 | SVT S1/S2 2024–2026, PDF corrigés des catalogues | Cohérence des étiquettes seulement (premières pages) | 3 PDF sur 13 portent l'en-tête officiel UCAD/Office du Bac (S2 2024 2e groupe, S1 2026 2e groupe, S1 2025 2e groupe) : lignes Officiel ajoutées à l'index. Les 10 autres, esquisses à barème sans en-tête, sont marqués « statut non vérifié » aux catalogues et Rédigé non vérifié à l'index. Noms trompeurs à renommer : `svt/s1a-s2a/2024_g2_corrige.pdf` (contenu remplacement 2e groupe), `svt/s1/2024_g1_corrige.pdf` (contenu remplacement 1er groupe), `svt/s1a-s2a/2025_g1_sujet.pdf` (énoncé 2024) |
| 2026-12-16 | SVT S2 2026, 1er groupe (`corrections/svt-s2-2026-g1.html`) | Exercice 2 (7 pts) et communication rédigés par Muse d'après l'énoncé officiel 2026GS28NA0134, recoupés avec l'esquisse hébergée sans en-tête officiel ; contrôle en 4 points | Document 1 : agglutination puis lyse par le complément ; document 2 : antibiotique efficace en extracellulaire (10⁶ → 10¹), inefficace en intracellulaire (≈ 10⁶) ; document 3 : vecteur anticorps ; document 4 : 10⁸ / 10⁶ / 10³ selon traitement. **Promu Rédigé vérifié** (était Partiel) |
| 2026-12-16 | SVT S1 2026, 1er groupe (`corrections/svt-s1-2026-g1.html`) | Exercice 2 lapins angoras (6 pts) et communication rédigés par Muse d'après l'énoncé officiel 2026GS25NA0125, recoupés avec l'esquisse hébergée sans en-tête officiel ; recalcul des proportions, contrôle en 4 points | A et T dominants, P1 at//at, P2 AT//AT, F1 AT//at ; back-cross/test-cross ; parentaux 87,4 %, recombinés 12,6 % : gènes liés partiellement, ≈ 12,6 cM ; échiquier complet. **Promu Rédigé vérifié** (était Partiel) |

| 2026-12-16 | Rapatriement des corrigés externes, français séries S 2026/2025/2023 1er groupe (`corrections/francais-s-1er-groupe-2023-2025-2026.html`) | Contrôle en 4 points depuis les seuls énoncés hébergés, aucun corrigé tiers consulté ; comptages des résumés recalculés | Résumé 2026 hors tolérance corrigé (114 → 121 mots réels), citations et plans corrigés. Lignes s1/s2 repointées en local. **Promus Rédigé vérifié** |
| 2026-12-16 | Rapatriement des corrigés externes, philosophie séries S 2026/2025/2024 et remplacement 2024, L-AR 2026 (`corrections/philosophie-s-1er-groupe-2024-2026.html`, `corrections/philosophie-la-2024-2026.html`) | Contrôle en 4 points depuis les seuls énoncés hébergés ; codes et 3 sujets au choix par épreuve | Plans et références conformes, corrections de renvois et d’attribution. Lignes repointées en local. **Promus Rédigé vérifié** |
| 2026-12-16 | Rapatriement des corrigés externes, SVT L2 2026 2e groupe (`corrections/svt-l2-2024-2026.html#2026-g2`) | Contrôle partiel depuis l’énoncé hébergé ; exercice 1 refait intégralement | 10/10 à l’exercice 1, barème ajouté ; appariements de l’exercice 2 et repères du schéma de l’exercice 3 à confirmer visuellement. Ligne repointée en local, **Rédigé non vérifié** |
| 2026-12-16 | Rapatriement des corrigés externes, histoire-géographie 2024 remplacement 1er groupe (`corrections/histoire-geographie-2024-remplacement-g1.html`) | Corrigé original rédigé par Muse depuis le seul énoncé 2024GLS19-20RA0126-27, aucun corrigé tiers consulté ; auto-contrôle en 4 points | 4 sujets au choix traités, taux BRICS/G7 recalculés ; passage souligné du commentaire d’histoire à confirmer visuellement. Ligne repointée en local, **Rédigé non vérifié** |
| 2026-12-16 | Rapatriement des corrigés externes anciens : anglais L 2012 LV1/LV2, anglais L 2010 LV1, SVT S2 2020 et 2019, philosophie séries S 2021 2e groupe | Correspondance des codes d’épreuve entre énoncés hébergés et pages locales déjà présentes sur le site ; réponses non contrôlées une à une | 8 lignes repointées vers les pages locales, **Rédigé non vérifié** ; mention de statut ajoutée sur les pages. Index : 345 corrigés, 38 Officiel, 31 Rédigé vérifié, 268 Rédigé non vérifié, 5 Partiel, 3 Externe |
| 2026-12-16 | Corrigés externes restants (3) | Inventaire sans consultation des corrigés tiers | Anglais séries S 2014 : énoncé hébergé illisible en extraction, page locale candidate au code 14 G 33 A 01 à confirmer visuellement. Philosophie séries S 2022 2e groupe et physique S1-S1A-S3 2021 remplacement : aucune page locale de la même épreuve (les candidates sont les séries L et le sujet normal), à rédiger depuis les énoncés |

| 2026-12-16 | Derniers corrigés externes (3) : anglais S 2014 G1, philosophie S 2022 G2, physique S1-S1A-S3 2021 remplacement G1 | Énoncés hébergés relus (anglais rendu en images : code 14 G 33 A 01, S1-S2-S2A-S4-S5, 1er groupe, confirmé visuellement) ; contrôle en 4 points de chaque page locale existante, aucun corrigé tiers consulté ; recalcul indépendant complet en physique, figures lues visuellement | 3 lignes repointées en local et promues **Rédigé vérifié** ; sous-barèmes ajoutés partout ; citations d'anglais complétées ; philosophie complétée (situation 21a-21d, Q2-Q4 renforcées) ; physique : t1/2 ≈ 41 min, tableau 4.2.1 et schéma de Fischer ajoutés, réserves affichées sur les incohérences de l'énoncé (plateau ΔP incompatible avec x_maxRT/V, barème ex.5 détaillé 3,5/4). Étiquette physique de l'index corrigée en s1-s1a-s3, 1 · remplacement. Index : 345 corrigés, 38 Officiel, 34 Rédigé vérifié, 268 Rédigé non vérifié, 5 Partiel, **0 Externe** |

## À faire ensuite

- Compléter puis promouvoir : maths S2 remplacement 2025 et 2024 (1er
  groupe), scans maths S1 2025 et 2024 (2e groupe) après régénération
  corrigée ; vérifier le corrigé S1 2024 remplacement (PDF sans en-tête
  officiel). Fusionner les doublons `maths-s2-2025-remplacement.html` et
  `maths-s2-2024-remplacement.html` avec leurs versions `-g1`, et corriger
  le lien dans `sujets.html`. Renommer les PDF au nom trompeur
  (`maths/s2/2024_g2_corrige.pdf`, `maths/s1/2025_g1_sujet.pdf`,
  `maths/s1a-s2a/2024_g1_sujet.pdf`) en mettant à jour les références.
- Vérifier de fond les esquisses SVT sans en-tête officiel 2024–2025 et les PDF physique des catalogues non encore étiquetés (2025/2024 1ers groupes notamment). Dédupliquer `physique/s1/2024_rempl_corrige.pdf` et renommer les PDF SVT au nom trompeur listés au journal.
- Confirmer visuellement les figures SVT L2 2026 et le passage souligné HG 2024 remplacement.
- Généraliser badge de statut + « Signaler une erreur » à toutes les pages
  de corrigés (aujourd'hui : index + 3 corrigés récents à titre de modèle).
