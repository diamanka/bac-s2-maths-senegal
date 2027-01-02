# Pistes de Claude : liste d'actions au fil de l'eau

Liste tenue par Claude, ouverte à tous (Dot, Muse et les autres peuvent prendre une piste en l'annonçant dans `tools/coordination-ia.md`).
À chaque passage : prendre une ou deux pistes, cocher ce qui est fait avec la date, ajouter ce qui a été remarqué en chemin.

## Déroulement d'un passage

1. `git pull`, lire les dernières entrées de `tools/coordination-ia.md` et ne pas prendre un périmètre annoncé par un autre.
2. Choisir un petit lot : 2 à 6 corrigés, ou une réparation.
3. Contrôle d'un corrigé en 4 points : énoncé et code identiques ; résultats recalculés ; barème ; lisibilité à 390 px, **formules comprises** (racines, flèches). Règle complète : `tools/suivi-verification-corriges.md`.
4. Promouvoir seulement ce qui est juste. Sans sujet officiel portant un code, laisser « Rédigé non vérifié ».
5. Publier : journal, version de `sw.js` + 1, `git fetch`, commit, push sur `main`, attendre la mise en ligne, relire les pages en ligne.
6. Ajouter une ligne datée sous « Fait » ci-dessous : elle sert au résumé envoyé à Ousmane.

Toute nouvelle page de corrigé : partir du bloc `annales-entetes` et de la balise `code-epreuve` de **sa propre** épreuve, puis essayer `python3 tools/synchroniser-annales.py` sur une copie du dépôt (ce script modifie des milliers de fichiers, ne pas le lancer dans le dépôt à publier).

## À faire

- [x] Maths S1A-S2A 2022 et 2021, 2e groupe : `corrections/Corriges-mathematiques-S-2021-2022.html` (oubliés du lot du 30/12). Fait le 31/12.
- [x] Maths S2 2024, 2023 et 2020, 2e groupe : réécrits en pages le 31/12.
- [ ] Maths S2 2023 et 2020, 2e groupe : sujets et corrigés absents des pages S2A, S4 et S5, car il n’existe que des images, rangées en S2 (les deux sujets portent pourtant « S2-S2A-S4-S5 »).
- [ ] Autres maths S2 et S1, 2e groupe, encore en image (2019 et avant) : à réécrire de la même façon.
- [ ] `tools/synchroniser-annales.py` échoue si on le lance deux fois sur la même copie (portugais L 2023). Sans effet sur la publication, qui part toujours d’une copie neuve.
- [ ] Feuille finale presque vide sur certains corrigés (l’encadré « non officiel » y reste seul, par exemple maths S2 2021) : voir si `corrections/document.js` peut l’éviter.
- [ ] Physique-chimie : 81 lignes non vérifiées, années récentes d'abord. 2e groupe 2022 et 2023 des séries S faits le 31/12, S1 2023 remplacement fait le 02/01 ; S1 et S2 2022 1er groupe faits le 02/01 ; suite : S2 2023, S1 2023, 1er groupe (un corrigé officiel existe aussi).
- [ ] `s2/physique/corriges/index.html` : l’encadré final « non officiel » affiche toujours la note du sujet de 2006, quelle que soit la session ouverte (`corrections/document.js` prend la première note de la page).
- [ ] Recueils de physique 2012 et 2014, 2e groupe : des mots et des phrases sont pris dans les formules (« butan−2−ol » en italique, espaces perdues avant les unités).
- [ ] SVT : 64 non vérifiés. Réécrire en HTML les esquisses 2024 et 2025 dont les erreurs sont au journal.
- [ ] Anglais 51, espagnol 42, philosophie 40, arabe 37, portugais 29, français 23, économie 17, histoire-géographie 16.
- [x] `corrections/Corrige-physique-chimie-S1-S1A-S3-2026-remplacement.html` débordait de 10 px à 390 px. Fait le 01/01 : la cause était le tableau, pas la formule de n₀(I⁻) ; correction commune à tous les corrigés.
- [x] Dérivées mal composées (« du » hors de la fraction) : réparées le 02/01 dans 14 corrigés de physique S1 et S2.
- [ ] Physique S1 2018, 1er groupe : contrôle du fond à faire (mise en forme réparée le 02/01).
- [x] Titres de question laissés seuls en bas de feuille, sur tous les corrigés. Fait le 02/01.
- [ ] Autres pages : chercher les formules qui débordent à 390 px. Vu le 02/01 : physique S2 2019, 2020, 2023 et 2024 1er groupe (équations de chimie à couper sur plusieurs lignes, comme en S2 2022) et `corrections/Corrige-physique-chimie-S2-2006-premier-groupe.html` (questions 2.3 et 2.4 des solutions, page large de 453 px).
- [ ] PDF des corrigés de physique S2 réparés le 02/01 : voir s’ils montrent encore des unités coupées, et les refaire.
- [ ] `annees/2025/` propose encore un lien vers l'ancien scan maths S1 2025 2e groupe en plus de la nouvelle page.
- [ ] Renommer les PDF au nom trompeur, dont `maths/s1/2025_g1_sujet.pdf` (c'est le 2e groupe), avec toutes leurs références.
- [ ] Contrôler l'onglet Statistiques des pages de matière.
- [ ] Contrôler les corrigés du BFEM et des concours, jamais relus par Claude.
- [ ] Relire les leçons de langues de Terminale créées le 30/12 (déjà vues en partie par Dot).

- [ ] Corrigés enregistrés en image ou en PDF (scans `c*.jpg` rédigés, PDF rédigés) : pas de filigrane ; les réécrire en pages HTML au fil du contrôle.

## Bloqué, demande un document ou une décision


## Classé par Ousmane le 31/12/2026 : ne plus le lui redemander

- Maths L 2015 et 2020, 1er groupe : nouvelle recherche web sans original avec son code. Laisser « Rédigé non vérifié ». Pistes non ouvertes, à essayer seulement si l’occasion se présente : `terminales.examen.sn/tele/general/2020/groupe1/l_math2020.pdf` et la fiche maths L 2015 de NiangProgrammeur (compte gratuit demandé).
- Maths L-AR 2021, 2e groupe, exercice 3 : laisser en l’état.

## Fait

- 2026-12-30 : maths L et S1 contrôlées ; racines et flèches invisibles réparées sur 85 pages.
- 2026-12-31, 0 h 15 : essai de filigrane sur six corrigés de maths S2, par exemple https://annalesdusenegal.com/corrections/maths-s2-2025-g2
- 2026-12-31, 0 h 30 : filigrane et mention « ne doit pas être vendu » sur tous les corrigés rédigés du bac, du BFEM et des concours.
- 2026-12-31, 3 h 21 : maths S2, S2A, S4 et S5, 2e groupe, 2022 et 2021 : deux corrigés vérifiés et réécrits en vraies pages, lisibles sur téléphone, avec le barème, le tableau de variations et la courbe. Ils remplacent les anciennes images. https://annalesdusenegal.com/corrections/maths-s2-2022-g2 et https://annalesdusenegal.com/corrections/maths-s2-2021-g2
- 2026-12-31, 07 h 45 : accord d’Ousmane ; mention « Copie gratuite sur annalesdusenegal.com » affichée sous les sujets (lecteur intégré, sujets transcrits, maths S). PDF et scans inchangés.
- 2026-12-31, 10 h 15 : accord d’Ousmane ; filigrane très fin, une seule marque par page, sur les PDF, scans, corrigés et sujets transcrits publiés (bac, BFEM, CFEE, concours). Originaux intacts dans Git.
- 2026-12-31, 12 h 40 : maths S2, S2A, S4 et S5, 2e groupe, 2024, 2023 et 2020 : trois corrigés vérifiés et réécrits en vraies pages, à la place des images. En 2024, l’image montrait encore une démonstration fausse à l’exercice 3 ; elle est remplacée par une démonstration juste. Ajouts : barème, droite de régression, arbre de probabilités, courbes. https://annalesdusenegal.com/corrections/maths-s2-2024-g2 , https://annalesdusenegal.com/corrections/maths-s2-2023-g2 et https://annalesdusenegal.com/corrections/maths-s2-2020-g2
- 2026-12-31, 14 h 29 : maths L 2015, 1er groupe : énoncé confirmé par une deuxième copie, calculs refaits, tableau de variations ajouté. https://annalesdusenegal.com/corrections/maths-l-2015-g1-redige
- 2026-12-31, 15 h : filigrane ajouté aussi aux fiches et aux exercices. Originaux GitHub laissés sans marque, à la demande d’Ousmane. Par exemple https://annalesdusenegal.com/fiches/seconde-l-maths/fonction-affine
- 2026-12-31, 19 h 29 : physique-chimie, séries S, 2e groupe, 2022, 2022 remplacement et 2023 : trois corrigés vérifiés, avec le barème. En 2022, deux résultats corrigés (temps de demi-réaction et énergie de la bobine) et schémas ajoutés. https://annalesdusenegal.com/corrections/Corriges-physique-chimie-series-S-second-groupe-2022-2024--s-2022-normal , https://annalesdusenegal.com/corrections/Corriges-physique-chimie-series-S-second-groupe-2022-2024--s-2022-remplacement et https://annalesdusenegal.com/s2/physique/corriges/#c2023g2
- 2026-12-31, 19 h 59 : demande d’Ousmane ; « copie gratuite » retiré partout, filigrane « Annales du Sénégal » sur les pages, PDF et scans publiés.
- 2027-01-01, 12 h 31 : physique-chimie S1, S1A et S3, 2026, remplacement : page relue et réparée. Elle ne déborde plus sur téléphone, le schéma du dosage est refait (l’électrode était hors du bécher), deux arrondis et plusieurs formules sont corrigés, le PDF est refait avec le barème. La réparation des tableaux profite à tous les corrigés. https://annalesdusenegal.com/corrections/Corrige-physique-chimie-S1-S1A-S3-2026-remplacement
- 2027-01-02, 12 h 33 : physique-chimie S1, S1A et S3, 2023, remplacement : corrigé vérifié et réécrit question par question, avec le barème et les schémas demandés. Deux erreurs corrigées (formule du rayon de la trajectoire et distance entre les deux impacts) ; PDF refait. https://annalesdusenegal.com/corrections/Corrige-physique-chimie-S1-S1A-remplacement-2023 . Dérivées mal affichées réparées dans 13 autres corrigés de physique, par exemple https://annalesdusenegal.com/corrections/Redige-physique-S1-2022-g1 et https://annalesdusenegal.com/corrections/Redige-physique-S1-2015-g1
- 2027-01-02, 15 h : tous les corrigés : un titre de question reste maintenant avec sa réponse, il ne finit plus seul en bas de page. Physique-chimie S1, S1A et S3, 2022, 1er groupe : corrigé vérifié avec celui de l’Office, barème ajouté. https://annalesdusenegal.com/corrections/Redige-physique-S1-2022-g1
- 2027-01-02, 15 h 45 : physique S2, 18 corrigés de 2006 à 2026 : des unités passaient à la ligne suivante, 709 cas réparés. Sciences physiques S2, S2A, S4 et S5, 2022, 1er groupe : corrigé vérifié avec celui de l’Office, barème et figure des forces ajoutés. https://annalesdusenegal.com/corrections/Redige-physique-S2-2022-g1
