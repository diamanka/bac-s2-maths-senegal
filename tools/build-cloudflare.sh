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
python tools/injecter-jsonld.py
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
# URL publique et métadonnées uniquement dans la copie Cloudflare.
# Le dépôt, les fichiers de référence et le site GitHub Pages restent intacts.
import re
from hashlib import sha256
# Forcer l'actualisation du catalogue malgré le cache HTTP des navigateurs.
annales_rev = sha256((out/'annales-ui.js').read_bytes()).hexdigest()[:12]
legacy = 'https://diamanka.github.io/bac-s2-maths-senegal/'
public = 'https://annalesdusenegal.com/'
url_re = re.compile(re.escape(legacy) + r'[^"\'<>\s]*')
def public_url(match):
    tail = match.group(0)[len(legacy):]
    path, sep, suffix = tail.partition('?')
    if not sep:
        path, sep, suffix = path.partition('#')
    if path == 'index.html':
        path = ''
    elif path.endswith('/index.html'):
        path = path[:-len('index.html')]
    elif path.endswith('.html'):
        path = path[:-5]
    return public + path + sep + suffix

def metadata_tag(match):
    tag = match.group(0)
    if re.search(r'\brel\s*=\s*["\']canonical["\']|\b(?:property|name)\s*=\s*["\'](?:og:|twitter:)', tag, re.I):
        return url_re.sub(public_url, tag)
    # Les liens propres au site restent sur l'hôte courant, y compris en aperçu.
    tag = re.sub(r'(\b(?:href|src)\s*=\s*["\'])' + re.escape(legacy), r'\1/', tag, flags=re.I)
    if re.match(r'<script\b', tag, re.I):
        tag = re.sub(
            r'(\ssrc\s*=\s*)(["\'])((?!https?:|//)(?:[^"\'<>]*/)?annales-ui\.js)(?:\?v=[^"\'<>]*)?\2',
            lambda m: f'{m[1]}{m[2]}{m[3]}?v={annales_rev}{m[2]}', tag, flags=re.I)
    return tag

patched = 0
for page in out.rglob('*.html'):
    try:
        before = page.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        continue
    if legacy not in before and 'annales-ui.js' not in before:
        continue
    after = re.sub(r'<(?:link|meta|a|img|script|iframe|source)\b[^>]*>', metadata_tag, before, flags=re.I)
    after = re.sub(r'<script\b[^>]*\btype\s*=\s*["\']application/ld\+json["\'][^>]*>.*?</script>', lambda m: url_re.sub(public_url,m.group(0)), after, flags=re.I|re.S)
    if after != before:
        page.write_text(after,encoding='utf-8')
        patched += 1
for name in ('robots.txt', 'sitemap.xml'):
    path = out/name
    if path.is_file():
        path.write_text(url_re.sub(public_url,path.read_text(encoding='utf-8')),encoding='utf-8')
print(f'Métadonnées et liens internes adaptés : {patched} pages')
# Les hébergements de prévisualisation ne doivent pas apparaître dans les moteurs.
# Le domaine officiel, en revanche, doit rester indexable.
headers=out/'_headers'
existing=headers.read_text(encoding='utf-8') if headers.exists() else ''
headers.write_text(existing.rstrip()+'\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex, nofollow\nhttps://:version.:project.pages.dev/*\n  X-Robots-Tag: noindex, nofollow\n',encoding='utf-8')
files=[p for p in out.rglob('*') if p.is_file()]
big=[str(p.relative_to(out)) for p in files if p.stat().st_size>25*1024*1024]
print(f"Paquet Pages : {len(files)} fichiers ; {sum(p.stat().st_size for p in files):,} octets")
assert len(files)<=20000, 'Limite de fichiers Pages Free ; stocker les PDF séparément avant de déployer'
assert not big, f'Fichiers supérieurs à 25 Mio : {big}'
assert (out/'college/cfee/annales/index.html').is_file(), 'Catalogue CFEE généré absent'
assert (out/'index.html').is_file()
PY
# Filigrane de provenance, une marque par page : copie publiée uniquement, originaux intacts dans Git.
# Une panne ici ne doit pas empêcher la publication.
if python -m pip install --disable-pip-version-check 'pypdf==6.21.4'; then
  python -W ignore tools/filigrane-documents.py --root _site 2>/dev/null || echo 'Filigrane : étape interrompue, publication poursuivie'
fi
# Compléter les canoniques absentes sur les URL indexables du sitemap .com.
# Les transcriptions, PDF, redirections et fichiers de vérification restent intacts.
python3 tools/canonique-officiel.py --root _site --sitemap-only

# Les chiffres des catalogues sont calculés sur l'artefact final, pas sur le téléphone.
# Le script conserve le calcul navigateur si un catalogue ne peut pas être traité.
python3 tools/precalculer-chiffres-accueil.py --root _site
