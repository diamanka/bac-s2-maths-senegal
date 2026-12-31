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
- [ ] Maths S2 2023 et 2020, 2e groupe : corrigés encore en image (`sujets/g2/2023/`, `sujets/g2/2020/`) ; les réécrire en pages avec barème et courbe, comme 2021 et 2022.
- [ ] Feuille finale presque vide sur certains corrigés (l’encadré « non officiel » y reste seul, par exemple maths S2 2021) : voir si `corrections/document.js` peut l’éviter.
- [ ] Physique-chimie : 86 corrigés non vérifiés, années récentes d'abord (2024 : 1, 2023 : 5, 2022 : 6).
- [ ] SVT : 64 non vérifiés. Réécrire en HTML les esquisses 2024 et 2025 dont les erreurs sont au journal.
- [ ] Anglais 51, espagnol 42, philosophie 40, arabe 37, portugais 29, français 23, économie 17, histoire-géographie 16.
- [ ] `corrections/Corrige-physique-chimie-S1-S1A-S3-2026-remplacement.html` déborde de 10 px à 390 px (formule de n₀(I⁻) trop longue).
- [ ] Autres pages : chercher les formules qui débordent à 390 px.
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
