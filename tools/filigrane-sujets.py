#!/usr/bin/env python3
"""Filigrane très fin sur les sujets (PDF et scans), copie publiée uniquement.

Demande d'Ousmane, 31/12/2026 : garder le nom du site sur une copie imprimée ou reprise ailleurs,
sans gêner la lecture. Le texte indique la provenance gratuite, il ne revendique pas le sujet.
Statut : essai, pas encore branché sur la publication ; attendre l’accord d’Ousmane.
Usage : python3 tools/filigrane-sujets.py --root _site   (jamais sur le dépôt lui-même)
Un fichier illisible, protégé ou douteux est publié tel quel : une erreur ne bloque pas le site.
"""
import argparse, html, io, json, math, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import unquote

HAUT, BAS = 'annalesdusenegal.com', 'Copie gratuite'
BLEU, OPACITE, ANGLE = (0x17, 0x4d, 0x90), .10, 28
MARQUE = '/AnnalesFiligrane'


def sujets(root):
    """Fichiers présentés comme « Sujet » dans les lecteurs, jamais ceux qui servent aussi de corrigé."""
    s, c = set(), set()
    jeton = re.compile(r'<details([^>]*)>|</details>|class="ann-reader"([^>]*)><a href="([^"]*)"[^>]*>([^<]*)')
    for p in root.rglob('*.html'):
        t = p.read_text(encoding='utf-8', errors='ignore')
        if 'ann-reader' not in t:
            continue
        pile = []
        for m in jeton.finditer(t):
            if m[0] == '</details>':
                pile = pile[:-1]
            elif m[0].startswith('<details'):
                pile.append('ann-correction' in m[1])
            else:
                im = re.search(r'data-images="([^"]*)"', m[2])
                for u in json.loads(html.unescape(im[1])) if im else [html.unescape(m[3])]:
                    if re.match(r'[a-z]+:|//', u, re.I):
                        continue
                    q = Path(os.path.normpath(p.parent / unquote(re.split('[?#]', u)[0])))
                    (s if m[4].strip().startswith('Sujet') and not any(pile) else c).add(q)
    # Sujets reliés autrement que par le lecteur, et scans de la page maths S (s1.jpg, s2.jpg…).
    s |= {p for p in root.rglob('*.pdf') if 'sujet' in p.name.lower() and not re.search('corrig', p.name, re.I)}
    for d in ('sujets', 'sujets-lecture'):
        s |= {p for p in (root / d).rglob('s*') if re.fullmatch(r's\d+\.(jpg|jpeg|webp|png)', p.name)}
    r = root.resolve()
    return sorted(p for p in s - c if p.suffix.lower() in {'.pdf', '.jpg', '.jpeg', '.png', '.webp'}
                  and p.is_file() and r in p.resolve().parents)


def positions(w, h):
    """Motif décalé : environ cinq marques sur une page A4, quelle que soit l'échelle."""
    pas_x, pas_y = w * .62, h * .24
    for j in range(4):
        for i in range(-1, 2):
            yield w * .5 + (i + (.5 if j % 2 else 0)) * pas_x, h * .14 + j * pas_y


def pdf(p):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject as N)
    brut = p.read_bytes()
    lu = PdfReader(io.BytesIO(brut))
    if lu.is_encrypted:
        return 'protégé'
    n = len(lu.pages)
    w = PdfWriter(io.BytesIO(brut), incremental=True)
    police = w._add_object(DictionaryObject({N('/Type'): N('/Font'), N('/Subtype'): N('/Type1'), N('/BaseFont'): N('/Helvetica-Bold')}))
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
            t = vl / 595 * 25
            # Repère « vu par le lecteur » ramené dans le repère de la page tournée.
            m = {0: (1, 0, 0, 1, x0, y0), 90: (0, 1, -1, 0, x0 + L, y0), 180: (-1, 0, 0, -1, x0 + L, y0 + H), 270: (0, -1, 1, 0, x0, y0 + H)}[rot]
            c, s = math.cos(math.radians(ANGLE)), math.sin(math.radians(ANGLE))
            o = ['q /Gs gs %.3f %.3f %.3f rg %g %g %g %g %.2f %.2f cm' % (r, g, b, *m)]
            for x, y in positions(vl, vh):
                # Largeurs Helvetica-Bold : 11,06 em et 6,95 em.
                o.append('q %.4f %.4f %.4f %.4f %.2f %.2f cm BT /F %.2f Tf %.2f 0 Td (%s) Tj ET BT /F %.2f Tf %.2f %.2f Td (%s) Tj ET Q'
                         % (c, s, -s, c, x, y, t, -t * 11.06 / 2, HAUT, t * .5, -t * .5 * 6.95 / 2, -t * .75, BAS))
            o.append('Q')
            f = DecodedStreamObject(); f.set_data('\n'.join(o).encode()); f = f.flate_encode()
            f.update({N('/Type'): N('/XObject'), N('/Subtype'): N('/Form'),
                      N('/BBox'): ArrayObject(FloatObject(v) for v in (x0, y0, x0 + L, y0 + H)),
                      N('/Resources'): DictionaryObject({N('/Font'): DictionaryObject({N('/F'): police}), N('/ExtGState'): DictionaryObject({N('/Gs'): gs})})})
            formes[cle] = w._add_object(f)
        res = page.get('/Resources')
        res = DictionaryObject(res.get_object()) if res is not None else DictionaryObject()
        xo = DictionaryObject(res['/XObject'].get_object()) if '/XObject' in res else DictionaryObject()
        if MARQUE in xo:
            return 'déjà marqué'
        xo[N(MARQUE)] = formes[cle]; res[N('/XObject')] = xo; page[N('/Resources')] = res
        ferme = DecodedStreamObject(); ferme.set_data(b'\nQ\nq ' + MARQUE.encode() + b' Do Q\n')
        cont = page.get('/Contents')
        brute = page.raw_get('/Contents') if cont is not None else None
        corps = list(cont.get_object()) if isinstance(cont.get_object() if cont is not None else None, ArrayObject) else ([brute] if brute is not None else [])
        page[N('/Contents')] = ArrayObject([ouvre, *corps, w._add_object(ferme)])
    s = io.BytesIO(); w.write(s); neuf = s.getvalue()
    v = PdfReader(io.BytesIO(neuf))
    assert len(v.pages) == n and all(MARQUE in q['/Resources']['/XObject'] for q in v.pages)
    return neuf


def image(p):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(p); fmt = im.format; dpi = im.info.get('dpi'); im = im.convert('RGB'); L, H = im.size
    t = L / 595 * 25
    f1, f2 = ImageFont.load_default(size=t), ImageFont.load_default(size=t * .5)
    masque = Image.new('L', im.size, 0)
    tuile = Image.new('L', (int(t * 13), int(t * 13)), 0); d = ImageDraw.Draw(tuile); m = tuile.width / 2
    a = round(255 * OPACITE)
    d.text((m, m), HAUT, font=f1, fill=a, anchor='ms', stroke_width=max(0, round(t / 40)), stroke_fill=a)
    d.text((m, m + t * .75), BAS, font=f2, fill=a, anchor='ms')
    tuile = tuile.rotate(ANGLE, Image.BICUBIC)
    for x, y in positions(L, H):
        masque.paste(tuile, (int(x - m), int(H - y - m)), tuile.point(lambda v: 255 if v else 0))
    im.paste(BLEU, (0, 0), masque)
    s = io.BytesIO(); o = {'dpi': dpi} if dpi and fmt == 'JPEG' else {}
    im.save(s, fmt, **({'quality': 88, 'optimize': True, **o} if fmt == 'JPEG' else {'quality': 85} if fmt == 'WEBP' else {}))
    return s.getvalue()


def traiter(p):
    try:
        r = (pdf if p.suffix.lower() == '.pdf' else image)(p)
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
    L = sujets(root)
    with ProcessPoolExecutor() as ex:
        R = list(ex.map(traiter, L, chunksize=8))
    ok = [r for r in R if r[1] == 'ok']
    print(f'Filigrane : {len(ok)} sujets sur {len(L)} ; {sum(r[2] for r in ok) / 1e6:+.1f} Mo')
    for p, e, _ in R:
        if e != 'ok':
            print(' ', p.relative_to(root), ':', e)
