"""Corrigés rédigés des concours : tools/corriges-concours/<concours>-<fichier du sujet>.txt
→ concours/<concours>/corriges/<fichier>.html (mini-format de fiches_bfem_texte.py).
Appelé par generer-concours.py, qui ajoute le lien dans la carte du sujet."""
import html
import re
import runpy
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SRC = RACINE / 'tools' / 'corriges-concours'


def arabe(corps):
    """Paragraphes, listes, cellules et titres dont la première lettre est arabe : de droite à gauche."""
    def sens(m):
        lettre = re.search(r'[A-Za-zÀ-ÿ\u0600-\u06ff]', re.sub(r'<[^>]*>', '', m[3]))
        ar = lettre and lettre[0] >= '\u0600'
        return f'<{m[1]}{m[2]} dir="rtl" lang="ar">{m[3]}</{m[1]}>' if ar else m[0]
    for b in ('ul', 'ol', 'table', 'p', 'h2', 'h3'):
        corps = re.sub(rf'<({b})((?: [^>]*)?)>(.*?)</{b}>', sens, corps, flags=re.S)
    return corps


def generer(slug, nom, bfem=False):
    """Écrit les pages et renvoie les noms de sujets (sans .pdf) qui ont un corrigé.
    bfem=True : tools/corriges-bfem/<matière>-<sujet>.txt → college/bfem/corriges/<matière>/<sujet>.html"""
    faits = set()
    src = RACINE / 'tools/corriges-bfem' if bfem else SRC
    dossier = RACINE / ('college/bfem/sujets' if bfem else 'concours') / slug
    pdfs = dossier if bfem else dossier / 'sujets'
    sources = sorted(src.glob(f'{slug}-*.txt'))
    if not sources:
        return faits
    convertir = runpy.run_path(str(RACINE / 'tools/fiches_bfem_texte.py'))['convertir']
    modele = (RACINE / 'fiches/premiere-l1-maths/carre-racine-fonctions-reciproques.html').read_text(encoding='utf-8')
    haut = '../../../../' if bfem else '../../../'
    prof = lambda s: s.replace('="../../', '="' + haut).replace("='../../", "='" + haut)
    tete, reste = modele.split('<title>', 1)
    style = reste.split('</title>', 1)[1].split('<body>', 1)[0]
    style = style.replace('</style>', '.box p,.box li{line-height:2}.box .cap{line-height:1.5}.box [lang=ar]{font-size:1.15em;text-align:right}.box ul[lang=ar],.box ol[lang=ar]{padding:0 1.3em 0 0;margin-left:0}.box [lang=ar] td,.box [lang=ar] th{text-align:right}.box .katex .base{margin-top:.22em;margin-bottom:.22em}'
                          # ouvert sous le sujet (cadre de la page du concours) : ni bandeau ni boutons
                          '.cadre .hero,.cadre .nav-pills,.cadre .th-toggle,.cadre a.back{display:none!important}.cadre main{padding:4px 2px 0!important}</style>'
                          '<script>if(self!==top)document.documentElement.classList.add("cadre")</script>', 1)
    pied = '</main>' + modele.rsplit('</main>', 1)[1]
    pilules = re.search(r'<span class="nav-pills">.*?</span>', modele, re.S)[0]
    out = RACINE / 'college/bfem/corriges' / slug if bfem else dossier / 'corriges'
    out.mkdir(parents=True, exist_ok=True)
    retour, pdf = (f'../../{slug}/', f'../../sujets/{slug}') if bfem else ('../', '../sujets')
    for p in sources:
        sujet = p.stem[len(slug) + 1:]
        # Le sujet est un PDF ou une transcription HTML (la page est préférée quand elle existe seule).
        origine = {('francais', '2025_normale_g1_sujet'): '2025_composition_g1_sujet', ('histoire-geographie', '2024_g1_transcrit'): '2024_g1_sujet', ('mathematiques', '2024_g2_transcrit'): '2024_g2_sujet', ('francais', '2025_tsq_g2_transcrit'): '2025_tsq_g2_sujet', ('mathematiques', '2024_g1_transcrit'): '2024_g1_sujet', ('physique-chimie', '2025_g2_transcrit'): '2025_g2_sujet', ('francais', '2026_tsq_g1_transcrit'): '2026_tsq_g1_sujet', ('francais', '2026_composition_transcrit'): '2026_composition_sujet', ('histoire-geographie', '2026_g1_transcrit'): '2026_g1_sujet', ('physique-chimie', '2026_g1_transcrit'): '2026_g1_sujet'}.get((slug, sujet)) if bfem else None
        sujet_lien = origine if origine and (pdfs / f'{origine}.pdf').exists() else sujet
        ext = 'pdf' if (pdfs / f'{sujet_lien}.pdf').exists() else 'html'
        assert (pdfs / f'{sujet_lien}.{ext}').exists(), sujet_lien
        titre, icone, corps = convertir(p.read_text(encoding='utf-8'))
        # virgule décimale sans espace dans les formules
        corps = re.sub(r'\\\(.*?\\\)', lambda m: re.sub(r'(?<=\d),(?=\d)', '{,}', m[0]), corps, flags=re.S)
        # milliers, guillemets, ponctuation double et unités insécables, seulement dans le texte : jamais dans les balises, les figures ni les formules
        corps = ''.join(m if m[:1] in '<\\' else re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=«) | (?=»)| (?=[;:!?](?:\s|$))|(?<=\d) (?=(?:F|%|°C|cm|kg|km|m|ha|min)(?![\w]))', '\u00a0', m)
                        for m in re.split(r'(<svg.*?</svg>|<[^>]*>|\\\(.*?\\\))', corps, flags=re.S) if m)
        if re.search('[\u0600-\u06ff]', corps):
            corps = arabe(corps)
        t = html.escape(titre)
        page = (prof(tete) + f'<title>{t} – Corrigé rédigé</title>' + prof(style) + f'<body>\n{prof(pilules)}\n'
                f'<header class="hero"><div class="ico">{icone}</div><h1>{t}</h1><p>Corrigé rédigé, non officiel · {html.escape(nom)}</p></header>\n<main>\n'
                f'<a class="back" href="{retour}">← {html.escape(nom)}</a> <a class="back" href="{pdf}/{sujet_lien}.{ext}">Voir le sujet{" (PDF)" if ext == "pdf" else ""}</a>\n{corps}\n'
                '<p class="foot">Corrigé rédigé pour ce site, non officiel, à faire relire par un professeur. Le corrigé du jury n’a pas été publié.</p>\n' + prof(pied))
        if bfem and (slug, sujet) == ('francais', '2025_normale_g1_sujet'):
            page = page.replace('Voir le sujet (PDF)</a>', 'Voir le sujet (PDF)</a> <a class="back" href="2025_tsq_g1_sujet.html">Corrigé du texte suivi de questions</a>', 1)
        if bfem and (slug, sujet) == ('francais', '2025_tsq_g1_sujet'):
            page = page.replace(' Le corrigé du jury n’a pas été publié.', ' Le corrigé ressaisi (en-tête non vérifié) est également proposé dans le catalogue de français.')
        if bfem and (slug, sujet) == ('mathematiques', '2024_g2_transcrit'):
            page = page.replace(' Le corrigé du jury n’a pas été publié.', ' Le corrigé officiel DEXCO est accessible dans le catalogue de mathématiques.')
        if bfem and (slug, sujet) == ('svt', '2024_g2_sujet'):
            page = page.replace(' Le corrigé du jury n’a pas été publié.', ' Le corrigé ressaisi est également accessible dans le catalogue de SVT ; les divergences D et F sont expliquées ici.')
        if slug == 'cfee' and (sujet.endswith(('_2023', 'durable_2021')) or sujet in ('developpement-durable_2022', 'langue-communication-competence_2022', 'langue-communication_2022', 'education-artistique_2022', 'arabe_2022', 'arabe_2023-copie-web', 'education-artistique_2024', 'arabe_2024', 'arabe_2025')):  # un guide de correction existe en ligne ou est indexé
            page = page.replace(' Le corrigé du jury n’a pas été publié.', '')
        if slug == 'cfee' and sujet.endswith(('-sujet-auf', '-resafad')):
            page = page.replace(' Le corrigé du jury n’a pas été publié.', ' Le corrigé du jury n’a pas été retrouvé.')
            if sujet == 'cfee-2016-dm-sujet-auf':
                page = page.replace('>Voir le sujet (PDF)</a>', '>Ressources (PDF)</a> <a class="back" href="../sujets/cfee-2016-dm-competence-adapte.html">Compétence (adaptation)</a>', 1)
            if sujet == 'cfee-2015-dm-sujet-auf':
                page = page.replace('>Voir le sujet (PDF)</a>', '>Compétence (PDF)</a> <a class="back" href="../sujets/cfee-2015-dm-ressources-adapte.html">Ressources (adaptation)</a>', 1)
        if slug == 'cfee' and sujet == 'langue-communication_2013':
            page = page.replace('</style>', '@media(max-width:300px){html,body,.box,.box li,.box h2,.box h3{overflow-wrap:anywhere}.box ul,.box ol{padding-inline-start:1.1rem; margin-inline-start:0}}</style>', 1)
        (out / f'{sujet}.html').write_text(page, encoding='utf-8')
        faits.add(sujet)
    return faits
