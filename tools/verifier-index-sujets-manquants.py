#!/usr/bin/env python3
"""Vérifie les compteurs du suivi des sujets, sans modifier les cases ni les liens.

Usage : python tools/verifier-index-sujets-manquants.py [--corriger] [chemin]
La table des quatre séries fait foi pour le calcul, pas les coches personnelles.
"""
from pathlib import Path
import argparse
import re

SERIES = {'s1': 'S1', 's2': 'S2', 'l1': "L'1", 'l2': 'L2'}


def pct(present, total):
    return f'{100 * present / total:.1f}'.replace('.', ',') + ' %'


def inspect(source):
    totals = {}
    keys = set()
    for code, section in re.findall(r'<section data-serie="([^"]+)">(.*?)</section>', source, re.S):
        if code not in SERIES or code in totals:
            raise ValueError(f'Série inattendue ou répétée : {code}')
        present = total = 0
        for row in re.findall(r'<tr>(.*?)</tr>', section, re.S):
            count = re.search(r'<td>(\d+)/(\d+)</td>', row)
            if not count:
                if '<td>' in row:
                    raise ValueError(f'Compteur de matière absent : {code}')
                continue
            got, expected = map(int, count.groups())
            rowkeys = re.findall(r'data-k="([^"]+)"', row)
            if not 0 <= got <= expected or len(rowkeys) != expected - got:
                raise ValueError(f'Cases et compteurs incompatibles : {code}, {row[:100]}')
            for key in rowkeys:
                if key in keys or not key.startswith(code + '|'):
                    raise ValueError(f'Clé répétée ou mauvaise série : {key}')
                keys.add(key)
            present += got
            total += expected
        if total == 0:
            raise ValueError(f'Catalogue vide : {code}')
        totals[code] = (present, total)
    if set(totals) != set(SERIES):
        raise ValueError('Il faut les quatre séries prioritaires.')
    return totals, len(keys)


def replace_once(source, pattern, replacement):
    result, count = re.subn(pattern, lambda _: replacement, source)
    if count != 1:
        raise ValueError(f'Champ récapitulatif introuvable ou répété : {pattern}')
    return result


def corrected(source):
    totals, missing = inspect(source)
    present = sum(p for p, _ in totals.values())
    total = sum(t for _, t in totals.values())
    assert present + missing == total
    parts = [f'{SERIES[s]} ({p}/{t}, {pct(p,t)})' for s in SERIES for p,t in [totals[s]]]
    note = 'Décompte limité aux séries prioritaires ' + ', '.join(parts[:-1]) + ' et ' + parts[-1] + '. Les autres séries'
    for pattern, result in [
        (r'<b>\d+</b>combinaisons attendues', f'<b>{total}</b>combinaisons attendues'),
        (r'<b>\d+</b>avec sujet de 1er groupe', f'<b>{present}</b>avec sujet de 1er groupe'),
        (r'<b id="reste">\d+</b>sujets de 1er groupe manquants', f'<b id="reste">{missing}</b>sujets de 1er groupe manquants'),
        (r'<b>[\d,]+ %</b>couverture 1er groupe', f'<b>{pct(present,total)}</b>couverture 1er groupe'),
        (r'Décompte limité aux séries prioritaires .*?\. Les autres séries', note),
        (r'<strong id="reste-local" aria-live="polite">\d+</strong>', f'<strong id="reste-local" aria-live="polite">{missing}</strong>'),
    ]:
        source = replace_once(source, pattern, result)
    return source, totals, (present,total,missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chemin', nargs='?', default='corrections/Index-sujets-manquants.html', type=Path)
    parser.add_argument('--corriger', action='store_true', help='Mettre à jour uniquement les nombres récapitulatifs.')
    args = parser.parse_args()
    original = args.chemin.read_text(encoding='utf-8')
    updated, totals, (present,total,missing) = corrected(original)
    print(' ; '.join(f'{SERIES[k]} : {p}/{t} ({pct(p,t)})' for k,(p,t) in totals.items()))
    print(f'Total : {present}/{total} ({pct(present,total)}), {missing} manquantes.')
    if original != updated:
        if not args.corriger:
            print('Incohérence dans le récapitulatif ; lancer avec --corriger après contrôle des lignes.')
            return 1
        args.chemin.write_text(updated, encoding='utf-8')
        print('Récapitulatif corrigé : lignes, cases et liens préservés.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
