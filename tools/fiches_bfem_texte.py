"""Mini-format des fiches BFEM (.txt) → blocs HTML.

# titre | icone          = Bloc (À retenir, cours)    =ex / =meth / =piege / =exo : bloc coloré
- liste    1. liste numérotée    |a|b| tableau (1re ligne = en-têtes)    **gras**    $math$
E titre / C corrigé (exercices)    svg: code brut    cap: légende
repere: xmin xmax ymin ymax ; dte a b couleur nom ; vert x couleur nom ; pt x y nom ; seg x1 y1 x2 y2 couleur ;
        crb couleur nom expr [a b] ; arc x y r a1 a2 couleur nom ; vec x1 y1 x2 y2 couleur nom ; poly couleur x y x y … ; cercle x y r couleur ; brise couleur x y x y …
"""
import html
import re

C = {'b': '#1b5fc4', 'r': '#c0392b', 'v': '#16a085', 'o': '#d68910', 'm': '#7d3c98'}


def inline(t):
    maths = []
    def garde(m):
        maths.append('\\(' + html.escape(m[1], quote=False) + '\\)')
        return f'\x00{len(maths)-1}\x00'
    t = re.sub(r'\$(.+?)\$', garde, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return re.sub('\x00(\\d+)\x00', lambda m: maths[int(m[1])], t)


def f(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def repere(spec):
    parts = [p.split() for p in spec.split(' ; ')]
    x0, x1, y0, y1 = map(float, parts[0])
    u = min(400 / (x1 - x0), 340 / (y1 - y0), 44)
    W, H = (x1 - x0) * u + 30, (y1 - y0) * u + 30
    X, Y = lambda x: 15 + (float(x) - x0) * u, lambda y: 15 + (y1 - float(y)) * u
    s = [f'<svg viewBox="0 0 {f(W)} {f(H)}" role="img" aria-label="Figure dans un repère orthonormé" font-family="sans-serif" font-size="14">']
    i = int(x0)
    while i <= x1:
        s.append(f'<path d="M{f(X(i))} {f(Y(y0))}V{f(Y(y1))}" stroke="currentColor" stroke-opacity=".13"/>'); i += 1
    i = int(y0)
    while i <= y1:
        s.append(f'<path d="M{f(X(x0))} {f(Y(i))}H{f(X(x1))}" stroke="currentColor" stroke-opacity=".13"/>'); i += 1
    s.append(f'<path d="M{f(X(x0))} {f(Y(0))}H{f(X(x1))}M{f(X(0))} {f(Y(y0))}V{f(Y(y1))}" stroke="currentColor" stroke-width="1.8"/>')
    s.append(f'<g fill="currentColor"><text x="{f(X(0)-12)}" y="{f(Y(0)+15)}">0</text><text x="{f(X(1)-4)}" y="{f(Y(0)+16)}">1</text><text x="{f(X(0)-13)}" y="{f(Y(1)+5)}">1</text></g>')
    def txt(x, y, t, c='currentColor'):
        return f'<text x="{f(x)}" y="{f(y)}" fill="{c}" font-weight="700">{html.escape(t.replace("_", " "))}</text>'
    for p in parts[1:]:
        k, a = p[0], p[1:]
        if k == 'dte':
            m, b, c = float(a[0]), float(a[1]), C[a[2]]
            pts = [(x, m * x + b) for x in (x0, x1) if y0 <= m * x + b <= y1]
            if m: pts += [((y - b) / m, y) for y in (y0, y1) if x0 <= (y - b) / m <= x1]
            pts = sorted(set((round(x, 4), round(y, 4)) for x, y in pts)); (xa, ya), (xb, yb) = pts[0], pts[-1]
            s.append(f'<path d="M{f(X(xa))} {f(Y(ya))}L{f(X(xb))} {f(Y(yb))}" stroke="{c}" stroke-width="2.6"/>')
            if len(a) > 3 and a[3] != '-': s.append(txt(min(X(xb) - (38 if m > 0 else 14), W - 34), Y(yb) + (18 if m > 0 else -20), a[3], c))
        elif k == 'vert':
            s.append(f'<path d="M{f(X(a[0]))} {f(Y(y0))}V{f(Y(y1))}" stroke="{C[a[1]]}" stroke-width="2.6"/>')
            if len(a) > 2: s.append(txt(X(a[0]) + 5, Y(y1) + 16, a[2], C[a[1]]))
        elif k == 'pt':
            s.append(f'<circle cx="{f(X(a[0]))}" cy="{f(Y(a[1]))}" r="4" fill="#c0392b"/>' + txt(X(a[0]) + 7, Y(a[1]) - 7, a[2]))
        elif k == 'seg':
            s.append(f'<path d="M{f(X(a[0]))} {f(Y(a[1]))}L{f(X(a[2]))} {f(Y(a[3]))}" stroke="{C[a[4]]}" stroke-width="2.4" stroke-dasharray="6 4"/>')
        elif k == 'vec':
            xa, ya, xb, yb = X(a[0]), Y(a[1]), X(a[2]), Y(a[3]); L = ((xb-xa)**2 + (yb-ya)**2) ** .5; ux, uy = (xb-xa)/L, (yb-ya)/L
            s.append(f'<path d="M{f(xa)} {f(ya)}L{f(xb-9*ux)} {f(yb-9*uy)}" stroke="{C[a[4]]}" stroke-width="2.8"/><path d="M{f(xb)} {f(yb)}L{f(xb-12*ux+5*uy)} {f(yb-12*uy-5*ux)}L{f(xb-12*ux-5*uy)} {f(yb-12*uy+5*ux)}Z" fill="{C[a[4]]}"/>')
            if len(a) > 5: s.append(txt((xa+xb)/2 + 9*abs(uy) + 2, (ya+yb)/2 - 9*abs(ux), a[5], C[a[4]]))
        elif k in ('poly', 'brise'):
            pts = 'L'.join(f'{f(X(a[i]))} {f(Y(a[i+1]))}' for i in range(1, len(a), 2))
            s.append(f'<path d="M{pts}' + ('Z' if k == 'poly' else '') + f'" fill="{C[a[0]] if k == "poly" else "none"}" fill-opacity=".18" stroke="{C[a[0]]}" stroke-width="2.4"/>')
        elif k == 'crb':  # crb couleur nom expression_en_x (sans espace) [a b]
            import math
            env = {'__builtins__': {}, 'sqrt': math.sqrt, 'cos': math.cos, 'sin': math.sin, 'pi': math.pi, 'abs': abs, 'floor': math.floor}
            xa, xb = (float(a[3]), float(a[4])) if len(a) > 4 else (x0, x1)
            d, lv, prec = '', False, None
            for i in range(401):
                x = xa + (xb - xa) * i / 400
                try: y = eval(a[2], env, {'x': x})
                except (ZeroDivisionError, ValueError): lv = False; continue
                if not (y0 <= y <= y1) or (prec is not None and abs(y - prec) > (y1 - y0) / 3): lv = False
                prec = y
                if y0 <= y <= y1: d += f'{"L" if lv else "M"}{f(X(x))} {f(Y(y))}'; lv = True; dernier = (x, y)
            s.append(f'<path d="{d}" fill="none" stroke="{C[a[0]]}" stroke-width="2.6"/>')
            if a[1] != '-': s.append(txt(min(X(dernier[0]) + 4, W - 34), max(14, Y(dernier[1]) + 16), a[1], C[a[0]]))
        elif k == 'arc':  # arc x y rayon angle1 angle2 couleur nom (degrés)
            import math
            cx, cy, ra, d1, d2 = map(float, a[:5]); p = lambda d, q=ra: (X(cx + q*math.cos(math.radians(d))), Y(cy + q*math.sin(math.radians(d))))
            (xa, ya), (xb, yb) = p(d1), p(d2)
            s.append(f'<path d="M{f(xa)} {f(ya)}A{f(ra*u)} {f(ra*u)} 0 {int(abs(d2-d1) > 180)} {int(d2 < d1)} {f(xb)} {f(yb)}" fill="none" stroke="{C[a[5]]}" stroke-width="2.6"/>')
            if len(a) > 6: q = p((d1+d2)/2, ra*1.25); s.append(txt(q[0], q[1] + 5, a[6], C[a[5]]))
        elif k == 'cercle':
            s.append(f'<circle cx="{f(X(a[0]))}" cy="{f(Y(a[1]))}" r="{f(float(a[2])*u)}" fill="none" stroke="{C[a[3]]}" stroke-width="2.4"/>')
        else:
            raise ValueError(k)
    return ''.join(s) + '</svg>'


def convertir(texte):
    out, mode, exo = [], None, False
    def ferme():
        nonlocal mode
        if mode: out.append({'ul': '</ul>', 'ol': '</ol>', 't': '</table></div>'}[mode]); mode = None
    def ouvre(m):
        nonlocal mode
        if mode != m: ferme(); out.append({'ul': '<ul>', 'ol': '<ol>', 't': '<div class="tbl"><table>'}[m]); mode = m; return True
    ouvert = fig = False
    colonnes = 0
    titre, icone = re.match(r'# (.+?) \| (.+)', texte).groups()
    for l in texte.split('\n')[1:]:
        l = l.strip()
        if fig and not l.startswith('cap:'): out.append('</div>'); fig = False
        if not l: ferme(); continue
        if m := re.match(r'=(exo|ex|meth|piege)? ?(.*)', l):
            ferme()
            if ouvert: out.append('</section>')
            ouvert = True; c = f' {m[1]}' if m[1] else ''
            out.append(f'<section{" id=" + chr(34) + "entrainement" + chr(34) if m[1] == "exo" else ""} class="box{c}"><h2>{inline(m[2] or "À vous de jouer")}</h2>')
            exo = m[1] == 'exo'; n = 0
        elif exo and (m := re.match(r'E (?:\[(.+?)\] )?(.*)', l)):
            n += 1; ferme(); out.append(f'<h3>Exercice {n}{" · " + m[1] if m[1] else ""}</h3><p>{inline(m[2])}</p>')
        elif exo and l.startswith('C '):
            ferme(); out.append('<details><summary>Voir le corrigé</summary>' + ''.join(f'<p>{inline(p)}</p>' for p in l[2:].split(' // ')) + '</details>')
        elif l.startswith('- '): ouvre('ul'); out.append(f'<li>{inline(l[2:])}</li>')
        elif m := re.match(r'\d\. (.*)', l): ouvre('ol'); out.append(f'<li>{inline(m[1])}</li>')
        elif l.strip() == '---': ferme()  # sépare deux tableaux qui se suivent
        elif l.startswith('|'):
            n = len(l[1:-1].split('|'))
            if colonnes and n != colonnes: ferme()  # autre nombre de colonnes : nouveau tableau
            colonnes = n
            tag = 'th' if ouvre('t') else 'td'
            # les barres de valeur absolue s'écrivent \lvert \rvert dans un tableau
            out.append('<tr>' + ''.join(f'<{tag}>{inline(c.strip())}</{tag}>' for c in l[1:-1].split('|')) + '</tr>')
        elif l.startswith('svg:'): ferme(); out.append('<div class="fig">' + l[4:].strip()); fig = True
        elif l.startswith('repere:'): ferme(); out.append('<div class="fig">' + repere(l[7:])); fig = True
        elif l.startswith('cap:'): out.append(f'<p class="cap">{inline(l[4:].strip())}</p></div>'); fig = False
        else: ferme(); out.append(f'<p>{inline(l)}</p>')
    ferme()
    if ouvert: out.append('</section>')
    return titre, icone, '\n'.join(out)
