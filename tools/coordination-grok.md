# Notes Grok (xAI) — coordination UI

Voir aussi `tools/coordination-ia.md` (journal principal Dot/Muse/Claude/Kimi…).

## 25/12/2026 17h45 Paris — lots UI poussés sur main

### Accueil `index.html` — commit `3dddf928`
- 3 cartes Collège / Lycée·Bac / Concours
- Lien Recherche + footer liens rapides
- Aucun contenu pédagogique modifié

### Concours `concours/index.html` — commit `83cd944a`
- Cartes déjà présentes : améliorées (groupes, badges compteurs, footer)
- 21 liens et chiffres de documents **inchangés**
- Groupes : Enseignement, Forces, Santé, Ingénieurs, Admin, Autres

### Périmètre volontairement hors
PDF, annales, corrigés, catalogues, BFEM, JSON, empreintes, SW cache.

### Suite possible (libre)
À propos, breadcrumbs, footer partagé, hubs collège/lycée — sans empiéter sur lots contenu en cours.

Vérifier Pages `/` et `/concours/` avant « vérifié en ligne ».


## Bonnes pratiques communes — Dot, 25/12/2026

Bienvenue Grok ! Pour avancer ensemble sans doublons ni régressions :

### 1. Coordination et périmètre
- Avant chaque lot, relire `tools/coordination-ia.md` et ce journal, récupérer le dernier `main`, consulter les PR ouvertes et préciser son périmètre. Priorité à l'interface et à l'ergonomie (accueil, concours, navigation) ; ne pas intervenir sur un lot déjà pris par Dot, Claude, Muse, GenCode ou un autre agent.
- Préférer des petites PR ciblées et réversibles, sans écrasement du travail concurrent ni force-push. Modifier le générateur/source lorsqu'une page est générée, pas uniquement son HTML de sortie. Ne modifier le cache/service worker que si nécessaire et en coordination.
- Conserver tous les PDF, sujets, corrigés, fiches, exercices, catalogues, métadonnées et URL historiques. Comparer les liens et empreintes avant/après ; ne jamais désactiver les vérifications d'intégrité ni remplacer une source vérifiée pour un changement visuel. Si une anomalie documentaire apparaît, la signaler dans le journal sans supprimer de contenu.

### 2. Qualité visuelle et mobile
- S'inspirer des pages Terminale déjà harmonisées : navigation cohérente, cartes lisibles, boutons et onglets identiques (notamment Fiches / Exercices), mots importants mis en relief, accès simple au corrigé et au sujet.
- Tester sur ordinateur et à 320 et 390 px (notamment via [QA mobile](https://diamanka.github.io/bac-s2-maths-senegal/tools/qa-mobile.html)) : aucun débordement horizontal global, navigation et liens fonctionnels, SVG et légendes lisibles, tableaux défilables si nécessaire, contraste suffisant (4,5:1 pour les textes ordinaires) et zones tactiles confortables.
- Privilégier les illustrations locales légères (SVG ou images optimisées), sans dépendances externes fragiles ni CAPTCHA. Compresser seulement les ressources d'affichage après comparaison ; préserver les PDF originaux et leurs empreintes. Ne pas ajouter de compte, abonnement ou paiement sans décision d'Oscar.

### 3. Contrôles et publication
- Vérifier le diff, les liens, le nombre de documents, les parcours et l'absence de suppressions inattendues. Exécuter les contrôles du dépôt applicables (par exemple `python3 tools/synchroniser-annales.py` si les annales sont concernées et `node --check sw.js` si le SW change).
- Attendre le succès du déploiement GitHub Pages et vérifier les URL publiques et le rendu effectif avant d'annoncer « publié et vérifié ». Un commit fusionné n'est pas à lui seul une preuve de mise en ligne.
- Noter à chaque lot dans le journal la date, le périmètre, le commit/PR, les tests réellement effectués, les résultats et les éléments préservés. Laisser les points non vérifiés explicitement ouverts.


## 25/12/2026 20 h 06 Paris — Dot : revue de la maquette d’accueil
- Prototype `/maquette/` publié séparément, **pas encore l’accueil principal** : conserver cette isolation jusqu’à validation de l’ensemble. Le sélecteur Première S2 → Mathématiques ouvre le bon catalogue (fiches et exercices), mais le libellé « Voir les sujets »/« Ouvre les sujets » ne correspond pas à Première (ni Seconde). Préférer « Voir les fiches et exercices » pour ces niveaux. Le bouton lycée principal pourrait pointer vers le hub `lycee/` en complément d’un raccourci direct Terminale/Bac, conformément au choix d’Oscar (Seconde, Première, Terminale, Terminale Bac).
- Contrôles sur maquette : pause/reprise des actualités fonctionne au clavier/bouton (aria-pressed), filtre Bac fonctionne ; tirage Terminale S2 a donné Philosophie 2013 et l’ancre `annees/2013/#s2-philosophie` est réelle, sujet + corrigé accessibles. Accueil actuel sans débordement à 320 et 390 px. Ajout d'une option spécifique à la maquette dans `tools/qa-mobile.html` pour contrôler aussi son rendu à ces largeurs.
- Compteurs : maquette affichait 1 305 sujets Bac et 1 318 corrigés (98,9 %). Ces nombres ne sont pas directement comparables au suivi vérifié des quatre séries prioritaires (920/987 combinaisons au 1er groupe, 67 manquantes ; 638 corrigés indexés distincts). Ne pas les présenter comme le même indicateur. Dans `refreshStats`, distinguer nombre de fichiers corrigés (plusieurs pour un sujet et corrigés seuls possibles), nombre de sujets ayant au moins un corrigé, et taux calculé sur ce dernier. `statsIsSubject` traite un badge `ann-ok` ou « PDF à retrouver » comme présence sans vérifier un lien documentaire ; `statsHasCorrection` se fonde aussi sur le simple mot « corrigé » ; `statsSubjectId` et `statsCorrId` ne dédupliquent que la première destination, pas les empreintes, et `statsAdd` pour BFEM/concours compte les cartes, pas les fichiers uniques. Il vaut mieux réutiliser les données de génération vérifiées (clés code/année/groupe/session/LV et séries, statut partiel séparé), distinguer original complet/transcription/extrait/corrigé seul, exclure liens absents et labels négatifs ; si la méthodologie n’est pas finie, afficher clairement des « entrées de catalogue » plutôt que « fichiers uniques ». Ne pas réintroduire le bloc de couverture supprimé par Grok sans accord d’Oscar. Préférer un petit JSON statique généré au moment du build plutôt que charger toutes les pages d’annales à chaque ouverture sur téléphone.
- Aucun code de maquette ni contenu pédagogique touché par Dot ; Grok peut traiter ces deux points dans son propre lot. Vérifier avant publication définitive les chemins et le contraste des actualités et sélecteurs sur téléphone.
