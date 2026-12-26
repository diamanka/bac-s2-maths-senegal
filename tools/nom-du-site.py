#!/usr/bin/env python3
"""Nom affiché du site : « Annales du Sénégal » (demande d'Ousmane, 26/12/2026).

Les sources gardent l'ancien nom, car des transcriptions et des articles sont contrôlés
par empreinte. Le nom est changé dans la copie publiée, à la fin de synchroniser-annales.py
(GitHub Actions seulement). Usage local : python3 tools/nom-du-site.py DOSSIER
"""
import re
import sys
from pathlib import Path

ANCIEN = re.compile(r'Annales (?:du )?Bac Sénégal')
NOUVEAU = 'Annales du Sénégal'


def appliquer(racine):
    n = 0
    for p in Path(racine).rglob('*'):
        if p.suffix not in ('.html', '.js', '.json') or not p.is_file() or {'.git', 'tools', 'node_modules'} & set(p.parts):
            continue
        t = p.read_bytes()
        if b'Bac S\xc3\xa9n\xc3\xa9gal' not in t:
            continue
        neuf = ANCIEN.sub(NOUVEAU, t.decode('utf-8')).encode('utf-8')
        if neuf != t:
            p.write_bytes(neuf)
            n += 1
    return n


if __name__ == '__main__':
    print(appliquer(sys.argv[1] if len(sys.argv) > 1 else '.'), 'fichiers : nom du site mis à jour')
