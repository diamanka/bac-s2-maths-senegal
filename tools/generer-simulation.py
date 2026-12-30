#!/usr/bin/env python3
"""Page simulation/ : transforme tools/simulation/*.txt en simulation/donnees/*.json et met à jour le catalogue.

Usage, depuis la racine : python3 tools/generer-simulation.py
Pour une nouvelle matière : copier un fichier .txt existant (le mode d'emploi est en tête), puis relancer.
Le contrôle s'arrête à la première anomalie : bonne réponse unique, remarque pour chaque mauvaise réponse,
explication, paragraphe de fiche réellement présent, au moins 12 questions par chapitre.
"""
import hashlib, html, json, re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = R / 'simulation'


LECONS = {}   # leçons créées à la publication (tools/lecons-chapitres-*.json) : absentes du dépôt, mais leurs titres sont connus
for x in sorted((R / 'tools').glob('lecons-chapitres-*.json')):
    for mat, ls in json.loads(x.read_text(encoding='utf-8')).items():
        for l in ls:
            LECONS[f'fiches/revision/{mat}/chapitre-{l["id"]}.html'] = [re.sub(r'\s+', ' ', s['titre']).strip() for s in l['sections']] + ['À vous de jouer']


def titres(fiche):
    if not (R / fiche).exists(): return LECONS[fiche]
    s = (R / fiche).read_text(encoding='utf-8')
    return [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S)]


def annales(nom, codes):
    """Sujets de bac (1er groupe) où le chapitre est un exercice à part entière (à défaut, une partie d'exercice),
    d'après les statistiques : [année, lien]. Le lien est le PDF indiqué sur la ligne, sinon la page @sujets."""
    txt = (R / f'tools/statistiques/{nom}.txt').read_text(encoding='utf-8')
    modele = re.search(r'^@sujets (.*)', txt, re.M)
    r, partie = {}, {}
    for l in txt.splitlines():
        m = re.match(r'(\d{4}) 1[a-z]? \| (.*)', l)
        if not m:
            continue
        corps, *lien = [x.strip() for x in m[2].split('|')]
        lien = lien[0].split()[0] if lien and lien[0] else modele and modele[1].replace('{g}', '1').replace('{y}', m[1])
        if not lien or ('?' not in lien and not (R / lien).exists()):
            continue
        for ex in corps.split(';'):
            tete, _, reste = ex.partition(':')
            if set(re.split(r'[+\s]+', tete.strip())) & set(codes) or (len(codes) > 1 and set(reste.split()) & set(codes)):
                r.setdefault(int(m[1]), lien)
            elif set(reste.split()) & set(codes):
                partie.setdefault(int(m[1]), lien)
    return [[y, l] for y, l in sorted((r or partie).items(), reverse=True)[:8]]


AR = re.compile(r'(?:___ ?)?[\u0600-\u06FF](?:[\u0600-\u06FF_ .:!]*[\u0600-\u06FF_!])?')
def iso(s):
    """Isole les passages en arabe (U+2067 … U+2069) pour que les trous et la ponctuation s’affichent du bon côté."""
    return AR.sub(lambda m: '\u2067' + m[0] + '\u2069', s)


def lire(f):
    d, ch, q = {'chapitres': []}, None, None
    def ko(t): raise SystemExit(f'{f.name}, ligne {n} : {t}')
    def fermer():
        if q is None: return
        if q.get('e') is None: ko('question sans explication : ' + q['t'])
        if 'v' not in q:
            if len(q['c']) < 3 or q['c'][0][1]: ko('il faut une bonne réponse en premier et au moins deux mauvaises : ' + q['t'])
            if len({c[0] for c in q['c']}) != len(q['c']): ko('réponses identiques : ' + q['t'])
        ch['q'].append(q)
    lignes = f.read_text(encoding='utf-8').splitlines()
    for l in list(lignes):   # @reprendre X : mêmes chapitres que X.txt, pour d'autres séries ; @reprendre X : a b c = seulement ces chapitres
        if l.startswith('@reprendre '):
            nom, _, choix = l[11:].partition(':')
            t = re.split(r'^(?=@chapitre )', (f.parent / (nom.strip() + '.txt')).read_text(encoding='utf-8'), flags=re.M)[1:]
            t = {x.split('|')[0][9:].strip(): x for x in t}
            for c in choix.split() or t:
                if c not in t: raise SystemExit(f'{f.name} : chapitre à reprendre inconnu : {c}')
            lignes.remove(l); lignes += [y for c in choix.split() or t for y in t[c].splitlines()]
    for n, l in enumerate(lignes, 1):
        l = l.strip()
        if not l or l.startswith('#'): continue
        if l.count('\\(') != l.count('\\)'): ko('formule mal fermée')
        p = [x.strip() for x in l[1:].split('|')]
        if l.startswith('@chapitre'):
            fermer(); q = None
            p = [x.strip() for x in l[9:].split('|')]
            ch = {'id': p[0], 'titre': p[1], 'fiche': p[2], 'exos': p[3], 'bac': annales(d['stats'], p[4].split()) if d.get('stats') else [], 'notions': {}, 'q': []}
            for x in filter(None, p[2:4]):
                if not (R / x.split('#')[0]).exists() and x.split('#')[0] in LECONS and x.split('#')[1:] in ([], ['entrainement']): continue
                if not (R / x.split('#')[0]).exists() or ('#' in x and f'id="{x.split("#")[1]}"' not in (R / x.split('#')[0]).read_text(encoding='utf-8')): ko('page absente : ' + x)
            h2 = titres(p[2]); d['chapitres'].append(ch)
        elif l.startswith('@notion'):
            p = [x.strip() for x in l[7:].split('|')]
            if h2.count(p[2]) != 1: ko('paragraphe absent de la fiche : ' + p[2])
            ch['notions'][p[0]] = [p[1], p[2]]
        elif l.startswith('@'):
            k, _, v = l[1:].partition(' '); d[k] = v.strip()
        elif l.startswith('?'):
            fermer(); niv, no = p[0].split()
            if no not in ch['notions'] or niv not in '123': ko('niveau ou notion inconnus')
            t = l.split('|', 1)[1].strip()
            q = {'id': hashlib.md5((ch['id'] + t).encode()).hexdigest()[:8], 'n': int(niv), 'k': no, 't': t, 'c': []}
        elif l.startswith('+ '): q['c'].insert(0, [l[2:].strip(), ''])
        elif l.startswith('- '):
            a, s, b = l[2:].rpartition(' | ')
            if not s or not b.strip(): ko('mauvaise réponse sans remarque')
            q['c'].append([a.strip(), b.strip()])
        elif l.startswith('N '): q['v'] = [x.strip() for x in l[2:].split(' ou ')]; q.pop('c')
        elif l.startswith('= '): q['e'] = l[2:].strip()
        else: ko('ligne non comprise')
    fermer()
    for c in d['chapitres']:
        if len(c['q']) < 12: raise SystemExit(c['titre'] + ' : moins de 12 questions')
        vides = set(c['notions']) - {x['k'] for x in c['q']}
        if vides: raise SystemExit(f"{c['titre']} : notions sans question {vides}")
    vus = set()   # même énoncé (« Quelle phrase est correcte ? ») : l’identifiant tient aussi compte de la bonne réponse
    for c in d['chapitres']:
        for x in c['q']:
            if x['id'] in vus: x['id'] = hashlib.md5((c['id'] + x['t'] + json.dumps(x['c'][:1], ensure_ascii=False)).encode()).hexdigest()[:8]
            vus.add(x['id'])
    ids = [x['id'] for c in d['chapitres'] for x in c['q']]
    assert len(ids) == len(set(ids)), 'question en double'
    for c in d['chapitres']:
        for x in c['q']:
            x['t'], x['e'] = iso(x['t']), iso(x['e'])
            if 'c' in x: x['c'] = [[iso(a), iso(b)] for a, b in x['c']]
    return d


def main():
    (D / 'donnees').mkdir(parents=True, exist_ok=True)
    cat = []
    for f in sorted((R / 'tools/simulation').glob('*.txt')):
        d = lire(f); d.pop('stats', None)
        (D / f'donnees/{d["id"]}.json').write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        cat.append({'id': d['id'], 'classe': d['classe'], 'series': d.get('series', d.get('serie', '')).split(), 'matiere': d['matiere'],
                    'n': sum(len(c['q']) for c in d['chapitres'])})
        print(d['id'], [(c['id'], len(c['q']), [b[0] for b in c['bac']]) for c in d['chapitres']])
    (D / 'donnees/catalogue.json').write_text(json.dumps(cat, ensure_ascii=False), encoding='utf-8')
    v = hashlib.md5(b''.join(p.read_bytes() for p in sorted((D / 'donnees').glob('*.json')))).hexdigest()[:8]
    p = D / 'index.html'; s = p.read_text(encoding='utf-8')
    s = re.sub(r'data-v="\w*"', f'data-v="{v}"', s)
    for nom in ('simulation.js', 'simulation.css'):
        s = re.sub(re.escape(nom) + r'(\?v=\w+)?"', nom + '?v=' + hashlib.md5((D / nom).read_bytes()).hexdigest()[:8] + '"', s)
    p.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    main()
