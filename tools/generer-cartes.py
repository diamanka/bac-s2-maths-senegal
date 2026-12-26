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
# Cinquième : Sénégal (contours à 1/10 000 000) et Afrique de l'Ouest médiévale
C10 = charge('countries-10m.json')
SN = (-17.9, -11.2, 12.2, 16.9)
FLEUVES = [([(-12.24, 14.76), (-12.6, 15.0), (-13.3, 15.6), (-14.3, 16.55), (-15.1, 16.65), (-15.8, 16.5), (-16.3, 16.3), (-16.45, 16.0)], '#1b5fc4', 2.4),
           ([(-11.4, 12.4), (-11.4, 13.2), (-12.1, 14.2), (-12.24, 14.76)], '#1b5fc4', 1.8),
           ([(-12.3, 12.3), (-12.9, 13.0), (-13.8, 13.5), (-14.8, 13.4), (-15.6, 13.45), (-16.6, 13.4)], '#1b5fc4', 2),
           ([(-14.6, 12.95), (-15.3, 12.75), (-16.2, 12.55), (-16.75, 12.55)], '#1b5fc4', 2),
           ([(-15.9, 14.15), (-16.3, 14.0), (-16.75, 13.8)], '#1b5fc4', 2)]
carte('senegal', SN, 'Carte du Sénégal', {'b': ['Senegal']},
      [(-13.6, 16.45, 'MAURITANIE'), (-11.75, 15.2, 'MALI'), (-15, 12.42, 'GUINÉE-BISSAU'), (-13.2, 12.36, 'GUINÉE'), (-14.55, 14.75, 'SÉNÉGAL'), (-17.35, 16.2, 'OCÉAN/ATLANTIQUE', 'mer'), (-15.65, 13.6, 'Gambie')],
      [(-17.45, 14.7, 'Dakar'), (-16.93, 14.88, 'Thiès'), (-16.23, 14.66, 'Diourbel'), (-16.41, 14.34, 'Fatick'), (-16.07, 14.15, 'Kaolack', 'end'), (-15.55, 14.1, 'Kaffrine'), (-16.5, 16.02, 'Saint-Louis'), (-16.22, 15.62, 'Louga'), (-13.25, 15.66, 'Matam', 'end'), (-13.67, 13.77, 'Tambacounda'), (-12.18, 12.56, 'Kédougou', 'end'), (-14.95, 12.89, 'Kolda'), (-15.55, 12.71, 'Sédhiou'), (-16.27, 12.58, 'Ziguinchor', 'end')], C10, L=460)
carte('senegal-relief', SN, "Relief et cours d'eau du Sénégal", {'v': ['Senegal']},
      [(-14.6, 15.3, 'FERLO (plateau bas)'), (-15.2, 14.35, 'bassin arachidier'), (-12.25, 12.75, 'Fouta-Djalon/(contreforts) 581 m', 'relief'), (-16.1, 14.78, 'Ndiass 105 m', 'relief'), (-17.2, 14.95, 'Mamelles/105 m', 'relief'), (-14.4, 16.72, 'fleuve Sénégal', 'mer'), (-14.2, 13.7, 'Gambie', 'mer'), (-15.5, 12.95, 'Casamance', 'mer'), (-16.9, 13.98, 'Saloum', 'mer'), (-11.75, 13.6, 'Falémé', 'mer'), (-17.35, 16.2, 'OCÉAN/ATLANTIQUE', 'mer')],
      [(-15.85, 16.25, 'lac de Guiers')], C10, L=460, lignes=FLEUVES)
carte('senegal-climat', SN, 'Domaines climatiques du Sénégal', {'o': ['Senegal']},
      [(-14.7, 16.1, 'SAHÉLIEN/moins de 500 mm'), (-14.6, 14.6, 'SOUDANIEN/500 à 1 000 mm'), (-13.4, 13.2, 'SOUDANO-GUINÉEN/plus de 1 000 mm'), (-17.35, 16.2, 'OCÉAN/ATLANTIQUE', 'mer')],
      [(-17.45, 14.7, 'Dakar'), (-16.5, 16.02, 'Saint-Louis'), (-16.27, 12.58, 'Ziguinchor', 'end'), (-14.95, 16.65, 'Podor'), (-12.18, 12.56, 'Kédougou', 'end')], C10, L=460,
      lignes=[([(-16.6, 15.25), (-15, 15.2), (-13.5, 15.1), (-12.2, 14.95)], '#c0392b', 2), ([(-16.7, 13.6), (-15, 13.65), (-13.4, 13.55), (-11.7, 13.5)], '#c0392b', 2)])
carte('empires-ouest', (-19, 12, 3.5, 26), "Empires et cités de l'Afrique de l'Ouest du VIIe au XVIe siècle", {},
      [(-7.4, 20, 'GHANA/VIIIe–XIe s.'), (-5.3, 10.6, 'MALI/XIIIe–XVe s.'), (1.2, 18.6, 'SONGHAÏ/XVe–XVIe s.'), (-14.6, 17.9, 'TÉKROUR'), (-15.3, 15.3, 'JOLOF'), (-14.8, 11.9, 'GAABU'), (4.3, 8.9, 'YORUBA'), (0, 23.6, 'S A H A R A'), (-16, 7, 'OCÉAN/ATLANTIQUE', 'mer'), (1.5, 4.2, 'golfe de Guinée', 'mer')],
      [(-7.97, 15.77, 'Koumbi Saleh'), (-10.4, 17.6, 'Aoudaghost'), (-3, 16.77, 'Tombouctou', 'end'), (-0.04, 16.27, 'Gao'), (-4.55, 13.9, 'Djenné'), (-8.4, 11.4, 'Niani', 'end'), (4.55, 7.5, 'Ifé'), (5.6, 6.33, 'Bénin'), (-5, 23.6, 'Teghaza', 'end')], C50, L=460,
      lignes=[([(-16.4, 16), (-14.8, 16.6), (-12.5, 14.9), (-10.8, 13.8), (-12, 11)], '#1b5fc4', 2), ([(-10.5, 9.3), (-8, 12.6), (-4, 14.5), (-3, 16.7), (0, 17), (2.1, 13.5), (4, 11), (6.5, 7.8), (6.3, 4.6)], '#1b5fc4', 2.2)])
carte('expansion-islam', (-17, 73, 10, 49), "L'expansion musulmane de 632 à 750", {'v': ['Saudi Arabia', 'Yemen', 'Oman', 'United Arab Emirates', 'Qatar', 'Kuwait'],
      'o': ['Iraq', 'Syria', 'Jordan', 'Palestine', 'Israel', 'Lebanon', 'Egypt', 'Iran', 'Armenia', 'Azerbaijan'], 'r': ['Libya', 'Tunisia', 'Algeria', 'Morocco', 'Spain', 'Portugal', 'Turkmenistan', 'Uzbekistan', 'Pakistan', 'Afghanistan']},
      [(45, 21, 'ARABIE'), (58, 34, 'PERSE'), (28.5, 26, 'ÉGYPTE'), (3, 31, 'MAGHREB'), (-4.5, 41.3, 'ESPAGNE'), (31, 39.5, 'EMPIRE/BYZANTIN'), (24, 34.2, 'Méditerranée', 'mer')],
      [(39.8, 21.4, 'La Mecque', 'end'), (39.6, 24.5, 'Médine', 'end'), (36.3, 33.5, 'Damas'), (44.4, 33.3, 'Bagdad'), (35.2, 31.8, 'Jérusalem', 'end'), (10.1, 35.7, 'Kairouan'), (0.3, 46.4, 'Poitiers'), (-4.8, 37.9, 'Cordoue')], L=460)
# Sixième : Antiquité et régions du Sénégal
NIL = [([(31.6, 31.4), (31.2, 30), (30.8, 28), (32.7, 26), (32.9, 24), (31.3, 21.8), (30.4, 19.6), (32, 18.6), (33.6, 19.4), (33.9, 17.6), (32.5, 15.6), (32.6, 12), (31.6, 9.6)], '#1b5fc4', 2.6),
       ([(31.2, 30), (30.4, 31.4)], '#1b5fc4', 2.2), ([(33.9, 17.6), (35, 16.4), (36.5, 14.3)], '#1b5fc4', 1.6), ([(32.5, 15.6), (34.5, 11.9), (35.5, 10.5), (37.3, 11.8)], '#1b5fc4', 2)]
carte('vallee-nil', (22, 46, 8.5, 33.5), "La vallée du Nil dans l'Antiquité : Égypte, Nubie, Éthiopie", {'o': ['Egypt'], 'r': ['Sudan'], 'v': ['Ethiopia', 'Eritrea']},
      [(27.4, 27, 'ÉGYPTE'), (28.4, 18, 'NUBIE/(KOUSH)'), (40, 12.2, 'ÉTHIOPIE/(AXOUM)'), (28, 32.7, 'Méditerranée', 'mer'), (38.2, 21.5, 'mer/Rouge', 'mer'), (25.4, 22.9, 'désert', 'relief'), (30, 13, 'Nil Blanc', 'mer'), (35.6, 13.1, 'Nil Bleu', 'mer')],
      [(29.9, 31.2, 'Alexandrie', 'end'), (31.25, 29.85, 'Memphis'), (31.1, 29.98, 'Gizeh', 'end'), (32.65, 25.7, 'Thèbes'), (32.9, 24.08, 'Assouan'), (30.4, 19.6, 'Kerma', 'end'), (31.83, 18.54, 'Napata'), (33.75, 16.94, 'Méroé'), (38.72, 14.13, 'Axoum'), (39.66, 15.2, 'Adoulis')], C50, L=420, lignes=NIL)
carte('mediterranee-antique', (-10, 38, 29, 48.5), 'La Méditerranée antique : Grèce, Carthage, Rome', {'r': ['Italy'], 'b': ['Greece'], 'o': ['Tunisia']},
      [(12.6, 44.2, 'ITALIE'), (24.6, 41.4, 'GRÈCE'), (8.7, 33, 'AFRIQUE'), (2.5, 46.5, 'GAULE'), (-4, 40, 'HISPANIE'), (33, 39.4, 'ASIE/MINEURE'), (18, 34.6, 'mer Méditerranée', 'mer'), (34, 43.2, 'mer Noire', 'mer')],
      [(12.5, 41.9, 'Rome', 'end'), (10.32, 36.85, 'Carthage'), (23.7, 37.98, 'Athènes'), (22.43, 37.07, 'Sparte', 'end'), (5.37, 43.3, 'Marseille'), (15.3, 37.07, 'Syracuse', 'start'), (29.9, 31.2, 'Alexandrie', 'end'), (35.2, 33.27, 'Tyr', 'end'), (-0.98, 37.6, 'Carthagène', 'end'), (21.85, 32.8, 'Cyrène')], C50, L=460)
carte('orient-ancien', (30, 52, 27, 40), 'La Mésopotamie et la Palestine antiques', {'o': ['Iraq'], 'v': ['Israel', 'Palestine'], 'b': ['Lebanon']},
      [(45.6, 31.6, 'SUMER'), (42.2, 33.9, 'MÉSOPOTAMIE'), (42.2, 37.4, 'ASSYRIE'), (37.6, 31.2, 'PALESTINE'), (37.4, 34.7, 'PHÉNICIE'), (32.4, 33.6, 'Méditer-/ranée', 'mer'), (50.2, 28.6, 'golfe/Persique', 'mer'), (31.5, 28.6, 'ÉGYPTE'), (45.6, 35, 'Tigre', 'mer'), (39.7, 36, 'Euphrate', 'mer'), (41, 29.5, 'désert', 'relief')],
      [(44.42, 32.54, 'Babylone', 'end'), (46.1, 30.96, 'Our'), (45.64, 31.32, 'Ourouk', 'end'), (43.15, 36.36, 'Ninive'), (35.2, 31.78, 'Jérusalem', 'end'), (35.2, 33.27, 'Tyr', 'end')], C50, L=460,
      lignes=[([(38.7, 38.5), (38.3, 37.2), (38.1, 36.2), (40.1, 35.3), (41.9, 34.3), (43.5, 33.3), (44.4, 32.4), (45.7, 31.2), (47.4, 31), (48.4, 30)], '#1b5fc4', 2.4), ([(40.2, 37.9), (42.3, 37.1), (43.2, 36.3), (43.8, 34.8), (44.4, 33.3), (46, 32.5), (47.1, 31.6), (47.4, 31)], '#1b5fc4', 2.4)])
carte('senegal-regions', SN, 'Les six ensembles régionaux du Sénégal', {'b': ['Senegal']},
      [(-15.55, 14.35, 'BASSIN/ARACHIDIER'), (-14.35, 15.35, 'FERLO'), (-14.75, 16.38, 'VALLÉE DU SÉNÉGAL'), (-15.35, 13.0, 'CASAMANCE'), (-12.75, 14.25, 'SÉNÉGAL/ORIENTAL'), (-17.33, 15.35, 'DAKAR ET LE/LITTORAL', 'relief'), (-17.35, 16.4, 'OCÉAN/ATLANTIQUE', 'mer')],
      [(-17.45, 14.7, 'Dakar', 'start'), (-16.07, 14.15, 'Kaolack', 'end'), (-15.12, 15.4, 'Linguère', 'end'), (-13.25, 15.66, 'Matam', 'end'), (-16.27, 12.58, 'Ziguinchor', 'end'), (-13.67, 13.55, 'Tambacounda'), (-16.5, 16.02, 'Saint-Louis')], C10, L=460,
      lignes=[([(-16.2, 16.15), (-15.1, 16.35), (-14.0, 15.95), (-13.0, 15.15), (-12.35, 14.7)], '#c0392b', 1.8), ([(-16.15, 15.75), (-15.6, 15.45), (-15.2, 14.9), (-14.6, 14.45), (-14.2, 13.9), (-14.2, 13.55)], '#c0392b', 1.8),
              ([(-14.6, 14.45), (-13.6, 14.6), (-12.7, 14.85)], '#c0392b', 1.8), ([(-14.0, 13.35), (-13.9, 12.7)], '#c0392b', 1.8), ([(-16.45, 15.9), (-16.75, 15.35), (-16.95, 14.95), (-16.85, 14.5), (-16.6, 14.3)], '#c0392b', 1.8)])
