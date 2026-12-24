# -*- coding: utf-8 -*-
"""Schémas (SVG) des fiches de géographie de Première : simplifiés, non à l'échelle sauf indication."""
from .modele import svg_open, fig, txt, pt
from .schemas import _arr, _ln

def transition():
    s = svg_open(600, 350, "Transition démographique en quatre phases", fs=20)
    s += _ln(60, 270, 560, 270, "#1d2540", 2) + _ln(60, 40, 60, 270, "#1d2540", 2)
    for x in (60, 200, 330, 440, 560):
        s += _ln(x, 40, x, 270, "#aab7b8", 1)
    s += '<polyline points="60,120 200,118 330,100 440,150 560,160" fill="none" stroke="#c0392b" stroke-width="3"/>'  # natalité
    s += '<polyline points="60,200 200,180 330,140 440,118 560,120" fill="none" stroke="#2e86c1" stroke-width="3"/>'  # mortalité
    s += txt(130, 292, "Phase 1", bold=False) + txt(265, 292, "Phase 2", bold=False)
    s += txt(385, 292, "Phase 3", bold=False) + txt(500, 292, "Phase 4", bold=False)
    s += txt(300, 320, "1 pré-transition · 2 début · 3 transition · 4 fin", col="#5b6785", bold=False)
    s += txt(300, 28, "Rouge : natalité · Bleu : mortalité", bold=False)
    return s

def pyramide():
    s = svg_open(600, 360, "Pyramide des âges de type progressif", fs=20)
    classes = [("0-14", 46), ("15-29", 38), ("30-44", 28), ("45-59", 18), ("60+", 10)]
    y = 46
    for lab, v in reversed(classes):
        w = v * 4
        s += f'<rect x="{300 - w}" y="{y}" width="{w}" height="46" fill="#2e86c1"/>'
        s += f'<rect x="300" y="{y}" width="{w}" height="46" fill="#c0392b"/>'
        s += txt(300, y + 30, lab, col="#fff", bold=False)
        y += 52
    s += txt(150, 330, "Hommes", bold=True) + txt(450, 330, "Femmes", bold=True)
    s += txt(300, 28, "Pyramide progressive", bold=True)
    s += txt(300, 352, "Base large : forte natalité", col="#5b6785", bold=False)
    return s

def integration():
    # Vertical, comme les chaînes d'histoire, pour que le texte ne déborde jamais.
    s = svg_open(600, 360, "Les niveaux d'intégration économique", fs=20)
    s += txt(300, 28, "Les niveaux d'intégration économique", bold=True)
    etapes = ["Zone de libre-échange", "Union douanière", "Marché commun", "Union économique et monétaire"]
    bh = 48; gap = 26; top = 50
    for i, e in enumerate(etapes):
        y = top + i * (bh + gap)
        s += f'<rect x="100" y="{y}" width="400" height="{bh}" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
        s += txt(300, y + bh / 2 + 7, e, bold=True)
        if i < len(etapes) - 1:
            s += _arr(300, y + bh + 4, 300, y + bh + gap - 4, "#1d2540", 3)
    s += txt(300, 346, "Chaque étape ajoute des règles communes à la précédente", col="#5b6785", bold=False)
    return s

def ajouter(chap, svg, legende, sec=0):
    t, h = chap["sections"][sec]
    chap["sections"][sec] = (t, fig(svg, legende) + h)
