# -*- coding: utf-8 -*-
"""Microscopie et lecture de documents fictifs, Première S1/S2.
Aucun protocole de laboratoire : raisonnement et mesure sur documents."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def resolution():
    body = '''
<g fill="#203650" text-anchor="middle" font-size="13">
<text x="180" y="21" font-size="15" font-weight="800">Même paire de points</text>
<text x="180" y="40">Distance réelle : 0,30 µm</text>
<rect x="10" y="54" width="166" height="124" rx="8" fill="#eff6ff" stroke="#64748b"/>
<rect x="184" y="54" width="166" height="124" rx="8" fill="#ecfdf5" stroke="#64748b"/>
<text x="93" y="74" font-weight="700">Image A</text><text x="267" y="74" font-weight="700">Image B</text>
<ellipse cx="93" cy="112" rx="30" ry="15" fill="#85a6cb" stroke="#456b99"/>
<circle cx="252" cy="112" r="7" fill="#087e6b"/><circle cx="282" cy="112" r="7" fill="#087e6b"/>
<path d="M252 92V99M282 92V99M252 95H282" stroke="#334155" fill="none"/>
<text x="93" y="144" font-weight="700">Une tache</text><text x="267" y="144" font-weight="700">Deux points</text>
<text x="93" y="164">Limite : 0,50 µm</text><text x="267" y="164">Limite : 0,20 µm</text>
<rect x="73" y="189" width="214" height="116" rx="8" fill="#f1f5f9" stroke="#64748b"/>
<text x="180" y="211" font-weight="700">Image A agrandie</text>
<ellipse cx="180" cy="247" rx="59" ry="26" fill="#85a6cb" stroke="#456b99"/>
<text x="180" y="290" font-weight="700">Toujours une seule tache</text>
<text x="180" y="323" font-size="12">Schéma de principe, non à l’échelle.</text>
</g>'''
    return fig(svg("Résolution de deux points, comparée à l’agrandissement d’une image", body, 337),
        "Dans ce modèle fictif, deux points espacés de 0,30 µm sont indiscernables si la limite vaut 0,50 µm, mais discernables si elle vaut 0,20 µm. Agrandir l’image A ne restitue pas les détails absents.")

def enrichir(c):
    if c["slug"] != "techniques-etude-cellule":
        return
    assert len(c["exercices"]) == 7
    c["retenir"].append("<strong>Résolution et grossissement :</strong> une limite de résolution plus petite permet de distinguer des détails plus rapprochés. Une barre d’échelle reste valable si elle est agrandie avec l’image.")
    c["sections"].extend([
      ("Résolution, grossissement et contraste", p("Le <strong>grossissement</strong> indique de combien l’objet paraît agrandi ; la <strong>limite de résolution</strong> est la plus petite distance à laquelle deux points voisins restent discernables dans les conditions du document. Plus cette distance est petite, plus les détails séparables sont fins. Le <strong>contraste</strong> est la différence d’intensité entre la structure et son fond : un détail peut être peu visible même si sa taille est suffisante.") + resolution() + p("Si l’on agrandit numériquement une image déjà enregistrée, on agrandit aussi ses taches : on ne gagne pas automatiquement d’information. La comparaison doit porter sur la limite annoncée et sur le contraste, pas seulement sur les dimensions affichées.")),
      ("Comparer deux reproductions d’une micrographie", T(["Copie fictive","Objet (mm)","Barre de 8 µm (mm)","Taille réelle (µm)"], [["A","30","12","20"],["B","45","18","20"]]) + p(r"Pour A : \(30/12\times 8=20\ \mathrm{µm}\). Pour B : \(45/18\times 8=20\ \mathrm{µm}\). Le rapport objet/barre est le même ; la cellule ne change pas de taille. Le grossissement imprimé ou affiché dépend du zoom. Si la barre n’a pas suivi le redimensionnement, le calcul devient invalide. Retenir que 1 mm = 1 000 µm et 1 µm = 1 000 nm.")),
      ("Du signal à une conclusion justifiée", T(["Document fictif","Observation","Conclusion prudente"], [["A","Région sombre, marqueur non précisé","Localisation d’un signal, identité inconnue"],["B","Marqueur spécifique X, signal localisé et absent chez le témoin","Présence de X dans cette région compatible avec les indices"],["C","Aucun signal détectable","X non détecté ; absence réelle non démontrée"]]) + p("Une photo ou une coupe ne montre qu’une partie des structures. Une zone sombre n’est pas à elle seule une preuve d’une molécule précise ni de son rôle. Distinguer <strong>observation</strong>, interprétation et limite du document. Un signal négatif peut simplement être inférieur au seuil de détection."))
    ])
    c["methode"].append("Pour comparer deux images : convertir les unités, calculer chaque rapport objet/barre, puis vérifier résolution, contraste et nature du document.")
    c["pieges"].append("Confondre absence de signal et absence certaine d’une molécule.")
    c["exercices"].extend([
       ("Deux points sont séparés de 350 nm. Dans un modèle fictif où le contraste est suffisant, le microscope A a une limite de résolution de 0,40 µm et B de 0,15 µm. Lequel peut les distinguer ? Un zoom de A change-t-il ce résultat ?", r"350 nm = 0,35 µm. Pour A, \(0{,}35<0{,}40\) : les points ne sont pas séparables. Pour B, \(0{,}35>0{,}15\) : ils sont séparables dans ce modèle. Agrandir l’image A ne récupère pas l’information perdue."),
       ("Une cellule mesure 27 mm sur une première reproduction, et 36 mm sur une deuxième. La même barre de 6 µm mesure respectivement 9 et 12 mm. Calculer la taille réelle de la cellule sur les deux images et expliquer le résultat.", r"Première image : \(27/9\times6=18\ \mathrm{µm}\). Deuxième : \(36/12\times6=18\ \mathrm{µm}\). L'objet et sa barre ont changé selon le même facteur ; la taille réelle reste <strong>18 µm</strong>."),
       ("Un document fictif montre des zones foncées dans le cytoplasme, mais le marqueur n’est pas identifié et aucun témoin n’est indiqué. Peut-on affirmer que ces zones contiennent une molécule donnée ? Et qu’une zone claire en est dépourvue ?", "Non. On observe une différence de contraste sans connaître la spécificité du marqueur ni le bruit de fond. Il manque des informations pour attribuer le signal à cette molécule ; une zone claire signifie seulement qu’aucun signal n’y est visible dans les conditions du document.")
    ])
    c["source"]+=' Repères scientifiques sur la microscopie : <a href="https://openstax.org/books/biology-2e/pages/4-1-studying-cells">OpenStax Biology 2e, § 4.1</a>. Schéma et dossiers fictifs.'
    assert len(c["exercices"]) == 10
