"""Promouvoir des PDF officiels déjà vérifiés, sans changer l'identité des fiches."""
from hashlib import sha256
from pathlib import Path
import re


def appliquer(records, regles, racine=Path('.')):
    """Vérifier le lot entier avant toute mutation de fiches."""
    cibles = []
    cles = set()
    for r in regles:
        assert r['type'] in ('sujet','corrige','corrige_partiel'), r
        chemin = Path(r['pdf'])
        ancien = r.get('pdf_deja_heberge') is True
        assert chemin.parts and not chemin.is_absolute() and '..' not in chemin.parts and chemin.suffix == '.pdf', chemin
        if ancien:
            assert r['type'] == 'corrige' and len(chemin.parts) == 3 and chemin.parts[0] == r['matiere'], chemin
            assert r['pdf'] != r['sujet'], chemin
        else:
            assert len(chemin.parts) >= 2 and chemin.parts[0] == 'documents-externes', chemin
        contenu = (racine / chemin).read_bytes()
        assert contenu.startswith(b'%PDF-') and sha256(contenu).hexdigest() == r['sha256'], chemin
        source = (racine / r['sujet']).read_bytes()
        assert sha256(source).hexdigest() == r['sha256_sujet'], r['sujet']
        normalize = lambda s: re.sub(r'[^A-Z0-9]', '', s.upper())
        assert r['series'] and len(set(r['series'])) == len(r['series']), r
        for serie in r['series']:
            cle = (serie, r['matiere'], r['sujet'], r['type'])
            assert cle not in cles, cle
            cles.add(cle)
            matches = [e for e in records[serie,r['matiere']] if (e.get('s'),e.get('y'),e.get('g')) == (r['sujet'],r['annee'],r['groupe'])]
            assert len(matches) == 1, (cle,matches)
            e = matches[0]
            assert normalize(e.get('code','')) == normalize(r['code']), (cle,e.get('code'))
            if r['type'] == 'sujet':
                assert r['sujet'].endswith('.html'), cle
                assert not e.get('sujet_distant') and e.get('sujet_extrait') in (None,r['pdf']), cle
            elif r['type'] == 'corrige_partiel':
                # Le correctif officiel ne couvre qu'une partie de l'épreuve :
                # ni le statut ni le corrigé principal existant ne sont modifiés.
                assert e.get('c') or e.get('cl'), cle
                assert r['pdf'] not in (e.get('s'), e.get('c')), cle
            else:
                assert not any(e.get(k) for k in ('scan_c','corrige_images','alternatives','document_en_premier')), cle
                if r.get('sha256_corrige_redige'):
                    # Un ancien corrigé rédigé peut lui-même être au format PDF.
                    ancien_corrige = Path(r['corrige_redige'])
                    assert len(ancien_corrige.parts) == 3 and (
                        ancien_corrige.parts[0] == r['matiere']
                        or ((r.get('grille_officielle') is True or r.get('canevas_pages'))
                            and ancien_corrige.parts[:2] == ('corrections', 'pdf'))
                    ), cle
                    assert not ancien_corrige.is_absolute() and '..' not in ancien_corrige.parts and ancien_corrige.suffix == '.pdf', cle
                    assert sha256((racine / ancien_corrige).read_bytes()).hexdigest() == r['sha256_corrige_redige'], cle
                    assert e.get('c') in (r['corrige_redige'], r['pdf']) and not e.get('cl'), cle
                else:
                    assert e.get('c') in (None,r['pdf']) and e.get('cl') in (r['corrige_redige'], None), cle
                    assert e.get('c') or e.get('cl') == r['corrige_redige'], cle
            cibles.append((e, r))
    for e,r in cibles:
        if r['type'] == 'sujet':
            e['sujet_extrait'] = r['pdf']
            e['sujet_pdf_rapatrie'] = True
            if aide := r.get('aide_sujet'):
                e['aide'] = aide
            if r.get('series_note'):
                e['series_note'] = r['series_note']
            if (partiel := r.get('corrige_partiel')) and e.get('cl') == partiel:
                # Ne pas laisser un badge partiel après remplacement du corrigé.
                if re.search(r'<title>[^<]*corrigé partiel', (racine / partiel).read_text(), re.IGNORECASE):
                    e['corrige_partiel'] = True
            doc = {'href':r['sujet'], 'label':'Transcription du sujet (HTML, non officielle)'}
        elif r['type'] == 'corrige_partiel':
            doc = {'href':r['pdf'], 'label':r.get('libelle', 'Corrigé officiel partiel : sujet 1 seulement (PDF)')}
        else:
            e['c'] = r['pdf']
            if r.get('pdf_deja_heberge'):
                # La même référence peut déjà apparaître parmi les compléments.
                e['documents'] = [d for d in e.get('documents', []) if d.get('href') != r['pdf']]
            pages = r.get('canevas_pages')
            e['aide'] = f'Canevas officiel (PDF, {pages})' if pages else 'Corrigé officiel (PDF)'
            if r.get('grille_officielle') is True:
                e['aide'] = 'Corrigé officiel : grille de correction (PDF)'
            if r.get('aide_corrige'):
                e['aide'] = r['aide_corrige']
            for champ in ('cl','cn','corrige_partiel'):
                e.pop(champ, None)
            libelle = ('Autre proposition de corrigé (PDF, complément)' if r.get('autre_proposition_pdf')
                       else 'Corrigé rédigé non officiel (complément)')
            # Un corrigé original peut être le premier corrigé de la fiche.
            doc = ({'href':r['corrige_redige'], 'label':r.get('libelle_corrige_conserve', libelle)}
                   if r['corrige_redige'] is not None else None)
        if doc is not None and not any(d.get('href') == doc['href'] for d in e.setdefault('documents',[])):
            e['documents'].append(doc)

def retirer_transcriptions(records, regles):
    """Retirer de la publication les transcriptions remplacées dans toutes leurs fiches."""
    cibles = {r['sujet']: r['pdf'] for r in regles if r['type'] == 'sujet' and r.get('retirer_transcription') is True}
    usages = {chemin: [] for chemin in cibles}
    for fiches in records.values():
        for fiche in fiches:
            if fiche.get('s') in usages:
                usages[fiche['s']].append(fiche)
    retraits = {}
    for sujet,pdf in cibles.items():
        fiches = usages[sujet]
        if not fiches or not all(f.get('sujet_pdf_rapatrie') and f.get('sujet_extrait') == pdf for f in fiches):
            print(f'Transcription conservée, vérification à compléter pour toutes ses séries : {sujet}')
            continue
        retraits[sujet] = pdf
        for fiche in fiches:
            fiche['sujet_transcription_retiree'] = True
    for fiches in records.values():
        for fiche in fiches:
            if fiche.get('documents'):
                fiche['documents'] = [d for d in fiche['documents'] if d.get('href') not in retraits]
    return retraits
