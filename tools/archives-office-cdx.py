"""Intègre les fac-similés vérifiés des captures de l'Office du Bac.

Pas d'association par année, groupe ou code seul : le registre nomme le
support ancien précis lorsqu'une promotion remplace une transcription.
Les documents nouveaux restent distincts des LV et sessions déjà publiées.
"""
from pathlib import Path
import hashlib
import json

def appliquer(records, regles):
    retraits = {}
    for r in regles:
        p=Path(r['pdf'])
        assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r['pdf']
        old=r.get('old')
        note=' · '.join(x for x in (r.get('lv'),r.get('session'),f"Séries : {r['printed']}",f"PDF officiel archivé · code {r['code']}") if x)
        series=list(r['series'])
        if r['matiere']=='francais' and r['code']=='16 G 01 BIS A 01':
            # Les séries techniques S4/S5 sont parfois séparées, parfois combinées.
            series += [s for s in ('s4','s5') if (s,'francais') in records and s not in series]
        for serie in series:
            epreuves=records.setdefault((serie,r['matiere']),[])
            candidats=[e for e in epreuves if (e.get('y'),e.get('g'))==(r['annee'],r['groupe']) and (
                e.get('s')==r['pdf'] or (old and (e.get('s')==old or (r.get('old_in_docs') and any(d.get('href')==old for d in e.get('documents',()))))))]
            assert len(candidats)<=1,(serie,r['pdf'],candidats)
            if candidats:
                e=candidats[0]
                assert e.get('s') in (None,old,r['pdf']),(serie,e)
                # Une ancienne carte sans sujet peut porter un résumé utile ;
                # son corrigé ou ses références complémentaires restent attachés.
                for k in ('sujet_extrait','sujet_distant','sujet_pdf_rapatrie','sujet_transcription_retiree','source_web_recue','seul','sp'):
                    e.pop(k,None)
                if not e.get('c'):
                    e.pop('aide',None)
                if e.get('documents'):
                    e['documents']=[d for d in e['documents'] if d.get('href') not in (old,r.get('correction'),r['pdf'])]
                    if not e['documents']:e.pop('documents')
            else:
                e=dict(y=r['annee'],g=r['groupe'])
                epreuves.append(e)
            e.update(s=r['pdf'],code=r['code'],series_note=note)
            if r.get('session'):
                e['edition']=r['session']
            officielle=r.get('corrige_officiel')
            if officielle:
                cp=Path(officielle['pdf'])
                assert cp.is_file() and hashlib.sha256(cp.read_bytes()).hexdigest()==officielle['sha256'],cp
                # Le barème officiel exact est conservé tel quel ; une notice
                # explicite les éventuelles omissions sans modifier le PDF.
                assert e.get('c') in (None,officielle['pdf']), (serie,e)
                e['c']=officielle['pdf']
                e.pop('cn',None)
                if officielle.get('notice'):
                    e['aide']=officielle['notice']
            corr=r.get('correction')
            if corr:
                assert Path(corr).is_file(),corr
                if not e.get('cl'):e['cl']=corr
                elif e['cl']!=corr:
                    doc=dict(href=corr,label='Autre corrigé rédigé non officiel de la même épreuve')
                    if doc not in e.setdefault('documents',[]):e['documents'].append(doc)
            epreuves.sort(key=lambda x:(-x['y'],x['g'],x.get('code',''),x.get('s','')))
        if r.get('redirect'):
            assert old and Path(old).is_file() and old.endswith('.html'),r
            # Le fichier source reste dans Git. À la publication seulement,
            # la transcription remplacée redirige vers le fac-similé intact.
            assert old not in retraits or retraits[old]==r['pdf'],old
            retraits[old]=r['pdf']
    # Aucun parcours restant ne doit pointer vers une transcription retirée.
    for epreuves in records.values():
        for e in epreuves:
            assert e.get('s') not in retraits,e
            if 'documents' in e:
                e['documents']=[d for d in e['documents'] if d.get('href') not in retraits]
    return retraits

def charger():
    return json.loads(Path('tools/archives-office-cdx.json').read_text(encoding='utf-8'))
