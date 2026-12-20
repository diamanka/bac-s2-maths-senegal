"""Reclassements vérifiés par l'en-tête et liens vers le corrigé du même sujet."""
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

def appliquer(records, meta, canon):
    configuration=json.loads(Path('tools/annales-autres-series-verifiees.json').read_text())
    def empreinte(path):
        url=urlsplit(path)
        if url.scheme:return None
        return meta[url.path][0] if url.path in meta else hashlib.sha256(Path(url.path).read_bytes()).hexdigest()
    def verifier(path,sha):
        url=urlsplit(path)
        if not url.scheme:
            assert Path(url.path).is_file(),path
            if sha and (url.path.endswith('.pdf') or url.path in meta):
                assert empreinte(path)==sha,path
            if url.fragment and url.path.endswith('.html'):
                assert f'id="{url.fragment}"' in Path(url.path).read_text(),path
    def same(p,hashes):
        return bool(p and p in meta and meta[p][0] in hashes)
    applied=0
    for r in configuration:
        paper=r['sujet']; sha=r['empreinte']
        # Un original rapatrié n'entre pas dans la détection automatique :
        # autoriser uniquement une entrée locale PDF certifiée par empreinte.
        if paper not in meta:
            chemin = Path(paper)
            assert len(chemin.parts) == 2 and chemin.parts[0] == 'documents-externes' and chemin.suffix == '.pdf', paper
            verifier(paper, sha)
        else:
            assert meta[paper][0] == sha, paper
        hashes={sha}
        for alias in r.get('alias',()):
            assert meta[alias['href']][0]==alias['empreinte'],alias['href']
            hashes.add(alias['empreinte'])
        matter=r['matiere']; series=r.get('series',()); original=r.get('groupe_initial',r.get('groupe'))
        remove=r.get('retirer_des_sections',())
        if r.get('supprimer_partout'):
            remove=list(records)
        for key in remove:
            es=records[tuple(key)]
            es[:]=[e for e in es if not same(e.get('s'),hashes)]
        if r.get('supprimer_partout'): continue
        if r.get('faux_sujet'):
            wronghashes=set()
            for item in r['faux_sujet']:
                assert meta[item['href']][0]==item['empreinte'],item['href']
                wronghashes.add(item['empreinte'])
            for key,es in records.items(): es[:]=[e for e in es if not same(e.get('s'),wronghashes)]
        for scope in series:
            es=records[scope,matter]
            def good_session(e):
                return e['y']==r['annee'] and e['g'] in (original,r['groupe'])
            candidates=[e for e in es if (e.get('s') == paper or same(e.get('s'),hashes)) and (good_session(e) or r.get('reclasser'))]
            if not candidates and not r.get('creer_si_absent') and not r.get('reclasser'):
                print('Contrôle : sujet non retrouvé dans la section',scope,matter,paper); continue
            e=candidates[0] if candidates else {'s':paper,'y':r['annee'],'g':r['groupe']}
            if not candidates: es.append(e)
            if r.get('reclasser'):
                # Ne retirer que cette épreuve (PDF exact), jamais les épreuves voisines.
                for (s,m),others in records.items():
                    if s==scope and m!=matter:
                        others[:]=[x for x in others if not same(x.get('s'),hashes)]
                e['s']=paper
            for dupe in candidates[1:]:
                for k,v in dupe.items():
                    if k not in e:e[k]=v
                es.remove(dupe)
            e['y']=r['annee']; e['g']=r['groupe']
            for k in ('code','series_note'):
                if k in r: e[k]=r[k]
            complet=r.get('sujet_complet')
            if complet:
                target=urlsplit(complet['href'])
                assert target.scheme=='https' and target.hostname and not (target.username or target.password), paper
                assert len(complet['sha256'])==64 and all(x in '0123456789abcdef' for x in complet['sha256']),paper
                assert e.get('sujet_extrait') in (None,complet['href']),paper
                e['sujet_extrait']=complet['href']
                e['sujet_distant']=True
                doc=dict(href=e['s'],label='Premier exemplaire archivé (PDF incomplet)')
                if doc not in e.setdefault('documents',[]):e['documents'].append(doc)
            for reference in r.get('documents_reference', ()):
                ref=reference['href']
                assert ref.startswith('documents-externes/') and Path(ref).suffix=='.pdf', ref
                verifier(ref,reference['empreinte'])
                d=dict(href=ref,label=reference['label'])
                if d not in e.setdefault('documents',[]):e['documents'].append(d)
            removed=r.get('retirer_corriges',())
            for key in ('c','cl'):
                if e.get(key) in removed:
                    e.pop(key)
                    if key=='c':
                        for k in ('aide','cn'):e.pop(k,None)
            for key in ('c','cl'):
                value=r.get(key)
                if not value:continue
                verifier(value,r.get('empreinte_corrige'))
                if e.get(key) and e[key]!=value and not r.get('remplacer_corriges'):
                    # Un corrigé déjà en place peut être spécifique à la série.
                    continue
                if key=='c' and e.get('c')!=value:
                    for k in ('aide','cn'):e.pop(k,None)
                e[key]=value
                if key=='c' and 'aide' in r:e['aide']=r['aide']
                if key=='c' and 'cn' in r:e['cn']=r['cn']
            partiel_html = e.get('cl') == r.get('cl') and not e.get('c')
            partiel_pdf = r.get('c') and e.get('c') == r['c'] and not e.get('cl')
            if r.get('corrige_partiel') and (partiel_html or partiel_pdf):
                e['corrige_partiel'] = True
            es[:]=[x for x in es if not (
                not (x.get('s') or x.get('scan') or x.get('documents'))
                and x['y']==e['y'] and x['g'] in (e['g'],original,0)
                and any(x.get(k) and x[k]==e.get(k) for k in ('c','cl'))
                and all(not x.get(k) or x[k]==e.get(k) for k in ('c','cl')))]
            applied+=1
    print(f'{applied} reclassements ou liens interséries contrôlés.')
