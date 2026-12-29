#!/usr/bin/env python3
"""Sujets déposés par l'administrateur (page administration/). Demande d'Ousmane, 29/12/2026.

appliquer() est appelée à la fin de tools/synchroniser-annales.py, sur la copie de publication :
  1. écrit administration/pages.json (pages où l'on peut déposer) ;
  2. pose dans chaque page concernée les cartes décrites par depots/depots.json (affichage : depots-ui.js).
Une ligne incorrecte est ignorée avec un message : elle ne doit jamais bloquer la publication.
"""
import hashlib, json, re
from html import escape, unescape
from pathlib import Path

GROUPES = {'1': '1er groupe', '2': '2e groupe', '3': 'Remplacement, 1er groupe', '4': 'Remplacement, 2e groupe', '': ''}
SERIES = {'l1': 'L’1', 'lar': 'L-AR', 's4-s5': 'S4–S5', 't1-t2': 'T1–T2'}
FICHIER = re.compile(r'depots/fichiers/[a-z0-9][a-z0-9._-]*\.pdf')


def famille(p):
    d = p.split('/')
    if d[0] == 'college':
        if d[1] not in ('bfem', 'cfee') or d[2] in ('liens-externes', 'annales'):
            return None
        return 'BFEM (Troisième)' if d[1] == 'bfem' else 'CFEE (CM2)'
    if d[0] == 'concours':
        return 'Concours' if d[1] != 'liens-externes' else None
    s = d[1] if d[0] == 'annales-par-serie' else d[0]
    return 'Bac ' + SERIES.get(s, s.upper())


def lister(racine):
    motifs = ['college/bfem/*/index.html', 'college/cfee/*/index.html', 'annales-par-serie/*/*/index.html', 'concours/*/index.html']
    motifs += [s + '/*/index.html' for s in ('s1', 's2', 'l1', 'l2', 'la', 's1a', 's2a', 'lar')]
    pages = []
    for m in motifs:
        for f in sorted(racine.glob(m)):
            p = f.relative_to(racine).as_posix()
            s = f.read_text(encoding='utf-8')
            if '/bac-20' in p or 'ann-grid' not in s or re.search(r'http-equiv="?refresh', s, re.I):
                continue
            t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
            fam = famille(p)
            if not t or not fam:
                continue
            titre = unescape(re.sub(r'<[^>]+>', '', t[1])).strip()
            nom = re.split(r' · ' if p.startswith('college') else r' – ', titre, maxsplit=1)[-1]
            pages.append({'p': p, 'f': fam, 'n': nom})
    return pages


def valider(d, connues):
    assert re.fullmatch(r'[a-z0-9]{6,24}', d['id']), 'identifiant'
    assert isinstance(d['annee'], int) and 1960 <= d['annee'] <= 2100, 'année'
    assert d.get('groupe', '') in GROUPES, 'groupe'
    assert d['pages'] and set(d['pages']) <= connues, 'page inconnue'
    assert d.get('sujet') or d.get('corrige'), 'aucun fichier'
    for k in ('sujet', 'corrige'):
        if d.get(k):
            assert FICHIER.fullmatch(d[k]), 'nom de fichier'


def lecteur(url, nom):
    return (f'<div class="ann-reader" data-kind="pdf" data-auto><a href="{escape(url)}">{nom}</a><div class="ann-render"></div></div>')


def carte(d, page):
    p = '../' * page.count('/')
    g = d.get('groupe', '')
    if page.startswith('college/cfee/'):
        g = '1' if d['annee'] >= 2013 else '2'
        meta = d.get('titre', '')
    else:
        meta = ' · '.join(x for x in (GROUPES[g], d.get('titre', '')) if x)
    h = f'<details class="ann-card depot" data-depot="{d["id"]}" data-y="{d["annee"]}"' + (f' data-g="{g}"' if g else ' data-g="1"') + f'><summary><b>{d["annee"]}</b>'
    h += '<small class="ann-ok">Sujet</small>' if d.get('sujet') else ''
    h += '<small class="ann-ok">Corrigé</small>' if d.get('corrige') else ''
    h += (f'<small class="ann-meta">{escape(meta)}</small>' if meta else '') + '</summary><div class="ann-docs">'
    if d.get('sujet'):
        h += lecteur(p + d['sujet'], 'Sujet')
    if d.get('corrige'):
        nom = 'Corrigé officiel' if d.get('corrige_officiel') else 'Corrigé (non officiel)'
        h += f'<details class="ann-correction"><summary>Voir le corrigé</summary>{lecteur(p + d["corrige"], nom)}</details>'
    if d.get('sujet') and not d.get('entete'):
        h += '<p class="ann-note">En-tête non vérifié.</p>'
    if d.get('note'):
        h += f'<p class="ann-note">{escape(str(d["note"])[:300])}</p>'
    return h + '</div></details>'


def appliquer(racine='.'):
    racine = Path(racine)
    pages = lister(racine)
    (racine / 'administration/pages.json').write_text(json.dumps(pages, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    connues = {x['p'] for x in pages}
    try:
        depots = json.loads((racine / 'depots/depots.json').read_text(encoding='utf-8'))['depots']
    except (OSError, ValueError, KeyError, TypeError) as e:
        print('Dépôts : liste illisible, ignorée', repr(e))
        depots = []
    par_page, n = {}, 0
    for d in depots:
        try:
            valider(d, connues)
            for k in ('sujet', 'corrige'):
                assert not d.get(k) or (racine / d[k]).read_bytes()[:5] == b'%PDF-', 'PDF absent ou incorrect'
            for p in d['pages']:
                par_page.setdefault(p, []).append(carte(d, p))
            n += 1
        except (AssertionError, KeyError, TypeError, OSError) as e:
            print('Dépôt ignoré :', d.get('id') if isinstance(d, dict) else d, repr(e))
    v = hashlib.md5((racine / 'depots-ui.js').read_bytes()).hexdigest()[:8]
    for page, cartes in par_page.items():
        f, p = racine / page, '../' * page.count('/')
        s = re.sub(r'<!-- Début dépôts -->.*?<!-- Fin dépôts -->', '', f.read_text(encoding='utf-8'), flags=re.S)
        code = f'<!-- Début dépôts --><template id="depots-source">{"".join(cartes)}</template><script defer src="{p}depots-ui.js?v={v}"></script><!-- Fin dépôts -->'
        i = s.rfind('</body>')
        f.write_text(s[:i] + code + s[i:], encoding='utf-8')
    # Bouton « Signaler une erreur » sur toutes les pages qui affichent des sujets.
    v = hashlib.md5((racine / 'signaler.js').read_bytes()).hexdigest()[:8]
    for f in racine.glob('**/index.html'):
        page = f.relative_to(racine).as_posix()
        if page.startswith(('tools/', 'administration/', '_site/', '.')):
            continue
        s = f.read_text(encoding='utf-8')
        if page != 'simulation/index.html' and 'annales-ui.js' not in s or '</body>' not in s or re.search(r'http-equiv="?refresh', s, re.I):
            continue
        s = re.sub(r'<script defer src="[./]*signaler\.js[^"]*"></script>', '', s)
        i = s.rfind('</body>')
        f.write_text(s[:i] + f'<script defer src="{"../" * page.count("/")}signaler.js?v={v}"></script>' + s[i:], encoding='utf-8')
    # Adresse des fichiers de l'administration : nouvelle version dès qu'ils changent.
    a = racine / 'administration/index.html'
    s = a.read_text(encoding='utf-8')
    for nom in ('admin.js', 'admin.css'):
        s = re.sub(re.escape(nom) + r'(\?v=\w+)?"', nom + '?v=' + hashlib.md5((racine / 'administration' / nom).read_bytes()).hexdigest()[:8] + '"', s)
    a.write_text(s, encoding='utf-8')
    return n


if __name__ == '__main__':
    print(appliquer(), 'dépôts posés')
