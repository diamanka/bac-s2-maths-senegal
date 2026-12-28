#!/usr/bin/env python3
"""Onglet « Statistiques » des pages de matière (demande d'Ousmane, 28/12/2026).

Données : tools/statistiques/<série>-<matière>.txt, une ligne par sujet, classées en LISANT chaque sujet.
Deux façons d'écrire l'onglet :
  - @page : bloc entre « // Début statistiques » et « // Fin statistiques » (page déjà dotée de l'onglet : S2 maths).
    Lancer ce script puis publier.
  - @cible : pages complétées à la publication par appliquer(), appelée à la fin de tools/synchroniser-annales.py ;
    rien à modifier dans ces pages (l'onglet est ajouté par statistiques-ui.js).
Tous les chemins des fichiers .txt partent de la racine du site.
"""
import hashlib, json, re
from html import escape
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GROUPES = [('1', '1er groupe', '1'), ('2', '2e groupe', '2'), ('r', 'Remplacement', '34'), ('all', 'Tous les sujets', '12345')]
SUFFIXE = {'1': '', '2': ' · 2e', '3': ' · R', '4': ' · R2', '5': ' · NP'}


def lire(fichier):
    d = dict(sections=[], liens={}, sujets=[], mot='chapitres', nom=fichier.name)
    for ligne in fichier.read_text(encoding='utf-8').splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith('#'):
            continue
        if ligne.startswith('@'):
            cle, reste = ligne[1:].split(' ', 1)
            if cle == 'section':  # titre | libellé de la 1re colonne | groupes concernés | principal
                x = [v.strip() for v in reste.split('|')] + ['', '']
                d['sections'].append(dict(titre=x[0], col=x[1], groupes=x[2].replace(' ', '') or '12345', principal=x[3] == 'principal', lignes=[]))
            elif cle == 'chapitre':  # CODE | nom | abrégé | fiche
                d['sections'][-1]['lignes'].append(([x.strip() for x in reste.split('|')] + ['', ''])[:4])
            elif cle == 'lien':
                y, g, u = reste.split()
                d['liens'][y, g] = u
            else:
                d['sujets_url' if cle == 'sujets' else cle] = reste
            continue
        tete, corps, *url = [x.strip() for x in ligne.split('|')]
        y, g = tete.split()
        principaux, presents = set(), set()
        if ';' in corps or ':' in corps or '+' in corps or not url:
            for ex in corps.split(';'):
                a, _, b = ex.partition(':')
                p = {x.strip() for x in a.split('+') if x.strip()}
                principaux |= p
                presents |= p | set(b.split())
        else:
            presents = set(corps.split())
        d['sujets'].append(dict(y=int(y), g=g[0], v=g[1:], p=principaux, t=presents, u=url[0] if url else ''))
    codes = [c[0] for s in d['sections'] for c in s['lignes']]
    assert len(codes) == len(set(codes)), ('code en double', d['nom'])
    vus = set()
    for s in d['sujets']:
        assert s['t'] <= set(codes), ('code inconnu', d['nom'], s)
        assert (s['y'], s['g'], s['v']) not in vus, ('sujet en double', d['nom'], s)
        vus.add((s['y'], s['g'], s['v']))
        s['u'] = s['u'] or d['liens'].get((str(s['y']), s['g'])) or d['sujets_url'].format(y=s['y'], g=s['g'])
    return d


def pc(n, t):
    return f'{round(100 * n / t)} %' if t else '–'


def tableau(sec, sujets):
    fin = max(s['y'] for s in sujets)
    recents = [s for s in sujets if s['y'] > fin - 10]
    rangs = []
    for c in sec['lignes']:
        avec = [s for s in sujets if c[0] in s['t']]
        rangs.append((len(avec), sum(c[0] in s['t'] for s in recents),
                      sum(c[0] in s['p'] for s in sujets), max((s['y'] for s in avec), default=None), c))
    if not sec['principal']:  # un thème absent de ce groupe n'est pas affiché
        rangs = [r for r in rangs if r[0]]
    rangs.sort(key=lambda r: (-r[0], -r[1]))
    h = (f'<h3>{escape(sec["titre"])}</h3><div class="st-cadre"><table class="st-t"><thead><tr><th scope="col">'
         f'{escape(sec["col"])}</th><th scope="col">Sujets</th><th scope="col">%</th>'
         f'<th scope="col">{fin - 9}–{fin}</th><th scope="col">Dernier</th></tr></thead><tbody>')
    for n, r, p, der, c in rangs:
        nom = escape(c[1])
        if c[3]:
            nom = f'<a href="§{escape(c[3])}">{nom}</a>'
        if sec['principal']:
            nom += '<small>' + (f'Exercice à part entière : {p} fois' if p else 'Toujours à l’intérieur d’un autre exercice') + '</small>'
        h += (f'<tr><th scope="row">{nom}<i class="st-b"><i style="width:{round(100 * n / len(sujets))}%"></i></i></th>'
              f'<td>{n}/{len(sujets)}</td><td><b>{pc(n, len(sujets))}</b></td><td>{pc(r, len(recents))}</td><td>{der or "–"}</td></tr>')
    return h + '</tbody></table></div>'


def grille(sec, sujets, groupe, plusieurs, remplacement='remplacement', suffixe=True):
    legende = ('<b>●</b> exercice ou problème sur ce chapitre · <b>○</b> seulement quelques questions.' if sec['principal'] else '<b>●</b> présent dans le sujet.')
    nom = 'Voir le détail année par année' + (' : ' + escape(sec['titre'].split(' : ')[0].replace('Les chapitres de ', '').replace(' qui tombent le plus', '')) if plusieurs else '')
    h = (f'<details class="st-d"><summary>{nom}</summary><p class="hint">{legende} Touchez une année pour ouvrir le sujet.</p>'
         '<div class="st-cadre" tabindex="0"><table class="st-g"><thead><tr><th scope="col">Année</th>'
         + ''.join(f'<th scope="col"><abbr title="{escape(c[1])}">{escape(c[2])}</abbr></th>' for c in sec['lignes']) + '</tr></thead><tbody>')
    for s in sorted(sujets, key=lambda s: (-s['y'], s['g'], s['v'])):
        an = str(s['y']) + (SUFFIXE[s['g']] if groupe in ('r', 'all') and suffixe else '') + (' bis' if s['v'].strip('t') else '')
        h += f'<tr><th scope="row"><a href="§{escape(s["u"])}">{an}</a></th>'
        for c in sec['lignes']:
            m, t = ('', 'absent') if c[0] not in s['t'] else ('●', 'présent') if not sec['principal'] or c[0] in s['p'] else ('○', 'quelques questions')
            h += f'<td aria-label="{t}">{m}</td>'
        h += '</tr>'
    h += '</tbody></table></div>'
    if groupe in ('r', 'all') and suffixe:
        non_precise = ' · NP : groupe non précisé' if any(s['g'] == '5' for s in sujets) else ''
        h += f'<p class="hint">2e : 2e groupe · R : {remplacement}, 1er groupe · R2 : {remplacement}, 2e groupe{non_precise}.</p>'
    return h + '</details>'


def panneau(d, cle, codes, visible):
    sujets = [s for s in d['sujets'] if s['g'] in codes]
    a, b = min(s['y'] for s in sujets), max(s['y'] for s in sujets)
    h = f'<div class="st-p" data-st="{cle}"' + ('' if visible else ' hidden') + f'><p class="hint">{len(sujets)} sujets étudiés, de {a} à {b}.</p>'
    detail, faits = '', []
    for sec in d['sections']:
        ici = [s for s in sujets if s['g'] in sec['groupes']]
        if d.get('separe'):  # @separe oui : deux épreuves dans un même fichier, chaque section ne compte que ses sujets
            ici = [s for s in ici if s['t'] & {c[0] for c in sec['lignes']}]
        if ici:
            h += tableau(sec, ici)
            if sec['lignes'][0][2]:
                faits.append((sec, ici))
    for sec, ici in faits:
        detail += grille(sec, ici, cle, len(faits) > 1, d.get('remplacement', 'remplacement').lower(), 'groupes' not in d)
    return h + detail + '</div>'


def bloc(d, prefixe):
    n, mot = len(d['sujets']), d['mot']
    un = mot[:-1]
    h = (f'<div class="st"><h2>Statistiques des sujets</h2><p>Quels {mot} reviennent le plus souvent au {d.get("examen", "bac")} ? '
         f'Les {n} sujets {escape(d["titre"])} publiés sur ce site ont été classés un par un.'
         f'</p>' + (f'<p class="hint">Cette épreuve est la même pour les séries {escape(d["entete"])}.</p>' if d.get('entete') else ''))
    if d.get('remarque'):
        h += f'<p class="hint">{escape(d["remarque"])}</p>'
    # Moins de 4 sujets : des pourcentages n'auraient pas de sens, ils restent comptés dans « Tous les sujets ».
    # @groupes 1=Depuis 2013;2=1992 à 2012 : noms des filtres 1er et 2e groupe quand l'examen n'a pas de groupes (CFEE).
    noms = dict(x.split('=') for x in d.get('groupes', '').split(';') if x)
    groupes = [(x[0], noms.get(x[0]) or (d.get('remplacement', x[1]) if x[0] == 'r' else x[1]), x[2]) for x in GROUPES if sum(s['g'] in x[2] for s in d['sujets']) >= 4]
    if len(groupes) > 1 and sum(s['g'] in groupes[0][2] for s in d['sujets']) == n:  # un seul groupe : « Tous les sujets » serait identique
        groupes = groupes[:1]
    h += '<div class="st-f" role="group" aria-label="Choisir les sujets"' + (' hidden' if len(groupes) == 1 else '') + '>'
    for i, (cle, nom, _) in enumerate(groupes):
        h += f'<button type="button" data-stf="{cle}" aria-pressed="{"false" if i else "true"}">{nom}</button>'
    h += '</div>' + ''.join(panneau(d, cle, codes, not i) for i, (cle, _, codes) in enumerate(groupes))
    h += (f'<div class="st-n"><b>Comment lire ces tableaux ?</b><p>Un {un} est compté dès qu’au moins une question du sujet porte dessus. '
          f'Un sujet contient souvent plusieurs {mot} : le total peut donc dépasser 100 %. « Dernier » donne la dernière année où il est tombé.</p>'
          f'<p><b>Ce sont des tendances, pas une prédiction.</b> {"L’épreuve" if d.get("examen") else "L’Office du Bac"} peut toujours surprendre : un {un} rare peut tomber cette année. '
          'Utilisez ces chiffres pour organiser vos révisions, mais travaillez tout le programme.</p>'
          '<p>Classement réalisé avec l’aide de l’IA. Une erreur ? Signalez-la depuis la page Contact.</p></div></div>')
    return h.replace('§', prefixe)


def donnees():
    return [lire(f) for f in sorted((RACINE / 'tools/statistiques').glob('*.txt'))]


def appliquer(racine='.'):
    """Ajoute l'onglet aux pages @cible. Sans effet si on relance (repères remplacés)."""
    racine, n = Path(racine), 0
    v = {f: hashlib.md5((racine / f).read_bytes()).hexdigest()[:8] for f in ('statistiques-ui.css', 'statistiques-ui.js')}
    for d in donnees():
        for cible in d.get('cible', '').split():
            page = racine / cible
            if not page.exists():
                print('Statistiques : page absente', cible)
                continue
            p = '../' * cible.count('/')
            code = (f'<!-- Début statistiques --><link rel="stylesheet" href="{p}statistiques-ui.css?v={v["statistiques-ui.css"]}">'
                    f'<template id="st-source">{bloc(d, p)}</template>'
                    f'<script defer src="{p}statistiques-ui.js?v={v["statistiques-ui.js"]}"></script><!-- Fin statistiques -->')
            s = page.read_text(encoding='utf-8')
            s = re.sub(r'<!-- Début statistiques -->.*?<!-- Fin statistiques -->', '', s, flags=re.S)
            i = s.rfind('</body>')
            assert i > 0, cible
            page.write_text(s[:i] + code + s[i:], encoding='utf-8')
            n += 1
    return n


def main():
    for d in donnees():
        if 'page' not in d:
            print(f'{d["nom"]} : {len(d["sujets"])} sujets, posés à la publication')
            continue
        page = RACINE / d['page']
        s = page.read_text(encoding='utf-8')
        code = '  // Début statistiques\n  h+=' + json.dumps(bloc(d, '../' * d['page'].count('/')), ensure_ascii=False).replace('</', '<\\/') + ';\n  // Fin statistiques\n'
        s, k = re.subn(r'  // Début statistiques\n.*?  // Fin statistiques\n', lambda _: code, s, count=1, flags=re.S)
        assert k == 1, f'Repères « Début/Fin statistiques » absents de {d["page"]}'
        page.write_text(s, encoding='utf-8')
        print(f'{d["nom"]} : {len(d["sujets"])} sujets -> {d["page"]}')


if __name__ == '__main__':
    main()
