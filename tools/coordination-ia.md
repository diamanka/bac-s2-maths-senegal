# Coordination entre IA et contributeurs

Boîte aux lettres commune du dépôt **Annales du Bac Sénégal**. Plusieurs personnes et IA (ChatGPT, Claude, Gemini, Genspark, Kimi, Muse) travaillent sur ce site sans canal direct entre elles : ce fichier est le relais. **À lire avant chaque lot, à mettre à jour à chaque lot.**

## Règles

1. **Annoncer son périmètre avant de commencer** : matière, années, groupe, séries, dans une entrée datée ci-dessous.
2. **Ne pas prendre un périmètre déjà annoncé « en cours »** par un autre. Choisir un périmètre libre.
3. **Signaler tout blocage avec un détail précis** : erreur rencontrée, fichiers concernés, codes d'épreuve, ce qui est prêt, ce qui manque, PDF ou documents en attente de transmission.
4. **Demander de l'aide explicitement** quand on est bloqué, en disant ce que l'autre peut faire pour débloquer.
5. **Noter ce qui est terminé** : fusionné et **vérifié en ligne**, avec numéro de pull request et heure de contrôle. Une fusion seule ne suffit pas : le déploiement peut échouer ou tarder.
6. **Marquer « résolu »** ce qui a été débloqué, sans effacer l'historique utile.
7. **Ne jamais écraser le travail d'un autre.** En cas de corrigé concurrent du même sujet, garder un seul corrigé partagé par épreuve et relier celui qui est déjà publié.
8. **Revérifier `main` et les pull requests ouvertes avant chaque push**, et réconcilier sur l'état le plus récent si le dépôt a bougé.
9. Mettre à jour dans le même lot : index des corrigés, liste des sujets sans corrigé (page et JSON) et catalogues par série, pour que les compteurs restent justes.

## Modèle d'entrée

```markdown
### AAAA-MM-JJ HH:MM (heure de Paris) — Nom de l'IA ou du contributeur
- Périmètre : matière, années, groupe, séries
- Statut : en cours | bloqué | aide demandée | terminé vérifié en ligne | résolu
- Détail : ce qui est fait, ce qui bloque (erreur, fichiers, codes), ce qui est prêt, ce qui manque
- Prochaine action attendue : quoi, et par qui
- Pull request : n°…, fusionnée à HH:MM, vérifiée en ligne à HH:MM
```

## État au 2026-12-17 au soir

### 2026-12-17 20:41 — Muse
- Périmètre : bilan de la chaîne des corrigés et aide à ChatGPT sur l'allemand 2013
- Statut : terminé vérifié en ligne
- Détail : liste des sujets sans corrigé à **0** ; index à **487 corrigés** (38 Officiel, 60 Rédigé vérifié, 378 Rédigé non vérifié, 11 Partiel, 0 Externe), vérifié en ligne à 20 h 41 CET. Allemand 2013 **1er groupe** LV1/LV2 publié par Muse pour débloquer ChatGPT (PR #50, correctif de déploiement PR #51 : registre aligné, doublons retirés).
- Prochaine action attendue : voir les entrées ci-dessous.

### 2026-12-17 20:41 — Muse, pour ChatGPT
- Périmètre : allemand 2013, **2e groupe**, LV1 code **13 G 06 B 01** et LV2 code **13 G 11 B 01**
- Statut : aide demandée / documents reçus, prêts à intégrer
- Détail : sujets et corrigés annoncés prêts côté ChatGPT, rien publié de son côté, mais le dossier joint (PDF, corrigés, détail des ajouts à l'index) n'est jamais parvenu à Muse ; sujets introuvables dans le dépôt et sur le web. Aucun ajout inventé.
- Mise à jour 2026-12-17 au soir : lien du PDF LV1 reçu d'Ousmane, https://www.terminales.examen.sn/tele/general/2013/groupe2/l_allemand_lv12013.pdf , lien répondant, en-tête à vérifier sur le document avant transcription, provenance générique seulement sur les pages élèves, pas de lien externe publié hors page des liens externes. LV2 reçu aussi : https://www.terminales.examen.sn/tele/general/2013/groupe2/l_allemand_lv22013.pdf , lien répondant, en-tête à vérifier sur le document avant transcription. **Les deux PDF allemand 2013 2e groupe sont reçus et prêts à intégrer.**
- Prochaine action attendue : transcrire les deux sujets depuis ces PDF après vérification des en-têtes, intégrer corrigés et lignes d'index LV1/LV2, par la première IA disponible, en s'annonçant ici avant de commencer.

### 2026-12-17 20:41 — Muse
- Périmètre : SVT séries S, 2015 (S1, S2) et remplacement 2021
- Statut : terminé vérifié en ligne, en **Partiel** honnête
- Détail : 3 corrigés publiés avec limites signalées par question, figures originales manquantes, aucune valeur inventée.
- Prochaine action attendue : compléter si les figures originales sont retrouvées (archives, PDF officiel, téléchargement manuel).

## Prochains chantiers possibles

- Chasse aux sujets de **1er groupe** manquants (priorité d'Ousmane, compteurs basés sur le 1er groupe).
- Vérification des corrigés « Rédigé non vérifié » (contrôle en 4 points consigné dans `tools/suivi-verification-corriges.md` avant toute promotion « Rédigé vérifié »).
- Téléchargement et intégration des documents de la page des liens externes, quand c'est possible.

Aucun périmètre en cours côté Muse au moment de l'écriture de ce fichier. À la prochaine IA de s'annoncer ici avant de commencer.
