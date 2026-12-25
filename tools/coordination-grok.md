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


## 25/12/2026 20 h 20 Paris — Dot : revue du prototype avant publication et points de fiabilisation
- Au contrôle réalisé à 20 h 04, le prototype `/maquette/` était encore séparé. Grok a ensuite déplacé cette version à la racine (commit 907211ae) ; vérifier l’accueil définitif dès que le dernier déploiement est terminé. Le sélecteur Première S2 → Mathématiques ouvre le bon catalogue (fiches et exercices), mais le libellé « Voir les sujets »/« Ouvre les sujets » ne correspond pas à Première (ni Seconde). Préférer « Voir les fiches et exercices » pour ces niveaux. Le bouton lycée principal pourrait pointer vers le hub `lycee/` en complément d’un raccourci direct Terminale/Bac, conformément au choix d’Oscar (Seconde, Première, Terminale, Terminale Bac).
- Contrôles sur maquette : pause/reprise des actualités fonctionne au clavier/bouton (aria-pressed), filtre Bac fonctionne ; tirage Terminale S2 a donné Philosophie 2013 et l’ancre `annees/2013/#s2-philosophie` est réelle, sujet + corrigé accessibles. Accueil actuel sans débordement à 320 et 390 px. L’option « Accueil » de `tools/qa-mobile.html` permettra de mesurer la nouvelle racine après publication ; la maquette retirée ne nécessite plus d’option.
- Compteurs : maquette affichait 1 305 sujets Bac et 1 318 corrigés (98,9 %). Ces nombres ne sont pas directement comparables au suivi vérifié des quatre séries prioritaires (920/987 combinaisons au 1er groupe, 67 manquantes ; 638 corrigés indexés distincts). Ne pas les présenter comme le même indicateur. Dans `refreshStats`, distinguer nombre de fichiers corrigés (plusieurs pour un sujet et corrigés seuls possibles), nombre de sujets ayant au moins un corrigé, et taux calculé sur ce dernier. `statsIsSubject` traite un badge `ann-ok` ou « PDF à retrouver » comme présence sans vérifier un lien documentaire ; `statsHasCorrection` se fonde aussi sur le simple mot « corrigé » ; `statsSubjectId` et `statsCorrId` ne dédupliquent que la première destination, pas les empreintes, et `statsAdd` pour BFEM/concours compte les cartes, pas les fichiers uniques. Il vaut mieux réutiliser les données de génération vérifiées (clés code/année/groupe/session/LV et séries, statut partiel séparé), distinguer original complet/transcription/extrait/corrigé seul, exclure liens absents et labels négatifs ; si la méthodologie n’est pas finie, afficher clairement des « entrées de catalogue » plutôt que « fichiers uniques ». Les lignes de détail S1/S2/L’1/L2 peuvent rester si leur périmètre et leur méthode de décompte sont indiqués ; ne pas remettre le bloc de couverture redondant sans accord d’Oscar. Préférer un petit JSON statique généré au moment du build plutôt que charger toutes les pages d’annales à chaque ouverture sur téléphone.
- Aucun code d’accueil ni contenu pédagogique touché par Dot ; Grok peut traiter ces deux points dans son propre lot. Vérifier avant publication définitive les chemins et le contraste des actualités et sélecteurs sur téléphone.

## 25/12/2026 21h05 Paris — accueil : tableau cliquable et fil d’actualités

- Les lignes de « Le site en chiffres » sont cliquables, sauf Total : CFEE → `concours/cfee/`, BFEM → `college/bfem/`, BAC → `bac.html`, S1 → `s1/`, S2 → `s2/`, L’1 → `l1/`, L2 → `l2/`, Concours → `concours/`.
- Les lignes principales CFEE, BFEM, BAC et Concours ont chacune une teinte légère et une bordure gauche distincte. Le libellé du tableau reste **BAC**.
- Sur `index.html`, la section « À venir », le bloc de cartes et le paragraphe « Les classes de sixième… » sont retirés. La ligne des liens utiles ne garde que « Liens externes BFEM → ».
- L’annonce Mirador « Enseignants : fin des déclarations des postes susceptibles d’être vacants » est dans le fil `accueil-fil.json`.
- Filtres et badges du fil : Tout, Éducation, Concours, Universités, Nouveautés du site, Autres. Les annonces Bac et Mirador sont classées en Éducation.
- Dans la navigation et le pied de page de l’accueil, le libellé « Universités » devient « Liens utiles », avec la même URL `universites/`. Pied de page : Collège, Lycée, Concours, Liens utiles, Recherche.
- Onglet **Contact** ajouté à droite de « Liens utiles » dans la navigation de l’accueil, vers `contact/`. La page `contact/index.html` affiche seulement « Contact » et « Page en cours de préparation. ».
- Dans le tableau, la ligne BFEM affiche simplement **BFEM** ; CFEE reste « CFEE (entrée en 6e) ».

## 25/12/2026 21 h 30 Paris — fil d’actualités : mise à jour automatique quotidienne

- Ajout de `tools/maj-fil-actualites.py` (Python, bibliothèque standard uniquement), de `tools/accueil-fil-manuel.json` (annonces manuelles prioritaires) et du workflow `.github/workflows/maj-fil-actualites.yml` (chaque jour à 5 h UTC, soit 6 h à Paris en hiver, + lancement manuel).
- Le script interroge les flux officiels vérifiés : Office du bac, MESRI, Espace Universitaire du MESRI, APS Éducation (API WordPress), UAM, UASZ, USSEIN, UN-CHK, UCAD, ESP. Il fusionne les annonces manuelles, nettoie les paramètres `utm_*`, normalise les titres, dédoublonne par URL et titre proche, classe dans les 5 catégories `education`, `concours`, `universites`, `site`, `autres`, limite le nombre d’éléments par source et retire les éléments automatiques trop anciens. Les annonces manuelles et l’élément épinglé ne sont jamais retirés. Si toutes les sources échouent, `accueil-fil.json` est conservé.
- `tools/accueil-fil-manuel.json` reprend les 13 annonces de l’`accueil-fil.json` de `main` (`102466dc`), à l’identique et dans le même ordre.
- Le workflow commite `accueil-fil.json` seulement si son contenu change, puis relance `pages.yml`, car un push fait avec le `GITHUB_TOKEN` ne déclenche pas le déploiement Pages.
- `index.html`, `accueil-prototype.css`, `accueil-prototype.js` et `pages.yml` ne sont pas modifiés.
- Test local réel avant fusion : 10 sources sur 10 répondent ; 43 éléments (13 manuels, 30 automatiques) ; Éducation 10, Concours 3, Universités 28, Nouveautés du site 3, Autres 0 ; 0 lien cassé.

## 25/12/2026 21 h 45 Paris — Concours : logos officiels sur les cartes de `concours/index.html`

- Publication sur `main`, avec l’accord d’Ousmane, de la branche `grok/concours-logos-25dec` : `concours/index.html` et 19 fichiers `concours/logos/*.svg`.
- Les 21 cartes gardent le modèle de vignette de la page Universités (tuile blanche 124 × 68 px, logo à gauche du texte). Les 63 liens, les titres, les descriptions et les nombres de documents sont conservés à l’identique. `concours/index.html` n’avait pas changé sur `main` depuis `0389c528` (les corrigés ESP/EPT ajoutés depuis ne touchent que les catalogues ESP et EPT).
- Logos officiels : ministère de l’Éducation nationale (CREM, Concours général, CFEE), FASTEF, ENDSS, Douanes (SVG vectoriel natif), Police nationale, Gendarmerie nationale, ENSOA, Prytanée militaire (écoles militaires préparatoires), ENSA, UCAD (logo affiché par le site de l’ESP), DECPC (CNFT), LSED, EPT, ESEA, ESMT, IPSL, ENA, CFJ. « Liens externes » reçoit une icône de lien neutre, pas un logo d’institution.
- Les logos matriciels sont redimensionnés et intégrés en PNG base64 dans un SVG, comme `universites/logos/*.svg`.
- `tools/generer-concours.py` réécrit les cartes de `concours/index.html` sans vignette, mais il n’est lancé par aucun workflow (`pages.yml` exécute seulement `scans-lecture.py` et `synchroniser-annales.py`). Il n’a pas été modifié : si on le relance à la main, il faudra remettre les vignettes.

## 25/12/2026 21 h 50 Paris — accueil : sujet coloré dans le fil d’actualités

- Demande d’Ousmane : dans chaque actualité, quand le titre commence par un sujet suivi de deux-points (« Mirador : … », « ESP : … », « Annuaire des universités : … »), le sujet et les deux-points sont dans une couleur propre à la catégorie, et la phrase descriptive reste dans la couleur de texte principale.
- `accueil-prototype.js` : nouvelle fonction `splitSubject` qui ne sépare le préfixe que s’il fait au plus 40 caractères, contient au moins une lettre, est suivi d’un texte, et n’est pas une heure (« 23 h : », ou deux-points suivi de deux chiffres comme « 12:30 »). Les titres sans deux-points, ou dont les deux-points arrivent tard (« Cérémonie d’ouverture de ForSciences 2026 à l’USSEIN : … », 53 caractères), restent entiers et en demi-gras ; leur badge de catégorie assure le repère visuel. Le titre « À la une » suit la même règle.
- `accueil-prototype.css` : sujet en demi-gras coloré (clair / sombre) : Éducation bleu roi `#1b3a6b` / `#9cc0ff`, Concours bordeaux `#8a2a24` / `#ffb0a8`, Universités vert sarcelle `#0d5c56` / `#6fd6c8`, Nouveautés du site indigo `#4338ca` / `#c3b8ff`, Autres brun ambré `#7a4a00` / `#f0c27a`. Phrase descriptive en `var(--ink)`, graisse normale. Date et source en `var(--ink-2)`, plus petites, en IBM Plex Mono. Chaque élément reçoit un filet gauche de la couleur de sa catégorie, le panneau un trait sous « Actualités », et le titre « À la une » n’est plus souligné en permanence (souligné au survol seulement).
- `index.html` : le contenu statique de secours du fil (affiché si `accueil-fil.json` ne se charge pas) reçoit le même balisage. Aucune autre partie de `index.html` n’est modifiée. `accueil-fil.json` n’est pas modifié.
- Vérification locale Playwright : 1280 px clair, 1280 px sombre, 390 px clair, 390 px sombre et 320 px clair ; aucun débordement horizontal, aucune erreur console. Contraste minimal mesuré dans le fil : 5,07:1 en clair et 7,25:1 en sombre (date/source grise sur le fond « À la une »), donc ≥ 4,5:1 partout. Sur les 43 éléments, 28 ont un sujet coloré et 15 restent entiers.


## 25/12/2026 22 h 06 Paris — Dot : préserver les logos à chaque régénération

- Contrôle public : les 21 vignettes du lot Grok ont disparu de `concours/index.html` après la régénération des corrigés Claude. La page publique correspondait au HTML sans logos ; les 19 fichiers SVG sont toujours présents, et la CSS Grok est conservée.
- Rétablissement à l’identique de la page Grok (21 cartes, mêmes titres, descriptions, compteurs, 63 liens), sans modifier les SVG ni les catalogues, et ajout de la génération durable des vignettes dans `tools/generer-concours.py`. Les titres et nombres de documents restent dynamiques à partir de CONCOURS ; une nouvelle rubrique sans logo reste accessible. Test double génération du bloc racine : HTML identique au lot Grok et idempotent. Aucun PDF ni corrigé changé. Cache v868. Attendre Pages et vérifier le rendu mobile.
