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

## 25/12/2026 20h18 Paris — publication de la nouvelle page d’accueil

- La nouvelle page d’accueil est publiée à la racine de `main` : `index.html`, `accueil-prototype.css`, `accueil-prototype.js`, `accueil-fil.json`, `accueil-parcours.json` (commit `907211ae`).
- Le bandeau « Prototype » et la balise `noindex` ont été retirés. Les chemins relatifs restent ceux de la racine du site.
- Le tableau « Le site en chiffres » est dynamique : CFEE, BFEM, BAC avec le détail S1, S2, L’1 et L2, Concours, Total. Les pourcentages de sujets corrigés sont arrondis à l’entier. Les totaux BAC sont dédoublonnés par fichier unique.
- Le dossier temporaire `maquette/` a été supprimé de `main`.
- La refonte des logos de la page Universités est suivie en parallèle par un autre lot ; cette publication ne modifie pas `universites/`.
