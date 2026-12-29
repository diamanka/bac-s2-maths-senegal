#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages Troisième – BFEM, sur le même chemin que le bac :
Troisième BFEM → liste des matières (même affichage que la seconde / la terminale)
→ matière → trois onglets : « Annales du BFEM », « Fiches de révision », « Exercices ».
Les sujets sont des liens vers les PDF d'origine, jamais recopiés.
"""
import pathlib, re, runpy

RACINE = pathlib.Path(__file__).resolve().parent.parent
BASE = RACINE / "college" / "bfem"
MARQUEUR = "/*BFEM-EXTRA*/"

# Sources vérifiées (en-tête lu, aucun contenu recopié).
# groupe : "1" = 1er groupe, "2" = 2e groupe, "r" = remplacement ; une liste séparée par des espaces si plusieurs.
SOURCES = {
    "education-civique": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet d’éducation civique", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/education-civique/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),
    ],
    "arabe": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet d’arabe (LV2)", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/arabe/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),
    ],
    "histoire-geographie": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet d’histoire et de géographie", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/histoire-geographie/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),
    ],
    "espagnol": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet d’espagnol", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/espagnol/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),
    ],
    "anglais": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet d’anglais", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/anglais/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),
    ],
    "mathematiques": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet de mathématiques", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/mathematiques/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),

    ],
    "svt": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet de SVT", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/svt/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),

        dict(annee="2018", groupe="r", session="Session de remplacement · octobre 2018", session_court="Remplacement",
             titre="Sujet de SVT", note="Session de remplacement, premier groupe, octobre 2018. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2018_octobre_remplacement.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Sujet-4-Octobre-2018-Remplacement.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2018", groupe="1", session="Session normale · octobre 2018", session_court="Normale",
             titre="Sujet de SVT", note="Session normale, premier groupe, octobre 2018. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2018_octobre_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Sujet-3-Octobre-2018-Normale.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2018", groupe="r", session="Session de remplacement · juillet 2018", session_court="Remplacement",
             titre="Sujet de SVT", note="Session de remplacement, premier groupe, juillet 2018. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2018_juillet_remplacement.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Sujet-2-Juillet-2018-Remplacement.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="1", session="Session normale · octobre 2015", session_court="Octobre 2015",
             titre="Sujet de SVT", note="BFEM session normale d’octobre 2015, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2015_octobre_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SESSION-NORMALE-DOCTOBRE-2015.pdf",
             corrige=dict(fichier="college/bfem/sujets/svt/2015_octobre_normale_corrige.pdf", note="Corrigé de la session normale d’octobre 2015, extrait du document AUF. Non officiel : document d’un tiers."), lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="1", session="Session normale · juillet 2015", session_court="Normale",
             titre="Sujet de SVT", note="BFEM 2015, session normale de juillet, sujet unique (sans correction). Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2015_juillet_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SESSION-NORMALE-DE-JUILLET-2015.pdf",
             corrige=dict(fichier="college/bfem/sujets/svt/2015_juillet_normale_corrige.pdf", note="Corrigé de la session normale de juillet 2015, extrait du document AUF. Non officiel : document d’un tiers."), lien="Ouvrir le sujet (PDF)"),
        dict(annee="2016", groupe="1", session="Session normale · octobre 2016", session_court="Octobre 2016",
             titre="Sujet de SVT", note="BFEM session normale d’octobre 2016, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2016_octobre_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SESSION-NORMALE-DOCTOBRE-2016.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2016", groupe="r", session="Session de secours · octobre 2016", session_court="Secours",
             titre="Sujet de SVT", note="BFEM secours d’octobre 2016, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2016_octobre_secours.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SECOURS-SESSION-DOCTOBRE-2016.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2016", groupe="1", session="Session normale · juillet 2016", session_court="Normale",
             titre="Sujet de SVT", note="BFEM 2016, session normale de juillet, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2016_juillet_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SESSION-NORMALE-DE-JUILLET-2016.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="1", session="Session normale · juillet 2017", session_court="Normale",
             titre="Sujet de SVT", note="BFEM 2017, session normale de juillet, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2017_normale.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-1-Session-de-juillet-2017.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2016", groupe="r", session="Session de secours · juillet 2016", session_court="Secours",
             titre="Sujet de SVT", note="BFEM 2016, session de secours de juillet, sujet unique. Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2016_secours.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-SESSION-DE-JUILLET-SECOURS-2016.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="r", session="Session de secours · juillet 2015", session_court="Secours",
             titre="Sujet de SVT", note="BFEM 2015, session de secours de juillet, sujet unique (sans correction). Durée 1 h 30, coefficient 2. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/svt/2015_secours_juillet_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015.pdf",
             corrige=dict(fichier="college/bfem/sujets/svt/2015_secours_juillet_corrige.pdf", note="Corrigé de la session de secours de juillet 2015, extrait du document AUF. Non officiel : document d’un tiers."), lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="1", session="Session normale d’octobre 2017", session_court="Octobre 2017",
             titre="Sujet de SVT", note="En-tête non vérifié : copie publiée par l’AUF, le titre du BFEM est lisible mais pas l’en-tête du ministère.",
             fichier="college/bfem/sujets/svt/2017_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-1-session-octobre-2017.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="r", session="Session de secours · juillet 2017", session_court="Secours juillet",
             titre="Sujet de SVT", note="En-tête non vérifié : copie publiée par l’AUF, le titre du BFEM est lisible mais pas l’en-tête du ministère.",
             fichier="college/bfem/sujets/svt/2017_remplacement_juillet_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-2-session-de-remplacement-de-juillet-2017.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="r", session="Session de secours · octobre 2017", session_court="Secours octobre",
             titre="Sujet de SVT", note="En-tête non vérifié : copie publiée par l’AUF, le titre du BFEM est lisible mais pas l’en-tête du ministère.",
             fichier="college/bfem/sujets/svt/2017_remplacement_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-2-session-remplacement-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
    ],
    "physique-chimie": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet de physique-chimie", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/physique-chimie/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),

    ],
    "francais": [
        dict(annee="2025", groupe="1", session="Composition · 1<sup>er</sup> groupe", session_court="Composition · 1<sup>er</sup> groupe",
             titre="Composition française", note="Copie DEXCO 2025, session normale, 1<sup>er</sup> groupe. Page 1/1 : composition française. Extraite sans retouche du fichier combiné déjà archivé ; le texte suivi de questions dispose de sa propre carte ci-dessous. Source : CEM Djibril Diaw.",
             fichier="college/bfem/sujets/francais/2025_composition_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None, corrige_redige="2025_normale_g1_sujet"),

    ],
}

# Matières : même liste que la seconde et la terminale (sans les LV2 de seconde, remplacées par la « deuxième langue »).
# Entrées ajoutées par lots : une fiche par sujet et par groupe.
N_OFF = "En-tête officiel visible sur la copie : République du Sénégal, ministère de l’Éducation nationale."
N_TAMPON = "Tampon « Ministère de l’Éducation nationale – Sénégal » visible sur la copie. Copie publiée par l’AUF."
N_AUF = "En-tête non vérifié : copie publiée par l’AUF, le titre du BFEM est lisible mais pas l’en-tête du ministère."
N_RES = ("Version retranscrite par RESAFAD – Sénégal (avec le soutien de l’OIF), sous licence CC BY-SA. "
         "Source non officielle : ce n’est pas la copie d’origine, la session et le groupe n’y sont pas précisés.")
U_AUF = "https://apprendre.auf.org/wp-content/uploads/2021/08/"
U_IGN = "http://ignace.lescigales.org/telechargement.html"
U_REU = "https://troisieme.reussite-sn.com/"
GR = {"1": "1<sup>er</sup> groupe", "2": "2<sup>e</sup> groupe", "r": "secours"}


# Scans complets récupérés après transcription, correction rédigée conservée par son identifiant.
_SCANS_ORIGINAUX = {
    ('francais', '2025_tsq_g1_transcrit.pdf'): ('2025_tsq_g1_sujet.pdf', 'Copie DEXCO 2025, session normale, 1<sup>er</sup> groupe. Texte suivi de questions, une page complète extraite sans retouche de la seconde page du fichier combiné déjà archivé. Source : CEM Djibril Diaw. Le corrigé ressaisi historique, non authentifié, et le corrigé rédigé non officiel sont distingués.', 'https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/'),
    ('histoire-geographie', '2024_g1_transcrit.pdf'): ('2024_g1_sujet.pdf', 'Copie DEXCO 2024, session normale, 1<sup>er</sup> groupe. Deux pages complètes de questions et documents, remises dans l’ordre sans retouche ; en-tête partiellement rogné en haut de la page 1, année confirmée par le pied de page et la page 2. Source : Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/42733-histoire-geographie-bfem-2026-senegal-prepa'),
    ('physique-chimie', '2024_g1_transcrit.pdf'): ('2024_g1_sujet.pdf', 'Copie DEXCO 2024, session normale, 1<sup>er</sup> groupe, deux pages complètes. Extraite sans retouche d’une compilation Épreuves et Corrigés. Le corrigé ressaisi historique est conservé. Précisions : 1.2.2, la réponse attendue dans cette liste est « alcynes » ; 1.2.4, l’égalité des quantités de matière vaut ici pour l’acide et la base monofonctionnels (proportions 1:1). Les produits corrosifs du sujet relèvent uniquement d’un exercice théorique ou d’une manipulation en laboratoire sous supervision du professeur.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/42735-physique-chimie-bfem-2026-senegal-prepa-annales'),
    ('mathematiques', '2024_g2_transcrit.pdf'): ('2024_g2_sujet.pdf', 'Copie de l’épreuve DEXCO 2024, session normale, 2<sup>e</sup> groupe. Deux pages complètes de questions ; haut de la première page rogné, année et en-tête confirmés à la page 2. Source : Le Petit Koldois. Le sujet et le corrigé ont été séparés sans retouche des pages.', 'https://www.lepetitkoldois.sn/second-groupe-bfem-2024'),
    ('francais', '2025_tsq_g2_transcrit.pdf'): ('2025_tsq_g2_sujet.pdf', 'Copie complète de l’épreuve DEXCO 2025, session normale, 2<sup>e</sup> groupe, une page. Texte d’Émile Zola (1891). Scan provenant d’Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/39897-texte-suivi-de-questions-bfem-2025-senegal-2e-groupe-portrait-vocabulaire-et-analyse-grammaticale'),
    ('mathematiques', '2024_g1_transcrit.pdf'): ('2024_g1_sujet.pdf', 'Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2024, 1<sup>er</sup> groupe, 2 pages. Scan provenant de Sama École. Corrigé rédigé non officiel.', 'https://samaecole.com/Maths/3eme/Sujet%20BFEM%202024.pdf'),
    ('physique-chimie', '2025_g2_transcrit.pdf'): ('2025_g2_sujet.pdf', 'Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2025, 2<sup>e</sup> groupe, 1 page. Scan provenant de Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/39898-physique-chimie-bfem-2025-senegal-2e-groupe'),
    ('francais', '2026_composition_transcrit.pdf'): ('2026_composition_sujet.pdf', 'Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2026, 1<sup>er</sup> groupe, 1 page. Scan provenant d’Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/43147-bfem-2026-epreuve-de-composition-francaise-pdf-sujet-officiel'),
    ('histoire-geographie', '2026_g1_transcrit.pdf'): ('2026_g1_sujet.pdf', 'Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2026, 1<sup>er</sup> groupe, 2 pages. Scan provenant d’Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/43146-bfem-2026-epreuve-d-histoire-geographie-pdf-sujet-officiel'),
    ('physique-chimie', '2026_g1_transcrit.pdf'): ('2026_g1_sujet.pdf', 'Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2026, 1<sup>er</sup> groupe, 2 pages. Scan provenant d’Épreuves et Corrigés. Corrigé rédigé non officiel.', 'https://epreuvesetcorriges.com/categories/senegal/examens/bfem/43149-bfem-2026-epreuve-de-physique-chimie-pdf-sujet-officiel'),
}

def _ajout(slug, annee, groupe, court, titre, fichier, note, url, corrige=None):
    e = dict(annee=annee, groupe=groupe, session=court, session_court=court, titre=titre, note=note,
             fichier=f"college/bfem/sujets/{slug}/{fichier}", url=url, lien=None)
    scan = _SCANS_ORIGINAUX.get((slug, fichier))
    if scan:
        nouveau, provenance, source = scan
        e.update(fichier=f"college/bfem/sujets/{slug}/{nouveau}", note=provenance, url=source,
                 session=court.replace("Transcription", "Copie d’origine"), session_court=court.replace("Transcription", "Copie d’origine"),
                 corrige_redige=pathlib.Path(fichier).stem)
        if (slug, fichier) == ('mathematiques', '2024_g2_transcrit.pdf'):
            e['corrige'] = dict(fichier='college/bfem/sujets/mathematiques/2024_g2_corrige_officiel.pdf', note='Corrigé officiel DEXCO, trois pages (1/3 à 3/3), extrait du même document, sans retouche des pages.')
            e['corrige_complementaire'] = True
    if corrige:
        e["corrige"] = corrige
    SOURCES[slug].append(e)


def _g(mois, g):
    return f"{mois} · {GR[g]}"


for _a, _mois, _g_, _f, _n, _u in [
    ("2017", "Juillet", "1", "2017_juillet_g1", N_AUF + " Le 2<sup>e</sup> groupe du même document porte le tampon du ministère.", "BFEM-2017-Mathematiques-juillet.pdf"),
    ("2017", "Juillet", "2", "2017_juillet_g2", N_TAMPON, "BFEM-2017-Mathematiques-juillet.pdf"),
    ("2017", "Octobre", "1", "2017_octobre_g1", N_AUF, "BFEM-2017-Mathematiques-octobre.pdf"),
    ("2017", "Octobre", "2", "2017_octobre_g2", N_AUF, "BFEM-2017-Mathematiques-octobre.pdf"),
    ("2016", "Juillet", "1", "2016_juillet_g1", N_AUF, "BFEM-2016-Mathematiques-juillet.pdf"),
    ("2016", "Juillet", "2", "2016_juillet_g2", N_AUF, "BFEM-2016-Mathematiques-juillet.pdf"),
    ("2016", "Octobre", "1", "2016_octobre_g1", N_AUF, "BFEM-2016-Mathematiques-octobre.pdf"),
    ("2016", "Octobre", "2", "2016_octobre_g2", N_AUF, "BFEM-2016-Mathematiques-octobre.pdf"),
    ("2015", "Juillet", "1", "2015_juillet_g1", N_AUF, "BFEM-2015-Mathematiques-G1-et-secours.pdf"),
    ("2015", "Juillet", "2", "2015_juillet_g2", N_AUF, "BFEM-2015-Mathematiques-remplacement.pdf"),
    ("2015", "Juillet", "r", "2015_juillet_secours", N_AUF, "BFEM-2015-Mathematiques-G1-et-secours.pdf"),
    ("2015", "Octobre", "1", "2015_octobre_g1", N_AUF, "BFEM-2015-Mathematiques-octobre.pdf"),
    ("2015", "Octobre", "2", "2015_octobre_g2", N_AUF, "BFEM-2015-Mathematiques-octobre.pdf"),
]:
    _ajout("mathematiques", _a, _g_, _g(_mois, _g_), "Sujet de mathématiques", _f + ".pdf", _n, U_AUF + _u,
           dict(fichier="college/bfem/sujets/mathematiques/2015_juillet_g1_corrige.pdf",
                note="Corrigé publié par l’IREMPT de l’UCAD (Dakar).") if _f == "2015_juillet_g1" else None)

for _a, _mois, _g_, _u in [
    ("2017", "Juillet", "1", "BFEM-2017-Physique-Chimie-juillet.pdf"), ("2017", "Juillet", "2", "BFEM-2017-Physique-Chimie-juillet.pdf"),
    ("2017", "Octobre", "1", "BFEM-2017-Physique-Chimie-octobre.pdf"), ("2017", "Octobre", "2", "BFEM-2017-Physique-Chimie-octobre.pdf"),
    ("2016", "Juillet", "1", "BFEM-2016-Physique-Chimie-juillet.pdf"), ("2016", "Juillet", "2", "BFEM-2016-Physique-Chimie-juillet.pdf"),
    ("2016", "Octobre", "1", "BFEM-2016-Physique-Chimie-octobre.pdf"), ("2016", "Octobre", "2", "BFEM-2016-Physique-Chimie-octobre.pdf"),
    ("2015", "Juillet", "1", "BFEM-2015-Physique-Chimie-G1-et-secours.pdf"), ("2015", "Juillet", "2", "BFEM-2015-Physique-Chimie-G2.pdf"),
    ("2015", "Juillet", "r", "BFEM-2015-Physique-Chimie-G1-et-secours.pdf"),
]:
    _f = f"{_a}_{_mois.lower()}_" + ("secours" if _g_ == "r" else "g" + _g_) + ".pdf"
    _ajout("physique-chimie", _a, _g_, _g(_mois, _g_), "Sujet de sciences physiques", _f, N_AUF, U_AUF + _u)

# Session normale 2021 (1er groupe) et histoire-géographie 2023 : en-tête et tampon du ministère lus sur les copies.
for _slug, _f, _c in [
    ("mathematiques", "2021_normale_g1", ""), ("svt", "2021_normale_g1", ""), ("physique-chimie", "2021_normale_g1", ""),
    ("anglais", "2021_normale_g1", ""), ("histoire-geographie", "2021_normale_g1", ""), ("education-civique", "2021_normale_g1", ""),
    ("francais", "2021_composition_g1", "Composition"), ("francais", "2021_tsq_g1", "Texte suivi de questions"), ("francais", "2021_dictee_g1", "Dictée"),
]:
    _ajout(_slug, "2021", "1", (_c + " · " if _c else "Normale · ") + GR["1"], "Sujet", _f + ".pdf", N_OFF, U_REU)
_ajout("histoire-geographie", "2023", "1", "Normale · " + GR["1"], "Sujet", "2023_normale_g1.pdf",
       N_OFF + " Tampon de la Direction des examens et concours.", "https://samabac.sn/bfem-2023-epreuve-histoire-geographie-1er-groupe")

# Retranscriptions RESAFAD – Sénégal, sans doublon avec les copies déjà publiées.
for _slug, _annees, _suffixe, _c in [
    ("mathematiques", "2019", "", "Sujet retranscrit"), ("physique-chimie", "2018 2019", "", "Sujet retranscrit"),
    ("svt", "2018 2019", "", "Sujet retranscrit"), ("espagnol", "2018 2019", "", "Sujet retranscrit"),
    ("anglais", "2016 2017 2018 2019", "", "Sujet retranscrit"), ("histoire-geographie", "2016 2017 2018 2019", "", "Sujet retranscrit"),
    ("education-civique", "2016 2017 2018 2019", "", "Sujet retranscrit"), ("francais", "2018 2019", "tsq_", "Texte suivi de questions"),
    ("francais", "2018", "orthographe_", "Dictée"),
]:
    for _a in _annees.split():
        _ajout(_slug, _a, "1", _c, "Sujet", f"{_a}_{_suffixe}resafad.pdf", N_RES, U_REU if _suffixe in ("composition_", "orthographe_") else U_IGN)

# Maths 2018 publiées par l'IREMPT de l'UCAD (en-tête de la Direction des examens et concours).
for _g_ in "12":
    _ajout("mathematiques", "2018", _g_, _g("Juillet", _g_), "Sujet", f"2018_juillet_g{_g_}.pdf",
           N_OFF + " Fichier publié par l’IREMPT de l’UCAD.", "https://irempt.ucad.sn/fr/bfem-1er-et-2-ieme-groupe-maths")

# Session 2024 : en-tête et tampon du ministère lus sur les photos publiées par concoursn.com.
for _slug, _g_, _c, _f in [
    ("francais", "1", "Composition", "2024_composition_g1"), ("francais", "1", "Texte suivi de questions", "2024_tsq_g1"),
    ("francais", "2", "Texte suivi de questions", "2024_tsq_g2"), ("espagnol", "1", "Normale", "2024_normale_g1"),
]:
    _ajout(_slug, "2024", _g_, _c + " · " + GR[_g_], "Sujet", _f + ".pdf", N_OFF + " Photo publiée par concoursn.com.", "https://concoursn.com/")

# Énoncés transcrits depuis sunudaara.com, copie d'origine non vue.
# SVT 2020 volontairement écarté : l'énoncé en ligne reprend celui de 2012 (sans doute un BFEM blanc).
N_TR = "En-tête non vérifié : énoncé transcrit depuis sunudaara.com, la copie d’origine n’a pas été vue. Transcription non officielle."
for _slug, _a, _g_, _c, _f in [
    ("mathematiques", "2023", "1", "Transcription · " + GR["1"], "2023_g1_transcrit"), ("mathematiques", "2022", "1", "Transcription", "2022_transcrit"),
    ("mathematiques", "2019", "2", "Transcription · " + GR["2"], "2019_g2_transcrit"),
    ("physique-chimie", "2022", "1", "Transcription", "2022_transcrit"),
    ("svt", "2022", "1", "Transcription", "2022_transcrit"),
]:
    _ajout(_slug, _a, _g_, _c, "Sujet", _f + ".pdf", N_TR, "https://www.sunudaara.com/")

# Français 2015 à 2017 : copies AUF découpées par épreuve. Le tampon du ministère est visible sur celles de 2017.
# Attention : dans l'adresse des fichiers AUF, le « ç » s'écrit c + cédille combinante (%CC%A7).
for _a, _mois, _fichier, _l in [
    ("2017", "Octobre", "BFEM-2017-Franc%CC%A7ais-octobre.pdf", "composition dictee tsq_g1 tsq_g2"),
    ("2017", "Juillet", "BFEM-2017-Franc%CC%A7ais-Juillet.pdf", "composition dictee tsq_g1 tsq_g2"),
    ("2016", "Octobre", "BFEM-2016-Franc%CC%A7ais-octobre.pdf", "composition dictee tsq_g1 tsq_g2"),
    ("2016", "Juillet", "BFEM-2016-Franc%CC%A7ais-Juillet.pdf", "composition dictee dictee_adaptee tsq_g1 tsq_g2"),
    ("2015", "Octobre", "BFEM-2015-Franc%CC%A7ais-octobre.pdf", "composition dictee tsq_g1 tsq_g2"),
    ("2015", "Juillet", "BFEM-2015-Franc%CC%A7ais-G1-et-secours-fin.pdf", "tsq_g2 tsq_secours"),
]:
    for _e in _l.split():
        _nom = {"composition": "Composition", "dictee": "Dictée", "dictee_adaptee": "Dictée adaptée", "tsq_g1": "Questions de texte · " + GR["1"],
                "tsq_g2": "Questions de texte · " + GR["2"], "tsq_secours": "Questions de texte · secours"}[_e]
        _ajout("francais", _a, "2" if _e == "tsq_g2" else "r" if _e == "tsq_secours" else "1", f"{_mois} · {_nom}", "Sujet",
               f"{_a}_{_mois.lower()}_{_e}.pdf", N_TAMPON if _a == "2017" else N_AUF, U_AUF + _fichier)

# Énoncés anciens transcrits.
_ajout("mathematiques", "2005", "1", "Juillet · transcription", "Sujet", "2005_juillet_transcrit.pdf",
       "En-tête non vérifié : énoncé transcrit d’après une copie consultable sur Scribd, sans l’en-tête du ministère. Transcription non officielle.",
       "https://fr.scribd.com/document/725026936/Epreuve-B-F-E-M-2005")
for _slug, _annees in [("mathematiques", "2014 2013 2012 2011 2010"), ("physique-chimie", "2014 2013 2012 2011 2010 2009 2008 2007 2006 2005"),
                       ("svt", "2014 2013 2012 2011 2010 2008 2005")]:
    for _a in _annees.split():
        _ajout(_slug, _a, "1", "Transcription", "Sujet", f"{_a}_transcrit.pdf", N_TR, "https://www.sunudaara.com/")


# Énoncés relus sur des copies tamponnées visibles en ligne mais non téléchargeables, puis ressaisis (figures redessinées).
N_VU = "Énoncé ressaisi d’après une copie consultable sur Scribd, où le tampon du ministère de l’Éducation nationale du Sénégal est visible. Transcription non officielle."
_S20 = "https://fr.scribd.com/document/948937788/BFEM-2020-TOUTES-LES-MATIERES-Scannes-779717304"
for _slug, _a, _c, _f, _u in [
    ("mathematiques", "2024", "", "2024_g1", "https://www.scribd.com/document/769729844/Epreuve-et-corrige-bfem-2024-mathematiques-1er-groupe"),
    ("mathematiques", "2020", "", "2020_g1", _S20),
    ("physique-chimie", "2024", "", "2024_g1", "https://www.scribd.com/document/1006027683/Epreuve-Bfem-2024-Physique-Chimie-1er-Groupe-copie"),
    ("physique-chimie", "2023", "", "2023_g1", "https://www.scribd.com/document/679095218/EPREUVE-BFEM-2023-PHYSIQUE-CHIMIE-SESSION-NORMALE-1ER-GROUPE-SENEGAL"),
    ("physique-chimie", "2020", "", "2020", _S20),
    ("svt", "2024", "", "2024_g1", "https://www.scribd.com/document/781630943/Bfem-2024-Svt"),
    ("svt", "2023", "", "2023_g1", "https://www.scribd.com/document/753412543/Bfem-2023-Epreuve-de-SVT"),
    ("svt", "2020", "", "2020", _S20),
    ("francais", "2020", "Composition · ", "2020_composition", _S20),
]:
    _ajout(_slug, _a, "1", _c + "Transcription · " + GR["1"], "Sujet", _f + "_transcrit.pdf", N_VU, _u)
# Énoncé de sunudaara daté 2020, différent de celui du 1er groupe (session normale) : session et groupe inconnus.
_ajout("mathematiques", "2020", "x", "Transcription · session et groupe non précisés", "Sujet", "2020_transcrit.pdf",
       "Ce n’est pas le sujet du 1<sup>er</sup> groupe de la session normale : le site d’origine ne précise ni la session ni le groupe. " + N_TR, "https://www.sunudaara.com/")

# Recueil public « Maths en herbe » 1990-2012 (esnmaths.wordpress.com), découpé par année.
# Les pages finales y sont mélangées : 1994 = p5+11, 1996 = p7+10, 1997 = p8+9, 1998 = p12+15, 2002 = p17+22, 2003 = p18+21, 2009 = p30+32.
_ESN = "https://esnmaths.wordpress.com/wp-content/uploads/2020/07/"
for _a in "2009 2008 2007 2006 2004 2003 2002 2001 2000 1999 1998 1997 1996 1995 1994 1993 1992 1991 1990".split():
    _n = "En-tête non vérifié : énoncé retapé dans le recueil « Maths en herbe », source non officielle."
    if _a in ("2008", "2009"):
        _n = "Énoncé retapé dans le recueil « Maths en herbe », source non officielle. Il concorde avec une photo de la copie d’examen, sans tampon visible."
    if _a == "2007":
        _n += " Le tableau des tailles, placé dans l’exercice 1, appartient à l’exercice 2."
    _n += f' <a href="{_ESN}correctionbfem1990-2012.pdf" rel="noopener" target="_blank">Corrigés en ligne, non officiels</a>.'
    _ajout("mathematiques", _a, "1", "Juillet", "Sujet", f"{_a}_recueil.pdf", _n, _ESN + "epreuvebfem1990-2012.pdf")

# Copies tamponnées lisibles en ligne sur allosujets.com (lecture seule, téléchargement non proposé) : ressaisies le 25/12/2026.
N_ALLO = "Énoncé ressaisi d’après une copie lisible sur allosujets.com, où le tampon du ministère de l’Éducation nationale du Sénégal est visible. Transcription non officielle."
_ALLO = "https://allosujets.com/sujet/"
_ajout("mathematiques", "2026", "1", "Transcription · " + GR["1"], "Sujet", "2026_g1_transcrit.pdf",
       "En-tête non vérifié : énoncé ressaisi d’après une transcription de fatelima.com, la copie d’origine n’a pas été vue. Transcription non officielle.", "https://www.fatelima.com/viewer/261/enonce")
for _slug, _a, _g_, _c, _f, _u in [
    ("physique-chimie", "2026", "1", "", "2026_g1", "8c993dd7-d4db-438a-b534-738ec814d6f7/sciences-physiques-bfem-2026-senegal"),
    ("physique-chimie", "2025", "2", "", "2025_g2", "4b1964b2-b6bd-48cd-9108-f306936e834f/sciences-physiques-bfem-2025-senegal"),
    ("svt", "2026", "1", "", "2026_g1", "2bfd6528-cd5c-4b09-805d-1736958da285/sciences-de-la-vie-et-de-la-terre-bfem-2026-senegal"),
    ("francais", "2026", "1", "Composition · ", "2026_composition", "a2cc3d3e-fba4-451a-a9ae-c9f4d9de7ad0/francais-bfem-2026-senegal"),
    ("francais", "2023", "1", "Composition · ", "2023_composition", "0dfe0dd9-cafd-43c7-be94-25100b8270fe/francais-bfem-2023-senegal"),
    ("francais", "2022", "1", "Composition · ", "2022_composition", "c2c627c3-1edb-438d-9523-c3d94a0a4cd4/francais-bfem-2022-senegal"),
]:
    _ajout(_slug, _a, _g_, _c + "Transcription · " + GR[_g_], "Sujet", _f + "_transcrit.pdf", N_ALLO, _ALLO + _u)

_ajout("anglais", "2022", "1", "Transcription · " + GR["1"], "Sujet", "2022_g1_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris : il se consulte sur la copie d’origine.", "https://www.scribd.com/document/608501065/Bfem-2022-Epreuve-d-Anglais-Lv1-Session-Normale-1er-Groupe-Senegal")

_SC = "https://www.scribd.com/document/"
_ajout("anglais", "2023", "1", "Transcription · " + GR["1"], "Sujet", "2023_g1_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris : il se consulte sur la copie d’origine.", _SC + "682121021/EPREUVE-BFEM-2023-ANGLAIS-LV1-SESSION-NORMALE-1ER-GROUPE-SENEGAL")
_ajout("education-civique", "2024", "1", "Transcription · " + GR["1"], "Sujet", "2024_g1_transcrit.pdf",
       N_VU + " Le document 2 du commentaire est résumé.", _SC + "781630915/BFEM-2024-E-ducation-civique")
_ajout("histoire-geographie", "2024", "1", "Transcription · " + GR["1"], "Sujet", "2024_g1_transcrit.pdf",
       N_VU + " Les longs textes d’auteurs sont résumés.", _SC + "781408702/Sujet-Du-1er-Groupe-Bfem-2024-Histoire-Geographie")

SOURCES.setdefault("facultatives", [])
SOURCES.setdefault("arabe", [])
_ajout("anglais", "2024", "1", "Transcription · " + GR["1"], "Sujet", "2024_g1_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris : il se consulte sur la copie d’origine.", _SC + "1051719032/BFEM-2024",
       dict(fichier="college/bfem/sujets/anglais/2024_g1_corrige_officiel_transcrit.pdf",
            note="Grille de correction de la Direction des examens et concours (« Answer key »), tampon visible sur la copie lue. Transcription non officielle."))
_ajout("facultatives", "2024", "1", "Transcription · " + GR["1"], "Économie familiale, dessin, musique", "2024_g1_transcrit.pdf",
       N_VU, _SC + "781640119/BFEM-2024-E-preuves-facultatives")
_ajout("arabe", "2024", "1", "LV2 · Transcription · " + GR["1"], "Sujet", "2024_g1_transcrit.pdf",
       N_VU + " Voyelles à vérifier sur la copie en cas de doute.", _SC + "1059793624/BFEM-Arabe-2024-LV2-1er-Groupe")
for _k, _t in (("texte", "Texte et questions"), ("composition", "Composition"), ("religion", "Éducation religieuse")):
    _ajout("arabe", "2024", "1", "Franco-arabe · " + _t, "Sujet", f"2024_franco_arabe_{_k}.pdf",
           N_VU + " Option franco-arabe. Voyelles à vérifier sur la copie en cas de doute.", _SC + "759538886/Bfem-Efa-2024")
_ajout("espagnol", "2023", "1", "Transcription · " + GR["1"], "Sujet", "2023_g1_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris.", _SC + "698277308/EPREUVE-BFEM-2023-ESPAGNOL-SENEGAL")
_ajout("espagnol", "2023", "2", "Transcription · " + GR["2"], "Sujet", "2023_g2_transcrit.pdf",
       "Énoncé ressaisi d’après une copie consultable sur Scribd, qui porte la mention « Direction des Examens et Concours BFEM 2023 ». Transcription non officielle. Le texte à lire n’est pas repris.", _SC + "890648387/Espagnol-2023-Et-2022")
_ajout("espagnol", "2022", "2", "Transcription · " + GR["2"], "Sujet", "2022_g2_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris.", _SC + "890648387/Espagnol-2023-Et-2022")

SOURCES.setdefault("allemand", [])
_N_REC = "Énoncé ressaisi d’après un recueil de professeur consultable sur Scribd. En-tête non vérifié : la copie d’origine n’a pas été vue. Transcription non officielle."
for _y, _u in (("2024", "892916049/Bfem-Maths-Second-Tour-2024"), ("2023", "754305456/BFEM-2EME-GROUPE-2021-2023"),
               ("2022", "754305456/BFEM-2EME-GROUPE-2021-2023"), ("2021", "754305456/BFEM-2EME-GROUPE-2021-2023")):
    _ajout("mathematiques", _y, "2", "Transcription · " + GR["2"], "Sujet", _y + "_g2_transcrit.pdf", N_VU, _SC + _u)
_ajout("physique-chimie", "2023", "2", "Transcription · " + GR["2"], "Sujet", "2023_g2_transcrit.pdf", N_VU, _SC + "892934497/BFEM-PC-2023-2er-tour")
for _y in ("2022", "2021", "2020", "2019", "2018"):
    _ajout("physique-chimie", _y, "2", "Transcription · " + GR["2"], "Sujet", _y + "_g2_transcrit.pdf",
           _N_REC + (" La courbe de l’exercice 4 manque." if _y == "2020" else ""), _SC + "729966505/EPREUVE-2nd-GROUPE-PC-BFEM")
_ajout("francais", "2023", "2", "Texte et questions · " + GR["2"], "Sujet", "2023_tsq_g2_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris.", _SC + "900533685/TSQ-BFEM-2023-2eme-Groupe")
_ajout("francais", "2022", "2", "Texte et questions · " + GR["2"], "Sujet", "2022_tsq_g2_transcrit.pdf",
       N_VU + " Le texte à lire n’est pas repris.", _SC + "900673508/TSQ-BFEM-2022-2eme-Groupe")
_ajout("allemand", "2022", "1", "Transcription · " + GR["1"], "Sujet, page 1 sur 2", "2022_g1_page1_transcrit.pdf",
       "Énoncé ressaisi d’après une photo tamponnée publiée sur gauthmath.com. La page 2 n’a pas été trouvée. Transcription non officielle.",
       "https://www.gauthmath.com/solution/1803467194078213/BREVET-DE-FIN-D-TUDES-MOYENNES-B-F-E-M-SESSION-NORMALE-PREMIER-GROUPE-D-PREUVE-P")

# Fonds du RESAFAD – Sénégal (CC BY-SA), repris de l'archive publique web.archive.org : le site d'origine a été piraté, ne pas le lier.
for _s in ("italien", "portugais", "russe", "latin", "grec", "technologie"):
    SOURCES.setdefault(_s, [])
N_ARC = N_RES + " Fichier repris de l’archive publique du site du RESAFAD."
for _s, _a, _c, _f, _o in [
    ('francais', '2005', 'Composition', '2005_composition_resafad.pdf', '2005_comp_franc'),
    ('francais', '2005', 'Dictée', '2005_orthographe_resafad.pdf', '2005_ortho'),
    ('francais', '2005', 'Texte suivi de questions', '2005_tsq_resafad.pdf', '2005_text_quest'),
    ('francais', '2006', 'Composition', '2006_composition_resafad.pdf', '2006_comp_franc'),
    ('histoire-geographie', '2006', 'Sujet retranscrit', '2006_resafad.pdf', '2006_hg'),
    ('francais', '2006', 'Dictée', '2006_orthographe_resafad.pdf', '2006_ortho'),
    ('francais', '2006', 'Texte suivi de questions', '2006_tsq_resafad.pdf', '2006_text_quest'),
    ('francais', '2007', 'Composition', '2007_composition_resafad.pdf', '2007_comp_franc'),
    ('francais', '2007', 'Dictée', '2007_orthographe_resafad.pdf', '2007_ortho'),
    ('francais', '2008', 'Composition', '2008_composition_resafad.pdf', '2008_comp_franc'),
    ('histoire-geographie', '2008', 'Sujet retranscrit', '2008_resafad.pdf', '2008_hg'),
    ('francais', '2008', 'Texte suivi de questions', '2008_tsq_resafad.pdf', '2008_text_quest'),
    ('anglais', '2009', 'Sujet retranscrit', '2009_resafad.pdf', '2009_anglais'),
    ('histoire-geographie', '2009', 'Sujet retranscrit', '2009_resafad.pdf', '2009_hg'),
    ('francais', '2009', 'Dictée', '2009_orthographe_resafad.pdf', '2009_ortho'),
    ('svt', '2009', 'Sujet retranscrit', '2009_resafad.pdf', '2009_svt'),
    ('francais', '2009', 'Texte suivi de questions', '2009_tsq_resafad.pdf', '2009_text_quest'),
    ('education-civique', '2010', 'Sujet retranscrit', '2010_resafad.pdf', '2010_IC'),
    ('anglais', '2010', 'Sujet retranscrit', '2010_resafad.pdf', '2010_anglais'),
    ('francais', '2010', 'Composition', '2010_composition_resafad.pdf', '2010_comp_franc'),
    ('facultatives', '2010', 'Économie familiale (épreuve particulière)', '2010_eco_familiale_resafad.pdf', '2010_eco_fam'),
    ('facultatives', '2010', 'Sujet retranscrit', '2010_resafad.pdf', '2010_facult'),
    ('histoire-geographie', '2010', 'Sujet retranscrit', '2010_resafad.pdf', '2010_hg'),
    ('francais', '2010', 'Dictée', '2010_orthographe_resafad.pdf', '2010_ortho'),
    ('francais', '2010', 'Texte suivi de questions', '2010_tsq_resafad.pdf', '2010_text_quest'),
    ('anglais', '2011', 'Sujet retranscrit', '2011_resafad.pdf', '2011_anglais'),
    ('francais', '2011', 'Composition', '2011_composition_resafad.pdf', '2011_comp_franc'),
    ('histoire-geographie', '2011', 'Sujet retranscrit', '2011_resafad.pdf', '2011_hg'),
    ('francais', '2011', 'Texte suivi de questions', '2011_tsq_resafad.pdf', '2011_text_quest'),
    ('education-civique', '2012', 'Sujet retranscrit', '2012_resafad.pdf', '2012_IC'),
    ('anglais', '2012', 'Sujet retranscrit', '2012_resafad.pdf', '2012_anglais'),
    ('francais', '2012', 'Composition', '2012_composition_resafad.pdf', '2012_comp_franc'),
    ('facultatives', '2012', 'Économie familiale (épreuve particulière)', '2012_eco_familiale_resafad.pdf', '2012_eco_fam'),
    ('facultatives', '2012', 'Sujet retranscrit', '2012_resafad.pdf', '2012_facult'),
    ('histoire-geographie', '2012', 'Sujet retranscrit', '2012_resafad.pdf', '2012_hg'),
    ('francais', '2012', 'Dictée', '2012_orthographe_resafad.pdf', '2012_ortho'),
    ('francais', '2012', 'Texte suivi de questions', '2012_tsq_resafad.pdf', '2012_text_quest'),
    ('education-civique', '2013', 'Sujet retranscrit', '2013_resafad.pdf', '2013_IC'),
    ('anglais', '2013', 'Sujet retranscrit', '2013_resafad.pdf', '2013_anglais'),
    ('francais', '2013', 'Composition', '2013_composition_resafad.pdf', '2013_comp_franc'),
    ('francais', '2013', 'Texte suivi de questions', '2013_tsq_resafad.pdf', '2013_text_quest'),
    ('education-civique', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_IC'),
    ('education-civique', '2014', 'Variante', '2014_variante_resafad.pdf', '2014_aec'),
    ('allemand', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_allemand'),
    ('anglais', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_anglais'),
    ('arabe', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_arabe'),
    ('francais', '2014', 'Texte suivi de questions, variante', '2014_tsq_variante_resafad.pdf', '2014_atsq'),
    ('francais', '2014', 'Composition', '2014_composition_resafad.pdf', '2014_comp_franc'),
    ('facultatives', '2014', 'Économie familiale (épreuve particulière)', '2014_eco_familiale_resafad.pdf', '2014_eco_fam'),
    ('espagnol', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_espagnol'),
    ('facultatives', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_facult'),
    ('grec', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_grec'),
    ('histoire-geographie', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_hg'),
    ('italien', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_italien'),
    ('latin', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_latin'),
    ('francais', '2014', 'Dictée', '2014_orthographe_resafad.pdf', '2014_ortho'),
    ('portugais', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_portugais'),
    ('russe', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_russe'),
    ('technologie', '2014', 'Sujet retranscrit', '2014_resafad.pdf', '2014_technologie'),
    ('francais', '2014', 'Texte suivi de questions', '2014_tsq_resafad.pdf', '2014_text_quest'),
    ('education-civique', '2015', 'Sujet retranscrit', '2015_resafad.pdf', '2015_IC'),
    ('anglais', '2015', 'Sujet retranscrit', '2015_resafad.pdf', '2015_anglais'),
    ('francais', '2015', 'Composition', '2015_composition_resafad.pdf', '2015_comp_franc'),
    ('facultatives', '2015', 'Économie familiale (épreuve particulière)', '2015_eco_familiale_resafad.pdf', '2015_eco_fam'),
    ('histoire-geographie', '2015', 'Sujet retranscrit', '2015_resafad.pdf', '2015_hg'),
    ('francais', '2015', 'Texte suivi de questions', '2015_tsq_resafad.pdf', '2015_text_quest'),
    ('facultatives', '2017', 'Sujet retranscrit', '2017_resafad.pdf', '2017_facult'),
    ('francais', '2018', 'Composition', '2018_composition_resafad.pdf', '2018_comp_franc'),
    ('facultatives', '2018', 'Sujet retranscrit', '2018_resafad.pdf', '2018_facult'),
    ('francais', '2019', 'Composition', '2019_composition_resafad.pdf', '2019_comp_franc'),
    ('facultatives', '2019', 'Économie familiale (épreuve particulière)', '2019_eco_familiale_resafad.pdf', '2019_eco_fam'),
    ('facultatives', '2019', 'Sujet retranscrit', '2019_resafad.pdf', '2019_facult'),
]:
    _e = {'2005_text_quest': '2006', '2010_IC': '2012', '2010_anglais': '2011', '2010_facult': '2012', '2010_text_quest': '2012'}.get(_o)
    _ajout(_s, _a, "1", _c, "Sujet", _f,
           N_ARC + (f" Année à vérifier : le titre imprimé porte {_e}, le classement du RESAFAD indique {_a}." if _e else "")
           + (" Épreuve différente de celle des autres candidats, sans doute destinée à l’option franco-arabe." if "variante" in _f else ""),
           f"https://web.archive.org/web/2017/http://www.troisieme.examen.sn/bfem/{_a}/{_o}.pdf")
for _s, _a, _g_, _c, _f, _x, _u in [
    ("histoire-geographie", "2022", "1", "", "2022_g1", " Les extraits de sites web sont résumés.", "1684f7f4-9a97-40da-bcb7-200abd0d791c/histoire-geographie-bfem-2022-senegal"),
    ("histoire-geographie", "2026", "1", "", "2026_g1", " Les extraits de presse sont résumés.", "d3060212-ed02-4ef4-afc8-1459023d0bdb/histoire-geographie-bfem-2026-senegal"),
    ("anglais", "2026", "1", "", "2026_g1", " Le texte à lire est résumé.", "cb6f176a-7eb7-420b-85e8-a058278872c6/anglais-bfem-2026-senegal"),
    ("facultatives", "2023", "1", "", "2023_g1", "", "4839a09a-5500-402c-8e22-927ecdafe3ac/economie-familiale-dessin-musique-bfem-2023-senegal"),
    ("francais", "2022", "1", "Texte suivi · ", "2022_tsq_g1", " Le texte d’auteur est résumé.", "6a3235c0-c9ab-459e-8c5f-3fcef61d48f8/texte-suivi-de-questions-bfem-2022-senegal"),
    ("francais", "2023", "1", "Texte suivi · ", "2023_tsq_g1", " Le texte d’auteur est résumé.", "71e357ac-b6c4-4932-928a-a5abf1e69f0c/texte-suivi-de-questions-bfem-2023-senegal"),
    ("francais", "2026", "1", "Texte suivi · ", "2026_tsq_g1", " Le texte d’auteur est résumé.", "d1ede464-e523-4cd5-b217-7d74b3d00497/texte-suivi-de-questions-bfem-2026-senegal"),
    ("francais", "2025", "2", "Texte suivi · ", "2025_tsq_g2", "", "ce085b2e-e13d-4872-b918-60e88e9978eb/texte-suivi-de-questions-bfem-2025-senegal"),
]:
    if _s == "francais" and _f == "2026_tsq_g1":
        _ajout(_s, _a, _g_, _c + "Copie d’origine · " + GR[_g_], "Sujet", "2026_tsq_g1_sujet.pdf",
               "Copie complète de l’épreuve du ministère de l’Éducation nationale (DEXCO) : session normale 2026, 1<sup>er</sup> groupe, page 1/1. Scan provenant d’Épreuves et Corrigés. Corrigé rédigé non officiel.",
               "https://epreuvesetcorriges.com/categories/senegal/examens/bfem/43151-bfem-2026-epreuve-de-texte-suivi-de-questions-pdf-sujet-officiel")
        SOURCES[_s][-1]["corrige_redige"] = "2026_tsq_g1_transcrit"
    else:
        _ajout(_s, _a, _g_, _c + "Transcription · " + GR[_g_], "Sujet", _f + "_transcrit.pdf", N_ALLO + _x, _ALLO + _u)


# Lot du 25/12/2026 : recueil de M. A. K. Diop (Thiès), blog de M. Diop (Linguère), BFEM 2020 tamponné, liste de compositions.
_THI = "https://fr.scribd.com/doc/50152334/Quelques-epreuves-du-BFEM-de-2000-a-2010"
N_THI = "Énoncé ressaisi d’après un recueil d’épreuves de M. A. K. Diop, professeur au CEM de FAHU (Thiès). En-tête officiel non vérifié. Transcription non officielle."
N_BLG = "Énoncé ressaisi d’après le blog d’un professeur d’anglais du lycée Alboury Ndiaye (Linguère). En-tête officiel non vérifié. Le texte à lire est résumé. Transcription non officielle."
_BLG = "http://mrdiop.blogspot.com/2009/"
for _a, _u in (("2000", "06/epreuve-bfem-2000.html"), ("2003", "05/epreuve-et-corrige-du-bfem-2003.html"), ("2004", "05/epreuve-du-bfem-2004.html"), ("2008", "06/epreuve-bfem-2008.html")):
    _ajout("anglais", _a, "x", "Transcription · groupe non précisé", "Sujet", f"{_a}_transcrit.pdf", N_BLG, _BLG + _u)
_ajout("anglais", "2006", "x", "Transcription · groupe non précisé", "Sujet", "2006_transcrit.pdf", N_BLG, "http://mrdiop.blogspot.com/2010/03/epreuve-bfem-2006.html")
_ajout("anglais", "2020", "1", "Transcription", "Sujet", "2020_transcrit.pdf", N_VU + " Le texte à lire est résumé.", _SC + "831391613/Anglais-BFEM-2020")
for _a in "2002 2003 2004 2005".split():
    _ajout("histoire-geographie", _a, "x", "Transcription · groupe non précisé", "Sujet", f"{_a}_transcrit.pdf",
           N_THI + " Les extraits de documents sont résumés." + (" Le commentaire d’histoire manque dans le recueil." if _a == "2005" else ""), _THI)
for _a in "2001 2002 2003 2004 2007".split():
    _ajout("francais", _a, "x", "Texte suivi · Transcription", "Sujet", f"{_a}_tsq_transcrit.pdf", N_THI + " Le texte d’auteur est résumé.", _THI)
for _a in "2000 2001 2003 2004".split():
    _ajout("francais", _a, "x", "Composition · Transcription", "Sujet", f"{_a}_composition_transcrit.pdf", N_THI, _THI)
for _a in "1992 1993".split():
    _ajout("francais", _a, "x", "Composition · Transcription · un seul sujet", "Sujet", f"{_a}_composition_transcrit.pdf",
           "Énoncé ressaisi d’après une liste de sujets de composition consultable sur Scribd. En-tête officiel non vérifié. Transcription non officielle.", _SC + "786500867/BFEM-sujets-de-DISSERTATIONS")
for _a in "2000 2001 2003 2004 2008 2019 2020 2023 2024 2025 2026".split():
    _ajout("francais", _a, "x" if _a < "2019" or _a == "2020" else "1", "Dictée · Références du texte", "Références", "2000_2020_dictees_references.pdf",
           "Titre, auteur et livre des dictées de 2000 à 2026. Le texte n’est pas repris, car il est protégé par le droit d’auteur.", _S20 if _a == "2020" else _THI if _a < "2019" else "https://allosujets.com/pays/senegal/bfem/dictee")
for _s, _c, _f, _x in (
    ("histoire-geographie", "Transcription", "2020_transcrit.pdf", " Les extraits sont résumés. La partie géographie manque dans la copie lue."),
    ("education-civique", "Transcription", "2020_transcrit.pdf", " Le document du commentaire est résumé."),
    ("education-civique", "Option franco-arabe · Transcription", "2020_franco_arabe_transcrit.pdf", " Épreuve facultative de l’option franco-arabe."),
    ("francais", "Texte suivi · Transcription", "2020_tsq_transcrit.pdf", " Le texte d’auteur est résumé."),
    ("espagnol", "Transcription", "2020_transcrit.pdf", " Le texte à lire est résumé."),
    ("arabe", "LV2 · Transcription", "2020_transcrit.pdf", " Voyelles à vérifier sur la copie en cas de doute."),
    ("arabe", "Franco-arabe · Composition", "2020_franco_arabe_composition.pdf", " Voyelles à vérifier sur la copie en cas de doute."),
    ("arabe", "Franco-arabe · Éducation religieuse", "2020_franco_arabe_religion.pdf", " Voyelles et verset à vérifier."),
    ("anglais", "Épreuve facultative · Transcription", "2020_facultatif_transcrit.pdf", " La page 3 (rédaction) manque dans la copie lue."),
):
    _ajout(_s, "2020", "1", _c, "Sujet", _f, N_VU + _x, _S20)


# Suite du 25/12/2026 : physique-chimie 1997 à 2004, SVT et corrigés officiels.
_CIS = _SC + "762227155/recueil-de-bfem-2000-a-2010"
N_CIS = "Énoncé ressaisi d’après un recueil du site cissdoro.e-monsite.com. En-tête officiel non vérifié. Transcription non officielle."
for _a in "2000 2002 2003 2004".split():
    _ajout("physique-chimie", _a, "x", "Transcription · groupe non précisé", "Sujet", f"{_a}_transcrit.pdf", N_CIS, _CIS)
_ajout("physique-chimie", "2010", "2", "Transcription · " + GR["2"], "Sujet", "2010_g2_transcrit.pdf", N_CIS, _CIS)
_ajout("physique-chimie", "1997", "x", "Transcription · groupe non précisé", "Sujet", "1997_transcrit.pdf",
       "Énoncé ressaisi d’après une fiche de M. P. I. Thiam, formateur au CRFPE de Tambacounda. En-tête officiel non vérifié. Transcription non officielle.", "https://fr.scribd.com/document/503409872/bfem-1997-1")
_ajout("svt", "2022", "2", "Transcription · " + GR["2"], "Sujet", "2022_g2_transcrit.pdf", N_VU, _SC + "893330635/Bfem-Svt-2022-Deuxieme-Groupe")
_ajout("svt", "2025", "2", "Corrigé seul · " + GR["2"], "Corrigé", "2025_g2_corrige_transcrit.pdf",
       "Corrigé ressaisi d’après un document à l’en-tête du ministère. Le sujet n’a pas encore été retrouvé. Transcription non officielle.", "https://fr.scribd.com/document/895738941/Corrige-BFEM-Juillet-2025-2nd-Tour")
_ajout("francais", "2025", "1", "Texte suivi · Transcription · " + GR["1"], "Sujet", "2025_tsq_g1_transcrit.pdf",
       N_VU + " Le texte d’auteur est résumé.", _SC + "895918599/epreuves-BFEM-2025-texte-suivi-de-questions",
       dict(fichier="college/bfem/sujets/francais/2025_tsq_g1_corrige_transcrit.pdf", note="Corrigé ressaisi. En-tête officiel non vérifié."))
SOURCES["francais"][-1]["corrige_redige"] = "2025_tsq_g1_sujet"
SOURCES["francais"][-1]["corrige_complementaire"] = True
_COFF = "Corrigé officiel ressaisi d’après une copie qui porte le tampon de la Direction des examens et concours. Transcription non officielle."
for _s, _f, _k, _n in (
    ("mathematiques", "2022_transcrit", "2022_g1_corrige_officiel_transcrit", _COFF),
    ("svt", "2021_normale_g1", "2021_g1_corrige_officiel_transcrit", _COFF),
    ("mathematiques", "2021_normale_g1", "2021_g1_corrige_officiel_transcrit", _COFF),
    ("physique-chimie", "2024_g1_transcrit", "2024_g1_corrige_officiel_transcrit", _COFF),
    ("physique-chimie", "2022_transcrit", "2022_g1_corrige_officiel_transcrit", _COFF),
    ("svt", "2025_normale_g1_sujet", "2025_g1_corrige_transcrit", "Corrigé ressaisi d’après un document à l’en-tête du ministère, sans tampon visible. Transcription non officielle."),
):
    _sujet_pdf = _SCANS_ORIGINAUX.get((_s, _f + ".pdf"), (_f + ".pdf",))[0]
    _e = [e for e in SOURCES[_s] if e["fichier"].endswith("/" + _sujet_pdf)]
    assert len(_e) == 1 and not _e[0].get("corrige"), (_s, _f, len(_e))
    _e[0]["corrige"] = dict(fichier=f"college/bfem/sujets/{_s}/{_k}.pdf", note=_n)


_E07 = "https://www.scribd.com/doc/3136076/EPREUVES-BFEM-2007"
N_E07 = "Énoncé ressaisi d’après une copie scannée consultable sur Scribd, sans tampon visible. En-tête officiel non vérifié. Transcription non officielle."
_ajout("anglais", "2007", "x", "LV1 · Transcription", "Sujet", "2007_transcrit.pdf", N_E07 + " Le texte à lire est résumé.", _E07)
_ajout("svt", "2007", "x", "Juillet · Transcription", "Sujet", "2007_transcrit.pdf", N_E07 + " Schéma redessiné.", _E07)

_ajout("mathematiques", "2025", "2", "Transcription · " + GR["2"], "Sujet", "2025_g2_transcrit.pdf",
       "Énoncé ressaisi d’après une photo publiée sur Facebook, tampon du ministère visible. Une réponse coupée (question 6, réponse C). Transcription non officielle.",
       "https://www.facebook.com/100066955256045/posts/1059056903002808/")

_ajout("technologie", "2021", "x", "Éducation technologique · Transcription", "Sujet", "2021_transcrit.pdf", "Énoncé ressaisi d’après deux photos complètes, tampon du ministère visible. Transcription non officielle.",
       "https://www.facebook.com/mesenegal/posts/997049414392635/")

_ajout("education-civique", "2026", "1", "Transcription · " + GR["1"], "Sujet", "2026_g1_transcrit.pdf",
       "Énoncé ressaisi d’après une copie publiée sur Facebook, tampon du ministère visible. Les deux documents sont résumés. Transcription non officielle.",
       "https://www.facebook.com/EcolesAuSenegal/posts/1754328563363093/")

_ajout("francais", "2021", "2", "Texte et questions · " + GR["2"], "Sujet", "2021_tsq_g2_transcrit.pdf",
       N_VU + " Le texte à lire est résumé.", _SC + "753864101/TSQ-2nd-Tour-BFEM-2021")
_ajout("arabe", "2021", "1", "LV2 · Transcription · " + GR["1"], "Sujet", "2021_g1_transcrit.pdf",
       "Énoncé ressaisi d’après deux photos d’une copie, tampon du ministère visible. Voyelles à vérifier en cas de doute. Transcription non officielle.",
       "https://www.facebook.com/mesenegal/posts/996816211082622/")
_ajout("arabe", "2021", "2", "LV2 · Transcription · " + GR["2"], "Sujet", "2021_g2_transcrit.pdf",
       N_VU + " Voyelles à vérifier sur la copie en cas de doute.", _SC + "893314181/BFEM-2021-2nd-Tour")

_FA24 = _SC + "756947217/Corriges-Svt-Pc-Et-Tsq-Pour-Option-Franco-Arabe"
_ajout("svt", "2024", "2", "Copie d’origine · " + GR["2"], "Sujet", "2024_g2_sujet.pdf",
       "Copie DEXCO 2024, session normale, 2<sup>e</sup> groupe : deux pages, schéma et carte complets. Source : Le Petit Koldois. Attention : le corrigé ressaisi indique F vrai à l’exercice 3, mais la dorsale entre l’Afrique et l’Amérique crée de la croûte océanique ; F est donc faux selon le document. Voir les explications détaillées ci-dessous.",
       "https://www.lepetitkoldois.sn/second-groupe-bfem-2024", dict(fichier="college/bfem/sujets/svt/2024_g2_corrige_officiel_transcrit.pdf", note=_COFF + " Document historique conservé tel quel ; le sujet a été retrouvé depuis. Lire la précision sur les réponses D et F dans le corrigé détaillé."))
SOURCES['svt'][-1]['corrige_complementaire'] = True
_ajout("physique-chimie", "2024", "2", "Transcription · " + GR["2"], "Énoncé et corrigé", "2024_g2_corrige_officiel_transcrit.pdf", _COFF + " Il reprend l’énoncé.", _FA24)
_ajout("francais", "2024", "2", "Option franco-arabe · Corrigé seul · " + GR["2"], "Corrigé du texte suivi de questions", "2024_tsq_g2_franco_arabe_corrige_transcrit.pdf",
       _COFF + " Le texte est résumé. La feuille de questions n’a pas encore été retrouvée.", _FA24)

_AR = _SC + "1058184403/LV2-Arabe-BFEM"
for _y, _g_, _c, _f, _n in (
    ("2018", "x", "Facultatif", "2018_facultatif", ""), ("2018", "1", "Sujet A", "2018_g1_a", " Deux sujets circulent pour ce groupe."), ("2018", "1", "Sujet B", "2018_g1_b", " Deux sujets circulent pour ce groupe."),
    ("2018", "2", "", "2018_g2", ""), ("2019", "1", "", "2019_g1", ""), ("2020", "2", "", "2020_g2", ""),
    ("2021", "2", "Remplacement, page 1 sur 2", "2021_remplacement_g2_page1", " La page 2 n’a pas encore été retrouvée."),
    ("2022", "1", "", "2022_g1", ""), ("2022", "2", "", "2022_g2", ""), ("2023", "1", "", "2023_g1", " La copie ne précise pas le groupe."), ("2023", "2", "", "2023_g2", ""),
):
    _ajout("arabe", _y, _g_, " · ".join(x for x in ("LV2", _c, "Transcription", GR.get(_g_, "")) if x), "Sujet", _f + "_transcrit.pdf",
           N_VU + " Voyelles à vérifier sur la copie en cas de doute." + _n, _AR)

# Lot du 25 décembre 2026 (archives de reseauscolaire.com) : à garder ici, sinon la page l'oublie à la génération suivante.
_RSC = "https://reseauscolaire.com/"
_OFF = "En-tête officiel visible sur la copie : République du Sénégal, ministère de l’Éducation nationale."
for _s, _y, _f, _t in (("mathematiques", "2021", "2021_normale_g2", "2021_g2_transcrit"), ("mathematiques", "2022", "2022_normale_g2", "2022_g2_transcrit"),
                       ("mathematiques", "2023", "2023_normale_g2", "2023_g2_transcrit"), ("svt", "2022", "2022_normale_g2", "2022_g2_transcrit"),
                       ("francais", "2021", "2021_tsq_g2", "2021_tsq_g2_transcrit")):
    SOURCES[_s] = [e for e in SOURCES[_s] if not (e.get("fichier") or "").endswith(f"/{_s}/{_t}.pdf")]
    _ajout(_s, _y, "2", ("Texte et questions · " if _s == "francais" else "Normale · ") + GR["2"], "Sujet", _f + ".pdf",
           _OFF + f' <a href="../sujets/{_s}/{_t}.pdf">Version retapée (PDF)</a>', _RSC)
for _y in ("2018", "2019"):
    _ajout("svt", _y, "2", "Juillet · " + GR["2"], "Sujet", _y + "_juillet_g2.pdf", _OFF, _RSC)
_ajout("espagnol", "2017", "2", "Juillet · " + GR["2"], "Sujet", "2017_juillet_g2.pdf", "Tampon « Direction des examens et concours, Sénégal » visible sur la copie.", _RSC)
_MB = "Énoncé ressaisi d’après un recueil de M. Saliou Mbodji, professeur au CEM Mourath Ndaw. En-tête officiel non vérifié. Transcription non officielle."
for _y in "2014 2013 2011 2009 2008 2007 2006 2005".split():
    _ajout("physique-chimie", _y, "2", "Transcription · " + GR["2"], "Sujet", _y + "_g2_transcrit.pdf", _MB, _RSC)
for _g_, _m in (("2", "Juillet"), ("1", "Octobre"), ("2", "Octobre")):
    _ajout("physique-chimie", "2012", _g_, f"{_m} · Transcription · " + GR[_g_], "Sujet", f"2012_{_m.lower()}_g{_g_}_transcrit.pdf", _MB, _RSC)
for _y in "2001 1999 1998 1996 1995".split():
    _ajout("physique-chimie", _y, "x", "Transcription · groupe non précisé", "Sujet", _y + "_transcrit.pdf", _MB, _RSC)

MATIERES = [
    ("mathematiques", "Mathématiques", "📐", "1b5fc4", "2367c3", "∑ π ∞ ∫ √x dx x² + y²", "Algèbre, géométrie, statistiques et proportionnalité."),
    ("physique-chimie", "Physique-Chimie", "⚗️", "4a3fb5", "7658b7", "F = m·a E = mc² ⚛ λ Ω", "Électricité, mécanique, chimie et lois de la matière. Parcours sans deuxième langue."),
    ("svt", "SVT", "🧬", "217945", "2b773d", "🧬 🌿 ADN · ARN 🔬", "Corps humain, génétique, écologie et géologie."),
    ("francais", "Français", "📖", "3949ab", "ae2857", "lecture · grammaire · dictée", "Lecture, grammaire, production écrite et dictée."),
    ("anglais", "Anglais", "🇬🇧", "1b2a49", "c0392b", "grammar · vocabulary", "Compréhension, expression écrite, grammaire et vocabulaire."),
    ("histoire-geographie", "Histoire-Géographie", "🌍", "8a5208", "ac5207", "histoire · cartes · territoires", "Grandes périodes de l’histoire, cartes et territoires."),
    ("education-civique", "Éducation civique", "🏛️", "2e7d32", "2b773d", "citoyen · droits · devoirs", "Institutions, droits et devoirs du citoyen."),
    ("arabe", "Arabe", "🕌", "6d4c41", "74564c", "العربية · langue", "Langue arabe (LV2)."),
    ("allemand", "Allemand", "🇩🇪", "212121", "b71c1c", "Deutsch · Sprache", "Deuxième langue vivante : allemand."),
    ("espagnol", "Espagnol", "🇪🇸", "c0392b", "975b05", "español · idioma", "Deuxième langue vivante : espagnol."),
    ("italien", "Italien", "🇮🇹", "2e7d32", "ac2725", "italiano · lingua", "Deuxième langue vivante : italien."),
    ("portugais", "Portugais", "🇵🇹", "006d77", "975b05", "português · língua", "Deuxième langue vivante : portugais."),
    ("russe", "Russe", "🇷🇺", "1f3a93", "c0392b", "русский · язык", "Deuxième langue vivante : russe."),
    ("facultatives", "Épreuves facultatives", "🎨", "ad1457", "a74368", "dessin · musique", "Économie familiale, dessin et musique, au choix du candidat."),
    ("latin", "Latin", "🏺", "6d4c41", "795b50", "rosa · rosam", "Langue ancienne : latin."),
    ("grec", "Grec", "🏛", "1565c0", "2367c3", "α β γ δ", "Langue ancienne : grec."),
    ("technologie", "Technologie", "⚙️", "455a64", "526c7c", "plan · cotes", "Dessin technique et étude d’objets."),
]

LANGUES = ["Allemand", "Espagnol", "Italien", "Portugais", "Russe"]

EXTRA_CSS = (MARQUEUR +
             "header{background:rgba(220,235,247,.94);color:var(--ink);padding:18px 16px;border-bottom:1px solid var(--line);position:relative}"
             "header::after{content:'';position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#00853f 0 33.33%,#fdef42 33.33% 66.66%,#e31b23 66.66% 100%)}"
             "header h1{font-size:1.5rem;margin:0}header p{margin:.2rem 0 0;color:var(--ink-2)}[data-theme=dark] header{background:#1b2b3d;}"
             ".back{display:inline-block;background:#1b5fc4;color:#fff;text-decoration:none;padding:10px 16px;border-radius:12px;font-weight:600;margin:12px 0}"
             ".serie{display:block;position:relative;overflow:hidden;border-radius:18px;padding:16px 18px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;text-decoration:none;box-shadow:0 2px 6px rgba(20,30,60,.15)}"
             ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:1rem 0}"
             ".serie .lt{display:inline-block;font:700 1.9rem 'IBM Plex Mono',monospace;background:rgba(255,255,255,.2);border-radius:12px;padding:2px 10px}"
             ".serie b{display:block;font-size:1.15rem;margin-top:8px}"
             ".serie small{display:block;opacity:.92;margin-top:4px;line-height:1.35}"
             ".serie .deco{position:absolute;right:12px;top:10px;font:700 1rem/1.35 'IBM Plex Mono',monospace;opacity:.26;pointer-events:none}"
             ".tabs{display:flex;gap:8px;margin:0 0 14px}"
             ".tab{flex:1;padding:12px 8px;border:2px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}"
             ".tab.t-ann{border-color:#1a7f4b}.tab.t-ann.on{background:#1a7f4b;border-color:#1a7f4b;color:#fff}"
             ".tab.t-fic{border-color:#8a5a00}.tab.t-fic.on{background:#8a5a00;border-color:#8a5a00;color:#fff}"
             ".tab.t-exo{border-color:#7d3c98}.tab.t-exo.on{background:#7d3c98;border-color:#7d3c98;color:#fff}"
             ".panel[hidden]{display:none}"
             ".cards-fiches{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:14px;list-style:none;padding:0;margin:0 0 1rem}"
             ".cards-fiches li{display:flex;min-width:0}"
             ".fiche{position:relative;flex:1;min-width:0;text-decoration:none;border-radius:16px;padding:16px;background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;box-shadow:0 2px 6px rgba(20,30,60,.15);overflow-wrap:break-word}"
             "a.fiche:hover{filter:brightness(1.07)}a.fiche:focus-visible{outline:3px solid #e31b23;outline-offset:3px}"
             ".fiche .ico{display:block;font:700 1.6rem/1.3 'IBM Plex Mono',monospace}.fiche b{display:block;font-size:1.05rem;line-height:1.35;margin-top:6px}"
             ".fiche small{display:block;margin-top:4px;line-height:1.4}.fiche .deco{position:absolute;right:12px;top:12px;font-size:1.5rem;line-height:1.3}"
             ".intro-box{padding:1rem 1.15rem;border:1px solid #e6d3a3;border-radius:1rem;background:#fbf3df;color:#16213a;margin-bottom:.85rem;--tx:#8a5a00}"
             "[data-p=exercices] .intro-box{border-color:#d8c6ec;background:#f3ecfb;--tx:#593382}"
             "[data-theme=dark] .intro-box{background:#33290f;border-color:#6d5722;color:#f3ead2;--tx:#f0c96b}[data-theme=dark] [data-p=exercices] .intro-box{background:#2e2140;border-color:#715594;color:#efe6fa;--tx:#e2c9ff}"
             ".intro-box .badge{font:700 .73rem/1.3 system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--tx)}"
             ".intro-box h2{margin:.15rem 0;color:var(--tx)}.intro-box p{margin:.35rem 0 0;line-height:1.5}"
             "h2{font-size:1.4rem;margin:1rem 0 .6rem}"
             ".ann-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 .6rem}"
             ".ann-tabs button{flex:1 1 auto;padding:9px 12px;border:2px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}"
             ".ann-tabs button.p-1{border-color:#1a7f4b}.ann-tabs button.p-2{border-color:#b9770e}.ann-tabs button.p-r{border-color:#7d3c98}"
             ".ann-tabs button[aria-pressed=true].p-1{background:#1a7f4b;color:#fff}"
             ".ann-tabs button[aria-pressed=true].p-2{background:#b9770e;color:#fff}"
             ".ann-tabs button[aria-pressed=true].p-r{background:#7d3c98;color:#fff}"
             ".ann-tabs button[aria-pressed=true].p-all{background:#1b5fc4;color:#fff;border-color:#1b5fc4}"
             ".hint{color:var(--ink-2)}"
             ".ann-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:.8rem 0}"
             ".ann-card{background:var(--card);border:1px solid var(--line);border-top:4px solid #1a7f4b;border-radius:12px}"
             ".ann-card.g-2{border-top-color:#b9770e}.ann-card.g-r{border-top-color:#7d3c98}"
             ".ann-card summary{list-style:none;cursor:pointer;padding:12px 10px;text-align:center}"
             ".ann-card summary::-webkit-details-marker{display:none}"
             ".ann-card summary b{display:block;font-size:1.3rem}"
             ".ann-card .ok{display:block;color:#1a7f4b;font-weight:600;font-size:.9rem}"
             ".ann-card .meta{display:block;color:var(--ink-2);font-size:.85rem}"
             ".ann-card .plus{display:block;color:var(--ink-2)}"
             ".ann-card[open] .plus{display:none}"
             ".ann-docs{padding:0 12px 12px;font-size:.92rem}.ann-docs .note{color:var(--ink-2)}"
             ".ann-card[hidden]{display:none}"".ann-docs{padding:10px 12px 14px}.ann-docs .ann-reader{margin:6px 0}.ann-docs a{color:#1b5fc4;font-weight:600}"".ann-close{margin-top:10px;background:none;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font:inherit;cursor:pointer;color:var(--ink)}"".ann-card summary small{display:block}"
             ".lang-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 1rem}"
             ".lang-tabs button{padding:9px 14px;border:2px solid #117a65;border-radius:10px;background:var(--card);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}"
             ".lang-tabs button[aria-pressed=true]{background:#117a65;color:#fff}")


def modele():
    """En-tête et pied de page de la page BFEM, sans l'ancien bloc de style ajouté."""
    t = (BASE / "index.html").read_text(encoding="utf-8")
    if MARQUEUR in t:
        debut = t.index(MARQUEUR)
        fin = t.index("</style>", debut)
        t = t[:debut] + t[fin:]
    i = t.index('<main class="wrap">')
    j = t.index("</main>") + len("</main>")
    head, tail = t[:i], re.sub(r"^(?:\s*</main>)+", "", t[j:])
    head = head.replace("</style></head>", EXTRA_CSS + "</style></head>", 1)
    return head, tail


def page(prefixe, slug_chemin, titre, desc, corps, head, tail):
    h = re.sub(r"<title>.*?</title>", f"<title>{titre} — Annales Bac Sénégal</title>", head, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               f'<link rel="canonical" href="https://diamanka.github.io/bac-s2-maths-senegal/{slug_chemin}">', h, count=1)
    # Les métadonnées de partage de la page BFEM ne valent que pour elle.
    if not slug_chemin.endswith("college/bfem/index.html"):
        h = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?', "", h)
    if prefixe != "../../":
        h = h.replace("../../", prefixe)
        tail = tail.replace("../../", prefixe)
    return h + f'<main class="wrap">{corps}</main>' + tail


def entete(titre, sous):
    return (f'<header><h1>{titre}</h1><p>{sous}</p></header>')


def accueil_corps():
    cartes = []
    for slug, nom, ico, c1, c2, deco, desc in MATIERES:
        cartes.append(
            f'<a class="serie mat" href="{slug}/" style="--c1:#{c1};--c2:#{c2}">'
            f'<span class="deco" aria-hidden="true">{deco}</span><span class="lt">{ico}</span>'
            f'<b>{nom}</b><small>{desc}</small></a>')
    return (entete("Troisième – BFEM", "Brevet de fin d’études moyennes · annales et exercices")
            + '<main class="wrap"><p><a class="back" href="../../index.html">← Accueil</a></p>'
            '<h2>Matières du BFEM</h2><div class="grid">' + "".join(cartes) + '</div>'
            '<p><a class="cta" href="liens-externes/">Liens externes BFEM →</a></p></main>')


def carte_annee(s, redige=None):
    classe = {"2": " g-2", "r": " g-r"}.get(s["groupe"].split()[0], "")
    # Un corrigé sans énoncé ne doit pas compter comme sujet ; le document combiné,
    # qui contient déjà les bonnes réponses, doit être annoncé comme tel.
    corrige_seul = "corrigé seul" in s["session_court"].lower()
    est_corrige = corrige_seul or s["titre"].lower().startswith("correction")
    combine = s["titre"].lower() == "énoncé et corrigé"
    ok = "Corrigé seul" if corrige_seul else ("Corrigé" if est_corrige else ("Sujet + corrigé" if combine else "Sujet"))
    if s.get("fichier"):
        lecteur = (f'<div class="ann-reader" data-kind="pdf" data-auto><a href="../sujets/{s["fichier"].split("/sujets/")[1]}">{ok}</a>'
                   f'<div class="ann-render"></div></div>')
    else:
        lecteur = f'<p class="ann-note">Le {ok.lower()} n’est pas encore ajouté sur le site.</p>'
    note = f'<p class="ann-note">{s["note"]}</p>'
    if est_corrige:
        docs = f'<details class="ann-correction" open><summary>Voir le corrigé</summary>{lecteur}</details>{note}'
    else:
        docs = f'{lecteur}{note}'
        if s.get("corrige"):
            c = s["corrige"]
            docs += (f'<details class="ann-correction"><summary>Voir le corrigé</summary>'
                     f'<p class="ann-note">{c["note"]}</p>'
                     f'<div class="ann-reader" data-kind="pdf" data-auto><a href="../sujets/{c["fichier"].split("/sujets/")[1]}">Corrigé</a>'
                     f'<div class="ann-render"></div></div></details>')
            if s.get('corrige_complementaire') and redige:
                docs += (f'<details class="ann-correction"><summary>Voir le corrigé détaillé (rédigé)</summary>'
                         f'<div class="ann-reader" data-kind="html" data-auto><a href="../corriges/{redige}.html">Corrigé rédigé (non officiel)</a>'
                         f'<div class="ann-render"></div></div></details>')
        elif redige:  # tools/corriges-bfem/, même présentation que les concours
            docs = (f'{lecteur}<details class="ann-correction"><summary>Voir le corrigé</summary>'
                    f'<div class="ann-reader" data-kind="html" data-auto><a href="../corriges/{redige}.html">Corrigé rédigé (non officiel)</a>'
                    f'<div class="ann-render"></div></div></details>{note}')
    badge = '<small class="ann-ok">Corrigé</small>' if not est_corrige and (s.get("corrige") or redige) else ''
    return (f'<details class="ann-card{classe}" data-g="{s["groupe"]}">'
            f'<summary><b>{s["annee"]}</b><small class="ann-ok">{ok}</small>{badge}'
            f'<small class="ann-meta">{s["session_court"]}</small></summary>'
            f'<div class="ann-docs">{docs}</div></details>')


def annales_html(slug, nom=""):
    faits = runpy.run_path(str(RACINE / "tools/corriges_concours.py"))["generer"](slug, f"BFEM · {nom}", bfem=True)
    def redige(s):
        cle = s.get("corrige_redige") or pathlib.Path(s.get("fichier") or "-").stem
        return f"{slug}/{cle}" if cle in faits else None
    entrees = sorted(SOURCES.get(slug, []), key=lambda s: s["annee"], reverse=True)
    if not entrees:
        return '<p>Les sujets publics de cette matière ne sont pas encore rassemblés ici.</p>'
    filtres = ('<div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'
               '<button type="button" class="p-all" data-g="all" aria-pressed="true">Tous les groupes</button>'
               '<button type="button" class="p-1" data-g="1" aria-pressed="false">1er groupe</button>'
               '<button type="button" class="p-2" data-g="2" aria-pressed="false">2e groupe</button>'
               '<button type="button" class="p-r" data-g="r" aria-pressed="false">Remplacement</button></div>')
    return (f'<h2>Sujets et corrigés</h2><div class="ann-ui ann-catalogue">{filtres}<p class="hint">Choisissez une année.</p>'
            '<section class="ch ann-section"><div class="ann-grid">' + "".join(carte_annee(s, redige(s)) for s in entrees) + '</div></section></div>')


def panneaux_revision(slug):
    """Fiches et exercices du BFEM, produits par tools/generer-fiches-bfem.py."""
    import json, runpy
    dossier = pathlib.Path(__file__).resolve().parent / 'fiches-bfem'
    if not slug or not (dossier / f'{slug}.json').is_file():
        return None
    prog = json.loads((dossier / f'{slug}.json').read_text(encoding='utf-8'))
    faits = {c['n']: c for c in runpy.run_path(str(dossier.parent / 'generer-fiches-bfem.py'))['chapitres'](slug)}
    if not faits:
        return None
    # Même présentation que lycee/premiere/ : cartes colorées numérotées ; fins de dégradé plus foncées pour la lisibilité.
    teintes = [('#1b5fc4', '#2367c3'), ('#1a7440', '#217945'), ('#0f7a66', '#137767'),
               ('#7d3c98', '#8e4ba9'), ('#b34700', '#ad500a'), ('#5b3f9e', '#7658b7')]

    def cartes(ancre, texte):
        r = ''
        for i, titre in enumerate(prog['programme'], 1):
            c = faits.get(i)
            c1, c2 = teintes[(i - 1) % 6]
            dedans = f'<span class="ico">{i}</span><b>{titre}</b><small>{texte(c) if c else "en préparation"}</small>'
            if c:
                r += (f'<li><a class="fiche" href="../../../{c["href"]}{ancre}" style="--c1:{c1};--c2:{c2}">'
                      f'<span class="deco" aria-hidden="true">{c["icone"]}</span>{dedans}</a></li>')
            else:
                r += f'<li><div class="fiche" style="--c1:#5b6785;--c2:#5f6b85">{dedans}</div></li>'
        return f'<ul class="cards-fiches">{r}</ul>'

    def intro(badge, titre, texte):
        return f'<div class="intro-box"><span class="badge">{badge}</span><h2>{titre}</h2><p>{texte}</p></div>'
    total = sum(c['exos'] for c in faits.values())
    return (intro('Révision', 'Fiches de révision', f'{len(faits)} fiches avec leçon, méthode et exemples. {prog["source"]}')
            + cartes('', lambda c: 'Fiche leçon · Troisième'),
            intro('Entraînement', 'Exercices corrigés', f'{total} exercices, dans le même ordre que les fiches : essayez d’abord, puis ouvrez le corrigé.')
            + cartes('#entrainement', lambda c: f'{c["exos"]} exercices corrigés'))


def onglets_sujet(annales, slug=''):
    onglets = ('<div class="tabs" role="tablist">'
               '<button class="tab t-ann on" role="tab" aria-selected="true" data-t="annales">📄 Annales du BFEM</button>'
               '<button class="tab t-fic" role="tab" aria-selected="false" data-t="fiches">📚 Fiches de révision</button>'
               '<button class="tab t-exo" role="tab" aria-selected="false" data-t="exercices">✏️ Exercices</button>'
               '</div>')
    panneaux = (
        '<section class="panel" data-p="annales">' + annales + '</section>'
        '<section class="panel" data-p="fiches" hidden><p><strong>En préparation.</strong> '
        'Les fiches de révision de cette matière arrivent bientôt.</p></section>'
        '<section class="panel" data-p="exercices" hidden><p><strong>En préparation.</strong> '
        'Les exercices corrigés de cette matière arrivent bientôt.</p></section>')
    if rev := panneaux_revision(slug):
        panneaux = (f'<section class="panel" data-p="annales">{annales}</section>'
                    f'<section class="panel" data-p="fiches" hidden>{rev[0]}</section>'
                    f'<section class="panel" data-p="exercices" hidden>{rev[1]}</section>')
    return onglets + panneaux


SCRIPT = ('<script>(function(){'
          'var b=document.querySelectorAll(".tab");'
          'b.forEach(function(x){x.addEventListener("click",function(){'
          'b.forEach(function(y){var on=y===x;y.classList.toggle("on",on);y.setAttribute("aria-selected",on)});'
          'document.querySelectorAll(".panel").forEach(function(p){p.hidden=p.dataset.p!==x.dataset.t});'
          'try{history.replaceState(null,"","#"+x.dataset.t)}catch(e){}'
          '})});'
          'b.forEach(function(x){if(location.hash==="#"+x.dataset.t)x.click()});'
          'var l=document.querySelectorAll(".lang-tabs button");'
          'l.forEach(function(x){x.addEventListener("click",function(){'
          'l.forEach(function(y){y.setAttribute("aria-pressed",y===x)});'
          'document.querySelectorAll(".lang-panel").forEach(function(p){p.hidden=p.dataset.l!==x.dataset.l})'
          '})});'
          '})();</script>')


def matiere_corps(slug, nom):
    retour = '<p><a class="back" href="../">← Matières du BFEM</a></p>'
    entete_m = entete(f"Troisième – BFEM · {nom}", "Brevet de fin d’études moyennes · annales et exercices")
    if True:
        bas = ''
        if any("non vérifié" in e["note"] or "non officielle" in e["note"] for e in SOURCES.get(slug, [])):
            bas = ('<p class="ann-note"><strong>En-tête non vérifié, source non officielle.</strong> Certains sujets de cette page viennent de copies '
                   'publiées par l’AUF ou de transcriptions (RESAFAD – Sénégal, sunudaara.com). La note de chaque sujet indique sa source.</p>')
        corps = ('<main class="wrap">' + retour + onglets_sujet(annales_html(slug, nom) + bas, slug) + '</main>')
    return ('<link rel="stylesheet" href="../../../annales-ui.css?v=1"><script defer src="../../../annales-ui.js?v=1"></script>'
            + entete_m + corps + SCRIPT)


LIENS_EXTERNES = [
    ("https://www.gauthmath.com/solution/1805440397140997/BREVET-DE-FIN-D-TUDES-MOYENNES-B-F-E-M-SESSION-NORMALE-PREMIER-GROUPE-D-PREUVES-", "BFEM 2024, option franco-arabe, corrigé d’éducation religieuse, page 1 (gauthmath.com)",
     "Photo peu nette d’un corrigé officiel en arabe. À transcrire par un relecteur arabophone. La page 2 manque."),
    ("https://allosujets.com/pays/senegal/bfem", "BFEM, dictées 2023 à 2026 (allosujets.com)",
     "Copies tamponnées, lisibles sans compte mais sans téléchargement. Presque tout le reste est déjà sur le site. Dictées : seules les références sont reprises, car ce sont des textes d’auteurs."),
    ("https://www.fatelima.com/concours/bfem", "BFEM 2014 à 2026, sujets retapés (fatelima.com)",
     "Lecture libre. Attention : la « physique-chimie 2026 » est un BFEM blanc, pas le sujet officiel."),
    ("https://fr.scribd.com/document/605564368/rr", "BFEM 2007, histoire-géographie (Scribd)",
     "Les années 2006 et 2008 à 2010 sont déjà sur le site. Recueil de sujets lisible en ligne, téléchargement réservé aux comptes Scribd."),
    ("https://www.facebook.com/mesenegal", "Page Facebook « Meilleure École du Sénégal » : épreuves BFEM publiées chaque année",
     "Page privée, pas celle du ministère. Les publications se lisent sans compte, mais pas les photos en grand."),
    ("https://samabac.sn/bfem-2023-toutes-les-epreuves-proposees-pour-le-1er-groupe", "BFEM 2023, toutes les épreuves du 1er groupe (samabac.sn)",
     "Les images des sujets ne s’affichent plus (erreur 404). À retrouver ailleurs."),
    ("https://samabac.sn/category/epreuves-bfem", "BFEM 2022 et 2024 (samabac.sn)",
     "Pages par matière, mais les images des sujets ne s’affichent plus (erreur 404). À retrouver ailleurs."),
    ("https://fr.scribd.com/document/613520394/BFEM-2022-EPREUVE-PHYSIQUE-CHIMIE-1ER-GROUPE-SENEGAL", "BFEM 2022, physique-chimie, 1er groupe (Scribd)",
     "Téléchargement réservé aux comptes Scribd."),
    ("https://www.niangprogrammeur.com/epreuves/examen/bfem", "BFEM 2014 à 2026, presque toutes les matières (niangprogrammeur.com)",
     "Sujets annoncés gratuits, mais le téléchargement demande un compte. À récupérer en priorité : 2026, 2024, 2023, 2022 et 2014."),
    ("https://fr.scribd.com/document/948937788/BFEM-2020-TOUTES-LES-MATIERES-Scannes-779717304", "BFEM 2020, pages manquantes (Scribd)",
     "Toutes les épreuves lisibles de ce recueil sont déjà sur le site. Il manque la page de géographie et la page 3 de l’anglais facultatif : à retrouver ailleurs."),
    ("https://sujetcorrige.com/sujets-bfem-senegal?start=50", "Sujets BFEM Sénégal, page 2 (sujetcorrige.com)",
     "Liste de sujets 2018 et 2019 (anglais, mathématiques, SVT, PC, composition, orthographe). Téléchargements protégés par un contrôle Cloudflare : rien n’a été récupéré."),
    ("https://epreuvesetcorriges.com/categories/senegal/examens/bfem", "Catégorie BFEM (epreuvesetcorriges.com)",
     "Fiches BFEM 2025, 2026 et blancs. Les PDF ne sont pas accessibles automatiquement : la fiche renvoie « Attention Required »."),
    ("https://concoursn.com/?p=427893", "Correction du texte suivi, BFEM 2025 (concoursn.com) — non officiel",
     "Corrigé d’un tiers, non officiel. Il n’est pas rattaché au sujet sur le site : à vérifier avant tout rattachement."),
    ("https://concoursn.com/?p=395475", "Proposition de correction du texte suivi, BFEM 2024, 1er groupe (concoursn.com) — non officiel",
     "Proposition de correction d’un tiers, non officielle."),
    ("https://samabac.sn/bfem-2024-proposition-de-correction-de-lepreuve-anglais-1er-groupe", "Proposition de correction de l’épreuve d’anglais, BFEM 2024, 1er groupe (samabac.sn) — non officiel",
     "Correction d’un tiers, non officielle."),
    ("https://www.sunudaara.com/node/2400", "Corrigé de mathématiques, BFEM 2012 (sunudaara.com) — non officiel",
     "Corrigé d’un tiers, non officiel. Sujet 2012 non publié sur le site."),
]


def liens_externes_corps():
    items = "".join(
        f'<li><a href="{url}" rel="noopener">{titre}</a><br><small>{note}</small></li>'
        for url, titre, note in LIENS_EXTERNES)
    return (entete("Liens externes BFEM", "Sources publiques repérées. Chaque lien est une source tierce, à vérifier avant publication.")
            + '<p><a class="back" href="../../index.html">← Troisième – BFEM</a></p>'
            '<h2>Sources à exploiter</h2><ul class="liste-liens">' + items + '</ul>'
            '<p class="ann-note">Ajoutez ici de nouveaux liens au fur et à mesure. Un sujet n’est publié sur le site qu’après vérification de son en-tête officiel.</p>')


def main():
    head, tail = modele()
    (BASE / "index.html").write_text(
        page("../../", "college/bfem/index.html", "Troisième – BFEM",
             "Troisième – BFEM : matières, sujets publics avec leur source, fiches et exercices.",
             accueil_corps(), head, tail), encoding="utf-8")
    (BASE / "liens-externes").mkdir(exist_ok=True)
    (BASE / "liens-externes" / "index.html").write_text(
        page("../../../", "college/bfem/liens-externes/index.html", "Troisième – BFEM · Liens externes",
             "Liens externes pour les sujets du BFEM au Sénégal.",
             liens_externes_corps(), head, tail), encoding="utf-8")
    for slug, nom, *_ in MATIERES:
        dossier = BASE / slug
        dossier.mkdir(exist_ok=True)
        (dossier / "index.html").write_text(
            page("../../../", f"college/bfem/{slug}/index.html", f"Troisième – BFEM · {nom}",
                 f"Troisième – BFEM · {nom} : annales du BFEM, fiches et exercices.",
                 matiere_corps(slug, nom), head, tail), encoding="utf-8")
    print("pages BFEM générées :", 2 + len(MATIERES))
    print(runpy.run_path(str(RACINE / "tools/injecter-jsonld.py"))["appliquer"](RACINE), "pages : JSON-LD à jour")


if __name__ == "__main__":
    main()
