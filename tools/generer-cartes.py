"""Cartes SVG simplifiées (Natural Earth, domaine public, via le paquet npm world-atlas) → tools/cartes/<nom>.svg.

Usage : python3 tools/generer-cartes.py <dossier du paquet world-atlas>. Dans une fiche : ligne « @carte <nom> ».
"""
import json
import math
import sys
from pathlib import Path

A = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent / 'cartes'


def charge(f):
    t = json.loads((A / f).read_text())
    sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
    arcs = []
    for a in t['arcs']:
        x = y = 0; r = []
        for d in a:
            x += d[0]; y += d[1]; r.append((x * sx + tx, y * sy + ty))
        arcs.append(r)

    def anneau(ids):
        r = []
        for i in ids:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            r += a[1:] if r else a
        return r
    pays = {}
    for g in t['objects']['countries']['geometries']:
        P = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
        pays[g['properties']['name']] = [[anneau(r) for r in p] for p in P]
    return pays


C110, C50 = charge('countries-110m.json'), charge('countries-50m.json')
COUL = {'b': '#7fa8de', 'v': '#8cc79a', 'o': '#f0c069', 'r': '#e59a8c', 'p': '#c0a1d8', 'g': '#d9dde4'}


def carte(nom, boite, titre, groupes, textes=(), points=(), fond=C110, L=440, decal=0, lignes=(), rayon=0.0):
    x0, x1, y0, y1 = boite
    k = math.cos(math.radians((y0 + y1) / 2)); e = L / ((x1 - x0) * k); H = round((y1 - y0) * e)

    def pr(lon, lat):
        if decal and lon < decal: lon += 360
        return (lon - x0) * k * e, (y1 - lat) * e
    s = [f'<svg viewBox="0 0 {L} {H}" role="img" aria-label="{titre}" font-family="system-ui,sans-serif" font-size="12">'
         f'<defs><clipPath id="c-{nom}"><rect width="{L}" height="{H}" rx="10"/></clipPath></defs><g clip-path="url(#c-{nom})"><rect width="{L}" height="{H}" fill="#d6e8f5"/>']
    couleur = {p: c for c, l in groupes.items() for p in l}
    for p, polys in fond.items():
        d = ''
        for poly in polys:
            for r in poly:
                if max(z[0] for z in r) - min(z[0] for z in r) > 180:  # anneau à cheval sur l'antiméridien
                    r = [(z[0] + 360 if z[0] < 0 else z[0], z[1]) for z in r]
                q = [pr(*z) for z in r]
                if max(z[0] for z in q) < 0 or min(z[0] for z in q) > L or max(z[1] for z in q) < 0 or min(z[1] for z in q) > H: continue
                if decal and max(z[0] for z in q) - min(z[0] for z in q) > 200 * k * e: continue
                pts = []
                for a, b in q:
                    a = round(min(max(a, -30), L + 30), 1); b = round(min(max(b, -30), H + 30), 1)
                    if not pts or abs(a - pts[-1][0]) + abs(b - pts[-1][1]) > .8: pts.append((a, b))
                if len(pts) > 2: d += 'M' + 'L'.join(f'{a:g} {b:g}' for a, b in pts) + 'Z'
        if d: s.append(f'<path d="{d}" fill="{COUL[couleur.get(p, "g")]}" stroke="#fff" stroke-width=".8"/>')
    for l, c, w in lignes:
        s.append('<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in (pr(*z) for z in l)) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    for lon, lat, n, *anc in points:
        a, b = pr(lon, lat)
        an = anc[0] if anc else 'start'
        s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.2" fill="#c0392b" stroke="#fff" stroke-width=".8"/>'
                 f'<text x="{a + (6 if an == "start" else -6):.1f}" y="{b + 4:.1f}" text-anchor="{an}" fill="#1b2440" stroke="#fff" stroke-width="2.4" paint-order="stroke" font-size="11">{n}</text>')
    for lon, lat, n, *st in textes:
        a, b = pr(lon, lat); st = st[0] if st else ''
        f = 'fill="#1f5f99" font-style="italic"' if st == 'mer' else 'fill="#8a3a12" font-style="italic" font-weight="700"' if st == 'relief' else 'fill="#1b2440" font-weight="700"'
        for i, m in enumerate(n.split('/')):
            s.append(f'<text x="{a:.1f}" y="{b + 13 * i:.1f}" text-anchor="middle" {f} stroke="#fff" stroke-width="2.4" paint-order="stroke">{m}</text>')
    s.append('</g></svg>')
    (OUT / f'{nom}.svg').write_text(''.join(s)); print(nom, L, H, len(''.join(s)))


CED = ['Senegal', 'Gambia', 'Guinea-Bissau', 'Guinea', 'Sierra Leone', 'Liberia', "Côte d'Ivoire", 'Ghana', 'Togo', 'Benin', 'Nigeria', 'Cabo Verde']
AES = ['Mali', 'Burkina Faso', 'Niger']
carte('afrique-ouest', (-29, 17, 2, 28), "Carte de l'Afrique de l'Ouest", {'b': CED, 'o': AES, 'p': ['Mauritania']},
      [(-14.3, 14.6, 'SÉNÉGAL'), (-3, 18, 'MALI'), (9.5, 17.5, 'NIGER'), (-10.8, 21, 'MAURITANIE'), (8, 10.6, 'NIGERIA'), (-1.6, 12.3, 'BURKINA/FASO'), (-5.6, 7.7, 'CÔTE/D’IVOIRE'), (-11, 10.2, 'GUINÉE'), (-20, 7, 'OCÉAN/ATLANTIQUE', 'mer'), (3, 4, 'golfe de Guinée', 'mer')],
      [(-17.45, 14.7, 'Dakar', 'end'), (-8, 12.65, 'Bamako', 'end'), (2.1, 13.5, 'Niamey'), (-15.95, 18.1, 'Nouakchott', 'end'), (-0.2, 5.55, 'Accra', 'end'), (-23.5, 14.9, 'Praia', 'end'), (7.4, 9.08, 'Abuja')], C50)
AO = CED + AES + ['Mauritania']
carte('afrique', (-26, 58, -36, 38), "Carte de l'Afrique par régions",
      {'b': AO, 'o': ['Morocco', 'W. Sahara', 'Algeria', 'Tunisia', 'Libya', 'Egypt', 'Sudan'],
       'v': ['Cameroon', 'Chad', 'Central African Rep.', 'Eq. Guinea', 'Gabon', 'Congo', 'Dem. Rep. Congo', 'Angola'],
       'r': ['Ethiopia', 'Eritrea', 'Djibouti', 'Somalia', 'Somaliland', 'S. Sudan', 'Uganda', 'Kenya', 'Rwanda', 'Burundi', 'Tanzania', 'Madagascar', 'Malawi', 'Mozambique', 'Zambia', 'Zimbabwe'],
       'p': ['South Africa', 'Namibia', 'Botswana', 'Lesotho', 'eSwatini']},
      [(10, 27, 'NORD'), (0, 14, 'OUEST'), (20, 1, 'CENTRE'), (37, 5, 'EST'), (21, -29.5, 'AUSTRALE'), (-14, -10, 'OCÉAN/ATLANTIQUE', 'mer'), (52, -4, 'OCÉAN/INDIEN', 'mer'), (16, 35.5, 'Méditerranée', 'mer')],
      [(-17.45, 14.7, 'Dakar', 'end'), (31.2, 30, 'Le Caire'), (3.4, 6.5, 'Lagos', 'end'), (15.3, -4.3, 'Kinshasa', 'end'), (36.8, -1.3, 'Nairobi'), (28, -26.2, 'Johannesburg'), (38.7, 9, 'Addis-Abeba'), (-7.6, 33.6, 'Casablanca', 'end')])
carte('afrique-relief', (-26, 58, -36, 38), "Relief et fleuves de l'Afrique", {'v': list(C110)},
      [(-3, 32.6, 'Atlas', 'relief'), (6, 22.8, 'Hoggar', 'relief'), (18, 20, 'Tibesti', 'relief'), (40, 10.5, 'plateau/éthiopien', 'relief'), (29, -31, 'Drakensberg', 'relief'), (20.5, -1.5, 'cuvette/du Congo'), (22, -24, 'Kalahari', 'relief'), (8, 27, 'S A H A R A'), (-14, -10, 'OCÉAN/ATLANTIQUE', 'mer'), (51, -9, 'OCÉAN/INDIEN', 'mer')],
      [(37.35, -3.07, 'Kilimandjaro')],
      lignes=[([(31.6, 31.4), (31.2, 30), (32.7, 26), (32.9, 24), (30.5, 20), (33.5, 19), (32.5, 15.6), (32.6, 12), (31.5, 9.5), (31, 7), (31.7, 3.5), (32.5, 1)], '#1b5fc4', 2.2), ([(32.5, 15.6), (34.5, 11.5), (37.3, 11.8)], '#1b5fc4', 1.8),
              ([(-10.5, 9.3), (-8, 12.6), (-4, 14.5), (-3, 16.7), (0, 17), (2.1, 13.5), (4, 11), (6.5, 7.8), (6.3, 4.6)], '#1b5fc4', 2.2), ([(-12, 11), (-10.8, 13.8), (-12.5, 14.9), (-14.8, 16.6), (-16.4, 16)], '#1b5fc4', 2.2),
              ([(26, -11), (27, -7), (25.5, -1), (25, 1), (21, 2), (18, 0), (16, -3), (15.3, -4.3), (12.5, -6)], '#1b5fc4', 2.2), ([(24, -12), (23.2, -16), (26, -17.9), (30, -15.6), (33.5, -16.2), (36.2, -18.8)], '#1b5fc4', 2.2)])
UE = ['Austria', 'Belgium', 'Bulgaria', 'Croatia', 'Cyprus', 'Czechia', 'Denmark', 'Estonia', 'Finland', 'France', 'Germany', 'Greece', 'Hungary', 'Ireland', 'Italy', 'Latvia', 'Lithuania', 'Luxembourg', 'Malta', 'Netherlands', 'Poland', 'Portugal', 'Romania', 'Slovakia', 'Slovenia', 'Spain', 'Sweden']
carte('europe', (-26, 62, 34, 71.5), "Carte de l'Europe et de l'Union européenne", {'b': UE},
      [(-17, 47, 'OCÉAN/ATLANTIQUE', 'mer'), (8, 38.6, 'Méditerranée', 'mer'), (45, 58, 'RUSSIE'), (34.5, 43, 'mer Noire', 'mer'), (56, 65, 'Oural', 'relief'), (10, 46.6, 'Alpes', 'relief'), (44, 41.2, 'Caucase', 'relief')],
      [(2.35, 48.86, 'Paris'), (4.35, 50.85, 'Bruxelles'), (13.4, 52.5, 'Berlin'), (12.5, 41.9, 'Rome'), (-3.7, 40.4, 'Madrid'), (-0.1, 51.5, 'Londres', 'end'), (37.6, 55.75, 'Moscou'), (30.5, 50.45, 'Kiev'), (18.07, 59.33, 'Stockholm', 'end')])
NA_, AC = ['United States of America', 'Canada', 'Mexico', 'Greenland'], ['Guatemala', 'Belize', 'Honduras', 'El Salvador', 'Nicaragua', 'Costa Rica', 'Panama', 'Cuba', 'Haiti', 'Dominican Rep.', 'Jamaica', 'Bahamas', 'Puerto Rico', 'Trinidad and Tobago']
AS_ = ['Colombia', 'Venezuela', 'Guyana', 'Suriname', 'Ecuador', 'Peru', 'Bolivia', 'Brazil', 'Paraguay', 'Uruguay', 'Argentina', 'Chile']
carte('amerique', (-170, -20, -56, 78), "Carte de l'Amérique", {'b': NA_, 'o': AC, 'v': AS_},
      [(-107, 61, 'CANADA'), (-100, 40, 'ÉTATS-UNIS'), (-103, 23, 'MEXIQUE'), (-52, -9, 'BRÉSIL'), (-66, -34, 'ARGENTINE'), (-140, 5, 'OCÉAN/PACIFIQUE', 'mer'), (-38, 32, 'OCÉAN/ATLANTIQUE', 'mer'), (-112, 48, 'Rocheuses', 'relief'), (-72, -20, 'Andes', 'relief')],
      [(-74, 40.7, 'New York'), (-99.1, 19.4, 'Mexico', 'end'), (-46.6, -23.5, 'São Paulo'), (-77, -12, 'Lima', 'end')])
AZ = {'v': ['China', 'Japan', 'South Korea', 'North Korea', 'Mongolia', 'Taiwan'], 'o': ['India', 'Pakistan', 'Bangladesh', 'Nepal', 'Bhutan', 'Sri Lanka', 'Afghanistan'],
      'r': ['Indonesia', 'Malaysia', 'Philippines', 'Vietnam', 'Laos', 'Cambodia', 'Thailand', 'Myanmar', 'Brunei', 'Timor-Leste'],
      'p': ['Turkey', 'Syria', 'Iraq', 'Iran', 'Israel', 'Palestine', 'Lebanon', 'Jordan', 'Saudi Arabia', 'Yemen', 'Oman', 'United Arab Emirates', 'Qatar', 'Kuwait', 'Cyprus', 'Armenia', 'Azerbaijan', 'Georgia'],
      'b': ['Kazakhstan', 'Uzbekistan', 'Turkmenistan', 'Kyrgyzstan', 'Tajikistan', 'Russia']}
carte('asie', (25, 150, -12, 72), "Carte de l'Asie par régions", AZ,
      [(100, 61, 'SIBÉRIE (RUSSIE)'), (103, 36, 'CHINE'), (78, 21, 'INDE'), (45, 24, 'MOYEN-/ORIENT'), (67, 48, 'ASIE CENTRALE'), (114, 7, 'ASIE DU/SUD-EST'), (75, 0, 'OCÉAN INDIEN', 'mer'), (138, 22, 'OCÉAN/PACIFIQUE', 'mer'), (86, 29.5, 'Himalaya', 'relief')],
      [(116.4, 39.9, 'Pékin'), (139.7, 35.7, 'Tokyo', 'end'), (77.2, 28.6, 'Delhi', 'end'), (106.8, -6.2, 'Jakarta', 'end'), (121.5, 31.2, 'Shanghai')])
carte('oceanie', (108, 208, -50, 22), "Carte de l'Océanie", {'b': ['Australia'], 'v': ['New Zealand'], 'o': ['Papua New Guinea', 'Solomon Is.', 'Vanuatu', 'Fiji', 'New Caledonia', 'Samoa', 'Tonga', 'Micronesia', 'Palau', 'Kiribati', 'Marshall Is.', 'Fr. Polynesia', 'Nauru']},
      [(134, -24, 'AUSTRALIE'), (164, -40, 'NOUVELLE-/ZÉLANDE'), (143, 2, 'PAPOUASIE-/N.-GUINÉE'), (166, -6, 'MÉLANÉSIE'), (158, 12, 'MICRONÉSIE'), (193, -8, 'POLYNÉSIE'), (190, -28, 'OCÉAN PACIFIQUE', 'mer'), (117, -42, 'OCÉAN/INDIEN', 'mer')],
      [(151.2, -33.9, 'Sydney'), (149.1, -35.3, 'Canberra', 'end'), (174.8, -41.3, 'Wellington'), (178.4, -18.1, 'Suva (Fidji)'), (166.4, -22.3, 'Nouméa')], C50, decal=-0.01)
