#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe de présentation KaTeX sur des fiches HTML statiques (contenu inchangé) :
fractions à barre horizontale, radicaux couvrants, indices réels. Idempotent.
Usage : python3 tools/mathifier-fiches.py fiches/s1/*.html fiches/s2/*.html"""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mathifier
from mathifier import mathify_html
if '--physique' in sys.argv:
    mathifier.UNITS = True
    sys.argv.remove('--physique')
CSS = '.katex{font-size:1.06em}.katex-display{margin:.6em 0;overflow-x:auto;overflow-y:hidden}'
n = 0
for f in sys.argv[1:]:
    p = pathlib.Path(f)
    t = p.read_text(encoding='utf-8')
    new = mathify_html(t)
    depth = len(p.parts) - 1
    tag = '<script src="' + '../' * depth + 'fiches-math.js?v=3"></script>'
    has_loader = 'katex' in new
    if 'fiches-math.js' not in new and not has_loader and '\\(' in new:
        new = new.replace('</body>', tag + '</body>', 1)
        if '.katex{' not in new:
            new = new.replace('</style></head>', CSS + '</style></head>', 1)
    if new != t:
        p.write_text(new, encoding='utf-8'); n += 1
        print('converti', f, new.count('\\('), 'formules')
print(n, 'fichiers modifiés')
