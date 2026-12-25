#!/usr/bin/env python3
"""Optimisation SANS PERTE des seuls aperçus JPEG de PDF, en copie de publication.

La source du dépôt et les originaux ne sont jamais modifiés. Par défaut : audit.
La variante retenue doit conserver exactement les pixels décodés et les métadonnées.
Usage de publication : python3 tools/optimiser-apercus-jpeg.py --root _site --apply --limit 250
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from PIL import Image

SERIES={'s1','s2','l1','l2','lar','la','s1a-s2a','s3','s4','s4s5','s5','steg','stidd','f6','t1t2'}
EXCLUDED={'sujets','sujets-lecture','college','concours','fiches','exercices','tools','.git','.github'}
KEYS=('icc_profile','exif','comment','dpi','jfif','jfif_version','jfif_unit','jfif_density','adobe','adobe_transform')

def markers(data):
    """Tous les segments APP/COM, y compris entre les scans progressifs."""
    if data[:2] != b'\xff\xd8': raise ValueError('JPEG sans SOI')
    p=2; out=[]
    while p<len(data):
        if data[p]!=255: raise ValueError('Segment JPEG invalide')
        while p<len(data) and data[p]==255:p+=1
        if p>=len(data): break
        kind=data[p];p+=1
        if kind==0xD9:break
        if kind==0x01 or 0xD0<=kind<=0xD7:continue
        n=int.from_bytes(data[p:p+2],'big')
        if n<2 or p+n>len(data):raise ValueError('Segment JPEG tronqué')
        if 0xE0<=kind<=0xEF or kind==0xFE:out.append((kind,data[p+2:p+n]))
        p+=n
        if kind==0xDA:
            # Le flux entropique échappe les FF (FF00) et peut contenir des marqueurs de reprise.
            while p<len(data):
                start=data.find(b'\xff',p)
                if start<0:raise ValueError('Flux JPEG sans fin')
                q=start+1
                while q<len(data) and data[q]==255:q+=1
                if q>=len(data):raise ValueError('Marqueur JPEG tronqué')
                if data[q]==0 or 0xD0<=data[q]<=0xD7:p=q+1;continue
                p=start;break
    return out

def guarded_text(root):
    """Exclure les chemins nommés dans les registres/scripts à empreintes."""
    out=[]
    for p in (root/'tools').rglob('*'):
        if p.suffix not in ('.json','.py') or p.is_symlink():continue
        try:text=p.read_text(encoding='utf-8')
        except (OSError,UnicodeError):continue
        if re.search(r'(?i)sha(?:256|1|_)|empreinte',text):out.append(text)
    return '\n'.join(out)

def candidates(root):
    protection=guarded_text(root); out=[]; protected=0
    for p in root.rglob('*.jpg'):
        if p.is_symlink() or not p.is_file():continue
        rel=p.relative_to(root); parts=rel.parts
        if parts[0] in EXCLUDED or not SERIES.intersection(parts[:-1]) or p.parent.name!='pages':continue
        m=re.fullmatch(r'(.+)-(\d+)\.jpg',p.name)
        if not m:continue
        pdf=p.parent.parent/(m[1]+'.pdf')
        if not pdf.is_file() or pdf.is_symlink():continue
        if any(par.is_symlink() for par in p.parents if par!=root):continue
        with pdf.open('rb') as f:
            if f.read(5)!=b'%PDF-':continue
        if rel.as_posix() in protection:
            protected+=1; continue
        out.append(p)
    out.sort(key=lambda p:(-p.stat().st_size,p.relative_to(root).as_posix()))
    return out,protected

def same_visual(src,img,meta,mark):
    if markers(src)!=mark:return False
    with Image.open(BytesIO(src)) as other:
        other.load()
        return (other.mode==img.mode and other.size==img.size and other.tobytes()==img.tobytes()
                and all(other.info.get(k)==meta.get(k) for k in KEYS))

def optimise(path,root,apply,program):
    rel=path.relative_to(root).as_posix()
    try:
        original=path.read_bytes(); mark=markers(original)
        with Image.open(BytesIO(original)) as img:
            img.load(); meta=img.info.copy(); best=original
            for options in ([],['-progressive']):
                run=subprocess.run([program,'-copy','all','-optimize',*options],input=original,
                                   stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=10,check=True)
                candidate=run.stdout
                if len(candidate)<len(best) and same_visual(candidate,img,meta,mark):best=candidate
        if apply and best!=original:
            tmp=path.with_name(path.name+'.optimisation-tmp')
            if tmp.exists():raise ValueError('Fichier temporaire déjà présent')
            try:
                tmp.write_bytes(best);tmp.replace(path)
            finally:
                if tmp.exists():tmp.unlink()
        return {'path':rel,'avant':len(original),'apres':len(best),'statut':'optimise' if best!=original else 'inchange'}
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        # Échec fermé : le fichier de publication source reste intact.
        return {'path':rel,'avant':path.stat().st_size,'apres':path.stat().st_size,'statut':'ignore','motif':str(e)[:160]}

def main():
    p=ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    p.add_argument('--apply',action='store_true');p.add_argument('--limit',type=int,default=250)
    p.add_argument('--workers',type=int,default=3);p.add_argument('--report',type=Path)
    a=p.parse_args();root=a.root.resolve();program=shutil.which('jpegtran')
    if not root.is_dir():p.error('Répertoire inconnu')
    if a.apply and root.name!='_site':p.error('Application limitée à la copie _site')
    if not 1<=a.limit<=2000 or not 1<=a.workers<=4:p.error('Limite ou nombre de workers incorrect')
    if not program:print('jpegtran absent : aperçus inchangés.');return
    paths,protected=candidates(root); chosen=paths[:a.limit]
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        rows=list(pool.map(lambda x:optimise(x,root,a.apply,program),chosen))
    total_before=sum(x['avant'] for x in rows);total_after=sum(x['apres'] for x in rows)
    statuses=defaultdict(int)
    for x in rows:statuses[x['statut']]+=1
    report={'mode':'publication' if a.apply else 'audit','candidats':len(paths),'proteges':protected,'testes':len(rows),'statuts':dict(statuses),'avant':total_before,'apres':total_after,'gain':total_before-total_after,'images':rows}
    print('APERÇUS JPEG : '+json.dumps({k:v for k,v in report.items() if k!='images'},ensure_ascii=False))
    if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
