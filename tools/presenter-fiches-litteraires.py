"""Ajouter la présentation aux HTML générés, après les contrôles d'intégrité."""
from pathlib import Path
from html import escape
import re

RACINE=Path(__file__).resolve().parents[1]
PAGES=[
    ('francais/l1/2018_g1_sujet.html','sujet',{'source':'web','partiel':'oui'}),
    ('italien/l1/2018_g1_lv2_sujet.html','sujet',{'source':'Office du Bac'}),
    ('russe/l1/2018_g1_lv2_sujet.html','sujet',{'source':'Office du Bac'}),
    ('corrections/francais-l-2018-g1-redige.html','corrige',{'repere':'Pour le commentaire, associe à chaque idée un mot, une image ou un rythme précis du poème, puis explique l’effet produit.'}),
    ('corrections/italien-01g15a18-redige.html','corrige',{'repere':'Avant de rendre la production écrite, vérifie que chaque paragraphe répond à la consigne et que les temps verbaux restent cohérents.'}),
    ('corrections/russe-01g17a18-redige.html','corrige',{'repere':'En version, relis d’abord pour vérifier le sens global ; puis contrôle les personnes, les temps et les négations sans calquer chaque mot du russe.'}),
    ('espagnol/l1/2015_g1_lv1_sujet.html','sujet',{'source':'Office du Bac'}),
    ('arabe/l1/2019_lv2_g1_sujet.html','sujet',{'source':'Office du Bac','langue':'ar'}),
    ('arabe/l1/2019_lv2_g2_sujet.html','sujet',{'source':'Office du Bac','langue':'ar'}),
    ('arabe/l1/2021_lv2_g2_sujet.html','sujet',{'source':'web','langue':'ar'}),
    ('corrections/espagnol-l-2015-g1-lv1-redige.html','corrige',{'repere':'Pour justifier un vrai ou faux, prends appui sur une phrase précise du texte. Dans l’expression personnelle, ajoute un exemple à ton argument, sans recopier l’énoncé.'}),
    ('corrections/arabe-l-2019-g1-lv2-redige.html','corrige',{'repere':'En traduction, vérifie d’abord qui parle et à qui. Relis ensuite le passage en français pour vérifier que les pronoms désignent toujours les bonnes personnes.'}),
    ('corrections/arabe-l-2019-g2-lv2-redige.html','corrige',{'repere':'Dans une question de compréhension, distingue ce que chaque personnage affirme de ce que le récit présente comme un fait.'}),
    ('corrections/arabe-l-2021-g2-lv2-redige.html','corrige',{'repere':'Pour compléter un dialogue, relis la réplique précédente : ta réponse doit lui faire suite et garder le même interlocuteur.'}),
    ('arabe/l1/2009_lv1_g1_sujet.html','sujet',{'source':'web','langue':'ar'}),
    ('arabe/l1/2015_lv1_g1_sujet.html','sujet',{'source':'Office du Bac','langue':'ar'}),
    ('arabe/l1/2016_lv1_g2_sujet.html','sujet',{'source':'web','langue':'ar'}),
    ('portugais/l1/2015_g1_lv1_sujet.html','sujet',{'source':'Office du Bac'}),
    ('corrections/arabe-l-2009-g1-lv1-redige.html','corrige',{'repere':'Pour un changement de nombre, repère d’abord le sujet. Vérifie ensuite séparément les pronoms, les noms et les accords qui en dépendent.'}),
    ('corrections/arabe-l-2015-g1-lv1-redige.html','corrige',{'repere':'Dans une question vrai ou faux, commence par décider si l’énoncé correspond au texte, puis relève le passage précis qui justifie ta réponse.'}),
    ('corrections/arabe-l-2016-g2-lv1-redige.html','corrige',{'repere':'En traduction, vérifie les liens entre les idées (cause, conséquence, opposition) avant de chercher à rendre chaque mot isolément.'}),
    ('corrections/portugais-l-2015-g1-lv1-redige.html','corrige',{'repere':'Pour respecter les 120 à 150 mots de la production écrite, prépare deux arguments illustrés, puis compte les mots après la relecture.'}),
    ('portugais/l1/2017_g1_lv1_sujet.html','sujet',{'source':'web','titres-noyes':'II COMPETÊNCIA LINGUÍSTICA (6 valores)|III EXPRESSÃO ESCRITA (6 valores)'}),
    ('espagnol/l1/2012_g1_lv2_sujet.html','sujet',{'source':'web','titres-noyes':'II- COMPETENCIA LINGÜÍSTICA (06 puntos)|III EXPRESIÓN PERSONAL (06 puntos)'}),
    ('russe/l1/2006_g2_lv2_sujet.html','sujet',{'source':'web'}),
    ('allemand/l1/2015_g1_lv1_sujet.html','sujet',{'source':'Office du Bac','parties':'de'}),
    ('economie/l2/2008_g1_sujet.html','sujet',{'source':'web','partiel':'oui','parties':'eco'}),
    ('corrections/portugais-l-2017-g1-lv1-redige.html','corrige',{'repere':'Pour justifier une réponse, relève quelques mots du passage qui l’établit ; distingue ensuite cette preuve et ta reformulation.'}),
    ('corrections/espagnol-l-2012-g1-lv2-redige.html','corrige',{'repere':'Pour comparer les deux mouvements, annonce un critère, illustre-le pour chacun, puis formule une ressemblance et une différence.'}),
    ('corrections/russe-l-2006-g2-lv2-redige.html','corrige',{'repere':'Repère la fonction de chaque mot dans la phrase avant de choisir sa terminaison ; relis aussi les accords dans le groupe nominal.'}),
    ('corrections/allemand-15g06a01-redige.html','corrige',{'repere':'Pour réviser le discours rapporté, identifie qui parle, situe le verbe conjugué et vérifie que les pronoms gardent le bon référent.'}),
    ('corrections/economie-l2-2008-g1-redige.html','corrige',{'repere':'Dans une comparaison, indique l’unité et les deux années. Avant de conclure, vérifie que le signe du solde correspond bien à la différence calculée.'}),
    ('maths/l1/2007_g1_sujet.html','sujet',{'source':'Office du Bac','maths':'oui'}),
    ('maths/l1/2008_g1_sujet.html','sujet',{'source':'Office du Bac','maths':'oui'}),
    ('maths/l1/2012_g1_sujet.html','sujet',{'source':'Office du Bac','partiel':'oui','maths':'oui'}),
    ('maths/l1/2015_g1_sujet.html','sujet',{'source':'web','maths':'oui'}),
    ('corrections/maths-l-2007-g1-redige.html','corrige',{'maths':'oui','resultats':'y = 1,125 x − 56|76 444 F CFA|76 500 F|13,5 − 4 ln 4 ≈ 7,95 unités d\'aire'}),
    ('corrections/maths-l-2008-g1-redige.html','corrige',{'maths':'oui','resultats':'0,96|y ≈ 76,17 x + 811,25|1 801 milliards de FCFA|y = 3(x + 2)'}),
    ('corrections/maths-l-2012-g1-redige.html','corrige',{'maths':'oui','resultats':'55 000 F|60 000 F|5 000n + 45 000|1 950 000 F|−0,995|374 000 abonnés'}),
    ('corrections/maths-l-2015-g1-redige.html','corrige',{'maths':'oui','resultats':'1/15|4/15|140/429|56/143|142/143|1,10 cm²','fractions':'1/15|4/15|140/429|56/143|142/143'}),
    ('espagnol/l1/2013_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-l-2013-g1-lv1-redige.html', 'corrige', {'ensayo': 'oui', 'repere': 'Dans un essai d’analyse, sépare deux causes distinctes, puis relie chaque solution au problème qu’elle cherche à résoudre.'}),
    ('espagnol/l1/2013_g1_lv2_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-l-2013-g1-lv2-redige.html', 'corrige', {'ensayo': 'oui', 'repere': 'Dans un commentaire, identifie le détail choisi, puis explique le contraste que ce détail fait apparaître dans le texte.'}),
    ('espagnol/l1/2013_g2_lv1_sujet.html', 'sujet', {'source': 'web', 'titres-noyes': 'I- COMPRENSIÓN (08 Puntos)|II- COMPETENCIA LINGÜÍSTICA (06 Puntos)|III- ENSAYO (06 Puntos)'}),
    ('corrections/espagnol-l-2013-g2-lv1-redige.html', 'corrige', {'ensayo': 'oui', 'repere': 'Si le sujet demande causes, conséquences et solutions, annonce les trois axes, puis vérifie que chaque paragraphe remplit son rôle.'}),
    ('espagnol/l1/2014_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-l-2014-g1-lv1-redige.html', 'corrige', {'ensayo': 'oui', 'repere': 'Lorsque tu donnes ton avis, formule ta position en une phrase et illustre chaque argument par un exemple précis.'}),
    ('espagnol/l1/2014_g2_lv1_sujet.html', 'sujet', {'source': 'web', 'titres-noyes': 'I. COMPRENSIÓN (08 puntos)|II. COMPETENCIA LINGÜÍSTICA (6 puntos)|III. ENSAYO — Elige un tema y trátalo. (6 puntos)'}),
    ('corrections/espagnol-l-2014-g2-lv1-redige.html', 'corrige', {'ensayo': 'oui', 'repere': 'Un discours commence en s’adressant à son public et se termine par un appel clair. Choisis au moins un argument qui justifie cet appel.'}),
    ('arabe/l1/2006_lv1_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2006-g1-lv1-redige.html', 'corrige', {'repere': 'Dans une question de compréhension, repère d’abord le passage qui répond à la consigne. Relis ta réponse pour vérifier qu’elle ne dit ni plus ni moins que ce passage.'}),
    ('arabe/l1/2007_lv1_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2007-g1-lv1-redige.html', 'corrige', {}),
    ('arabe/l1/2007_lv2_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2007-g1-lv2-redige.html', 'corrige', {'repere': 'Quand la consigne te demande de justifier, donne la réponse puis relève les mots du texte qui la prouvent.'}),
    ('arabe/l1/2008_lv2_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2008-g1-lv2-redige.html', 'corrige', {}),
    ('arabe/l1/2009_lv2_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2009-g1-lv2-redige.html', 'corrige', {}),
    ('arabe/l1/2010_lv1_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2010-g1-lv1-redige.html', 'corrige', {}),
    ('arabe/l1/2010_lv1_g2_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2010-g2-lv1-redige.html', 'corrige', {}),
    ('arabe/l1/2010_lv2_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2010-g1-lv2-redige.html', 'corrige', {}),
    ('arabe/l1/2010_lv2_g2_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2010-g2-lv2-redige.html', 'corrige', {'repere': 'En traduction, vérifie d’abord qui fait l’action et à quel moment. Reformule ensuite en français sans changer le sens.'}),
    ('arabe/l1/2014_lv1_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2014-g1-lv1-redige.html', 'corrige', {'repere': 'Si une consigne cite un mot sous une forme différente de celle du texte, relis le passage entier pour vérifier à quoi elle renvoie.'}),
    ('arabe/l1/2014_lv2_g1_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2014-g1-lv2-redige.html', 'corrige', {}),
    ('arabe/l1/2016_lv2_g2_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2016-g2-lv2-redige.html', 'corrige', {}),
    ('arabe/l1/2018_lv1_g2_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2018-g2-lv1-redige.html', 'corrige', {'repere': 'Pour remettre des mots en ordre, repère d’abord le verbe ou le thème de la phrase, puis vérifie où se rattachent les compléments.'}),
    ('arabe/l1/2018_lv2_g2_sujet.html', 'sujet', {'source': 'web', 'langue': 'ar'}),
    ('corrections/arabe-l-2018-g2-lv2-redige.html', 'corrige', {'repere': 'Pour relier un mot à son contraire, vérifie le sens dans la phrase, pas seulement la ressemblance entre les formes.'}),
    ('allemand/l1/2016_g1_lv2_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-16g11a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2017_g1_lv1_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-17g06a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2017_g1_lv2_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-17g11a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2017_g2_lv1_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-17g06b01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2018_g1_lv1_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-01g06a18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2018_g2_lv1_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-01g06b18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2019_g2_lv2_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-0119g11b20-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2020_g1_lv1_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-2020g06a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('allemand/l1/2020_g1_lv2_sujet.html', 'sujet', {'source': 'web', 'parties': 'de'}),
    ('corrections/allemand-2020g11a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2016_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-16g09a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2017_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-17g09a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2018_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-01g09a18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2018_g1_lv2_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-01g14a18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2018_g2_lv2_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-01g14b18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2019_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-0119g09a20-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2019_g2_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-0119g09b20-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2020_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-2020g09a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('espagnol/l1/2021_g1_lv2_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/espagnol-l-2021-rempl-g1-lv2-redige.html', 'corrige', {'rythme': 'oui'}),
    ('portugais/l1/2018_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/portugais-01g10a18-redige.html', 'corrige', {'rythme': 'oui'}),
    ('portugais/l1/2020_g1_lv1_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/portugais-2020g10a01-redige.html', 'corrige', {'rythme': 'oui'}),
    ('portugais/l1/2020_g1_lv2_sujet.html', 'sujet', {'source': 'web'}),
    ('corrections/portugais-2020g16a01-redige.html', 'corrige', {'rythme': 'oui'}),
]

def ajouter_styles():
    compte=0
    for p,mode,data in PAGES:
        fichier=RACINE/p
        contenu=fichier.read_bytes()
        if re.search(rb'''http-equiv\s*=\s*["']refresh["']''',contenu,re.I):
            continue  # L’original officiel prime et la redirection reste intacte.
        if b'lecture-fiches-litteraires.js?' in contenu:
            continue
        marqueur=f'name="annales-{"sujet-transcrit" if mode=="sujet" else "corrige-redige"}"'.encode()
        assert marqueur in contenu and contenu.count(b'<head>')==1, p
        prefix='../'*(p.count('/')-1) if p.startswith('corrections/') else '../../corrections/'
        attrs=' '.join(f'data-{k}="{escape(v,quote=True)}"' for k,v in data.items())
        tags=f'<link rel="stylesheet" href="{prefix}lecture-fiches-litteraires.css?v=6"><script defer src="{prefix}lecture-fiches-litteraires.js?v=6" data-fiche="{mode}" {attrs}></script>'
        fichier.write_bytes(contenu.replace(b'<head>',b'<head>'+tags.encode(),1))
        compte+=1
    print(f'{compte} transcriptions ou corrigés littéraires mis en forme.')

if __name__=='__main__':
    ajouter_styles()
