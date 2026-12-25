"""Décision d'Ousmane (25 décembre 2026) : un corrigé officiel remplace le corrigé rédigé.

`tools/corriges-officiels-seuls.json` liste les PDF reconnus comme corrigés
officiels complets (en-tête ou empreinte identique au fichier de l'Office du Bac).
Pour ces épreuves, la carte n'affiche plus le corrigé rédigé ; les pages rédigées
restent dans le dépôt. Ne pas y mettre les grilles et canevas (français,
philosophie, histoire-géographie), ni un PDF illisible ou fautif : physique S1 et
S2 2015 ont perdu leurs virgules décimales, le rédigé y reste nécessaire.
"""
import json
from pathlib import Path

COMPLEMENT = 'Corrigé rédigé non officiel (complément)'


def appliquer(records):
    officiels = set(json.loads(Path('tools/corriges-officiels-seuls.json').read_text(encoding='utf-8')))
    for pdf in officiels:
        assert Path(pdf).is_file(), pdf
    n, retires = 0, set()
    for e in (e for fiches in records.values() for e in fiches):
        if e.get('c') not in officiels:
            continue
        avant = json.dumps(e, sort_keys=True)
        if e.get('cl') and 'illustrations' not in e['cl']:
            redige = e.pop('cl')
            retires.add(redige)
            e.pop('document_en_premier', None)
            e['documents'] = [d for d in e.get('documents', []) if d.get('href') != redige]
        retires.update(d['href'] for d in e.get('documents', []) if d.get('label') == COMPLEMENT)
        e['documents'] = [d for d in e.get('documents', []) if d.get('label') != COMPLEMENT]
        if not e['documents']:
            del e['documents']
        aide = e.get('aide') or ''
        if json.dumps(e, sort_keys=True) != avant:
            n += 1
            e.pop('cn', None)
            if not aide.startswith('Corrigé officiel (PDF)'):
                e['aide'] = 'Corrigé officiel (PDF)' + next((f' · {l}' for l in ('LV1', 'LV2') if aide.startswith(l)), '')
    # Une carte « corrigé seul » du même corrigé rédigé n'a plus de raison d'être.
    for fiches in records.values():
        fiches[:] = [e for e in fiches if not (e.get('seul') and not e.get('s') and e.get('cl') in retires)]
    print(f'{n} fiches : corrigé officiel affiché à la place du corrigé rédigé.')
