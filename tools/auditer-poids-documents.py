#!/usr/bin/env python3
"""Inventaire en lecture seule des PDF/images du site, sans suppression.

Usage : python tools/auditer-poids-documents.py [--root SITE] [--output RAPPORT.json]
Le rapport distingue une économie BRUTE théorique des fichiers réellement migrés.
Des fichiers exactement identiques peuvent avoir des rôles et URL historiques
différents : ne pas fusionner entrées d'annales ni détruire ces anciennes adresses.
"""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
import json
import os
from pathlib import Path
import re

IMAGES={'.png','.jpg','.jpeg','.gif','.webp','.svg','.bmp','.tif','.tiff','.avif'}
EXCLUDED={'.git','.github','.agents','.codex','.aws','_site','node_modules','__pycache__'}

def content_hash(path):
    digest=sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024),b''):
            digest.update(chunk)
    return digest.hexdigest()

def kind(path):
    suffix=path.suffix.lower()
    return 'pdf' if suffix=='.pdf' else 'images' if suffix in IMAGES else None

def role(name):
    if re.search(r'(?:^|[_/\-])sujet(?:[_\.\-]|$)',name,re.I): return 'sujet'
    if re.search(r'(?:^|[_/\-])corrig[eé](?:[_\.\-]|$)',name,re.I): return 'corrigé'
    return 'autre'

def session(name):
    m=re.search(r'(?:^|/)(\d{4})_(g1b?|g2|g3|rempl)(?:_|\.|-)',name,re.I)
    return '_'.join(m.groups()) if m else None

def audit(root):
    root=root.resolve()
    totals=defaultdict(lambda:{'fichiers':0,'octets':0})
    groups=defaultdict(list)
    for directory,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=sorted(d for d in dirs if d not in EXCLUDED and not d.startswith('.') and not (Path(directory)/d).is_symlink())
        for name in sorted(files):
            if name.startswith('.'):continue
            path=Path(directory)/name
            if path.is_symlink():continue
            rel=path.relative_to(root)
            category=kind(path)
            if not category or not path.is_file():continue
            taille=path.stat().st_size
            totals[category]['fichiers']+=1
            totals[category]['octets']+=taille
            groups[(category,content_hash(path),taille)].append(rel.as_posix())
    result={}
    for category in ('pdf','images'):
        rows=[]
        for (c,digest,taille),paths in groups.items():
            if c!=category or len(paths)<2:continue
            roles=sorted({role(z) for z in paths})
            sessions=sorted({s for z in paths if (s:=session(z))})
            rows.append({'sha256':digest,'octets_exemplaire':taille,'nombre_exemplaires':len(paths),
                         'octets_redondants_theoriques':taille*(len(paths)-1),
                         'roles':roles,'sessions':sessions,'annees_multiples':len({s[:4] for s in sessions})>1,
                         'roles_mixtes':{'sujet','corrigé'}<=set(roles),'chemins_existants':paths})
        rows.sort(key=lambda x:(-x['octets_redondants_theoriques'],x['sha256']))
        result[category]={**totals[category],'groupes_identiques':len(rows),
                         'octets_redondants_theoriques':sum(x['octets_redondants_theoriques'] for x in rows),
                         'groupes':rows}
    return {'avertissement':'Inventaire uniquement. Gain brut théorique, sans suppression ni changement de lien. Vérifier les rôles, sessions, références et préservation des URL avant toute migration.',
            'ressources':result}

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--output',type=Path,help='Rapport JSON ; sinon sortie standard. Aucune modification des ressources.')
    args=parser.parse_args()
    if not args.root.is_dir():parser.error('Le répertoire du site est introuvable.')
    report=json.dumps(audit(args.root),ensure_ascii=False,indent=2)+'\n'
    if args.output:
        if args.output.suffix.lower()!='.json':parser.error('Le rapport de sortie doit avoir une extension .json.')
        if args.output.exists():parser.error('Le rapport de sortie existe déjà ; choisir un nouveau nom.')
        args.output.write_text(report,encoding='utf-8')
    else:print(report,end='')

if __name__=='__main__':main()
