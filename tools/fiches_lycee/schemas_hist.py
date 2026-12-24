# -*- coding: utf-8 -*-
"""Schémas (SVG) des fiches d'histoire de Première : frises, chaînes de causes, règles. Simplifiés."""
from .modele import svg_open, fig, txt
from .schemas import _arr, _ln

def frise(titre, evts):
    n = len(evts); W = 620; H = 190
    s = svg_open(W, H, titre)
    s += _ln(40, 100, W - 40, 100, "#1d2540", 3)
    step = (W - 80) / max(n - 1, 1)
    for i, (date, lab) in enumerate(evts):
        x = 40 + i * step
        s += f'<circle cx="{x:.0f}" cy="100" r="6" fill="#c0392b"/>'
        up = i % 2 == 0
        y1, y2 = (70, 40) if up else (130, 165)
        s += _ln(x, y1, x, 100 - (6 if up else -6), "#5b6785", 1.5)
        s += txt(x, y2 - (0 if up else -20), date, bold=True)
        s += txt(x, y2 + (-14 if up else 14) + (0 if up else 0), lab, col="#5b6785", bold=False)
    s += txt(W / 2, 20, titre, col="#1d2540", bold=True)
    return s

def chaine(titre, etapes):
    n = len(etapes); W = 640; H = 170
    s = svg_open(W, H, titre)
    w = (W - 40 - (n - 1) * 26) / n
    x = 20
    for i, e in enumerate(etapes):
        s += f'<rect x="{x:.0f}" y="55" width="{w:.0f}" height="80" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
        s += txt(x + w / 2, 100, e, bold=True)
        if i < n - 1:
            s += _arr(x + w + 2, 95, x + w + 24, 95, "#c0392b", 3)
        x += w + 26
    s += txt(W / 2, 30, titre, col="#1d2540", bold=True)
    return s

def regles(titre, items):
    W = 620; H = 60 + 46 * len(items)
    s = svg_open(W, H, titre)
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
