#!/usr/bin/env python3
"""Filigrane très fin, une seule marque par page, sur les documents publiés (PDF, scans, sujets transcrits).

Demande et accord d'Ousmane, 31/12/2026 : garder le nom du site sur une copie imprimée ou reprise ailleurs,
sans gêner la lecture. La marque indique la provenance de la copie, elle ne revendique pas le document.
Usage : python3 tools/filigrane-documents.py --root _site   (jamais sur le dépôt lui-même)
Un fichier illisible, protégé ou douteux est publié tel quel : une erreur ne bloque pas le site.
Exclus : tools/filigrane-exclus.json (documents de tiers dont une marque a été retirée).
"""
import argparse, hashlib, html, io, json, math, os, re, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import unquote

HAUT, BAS = 'Annales du Sénégal', 'annalesdusenegal.com'
BLEU, OPACITE, ANGLE = (0x17, 0x4d, 0x90), .10, 28
TAILLE = 40  # corps du texte pour une page large de 595 points
IMAGES = {'.jpg', '.jpeg', '.png', '.webp'}
MARQUE = '/AnnalesFiligrane'
SVG = ('data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%22560%22%20height=%221100%22%3E%3Cg%20transform=%22rotate%28-28%20280%20550%29%22%20'
       'font-family=%22Arial%2Csans-serif%22%20font-weight=%22700%22%20text-anchor=%22middle%22%20fill=%22%23174d90%22%20fill-opacity=%22.1%22%3E%3Ctext%20x=%22280%22%20y=%22550%22%20'
       'font-size=%2240%22%3EAnnales%20du%20S%C3%A9n%C3%A9gal%3C/text%3E%3Ctext%20x=%22280%22%20y=%22580%22%20font-size=%2220%22%3Eannalesdusenegal.com%3C/text%3E%3C/g%3E%3C/svg%3E')
EXCLUS = set(json.loads((Path(__file__).parent / 'filigrane-exclus.json').read_text(encoding='utf-8'))['fichiers'])


def documents(root):
    """Tous les PDF, et les images qui sont des pages de sujets ou de corrigés."""
    s = {p for p in root.rglob('*.pdf') if 'lecteur-pdf' not in p.parts}
    s |= {p for p in root.rglob('pages/*') if p.suffix.lower() in IMAGES}
    for d in ('sujets', 'sujets-lecture'):
        s |= {p for p in (root / d).rglob('*') if p.stem[:1] in 'sc' and p.stem[1:].isdigit() and p.suffix.lower() in IMAGES}
    s |= {p for p in (root / 'documents-externes').rglob('*') if p.suffix.lower() in IMAGES}
    r = root.resolve()
    for p in root.rglob('*.html'):
        for m in re.finditer(r'data-images="([^"]*)"', p.read_text(encoding='utf-8', errors='ignore')):
            try:
                urls = json.loads(html.unescape(m[1]))
            except ValueError:
                continue
            for u in urls:
                q = Path(os.path.normpath(p.parent / unquote(re.split('[?#]', u)[0])))
                if not re.match('[a-z]+:|//', u, re.I) and q.suffix.lower() in IMAGES and q.is_file() and r in q.resolve().parents:
                    s.add(q)
    return sorted(s)


def transcriptions(root):
    """Sujets HTML du collège et des concours, sans le script commun des documents."""
    n = 0
    style = ('<style>body{position:relative}body::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;'
             'background:url("%s") center top/min(560px,100%%) 1100px repeat-y;-webkit-print-color-adjust:exact;print-color-adjust:exact}</style></head>' % SVG)
    for d in ('concours', 'college'):
        for p in (root / d).rglob('sujets/**/*.html'):
            t = p.read_text(encoding='utf-8')
            if p.name != 'index.html' and '</head>' in t and 'document.js' not in t and 'http-equiv' not in t:
                p.write_text(t.replace('</head>', style, 1), encoding='utf-8'); n += 1
    return n


def octal(s):
    return ''.join(chr(o) if o < 128 else '\\%03o' % o for o in s.encode('cp1252'))


def pdf(p, ajout=True):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject as N, NullObject)
    brut = p.read_bytes()
    lu = PdfReader(io.BytesIO(brut))
    if lu.is_encrypted:
        return 'protégé'
    n = len(lu.pages)
    # Ajout en fin de fichier : le contenu d'origine n'est pas réécrit. Sinon, copie complète.
    w = PdfWriter(io.BytesIO(brut), incremental=True) if ajout else PdfWriter(clone_from=lu)
    police = w._add_object(DictionaryObject({N('/Type'): N('/Font'), N('/Subtype'): N('/Type1'), N('/BaseFont'): N('/Helvetica-Bold'),
                                           N('/Encoding'): N('/WinAnsiEncoding')}))
    gs = w._add_object(DictionaryObject({N('/Type'): N('/ExtGState'), N('/ca'): FloatObject(OPACITE)}))
    ouvre = DecodedStreamObject(); ouvre.set_data(b'q\n'); ouvre = w._add_object(ouvre)
    r, g, b = (x / 255 for x in BLEU)
    formes = {}
    for page in w.pages:
        box = page.cropbox
        x0, y0, L, H = float(box.left), float(box.bottom), float(box.width), float(box.height)
        rot = (page.rotation or 0) % 360
        cle = (x0, y0, L, H, rot)
        if cle not in formes:
            vl, vh = (H, L) if rot in (90, 270) else (L, H)
            t = min(vl / 595, vh / 595) * TAILLE
            # Repère « vu par le lecteur » ramené dans le repère de la page tournée.
            m = {0: (1, 0, 0, 1, x0, y0), 90: (0, 1, -1, 0, x0 + L, y0), 180: (-1, 0, 0, -1, x0 + L, y0 + H), 270: (0, -1, 1, 0, x0, y0 + H)}[rot]
            c, s = math.cos(math.radians(ANGLE)), math.sin(math.radians(ANGLE))
            o = ['q /Gs gs %.3f %.3f %.3f rg %g %g %g %g %.2f %.2f cm' % (r, g, b, *m)]
            for x, y in ((vl / 2, vh / 2),):
                # Largeurs Helvetica-Bold : 9,34 em et 11,06 em. Accents : WinAnsi, écrits en octal.
                o.append('q %.4f %.4f %.4f %.4f %.2f %.2f cm BT /F %.2f Tf %.2f 0 Td (%s) Tj ET BT /F %.2f Tf %.2f %.2f Td (%s) Tj ET Q'
                         % (c, s, -s, c, x, y, t, -t * 9.34 / 2, octal(HAUT), t * .5, -t * .5 * 11.06 / 2, -t * .75, octal(BAS)))
            o.append('Q')
            f = DecodedStreamObject(); f.set_data('\n'.join(o).encode()); f = f.flate_encode()
            f.update({N('/Type'): N('/XObject'), N('/Subtype'): N('/Form'),
                      N('/BBox'): ArrayObject(FloatObject(v) for v in (x0, y0, x0 + L, y0 + H)),
                      N('/Resources'): DictionaryObject({N('/Font'): DictionaryObject({N('/F'): police}), N('/ExtGState'): DictionaryObject({N('/Gs'): gs})})})
            formes[cle] = w._add_object(f)
        res = page.get('/Resources')
        res = DictionaryObject(res.get_object()) if res is not None else DictionaryObject()
        xo = res['/XObject'].get_object() if '/XObject' in res else None
        xo = DictionaryObject(xo) if isinstance(xo, DictionaryObject) else DictionaryObject()
        if MARQUE in xo:
            return 'déjà marqué'
        xo[N(MARQUE)] = formes[cle]; res[N('/XObject')] = xo; page[N('/Resources')] = res
        ferme = DecodedStreamObject(); ferme.set_data(b'\nQ\nq ' + MARQUE.encode() + b' Do Q\n')
        cont = page.get('/Contents')
        brute = page.raw_get('/Contents') if cont is not None else None
        objet = cont.get_object() if cont is not None else None
        corps = list(objet) if isinstance(objet, ArrayObject) else [] if objet is None or isinstance(objet, NullObject) else [brute]
        page[N('/Contents')] = ArrayObject([ouvre, *corps, w._add_object(ferme)])
    s = io.BytesIO(); w.write(s); neuf = s.getvalue()
    v = PdfReader(io.BytesIO(neuf))
    assert len(v.pages) == n and all(MARQUE in q['/Resources']['/XObject'] for q in v.pages)
    # Second avis par Poppler : un PDF que les autres lecteurs n'ouvriraient pas n'est jamais publié.
    if shutil.which('pdfinfo'):
        q = subprocess.run(['pdfinfo', '-'], input=neuf, capture_output=True)
        assert q.returncode == 0 and re.search(rb'^Pages:\s+%d\s*$' % n, q.stdout, re.M), 'refusé par Poppler'
    return neuf


def image(p):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(p); fmt = im.format; dpi = im.info.get('dpi'); im = im.convert('RGB'); L, H = im.size
    t = min(L, H) / 595 * TAILLE
    f1, f2 = ImageFont.load_default(size=t), ImageFont.load_default(size=t * .5)
    masque = Image.new('L', im.size, 0)
    tuile = Image.new('L', (int(t * 13), int(t * 13)), 0); d = ImageDraw.Draw(tuile); m = tuile.width / 2
    a = round(255 * OPACITE)
    d.text((m, m), HAUT, font=f1, fill=a, anchor='ms', stroke_width=max(0, round(t / 40)), stroke_fill=a)
    d.text((m, m + t * .75), BAS, font=f2, fill=a, anchor='ms')
    tuile = tuile.rotate(ANGLE, Image.BICUBIC)
    masque.paste(tuile, (int(L / 2 - m), int(H / 2 - m)))
    im.paste(BLEU, (0, 0), masque)
    s = io.BytesIO(); o = {'dpi': dpi} if dpi and fmt == 'JPEG' else {}
    im.save(s, fmt, **({'quality': 88, 'optimize': True, **o} if fmt == 'JPEG' else {'quality': 85} if fmt == 'WEBP' else {}))
    return s.getvalue()


def traiter(p):
    try:
        if hashlib.sha256(p.read_bytes()).hexdigest() in EXCLUS:
            return p, 'exclu', 0
        if p.suffix.lower() == '.pdf':
            try:
                r = pdf(p)
            except Exception:
                r = pdf(p, ajout=False)
        else:
            r = image(p)
        if isinstance(r, str):
            return p, r, 0
        avant = p.stat().st_size
        if len(r) > 25 * 1024 * 1024 >= avant:  # limite Cloudflare par fichier
            return p, 'trop lourd', 0
        tmp = p.with_name(p.name + '.tmp'); tmp.write_bytes(r); os.replace(tmp, p)
        return p, 'ok', len(r) - avant
    except Exception as e:
        return p, 'laissé intact : ' + type(e).__name__ + ' ' + str(e)[:80], 0


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--root', type=Path, required=True); root = a.parse_args().root
    if (root / '.git').exists():
        sys.exit('Refus : ce dossier est un dépôt Git, les originaux doivent rester intacts.')
    L = documents(root)
    with ProcessPoolExecutor() as ex:
        R = list(ex.map(traiter, L, chunksize=8))
    ok = [r for r in R if r[1] == 'ok']
    print('Sujets transcrits marqués :', transcriptions(root))
    print(f'Filigrane : {len(ok)} documents sur {len(L)} ; {sum(r[2] for r in ok) / 1e6:+.1f} Mo')
    reste = {}
    for p, e, _ in R:
        if e != 'ok':
            reste.setdefault(e, []).append(str(p.relative_to(root)))
    for e, l in reste.items():
        print(f'  {e} : {len(l)}, dont', ', '.join(l[:4]))
