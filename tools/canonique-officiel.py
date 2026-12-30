#!/usr/bin/env python3
"""Déclarer annalesdusenegal.com comme adresse officielle sur les copies publiées.

Les fichiers du dépôt ne changent pas (build-cloudflare.sh attend l'ancienne adresse
dans les sources). Usage : python3 tools/canonique-officiel.py --root _site
"""
import argparse, re
from pathlib import Path
from urllib.parse import quote, unquote
from xml.etree import ElementTree

ANCIEN = 'https://diamanka.github.io/bac-s2-maths-senegal/'
OFFICIEL = 'https://annalesdusenegal.com/'


def adresse(chemin):
    """Même forme d'adresse que sur Cloudflare (sans .html ni index.html)."""
    if chemin == 'index.html' or chemin.endswith('/index.html'):
        chemin = chemin[:-len('index.html')]
    elif chemin.endswith('.html'):
        chemin = chemin[:-5]
    return OFFICIEL + chemin


def remplacer(url):
    if not url.startswith(ANCIEN):
        return url
    chemin, sep, suite = url[len(ANCIEN):].partition('?')
    return adresse(chemin) + sep + suite


BALISE = re.compile(r'<(?:link|meta)\b[^>]*>', re.I)
CIBLE = re.compile(r'\brel\s*=\s*["\']canonical["\']|\bproperty\s*=\s*["\']og:url["\']', re.I)
JSONLD = re.compile(
    r'<script\b[^>]*\btype\s*=\s*["\']application/ld\+json["\'][^>]*>.*?</script>',
    re.I | re.S,
)
URL_ANCIENNE = re.compile(re.escape(ANCIEN) + r'[^"\'<>\s]*')


def adapter(html, chemin):
    canonique = False

    def balise(m):
        nonlocal canonique
        tag = m.group(0)
        if not CIBLE.search(tag):
            return tag
        if 'canonical' in tag.lower():
            canonique = True
        return URL_ANCIENNE.sub(lambda u: remplacer(u.group(0)), tag)

    html = BALISE.sub(balise, html)
    html = JSONLD.sub(lambda m: URL_ANCIENNE.sub(lambda u: remplacer(u.group(0)), m.group(0)), html)
    if not canonique and not re.search(r'<meta[^>]+noindex', html, re.I):
        lien = f'<link rel="canonical" href="{adresse(quote(chemin))}">\n'
        html, n = re.subn(r'</head>', lambda m: lien + m.group(0), html, count=1, flags=re.I)
        if not n:  # catalogues générés sans balise </head> (années, séries) : juste après le titre
            html = re.sub(r'</title>', lambda m: m.group(0) + lien.strip(), html, count=1, flags=re.I)
    return html


# Ancien nom du site (« Annales Bac Sénégal ») : corrigé partout dans la copie publiée, sans réécrire
# les milliers de pages du dépôt (demande d'Ousmane : un seul nom, « Annales du Sénégal »).
NOM_ANCIEN = r'Annales (?:du )?Bac Sénégal(?!ais)'
NOMS = (
    (re.compile(r'(?:\s*[—–|·-]\s*' + NOM_ANCIEN + r')?\. Annales du bac sénégalais : sujets et corrigés en ligne(?:, '
                + NOM_ANCIEN + r')?'),
     '. Sujets, corrigés et fiches gratuits sur Annales du Sénégal'),
    (re.compile(NOM_ANCIEN), 'Annales du Sénégal'),
)


def nommer(html):
    for motif, nom in NOMS:
        html = motif.sub(nom, html)
    return html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--sitemap-only', action='store_true',
                    help='Limiter la copie Cloudflare aux URL de son sitemap publié')
    args = ap.parse_args()
    racine = Path(args.root)
    selection = None
    if args.sitemap_only:
        selection = {unquote(loc.text) for loc in ElementTree.parse(racine / 'sitemap.xml').iter()
                     if loc.tag.rsplit('}', 1)[-1] == 'loc' and loc.text}
    modifiees = renommees = 0
    for page in racine.rglob('*.html'):
        chemin = page.relative_to(racine).as_posix()
        try:
            brut = page.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        nomme = nommer(brut)
        if nomme != brut:
            page.write_text(nomme, encoding='utf-8')
            renommees += 1
        if chemin == '404.html' or (selection is not None and adresse(chemin) not in selection):
            continue
        avant = nomme
        # Un sitemap obsolète ne doit jamais rendre canonique une redirection.
        if args.sitemap_only and re.search(r'<meta\b[^>]*\bhttp-equiv\s*=\s*["\']refresh["\']', avant, re.I):
            continue
        apres = adapter(avant, chemin)
        if apres != avant:
            page.write_text(apres, encoding='utf-8')
            modifiees += 1
    print(f'Adresse officielle déclarée : {modifiees} pages ; nom du site corrigé : {renommees} pages')


if __name__ == '__main__':
    main()
