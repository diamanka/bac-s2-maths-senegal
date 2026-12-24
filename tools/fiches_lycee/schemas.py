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
    # Construction exacte d'un objet situé à 2f, dans un modèle de lentille mince.
    s = svg_open(360, 215, "Lentille convergente : objet à deux distances focales", fs=14)
    s += _ln(12, 100, 348, 100, "#5b6785", 1.4)
    s += _ln(180, 26, 180, 174, "#0e6655", 2.5)
    s += _arr(180, 35, 180, 24, "#0e6655", 2) + _arr(180, 165, 180, 176, "#0e6655", 2)
    s += pt(120, 100, "#5b6785", 3) + pt(240, 100, "#5b6785", 3) + pt(180, 100, "#5b6785", 3)
    s += txt(120, 116, "F") + txt(240, 116, "F′") + txt(180, 116, "O")
    s += _arr(60, 100, 60, 50, "#c0392b", 3) + txt(48, 47, "B") + txt(48, 116, "A")
    s += _arr(300, 100, 300, 150, "#1c5194", 3) + txt(318, 153, "B′") + txt(316, 95, "A′")
    s += _ln(60, 50, 180, 50, "#b45309", 2) + _ln(180, 50, 300, 150, "#b45309", 2)
    s += _ln(60, 50, 300, 150, "#b45309", 1.7)
    s += txt(180, 193, "Objet à 2f : image réelle renversée", col="#5b6785", bold=False)
    s += txt(180, 209, "de taille égale, à 2f de l’autre côté.", col="#5b6785", bold=False)
    return s + "</svg>"

def condensateur():
    s = svg_open(360, 220, "Charge d'un condensateur : circuit de principe", fs=14)
    s += _ln(55, 38, 290, 38) + _ln(290, 38, 290, 94)
    s += _ln(290, 126, 290, 175) + _ln(290, 175, 55, 175)
    s += _ln(55, 38, 55, 83) + _ln(55, 127, 55, 175)
    s += '<circle cx="55" cy="105" r="22" fill="#fff" stroke="#1d2540" stroke-width="2.5"/>'
    s += txt(55, 99, "+") + txt(55, 120, "−")
    s += _ln(271, 94, 309, 94, "#1d2540", 3) + _ln(271, 126, 309, 126, "#1d2540", 3)
    s += txt(323, 96, "+Q", col="#b12d23") + txt(323, 128, "−Q", col="#20549a")
    s += txt(258, 115, "C")
    s += _arr(140, 38, 213, 38, "#b12d23", 2.5) + txt(177, 27, "i", col="#b12d23")
    s += txt(124, 100, "Générateur", bold=False)
    s += txt(180, 200, "Plaques opposées : +Q et −Q", bold=False) + txt(180, 216, "Q = C·U", bold=True)
    return s + "</svg>"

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
    s = svg_open(360, 228, "Champ électrique de charges opposées (schéma)", fs=14)
    s += pt(65, 103, "#c0392b", 15) + txt(65, 108, "+", col="#fff")
    s += pt(295, 103, "#2e86c1", 15) + txt(295, 108, "−", col="#fff")
    for d, y in (("M70 89 C110 6 250 6 290 89",27),("M76 93 C136 45 224 45 284 93",57),("M80 103 H280",103),("M76 113 C136 161 224 161 284 113",149),("M70 117 C110 200 250 200 290 117",179)):
        s += f'<path d="{d}" stroke="#0e6655" stroke-width="2" fill="none"/>'
        s += f'<path d="M173 {y-4} L181 {y} L173 {y+4}" stroke="#0e6655" stroke-width="2" fill="none"/>'
    s += txt(180, 204, "Sens du champ : du + vers le −.", col="#5b6785", bold=False)
    s += txt(180, 221, "F = q·E ; sens opposé si q < 0.".replace("<","&lt;"), col="#5b6785", bold=False)
    return s + "</svg>"

def ondes():
    s = svg_open(360, 256, "Fronts d'onde de deux sources en phase", fs=14)
    for r in (22, 44, 66, 88):
        s += f'<circle cx="128" cy="107" r="{r}" fill="none" stroke="#2e86c1" stroke-width="1.5" opacity="0.8"/>'
        s += f'<circle cx="232" cy="107" r="{r}" fill="none" stroke="#c0392b" stroke-width="1.5" opacity="0.8"/>'
    s += pt(128, 107, "#1d2540", 4) + pt(232, 107, "#1d2540", 4)
    s += txt(110, 102, "S₁") + txt(251, 102, "S₂")
    s += txt(180, 213, "Traits : fronts d’onde dans le modèle.", col="#5b6785", bold=False)
    s += txt(180, 232, "Même phase : renforcement.", col="#5b6785", bold=False)
    s += txt(180, 250, "Opposition de phase : minimum.", col="#5b6785", bold=False)
    return s + "</svg>"

def benzene():
    s = svg_open(360, 230, "Benzène : représentation de Kékulé", fs=14)
    pts_ = [(180 + 75 * math.cos(math.radians(a)), 103 + 75 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    for i in range(6):
        x1,y1=pts_[i]; x2,y2=pts_[(i+1)%6]
        s += _ln(x1,y1,x2,y2,"#1d2540",2.5)
    for i in (0,2,4):
        x1,y1=pts_[i];x2,y2=pts_[(i+1)%6];f=.73
        s += _ln(180+(x1-180)*f,103+(y1-103)*f,180+(x2-180)*f,103+(y2-103)*f,"#c0392b",2)
    s += txt(180,108,"C₆H₆")
    s += txt(180,204,"Forme de Kékulé : liaisons alternées.",col="#5b6785",bold=False)
    s += txt(180,220,"Électrons π délocalisés dans le cycle.",col="#5b6785",bold=False)
    return s + "</svg>"

def isomeres():
    s = svg_open(360, 214, "Butane et 2-méthylpropane : isomères de formule C4H10", fs=14)
    xs=[(26,86),(65,60),(104,86),(143,60)]
    for i in range(3):s += _ln(*xs[i],*xs[i+1],"#1d2540",2.5)
    for x,y in xs:s += pt(x,y,"#1d2540",3)
    s += txt(90,127,"Butane") + txt(90,146,"CH₃–CH₂–CH₂–CH₃",col="#5b6785",bold=False)
    c=(270,70)
    for x,y in ((231,97),(309,97),(270,31)):
        s += _ln(*c,x,y,"#1d2540",2.5)+pt(x,y,"#1d2540",3)
    s += pt(*c,"#1d2540",3)
    s += txt(270,127,"2-méthylpropane") + txt(270,146,"CH₃–CH(CH₃)–CH₃",col="#5b6785",bold=False)
    s += txt(180,182,"Même formule brute : C₄H₁₀.",col="#5b6785",bold=False)
    s += txt(180,200,"Enchaînements différents.",col="#5b6785",bold=False)
    return s + "</svg>"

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
    s = svg_open(360, 236, "Conversion d'énergie lors d'une chute sans frottement", fs=14)
    s += pt(72,49,"#c0392b",10)+pt(72,176,"#20549a",10)
    s += _arr(72,75,72,151,"#40546a",2.2)
    s += '<path d="M40 49 V176 M34 49 H46 M34 176 H46" stroke="#64748b" stroke-width="1.5" fill="none"/>'
    s += txt(27,116,"h",bold=False)
    s += '<path d="M15 176 H345" stroke="#64748b" stroke-dasharray="4 3" fill="none"/>'
    s += txt(100,38,"Départ (repos)",anchor="start")
    s += txt(100,57,"Epp = m·g·h ; Ec = 0",anchor="start",bold=False)
    s += txt(100,147,"Arrivée (niveau de référence)",anchor="start")
    s += txt(100,165,"Epp = 0 ; Ec = m·g·h",anchor="start",bold=False)
    s += txt(180,210,"Sans frottement :",col="#0e6655")
    s += txt(180,228,"Em = Ec + Epp constante.",col="#0e6655",bold=False)
    return s + "</svg>"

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


def cellule_comparee():
    """Trois types cellulaires, structures et proportions schématiques."""
    return "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 360 620\" role=\"img\" aria-labelledby=\"titre-cellule\" font-family=\"system-ui,sans-serif\"><title id=\"titre-cellule\">Comparaison schématique de trois cellules : animale, végétale chlorophyllienne et bactérie type</title>\n<rect width=\"360\" height=\"620\" rx=\"14\" fill=\"#f3f7fa\"/>\n<g fill=\"#fff\" stroke=\"#b8c5d2\"><rect x=\"7\" y=\"8\" width=\"346\" height=\"177\" rx=\"10\"/><rect x=\"7\" y=\"193\" width=\"346\" height=\"222\" rx=\"10\"/><rect x=\"7\" y=\"423\" width=\"346\" height=\"170\" rx=\"10\"/></g>\n<g fill=\"#173751\" font-size=\"16\" font-weight=\"700\"><text x=\"180\" y=\"29\" text-anchor=\"middle\">Cellule animale typique</text><text x=\"180\" y=\"214\" text-anchor=\"middle\">Cellule végétale chlorophyllienne</text><text x=\"180\" y=\"444\" text-anchor=\"middle\">Bactérie typique</text></g>\n<!-- Cellule animale -->\n<ellipse cx=\"93\" cy=\"106\" rx=\"67\" ry=\"56\" fill=\"#fbe8e6\" stroke=\"#a3434c\" stroke-width=\"3\"/><ellipse cx=\"84\" cy=\"95\" rx=\"24\" ry=\"21\" fill=\"#cbb5df\" stroke=\"#69528f\" stroke-width=\"2\"/><circle cx=\"87\" cy=\"95\" r=\"7\" fill=\"#7655a4\"/><g fill=\"#ffd7a3\" stroke=\"#9e6124\" stroke-width=\"1.5\"><ellipse cx=\"129\" cy=\"116\" rx=\"15\" ry=\"8\"/><ellipse cx=\"65\" cy=\"137\" rx=\"14\" ry=\"8\"/></g><g stroke=\"#9e6124\" stroke-width=\"1.2\" fill=\"none\"><path d=\"M118 116 q4 -6 8 0 t8 0 t6 0\"/><path d=\"M54 137 q4 -6 8 0 t8 0 t6 0\"/></g><g fill=\"#4c566a\"><circle cx=\"112\" cy=\"72\" r=\"2\"/><circle cx=\"117\" cy=\"78\" r=\"2\"/><circle cx=\"113\" cy=\"86\" r=\"2\"/><circle cx=\"49\" cy=\"105\" r=\"2\"/></g>\n<g stroke=\"#324457\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M155 81 L193 53 H201\"/><path d=\"M103 94 L193 80 H201\"/><path d=\"M140 116 L193 109 H201\"/><path d=\"M117 78 L185 136 H201\"/><path d=\"M45 119 L193 159 H201\"/></g>\n<g fill=\"#253b50\" font-size=\"13\"><text x=\"207\" y=\"57\">Membrane plasmique</text><text x=\"207\" y=\"84\">Noyau</text><text x=\"207\" y=\"113\">Mitochondrie</text><text x=\"207\" y=\"140\">Ribosomes</text><text x=\"207\" y=\"163\">Cytoplasme</text></g>\n<!-- cellule végétale -->\n<rect x=\"25\" y=\"233\" width=\"139\" height=\"164\" rx=\"13\" fill=\"#d5ecd5\" stroke=\"#4b8550\" stroke-width=\"5\"/><rect x=\"32\" y=\"240\" width=\"125\" height=\"150\" rx=\"10\" fill=\"#ecf6df\" stroke=\"#35715f\" stroke-width=\"2\"/><rect x=\"68\" y=\"262\" width=\"69\" height=\"101\" rx=\"14\" fill=\"#cbeafa\" stroke=\"#447ba1\" stroke-width=\"1.7\"/><ellipse cx=\"52\" cy=\"275\" rx=\"15\" ry=\"17\" fill=\"#cbb5df\" stroke=\"#69528f\" stroke-width=\"1.7\"/>\n<ellipse cx=\"51\" cy=\"323\" rx=\"13\" ry=\"8\" fill=\"#60a96b\" stroke=\"#28613a\" stroke-width=\"1.5\"/><ellipse cx=\"143\" cy=\"377\" rx=\"13\" ry=\"8\" fill=\"#60a96b\" stroke=\"#28613a\" stroke-width=\"1.5\"/><ellipse cx=\"146\" cy=\"350\" rx=\"8\" ry=\"7\" fill=\"#ffd7a3\" stroke=\"#9e6124\" stroke-width=\"1.3\"/><g stroke=\"#28613a\" stroke-width=\"1.2\"><path d=\"M44 320 h14 m-14 3 h14 m-14 3 h14 M136 374 h14 m-14 3 h14 m-14 3 h14\"/></g>\n<g stroke=\"#324457\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M162 249 L193 239 H201\"/><path d=\"M156 267 L193 268 H201\"/><path d=\"M65 275 L186 293 H201\"/><path d=\"M137 312 L193 322 H201\"/><path d=\"M64 323 L186 349 H201\"/><path d=\"M154 350 L193 379 H201\"/></g>\n<g fill=\"#253b50\" font-size=\"13\"><text x=\"207\" y=\"243\">Paroi cellulosique</text><text x=\"207\" y=\"272\">Membrane plasmique</text><text x=\"207\" y=\"297\">Noyau</text><text x=\"207\" y=\"326\">Vacuole centrale</text><text x=\"207\" y=\"353\">Chloroplaste</text><text x=\"207\" y=\"383\">Mitochondrie</text></g>\n<!-- bactérie -->\n<rect x=\"26\" y=\"476\" width=\"139\" height=\"74\" rx=\"36\" fill=\"#f6dec0\" stroke=\"#a87d45\" stroke-width=\"5\"/><rect x=\"32\" y=\"482\" width=\"127\" height=\"62\" rx=\"30\" fill=\"#fdf1da\" stroke=\"#9a6940\" stroke-width=\"2\"/><path d=\"M63 506 C65 486 120 485 128 505 S111 537 84 526 S71 511 105 503 S120 524 104 525 S71 515 63 506\" fill=\"none\" stroke=\"#6b4c91\" stroke-width=\"2.6\"/><g fill=\"#3c5265\"><circle cx=\"52\" cy=\"511\" r=\"2.5\"/><circle cx=\"57\" cy=\"523\" r=\"2.5\"/><circle cx=\"139\" cy=\"505\" r=\"2.5\"/><circle cx=\"138\" cy=\"520\" r=\"2.5\"/><circle cx=\"111\" cy=\"491\" r=\"2.5\"/></g>\n<g stroke=\"#324457\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M162 491 L193 473 H201\"/><path d=\"M157 499 L193 495 H201\"/><path d=\"M125 508 L193 520 H201\"/><path d=\"M138 520 L193 545 H201\"/></g>\n<g fill=\"#253b50\" font-size=\"13\"><text x=\"207\" y=\"477\">Paroi bactérienne</text><text x=\"207\" y=\"499\">Membrane plasmique</text><text x=\"207\" y=\"524\">ADN non enfermé</text><text x=\"207\" y=\"549\">Ribosomes</text><text x=\"180\" y=\"578\" text-anchor=\"middle\" fill=\"#69528f\" font-weight=\"700\">Pas de noyau délimité</text></g>\n<text x=\"180\" y=\"610\" text-anchor=\"middle\" font-size=\"12\" fill=\"#475f71\">Schémas simplifiés, non à l’échelle.</text></svg>"
