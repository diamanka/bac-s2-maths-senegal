"""Raccords documentés d’après les séries imprimées sur les sujets."""
from collections import defaultdict
from pathlib import Path
import hashlib
import json

def appliquer(records, meta, canon):
    registry = json.loads(Path('tools/sujets-communs-verifies.json').read_text(encoding='utf-8'))
    fixes = registry['rectifications']
    proofs = registry['liaisons']
    for rule in proofs:
        p = rule['subject']
        assert p in meta and meta[p][0] == rule['sha256'], (p, 'version du sujet modifiée')
        if rule.get('empreinte_corrige'):
            c=rule['correction']['c']
            if c in meta: actual=meta[c][0]
            else:
                assert Path(c).parts[:2]==('corrections','pdf') and Path(c).is_file(),c
                actual=hashlib.sha256(Path(c).read_bytes()).hexdigest()
            assert actual==rule['empreinte_corrige'], (c, 'version du corrigé modifiée')
        if (combine := rule.get('corrige_seul_combine')):
            h=combine['href']
            assert h in meta and meta[h][0]==combine['sha256'], (h, 'version du recueil modifiée')
    for p, fix in fixes.items():
        assert p in meta and meta[p][0] == fix['sha256'], (p, 'version du sujet modifiée')
    def key(e):
        p = e.get('s')
        return canon(p) if p in meta else p
    allowed = ('c','cl','aide','cn','documents')
    compact = {'s1a-s2a': {'S1A','S2A'},'s4-s5': {'S4','S5'},'t1-t2': {'T1','T2'},
               'l1': {'L1A','L1B',"L'1"}}
    def merge_same(a,b):
        for k in ('c','cl','aide','cn','code','documents','edition','series_note'):
            if k in b and (k not in a or not a[k]):
                # Garder le statut et le libellé du PDF auquel ils appartiennent.
                if k in ('aide','cn') and b.get('c')!=a.get('c'):continue
                a[k]=b[k]
    # Corriger les associations explicitement contrôlées avant de partager un sujet.
    def rectify(e,p,fix):
        if 'groupe' in fix:e['g']=fix['groupe']
        if fix.get('sans_pdf') and e.get('c') in (
                'maths/l1/2023_g1_corrige.pdf','maths/la/2023_g1_corrige.pdf'):
            for k in ('c','cn','aide'):e.pop(k,None)
        if fix.get('cl_non') and e.get('cl') in (
                'maths/l1/2023_g1_corrige.pdf','maths/la/2023_g1_corrige.pdf'):
            e.pop('cl',None)
        if fix.get('retirer_cl') and e.get('cl')==fix['retirer_cl']:e.pop('cl')
        if 'cl' in fix:e['cl']=fix['cl']
        if e.get('c') and e['c'] in fix.get('corriges_complementaires',()):
            docs=e.setdefault('documents',[])
            if not any(d['href']==e['c'] for d in docs):
                docs.append(dict(href=e['c'],label='Autre corrigé (site tiers)'))
            for k in ('c','cn','aide'):e.pop(k,None)
        if 'c' in fix and (not e.get('c') or e.get('c') in fix.get('remplacer_pdf',())):
            for k in ('cn','aide'):e.pop(k,None)
            e['c']=fix['c']
            if 'aide' in fix:e['aide']=fix['aide']
    for (s,m),entries in records.items():
        for e in entries[:]:
            p=key(e)
            if p not in fixes:continue
            fix=fixes[p]
            if [s,m] in fix.get('retirer_des_sections',()):
                entries.remove(e)
                continue
            rectify(e,p,fix)
    # L’histoire-géographie peut apparaître sous deux noms hérités. Un même
    # fichier, à année/groupe identiques, ne doit produire qu’une fiche.
    history = 'histoire-geographie'
    for series in sorted({s for s,m in records if m in ('histoire',history)}):
        recent = records[series,history]
        legacy = records[series,'histoire']
        index = {}
        for e in recent[:]:
            if not e.get('s'):continue
            k=(e['y'],e['g'],key(e))
            if k in index: merge_same(index[k],e);recent.remove(e)
            else: index[k]=e
        for e in legacy[:]:
            if not e.get('s'):continue
            k=(e['y'],e['g'],key(e))
            if k in index: merge_same(index[k],e)
            else: index[k]=e;recent.append(e)
            legacy.remove(e)
    indexed = defaultdict(list)
    for (s,m),entries in records.items():
        for e in entries:
            if e.get('s'):indexed[s,m,key(e),e['y'],e['g']].append(e)
    for rule in proofs:
        p,m,y,g = rule['subject'],rule['matter'],rule['year'],rule['group']
        for s in rule['series']:
            entries=records[s,m]
            token=(s,m,key({'s':p}),y,g)
            same=indexed[token]
            if same:
                keep=same[0]
                for duplicate in same[1:]:
                    merge_same(keep,duplicate)
                    entries.remove(duplicate)
                indexed[token]=[keep]
            else:
                keep={'y':y,'g':g,'s':p}
                cs=meta[p][1]
                if len(cs)==1:keep['code']=cs[0]
                entries.append(keep)
                indexed[token]=[keep]
            if (code := rule.get('code')):
                assert keep.get('code') in (None,code), (s,p)
                keep['code']=code
            if (t := rule.get('transcription_equivalente')) and s in t['series']:
                q=Path(t['sujet'])
                body=q.read_text(encoding='utf-8').partition('<body>')[2]
                assert hashlib.sha256(body.encode('utf-8')).hexdigest()==t['empreinte_corps'], q
                clones=[e for e in entries if e.get('s')==t['sujet'] and (e['y'],e['g'])==(y,g)]
                assert len(clones)<=1, (s,q)
                for clone in clones:
                    assert not any(clone.get(k) for k in ('c','cl','scan','documents','alternatives')), (s,q)
                    entries.remove(clone)
                lien=dict(href=t['sujet'],label='Autre lecture : transcription non officielle (HTML)')
                if lien not in keep.setdefault('documents',[]):keep['documents'].append(lien)
            for doc in rule.get('complements',()):
                if doc not in keep.setdefault('documents',[]):keep['documents'].append(doc)
            if s in compact:
                printed=[x for x in rule['printed'] if x in compact[s]]
                if printed and set(printed)!=compact[s] and printed!=['L1']:
                    keep['series_note']='Séries : '+', '.join(printed)
            fix=fixes.get(p)
            if fix:rectify(keep,p,fix)
            # Une correction existante peut être spécifique à la série ; ne pas
            # l’écraser par un lien trouvé ailleurs sauf rectification documentée.
            docs=rule.get('correction',{})
            for k in allowed:
                if k not in docs or keep.get(k):continue
                if k in ('aide','cn') and keep.get('c')!=docs.get('c'):continue
                keep[k]=docs[k]
            # Un recueil déjà couvert par les deux extraits vérifiés reste un
            # complément, non une seconde carte de corrigé sans sujet.
            if (combine := rule.get('corrige_seul_combine')) and keep.get('c') == docs.get('c'):
                entries[:] = [e for e in entries if not (
                    e.get('seul') and e.get('code') == rule.get('code')
                    and (e['y'],e['g']) == (y,g) and e.get('c') == combine['href']
                    and not any(e.get(k) for k in ('s','cl','scan','documents','alternatives','corrige_images')))]
    # Si un corrigé a été déplacé vers le sujet exact, ne pas maintenir
    # au groupe d'origine une fiche vide qui renvoie au même document.
    deplaces = {fix['retirer_cl'] for fix in fixes.values() if fix.get('retirer_cl')}
    for entries in records.values():
        attaches = {(e['y'],e.get('cl')) for e in entries if e.get('s') and e.get('cl') in deplaces}
        entries[:] = [e for e in entries if not (
            not any(e.get(k) for k in ('s','scan','c','documents'))
            and (e['y'],e.get('cl')) in attaches)]
    for k in list(records):
        if not records[k]:del records[k]
