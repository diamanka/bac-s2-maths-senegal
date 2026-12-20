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
        tags=f'<link rel="stylesheet" href="{prefix}lecture-fiches-litteraires.css?v=1"><script defer src="{prefix}lecture-fiches-litteraires.js?v=1" data-fiche="{mode}" {attrs}></script>'
        fichier.write_bytes(contenu.replace(b'<head>',b'<head>'+tags.encode(),1))
        compte+=1
    print(f'{compte} transcriptions ou corrigés littéraires mis en forme.')

if __name__=='__main__':
    ajouter_styles()
