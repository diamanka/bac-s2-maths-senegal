# Inventaire des exercices par chapitre — 2026-12-21

Consigne d'Ousmane (21/12/2026) : revoir les exercices rédigés par Gemini il y a longtemps
(il ne connaît pas le site et a imaginé le programme), les conserver s'ils correspondent
aux fiches et au programme sénégalais, les améliorer sinon, compléter les chapitres sans
exercices, au moins 5 exercices par chapitre et 10 pour les matières scientifiques,
regroupés avec « Voir le corrigé » sous chaque exercice. En français, philosophie et
anglais, ce sont des sujets types, pas des exercices calculables. Bouton retour vers la
liste des chapitres de la série/matière, uniformisé partout. Lien Exercices à l'accueil :
à supprimer plus tard seulement. Style lisible : couleurs du site, KaTeX, étapes claires,
résultats encadrés.

## État au 21/12/2026 (main, PR n°341)

67 pages dans `exercices/`, 294 entrées corrigées, plus le catalogue `exercices/index.html`.

| Banque | Pages | Par page | Cible | Écart |
|---|---|---|---|---|
| Maths S1/S2 (chapitres 1 à 10 communs, arithmétique et espace S1) | 12 | 5 | 10 | 5 par chapitre |
| Sciences physiques S1/S2 | 12 | 5 | 10 | 5 par chapitre |
| SVT S1/S2 | 7 | 5 | 10 | 5 par chapitre |
| Maths L'1/L2 | 6 | 5 | 5 | atteint |
| Sciences physiques L'1/L2 | 4 | 5 | 5 | atteint |
| SVT L'1/L2 | 4 | 5 | 5 | atteint |
| Français (sujets types) | 4 thèmes | 3 | 5 | 2 par thème |
| Philosophie (sujets types) | 4 domaines | 3 | 5 | 2 par domaine |
| Histoire-géographie (sujets types) | 6 parties | 3 | 5 | 2 par partie |
| Anglais (sujets types) | 2 pages, 6 thèmes | 3 | 5 | 2 par page |
| Sujets blancs | 6 | 3 à 4 parties | — | hors cible |

Matières sans banque d'exercices par chapitre : économie L2, langues vivantes
(allemand, espagnol, portugais, arabe, italien, russe), séries S1A/S2A/S3 et techniques
(renvois vers S1/S2 quand le programme est commun). À traiter après les complétions.

## Lot 1 (21/12/2026, Muse)

- Bouton retour uniformisé sur les 67 pages : « ← Chapitres {matière} {série} » vers
  `../{série}/{matière}/#exercices`, série d'origine détectée par le référent
  (`exercices/retour-chapitres.js`), repli sur la première série de l'en-tête.
  Avant : retour au catalogue général toutes matières.
- Maths S1/S2 chapitres 1 (Généralités sur les fonctions) et 2 (Limites et continuité) :
  exercices existants relus, corrects et au programme, conservés ; 5 exercices ajoutés
  par chapitre, soit 10 par chapitre, corrigés en étapes, résultats encadrés, KaTeX
  (conversion des deux pages de MathJax vers KaTeX, notation comme sur le sujet).
- Compteurs « 10 exercices » mis à jour au catalogue et sur les pages maths S1 et S2.

## Suite proposée, par lots

1. Maths S1/S2 chapitres 3 à 10, puis arithmétique et espace S1 : +5 par chapitre.
2. Sciences physiques S1/S2, puis SVT S1/S2 : +5 par chapitre.
3. Littéraire : +2 sujets types par thème/domaine/partie (français, philosophie,
   histoire-géographie, anglais), format sujets types, pas d'exercices calculables.
4. Chapitres manquants par rapport aux fiches et matières sans banque (économie L2,
   langues), après accord sur le périmètre.
