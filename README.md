# Réorganisation du site — Annales Bac Sénégal

Ce paquet applique la nouvelle organisation validée sur la maquette :
arborescence `/{série}/{matière}/`, nouvelle page d'accueil, sitemap,
redirections automatiques des anciennes adresses.

## Déploiement (3 commandes)

```sh
# 1. À la racine de votre clone du dépôt bac-s2-maths-senegal :
unzip bac-senegal-reorganisation.zip
# 2. Appliquer :
sh appliquer.sh
# 3. Vérifier puis publier :
git commit -m "Réorganisation : /série/matière/, nouvelle accueil, sitemap, redirections"
git push
```

GitHub Pages met le site à jour en 1–2 minutes. Les anciennes adresses
(`s2-maths.html`, `l1-allemand.html`…) redirigent automatiquement vers les
nouvelles — aucun lien partagé par les élèves ne casse.

## Ce qui change

| Avant | Après |
|---|---|
| 73 pages HTML à plat à la racine | `s2/maths/`, `l1/allemand/`, `techniques/steg/`… |
| Accueil : 7 cartes mélangées | Accueil : recherche + 3 familles de séries + nouveautés 2026 + index par année |
| Civilisation S1A-S2A présentée comme une série | Rangée comme matière (`s1a-s2a/`) |
| Pas de sitemap ni robots.txt | `sitemap.xml` (258 URLs) + `robots.txt` |
| Service worker cache-first (mises à jour lentes à apparaître) | Network-first pour les pages : les mises à jour sont visibles immédiatement |
| `bac-s2-maths-senegal.zip` (doublon du dépôt), icônes `_1` inutilisées | Supprimés par le script |
| Bug `fitF is not defined` (iframe des annales jamais redimensionnée) | Corrigé sur `s1/maths/` et `s2/maths/` |

## Ce qui ne change pas

- Toutes les données (PDF, images) restent à leur place : aucun des 3 400
  fichiers de sujets/corrigés ne bouge.
- `sujets.html` et `sujet.html` (visionneuses d'annales) restent à la racine ;
  seuls leurs liens internes sont mis à jour.
- Les fiches (`fiches/…`) ne bougent pas ; leurs liens vers les pages déplacées
  sont mis à jour (40 fichiers concernés).

## Vérifications effectuées

- 1 473 références internes contrôlées automatiquement : aucun lien cassé.
- Tests navigateur : accueil (recherche, filtres, thème sombre), hubs de séries,
  pages matières déplacées, redirections des anciennes URLs, mobile 375 px.

## Retour arrière

`git revert HEAD && git push` restaure l'ancienne version intégralement.

## Suite possible (non incluse)

- Appliquer la nouvelle charte graphique aux pages intérieures (elles gardent
  pour l'instant l'ancien style bleu).
- Pages `/annees/2024/`… listant toutes les matières d'une session.
- Fusionner les dossiers `histoire/` et `histoire-geographie/`.
- Il n'existe pas de page `l2/philosophie/` : à créer si les sujets existent.
