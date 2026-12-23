"""Leçons originales par chapitre et illustrations accessibles."""
import json,re,math
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

def texte(v):
    assert isinstance(v,str) and v.strip(), v
    return escape(v)

def charger():
    result={}
    for path in sorted(Path('tools').glob('lecons-chapitres-*.json')):
        data=json.loads(path.read_text(encoding='utf-8'))
        assert not result.keys() & data.keys(),path
        for mat,lecons in data.items():
            assert re.fullmatch(r'[a-z0-9-]+',mat) and isinstance(lecons,list) and lecons
            ids=set()
            for f in lecons:
                ident=f['id']
                assert re.fullmatch(r'[a-z0-9-]+',ident) and ident not in ids,mat
                ids.add(ident)
                for k in ('titre','objectif','exercice','reponse'):texte(f[k])
                assert len(f['sections'])>=3,(mat,ident)
                for s in f['sections']:
                    texte(s['titre'])
                    assert len(s['paragraphes'])>=1 and all(texte(p) for p in s['paragraphes']),ident
                assert len(f['references'])>0,ident
                for source in f['references']:
                    texte(source['titre'])
                    u=urlsplit(source['url'])
                    assert u.scheme=='https' and u.hostname and not (u.username or u.password),source
                if f.get('series'):
                    assert all(re.fullmatch(r'[a-z0-9-]+',s) for s in f['series']),ident
                if f.get('lang'):assert f['lang'] in ('ar','fr','en','it','pt','ru','es','de','la','grc'),ident
                if f.get('revision'):
                    rev=f['revision']
                    for key in ('prerequis','au_bac','verifier','explication'):texte(rev[key])
                if f.get('banque_exercices'):
                    assert re.fullmatch(r'exercices/[a-z0-9-]+\.html',f['banque_exercices']),ident
                    assert Path(f['banque_exercices']).is_file(),ident
                    if f.get('libelle_banque'):texte(f['libelle_banque'])
                if f.get('figure'):figure(f['figure'])
        result.update(data)
    return result

def chemin(mat,f):
    return f'fiches/revision/{mat}/chapitre-{f["id"]}.html'

def barres_parts_mondiales(f, title, caption):
    """Deux parts en %, barres horizontales groupées et tableau accessible."""
    rows = f['lignes']
    assert len(rows) == 3 and all(len(r) == 3 for r in rows), f
    assert len({r[0] for r in rows}) == len(rows), f
    assert all(type(v) is int and 0 <= v <= 100 for r in rows for v in r[1:]), f
    assert all(sum(r[i] for r in rows) == 100 for i in (1, 2)), f
    axis_max = min(100, 10 * math.ceil(max(v for r in rows for v in r[1:]) / 10) + 10)
    plot_x, width = 54, 255
    x = lambda v: plot_x + width * v / axis_max
    svg = [
        f'<svg viewBox="0 0 360 281" role="img" aria-labelledby="pm-title pm-desc" xmlns="http://www.w3.org/2000/svg">',
        f'<title id="pm-title">{title}</title>',
        '<desc id="pm-desc">Deux barres par région, même échelle depuis zéro. Toutes les valeurs sont dans le tableau qui suit.</desc>',
        '<g font-family="system-ui,sans-serif" font-size="15" fill="#17283c">',
        '<text x="54" y="21">Part du total mondial (%)</text>',
        '<rect x="54" y="35" width="17" height="12" rx="2" fill="#155f83"/><text x="79" y="46">Population</text>',
        '<rect x="196" y="35" width="17" height="12" rx="2" fill="#985020"/><text x="221" y="46">PIB</text>',
    ]
    step = 20 if axis_max >= 90 else 10
    for v in sorted(set(range(0, axis_max + 1, step)) | {axis_max}):
        xx = x(v)
        svg.append(f'<path d="M{xx:.2f} 65V244" stroke="#bccbd7"/><text x="{xx:.2f}" y="265" text-anchor="middle">{v}</text>')
    svg.append('<path d="M54 65V244H309" fill="none" stroke="#455d72" stroke-width="1.5"/>')
    for i, (name, population, pib) in enumerate(rows):
        yy = 75 + 57 * i
        svg.append(f'<text x="32" y="{yy + 22}" font-weight="700" text-anchor="middle">{texte(name)}</text>')
        for dy, v, color in [(0, population, '#155f83'), (21, pib, '#985020')]:
            xx = x(v)
            svg.append(f'<rect x="54" y="{yy+dy}" width="{xx-54:.2f}" height="15" rx="2" fill="{color}"/>'
                       f'<text x="{xx+5:.2f}" y="{yy+dy+13}">{v}</text>')
    svg.append('</g></svg>')
    values = ''.join(f'<tr><th scope="row">{texte(r[0])}</th><td>{r[1]} %</td><td>{r[2]} %</td></tr>' for r in rows)
    return (f'<figure class="lc-figure"><h3>{title}</h3>' + ''.join(svg) +
            f'<figcaption>{caption}</figcaption><details><summary>Lire les valeurs du graphique</summary>'
            '<div class="lc-table-wrap" role="region" tabindex="0" aria-label="Valeurs du graphique de population et PIB">'
            '<table><thead><tr><th scope="col">Région</th><th scope="col">Population</th><th scope="col">PIB</th></tr></thead>'
            f'<tbody>{values}</tbody></table></div></details></figure>')


def structure_pib_100(f, title, caption):
    """Deux bandes verticales : parts calculées sur les montants de leur année."""
    montants = f['montants']
    assert len(montants) == 2 and all(len(m) == 3 for m in montants), f
    assert all(type(v) is int and v > 0 for m in montants for v in m), f
    parts = [[100 * v / sum(m) for v in m] for m in montants]
    noms = ('Primaire', 'Secondaire', 'Tertiaire')
    couleurs = ('#18577a', '#695293', '#885022')
    fmt = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.').replace('.', ',')
    svg = [
        '<svg viewBox="0 0 320 314" role="img" aria-labelledby="sp-title sp-desc" xmlns="http://www.w3.org/2000/svg">',
        f'<title id="sp-title">{title}</title>',
        '<desc id="sp-desc">Deux bandes verticales de 0 à 100 %. Les valeurs et les montants figurent dans le tableau qui suit.</desc>',
        '<g font-family="system-ui,sans-serif" font-size="15" fill="#17283c">',
        '<text x="55" y="21">Part du PIB (%)</text>',
    ]
    for v in range(0, 101, 25):
        yy = 229 - 1.8 * v
        svg.append(f'<path d="M56 {yy:.2f}H293" stroke="#bccbd7"/>'
                   f'<text x="46" y="{yy+5:.2f}" text-anchor="end">{v}</text>')
    for x, annee, valeurs in zip((86, 200), ('A', 'B'), parts):
        bas = 229
        for v, couleur in zip(valeurs, couleurs):
            h = 1.8 * v
            haut = bas - h
            svg.append(f'<rect x="{x}" y="{haut:.3f}" width="68" height="{h:.3f}" fill="{couleur}" stroke="#fff"/>')
            if h >= 22:
                svg.append(f'<text x="{x+34}" y="{haut+h/2+5:.3f}" style="fill:#fff" text-anchor="middle">{fmt(v)} %</text>')
            bas = haut
        svg.append(f'<text x="{x+34}" y="253" text-anchor="middle" font-weight="700">Année {annee}</text>')
    for x, nom, couleur in zip((13, 114, 232), noms, couleurs):
        svg.append(f'<rect x="{x}" y="276" width="12" height="12" rx="2" fill="{couleur}"/>'
                   f'<text x="{x+17}" y="287" style="font-size:16px">{nom}</text>')
    svg.append('</g></svg>')
    rows = ''.join(f'<tr><th scope="row" style="font-size:.875rem;white-space:nowrap">{n}</th><td>{montants[0][i]} · {fmt(parts[0][i])} %</td>'
                   f'<td>{montants[1][i]} · {fmt(parts[1][i])} %</td></tr>' for i, n in enumerate(noms))
    rows += f'<tr><th scope="row">Total</th><td>{sum(montants[0])} · 100 %</td><td>{sum(montants[1])} · 100 %</td></tr>'
    return (f'<figure class="lc-figure"><h3>{title}</h3>' + ''.join(svg) +
            f'<figcaption>{caption}</figcaption><details><summary>Lire les valeurs du graphique</summary>'
            '<div class="lc-table-wrap" role="region" tabindex="0" aria-label="Valeurs du graphique de structure du PIB">'
            '<table><caption>Montants en milliards de F CFA et parts en %</caption><thead><tr>'
            '<th scope="col">Secteur</th><th scope="col">Année A</th><th scope="col">Année B</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></details></figure>')


def figure(f):
    title=texte(f['titre'])
    caption=texte(f['legende'])
    if f.get('type')=='structure-pib-100':
        return structure_pib_100(f, title, caption)
    if f.get('type')=='parts-mondiales':
        return barres_parts_mondiales(f, title, caption)
    if f.get('type')=='tableau':
        cols=f['entetes']
        assert 2<=len(cols)<=4 and all(len(r)==len(cols) for r in f['lignes']),f
        head=''.join(f'<th scope="col">{texte(c)}</th>' for c in cols)
        rows=''.join('<tr>'+''.join(f'<td dir="auto">{texte(c)}</td>' for c in r)+'</tr>' for r in f['lignes'])
        return (f'<figure class="lc-figure"><h3>{title}</h3><div class="lc-table-wrap" tabindex="0" role="region" aria-label="{title}">'
                f'<table aria-label="{title}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
                f'<figcaption>{caption}</figcaption></figure>')
    if f.get('type')=='etapes':
        assert 2<=len(f['etapes'])<=6,f
        cards=''.join(f'<li><b>{texte(x["titre"])}</b><span>{texte(x["texte"])}</span></li>' for x in f['etapes'])
        return f'<figure class="lc-figure"><h3>{title}</h3><ol class="lc-etapes">{cards}</ol><figcaption>{caption}</figcaption></figure>'
    if f.get('type')=='greffe-placage-s4':
        # Dessin de principe original : le trait foncé marque le bord de contact.
        svg = """<svg viewBox="0 0 360 412" role="img" aria-labelledby="gp-titre gp-desc" xmlns="http://www.w3.org/2000/svg">
<title id="gp-titre">Les trois temps de la greffe par placage</title>
<desc id="gp-desc">Le rameau de la variété choisie est appliqué contre le côté du porte-greffe. Leurs cambiums se touchent à la jonction, tenue par une ligature. Après la reprise, une pousse sort du greffon vers le haut et le porte-greffe est rabattu au-dessus de la jonction.</desc>
<g fill="#f2f7fb" stroke="#c7d7e4"><rect x="3" y="4" width="354" height="126" rx="12"/><rect x="3" y="138" width="354" height="126" rx="12"/><rect x="3" y="272" width="354" height="136" rx="12"/></g>
<g stroke="#704621" stroke-width="2.2" fill="#edcfa4" stroke-linejoin="round">
<path d="M37 24h27v29l-7 11 7 11v36H37z"/>
<path d="M52 157h29v50l-6 10 6 8v22H52z"/>
<path d="M52 319h29v30l-6 10 6 8v25H52z"/>
</g>
<g stroke="#704621" stroke-width="2" fill="none" stroke-linecap="round">
<path d="M46 109l-11 9m18-9 12 9m-4-10 14 7m-13 130 14 8m-19-7-10 9m16 138 14 13m-19-11-9 9"/>
</g>
<g stroke="#1b604d" stroke-width="2.2" fill="#a5d6bd" stroke-linejoin="round">
<path d="M103 32h14v63l-14 13V78l5-9-5-8z"/>
<path d="M81 168h15v45l-15 17-6-13 6-10z"/>
<path d="M81 311h15v45l-15 17-6-14 6-10z"/>
</g>
<g stroke="#1b604d" stroke-width="2.1" fill="#c6ead5" stroke-linecap="round">
<path d="M111 49q14-19 21-8-7 15-21 8m-23 134q15-18 25-8-6 14-25 8m1 126q8-30 27-21-3 15-27 21"/>
</g>
<g stroke="#004e51" stroke-width="3" stroke-linecap="round"><path d="M63 54l-6 10 6 10m40-12 5 7-5 9m-23 129-5 10 5 9m0 123-5 10 5 9"/></g>
<g fill="none" stroke="#77437d" stroke-width="3" stroke-linecap="round"><path d="M48 211l52-4m-52 13 52-4m-52 13 52-4"/></g>
<path d="M48 316h34" fill="none" stroke="#a53e39" stroke-width="2.5" stroke-dasharray="4 3"/>
<g fill="#143a55" font-family="system-ui,sans-serif" font-weight="750" style="font-size:17px">
<text x="137" y="34">1. Préparer</text><text x="137" y="168">2. Maintenir le placage</text><text x="137" y="302">3. Observer la reprise</text>
</g>
<g fill="#253b4f" font-family="system-ui,sans-serif" style="font-size:14px">
<text x="137" y="56">Brun : porte-greffe</text><text x="137" y="76">avec ses racines.</text><text x="137" y="96">Vert : greffon de la</text><text x="137" y="116">variété choisie.</text>
<text x="137" y="194">Trait : bord de contact</text><text x="137" y="215">des cambiums.</text><text x="137" y="236">Violet : ligature.</text>
<text x="137" y="328">Pousse issue du greffon.</text><text x="137" y="349">Pointillé : rabattage</text><text x="137" y="370">après reprise, au-dessus</text><text x="137" y="391">de la jonction.</text>
</g>
</svg>"""
        return f'<figure class="lc-figure"><h3>{title}</h3>{svg}<figcaption>{caption}</figcaption></figure>'

    if f.get('type')=='plantation-s4':
        # Deux bandes de 20 × 30 m et une allée de 8 m, à 5 unités SVG par mètre.
        cols=[46,66,86,106,126,186,206,226,246,266]
        grille=''.join(f'<path d="M{x} 58V208"/>' for x in cols)
        pieds=''.join(f'<circle cx="{x}" cy="{65.5+15*i}" r="2.6"/>' for x in cols for i in range(10))
        svg=f"""<svg viewBox="0 0 360 324" role="img" aria-label="Plan de la parcelle : deux bandes utiles de 20 m de large avec une allée de 8 m entre elles. Chaque bande contient cinq rangées de dix pieds sur 30 m de longueur. Quatre mètres entre rangées, trois mètres entre pieds." xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="s4-allee" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#f3f4f6"/><path d="M-2 2L2 -2M0 8L8 0M6 10L10 6" stroke="#64748b" stroke-width="1"/></pattern></defs>
<rect x="36" y="58" width="240" height="150" fill="#edf8ee" stroke="#274c3b" stroke-width="1.5"/>
<rect x="136" y="58" width="40" height="150" fill="url(#s4-allee)" stroke="#374151" stroke-width="1.5"/>
<g fill="none" stroke="#4b6a57" stroke-opacity=".35" stroke-width="1">{grille}</g>
<g fill="#166534">{pieds}</g>
<g stroke="#183452" stroke-width="1.4" fill="none">
<path d="M36 40H136m-100-5v10m100-10v10 M136 40H176m0-5v10 M176 40H276m0-5v10 M297 58V208m-5-150h10m-10 150h10"/>
<path d="M46 224H66m-20-4v8m20-8v8 M273 65.5H282V80.5H273"/>
</g>
<g font-family="system-ui,sans-serif" font-weight="650" font-size="16" fill="#183452" text-anchor="middle" style="font-size:16px">
<text x="86" y="29">20 m</text><text x="156" y="29">8 m</text><text x="226" y="29">20 m</text>
<text x="320" y="134">30 m</text>
<text x="56" y="249">4 m</text>
<text x="318" y="75">3 m</text>
<text x="86" y="275">50 pieds</text><text x="226" y="275">50 pieds</text>
<text x="156" y="307" fill="#374151">Zone hachurée : allée</text>
</g></svg>"""
        return f'<figure class="lc-figure"><h3>{title}</h3>{svg}<figcaption>{caption}</figcaption></figure>'
    if f.get('type')=='tetraedre-f6':
        svg = """<svg viewBox="0 0 360 245" role="img" aria-label="Tétraèdre de sommet S et base ABC. La hauteur SH, en pointillés, rejoint H à angle droit dans le plan de la base." xmlns="http://www.w3.org/2000/svg">
<path d="M56 202 L305 202 L222 114 Z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M56 202 L172 33 L305 202" fill="none" stroke="#1e3a8a" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M172 33 L222 114" fill="none" stroke="#4f79c7" stroke-width="2.4" stroke-dasharray="5 5"/>
<path d="M172 33 V174" fill="none" stroke="#b74275" stroke-width="3" stroke-dasharray="6 5"/>
<path d="M172 161 H185 V174 H172 M185 174 H201" fill="none" stroke="#b74275" stroke-width="2"/>
<g fill="#4f79c7"><circle cx="56" cy="202" r="3.5"/><circle cx="305" cy="202" r="3.5"/><circle cx="222" cy="114" r="3.5"/><circle cx="172" cy="33" r="3.5"/></g>
<circle cx="172" cy="174" r="3.5" fill="#b74275"/>
<g font-family="system-ui,sans-serif" font-weight="700" font-size="18" fill="#172554">
<text x="40" y="221">A</text><text x="308" y="221">B</text><text x="232" y="117">C</text><text x="166" y="23">S</text></g>
<g font-family="system-ui,sans-serif" font-weight="700" font-size="16" fill="#831843">
<text x="150" y="179">H</text><text x="139" y="132">SH</text></g>
</svg>"""
        return f'<figure class="lc-figure"><h3>{title}</h3>{svg}<figcaption>{caption}</figcaption></figure>'
    if f.get('type')=='mediatrices-f6':
        # Repère orthonormé : O=(200,310), une unité vaut 60.
        # A=(-1,0), B=(3,0), C=(1,4) et M=(1,1.5).
        return f'''<figure class="lc-figure"><h3>{title}</h3>
<svg viewBox="0 0 520 405" role="img" aria-label="Dans le repère, A est en moins un, zéro, B en trois, zéro et C en un, quatre. Les médiatrices de AB et AC se coupent en M, de coordonnées un et un virgule cinq. Le cercle de centre M passe par A, B et C." xmlns="http://www.w3.org/2000/svg">
<path class="lc-gridline" d="M56 310H459m-259 67V58" />
<text x="468" y="316">x</text><text x="193" y="53">y</text><text x="188" y="331">O</text>
<circle class="lc-axis" style="fill:none" cx="260" cy="220" r="150"/>
<path class="lc-axis" style="fill:none" d="M140 310L380 310 260 70Z"/>
<path class="lc-dash" style="fill:none" d="M260 47V376 M108 144L426 303"/>
<circle class="lc-point" cx="140" cy="310" r="5"/><circle class="lc-point" cx="380" cy="310" r="5"/><circle class="lc-point" cx="260" cy="70" r="5"/><circle class="lc-point-alt" cx="260" cy="220" r="6"/>
<text x="126" y="332" text-anchor="end">A</text><text x="392" y="329">B</text><text x="272" y="74">C</text><text x="274" y="218">M</text>
<text x="270" y="40">Médiatrice de [AB]</text><text x="86" y="111" text-anchor="middle">Médiatrice</text><text x="86" y="132" text-anchor="middle">de [AC]</text>
</svg><figcaption>{caption}</figcaption></figure>'''
    if f.get('type')=='triangle':
        p,q=f['p'],f['q']
        assert all(isinstance(v,(int,float)) and math.isfinite(v) and v>0 for v in (p,q)),f
        s=math.hypot(p,q)
        scale=min(293/p,160/q)
        x=round(80+p*scale,2);y=round(205-q*scale,2)
        n=lambda v:format(v,'.5g').replace('.',',')
        alt=f'{title} : puissance active {n(p)} W, puissance réactive {n(q)} var, puissance apparente {n(s)} VA'
        svg=(f'<svg viewBox="0 0 550 246" role="img" aria-label="{alt}" xmlns="http://www.w3.org/2000/svg">'
             f'<path class="lc-axis" d="M80 205H{x}V{y}"/><path class="lc-curve" d="M80 205L{x} {y}"/>'
             f'<path class="lc-axis" d="M{x-13} 205v-13h13"/>'
             f'<text x="{(80+x)/2}" y="230" text-anchor="middle">P = {n(p)} W</text>'
             f'<text x="{x+14}" y="{(205+y)/2}">Q = {n(q)} var</text>'
             f'<text x="{(80+x)/2-12}" y="{(205+y)/2-14}" text-anchor="middle">S = {n(s)} VA</text></svg>')
        return f'<figure class="lc-figure"><h3>{title}</h3>{svg}<figcaption>{caption}</figcaption></figure>'
    if f.get('type')=='reglette':
        return f'''<figure class="lc-figure"><h3>{title}</h3>
<svg viewBox="0 0 550 246" role="img" aria-label="Réglette appuyée en A et B. Les deux appuis réagissent vers le haut et la charge de 12 N agit vers le bas à 0,20 m de A." xmlns="http://www.w3.org/2000/svg">
<path class="lc-axis" d="M66 112H484 M92 116l-16 25h32z M444 116l-16 25h32z"/>
<path class="lc-curve" d="M92 101V51m-8 9 8-9 8 9 M444 101V51m-8 9 8-9 8 9"/>
<path class="lc-dash" d="M209 50v57"/><path class="lc-axis" d="M201 99l8 9 8-9"/>
<text x="92" y="33" text-anchor="middle">R_A</text><text x="444" y="33" text-anchor="middle">R_B</text><text x="209" y="33" text-anchor="middle">12 N</text>
<text x="92" y="160" text-anchor="middle">A</text><text x="444" y="160" text-anchor="middle">B</text>
<path class="lc-gridline" d="M92 170v54m117-100v90m235-44v54 M92 181h117 M92 213h352"/>
<text x="150" y="178" text-anchor="middle">0,20 m</text><text x="268" y="209" text-anchor="middle">0,60 m</text>
</svg><figcaption>{caption}</figcaption></figure>'''
    if f.get('type') in ('pedigree','menisque'):
        pieces={
            'pedigree': """
<svg viewBox="0 0 550 270" role="img" aria-label="Un père Aa et une mère Aa ont un enfant aa et un enfant de phénotype dominant" xmlns="http://www.w3.org/2000/svg">
<path class="lc-axis" d="M197 61H352 M275 61V120 M175 120H370 M175 120V167 M370 120V167"/>
<rect class="lc-symbol" x="155" y="40" width="42" height="42" rx="2"/><circle class="lc-symbol" cx="373" cy="61" r="21"/>
<rect class="lc-symbol lc-affected" x="154" y="167" width="42" height="42" rx="2"/><circle class="lc-symbol" cx="370" cy="188" r="21"/>
<text x="176" y="30" text-anchor="middle">Parent : Aa</text><text x="373" y="30" text-anchor="middle">Parent : Aa</text>
<text x="175" y="232" text-anchor="middle">Enfant : aa</text><text x="370" y="232" text-anchor="middle">Enfant : AA ou Aa</text>
</svg>""",
            'menisque': """
<svg viewBox="0 0 550 258" role="img" aria-label="Ménisque concave : son point le plus bas est à la graduation 12 millilitres" xmlns="http://www.w3.org/2000/svg">
<path class="lc-liquid" d="M142 140Q185 164 228 140V218H142Z"/>
<path class="lc-axis" d="M141 66V218H229V66 M142 140Q185 164 228 140"/>
<path class="lc-axis" d="M141 200h18 M141 188h10 M141 176h10 M141 164h10 M141 152h18 M141 140h10 M141 128h10 M141 116h10 M141 104h10 M141 92h10 M141 80h18"/>
<text x="126" y="205" text-anchor="end">10 mL</text><text x="126" y="157" text-anchor="end">12 mL</text><text x="126" y="85" text-anchor="end">15 mL</text>
<path class="lc-dash" d="M186 152H347"/><path class="lc-axis" d="M347 152Q367 132 387 152Q367 172 347 152Z"/><circle class="lc-affected" cx="367" cy="152" r="4"/>
<text x="402" y="157">Regard à niveau</text>
</svg>"""
        }
        return f'<figure class="lc-figure"><h3>{title}</h3>{pieces[f["type"]]}<figcaption>{caption}</figcaption></figure>'
    assert f['type']=='graphe',f
    xl,yl=texte(f['abscisse']),texte(f['ordonnee'])
    pts=f['points']
    assert 2<=len(pts)<=25 and all(len(p)==2 and all(isinstance(v,(int,float)) and math.isfinite(v) for v in p) for p in pts),f
    assert all(pts[i][0]<pts[i+1][0] for i in range(len(pts)-1)),f
    comp=f.get('comparaison')
    X=[p[0] for p in pts];Y=[p[1] for p in pts]
    if comp:
        assert [p[0] for p in comp['points']]==X,f
        assert all(len(p)==2 and all(isinstance(v,(int,float)) and math.isfinite(v) for v in p) for p in comp['points']),f
        Y.extend(p[1] for p in comp['points'])
    xmin,xmax=min(X),max(X);ymin,ymax=min(Y),max(Y)
    def graduations(cle,vmin,vmax):
        valeurs=f.get(cle)
        if valeurs is None:return None
        assert isinstance(valeurs,list) and 2<=len(valeurs)<=8,f
        assert all(isinstance(v,(int,float)) and math.isfinite(v) for v in valeurs),f
        assert all(a<b for a,b in zip(valeurs,valeurs[1:])),f
        assert valeurs[0]<=vmin<=vmax<=valeurs[-1],f
        return valeurs
    gx=graduations('graduations_x',xmin,xmax); gy=graduations('graduations_y',ymin,ymax)
    if gx:xmin,xmax=gx[0],gx[-1]
    if gy:ymin,ymax=gy[0],gy[-1]
    if ymin==ymax:ymin-=1;ymax+=1
    def x(v):return round(58+450*(v-xmin)/(xmax-xmin),2)
    def y(v):return round(213-165*(v-ymin)/(ymax-ymin),2)
    def n(v):return format(v,'.5g').replace('.',',')
    def coords(a,b,i):return a+(b-a)*i/4
    svg=[f'<svg viewBox="0 0 550 246" role="img" aria-label="{title} : {yl} en fonction de {xl}" xmlns="http://www.w3.org/2000/svg">']
    for val in gy or [coords(ymin,ymax,i) for i in range(5)]:
        v=y(val)
        svg.append(f'<path class="lc-gridline" d="M58 {v}H508"/><text x="50" y="{v+4}" text-anchor="end">{n(val)}</text>')
    for val in gx or [coords(xmin,xmax,i) for i in range(5)]:
        v=x(val)
        svg.append(f'<path class="lc-gridline" d="M{v} 48V213"/><text x="{v}" y="234" text-anchor="middle">{n(val)}</text>')
    svg.append('<path class="lc-axis" d="M58 48v165h450"/>')
    coords_xy=' '.join(f'{x(u)},{y(v)}' for u,v in pts)
    svg.append(f'<polyline points="{coords_xy}" class="lc-curve"/>')
    svg.extend(f'<circle cx="{x(u)}" cy="{y(v)}" r="4" class="lc-point"/>' for u,v in pts)
    if comp:
        coords_comp=' '.join(f'{x(u)},{y(v)}' for u,v in comp['points'])
        svg.append(f'<polyline points="{coords_comp}" class="lc-curve-alt"/>')
        svg.extend(f'<rect x="{x(u)-3}" y="{y(v)-3}" width="6" height="6" class="lc-point-alt"/>' for u,v in comp['points'])
    svg.append('</svg>')
    series1=texte(f.get('nom',f['ordonnee']))
    series2=texte(comp['nom']) if comp else ''
    legend=(f'<p class="lc-keys"><span class="lc-key">{series1} (trait plein)</span><span class="lc-key lc-key-alt">{series2} (pointillés)</span></p>' if comp else '')
    header=f'<th scope="col">{xl}</th><th scope="col">{series1}</th>'+ (f'<th scope="col">{series2}</th>' if comp else '')
    rows=''.join(f'<tr><td>{n(u)}</td><td>{n(v)}</td>'+(f'<td>{n(comp["points"][i][1])}</td>' if comp else '')+'</tr>'
                 for i,(u,v) in enumerate(pts))
    table=f'<table><thead><tr>{header}</tr></thead><tbody>{rows}</tbody></table>'
    return (f'<figure class="lc-figure"><h3>{title}</h3><p class="lc-axes"><b>Horizontal :</b> {xl} · <b>Vertical :</b> {yl}</p>'+
            ''.join(svg)+legend+f'<figcaption>{caption}</figcaption><details><summary>Lire les valeurs du graphique</summary>{table}</details></figure>')

def encadre_discipline(f):
    # Encadré de fin de page : la discipline du cours (Physique, Chimie, Histoire, Géographie).
    d=f.get('discipline')
    return (f'<aside class="lc-discipline" style="margin:1.2rem 0;padding:.5rem .8rem;border:1px solid currentColor;border-radius:.5rem;display:inline-block">'
            f'Discipline : <b>{escape(d)}</b></aside>') if d else ''

def corps(p,f,url):
    meta=f'<p class="lc-objectif"><strong>Objectif.</strong> {texte(f["objectif"])}</p>'
    lang=f.get('lang','fr')
    details=f'<article class="lc-lecon" lang="{lang}"'+(' dir="rtl"' if lang=='ar' else '')+'>'
    if f.get('portee'):
        meta+=f'<p class="lc-portee">{texte(f["portee"])}</p>'
    revision=f.get('revision')
    if revision:
        meta+=('<div class="lc-reperes"><p><b>Prérequis</b> '+texte(revision['prerequis'])+'</p>'
               '<p><b>Au bac</b> '+texte(revision['au_bac'])+'</p></div>')
        routes=''.join(f'<li><a href="#partie-{i}">{texte(section["titre"])}</a></li>'
                       for i,section in enumerate(f['sections'],1))
        meta+=('<nav class="lc-plan" aria-label="Plan de la leçon"><details><summary>Plan de la leçon</summary>'
               '<ol>'+routes+'<li><a href="#entrainement">Exercices corrigés</a></li></ol></details></nav>')
    illustration=figure(f['figure']) if f.get('figure') else ''
    for i,section in enumerate(f['sections'],1):
        paragraphs=''.join(f'<p>{texte(t)}</p>' for t in section['paragraphes'])
        details+=f'<section class="lc-section" id="partie-{i}"><h2>{texte(section["titre"])}</h2>{paragraphs}</section>'
        if i==2 and illustration:details+=illustration
    details+='<section class="lc-section" id="entrainement"><h2>À vous de jouer</h2>'+f'<p>{texte(f["exercice"])}</p><details><summary>Voir le corrigé</summary><p>{texte(f["reponse"])}</p></details></section>'
    if f.get('banque_exercices'):
        libelle=texte(f.get("libelle_banque","S’entraîner : 5 sujets types corrigés"))
        details+=f'<p><a href="{escape(url(p,f["banque_exercices"]))}">{libelle}</a></p>'
    if revision:
        details+=('<section class="lc-section lc-auto"><h2>Vérifiez que vous avez compris</h2><p>'
                 +texte(revision['verifier'])+'</p><details><summary>Vérifier ma réponse</summary><p>'
                 +texte(revision['explication'])+'</p></details></section>')
    details+='</article>'
    refs=''.join(f'<li><a href="{escape(url(p,q["url"]))}">{texte(q["titre"])}</a></li>' for q in f['references'])
    return meta+details+encadre_discipline(f)+'<footer class="lc-sources"><h2>Sources et prolongements</h2><ul>'+refs+'</ul></footer>'
