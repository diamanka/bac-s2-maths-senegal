#!/usr/bin/env python3
"""Construit les deux vues sur le même inventaire. À exécuter depuis n'importe quel dossier."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import runpy
from html import escape
from pathlib import Path
import json
import os
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
SER = dict(s1='S1', s2='S2', s1a='S1A', s2a='S2A', l1="L’1", l2='L2', la='LA', lar='L-AR',
           **{'s1a-s2a':'S1A–S2A', 's4-s5':'S4–S5', 't1-t2':'T1–T2'})
MAT = dict(maths='Mathématiques', physique='Sciences physiques', svt='SVT',
           anglais='Anglais', francais='Français', histoire='Histoire', philosophie='Philosophie',
           allemand='Allemand', arabe='Arabe', espagnol='Espagnol', italien='Italien',
           portugais='Portugais', russe='Russe', grec='Grec', latin='Latin', economie='Économie',
           civilisation='Civilisation', **{'histoire-geographie':'Histoire-géographie',
           'litterature-arabe':'Littérature arabe', 'etudes-islamiques':'Études islamiques',
           'analyse-fabrication-technologie-automatisme':'Analyse de fabrication, technologie et automatisme',
           'construction-mecanique':'Construction mécanique', 'phytotechnie':'Phytotechnie',
           'transformation-conservation-agroalimentaire':'Transformation et conservation agroalimentaire',
           'connaissance-du-monde':'Connaissance du monde', 'technique-labo':'Technique du laboratoire de chimie',
           'cmc':'Connaissance du monde contemporain',
           # Séries techniques : sujets rangés sans matière précise, et corrigé d’anglais S3 rangé en anglais.
           'etc':'ETC — Enseignement technologique commun', 'genie-electrique':'Génie électrique', 'genie-mecanique':'Génie mécanique', 'informatique-gestion':'Informatique de gestion', 't1-mecanique':'T1 · Mécanique', 't1-metallurgie':'T1 · Métallurgie', 't2-ase':'T2 · ASE — Analyse des systèmes électriques', 't2-electrotechnique':'T2 · Électrotechnique-électronique', 'technologie-maladies':'Technologie et maladies professionnelles', 'chimie':'Chimie'})
# Priorités d’affichage par série ; le reste conserve son ordre habituel.
MATIERES_EN_TETE = {
    's1': ('maths', 'physique', 'svt'),
    's2': ('maths', 'physique', 'svt'),
    'l1': ('histoire-geographie', 'philosophie', 'francais', 'anglais'),
    'l2': ('histoire-geographie', 'philosophie', 'francais', 'anglais'),
    # Séries techniques : mêmes premières matières que S2 (mathématiques, sciences physiques).
    's3': ('maths', 'physique', 'svt'),
    's1a': ('maths', 'physique', 'svt'),
    's2a': ('maths', 'physique', 'svt'),
    's1a-s2a': ('maths', 'physique', 'svt'),
    's4': ('maths', 'physique', 'svt'),
    's5': ('maths', 'physique', 'svt'),
    's4-s5': ('maths', 'physique', 'svt'),
    'stidd': ('maths', 'physique'),
    'steg': ('maths', 'physique'),
    'f6': ('maths', 'physique'),
    't1-t2': ('maths', 'physique'),
}

# (série, matière absorbée) -> (matière d’accueil, libellé des documents absorbés, libellé des documents d’accueil)
FUSIONS = {
    ('la','litterature-arabe'): ('arabe','Littérature arabe','Langue arabe'),
    ('la','etudes-islamiques'): ('civilisation','Études islamiques','Civilisation arabo-islamique'),
    ('s1a','litterature-arabe'): ('arabe','Littérature arabe','Langue arabe'),
    ('s2a','litterature-arabe'): ('arabe','Littérature arabe','Langue arabe'),
}
TITRES_FUSION = {
    ('la','arabe'): 'Langue et littérature arabes', ('la','civilisation'): 'Civilisation arabo-islamique et études islamiques',
    ('s1a','arabe'): 'Langue et littérature arabes', ('s2a','arabe'): 'Langue et littérature arabes',
}
pages_fusionnees = {}

MATIERE_PAR_FICHIER = {'technique/s3/bac-2024-s3-anglais-corrige-g1.pdf': 'construction-mecanique'}

def ordre_matiere(serie, matiere):
    ordre = MATIERES_EN_TETE.get(serie, ())
    return ordre.index(matiere) if matiere in ordre else len(ordre)

def ordonner_tuiles(h, serie):
    # Ne déplacer que les tuiles de la grille, sans retoucher leurs liens ni leurs libellés.
    grille = re.compile(r'(<div class="grid">)(.*?)(</div>)', re.S)
    tuile = re.compile(r'<a class="ch" href="([^"]+)">.*?</a>', re.S)
    def trier(m):
        liens = iter(sorted(tuile.finditer(m[2]),
                            key=lambda a: ordre_matiere(serie, (urlsplit(a[1]).fragment or Path(urlsplit(a[1]).path.removesuffix('index.html').rstrip('/')).name))))
        return m[1]+tuile.sub(lambda _: next(liens)[0], m[2])+m[3]
    return grille.sub(trier, h, count=1)

GROUP = {1:'1er groupe', 2:'2e groupe', 3:'Remplacement – 1er groupe', 4:'Remplacement – 2e groupe', 0:'Groupe non indiqué'}
FILTERS = [('1','1er groupe'),('2','2e groupe'),('r','Remplacement'),('0','Groupe non indiqué')]
DOC = re.compile(r'(20\d{2})G[A-Z]{1,5}\d{2}(?:[NR][AB]|[AB][NR])\d{4}')
# Lire le code à deux chiffres tel qu’il est imprimé sur ces épreuves.
# Le périmètre est volontairement limité aux fichiers contrôlés.
CODES_COURTS = {
    'espagnol/l2/2021_g1_sujet.pdf': '21G14NA0140',
    'espagnol/l2/2021_g1_corrige.pdf': '21G14NA0140',
    'economie/l2/2021_g1_sujet.pdf': '21G23NA0149',
    'economie/l2/2021_g2_sujet.pdf': '21G23NB0133',
    'economie/l2/2022_g1_sujet.pdf': '22G23NA0149',
    'philosophie/l2/2021_g1_sujet.pdf': '21G02NA0128',
    'philosophie/la/2021_g1_sujet.pdf': '21G02NA0128',
    'philosophie/l2/2021_g2_sujet.pdf': '21G02NB0112',
    'philosophie/l2/2022_g2_sujet.pdf': '22G02NB0112',
    'physique/l2/2021_g3b_sujet.pdf': '21G24RB0134',
    'svt/l2/2021_rempl_sujet.pdf': '21G35NB0135',
}
# Philosophie : exceptions contrôlées sur les en-têtes et le contenu,
# indépendantes de l’ancienne présentation HTML.
PHILO_L2_2010_REMPLACEMENT = 'philosophie/l2/2010_g1_vr_sujet.pdf'
PHILO_L_2024_CANEVAS = 'philosophie/l1/bac-2024-l1-philosophie-corrige-g1.pdf'
PHILO_L_2026_CANEVAS = 'philosophie/l1/bac-2026-l1-philosophie-corrige-g1.pdf'
PHILO_L_CANEVAS_SHA = {
    '29e41b6b99a3f94b7c3bb6e8ff6d1a97fbe11ce4fd2e0ee0122e4b13388d0876',
    '345e39da62659e04889a4af228c41aecdeac916b9c242541bfc01da4974a4ee4',
}
PHILO_LA_REMPLACEMENTS = {
    f'{year}{suffix}': title
    for year in (2024, 2026)
    for suffix, title in (
        ('GL02RA0107', 'Sujet commun en français'),
        ('GL43RA0149', 'Sujet L-AR en arabe'),
    )
}
decoder = json.JSONDecoder()
# Codes d’anciens en-têtes : vérifier ces documents sans élargir l’appariement.
ENTETES_ANCIENS = {
    'philosophie/l1/2013_g1_sujet.pdf': ('13 G 02 A 01', r'\b13\s+G\s+02\s+A\s+01\b', 1),
    'philosophie/l2/2013_g1_sujet.pdf': ('13 G 02 A 01', r'\b13\s+G\s+02\s+A\s+01\b', 1),
    'economie/l2/2006_g2_sujet.pdf': ('06 G 23 B 01', r'\b06\s+G\s+23\s+B\s+01\b', 2),
    'economie/l2/2007_g2_sujet.pdf': ('07 G 23 B 01', r'\b07\s+G\s+23\s+B\s+01\b', 1),
    'economie/l2/2008_g2_sujet.pdf': ('08 G 23 B 01', r'\b08\s+G\s+23\s+B\s+01\b', 2),
    'economie/l2/2012_g2_sujet.pdf': ('12 G 23 B 01', r'\b12\s+G\s+23\s+B\s+01\b', 1),
    'economie/l2/2014_g2_sujet.pdf': ('14 G 23 B 01', r'\b14\s+G\s+23\s+B\s+01\b', 1),
    'francais/l1/2006_g1_sujet.pdf': ('06 G 01 A 01', r'\b06\s+G\s+01\s+A\s+01\b', 2),
    # En 2007 la deuxième page imprime A01 sans espace.
    'francais/l1/2007_g1_sujet.pdf': ('07 G 01 A 01', r'\b07\s+G\s+01\s+A\s*01\b', 2),
    'francais/l1/2008_g1_sujet.pdf': ('08 G 01 A 01', r'\b08\s+G\s+01\s+A\s+01\b', 2),
    'francais/l2/2009_g1_sujet.pdf': ('09 G 01 A 01', r'\b09\s+G\s+01\s+A\s+01\b', 2),
    'francais/l1/2011_g1_sujet.pdf': ('11 G 01 A 01', r'\b11\s+G\s+01\s+A\s+01\b', 2),
    'francais/l2/2006_g2_sujet.pdf': ('06 G 01 B 01', r'\b06\s+G\s+01\s+B\s+01\b', 1),
    'francais/l1/2010_g1_sujet.pdf': ('10 G 01 A 01', r'\b10\s+G\s+01\s+A\s+01\b', 2),
    'francais/l2/2011_g2_sujet.pdf': ('11 G 01 B 01', r'\b11\s+G\s+01\s+B\s+01\b', 2),
    'francais/l1/2012_g1_sujet.pdf': ('12 G 01 A 01', r'\b12\s+G\s+01\s+A\s+01\b', 2),
    'francais/l1/2012_g2_sujet.pdf': ('12 G 01 B 01', r'\b12\s+G\s+01\s+B\s+01\b', 1),
    'francais/l1/2015_g1_sujet.pdf': ('15 G 01 A 01', r'\b15\s+G\s+01\s+A\s+01\b', 2),
    'francais/l2/2015_g1_sujet.pdf': ('15 G 01 A 01', r'\b15\s+G\s+01\s+A\s+01\b', 2),
    'francais/l1/2016_g2_sujet.pdf': ('16 G 01 B 01', r'\b16\s+G\s+01\s+B\s+01\b', 1),
    'francais/l1/2016_g1_sujet.pdf': ('16 G 01 A 01', r'\b16\s+G\s+01\s+A\s+01\b', 2),
    'francais/l2/2016_g1_sujet.pdf': ('16 G 01 A 01', r'\b16\s+G\s+01\s+A\s+01\b', 2),
    'francais/l1/2019_g1_sujet.pdf': ('01-19 G 01 A-20', r'01-19\s+G\s+01\s+A-\s*20', 2),
    'francais/l2/2019_g1_sujet.pdf': ('01-19 G 01 A-20', r'01-19\s+G\s+01\s+A-\s*20', 2),
    'francais/l2/2020_g1_sujet.pdf': ('2020 G 36 A 01', r'2020\s+G\s+36\s+A\s+01', 1),
}
# Fichiers conservés à leur URL d’origine, mais dont le contenu n’est pas un énoncé.
AIDES = {
    'f824e30bc200812e6f5eb723d446d2a86dd575b67a3c345a01a49e8b78c30c9d': 'Grilles officielles d’évaluation · session normale juillet 2025 (10 pages)',
    'e09d6a8852ec8fbc1a555721634ba115c1811a85d4f6ed75269628bd7cecb3e8': 'Grille d’évaluation',
    '85e234b79b057372b0389aab87c9dbcbdd1ad4570c7277622b5756e3ce39bb45': 'Canevas d’évaluation',
}
# Scans sans couche texte : le code, lu sur l’image et contrôlé visuellement,
# est rattaché à l’empreinte exacte du PDF. Ne pas élargir ce périmètre.
CODES_SCANS = {
    '495085c46583d1f4b211afbe9ab3614b5fef0f316dd2f6f00b404a9a602a310a': '2025GLS19-20NA0127',  # trois photos, pagination 1/3–3/3 et code imprimé vérifiés
    '03bfa9ed5880b31e880aa7412fdc20d03ad5cd0ddf2ee0e48336be5a1c96ed99': '2026GLS19-20NA0127',
    '7444a7cef82554c01ea65e18db8f4dcbad5b77784f50d6841863c5f7d7825f01': '2025GLS19-20RA0127',
    '4fa631261fd93977569d40c1e3684167487bb911bbd5fa5e5e2fda9fee63f2bd': '2025GLS19-20NB0127',
    '0bd0643e178d8aac75ecd50b98030b2aa8171dbefa322094c86b965949ffa5e4': '2026GLS19-20NB0126-27',
    '1283ab66162b79dcf03a89a16d77e826549dac23bc7ce51bd7bdf6c293eeed2b': '21G01NA0127',
    '3a9a24ecc838c0ed51f03438fca5c70f0fc7bb2757aaf94bf7f642a3b2fa17be': '13G01A01',
    '4dc120d6cbbeba1233cc6775bf4b1962ef6e550fdd07f41284165052aa0f4a2b': '14G01A01',
    '85e341875708cee68a311a266b354febb929c89e521373b42a972df8db63a621': '13G01B01',
    '87af918c6ddd35350870e21888cb353e0d4b811dd69aadcb9717c8175fe6659c': '14G01B01',
    'f062f57d371215c1d5d898c6160b2c6a5b3f1e47b32bb27cb23997cf8892dd70': '17G01B01',
    'd12cbf661e842bad0101b0959a7e31f9921a7860abb48b53756fbe8494ac5b13': '2025G18-27NB0128',
    '351ec7c29a3ccd867e49a3fe8ba8013eff03c112a328bd69857f066ca825862a': '2024GS21NA0124',
    '8f1b33f9f5672a293aeaab316020829e4975ea64f3897d02563c157e542564fc': '2024GS21NB0124',
    'b3c393ca9576367c611414e3cbdbb4fe598f5ae0a518ba702c1c03f956079e94': '2024GS34NB0140',
    'cd29c53dae466e030d30e7ff52a00846daba82851e5dbe74f0fc53ee8b13da31': '2024GS37NB0145',
    'cf3b6ac8b12a9236ba89de0c63c26d1a8ea89d994354c4abdcca2e99ab5bd258': '2024GLS38NA0144',
    '5d0ee1b1df779dc9259dd7c44c84993cc72e3ca7616f026782c1defca63a7f78': '2024GS37NA0145',
    '9ff7c393927b3919ef536b55b835bc3b2a670b73e1f5a4858b8d4bb6cac68dac': '2024GLS38NA0144',
}
# En-têtes vérifiés ; conserver les URL historiques. Le scan LA 2017 n’a
# pas de code texte fiable : seule son empreinte autorise le reclassement.
SERIES_RECTIFIEES = {
    'francais/l1/2017_g1_sujet.pdf': ('640b197d7fca97f99aafd2c477fa51a84c660f2c16852e746ee8dcb0b93afc3f', 'la', None),
    'philosophie/l1/2024_rempl_sujet.pdf': ('84fb154ddda4170691ae99da9ed2c0fa312795dfc236a9b803f8d78603ee245c', 's2', '2024GS03RA0108'),
    'philosophie/l2/2024_rempl_sujet.pdf': ('8b56156adca6df80d2cdef3b05a8a11818043628ad1b5256f238cbed84dba59c', 'lar', '2024GL43RB0149'),
    'philosophie/la/2024_g3b_sujet.pdf': ('8b56156adca6df80d2cdef3b05a8a11818043628ad1b5256f238cbed84dba59c', 'lar', '2024GL43RB0149'),
    'francais/s2/2023_g1b_sujet.pdf': ('e667e277134ca9151e3b9a7ce43dfe06ab65f54842d1d2c02af6d8cb3520768a', 's1a-s2a', '2023GS37NA0145'),
    'francais/s2/2024_g2b_corrige.pdf': ('d1aa94ec8ffcec824fac23e1bad3de3053c9515696dc5d3b51aa62915e41bcf0', 's1a-s2a', '2024GS37NB0145'),
    'francais/s2/2024_g2b_sujet.pdf': ('6a254f9f047c48662edeef876656bbb90ab1cc54dc4f03781fa230860c00a2ca', 's1a-s2a', '2024GS37NB0145'),
    'francais/s2/2024_g3b_sujet.pdf': ('82315699d15cf67148f7aa4893bc5d7f79f095fd942c23570b22eb2c222be56a', 's1a-s2a', '2024GS37RA0145'),
    'francais/s2/2025_g1b_sujet.pdf': ('fa2e9c9595f26f5a3b9c1b1d90d764e56a93cd027cbc7f70cce4cfe85f51f7fd', 's1a-s2a', '2025GS37NA0145'),
    'francais/s2/2026_g1b_sujet.pdf': ('bec688ba7782a6b610fa8daa82fd02c4ec8dc296a33886cce92ea2c03ccb6834', 's1a-s2a', '2026GS37NA0145'),
    'francais/s2/2026_g2b_corrige.pdf': ('abb811f090ff9f4073cfd6e1443ac7a22af808c5538c872514cbf29e9e8875d9', 's1a-s2a', '2026GS37NB0145'),
    'francais/s2/2026_g2b_sujet.pdf': ('3175d91a21a995976a5b75a3c945e62c3c299f719e32c54469eb272d5eb3a24b', 's1a-s2a', '2026GS37NB0145'),
}

GRANDES_MATIERES = ('maths','physique','svt','francais','philosophie','anglais','histoire-geographie','economie')
NOM_COURANT = {'maths':'Maths','physique':'Physique-chimie'}

MATIERES_BFEM = (('mathematiques','Mathématiques'),('physique-chimie','Physique-Chimie'),('svt','SVT'),('francais','Français'),
                 ('anglais','Anglais'),('histoire-geographie','Histoire-Géographie'),('education-civique','Éducation civique'),
                 ('arabe','Arabe'),('espagnol','Espagnol'),('allemand','Allemand'),('italien','Italien'),('portugais','Portugais'),
                 ('russe','Russe'),('latin','Latin'),('grec','Grec'),('technologie','Technologie'),('facultatives','Épreuves facultatives'))

def cartes_details(h):
    """Blocs <details class="ann-card">…</details> complets, malgré les <details> imbriqués."""
    out=[]
    for m in re.finditer(r'<details class="ann-card',h):
        n=0
        for b in re.finditer(r'<details\b|</details>',h[m.start():]):
            n+=1 if b[0]!='</details>' else -1
            if n==0:
                out.append(h[m.start():m.start()+b.end()]); break
    return out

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

def retirer_hg_l2_2025_orpheline(records):
    # Le catalogue matière fusionne aussi les entrées « histoire ». Le vieux
    # corrigé de remplacement ne doit jamais rester une carte G1 sans sujet.
    # Retrait strictement ciblé : le document doit être accessible dans la
    # bonne session, et le sujet normal accompagné de sa grille exacte.
    ancien = 'l2/histoire-geographie/corrige-2025-non-officiel.html'
    matieres = ('histoire-geographie', 'histoire')
    entr = [e for m in matieres for e in records.get(('l2',m),[])]
    normal = any(e.get('y')==2025 and e.get('g')==1 and e.get('code')=='2025GLS19-20NA0127'
                 and e.get('s')=='histoire-geographie/l1/2025_normale_g1_sujet.pdf'
                 and e.get('c')=='histoire-geographie/l1/2025_normale_g1_corrige.pdf' for e in entr)
    remplacement = any(e.get('y')==2025 and e.get('g')==3 and e.get('code')=='2025GLS19-20RA0127'
                       and e.get('s')=='histoire-geographie/l1/2025_g1_sujet.pdf'
                       and any(d.get('href')==ancien for d in e.get('documents',())) for e in entr)
    if not (normal and remplacement):
        return 0
    ancien_seul = dict(y=2025,g=1,cl=ancien,seul=True)
    retire = 0
    for m in matieres:
        es=records.get(('l2',m),[])
        n=len(es)
        es[:]=[e for e in es if e != ancien_seul]
        retire += n-len(es)
    return retire


def ajuster_libelle_pdf_officiel(retraits):
    """Mettre à jour uniquement les liens qui mènent à un sujet PDF déjà vérifié."""
    motif = re.compile(r'(<a href="([^"]+)">)Voir le sujet transcrit en format document(</a>)')
    nombre = 0
    for p in Path('corrections').glob('*.html'):
        avant = read(p)

        def remplacer(m):
            cible = local(p, m[2])
            if cible in retraits:
                return f'{m[1]}Voir le sujet officiel (PDF){m[3]}'
            return m[0]

        apres = motif.sub(remplacer, avant)
        if apres != avant:
            write(p, apres)
            nombre += 1
    return nombre


def groups(p, codes):
    if p == PHILO_L2_2010_REMPLACEMENT: return 3  # en-tête : 10 G 02 A R
    if p in ENTETES_ANCIENS: return 2 if re.search(r'\bB\b', codes[0]) else 1
    if len(codes) == 1:
        c = codes[0]
        # Codes compacts à deux chiffres (scans) : l’indicateur de groupe est
        # le sixième caractère ; sinon les deux avant-derniers caractères.
        group_code = re.search(r'([NR])([AB])\d{4}(?:-\d{2})?$', c)
        flags = set(group_code.groups() if group_code else (c[-3] if len(c) == 8 else c[-6:-4]))
        return (2 if 'B' in flags else 1) + (2 if 'R' in flags else 0)
    n = Path(p).stem.lower()
    if 'rempl' in n or re.search(r'\bg3', n) or re.search(r'_g3', n): return 3
    if re.search(r'[_-]g2', n): return 2
    if re.search(r'[_-]g1', n): return 1
    return 0

def inspect(p):
    raw = Path(p).read_bytes()
    assert raw.startswith(b'%PDF'), p
    codes = []
    if p in CODES_COURTS or re.search(r'202[3-9]', Path(p).name):
        res = subprocess.run(['pdftotext','-l','6',p,'-'], capture_output=True, check=True)
        t = re.sub(r'\s+', '', res.stdout.decode('utf-8', 'replace')).upper()
        codes = sorted({re.sub(r'([AB])([NR])(\d{4})$', r'\2\1\3', m[0]) for m in DOC.finditer(t)})
        if p in CODES_COURTS:
            codes = sorted(set(codes) | set(re.findall(r'\d{2}G\d{2}[NR][AB]\d{4}', t)))
            assert codes == [CODES_COURTS[p]], (p, codes)
    if p in ENTETES_ANCIENS:
        code, pattern, count = ENTETES_ANCIENS[p]
        t = subprocess.check_output(['pdftotext', '-layout', p, '-'], text=True)
        assert len(re.findall(pattern, t)) == count, p
        codes = [code]
    sha = hashlib.sha256(raw).hexdigest()
    if sha in CODES_SCANS:
        codes = [CODES_SCANS[sha]]
    # Code court 2020, imprimé sur les deux pages de la copie web numérique.
    if p == 'maths/s2/2020_g2_sujet.pdf':
        assert sha == '4a175257f14c4259d42efa43252f0dd9418f6b5e4278350b8212526cdd054007', p
        t = subprocess.check_output(['pdftotext', '-layout', p, '-'], text=True)
        assert len(re.findall(r'20\s+G\s+26\s+B\s+01', t)) == 2, p
        codes = ['20G26B01']
    return p, sha, codes

def glob_corriges(): return [str(q) for q in Path('corrections').glob('*.html')]
def label(s): return SER.get(s, s.upper())
def matlabel(m): return MAT.get(m, m.replace('-', ' ').capitalize())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--restaurer-depuis', help='Version saine des gabarits, pour une réparation unique')
    args = ap.parse_args()
    registre_rapatries = Path('tools/pdf-officiels-rapatries.json')
    rapatries = json.loads(registre_rapatries.read_text()) if registre_rapatries.is_file() else []
    corriges_rapatries = {r['pdf'] for r in rapatries if r['type'] == 'corrige'}
    # Les anciennes données ne servent que d’indices (vignettes, notes, corrigés rédigés).
    config = {}
    prev = {}
    hints = defaultdict(dict)
    weak = {}
    non_official = set()
    legacy_written = set()
    # Les nouveaux corrigés rédigés sont rattachés à un PDF précis, jamais
    # à un intitulé de matière ou à une combinaison année/groupe seule.
    registry = json.loads(read('corrections/index-rediges.json'))
    registered_pages = {item['corrige'] for item in registry}
    # Ancien corrigé HG 2025, qui porte sur le remplacement et non la session normale.
    # Le conserver comme document complémentaire du remplacement, jamais comme indice historique G1.
    registered_pages.add('l2/histoire-geographie/corrige-2025-non-officiel.html')
    nouveaux_rediges = json.loads(read('tools/corriges-rediges-sans-corrige.json'))
    registered_pages.update(item['corrige'] for item in nouveaux_rediges)
    transcriptions_document = json.loads(read('tools/sujets-transcrits-en-document.json'))
    registered_pages.update(item['corrige'] for item in transcriptions_document if item.get('corrige'))
    # Tout corrige redige portant un code d"epreuve imprime est rattache au sujet
    # du meme code, dans la vue par serie ET dans la vue par annee, pour toutes
    # les series ou le sujet figure (duplications de sujets communs comprises).
    registered_pages |= {f'corrections/{q.name}' for q in Path('corrections').glob('*.html')
                         if re.search(r'<meta name="code-epreuve" content="[A-Z0-9]+">', read(q))}
    # Les transcriptions officielles complémentaires restent disponibles sans
    # écraser le corrigé rédigé déjà rattaché à cette épreuve exacte.
    references_officielles_html = {item['reference_officielle_html'] for item in nouveaux_rediges
                                   if item.get('reference_officielle_html')}
    registered_pages.update(references_officielles_html)
    authored_by_code = {}
    ambiguous_codes = set()
    authored_ids = {}
    for q in sorted(Path('corrections').glob('*.html')):
        if q.name == 'index.html' or '--' in q.name or str(q) in references_officielles_html: continue
        hred = read(q)
        codes_red = re.findall(r'<meta name="code-epreuve" content="([A-Z0-9]+)">', hred)
        if not codes_red: continue
        link_red = f'corrections/{q.name}'
        authored_ids[link_red] = re.findall(r'id="([a-z0-9-]*\d{4}-g\d[a-z]?)"', hred)
        for code_red in codes_red:
            if code_red in authored_by_code and authored_by_code[code_red] != link_red:
                print('AVERTISSEMENT code partagé, pas d’association automatique :', code_red)
                ambiguous_codes.add(code_red)
                continue
            authored_by_code[code_red] = link_red
    for code in ambiguous_codes:
        authored_by_code.pop(code,None)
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
        prev[page] = d[key]
        groups_to_restore=[(series,e) for e in d[key]]
        if series in ('s1','s2') and all(k in d for k in ('s1','s2')):
            other='s1' if series=='s2' else 's2'
            groups_to_restore.extend((other,e) for e in d[other])
        for restored_series,e in groups_to_restore:
            s = local(page,e.get('s')); c = local(page,e.get('c')); cl = local(page,e.get('cl'))
            if cl and cl not in registered_pages:
                frag = urlsplit(e['cl']).fragment
                if not frag or re.search(r'\bid=["\']'+re.escape(frag)+r'["\']',read(cl)):
                    link=cl+('#'+frag if frag else '')
                    if s: hints[(restored_series,mat,s)]['cl'] = link
                    if e.get('y',0)>=2006: legacy_written.add((restored_series,mat,e['y'],e.get('g',0),link))
                    if cl.endswith('.pdf'): non_official.add(cl)
            if not s: continue
            if c and c not in corriges_rapatries and not (restored_series == 's1' and mat == 'philosophie' and c == PHILO_L_2024_CANEVAS):
                weak[(restored_series,mat,s)] = c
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
            # Corrigé S3 nommé « anglais » par erreur : son contenu est celui de construction mécanique 2024.
            m = MATIERE_PAR_FICHIER.get(str(p), m)
        elif p.parts[0] in MAT and len(p.parts)>=3:
            m,s = p.parts[:2]
        else: continue
        s = {'s4s5':'s4-s5','t1t2':'t1-t2'}.get(s,s)
        y = re.search(r'(?:19|20)\d{2}',p.name)
        if not y or int(y[0]) < 2006: continue
        pp = str(p); paths.append(pp); dims[pp] = (s,m,int(y[0]),'c' if 'corrige' in p.name else 's')
    with ThreadPoolExecutor(10) as pool:
        meta = {p:(sha,cs) for p,sha,cs in pool.map(inspect,paths)}
    for p in paths:
        if p in SERIES_RECTIFIEES:
            sha, series, code = SERIES_RECTIFIEES[p]
            assert meta[p] == (sha, [code] if code else []), p
            dims[p] = (series, *dims[p][1:])
        if p == 'francais/l2/2020_g1_sujet.pdf':
            # L’en-tête indique L-AR. Garder l’ancienne URL du PDF fonctionnelle.
            assert meta[p][0] == '647fcde3bd66710be479ddc18e11efafc12052791eb06e3c94e83fcc09b5b967', p
            dims[p] = ('lar', *dims[p][1:])
        if meta[p][0] in PHILO_L_CANEVAS_SHA:
            # Deux chemins (L1 / S1) servent des octets identiques pour 2024.
            # Un canevas des séries L n’est jamais candidat à un appariement.
            dims[p] = (*dims[p][:3], 'supplement')
        if meta[p][0] in AIDES:
            dims[p] = (*dims[p][:3], 'aide')
        if meta[p][0] == '449468c938340d527748f429bdc4d59553de32d9fb9f4f2d425ea0df443f0465':
            # PDF de commentaires conservé, mais sans provenance officielle établie.
            non_official.add(p)
        if meta[p][0] == 'f72a4a0bb712cfb934e9b2e2f9678b94a7cfb63f50f5a36570273b5dc2daebfa':
            # Les deux copies françaises de 2021 sont en réalité un corrigé
            # de poésie en arabe. Conserver les PDF aux anciennes URL, sans
            # les lier au français ni à une autre épreuve non identifiée.
            dims[p] = (*dims[p][:3], 'hors-catalogue')
    # La première page de cette épreuve porte un code altéré (« NA01NO 1 ») par la
    # composition de l'Office ; la page 2 porte le code complet. On retient ce dernier.
    CODES_REPRIS = {'litterature-arabe/la/2024_rempl_sujet.pdf': '2024GLS38RA0144', 'histoire-geographie/l2/2026_g1_sujet.pdf': '2026GLS19-20NA0127', 'histoire-geographie/l2/2025_g1_sujet.pdf': '2025GLS19-20RA0127', 'histoire-geographie/s2/2025_g2_sujet.pdf': '2025GLS19-20NB0127', 'histoire/l1/2025_g1_corrige.pdf': '2025GLS19-20RA0127'}
    for p in paths:
        if p in CODES_REPRIS:
            meta[p] = (meta[p][0], [CODES_REPRIS[p]])
    canonical = {}
    for p in sorted(paths, key=lambda p:(not bool(re.search(r'\d{4}_g[123][ab]?_(?:sujet|corrige)\.pdf$',p)),p)):
        canonical.setdefault((meta[p][0],dims[p][3]),p)
    # Le PDF appelé 2025 dans l'ancien dossier S1A/S2A contient en réalité
    # l'épreuve 2024GS28NA0134. Les deux originaux Office 2024 et 2025 sont
    # vérifiés, distincts. Préférer le chemin 2024 correctement nommé, sans
    # supprimer ni remplacer aucun ancien fichier.
    svt_2024_sha='c40746067a889197475c300e58178b7a26de17c4f2e3b3619578a5b062488efe'
    svt_2024_canon='svt/s2/2024_g1_sujet.pdf'
    svt_2024_ancien='svt/s1a-s2a/2025_g1_sujet.pdf'
    for svt_path in (svt_2024_canon,svt_2024_ancien):
        assert meta[svt_path][0]==svt_2024_sha and dims[svt_path][3]=='s',svt_path
    canonical[(svt_2024_sha,'s')]=svt_2024_canon
    def canon(p): return canonical[(meta[p][0],dims[p][3])]

    authored = {}
    common_papers = []
    for item in registry:
        subject, link = item['sujet'], item['corrige']
        if not subject.endswith('.pdf'):
            continue  # pièces non PDF (maths 2025 en JPG) gérées hors générateur
        sha, codes = meta[subject]
        code = item['code']
        assert dims[subject][3]=='s' and sha==item['sha256'] and codes==[code], item
        assert Path(link).parent==Path('corrections') and Path(link).suffix=='.html', item
        assert f'<meta name="code-epreuve" content="{code}">' in read(link), item
        key=(sha,code)
        assert key not in authored, item
        authored[key]=link
        for series in item.get('series_communes', []):
            assert series in SER and series!=dims[subject][0], item
            common_papers.append((subject, series, code))
    non_official = {canon(p) for p in non_official if p in meta}
    def year(p):
        if p in ENTETES_ANCIENS: return dims[p][2]
        ys = {int(c[:4]) if c[4]=='G' else 2000+int(c[:2]) for c in meta[p][1]}
        return next(iter(ys)) if len(ys)==1 else dims[p][2]
    corr = defaultdict(list)
    for p in paths:
        if dims[p][3]=='c':
            for c in meta[p][1]: corr[c].append(p)
    ckey = lambda c: (lambda m: (m[0],m[1],m[2],m[3]) if m else None)(
        __import__('re').match(r'^(\d{4})G([A-Z0-9]+?)([NR])([AB])(\d{4})$',c))
    corrk = defaultdict(list)
    for p in paths:
        if dims[p][3]=='c':
            for c in meta[p][1]:
                k=ckey(c)
                if k: corrk[k].append(p)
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
        if not candidates and y>=2023:
            # Pairage par année + séries + groupe : le n° d'épreuve du code est
            # secondaire (règle validée sur SVT S1-S1A 2023, sujet 0125 / corrigé 0131).
            for code in cs:
                k=ckey(code)
                if k: candidates.update(q for q in corrk.get(k,()) if dims[q][1]==m)
        if candidates:
            # Préférer le fichier voisin, puis les corrections de la même série/matière.
            cp = min(candidates,key=lambda q:(q not in (near,previous),dims[q][:2]!=(s,m),len(meta[q][1])!=1,'samabac' not in q,q))
            e['c']=canon(cp); exact.add((e['s'],e['c']))
        else:
            for q in dict.fromkeys((previous,near)):
                if q not in meta or dims[q][3]!='c' or dims[q][1]!=m or year(q)!=y: continue
                if meta[q][1] and groups(q,meta[q][1])!=g:
                    mismatches.add((p,q)); continue
                    if cs and meta[q][1] and set(cs)!=set(meta[q][1]):
                        # Pairage par année + séries + groupe : le numéro d'épreuve du
                        # code peut différer entre le sujet et le corrigé officiel
                        # (ex. SVT S1-S1A 2023, sujet 0125 / corrigé 0131).
                        if y>=2023:
                            e['c']=canon(q); break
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
        if len(cs)==1 and authored_by_code.get(cs[0]):
            # Un redige au meme code imprime s'affiche partout ou le sujet figure
            # (vue par serie ET par annee) ; il remplace la variante PDF du meme redige.
            lred = authored_by_code[cs[0]]
            cids = [i for i in authored_ids.get(lred,[]) if re.fullmatch(rf'[a-z0-9-]*{y}-g{g}', i)]
            fred = '#'+cids[0] if len(cids)==1 else ''
            if not e.get('cl') or e['cl'].split('#')[0].startswith('corrections/pdf/'):
                e['cl'] = lred+fred
        if not (e.get('c') or e.get('cl')) and len(cs)==1:
            link=authored.get((meta[p][0],cs[0]))
            if link: e['cl']=link
        if e.get('cl') in meta:
            e['cl']=canon(e['cl']); paired.add((s,m,e['cl']))
            if e.get('c')==e['cl']: e.pop('c'); e.pop('cn',None)
        # Les notes anciennes peuvent affirmer qu’un corrigé maintenant rétabli est absent.
        n=h.get('n','')
        if n and not re.search(r'corrig|aucun|disponible|relecture|<',n,re.I): e['n']=n
        records[s,m].append(e)

    # Un sujet officiellement commun peut être absent du dossier d'une des
    # séries. Réutiliser son PDF d'origine, sans créer de copie ni de doublon.
    for subject, series, code in common_papers:
        origin, matter, _, _ = dims[subject]
        if any(e.get('code')==code for e in records[series,matter]): continue
        source=next(e for e in records[origin,matter] if e.get('s')==canon(subject))
        records[series,matter].append(source.copy())

    active_written={(s,m,e['cl']) for (s,m),entries in records.items() for e in entries if e.get('cl')}
    for s,m,y,g,p in sorted(legacy_written):
        link=canon(p) if p in meta else p
        if (s,m,link) in active_written: continue
        active_written.add((s,m,link)); paired.add((s,m,link))
        records[s,m].append({'y':y,'g':g if g in GROUP else 0,'cl':link,'seul':True})

    for p in paths:
        s,m,_,kind=dims[p]
        if kind not in ('c','aide') or (s,m,canon(p)) in paired or (s,m,canon(p)) in seen: continue
        seen.add((s,m,canon(p)))
        cs=meta[p][1]
        e={'y':year(p),'g':groups(p,cs),'c':canon(p),'seul':True}
        if kind=='aide': e['aide']=AIDES[meta[p][0]]
        if canon(p) in non_official: e['cn']=True
        if len(cs)==1: e['code']=cs[0]
        records[s,m].append(e)

    # Les scans de mathématiques restent accessibles, y compris l’archive avant 2006.
    viewer=read('sujets.html')
    scans_lecture_registre=json.loads(read('tools/scans-lecture.json'))
    scans_lecture={p:r['image'] for p,r in scans_lecture_registre.items() if Path(r['image']).is_file()}
    viewer=re.sub(r'(/\* Début scans de lecture \*/).*?(/\* Fin scans de lecture \*/)',
                  lambda m:m[1]+'var SCANS_LECTURE='+json.dumps(scans_lecture,ensure_ascii=False)+';'
                           +'var MARQUES_NUMERISATION='+json.dumps([p for p in scans_lecture if scans_lecture_registre[p].get('method')=='scanner'])+';'+m[2],viewer,count=1,flags=re.S)
    write('sujets.html',viewer)

    scans=defaultdict(list)
    for series,names in [('s1',['YEARS_S1_1','YEARS_S1_2','YEARS_S1_3']),('s2',['YEARS','YEARS2','YEARS3'])]:
        for g,name in enumerate(names,1):
            for e in parts(viewer,name)[2]:
                y=e['y']; folder=Path(('sujets/s1/' if series=='s1' else 'sujets/')+({1:'g1/' if series=='s1' else '',2:'g2/',3:'rempl/'}[g])+str(y))
                n={k:e.get(k,0) if all((folder/f'{k}{i}.jpg').is_file() for i in range(1,e.get(k,0)+1)) else 0 for k in ('s','c')}
                if n['s']:
                    scans[series,'maths'].append({'y':y,'g':g,'scan':f'sujets.html?ser={series}&g={g}&y={y}','scan_c':bool(n['c']),
                        'imgs':[[str(folder/f'{k}{i}.jpg') for i in range(1,n[k]+1)] for k in ('s','c')],
                        'scan_note':e.get('n','') if re.search(r'non officiel|esquisse',e.get('n',''),re.I) else ''})
    # Figures d’aide pour les épreuves dont le sujet et le corrigé sont
    # déjà conservés comme scans (pas de PDF du sujet dupliqué).
    for r in json.loads(read('tools/corriges-scans-illustres.json')):
        sources = {**r['images'], **r['images_corrige']}
        assert bool(r.get('corrige')) == bool(r.get('corrige_sha256')), r['scan']
        if r.get('corrige'):
            sources[r['corrige']] = r['corrige_sha256']
        for p,h in sources.items():
            assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
        illustration=read(r['path'])
        assert '<figure' in illustration and '<svg' in illustration,r['path']
        for serie in r['series']:
            found=[e for e in scans[serie,r['matiere']] if
                   (e['y'],e['g'],e['scan'])==(r['annee'],r['groupe'],r['scan'])
                   and e['imgs'][0]==list(r['images']) and e['imgs'][1]==list(r['images_corrige'])]
            assert len(found)==1,(serie,r['scan'])
            found[0].setdefault('documents',[]).append(dict(
                href=r['path'],label='Voir les figures du corrigé (HTML)',type='illustration'))
    # Fusion : l'état déjà publié dans les pages matière (corrigés PDF groupés, liens externes,
    # notes) ne doit jamais disparaître quand l'inventaire est reconstruit.
    def rootrel(page,target):
        u=urlsplit(target)
        if u.scheme or u.netloc: return target
        q=Path(os.path.normpath(Path(page).parent/unquote(u.path))).as_posix()
        # Ancien lien mal relativisé : il vise cette même page, pas un autre corrigé.
        svt_l2='corrections/Corriges-SVT-L2-2021-2024-2025.html'
        if re.fullmatch(r'(?:\.\./)+'+re.escape(svt_l2),q) and Path(svt_l2).is_file():
            q=svt_l2
        return q+('#'+u.fragment if u.fragment else '')
    def bare(x): return x.split('#')[0] if x else x
    conflicts=[]; reattached=0; appended=0
    for page,(h0,a0,b0,ser0,mat0) in config.items():
        pool=records[(ser0,mat0)]
        extra=records.get((ser0,'histoire'),[]) if mat0=='histoire-geographie' else []
        for ce in prev[page]:
            e2=dict(ce)
            if e2.get('documents'):
                # DATA utilise des liens relatifs à la page, tandis que les
                # enregistrements et catalogues attendent des chemins racine.
                e2['documents']=[dict(d,href=rootrel(page,d['href'])) for d in e2['documents']]
            for k in ('s','c','cl'):
                if e2.get(k):
                    r=rootrel(page,e2[k]); path=bare(r)
                    if path in meta and dims[path][3] in ('s','c'): r=canon(path)+(r[len(path):])
                    e2[k]=r
            if mat0 == 'philosophie':
                # Ni un ancien lien, ni une copie sous un autre nom ne peuvent
                # réinstaller ces canevas comme corrigés principaux.
                for k in ('c','cl'):
                    p0 = bare(e2.get(k))
                    if p0 in meta and meta[p0][0] in PHILO_L_CANEVAS_SHA:
                        e2.pop(k)
                        if k == 'c':
                            for flag in ('cn','aide'): e2.pop(flag, None)
                if not any(e2.get(k) for k in ('s','c','cl')): continue
            if mat0 == 'philosophie' and ser0 == 'l2' and e2.get('s') == PHILO_L2_2010_REMPLACEMENT:
                e2['g'] = 3  # La liste historique peut encore contenir l’alias g=1.
            paper = bare(e2.get('s'))
            if paper == 'histoire-geographie/l1/2026_g2_sujet.pdf': e2['g'] = 2
            if paper == 'histoire-geographie/l1/2024_g1b_sujet.pdf': e2['g'] = 3
            def same(g):
                if g.get('scan'): return False
                if (g['y'],g['g'])!=(e2['y'],e2['g']): return False
                if e2.get('s'): return g.get('s')==e2['s']
                if g.get('s'): return False
                return (e2.get('c') and bare(g.get('c'))==bare(e2['c'])) or (e2.get('cl') and bare(g.get('cl'))==bare(e2['cl'])) or not (g.get('c') or g.get('cl'))
            hit=next((g for g in pool+extra if same(g)),None)
            if hit is None:
                sp0=bare(e2.get('s') or '')
                if sp0 in meta and dims[sp0][3] in ('s','c') and dims[sp0][0]!=ser0:
                    # Entree heritee visant un PDF reclasse dans une autre serie :
                    # rattacher ses documents a l'enregistrement de la bonne serie.
                    other=records[(dims[sp0][0],dims[sp0][1])]
                    hit=(next((g2 for g2 in other if not g2.get('scan') and bare(g2.get('s'))==sp0 and (g2['y'],g2['g'])==(e2['y'],e2['g'])),None)
                         or next((g2 for g2 in other if not g2.get('scan') and g2.get('s') and (g2['y'],g2['g'])==(e2['y'],e2['g'])),None))
                if hit is None:
                    pool.append(e2); appended+=1; continue
            for k in ('c','cl'):
                if e2.get(k):
                    if not hit.get(k): hit[k]=e2[k]; reattached+=1
                    elif bare(hit[k])!=bare(e2[k]): conflicts.append((page.as_posix(),e2['y'],e2['g'],k,hit[k],e2[k]))
            for k in ('cn','n','aide','code'):
                if k in e2 and k not in hit: hit[k]=e2[k]
            if e2.get('c') and bare(hit.get('c'))==bare(e2['c']) and e2.get('cn'): hit['cn']=True
    print(f'fusion : {reattached} liens rattachés, {appended} entrées reprises, {len(conflicts)} conflits')
    for c in conflicts[:60]: print('  conflit',c)
    # Dedup par code d'epreuve : deux PDF du meme code dans la meme serie/matiere
    # sont la meme epreuve (scan double, ou corrige seul a fusionner au sujet) ;
    # garder l'enregistrement le plus complet, fusionner les documents.
    # Certains sujets de langues impriment le même code pour deux LV
    # différentes. Le registre n'autorise une distinction que sur les deux
    # énoncés exacts et le corrigé PDF déjà attribué à l'autre épreuve.
    distincts = defaultdict(set)
    for r in transcriptions_document:
        v = r.get('homonyme_verifie')
        if not v: continue
        p = r['sujet']
        corps = read(p).partition('<body>')[2]
        assert r['code'] in corps and hashlib.sha256(corps.encode()).hexdigest() == r['empreinte_corps'], p
        for champ in ('sujet','corrige'):
            assert hashlib.sha256(Path(v[champ]).read_bytes()).hexdigest() == v[champ+'_sha256'], v[champ]
        for s in r['series_catalogue']:
            distincts[s,r['matiere'],r['code']].update((p,v['sujet']))
    dedup = 0
    for (s, m), entries in records.items():
        byc = defaultdict(list)
        for e in entries:
            if e.get('code'):
                p = e.get('s')
                byc[e['code'],p if p in distincts.get((s,m,e['code']),()) else None].append(e)
        for code, grp in byc.items():
            if len(grp) < 2: continue
            grp.sort(key=lambda e: not bare(e.get('s') or '').startswith(f'{m}/{s}/'))
            keep = grp[0]
            for e in grp[1:]:
                for k in ('s','c','cl','aide'):
                    if e.get(k) and not keep.get(k): keep[k] = e[k]
                keep['cn'] = keep.get('cn') or e.get('cn')
                entries.remove(e); dedup += 1
    print(f'doublons par code retires : {dedup}')
    # Harmonisation : un corrige redige « seul » (sans sujet) ne cree pas de
    # carte supplementaire quand la meme session (annee, groupe) a deja une
    # entree avec sujet ; son lien est repris si l'entree reelle manque encore
    # de corrige, sinon l'entree orpheline est retirée.
    removed_orph = 0
    for entries in records.values():
        byyg = defaultdict(list)
        for e in entries: byyg[(e['y'], e['g'])].append(e)
        for grp in byyg.values():
            reals = [e for e in grp if e.get('s') or e.get('scan')]
            if not reals: continue
            for e in [x for x in grp if not (x.get('s') or x.get('scan'))]:
                # tout corrige seul (page HTML ou PDF) d'une session deja couverte
                # par un sujet : liens repris si l'entree reelle manque de corrige,
                # sinon l'orphelin est simplement retire.
                if e.get('cl'):
                    real = next((r for r in reals if not r.get('cl')), None)
                    if real:
                        real['cl'] = e['cl']
                        real['aide'] = real.get('aide') or e.get('aide')
                if e.get('c'):
                    real = next((r for r in reals if not r.get('c')), None)
                    if real:
                        real['c'] = e['c']
                        real['cn'] = real.get('cn') or e.get('cn')
                        real['aide'] = real.get('aide') or e.get('aide')
                entries.remove(e); removed_orph += 1
    print(f'corrige-seul orphelins retires (session deja couverte par un sujet) : {removed_orph}')
    # Conserver les canevas vérifiés comme suppléments, sans les confondre
    # avec les sujets ou les corrigés rédigés du document principal.
    supplements = (
        ('l1','2024GL02NA0107',PHILO_L_2024_CANEVAS,'Canevas d’évaluation (le sujet 2 diffère)'),
        ('l1','2026GL02NA0107',PHILO_L_2026_CANEVAS,'Canevas d’évaluation'),
        ('l2','2026GL02NA0107',PHILO_L_2026_CANEVAS,'Canevas d’évaluation'),
    )
    for series, code, href, title in supplements:
        if href in meta:
            for e in records[series,'philosophie']:
                if e.get('s') and e.get('code') == code:
                    if e.get('c') == href:
                        for k in ('c','cn','aide'): e.pop(k, None)
                    e.setdefault('documents', []).append(dict(href=href,label=title))
    for e in records['la','philosophie']:
        if e['g'] == 3 and e.get('code') in PHILO_LA_REMPLACEMENTS:
            e['edition'] = PHILO_LA_REMPLACEMENTS[e['code']]
    runpy.run_path('tools/relier-sujets-communs.py')['appliquer'](records, meta, canon)
    # Provenance visible dans les parcours : copie photographique de Sama Bac, pas le PDF natif de l’Office.
    for (serie, matiere), entries in records.items():
        if matiere != 'histoire-geographie': continue
        for e in entries:
            if e.get('s') == 'histoire-geographie/l1/2025_normale_g1_sujet.pdf' and e.get('code') == '2025GLS19-20NA0127':
                provenance = 'Copie photographique (source web, 3 pages)'
                e['series_note'] = (e['series_note'] + ' · ' if e.get('series_note') else '') + provenance
    # Une source web complète, consultable sans réhébergement d'un scan filigrané.
    # Code et séries imprimées vérifiés sur la page intégrale 1/1.
    web_2016 = dict(y=2016, g=1, s='philosophie/s1/2016_g1_sujet-source-web.html', code='16G03A01',
                    cl='corrections/philosophie-s-2016-g1-redige.html')
    assert '16 G 03 A 01' in read(web_2016['s'])
    assert '<meta name="code-epreuve" content="16G03A01">' in read(web_2016['cl'])
    for serie in ('s1', 's2', 's1a-s2a', 's4-s5', 's4', 's5'):
        entries = records[serie, 'philosophie']
        exact = [e for e in entries if e.get('code') == web_2016['code'] or e.get('s') == web_2016['s']]
        assert len(exact) <= 1, (serie, web_2016['code'])
        if not exact:
            entries.append(dict(web_2016))
        else:
            assert (exact[0]['y'], exact[0]['g']) == (2016, 1)
            for k, v in web_2016.items():
                if not exact[0].get(k): exact[0][k] = v
    # Copie web intégrale consultable, 2009, groupe 1 de remplacement : code imprimé vérifié.
    # Ne pas confondre avec 09 G 19-20 A 01 (session normale) ni étendre à S1A.
    hg_web_2009 = dict(y=2009, g=3, s='histoire-geographie/l1/2009_rempl_sujet-source-web.html',
                       code='09 G 19-20 A R', aide='Copie web consultable · 4 pages · code vérifié',
                       cl='corrections/histoire-geographie-l-s-2009-remplacement-redige.html')
    assert '09 G 19-20 A R' in read(hg_web_2009['s'])
    assert '<meta name="code-epreuve" content="09G19-20AR">' in read(hg_web_2009['cl'])
    for serie in ('s1', 's2', 's2a', 'l1', 'l2', 'la', 's4', 's5', 's4-s5'):
        entries = records[serie, 'histoire-geographie']
        exact = [e for e in entries if re.sub(r'\s+', '', e.get('code', '')) == '09G19-20AR' or e.get('s') == hg_web_2009['s']]
        assert len(exact) <= 1, (serie, '09G19-20AR')
        if not exact:
            entries.append(dict(hg_web_2009))
        else:
            assert (exact[0]['y'], exact[0]['g']) == (2009, 3)
            for k, v in hg_web_2009.items():
                if not exact[0].get(k): exact[0][k] = v
    # Quatre cahiers vérifiés sur le code imprimé et sur les pages du scan.
    # Jamais de rapprochement à partir de la seule année ou du seul groupe.
    scan_corriges = {}
    for rule in json.loads(read('tools/maths-s2-corriges-scans.json')):
        paper=rule['sujet']; correction=rule['corrige']
        # Sujet conservé seulement en images : pas de PDF, l’empreinte des images suffit.
        if paper is not None: assert meta[paper]==(rule['empreinte'],[rule['code']]), paper
        assert f'<meta name="code-epreuve" content="{rule["code"]}">' in read(correction), correction
        for img, sha in rule['images'].items():
            assert hashlib.sha256(Path(img).read_bytes()).hexdigest()==sha, img
        scan_corriges[(rule['annee'],rule['groupe'])]=rule
        if paper is None:
            seuls=[e for e in scans['s2','maths'] if (e['y'],e['g'])==(rule['annee'],rule['groupe'])
                   and e['imgs'][0]==list(rule['images']) and not e['scan_c']]
            assert len(seuls)==1, correction
            seuls[0]['cl']=correction
    by_subject = {r['sujet']: r for r in scan_corriges.values() if r['sujet']}
    for (series,matiere), entries in records.items():
        if matiere!='maths': continue
        for e in entries:
            rule=by_subject.get(e.get('s'))
            if rule and (e['y'],e['g'])==(rule['annee'],rule['groupe']) and not e.get('cl'):
                e['cl']=rule['corrige']
    # Appariements vérifiés sur le PDF exact, par série.
    for scope in ('s2','s1','l1','l2','s1a-s2a','s3','s4-s5','s4','s5'):
        for rule in json.loads(read(f'tools/corriges-{scope}-verifies.json')):
            paper=rule['sujet']
            if rule.get('transcription_html'):
                assert Path(paper).suffix == '.html',paper
                corps=read(paper).partition('<body>')[2]
                assert rule['code'] in corps and hashlib.sha256(corps.encode('utf-8')).hexdigest() == rule['empreinte_corps'],paper
            else:
                assert meta[paper][0]==rule['empreinte'],paper
            entries=records[scope,rule['matiere']]
            same=[e for e in entries if e.get('s')==paper and e['y']==rule['annee']]
            if rule.get('transcription_html') and rule.get('creer_si_absent') and not same:
                assert not rule.get('retirer') and not any(e.get('code')==rule['code'] for e in entries), (scope,paper)
                nouvelle = dict(s=paper,y=rule['annee'],g=rule['groupe'])
                entries.append(nouvelle)
                same.append(nouvelle)
            # Faux classement vérifié ; le fichier et les autres séries restent intacts.
            if rule.get('retirer'):
                entries[:]=[e for e in entries if e not in same]
                continue
            assert same,(rule['matiere'],paper)
            e=same[0]
            for duplicate in same[1:]:
                for k,v in duplicate.items():
                    if not e.get(k):e[k]=v
                entries.remove(duplicate)
            e['g']=rule['groupe']
            if rule.get('remplacer_corriges'):
                for k in ('c','cl','aide','cn'): e.pop(k,None)
            for k in ('c','cl','code','aide','series_note'):
                if k in rule: e[k]=rule[k]
            for k in ('c','cl'):
                if k not in rule:continue
                u=urlsplit(rule[k])
                if not u.scheme:
                    assert Path(u.path).is_file(),u.path
                    if rule.get('empreinte_corrige'):
                        assert hashlib.sha256(Path(u.path).read_bytes()).hexdigest()==rule['empreinte_corrige'],u.path
                    if u.fragment and u.path.endswith('.html'):
                        assert f'id="{u.fragment}"' in read(u.path),rule[k]
            # La reprise historique d’un corrigé web ne doit pas créer une fiche
            # sans sujet si ce même document est déjà attaché au sujet vérifié.
            entries[:]=[other for other in entries if not (
                not other.get('s') and not other.get('scan') and not other.get('documents')
                and (other['y'],other['g'])==(e['y'],e['g'])
                and any(other.get(k) and other[k]==e.get(k) for k in ('c','cl'))
                and all(not other.get(k) or other[k]==e.get(k) for k in ('c','cl')))]
            for x in rule.get('exemplaires',()):
                assert meta[x['href']][0]==x['empreinte'],x['href']
                docs=e.setdefault('documents',[])
                if not any(d['href']==x['href'] for d in docs):
                    docs.append({k:x[k] for k in ('href','label')})
                entries[:]=[other for other in entries if not (
                    other.get('s')==x['href'] and other['y']==e['y'] and other['g'] in (e['g'],x.get('groupe',e['g'])))]
    runpy.run_path('tools/classer-annales-verifiees.py')['appliquer'](records, meta, canon)
    # Repère secondaire Français S 2016, sans PDF ni code imprimé vérifiés.
    # Les trois sujets sont consultables et le roman est recoupé par son auteur.
    # Garder les deux cases ouvertes : documents complémentaires uniquement,
    # aucun champ s/c/cl ajouté et aucune assimilation à un original.
    fr2016_docs = [
        dict(href='francais/s1/2016_g1_sujet-source-web.html', label='Énoncés : copie web recoupée, original PDF à retrouver'),
        dict(href='corrections/francais-s-2016-g1-redige.html', label='Proposition corrigée non officielle pour s’entraîner'),
    ]
    assert all(Path(d['href']).is_file() for d in fr2016_docs)
    for serie in ('s1', 's2'):
        entries = records[serie, 'francais']
        found = [e for e in entries if e['y'] == 2016 and e['g'] == 1]
        if len(found)>1:
            # Ne jamais rattacher une source non authentifiée à une variante au hasard.
            continue
        if found:
            e=found[0]
        else:
            e=dict(y=2016, g=1, seul=True)
            entries.append(e)
        if not (e.get('s') or e.get('scan')):
            e['source_web_recue']=True
            e['series_note']='Source web recoupée · original PDF et code à retrouver'
        for d in fr2016_docs:
            if not any(x.get('href') == d['href'] for x in e.setdefault('documents',[])):
                e['documents'].append(dict(d))

    # Portugais LV1 normal 2012 : les trois pages d'une copie web de l'Office
    # (archive SenCampus) sont attestées. Deux pages d'énoncé et page de
    # correction séparées sans modification du rendu ; le corrigé rédigé
    # garde les modèles de rédaction et les corrections d'accord.
    pt2012_fichiers={
        'documents-externes/portugais-lv1-2012-g1-sujet.pdf':'0be83000b8c5dc283c6dd3ec4f09e7a3ff7173f54e75f4d2055c785f2735920a',
        'documents-externes/portugais-lv1-2012-g1-bareme.pdf':'7e4bb6a4dfea6a6bb6bfca90eb831ff08135fa8e3f9c17742bc1a3bf88c30c43',
        'documents-externes/portugais-lv1-2012-g1-archive-sujet-corrige.pdf':'c0cbb49c87d311fab9a8eafa400fbf34518b791a2c0a21be85456a44b301b845',
    }
    for p,sha in pt2012_fichiers.items():
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==sha,p
    pt2012_sujet='documents-externes/portugais-lv1-2012-g1-sujet.pdf'
    pt2012_corrige='corrections/portugais-l-2012-g1-lv1-redige.html'
    assert Path(pt2012_corrige).is_file()
    for serie in ('l1','l2'):
        entries=records[serie,'portugais']
        found=[e for e in entries if e.get('y')==2012 and e.get('g')==1 and (
            re.sub(r'[^A-Z0-9]','',str(e.get('code') or '').upper())=='12G10A01' or e.get('s')==pt2012_sujet)]
        assert len(found)<=1,(serie,found)
        if found:
            e=found[0]
            assert e.get('s')==pt2012_sujet,(serie,e)
        else:
            e=dict(y=2012,g=1,s=pt2012_sujet,code='12 G 10 A 01',cl=pt2012_corrige,
                   series_note='LV1 · Source web archivée vérifiée · Série L’1, L2, L1a, L1b')
            entries.append(e)
        if not e.get('c') and not e.get('cl'):
            e['cl']=pt2012_corrige
        for doc in (
            dict(href='documents-externes/portugais-lv1-2012-g1-bareme.pdf',label='Barème de l’Office du Bac (PDF, copie web archivée ; expression libre)'),
            dict(href='documents-externes/portugais-lv1-2012-g1-archive-sujet-corrige.pdf',label='Archive d’origine intégrale (PDF, sujet 2 pages + barème 1 page)'),
        ):
            if not any(d.get('href')==doc['href'] for d in e.setdefault('documents',[])):
                e['documents'].append(doc)
        entries.sort(key=lambda e:(-e['y'],e['g']))

    # Portugais LV2 2015 deuxième groupe : en-tête et deux pages d'une copie web recoupée.
    # Le PDF original n'est pas disponible ; ne pas fermer les lacunes du premier groupe.
    pt2015_doc=dict(href='portugais/l1/2015_g2_lv2_source-web.html', label='LV2 · Source web recoupée et entraînement corrigé (PDF original à retrouver)')
    assert Path(pt2015_doc['href']).is_file()
    for serie in ('l1','l2'):
        entries=records[serie,'portugais']
        found=[e for e in entries if e['y']==2015 and e['g']==2 and ''.join(x for x in e.get('code','').upper() if x.isalnum())=='15G16B01']
        if len(found)>1:
            continue
        if found:
            e=found[0]
        else:
            e=dict(y=2015,g=2,seul=True,code='15 G 16 B 01')
            entries.append(e)
        if not (e.get('s') or e.get('scan')):
            e['source_web_recue']=True
            e['series_note']='LV2 · Source web recoupée · PDF original à retrouver'
        if not any(d.get('href')==pt2015_doc['href'] for d in e.setdefault('documents',[])):
            e['documents'].append(dict(pt2015_doc))


    # Russe LV2 2015 : le récit d'étude est résumé, les questions sont disponibles.
    # Source utile mais épreuve non intégrale : ne pas la présenter comme un sujet complet.
    ru2015_doc=dict(href='russe/l1/2015_g1_lv2_sujet.html', label='LV2 · Questions et récit résumé (texte original et PDF à retrouver)')
    assert Path(ru2015_doc['href']).is_file()
    assert '15 G 17 A 01' in read(ru2015_doc['href'])
    for serie in ('l1','l2'):
        entries=records[serie,'russe']
        found=[e for e in entries if e['y']==2015 and e['g']==1 and (
            ''.join(x for x in (e.get('code') or '').upper() if x.isalnum())=='15G17A01'
            or e.get('s')==ru2015_doc['href'])]
        if len(found)>1:
            continue
        if found:
            e=found[0]
        else:
            e=dict(y=2015,g=1,seul=True,code='15 G 17 A 01')
            entries.append(e)
        if e.get('s')==ru2015_doc['href']:
            e.pop('s')
        if not (e.get('s') or e.get('scan')):
            e['source_web_recue']=True
            e['series_note']='LV2 · Code 15 G 17 A 01 · Récit résumé, original à retrouver'
        if not any(d.get('href')==ru2015_doc['href'] for d in e.setdefault('documents',[])):
            e['documents'].append(dict(ru2015_doc))

    # Philosophie S 2021 : le canevas de correction ne reproduit que deux énoncés.
    # Le troisième texte manque ; ne pas compter cette transcription comme un sujet intégral.
    philo_s_2021='philosophie/s1/2021_g1_sujet.html'
    philo_canevas_2021='documents-externes/philosophie-l-s-2021-g1-canevas-office.pdf'
    assert Path(philo_s_2021).is_file() and Path(philo_canevas_2021).is_file()
    for serie in ('s1','s2'):
        entries=records[serie,'philosophie']
        found=[e for e in entries if e['y']==2021 and e['g']==1 and e.get('s')==philo_s_2021]
        assert len(found)<=1,(serie,found)
        if not found:
            continue
        e=found[0]
        e.pop('s')
        if e.get('c')==philo_canevas_2021:
            e.pop('c')
        if not e.get('scan'):
            e['source_web_recue']=True
            e['series_note']='Deux dissertations attestées · Texte du sujet 3 et code à retrouver'
        for doc in (
            dict(href=philo_s_2021,label='Deux dissertations : transcription partielle (texte du sujet 3 absent)'),
            dict(href=philo_canevas_2021,label='Canevas Office du Bac, copie web archivée (PDF, partie S pp. 5–8)'),
        ):
            if not any(d.get('href')==doc['href'] for d in e.setdefault('documents',[])):
                e['documents'].append(doc)

    # Sujets partiels retrouvés le 27/12/2026 : consultables, mais jamais comptés comme sujets intégraux.
    for partiel in json.loads(read('tools/sujets-partiels-web.json')):
        absents = [p for p in (partiel['sujet'], partiel['corrige']) if not Path(p).is_file()]
        if absents:
            print('Partiel en attente : documents non déposés, lien non émis :', ', '.join(absents))
            continue
        for serie in partiel['series']:
            entries=records[serie,partiel['matiere']]
            entries[:]=[e for e in entries if e.get('s')!=partiel['sujet']]
            found=[e for e in entries if e['y']==partiel['annee'] and e['g']==partiel['groupe']]
            if any(e.get('s') for e in found): continue
            e=found[0] if found else dict(y=partiel['annee'],g=partiel['groupe'])
            if not found: entries.append(e)
            e['source_web_recue']=True
            e['series_note']=partiel['note']
            for href_doc,libelle_doc in ((partiel['sujet'],partiel['libelle']),(partiel['corrige'],'Corrigé rédigé (non officiel)')):
                if not any(d.get('href')==href_doc for d in e.setdefault('documents',[])):
                    e['documents'].append(dict(href=href_doc,label=libelle_doc))

    # Afficher les sujets d’anglais sans la clé annexée. Le document complet
    # reste accessible, sans promouvoir sa clé comme corrigé autonome.
    for r in json.loads(read('tools/sujets-anglais-corriges-extraits.json')):
        assert meta[r['original']][0]==r['empreinte'],r['original']
        assert hashlib.sha256(Path(r['sujet']).read_bytes()).hexdigest()==r['sujet_sha256'],r['sujet']
        seen=set()
        for (serie,matiere),es in records.items():
            if matiere!='anglais': continue
            for e in es:
                if e['y']!=r['annee'] or e['g']!=r['groupe'] or e.get('s') not in meta or meta[e['s']][0]!=r['empreinte']: continue
                seen.add(serie)
                e['sujet_extrait']=r['sujet']
                supplements=e.setdefault('documents',[])
                def meme_sujet(href):
                    u=urlsplit(href)
                    return u.path in meta and meta[u.path][0]==r['empreinte']
                for cle in ('c','cl'):
                    if e.get(cle) and meme_sujet(e[cle]):
                        e.pop(cle)
                        if cle=='c':
                            e.pop('aide',None)
                            e.pop('cn',None)
                supplements[:]=[d for d in supplements if not (meme_sujet(d['href']) and urlsplit(d['href']).fragment and 'corrig' in d.get('label','').casefold())]
                original=dict(href=r['original'],label='PDF d’origine (document complet)')
                if original not in supplements: supplements.append(original)
        assert set(r['series']).issubset(seen),(r['original'],sorted(seen),r['series'])
    # Des corrigés issus d’un recueil ont une page et un PDF individuels.
    # Proposer la page imprimable comme document principal, avec le PDF conservé.
    documents_corriges={}
    for d in json.loads(read('tools/corriges-formats-document.json')):
        assert hashlib.sha256(Path(d['pdf']).read_bytes()).hexdigest()==d['sha256_pdf'],d['pdf']
        h=read(d['html'])
        a=re.findall(r'<article\b[^>]*>.*?</article>',h,re.S)
        assert len(a)==1 and hashlib.sha256(a[0].encode()).hexdigest()==d['sha256_article'],d['html']
        documents_corriges[d['pdf']]=d['html']
    for entries in records.values():
        for e in entries:
            c=e.get('c')
            if c in documents_corriges and e.get('cl') in (None, documents_corriges[c]):
                e['cl']=documents_corriges[c]
                e['document_en_premier']=True
    r=json.loads(read('tools/maths-s3-corrige-scan.json'))
    assert meta[r['sujet']][0]==r['empreinte']
    for category in ('images_sujet','images_corrige'):
        for img,sha in r[category].items():
            assert hashlib.sha256(Path(img).read_bytes()).hexdigest()==sha,img
    scanned=[e for e in records[r['serie'],r['matiere']] if
             (e['y'],e['g'],e.get('s'))==(r['annee'],r['groupe'],r['sujet'])]
    assert len(scanned)==1,scanned
    scanned[0]['corrige_images']={'href':r['corrige'],'pages':list(r['images_corrige'])}
    # Accompagner certains corrigés PDF d’une version locale illustrée sans
    # remplacer le document ; garde-fous sur l’épreuve et le corrigé exacts.
    for r in json.loads(read('tools/corriges-illustres.json')):
        assert meta[r['sujet']][0]==r['empreinte'],r['sujet']
        corrige_paths={r['corrige_pdf'], *r.get('corriges_equivalents', ())}
        for pdf in corrige_paths:
            assert hashlib.sha256(Path(pdf).read_bytes()).hexdigest()==r['empreinte_corrige'],pdf
        u=urlsplit(r['illustration']); page_ill=read(u.path)
        if u.fragment: assert f'id="{u.fragment}"' in page_ill,r['illustration']
        assert '<figure' in page_ill and '<svg' in page_ill,r['illustration']
        for series in r['series']:
            es=records[series,r['matiere']]
            found=[e for e in es if e['y']==r['annee']
                   and e['g'] in (r['groupe_source'],r['groupe'])
                   and e.get('s') in meta and meta[e['s']][0]==r['empreinte']
                   and corrige_paths.intersection((e.get('c'),e.get('cl')))]
            assert len(found)==1,(series,r['sujet'],len(found))
            e=found[0];e['g']=r['groupe']
            doc=dict(href=r['illustration'],label=r.get('libelle','Version illustrée du corrigé (HTML)'),type='illustration')
            if doc not in e.setdefault('documents',[]):e['documents'].append(doc)
    # Nouveaux corrigés rédigés : ne jamais remplacer ou compléter automatiquement
    # un corrigé existant, sauf déplacement explicite d’un PDF externe vérifié
    # vers les références. Rattacher uniquement l’épreuve exacte, dans toutes
    # ses séries préexistantes, sans créer de nouvelle fiche.
    for r in nouveaux_rediges:
        assert meta[r['sujet']][0] == r['empreinte'], r['sujet']
        assert hashlib.sha256(Path(r['sujet_affiche']).read_bytes()).hexdigest() == r['empreinte_affiche'], r['sujet_affiche']
        assert r['code'] in read(r['corrige']), r['corrige']
        seen = []
        for (serie, matiere), entries in records.items():
            if matiere != r['matiere']: continue
            for e in entries:
                if e['y'] != r['annee'] or e['g'] not in (r['groupe'], r.get('groupe_source', r['groupe'])): continue
                if e.get('s') not in meta or meta[e['s']][0] != r['empreinte']: continue
                officielle = r.get('reference_officielle_html')
                if officielle:
                    assert hashlib.sha256(Path(officielle).read_bytes()).hexdigest() == r['empreinte_reference_officielle_html'], officielle
                    assert re.search(r'<meta name="code-epreuve" content="' + re.escape(r['code']) + r'">', read(officielle)), officielle
                    if e.get('cl') == officielle:
                        e.pop('cl')
                    doc = dict(href=officielle,label='Transcription du corrigé officiel (HTML)')
                    if doc not in e.setdefault('documents',[]): e['documents'].append(doc)
                bareme = r.get('bareme_methodologique')
                if bareme:
                    # Ce PDF exact donne une méthode et un barème, sans réponse au sujet.
                    # Il reste consultable comme document complémentaire, aux deux entrées.
                    assert hashlib.sha256(Path(bareme).read_bytes()).hexdigest() == r['empreinte_bareme'], bareme
                    assert e.get('c') in (None, bareme), (serie, r['sujet'], e.get('c'))
                    if e.get('c') == bareme:
                        for k in ('c','cn','aide','document_en_premier'): e.pop(k,None)
                    doc = dict(href=bareme,label='Barème méthodologique (PDF)')
                    if doc not in e.setdefault('documents',[]): e['documents'].append(doc)
                ref=r.get('reference_externe')
                if ref:
                    # Autorisation de conserver l’ancien PDF externe en référence.
                    # Refuser tout autre corrigé, et garder la règle régénérable.
                    uref=urlsplit(ref)
                    assert uref.scheme=='https' and uref.hostname and not (uref.username or uref.password) and uref.path, ref
                    assert e.get('c') in (None, ref), (serie, r['sujet'], e.get('c'))
                    if e.get('c') == ref:
                        for k in ('c','cn','aide'):
                            e.pop(k,None)
                    doc=dict(href=ref,label='Corrigé externe de référence (PDF)')
                    if doc not in e.setdefault('documents',[]): e['documents'].append(doc)
                assert not any(e.get(k) for k in ('c', 'scan_c', 'corrige_images', 'alternatives')), (serie, r['sujet'], e)
                assert e.get('cl') in (None, r['corrige']), (serie, r['sujet'], e['cl'])
                assert e.get('sujet_extrait', e['s']) == r['sujet_affiche'], (serie, r['sujet'])
                e['g'] = r['groupe']
                e['cl'] = r['corrige']
                if r.get('corrige_complementaire'):
                    autre = Path(r['corrige_complementaire'])
                    assert len(autre.parts) == 2 and autre.parts[0] == 'corrections' and autre.suffix == '.html', autre
                    assert hashlib.sha256(autre.read_bytes()).hexdigest() == r['empreinte_corrige_complementaire'], autre
                    doc = dict(href=autre.as_posix(), label='Autre corrigé rédigé non officiel')
                    if doc not in e.setdefault('documents', []): e['documents'].append(doc)
                if r.get('partiel'): e['corrige_partiel'] = True
                seen.append(serie)
        assert sorted(seen) == sorted(r['series']), (r['sujet'], seen)
    # Nettoyer les références héritées au dernier moment : un PDF absent ne
    # compte pas comme sujet, mais le corrigé valide reste consultable séparément.
    def lien_valide(href):
        u=urlsplit(href)
        # L'ancienne page matière peut encore réintroduire un document exclu.
        ent = dims.get(unquote(u.path))
        if not (u.scheme or u.netloc) and ent and ent[3]=='hors-catalogue':
            return False
        return bool(u.scheme or u.netloc or (not Path(u.path).is_absolute()
                    and '..' not in Path(u.path).parts and Path(u.path).is_file()))
    for (serie,matiere), entries in records.items():
        for e in entries:
            if e.get('documents'):
                docs={}
                for d in e['documents']:
                    if lien_valide(d['href']): docs.setdefault(d['href'],d)
                if docs: e['documents']=list(docs.values())
                else: e.pop('documents')
            for k in ('s','sujet_extrait','c','cl'):
                if e.get(k) and not lien_valide(e[k]):
                    print('Lien hérité écarté :',serie,matiere,e.pop(k))
                    if k=='c':
                        for flag in ('cn','aide','document_en_premier'): e.pop(flag,None)
                    elif k=='cl': e.pop('document_en_premier',None)
            if not (e.get('s') or e.get('scan')):
                e.pop('sujet_extrait',None)
                e['seul']=True
        # Retirer uniquement la carte sans sujet dont les mêmes liens sont
        # déjà présents sur une autre carte ; ne rien rattacher par élimination.
        def liens(e): return {e[k] for k in ('c','cl') if e.get(k)}
        seen=set()
        kept=[]
        for e in entries:
            if not (e.get('s') or e.get('scan')) and not e.get('documents'):
                urls=liens(e)
                key=(e['y'],e['g'],frozenset(urls))
                if not urls or key in seen or any((r.get('s') or r.get('scan'))
                        and (r['y'],r['g'])==(e['y'],e['g']) and urls <= liens(r) for r in entries):
                    continue
                seen.add(key)
            kept.append(e)
        entries[:]=sorted(kept,key=lambda e:(-e['y'],e['g'],e.get('code',''),e.get('s',''),e.get('c','')))

    # Alias classé comme matière à cause de son nom de fichier. La carte de
    # maths S3 présente déjà exactement le même lien canonique.
    cle_alias=('s3','bac-2026-s3-maths-corrige-g1')
    entries=records.get(cle_alias,[])
    entries[:]=[e for e in entries if e.get('s') or e.get('documents') or not any(
        r.get('s') and (r['y'],r['g'])==(e['y'],e['g']) and liens(e) <= liens(r)
        for r in records.get(('s3','maths'),[]))]
    # Rétablir l’accès à une archive existante depuis la fiche PDF du même sujet.
    # L’appariement est validé pour le PDF exact, la session et les images de l’archive.
    for r in json.loads(read('tools/maths-rattachements-archives.json')):
        assert meta[r['sujet']][0] == r['empreinte'], r['sujet']
        for collection in ('images_sujet', 'images_corrige'):
            for img, sha in r[collection].items():
                assert hashlib.sha256(Path(img).read_bytes()).hexdigest() == sha, img
        for serie in r['series']:
            found = [e for e in records[serie, 'maths']
                     if (e['y'], e['g'], e.get('s')) == (r['annee'], r['groupe'], r['sujet'])]
            # Ne jamais supplanter un corrigé présent ou publié après l’audit.
            for e in found:
                if any(v.get(k) for v in (e, *e.get('alternatives', ()))
                       for k in ('c', 'cl', 'scan_c', 'corrige_images')):
                    continue
                e['corrige_images'] = {'href': r['corrige'], 'pages': list(r['images_corrige'])}
    # Un seul sujet par épreuve : garder le corrigé HTML commun et proposer
    # l’autre PDF comme exemplaire, sans le supprimer ni toucher aux corrigés PDF.
    for r in json.loads(read('tools/exemplaires-html-verifies.json')):
        assert meta[r['sujet']][0] == r['empreinte'], r['sujet']
        assert meta[r['autre']][0] == r['empreinte_autre'], r['autre']
        for serie in r['series']:
            entries = records[serie, r['matiere']]
            candidates = [e for e in entries if (e['y'], e['g']) == (r['annee'], r['groupe'])]
            main = [e for e in candidates if e.get('s') == r['sujet']]
            other = [e for e in candidates if e.get('s') == r['autre']]
            if len(main) != 1 or len(other) != 1:
                continue
            main, other = main[0], other[0]
            if any(e.get(k) for e in (main, other) for k in ('c', 'scan', 'scan_c', 'corrige_images', 'alternatives', 'sujet_extrait')):
                continue
            previous = (main.get('cl'), other.get('cl'))
            if r['corrige'] not in previous or any(cl not in (None, r['corrige']) for cl in previous):
                continue
            # Au second passage, le PDF alternatif peut être réindexé sans lien.
            # L'unique corrigé vérifié reste attaché à l'exemplaire principal.
            main['cl'] = r['corrige']
            docs = main.setdefault('documents', [])
            for doc in (dict(href=r['autre'], label=r['libelle']), *other.get('documents', [])):
                if not any(d['href'] == doc['href'] for d in docs):
                    docs.append(doc)
            entries[:] = [e for e in entries if e is not other]
    # Dix recueils vérifiés : les premières pages reproduisent exactement
    # l'énoncé et la dernière page est son corrigé. Ne jamais présenter le
    # recueil comme un second sujet, ni montrer les réponses en ouvrant l'énoncé.
    for r in json.loads(read('tools/sujets-avec-corrige-annexe.json')):
        propre, complet = r['sujet'], r['complet']
        assert meta[propre][0]==r['empreinte'] and meta[complet][0]==r['empreinte_complet'],r
        for (serie,matiere),es in records.items():
            if matiere!=r['matiere']: continue
            eligibles=[e for e in es if (e['y'],e['g'])==(r['annee'],r['groupe'])
                       and e.get('code') in (None,r['code']) and e.get('s') in (propre,complet)]
            combines=[e for e in eligibles if e['s']==complet]
            if not combines: continue
            nettoyes=[e for e in eligibles if e['s']==propre]
            if len(nettoyes)>1 or len(combines)>1 or any(e.get('scan') or e.get('corrige_images') for e in eligibles): continue
            main=(nettoyes or combines)[0]
            # Un extrait de lecture conserve l'identité de son PDF source :
            # les corrigés restent rattachés au même sujet et le compteur ne
            # comptabilise pas deux fois l'original et sa première page.
            extrait_lecture = r.get('extrait_lecture') is True
            main['s']=complet if extrait_lecture else propre
            main.setdefault('code',r['code'])
            docs=main.setdefault('documents',[])
            def garder(doc):
                if not any(d['href']==doc['href'] for d in docs):
                    docs.append(doc)
            garder(dict(href=complet,label=r.get('libelle_complet','Document d’origine : sujet et corrigé réunis (PDF)')))
            for e in combines:
                if e is main: continue
                for field in ('c','cl'):
                    h=e.get(field)
                    if not h: continue
                    if not main.get(field):
                        main[field]=h
                        if field=='c' and 'cn' in e: main['cn']=e['cn']
                    elif h!=main[field]:
                        garder(dict(href=h,label='Autre exemplaire du corrigé'))
                for field in ('series_note','sujet_extrait','n','edition'):
                    if not main.get(field) and e.get(field): main[field]=e[field]
                for d in e.get('documents',()): garder(d)
                for other in e.get('alternatives',()):
                    if other not in main.setdefault('alternatives',[]): main['alternatives'].append(other)
                es.remove(e)
            if extrait_lecture:
                main['sujet_extrait'] = propre
            if (redige := r.get('corrige_redige_pdf')):
                assert main.get('c') == redige, (serie, r['code'], main.get('c'))
                main['aide'] = 'Corrigé rédigé (non officiel)'
    # Les clés d’évaluation d’anglais vérifiées ne constituent pas des corrigés
    # pédagogiques. Retirer leurs liens de correction, sans supprimer les fichiers
    # ni perdre les versions complètes des sujets avec annexe.
    revisions_anglais=json.loads(read('tools/anglais-cles-retirees.json'))
    empreintes_anglais={}
    def empreinte_anglais(lien):
        u=urlsplit(lien or '')
        if u.scheme or u.netloc or not u.path:
            return None
        p=unquote(u.path)
        if p not in empreintes_anglais:
            f=Path(p)
            empreintes_anglais[p]=(meta[p][0] if p in meta else
                hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None)
        return empreintes_anglais[p]
    anciennes_cles=set()
    for cle in revisions_anglais['pdf']:
        assert empreinte_anglais(cle['ancien'])==cle['empreinte'],cle['ancien']
        anciennes_cles.add(cle['empreinte'])
    sujets_anglais={}
    for sujet in revisions_anglais['sujets']:
        assert empreinte_anglais(sujet['original'])==sujet['empreinte'],sujet['original']
        assert empreinte_anglais(sujet['lecture'])==sujet['empreinte_lecture'],sujet['lecture']
        sujets_anglais[sujet['empreinte']]=sujet
    rediges_anglais=defaultdict(list)
    for r in revisions_anglais['corriges']:
        assert empreinte_anglais(r['sujet'])==r['empreinte'],r['sujet']
        assert Path(urlsplit(r['corrige']).path).is_file(),r['corrige']
        rediges_anglais[r['empreinte']].append(r)
        if r.get('creer_fiche'):
            # L'ancienne clé orpheline n'était pas un sujet. Cette copie de
            # l'énoncé a été vérifiée sur les deux pages (code et séries).
            for serie in r['series']:
                es=records[serie,'anglais']
                if not any((e['y'],e['g'])==(r['annee'],r['groupe']) and
                           (empreinte_anglais(e.get('s'))==r['empreinte'] or
                            e.get('s') and e.get('code')==r['code']) for e in es):
                    es.append(dict(y=r['annee'],g=r['groupe'],s=r['sujet'],code=r['code'],cl=r['corrige']))
    codes_anglais_valides={r['corrige']:r['code'] for r in revisions_anglais['corriges']}
    for (serie,matiere),es in records.items():
        if matiere!='anglais':continue
        garder=[]
        for e in es:
            a_retirer=False
            for champ in ('c','cl'):
                if empreinte_anglais(e.get(champ)) in anciennes_cles:
                    e.pop(champ)
                    a_retirer=True
                    if champ=='c':
                        for fanion in ('aide','cn'):e.pop(fanion,None)
            if a_retirer:
                e.pop('document_en_premier',None)
                if e.get('seul') and not any(e.get(k) for k in ('s','c','cl','scan','documents')):
                    continue
            if 'documents' in e:
                e['documents']=[d for d in e['documents'] if not (
                    empreinte_anglais(d.get('href')) in anciennes_cles and
                    re.search(r'corrig|answer key|clé de correction',d['label'],re.I))]
                if not e['documents']:e.pop('documents')
            dig=empreinte_anglais(e.get('s'))
            copie=sujets_anglais.get(dig)
            if copie and (e['y'],e['g'])==(copie['annee'],copie['groupe']):
                e['sujet_extrait']=copie['lecture']
                original=dict(href=copie['original'],label='PDF d’origine (document complet)')
                if original not in e.setdefault('documents',[]):e['documents'].append(original)
            selection={r['corrige']:r['code'] for d in {dig,empreinte_anglais(e.get('sujet_extrait'))}
                       for r in rediges_anglais.get(d,()) if (e['y'],e['g'])==(r['annee'],r['groupe'])
                       and serie in r['series']}
            if len(selection)==1:
                lien,code=next(iter(selection.items()))
                if not e.get('c') and e.get('cl') in (None,lien):
                    e['cl'],e['code']=lien,code
            garder.append(e)
        es[:]=garder
    # Regrouper uniquement une transcription et sa copie PDF vérifiées
    # de la même épreuve. Le PDF de lecture et son corrigé restent principaux.
    retraits_anglais = {}
    for r in revisions_anglais['corriges']:
        t = r.get('transcription_equivalente')
        if not t: continue
        p = Path(t['sujet'])
        assert p.suffix == '.html'
        corps = read(p).partition('<body>')[2]
        assert r['code'] in corps and hashlib.sha256(corps.encode()).hexdigest() == t['empreinte_corps'], p
        assert set(t['series']).issubset(r['series']), p
        for serie in t['series']:
            es = records[serie,'anglais']
            filtres = [e for e in es if (e['y'],e['g']) == (r['annee'],r['groupe'])]
            pdf = [e for e in filtres if e.get('s') == r['sujet'] and e.get('cl') == r['corrige'] and e.get('code') == r['code']]
            html = [e for e in filtres if e.get('s') == t['sujet']]
            assert len(pdf) == 1 and len(html) <= 1, (serie,p)
            for e in html:
                assert not any(e.get(k) for k in ('c','cl','scan','scan_c','corrige_images','alternatives','documents')), (serie,p)
                es.remove(e)
            if t.get('retirer_transcription') is True:
                retraits_anglais[t['sujet']] = r['sujet']
                pdf[0]['documents'] = [d for d in pdf[0].get('documents',[]) if d.get('href') != t['sujet']]
            else:
                doc = dict(href=t['sujet'],label='Autre lecture : transcription non officielle (HTML)')
                if doc not in pdf[0].setdefault('documents',[]): pdf[0]['documents'].append(doc)
    # Empêcher le rapprochement de la session normale et des sujets de remplacement.
    # Chaque PDF et chaque énoncé touché a été relu et est identifié par empreinte.
    for r in transcriptions_document:
        for reference in r.get('pdf_a_conserver', ()):
            pdf = reference['pdf']
            assert hashlib.sha256(Path(pdf).read_bytes()).hexdigest() == r['pdf_autre_epreuve'][pdf], pdf
            for serie in r['series_catalogue']:
                corpus = records[serie,r['matiere']]
                for fiche in list(corpus):
                    if fiche.get('c') != pdf or fiche.get('code') == reference['code']:
                        continue
                    p = fiche.get('s')
                    if not p:
                        # Le corrigé seul sera représenté avec son code ci-dessous.
                        assert not any(fiche.get(k) for k in ('cl','scan','documents')), (serie,pdf)
                        corpus.remove(fiche)
                        continue
                    assert p in reference['sources'], (serie,p,pdf)
                    assert (fiche['y'],fiche['g']) == (r['annee'],r['groupe']), (serie,p,pdf)
                    assert hashlib.sha256(read(p).partition('<body>')[2].encode('utf-8')).hexdigest() == reference['sources'][p], p
                    for champ in ('c','cn','aide','document_en_premier'):
                        fiche.pop(champ,None)
    # Les transcriptions corrigées sont appariées après la fusion automatique.
    # Leur chemin exact, leur empreinte et leur session évitent les homonymes.
    for r in transcriptions_document:
        if not (corrige := r.get('corrige')):
            # Un sujet transcrit peut avoir un PDF source exact vérifié, tout en
            # conservant le corrigé déjà relié et le statut de la transcription.
            if r.get('references'):
                p = Path(r['sujet'])
                assert p.is_file() and p.suffix == '.html'
                assert hashlib.sha256(read(p).partition('<body>')[2].encode('utf-8')).hexdigest() == r['empreinte_corps'], p
                assert all(urlsplit(ref['href']).scheme == 'https' for ref in r['references']), p
                matches = [e for (serie, matiere), entries in records.items()
                           if matiere == r['matiere'] for e in entries
                           if (e.get('s'), e['y'], e['g']) == (r['sujet'], r['annee'], r['groupe'])]
                assert matches, p
                for e in matches:
                    assert e.get('code') in (None, r['code']), (p, e.get('code'))
                    for reference in r['references']:
                        if reference not in e.setdefault('documents', []): e['documents'].append(reference)
            continue
        p = Path(r['sujet'])
        assert p.suffix == '.html' and hashlib.sha256(read(p).partition('<body>')[2].encode('utf-8')).hexdigest() == r['empreinte_corps'], p
        assert p.is_file() and Path(corrige).is_file()
        for serie in r['series_catalogue']:
            fiches = [e for e in records[serie,r['matiere']] if
                      e.get('s') == r['sujet'] and (e['y'],e['g']) == (r['annee'],r['groupe'])]
            if (v := r.get('homonyme_verifie')):
                autres = [e for e in records[serie,r['matiere']]
                          if (e.get('s'),e.get('code'),e['y'],e['g']) == (v['sujet'],r['code'],r['annee'],r['groupe'])]
                assert len(autres) == 1 and autres[0].get('c') == v['corrige'], (serie,p)
                autres[0]['series_note'] = v['note']
                if (autres[0].get('aide') or '').startswith('LV1'):
                    autres[0].pop('aide')
            if not fiches and serie in r.get('series_ajoutees', []):
                corpus = records[serie,r['matiere']]
                assert all(e.get('code') != r['code'] or v and e.get('s') == v['sujet'] for e in corpus), (serie,p)
                nouvelle = dict(y=r['annee'],g=r['groupe'],s=r['sujet'],
                                aide=r.get('libelle_sujet','Transcription partielle non officielle'))
                corpus.append(nouvelle)
                fiches = [nouvelle]
            assert len(fiches) == 1, (serie,p)
            fiche = fiches[0]
            # Détacher une confusion LV1/LV2 vérifiée sans modifier le PDF
            # ni promouvoir le corrigé d’une autre épreuve en référence.
            if (ancien := fiche.get('c')) and (pdfs := r.get('pdf_autre_epreuve')):
                assert ancien in pdfs, (serie,p,ancien)
                assert hashlib.sha256(Path(ancien).read_bytes()).hexdigest() == pdfs[ancien], (serie,p,ancien)
                for champ in ('c','cn','aide','document_en_premier'):
                    fiche.pop(champ,None)
            assert not fiche.get('c') and fiche.get('cl') in (None,corrige), (serie,p)
            if (code := r.get('code')):
                assert fiche.get('code') in (None,code), (serie,p)
                fiche['code'] = code
            else:
                # Si l’en-tête du sujet est illisible ou absent, le corps et les
                # deux entrées exactes permettent l’appariement sans inventer de code.
                assert not r.get('series_ajoutees'), p
            fiche['cl'] = corrige
            if r.get('partiel') is True:
                fiche['corrige_partiel'] = True
            if (note := r.get('series_notes', {}).get(serie)):
                assert fiche.get('series_note') in (None,note), (serie,p)
                fiche['series_note'] = note
            for reference in r.get('references', ()):
                assert urlsplit(reference['href']).scheme == 'https', (serie,p)
                if reference not in fiche.setdefault('documents',[]):fiche['documents'].append(reference)
        # Le PDF d’une autre épreuve est conservé comme corrigé seul, pas
        # rattaché à un énoncé de même année/groupe dont le code est différent.
        for reference in r.get('pdf_a_conserver', ()):
            pdf = reference['pdf']
            assert hashlib.sha256(Path(pdf).read_bytes()).hexdigest() == r['pdf_autre_epreuve'][pdf], pdf
            for serie in r['series_catalogue']:
                corpus = records[serie,r['matiere']]
                correspondances = [e for e in corpus if e.get('code') == reference['code']]
                if correspondances:
                    assert len(correspondances) == 1 and correspondances[0].get('c') == pdf, (serie,pdf)
                    continue
                assert not any(e.get('c') == pdf for e in corpus), (serie,pdf)
                corpus.append(dict(y=r['annee'],g=r['groupe'],code=reference['code'],c=pdf,
                                   aide='Corrigé PDF · '+reference['libelle']+' · '+reference['code'],
                                   series_note=reference['libelle']))
    def url(page,target):
        u=urlsplit(target)
        if u.scheme or u.netloc: return target
        p=quote(os.path.relpath(u.path,Path(page).parent),safe='/')
        return p+('?' + u.query if u.query else '')+('#'+u.fragment if u.fragment else '')

    def assets(page):
        return f'<link rel="stylesheet" href="{url(page,"annales-ui.css?v=319")}"><script defer src="{url(page,"annales-ui.js?v=323")}"></script>'

    def with_assets(page,h):
        h=re.sub(r'<link rel="stylesheet" href="[^"]*annales-ui\.css(?:\?[^\"]*)?"><script defer src="[^"]*annales-ui\.js(?:\?[^\"]*)?"></script>',lambda _:assets(page),h,count=1)
        if 'annales-ui.css' not in h:
            if '</head>' in h: h=h.replace('</head>',assets(page)+'</head>',1)
            else: h=h.replace('<body>',assets(page)+'<body>',1)
        return h

    # Séparation S1A / S2A (demande d'Ousmane, 2026-12-20) : deux entités
    # distinctes, S1A proche de S1, S2A proche de S2. Chaque épreuve est
    # réaffectée selon les séries imprimées sur son en-tête, jamais devinée :
    # note de séries de la fiche, registre des sujets communs vérifiés
    # (champ printed), registre des transcriptions (series_imprimees).
    # Sans mention distinguant S1A et S2A, l'épreuve reste commune aux deux
    # (français et civilisation S1A-S2A, matières littéraires communes).
    # Les fiches de révision restent partagées, sans duplication.
    imprimees_communs = {}
    for regle in json.loads(read('tools/sujets-communs-verifies.json'))['liaisons']:
        if 's1a-s2a' in regle['series']:
            cible = tuple(x.lower() for x in regle['printed'] if x in ('S1A', 'S2A'))
            if cible:
                imprimees_communs[(regle['matter'], regle['subject'])] = cible
                if regle.get('code'):
                    imprimees_communs[(regle['matter'], regle['code'])] = cible
    imprimees_transcrits = {}
    for regle in transcriptions_document:
        cible = tuple(x.lower() for x in regle.get('series_imprimees', ()) if x in ('S1A', 'S2A'))
        if cible:
            imprimees_transcrits[regle['sujet']] = cible
    def series_sa(matiere, e):
        note = e.get('series_note', '')
        exacte = re.fullmatch(r'Séries? : (S1A|S2A)', note)
        if exacte:
            return (exacte[1].lower(),)
        if 'S1A' in note or 'S2A' in note:
            return tuple(x for x in ('s1a', 's2a') if x.upper() in note)
        for cle in ((matiere, e.get('s')), (matiere, e.get('code'))):
            if cle in imprimees_communs:
                return imprimees_communs[cle]
        if e.get('s') in imprimees_transcrits:
            return imprimees_transcrits[e['s']]
        return ('s1a', 's2a')
    import copy as _copy_sa
    for (serie, matiere), entrees in list(records.items()):
        if serie != 's1a-s2a':
            continue
        for e in entrees:
            for cible in series_sa(matiere, e):
                copie = _copy_sa.deepcopy(e)
                # La note « Séries : S1A » devient inutile dans la vue séparée.
                if re.fullmatch(r'Séries? : (S1A|S2A)', copie.get('series_note', '')):
                    copie.pop('series_note')
                records[cible, matiere].append(copie)
        del records[serie, matiere]
    # Les règles de promotion des PDF rapatriés nomment encore l'ancienne
    # entité combinée : les traduire vers les séries séparées où la fiche
    # a réellement été réaffectée, sinon la promotion ne trouve plus la
    # fiche et le déploiement échoue.
    for regle in rapatries:
        if 's1a-s2a' not in regle['series']:
            continue
        cibles = [s for s in ('s1a', 's2a')
                  if any((e.get('s'), e.get('y'), e.get('g')) ==
                         (regle['sujet'], regle['annee'], regle['groupe'])
                         for e in records.get((s, regle['matiere']), ()))]
        assert cibles, regle
        regle['series'] = [s for s in regle['series'] if s != 's1a-s2a'] + cibles
    print('S1A/S2A séparées selon les séries imprimées sur les en-têtes.')

    # En-tête imprimé : uniquement les corrigés HTML rattachés au catalogue final.
    # Une ancre délimite une épreuve d’un recueil ; ne jamais y mélanger les sessions.
    doc_pages={Path(q) for q in glob_corriges()}
    doc_entetes=defaultdict(lambda: defaultdict(list))
    for (serie,matiere),entries in records.items():
        for e in entries:
            link=urlsplit(e.get('cl') or '')
            if link.scheme or link.netloc or not link.path.endswith('.html'):
                continue
            q=Path(link.path)
            doc_pages.add(q)
            doc_entetes[q][unquote(link.fragment)].append((serie,matiere,e))
    titres_pdf={}
    def titre_pdf(s):
        # Lecture bornée à l'en-tête de la première page ; aucun OCR deviné.
        if not s or s not in meta:
            return ''
        if s not in titres_pdf:
            brut=subprocess.run(['pdftotext','-layout','-f','1','-l','1',s,'-'],
                                 capture_output=True,check=False).stdout.decode(errors='replace')
            haut='\n'.join(brut.splitlines()[:12])
            titres_pdf[s]=haut if re.search(r'OFFICE DU BACCALAUR[ÉE]AT',haut,re.I) else ''
        return titres_pdf[s]
    def champ_pdf(e, kind):
        haut=titre_pdf(e.get('s'))
        if kind=='code':
            y=str(e.get('y',''))
            # Anciens sujets : « 09 G 24 A 01 ». L’année doit correspondre.
            if not re.fullmatch(r'(?:19|20)[0-9]{2}',y):
                return None
            trouvés={re.sub(r'[ \t]+',' ',c) for c in re.findall(
                rf'(?<![A-Z0-9])(?:{y}|{y[-2:]})[ \t]+G[ \t]*[0-9]{{2}}[ \t]+[A-Z][ \t]*[0-9]{{2}}(?![A-Z0-9])',haut)}
            return next(iter(trouvés)) if len(trouvés)==1 else None
        groupes=set(re.findall(r'[EÉ]preuve[ \t]+du[ \t]+([12])(?:er|ère|e|ème|eme)[ \t]+groupe',haut,re.I))
        return GROUP[int(next(iter(groupes)))] if len(groupes)==1 else None
    def entetes_doc(page, index=doc_entetes, relatif=None):
        result={}
        for ancre, lignes in index.get(page,{}).items():
            # Les séries sont les rattachements du site, pas un coefficient ni
            # une extrapolation aux séries voisines à partir d’un nom de fichier.
            def serie_affichee(s,e):
                variante=re.fullmatch(r'Séries? : (S1A|S2A)',e.get('series_note',''))
                return variante[1] if s=='s1a-s2a' and variante else label(s)
            d=dict(series=list(dict.fromkeys(serie_affichee(s,e) for s,_,e in sorted(lignes,key=lambda r:r[0]))))
            for nom, valeurs in (
                ('matiere',{matlabel(m) for _,m,_ in lignes}),
                ('annee',{e.get('y') for _,_,e in lignes}),
                ('groupe',{GROUP.get(e.get('g')) if e.get('g') else champ_pdf(e,'groupe') for _,_,e in lignes}),
            ):
                if len(valeurs)==1 and (valeur:=next(iter(valeurs))):
                    d[nom]=valeur
            sujets={e.get('s') for _,_,e in lignes if e.get('s')}
            def code_fiable(e):
                cs=meta.get(e.get('s'),(None,[]))[1]
                candidat=e.get('code') or (cs[0] if len(cs)==1 else champ_pdf(e,'code'))
                if candidat and re.fullmatch(r'[A-Z0-9][A-Z0-9 -]{4,36}',candidat,re.I):
                    return candidat
                return None
            codes={code_fiable(e) for _,_,e in lignes}
            if len(codes)==1 and (code:=next(iter(codes))):
                d['code']=code
            # Ne pas choisir arbitrairement un énoncé lorsque l'URL est partagée
            # entre des fichiers différents. Les liens préexistants sont conservés.
            if len(sujets)==1:
                sujet=next(iter(sujets))
                u=urlsplit(sujet)
                if not u.scheme and not u.netloc and u.path.endswith('.pdf'):
                    d['sujet']=url(relatif or page,sujet)
            code_verifie=codes_anglais_valides.get(str(page)+('#'+ancre if ancre else ''))
            if code_verifie:
                d['code']=code_verifie
            result[ancre]=d
        return result
    # Une partie des corrigés rédigés est lue en PDF. Décorer uniquement le
    # lecteur, sans modifier les octets, les URL ni les documents officiels.
    pdf_rediges=defaultdict(lambda: defaultdict(list))
    pdf_statut={}
    def redige_non_officiel(p):
        if p not in pdf_statut:
            entete=subprocess.run(['pdftotext','-layout','-f','1','-l','1',str(p),'-'],
                                  capture_output=True,check=False).stdout.decode(errors='replace')
            haut=' '.join(' '.join(entete.splitlines()[:32]).split())
            pdf_statut[p]=bool(re.search(r'corrig[ée]\s+r[ée]dig[ée]\s*[—–:-]?\s*non officiel',haut,re.I))
        return pdf_statut[p]
    for (serie,matiere),entries in records.items():
        for e in entries:
            for field in ('c','cl'):
                link=urlsplit(e.get(field) or '')
                q=Path(link.path)
                if (link.scheme or link.netloc or q.parts[:2]!=('corrections','pdf')
                        or q.suffix.lower()!='.pdf' or not q.is_file() or not redige_non_officiel(q)):
                    continue
                pdf_rediges[q][unquote(link.fragment)].append((serie,matiere,e))
    cartouches={str(q):entetes_doc(q,pdf_rediges,Path('index.html')) for q in sorted(pdf_rediges)}
    # Énoncé de maths 2019 : en-tête lisible, distinct des anciennes routes.
    exemple='corrections/pdf/Redige-maths-LA-2019-g1--c.pdf'
    sujet='maths/l1/2019_g1_sujet.pdf'
    if (exemple in cartouches and cartouches[exemple].get('',{}).get('sujet')==sujet
            and meta.get(sujet,(None,))[0]=='d2784651286d63f836998013c3d24bc576a31ce8cdd53a0b8cbd0f37db2db2c2'):
        cartouches[exemple][''].update(series=['L1a','L1b','L’1','LA'],code='01-19 G 22 A-20')
    write('corrections/entetes-pdf-rediges.json',json.dumps(cartouches,ensure_ascii=False,separators=(',',':'))+'\n')
    for q in sorted(doc_pages):
        if not q.is_file() or q.name.startswith('Index-'): continue
        h=read(q)
        css=url(q,'corrections/document.css?v=323'); js=url(q,'corrections/document.js?v=326')
        av=h
        h,ncss=re.subn(r'''(href=["'])[^"']*\bdocument\.css(?:\?[^"']*)?(?=["'])''',lambda m:m[1]+css,h,count=1)
        h,njs=re.subn(r'''(src=["'])[^"']*\bdocument\.js(?:\?[^"']*)?(?=["'])''',lambda m:m[1]+js,h,count=1)
        tags=('' if ncss else f'<link rel="stylesheet" href="{css}">')+('' if njs else f'<script defer src="{js}"></script>')
        h=re.sub(r'<script type="application/json" id="annales-entetes">.*?</script>', '', h, count=1, flags=re.S)
        # Un sujet transcrit n'est pas un corrigé : pas d'en-tête corrigé.
        entetes_q = entetes_doc(q) if q in doc_entetes and 'annales-sujet-transcrit' not in h else None
        seul_scan=next((r for r in scan_corriges.values() if r['sujet'] is None and r['corrige']==str(q)),None)
        if seul_scan:
            # Aucun PDF du sujet : références imprimées, relevées sur les images.
            entetes_q={'':dict(series=seul_scan['series_imprimees'],matiere='Mathématiques',annee=seul_scan['annee'],
                               groupe=GROUP[seul_scan['groupe']],code=seul_scan['code'],
                               sujet=f"../sujets.html?ser=s2&g={seul_scan['groupe']}&y={seul_scan['annee']}")}
        if entetes_q is None:
            # Jumeau HTML d'un corrigé rédigé PDF déjà cartouché : reprendre
            # ses références vérifiées (séries, matière, année, groupe, code).
            jumeau = cartouches.get('corrections/pdf/' + q.name.replace('.html', '.pdf'))
            if jumeau:
                entetes_q = {a: dict(d) for a, d in jumeau.items()}
                for d in entetes_q.values():
                    if d.get('sujet'):
                        d['sujet'] = url(q, d['sujet'])
        if entetes_q is not None:
            if 'name="annales-corrige-redige"' not in h:
                tags+='<meta name="annales-corrige-redige" content="1">'
            # Règle d'affichage : tout corrigé rédigé porte le logo du site,
            # jamais l'en-tête « Office du Baccalauréat ».
            if 'name="annales-corrige-marque"' not in h:
                tags+='<meta name="annales-corrige-marque" content="1">'
            code_page = re.search(r'<meta name="code-epreuve" content="([^"]+)">', h)
            if code_page:
                for d in entetes_q.values():
                    d.setdefault('code', code_page[1])
            donnees=json.dumps(entetes_q,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
            tags+=f'<script type="application/json" id="annales-entetes">{donnees}</script>'
        if not tags:
            if h!=av:write(q,h)
            continue
        if '</head>' in h: h=h.replace('</head>',tags+'</head>',1)
        else: h=re.sub(r'(<meta\s+name="viewport"[^>]*>)',lambda m:m[1]+tags,h,count=1) if re.search(r'<meta\s+name="viewport"',h) else h.replace('<title>',tags+'<title>',1)
        write(q,h)
    retraits = {}
    if rapatries:
        promotion = runpy.run_path('tools/pdf_officiels_rapatries.py')
        promotion['appliquer'](records, rapatries)
        retraits = promotion['retirer_transcriptions'](records, rapatries)
    # Espagnol LV2 2012 : conserver également le PDF de trois pages intact.
    es2012_archive='documents-externes/espagnol-lv2-2012-g1-archive-sujet-corrige.pdf'
    assert hashlib.sha256(Path(es2012_archive).read_bytes()).hexdigest()=='9db8160d57dbd50916f51a04a757598764438b2cdf17e36b79c5e484c3eccb51'
    for serie in ('l1','l2'):
        exact=[e for e in records[serie,'espagnol'] if (e.get('s'),e.get('y'),e.get('g'),e.get('code'))==('espagnol/l1/2012_g1_lv2_sujet.html',2012,1,'12 G 14 A 01')]
        assert len(exact)==1,(serie,exact)
        e=exact[0]
        doc=dict(href=es2012_archive,label='Archive d’origine intégrale (PDF, sujet 2 pages + barème 1 page)')
        if not any(d.get('href')==doc['href'] for d in e.setdefault('documents',[])):
            e['documents'].append(doc)
    # Les archives LV2 de russe/italien sont aussi utiles en L’1, où le
    # sujet et la correction rédigée identiques étaient déjà présents. Garder
    # la rédaction principale : le PDF de russe 2019 a un autre code et
    # deux items de grammaire différents.
    lv2_commun = {
        'documents-externes/russe-lv2-2019-g1-corrige-office.pdf',
        'documents-externes/russe-lv2-2020-g1-corrige-office.pdf',
        'documents-externes/italien-lv2-2018-g1-corrige-office.pdf',
        'documents-externes/italien-lv2-2019-g1-corrige-office.pdf',
        'documents-externes/italien-lv2-2020-g1-corrige-office.pdf',
        'documents-externes/russe-l-2017-g1-lv2-corrige-office.pdf',
        'documents-externes/russe-l-2018-g1-lv2-corrige-office.pdf',
        'documents-externes/russe-l-2021-g1-lv2-corrige-office.pdf',
        'documents-externes/italien-l-2017-g1-lv2-corrige-office.pdf',
        'documents-externes/italien-l-2021-g1-lv2-corrige-office.pdf',
    }
    for r in rapatries:
        if r['pdf'] not in lv2_commun:
            continue
        for e in records.get(('l1',r['matiere']),[]):
            if (e.get('s'),e.get('y'),e.get('g'),e.get('code')) != (r['sujet'],r['annee'],r['groupe'],r['code']):
                continue
            if e.get('cl') != r.get('corrige_redige') or not e.get('cl'):
                continue
            libelle_doc = r.get('libelle') or r.get('aide_corrige') or 'Corrigé de référence (PDF, copie web archivée)'
            doc = dict(href=r['pdf'],label=libelle_doc)
            if not any(d.get('href')==doc['href'] for d in e.setdefault('documents',[])):
                e['documents'].append(doc)
    # Relier les nouveaux originaux de remplacement aux séries imprimées,
    # lorsque les parcours correspondants existent déjà (pas de nouvelle matière).
    # Fiche copiée à l’identique, sans changer l'épreuve ni son corrigé.
    for src, dst, mat, group, code, name in (
        ('l2','l1','italien',3,'2020 G 15 A R','italien-lv2-2020-remplacement-g1-sujet.pdf'),
        ('l2','l1','russe',3,'2020 G 17 A R','russe-lv2-2020-remplacement-g1-sujet.pdf'),
        ('l1','la','maths',3,'2020 G 22 AR','maths-l-2020-remplacement-g1-sujet.pdf'),
        ('l1','la','maths',4,'2020 G 22 BR','maths-l-2020-remplacement-g2-sujet.pdf'),
    ):
        src_rows=records.get((src,mat),[])
        dst_rows=records.get((dst,mat))
        if dst_rows is None:
            continue
        path='documents-externes/'+name
        matches=[e for e in src_rows if (e.get('y'),e.get('g'),e.get('code'),e.get('s'))==(2020,group,code,path)]
        assert len(matches)==1,(src,mat,name,matches)
        if not any((e.get('y'),e.get('g'),e.get('code'))==(2020,group,code) or e.get('s')==path for e in dst_rows):
            dst_rows.append(json.loads(json.dumps(matches[0])))
            dst_rows.sort(key=lambda e:(-e['y'],e['g']))
    # PC S2 remplacement 2020 : p. 1 du corrigé imprime le code S1,
    # les p. 2–5 et les cinq exercices correspondent bien au sujet S2.
    for e in records.get(('s2','physique'),[]):
        if (e.get('s'),e.get('c'))==('documents-externes/physique-s2-2020-remplacement-g1-sujet.pdf','documents-externes/physique-s2-2020-remplacement-g1-corrige.pdf'):
            e['aide']='Corrigé officiel (PDF) · en-tête divergent p. 1 (18 au lieu de 27), contenu S2 concordant'
    assert not retraits.keys() & retraits_anglais.keys()
    for e in (fiche for fiches in records.values() for fiche in fiches):
        assert e.get('s') not in retraits_anglais, e
        if e.get('documents'):
            e['documents'] = [d for d in e['documents'] if d.get('href') not in retraits_anglais]
    retraits.update(retraits_anglais)
    # SVT 2021 normal : le corrigé PDF de même code peut être retrouvé
    # automatiquement pendant la collecte. Les deux versions PDF inversent
    # les pressions systolique/diastolique p. 3 ; conserver la réécriture
    # pédagogique en premier, et les versions originales en complément.
    corrige_svt_2021 = 'documents-externes/svt-s2-s2a-s4-s5-2021-g1-corrige.pdf'
    redige_svt_2021 = 'corrections/svt-s2-2021-g1-redige.html'
    for (serie, matiere), entries in records.items():
        if matiere != 'svt': continue
        for e in entries:
            if (e.get('s'), e['y'], e['g'], e.get('code')) != ('svt/s2/2021_g1_sujet.html', 2021, 1, '21G28NA0154'):
                continue
            assert Path(redige_svt_2021).is_file()
            assert e.get('cl') in (None, redige_svt_2021), (serie, e)
            e['cl'] = redige_svt_2021
            if e.get('c') == corrige_svt_2021:
                assert hashlib.sha256(Path(corrige_svt_2021).read_bytes()).hexdigest() == 'b5328fd469801476e68cf853ebf6b7eb6f14d31b5a29c24c98faa6e389f30d93'
                doc = {'href':corrige_svt_2021, 'label':'Autre version du corrigé d’origine (PDF, 6 pages ; même inversion p. 3)'}
                if doc not in e.setdefault('documents', []): e['documents'].append(doc)
                for k in ('c','cn','document_en_premier','aide'):
                    e.pop(k, None)
    # Français L 2025 G2 : original officiel retrouvé sur le site de l'Office.
    # Conserver la transcription de Claude et le corrigé rédigé, qui expliquent
    # notamment le décalage imprimé entre les huit questions et les neuf réponses.
    fr2025_corrige='documents-externes/francais-l-2025-g2-corrige-officiel.pdf'
    fr2025_transcrit='francais/l1/2025_g2_corrige.pdf'
    assert hashlib.sha256(Path(fr2025_corrige).read_bytes()).hexdigest() == '8fdaec87c383ba921adc88a33f2edd9fdbc1dfa39b1d45627a41a15ac396b68b'
    assert hashlib.sha256(Path(fr2025_transcrit).read_bytes()).hexdigest() == '4164fd54641e8a82fcab260bc0f7d731df09b6b2beaa9d7ee978ac5d509276f2'
    for serie in ('l1','l2'):
        exact=[e for e in records[serie,'francais'] if (e['y'],e['g'],e.get('code'))==(2025,2,'2025GL01NB0106')]
        assert len(exact)==1, (serie,'français L 2025 G2',exact)
        e=exact[0]
        assert e.get('s') and hashlib.sha256(Path(e['s']).read_bytes()).hexdigest() == '191789626ff5342a378ba3028c2cf03a3a79e64aa8ea163ded8be5b13977fb00', (serie,e)
        if e.get('c') not in (None,fr2025_transcrit,fr2025_corrige):
            # Une correction différente ne doit jamais être écrasée.
            continue
        e['c']=fr2025_corrige
        e.pop('cn',None)
        e.pop('document_en_premier',None)
        e['aide']='Corrigé officiel Office du Bac (PDF, 2 pages ; numérotation décalée à partir de la question 5)'
        doc=dict(href=fr2025_transcrit,label='Transcription du corrigé officiel avec repères de numérotation (conservée)')
        if not any(d.get('href')==doc['href'] for d in e.setdefault('documents',[])):
            e['documents'].append(doc)

    # Les originaux des captures CDX de l’Office du Bac sont ajoutés
    # seulement après les règles historiques de promotion, sans confondre
    # niveaux de langue, sessions ni corrigés antérieurs.
    archives_office = runpy.run_path('tools/archives-office-cdx.py')
    retraits_cdx = archives_office['appliquer'](records, archives_office['charger']())
    assert not retraits.keys() & retraits_cdx.keys()
    retraits.update(retraits_cdx)

    revision = runpy.run_path('tools/fiches-revision.py')
    fiches = revision['charger']()
    def retirer_carte_anglais_2021_redondante():
        # Une reprise tardive des sujets d'anglais peut laisser la carte du
        # corrigé seul, même lorsque ce même corrigé est désormais associé
        # au PDF exact. Ne retirer que la carte strictement redondante de 2021,
        # et uniquement si le couple vérifié est bien présent dans la série.
        for r in revisions_anglais['corriges']:
            if r['code'] not in ('21G33NA0159', '21G12NA0138'):
                continue
            for serie in r['series']:
                es = records.get((serie, 'anglais'), [])
                if any((e['y'], e['g'], e.get('s'), e.get('cl'), e.get('code')) ==
                       (r['annee'], r['groupe'], r['sujet'], r['corrige'], r['code']) for e in es):
                    orphelin = dict(y=r['annee'], g=r['groupe'], cl=r['corrige'], seul=True)
                    es[:] = [e for e in es if e != orphelin]
    retirer_carte_anglais_2021_redondante()
    runpy.run_path('tools/corriges_officiels_seuls.py')['appliquer'](records)
    # Les anciens catalogues comptent certaines épreuves de remplacement 2021
    # au premier groupe historique. Une mention visible évite de les confondre
    # avec les sujets de session normale, sans modifier ce classement ni les
    # compteurs historiques. Les codes sont ceux des épreuves vérifiées.
    langues_2021={
        'allemand': {'21G06NA013201':(1,'normale'),'21G06RA013201':(1,'de remplacement'),
                     '21G11NA013701':(2,'normale'),'21G11RA013701':(2,'de remplacement')},
        'anglais': {'21G12NA0138':(2,'normale')},
        'arabe': {'21G08NA0134':(1,'normale'),'21G08RA0134':(1,'de remplacement'),'21G13RA0139':(2,'de remplacement')},
        'espagnol': {'21G09NA0135':(1,'normale'),'21G09RA0135':(1,'de remplacement'),
                     '21G14NA0140':(2,'normale'),'21G14RA0140':(2,'de remplacement')},
        'italien': {'21G16RA014201':(2,'de remplacement'),'21G16NA0142':(2,'normale')},
        'portugais': {'21G10N013601':(1,'normale'),'21G10R0136':(1,'de remplacement'),
                      '21G16NA0141':(2,'normale'),'21G16RA0141':(2,'de remplacement')},
        'russe': {'21G17RA0143':(2,'de remplacement'),'21G17NA0143':(2,'normale')},
    }
    # Deux épreuves ordinaires historiques sont dépourvues de code dans
    # l'index, mais le PDF hébergé porte bien le code NA et les séries L'1/L2.
    normales_2021={
        'italien/l2/2021_g1_sujet.pdf':('21G16NA0142','0c8a37c6ffdcf4ea6df535dcd617dbd64cc69a99052f74c69fb2dad002524cf0'),
        'russe/l2/2021_g1_sujet.pdf':('21G17NA0143','0e4e5aade4ca3511a58eafebaadd56e5aef727a62e9916f94204d93e7529f8fc'),
    }
    for (serie, matiere), entries in records.items():
        if serie not in ('l1','l2') or matiere not in langues_2021:
            continue
        for e in entries:
            if e.get('y') != 2021 or e.get('g') not in (1,3):
                continue
            code=re.sub(r'[^A-Z0-9]','',str(e.get('code') or '').upper())
            if not code and e.get('s') in normales_2021:
                code,sha=normales_2021[e['s']]
                assert hashlib.sha256(Path(e['s']).read_bytes()).hexdigest()==sha,e['s']
            if code not in langues_2021[matiere]:
                continue
            lv,session=langues_2021[matiere][code]
            note=e.get('series_note') or ''
            if re.search(r'session\s+(?:normale|ordinaire|de remplacement)',note,re.I):
                continue
            prefix=f'LV{lv} · Session {session}'
            if not e.get('code'):
                prefix+=f' · Code {code}'
            e['series_note']=prefix+(' · '+note if note else '')
    # Séries non prioritaires : matières voisines regroupées dans un seul onglet.
    # Chaque document garde son étiquette d’origine (champ « edition »).
    for (s_src,m_src),(m_dst,lib_src,lib_dst) in FUSIONS.items():
        src=records.pop((s_src,m_src),[])
        if not src: continue
        dst=records[s_src,m_dst]
        for e in dst: e.setdefault('edition',lib_dst)
        for e in src:
            e=dict(e); e['edition']=lib_src; dst.append(e)
        dst.sort(key=lambda e:(-e['y'],e['g'],e.get('edition','')))
        for pg in [q for q,v in config.items() if (v[3],v[4])==(s_src,m_src)]:
            del config[pg]
            pages_fusionnees[pg]=(s_src,m_dst)
    for pg,(s_,m_) in pages_fusionnees.items():
        write(str(pg),'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Page regroupée</title><meta http-equiv="refresh" content="0;url=../'+m_+'/index.html"><link rel="canonical" href="../'+m_+'/index.html"><p><a href="../'+m_+'/index.html">Cette matière est regroupée ici.</a></p></html>')
    retirer_hg_l2_2025_orpheline(records)
    for p,(h,a,b,s,m) in config.items():
        entries=records.get((s,m),[])
        if m=='histoire-geographie': entries=sorted(entries+records.get((s,'histoire'),[]),key=lambda e:(-e['y'],e['g']))
        data=[{k:(url(p,v) if k in ('s','c','cl','sujet_extrait') else v) for k,v in e.items()} for e in entries]
        for e in data:
            if e.get('documents'):
                e['documents'] = [dict(doc,href=url(p,doc['href'])) for doc in e['documents']]
        h=h[:a]+json.dumps({s:data},ensure_ascii=False).replace('</','<\\/')+h[b:]
        h=re.sub(r'var SER\s*=.*?;', 'var SER='+json.dumps(s)+';', h,count=1)
        h=re.sub(r'var G\s*=.*?;', 'var G=Number(new URLSearchParams(location.search).get("g") ?? (DATA[SER].find(e=>e.g===1)||DATA[SER][0]||{g:1}).g);',h,count=1)
        ttl=f'Annales du Bac {label(s)} – {TITRES_FUSION.get((s,m),matlabel(m))}'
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
        is_philo_l2=(s,m)==('l2','philosophie')
        if is_philo_l2:
            # La liste principale contient les mêmes sujets, corrections et suppléments.
            h=re.sub(r'<!-- Début catalogue PDF -->.*?<!-- Fin catalogue PDF -->','',h,count=1,flags=re.S)
        h=re.sub(r'^var G=.*?;$',lambda q:q[0].replace('var G=Number(', 'var G=(new URLSearchParams(location.search).get("g")==="all")?"all":Number(',1),h,count=1,flags=re.M)
        if '// Annales : interface commune' in h:
            a0=h.index('// Annales : interface commune'); b0=h.index('</script>',a0)
            h=h[:a0]+interface(h[a0:b0], editions=(s,m)==('la','philosophie') or any(e.get('edition') for e in entries) and (s,m) in TITRES_FUSION, supplements=any(e.get('documents') for e in entries), series_notes=any(e.get('series_note') for e in entries), all_groups=True, s2_corrections=True)+h[b0:]
        else:
            a0=h.index('function L()'); b0=h.index('</script>',a0)
            h=h[:a0]+interface(h[a0:b0], editions=(s,m)==('la','philosophie') or any(e.get('edition') for e in entries) and (s,m) in TITRES_FUSION, supplements=any(e.get('documents') for e in entries), series_notes=any(e.get('series_note') for e in entries), all_groups=True, s2_corrections=True)+h[b0:]
        if 'id="pt-ann"' in h:
            h=re.sub(r"^  h\+='<div class=\"secs\"'?.*?\[\[\"ann\",\"📄 Annales du Bac\"\]\]\.map.*?\n",'',h,flags=re.M)
        h=revision['inserer'](h,p,m,fiches,url,matlabel)
        h=revision['habiller_exercices'](h,p,m,fiches,url)
        h=revision['unifier_tete'](h,p,s,url,label)
        write(p,with_assets(p,h))

    css=re.search(r'<style>(.*?)</style>',read('annees/index.html'),re.S)[1]
    year_index=defaultdict(list)
    panel={}
    pages_matiere={(s,m):str(p) for p,(_,_,_,s,m) in config.items()}
    for s in ('s1','s2'):
        pages_matiere[s,'maths']=f'{s}/maths/index.html'
    for m in ('italien','russe'):
        pages_matiere['l1',m]=f'l1/{m}/index.html'
    # Dossier combiné 2023GS26NA0132 : 2 pages de sujet, 8 de corrigé.
    # Les dix images de lecture sont contrôlées par empreinte, sans dérivé PDF.
    combine_2023_sha='3e0723e824cbf0d44844d75309ba9910255d05f86f4f271445a159d0b2488253'
    combine_2023_pdf='maths/s2/2023_g1_sujet.pdf'
    assert meta[combine_2023_pdf][0]==combine_2023_sha,combine_2023_pdf
    combine_2023_images=json.loads(read('tools/maths-s2-2023-combine-images.json'))
    for composition,images in combine_2023_images.items():
        for image,sha in images.items():
            assert hashlib.sha256(Path(image).read_bytes()).hexdigest()==sha,image
    def combine_2023_document(href):
        path=urlsplit(href or '').path
        return path in meta and meta[path][0]==combine_2023_sha
    def cards(page,buckets, annual=False, maths=False, revision_lien=True):
        out=[]
        groups={str(e['g']) if e['g'] not in (3,4) else 'r' for entries in buckets.values() for e in entries}
        selected=next((g for g,_ in FILTERS if g in groups),'all') if maths else 'all'
        filters=''.join(f'<button type="button" data-g="{g}" aria-pressed="{str(g==selected).lower()}">{label}</button>' for g,label in [('all','Tous les groupes')]+FILTERS if g=='all' or g in groups)
        def doc(target,text,images=None,auto=False):
            kind='images' if images else ('pdf' if urlsplit(target).path.lower().endswith('.pdf') else 'html')
            a=f'<a href="{escape(url(page,target))}">{escape(text)}</a>'
            nettoye=bool(images and any(im in scans_lecture for im in images))
            extra=f' data-images="{escape(json.dumps([url(page,scans_lecture.get(im,im)) for im in images]))}"' if images else ''
            source=''
            if nettoye:
                original=target+'&original=1'+('&corr=1' if text=='Corrigé' else '')
                credit = ('Crédit du scan : Mouhamadou Ka, professeur au LCOFT. '
                          if any(im in scans_lecture and scans_lecture_registre[im].get('method')!='scanner' for im in images)
                          else 'Marque de numérisation retirée dans la marge. ')
                source=('<p class="ann-note">Copie de lecture. '+credit+
                        f'<a href="{escape(url(page,original))}">Voir le scan original</a></p>')
            return f'<div class="ann-reader" data-kind="{kind}"'+(' data-auto' if auto else '')+extra+'>'+a+source+'</div>'
        def visible_entries(entries):
            # Regrouper les documents sans déduire de nouveaux appariements.
            archived={(e['y'],e['g']):e.copy() for e in entries if e.get('scan')}
            result=[]
            for e in entries:
                key=e['y'],e['g']
                if e.get('scan'): continue
                if key not in archived: result.append(e); continue
                item=archived[key]
                if e.get('s')=='maths/s1/2016_g1_sujet.pdf' and key==(2016,1):
                    # Le PDF et les images ont le même code d’épreuve : 16 G 18 Bis A01.
                    item['s']=e['s']
                    e={k:v for k,v in e.items() if k!='s'}
                    if not (e.get('c') or e.get('cl')): continue
                rule=scan_corriges.get(key) if (s,m)==('s2','maths') else None
                if (rule and not item.get('scan_c') and e.get('s')==rule['sujet']
                        and item['imgs'][0]==list(rule['images'])):
                    item['cl']=rule['corrige']
                    # Garder le PDF à disposition sans afficher le même corrigé deux fois.
                    if e.get('cl')==item['cl']:
                        e={k:v for k,v in e.items() if k!='cl'}
                    # Sujet en images seulement : rien d’autre à proposer.
                    if rule['sujet'] is None and not any(e.get(k) for k in ('s','c','cl')): continue
                item.setdefault('alternatives',[]).append(e)
            return sorted(result+list(archived.values()),key=lambda e:(-e['y'],e['g'],not bool(e.get('s') or e.get('scan')),e.get('code',''),e.get('s',''),e.get('c',''),e.get('cl','')))
        for s,m in sorted(buckets,key=lambda x:(list(SER).index(x[0]) if x[0] in SER else len(SER),x[0],ordre_matiere(*x),x[1]!='maths',matlabel(x[1]),x[1])):
            if not buckets[s,m]: continue
            rows=[]
            entries=visible_entries(buckets[s,m])
            variants=Counter((e['y'],e['g']) for e in entries if e.get('s') or e.get('scan'))
            ordinal=Counter()
            for e in entries:
                subject=bool(e.get('s') or e.get('scan'))
                corrected=bool(e.get('c') or e.get('cl') or e.get('scan_c') or e.get('corrige_images'))
                status=(('Sujet + corrigé partiel' if e.get('corrige_partiel') else 'Sujet + corrigé') if corrected else 'Sujet seul') if subject else ('Source web · PDF à retrouver' if e.get('source_web_recue') else 'Pas de sujet disponible')
                links=[]; corrections=[]
                separer_2023=(m=='maths' and e['y']==2023 and e['g']==1 and not e.get('scan')
                              and combine_2023_document(e.get('s')))
                if separer_2023:
                    links.append(doc('sujets.html?ser=s2&g=1&y=2023','Sujet',list(combine_2023_images['images_sujet']),True))
                elif e.get('sujet_distant'):
                    cible=escape(url(page,e['sujet_extrait']))
                    links.append(f'<p><a href="{cible}">Sujet</a> <small>(PDF complet, source externe)</small></p>')
                elif e.get('s'): links.append(doc(e.get('sujet_extrait',e['s']),'Sujet',auto=True))
                elif e.get('scan'): links.append(doc(e['scan'],'Sujet',e['imgs'][0],True))
                if e.get('scan_c') and not separer_2023:
                    if e['scan_note']:
                        note='Corrigé non officiel.' if 'non officiel' in e['scan_note'].lower() else 'Esquisse officielle de corrigé.'
                        corrections.append('<p class="ann-note">'+note+'</p>')
                    corrections.append(doc(e['scan'],'Corrigé',e['imgs'][1],True))
                if e.get('corrige_images') and not separer_2023:
                    cimg=e['corrige_images']
                    corrections.append(doc(cimg['href'],'Corrigé',cimg['pages'],True))
                if separer_2023:
                    corrections.append(doc('sujets.html?ser=s2&g=1&y=2023&corr=1','Corrigé',list(combine_2023_images['images_corrige']),True))
                    if e.get('c') and not combine_2023_document(e['c']):
                        corrections.append(doc(e['c'],'Autre corrigé PDF',auto=False))
                    if e.get('cl'):
                        corrections.append(doc(e['cl'],'Corrigé rédigé (non officiel)',auto=False))
                elif e.get('document_en_premier'):
                    corrections.extend((doc(e['cl'],'Corrigé rédigé (format document)',auto=True),doc(e['c'],'Télécharger le corrigé PDF')))
                else:
                    if e.get('c'):
                        corrections.append(doc(e['c'],e.get('aide') or 'Corrigé'+(' — statut non vérifié' if e.get('cn') else ''),auto=not (e.get('scan_c') or e.get('corrige_images'))))
                    if e.get('cl'): corrections.append(doc(e['cl'],'Corrigé rédigé partiel (non officiel)' if e.get('corrige_partiel') else 'Corrigé rédigé (non officiel)',auto=not (e.get('c') or e.get('scan_c') or e.get('corrige_images'))))
                only_aid=e.get('aide') and (not e.get('cl') and not re.match(r'^Corrigé',e['aide'],re.I))
                if corrections: links.append('<details class="ann-correction"><summary>'+('Voir le document' if only_aid else 'Voir le corrigé')+'</summary>'+''.join(corrections)+'</details>')
                documents=list(e.get('documents',()))
                if separer_2023:
                    documents=[d for d in documents if d.get('href')!=e['s']]
                    documents.append(dict(href=e['s'],label='PDF complet : sujet pages 1–2, corrigé pages 3–10'))
                # Certains cahiers scannés regroupent la version PDF sous
                # « Autres documents ». Conserver l’accès au compagnon de
                # cette version, dont la page cite précisément le PDF.
                figures={x['href']:x for source in (e, *e.get('alternatives',()))
                         for x in source.get('documents',()) if x.get('type')=='illustration'}
                for x in figures.values():
                    links.append(f'<p class="ann-illustration-link"><strong><a href="{escape(url(page,x["href"]))}">{escape(x["label"])}</a></strong></p>')
                others=[x for x in documents if x.get('type')!='illustration']
                if others:
                    links.append('<details class="ann-correction"'+(' open' if e.get('source_web_recue') else '')+'><summary>Documents complémentaires</summary>'
                                 + ''.join(f'<p><a href="{escape(url(page,x["href"]))}">{escape(x["label"])}</a></p>' for x in others)+'</details>')
                if e.get('alternatives'):
                    other=[]
                    for v in e['alternatives']:
                        docs=[]
                        pdf_combine_affiche=False
                        for k,txt in [('s','Sujet'),('c','Corrigé'+(' — statut non vérifié' if v.get('cn') else '')),('cl','Corrigé rédigé (non officiel)')]:
                            if not v.get(k): continue
                            if m=='maths' and e['y']==2023 and e['g']==1 and combine_2023_document(v[k]):
                                if not pdf_combine_affiche:
                                    docs.append(doc(v[k],'PDF complet : sujet pages 1–2, corrigé pages 3–10'))
                                    pdf_combine_affiche=True
                            else:
                                docs.append(doc(v[k],txt))
                        other.append('<div class="ann-variant">'+''.join(docs)+'</div>')
                    links.append('<details class="ann-alternatives"><summary>Autres documents</summary>'+''.join(other)+'</details>')
                ok=' class="ann-ok"' if subject and corrected else ''
                visible=e['g']==int(selected) if selected.isdigit() else selected=='all' or e['g'] in (3,4)
                group_label=f'<small class="ann-meta">{escape(GROUP[e["g"]])}</small>'
                key=e['y'],e['g']
                if e.get('series_note'):
                    group_label+=f'<small class="ann-meta">{escape(e["series_note"])}</small>'
                if e.get('edition'):
                    group_label+=f'<small class="ann-meta">{escape(e["edition"])}</small>'
                elif subject and variants[key]>1:
                    ordinal[key]+=1
                    group_label+=f'<small class="ann-meta">Sujet {ordinal[key]}</small>'
                rows.append(f'<details class="ann-card" data-g="{e["g"]}"'+('' if visible else ' hidden')+f'><summary><b>{e["y"]}</b><small{ok}>{escape(status)}</small>{group_label}</summary><div class="ann-docs">'+''.join(links)+'</div></details>')
            ttl='' if maths else '<h2>'+escape(TITRES_FUSION.get((s,m),matlabel(m))+(f' · {label(s)}' if annual else ''))+'</h2>'
            ident=f' id="{escape(s+"-"+m if annual else m)}"'
            fiches_lien=''
            if revision_lien and not annual and not maths:
                cible=pages_matiere.get((s,m))
                if cible:
                    fiches_lien=(f'<p class="matiere-acces"><a class="back" href="{escape(url(page,cible))}">Ouvrir {escape(TITRES_FUSION.get((s,m),matlabel(m)))}</a> '
                        f'<a class="back" href="{escape(url(page,cible+"#exercices"))}">Exercices</a></p>'+revision['lien'](page,m,fiches,url,matlabel))
            out.append(f'<section class="ch ann-section"{ident}>{ttl}{fiches_lien}<div class="ann-grid">'+''.join(rows)+'</div></section>')
        hint='Choisissez une épreuve.' if annual else 'Choisissez une année.'
        return '<div class="ann-ui ann-catalogue"><div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'+filters+'</div><p class="ann-hint">'+hint+'</p>'+''.join(out)+'</div>'

    # Découverte automatique des corrigés rédigés publiés sans enregistrement
    # (ni registre, ni meta code-epreuve, ni lien « cl » dans un catalogue) :
    # sans elle, un nouveau corrigé n'entrait ni dans la vue par année ni
    # dans le compteur « docs » de l'accueil, recalculé ci-dessous à partir
    # des mêmes enregistrements. On ne rattache que les pages marquées
    # « annales-corrige-redige » ou nommées *-redige.html, à une seule année
    # lisible dans le titre ; le rattachement se fait sur matière, année et
    # groupe, dans chaque série imprimée, sans jamais remplacer un corrigé
    # déjà rattaché. À défaut d'épreuve correspondante, le corrigé reste
    # consultable seul, comme les anciens corrigés hérités.
    connus=set()
    for entries in records.values():
        for e in entries:
            for source in (e, *e.get('alternatives', ())):
                for champ in ('s','c','cl'):
                    if source.get(champ): connus.add(urlsplit(source[champ]).path)
                for doc in source.get('documents', ()):
                    connus.add(urlsplit(doc['href']).path)
    MATIERES_TITRE=[('histoire-géographie','histoire-geographie'),('histoire','histoire'),
        ('littérature arabe','litterature-arabe'),('études islamiques','etudes-islamiques'),
        ('sciences physiques','physique'),('physique','physique'),('mathématiques','maths'),
        ('maths','maths'),('français','francais'),('anglais','anglais'),('allemand','allemand'),
        ('espagnol','espagnol'),('portugais','portugais'),('italien','italien'),('russe','russe'),
        ('arabe','arabe'),('philosophie','philosophie'),('économie','economie'),('svt','svt'),
        ('grec','grec'),('latin','latin'),('civilisation','civilisation')]
    decouverts=0
    for q in sorted(Path('corrections').glob('*.html')):
        lien=f'corrections/{q.name}'
        if lien in connus or q.name.startswith('Index'): continue
        h=read(q)
        if 'name="annales-corrige-redige"' not in h and not q.name.endswith('-redige.html'):
            continue
        titre=re.search(r'<title>(.*?)</title>',h,re.S)
        titre=re.sub(r'<[^>]+>',' ',titre[1]) if titre else ''
        annees={int(a) for a in re.findall(r'\b(?:19|20)\d{2}\b',titre)}
        if len(annees)!=1: continue
        annee=annees.pop()
        bas=titre.lower()
        matiere=next((m for mot,m in MATIERES_TITRE if bas.startswith(mot)),None)
        if not matiere:
            matiere=next((m for mot,m in MATIERES_TITRE if q.name.startswith(mot.replace('é','e'))),None)
        if not matiere: continue
        groupe=3 if 'remplacement' in bas else 2 if '2e groupe' in bas else 1 if '1er groupe' in bas else 0
        if not groupe:
            mg=re.search(r'[-_]g([12])\b',q.name)
            groupe=int(mg[1]) if mg else 0
        series=[]
        meta_series=re.search(r'name="annales-series-imprimees" content="([^"]+)"',h)
        if meta_series:
            for nom in re.split(r'[|,/]',meta_series[1]):
                nom=nom.strip().lower().replace('’',"'")
                nom={'l1a':'l1','l1b':'l1',"l'1":'l1','l1':'l1','l2':'l2','s1':'s1','s2':'s2',
                     's3':'s3','s4':'s4','s5':'s5','la':'la','l-ar':'lar','lar':'lar','s1a':'s1a','s2a':'s2a'}.get(nom)
                if nom and nom not in series: series.append(nom)
        if not series:
            for jeton,serie in (('-s1a-','s1a'),('-s2a-','s2a'),('-l1-','l1'),('-l2-','l2'),('-l-','l1'),('-s1-','s1'),
                                ('-s2-','s2'),('-s-','s1')):
                if jeton in q.name and serie not in series: series.append(serie)
            if '-l-' in q.name and 'l2' not in series: series.append('l2')
            if '-s-' in q.name and 's2' not in series: series.append('s2')
        rattaches=[]
        for serie in series:
            for mat in ({matiere,'histoire'} if matiere=='histoire-geographie' else {matiere}):
                for e in records.get((serie,mat),[]):
                    if e['y']==annee and e['g']==groupe and not e.get('cl'):
                        e['cl']=lien; rattaches.append(serie); break
                if serie in rattaches: break
        if not rattaches:
            if not series: continue
            records[series[0],matiere].append({'y':annee,'g':groupe,'cl':lien,'seul':True})
        connus.add(lien); decouverts+=1
    if decouverts:
        print(f'Corrigés rédigés découverts automatiquement : {decouverts}')

    # Consigne d’Ousmane (2026-12-18) : S3 a les mêmes sujets et corrigés que S1 en
    # mathématiques et en sciences physiques. Tout ce que S1 publie est donc repris sur S3.
    import copy
    def cle_partage(e):
        sujet=e.get('s') or e.get('scan')
        return (e['y'],e['g'],canon(sujet) if sujet in meta else sujet)
    for m_ in ('maths','physique'):
        for source,cible in ((records,records),(scans,scans)):
            deja={cle_partage(e):e for e in cible.get(('s3',m_),[])}
            for e in source.get(('s1',m_),[]):
                k_=cle_partage(e)
                if k_ in deja:
                    t=deja[k_]
                    for champ in ('c','cl','cn','aide','scan_c','imgs'):
                        if e.get(champ) and not t.get(champ):t[champ]=copy.deepcopy(e[champ])
                    for d_ in e.get('documents',()):
                        if d_ not in t.setdefault('documents',[]):t['documents'].append(copy.deepcopy(d_))
                else:
                    cible[('s3',m_)].append(copy.deepcopy(e))
                    deja[k_]=cible[('s3',m_)][-1]
    for e in scans.get(('s3','maths'),[]):
        if e.get('scan'):e['scan']=e['scan'].replace('ser=s1','ser=s3')
    retirer_carte_anglais_2021_redondante()
    retirer_hg_l2_2025_orpheline(records)
    for k in set(records)|set(scans):
        both=sorted(records.get(k,[])+scans.get(k,[]),key=lambda e:(-e['y'],e['g'],e.get('code','')))
        if not both: continue
        for e in both: year_index[e['y']].append((k,e))
        panel.setdefault(k[0],{})[k]=both
    pages_nouvelles={}
    for s,buckets in sorted(panel.items()):
        for _,m in sorted(buckets):
            if (s,m) not in pages_matiere:
                target=f'annales-par-serie/{s}/{m}/index.html'
                pages_matiere[s,m]=pages_nouvelles[s,m]=target
    def page(p,title,desc,body):
        depth=len(Path(p).parent.parts); root='../'*depth
        return f'''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><link rel="icon" href="{root}icon-192.png"><style>{css}</style>{assets(p)}<body><header><h1>{escape(title)}</h1><p>{escape(desc)}</p></header><main>{body}</main><script>if("serviceWorker" in navigator)navigator.serviceWorker.register("{root}sw.js").catch(function(){{}});</script></body></html>\n'''
    # Séries techniques : accueil identique à S2 (matières directement), puis annales, fiches et exercices.
    # La page de série est écrite avant les pages de matière, qui renvoient vers elle.
    gabarit_hub=read('s2/index.html')
    for s in ('s1a','s2a','s3','s4','s5','s4-s5','stidd','steg','t1-t2','f6'):
        if s not in panel: continue
        tuiles=[]
        for _,m in sorted(panel[s], key=lambda k:(ordre_matiere(s,k[1]),matlabel(k[1]))):
            entrees=panel[s][s,m]; ys=[e['y'] for e in entrees]
            periode=f'Annales {ys[0]}' if min(ys)==max(ys) else f'Annales de {min(ys)} à {max(ys)}'
            cible=f'annales-par-serie/{s}/{m}/index.html'
            tuiles.append(f'<a class="ch" href="{escape(url(f"{s}/index.html",cible))}"><b>{escape(TITRES_FUSION.get((s,m),matlabel(m)))}</b><small>{periode} · {len(entrees)} épreuve{"s" if len(entrees)!=1 else ""} : sujets et corrigés lorsqu’ils existent.</small></a>')
        # Matières propres à une série du couple, absentes du panneau commun :
        # sans ces tuiles, elles sont inaccessibles depuis l'accueil.
        if s=='s4-s5':
            for serie_spec,mat_spec in (('s4','phytotechnie'),('s5','transformation-conservation-agroalimentaire')):
                if (serie_spec,mat_spec) in panel.get(serie_spec,{}):
                    entrees=panel[serie_spec][serie_spec,mat_spec]; ys=[e['y'] for e in entrees]
                    periode=f'Annales {ys[0]}' if min(ys)==max(ys) else f'Annales de {min(ys)} à {max(ys)}'
                    cible=f'annales-par-serie/{serie_spec}/{mat_spec}/index.html'
                    tuiles.append(f'<a class="ch" href="{escape(url(f"{s}/index.html",cible))}"><b>{escape(matlabel(mat_spec))} ({label(serie_spec)})</b><small>{periode} · {len(entrees)} épreuve{"s" if len(entrees)!=1 else ""} : sujets et corrigés lorsqu’ils existent.</small></a>')
        if s=='f6' and Path('annales-par-serie/f6/chimie/index.html').is_file() and ('f6','chimie') not in panel[s]:
            tuiles.append(f'<a class="ch" href="{escape(url(f"{s}/index.html","annales-par-serie/f6/chimie/index.html"))}"><b>Chimie</b><small>Annales 2026 · 1 épreuve : sujets et corrigés lorsqu’ils existent.</small></a>')
        titre=escape(label(s))
        h=gabarit_hub.replace('<title>Série S2 – Annales Bac Sénégal</title>',f'<title>Série {titre} – Annales Bac Sénégal</title>',1)
        h=re.sub(r'<p id="lien-exercices".*?</p>','',h,count=1,flags=re.S)
        h=re.sub(r'<header>.*?</header>',lambda _:f'<header><h1>Série {titre}</h1><p>Choisissez une matière.</p></header>',h,count=1,flags=re.S)
        corps=f'<main><p class="annales-catalogue"><a href="../annales-par-serie/{s}/index.html">Tous les sujets et corrigés de la série</a></p><p><a class="back" href="../">← Accueil</a></p><div class="grid">{"".join(tuiles)}</div></main>'
        h=re.sub(r'<main>.*?</main>',lambda _:corps,h,count=1,flags=re.S)
        write(f'{s}/index.html',h)
    manque_fiches=revision['publier'](fiches,panel,page,write,url,matlabel,label)
    if manque_fiches: print('Fiches de révision encore à rédiger :', ', '.join(manque_fiches))
    ycards=[]; pages_annee_matiere={}; buckets_annee={}
    for y,entries in sorted(year_index.items(),reverse=True):
        p=f'annees/{y}/index.html'; buckets=defaultdict(list); unique=set()
        for k,e in entries:
            buckets[k].append(e)
            unique.update(e[f] for f in ('s','c','cl') if e.get(f) and not (f == 's' and e.get('sujet_transcription_retiree')))
            if e.get('sujet_pdf_rapatrie'): unique.add(e['sujet_extrait'])
            unique.update(doc['href'] for doc in e.get('documents', ()))
            if e.get('scan'): unique.update(e['scan']+'#'+k for k in (('s','c') if e['scan_c'] else ('s',)))
        count=len(unique)
        ycards.append((y,count))
        desc=f'{count} document'+('s' if count!=1 else '')+' · sujets et corrigés classés par série et matière'
        # Une page par grande matière et par année (« sujet bac maths 2017 »), pour les élèves
        # qui cherchent une seule épreuve et pour les moteurs de recherche. Mêmes entrées que l'année.
        matieres_an=[m for m in GRANDES_MATIERES if any(k[1]==m and any(e.get('s') or e.get('scan') for e in v) for k,v in buckets.items())]
        for m in matieres_an:
            pages_annee_matiere[y,m]=f'annees/{y}/{m}/index.html'
            buckets_annee[y,m]={k:v for k,v in buckets.items() if k[1]==m}
        acces='<nav class="ygrid2" aria-label="Une seule matière">'+''.join(f'<a href="{m}/">{escape(NOM_COURANT.get(m,matlabel(m)))}</a>' for m in matieres_an)+'</nav>' if matieres_an else ''
        write(p,page(p,f'Bac {y} Sénégal : sujets et corrigés, toutes les matières',desc,'<p><a class="back" href="../">← Index par année</a> · <a class="back" href="../../">Accueil</a></p>'+acces+cards(p,buckets,True)))
    for (y,m),p in sorted(pages_annee_matiere.items()):
        nom=NOM_COURANT.get(m,matlabel(m)); b=buckets_annee[y,m]
        series=', '.join(label(s) for s in dict.fromkeys(k[0] for k in sorted(b,key=lambda x:(list(SER).index(x[0]) if x[0] in SER else len(SER),x[0]))))
        voisins=[(a,pages_annee_matiere.get((a,m))) for a in (y-1,y+1)]
        suite=''.join(f'<a href="../../{a}/{m}/">{escape(nom)} {a}</a>' for a,q in voisins if q)
        nav=f'<nav class="ygrid2" aria-label="Autres années">{suite}</nav>' if suite else ''
        write(p,page(p,f'Bac {nom.lower() if nom!="SVT" else nom} {y} Sénégal : sujets et corrigés',f'Séries {series}. Baccalauréat du Sénégal, session {y}.',f'<p><a class="back" href="../">← Bac {y}, toutes les matières</a> · <a class="back" href="../../">Index par année</a></p>'+cards(p,b,True)+nav))
    # BFEM : une page par année, toutes matières, reprise telle quelle des catalogues de matière
    # (même profondeur de dossier : les liens relatifs des cartes restent valables).
    pages_bfem={}; cartes_bfem=defaultdict(dict)
    for m,nom in MATIERES_BFEM:
        source=Path(f'college/bfem/{m}/index.html')
        if not source.is_file(): continue
        for carte in cartes_details(read(source)):
            an=re.search(r'<summary>\s*<b>((?:19|20)\d\d)\b',carte)
            if an: cartes_bfem[int(an[1])].setdefault(nom,[]).append(carte)
    for y in sorted(cartes_bfem):
        pages_bfem[y]=f'college/bfem/{y}/index.html'
    for y,p in pages_bfem.items():
        cartes=[c for l in cartes_bfem[y].values() for c in l]
        presents={g for c in cartes for g in re.findall(r'^<details class="ann-card[^"]*" data-g="([^"]*)"',c)}
        onglets=''.join(f'<button type="button" data-g="{g}" aria-pressed="{str(g=="all").lower()}">{n}</button>' for g,n in [('all','Tous les groupes')]+FILTERS if g=='all' or g in presents)
        corps='<div class="ann-ui ann-catalogue"><div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'+onglets+'</div><p class="ann-hint">Choisissez une épreuve.</p>'+''.join(f'<section class="ch ann-section"><h2>{escape(nom)}</h2><div class="ann-grid">{"".join(l)}</div></section>' for nom,l in cartes_bfem[y].items())+'</div>'
        voisins=''.join(f'<a href="../{a}/">BFEM {a}</a>' for a in (y-1,y+1) if a in pages_bfem)
        n=len(cartes)
        write(p,page(p,f'BFEM {y} Sénégal : sujets et corrigés',f'{n} épreuve{"s" if n>1 else ""}, classée{"s" if n>1 else ""} par matière. Brevet de fin d’études moyennes, session {y}.','<p><a class="back" href="../">← Matières du BFEM</a></p>'+corps+(f'<nav class="ygrid2" aria-label="Autres années">{voisins}</nav>' if voisins else '')))
    hub=Path('college/bfem/index.html')
    if pages_bfem and hub.is_file():
        debut='<!-- Début BFEM par année -->';fin='<!-- Fin BFEM par année -->'
        style='<style>.bfem-ans{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}.bfem-ans a{min-width:72px;padding:11px 14px;border:1px solid var(--line,#dbe1ee);border-radius:10px;background:#fff;color:#16213a;text-align:center;font-weight:600;text-decoration:none}:root[data-theme="dark"] .bfem-ans a{background:#18223a;color:#e8edf8;border-color:#33426a}</style>'
        bloc=debut+style+'<h2>Le BFEM par année</h2><nav class="bfem-ans" aria-label="BFEM par année">'+''.join(f'<a href="{y}/">{y}</a>' for y in sorted(pages_bfem,reverse=True))+'</nav>'+fin
        h=re.sub(re.escape(debut)+r'.*?'+re.escape(fin),'',read(hub),flags=re.S)
        k=h.rfind('</main>'); assert k>0, 'college/bfem/index.html sans </main>'
        write(hub,h[:k]+bloc+h[k:])
    # Ces pages naissent à la publication : elles entrent dans le plan du site publié,
    # comme celles du CFEE ; l'ancienne adresse concours/cfee/ n'est qu'une redirection.
    if Path('sitemap.xml').is_file():
        plan=read('sitemap.xml'); racine='https://diamanka.github.io/bac-s2-maths-senegal/'
        plan=plan.replace(f'  <url><loc>{racine}concours/cfee/</loc></url>\n','')
        cfee=[q.as_posix() for q in Path('college/cfee').rglob('index.html') if 'http-equiv="refresh"' not in read(q)]
        neuves=[f'  <url><loc>{racine}{p[:-10]}</loc></url>' for p in sorted([*pages_annee_matiere.values(),*pages_bfem.values(),*cfee]) if f'{racine}{p[:-10]}<' not in plan]
        write('sitemap.xml',plan.replace('</urlset>',''.join(x+'\n' for x in neuves)+'</urlset>'))
    for s,buckets in panel.items():
        p=f'annales-par-serie/{s}/index.html'; back=f'../../{s}/'
        if not Path(f'{s}/index.html').exists(): back='../../techniques/'
        write(p,page(p,f'Annales du Bac – {label(s)}','Sujets et corrigés par matière, du plus récent au plus ancien.',f'<p><a class="back" href="{back}">← Retour aux matières</a> · <a class="back" href="../../annees/">Index par année</a></p>'+cards(p,buckets)))

    # Ces tuiles ouvrent une matière, pas le catalogue de la série à une ancre.
    # Les pages dédiées reprennent exactement les mêmes entrées que les index.
    for m in ('italien','russe'):
        pages_nouvelles['l1',m]=pages_matiere['l1',m]
    for (serie,matiere),p in sorted(pages_nouvelles.items()):
        key=(serie,matiere)
        entries=panel.get(serie,{}).get(key)
        if not entries:
            continue
        nav=f'<p class="matiere-raccourcis"><a href="{escape(url(p,"annees/index.html"))}">Index par année</a></p>'
        content=page(p, f'Annales du Bac {label(serie)} – {TITRES_FUSION.get((serie,matiere),matlabel(matiere))}',
                     'Baccalauréat du Sénégal · sujets et corrigés par groupe',
                     cards(p, {key: entries}, revision_lien=False) + nav)
        content=revision['inserer'](content,p,matiere,fiches,url,matlabel)
        content=revision['habiller_exercices'](content,p,matiere,fiches,url)
        write(p,revision['unifier_tete'](content,p,serie,url,label))

    for p in [Path(f'{s}/index.html') for s in panel]+list(Path('techniques').glob('*/index.html')):
        if not p.is_file(): continue
        s=p.parent.name
        if s not in panel: continue
        h=read(p); href=url(p,f'annales-par-serie/{s}/index.html')
        c=f'<p class="annales-catalogue"><a href="{href}">Tous les sujets et corrigés de la série</a></p>'
        if 'class="annales-catalogue"' not in h:
            h=re.sub(r'<main(?:\s[^>]*)?>',lambda m:m[0]+c,h,count=1)
        for m in (k[1] for k in panel[s]):
            cible=pages_matiere.get((s,m))
            if cible:
                if not (p.parent/m/'index.html').is_file():
                    h=h.replace(f'href="{m}/"',f'href="{url(p,cible)}"')
                h=h.replace(f'href="{href}#{m}"',f'href="{url(p,cible)}"')
        if s=='s3': h=h.replace('href="technique/"',f'href="{href}"')
        if s in ('l1','l2'):
            # L'intervalle est calculé d'après les sujets, pas les corrigés isolés.
            for _,m in sorted(panel[s]):
                years=sorted({e['y'] for e in panel[s][s,m] if e.get('s') or e.get('scan')})
                if not years: continue
                period=f'en {years[0]}' if len(years)==1 else f'de {years[0]} à {years[-1]}'
                caption=escape(f"Annales {period} : sujets et corrigés lorsqu'ils existent.",quote=False)
                catalogue_target=f'{href}#{m}'
                target=url(p,pages_matiere[s,m]) if (s,m) in pages_matiere else catalogue_target
                anchors=rf'{re.escape(m)}/|{re.escape(catalogue_target)}|{re.escape(target)}'
                pattern=rf'(<a class="ch" href=")((?:{anchors}))("><b>[^<]+</b><small>)[^<]*(</small></a>)'
                h,n=re.subn(pattern,lambda q:q[1]+(target if (s,m) in pages_matiere else q[2])+q[3]+caption+q[4],h,count=1)
                if not n and s=='l1' and m in ('italien','russe'):
                    tile=f'<a class="ch" href="{target}"><b>{escape(matlabel(m))}</b><small>{caption}</small></a>'
                    h=re.sub(r'(</div>\s*</main>)',lambda q:tile+'\n'+q[1],h,count=1)

        if s in MATIERES_EN_TETE:
            h=ordonner_tuiles(h,s)

        if s in ('s3','s4-s5','s1a','s2a','lar','la'):
            debut='<!-- Début accès matières communes -->'; fin='<!-- Fin accès matières communes -->'
            h=re.sub(re.escape(debut)+'.*?'+re.escape(fin),'',h,flags=re.S)
            matieres=[]
            for _,m in sorted(panel[s]):
                if not any(e.get('s') or e.get('scan') for e in panel[s][s,m]):continue
                if m not in MAT or (p.parent/m/'index.html').is_file(): continue
                target=url(p,pages_matiere[s,m])
                if target not in h:matieres.append(f'<a href="{target}">{escape(matlabel(m))}</a>')
            if matieres:
                nav=debut+'<nav aria-label="Annales par matière"><p>'+ ' · '.join(matieres)+'</p></nav>'+fin
                h=h.replace('</main>',nav+'</main>',1)
        if p.parts[0]=='techniques': h=h.replace('href="../technique/','href="../../technique/')
        if p.parts[0]=='techniques':
            start='<!-- Début annales techniques -->'; end='<!-- Fin annales techniques -->'
            h=re.sub(re.escape(start)+'.*?'+re.escape(end),'',h,flags=re.S)
            # Corriger aussi les notices historiques, sans effacer les anciens PDF.
            if s=='f6':
                h=h.replace('📄 Grec — Bac 2023</summary><a class="pdf" href="../../technique/f6/bac-2023-f6-grec-sujet-g1.pdf"',
                            '📄 Technique du laboratoire de chimie — Bac 2023</summary><a class="pdf" href="../../technique/f6/bac-2023-f6-grec-sujet-g1.pdf"')
            if s=='steg':
                h=h.replace('📄 Économie — Bac 2018</summary><a class="pdf" href="../../technique/steg/bac-2018-steg-economie-sujet-g1.pdf"',
                            '📄 Économie — Bac 2024, remplacement du 2e groupe</summary><a class="pdf" href="../../technique/steg/bac-2018-steg-economie-sujet-g1.pdf"')
            if s in ('steg','stidd'):
                pattern=rf'📄 Histoire-Géographie — Bac 2026</summary>(<a class="pdf" href="../../technique/{s}/bac-2026-{s}-histoire-geographie-sujet-g1.pdf">)Sujet \(PDF\)'
                h=re.sub(pattern,lambda q:'Connaissance du monde contemporain — Bac 2026</summary>'+q[1]+'Grille de correction (PDF)',h,count=1)
            if s=='stidd':
                old='href="../../technique/stidd/bac-2023-stidd-physique-sujet-g1.pdf">Sujet (PDF)</a></details>'
                new='href="../../technique/stidd/bac-2023-stidd-physique-sujet-g1.pdf">Sujet (PDF)</a> <a class="pdf" href="../../techniques/stidd/physique/2023_g1_corrige.pdf">Corrigé (PDF)</a></details>'
                h=h.replace(old,new)
            if '<details class="ann-archive">' not in h:
                h=re.sub(r'(?=<h2>)','<details class="ann-archive"><summary>Archives par session</summary>',h,count=1)
                if '<details class="ann-archive">' in h: h=h.replace('</main>','</details></main>',1)
            block=start+cards(p,panel[s])+end
            if '<details class="ann-archive">' in h: h=h.replace('<details class="ann-archive">',block+'<details class="ann-archive">',1)
            else: h=h.replace('</main>',block+'</main>',1)
            h=with_assets(p,h.replace('Archives : scans et notices par session','Archives par session'))
        write(p,h)
    # S1A et S2A : pages de série en menu de matières, générées ci-dessus.
    for s in ('s1','s2'):
        p=Path(f'{s}/maths/index.html')
        m='maths'
        h=read(p)
        # Une seule interface Annales, comme dans les deux catalogues.
        c='<h2>Sujets et corrigés</h2>'+cards(p,{(s,m):panel[s][s,m]},maths=True)
        h=re.sub(r'  h\+="<section class=\\"annales-catalogue[^\n]*\n','',h,count=1)
        block='  // Début catalogue PDF\n  h+='+json.dumps(c,ensure_ascii=False)+';\n  // Fin catalogue PDF\n'
        if '  // Début catalogue PDF\n' in h:
            h=re.sub(r'  // Début catalogue PDF\n.*?  // Fin catalogue PDF\n',lambda _:block,h,count=1,flags=re.S)
            h=re.sub(r"^  h\+='<iframe id=\"annf\".*?\n",'',h,flags=re.M)
        else:
            h=re.sub(r"^  h\+='<iframe id=\"annf\".*?\n",lambda _:block,h,count=1,flags=re.M)
        h=re.sub(r'^window\.fitF=.*?\n','',h,flags=re.M)
        if 'id="maths-retour"' not in h:
            h=h.replace('<main id="app"></main>','<nav class="ann-maths-nav" aria-label="Retour à la série"><a class="back" id="maths-retour" href="../">← Matières de la série '+label(s)+'</a></nav><main id="app"></main>',1)
        h=revision['habiller_exercices'](h,p,m,fiches,url)
        write(p,with_assets(p,h))
    # La recherche publie les mêmes matières et années que les catalogues,
    # tout en conservant ses entrées indépendantes (fiches, exercices, corrigés).
    search_index='recherche/search-index.json'
    if Path(search_index).is_file():
        other=[]
        dedicated_search={p.removesuffix('index.html') for p in pages_matiere.values()}
        for item in json.loads(read(search_index)):
            if item.get('scope')=='portail':continue # index recalculé au déploiement
            address=item.get('u','')
            if address.removesuffix('index.html') in dedicated_search and ' — Annales ' in item.get('t',''):continue
            if re.fullmatch(r'annales-par-serie/[^/]+/(?:index\.html)?#[^#]+',address):continue
            if re.fullmatch(r'annees/\d{4}/(?:index\.html)?(?:#[^#]+)?',address) and re.search(r' · .* — Bac \d{4}$',item.get('t','')):continue
            other.append(item)
        results=[]
        for series,buckets in sorted(panel.items()):
            for _,matter in sorted(buckets):
                slug=f'{series} {label(series).lower()} {matlabel(matter).lower()}'
                if series=='lar':slug+=' la l-ar'
                if series=='l1':slug+=' l1 l1a l1b'
                results.append(dict(t=f'{matlabel(matter)} — Annales {label(series)}',
                                    u=pages_matiere.get((series,matter),f'annales-par-serie/{series}/#{matter}').removesuffix('index.html'),
                                    k=f'{slug} annales sujets corrigés bac'))
        for y,entries in sorted(year_index.items(),reverse=True):
            for series,matter in sorted({k for k,_ in entries}):
                slug=f'{series} {label(series).lower()} {matlabel(matter).lower()}'
                if series=='lar':slug+=' la l-ar'
                if series=='l1':slug+=' l1 l1a l1b'
                results.append(dict(t=f'{matlabel(matter)} · {label(series)} — Bac {y}',
                                    u=f'annees/{y}/#{series}-{matter}',k=f'{slug} {y} bac sujets corrigés annales'))
        portail = runpy.run_path(str(ROOT / 'tools/indexer-portail.py'))['indexer_portail'](ROOT, results+other)
        payload=json.dumps(results+other+portail,ensure_ascii=False,separators=(',',':'))+'\n'
        write(search_index,payload)
        rev=hashlib.sha256(payload.encode('utf-8')).hexdigest()[:12]
        p=Path('recherche/index.html')
        if p.is_file():
            h=read(p)
            h=re.sub(r'fetch\("search-index\.json(?:\?v=[0-9a-f]+)?"\)',
                     lambda _: f'fetch("search-index.json?v={rev}")',h,count=1)
            h=re.sub(r'Parcourez les [0-9 \u202f]+ documents du site',
                     f'Parcourez les {len(results)+len(other)+len(portail):,} documents du site'.replace(',', ' '), h, count=1)
            write(p,h)
    for p,prefix in [('index.html','annees/'),('annees/index.html','')]:
        grid='<div class="ygrid2">'+''.join(f'<a href="{prefix}{y}/">{y}<small>{n} doc'+('s' if n!=1 else '')+'</small></a>' for y,n in ycards)+'</div>'
        h=re.sub(r'<div class="ygrid2">.*?</div>',lambda _:grid,read(p),count=1,flags=re.S)
        if p=='index.html' and fiches:
            debut='<!-- Début accès global aux fiches -->';fin='<!-- Fin accès global aux fiches -->'
            h=re.sub(re.escape(debut)+r'.*?'+re.escape(fin),'',h,flags=re.S)
            raccourci=debut+'<p><a class="back" href="fiches/revision/">Fiches de révision par matière</a></p>'+fin
            h=h.replace(grid,raccourci+grid,1)
        write(p,h)
    # Seuls les sujets transcrits retenus individuellement adoptent le lecteur
    # paginé. L’empreinte porte sur le corps, sans les métadonnées PWA produites.
    # Règle d'affichage : tout sujet transcrit en HTML adopte le format
    # document (logo du site, séries, code, groupe, mention non officielle),
    # pas seulement la sélection du registre. Les sujets PDF/image ne sont
    # pas concernés. La sélection du registre garde ses séries/code vérifiés.
    regles_connues = {r['sujet'] for r in transcriptions_document}
    sujets_transcrits = list(transcriptions_document)
    for p in sorted(Path('.').glob('*/*/*_sujet.html')):
        if str(p) in regles_connues or 'corrections' in p.parts:
            continue
        h = read(p)
        if all(x in h for x in ('class="entete"', 'class="card"', 'class="bandeau"', 'class="warn"')) \
                and re.search(r'Transcription (?:partielle )?non officielle', h, re.I):
            sujets_transcrits.append({'sujet': str(p), 'auto': True})
    for regle in sujets_transcrits:
        p = Path(regle['sujet'])
        assert p.suffix == '.html' and p.is_file(), p
        h = read(p)
        corps = h.partition('<body>')[2]
        if not regle.get('auto'):
            assert hashlib.sha256(corps.encode('utf-8')).hexdigest() == regle['empreinte_corps'], p
        assert all(x in h for x in ('class="entete"', 'class="card"', 'class="bandeau"', 'class="warn"')), p
        assert re.search(r'Transcription (?:partielle )?non officielle', h, re.I), p
        if 'name="annales-sujet-transcrit"' in h:
            # Déjà étiqueté : rafraîchir seulement les versions des assets
            # partagés (mise en forme), sans toucher au corps du sujet.
            h2 = re.sub(r'document\.css\?v=\d+', 'document.css?v=323', h)
            h2 = re.sub(r'sujet-transcrit\.css\?v=\d+', 'sujet-transcrit.css?v=2', h2)
            h2 = re.sub(r'document\.js\?v=\d+', 'document.js?v=326', h2)
            if h2 != h:
                write(p, h2)
            continue
        tags = '<meta name="annales-sujet-transcrit" content="1">'
        if series_imprimees := regle.get('series_imprimees'):
            donnees = escape('|'.join(series_imprimees), quote=True)
            tags += f'<meta name="annales-series-sujet-transcrit" content="{donnees}">'
        if code_verifie := regle.get('code_verifie'):
            tags += f'<meta name="annales-code-sujet-transcrit" content="{escape(code_verifie, quote=True)}">'
        tags += f'<link rel="stylesheet" href="{url(p,"corrections/document.css?v=323")}">'
        tags += f'<link rel="stylesheet" href="{url(p,"corrections/sujet-transcrit.css?v=2")}">'
        tags += f'<script defer src="{url(p,"corrections/sujet-transcrit.js?v=4")}"></script>'
        tags += f'<script defer src="{url(p,"corrections/document.js?v=326")}"></script>'
        write(p, h.replace('</head>', tags + '</head>', 1))
    print(f'{len(sujets_transcrits)} transcriptions en format document (registre + découverte automatique).')
    # Même point d’installation et même nom, quelle que soit la page ouverte.
    # Versionner les ressources partagées par empreinte de contenu : la PWA et
    # le cache HTTP peuvent sinon servir une ancienne navigation ou un ancien CSS.
    versions_nav = {a: a + "?v=" + hashlib.sha256(Path(a).read_bytes()).hexdigest()[:12]
                    for a in ("site-nav.css", "site-nav.js", "mobile-fix.css")}
    for p in sorted(Path('.').glob('**/*.html')):
        if p.parts[0]=='administration': continue  # page privée : ni menu, ni script du site
        if any(part.startswith('.') for part in p.parts): continue
        # Les fragments de cours BFEM alimentent le générateur ; seuls les documents
        # HTML complets doivent recevoir les balises d’en-tête du site.
        if p.parts[:2] == ('tools', 'fiches-bfem'):
            continue
        h=read(p)
        # Le fichier de contrôle Google n’est pas une page HTML : garder son contenu exact.
        if p.parent == Path('.') and re.fullmatch(r'google[0-9a-f]{16}\.html', p.name):
            if h.strip() == f'google-site-verification: {p.name}':
                continue
        if re.search(r'\bhttp-equiv=["\']refresh["\']',h,re.I): continue
        ancien_h = h
        entete, sep, corps = h.partition("</head>")
        if sep:
            for a, version in versions_nav.items():
                motif = r'(\b(?:href|src)\s*=\s*["\'](?:(?:\.\.?/)*|/bac-s2-maths-senegal/))' + re.escape(a) + r'(?:\?v=[^"\'&#]*)?(?=["\'])'
                entete = re.sub(motif, lambda m: m[1]+version, entete, flags=re.I)
            h = entete + sep + corps
        tags=''
        if not re.search(r'<link\b[^>]*\brel=["\']manifest["\']',h,re.I):
            tags+=f'<link rel="manifest" href="{url(p,"manifest.json")}">'
        if not re.search(r'<link\b[^>]*\brel=["\']apple-touch-icon["\']',h,re.I):
            tags+=f'<link rel="apple-touch-icon" href="{url(p,"icon-192.png")}">'
        for key in ('application-name','apple-mobile-web-app-title'):
            if key not in h: tags+=f'<meta name="{key}" content="Annales Bac Sénégal">'
        # Description pour les moteurs de recherche, dérivée du titre de la page.
        if not re.search(r'<meta\b[^>]*\bname=["\']description["\']',h,re.I) and not re.search(r'name=["\']robots["\'][^>]*noindex',h,re.I):
            mt = re.search(r'<title>(.*?)</title>',h,re.S|re.I)
            if mt:
                from html import unescape as _un
                titre = re.sub(r'\s*[—-]\s*Annales Bac Sénégal\s*$','',_un(re.sub(r'\s+',' ',mt.group(1)).strip()))
                if titre:
                    desc = f'{titre}. Annales du bac sénégalais : sujets et corrigés en ligne, Annales Bac Sénégal.'
                    if p.as_posix() == 'la/francais/index.html':
                        desc = 'Consultez les sujets et corrigés disponibles de français du baccalauréat sénégalais, série LA, de 2017 à 2026, classés par année et par groupe.'
                    tags += f'<meta name="description" content="{escape(desc[:200], quote=True)}">'
        if 'mobile-fix.css' not in h and 'name="viewport"' in h and not re.search(r'name=["\']robots["\'][^>]*noindex',h,re.I):
            tags+=f'<link rel="stylesheet" href="{url(p,versions_nav["mobile-fix.css"])}">'
        # Harmonisation avec la page d'accueil (Grok, 25/12/2026) : barre des niveaux commune
        # (site-nav.css / site-nav.js) sur les pages internes qui ne la chargent pas encore.
        # Le script complète ou insère la barre côté navigateur ; aucun contenu n'est réécrit ici.
        if 'site-nav.js' not in h and 'location.replace' not in h and '<html' in h.lower():
            tags+=(f'<link rel="stylesheet" href="{url(p,versions_nav["site-nav.css"])}">' if 'site-nav.css' not in h else '')+f'<script defer src="{url(p,versions_nav["site-nav.js"])}"></script>'
        if tags:
            h,n=re.subn(r'<meta\s+charset=[^>]+>',lambda m:m[0]+tags,h,count=1,flags=re.I)
            assert n, f'En-tête sans jeu de caractères : {p}'
        if h != ancien_h:
            write(p,h)
    # Les sources archivées restent disponibles au générateur, sans être
    # exposées aux lecteurs. Les anciennes adresses continuent de fonctionner.
    for ancien,pdf in retraits.items():
        cible = escape(url(Path(ancien),pdf), quote=True)
        write(ancien, '<!doctype html><html lang="fr"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1">'
              f'<meta http-equiv="refresh" content="0;url={cible}">'
              f'<link rel="canonical" href="{cible}"><title>Sujet officiel (PDF) — {escape(" ".join(Path(ancien).parts[:-1]).upper())} {escape(Path(ancien).stem.replace("_sujet","").replace("_"," "))}</title>'
              f'</head><body><p><a href="{cible}">Ouvrir le sujet officiel (PDF)</a></p></body></html>')
    print(f'{len(retraits)} transcriptions retirées du site, avec redirection vers le PDF exact.')
    print(f'{ajuster_libelle_pdf_officiel(retraits)} libellés de liens harmonisés avec le PDF officiel.')
    # Anciennes adresses du catalogue combiné S1A–S2A : redirection vers le
    # choix entre les deux séries séparées, pour ne pas servir un catalogue
    # périmé. Les sujets et corrigés eux-mêmes ne bougent pas.
    for ancien in [Path('annales-par-serie/s1a-s2a/index.html')] + sorted(Path('annales-par-serie/s1a-s2a').glob('*/index.html')):
        matiere_ancien = ancien.parent.name
        cible = '../../s1a-s2a/' if matiere_ancien == 's1a-s2a' else f'../../../s1a-s2a/?matiere={matiere_ancien}'
        write(ancien, '<!doctype html><html lang="fr"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1">'
              f'<meta http-equiv="refresh" content="0;url={cible}">'
              f'<title>Séries S1A et S2A séparées — {escape(matiere_ancien)}</title></head><body>'
              f'<p>Les séries S1A et S2A sont désormais séparées : <a href="{cible}">choisir S1A ou S2A</a>.</p>'
              '</body></html>')
    # Présentation opt-in, une fois les empreintes des sources contrôlées.
    runpy.run_path(str(ROOT / 'tools/presenter-fiches-litteraires.py'))['ajouter_styles']()
    print(f'{len(config)} pages matière ; {len(panel)} séries ; {len(year_index)} années ; {len(paths)} PDF ; {len(exact)} couples exacts ; {len(mismatches)} couples homonymes écartés')


def interface(old, editions=False, supplements=False, series_notes=False, all_groups=False, s2_corrections=False):
    # Conserver fiches/exercices et leurs contenus ; remplacer seulement le rendu des annales.
    if '// Onglets pédagogiques conservés' in old:
        start=old.index('// Onglets pédagogiques conservés')+len('// Onglets pédagogiques conservés\n')
        tabs=old[start:old.index('// Fin des onglets pédagogiques',start)]
    else:
        start=old.index("  var h='<a class=\"back\""); end=old.index('  var groups=',start)
        tabs=old[start:end]
    rendered = '''// Annales : interface commune
function groupKey(g){return g===3||g===4||g==="r"?"r":String(g);}
function L(){return DATA[SER].filter(function(e){return groupKey(e.g)===groupKey(G)});}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]});}
var GROUPS={0:"Groupe non indiqué",1:"1er groupe",2:"2e groupe",3:"Remplacement – 1er groupe",4:"Remplacement – 2e groupe"};
function home(){
// Onglets pédagogiques conservés
'''+tabs+'''// Fin des onglets pédagogiques
  var groups=["1","2","r","0"].filter(function(g){return DATA[SER].some(function(e){return groupKey(e.g)===g})});
  if(groups.length && !groups.includes(groupKey(G)))G=groups[0];
  h+='<div class="ann-ui"><div class="ann-tabs" role="group" aria-label="Filtrer par groupe">'+groups.map(function(g){return '<button type="button" class="tab" aria-pressed="'+(groupKey(G)===g)+'" data-g="'+g+'">'+(g==='r'?'Remplacement':GROUPS[g])+'</button>'}).join('')+'</div><p class="ann-hint">Choisissez une année.</p>';
  var entries=L();
  if(!entries.length)h+='<p class="note">Aucun document pour ce groupe.</p>';
  h+='<div class="ann-grid">'+entries.map(function(e,i){
    var status=e.s?(e.c||e.cl?(e.corrige_partiel?'Sujet + corrigé partiel':'Sujet + corrigé'):'Sujet seul'):(e.source_web_recue?'Source web · PDF à retrouver':'Pas de sujet disponible');
    var meta=groupKey(e.g)==='r'?GROUPS[e.g]:'';
    return '<button type="button" class="yr ann-card" data-g="'+e.g+'" data-i="'+i+'"><b>'+e.y+'</b><small'+(e.s&&(e.c||e.cl)?' class="ann-ok"':'')+'>'+status+'</small>'+(meta?'<small class="ann-meta">'+esc(meta)+'</small>':'')+'</button>';
  }).join('')+'</div></div>';
  app.innerHTML=h;
  app.querySelectorAll('button.yr').forEach(function(b){b.onclick=function(){show(entries[+b.dataset.i])}});
  app.querySelectorAll('.ann-tabs button').forEach(function(b){b.onclick=function(){G=b.dataset.g;home();app.querySelector('.ann-tabs button[aria-pressed=true]').focus({preventScroll:true})}});
  bindSec();
}
function bindSec(){app.querySelectorAll('button.sec').forEach(function(b){b.onclick=function(){SEC=b.dataset.s;home()}});}
function reader(link,label,auto){return '<div class="ann-reader" data-kind="'+(/\\.pdf(?:[?#]|$)/i.test(link)?'pdf':'html')+'"'+(auto?' data-auto':'')+'><a href="'+esc(link)+'">'+label+'</a><div class="ann-render"></div></div>'}
function show(e){
  var h='<div class="ann-ui"><button class="back" id="bk">← Toutes les années</button><h2>'+e.y+' · '+GROUPS[e.g]+'</h2>';
  if(e.sujet_distant)h+='<p><a href="'+esc(e.sujet_extrait)+'">Sujet</a> <small>(PDF complet, source externe)</small></p>';
  else if(e.s)h+=reader(e.sujet_extrait||e.s,'Sujet',true);
  else if(e.source_web_recue)h+='<p>La copie web est consultable ; original PDF et code à retrouver. Voir les documents complémentaires.</p>';
  else h+='<p>Pas de sujet disponible</p>';
  if(e.document_en_premier)h+='<details id="corr" class="ann-correction"><summary>Voir le corrigé</summary>'+reader(e.cl,'Corrigé rédigé (format document)',true)+reader(e.c,'Télécharger le corrigé PDF',false)+'</details>';
  else if(e.c||e.cl)h+='<details id="corr" class="ann-correction"><summary>'+(e.aide?'Voir le document':'Voir le corrigé')+'</summary>'+(e.c?reader(e.c,e.aide?esc(e.aide):'Corrigé'+(e.cn?' — statut non vérifié':''),true):'')+(e.cl?reader(e.cl,e.corrige_partiel?'Corrigé rédigé partiel (non officiel)':'Corrigé rédigé (non officiel)',!e.c):'')+'</details>';
  app.innerHTML=h+'</div>';
  var back=document.getElementById('bk');
  back.onclick=function(){home();var card=app.querySelectorAll('button.yr')[L().indexOf(e)];if(card)card.focus()};
  back.focus({preventScroll:true});
  if(window.Annales)window.Annales.openIn(app);
  window.scrollTo(0,0);
}
home();
'''
    if all_groups:
        rendered = rendered.replace(
            "return groupKey(e.g)===groupKey(G)", "return G==='all'||groupKey(e.g)===groupKey(G)",
        ).replace(
            '["1","2","r","0"].filter(function(g){return DATA[SER].some',
            '["all","1","2","r","0"].filter(function(g){return g==="all"||DATA[SER].some',
        ).replace(
            "(g==='r'?'Remplacement':GROUPS[g])", "(g==='all'?'Tous les groupes':g==='r'?'Remplacement':GROUPS[g])",
        ).replace(
            "var meta=groupKey(e.g)==='r'?GROUPS[e.g]:'';",
            "var meta=G==='all'||groupKey(e.g)==='r'?GROUPS[e.g]:'';",
        )
    if editions:
        for meta_ in ("    var meta=groupKey(e.g)==='r'?GROUPS[e.g]:'';", "    var meta=G==='all'||groupKey(e.g)==='r'?GROUPS[e.g]:'';"):
            rendered = rendered.replace(meta_, meta_+"\n    if(e.edition)meta+=(meta?' · ':'')+e.edition;")
        rendered = rendered.replace(
            "+e.y+' · '+GROUPS[e.g]+'</h2>';",
            "+e.y+' · '+GROUPS[e.g]+(e.edition?' · '+esc(e.edition):'')+'</h2>';",
        )
    if series_notes:
        rendered = rendered.replace(
            "    return '<button type=", 
            "    if(e.series_note)meta+=(meta?' · ':'')+e.series_note;\n    return '<button type=",
        )
    if s2_corrections:
        rendered=rendered.replace("(e.aide?'Voir le document':'Voir le corrigé')",
                                  "(e.aide&&!e.cl&&!/^Corrigé/i.test(e.aide)?'Voir le document':'Voir le corrigé')")
    if supplements:
        docs = """  if(e.documents && e.documents.length){
    e.documents.filter(function(doc){return doc.type==='illustration';}).forEach(function(doc){
      h+='<p class="ann-illustration-link"><strong><a href="'+esc(doc.href)+'">'+esc(doc.label)+'</a></strong></p>';
    });
    var supplements=e.documents.filter(function(doc){return doc.type!=='illustration';});
    if(supplements.length)h+='<details class="ann-correction"'+(e.source_web_recue?' open':'')+'><summary>Documents complémentaires</summary>'+supplements.map(function(doc){return '<p><a href="'+esc(doc.href)+'">'+esc(doc.label)+'</a></p>'}).join('')+'</details>';
  }"""
        rendered = rendered.replace("  app.innerHTML=h+'</div>';", docs+"\n  app.innerHTML=h+'</div>';")
    return rendered

if __name__=='__main__': main()

# Dernière étape, sur la machine de publication seulement : nom affiché « Annales du Sénégal » (voir tools/nom-du-site.py).
if __name__ == '__main__' and __import__('os').environ.get('GITHUB_ACTIONS') == 'true':
    import runpy
    print(runpy.run_path('tools/nom-du-site.py')['appliquer']('.'), 'fichiers : nom du site mis à jour')

# JSON-LD après toute régénération, y compris le renommage éventuel du site.
if __name__ == '__main__':
    import runpy
    print(runpy.run_path('tools/injecter-jsonld.py')['appliquer']('.'), 'pages : JSON-LD à jour')

# Onglet « Statistiques » des pages de matière (données : tools/statistiques/).
if __name__ == '__main__':
    import runpy
    print(runpy.run_path('tools/generer-statistiques.py')['appliquer']('.'), 'pages : onglet Statistiques posé')
    # Sujets déposés depuis administration/ (liste : depots/depots.json).
    print(runpy.run_path('tools/poser-depots.py')['appliquer']('.'), 'dépôts de l’administrateur posés')
