#!/usr/bin/env python3
"""Construit les deux vues sur le même inventaire. À exécuter depuis n'importe quel dossier."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
from html import escape
from pathlib import Path
import json
import os
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
SER = dict(s1='S1', s2='S2', l1="L’1", l2='L2', la='LA', lar='L-AR',
           **{'s1a-s2a':'S1A–S2A', 's4-s5':'S4–S5', 't1-t2':'T1–T2'})
MAT = dict(maths='Mathématiques', physique='Sciences physiques', svt='SVT',
           anglais='Anglais', francais='Français', histoire='Histoire', philosophie='Philosophie',
           allemand='Allemand', arabe='Arabe', espagnol='Espagnol', italien='Italien',
           portugais='Portugais', russe='Russe', grec='Grec', latin='Latin', economie='Économie',
           civilisation='Civilisation', **{'histoire-geographie':'Histoire-géographie',
           'litterature-arabe':'Littérature arabe', 'etudes-islamiques':'Études islamiques'})
GROUP = {1:'1er groupe', 2:'2e groupe', 3:'Remplacement – 1er groupe', 4:'Remplacement – 2e groupe', 0:'Groupe non indiqué'}
DOC = re.compile(r'(20\d{2})G[A-Z]{1,5}\d{2}(?:[NR][AB]|[AB][NR])\d{4}')
decoder = json.JSONDecoder()

def read(p): return Path(p).read_text(encoding='utf-8')
def write(p, s):
    p = Path(p)
    if not p.exists() or read(p) != s:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(s, encoding='utf-8')

def parts(s, name):
    m = re.search(r'\bvar '+name+r'\s*=\s*', s)
    if not m: return None
    value, end = decoder.raw_decode(s[m.end():])
    return m.end(), m.end()+end, value

def local(page, url):
    if not url: return None
    u = urlsplit(url)
    if u.scheme or u.netloc: return None
    p = Path(os.path.normpath(Path(page).parent / unquote(u.path)))
    if p.is_dir(): p /= 'index.html'
    return p.as_posix() if p.is_file() else None

def groups(p, codes):
    if len(codes) == 1:
        flags = set(codes[0][-6:-4]); return (2 if 'B' in flags else 1) + (2 if 'R' in flags else 0)
    n = Path(p).stem.lower()
    if 'rempl' in n or re.search(r'\bg3', n) or re.search(r'_g3', n): return 3
    if re.search(r'[_-]g2', n): return 2
    if re.search(r'[_-]g1', n): return 1
    return 0

def inspect(p):
    raw = Path(p).read_bytes()
    assert raw.startswith(b'%PDF'), p
    codes = []
    if re.search(r'202[3-9]', Path(p).name):
        res = subprocess.run(['pdftotext','-l','6',p,'-'], capture_output=True, check=True)
        t = re.sub(r'\s+', '', res.stdout.decode('utf-8', 'replace')).upper()
        codes = sorted({re.sub(r'([AB])([NR])(\d{4})$', r'\2\1\3', m[0]) for m in DOC.finditer(t)})
    return p, hashlib.sha256(raw).hexdigest(), codes

def label(s): return SER.get(s, s.upper())
def matlabel(m): return MAT.get(m, m.replace('-', ' ').capitalize())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--restaurer-depuis', help='Version saine des gabarits, pour une réparation unique')
    args = ap.parse_args()
    # Les anciennes données ne servent que d’indices (vignettes, notes, corrigés rédigés).
    config = {}
    hints = defaultdict(dict)
    weak = {}
    non_official = set()
    legacy_written = set()
    for page in sorted(Path('.').glob('**/index.html')):
        h = read(page)
        if args.restaurer_depuis:
            if 'var DATA=' in h or 'DATA[SER]' in h:
                old = subprocess.run(['git','show',f'{args.restaurer_depuis}:{page}'], capture_output=True, check=True)
                h = old.stdout.decode()
        if 'var DATA=' not in h:
            assert 'DATA[SER]' not in h, f'Gabarit sans données : {page}'
            continue
        a,b,d = parts(h,'DATA')
        series, mat = ('lar',page.parts[-2]) if page.parts[:2] == ('la','l-ar') else page.parts[:2]
        key = series if series in d else next(iter(d))
        config[page] = (h,a,b,series,mat)
        groups_to_restore=[(series,e) for e in d[key]]
        if series in ('s1','s2') and all(k in d for k in ('s1','s2')):
            other='s1' if series=='s2' else 's2'
            groups_to_restore.extend((other,e) for e in d[other])
        for restored_series,e in groups_to_restore:
            s = local(page,e.get('s')); c = local(page,e.get('c')); cl = local(page,e.get('cl'))
            if cl:
                frag = urlsplit(e['cl']).fragment
                if not frag or re.search(r'\bid=["\']'+re.escape(frag)+r'["\']',read(cl)):
                    link=cl+('#'+frag if frag else '')
                    if s: hints[(restored_series,mat,s)]['cl'] = link
                    if e.get('y',0)>=2006: legacy_written.add((restored_series,mat,e['y'],e.get('g',0),link))
                    if cl.endswith('.pdf'): non_official.add(cl)
            if not s: continue
            if c: weak[(restored_series,mat,s)] = c
            for k in ('sp','cp','cn','n'):
                if k in e: hints[(restored_series,mat,s)][k] = e[k]

    paths = []
    dims = {}
    for p in sorted(Path('.').rglob('*.pdf')):
        if p.parts[0] in ('technique','techniques') and len(p.parts)>=4:
            s,m = p.parts[1:3]
            m = m if m in MAT else m.replace('_','-')
        elif p.parts[0] in ('technique','techniques') and len(p.parts)==3:
            s = p.parts[1]; m = re.sub(r'^(?:19|20)\d{2}_|_(?:remplacement_)?(?:sujet|corrige)$','',p.stem).replace('_','-')
        elif p.parts[0] in MAT and len(p.parts)>=3:
            m,s = p.parts[:2]
        else: continue
        s = {'s4s5':'s4-s5','t1t2':'t1-t2'}.get(s,s)
        y = re.search(r'(?:19|20)\d{2}',p.name)
        if not y or int(y[0]) < 2006: continue
        pp = str(p); paths.append(pp); dims[pp] = (s,m,int(y[0]),'c' if 'corrige' in p.name else 's')
    with ThreadPoolExecutor(10) as pool:
        meta = {p:(sha,cs) for p,sha,cs in pool.map(inspect,paths)}
    canonical = {}
    for p in sorted(paths, key=lambda p:(not bool(re.search(r'\d{4}_g[123][ab]?_(?:sujet|corrige)\.pdf$',p)),p)):
        canonical.setdefault((meta[p][0],dims[p][3]),p)
    def canon(p): return canonical[(meta[p][0],dims[p][3])]
    non_official = {canon(p) for p in non_official if p in meta}
    def year(p):
        ys = {int(c[:4]) for c in meta[p][1]}
        return next(iter(ys)) if len(ys)==1 else dims[p][2]
    corr = defaultdict(list)
    for p in paths:
        if dims[p][3]=='c':
            for c in meta[p][1]: corr[c].append(p)
    records = defaultdict(list)
    seen = set(); paired = set(); mismatches = set(); exact = set()
    for p in paths:
        s,m,_,kind = dims[p]
        if kind!='s' or (s,m,canon(p)) in seen: continue
        seen.add((s,m,canon(p)))
        y=year(p); cs=meta[p][1]; g=groups(p,cs)
        h=hints.get((s,m,p),{}).copy()
        if not h:
            h=next((hi.copy() for (a,b,other),hi in hints.items() if (s,m)==(a,b) and other in meta and canon(other)==canon(p)),{})
        near = re.sub(r'sujet','corrige',p,count=1)
        previous = weak.get((s,m,p))
        e={'y':y,'g':g,'s':canon(p)}
        if len(cs)==1: e['code']=cs[0]
        candidates = {q for code in cs for q in corr[code] if dims[q][1]==m}
        if candidates:
            # Préférer le fichier voisin, puis les corrections de la même série/matière.
            cp = min(candidates,key=lambda q:(q not in (near,previous),dims[q][:2]!=(s,m),len(meta[q][1])!=1,'samabac' not in q,q))
            e['c']=canon(cp); exact.add((e['s'],e['c']))
        else:
            for q in dict.fromkeys((previous,near)):
                if q not in meta or dims[q][3]!='c' or dims[q][1]!=m or year(q)!=y: continue
                if (cs and meta[q][1]) or (meta[q][1] and groups(q,meta[q][1])!=g):
                    mismatches.add((p,q)); continue
                # Liens historiques sans deux codes lisibles : ne pas inventer de nouvel appariement récent.
                if q==previous or y<=2022:
                    e['c']=canon(q); e['cn']=True if y>=2023 else h.get('cn',False); break
        if near in meta and cs and meta[near][1] and set(cs).isdisjoint(meta[near][1]):
            mismatches.add((p,near))
        if 'c' in e:
            paired.add((s,m,e['c']))
            if h.get('cn') and not candidates: e['cn']=True
            if e['c'] in non_official: e['cn']=True
        if h.get('cl'): e['cl']=h['cl']
        if e.get('cl') in meta:
            e['cl']=canon(e['cl']); paired.add((s,m,e['cl']))
            if e.get('c')==e['cl']: e.pop('c'); e.pop('cn',None)
        # Les notes anciennes peuvent affirmer qu’un corrigé maintenant rétabli est absent.
        n=h.get('n','')
        if n and not re.search(r'corrig|aucun|disponible|relecture|<',n,re.I): e['n']=n
        records[s,m].append(e)

    active_written={(s,m,e['cl']) for (s,m),entries in records.items() for e in entries if e.get('cl')}
    for s,m,y,g,p in sorted(legacy_written):
        link=canon(p) if p in meta else p
        if (s,m,link) in active_written: continue
        active_written.add((s,m,link)); paired.add((s,m,link))
        records[s,m].append({'y':y,'g':g if g in GROUP else 0,'cl':link,'seul':True})

    for p in paths:
        s,m,_,kind=dims[p]
        if kind!='c' or (s,m,canon(p)) in paired or (s,m,canon(p)) in seen: continue
        seen.add((s,m,canon(p)))
        cs=meta[p][1]
        e={'y':year(p),'g':groups(p,cs),'c':canon(p),'seul':True}
        if canon(p) in non_official: e['cn']=True
        if len(cs)==1: e['code']=cs[0]
        records[s,m].append(e)

    # Les scans de mathématiques restent accessibles, y compris l’archive avant 2006.
    viewer=read('sujets.html')
    scans=defaultdict(list)
    for series,names in [('s1',['YEARS_S1_1','YEARS_S1_2','YEARS_S1_3']),('s2',['YEARS','YEARS2','YEARS3'])]:
        for g,name in enumerate(names,1):
            for e in parts(viewer,name)[2]:
                y=e['y']; folder=Path(('sujets/s1/' if series=='s1' else 'sujets/')+({1:'g1/' if series=='s1' else '',2:'g2/',3:'rempl/'}[g])+str(y))
                n={k:e.get(k,0) if all((folder/f'{k}{i}.jpg').is_file() for i in range(1,e.get(k,0)+1)) else 0 for k in ('s','c')}
                if n['s']:
                    scans[series,'maths'].append({'y':y,'g':g,'scan':f'sujets.html?ser={series}&g={g}&y={y}','scan_c':bool(n['c'])})
    for entries in records.values(): entries.sort(key=lambda e:(-e['y'],e['g'],e.get('code',''),e.get('s',''),e.get('c','')))
    def url(page,target):
        u=urlsplit(target); p=quote(os.path.relpath(u.path,Path(page).parent),safe='/')
        return p+('?' + u.query if u.query else '')+('#'+u.fragment if u.fragment else '')

    for p,(h,a,b,s,m) in config.items():
        entries=records.get((s,m),[])
        if m=='histoire-geographie': entries=sorted(entries+records.get((s,'histoire'),[]),key=lambda e:(-e['y'],e['g']))
        data=[{k:(url(p,v) if k in ('s','c','cl') else v) for k,v in e.items()} for e in entries]
        h=h[:a]+json.dumps({s:data},ensure_ascii=False).replace('</','<\\/')+h[b:]
        h=re.sub(r'var SER\s*=.*?;', 'var SER='+json.dumps(s)+';', h,count=1)
        h=re.sub(r'var G\s*=.*?;', 'var G=(+(new URLSearchParams(location.search)).get("g"))||((DATA[SER].find(function(e){return e.g===1})||DATA[SER][0]||{g:1}).g);',h,count=1)
        ttl=f'Annales du Bac {label(s)} – {matlabel(m)}'
        h=re.sub(r'<title>.*?</title>',f'<title>{escape(ttl)}</title>',h,count=1,flags=re.S)
        h=re.sub(r'(<h1 id="htitle">).*?(</h1>)',lambda q:q[1]+escape(ttl)+q[2],h,count=1,flags=re.S)
        h=re.sub(r'(<p id="hsub">).*?(</p>)',lambda q:q[1]+'Baccalauréat du Sénégal · sujets et corrigés par groupe'+q[2],h,count=1,flags=re.S)
        responsive='''<style id="annales-reflow">
.tabs,.pt-tabs{flex-wrap:wrap}.tabs .tab,.pt-tabs .pt-tab{flex:1 1 145px;min-width:0;overflow-wrap:anywhere}
.grid .yr{min-width:0;overflow-wrap:anywhere}.b{overflow-wrap:anywhere}
@media(prefers-color-scheme:dark){header,.tab.on,button.b{color:#101c31}}
</style>'''
        if 'id="annales-reflow"' not in h:
            h=h.replace('</head>',responsive+'\n</head>',1)
        if '// Annales : interface commune' in h:
            a0=h.index('// Annales : interface commune'); b0=h.index('</script>',a0)
            h=h[:a0]+interface(h[a0:b0])+h[b0:]
        else:
            a0=h.index('function L()'); b0=h.index('</script>',a0)
            h=h[:a0]+interface(h[a0:b0])+h[b0:]
        if 'id="pt-ann"' in h:
            h=re.sub(r"^  h\+='<div class=\"secs\"'?.*?\[\[\"ann\",\"📄 Annales du Bac\"\]\]\.map.*?\n",'',h,flags=re.M)
        write(p,h)

    css=re.search(r'<style>(.*?)</style>',read('annees/index.html'),re.S)[1]
    extra_css='\n.ch{min-width:0;overflow-wrap:anywhere}.ch h2{font-size:1.02rem;margin:.15rem 0 .65rem}.row a{display:inline-block;padding:3px 0}'
    if extra_css not in css: css += extra_css
    year_index=defaultdict(list)
    panel={}
    def cards(page,buckets, annual=False):
        out=[]
        for s,m in sorted(buckets,key=lambda x:(list(SER).index(x[0]) if x[0] in SER else len(SER),x[0],x[1]!='maths',matlabel(x[1]))):
            if not buckets[s,m]: continue
            rows=[]
            for e in buckets[s,m]:
                links=[]
                if e.get('scan'): links.append(('Scans : sujet'+(' et corrigé' if e['scan_c'] else ''),e['scan']))
                if e.get('s'): links.append(('Sujet PDF',e['s']))
                if e.get('c'):
                    lbl='Corrigé PDF' if e.get('s') else 'Corrigé PDF (sujet non associé)'
                    if e.get('cn'): lbl+=' — statut non vérifié'
                    links.append((lbl,e['c']))
                if e.get('cl'): links.append(('Corrigé rédigé (non officiel)',e['cl']))
                title=(str(e['y'])+' · ' if not annual else '')+GROUP[e['g']]+(' · '+e['code'] if e.get('code') else '')
                rows.append('<p class="row">'+escape(title)+'<br>'+ ' · '.join(f'<a href="{escape(url(page,t))}">{escape(l)}</a>' for l,t in links)+'</p>')
            ttl=matlabel(m)+(f' · {label(s)}' if annual else '')
            ident='' if annual else f' id="{escape(m)}"'
            out.append(f'<section class="ch"{ident}><h2>{escape(ttl)}</h2>'+''.join(rows)+'</section>')
        return '<div class="grid">'+''.join(out)+'</div>'

    for k in set(records)|set(scans):
        both=sorted(records.get(k,[])+scans.get(k,[]),key=lambda e:(-e['y'],e['g'],e.get('code','')))
        for e in both: year_index[e['y']].append((k,e))
        panel.setdefault(k[0],{})[k]=both
    def page(p,title,desc,body):
        depth=len(Path(p).parent.parts); root='../'*depth
        return f'''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><link rel="icon" href="{root}icon-192.png"><style>{css}</style><body><header><h1>{escape(title)}</h1><p>{escape(desc)}</p></header><main>{body}</main><script>if("serviceWorker" in navigator)navigator.serviceWorker.register("{root}sw.js").catch(function(){{}});</script></body></html>\n'''
    ycards=[]
    for y,entries in sorted(year_index.items(),reverse=True):
        p=f'annees/{y}/index.html'; buckets=defaultdict(list); unique=set()
        for k,e in entries:
            buckets[k].append(e)
            unique.update(e[f] for f in ('s','c','cl') if e.get(f))
            if e.get('scan'): unique.update(e['scan']+'#'+k for k in (('s','c') if e['scan_c'] else ('s',)))
        count=len(unique)
        ycards.append((y,count))
        desc=f'{count} document'+('s' if count!=1 else '')+' · sujets et corrigés classés par série et matière'
        write(p,page(p,f'Bac {y} — toutes les matières',desc,'<p><a class="back" href="../">← Index par année</a> · <a class="back" href="../../">Accueil</a></p>'+cards(p,buckets,True)))
    for s,buckets in panel.items():
        p=f'annales-par-serie/{s}/index.html'; back=f'../../{s}/'
        if not Path(f'{s}/index.html').exists(): back='../../techniques/'
        write(p,page(p,f'Annales du Bac – {label(s)}','Sujets et corrigés par matière, du plus récent au plus ancien.',f'<p><a class="back" href="{back}">← Retour aux matières</a> · <a class="back" href="../../annees/">Index par année</a></p>'+cards(p,buckets)))

    for p in [Path(f'{s}/index.html') for s in panel]+list(Path('techniques').glob('*/index.html')):
        if not p.is_file(): continue
        s=p.parent.name
        if s not in panel: continue
        h=read(p); href=url(p,f'annales-par-serie/{s}/index.html')
        c=f'<p class="annales-catalogue"><a href="{href}">Tous les sujets et corrigés de la série</a></p>'
        if 'class="annales-catalogue"' not in h:
            h=re.sub(r'<main(?:\s[^>]*)?>',lambda m:m[0]+c,h,count=1)
        for m in (k[1] for k in panel[s]):
            if not (p.parent/m/'index.html').is_file():
                h=h.replace(f'href="{m}/"',f'href="{href}#{m}"')
        if s=='s3': h=h.replace('href="technique/"',f'href="{href}"')
        if p.parts[0]=='techniques': h=h.replace('href="../technique/','href="../../technique/')
        write(p,h)
    for p,s,m in [(Path(f'{s}/maths/index.html'),s,'maths') for s in ('s1','s2')]+[(Path('l2/philosophie/index.html'),'l2','philosophie')]:
        h=read(p)
        c=f'<details class="annales-catalogue" style="margin:1rem 0"><summary>Sujets et corrigés PDF</summary>{cards(p,{(s,m):records.get((s,m),[])})}</details>'
        if s in ('s1','s2'):
            # Le bloc est inséré dans l’onglet Annales, au-dessus de la visionneuse existante.
            h=re.sub(r'  h\+="<section class=\\"annales-catalogue[^\n]*\n','',h,count=1)
            h=re.sub(r'  // Début catalogue PDF\n.*?  // Fin catalogue PDF\n','',h,count=1,flags=re.S)
            h=re.sub(r"(  h\+='\s*<iframe id=\"annf\")",lambda q:'  // Début catalogue PDF\n  h+='+json.dumps(c,ensure_ascii=False)+';\n  // Fin catalogue PDF\n'+q[1],h,count=1)
        else:
            h=re.sub(r'<section class="annales-catalogue".*?</div></section>','',h,count=1,flags=re.S)
            h=re.sub(r'<!-- Début catalogue PDF -->.*?<!-- Fin catalogue PDF -->','',h,count=1,flags=re.S)
            h=h.replace('</main>','<!-- Début catalogue PDF -->'+c+'<!-- Fin catalogue PDF --></main>',1)
        write(p,h)
    for p,prefix in [('index.html','annees/'),('annees/index.html','')]:
        grid='<div class="ygrid2">'+''.join(f'<a href="{prefix}{y}/">{y}<small>{n} doc'+('s' if n!=1 else '')+'</small></a>' for y,n in ycards)+'</div>'
        h=re.sub(r'<div class="ygrid2">.*?</div>',lambda _:grid,read(p),count=1,flags=re.S)
        write(p,h)
    print(f'{len(config)} pages matière ; {len(panel)} séries ; {len(year_index)} années ; {len(paths)} PDF ; {len(exact)} couples exacts ; {len(mismatches)} couples homonymes écartés')


def interface(old):
    # Conserver fiches/exercices et leurs contenus ; remplacer seulement le rendu des annales.
    if '// Onglets pédagogiques conservés' in old:
        start=old.index('// Onglets pédagogiques conservés')+len('// Onglets pédagogiques conservés\n')
        tabs=old[start:old.index('// Fin des onglets pédagogiques',start)]
    else:
        start=old.index("  var h='<a class=\"back\""); end=old.index('  var groups=',start)
        tabs=old[start:end]
    return '''// Annales : interface commune
function L(){return DATA[SER].filter(function(e){return e.g===G});}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]});}
var GROUPS={0:"Groupe non indiqué",1:"1er groupe",2:"2e groupe",3:"Remplacement – 1er groupe",4:"Remplacement – 2e groupe"};
function home(){
// Onglets pédagogiques conservés
'''+tabs+'''// Fin des onglets pédagogiques
  var groups=[1,2,3,4,0].filter(function(g){return DATA[SER].some(function(e){return e.g===g})});
  h+='<div class="tabs">'+groups.map(function(g){return '<button class="tab'+(G===g?' on':'')+'" data-g="'+g+'">'+GROUPS[g]+'</button>'}).join('')+'</div>';
  var entries=L();
  if(!entries.length)h+='<p class="note">Aucun document pour ce groupe.</p>';
  h+='<div class="grid">'+entries.map(function(e,i){
    var status=e.s?(e.c?'Sujet + corrigé':(e.cl?'Sujet + corrigé rédigé':'Sujet seul')):(e.c?'Corrigé seul':'Corrigé rédigé (non officiel)');
    if(e.cn)status+=' (statut non vérifié)';
    return '<button class="yr" data-i="'+i+'"><b>'+e.y+'</b><small>'+status+(e.code?'<br>'+esc(e.code):'')+'</small></button>';
  }).join('')+'</div>';
  app.innerHTML=h;
  app.querySelectorAll('button.yr').forEach(function(b){b.onclick=function(){show(entries[+b.dataset.i])}});
  app.querySelectorAll('button.tab').forEach(function(b){b.onclick=function(){G=+b.dataset.g;home()}});
  bindSec();
}
function bindSec(){app.querySelectorAll('button.sec').forEach(function(b){b.onclick=function(){SEC=b.dataset.s;home()}});}
function show(e){
  var h='<button class="back" id="bk">← Toutes les années</button><h2>'+esc(document.getElementById('htitle').textContent.replace('Annales du Bac ','Bac '))+' · '+e.y+'</h2><p>'+GROUPS[e.g]+(e.code?' · '+esc(e.code):'')+'</p>';
  if(e.n)h+='<p class="note">'+esc(e.n)+'</p>';
  if(e.s)h+='<p><a class="b" href="'+esc(e.s)+'">Ouvrir le sujet (PDF)</a></p>';
  if(e.seul)h+='<p class="note">Ce corrigé est conservé à part : aucun sujet ne lui est associé ici.</p>';
  if(e.cn)h+='<p class="warn">Le statut officiel de ce corrigé n’est pas confirmé.</p>';
  if(e.c)h+='<button class="b" id="go" aria-expanded="false" aria-controls="corr">Je veux voir la correction</button><div id="corr" hidden><p><a class="b" href="'+esc(e.c)+'">Ouvrir le corrigé (PDF)</a></p></div>';
  if(e.cl)h+='<p><a href="'+esc(e.cl)+'">Voir le corrigé rédigé (NON OFFICIEL)</a></p>';
  if(!e.c&&!e.cl)h+='<p class="note">Aucun corrigé associé à ce sujet.</p>';
  app.innerHTML=h;
  document.getElementById('bk').onclick=home;
  if(e.c)document.getElementById('go').onclick=function(){var z=document.getElementById('corr');z.hidden=!z.hidden;this.setAttribute('aria-expanded',String(!z.hidden));if(!z.hidden)z.querySelector('a').focus()};
  window.scrollTo(0,0);
}
home();
'''

if __name__=='__main__': main()
