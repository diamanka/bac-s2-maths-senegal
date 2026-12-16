"""Fiches de révision : données éditoriales et pages statiques, sans toucher aux annales."""
import json,re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ALIASES = {'histoire':'histoire-geographie', 'bac-2024-s3-anglais-corrige-g1':'anglais'}
EXISTANTES = {
    'anglais': [('l2-anglais','Anglais : temps, compréhension, écrit et vocabulaire')],
    'economie': [('l2-economie','Notions d’économie de la série L2')],
    'francais': [('l2-francais','Méthodes du français et fiches thématiques L2')],
    'histoire-geographie': [('l2-histoire-geographie','Repères d’histoire et de géographie L2')],
    'maths': [('s1','Chapitres de mathématiques S1'),('s2','Chapitres de mathématiques S2')],
    'philosophie': [('philosophie','Méthodes et notions de philosophie')],
    'physique': [('l2-physique','Chapitres de sciences physiques L2'),('physique-s1','Chapitres S1'),('physique-s2','Chapitres S2')],
    'svt': [('svt','Fiches thématiques de SVT')],
}
DEBUT='<!-- Début accès fiches de révision -->'
FIN='<!-- Fin accès fiches de révision -->'

def charger():
    result={}
    for path in sorted(Path('tools').glob('fiches-revision-*.json')):
        contenus=json.loads(path.read_text(encoding='utf-8'))
        assert not result.keys() & contenus.keys(), path
        for mat, entree in contenus.items():
            assert re.fullmatch(r'[a-z0-9-]+',mat)
            fiches=entree if isinstance(entree,list) else [entree]
            for f in fiches:
                assert f['titre'].strip() and len(f['points'])>=2 and all(x.strip() for x in f['points']), mat
                assert f['exercice'].strip() and f['reponse'].strip(), mat
                if f.get('source'):
                    assert urlsplit(f['source']).scheme=='https' and urlsplit(f['source']).netloc,mat
            result[mat]=fiches
    return result

def chemin(mat,fiches):
    mat=ALIASES.get(mat,mat)
    return f'fiches/revision/{mat}/index.html' if mat in fiches else None

def lien(p,mat,fiches,url,matlabel,texte='Fiches de révision'):
    cible=chemin(mat,fiches)
    if not cible:return ''
    return f'<p class="revision-acces" style="max-width:780px;margin:.65rem auto;padding-inline:.6rem"><a class="back" href="{escape(url(p,cible))}" aria-label="{escape(texte+" : "+matlabel(ALIASES.get(mat,mat)))}">{escape(texte)}</a></p>'

def inserer(h,p,mat,fiches,url,matlabel):
    h=re.sub(re.escape(DEBUT)+r'.*?'+re.escape(FIN),'',h,flags=re.S)
    bouton=lien(p,mat,fiches,url,matlabel)
    if not bouton:return h
    # Les onglets existants restent en place et gagnent une fiche complémentaire.
    panneau=r'<div\b[^>]*\bid="(?:pt-panel|pt-fic)"[^>]*>'
    if re.search(panneau,h):
        complement=lien(p,mat,fiches,url,matlabel,'Voir la fiche méthode')
        return re.sub(panneau,lambda m:m[0]+DEBUT+complement+FIN,h,count=1)
    # Insérer après le retour lorsqu’il existe ; ne changer aucun autre bouton.
    nav=r'<nav\b[^>]*\bclass="hub-back"[^>]*>.*?</nav>'
    if re.search(nav,h,re.S):
        return re.sub(nav,lambda m:m[0]+DEBUT+bouton+FIN,h,count=1,flags=re.S)
    if re.search(r'<main\b[^>]*\bid="app"[^>]*>',h):
        return re.sub(r'<main\b[^>]*\bid="app"[^>]*>',
                      lambda m:DEBUT+bouton+FIN+m[0],h,count=1)
    return re.sub(r'<main(?:\s[^>]*)?>',lambda m:m[0]+DEBUT+bouton+FIN,h,count=1)

def publier(fiches,panel,page,write,url,matlabel,label):
    hub='fiches/revision/index.html'
    matieres={}
    for s,buckets in panel.items():
        for _,m in buckets:
            matieres.setdefault(ALIASES.get(m,m),[]).append((s,m))
    style='''<style>
.rev-note{color:var(--mut);margin:.4rem 0 1rem}
.rev-list>li{margin:.45rem 0;line-height:1.55}
.rev-sheet>details{border:1px solid var(--line);border-radius:.5rem;padding:.7rem;margin:1rem 0}
.rev-sheet>details>summary{cursor:pointer;font-weight:650;padding:.15rem;min-height:1.6rem}
.rev-index{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,13rem),1fr));gap:.75rem}
.rev-links{padding-left:1.3rem}
a:focus-visible,summary:focus-visible{outline:2px solid currentColor;outline-offset:3px}
</style>'''
    def a(p,target,label):
        return f'<a href="{escape(url(p,target))}">{escape(label)}</a>'
    pages=[]
    for m in sorted(matieres,key=matlabel):
        p=chemin(m,fiches)
        if not p:continue
        txt=matlabel(m)
        pages.append(f'<a class="ch" href="{escape(url(hub,p))}"><b>{escape(txt)}</b><small>Repères et exercice corrigé</small></a>')
        nav=('<p><a class="back" href="../">← Toutes les fiches</a></p>'
             '<p class="rev-note">Fiches de travail non officielles : des repères pour réviser et s’entraîner, pas un programme complet.</p>')
        articles=[]
        for f in fiches[m]:
            points=''.join(f'<li>{escape(x)}</li>' for x in f['points'])
            source=f'<p class="rev-note">{a(p,f["source"],f.get("source_label","Source"))}</p>' if f.get('source') else ''
            articles.append(f'<article class="ch rev-sheet"><h2>{escape(f["titre"])}</h2><ul class="rev-list">{points}</ul><h3>À vous de jouer</h3><p>{escape(f["exercice"])}</p><details><summary>Voir le corrigé de l’exercice</summary><p>{escape(f["reponse"])}</p></details>{source}</article>')
        annales=' · '.join(a(p,f'annales-par-serie/{s}/index.html#{actual}',label(s)) for s,actual in dict.fromkeys(matieres[m]))
        complements=''.join(f'<li>{a(p,"fiches/"+d+"/index.html",t)}</li>' for d,t in EXISTANTES.get(m,()) if Path(f'fiches/{d}/index.html').is_file())
        plus=f'<h2>Fiches par chapitre</h2><ul class="rev-links">{complements}</ul>' if complements else ''
        write(p,page(p,f'Fiches de révision · {txt}','Annales du Bac Sénégal',style+nav+''.join(articles)+plus+f'<h2>S’entraîner avec les annales</h2><p>{annales}</p>'))
    if pages:
        write(hub,page(hub,'Fiches de révision du Bac','Une fiche méthode et un exercice corrigé par matière',
                       style+'<p><a class="back" href="../../">← Accueil des annales</a></p><div class="rev-index">'+''.join(pages)+'</div>'))
    return sorted(set(matieres)-set(fiches))
