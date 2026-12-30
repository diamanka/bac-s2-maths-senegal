#!/usr/bin/env python3
"""Déclarer annalesdusenegal.com comme adresse officielle sur les copies publiées.

Les fichiers du dépôt ne changent pas (build-cloudflare.sh attend l'ancienne adresse
dans les sources). Usage : python3 tools/canonique-officiel.py --root _site
"""
import argparse, re
from html import escape, unescape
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


# Titres montrés par les moteurs de recherche (balise <title>, description et og:title seulement : le texte
# visible des pages ne change pas). On dit l'examen ou la classe, la matière, « Sénégal » et le contenu.
CONCOURS = {
    'armee': 'Concours sous-officiers de l’armée (ENSOA)', 'cnft': 'Concours eaux et forêts et agriculture (CNFT)',
    'concours-general': 'Concours général sénégalais', 'crem': 'Concours CREM (élèves-maîtres)',
    'douanes': 'Concours des douanes', 'ecoles-militaires': 'Concours des écoles militaires (Prytanée)',
    'ena': 'Concours ENA', 'ensa': 'Concours ENSA Thiès', 'ept': 'Concours EPT Thiès (Polytechnique)',
    'esea': 'Concours ESEA (ex-ENEA)', 'esmt': 'Concours ESMT Dakar', 'esp': 'Concours ESP Dakar',
    'fastef': 'Concours FASTEF', 'gendarmerie': 'Concours de la gendarmerie',
    'greffe': 'Concours greffe et magistrature (CFJ)', 'ipsl': 'Concours IPSL Saint-Louis',
    'lsed': 'Concours du lycée d’excellence de Diourbel', 'police': 'Concours de la police',
    'sante': 'Concours infirmier et sage-femme (santé)',
}
TITRE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
SITE = re.compile(r'\s*[—–-]\s*Annales du Sénégal\s*$')


def titre_recherche(titre, chemin, html):
    """Nouveau titre et sa description, ou None si la page garde les siens."""
    if m := re.fullmatch(r'fiches/premiere-(l1|l2|s1|s2)-[^/]+/[^/]+\.html', chemin):
        serie = 'L’1' if m[1] == 'l1' else m[1].upper()
        n = re.sub(r'(Fiche leçon Première)(?: L)?(?=\s*(?:[—–-]|$))', lambda x: f'{x[1]} {serie}', titre, count=1)
        return (n, None) if n != titre else None
    base = SITE.sub('', titre)
    corriges = ' et corrigés' if re.search(r'Voir le corrigé|>\s*Corrigé', html) else ''
    if chemin == 'college/bfem/index.html':
        n = 'BFEM Sénégal : sujets et corrigés, toutes les matières'
        return n, n + '. Annales du BFEM, fiches de révision, exercices et quiz gratuits pour la Troisième.'
    if re.fullmatch(r'college/bfem/(?!liens-externes)[^/]+/index\.html', chemin) and ' · ' in base:
        n = f'BFEM {base.split(" · ", 1)[1]} Sénégal : sujets{corriges}'
        return n, n + '. Annales du BFEM classées par année et par groupe, fiches de révision et exercices.'
    if chemin == 'college/cfee/index.html':
        n = 'CFEE Sénégal et entrée en 6e : CM2'
        return n, n + '. Sujets, fiches de révision, exercices et quiz gratuits pour préparer le CFEE.'
    if chemin == 'college/cfee/annales/index.html':
        return f'CFEE Sénégal : anciens sujets{corriges}, entrée en 6e', None
    if re.fullmatch(r'college/cfee/(?!liens-externes)[^/]+/index\.html', chemin):
        if ' · ' in base:
            sujets = (f'sujets{corriges}, ' if corriges else 'sujets, ') if 'class="ann-card' in html else ''
            return f'CFEE {base.split(" · ", 1)[1]} CM2 Sénégal : {sujets}fiches et exercices', None
    if m := re.fullmatch(r'concours/([^/]+)/index\.html', chemin):
        if m[1] in CONCOURS:
            n = f'{CONCOURS[m[1]]} Sénégal : anciens sujets{corriges}'.replace('sénégalais Sénégal', 'sénégalais')
            return n, n + '. Épreuves classées par année, à consulter gratuitement.'
    m = (re.fullmatch(r'college/(?:sixieme|cinquieme|quatrieme)/[^/]+/index\.html', chemin)
         or re.fullmatch(r'lycee/(?:premiere|seconde)/[^/]+/[^/]+/index\.html', chemin))
    if m and ' — ' in base:
        matiere, classe = base.split(' — ')[:2]
        return f'{matiere} {classe.replace("L1", "L’1")} Sénégal : fiches et exercices corrigés', None
    return None


def titrer(html, chemin):
    m = TITRE.search(html)
    neuf = m and titre_recherche(unescape(m[1]).strip(), chemin, html)
    if not neuf:
        return html
    titre, desc = neuf
    if not SITE.search(titre):
        titre += ' — Annales du Sénégal'
    html = html[:m.start(1)] + escape(titre, quote=False) + html[m.end(1):]
    html = re.sub(r'(<meta\s+property="og:title"\s+content=")[^"]*', lambda x: x[1] + escape(titre), html, count=1)
    if desc:
        html = re.sub(r'(<meta\s+(?:name="description"|property="og:description")\s+content=")[^"]*',
                      lambda x: x[1] + escape(desc), html)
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
        nomme = titrer(nommer(brut), chemin)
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
