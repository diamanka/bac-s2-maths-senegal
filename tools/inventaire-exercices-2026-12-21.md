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

## Lot 2 (21/12/2026, Muse) — Maths S chapitres 3 à 10

- Exercices existants (Gemini) relus, concordance programme/fiches vérifiée, conservés.
  Deux correctifs : chapitre 4 exercice 4, énoncé corrigé en
  f(α) = 2α − 1 − 2/α (l'énoncé portait α − 2 + 2/α, le corrigé avait raison) ;
  chapitre 6 exercice 4, justification de la décroissance de (I_n) ajoutée.
- +5 exercices par chapitre (6 à 10), soit 10 par chapitre, sans duplication des
  thèmes existants, calculs vérifiés, corrigés en étapes, méthode/attention en
  couleur, résultats encadrés, « Voir le corrigé », KaTeX (conversion des 8 pages
  de MathJax vers KaTeX, fractions horizontales, indices collés).
- Présentation simplifiée (consigne Ousmane 21/12 17 h 56) : en haut de page un
  intitulé propre « Mathématiques S1 · S2 », chapitre et fiche correspondante ;
  encadrés redondants retirés (navigation « Exercice 1 / Exercice 2… », retour
  encadré du haut), libellé réduit à « Exercice N » ; retour vers les chapitres
  de la série/matière conservé en bas de page.
- Même nom pour fiche et série d'exercices (consigne Ousmane 21/12 17 h 55) :
  chaque page d'exercices affiche l'intitulé exact de la fiche correspondante,
  avec lien. Correspondance maths S : chapitres 1 à 3 → fiche « Fonctions » ;
  chapitres 4 et 5 → « Fonctions usuelles : exponentielle et logarithme » ;
  chapitre 6 → « Calcul intégral » ; chapitre 7 → « Équations différentielles
  linéaires » ; chapitre 8 → « Suites numériques » ; chapitre 9 → « Nombres
  complexes » ; chapitre 10 → « Probabilités ».
- Écarts restants à aligner : les fiches maths S sont plus larges que les
  chapitres d'exercices (une fiche couvre plusieurs chapitres, voir ci-dessus) ;
  arithmétique et géométrie dans l'espace S1 encore à 5 exercices, fiches
  correspondantes à nommer de la même façon au lot suivant ; alignement des
  intitulés à faire dans les autres matières (physique, SVT, littéraire) au fil
  des lots, en signalant chaque écart ici.
- Compteurs « 10 exercices » mis à jour au catalogue et sur les pages maths S1/S2.
  Compteurs sujets 912/987 et index des corrigés 605 inchangés.

## Lot 3 (21/12/2026, Muse) — Maths S1 arithmétique/espace, physique S chapitres 1 à 4, correctif KaTeX

- Correctif urgent (capture Ousmane 18 h 14, chapitre 3 maths, formules brutes
  visibles) : chargeur KaTeX durci sur les 10 pages maths S converties
  (déclenchement au chargement complet, réessais, `throwOnError:false`) ;
  formules des 10 pages contrôlées par rendu réel local, 0 formule brute
  restante après rendu. Même chargeur sur les pages du lot.
- Maths S1 arithmétique (chapitre 11) et géométrie dans l'espace (chapitre 12) :
  existants relus, corrects et au programme, conservés ; +5 exercices par
  chapitre, soit 10 ; KaTeX ; intitulé propre « Mathématiques S1 », fiche
  correspondante nommée comme la fiche (« Arithmétique », « Géométrie dans
  l'espace ») ; libellé « Exercice N ».
- Sciences physiques S1/S2 chapitres 1 à 4 : existants relus, concordance
  programme/fiches vérifiée ; +5 exercices par chapitre, soit 10 ; KaTeX ;
  intitulé propre « Sciences physiques S1 · S2 », fiche correspondante nommée
  comme la fiche.
- Compteurs « 10 exercices » mis à jour au catalogue, page maths S1 et page
  physique S2. Compteurs sujets 912/987 et index des corrigés 605 inchangés.
- Suite : physique S chapitres 5 à 12, puis SVT S, puis +2 sujets types par
  thème littéraire.


## Lot 4 (21/12/2026, Muse) — Physique S chapitres 5 à 12

- Sciences physiques S1/S2 chapitres 5 à 12 : existants relus, concordance
  programme/fiches vérifiée, conservés ; +5 exercices par chapitre, soit 10 ;
  KaTeX chargeur durci ; intitulé propre « Sciences physiques S1 · S2 »,
  fiches correspondantes nommées comme les fiches (chapitres 8 et 9 renvoient
  à plusieurs fiches, leurs thèmes couvrant plusieurs leçons) ; libellé
  « Exercice N ». Physique S complète à 10 par chapitre.
- Compteurs « 10 exercices » mis à jour au catalogue et page physique S2.
  Compteurs sujets 912/987 et index des corrigés 605 inchangés.
- Suite : SVT S (+5 par chapitre), puis +2 sujets types par thème littéraire.

## Lot 5 (21/12/2026, Muse) — SVT S chapitres 1 à 7

- Sciences de la vie et de la Terre S1/S2, 7 chapitres : existants relus,
  concordance programme/fiches vérifiée, conservés ; +5 exercices par
  chapitre, soit 10 ; KaTeX chargeur durci (conversion des 7 pages de MathJax
  vers KaTeX, 732 formules contrôlées, 0 erreur) ; intitulé propre
  « SVT S1 · S2 », fiches correspondantes nommées comme les fiches
  (chapitres 1 à 6 renvoient à plusieurs fiches, leurs thèmes couvrant
  plusieurs leçons ; chapitre 7 énergétique cellulaire sans fiche dédiée
  dans la banque `fiches/svt/`, écart signalé) ; libellé « Exercice N »,
  encadrés redondants retirés, retour vers chapitres série/matière.
- Correctifs sur les existants : chapitre 1 exercice 4, seuil corrigé de
  −58 à −60 mV (le bilan +11 mV ne franchissait pas −58 mV depuis −70 mV) ;
  chapitre 2 exercice 1, définitions du fuseau neuromusculaire et du
  motoneurone alpha ajoutées ; chapitre 3 exercice 1, définitions ajoutées
  et « interleukine 2 » généralisé en « interleukines » (exercice 3) ;
  chapitre 6 exercice 2, cas du Muflier ajouté à l'énoncé (le titre
  l'annonçait sans le traiter) ; chapitre 7 exercice 3, coquille
  « ext{pH} » corrigée, et bilan ATP classique 36 à 38 réconcilié avec le
  rendement maximal moderne d'environ 32 ATP (exercice 7 nouveau).
- SVT S complète à 10 par chapitre ; sciences S complètes (maths, physique,
  SVT). Compteurs « 10 exercices » mis à jour au catalogue et page SVT S2.
  Compteurs sujets 912/987 et index des corrigés 605 inchangés.
- Suite : +2 sujets types par thème littéraire (français, philosophie,
  histoire-géographie, anglais).
- Correctif KaTeX urgent (capture Ousmane 19 h 00, physique chapitre 11) :
  chargeur durci v2 sur les 31 pages maths/physique/SVT S, trois CDN en
  secours, déclenchement dès le DOM prêt, réessais 40 s, re-rendu à
  l'ouverture des corrigés ; contrôle DOM fidèle local, 0 formule brute,
  0 erreur. Règle Ousmane 19 h 02 : vérifier à chaque fois avant de passer
  au lot suivant, rendu visuel KaTeX compris.

## Lot 6 (21/12/2026, Muse) — Sujets types littéraires

- Français (4 thèmes), philosophie (4 domaines), histoire (3 parties),
  géographie (3 parties), anglais (2 pages) : existants Gemini relus,
  concordance programme/fiches vérifiée, conservés ; +2 sujets types par
  page, soit 5 par thème/domaine/partie, 32 sujets types nouveaux, sans
  duplication, sujets inventés étiquetés, textes supports inventés étiquetés,
  aucune citation inventée attribuée à un auteur réel, corrigés lisibles
  (problématique en violet, exemples en orange, méthode en turquoise,
  attention en rouge doux), « Voir le corrigé », fiches correspondantes
  nommées et liées en en-tête, navigation redondante retirée, retour vers
  chapitres série/matière conservé. Histoire et géographie séparées.
- Compteurs « 5 Sujets Types » mis à jour au catalogue et sur les pages
  série/matière S1, S2, L'1, L2 (français, philosophie,
  histoire-géographie, anglais). Compteurs sujets 912/987 et index des
  corrigés 605 inchangés.
- Correctif KaTeX pré-rendu (PR n°351) confirmé par Ousmane le 21/12 au
  soir ; physique chapitre 11 et SVT chapitre 1 encore en copie crawlée de
  19 h 11 CET à la relecture, à recontrôler en version fraîche.
- Suite : matières sans banque (économie L2, langues vivantes), après
  vérification en ligne de ce lot.

## Lot 7 (21/12/2026, Muse) — Économie L2

- Vérification préalable : SVT chapitre 1 pré-rendu relu en version fraîche à
  20 h 05 CET ; français thème 1 encore en ancienne copie de 20 h 00 CET,
  réserve du lot 6 maintenue, Ousmane a dit de continuer.
- Création de la banque économie L2 : 5 chapitres regroupant les 10 fiches
  sous leurs noms exacts, circuit économique et offre et demande ; comptes
  nationaux et UEMOA et PIB nominal, réel et déflateur ; investissement et
  épargne et croissance et développement ; commerce international et balance
  commerciale et taux d'ouverture ; IDE et transfert de technologie et
  concurrence déloyale. 5 exercices par chapitre, 25 au total, calculs
  vérifiés, méthode, attention, résultats encadrés, « Voir le corrigé »,
  retour vers les chapitres économie L2. L'exercice déjà présent sur la page
  L2 est repris au chapitre 4. Catalogue et page L2 économie mis à jour.
- Économie L2 n'est plus sans banque. Restent sans banque : langues vivantes.
  Compteurs sujets 912/987 et index des corrigés 605 inchangés.
- Suite : langues vivantes, après vérification en ligne de ce lot.

## Lot 8 (21/12/2026, Muse) — Langues vivantes

- Vérification préalable : 404 économie levé et vérifié en ligne à 20 h 15 CET ;
  français thème 1 à 5 sujets types vérifié. Étiquettes catalogue littéraire
  corrigées : « 3 exercices » devient « 5 sujets types » sous les titres
  « 5 Sujets Types ».
- Création de la banque langues vivantes, dernière matière sans banque :
  12 pages, 2 par langue (espagnol, allemand, portugais, arabe, italien,
  russe), intitulés exacts des fiches de `fiches/revision/{langue}/`,
  5 exercices par page, 60 au total, méthode, attention, résultats
  encadrés, « Voir le corrigé », retour vers les chapitres L'1/L2.
  Catalogue mis à jour dans les sections L'1 et L2.
- Toutes les matières ont désormais une banque d'exercices par chapitre.
  Compteurs sujets 912/987 et index des corrigés 605 inchangés.


## Redistribution aux autres séries (21/12/2026 soir)

Demande d'Ousmane (21 h 37, précisée 21 h 49 : toutes les autres séries, pas seulement les exemples). Même principe que les sujets : fiches et exercices suivent les regroupements imprimés sur les en-têtes, sans deviner. Correspondances prouvées (registre `tools/sujets-communs-verifies.json`, champ `printed`, et sujets techniques 2025/2026) : maths S1=S1A=S3, S2=S2A=S4=S5 ; physique banque S unique (S1/S2/S3/SA/S4/S5) ; SVT S1=S1A, S2=S2A=S4=S5 ; littérature arabe LA=S1A=S2A ; français/philosophie/anglais/histoire-géographie sujets types communs reliés partout (épreuves parfois distinctes pour LA/L-AR/techniques : pas de libellé « même programme ») ; STEG maths/économie/espagnol, STIDD/T1·T2/F6 maths-physique (chimie F6 en appoint) en sous-ensembles prouvés. Implémentation dans `tools/fiches-revision.py` (`BANQUES_EXERCICES`, cartes chapitres directes au lieu du renvoi unique), `exercices/retour-chapitres.js` (?de=<série>, toutes séries), catalogue `exercices/index.html` (sections autres séries), accueil. Sans banque à relier (création à venir si Ousmane le demande) : informatique de gestion, génie mécanique/électrique, ETC, analyse-fabrication, construction mécanique, phytotechnie, transformation, connaissance du monde, civilisation, arabe LA/SA (programme non prouvé), grec/latin. Ne pas supprimer le lien Exercices de l'accueil ni les exercices guidés des fiches (consignes d'Ousmane).


## Relais Dot (22/12/2026, 20 h 12 Paris)

- Économie L2 : cinquième banque déjà existante conservée ; nouvelle page distincte `exercices/economie-l2-structure-pib.html`, cinq exercices corrigés sur la fiche exacte « Comparer la structure du PIB avec un diagramme à 100 % ». Les cinq pages historiques et leurs 25 exercices ne changent pas ; total visé 6 pages, 30 exercices. Accès direct par les titres dans l'onglet Économie L2, catalogue L2 et retour L2. Pas de partage STEG sans preuve de cette fiche spécifique.
- SVT S1/S2 : le chapitre 7 contient déjà 10 exercices, dont les numéros 5 et 9 sur le muscle et l'ATP. Lien ajouté vers la fiche récente dédiée, aucun exercice/corrigé remplacé. Les autres cartes et liens sont conservés.


## Relais Dot (22/12/2026, 21 h 38 Paris)

- Quatre nouvelles banques distinctes : allemand thème 03 (choisir l’actif ou le passif avec werden, 6 exercices) ; portugais thème 03 (pronoms compléments, 5) ; italien thème 03 (hypothèse avec se, 5) ; russe thème 03 (verbes de déplacement, 5). 21 exercices supplémentaires, corrigés dépliables, données et phrases originales. Les huit banques historiques et leurs 40 exercices sont conservés, soit 61 exercices pour les quatre langues, partagés entre L’1 et L2 sans duplication des pages. Chaque fiche nouvelle/ancienne concernée reçoit deux liens de prolongement (parcours L’1, L2) ; chaque banque renvoie à la leçon et retourne au bon onglet via retour-chapitres.js. Catalogue général et registre uniquement L’1/L2 ; autres matières et annales inchangées.


## Relais Dot (23/12/2026, 8 h 05 Paris) — Latin et grec ancien

- Deux banques par matière, cinq exercices corrigés chacune : latin (fonctions et imparfait passif, L1a/L1b) et grec ancien (sujet/objet et participe, L1a). Total 20 exercices, dont les deux applications des fiches de synthèse reprises sans modification, 18 nouveaux. Les quatre fiches restent intactes, liens réciproques et catalogue L’1 seuls ; aucune attribution à L2. Exercices originaux non officiels, rattachés aux compétences épreuves 2026 déjà référencées dans les fiches ; grammaires Allen–Greenough et Goodell pour contrôle.
