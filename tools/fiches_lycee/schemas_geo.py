# -*- coding: utf-8 -*-
"""Schémas (SVG) des fiches de géographie de Première : simplifiés, non à l'échelle sauf indication."""
from .modele import svg_open, fig, txt, pt
from .schemas import _arr, _ln

def transition():
    s = svg_open(600, 320, "Transition démographique en quatre phases")
    s += _ln(60, 270, 560, 270, "#1d2540", 2) + _ln(60, 40, 60, 270, "#1d2540", 2)
    # phases : x de 60 à 560
    for x in (60, 200, 330, 440, 560):
        s += _ln(x, 40, x, 270, "#aab7b8", 1)
    s += '<polyline points="60,120 200,118 330,100 440,150 560,160" fill="none" stroke="#c0392b" stroke-width="3"/>'  # natalité
    s += '<polyline points="60,200 200,180 330,140 440,118 560,120" fill="none" stroke="#2e86c1" stroke-width="3"/>'  # mortalité
    s += txt(130, 292, "1 · pré-transition", bold=False) + txt(265, 292, "2 · début", bold=False)
    s += txt(385, 292, "3 · transition", bold=False) + txt(500, 292, "4 · fin", bold=False)
    s += txt(300, 22, "Rouge : natalité · Bleu : mortalité", bold=False)
    s += txt(40, 60, "‰", bold=False, anchor="end")
    return s

def pyramide():
    s = svg_open(600, 320, "Pyramide des âges de type progressif")
    classes = [("0-14", 46), ("15-29", 38), ("30-44", 28), ("45-59", 18), ("60+", 10)]
    y = 40
    for lab, v in reversed(classes):
        w = v * 4
        s += f'<rect x="{300 - w}" y="{y}" width="{w}" height="46" fill="#2e86c1"/>'
        s += f'<rect x="300" y="{y}" width="{w}" height="46" fill="#c0392b"/>'
        s += txt(300, y + 30, lab, col="#fff", bold=False)
        y += 52
    s += txt(150, 300, "Hommes", bold=True) + txt(450, 300, "Femmes", bold=True)
    s += txt(300, 22, "Base large : forte natalité ; sommet étroit : faible espérance de vie", bold=False)
    return s

def integration():
    s = svg_open(600, 300, "Les niveaux d'intégration économique")
    etapes = ["Zone de libre-échange", "Union douanière", "Marché commun", "Union économique et monétaire"]
    x = 20
    for i, e in enumerate(etapes):
        s += f'<rect x="{x}" y="100" width="130" height="90" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
        s += txt(x + 65, 138, e, bold=True)
        if i < len(etapes) - 1:
            s += _arr(x + 134, 145, x + 150, 145, "#1d2540", 3)
        x += 145
    s += txt(300, 240, "Chaque étape ajoute des règles communes à la précédente", col="#5b6785", bold=False)
    return s

def ajouter(chap, svg, legende, sec=0):
    t, h = chap["sections"][sec]
    chap["sections"][sec] = (t, fig(svg, legende) + h)
