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

def zones():
    # Zones concentriques de la ville (schéma simplifié, non à l'échelle) ; légende sous le dessin.
    s = svg_open(620, 430, "Zones concentriques d’une ville", fs=20)
    s += txt(310, 28, "Organisation schématique d’une ville", bold=True)
    cx, cy = 310, 170
    s += f'<circle cx="{cx}" cy="{cy}" r="135" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="85" fill="#f5cba7" stroke="#1d2540" stroke-width="2"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="38" fill="#c0392b" stroke="#1d2540" stroke-width="2"/>'
    s += txt(cx, cy + 6, "1", col="#fff", bold=True)
    s += txt(cx, cy - 56, "2", bold=True) + txt(cx, cy - 110, "3", bold=True)
    legende = [
        ("1", "Centre : commerces, administration, transports"),
        ("2", "Zone intermédiaire : habitat dense, services"),
        ("3", "Périphérie : habitat étalé, zones industrielles"),
    ]
    y = 345
    for num, lab in legende:
        s += f'<circle cx="60" cy="{y - 7}" r="12" fill="#1d2540"/>'
        s += txt(60, y - 1, num, col="#fff", bold=True)
        s += txt(84, y, lab, col="#1d2540", anchor="start", bold=False)
        y += 32
    return s

def flux():
    # Flux migratoires : d'une zone de départ vers une zone d'accueil (schéma simplifié).
    s = svg_open(620, 300, "Les grands flux migratoires", fs=20)
    s += txt(310, 28, "Un flux migratoire relie un lieu de départ à un lieu d’accueil", bold=True)
    s += '<rect x="30" y="90" width="210" height="110" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
    s += txt(135, 130, "Lieu de départ", bold=True) + txt(135, 160, "pauvreté, chômage", col="#5b6785", bold=False)
    s += '<rect x="380" y="90" width="210" height="110" rx="10" fill="#eaf2f8" stroke="#1d2540" stroke-width="2"/>'
    s += txt(485, 130, "Lieu d’accueil", bold=True) + txt(485, 160, "emplois, salaires", col="#5b6785", bold=False)
    for y in (115, 145, 175):
        s += _arr(245, y, 370, y, "#c0392b", 3)
    s += txt(310, 235, "Migrations internes (dans le pays)", col="#5b6785", bold=False)
    s += txt(310, 262, "ou internationales (entre pays)", col="#5b6785", bold=False)
    return s

def echange():
    # Échange inégal : deux sens d'échange entre le Nord et le Sud (schéma simplifié).
    s = svg_open(620, 330, "L’échange inégal", fs=20)
    s += txt(310, 28, "Un échange qui profite davantage au Nord", bold=True)
    s += '<rect x="20" y="55" width="160" height="125" rx="10" fill="#eaf2f8" stroke="#1d2540" stroke-width="2"/>'
    s += txt(100, 90, "Pays du Nord", bold=True) + txt(100, 114, "vend des", col="#5b6785", bold=False) + txt(100, 136, "produits", col="#5b6785", bold=False) + txt(100, 158, "manufacturés", col="#5b6785", bold=False)
    s += '<rect x="440" y="55" width="160" height="125" rx="10" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
    s += txt(520, 90, "Pays du Sud", bold=True) + txt(520, 114, "vend des", col="#5b6785", bold=False) + txt(520, 136, "matières", col="#5b6785", bold=False) + txt(520, 158, "premières", col="#5b6785", bold=False)
    s += _arr(435, 95, 185, 95, "#1d2540", 3) + txt(310, 86, "produits manufacturés", bold=False)
    s += _arr(185, 145, 435, 145, "#c0392b", 3) + txt(310, 166, "matières premières", bold=False)
    s += txt(310, 230, "Souvent, les prix des produits manufacturés", col="#5b6785", bold=False)
    s += txt(310, 256, "augmentent plus vite que ceux des matières premières.", col="#5b6785", bold=False)
    s += txt(310, 300, "Le Sud doit donc vendre davantage pour acheter autant.", col="#5b6785", bold=False)
    return s
