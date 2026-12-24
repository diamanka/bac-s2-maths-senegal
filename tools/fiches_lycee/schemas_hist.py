# -*- coding: utf-8 -*-
"""Schémas (SVG) des fiches d'histoire de Première : frises, chaînes de causes, règles. Simplifiés."""
from .modele import svg_open, fig, txt
from .schemas import _arr, _ln

def frise(titre, evts):
    # Frise verticale : une ligne par événement, pour éviter tout chevauchement sur téléphone.
    n = len(evts); W = 620; rowh = 62; top = 74; H = top + rowh * n + 14
    s = svg_open(W, H, titre, fs=20)
    s += txt(W / 2, 34, titre, col="#1d2540", bold=True)
    x0 = 190
    s += _ln(x0, top, x0, top + rowh * (n - 1) + 10, "#1d2540", 3)
    for i, (date, lab) in enumerate(evts):
        y = top + i * rowh + 10
        s += f'<circle cx="{x0}" cy="{y}" r="7" fill="#c0392b"/>'
        s += txt(x0 - 22, y + 7, date, anchor="end", bold=True)
        s += txt(x0 + 22, y + 7, lab, col="#1d2540", anchor="start", bold=False)
    return s

def chaine(titre, etapes):
    # Chaîne verticale : une boîte par étape, flèches entre les étapes.
    n = len(etapes); W = 620; bh = 52; gap = 30; top = 64
    H = top + n * bh + (n - 1) * gap + 16
    s = svg_open(W, H, titre, fs=20)
    s += txt(W / 2, 34, titre, col="#1d2540", bold=True)
    for i, e in enumerate(etapes):
        y = top + i * (bh + gap)
        s += f'<rect x="90" y="{y}" width="440" height="{bh}" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
        s += txt(W / 2, y + bh / 2 + 7, e, bold=True)
        if i < n - 1:
            s += _arr(W / 2, y + bh + 4, W / 2, y + bh + gap - 4, "#c0392b", 3)
    return s

def regles(titre, items):
    W = 620; H = 60 + 46 * len(items)
    s = svg_open(W, H, titre, fs=20)
    y = 50
    for it in items:
        s += f'<rect x="30" y="{y}" width="{W-60}" height="36" rx="8" fill="#eaf2f8" stroke="#1d2540"/>'
        s += txt(W / 2, y + 24, it, bold=False)
        y += 46
    s += txt(W / 2, 28, titre, col="#1d2540", bold=True)
    return s

def ajouter(chap, svg, legende, sec=0):
    t, h = chap["sections"][sec]
    chap["sections"][sec] = (t, fig(svg, legende) + h)
