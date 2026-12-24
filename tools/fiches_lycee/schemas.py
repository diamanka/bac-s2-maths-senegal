# -*- coding: utf-8 -*-
"""Schémas (SVG) des fiches de Première : ce qui se passe, dessiné à partir des formules des fiches.
Schémas simplifiés, pas à l'échelle sauf indication. Ajoutés à la première section de chaque fiche."""
import math
from .modele import svg_open, fig, txt, pt

def _arr(x1, y1, x2, y2, col="#1d2540", w=3):
    a = math.atan2(y2 - y1, x2 - x1); L = 12
    p1 = (x2 - L * math.cos(a - 0.4), y2 - L * math.sin(a - 0.4))
    p2 = (x2 - L * math.cos(a + 0.4), y2 - L * math.sin(a + 0.4))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

def _ln(x1, y1, x2, y2, col="#1d2540", w=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def lentille():
    s = svg_open(600, 300, "Image d'un objet par une lentille convergente")
    s += _ln(20, 150, 580, 150, "#5b6785", 1.5)                     # axe optique
    s += _ln(300, 60, 300, 240, "#0e6655", 4)                      # lentille
    s += _arr(300, 60, 300, 50, "#0e6655", 3) + _arr(300, 240, 300, 250, "#0e6655", 3)
    s += pt(220, 150, "#5b6785", 5) + pt(380, 150, "#5b6785", 5) + pt(300, 150, "#5b6785", 4)
    s += txt(220, 172, "F") + txt(380, 172, "F′") + txt(300, 172, "O")
    s += _arr(60, 150, 60, 90, "#c0392b", 4) + txt(48, 86, "B") + txt(48, 172, "A")   # objet AB
    s += _arr(420, 150, 420, 180, "#2e86c1", 4) + txt(440, 186, "B′") + txt(436, 172, "A′")  # image A′B′
    s += _ln(60, 90, 300, 90, "#c0392b", 2.5) + _ln(300, 90, 420, 180, "#c0392b", 2.5)     # rayon parallèle
    s += _ln(60, 90, 420, 180, "#d4ac0d", 2.5)                    # rayon passant par O
    s += txt(300, 290, "Objet réel placé avant le foyer F : image réelle, renversée, plus loin (schéma non à l’échelle)", col="#5b6785", bold=False)
    return s

def condensateur():
    s = svg_open(500, 260, "Charge d'un condensateur")
    s += _ln(60, 50, 210, 50) + _ln(290, 50, 440, 50) + _ln(440, 50, 440, 110) + _ln(440, 140, 440, 210)
    s += _ln(60, 50, 60, 210) + _ln(60, 210, 440, 210)
    s += _ln(60, 110, 60, 150) + '<circle cx="60" cy="130" r="20" fill="#fff" stroke="#1d2540" stroke-width="3"/>'
    s += txt(60, 136, "+", bold=True) + txt(40, 133, "−", bold=False)
    s += _ln(210, 50, 262, 30) + txt(250, 22, "K")
    s += _ln(420, 110, 460, 110, "#1d2540", 4) + _ln(420, 140, 460, 140, "#1d2540", 4)
    s += txt(478, 130, "C", bold=True) + txt(478, 210, "U", bold=True)
    s += txt(425, 100, "+", col="#c0392b") + txt(425, 158, "−", col="#2e86c1")
    s += _arr(320, 50, 300, 50, "#c0392b", 3)
    s += txt(250, 80, "i", col="#c0392b", bold=False)
    s += txt(250, 245, "Plaques chargées : +Q et −Q, avec Q = C·U", col="#5b6785", bold=False)
    return s

def pile():
    # Circuit fermé en fonctionnement : le zinc est le pôle négatif.
    s = svg_open(360, 378, "Pile Daniell : électrons du zinc vers le cuivre", fs=14)
    s += txt(180, 22, "Pile Daniell en fonctionnement", bold=True)
    s += _ln(80, 148, 80, 94) + _ln(280, 148, 280, 94)
    s += _ln(80, 94, 157, 94) + _ln(203, 94, 280, 94)
    s += '<rect x="157" y="85" width="46" height="18" rx="3" fill="#eef2f8" stroke="#1d2540" stroke-width="2"/>'
    s += txt(180, 76, "récepteur", col="#5b6785", bold=False)
    s += _arr(95, 55, 265, 55, "#9f2f25", 3)
    s += txt(180, 44, "électrons e⁻ : Zn → Cu", col="#9f2f25")
    # Deux demi-piles et le pont salin.
    for x in (20, 200):
        s += f'<rect x="{x}" y="148" width="140" height="146" rx="7" fill="#fff" stroke="#1d2540" stroke-width="2"/>'
        s += f'<rect x="{x+3}" y="190" width="134" height="101" rx="4" fill="#d6eaf8"/>'
    s += '<rect x="70" y="142" width="20" height="115" fill="#7f8c8d" stroke="#1d2540" stroke-width="1.5"/>'
    s += '<rect x="270" y="142" width="20" height="115" fill="#d68942" stroke="#1d2540" stroke-width="1.5"/>'
    s += '<path d="M 130 225 V 158 Q 130 132 154 132 H 206 Q 230 132 230 158 V 225" fill="none" stroke="#176c58" stroke-width="9" stroke-linecap="round"/>'
    s += txt(180, 120, "pont salin", col="#176c58")
    s += txt(46, 212, "Zn²⁺", col="#173b75") + txt(314, 212, "Cu²⁺", col="#173b75")
    s += txt(92, 275, "solution de Zn²⁺", col="#173b75", bold=False)
    s += txt(268, 275, "solution de Cu²⁺", col="#173b75", bold=False)
    s += txt(90, 316, "Zn : anode (−)", col="#414d57")
    s += txt(270, 316, "Cu : cathode (+)", col="#8e4a12")
    s += txt(90, 336, "Oxydation", col="#414d57", bold=False)
    s += txt(270, 336, "Réduction", col="#8e4a12", bold=False)
    s += txt(180, 361, "Zn + Cu²⁺ → Zn²⁺ + Cu", bold=True)
    return s + "</svg>"

def champ():
    s = svg_open(600, 300, "Champ électrostatique entre deux charges opposées")
    s += pt(190, 150, "#c0392b", 22) + txt(190, 158, "+", col="#fff")
    s += pt(410, 150, "#2e86c1", 22) + txt(410, 158, "−", col="#fff")
    for k in (-60, -30, 0, 30, 60):
        s += _arr(215, 150 + k * 0.6, 383, 150 + k * 0.6, "#0e6655", 2.5)
    s += txt(300, 270, "Les lignes de champ partent de la charge + vers la charge −", col="#5b6785", bold=False)
    s += txt(300, 290, "Force sur une charge q : F = q·E ; attraction entre charges opposées", col="#5b6785", bold=False)
    return s

def ondes():
    s = svg_open(600, 300, "Interférences de deux sources en phase")
    for r in range(30, 260, 40):
        s += f'<circle cx="200" cy="150" r="{r}" fill="none" stroke="#2e86c1" stroke-width="2" opacity="0.6"/>'
        s += f'<circle cx="400" cy="150" r="{r}" fill="none" stroke="#c0392b" stroke-width="2" opacity="0.6"/>'
    s += pt(200, 150, "#1d2540", 6) + pt(400, 150, "#1d2540", 6)
    s += txt(200, 130, "S₁") + txt(400, 130, "S₂")
    s += txt(300, 290, "Maxima là où les deux ondes arrivent en phase, minima en opposition de phase", col="#5b6785", bold=False)
    return s

def benzene():
    s = svg_open(400, 300, "Structure du benzène")
    pts_ = [(200 + 110 * math.cos(math.radians(a)), 150 + 110 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    for i in range(6):
        x1, y1 = pts_[i]; x2, y2 = pts_[(i + 1) % 6]
        s += _ln(x1, y1, x2, y2, "#1d2540", 3)
    for i in (0, 2, 4):  # doubles liaisons alternées (Kékulé)
        x1, y1 = pts_[i]; x2, y2 = pts_[(i + 1) % 6]
        cx, cy = 200, 150
        f = 0.72
        s += _ln(cx + (x1 - cx) * f, cy + (y1 - cy) * f, cx + (x2 - cx) * f, cy + (y2 - cy) * f, "#c0392b", 2.5)
    s += txt(200, 158, "C₆H₆", bold=True) + txt(200, 290, "Cycle de 6 carbones, liaisons alternées (formule de Kékulé)", col="#5b6785", bold=False)
    return s

def isomeres():
    s = svg_open(600, 300, "Deux isomères de formule C₄H₁₀")
    # butane : chaîne
    xs = [(60, 150), (120, 110), (180, 150), (240, 110)]
    for i in range(3): s += _ln(xs[i][0], xs[i][1], xs[i + 1][0], xs[i + 1][1])
    for x, y in xs: s += pt(x, y, "#1d2540", 5)
    s += txt(150, 220, "Butane", bold=True) + txt(150, 245, "CH₃–CH₂–CH₂–CH₃", col="#5b6785", bold=False)
    # méthylpropane : carbone central
    c = (450, 140)
    for x, y in [(400, 200), (500, 200), (450, 80)]:
        s += _ln(c[0], c[1], x, y); s += pt(x, y, "#1d2540", 5)
    s += pt(c[0], c[1], "#1d2540", 5)
    s += txt(450, 220, "Méthylpropane", bold=True) + txt(450, 245, "CH₃–CH(CH₃)–CH₃", col="#5b6785", bold=False)
    s += txt(300, 290, "Même formule brute C₄H₁₀, enchaînements différents : ce sont des isomères", col="#5b6785", bold=False)
    return s

def travail():
    # Trois positions repères ; dans chaque cas le déplacement est vers la droite.
    s = svg_open(360, 310, "Signe du travail selon l’angle entre force et déplacement", fs=15)
    s += txt(180, 24, "Le signe du travail d’une force")
    for top, force_x, angle, lab, color in [
        (46, 132, "α = 0°", "W positif : moteur", "#166450"),
        (132, 76, "α = 90°", "W nul", "#44546a"),
        (218, 20, "α = 180°", "W négatif : résistant", "#9f2f25"),
    ]:
        cy = top + 31
        s += f'<rect x="5" y="{top-7}" width="350" height="77" rx="9" fill="#f3f6fb" stroke="#c3ccda" stroke-width="1.2"/>'
        # Une flèche rouge F et une flèche bleue d ont deux origines alignées
        # lorsque les vecteurs sont colinéaires afin de rester discernables.
        s += _arr(76, cy+15, 132, cy+15, "#1c5194", 3.2)
        s += txt(106, cy+36, "d", col="#1c5194")
        fy = cy
        if angle == "α = 90°": fy = cy - 25
        s += _arr(76, cy, force_x, fy, "#9f2f25", 3.2)
        s += txt((76+force_x)/2 if force_x != 76 else 61, cy-8, "F", col="#9f2f25")
        s += txt(162, cy-4, angle, anchor="start")
        s += txt(162, cy+22, lab, col=color, anchor="start")
    return s + "</svg>"

def chute():
    s = svg_open(400, 300, "Énergie d'une bille qui tombe")
    s += _ln(40, 270, 360, 270, "#5b6785", 2)
    s += '<circle cx="200" cy="70" r="14" fill="#c0392b"/>'
    s += _arr(200, 40, 200, 20, "#1d2540", 2) if False else ""
    s += _ln(260, 70, 260, 270, "#5b6785", 1.5) + _arr(260, 70, 260, 66, "#5b6785", 1.5)
    s += txt(275, 160, "h", col="#5b6785", bold=False)
    s += '<circle cx="200" cy="255" r="14" fill="#2e86c1"/>'
    s += txt(200, 295, "Haut : Epp = m·g·h, Ec = 0", col="#1d2540", bold=False)
    s += txt(60, 110, "Sans frottement :", col="#1d2540", bold=False) + txt(60, 130, "Em = Ec + Epp reste constante", col="#1d2540", bold=False)
    return s

def ajouter(chap, svg, legende, sec=0):
    """Insère une figure en tête de la section `sec` d'une fiche."""
    t, h = chap["sections"][sec]
    chap["sections"][sec] = (t, fig(svg, legende) + h)

def osmose():
    s = svg_open(600, 280, "Osmose à travers une membrane semi-perméable")
    s += '<rect x="30" y="50" width="250" height="200" fill="#d6eaf8" stroke="#1d2540" stroke-width="2"/>'
    s += '<rect x="320" y="50" width="250" height="200" fill="#d6eaf8" stroke="#1d2540" stroke-width="2"/>'
    s += _ln(290, 50, 290, 250, "#1e8449", 8)
    s += txt(155, 80, "Milieu peu concentré", bold=False) + txt(445, 80, "Milieu très concentré", bold=False)
    for x, y in [(90, 130), (150, 170), (120, 210), (200, 120), (240, 210)]:
        s += '<circle cx="%d" cy="%d" r="5" fill="#2e86c1"/>' % (x, y)
    for x, y in [(370, 130), (420, 170), (390, 210), (480, 120), (450, 220), (500, 200)]:
        s += '<circle cx="%d" cy="%d" r="5" fill="#c0392b"/>' % (x, y)
    s += _arr(300, 150, 340, 150, "#1e8449", 1)
    s += _arr(215, 150, 265, 150, "#1e8449", 4) + txt(240, 140, "eau", col="#1e8449")
    s += txt(300, 270, "L’eau passe vers le milieu le plus concentré (osmose) ; la membrane laisse passer l’eau, pas les gros solutés", col="#5b6785", bold=False)
    return s

def couches():
    s = svg_open(360, 304, "Coupe interne de la Terre : croûte, manteau, noyaux externe et interne", fs=15)
    s += txt(180, 25, "Coupe simplifiée de la Terre")
    # Disques concentriques : les rayons sont volontairement schématiques.
    for r, color in [(103, "#ad855e"), (94, "#edaa62"), (57, "#ce6c45"), (27, "#f5db72")]:
        s += f'<circle cx="117" cy="146" r="{r}" fill="{color}" stroke="#293344" stroke-width="1.6"/>'
    # Les repères terminent chacun à l’intérieur de la couche correspondante.
    for x, y, label_y, color in [(117, 47, 53, "#76532d"), (170, 83, 106, "#9a500f"), (167, 146, 161, "#9c3d25"), (132, 162, 217, "#756018")]:
        end_x = 231
        s += _ln(x, y, end_x-9, label_y-5, "#30394c", 1.8) + pt(x, y, "#30394c", 3.2)
    s += txt(234, 49, "Croûte", col="#76532d", anchor="start")
    s += txt(234, 68, "(solide)", col="#536074", anchor="start", bold=False)
    s += txt(234, 102, "Manteau", col="#9a500f", anchor="start")
    s += txt(234, 121, "(roche solide)", col="#536074", anchor="start", bold=False)
    s += txt(234, 157, "Noyau externe", col="#9c3d25", anchor="start")
    s += txt(234, 176, "(liquide)", col="#536074", anchor="start", bold=False)
    s += txt(234, 213, "Noyau interne", col="#756018", anchor="start")
    s += txt(234, 232, "(solide)", col="#536074", anchor="start", bold=False)
    s += txt(180, 278, "Épaisseur de la croûte exagérée", col="#536074", bold=False)
    s += txt(180, 294, "Schéma non à l’échelle", col="#536074", bold=False)
    return s + "</svg>"

def plaques():
    s = svg_open(600, 280, "Les trois types de limites de plaques")
    s += '<rect x="20" y="60" width="170" height="160" fill="#eafaf1" stroke="#1d2540" stroke-width="2"/>'
    s += _arr(190, 110, 210, 110, "#1e8449", 3) + _arr(190, 170, 170, 170, "#1e8449", 3) + _arr(90, 170, 110, 170, "#1e8449", 1)
    s += txt(105, 240, "Divergence", bold=True) + txt(105, 258, "dorsale : la croûte s’écarte", bold=False)
    s += '<rect x="215" y="60" width="170" height="160" fill="#fdf2e9" stroke="#1d2540" stroke-width="2"/>'
    s += _arr(260, 110, 320, 170, "#c0392b", 3) + _arr(340, 110, 290, 170, "#c0392b", 3)
    s += txt(300, 240, "Convergence", bold=True) + txt(300, 258, "subduction : une plaque plonge", bold=False)
    s += '<rect x="410" y="60" width="170" height="160" fill="#eaf2f8" stroke="#1d2540" stroke-width="2"/>'
    s += _arr(430, 110, 480, 110, "#2e86c1", 3) + _arr(560, 170, 510, 170, "#2e86c1", 3)
    s += txt(495, 240, "Coulissage", bold=True) + txt(495, 258, "faille transformante", bold=False)
    return s
