"""Génère les pages concours/<nom>/, concours/liens-externes/ et les cartes de concours/index.html.

Lancer depuis la racine du dépôt : python3 tools/generer-concours.py
Ajouter un sujet = déposer le PDF dans concours/<nom>/sujets/ et une ligne ci-dessous.
"""
import re
import runpy
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "concours"
TR = "Transcription non officielle : sujet ressaisi d’après une copie consultable en ligne. "
T_EPT = "Énoncé ressaisi d’après une copie lisible en ligne, à l’en-tête de la République du Sénégal et de l’École polytechnique de Thiès. Transcription non officielle."
CG_V = TR + "En-tête du Concours général sénégalais visible sur la copie. "
T_CFEE_RECENT = "Transcription non officielle : sujet ressaisi d’après une copie consultable en ligne. Source : web. Le PDF original reste à déposer par Dot."
T_CFEE_1314 = "Transcription non officielle d’une version retapée trouvée en ligne ; en-tête non vérifié, ni tampon ni pied DEXCO."
T_CFEE_2020 = "Transcription non officielle, relue page par page sur une copie web : session imprimée, pied DEXCO et tampon du ministère de l’Éducation nationale visibles. PDF original à déposer."
T_CFEE_2025 = "Fac-similé DEXCO, session 2025 imprimée, copie web vérifiée page par page. PDF source conservé sans modification."
T_CFEE = "Sujet mis en page par le RESAFAD Sénégal avec le soutien de l’OIF. L’en-tête officiel de l’épreuve n’est pas visible. Fichier repris de l’archive publique du site CM2 Examen."
T_CG = "Sujet officiel, avec l’en-tête du Concours général sénégalais et son code. Fichier repris de l’archive publique du site Terminales Examen."
CG_Y = " Année à vérifier : le code est celui de 2015, mais l’en-tête porte 2014."
CG_F = " Attention : certaines formules sont effacées dans le fichier d’origine."
T_SUNU = TR + "Énoncé retapé et publié par sunudaara.com. En-tête non vérifié : la copie d’origine n’a pas été vue."
T_CREM2 = TR + "Tampon du ministère de l’Éducation nationale visible sur la copie. Le texte d’auteur est résumé, les questions sont complètes."
T_CREM = TR + "Tampon du ministère de l’Éducation nationale visible sur la copie. Le texte suivi de questions n’est pas repris."
T_SANTE = TR + "En-tête du ministère de la Santé visible sur la photo."
T_DOUANE = TR + "En-tête non vérifié : le recueil lu est retapé, la copie d’origine n’a pas été vue. Les dictées ne sont pas reprises."
ENSA = "En-tête de l’Université de Thiès et de l’ENSA visible. Document public de concoursensa.com."
EMP = "En-tête « Concours d’entrée en 6e aux écoles militaires préparatoires » visible. Photo publiée par concoursn.com."
EMPA = "En-tête « Concours d’entrée en 6e aux écoles militaires préparatoires » et écusson visibles. Copie publiée par reseauscolaire.com."
EMPV = "Transcription non officielle, d’après un document retapé qui circule en ligne. En-tête non vérifié."
DOUO = "En-tête de la Direction générale des Douanes visible. Copie publiée par concoursn.com."
EMP5 = TR + "En-tête « Concours d’entrée en 6e aux écoles militaires préparatoires » visible sur la copie."
CNFT = "En-tête officiel (République du Sénégal, ministère chargé de la Formation professionnelle) visible. Copie numérisée publiée par educationsn.com."
SD = " L’année n’est pas écrite sur la copie."
T_LSED = TR + "Tampon du ministère de l’Éducation nationale visible sur la photo."
T_FASTEF = TR + "En-tête de l’UCAD et de la FASTEF visible sur la copie."
ORIG = "Scan d’origine, publié par concoursn.com. "
CAEC = "Document d’origine de la FASTEF, publié sur son site officiel. Ce n’est pas le concours d’entrée mais l’examen de fin de formation."
UCAD = "En-tête de l’UCAD et de la FASTEF visible sur la copie. Photo publiée par samabac.sn."
IPSL = "En-tête de l’Université Gaston Berger visible sur la copie. "
LSED21 = TR + "Tampon « Confidentiel » du ministère de l’Éducation nationale visible sur la copie. "
ESEA = "En-tête de l’ESEA visible sur la copie. "
ESMT = "En-tête de l’ESMT Dakar visible sur la copie. "
CONCOURS = {
    "crem": ("CREM", "Concours de recrutement d’élèves-maîtres · sujets publics", [
        ("Présélection 2026", [
            ("2026", "Option français : épreuve mixte", "2026_preselection.pdf", TR + "Tampon du ministère de l’Éducation nationale visible sur la copie. Le texte de l’exercice 1 n’est pas repris.")]),
        ("Dictées", [
            ("2025", "Admissibilité", "2025_dictee.pdf", "En-tête non vérifié : seule la dictée est visible sur la photo publiée par concoursn.com."),
            ("2015–2021", "Références des dictées de présélection", "dictees_2015_2021.pdf", TR + "Tampon du ministère visible sur les photos, sauf en 2017 – 2018. Seule la dictée de 2018 – 2019 (Maupassant, domaine public) est reprise en entier."),
            ("2024", "Dictée", "2024_dictee.pdf", "En-tête non vérifié : seule la dictée est visible sur la photo publiée par concoursn.com."),
        ]),
        ("Admission 2024", [
            ("2024", "Anglais", "2024_anglais.pdf", "En-tête officiel et tampon du ministère visibles sur la copie. Le bas de la page 2 est peu net. Photos publiées par samabac.sn."),
            ("2024", "Option français", "2024_cce_francais.pdf", "Contrôle de connaissances à enseigner : texte suivi de questions, mathématiques, sciences. Tampon du ministère visible. La photo de la page 2 est coupée à droite et porte une réponse manuscrite d’un candidat. Photos publiées par samabac.sn."),
        ]),
        ("Contrôle de connaissances à enseigner", [
            ("2021", "Maths, histoire, géographie, IST", "2021_cce.pdf", T_CREM),
            ("2020 ?", "Maths, histoire, géographie, IST", "2020_cce.pdf", TR + "En-tête non vérifié : l’année n’est pas écrite sur la page lue, 2020 est une déduction."),
            ("2019", "Session 2019 : maths, IST, géographie, histoire", "2019_cce.pdf", T_CREM),
            ("2019", "Session 2018 – 2019 : français, maths, sciences", "2018_2019_cce.pdf", T_CREM2),
            ("2018", "Session 2017 – 2018 : français, maths, sciences", "2018_cce.pdf", T_CREM2),
            ("2017", "Session 2016 – 2017 : français, maths, sciences", "2017_cce.pdf", T_CREM2),
            ("2016", "Session 2015 – 2016 : maths, sciences", "2016_cce.pdf", TR + "En-tête non vérifié."),
            ("2015", "Session 2014 – 2015 : français, maths, sciences", "2015_cce.pdf", TR + "En-tête du concours visible, sans tampon. Le texte d’auteur est résumé. La deuxième page est pâle : quelques nombres sont à vérifier."),
        ]),
        ("Dissertations de culture générale", [
            ("2017–2022", "Sept sessions réunies", "dissertations_2017_2022.pdf", TR + "Tampon du ministère de l’Éducation nationale visible sur les copies."),
        ])],
        "Depuis 2026, la présélection a changé de format : les dictées de présélection sont celles des sessions précédentes."),
    # DEBUT concours general (bloc fabriqué par lots, ne pas éditer à la main)
    "concours-general": ("Concours général", "Concours général sénégalais, classes de première et de terminale", [
        ("Terminale · Mathématiques", [
            ("2026", "Mathématiques", "t_2026_math.pdf", TR + "En-tête non vérifié : version retapée trouvée en ligne, sans l’introduction du problème 2."),
            ("2025", "Mathématiques", "t_2025_math.pdf", CG_V),
            ("2024", "Mathématiques", "t_2024_math.pdf", CG_V),
            ("2017", "Mathématiques", "t_2017_math.pdf", T_CG),
            ("2015", "Mathématiques", "t_2015_math.pdf", T_CG),
            ("2014", "Mathématiques", "t_2014_math.pdf", T_CG + CG_F),
            ("2010", "Mathématiques", "t_2010_math.pdf", T_CG),
            ("2009", "Mathématiques", "t_2009_math.pdf", T_CG),
            ("2008", "Mathématiques", "t_2008_math.pdf", T_CG),
            ("2007", "Mathématiques", "t_2007_math.pdf", T_CG),
            ("2006", "Mathématiques", "t_2006_math.pdf", T_CG),
            ("2005", "Mathématiques", "t_2005_math.pdf", T_CG),
            ("2004", "Mathématiques", "t_2004_math.pdf", T_CG),
        ]),
        ("Terminale · Sciences physiques", [
            ("2017", "Sciences physiques", "t_2017_phys.pdf", T_CG),
            ("2015", "Sciences physiques", "t_2015_phys.pdf", T_CG),
            ("2014", "Sciences physiques", "t_2014_phys.pdf", T_CG),
            ("2010", "Sciences physiques", "t_2010_phys.pdf", T_CG),
            ("2009", "Sciences physiques", "t_2009_phys.pdf", T_CG),
            ("2008", "Sciences physiques", "t_2008_phys.pdf", T_CG),
            ("2007", "Sciences physiques", "t_2007_phys.pdf", T_CG),
            ("2006", "Sciences physiques", "t_2006_phys.pdf", T_CG),
            ("2005", "Sciences physiques", "t_2005_phys.pdf", T_CG),
            ("2004", "Sciences physiques", "t_2004_phys.pdf", T_CG),
        ]),
        ("Terminale · SVT", [
            ("2017", "SVT", "t_2017_svt.pdf", T_CG),
            ("2015", "SVT", "t_2015_svt.pdf", T_CG),
            ("2014", "SVT", "t_2014_svt.pdf", T_CG),
            ("2010", "SVT", "t_2010_svt.pdf", T_CG),
            ("2009", "SVT", "t_2009_svt.pdf", T_CG),
            ("2008", "SVT", "t_2008_svt.pdf", T_CG),
            ("2007", "SVT", "t_2007_svt.pdf", T_CG),
            ("2006", "SVT", "t_2006_svt.pdf", T_CG),
            ("2005", "SVT", "t_2005_svt.pdf", T_CG),
            ("2004", "SVT", "t_2004_svt.pdf", T_CG),
        ]),
        ("Terminale · Philosophie", [
            ("2017", "Philosophie", "t_2017_philo.pdf", T_CG),
            ("2015", "Philosophie", "t_2015_philo.pdf", T_CG),
            ("2014", "Philosophie", "t_2014_philo.pdf", T_CG),
            ("2010", "Philosophie", "t_2010_philo.pdf", T_CG),
            ("2009", "Philosophie", "t_2009_philo.pdf", T_CG),
            ("2008", "Philosophie", "t_2008_philo.pdf", T_CG),
            ("2007", "Philosophie", "t_2007_philo.pdf", T_CG),
            ("2006", "Philosophie", "t_2006_philo.pdf", T_CG),
            ("2005", "Philosophie", "t_2005_philo.pdf", T_CG),
            ("2004", "Philosophie", "t_2004_philo.pdf", T_CG),
        ]),
        ("Terminale · Histoire", [
            ("2021", "Histoire", "t_2021_hist.pdf", CG_V + "Le texte de presse est résumé."),
            ("2017", "Histoire", "t_2017_hist.pdf", T_CG),
            ("2015", "Histoire", "t_2015_hist.pdf", T_CG),
            ("2014", "Histoire", "t_2014_hist.pdf", T_CG),
            ("2010", "Histoire", "t_2010_hist.pdf", T_CG),
            ("2009", "Histoire", "t_2009_hist.pdf", T_CG),
            ("2008", "Histoire", "t_2008_hist.pdf", T_CG),
            ("2007", "Histoire", "t_2007_hist.pdf", T_CG),
            ("2005", "Histoire", "t_2005_hist.pdf", T_CG),
            ("2004", "Histoire", "t_2004_hist.pdf", T_CG),
        ]),
        ("Terminale · Géographie", [
            ("2017", "Géographie", "t_2017_geo.pdf", T_CG),
            ("2015", "Géographie", "t_2015_geo.pdf", T_CG),
            ("2014", "Géographie", "t_2014_geo.pdf", T_CG),
            ("2010", "Géographie", "t_2010_geo.pdf", T_CG),
            ("2009", "Géographie", "t_2009_geo.pdf", T_CG),
            ("2008", "Géographie", "t_2008_geo.pdf", T_CG),
            ("2007", "Géographie", "t_2007_geo.pdf", T_CG),
            ("2006", "Géographie", "t_2006_geo.pdf", T_CG),
            ("2005", "Géographie", "t_2005_geo.pdf", T_CG),
            ("2004", "Géographie", "t_2004_geo.pdf", T_CG),
        ]),
        ("Terminale · Citoyenneté et droits de l’homme", [
            ("2015", "Citoyenneté et droits de l’homme", "t_2015_citoyen.pdf", T_CG),
            ("2014", "Citoyenneté et droits de l’homme", "t_2014_citoyen.pdf", T_CG),
            ("2010", "Citoyenneté et droits de l’homme", "t_2010_citoyen.pdf", T_CG),
            ("2009", "Citoyenneté et droits de l’homme", "t_2009_citoyen.pdf", T_CG),
            ("2008", "Citoyenneté et droits de l’homme", "t_2008_citoyen.pdf", T_CG),
            ("2007", "Citoyenneté et droits de l’homme", "t_2007_citoyen.pdf", T_CG),
            ("2006", "Citoyenneté et droits de l’homme", "t_2006_citoyen.pdf", T_CG),
            ("2005", "Citoyenneté et droits de l’homme", "t_2005_citoyen.pdf", T_CG),
            ("2004", "Citoyenneté et droits de l’homme", "t_2004_citoyen.pdf", T_CG),
        ]),
        ("Terminale · Sciences économiques et sociales", [
            ("2017", "Sciences économiques et sociales", "t_2017_eco.pdf", T_CG),
            ("2015", "Sciences économiques et sociales", "t_2015_eco.pdf", T_CG),
            ("2014", "Sciences économiques et sociales", "t_2014_eco.pdf", T_CG),
            ("2010", "Sciences économiques et sociales", "t_2010_eco.pdf", T_CG),
            ("2009", "Sciences économiques et sociales", "t_2009_eco.pdf", T_CG),
            ("2008", "Sciences économiques et sociales", "t_2008_eco.pdf", T_CG),
            ("2007", "Sciences économiques et sociales", "t_2007_eco.pdf", T_CG),
            ("2006", "Sciences économiques et sociales", "t_2006_eco.pdf", T_CG),
            ("2005", "Sciences économiques et sociales", "t_2005_eco.pdf", T_CG),
            ("2004", "Sciences économiques et sociales", "t_2004_eco.pdf", T_CG),
        ]),
        ("Terminale · Comptabilité", [
            ("2017", "Comptabilité", "t_2017_compt.pdf", T_CG),
            ("2015", "Comptabilité", "t_2015_compt.pdf", T_CG),
            ("2014", "Comptabilité", "t_2014_compt.pdf", T_CG),
            ("2010", "Comptabilité", "t_2010_compt.pdf", T_CG),
            ("2009", "Comptabilité", "t_2009_compt.pdf", T_CG),
            ("2008", "Comptabilité", "t_2008_compt.pdf", T_CG),
            ("2007", "Comptabilité", "t_2007_compt.pdf", T_CG),
            ("2006", "Comptabilité", "t_2006_compt.pdf", T_CG),
            ("2005", "Comptabilité", "t_2005_compt.pdf", T_CG),
            ("2004", "Comptabilité", "t_2004_compt.pdf", T_CG),
        ]),
        ("Terminale · Électrotechnique et électronique", [
            ("2017", "Électrotechnique et électronique", "t_2017_elec.pdf", T_CG),
            ("2015", "Électrotechnique et électronique", "t_2015_elec.pdf", T_CG + CG_Y),
            ("2014", "Électrotechnique et électronique", "t_2014_elec.pdf", T_CG),
            ("2010", "Électrotechnique et électronique", "t_2010_elec.pdf", T_CG),
            ("2009", "Électrotechnique et électronique", "t_2009_elec.pdf", T_CG),
            ("2008", "Électrotechnique et électronique", "t_2008_elec.pdf", T_CG + " L’en-tête porte 2007, mais le code du sujet est celui de 2008."),
        ]),
        ("Terminale · Études islamiques", [
            ("2017", "Études islamiques", "t_2017_islam.pdf", T_CG),
        ]),
        ("Première · Mathématiques", [
            ("2025", "Mathématiques", "p_2025_math.pdf", CG_V),
            ("2024", "Mathématiques", "p_2024_math.pdf", CG_V),
            ("2022", "Mathématiques", "p_2022_math.pdf", CG_V),
            ("2018", "Mathématiques", "p_2018_math.pdf", TR + "En-tête non vérifié : lue dans un recueil de préparation, la copie d’origine n’a pas été vue."),
            ("2017", "Mathématiques", "p_2017_math.pdf", T_CG),
            ("2015", "Mathématiques", "p_2015_math.pdf", T_CG),
            ("2014", "Mathématiques", "p_2014_math.pdf", T_CG + CG_F),
            ("2010", "Mathématiques", "p_2010_math.pdf", T_CG),
            ("2009", "Mathématiques", "p_2009_math.pdf", T_CG),
            ("2008", "Mathématiques", "p_2008_math.pdf", T_CG),
            ("2007", "Mathématiques", "p_2007_math.pdf", T_CG),
            ("2006", "Mathématiques", "p_2006_math.pdf", T_CG),
            ("2005", "Mathématiques", "p_2005_math.pdf", T_CG),
            ("2004", "Mathématiques", "p_2004_math.pdf", T_CG),
        ]),
        ("Première · Français", [
            ("2017", "Français", "p_2017_francais.pdf", T_CG),
            ("2015", "Français", "p_2015_francais.pdf", T_CG),
            ("2014", "Français", "p_2014_francais.pdf", T_CG),
            ("2010", "Français", "p_2010_francais.pdf", T_CG),
            ("2009", "Français", "p_2009_francais.pdf", T_CG),
            ("2008", "Français", "p_2008_francais.pdf", T_CG),
            ("2007", "Français", "p_2007_francais.pdf", T_CG),
            ("2006", "Français", "p_2006_francais.pdf", T_CG),
            ("2005", "Français", "p_2005_francais.pdf", T_CG),
            ("2004", "Français", "p_2004_francais.pdf", T_CG),
        ]),
        ("Première · Histoire", [
            ("2017", "Histoire", "p_2017_hist.pdf", T_CG),
            ("2015", "Histoire", "p_2015_hist.pdf", T_CG),
            ("2014", "Histoire", "p_2014_hist.pdf", CG_V),
            ("2010", "Histoire", "p_2010_hist.pdf", T_CG),
            ("2009", "Histoire", "p_2009_hist.pdf", T_CG),
            ("2008", "Histoire", "p_2008_hist.pdf", T_CG),
            ("2007", "Histoire", "p_2007_hist.pdf", T_CG),
            ("2006", "Histoire", "p_2006_hist.pdf", T_CG),
            ("2005", "Histoire", "p_2005_hist.pdf", T_CG),
            ("2004", "Histoire", "p_2004_hist.pdf", T_CG),
        ]),
        ("Première · Géographie", [
            ("2017", "Géographie", "p_2017_geo.pdf", T_CG),
            ("2015", "Géographie", "p_2015_geo.pdf", T_CG),
            ("2014", "Géographie", "p_2014_geo.pdf", T_CG),
            ("2010", "Géographie", "p_2010_geo.pdf", T_CG),
            ("2009", "Géographie", "p_2009_geo.pdf", T_CG),
            ("2008", "Géographie", "p_2008_geo.pdf", T_CG),
            ("2007", "Géographie", "p_2007_geo.pdf", T_CG),
            ("2006", "Géographie", "p_2006_geo.pdf", T_CG),
            ("2005", "Géographie", "p_2005_geo.pdf", T_CG),
            ("2004", "Géographie", "p_2004_geo.pdf", T_CG),
        ]),
        ("Première · Citoyenneté et droits de l’homme", [
            ("2017", "Citoyenneté et droits de l’homme", "p_2017_citoyen.pdf", T_CG),
            ("2015", "Citoyenneté et droits de l’homme", "p_2015_citoyen.pdf", T_CG),
            ("2014", "Citoyenneté et droits de l’homme", "p_2014_citoyen.pdf", T_CG),
            ("2010", "Citoyenneté et droits de l’homme", "p_2010_citoyen.pdf", T_CG),
            ("2009", "Citoyenneté et droits de l’homme", "p_2009_citoyen.pdf", T_CG),
            ("2008", "Citoyenneté et droits de l’homme", "p_2008_citoyen.pdf", T_CG),
            ("2007", "Citoyenneté et droits de l’homme", "p_2007_citoyen.pdf", T_CG),
            ("2006", "Citoyenneté et droits de l’homme", "p_2006_citoyen.pdf", T_CG),
            ("2005", "Citoyenneté et droits de l’homme", "p_2005_citoyen.pdf", T_CG),
            ("2004", "Citoyenneté et droits de l’homme", "p_2004_citoyen.pdf", T_CG),
        ]),
        ("Première · Anglais", [
            ("2025", "Anglais", "p_2025_anglais.pdf", CG_V + "Texte de presse résumé ; la dernière page manque."),
            ("2017", "Anglais", "p_2017_anglais.pdf", T_CG),
            ("2015", "Anglais", "p_2015_anglais.pdf", T_CG),
            ("2014", "Anglais", "p_2014_anglais.pdf", T_CG),
            ("2009", "Anglais", "p_2009_anglais.pdf", T_CG),
            ("2008", "Anglais", "p_2008_anglais.pdf", T_CG),
            ("2007", "Anglais", "p_2007_anglais.pdf", T_CG),
            ("2006", "Anglais", "p_2006_anglais.pdf", T_CG),
            ("2004", "Anglais", "p_2004_anglais.pdf", T_CG),
        ]),
        ("Première · Allemand", [
            ("2017", "Allemand", "p_2017_allemand.pdf", T_CG),
            ("2015", "Allemand", "p_2015_allemand.pdf", T_CG),
            ("2014", "Allemand", "p_2014_allemand.pdf", T_CG),
            ("2010", "Allemand", "p_2010_allemand.pdf", T_CG),
            ("2009", "Allemand", "p_2009_allemand.pdf", T_CG),
            ("2008", "Allemand", "p_2008_allemand.pdf", T_CG),
            ("2007", "Allemand", "p_2007_allemand.pdf", T_CG),
            ("2006", "Allemand", "p_2006_allemand.pdf", T_CG),
            ("2005", "Allemand", "p_2005_allemand.pdf", T_CG),
            ("2004", "Allemand", "p_2004_allemand.pdf", T_CG),
        ]),
        ("Première · Arabe", [
            ("2017", "Arabe", "p_2017_arabe.pdf", T_CG),
            ("2015", "Arabe", "p_2015_arabe.pdf", T_CG),
            ("2014", "Arabe", "p_2014_arabe.pdf", T_CG),
            ("2010", "Arabe", "p_2010_arabe.pdf", T_CG),
            ("2009", "Arabe", "p_2009_arabe.pdf", T_CG),
        ]),
        ("Première · Espagnol", [
            ("2017", "Espagnol", "p_2017_espagnol.pdf", T_CG),
            ("2015", "Espagnol", "p_2015_espagnol.pdf", T_CG),
            ("2014", "Espagnol", "p_2014_espagnol.pdf", T_CG),
            ("2010", "Espagnol", "p_2010_espagnol.pdf", T_CG),
            ("2009", "Espagnol", "p_2009_espagnol.pdf", T_CG),
            ("2008", "Espagnol", "p_2008_espagnol.pdf", T_CG),
            ("2007", "Espagnol", "p_2007_espagnol.pdf", T_CG),
            ("2006", "Espagnol", "p_2006_espagnol.pdf", T_CG),
            ("2005", "Espagnol", "p_2005_espagnol.pdf", T_CG),
            ("2004", "Espagnol", "p_2004_espagnol.pdf", T_CG),
        ]),
        ("Première · Grec", [
            ("2017", "Grec", "p_2017_grec.pdf", T_CG),
            ("2015", "Grec", "p_2015_grec.pdf", T_CG),
            ("2010", "Grec", "p_2010_grec.pdf", T_CG),
            ("2009", "Grec", "p_2009_grec.pdf", T_CG),
        ]),
        ("Première · Italien", [
            ("2017", "Italien", "p_2017_italien.pdf", T_CG),
            ("2015", "Italien", "p_2015_italien.pdf", T_CG),
            ("2014", "Italien", "p_2014_italien.pdf", T_CG),
            ("2010", "Italien", "p_2010_italien.pdf", T_CG),
            ("2009", "Italien", "p_2009_italien.pdf", T_CG),
            ("2008", "Italien", "p_2008_italien.pdf", T_CG),
            ("2007", "Italien", "p_2007_italien.pdf", T_CG),
            ("2006", "Italien", "p_2006_italien.pdf", T_CG),
            ("2005", "Italien", "p_2005_italien.pdf", T_CG),
            ("2004", "Italien", "p_2004_italien.pdf", T_CG),
        ]),
        ("Première · Latin", [
            ("2017", "Latin", "p_2017_latin.pdf", T_CG),
            ("2014", "Latin", "p_2014_latin.pdf", T_CG),
            ("2010", "Latin", "p_2010_latin.pdf", T_CG),
            ("2009", "Latin", "p_2009_latin.pdf", T_CG),
            ("2008", "Latin", "p_2008_latin.pdf", T_CG),
            ("2007", "Latin", "p_2007_latin.pdf", T_CG),
            ("2006", "Latin", "p_2006_latin.pdf", T_CG),
            ("2005", "Latin", "p_2005_latin.pdf", T_CG),
            ("2004", "Latin", "p_2004_latin.pdf", T_CG),
        ]),
        ("Première · Portugais", [
            ("2017", "Portugais", "p_2017_port.pdf", T_CG),
            ("2015", "Portugais", "p_2015_port.pdf", T_CG),
            ("2014", "Portugais", "p_2014_port.pdf", T_CG),
            ("2010", "Portugais", "p_2010_port.pdf", T_CG),
            ("2009", "Portugais", "p_2009_port.pdf", T_CG),
            ("2007", "Portugais", "p_2007_port.pdf", T_CG),
            ("2006", "Portugais", "p_2006_port.pdf", T_CG),
            ("2004", "Portugais", "p_2004_port.pdf", T_CG),
        ]),
        ("Première · Russe", [
            ("2015", "Russe", "p_2015_russe.pdf", T_CG),
            ("2010", "Russe", "p_2010_russe.pdf", T_CG),
            ("2009", "Russe", "p_2009_russe.pdf", T_CG),
        ]),
    ], ""),
    # FIN concours general
    "cfee": ("CFEE et entrée en sixième", "Certificat de fin d’études élémentaires, classe de CM2", [
        ("Session 2026 – scans et énoncés reconstitués d’après les guides", [
            ("2026", "Mathématiques · ressources et compétence", "mathematiques_2026-reconstitue.html", "Énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (pages imprimées 21–22 sur 25), pas un fac-similé. CR : cinq exercices, 40 points ; CC annoncé à 60 points. Le barème détaillé du CC totalise 59 points ; écart non corrigé dans le guide original. Fac-similé du sujet à retrouver."),
            ("2026", "Éducation au développement durable", "developpement-durable_2026-reconstitue.html", "Énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (pages imprimées 19–20 sur 25), pas un fac-similé. CR : six exercices, 24 points ; CC : 16 points, tableau sans réponses. Fac-similé du sujet à retrouver."),
            ("2026", "Éducation artistique", "education-artistique_2026-reconstitue.html", "Énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (page imprimée 23 sur 25), pas un fac-similé. Contrôle de la compétence : 10 points ; aucun dessin modèle imposé dans le guide. Fac-similé du sujet à retrouver."),
            ('2026', 'Découverte du monde · ressources et compétence', 'decouverte-du-monde_2026-reconstitue.html', 'Énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (pages imprimées 16–18 sur 25), pas un fac-similé. CR : 24 points, CC : 16 points. Quatre cellules à compléter dans le tableau des empires sont déduites des indications typographiques et du barème du guide ; disposition originale à vérifier.'),
            ('2026', 'Arabe · épreuve optionnelle (école classique)', 'arabe_2026-reconstitue.html', 'Énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (pages imprimées 24–25 sur 25), pas un fac-similé. Épreuve optionnelle d’arabe de l’école classique, 13 questions, 10 points. Texte ressaisi en Unicode, ordre des choix et colonnes conservé sans flèches ni réponses. Le scan DEXCO 1/1 a été consulté et concorde avec cet énoncé (ACAGES, lecture libre, p. 2) ; fichier original à obtenir, non hébergé ici.'),
            ('2026', 'Langue et communication · français', 'langue-communication_2026-reconstitue.html', 'Contrôle des ressources (CR, 40 points) : deux photos complètes du sujet DEXCO, session 2026 imprimée, tampon visible, pages 1/2 et 2/2 (Education SN, 17 juin 2026), assemblées sans retouche en PDF local. Transcription vérifiée sur les deux pages. Contrôle de la compétence (CC, 60 points) : énoncé reconstitué d’après le guide officiel de correction DEXCO 2026 (pages imprimées 13–15 sur 25 pour l’ensemble) ; photo originale de la CC à retrouver.'),
        ]),
        ("Session 2025 – sujets originaux", [
            ("2025", "Mathématiques · ressources et compétence", "mathematiques_2025.pdf", T_CFEE_2025),
            ("2025", "Langue et communication · français", "langue-communication_2025.pdf", T_CFEE_2025),
            ("2025", "Découverte du monde", "decouverte-du-monde_2025.pdf", T_CFEE_2025),
            ("2025", "Éducation au développement durable", "developpement-durable_2025.pdf", T_CFEE_2025),
            ("2025", "Éducation artistique", "education-artistique_2025.pdf", T_CFEE_2025),
            ("2025", "Arabe · épreuve optionnelle", "arabe_2025.pdf", T_CFEE_2025),
        ]),
        ("Session 2024 – sujets et scans vérifiés", [
            ("2024", "Découverte du monde", "decouverte-du-monde_2024.pdf", "Fac-similé DEXCO, session 2024 imprimée, copie web (Epreuvesetcorriges) vérifiée page par page. PDF source conservé sans modification."),
            ("2024", "Éducation au développement durable", "developpement-durable_2024.pdf", "Fac-similé DEXCO, session 2024 imprimée, copie web (Epreuvesetcorriges) vérifiée page par page. PDF source conservé sans modification."),
            ("2024", "Éducation artistique", "education-artistique_2024.pdf", "Fac-similé DEXCO, session 2024 imprimée, copie web (Epreuvesetcorriges) vérifiée page par page. PDF source conservé sans modification."),
            ("2024", "Langue et communication · français", "langue-communication_2024.pdf", "Fac-similés DEXCO, session 2024 imprimée : contrôle des ressources (2/2) et contrôle de la compétence (1/1). Copie réunie à partir de deux PDF web, rendu des pages identique aux sources."),
            ("2024", "Mathématiques", "mathematiques_2024.html", "Transcription non officielle vérifiée sur les fac-similés DEXCO 2024. <a href=\"sujets/mathematiques-ressources_2024.pdf\">PDF ressources (2/2)</a> · <a href=\"sujets/mathematiques-competence_2024-partiel.pdf\">PDF compétence (1/2, énoncé lisible ; seconde feuille manquante)</a>."),
            ("2024", "Arabe · épreuve optionnelle", "arabe_2024.html", T_CFEE_2020),
        ]),
        ("Session 2023 – sujets et scans vérifiés", [
            ("2023", "Découverte du monde", "decouverte-du-monde_2023.pdf", "Fac-similé DEXCO, session 2023 imprimée, copie web (Epreuvesetcorriges) vérifiée page par page. PDF source conservé sans modification."),
            ("2023", "Éducation au développement durable", "developpement-durable_2023.pdf", "Fac-similés DEXCO, session 2023 imprimée : contrôle des ressources (page 1/2) et contrôle de la compétence (page 2/2). Copie réunie à partir de deux PDF web, rendu des pages identique aux sources."),
            ("2023", "Langue et communication · français", "langue-communication_2023.pdf", "Fac-similés DEXCO, session 2023 imprimée : contrôle des ressources (2/2) et contrôle de la compétence (1/1). Copie réunie à partir de deux PDF web, rendu des pages identique aux sources."),
            ("2023", "Mathématiques", "mathematiques_2023.html", "Transcription non officielle vérifiée sur les fac-similés DEXCO 2023. <a href=\"sujets/mathematiques-ressources_2023.pdf\">PDF ressources (2/2)</a> · <a href=\"sujets/mathematiques-competence_2023-partiel.pdf\">PDF compétence (1/2, énoncé lisible ; seconde feuille manquante)</a>."),
            ("2023", "Éducation artistique", "education-artistique_2023.pdf", "Fac-similé DEXCO complet, session 2023 imprimée, EPSA–EA page 1/1 ; copie web Le Petit Koldois (22 juin 2023, recueil PDF p.6/7). Consigne bilingue et dessin de maison intégraux. Page extraite sans retouche, pixels identiques au PDF source."),
            ("2023", "Arabe · épreuve optionnelle (école classique)", "arabe_2023-copie-web.pdf", "Copie web du sujet, pied et code à retrouver. Session 2023 imprimée, tampon MEN/DEXCO visible ; copie Le Petit Koldois (22 juin 2023, recueil PDF p.7/7). Les 14 questions (10 points) sont lisibles et complètes dans cette copie ; pied et pagination non visibles. Page extraite sans retouche, pixels identiques au PDF source. Fac-similé intégral à retrouver."),
        ]),
        ("Sessions récentes (transcriptions)", [
            ("2022", "Mathématiques", "mathematiques_2022.html", T_CFEE_RECENT),
            ("2022", "Découverte du monde", "decouverte-du-monde_2022.html", T_CFEE_RECENT),
            ("2022", "Éducation au développement durable", "developpement-durable_2022.html", T_CFEE_2020),
            ("2022", "Langue et communication · français", "langue-communication_2022.html", T_CFEE_2020 + " Le texte d’auteur est résumé."),
            ("2022", "Éducation artistique", "education-artistique_2022.html", T_CFEE_2020 + " Dessin refait pour le site."),
            ("2022", "Arabe · épreuve facultative", "arabe_2022.html", T_CFEE_2020),
            ("2022", "Langue et communication · français · entraînement complémentaire", "langue-communication-competence_2022.html", "Entraînement rédigé pour le site (40 points), distinct du sujet de 2022, avec son corrigé et la compétence de 2022 commentée."),
            ("2021", "Mathématiques", "mathematiques_2021.html", T_CFEE_2020),
            ("2021", "Langue et communication · français", "langue-communication_2021.html", T_CFEE_2020),
            ("2021", "Découverte du monde", "decouverte-du-monde_2021.html", T_CFEE_2020),
            ("2021", "Éducation au développement durable", "developpement-durable_2021.html", T_CFEE_2020),
            ("2021", "Éducation artistique", "education-artistique_2021.html", T_CFEE_2020),
            ("2020", "Mathématiques", "mathematiques_2020.html", T_CFEE_2020 + " Énoncé partiel : le coloriage de l’exercice 2 est illisible sur la copie ; fraction coloriée non déterminable, aucun coloriage inventé."),
            ("2020", "Langue et communication · français", "langue-communication_2020.html", T_CFEE_2020 + " Sujet adapté : le texte d’auteur est résumé, les questions sont présentes mais certaines nécessitent le texte original. Contrôle de la compétence complet."),
            ("2020", "Découverte du monde", "decouverte-du-monde_2020.html", T_CFEE_2020),
            ("2020", "Éducation au développement durable", "developpement-durable_2020.html", T_CFEE_2020),
            ("2020", "Éducation artistique", "education-artistique_2020.html", T_CFEE_2020),
        ]),
        ("Session 2019 – copies web RESAFAD", [
            ("2019", "Mathématiques", "mathematiques_2019-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2019", "Langue et communication · français", "langue-communication_2019-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2019", "Découverte du monde", "decouverte-du-monde_2019-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2019", "Éducation au développement durable", "developpement-durable_2019-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2019", "Éducation artistique", "education-artistique_2019-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle de la compétence."),
        ]),
        ("Session 2018 – copies web RESAFAD", [
            ("2018", "Mathématiques", "mathematiques_2018-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2018", "Langue et communication · français", "langue-communication_2018-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2018", "Découverte du monde", "decouverte-du-monde_2018-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2018", "Éducation au développement durable", "developpement-durable_2018-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle des ressources et de la compétence."),
            ("2018", "Éducation artistique", "education-artistique_2018-resafad.pdf", "Extrait d’une copie web retapée par le RESAFAD Sénégal (portail CM2 Examen, MEN ; Yaye Sadio). Commentaires et interface non reproduits. Ce n’est pas un fac-similé DEXCO. Texte, figures et tableaux de l’énoncé conservés. Contrôle de la compétence."),
        ]),
        ("Session 2017 – fac-similés DEXCO (AUF)", [
            ("2017", "Mathématiques · ressources et compétence", "cfee-2017-maths-sujet-auf.pdf", "Fac-similé DEXCO, session 2017 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 2/2."),
            ("2017", "Langue et communication · français", "cfee-2017-langue-sujet-auf.pdf", "Fac-similé DEXCO, session 2017 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 3/3 et de la compétence 2/2."),
            ("2017", "Découverte du monde · ressources et compétence", "cfee-2017-dm-sujet-auf.pdf", "Fac-similé DEXCO, session 2017 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 1/1. Les titres du portail comportent une inversion. Pour la sécurité, les appareils à gaz ne doivent être manipulés que par un adulte compétent. Assemblage de pages originales sans modification des pixels."),
            ("2017", "Éducation au développement durable · ressources et compétence", "cfee-2017-edd-sujet-auf.pdf", "Fac-similé DEXCO, session 2017 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 1/1. Les institutions, règles et données historiques sont à replacer en 2017. Assemblage de pages originales sans modification des pixels."),
        ]),
        ("Session 2016 – fac-similés DEXCO (AUF)", [
            ("2016", "Mathématiques · ressources et compétence", "cfee-2016-maths-sujet-auf.pdf", "Fac-similé DEXCO, session 2016 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 2/2."),
            ("2016", "Langue et communication · français (copie partielle)", "cfee-2016-langue-sujet-auf.pdf", "Fac-similé DEXCO, session 2016 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Copie AUF partielle. Contrôle des ressources complet (3/3) et compétence : énoncé p. 1/2 ; p. 2/2 non retrouvée. Proposition de rédaction originale non officielle disponible, sans prétendre compléter le scan. Le texte est reproduit tel qu’il est attribué dans le document historique."),
            ("2016", "Découverte du monde · ressources (PDF) et compétence adaptée", "cfee-2016-dm-sujet-auf.pdf", "Fac-similé DEXCO, session 2016 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Copie AUF partielle. Contrôle des ressources 2/2 ; fac-similé de la compétence non retrouvé. Un complément adapté, recoupé entre la compilation CFEE 2016 et le fascicule Réseau scolaire, ainsi que son corrigé original non officiel, sont disponibles séparément. Le titre du portail AUF est erroné, le document imprimé fait foi."),
            ("2016", "Éducation au développement durable · ressources et compétence", "cfee-2016-edd-sujet-auf.pdf", "Fac-similé DEXCO, session 2016 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 2/2. Les données de santé historiques ne remplacent pas un avis médical. Assemblage de pages originales sans modification des pixels."),
        ]),
        ("Session 2015 – fac-similés DEXCO (AUF)", [
            ("2015", "Mathématiques · ressources et compétence", "cfee-2015-maths-sujet-auf.pdf", "Fac-similé DEXCO, session 2015 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 2/2 ; seule la compétence porte la mention « session normale ». Le fichier AUF intitulé Français contient aussi les deux pages de ressources mathématiques. Assemblage de pages originales sans modification des pixels."),
            ("2015", "Langue et communication · français", "cfee-2015-langue-sujet-auf.pdf", "Fac-similé DEXCO, session 2015 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 4/4 et de la compétence 1 page avec énoncé et lignes de réponse. Assemblage de pages originales sans modification des pixels."),
            ("2015", "Découverte du monde · compétence (PDF) et ressources adaptées", "cfee-2015-dm-sujet-auf.pdf", "Fac-similé DEXCO, session 2015 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Copie AUF partielle. Contrôle de la compétence 1/1 ; fac-similé des ressources non retrouvé. Les dix exercices sont reformulés d’après le fascicule Réseau scolaire et une copie de corrigé de la session 2015, avec un corrigé rédigé non officiel séparé."),
            ("2015", "Éducation au développement durable · ressources et compétence", "cfee-2015-edd-sujet-auf.pdf", "Fac-similé DEXCO, session 2015 imprimée ; source : programme APPRENDRE (AUF), document vérifié page par page. Contrôle des ressources 2/2 et de la compétence 1/1. Les symptômes d’un enfant ne suffisent pas à diagnostiquer une maladie : en cas de fièvre, consulter rapidement un professionnel de santé. Assemblage de pages originales sans modification des pixels."),
        ]),
        ("Sessions 2013 et 2014 – copies web et source universitaire", [
            ("2014", "Mathématiques · ressources et compétence", "mathematiques_2014.html", T_CFEE_1314),
            ("2014", "Langue et communication · français", "langue-communication_2014.html", T_CFEE_1314 + " Le texte est résumé."),
            ("2014", "Découverte du monde", "decouverte-du-monde_2014.html", T_CFEE_1314),
            ("2014", "Éducation au développement durable", "developpement-durable_2014.html", T_CFEE_1314 + " Barème des ressources non retrouvé."),
            ("2013", "Mathématiques · ressources et compétence", "mathematiques_2013.html", T_CFEE_1314 + " Contrôle des ressources (40 points) et de la compétence (60 points)."),
            ("2013", "Langue et communication · français", "langue-communication_2013.html", "Sujet adapté, source universitaire vérifiée : session 2013 imprimée, trois pages CR (pied DEXCO 1/3 à 3/3) et feuille CC (60 points). Le texte d’auteur est résumé au minimum et les questions sont reformulées. Photographies originales consultables dans la thèse de Sakho (2017), annexe I, pp. 233–236 ; non republiées ici."),
            ("2013", "Découverte du monde", "decouverte-du-monde_2013.html", "Sujet partiel, source web recoupée : version reformulée de la compilation CFEE 2013 et de la copie RESAFAD datée du 5 juillet 2013 pour la compétence ; corrigé IEF Sangalcam utilisé comme recoupement, en-tête DEXCO non vérifié. Ressources : choix des exercices 3, 4 et 7 non retrouvés ; compétence consultable. Aucun fac-similé hébergé."),
            ("2013", "Éducation au développement durable", "developpement-durable_2013.html", "Sujet adapté, source web recoupée : questions reformulées à partir de la compilation CFEE 2013, contrôlées avec les copies RESAFAD et IEF Sangalcam. Ressources et compétence ; en-tête DEXCO non vérifié, aucun fac-similé hébergé."),
        ]),
        ("Calcul", [
            ("2012", "Calcul", "calcul_2012.pdf", T_CFEE),
            ("2010", "Calcul", "calcul_2010.pdf", T_CFEE),
            ("2009", "Calcul", "calcul_2009.pdf", T_CFEE),
            ("2008", "Calcul", "calcul_2008.pdf", T_CFEE),
            ("2007", "Calcul", "calcul_2007.pdf", T_CFEE),
            ("2006", "Calcul", "calcul_2006.pdf", T_CFEE),
            ("2005", "Calcul", "calcul_2005.pdf", T_CFEE),
            ("2004", "Calcul", "calcul_2004.pdf", T_CFEE),
            ("2003", "Calcul", "calcul_2003.pdf", T_CFEE),
            ("2002", "Calcul", "calcul_2002.pdf", T_CFEE),
            ("2001", "Calcul", "calcul_2001.pdf", T_CFEE),
            ("2000", "Calcul", "calcul_2000.pdf", T_CFEE),
            ("1999", "Calcul", "calcul_1999.pdf", T_CFEE),
            ("1998", "Calcul", "calcul_1998.pdf", T_CFEE),
            ("1997", "Calcul", "calcul_1997.pdf", T_CFEE),
            ("1996", "Calcul", "calcul_1996.pdf", T_CFEE),
            ("1995", "Calcul", "calcul_1995.pdf", T_CFEE),
            ("1993", "Calcul", "calcul_1993.pdf", T_CFEE + " Le même texte est aussi classé à l’année 1994 dans l’archive."),
            ("1992", "Calcul", "calcul_1992.pdf", T_CFEE),
        ]),
        ("Questions de cours", [
            ("2012", "Questions de cours", "cours_2012.pdf", T_CFEE),
            ("2010", "Questions de cours", "cours_2010.pdf", T_CFEE),
            ("2009", "Questions de cours", "cours_2009.pdf", T_CFEE),
            ("2008", "Questions de cours", "cours_2008.pdf", T_CFEE),
            ("2007", "Questions de cours", "cours_2007.pdf", T_CFEE),
            ("2006", "Questions de cours", "cours_2006.pdf", T_CFEE),
            ("2005", "Questions de cours", "cours_2005.pdf", T_CFEE),
            ("2004", "Questions de cours", "cours_2004.pdf", T_CFEE),
            ("2003", "Questions de cours", "cours_2003.pdf", T_CFEE),
            ("2002", "Questions de cours", "cours_2002.pdf", T_CFEE),
            ("2001", "Questions de cours", "cours_2001.pdf", T_CFEE),
            ("2000", "Questions de cours", "cours_2000.pdf", T_CFEE),
            ("1999", "Questions de cours", "cours_1999.pdf", T_CFEE),
            ("1998", "Questions de cours", "cours_1998.pdf", T_CFEE),
            ("1997", "Questions de cours", "cours_1997.pdf", T_CFEE),
            ("1996", "Questions de cours", "cours_1996.pdf", T_CFEE),
            ("1995", "Questions de cours", "cours_1995.pdf", T_CFEE),
            ("1994", "Questions de cours", "cours_1994.pdf", T_CFEE),
            ("1993", "Questions de cours", "cours_1993.pdf", T_CFEE),
            ("1992", "Questions de cours", "cours_1992.pdf", T_CFEE),
        ]),
        ("Rédaction", [
            ("2012", "Rédaction", "redaction_2012.pdf", T_CFEE),
            ("2011", "Rédaction", "redaction_2011.pdf", T_CFEE),
            ("2010", "Rédaction", "redaction_2010.pdf", T_CFEE),
            ("2009", "Rédaction", "redaction_2009.pdf", T_CFEE),
            ("2008", "Rédaction", "redaction_2008.pdf", T_CFEE),
            ("2007", "Rédaction", "redaction_2007.pdf", T_CFEE),
            ("2006", "Rédaction", "redaction_2006.pdf", T_CFEE),
            ("2005", "Rédaction", "redaction_2005.pdf", T_CFEE),
            ("2003", "Rédaction", "redaction_2003.pdf", T_CFEE),
            ("2002", "Rédaction", "redaction_2002.pdf", T_CFEE),
            ("2001", "Rédaction", "redaction_2001.pdf", T_CFEE),
            ("1999", "Rédaction", "redaction_1999.pdf", T_CFEE),
            ("1997", "Rédaction", "redaction_1997.pdf", T_CFEE),
            ("1995", "Rédaction", "redaction_1995.pdf", T_CFEE),
            ("1994", "Rédaction", "redaction_1994.pdf", T_CFEE),
            ("1993", "Rédaction", "redaction_1993.pdf", T_CFEE),
        ]),
        ("Dictée et questions", [
            ("2012", "Dictée et questions", "dictee_2012.pdf", T_CFEE),
            ("2011", "Dictée et questions", "dictee_2011.pdf", T_CFEE),
            ("2010", "Dictée et questions", "dictee_2010.pdf", T_CFEE),
            ("2009", "Dictée et questions", "dictee_2009.pdf", T_CFEE),
            ("2008", "Dictée et questions", "dictee_2008.pdf", T_CFEE),
            ("2007", "Dictée et questions", "dictee_2007.pdf", T_CFEE),
            ("2006", "Dictée et questions", "dictee_2006.pdf", T_CFEE),
            ("2005", "Dictée et questions", "dictee_2005.pdf", T_CFEE),
            ("2004", "Dictée et questions", "dictee_2004.pdf", T_CFEE),
            ("2003", "Dictée et questions", "dictee_2003.pdf", T_CFEE),
            ("2002", "Dictée et questions", "dictee_2002.pdf", T_CFEE),
            ("2001", "Dictée et questions", "dictee_2001.pdf", T_CFEE),
            ("2000", "Dictée et questions", "dictee_2000.pdf", T_CFEE),
            ("1999", "Dictée et questions", "dictee_1999.pdf", T_CFEE),
            ("1998", "Dictée et questions", "dictee_1998.pdf", T_CFEE),
            ("1997", "Dictée et questions", "dictee_1997.pdf", T_CFEE),
            ("1996", "Dictée et questions", "dictee_1996.pdf", T_CFEE),
            ("1995", "Dictée et questions", "dictee_1995.pdf", T_CFEE),
            ("1994", "Dictée et questions", "dictee_1994.pdf", T_CFEE),
            ("1993", "Dictée et questions", "dictee_1993.pdf", T_CFEE),
            ("1992", "Dictée et questions", "dictee_1992.pdf", T_CFEE),
        ]),
    ], ""),
    "fastef": ("FASTEF", "Concours d’entrée à la FASTEF, ex-École normale supérieure (UCAD, Dakar), et recrutement d’élèves-professeurs à l’UGB · sujets publics", [
        ("Niveau bac", [
            ("2024", "Lettres-Anglais", "2024_lettres_anglais_bac.pdf", T_FASTEF + " Le texte d’auteur est résumé."),
            ("2023", "Histoire-géographie", "2023_hg_bac.pdf", UCAD),
            ("2020", "Mathématiques", "2020_maths_bac.pdf", T_SUNU),
            ("2018", "Physique-chimie", "2018_pc_bac.pdf", T_FASTEF + " Figures redessinées."),
            ("2013", "Physique-chimie", "2013_pc_bac.pdf", ORIG + "Pages 1 et 3 seulement : la page 2 manque."),
        ]),
        ("Niveau licence · Mathématiques", [("2024", "Mathématiques", "2024_maths_licence.pdf", UCAD),
            ("2021", "Section F1A", "2021_maths_licence.pdf", T_FASTEF),
            ("2020", "Section F1A", "2020_maths_licence.pdf", T_FASTEF)]),
        ("Niveau licence · Physique et chimie", [("2024", "Physique", "2024_physique_licence.pdf", UCAD), ("2024", "Chimie", "2024_chimie_licence.pdf", UCAD),
            ("2011", "Physique, page 2 seulement", "2011_physique_page2.pdf", ORIG + "Une seule page trouvée, avec des notes manuscrites. L’année et le niveau ne sont pas écrits dessus : 2011 vient du nom du fichier."),
            ("2000", "Sciences physiques (École normale supérieure)", "2000_ens_sciences_physiques_licence.pdf", ORIG + "Pages 1 et 5 seulement, sur 5.")]),
        ("Niveau licence · SVT", [
            ("2016", "Géologie", "2016_geologie_licence.pdf", T_FASTEF),
            ("2015", "Biologie végétale et biologie animale (octobre)", "2015_biologie_licence.pdf", T_FASTEF + " Les planches de dessins de biologie animale ne sont pas reprises."),
            ("2015 ?", "Géologie", "2015_geologie_licence.pdf", T_FASTEF + " Le dernier chiffre de l’année est coupé : 2015 ou 2016."),
            ("2015", "Biologie animale et biologie végétale (janvier)", "2015_janvier_biologie_licence.pdf", T_FASTEF),
            ("2013", "Géologie", "2013_geologie_licence.pdf", T_FASTEF),
            ("2012", "Géologie", "2012_geologie_licence.pdf", T_FASTEF + " La photographie de l’exercice 3 n’est pas reprise."),
            ("2011", "Biologie végétale et géologie", "2011_svt_licence.pdf", T_FASTEF + " Le document 2 de biologie végétale manque."),
            ("2009", "Biologie végétale et géologie", "2009_svt_licence.pdf", T_FASTEF + " Le dessin de plante n’est pas repris."),
            ("Sans date", "Biologie végétale", "sans_date_biologie_vegetale_licence.pdf", T_FASTEF + " L’année n’est pas écrite."),
        ]),
        ("Niveau licence · Histoire-géographie et anglais", [("2024", "Histoire-géographie", "2024_hg_licence.pdf", UCAD),
            ("2023", "Anglais", "2023_anglais_licence.pdf", T_FASTEF + " Les extraits d’ouvrages sont résumés.")]),
        ("Niveau master ou maîtrise", [("2024", "Histoire-géographie", "2024_hg_master.pdf", UCAD),
            ("2024", "Physique", "2024_physique_master.pdf", UCAD), ("2024", "Chimie", "2024_chimie_master.pdf", UCAD),
            ("2008", "SVT : écologie, section F1B1", "2008_ecologie_maitrise.pdf", T_FASTEF),
            ("2003", "Sciences physiques (École normale supérieure)", "2003_ens_sciences_physiques_maitrise.pdf", ORIG + "Trois pages seulement (dont la première et la dernière) : le sujet est incomplet.")]),
        ("Élèves-professeurs, Université Gaston Berger (Saint-Louis)", [
            ("2025", "Physique-chimie, niveau bac", "2025_ugb_pc_bac.pdf", TR + "En-tête de l’Université Gaston Berger visible sur la copie. Figures redessinées.")]),
        ("Examen du CAE-CEM (fin de formation)", [
            ("2011", "Mathématiques, pédagogie", "2011_caecem_maths.pdf", CAEC), ("2011", "Lettres", "2011_caecem_lettres.pdf", CAEC),
            ("2010", "Mathématiques, pédagogie", "2010_caecem_maths.pdf", CAEC), ("2010", "Lettres", "2010_caecem_lettres.pdf", CAEC),
            ("2010", "Histoire-géographie", "2010_caecem_hg.pdf", CAEC)]),
    ], ""),
    "sante": ("Santé : infirmier et sage-femme", "Concours d’entrée à l’École nationale de Développement sanitaire et social (ENDSS) et dans les Centres régionaux de Formation en Santé", [
        ("Infirmier d’État", [
            ("2016", "Mathématiques", "2016_infirmier_maths.pdf", T_SANTE),
            ("2016", "SVT", "2016_infirmier_svt.pdf", T_SANTE + " Schémas redessinés et simplifiés."),
            ("2015 ?", "Mathématiques", "2015_infirmier_maths.pdf", T_SANTE + " Le dernier chiffre de l’année est coupé sur la photo."),
            ("2015–2016", "Dissertation", "2015_2016_infirmier_dissertation.pdf", T_SANTE + " Le sujet de 2016 est ajouté à la main sur la copie : origine non vérifiée."),
            ("2014", "SVT", "2014_infirmier_svt.pdf", T_SANTE + " Tracés redessinés."),
        ]),
        ("Sage-femme d’État", [
            ("2015", "SVT", "2015_sage_femme_svt.pdf", T_SANTE + " Graphique redessiné."),
            ("2015", "Dissertation", "2015_sage_femme_dissertation.pdf", T_SANTE),
            ("2014", "Mathématiques", "2014_sage_femme_maths.pdf", T_SANTE),
            ("2014", "Dissertation", "2014_sage_femme_dissertation.pdf", T_SANTE),
        ]),
        ("Diplôme d’État d’infirmier (examen de fin d’études)", [
            ("2025", "Épreuve écrite, première session", "2025_infirmier_diplome.pdf", TR + "En-tête du ministère de la Santé et de l’Hygiène publique visible sur la copie. Ce n’est pas un concours d’entrée."),
        ])], ""),
    "douanes": ("Douanes", "Concours des contrôleurs, des agents de constatation et des agents brevetés des Douanes", [
        ("Concours directs récents", [
            ("2018", "Maths, contrôleurs et sous-officiers", "2018_maths_controleurs.pdf", TR + "En-tête de la Direction générale des Douanes visible sur le document lu."),
            ("2018", "Maths, agents de constatation et brevetés", "2018_maths_agents.pdf", TR + "En-tête de la Direction générale des Douanes cité par le document lu."),
            ("2018", "Culture générale", "2018_culture_generale.pdf", T_SUNU),
        ]),
        ("Concours direct 2013, sujets originaux", [
            ("2013", "Section B, contrôleurs : droit, géographie, maths, dissertation", "2013_section_b.pdf", DOUO),
            ("2013", "Section C : maths, dictée, géographie, dissertation", "2013_section_c.pdf", DOUO),
            ("2013", "Section D : dictée et questions, géographie, maths, rédaction", "2013_section_d.pdf", DOUO),
        ]),
        ("Concours direct et professionnel", [
            ("2002", "Géographie, français, service pratique, procès-verbal", "2002.pdf", T_DOUANE),
            ("2001", "Géographie, français, maths, contentieux, procès-verbal", "2001.pdf", T_DOUANE),
            ("Sans date", "Rédaction et géographie", "sans_date_agents_constatation.pdf", T_DOUANE),
        ])], "Les sujets de 2001 et 2002 sont anciens : le format du concours a pu changer depuis."),
    "police": ("Police", "Concours direct des élèves sous-officiers de la Police nationale", [
        ("Session 2017", [(
            "2017", t, f"2017_{f}.pdf", "En-tête du ministère de l’Intérieur et de la Direction générale de la Police nationale, dans une version retapée publiée par fomesoutra.com. Copie d’origine non vue.")
            for t, f in (("Français", "francais"), ("Histoire-géographie", "histoire_geographie"), ("Droit public", "droit_public"))])], ""),
    "gendarmerie": ("Gendarmerie", "Concours direct de l’école des sous-officiers de la Gendarmerie nationale (ESOGN)", [
        ("Mathématiques", [("2026", "Concours direct ESOGN", "2026_esogn_maths.pdf", TR + "En-tête non vérifié : seul le titre du concours est visible.")])], ""),
    "armee": ("Armée : sous-officiers", "Concours direct de l’École nationale des sous-officiers d’active (ENSOA, Kaolack)", [
        ("40e promotion", [
            ("2020", "Mathématiques", "2020_ensoa_maths.pdf", TR + "En-tête non visible sur la photo de cette épreuve."),
            ("2020", "Français, histoire et géographie", "2020_ensoa_francais_hg.pdf", TR + "En-tête de l’État-major général des armées visible sur la photo."),
        ])], ""),
    "ecoles-militaires": ("Écoles militaires préparatoires", "Concours d’entrée en 6e aux écoles militaires préparatoires", [
        ("Session 2026", [
            ("2026", "Mathématiques : opérations", "2026_operations.pdf", EMP), ("2026", "Dictée", "2026_dictee.pdf", EMP),
            ("2026", "Texte suivi de questions", "2026_texte.pdf", EMP),
        ]),
        ("Session 2025", [
            ("2025", "Mathématiques : opérations", "2025_operations.pdf", EMP5), ("2025", "Mathématiques : problème", "2025_probleme.pdf", EMP5),
            ("2025", "Rédaction", "2025_redaction.pdf", EMP5), ("2025", "Texte suivi de questions", "2025_texte.pdf", EMP5 + " Le texte d’auteur est résumé."),
        ]),
        ("Sessions 2019 à 2021 : dictée, texte, rédaction, opérations, problème", [
            ("2021", "Session complète", "2021_complet.pdf", EMPA), ("2020", "Session complète", "2020_complet.pdf", EMPA),
            ("2019", "Session complète", "2019_complet.pdf", EMPA),
        ]),
        ("Sessions plus anciennes", [
            ("2001–2009", "Mathématiques : opérations (5 sessions)", "2001_2009_operations.pdf", EMPV),
            ("2004–2008", "Mathématiques : problèmes (4 sessions)", "2004_2008_problemes.pdf", EMPV + " Deux croquis et trois fractions manquent dans la source."),
            ("1994–2011", "Rédaction (11 sessions)", "1994_2011_redaction.pdf", EMPV),
        ])], ""),
    "ensa": ("ENSA Thiès", "Concours d’entrée à l’École nationale supérieure d’Agriculture (Université de Thiès)", [
        (nom_m, [(a, nom_m, f"{a}_{k}.pdf", ENSA) for a in ("2019", "2018", "2015", "2014", "2013", "2012", "2011")]
         + ([("2011", "Session de remplacement", "2011_pc_remplacement.pdf", ENSA)] if k == "pc" else []))
        for k, nom_m in (("maths", "Mathématiques"), ("pc", "Sciences physiques"), ("svt", "SVT"))], ""),
    "esp": ("ESP Dakar", "École supérieure polytechnique (UCAD) : tests d’entrée après le bac et concours d’entrée en cycle ingénieur", [
        (f"Tests d’entrée après le bac, {an}", [(an, t, f"tests_{an}_{k}.pdf", TR + "En-tête de l’ESP et mention « Tests " + an + " » visibles sur la copie. " + ("Les fautes des propositions sont voulues par l’épreuve." if k == "francais" else "")) for t, k in l])
        for an, l in (("2017", (("Mathématiques", "maths"), ("Physique et électricité", "physique"), ("Français", "francais"), ("Anglais", "anglais"))),
                      ("2016", (("Mathématiques", "maths"), ("Électricité et physique", "physique"), ("Français", "francais"), ("Anglais", "anglais"))),
                      ("2015", (("Français", "francais"), ("Anglais", "anglais"))))] + [
        (t + ", cycle ingénieur", [(a, sess, f"{a[:4]}_{k}.pdf", "En-tête « École supérieure polytechnique » visible. Copie numérisée publiée par concoursn.com et samabac.sn.") for a, sess in l])
        for t, k, l in (
            ("Mathématiques", "maths", (("2014", "Concours 2014-2015"), ("2013", "Concours 2013-2014"), ("2012", "Concours 2012"), ("2011", "Concours 2011-2012"), ("2010", "Concours 2010-2011"))),
            ("Physique", "physique", (("2014", "Concours 2014"), ("2013", "Concours ingénieurs 2013"), ("2011", "Concours 2011-2012"))))],
        "Les tests d’entrée sont de niveau terminale. Les sujets du cycle ingénieur sont de niveau bac + 2 : ils portent sur le programme des deux premières années d’études supérieures, pas sur celui de terminale."),
    "cnft": ("Eaux et forêts, agriculture (CNFT)", "Concours d’entrée en 1re année dans les Centres nationaux de formation des techniciens, spécialité développement rural (niveau BFEM)", [
        ("Mathématiques", [
            ("2013", "Mathématiques", "2013_maths.pdf", CNFT), ("2010", "Mathématiques", "2010_maths.pdf", CNFT), ("2005", "Mathématiques", "2005_maths.pdf", CNFT),
            ("2001", "Mathématiques", "2001_maths.pdf", CNFT), ("1999", "Mathématiques", "1999_maths.pdf", CNFT), ("1998", "Mathématiques", "1998_maths.pdf", CNFT),
            ("1997", "Mathématiques", "1997_maths.pdf", CNFT), ("Sans date", "Sujet 1", "sans_date_maths_1.pdf", CNFT + SD), ("Sans date", "Sujet 2", "sans_date_maths_2.pdf", CNFT + SD),
        ]),
        ("SVT", [
            ("2013", "SVT", "2013_svt.pdf", CNFT + " La copie s’arrête à la page 2 sur 3."), ("2005", "SVT", "2005_svt.pdf", CNFT), ("2000", "SVT", "2000_svt.pdf", CNFT),
            ("1996", "SVT", "1996_svt.pdf", CNFT), ("Sans date", "Sujet 1", "sans_date_svt_1.pdf", CNFT + SD), ("Sans date", "Sujet 2", "sans_date_svt_2.pdf", CNFT + SD + " Copie peu nette, pages 1 et 2 sur 4."),
        ]),
        ("Français", [
            ("2013", "Rédaction", "2013_francais.pdf", CNFT), ("2012", "Coefficient 1", "2012_francais_1.pdf", CNFT), ("2012", "Coefficient 2", "2012_francais_2.pdf", CNFT),
            ("2010", "Rédaction", "2010_francais.pdf", CNFT), ("1996", "Rédaction", "1996_francais.pdf", CNFT),
        ])], "Ces centres forment entre autres les techniciens des eaux et forêts, de l’agriculture et de l’élevage. Le format du concours a pu changer depuis."),
    "lsed": ("Lycée d’excellence de Diourbel", "Concours d’entrée en seconde au Lycée scientifique d’excellence de Diourbel (niveau troisième)", [
        ("Session 2021", [
            ("2021", "Mathématiques, épreuve 1", "2021_maths_1.pdf", LSED21 + "Figure redessinée."), ("2021", "Mathématiques, épreuve 2", "2021_maths_2.pdf", LSED21),
            ("2021", "Sciences physiques", "2021_pc.pdf", LSED21 + "Circuit redessiné."), ("2021", "SVT", "2021_svt.pdf", LSED21 + "Graphiques redessinés ; trois figures sont décrites, pas reproduites."),
            ("2021", "Français : composition et texte", "2021_francais.pdf", LSED21 + "Le texte est résumé, avec sa source."),
        ]),
        ("Session 2018", [
            ("2018", "Mathématiques, épreuve 1", "2018_maths_1.pdf", T_LSED + " Figures redessinées."), ("2018", "Mathématiques, épreuve 2", "2018_maths_2.pdf", T_LSED),
            ("2018", "Sciences physiques", "2018_pc.pdf", T_LSED + " Circuit redessiné."), ("2018", "SVT", "2018_svt.pdf", T_LSED + " Documents redessinés et simplifiés."),
            ("2018", "Français : texte et rédaction", "2018_francais.pdf", T_LSED),
        ])], "Ces épreuves suivent le programme de troisième : elles servent aussi pour préparer le BFEM."),
    "ept": ("EPT Thiès", "Concours d’entrée à l’École polytechnique de Thiès", [
        ("Sessions complètes : mathématiques, physique, français, anglais", [
            ("2021", "Session du 12 juin", "2021_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2020", "Session du 8 août", "2020_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2019", "Session du 15 juin", "2019_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2018", "Session du 23 juin", "2018_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2017", "Session du 10 juin", "2017_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2016", "Session du 11 juin", "2016_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2014", "Session du 14 juin", "2014_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2012", "Session du 22 septembre", "2012_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2011", "Session du 18 juin", "2011_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
            ("2006", "Année 2006-2007, cycle DUT", "2006_complet.pdf", "En-tête de l’École polytechnique de Thiès visible. Copie publiée par reseauscolaire.com."),
        ]),
        ("Mathématiques", [
            ("2024", "Session du 1<sup>er</sup> juin", "2024_maths.pdf", T_EPT),
            ("2013", "Questionnaire à choix multiples", "2013_maths.pdf", T_SUNU),
            ("2010", "Questionnaire à choix multiples", "2010_maths.pdf", T_SUNU),
        ]),
        ("Autres épreuves", [
            ("2024", "Physique", "2024_physique.pdf", T_EPT), ("2024", "Français", "2024_francais.pdf", T_EPT), ("2024", "Anglais", "2024_anglais.pdf", T_EPT),
        ])], ""),
    "esea": ("ESEA (ex-ENEA)", "Concours d’entrée à l’École supérieure d’économie appliquée, UCAD, Dakar (niveau bac)", [
        ("2022", [("2022", "Culture générale", "2022_culture_generale.pdf", TR + ESEA), ("2022", "Économie du développement", "2022_economie.pdf", TR + ESEA), ("2022", "Mathématiques, option PEGO", "2022_maths_pego.pdf", TR + ESEA)]),
        ("Mathématiques, options ATEGU et DECOF", [("2017", "Session 2017-2018", "2017_maths.pdf", TR + ESEA + "Photo peu nette."), ("2015", "Session 2015", "2015_maths.pdf", TR + ESEA + "Bord de la page coupé : quelques mots complétés entre crochets."), ("2014", "Session 2014", "2014_maths.pdf", TR + ESEA + "Photo peu nette : les nombres douteux sont signalés."), ("2013", "Session 2013-2014", "2013_maths.pdf", TR + ESEA + "Photo peu nette et bord coupé : les passages douteux sont signalés.")]),
        ("Culture générale, sessions plus anciennes", [("2010–2013", "Sessions 2010, 2011 et 2013", "2010_2013_culture_generale.pdf", T_SUNU + " Une longue citation est résumée.")])], ""),
    "esmt": ("ESMT Dakar", "Concours d’entrée en cycle ingénieur de conception (INGC), École supérieure multinationale des télécommunications (niveau supérieur au bac)", [
        ("2021", [("2021", "Mathématiques", "2021_maths.pdf", TR + ESMT), ("2021", "Physique", "2021_physique.pdf", TR + ESMT + "Figure redessinée.")]),
        ("2019", [("2019", "Physique", "2019_physique.pdf", TR + ESMT + "Circuits redessinés.")]),
        ("2018", [("2018", "Mathématiques", "2018_maths.pdf", TR + ESMT), ("2018", "Physique (concours interne)", "2018_physique.pdf", TR + ESMT + "Circuits et graphiques redessinés.")]),
        ("Culture générale", [("2018–2021", "Tests 2018, 2019 et 2021", "culture_generale.pdf", TR + ESMT + "Une citation est résumée.")])], ""),
    "ipsl": ("IPSL Saint-Louis", "Concours d’entrée à l’Institut polytechnique de Saint-Louis, Université Gaston Berger (niveau bac)", [
        ("2019-2020", [("2020", "Mathématiques, 20 questions", "2020_maths.pdf", TR + IPSL), ("2020", "Physique, 40 questions", "2020_physique.pdf", TR + IPSL), ("2020", "Français, 40 questions", "2020_francais.pdf", TR + IPSL)]),
        ("2018-2019", [("2019", "Anglais, 40 questions", "2018_anglais.pdf", TR + IPSL + "Année 2018-2019 sur l’en-tête. Les textes de lecture sont résumés.")]),
        ("2018", [("2018", "Mathématiques", "2018_maths.pdf", TR + IPSL), ("2018", "Physique, première page", "2018_physique.pdf", TR + IPSL + "La copie s’arrête à l’exercice 2 (12 points sur 20)."), ("2018", "Français", "2018_francais.pdf", TR + IPSL + "La citation est résumée.")]),
        ("2014", [("2014", "Mathématiques", "2014_maths.pdf", TR + IPSL), ("2014", "Physique", "2014_physique.pdf", TR + IPSL), ("2014", "Français", "2014_francais.pdf", TR + IPSL)])], ""),
    "ena": ("ENA", "Concours d’entrée à l’École nationale d’administration du Sénégal", [
        ("Sujets d’admissibilité", [
            ("1998–2018", "Cycle A : onze sessions réunies", "cycle_a_1998_2018.pdf", TR + "En-tête de l’École nationale d’administration visible sur les copies. Les longues citations d’auteurs sont abrégées."),
            ("1998–2018", "Cycle B : direct et professionnel", "cycle_b_1998_2018.pdf", TR + "En-tête de l’École nationale d’administration visible sur les copies. Résumés de texte et tests psychotechniques non repris."),
            ("2000–2018", "Concours professionnels, cycles A et B", "professionnel_2000_2018.pdf", TR + "En-tête de l’École nationale d’administration visible sur les copies. Sessions 2000, 2002, 2006, 2013, 2015, 2016 et 2018. Les citations d’auteurs protégés sont résumées."),
        ])], ""),
    "greffe": ("Greffe et magistrature", "Concours du Centre de formation judiciaire (CFJ)", [
        ("Section magistrature", [("2000–2012", "Première épreuve, quatre sessions", "magistrature_2000_2012.pdf", TR + "En-tête du ministère de la Justice visible sur les copies.")]),
        ("Sous-section greffe, 2016 et 2019", [("2016–2019", "Dissertations", "greffe_2016_2019.pdf", TR + "En-tête du ministère de la Justice visible sur les copies.")]),
        ("Sous-section greffe, 2025", [("2025", "Dissertation", "2025_dissertation.pdf", TR + "En-tête du ministère de la Justice visible sur la photo.")])], ""),
}
# Uniquement les liens que nous n'avons pas pu exploiter (à reprendre par une autre IA ou à la main).
LIENS_EXTERNES = [
    ("https://web.archive.org/web/2022*/concoursn.com/wp-content/uploads/2022/12/EPREUVES-EMS*", "École militaire de santé : épreuves de physique, 2003 à 2018", "Dix documents archivés, marqués du nom de M. Wahab Diop : nous ne les recopions pas. À consulter sur place."),
    ("https://physiquechimie.godaddysites.com/cgs", "Concours général : sciences physiques, 2004 à 2024", "Site de M. Wahab Diop : épreuves de première et de terminale S, dont 2012, 2013, 2016 et 2018 à 2024. À consulter sur place."),
    ("https://unapees.over-blog.com/2016/05/concours-general-2016-les-sujets.html", "Concours général 2016 : les sujets", "Blog de l’UNAPEES. La page demande de confirmer qu’on est humain : à ouvrir à la main."),
    ("https://fr.scribd.com/document/851428219/", "IPSL, maths et physique 2022", "Sujets remis en page par un centre de préparation : à consulter sur place."),
    ("https://fr.scribd.com/document/876972538/", "IPSL, maths et physique 2023", "Sujets remis en page par un centre de préparation : à consulter sur place."),
    ("https://www.ecoledesdouanes.sn/", "École des Douanes", "Sujets de 2018 annoncés sur le site : le téléchargement des fichiers est refusé."),
    ("https://www.passkoncours.ai/nos-concours/endss", "ENDSS, 2011 à 2019", "Dix-huit épreuves annoncées, dont 2017, 2018 et 2019 : il faut un compte."),
    ("https://www.facebook.com/samabacsn/", "Page Facebook samabac.sn", "Annonce des annales de concours (eaux et forêts, ENDSS 2021). Facebook ne nous est pas lisible."),
    ("https://fr.scribd.com/document/804221176/", "CREM, admissibilité 2015 à 2022", "Lisible en ligne. Les textes suivis de questions et les dictées restent à voir sur place."),
    ("https://fr.scribd.com/document/696990710/", "Douanes, concours 2001 et 2002", "Lisible en ligne. Les dictées restent à voir sur place."),
]


corriges = runpy.run_path(str(BASE.parent / "tools/corriges_concours.py"))["generer"]


def statut_sujet(titre,note):
    n=note.casefold()
    if titre.endswith(' · entraînement complémentaire') and n.startswith('entraînement rédigé pour le site'):
        return 'Entraînement'
    if n.startswith('sujet partiel, source web recoupée :'):
        return 'Sujet partiel'
    if n.startswith('sujet adapté, source web recoupée :'):
        return 'Sujet adapté'
    if n.startswith('copie web du sujet, pied et code à retrouver.'):
        return 'Copie web · pied à retrouver'
    if n.startswith('contrôle des ressources (cr, 40 points) : deux photos complètes du sujet dexco'):
        return 'Scan CR + CC reconstituée'
    if n.startswith('énoncé reconstitué partiel d’après le guide officiel de correction dexco 2026'):
        return 'Énoncé reconstitué partiel'
    if n.startswith('énoncé reconstitué d’après le guide officiel de correction dexco 2026'):
        return 'Énoncé reconstitué'
    if titre.startswith('Références des dictées'):
        return 'Références'
    incomplet=(
        'le coloriage de l’exercice 2 est illisible sur la copie', 'quatre explications de l’exercice 3a recoupées', 'le contrôle des ressources n’est pas repris',
        'le texte de l’exercice 1 n’est pas repris', 'le texte suivi de questions n’est pas repris',
        'quelques nombres sont à vérifier', 'formules sont effacées', 'dernière page manque',
        'pages 1 et 3 seulement', 'une seule page trouvée', 'pages 1 et 5 seulement',
        'planches de dessins de biologie animale ne sont pas reprises', 'photographie de l’exercice 3 n’est pas reprise',
        'document 2 de biologie végétale manque', 'dessin de plante n’est pas repris', 'trois pages seulement',
        'les dictées ne sont pas reprises', 'deux croquis et trois fractions manquent',
        'trois figures sont décrites, pas reproduites', 'résumés de texte et tests psychotechniques non repris',
        'la copie s’arrête à la page 2 sur 3', 'pages 1 et 2 sur 4',
        'la copie s’arrête à l’exercice 2 (12 points sur 20)', 'sans l’introduction du problème 2', 'copie auf partielle', 'contrôle de la compétence non retrouvé',
    )
    if any(x in n for x in incomplet) or (titre=='Admissibilité' and 'seule la dictée est visible' in n):
        return 'Sujet partiel'
    adapte=('texte d’auteur est résumé','texte de presse est résumé','extraits d’ouvrages sont résumés',
            'texte est résumé','citation est résumée','textes de lecture sont résumés','citations d’auteurs protégés sont résumées',
            'longues citations d’auteurs sont abrégées','dessin refait pour le site')
    if any(x in n for x in adapte):
        return 'Sujet adapté'
    return 'Sujet'

CFEE_CORRIGES_ALIAS = {
    'langue-communication_2026-reconstitue': 'guide-langue-communication_2026.pdf',
    'arabe_2026-reconstitue': 'guide-arabe_2026.pdf',
    'decouverte-du-monde_2026-reconstitue': 'guide-decouverte-du-monde_2026.pdf',
    "mathematiques_2026-reconstitue": "guide-mathematiques_2026.pdf",
    "developpement-durable_2026-reconstitue": "guide-developpement-durable_2026.pdf",
    "education-artistique_2026-reconstitue": "guide-education-artistique_2026.pdf",
    "decouverte-du-monde_2025": "esvs_2025.pdf",
    "developpement-durable_2025": "esvs_2025.pdf",
}
CFEE_NOTICES = {
    "mathematiques_2026-reconstitue": "Le guide annonce 60 points pour la compétence ; les étapes détaillées totalisent 59. Le taux du placement est exactement 6⅔ %, le guide indique 6,6 %. Le fichier d’origine est inchangé.",
    "developpement-durable_2025": "Précision pédagogique sur le guide conservé : les membres de l’OMVG sont la Gambie, la Guinée, la Guinée-Bissau et le Sénégal (OMVG). Le VIH ne se transmet pas lors de contacts ordinaires ni par le partage de linge ou de serviettes ; suivre les recommandations de l’OMS, notamment le dépistage et le traitement antirétroviral.",
    "decouverte-du-monde_2025": "Sécurité : les manipulations d’un réchaud à gaz doivent être effectuées par un adulte, selon les consignes du fabricant."
}
CFEE_GUIDES_2026 = [
    ("Mathématiques", "guide-mathematiques_2026.pdf"),
    ("Langue et communication · français", "guide-langue-communication_2026.pdf"),
    ("Découverte du monde", "guide-decouverte-du-monde_2026.pdf"),
    ("Développement durable", "guide-developpement-durable_2026.pdf"),
    ("Éducation artistique", "guide-education-artistique_2026.pdf"),
    ("Arabe · option", "guide-arabe_2026.pdf"),
]

CFEE_CORRIGES_WEB = {
    "developpement-durable_2021": ("edd_2021-reference-dexco.pdf", "Correction web 2021 · pied DEXCO", "Copie web, diffusion officielle non vérifiée. La césarienne et l’allaitement artificiel ne sont pas des règles pour toutes les mères : suivre l’équipe de soins (OMS). Repère de session : le poste de Premier ministre était supprimé lors du CFEE 2021, puis rétabli en décembre (lois constitutionnelles n° 2019-10 et n° 2021-41, détail dans le corrigé rédigé).", False),
    "mathematiques_2019-resafad": ("mathematiques_2019-resafad-corrige.pdf", "Corrigé web RESAFAD · ressources et compétence", "Copie web retapée, non authentifiée comme corrigé officiel ; commentaires et interface non reproduits.", False),
    "langue-communication_2019-resafad": ("langue-communication_2019-resafad-corrige.pdf", "Corrigé web RESAFAD · ressources seulement", "Copie web retapée, non authentifiée comme corrigé officiel. Le corrigé du contrôle de la compétence n’a pas été retrouvé.", True),
    "decouverte-du-monde_2019-resafad": ("decouverte-du-monde_2019-resafad-corrige.pdf", "Corrigé web RESAFAD · ressources et compétence", "Copie web retapée, non authentifiée comme corrigé officiel. Précision pédagogique : le sang se charge en oxygène au niveau des poumons, puis en cède aux tissus. Il est rouge vif lorsqu’il est riche en oxygène et rouge plus foncé lorsqu’il en contient moins. Il n’est pas bleu ; une artère quitte le cœur, une veine y revient.", False),
    "developpement-durable_2019-resafad": ("developpement-durable_2019-resafad-corrige.pdf", "Corrigé web RESAFAD · ressources et compétence", "Extrait du corrigé web RESAFAD (non authentifié comme corrigé officiel). Consignes historiques : ne pas appliquer un dosage universel de javel et ne pas brûler ni enfouir seul des déchets ; utiliser les services de collecte, de tri et les consignes sanitaires locales (OMS).", False),
}
CFEE_AVIS_SUJETS = {
    "developpement-durable_2018-resafad": "Repère sanitaire actuel (OMS) : le VIH est le virus qui se transmet, pas le sida en tant que tel, et il ne se transmet pas lors d’une salutation. Le paludisme vient des piqûres de moustiques infectés, pas du soleil. Pour l’eau potable, ne pas improviser de traitement chimique : demander à un adulte de suivre les consignes sanitaires locales et celles du produit adapté.",
    "developpement-durable_2019-resafad": "Repère sanitaire : cette épreuve historique conserve une recette de javellisation. Ne pas l’appliquer comme un dosage universel ; elle dépend notamment du produit et de la qualité de l’eau. Demander à un adulte de suivre les consignes des autorités sanitaires locales et du fabricant. Les symptômes cités ne suffisent pas à diagnostiquer une tuberculose : consulter un agent de santé si nécessaire (OMS).",
}
CFEE_REFERENCE_2021 = "<h2>Session 2021 – correction de référence (source web)</h2><p class=\"ann-note\">Copie web de correction portant le pied DEXCO, session 2021 imprimée ; trois pages, diffusion officielle non vérifiée. Le sujet transcrit est dans la liste ci-dessus. Le barème est de 24 + 16 = 40 points malgré le titre 60. Repère sanitaire (OMS) : la prévention de la transmission du VIH de la mère à l’enfant repose sur le suivi médical et le traitement antirétroviral. La césarienne et le choix d’allaitement ne sont pas des décisions universelles : demander conseil à l’équipe de soins, suivre les recommandations sanitaires nationales.</p><div class=\"cards\"><a class=\"card\" href=\"corriges/edd_2021-reference-dexco.pdf\"><b>Éducation au développement durable</b><small>Correction · copie web, pied DEXCO</small></a></div>"

def carte(annee, titre, fichier, note, faits=(), plans=False, officiel=False, notice="", corrige_web=None, avis_sujet=""):
    cle = fichier.rsplit(".", 1)[0]
    statut = statut_sujet(titre, note)
    sujet = '<small class="ann-ok">Sujet</small>' if statut == 'Sujet' else f'<small class="ann-limited"><strong>{statut}</strong></small>'
    badge_corrige = '<small class="ann-limited"><strong>Corrigé d’extrait</strong></small>' if statut == 'Sujet partiel' else '<small class="ann-ok">Corrigé</small>'
    if 'sans l’introduction du problème 2' in note.casefold():
        badge_corrige = '<small class="ann-limited"><strong>Corrigé sous réserve</strong></small>'
    if plans:
        badge_corrige = '<small class="ann-limited"><strong>Plans</strong></small>'
    ok = badge_corrige if cle in faits else ""
    # Même parcours qu'en terminale : le sujet, puis « Voir le corrigé » qui s'ouvre sur place, puis la note.
    action = 'Voir les plans' if plans else 'Voir le corrigé'
    libelle = 'Corrigé rédigé : plans de dissertation (non officiel)' if plans else 'Corrigé rédigé (non officiel)'
    corrige = (f'<details class="ann-correction"><summary>{action}</summary><div class="ann-reader" data-kind="html" data-auto>'
               f'<a href="corriges/{cle}.html">{libelle}</a><div class="ann-render"></div></div></details>') if cle in faits else ""
    # Corrigé officiel du jury, quand il existe : corriges/<cle>.pdf (placé avant le corrigé rédigé, s'il y en a un).
    if officiel:
        guide = statut.startswith('Énoncé reconstitué') or statut == 'Scan CR + CC reconstituée'
        ok = '<small class="ann-ok">Guide officiel</small>' if guide else '<small class="ann-ok">Corrigé officiel</small>'
        nom_officiel = officiel if isinstance(officiel, str) else cle + ".pdf"
        libelle_officiel = 'Guide officiel de correction (PDF)' if guide else 'Corrigé officiel'
        lecteur = (f'<div class="ann-reader" data-kind="pdf" data-auto><a href="corriges/{nom_officiel}">{libelle_officiel}</a><div class="ann-render"></div></div>')
        if notice:
            lecteur = f'<p class="ann-note"><strong>À retenir :</strong> {notice}</p>' + lecteur
        redige = (f'<div class="ann-reader" data-kind="html" data-auto><a href="corriges/{cle}.html">{libelle}</a><div class="ann-render"></div></div>') if cle in faits else ""
        corrige = f'<details class="ann-correction"><summary>{action}</summary>{lecteur}{redige}</details>'
    elif corrige_web:
        nom_web, libelle_web, note_web, partiel_web = corrige_web
        ok = '<small class="ann-limited"><strong>Corrigé web · CR seul</strong></small>' if partiel_web else '<small class="ann-ok">Corrigé web</small>'
        lecteur = f'<p class="ann-note"><strong>À retenir :</strong> {note_web}</p><div class="ann-reader" data-kind="pdf" data-auto><a href="corriges/{nom_web}">{libelle_web}</a><div class="ann-render"></div></div>'
        redige = (f'<div class="ann-reader" data-kind="html" data-auto><a href="corriges/{cle}.html">{libelle}</a><div class="ann-render"></div></div>') if cle in faits else ""
        corrige = f'<details class="ann-correction"><summary>{action}</summary>{lecteur}{redige}</details>'
    # Une dictée déjà lisible est son propre texte de référence, pas un corrigé distinct.
    etiquette_sujet = "Sujet"
    if cle in ("2024_dictee", "2025_dictee"):
        etiquette_sujet = "Sujet : texte de dictée"
        avis_sujet = "Autocorrection : faites dicter le texte par une autre personne, sans regarder la photo. Comparez ensuite votre copie au texte affiché, en vérifiant les accords, les temps du récit, les accents et la ponctuation. Aucun corrigé ni barème officiel distinct retrouvé."
    elif cle == "dictees_2015_2021":
        etiquette_sujet = "Sujet 2018–2019 et références"
        avis_sujet = "Seul le texte de 2018–2019 est reproduit intégralement : il sert de modèle après la dictée. Les quatre autres sessions sont des références bibliographiques, non des sujets complets. Aucun corrigé distinct."
    avis_html = f'<p class="ann-note"><strong>À retenir :</strong> {avis_sujet}</p>' if avis_sujet else ""
    complement = ''
    if cle == 'cfee-2015-dm-sujet-auf':
        complement = '<div class="ann-reader" data-kind="html" data-auto><a href="sujets/cfee-2015-dm-ressources-adapte.html">Sujet adapté · ressources (complément)</a><div class="ann-render"></div></div>'
    if cle == 'cfee-2016-dm-sujet-auf':
        complement = '<div class="ann-reader" data-kind="html" data-auto><a href="sujets/cfee-2016-dm-competence-adapte.html">Sujet adapté · compétence (complément)</a><div class="ann-render"></div></div>'
    return (f'<details class="ann-card"><summary><b>{annee}</b>{sujet}{ok}<small class="ann-meta">{titre}</small></summary>'
            f'<div class="ann-docs">{avis_html}<div class="ann-reader" data-kind="{"html" if fichier.endswith(".html") else "pdf"}" data-auto><a href="sujets/{fichier}">{etiquette_sujet}</a><div class="ann-render"></div></div>'
            f'{complement}{corrige}<p class="ann-note">{note}</p></div></details>')


def page(slug, nom):
    """Page existante, ou nouvelle page copiée de crem/ (titre, description et adresse adaptés)."""
    f = BASE / slug / "index.html"
    if not f.exists():
        f.parent.mkdir(exist_ok=True)
        h = (BASE / "crem/index.html").read_text(encoding="utf-8")
        h = h.replace("<title>CREM", f"<title>{nom}").replace("concours/crem/index.html\">", f"concours/{slug}/index.html\">", 1)
        f.write_text(h, encoding="utf-8")
    h = f.read_text(encoding="utf-8")
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + f"{nom} : sujets de concours du Sénégal.", h, count=1)
    return f, h


for slug, (nom, sous, groupes, avis) in CONCOURS.items():
    f, h = page(slug, nom)
    faits = corriges(slug, nom)
    ui_version = '2' if faits else '1'  # marge mobile des corrigés intégrés, cache navigateur
    corps = f'<link rel="stylesheet" href="../../annales-ui.css?v={ui_version}"><script defer src="../../annales-ui.js?v=1"></script>'
    corps += f'<h1>{nom}</h1><p>{sous}</p>' + (f'<p class="ann-note">{avis}</p>' if avis else "")
    for titre, sujets in groupes:
        for s in sujets:
            assert (BASE / slug / "sujets" / s[2]).exists(), s[2]
        corps += (f'<h2>{titre}</h2><div class="ann-ui ann-catalogue"><section class="ch ann-section"><div class="ann-grid">'
                  + "".join(carte(*s, faits, plans=(slug == "ena"),
                      officiel=(CFEE_CORRIGES_ALIAS.get(s[2].rsplit(".", 1)[0]) if slug == "cfee" and s[2].rsplit(".", 1)[0] in CFEE_CORRIGES_ALIAS else (BASE / slug / "corriges" / (s[2].rsplit(".", 1)[0] + ".pdf")).exists()),
                      notice=CFEE_NOTICES.get(s[2].rsplit(".", 1)[0], "") if slug == "cfee" else "",
                      corrige_web=CFEE_CORRIGES_WEB.get(s[2].rsplit(".", 1)[0]) if slug == "cfee" else None,
                      avis_sujet=CFEE_AVIS_SUJETS.get(s[2].rsplit(".", 1)[0], "") if slug == "cfee" else "") for s in sujets) + '</div></section></div>')
    if slug == "crem":  # page « admis » : texte dans tools/pages-concours/crem-admis.html
        i_avis = corps.index("<h2>")
        corps = (corps[:i_avis] + '<div class="cards"><a class="card" href="admis.html"><b>Admis en 2026 : et maintenant ?</b><small>Inscription au CRFPE, pièces, bourse, formation. Et les épreuves du prochain concours.</small></a></div>' + corps[i_avis:])
        a, b = h.index('<main class="wrap">'), h.rindex("</main>")
        g = h[:a] + '<main class="wrap crem-admis">' + (BASE.parent / "tools/pages-concours/crem-admis.html").read_text(encoding="utf-8") + h[b:]
        g = re.sub(r"<title>[^<]*", "<title>Admis au CREM : inscription au CRFPE, bourse, formation — Annales du Sénégal", g, count=1)
        g = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Admis au CREM 2026 : inscription au CRFPE en 30 jours, pièces, bourse de 40 000 F, formation de neuf mois. Épreuves et dossier du prochain concours.", g, count=1)
        g = g.replace("concours/crem/index.html\">", "concours/crem/admis.html\">", 1)
        g = re.sub(r'<script type="application/ld\+json" data-annales-jsonld="1">.*?</script>', "", g, flags=re.S)
        css = ".crem-admis h2{margin:2rem 0 .6rem;font-size:1.45rem;line-height:1.25}.crem-admis h3{margin:1.2rem 0 .3rem;font-size:1.12rem}.crem-admis p,.crem-admis li{max-width:46rem}.crem-admis p{margin:.5rem 0}.crem-admis ul,.crem-admis ol{padding-left:1.3rem;margin:.4rem 0 .8rem}.crem-admis li{margin:.3rem 0}"
        g = g.replace("</style>", css + "</style>", 1)
        (BASE / slug / "admis.html").write_text(g, encoding="utf-8")
    if slug == "cfee":
        for fichier_web, _, _, _ in CFEE_CORRIGES_WEB.values():
            assert (BASE / slug / "corriges" / fichier_web).is_file(), fichier_web
        assert (BASE / slug / "corriges" / "edd_2021-reference-dexco.pdf").is_file()
        corps += CFEE_REFERENCE_2021
        for nom_guide in CFEE_CORRIGES_ALIAS.values():
            assert (BASE / slug / "corriges" / nom_guide).is_file(), nom_guide
        corps += '<h2>Session 2026 – guides officiels de correction</h2><p class="ann-note">Les guides DEXCO 2026, copies web vérifiées, restent disponibles ici. Les deux pages du contrôle des ressources en français sont désormais hébergées ; le fac-similé de la compétence et ceux des autres matières restent à obtenir. Le scan de l’arabe a été contrôlé en lecture libre, fichier à obtenir. Les six cartes ci-dessus renvoient à ces six guides déjà présents ; les guides de référence ne sont pas comptés comme des sujets supplémentaires.</p><div class="cards">'
        for label, fichier_guide in CFEE_GUIDES_2026:
            assert (BASE / slug / "corriges" / fichier_guide).is_file(), fichier_guide
            corps += f'<a class="card" href="corriges/{fichier_guide}"><b>{label}</b><small>Guide DEXCO 2026 (PDF) · {"CR : deux pages en PDF ci-dessus ; CC reconstituée" if fichier_guide == "guide-langue-communication_2026.pdf" and fichier_guide in CFEE_CORRIGES_ALIAS.values() else "énoncé reconstitué ci-dessus, original à retrouver" if fichier_guide in CFEE_CORRIGES_ALIAS.values() else "sujet non retrouvé"}</small></a>'
        corps += '</div>'
        corps += '<p><a href="../../college/cfee/liens-externes/">Liens externes CFEE — documents à télécharger par l’équipe</a></p>'
    corps += '<p><a href="../../index.html">← Retour à l’accueil</a></p>'
    i, j = h.index('<main class="wrap">'), h.rindex("</main>")
    f.write_text(h[:i] + '<main class="wrap">' + corps + h[j:], encoding="utf-8")
f, h = page("liens-externes", "Liens externes des concours")
corps = ('<h1>Liens externes des concours</h1><p class="lede">Des sources repérées dont les sujets n’ont pas pu être déposés sur ce site.</p><div class="cards">'
         + "".join(f'<a class="card" href="{u}" target="_blank" rel="noopener"><b>{t}</b><small>{d}</small></a>' for u, t, d in LIENS_EXTERNES)
         + '</div><p><a href="../">← Retour aux concours</a></p>')
i, j = h.index('<main class="wrap">'), h.rindex("</main>")
f.write_text(h[:i] + '<main class="wrap">' + corps + h[j:], encoding="utf-8")

# Conserver la présentation et les logos locaux mis en place par Grok.
# Les métadonnées et le nombre de documents continuent à venir de CONCOURS.
LOGOS_RUBRIQUES = {
    "crem": ("education.svg", "Logo du ministère de l’Éducation nationale"),
    "concours-general": ("education.svg", "Logo du ministère de l’Éducation nationale"),
    "cfee": ("education.svg", "Logo du ministère de l’Éducation nationale"),
    "fastef": ("fastef.svg", "Logo de la FASTEF"),
    "sante": ("endss.svg", "Logo de l’ENDSS"),
    "douanes": ("douanes.svg", "Logo des Douanes sénégalaises"),
    "police": ("police.svg", "Insigne de la Police nationale"),
    "gendarmerie": ("gendarmerie.svg", "Insigne de la Gendarmerie nationale"),
    "armee": ("ensoa.svg", "Insigne de l’ENSOA"),
    "ecoles-militaires": ("prytanee.svg", "Insigne du Prytanée militaire de Saint-Louis"),
    "ensa": ("ensa.svg", "Logo de l’ENSA Thiès"),
    "esp": ("ucad.svg", "Logo de l’UCAD, utilisé par l’ESP"),
    "cnft": ("decpc.svg", "Logo de la DECPC"),
    "lsed": ("lsed.svg", "Logo du Lycée scientifique d’excellence de Diourbel"),
    "ept": ("ept.svg", "Logo de l’EPT"),
    "esea": ("esea.svg", "Logo de l’ESEA"),
    "esmt": ("esmt.svg", "Logo de l’ESMT"),
    "ipsl": ("ipsl.svg", "Logo de l’IPSL"),
    "ena": ("ena.svg", "Logo de l’ENA"),
    "greffe": ("cfj.svg", "Logo du Centre de formation judiciaire"),
    "liens-externes": ("liens-externes.svg", ""),
}

def carte_rubrique(slug, nom, description):
    logo = ""
    if slug in LOGOS_RUBRIQUES:
        fichier, alt = LOGOS_RUBRIQUES[slug]
        if (BASE / "logos" / fichier).is_file():
            decoratif = ' aria-hidden="true"' if not alt else ""
            logo = f'<span class="logo"><img src="logos/{fichier}" alt="{alt}"{decoratif} loading="eager" decoding="async"></span>'
    return f'<a class="card" href="{slug}/">{logo}<span class="txt"><b>{nom}</b><small>{description}</small></span></a>'

f = BASE / "index.html"
h = f.read_text(encoding="utf-8")
corps = '<h1>Concours</h1><p class="lede">Sujets de concours du Sénégal rassemblés sur le Web. Chaque sujet indique si son en-tête a été vu ou non.</p><div class="cards">'
for slug, (nom, sous, groupes, avis) in CONCOURS.items():
    n = sum(len(g[1]) for g in groupes)
    corps += carte_rubrique(slug, nom, f'{sous}. {n} document{"s" if n > 1 else ""}.')
corps += carte_rubrique("liens-externes", "Liens externes", "Sources repérées, sujets à voir sur place.") + '</div>'
i, j = h.index('<main class="wrap">'), h.rindex("</main>")
f.write_text(h[:i] + '<main class="wrap">' + corps + h[j:], encoding="utf-8")
print("pages concours générées :", len(CONCOURS))
print(runpy.run_path(str(BASE.parent / "tools/injecter-jsonld.py"))["appliquer"](BASE.parent), "pages : JSON-LD à jour")
