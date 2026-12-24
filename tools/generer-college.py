#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages Troisième – BFEM, sur le même chemin que le bac :
Troisième BFEM → liste des matières (même affichage que la seconde / la terminale)
→ matière → trois onglets : « Annales du BFEM », « Fiches de révision », « Exercices ».
Les sujets sont des liens vers les PDF d'origine, jamais recopiés.
"""
import pathlib, re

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

        dict(annee="2018", groupe="1", session="Session normale · 1<sup>er</sup> groupe (juillet)", session_court="Session normale",
             titre="Sujet de mathématiques", note="Durée 2 h, coefficient 3. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Fichier à ajouter sur le site.",
             fichier=None, url=None, lien=None),
        dict(annee="2015", groupe="1", session="Correction · 1<sup>er</sup> groupe (juillet)", session_court="Correction",
             titre="Correction de mathématiques", note="Le document ne précise pas s’il est officiel ou produit par un tiers : à considérer comme non officiel. Fichier à ajouter sur le site.",
             fichier=None, url=None, lien=None),
        dict(annee="2016", groupe="1", session="Session normale · juillet 2016 · 1<sup>er</sup> groupe", session_court="Normale",
             titre="Sujet de mathématiques", note="Copie tierce (AUF) : l’en-tête officiel du ministère n’est pas visible. Publiée à la demande du responsable du site, qui a vérifié qu’il s’agit du sujet du BFEM. Durée 2 h, coefficient 4.",
             fichier="college/bfem/sujets/mathematiques/2016_juillet_sujet.pdf", url="https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-mathematiques/",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2016", groupe="1", session="Session d’octobre 2016 · 1<sup>er</sup> groupe", session_court="Octobre 2016",
             titre="Sujet de mathématiques", note="Copie tierce (AUF) : l’en-tête officiel du ministère n’est pas visible. Publiée à la demande du responsable du site, qui a vérifié qu’il s’agit du sujet du BFEM. ",
             fichier="college/bfem/sujets/mathematiques/2016_octobre_sujet.pdf", url="https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-mathematiques-2/",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="1", session="Session normale · juillet 2015 · 1<sup>er</sup> groupe et secours", session_court="Normale",
             titre="Sujet de mathématiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/mathematiques/2015_juillet_g1_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015-Mathematiques-G1-et-secours.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="1", session="Session d’octobre 2015", session_court="Octobre 2015",
             titre="Sujet de mathématiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication. Groupe non lu sur la copie : à confirmer.",
             fichier="college/bfem/sujets/mathematiques/2015_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015-Mathematiques-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="r", session="Session de remplacement · 2015", session_court="Remplacement",
             titre="Sujet de mathématiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/mathematiques/2015_remplacement_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015-Mathematiques-remplacement.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="2", session="Session normale · juillet 2017 · 2<sup>e</sup> groupe", session_court="Normale",
             titre="Sujet de mathématiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/mathematiques/2017_juillet_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2017-Mathematiques-juillet.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="1", session="Session d’octobre 2017", session_court="Octobre 2017",
             titre="Sujet de mathématiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication. Groupe non lu sur la copie : à confirmer.",
             fichier="college/bfem/sujets/mathematiques/2017_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2017-Mathematiques-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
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
             titre="Sujet de SVT", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication. Groupe non lu sur la copie : à confirmer.",
             fichier="college/bfem/sujets/svt/2017_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-1-session-octobre-2017.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="r", session="Session de remplacement · juillet 2017", session_court="Remplacement juillet",
             titre="Sujet de SVT", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/svt/2017_remplacement_juillet_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-2-session-de-remplacement-de-juillet-2017.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="r", session="Session de remplacement · octobre 2017", session_court="Remplacement octobre",
             titre="Sujet de SVT", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/svt/2017_remplacement_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/Epreuve-2-session-remplacement-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
    ],
    "physique-chimie": [
        dict(annee="2016", groupe="1", session="Session normale · juillet 2016 · 1<sup>er</sup> groupe", session_court="Normale",
             titre="Sujet de sciences physiques", note="Copie tierce (AUF) : l’en-tête officiel du ministère n’est pas visible. Publiée à la demande du responsable du site, qui a vérifié qu’il s’agit du sujet du BFEM. Durée 1 h 30, coefficient 2.",
             fichier="college/bfem/sujets/physique-chimie/2016_juillet_sujet.pdf", url="https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-physique-chimie/",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Sujet de physique-chimie", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/physique-chimie/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),

        dict(annee="2016", groupe="1", session="Session d’octobre 2016 · 1<sup>er</sup> groupe", session_court="Octobre 2016",
             titre="Sujet de sciences physiques", note="Épreuve de sciences physiques du 1<sup>er</sup> groupe, session d’octobre 2016. Durée 1 h 30, coefficient 2. L’en-tête porte le titre du BFEM mais pas le sceau du ministère. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/physique-chimie/2016_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2016-Physique-Chimie-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="1", session="Session normale · juillet 2015 · 1<sup>er</sup> groupe et secours", session_court="Normale",
             titre="Sujet de sciences physiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/physique-chimie/2015_juillet_g1_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015-Physique-Chimie-G1-et-secours.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2015", groupe="2", session="Session normale · juillet 2015 · 2<sup>e</sup> groupe", session_court="Normale",
             titre="Sujet de sciences physiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication.",
             fichier="college/bfem/sujets/physique-chimie/2015_juillet_g2_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2015-Physique-Chimie-G2.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="1", session="Session normale · juillet 2017", session_court="Normale",
             titre="Sujet de sciences physiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication. Groupe non lu sur la copie : à confirmer.",
             fichier="college/bfem/sujets/physique-chimie/2017_juillet_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2017-Physique-Chimie-juillet.pdf",
             lien="Ouvrir le sujet (PDF)"),
        dict(annee="2017", groupe="1", session="Session d’octobre 2017", session_court="Octobre 2017",
             titre="Sujet de sciences physiques", note="En-tête non vérifié : copie tierce (AUF). Le titre est lisible, mais le tampon, l’encadré et le mot « Sénégal » n’ont pas été vérifiés. Publiée à la demande du responsable du site, qui la vérifiera après publication. Groupe non lu sur la copie : à confirmer.",
             fichier="college/bfem/sujets/physique-chimie/2017_octobre_sujet.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2017-Physique-Chimie-octobre.pdf",
             lien="Ouvrir le sujet (PDF)"),
    ],
    "francais": [
        dict(annee="2025", groupe="1", session="Session normale · 1<sup>er</sup> groupe", session_court="Session normale",
             titre="Composition française et texte suivi de questions", note="BFEM 2025. En-tête officiel : République du Sénégal, ministère de l’Éducation nationale, Direction des examens et concours. Pas de corrigé dans ce fichier.",
             fichier="college/bfem/sujets/francais/2025_normale_g1_sujet.pdf", url="https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", lien=None),

        dict(annee="2017", groupe="1", session="Session normale · juillet 2017", session_court="Juillet 2017",
             titre="Sujet de composition française", note="Épreuve de composition française, 2 h, coefficient 2. En-tête officiel : ministère de l’Éducation nationale, Direction des examens et concours. Fichier d’origine : AUF.",
             fichier="college/bfem/sujets/francais/2017_juillet_composition.pdf", url="https://apprendre.auf.org/wp-content/uploads/2021/08/BFEM-2017-Franc%CC%A7ais-Juillet.pdf",
             lien="Ouvrir le sujet (PDF)"),
    ],
}

# Matières : même liste que la seconde et la terminale (sans les LV2 de seconde, remplacées par la « deuxième langue »).
MATIERES = [
    ("mathematiques", "Mathématiques", "📐", "1b5fc4", "4aa3ff", "∑ π ∞ ∫ √x dx x² + y²", "Algèbre, géométrie, statistiques et proportionnalité."),
    ("physique-chimie", "Physique-Chimie", "⚗️", "4a3fb5", "8d7df0", "F = m·a E = mc² ⚛ λ Ω", "Électricité, mécanique, chimie et lois de la matière. Parcours sans deuxième langue."),
    ("svt", "SVT", "🧬", "1e8449", "58d68d", "🧬 🌿 ADN · ARN 🔬", "Corps humain, génétique, écologie et géologie."),
    ("francais", "Français", "📖", "3949ab", "ec407a", "lecture · grammaire · dictée", "Lecture, grammaire, production écrite et dictée."),
    ("anglais", "Anglais", "🇬🇧", "1b2a49", "c0392b", "grammar · vocabulary", "Compréhension, expression écrite, grammaire et vocabulaire."),
    ("histoire-geographie", "Histoire-Géographie", "🌍", "b9770e", "f5b041", "histoire · cartes · territoires", "Grandes périodes de l’histoire, cartes et territoires."),
    ("education-civique", "Éducation civique", "🏛️", "2e7d32", "66bb6a", "citoyen · droits · devoirs", "Institutions, droits et devoirs du citoyen."),
    ("arabe", "Arabe", "🕌", "6d4c41", "a1887f", "العربية · langue", "Langue arabe (LV2)."),
    ("allemand", "Allemand", "🇩🇪", "212121", "b71c1c", "Deutsch · Sprache", "Deuxième langue vivante : allemand."),
    ("espagnol", "Espagnol", "🇪🇸", "c0392b", "f4b400", "español · idioma", "Deuxième langue vivante : espagnol."),
    ("italien", "Italien", "🇮🇹", "2e7d32", "e53935", "italiano · lingua", "Deuxième langue vivante : italien."),
    ("portugais", "Portugais", "🇵🇹", "006d77", "ffb703", "português · língua", "Deuxième langue vivante : portugais."),
    ("russe", "Russe", "🇷🇺", "1f3a93", "c0392b", "русский · язык", "Deuxième langue vivante : russe."),
]

LANGUES = ["Allemand", "Espagnol", "Italien", "Portugais", "Russe"]

EXTRA_CSS = (MARQUEUR +
             "header{background:rgba(220,235,247,.94);color:var(--ink);padding:18px 16px;border-bottom:1px solid var(--line);position:relative}"
             "header::after{content:'';position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#00853f 0 33.33%,#fdef42 33.33% 66.66%,#e31b23 66.66% 100%)}"
             "header h1{font-size:1.5rem;margin:0}header p{margin:.2rem 0 0;color:var(--ink-2)}"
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
    head, tail = t[:i], t[j:]
    head = head.replace("</style></head>", EXTRA_CSS + "</style></head>", 1)
    return head, tail


def page(prefixe, slug_chemin, titre, desc, corps, head, tail):
    h = re.sub(r"<title>.*?</title>", f"<title>{titre} — Annales Bac Sénégal</title>", head, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               f'<link rel="canonical" href="https://diamanka.github.io/bac-s2-maths-senegal/{slug_chemin}">', h, count=1)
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


def carte_annee(s):
    classe = {"2": " g-2", "r": " g-r"}.get(s["groupe"].split()[0], "")
    est_corrige = s["titre"].lower().startswith("correction")
    ok = "Corrigé" if est_corrige else "Sujet"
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
    return (f'<details class="ann-card{classe}" data-g="{s["groupe"]}">'
            f'<summary><b>{s["annee"]}</b><small class="ann-ok">{ok}</small>'
            f'<small class="ann-meta">{s["session_court"]}</small></summary>'
            f'<div class="ann-docs">{docs}</div></details>')


def annales_html(slug):
    entrees = sorted(SOURCES.get(slug, []), key=lambda s: s["annee"], reverse=True)
    if not entrees:
        return '<p>Les sujets publics de cette matière ne sont pas encore rassemblés ici.</p>'
    filtres = ('<div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'
               '<button type="button" class="p-all" data-g="all" aria-pressed="true">Tous les groupes</button>'
               '<button type="button" class="p-1" data-g="1" aria-pressed="false">1er groupe</button>'
               '<button type="button" class="p-2" data-g="2" aria-pressed="false">2e groupe</button>'
               '<button type="button" class="p-r" data-g="r" aria-pressed="false">Remplacement</button></div>')
    return (f'<h2>Sujets et corrigés</h2><div class="ann-ui ann-catalogue">{filtres}<p class="hint">Choisissez une année.</p>'
            '<section class="ch ann-section"><div class="ann-grid">' + "".join(carte_annee(s) for s in entrees) + '</div></section></div>')


def onglets_sujet(annales):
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
    return onglets + panneaux


SCRIPT = ('<script>(function(){'
          'var b=document.querySelectorAll(".tab");'
          'b.forEach(function(x){x.addEventListener("click",function(){'
          'b.forEach(function(y){var on=y===x;y.classList.toggle("on",on);y.setAttribute("aria-selected",on)});'
          'document.querySelectorAll(".panel").forEach(function(p){p.hidden=p.dataset.p!==x.dataset.t});'
          '})});'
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
        if slug in ('mathematiques', 'physique-chimie', 'svt'):
            bas = ('<p class="ann-note"><strong>En-tête non vérifié.</strong> Source non officielle : les sujets de 2015 et 2017 '
                   'proviennent de copies publiées par l’AUF, dont l’en-tête officiel n’a pas été vérifié.</p>')
        corps = ('<main class="wrap">' + retour + onglets_sujet(annales_html(slug)) + bas + '</main>')
    return ('<link rel="stylesheet" href="../../../annales-ui.css?v=1"><script defer src="../../../annales-ui.js?v=1"></script>'
            + entete_m + corps + SCRIPT)


LIENS_EXTERNES = [
    ("https://sujetcorrige.com/sujets-bfem-senegal?start=50", "Sujets BFEM Sénégal, page 2 (sujetcorrige.com)",
     "Liste de sujets 2018 et 2019 (anglais, mathématiques, SVT, PC, composition, orthographe). Téléchargements protégés par un contrôle Cloudflare : rien n’a été récupéré."),
    ("https://epreuvesetcorriges.com/categories/senegal/examens/bfem", "Catégorie BFEM (epreuvesetcorriges.com)",
     "Fiches BFEM 2025, 2026 et blancs. Les PDF ne sont pas accessibles automatiquement : la fiche renvoie « Attention Required »."),
    ("https://www.cemdjibrildiaw.com/courses/telechargez-les-epreuves-du-bfem-2025/", "Épreuves du BFEM 2025 (cemdjibrildiaw.com)",
     "Fichier Drive unique. Les épreuves de la session normale 1er groupe sont déjà publiées sur le site (mathématiques, SVT, physique-chimie, français, anglais, espagnol, histoire-géographie, arabe, éducation civique)."),
    ("https://concoursn.com/?p=427893", "Correction du texte suivi, BFEM 2025 (concoursn.com) — non officiel",
     "Corrigé d’un tiers, non officiel. Il n’est pas rattaché au sujet sur le site : à vérifier avant tout rattachement."),
    ("https://concoursn.com/?p=395475", "Proposition de correction du texte suivi, BFEM 2024, 1er groupe (concoursn.com) — non officiel",
     "Proposition de correction d’un tiers, non officielle."),
    ("https://samabac.sn/bfem-2024-proposition-de-correction-de-lepreuve-anglais-1er-groupe", "Proposition de correction de l’épreuve d’anglais, BFEM 2024, 1er groupe (samabac.sn) — non officiel",
     "Correction d’un tiers, non officielle."),
    ("https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-mathematiques/", "BFEM 2016 – Mathématiques, juillet, 1er groupe (apprendre.auf.org) — en-tête non vérifié",
     "Sujet tiers. Le titre « Examen du B.F.E.M-2016 » est lisible, mais l’en-tête officiel du ministère n’est pas visible sur la copie. Hébergé sur le site, à la demande du responsable du site."),
    ("https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-mathematiques-2/", "BFEM 2016 – Mathématiques, octobre (apprendre.auf.org) — en-tête non vérifié",
     "Sujet tiers. L’en-tête officiel n’est pas visible sur la copie. Hébergé sur le site, à la demande du responsable du site."),
    ("https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-physique-chimie/", "BFEM 2016 – Physique-chimie, juillet, 1er groupe (apprendre.auf.org) — en-tête non vérifié",
     "Sujet tiers. Le titre « Brevet de fin d’études moyennes, session normale 2016 » est visible, mais pas l’en-tête du ministère. Hébergé sur le site, à la demande du responsable du site."),
    ("https://apprendre.auf.org/ressource/sujet-brevet-de-fin-detudes-moyennes-bfem-2016-physique-chimie-2/", "BFEM 2016 – Physique-chimie, octobre (apprendre.auf.org) — en-tête non vérifié",
     "Sujet tiers. Le titre « Brevet de fin d’études moyennes, session octobre 2016 » est visible, mais pas l’en-tête du ministère. Hébergé sur le site, à la demande du responsable du site."),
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


if __name__ == "__main__":
    main()
