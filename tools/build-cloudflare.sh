#!/usr/bin/env bash
# Cloudflare Pages: build indépendant, aucun fichier source/PDF modifié dans Git.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
if ! command -v pdftotext >/dev/null 2>&1; then
  # Pages peut ne pas fournir Poppler. Extraire les paquets Ubuntu dans un répertoire temporaire, sans sudo.
  mkdir -p "$tmp/debs" "$tmp/poppler"
  (cd "$tmp/debs"; apt-get download poppler-utils libpoppler118; for pkg in *.deb; do dpkg-deb -x "$pkg" "$tmp/poppler"; done)
  export PATH="$tmp/poppler/usr/bin:$PATH"
  export LD_LIBRARY_PATH="$tmp/poppler/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}"
fi
pdftotext -v
python3 -m venv "$tmp/venv"
source "$tmp/venv/bin/activate"
python -m pip install --disable-pip-version-check numpy pillow
python tools/scans-lecture.py
python tools/rattacher-cfee-college.py
python tools/synchroniser-annales.py
base64 -d assets/og-partage.png.b64 > assets/og-partage.png
python - <<'PY'
from pathlib import Path
import shutil
root = Path.cwd()
out = root / '_site'
out.mkdir(exist_ok=True)
for p in root.iterdir():
    if p.name in {'.git', '.github', '_site'}:
        continue
    dest = out / p.name
    if p.is_dir():
        shutil.copytree(p, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    elif p.is_file():
        shutil.copy2(p,dest)
(out/'.nojekyll').touch()
# En préproduction, les liens relatifs et la recherche restent propres à Cloudflare.
# Le site GitHub et ses liens ne changent pas.
js=out/'accueil-prototype.js'
c=js.read_text(encoding='utf-8')
old='var preview = !/diamanka\\.github\\.io$/i.test(location.hostname);'
assert old in c, 'Adapter la règle de prévisualisation après changement de l’accueil'
c=c.replace(old,'var preview = false;')
c=c.replace('var LIVE = "https://diamanka.github.io/bac-s2-maths-senegal/";','var LIVE = location.origin + "/";')
js.write_text(c,encoding='utf-8')
# Faux chemins : ne pas servir l’accueil à la place d'un PDF manquant.
if not (out/'404.html').exists():
    (out/'404.html').write_text('<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page non trouvée</title><h1>Page non trouvée</h1><p><a href="/">Retour à Annales du Sénégal</a></p></html>',encoding='utf-8')
# La copie de test ne doit pas être référencée. Relier le domaine seulement après QA.
headers=out/'_headers'
existing=headers.read_text(encoding='utf-8') if headers.exists() else ''
headers.write_text(existing.rstrip()+'\n/*\n  X-Robots-Tag: noindex, nofollow\n',encoding='utf-8')
files=[p for p in out.rglob('*') if p.is_file()]
big=[str(p.relative_to(out)) for p in files if p.stat().st_size>25*1024*1024]
print(f"Paquet Pages : {len(files)} fichiers ; {sum(p.stat().st_size for p in files):,} octets")
assert len(files)<=20000, 'Limite de fichiers Pages Free ; stocker les PDF séparément avant de déployer'
assert not big, f'Fichiers supérieurs à 25 Mio : {big}'
assert (out/'college/cfee/annales/index.html').is_file(), 'Catalogue CFEE généré absent'
assert (out/'index.html').is_file()
PY
