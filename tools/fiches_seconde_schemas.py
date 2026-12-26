"""Schémas en une ligne pour les fiches de Seconde (remplacés par du SVG avant la conversion du mini-format).

chaine: titre | étape | étape …        frise: titre | date = fait | …        cycle: titre | a | b | c …
barres: titre | libellé = valeur | …   pyramide: titre | sommet | … | base   arbre: racine | branche = a, b, c | …
Le titre devient la légende de la figure.
"""
import html
import math
import re
import textwrap

COUL = ['#1b5fc4', '#1e8449', '#b9770e', '#7d3c98', '#c0392b', '#0e6655', '#455a64', '#a04000']
W = 420


def _t(x, y, lignes, taille=14, ancre='middle', coul='#fff', gras=True):
    h = taille * 1.25
    y0 = y - (len(lignes) - 1) * h / 2 + taille * .35
    return ''.join(f'<text x="{x:.0f}" y="{y0 + i*h:.0f}" text-anchor="{ancre}" fill="{coul}" font-size="{taille}"'
                   + (' font-weight="700"' if gras else '') + f'>{html.escape(l)}</text>' for i, l in enumerate(lignes))


def _w(t, n):
    return textwrap.wrap(t, n) or ['']


def _svg(h, corps, titre):
    return (f'svg:<svg viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{html.escape(titre, quote=True)}" font-family="system-ui,sans-serif">'
            + corps + f'</svg>\ncap:{titre}')


def chaine(titre, *et):
    y, s = 8, []
    for i, e in enumerate(et):
        l = _w(e, 46); h = 20 + 18 * len(l)
        s.append(f'<rect x="20" y="{y}" width="380" height="{h}" rx="10" fill="{COUL[i % 8]}"/>' + _t(210, y + h/2, l))
        y += h
        if i < len(et) - 1:
            s.append(f'<path d="M210 {y}V{y+14}M203 {y+10}L210 {y+18}L217 {y+10}" stroke="currentColor" stroke-width="2.4" fill="none"/>'); y += 20
    return _svg(y + 8, ''.join(s), titre)


def frise(titre, *ev):
    y, s = 10, []
    for i, e in enumerate(ev):
        d, t = (x.strip() for x in e.split('=', 1)); l = _w(t, 34); ld = _w(d, 13); h = max(34, 14 + 18 * max(len(l), len(ld)))
        c = COUL[i % 8]
        s.append(f'<circle cx="128" cy="{y+h/2:.0f}" r="7" fill="{c}"/>' + _t(112, y + h/2, ld, 13, 'end', c) + _t(146, y + h/2, l, 14, 'start', 'currentColor', False))
        y += h + 4
    return _svg(y + 6, f'<path d="M128 6V{y}" stroke="currentColor" stroke-opacity=".45" stroke-width="3"/>' + ''.join(s), titre)


def cycle(titre, *et):
    n = len(et); R, cx, cy = 138, 210, 178; s = []
    for i in range(n):
        a = -math.pi/2 + 2*math.pi*(i + .5)/n
        x, y = cx + R*math.cos(a), cy + R*math.sin(a); tx, ty = -math.sin(a), math.cos(a)
        s.append(f'<path d="M{x-9*tx-6*ty:.0f} {y-9*ty+6*tx:.0f}L{x+6*tx:.0f} {y+6*ty:.0f}L{x-9*tx+6*ty:.0f} {y-9*ty-6*tx:.0f}Z" fill="currentColor"/>')
    for i, e in enumerate(et):
        a = -math.pi/2 + 2*math.pi*i/n; x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        l = _w(e, 15); h = 14 + 16*len(l)
        s.append(f'<rect x="{x-62:.0f}" y="{y-h/2:.0f}" width="124" height="{h}" rx="12" fill="{COUL[i % 8]}"/>' + _t(x, y, l, 12.5))
    return _svg(356, f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="currentColor" stroke-opacity=".5" stroke-width="2.6"/>' + ''.join(s), titre)


def barres(titre, *v):
    d = [(a.strip(), b.strip()) for a, b in (x.rsplit('=', 1) for x in v)]
    num = [float(re.match(r'-?[\d ,.]+', b)[0].replace(' ', '').replace(',', '.')) for _, b in d]; m = max(num); y, s = 8, []
    for i, ((a, b), n) in enumerate(zip(d, num)):
        s.append(_t(20, y + 10, [a], 13, 'start', 'currentColor', False) + f'<rect x="20" y="{y+20}" width="{max(3, 290*n/m):.0f}" height="18" rx="4" fill="{COUL[i % 8]}"/>'
                 + _t(28 + 290*n/m, y + 29, [b], 13, 'start', 'currentColor')); y += 48
    return _svg(y, ''.join(s), titre)


def pyramide(titre, *et):
    n = len(et); s = []; y = 8
    for i, e in enumerate(et):
        w = 170 + (400 - 170) * i / max(1, n - 1); l = _w(e, int(w/8.2)); h = 18 + 17*len(l)
        s.append(f'<rect x="{210-w/2:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="5" fill="{COUL[i % 8]}"/>' + _t(210, y + h/2, l, 13)); y += h + 4
    return _svg(y + 4, ''.join(s), titre)


def arbre(racine, *br):
    l = _w(racine, 40); h = 16 + 18*len(l); s = [f'<rect x="60" y="6" width="300" height="{h}" rx="10" fill="#1d2540"/>' + _t(210, 6 + h/2, l)]
    y = h + 22; y0 = 6 + h; bas = y
    for i, b in enumerate(br):
        a, c = ([x.strip() for x in b.split('=', 1)] + [''])[:2]; la, lc = _w(a, 17), _w(c, 27) if c else []
        hh = 14 + 17*max(len(la), len(lc)); k = COUL[i % 8]
        s.append(f'<path d="M20 {y+hh/2:.0f}H40" stroke="currentColor" stroke-width="2"/><rect x="40" y="{y}" width="150" height="{hh}" rx="8" fill="{k}"/>' + _t(115, y + hh/2, la, 13))
        if c: s.append(f'<rect x="196" y="{y}" width="216" height="{hh}" rx="8" fill="{k}" fill-opacity=".14" stroke="{k}"/>' + _t(204, y + hh/2, lc, 13, 'start', 'currentColor', False))
        bas = y + hh/2; y += hh + 8
    s.insert(0, f'<path d="M100 {y0}V{y0+8}H20V{bas:.0f}" stroke="currentColor" stroke-width="2" fill="none"/>')
    return _svg(y + 2, ''.join(s), racine)


def developper(texte):
    # « 1. … 2. … 3. … » sur une seule ligne : une étape par ligne.
    texte = re.sub(r'^1\. .* 2\. .*$', lambda m: re.sub(r' (?=\d\. )', '\n', m[0]), texte, flags=re.M)
    F = dict(chaine=chaine, frise=frise, cycle=cycle, barres=barres, pyramide=pyramide, arbre=arbre)
    return re.sub(r'^(chaine|frise|cycle|barres|pyramide|arbre): ?(.+)$',
                  lambda m: F[m[1]](*[x.strip() for x in m[2].split(' | ')]), texte, flags=re.M)
