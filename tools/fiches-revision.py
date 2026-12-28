"""Fiches de révision : données éditoriales et pages statiques, sans toucher aux annales."""
import json,re,runpy
from html import escape, unescape
from pathlib import Path
from urllib.parse import urlencode, urlsplit

LECON = runpy.run_path('tools/fiches-lecons.py')
LECONS = LECON['charger']()

ALIASES = {'histoire':'histoire-geographie'}
EXISTANTES = {
    'anglais': [('l2-anglais','Anglais : temps, compréhension, écrit et vocabulaire')],
    'economie': [('l2-economie','Notions d’économie de la série L2')],
    'francais': [('l2-francais','Français : méthodes et fiches littéraires')],
    'histoire-geographie': [('l2-histoire-geographie','Repères d’histoire et de géographie L2')],
    'maths': [('s1','Mathématiques S1 et S1A : fiches par chapitre'),('s2','Mathématiques S2 et S2A : fiches par chapitre')],
    'maths-l': [('l/maths','Mathématiques : fiches des séries L')],
    'philosophie': [('philosophie','Méthodes et notions de philosophie')],
    'physique': [('physique-s1','Sciences physiques S : chapitres')],
    'physique-l': [('l2-physique','Chapitres de sciences physiques L2')],
    'svt': [('svt','Fiches thématiques de SVT')],
}
# Les banques spécialisées restent disponibles dans l’index commun,
# mais ne doivent pas apparaître comme cours d’une autre série.
SERIES_BANQUES = {
    'l/maths': {'l1','l2','steg','la'},
    's1': {'s1','s1a','s1a-s2a','s3'}, 's2': {'s2','s2a','s1a-s2a','s4','s5','s4-s5'},
    'l2-physique': {'l2'}, 'physique-s1': {'s1','s2','s3','s1a','s2a','s1a-s2a','s4','s5','s4-s5','stidd','t1-t2','f6'},
    'l2-economie': {'l2','steg'},
}
# Ces vues natives n’avaient pas de lien vers les méthodes communes.
BANQUES_AJOUTEES = {('l1','anglais'),('l1','francais'),('l1','maths'),('l2','maths')}
# Les méthodes de ces matières sont consultables dans tous leurs parcours.
# Le champ series demeure la provenance des épreuves et exemples, pas le public.
MATIERES_PARTAGEES = {'anglais','francais','philosophie','histoire-geographie'}
SERIES_COURTES = {'l1':'L’1','lar':'L-AR','s1a':'S1A','s2a':'S2A','s1a-s2a':'S1A–S2A','s4-s5':'S4–S5','t1-t2':'T1–T2'}
def sous_titre_lecon(f,mat,matlabel):
    ss=f.get('series',())
    if mat in MATIERES_PARTAGEES and ss:
        contexte='séries S' if set(ss)=={'s1','s2','s3','s1a-s2a','s4-s5','s4','s5'} else ', '.join(SERIES_COURTES.get(k,k.upper()) for k in ss)
        return 'Leçon partagée · Appui : '+contexte
    return 'Leçon détaillée · '+matlabel(mat)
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
                if f.get('series'):
                    assert all(re.fullmatch(r'[a-z0-9-]+',s) for s in f['series']),mat
            result[mat]=fiches
    return result

# Les séries L ont un niveau différent des séries S : mathématiques et sciences physiques
# ont donc une page propre pour les L (maths-l, physique-l), distincte des pages S.
NIVEAU_L={'l1','l2','la','lar'}
VIRTUELS={'maths-l':'maths','physique-l':'physique'}
LIBELLES_VIRTUELS={'maths-l':'Mathématiques L','physique-l':'Sciences physiques L2'}
def avec_libelles(matlabel):
    return lambda m: LIBELLES_VIRTUELS.get(m) or matlabel(m)
def base_de(mat):
    return VIRTUELS.get(mat,mat)
def vue(p,mat):
    # Mathématiques et physique d'une série L : la version L de la matière.
    mat=ALIASES.get(mat,mat)
    if mat in ('maths','physique') and serie_page(p) in NIVEAU_L: return mat+'-l'
    return mat
def visible(p,mat,f,lecon=False):
    ss=f.get('series')
    if not ss: return True
    if lecon and base_de(mat) in MATIERES_PARTAGEES: return True
    s=serie_page(p)
    if s: return s in ss or (s in ('s1a','s2a') and 's1a-s2a' in ss)
    if mat in VIRTUELS: return any(x in NIVEAU_L for x in ss)
    if mat in ('maths','physique'): return any(x not in NIVEAU_L for x in ss)
    return True

def chemin(mat,fiches):
    mat=ALIASES.get(mat,mat)
    return f'fiches/revision/{mat}/index.html' if mat in fiches or mat in VIRTUELS else None

def lien(p,mat,fiches,url,matlabel,texte='Fiches de révision'):
    matlabel=avec_libelles(matlabel)
    m=vue(p,mat)
    cible=chemin(m,fiches)
    if not cible:return ''
    return f'<p class="revision-acces" style="max-width:780px;margin:.65rem auto;padding-inline:.6rem"><a class="back" href="{escape(url(p,cible))}" aria-label="{escape(texte+" : "+matlabel(m))}">{escape(texte)}</a></p>'

def marque(s):
    return DEBUT+s+FIN

def ressources(p,url):
    return f'<link rel="stylesheet" href="{escape(url(p,"fiches-revision-ui.css?v=2"))}">'

BANQUES_RETOUR=re.compile(r'fiches/(?:l2-francais|l2-anglais|philosophie|l2-histoire-geographie|physique-s1|s1)/(?!index\.html)[^/]+\.html$')
def carte(p,target,title,subtitle,url,i=0,icone='📚'):
    couleurs=[('#174b9b','#255fb3'),('#1e6844','#257451'),('#714083','#754588'),('#8a4c18','#9d5124')]
    c1,c2=couleurs[i%len(couleurs)]
    lien_=url(p,target)
    if BANQUES_RETOUR.search(target) and Path(p).parent.as_posix()!='.':lien_+='?r='+str(Path(p).parent.as_posix())
    return (f'<a class="fcard revision-carte" href="{escape(lien_)}" style="--c1:{c1};--c2:{c2}">'
            f'<span class="ico" aria-hidden="true">{icone}</span><b>{escape(title)}</b>'
            f'<small>{escape(subtitle)}</small></a>')

def serie_page(p):
    parts=Path(p).parts
    if len(parts)>=3 and parts[:2]==('la','l-ar'):return 'lar'
    if parts[0] in ('annales-par-serie','techniques') and len(parts)>=3:return parts[1]
    if parts[0] in ('s1','s1a','s2','s2a','s3','s4','s5','s1a-s2a','s4-s5','l1','l2','la','lar','steg','stidd','f6','t1-t2'):
        return parts[0]
    return None

def lecons_page(p,mat):
    m=vue(p,mat)
    return [f for f in LECONS.get(base_de(m),()) if visible(p,m,f,True)]

def cartes(p,mat,fiches,url,matlabel):
    matlabel=avec_libelles(matlabel)
    # S3 et S1A–S2A suivent S1 en maths et en sciences physiques : seules les fiches de S1 (étalées par
    # `complements`) sont proposées ; les anciennes fiches générales de ces séries sont retirées.
    if serie_page(p) in ('s3','s1a','s2a','s1a-s2a','s4','s5','s4-s5') and mat in ('maths','physique'):return ''
    # Français, anglais, philosophie, histoire-géographie : seules les fiches de la banque commune sont proposées.
    if ALIASES.get(mat,mat) in MATIERES_PARTAGEES:return ''
    # Mathématiques L'1/L2 (demande d'Ousmane, 19/12) : pas de cartes éparses dans
    # l'onglet Fiches, l'entrée mène directement à l'index des fiches des séries L,
    # sans les cartes « Leçon détaillée » répétées (demande d'Ousmane, 19/12).
    if mat=='maths' and serie_page(p) in ('l1','l2'):return ''
    m=vue(p,mat); b=base_de(m)
    detaillees=''.join(carte(p,LECON['chemin'](b,f),f['titre'],
                        sous_titre_lecon(f,m,matlabel),url,i,'📖')
                      for i,f in enumerate(lecons_page(p,m)))
    return detaillees+''.join(carte(p,f'fiches/revision/{b}/fiche-{i+1}.html',f['titre'],
                        f'Fiche · {matlabel(m)}',url,i)
                   for i,f in enumerate(fiches.get(b,()))
                   if visible(p,m,f))

S1_FICHES=(
    ('geometrie-espace','Géométrie dans l’espace','🧊'),('arithmetique','Arithmétique','🔢'),
    ('suites-probas','Suites numériques et probabilités','🎯'),('fonctions','Fonctions','📊'),
    ('transformations','Nombres complexes','🔷'),('integrales','Calcul intégral','∫'),
    ('equations-diff','Équations différentielles','y′'),('geometrie-plane','Géométrie plane','📐'),
    ('courbes-planes','Courbes planes','🔶'),
)
def complements(p,mat,url):
    serie=serie_page(p)
    # S3 et S1A suivent le programme de S1 : ses fiches sont étalées directement, sans onglet S1.
    etales=''
    if mat=='maths' and serie in {'s3','s1a','s1a-s2a'}:
        etales=''.join(carte(p,f'fiches/s1/{f}.html',t,'Fiche · Série '+serie_page(p).upper()+', même programme que S1',url,i,ico)
                       for i,(f,t,ico) in enumerate(S1_FICHES)
                       if Path(f'fiches/s1/{f}.html').is_file())
    # S2A suit le programme de S2 en mathématiques : fiches de S2 étalées,
    # mêmes fiches partagées, sans duplication (demande d'Ousmane, 2026-12-20).
    if mat=='maths' and serie in {'s2a','s4','s5','s4-s5'} and Path('fiches/s2/index.html').is_file():
        # Banque S2 lue sur son index natif, comme physique/économie : aucune fiche
        # omise quand la banque grandit (fonctions.html, 9e fiche, manquait à la
        # liste codée en dur de 8 fiches — audit du 21/12/2026 au soir).
        idx=Path('fiches/s2/index.html').read_text(encoding='utf-8'); out=''; n=0
        for m in re.finditer(r'<a class="card" href="([^"]+\.html)"[^>]*><span class="ico">([^<]*)</span><b>([^<]+)</b><small>([^<]+)</small>',idx):
            href,ico,titre,sous=m.groups()
            if Path('fiches/s2/'+href).is_file():
                out+=carte(p,f'fiches/s2/{href}',unescape(titre),'Fiche · Même programme que S2',url,n,ico); n+=1
        if out:return out
    # S3 et S1A–S2A partagent le programme de sciences physiques de S1/S2 : les fiches
    # (chimie d'abord, puis physique) sont étalées directement, avec matière et chapitre.
    if mat=='physique' and serie in {'s3','s1a','s2a','s1a-s2a','s4','s5','s4-s5','stidd','t1-t2','f6'} and Path('fiches/physique-s1/index.html').is_file():
        idx=Path('fiches/physique-s1/index.html').read_text(encoding='utf-8')
        etales_ph=''
        n=0
        for m in re.finditer(r'<a class="card" href="([^"]+\.html)"[^>]*><span class="ico">[^<]*</span><b>([^<]+)</b><small>([^<]+)</small>',idx):
            href,titre,sous=m.groups()
            if not Path('fiches/physique-s1/'+href).is_file():continue
            etales_ph+=carte(p,f'fiches/physique-s1/{href}',unescape(titre),unescape(sous),url,n,'⚗️' if 'Chimie' in sous else '⚛️')
            n+=1
        if etales_ph:return etales_ph
    # Maths S4·S5 = S2 (28 sujets communs imprimés) : banque S2 complète étalée ci-dessus.
    # Économie STEG : banque L2 étalée (thèmes du sujet STEG : PIB, croissance, commerce).
    if mat=='economie' and serie=='steg' and Path('fiches/l2-economie/index.html').is_file():
        idx=Path('fiches/l2-economie/index.html').read_text(encoding='utf-8'); out=''; n=0
        for m in re.finditer(r'<a class="card" href="([^"]+\.html)"[^>]*><span class="ico">([^<]*)</span><b>([^<]+)</b><small>([^<]+)</small>',idx):
            href,ico,titre,sous=m.groups()
            if Path('fiches/l2-economie/'+href).is_file():
                out+=carte(p,f'fiches/l2-economie/{href}',unescape(titre),unescape(sous),url,n,ico); n+=1
        if out:return out
    # Maths STEG et LA : fiches des séries L étalées (suites, log/exp, fonctions).
    if mat=='maths' and serie in {'steg','la'} and Path('fiches/l/maths/index.html').is_file():
        idx=Path('fiches/l/maths/index.html').read_text(encoding='utf-8'); out=''; n=0
        for m in re.finditer(r'<a class="card" href="([^"]+\.html)"[^>]*>(.*?)</a>',idx,re.S):
            href,inner=m.groups(); titre=re.sub(r'<[^>]+>',' ',inner); titre=' '.join(unescape(titre).split())
            if titre and Path('fiches/l/maths/'+href).is_file():
                out+=carte(p,f'fiches/l/maths/{href}',titre,'Fiche · Mathématiques séries L',url,n,'📐'); n+=1
        if out:return out
    # Français, anglais, philosophie, histoire-géographie : mêmes fiches dans toutes les séries,
    # étalées directement (la version la plus complète, celle de la banque commune).
    if mat in MATIERES_PARTAGEES and EXISTANTES.get(mat):
        etales_c=''
        n=0
        for d,_ in EXISTANTES[mat]:
            ip=Path(f'fiches/{d}/index.html')
            if not ip.is_file():continue
            idx=ip.read_text(encoding='utf-8')
            for m in re.finditer(r'<a class="card" href="([^"]+\.html)"[^>]*><span class="ico">([^<]*)</span><b>([^<]+)</b><small>([^<]+)</small>',idx):
                href,ico,titre,sous=m.groups()
                if not Path(f'fiches/{d}/{href}').is_file():continue
                etales_c+=carte(p,f'fiches/{d}/{href}',unescape(titre),unescape(sous),url,n,ico)
                n+=1
        if etales_c:return etales_c
    return etales+''.join(carte(p,f'fiches/{d}/index.html',t,'Fiches par chapitre',url,i+2,'📖')
                   for i,(d,t) in enumerate(EXISTANTES.get(mat,()))
                   if (not serie or d not in SERIES_BANQUES or serie in SERIES_BANQUES[d])
                   and not (etales and d=='s1')
                   and Path(f'fiches/{d}/index.html').is_file())

def grille(cards):
    return '<div class="fgrid revision-grille">'+cards+'</div>'

def entete_exercices():
    return ('<div class="ex-intro"><span class="ex-badge">Entraînement</span>'
            '<h2>Exercices corrigés</h2><p>Essayez d’abord, puis ouvrez le corrigé pour vous vérifier.</p></div>')

# Redistribution des banques d'exercices par chapitre aux autres séries (21/12/2026,
# demande d'Ousmane) : correspondances établies sur les sujets communs imprimés
# (tools/sujets-communs-verifies.json) et les en-têtes, matière par matière.
# Maths S1=S1A=S3, S2=S2A=S4=S5 ; physique banque S unique ; SVT S1=S1A, S2=S2A=S4=S5 ;
# français/philo/anglais/HG sujets types communs (épreuves parfois distinctes : libellé
# « sujets types communs », pas « même programme », pour LA/L-AR/techniques) ;
# techniques : sous-ensembles prouvés par les sujets 2025/2026, matières spécifiques
# sans banque laissées en exercice générique.
_TC=[f'maths-tc-ch{i:02}' for i in range(1,11)]
_PC=[f'pc-s2-ch{i:02}' for i in range(1,13)]
_SVT=[f'svt-s2-ch{i:02}' for i in range(1,8)]
_LIT={'francais':[f'francais-theme-{i:02}' for i in range(1,5)],
 'philosophie':[f'philo-domaine-{i:02}' for i in range(1,5)],
 'anglais':['anglais-th1-3','anglais-th4-6'],
 'histoire-geographie':[f'histoire-p{i}' for i in range(1,4)]+[f'geo-p{i}' for i in range(1,4)]}
BANQUES_EXERCICES={}
# Méthodes du sujet commun HG L-S 2026 ; S2A attestée, pas S1A.
for _s in ('s1','s2','l1','l2','la','s2a','s1a-s2a','s4','s5','s4-s5'):
    BANQUES_EXERCICES[_s,'histoire-geographie']=_LIT['histoire-geographie']+['geo-methodes-donnees']
# Deux compétences de l’anglais LV1 2025/2026, uniquement en L’1/L2.
for _s in ('l1','l2'):
    BANQUES_EXERCICES[_s,'anglais']=_LIT['anglais']+['anglais-lv1-references-derivation']
for _s in ('s1','s2','l1','l2'):
    BANQUES_EXERCICES[_s,'francais']=_LIT['francais']+['francais-commentaire-suivi']
for _s in ('s3','s1a','s1a-s2a'):
    BANQUES_EXERCICES[_s,'maths']=_TC+['maths-s1-arithmetique','maths-s1-espace']
    BANQUES_EXERCICES[_s,'physique']=_PC
for _s in ('s2a','s4','s5','s4-s5'):
    BANQUES_EXERCICES[_s,'maths']=_TC; BANQUES_EXERCICES[_s,'physique']=_PC; BANQUES_EXERCICES[_s,'svt']=_SVT
BANQUES_EXERCICES['s1a','svt']=_SVT; BANQUES_EXERCICES['s1a-s2a','svt']=_SVT
# Application ciblée : arbre généalogique et probabilités (fiche S2/S2A/S4/S5/L2).
# Copier les listes pour ne pas modifier la banque S1 partagée.
for _s in ('s2a','s1a-s2a','s4','s5','s4-s5'):
    BANQUES_EXERCICES[_s,'svt']=BANQUES_EXERCICES[_s,'svt']+['svt-arbre-genealogique-probabilites']
for _s in ('stidd','t1-t2','f6'):
    BANQUES_EXERCICES[_s,'maths']=_TC[:6]+['maths-tc-ch09','maths-s1-espace']
BANQUES_EXERCICES['stidd','physique']=['pc-s2-ch03','pc-s2-ch05','pc-s2-ch08','pc-s2-ch09','pc-s2-ch11']
BANQUES_EXERCICES['t1-t2','physique']=['pc-s2-ch03','pc-s2-ch04','pc-s2-ch08','pc-s2-ch09']
BANQUES_EXERCICES['f6','physique']=['pc-s2-ch05','pc-s2-ch06','pc-s2-ch07','pc-s2-ch08']
BANQUES_EXERCICES['f6','chimie']=['pc-s2-ch09','pc-s2-ch10','pc-s2-ch11','pc-s2-ch12']
BANQUES_EXERCICES['steg','maths']=[f'maths-l1l2-ch{i:02}' for i in range(1,6)]
BANQUES_EXERCICES['steg','economie']=[f'economie-l2-ch{i:02}' for i in range(1,6)]
BANQUES_EXERCICES['steg','espagnol']=['espagnol-theme-01','espagnol-theme-02']
BANQUES_EXERCICES['la','maths']=[f'maths-l1l2-ch{i:02}' for i in range(1,7)]+['maths-l-integrales-aires','maths-l-ajustement-lineaire','maths-l-fonctions-composees','maths-l-systemes-equations']
for _lang in ('allemand','espagnol','portugais','arabe','italien','russe'):
    for _s in ('l1','l2'):
        BANQUES_EXERCICES[_s,_lang]=[_lang+'-theme-01',_lang+'-theme-02']
for _s in ('l1','l2'):
    for _lang in ('allemand','portugais','italien','russe'):
        BANQUES_EXERCICES[_s,_lang].append(_lang+'-theme-03')
for _lang in ('latin','grec'):
    BANQUES_EXERCICES['l1',_lang]=[_lang+'-theme-01',_lang+'-theme-02']
def _titres_exercices():
    titres={}
    ip=Path('tools/data/titres-exercices.html')
    if ip.is_file():
        for href,inner in re.findall(r'<a[^>]+href="([a-z0-9-]+)\.html"[^>]*>(.*?)</a>',ip.read_text(encoding='utf-8'),re.S):
            txt=' '.join(unescape(re.sub(r'<[^>]+>',' ',inner)).split())
            txt=re.sub(r'\s*\d+ (exercices|sujets types)$','',txt,flags=re.I)
            if txt and href not in titres:titres[href]=txt
    titres.setdefault('maths-l-integrales-aires', 'Chapitre 7 : Primitives, intégrales et aires (6 exercices)')
    titres.setdefault('maths-l-ajustement-lineaire', 'Chapitre 8 : Ajustement linéaire et prévisions (6 exercices)')
    titres.setdefault('maths-l-fonctions-composees', 'Chapitre 9 : Fonctions composées (6 exercices)')
    titres.setdefault('maths-l-systemes-equations', 'Chapitre 10 : Systèmes d’équations (6 exercices)')
    titres.setdefault('francais-commentaire-suivi', 'Thème 5 : Le commentaire suivi (5 sujets types)')
    return titres
def cartes_exercices(p,mat,url):
    serie=serie_page(p); mi=ALIASES.get(mat,mat)
    fichiers=BANQUES_EXERCICES.get((serie,mi)) or (_LIT.get(mi) if serie else None)
    if not fichiers:return ''
    titres=_titres_exercices(); cards=[]
    for i,f in enumerate(fichiers,1):
        if not Path(f'exercices/{f}.html').is_file():continue
        origine=urlencode({'de':serie,'depuis':Path(p).as_posix()}) if serie else ''
        cible=url(p,f'exercices/{f}.html')+('?' + origine if origine else '')
        # Lien directement sur le nom du chapitre, comme en S2 (capture Ousmane
        # 21/12 22 h 08, S3) : pas de lien « Ouvrir… » séparé, carte propre.
        # Français S1A/S2A (et littéraires) : aucun en-tête ne prouve un même sujet,
        # on libelle « sujets types communs », jamais « même sujet/programme ».
        libelle=('<small style="display:block">Sujets types communs</small>'
                 if mi in _LIT and serie in ('s1a','s2a','s1a-s2a') else '')
        if f=='geo-methodes-donnees' and serie=='s1a-s2a':
            libelle='<small style="display:block">S2A : épreuve commune attestée</small>'
        cards.append(f'<article class="ex-card"><h3><a href="{escape(cible)}">'
          f'{escape(titres.get(f,f))}</a></h3>{libelle}</article>')
    return '<div class="ex-grid">'+''.join(cards)+'</div>' if cards else ''

def lien_banque_weber(p,mat,url):
    # Le commentaire de philosophie S 2026 inclut ces séries ; pas les séries L.
    serie=serie_page(p)
    if ALIASES.get(mat,mat)!='philosophie' or serie not in ('s1','s2','s3','s1a','s2a','s1a-s2a','s4','s5','s4-s5'):
        return ''
    chemin='exercices/philo-art-science-weber.html'
    if not Path(chemin).is_file():return ''
    origine=urlencode({'de':serie,'depuis':Path(p).as_posix()})
    return escape(url(p,chemin)+'?'+origine)

def carte_banque_weber(p,mat,url):
    lien=lien_banque_weber(p,mat,url)
    return (f'<article class="ex-card"><h3><a href="{lien}">Art et science : 5 sujets types corrigés</a></h3></article>' if lien else '')

def ajouter_banque_weber_historique(h,p,mat,url):
    lien=lien_banque_weber(p,mat,url)
    if not lien or 'philo-art-science-weber.html' in h:return h
    # Les pages natives S1/S2 conservent leurs quatre banques d’origine.
    motif=r'(<li><a href="[^"]*philo-domaine-04\.html"[^>]*>.*?</a>\s*<small>[^<]*</small></li>)'
    return re.sub(motif,lambda m:m[0]+f'<li><a href="{lien}">Art et science : 5 sujets types corrigés</a> <small>5 sujets types</small></li>',h,count=1,flags=re.S)

def entrainement(p,mat,fiches,url):
    m=vue(p,mat); b=base_de(m)
    cards=[]
    mi=ALIASES.get(m,m)
    banque=cartes_exercices(p,mat,url)
    extra=carte_banque_weber(p,mat,url)
    if banque and not extra:return banque
    for i,f in enumerate(fiches.get(b,()),1):
        if not visible(p,m,f): continue
        fiche=url(p,f'fiches/revision/{b}/fiche-{i}.html')
        cards.append(f"""<article class="ex-card"><span class="ex-badge">Exercice {i:02}</span>
<h3>{escape(f['titre'])}</h3><p>{escape(f['exercice'])}</p>
<details><summary>Voir le corrigé</summary><p>{escape(f['reponse'])}</p></details>
<p><a href="{escape(fiche)}">Revoir la fiche</a></p></article>""")
    if extra:cards.append(extra)
    if banque:return banque[:-6]+''.join(cards)+'</div>'
    assert cards, (p,mat)
    return '<div class="ex-grid">'+''.join(cards)+'</div>'

def habiller_exercices(h,p,mat,fiches,url):
    debut='<!-- Début style des exercices -->'
    fin='<!-- Fin style des exercices -->'
    if debut in h:return ajouter_banque_weber_historique(re.sub(r'exercices-ui\.css\?v=\d+','exercices-ui.css?v=2',h),p,mat,url)
    style=f'<link rel="stylesheet" href="{escape(url(p,"exercices-ui.css?v=2"))}">'
    h=re.sub(r'<body(?: class="matiere-modele")?>',lambda m:debut+style+fin+m[0],h,count=1)
    if 'data-revision-mode="exercices"' in h:
        return h
    # Préserver tous les liens des banques historiques, y compris les sujets blancs.
    historique=r'<h2>Exercices corrigés</h2><p>[^<]+</p>(?:<h3>[^<]+</h3>)?<ul>.*?</ul>(?:<h3>[^<]+</h3><ul>.*?</ul>)?'
    if re.search(historique,h):
        h=h.replace('>Exercices</button>','>✏️ Exercices</button>').replace('["exercices","Exercices"]','["exercices","✏️ Exercices"]')
        if "if(SEC==='exercices')" in h:
            h=re.sub(r'(var SEC=)([^;]+);',lambda m:m[1]+"location.hash==='#exercices'?'exercices':("+m[2]+');',h,count=1)
        h=re.sub(r'(var tab=)([^;]+);',lambda m:m[1]+"location.hash==='#exercices'?'exercices':("+m[2]+');',h,count=1)
        def enrichir(m):
            bloc=m[0][m[0].index('</p>')+4:]
            bloc=re.sub(r'<small>\((\d+)\)</small>',lambda q:'<small>'+q[1]+(' exercice' if q[1]=='1' else ' exercices')+'</small>',bloc)
            return '<div class="exercices-ui">'+entete_exercices()+bloc+'</div>'
        return ajouter_banque_weber_historique(re.sub(historique,enrichir,h,count=1,flags=re.S),p,mat,url)
    bouton=re.search(r'<button[^>]*id="(?P<base>pt|bt)-fic"[^>]*>.*?</button>',h)
    if bouton:
        base=bouton['base']
        panel='pt-fic' if base=='bt' else 'pt-panel'
        insert='<button class="pt-tab tab" id="bt-exercices" type="button" aria-pressed="false">✏️ Exercices</button>'
        h=h[:bouton.end()]+insert+h[bouton.end():]
        bloc='<section class="exercices-ui" id="exercices" hidden>'+entete_exercices()+entrainement(p,mat,fiches,url)+'</section>'
        js="""<script>(()=>{const ex=document.getElementById('bt-exercices'), a=document.getElementById('BASE-ann'), f=document.getElementById('BASE-fic'), app=document.getElementById('app'), fic=document.getElementById('FICPANEL'), box=document.getElementById('exercices');
const tabs=[a,f,ex]; function select(b){for(const t of tabs){t.classList.toggle('on',t===b);t.setAttribute('aria-pressed',String(t===b));}box.hidden=b!==ex;app.hidden=b!==a;fic.hidden=b!==f;}
for(const b of tabs)b.addEventListener('click',()=>select(b));select(location.hash==='#exercices'?ex:a);})();</script>""".replace('BASE',base).replace('FICPANEL',panel)
        return h.replace('</main>',bloc+'</main>',1).replace('</body>',js+'</body>',1)
    raise AssertionError(f'Gabarit Exercices à vérifier : {p}')

def inserer(h,p,mat,fiches,url,matlabel):
    h=re.sub(re.escape(DEBUT)+r'.*?'+re.escape(FIN),'',h,flags=re.S)
    chapitres=cartes(p,mat,fiches,url,matlabel)
    mat_index=ALIASES.get(mat,mat)
    if mat_index in MATIERES_PARTAGEES:
        # Pages natives (S1, S2, L1, L2…) : leurs cartes statiques vers la banque commune sont remplacées
        # par les cartes à jour (noms du programme officiel, fiches ajoutées, retour vers la série).
        banques='|'.join(re.escape(d) for d,_ in EXISTANTES.get(mat_index,()))
        motif=re.compile(r'<a class="(?:pt-)?fcard"[^>]*href="[^"]*fiches/(?:'+banques+r')/(?!index\.html)[a-z0-9-]+\.html[^"]*"[^>]*>.*?</a>',re.S)
        trouves=list(motif.finditer(h))
        if trouves:
            neuves=complements(p,vue(p,mat_index),url)
            if neuves:
                h=h[:trouves[0].start()]+neuves+motif.sub('',h[trouves[0].end():])
    plus=complements(p,vue(p,mat_index),url)
    ajoute=(serie_page(p),mat_index) in BANQUES_AJOUTEES
    if mat_index in MATIERES_PARTAGEES:
        # Pas de seconde carte vers une banque déjà exposée par des liens natifs.
        deja=any(any(url(p,a.as_posix()) in h or escape(url(p,a.as_posix())) in h
                      for a in Path(f'fiches/{d}').glob('*.html'))
                 for d,_ in EXISTANTES.get(mat_index,()))
        ajoute=not deja
        if deja:plus=''
    forcer=bool(plus) and ((serie_page(p) in ('s3','s1a','s2a','s1a-s2a','s4','s5','s4-s5','steg','stidd','t1-t2','f6','la','lar') ) or mat_index in MATIERES_PARTAGEES)
    if not chapitres and not (ajoute and plus) and not forcer:return h
    if ajoute:
        if mat_index=='maths':
            # Remplacer l'ancien lien texte par la carte, sans doublon.
            legacy=escape(url(p,'fiches/l/maths/index.html')).removesuffix('index.html')
            h=re.sub(r'<p(?: [^>]*)?><a href="'+re.escape(legacy)+r'(?:index\.html)?">Fiches de mathématiques des séries littéraires</a></p>','',h,count=1)
        chapitres+=plus
    if mat_index=='maths' and serie_page(p) in ('l1','l2'):
        # Onglet Fiches = lien direct vers l'index complet des fiches des séries L.
        cible=escape(url(p,'fiches/l/maths/index.html'))
        lien_fiches=(f'<a class="sec" id="pt-fic" href="{cible}" '
                     'style="display:flex;align-items:center;justify-content:center;text-align:center;text-decoration:none">Fiches de révision</a>')
        h,n=re.subn(r'<(?:button|a)\b[^>]*\bid="pt-fic"[^>]*>.*?</(?:button|a)>',lien_fiches,h,count=1,flags=re.S)
        assert n==1,(p,'onglet fiches maths L introuvable')
        # Ne pas continuer : le panneau et le bouton d'onglet génériques
        # réinjecteraient un second onglet « Fiches de révision » à côté du lien.
        return re.sub(r'<body(?: class="matiere-modele")?>',lambda x:marque(ressources(p,url))+x[0],h,count=1)
    h=re.sub(r'<body(?: class="matiere-modele")?>',lambda x:marque(ressources(p,url))+x[0],h,count=1)
    debut_js='/* début cartes révision */'
    fin_js='/* fin cartes révision */'
    h=re.sub(re.escape(debut_js)+r'.*?'+re.escape(fin_js),'',h,flags=re.S)
    if '[[["ann","📄 Annales du Bac"],["fic"' in h:
        raise AssertionError('Entrée irrégulière des onglets')
    if '[["ann","📄 Annales du Bac"],["fic","📚 Fiches de révision"]' in h and '+FC.map(' in h:
        html_cards=json.dumps(chapitres,ensure_ascii=False).replace('</','<\\/')
        return h.replace('+FC.map(', '+'+debut_js+html_cards+'+'+fin_js+'FC.map(',1)
    texte=('<p class="hint">Choisissez une leçon par chapitre ou une fiche de synthèse.</p>'
           if lecons_page(p,mat) and not forcer else
           '<p class="hint">Choisissez une fiche : l’essentiel, une méthode et un exercice corrigé.</p>')
    panneau=r'<(?:div|section)\b[^>]*\bid="(?:pt-panel|pt-fic)"[^>]*>'
    pm=re.search(panneau,h); ancien=re.search(r'<button\b[^>]*\bid="(?:pt-fic|bt-fic)"',h)
    if pm and ancien:
        g=re.search(r'<div class="(?:pt-)?fgrid">',h[pm.end():],re.S)
        if g and g.start()<1800:
            pos=pm.end()+g.end()
            return h[:pos]+marque(chapitres)+h[pos:]
        return h[:pm.end()]+marque(texte+grille(chapitres))+h[pm.end():]
    if 'id="onglets-exercices-script"' in h and 'id="pt-ann"' in h:
        m=re.search(r'<button[^>]*\bid="pt-ann"[^>]*>.*?</button>',h,re.S)
        if m:
            bouton='<button class="sec t-fic" id="pt-fic" type="button" aria-pressed="false">📚 Fiches de révision</button>'
            h=h[:m.end()]+marque(bouton)+h[m.end():]
            if pm:
                m=re.search(panneau,h)
                return h[:m.end()]+marque(texte+grille(chapitres))+h[m.end():]
            panel='<section id="pt-panel" class="revision-panel" hidden>'+texte+grille(chapitres)+'</section>'
            return h.replace('</main>',marque(panel)+'</main>',1)
    full=bool(re.search(r'<main\b[^>]*\bid="app"[^>]*>',h))
    extra=' fiche-navigation' if full else ''
    menu=(f'<div class="tabs revision-tabs{extra}" role="group" aria-label="Contenu de la matière">'
          '<button class="tab t-ann on" data-revision-mode="annales" type="button" aria-pressed="true">📄 Annales du Bac</button>'
          '<button class="tab t-fic" data-revision-mode="fiches" type="button" aria-pressed="false">📚 Fiches de révision</button>'
          '<button class="tab" data-revision-mode="exercices" type="button" aria-pressed="false">✏️ Exercices</button></div>')
    panel=f'<section class="revision-panel{extra}" aria-label="Fiches de révision" hidden>'+texte+grille(chapitres+(plus if not ajoute else ''))+'</section>'
    panel+=f'<section class="exercices-ui{extra}" id="exercices" hidden>'+entete_exercices()+entrainement(p,mat,fiches,url)+'</section>'
    controller="""<script>(()=>{const tabs=document.querySelector('.revision-tabs'),panel=document.querySelector('.revision-panel'),ex=document.getElementById('exercices'),ann=document.querySelector('#app,.ann-catalogue');
if(!tabs||!panel||!ann)return;
function change(mode){panel.hidden=mode!=='fiches';ex.hidden=mode!=='exercices';ann.classList.toggle('revision-annales-hidden',mode!=='annales');for(const b of tabs.querySelectorAll('button')){const active=b.dataset.revisionMode===mode;b.classList.toggle('on',active);b.setAttribute('aria-pressed',String(active));}}
tabs.addEventListener('click',e=>{const b=e.target.closest('button[data-revision-mode]');if(b)change(b.dataset.revisionMode)});
if(location.hash==='#exercices')change('exercices');else if(new URLSearchParams(location.search).get('vue')==='fiches')change('fiches');})();</script>"""
    if full:
        # Ces anciens gabarits impriment parfois un onglet Annales seul.
        # La rangée commune le remplace, sans retirer le panneau Annales.
        single='[["ann","📄 Annales du Bac"]].map'
        h=''.join(line for line in h.splitlines(keepends=True)
                  if not (single in line and "h+='<div class=" in line))
        return re.sub(r'<main\b[^>]*\bid="app"[^>]*>',lambda m:marque(menu+panel)+m[0],h,count=1).replace('</body>',marque(controller)+'</body>',1)
    trigger='<div class="ann-ui ann-catalogue">'
    if trigger in h:
        return h.replace(trigger,marque(menu+panel)+trigger,1).replace('</body>',marque(controller)+'</body>',1)
    return h

def unifier_tete(h,p,serie,url,label):
    debut='<!-- Début en-tête matière commun -->'
    fin='<!-- Fin en-tête matière commun -->'
    h=re.sub(re.escape(debut)+r'.*?'+re.escape(fin),'',h,flags=re.S)
    h=re.sub(r'<body(?: class="matiere-modele")?>','<body class="matiere-modele">',h,count=1)
    # Les catalogues dont l'onglet Fiches est un lien reçoivent le correctif mobile sans attendre le cache HTTP.
    style_version = 2 if re.search(r'<a\b[^>]*\bid="pt-fic"', h) else 1
    style=f'<link rel="stylesheet" href="{escape(url(p,f"annales-matiere-ui.css?v={style_version}"))}">'
    # Conserver les liens spécialisés un peu plus bas, après le contenu.
    # Écarter seulement le retour redondant de l'ancien bandeau.
    legacy=r'<p class="lien-index"[^>]*>.*?</p>'
    old=re.search(legacy,h,re.S)
    if old:
        links=re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>',old[0],re.S)
        extra=['<a href="'+escape(href,quote=True)+'">'+txt+'</a>'
               for href,txt in links if 'Toutes les matières' not in txt]
        h=re.sub(legacy,'',h,count=1,flags=re.S)
        if extra:
            nav='<p class="matiere-raccourcis">'+' · '.join(extra)+'</p>'
            h=h.replace('</main>','</main>'+nav,1)
    if serie=='lar':
        retour='la/l-ar/index.html'
    else:
        retour=f'{serie}/index.html'
        if not Path(retour).is_file() and Path(f'techniques/{serie}/index.html').is_file():retour=f'techniques/{serie}/index.html'
        if not Path(retour).is_file():retour=f'annales-par-serie/{serie}/index.html'
    nav=(f'<nav class="matiere-retour" aria-label="Retour à la série">'
         f'<a href="{escape(url(p,retour))}">← Matières de la série {escape(label(serie))}</a></nav>')
    return h.replace('<body class="matiere-modele">',debut+style+fin+'<body class="matiere-modele">',1).replace('</header>','</header>'+debut+nav+fin,1)

def publier(fiches,panel,page,write,url,matlabel,label):
    matlabel=avec_libelles(matlabel)
    hub='fiches/revision/index.html'
    matieres={}
    for s,buckets in panel.items():
        for _,m in buckets:
            matieres.setdefault(ALIASES.get(m,m),[]).append((s,m))
    # Annales des séries L rangées dans la matière L ; celles des séries S restent dans la matière S.
    for base,v in VIRTUELS.items():
        if base in matieres:
            niveau_l=[x for x in matieres[base] if x[0] in NIVEAU_L]
            matieres[base]=[x for x in matieres[base] if x[0] not in NIVEAU_L]
            matieres[v]=niveau_l
    for v in VIRTUELS:
        matieres.setdefault(v,[])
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
    assert set(LECONS)<=set(matieres) and set(LECONS)<=set(fiches),set(LECONS)-set(matieres)
    for m in sorted(matieres,key=matlabel):
        p=chemin(m,fiches)
        if not p:continue
        b=base_de(m)
        txt=matlabel(m)
        tout=LECONS.get(b,[])
        lecons=[f for f in tout if visible(p,m,f,True)]
        nb=len(lecons)
        repere=(f'{nb} '+('leçon détaillée' if nb==1 else 'leçons détaillées')) if nb else 'Fiches de révision'
        pages.append(carte(hub,p,txt,repere,url,len(pages)))
        nav='<p><a class="back" href="../">← Toutes les matières</a></p>'
        intro=('<p class="rev-note">Leçons par chapitre et fiches de synthèse. Les leçons sont ajoutées au fur et à mesure.</p>'
               if lecons else '<p class="rev-note">Choisissez une fiche : l’essentiel, une méthode et un exercice corrigé.</p>')
        annales=' · '.join(a(p,f'annales-par-serie/{s}/index.html#{actual}',label(s)) for s,actual in sorted(set(matieres[m])))
        write(p,page(p,f'Fiches de révision · {txt}','Annales du Bac Sénégal',
                     ressources(p,url)+style+nav+intro+grille(cartes(p,m,fiches,url,matlabel)+complements(p,m,url))+
                     (f'<h2>S’entraîner avec les annales</h2><p>{annales}</p>' if annales else '')))
        if m!=b:
            # Les leçons et fiches d'une matière L sont écrites avec la matière de base.
            continue
        for f in tout:
            q=LECON['chemin'](m,f)
            liens=[a(q,p,f'← Fiches de {txt}')]
            # Une série à parcours propre (par exemple Maths STEG) ne doit
            # pas devenir le chapitre suivant d’une autre série.
            nav_groupe=f.get('navigation_groupe')
            parcours=[g for g in tout if g.get('navigation_groupe') == nav_groupe]
            i=parcours.index(f)
            if i:
                liens.append(a(q,LECON['chemin'](m,parcours[i-1]),'Chapitre précédent'))
            if i+1<len(parcours):
                liens.append(a(q,LECON['chemin'](m,parcours[i+1]),'Chapitre suivant'))
            style_lecon=f'<link rel="stylesheet" href="{escape(url(q,"fiches-lecons.css?v=2"))}">'
            nav_lecon='<nav class="lc-nav" aria-label="Navigation des leçons">'+''.join(liens)+'</nav>'
            titre_scope='Épreuves et exemples de référence : ' if m in MATIERES_PARTAGEES else 'Parcours : '
            scope=('<p class="lc-portee">'+titre_scope+escape(' · '.join(label(s) for s in f['series']))+'</p>') if f.get('series') else ''
            write(q,page(q,f['titre'],f'Leçon de révision · {txt}',
                         style_lecon+nav_lecon+scope+LECON['corps'](q,f,url)))
        for i,f in enumerate(fiches.get(m,[]),1):
            q=f'fiches/revision/{m}/fiche-{i}.html'
            points=''.join(f'<li>{escape(x)}</li>' for x in f['points'])
            source=f'<p class="rev-note">{a(q,f["source"],f.get("source_label","Source"))}</p>' if f.get('source') else ''
            encadre=(f'<aside class="lc-discipline" style="margin:1.2rem 0;padding:.5rem .8rem;border:1px solid currentColor;border-radius:.5rem;display:inline-block">Discipline : <b>{escape(f["discipline"])}</b></aside>') if f.get('discipline') else ''
            article=f'<article class="ch rev-sheet"><h2>L’essentiel</h2><ul class="rev-list">{points}</ul><h2>À vous de jouer</h2><p>{escape(f["exercice"])}</p><details><summary>Voir le corrigé de l’exercice</summary><p>{escape(f["reponse"])}</p></details>{source}{encadre}</article>'
            if m in ('latin','grec') and i==1:
                destination=f'exercices/{m}-theme-01.html'
                article += '<p>'+a(q,destination,'S’entraîner : 5 exercices corrigés')+'</p>'
            back=f'<p><a class="back" href="./">← Fiches de {escape(txt)}</a></p><p class="rev-note">Fiche de travail non officielle.</p>'
            write(q,page(q,f['titre'],f'Fiche de révision · {txt}',style+back+article))
    if pages:
        write(hub,page(hub,'Fiches de révision du Bac','Repères et exercices corrigés par matière',
                       ressources(hub,url)+style+'<p><a class="back" href="../../">← Accueil des annales</a></p>'+grille(''.join(pages))))
    return sorted(set(m for m in matieres if m not in VIRTUELS)-set(fiches))
