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

## 25/12/2026 22 h 55 Paris — harmonisation des en-têtes et arrière-plans des pages internes

- Demande d’Ousmane : appliquer partout l’en-tête de navigation de la page d’accueil (Accueil, Collège, Lycée, Concours, Liens utiles, Contact), harmoniser les arrière-plans des pages internes, et harmoniser le pied de page là où c’est propre. Sur `bac.html`, retirer le bloc de recherche du haut sans supprimer aucun lien.
- `site-nav.js` (chargé par les pages de section) : une barre `.lvl` existante reçoit « Liens utiles » et « Contact » s’ils manquent, et son sous-menu Concours est complété avec les rubriques de l’accueil sans retirer aucun lien existant (le sous-menu de `bac.html` n’avait que CREM et FASTEF ; « Tous les concours » de `universites/` est conservé). Une page sans barre reçoit la barre complète de l’accueil, avec les chemins relatifs calculés depuis l’emplacement du script, et l’onglet courant est marqué. Le script ne fait rien dans un cadre intégré (lecteur de corrigés) ni sur une redirection.
- `tools/synchroniser-annales.py` : au déploiement seulement, les pages HTML qui ne chargent pas encore `site-nav.js` reçoivent `site-nav.css?v=877` et `site-nav.js?v=877` (même boucle que l’ajout de `mobile-fix.css`). Les redirections `refresh` et `location.replace`, et les fragments `tools/fiches-bfem`, sont exclus. Aucune page source profonde n’est modifiée, donc les générateurs et les autres IA ne peuvent pas écraser ce lot ; aucun PDF, sujet, corrigé, catalogue ni contrôle d’intégrité touché.
- `mobile-fix.css` (injecté au déploiement sur toutes les pages avec viewport) : fond de page aligné sur l’accueil, bleu très clair `#f2f8fc` quadrillé en clair, `#101822` en sombre, sauf les pages de lecture de documents (`body.doc-page`, `html.doc-lecture`). Bloc placé avant « Cartes des matières (terminale) » pour survivre à `tools/generer-css-terminale.py` (testé).
- Pied de page : `site-nav.js` ajoute les liens Collège · Lycée · Concours · Liens utiles · Recherche uniquement quand le pied de page ne contient que la mention « Annales Bac Sénégal · sujets, corrigés et fiches pour les élèves du Sénégal. » (Collège, BFEM, Lycée, sous-pages concours). Les pieds de page particuliers restent intacts : sources et crédits de `bac.html`, pied propre de `concours/index.html`, « ← Accueil » de `universites/`, avertissements des pages de série et de matière.
- `bac.html` : bloc de recherche du haut (champ, bouton Chercher, recherches rapides, zone de résultats) retiré. Le lien « Recherche complète : fiches, exercices, corrigés » qu’il contenait, masqué tant qu’on ne cherchait pas, est conservé et devient visible. Les 65 liens de la page sont identiques avant/après. Le script de recherche n’est branché que si le bloc existe, donc aucune erreur ; la liste des séries, l’index par année et `const INDEX` (régénéré par `tools/generer-index-accueil.py`) sont inchangés.
- `sw.js` : cache `bac-s2-v877`.
- Vérification locale sur copie : `scans-lecture.py` et `synchroniser-annales.py` terminent avec exit 0, sans Traceback. Après génération, 3 100 pages HTML chargent `site-nav.js` ; les autres sont des redirections ou des fragments. Contrôle DOM sans capture : une seule barre avec les 6 onglets sur l’accueil, `bac.html`, Collège, BFEM, Lycée, Concours, sous-page ESP, Liens utiles, Contact, Recherche, S2, S2 maths, année 2020, fiches, exercices, corrigés ; 0 lien de barre cassé ; aucune erreur JavaScript ; pas de débordement horizontal à 390 px ; fond sombre `rgb(16, 24, 34)`.


## 25/12/2026 22 h 54 Paris — Dot : test public et correction du cache des menus

- Déploiement Grok 51852275490 réussi : les trois assets publics sont identiques au Git ; les 64 liens href statiques du bac.html restent identiques, la recherche complète est accessible. En navigateur direct, S2 et S2 maths ont les six onglets (script `site-nav.js?v=877`), mais `bac.html` reste à quatre (script non versionné), même après rechargement. S2 maths conserve le fond ancien (#0f1626, pas de quadrillage) car `mobile-fix.css?v=2` est en cache. Corriger le cache à la source sans toucher au design Grok : dans la dernière boucle de synchronisation, versionner site-nav.js, site-nav.css et mobile-fix.css par empreinte SHA256 du contenu, y compris les références locales déjà présentes dans l’en-tête ; nouvelles injections utilisent la même empreinte. Les corps de documents et liens pédagogiques restent intacts. Test des références relatives, racine, anciennes versions et idempotence réussi. Cache v879. La QA en iframe ignore intentionnellement l’injection du menu (script Grok exclut les frames), donc vérifier les menus sur pages normales et la largeur du contenu dans la QA. Aucun PDF ni contenu modifié.

## 25/12/2026 23 h 10 Paris — accueil : barre figée et trait tricolore ; bac.html : bloc de chiffres retiré

- Demande d’Ousmane après vérification du lot `375f4b96` : rendre visibles les couleurs du Sénégal en haut de l’accueil, figer la barre de navigation de l’accueil, puis retirer le bloc de chiffres de `bac.html`.
- `accueil-prototype.css` (feuille propre à l’accueil) : `nav.lvl` passe en `position:sticky;top:0;z-index:60`. Le fond de la barre reste opaque (bleu `#1b3a6b`, `#0b121b` en sombre). Un trait de 3 px est ajouté en bas de la barre par `nav.lvl::after`, avec les couleurs exactes de `bac.html` : `#00853f`, `#fdef42`, `#e31b23` en clair, `#35c66f`, `#fdef42`, `#ff5560` en sombre. Le trait est intégré sous la barre figée, donc il reste visible au défilement. Sur `bac.html`, le trait est sous l’en-tête de marque, lui-même figé ; sur l’accueil, la barre des niveaux est le seul en-tête, d’où ce choix. Les pages internes ne changent pas.
- `bac.html` : bloc `<div class="stats">` (« 1997–2026 · 30 sessions d’annales », 13 séries, 20 matières, 3 outils) retiré. Rien d’autre ne se trouvait entre ce bloc et « Index par année ». Les liens CTA, « Recherche complète », l’index par année, les séries et la suite sont conservés : 65 liens avant et après. Aucun script ne met à jour ce bloc.
- `tools/synchroniser-annales.py` : exit 0 sur copie. `tools/generer-index-accueil.py` s’arrête avant toute écriture sur une assertion déjà présente avant ce lot (`annales-par-serie/s1a-s2a/anglais/`, série `s1a-s2a` absente de sa liste), sans lien avec le bloc retiré ; `bac.html` n’est pas modifié par ce script.
- `sw.js` : cache `bac-s2-v881`.
- Contrôle local sans capture : barre `sticky` à `top:0` après défilement (1280 px clair, 1280 px sombre, 390 px clair), trait de 3 px présent, menus déroulants visibles, aucun débordement horizontal, aucune erreur JavaScript.


## 25/12/2026 23 h 30 Paris — bandeau commun figé et trait tricolore de 5 px sur toutes les pages

- Demande d’Ousmane : étendre à toutes les pages le bandeau figé de l’accueil avec le trait tricolore, et passer ce trait de 3 px à 5 px partout.
- `site-nav.css` (chargé par toutes les pages, directement ou par l’injection au déploiement) : `nav.lvl` est fixé en haut (`position:fixed;top:0;left:0;right:0;z-index:60`), fond opaque inchangé, et reçoit sous la barre un trait de 5 px : `#00853f`, `#fdef42`, `#e31b23` en clair, `#35c66f`, `#fdef42`, `#ff5560` en sombre. `position:fixed` est utilisé plutôt que `sticky`, car sur les pages de lecture des corrigés (`html.doc-lecture`) `overflow-x:hidden` empêche `sticky` de rester en haut (constaté en local). À l’impression, la barre redevient normale.
- `site-nav.js` : ajoute après la barre une cale `div.lvl-spacer` de la même hauteur, pour que le contenu ne passe pas sous le bandeau, et publie cette hauteur dans `--lvl-h` (mise à jour par `ResizeObserver`). Ajoute la classe `lvl-on` sur `html`. Rien de tout cela dans un cadre intégré ni sur une redirection.
- Superpositions : les en-têtes de page déjà figés (`header.site` de `bac.html`, `header` des séries, matières, années, fiches, exercices, corrigés) se calent sous le bandeau (`top:var(--lvl-h)`), sans chevauchement. Les traits tricolores propres aux en-têtes de page (`header::after`) et au haut de page (`body::before`, fiches et corrigés de concours) sont masqués quand le bandeau commun est présent, pour n’avoir qu’un seul trait. Le bouton clair/sombre en haut à droite est descendu sous le bandeau. `scroll-padding-top` évite qu’une ancre arrive sous le bandeau. Les menus déroulants restent visibles, au clavier, à la souris et au toucher.
- `accueil-prototype.css` : trait de l’accueil passé à 5 px, barre en `fixed` comme les autres pages.
- `sw.js` : cache `bac-s2-v884`. Les références `site-nav.css` et `site-nav.js` sont versionnées par empreinte au déploiement (correctif de Dot), donc les visiteurs reçoivent la nouvelle version.
- Contrôle local sans capture, après `scans-lecture.py` et `synchroniser-annales.py` (exit 0) : accueil, `bac.html`, Collège, BFEM, Lycée, Concours, ESP, Liens utiles, Contact, S2, S2 maths, année 2020, Recherche, fiches, exercices, corrigé. À 1280 px et 390 px, après défilement, le bandeau reste à `top:0`, trait de 5 px, une seule barre, aucun débordement horizontal, aucune erreur JavaScript. En-têtes figés de `bac.html`, S2, S2 maths, année 2020, fiches et exercices calés juste sous le bandeau.

## 25/12/2026 23 h 55 Paris — accueil : filets vert, rouge et jaune doré sur les grands blocs ; barre commune : onglet actif et survol en jaune

- Demande d’Ousmane : distinguer les grands blocs de l’accueil par un filet gauche aux couleurs du Sénégal, et mettre en jaune l’onglet actif et le survol de la barre de navigation.
- `accueil-prototype.css` : filet gauche de 5 px sur « Je suis en… » (vert `#00853f`, `#35c66f` en sombre), « Actualités » (rouge `#e31b23`, `#ff5560` en sombre) et « Le site en chiffres » (jaune doré `#8a7300` en clair, car le jaune vif `#fdef42` est trop pâle sur fond clair ; `#fdef42` en sombre). Le bloc des chiffres reçoit une marge intérieure gauche de 1 rem. Les couleurs de catégorie des annonces du fil (`#ap-feed .ap-item-*`) ne sont pas modifiées.
- `site-nav.css` : l’onglet actif (`aria-current="page"`) et le survol (ou focus clavier) des onglets de `nav.lvl` passent en texte jaune `#fdef42` avec un soulignement jaune de 2 px (`box-shadow` intérieur, sans décalage). Le fond de survol translucide existant est conservé. Contraste du jaune : 9,4:1 sur `#1b3a6b`, 6,2:1 sur le fond de survol, 15,8:1 sur `#0b121b` en sombre. Les pages de séries et d’années (`s2/`, `annees/…`) ne marquent aucun onglet actif, comportement inchangé.
- `sw.js` : cache `bac-s2-v888` (v887 pris entre-temps par un autre lot).
- Contrôle local sans capture, clair et sombre, 1280 px et 390 px : filets aux couleurs attendues, couleurs des annonces inchangées, onglet actif et survol jaunes soulignés, menus déroulants visibles, trait de 5 px conservé, aucun débordement horizontal, aucune erreur JavaScript. `scans-lecture.py` et `synchroniser-annales.py` : exit 0 sur copie.

## 26/12/2026 00 h 10 Paris — accueil : retrait des filets vert, rouge et jaune doré des grands blocs

- Demande d’Ousmane après vérification en ligne : il garde l’onglet actif et le survol en jaune de la barre de navigation, mais trouve que les filets gauches des trois grands blocs de l’accueil font trop de couleurs.
- `accueil-prototype.css` : le bloc ajouté par `fc18ab15` est retiré (filets de 5 px sur « Je suis en… », « Actualités » et « Le site en chiffres », variantes sombres, et marge gauche de `.ap-stats`). Le fichier est identique à son état d’avant ce lot. Les couleurs de catégorie des annonces du fil ne sont pas touchées.
- `site-nav.css` : inchangé (onglet actif et survol en jaune avec soulignement de 2 px, trait tricolore de 5 px).
- `sw.js` : cache `bac-s2-v892` (v891 pris entre-temps par un autre lot).
- Contrôle local sans capture, clair et sombre, 1280 px et 390 px : les deux panneaux retrouvent leur bordure fine de 1 px, « Le site en chiffres » n’a plus de filet, couleurs des annonces inchangées, onglet actif et survol toujours jaunes et soulignés, trait de 5 px conservé, aucun débordement horizontal.

## 26/12/2026 00 h 30 Paris — accueil : « Sujet au hasard » limité à Troisième, Terminale et Concours

- Demande d’Ousmane : dans le bloc « Sujet au hasard » de l’accueil, ne proposer que Troisième, Terminale et Concours, sans toucher au panneau « Je suis en… » ni aux autres liens.
- `accueil-prototype.js` : la liste « Classe » du tirage (`#ap-random-niveau`) ne contient plus que « Troisième – BFEM », « Terminale – BAC » et « Concours » (Seconde et Première retirées). La liste « Classe » de « Je suis en… » (`#ap-niveau`) garde les cinq classes. Quand on change la classe dans « Je suis en… », le tirage n’est recopié que si cette classe fait partie des trois choix ; Seconde ou Première ne modifient plus le tirage.
- Comportement du champ « Série » du tirage, inchangé : Troisième et Concours n’ont qu’une seule entrée dans `accueil-parcours.json`, donc le champ est grisé, désactivé, sur « Toutes ». Terminale propose ses 14 séries (S2, S1, S1A, S2A, L’1, L2, LA, L-AR, S3, S4 · S5, STEG, STIDD, T1 · T2, F6) et le tirage reste dans la série choisie.
- `sw.js` : cache `bac-s2-v896` (v895 pris entre-temps par un autre lot).
- Contrôle local sans capture : 25 tirages Troisième, tous des sujets BFEM ; Terminale S2, L’1, F6 et S4 · S5, 25 tirages chacun, tous dans la série choisie ; 40 tirages Concours, tous des sujets de concours (y compris CFEE et concours général, présents dans la liste des concours). Aucune erreur JavaScript.


## 26/12/2026 00 h 32 Paris — bouton discret « Retour en haut » sur toutes les pages ; vérification de la plage d’années du BFEM

- Demande d’Ousmane : ajouter un bouton discret de retour en haut, visible sur mobile, sur toutes les pages ; vérifier la plage d’années du BFEM (début 1992, précision d’Ousmane : 1992 et non 1993).
- `site-nav.js` : ajoute un bouton `button.lvl-top` (flèche vers le haut, `aria-label="Retour en haut"`) en bas à droite. Il apparaît après `scrollY > 360` (transition d’opacité sobre), reste hors tabulation quand il est masqué, et n’est jamais ajouté dans un cadre intégré ni sur une redirection (même sortie anticipée que la barre commune). Au clic : remontée douce, ou saut immédiat (`behavior: "instant"`) si `prefers-reduced-motion: reduce` ; le focus passe au premier lien de la barre commune.
- `site-nav.js` : si des pastilles flottantes « ← Accueil » / « ⌕ Recherche » (`.nav-pills`) occupent le bas droit, le bouton se place juste au-dessus d’elles (mesure de leur position), pour éviter tout chevauchement.
- `site-nav.css` : bouton rond de 46 × 46 px, fond bleu `#1b3a6b` (sombre `#0b121b`) et flèche blanche ; survol et focus clavier en fond jaune `#fdef42` et flèche `#16212e` (contraste 13,6:1). Marge `env(safe-area-inset-bottom)` / `env(safe-area-inset-right)`. Masqué à l’impression.
- BFEM : aucune plage d’années n’est affichée sur `college/bfem/`, `college/` ni sur l’accueil (ni dans leurs titres ou descriptions). Aucun « 1993 » ou « 1999 » erroné comme début du BFEM. Les listes de sujets commencent à 1992 en français (1992, 1993…) et à 1990 en mathématiques (1990 et 1991 présents, recueil « Maths en herbe ») ; physique-chimie commence à 1997 sur sa page alors que les PDF 1995 et 1996 existent dans `college/bfem/sujets/physique-chimie/` sans être liés. Aucun texte modifié, `index.html` et `accueil-prototype.js` non touchés.
- `sw.js` : cache `bac-s2-v897`.
- Contrôle local sans capture, clair et sombre, 1280 px et 390 px : bouton absent en haut de page, visible après défilement, 46 × 46 px, aucun chevauchement avec les pastilles, retour en haut au clic, aucune erreur JavaScript, aucun débordement horizontal.

## 26/12/2026 00 h 55 Paris — accueil mobile : « Sujet au hasard » et « Le site en chiffres » avant « Actualités »

- Demande d’Ousmane : sur téléphone uniquement, remonter « Sujet au hasard » et « Le site en chiffres » au-dessus du long fil « Actualités ». Ordre mobile obtenu : titre, « Je suis en… », « Sujet au hasard », « Le site en chiffres », texte d’introduction, lien « Liens externes BFEM », « Actualités », pied de page. Sur ordinateur, rien ne change.
- `index.html` : petit script en fin de page (avant `accueil-prototype.js`). À 860 px de large ou moins (même seuil que le passage de `.ap-top` sur une colonne), il place `.ap-hasard` et `.ap-stats` juste après `.ap-top` et déplace `#ap-feed` à la fin de `main.wrap` ; au-dessus de 860 px, il rétablit la structure d’origine (suivi de `matchMedia` au redimensionnement ou à la rotation). Déplacement dans le DOM plutôt que `order` CSS ou `display:contents`, pour que l’ordre de tabulation et de lecture suive l’ordre affiché. `accueil-prototype.css`, `accueil-prototype.js` et les contenus non modifiés.
- `sw.js` : cache `bac-s2-v899` (v898 pris entre-temps par un autre lot).
- Contrôle local sans capture, clair et sombre, 390 × 844 et 360 × 800 : ordre vertical « Je suis en… » < « Sujet au hasard » < « Le site en chiffres » < « Actualités », tabulation dans ce même ordre, aucun débordement horizontal, aucune erreur JavaScript. Tirage au hasard, filtre du fil et sélecteur « Je suis en… » fonctionnent. 1280 × 800 clair et sombre : positions identiques à avant au pixel près. Redimensionnement 1280 → 390 → 1280 : structure correcte dans les deux sens.

## 26/12/2026 01 h 05 Paris — barre commune : sous-menus Collège et Lycée au tap (toutes les pages)

- Signalement d’Ousmane (téléphone) : dans les onglets du haut, un tap sur « Collège » n’affiche pas « Troisième – BFEM », un tap sur « Lycée » n’affiche pas Seconde / Première / Terminale – BAC, alors que le sous-menu « Concours » s’affiche bien.
- Constat : en local (clone frais) comme en ligne, Chromium (390 × 844 tactile et 1280 × 800) et WebKit Playwright (iPhone 13) affichaient les trois sous-menus ; le défaut propre à l’appareil d’Ousmane n’a pas été reproduit tel quel. Défauts réels trouvés et corrigés :
  - `site-nav.css` : `overflow-x:clip` sur `.lvl` (bandeau `position:fixed`) rogne tout sous-menu `.sub` placé sous le bandeau (`top:100 %`) dès qu’un navigateur applique aussi le rognage vertical (vérifié : avec `overflow-y:clip`, `hidden` ou `overflow-x:hidden`, Collège, Lycée et Concours deviennent tous invisibles). Règle remplacée par `max-width:100%`, `box-sizing:border-box` et `overflow:visible` sur `nav.lvl`, `ul` borné à la largeur disponible ; `.sub` reçoit `z-index:2`.
  - `site-nav.css` : en mode sombre, sur les pages qui ne définissent pas `--paper` / `--ink` (ex. `s2/`), le sous-menu gardait le fond clair `#f2f8fc` avec un texte clair `#e8edf8`, illisible. Couleurs sombres de repli ajoutées (`#101822` / `#e8f0f7`), survol jaune conservé.
  - `site-nav.js` : ouverture tactile déterministe. Le caractère tactile est évalué à chaque tap (`pointerType` « touch » ou « pen », sinon `(hover:none), (pointer:coarse)`), au lieu de `(hover:none)` lu une seule fois au chargement. Premier tap : ouverture de `li.open`, `aria-expanded="true"`, fermeture des autres sous-menus, pas de navigation. Second tap sur le même onglet ou tap sur un lien du sous-menu : navigation normale. Fermeture au tap extérieur aussi sur `pointerdown` (iOS Safari n’émet pas toujours `click` sur un élément non interactif) et avec Échap. `aria-haspopup` ajouté.
- `sw.js` : cache `bac-s2-v905` (v904 pris entre-temps par un autre lot).
- Contrôle local sans capture, copie publiée simulée, WebKit iPhone 13 et Chromium 390 × 844 tactile, WebKit et Chromium 1280 × 800, clair et sombre, sur l’accueil, `bac.html`, `college/` et `s2/` : « Troisième – BFEM », Seconde / Première / Terminale – BAC et les 21 concours visibles et cliquables, défilement du sous-menu Concours OK, second tap vers `college/`, tap extérieur ferme, lien du sous-menu vers `lycee/seconde/`, survol bureau OK, clic bureau vers `college/`, texte sombre lisible sur `s2/`, trait tricolore 5 px, onglet actif/survol jaune, bouton « Retour en haut » présent, aucun débordement horizontal, aucune erreur JavaScript (seul 404 : `favicon.ico` du serveur local).

## 26/12/2026 01 h 50 Paris — fil d’actualités : veille Facebook / X, annonces fraîches et nettoyage des anciennes annonces du BAC

- Demande d’Ousmane : élargir le fil d’actualités aux pages Facebook (et comptes X) des ministères, universités, grandes écoles et relais sénégalais ; ajouter l’annonce de la FSJP (cours en janvier) ; ne plus garder d’informations du BAC vieilles de plusieurs mois.
- Nouveau fichier de référence `tools/sources-reseaux-senegal.md` : pages Facebook et comptes X vérifiés (MEN, MESRI, Direction des Bourses, Campusen, DECPC, ONFP, 3FPT, Présidence, Vie-Publique.sn, Assemblée nationale, comptes de Bassirou Diomaye Faye et Ousmane Sonko pour les sujets d’éducation, les 9 universités publiques, FSJP, FST, grandes écoles, Gendarmerie, Douanes, Police, lycées d’excellence, relais dont Samba Seck et Sama Bac), avec la méthode de vérification, les mots-clés de veille et la vérification hebdomadaire du Conseil des ministres du mercredi.
- `tools/accueil-fil-manuel.json` : retrait des deux annonces du BAC du 30 juin 2026 (épreuves et corrigés, vieilles de six mois). L’élément « À la une » devient `mirador-postes-2026` (déclarations ouvertes jusqu’au 21 janvier 2027). Ajout de 5 annonces vérifiées : FSJP (note du 21 décembre 2026, cours des nouveaux bacheliers de L1 le 11 janvier 2027), ESOGN 2027 (ouverture le 24 décembre 2026, candidatures jusqu’au 31 janvier 2027), DECPC session 2027 (candidatures ouvertes depuis le 21 décembre 2026), Direction des Bourses (paiement des réclamations d’octobre 2025 à septembre 2026, 16 décembre 2026), UGB (appel à candidatures au poste de recteur, 22 décembre 2026).
- `tools/maj-fil-actualites.py` : fenêtres de fraîcheur réduites, Office du bac 240 → 45 jours, UCAD et ESP 90 → 60 jours.
- `accueil-fil.json` régénéré par le script (`--verifier` : 0 lien en échec). `sw.js` inchangé : `accueil-fil.json` n’est pas dans la liste CORE du cache.

## 26/12/2026 12 h 10 Paris — partage et référencement : Open Graph, Twitter Card, sitemap

- Demande d’Ousmane (piste 2) : soigner les aperçus de partage (WhatsApp, Facebook, X) et le référencement.
- Nouvelle image de partage `assets/og-partage.png` (1200 × 630, PNG) : logo du site, « ANNALES / BAC SÉNÉGAL », sous-titre « Réviser et s’entraîner, du collège à l’université », filet et bande tricolores vert, jaune, rouge sur le fond clair quadrillé du site.
- Balises ajoutées dans le `<head>` uniquement (corps inchangé, fil d’actualités en trois blocs non touché) de 18 pages : `index.html`, `bac.html`, `actualites/`, `college/`, `college/bfem/`, `lycee/`, `lycee/seconde/`, `lycee/premiere/`, `concours/`, `universites/`, `recherche/`, `contact/`, `s1/`, `s2/`, `l1/`, `l2/`, `la/`, `lar/`. Description et canonical ajoutés seulement là où ils manquaient (canonical de l’accueil, description + canonical de `recherche/`, `s1/`, `s2/`, `l1/`, `l2/`, `la/`, canonical de `lar/`) ; les canonical existants en `index.html` sont conservés. Open Graph : type, locale `fr_SN`, site_name, title, description, url, image absolue + width/height/alt ; Twitter : `summary_large_image`, title, description, image.
- `bac.html` avait déjà Open Graph et Twitter : locale `fr_FR` → `fr_SN`, `og:image` carrée `icon-512.png` → `assets/og-partage.png` (+ dimensions et alt), `twitter:card` `summary` → `summary_large_image`, `twitter:image` ajouté.
- `sitemap.xml` régénéré avec `tools/generer-sitemap.py` : 2602 → 2638 URL (manquaient `actualites/`, `contact/`, `universites/`, les fiches BFEM arabe et espagnol récentes, et `bac.html`). `bac.html` ajouté aux fichiers racine du générateur pour qu’une régénération ne le retire pas. XML valide, toutes les URL correspondent à un fichier du dépôt, aucun dossier technique.
- `robots.txt` déjà correct (Allow: / + Sitemap) : inchangé. Workflow Pages : ne régénère pas le sitemap ; seule une étape de décodage de l’image de partage y est ajoutée (voir plus bas).
- `sw.js` : cache `bac-s2-v927` (v926 pris entre-temps par le lot du fil défilant), car `index.html` et `bac.html` sont dans CORE.
- Image PNG : le connecteur GitHub disponible n’écrit que du texte (un PNG envoyé en base64 est stocké tel quel, et un contenu binaire est réencodé en UTF-8 : vérifié sur la branche de test `grok-og-png-test`, non fusionnée). Le PNG exact est donc versionné en base64 dans `assets/og-partage.png.b64`, et `.github/workflows/pages.yml` le décode en `assets/og-partage.png` juste avant la copie vers `_site`. Si un PNG binaire `assets/og-partage.png` est ajouté plus tard au dépôt, cette étape le remplacera par le contenu du `.b64`.

## 26/12/2026 15 h 32 Paris — passage en horaire (6 h à minuit) du workflow GitHub Actions du fil d’actualités

- Demande d’Ousmane : augmenter gratuitement la fréquence du workflow GitHub Actions `.github/workflows/maj-fil-actualites.yml` à une fois par heure (de 6 h à minuit heure de Paris).
- Cron passé de `0 5 * * *` à `17 5-23 * * *` (UTC, soit toutes les heures de 6 h 17 à 00 h 17 heure de Paris en hiver). Aucun commit ni déploiement Pages si `accueil-fil.json` est inchangé.

## 28/12/2026 20 h 10 Paris — fil d’actualités : veille du soir (2 annonces)

- Ajout dans `tools/accueil-fil-manuel.json` (`choisi: true`) : « BFEM : académisation effective à partir de 2027 » (communiqué MEN–SAEMSS du 28/12/2026, relayé par SeneNews) et « Bourses France-Sénégal 2027 » (Ambassade de France, appel lancé le 15/12/2026, clôture le 29/01/2027 à 12 h GMT, site officiel bourses.franceausenegal.com).
- `a_venir` : échéance du 29 janvier 2027 pour les bourses France-Sénégal.
- Aucun retrait : pas d’annonce périmée de plusieurs mois dans le fil. `accueil-fil.json` régénéré par le workflow « Mise à jour du fil d’actualités » (`tools/maj-fil-actualites.py`) lancé manuellement.
