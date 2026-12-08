#!/bin/sh
# Applique la réorganisation — à exécuter à la racine du dépôt cloné.
set -e
cd "$(dirname "$0")"
cp -R overlay/. .
git rm -q --cached bac-s2-maths-senegal.zip icon-192_1.png icon-512_1.png 2>/dev/null || true
rm -f bac-s2-maths-senegal.zip icon-192_1.png icon-512_1.png
git add -A
echo "== Fichiers modifiés (aperçu) =="
git status --short | head -40
echo
echo "Vérifiez, puis : git commit -m \"Réorganisation\" && git push"
