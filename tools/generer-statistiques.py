#!/usr/bin/env python3
"""Onglet « Statistiques » des pages de matière (demande d'Ousmane, 28/12/2026).

Lit tools/statistiques/<serie>-<matiere>.txt et écrit le bloc entre
« // Début statistiques » et « // Fin statistiques » de la page indiquée par @page.
Pour une nouvelle matière : créer le fichier .txt en LISANT chaque sujet, ajouter
l'onglet et les deux repères dans la page, puis lancer ce script.
"""
import json, re, sys
from html import escape
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GROUPES = [('1', '1er groupe', ['1']), ('2', '2e groupe', ['2']),
           ('r', 'Remplacement', ['3', '4']), ('all', 'Tous les sujets', ['1', '2', '3', '4'])]


def lire(fichier):
    d = dict(chapitres=[], notions=[], liens={}, sujets=[])
    for ligne in fichier.read_text(encoding='utf-8').splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith('#'):
            continue
        if ligne.startswith('@'):
            cle, reste = ligne[1:].split(' ', 1)
            if cle in ('chapitre', 'notion'):
                d[cle + 's'].append([x.strip() for x in reste.split('|')])
            elif cle == 'lien':
                y, g, u = reste.split()
                d['liens'][y, g] = u
            else:
                d['sujets_url' if cle == 'sujets' else cle] = reste
            continue
        tete, corps = ligne.split('|')
        y, g = tete.split()
        principaux, presents = set(), set()
        for ex in corps.split(';'):
            a, _, b = ex.partition(':')
            p = {x.strip() for x in a.split('+') if x.strip()}
            principaux |= p
            presents |= p | set(b.split())
        d['sujets'].append(dict(y=int(y), g=g, p=principaux, t=presents))
    codes = {c[0] for c in d['chapitres'] + d['notions']}
    chap = {c[0] for c in d['chapitres']}
    vus = set()
    for s in d['sujets']:
        assert s['t'] <= codes, ('code inconnu', s)
        assert s['p'] <= chap, ('une notion ne peut pas être principale', s)
        assert (s['y'], s['g']) not in vus, ('sujet en double', s)
        vus.add((s['y'], s['g']))
    return d


def pc(n, t):
    return f'{round(100 * n / t)} %' if t else '–'


def tableau(d, sujets, lignes, titre, chapitres):
    fin = max(s['y'] for s in sujets)
    recents = [s for s in sujets if s['y'] > fin - 10]
    rangs = []
    for c in lignes:
        avec = [s for s in sujets if c[0] in s['t']]
        rangs.append((len(avec), sum(c[0] in s['t'] for s in recents),
                      sum(c[0] in s['p'] for s in sujets), max((s['y'] for s in avec), default=None), c))
    rangs.sort(key=lambda r: (-r[0], -r[1]))
    h = (f'<h3>{titre}</h3><div class="st-cadre"><table class="st-t"><thead><tr><th scope="col">'
         f'{"Chapitre" if chapitres else "Notion"}</th><th scope="col">Sujets</th><th scope="col">%</th>'
         f'<th scope="col">{fin - 9}–{fin}</th><th scope="col">Dernier</th></tr></thead><tbody>')
    for n, r, p, der, c in rangs:
        nom = escape(c[1])
        if chapitres:
            nom = f'<a href="{c[3]}">{nom}</a><small>' + (f'Exercice à part entière : {p} fois' if p else 'Toujours à l’intérieur d’un autre exercice') + '</small>'
        h += (f'<tr><th scope="row">{nom}<i class="st-b"><i style="width:{round(100 * n / len(sujets))}%"></i></i></th>'
              f'<td>{n}/{len(sujets)}</td><td><b>{pc(n, len(sujets))}</b></td><td>{pc(r, len(recents))}</td><td>{der or "–"}</td></tr>')
    return h + '</tbody></table></div>', rangs


def grille(d, sujets, groupe):
    h = ('<details class="st-d"><summary>Voir le détail année par année</summary>'
         '<p class="hint"><b>●</b> exercice ou problème sur ce chapitre · <b>○</b> seulement quelques questions. Touchez une année pour ouvrir le sujet.</p>'
         '<div class="st-cadre"><table class="st-g"><thead><tr><th scope="col">Année</th>'
         + ''.join(f'<th scope="col"><abbr title="{escape(c[1])}">{escape(c[2])}</abbr></th>' for c in d['chapitres']) + '</tr></thead><tbody>')
    suffixe = {'1': '', '2': ' · 2e', '3': ' · R', '4': ' · R2'}
    for s in sorted(sujets, key=lambda s: (-s['y'], s['g'])):
        u = d['liens'].get((str(s['y']), s['g'])) or d['sujets_url'].format(y=s['y'], g=s['g'])
        nom = str(s['y']) + (suffixe[s['g']] if groupe in ('r', 'all') else '')
        h += f'<tr><th scope="row"><a href="{escape(u)}">{nom}</a></th>'
        for c in d['chapitres']:
            m, t = ('●', 'exercice') if c[0] in s['p'] else ('○', 'quelques questions') if c[0] in s['t'] else ('', 'absent')
            h += f'<td aria-label="{t}">{m}</td>'
        h += '</tr>'
    h += '</tbody></table></div>'
    if groupe in ('r', 'all'):
        h += '<p class="hint">2e : 2e groupe · R : remplacement, 1er groupe · R2 : remplacement, 2e groupe.</p>'
    return h + '</details>'


def panneau(d, cle, codes):
    sujets = [s for s in d['sujets'] if s['g'] in codes]
    a, b = min(s['y'] for s in sujets), max(s['y'] for s in sujets)
    h = f'<div class="st-p" data-st="{cle}"' + ('' if cle == '1' else ' hidden') + '>'
    h += f'<p class="hint">{len(sujets)} sujets étudiés, de {a} à {b}.</p>'
    t1, _ = tableau(d, sujets, d['chapitres'], 'Les chapitres qui tombent le plus', True)
    t2, _ = tableau(d, sujets, d['notions'], 'Les notions à l’intérieur des chapitres', False)
    return h + t1 + t2 + grille(d, sujets, cle) + '</div>'


def bloc(d):
    n = len(d['sujets'])
    h = (f'<div class="st"><h2>Statistiques des sujets</h2><p>Quels chapitres reviennent le plus souvent au bac ? '
         f'Les {n} sujets de {escape(d["titre"])} publiés sur ce site ont été classés un par un.</p>'
         '<div class="st-f" role="group" aria-label="Choisir les sujets">')
    for cle, nom, _ in GROUPES:
        h += (f'<button type="button" data-stf="{cle}" aria-pressed="{"true" if cle == "1" else "false"}">{nom}</button>')
    h += '</div>' + ''.join(panneau(d, cle, codes) for cle, _, codes in GROUPES)
    h += ('<div class="st-n"><b>Comment lire ces tableaux ?</b><p>Un chapitre est compté dès qu’au moins une question du sujet porte dessus. '
          'Un sujet contient plusieurs chapitres : le total dépasse donc 100 %. « Dernier » donne la dernière année où il est tombé.</p>'
          '<p><b>Ce sont des tendances, pas une prédiction.</b> L’Office du Bac peut toujours surprendre : un chapitre rare peut tomber cette année. '
          'Utilisez ces chiffres pour organiser vos révisions, mais travaillez tout le programme.</p>'
          '<p>Classement réalisé avec l’aide de l’IA. Une erreur ? Signalez-la depuis la page Contact.</p></div></div>')
    return h


def main():
    fichiers = sorted((RACINE / 'tools/statistiques').glob('*.txt'))
    for f in fichiers:
        d = lire(f)
        page = RACINE / d['page']
        s = page.read_text(encoding='utf-8')
        code = '  // Début statistiques\n  h+=' + json.dumps(bloc(d), ensure_ascii=False).replace('</', '<\\/') + ';\n  // Fin statistiques\n'
        s, k = re.subn(r'  // Début statistiques\n.*?  // Fin statistiques\n', lambda _: code, s, count=1, flags=re.S)
        assert k == 1, f'Repères « Début/Fin statistiques » absents de {d["page"]}'
        page.write_text(s, encoding='utf-8')
        print(f'{f.name} : {len(d["sujets"])} sujets -> {d["page"]}')


if __name__ == '__main__':
    main()
