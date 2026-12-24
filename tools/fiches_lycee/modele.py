# -*- coding: utf-8 -*-
"""Gabarit commun des fiches leçons du lycée (même présentation que fiches/s1/*.html de terminale)."""
from html import escape
from .mise_en_relief import termes as mots_cles, relief as mettre_en_relief

CSS = """:root{--c1:%(c1)s;--c2:%(c2)s;--soft:#f3f0fa}
:root{--ink:#1d2540;--mut:#5b6785;--bg:#fbfbff;--card:#ffffff}
*{box-sizing:border-box}
body{margin:0;font-family:"Spectral",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
.hero{background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;padding:26px 18px 22px}
.hero .ico{font-size:2.2rem}.hero h1{margin:6px 0 4px;font-size:1.5rem}.hero p{margin:0;opacity:.95}
main{max-width:820px;margin:0 auto;padding:14px 16px 30px}
.box{background:var(--card);border-radius:14px;padding:14px 16px;margin:12px 0;border-left:6px solid var(--c1);box-shadow:0 1px 4px rgba(20,30,60,.08)}
.box h2{margin:0 0 6px;font-size:1.08rem;color:var(--c1)}.box h3{margin:.8em 0 .2em;font-size:1rem;color:var(--c1)}.box p{margin:.4em 0}.box ul,.box ol{margin:.3em 0 .2em 1.1em;padding:0}.box li{margin:.3em 0}
.piege{border-left-color:#c0392b}.piege h2{color:#c0392b}.ex{border-left-color:#16a085}.ex h2{color:#16a085}.meth{border-left-color:#7d3c98}.meth h2{color:#7d3c98}.exo{border-left-color:#d68910}.exo h2{color:#d68910}
.foot{color:var(--mut);font-size:.85rem;margin-top:18px}
@media print{.back{display:none}body{background:#fff}.box{box-shadow:none}}
.tbl{overflow-x:auto}.tbl table{width:100%%;border-collapse:collapse;font-size:.92rem}.tbl th,.tbl td{border:1px solid #d5daea;padding:6px 8px;text-align:left;vertical-align:top}.tbl th{background:#f1f4fb;color:#1d2540}
.hl{color:var(--c1);font-weight:700}.dt{color:#1b5fc4;font-weight:700}
.fig svg{width:100%%;height:auto;max-width:640px;display:block;margin:6px auto}.cap{font-size:.9rem;color:#5b6785;text-align:center;margin:6px 0 0}
details{margin:.5em 0;border:1px solid #d5daea;border-radius:10px;padding:6px 10px;background:#fafbff}summary{cursor:pointer;font-weight:700;color:#16a085}
body::before{content:"";display:block;height:3px;background:linear-gradient(90deg,#00853f 0 33.33%%,#fdef42 33.33%% 66.66%%,#e31b23 66.66%% 100%%)}
:root[data-theme="dark"] body::before{background:linear-gradient(90deg,#35c66f 0 33.33%%,#fdef42 33.33%% 66.66%%,#ff5560 66.66%% 100%%)}
.nav-pills{position:fixed;right:14px;bottom:14px;z-index:60;display:flex;flex-direction:column;gap:8px;align-items:flex-end}
.home-pill{display:inline-flex;align-items:center;gap:6px;background:#1b5fc4;color:#fff;text-decoration:none;font:600 .85rem "Spectral",system-ui,sans-serif;padding:9px 14px;border-radius:99px;box-shadow:0 4px 12px rgba(0,0,0,.18)}
.home-pill.search-pill{background:#00853f}
.back{display:inline-flex;align-items:center;gap:8px;margin:8px 0 16px;padding:11px 18px;border-radius:12px;background:#1b5fc4;color:#fff;border:0;font-weight:700;font-size:1.05rem;text-decoration:none}
:root[data-theme="dark"]{color-scheme:dark;--ink:#e6eaf6;--mut:#9aa6c4;--bg:#10141f;--card:#182033}
:root[data-theme="dark"] .tbl th{background:#222c45;color:#e6eaf6}:root[data-theme="dark"] .tbl th,:root[data-theme="dark"] .tbl td{border-color:#33405e}:root[data-theme="dark"] details{background:#1b2540;border-color:#33405e}
:root[data-theme="dark"] .home-pill{background:#8fb3ff;color:#101822}:root[data-theme="dark"] .home-pill.search-pill{background:#35c66f;color:#101822}
.katex{font-size:1.06em}.katex-display{margin:.6em 0;overflow-x:auto;overflow-y:hidden}
.th-toggle{position:fixed;top:14px;right:14px;z-index:70;width:40px;height:40px;border-radius:50%%;border:1px solid #dbe1ee;background:#fff;color:#1d2540;box-shadow:0 2px 8px rgba(20,30,60,.16);font-size:1rem;cursor:pointer}
"""

THEME_JS = """(function(){var r=document.documentElement;try{r.dataset.theme=localStorage.getItem("abs-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")}catch(e){r.dataset.theme="light"}document.addEventListener("click",function(ev){var b=ev.target.closest&&ev.target.closest(".th-toggle");if(!b)return;var n=r.dataset.theme==="dark"?"light":"dark";r.dataset.theme=n;try{localStorage.setItem("abs-theme",n)}catch(e){}})})()"""

def box(titre, corps, cls=""):
    return f'<section class="box {cls}"><h2>{titre}</h2>{corps}</section>'.replace('box "', 'box"')

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def table(entetes, lignes):
    t = "<div class=\"tbl\"><table><tr>" + "".join(f"<th>{e}</th>" for e in entetes) + "</tr>"
    for l in lignes:
        t += "<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>"
    return t + "</table></div>"

def fig(svg, legende):
    if "<svg" in svg and not svg.rstrip().endswith("</svg>"):
        svg += "</svg>"
    return f'<div class="fig">{svg}<p class="cap">{legende}</p></div>'

def hl(s): return f'<span class="hl">{s}</span>'
def dt(s): return f'<span class="dt">{s}</span>'

def exo(num, enonce, corrige):
    contenu = enonce if enonce.startswith('<div class="exercise-document">') else f'<p>{enonce}</p>'
    return (f'<h3>Exercice {num}</h3>{contenu}'
            f'<details><summary>Voir le corrigé</summary>{corrige}</details>')

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from mathifier import mathify_html

def page(c, prev=None, nxt=None):
    raw = _page(c, prev, nxt)
    if c.get("plain_text"): return raw  # Language exercises: underscores and arrows are literal text.
    return mathify_html(raw).replace("</body></html>", '<script src="../../fiches-math.js?v=3"></script></body></html>')

def _page(c, prev=None, nxt=None):
    """c : dict(titre, ico, c1, c2, sous, retenir, formules, vocab, sections, exemples, methode, pieges, exercices, source)"""
    corps = []
    # Les fiches mathématiques conservent leurs balises de formules ; le CSS commun
    # met en relief les termes déjà balisés. Pour les fiches en texte, ajouter quelques
    # repères issus du vocabulaire, sans modifier le contenu ni les références.
    termes = mots_cles(c) if c.get("plain_text") else []
    resume_seen=set();cours_seen=set()
    resume = mettre_en_relief(ul(c["retenir"]),termes,resume_seen,limit=5)
    corps.append(box("À retenir", resume))
    corps.append(box(c.get("repere_title", "Formules à connaître"), table(c.get("repere_columns", ["Objet", "Formule"]), c["formules"])))
    corps.append(box("Vocabulaire clé", ul(c["vocab"])))
    for k, (t, html) in enumerate(c["sections"], 1):
        corps.append(box(f"{k}. {t}", mettre_en_relief(html,termes,cours_seen,limit=4)))
    for t, html in c["exemples"]:
        corps.append(box(t, mettre_en_relief(html,termes,cours_seen,limit=3), "ex"))
    corps.append(box("Méthode type", ul(c["methode"]), "meth"))
    corps.append(box("Pièges à éviter", ul(c["pieges"]), "piege"))
    exo_html = box("À vous de jouer", "".join(exo(i, e, s) for i, (e, s) in enumerate(c["exercices"], 1)), "exo")
    if c.get("exo_anchor"): exo_html = exo_html.replace('<section class="', '<section id="entrainement" class="', 1)
    corps.append(exo_html)
    nav = ""
    if prev: nav += f'<a class="back" href="{prev[0]}">← {escape(prev[1])}</a> '
    if nxt: nav += f'<a class="back" href="{nxt[0]}">{escape(nxt[1])} →</a>'
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><script>{THEME_JS}</script><link rel="manifest" href="../../manifest.json"><link rel="apple-touch-icon" href="../../icon-192.png"><meta name="application-name" content="Annales Bac Sénégal"><meta name="apple-mobile-web-app-title" content="Annales Bac Sénégal"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(c['titre'])} – Fiche leçon {escape(c['niveau'])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS % dict(c1=c['c1'], c2=c['c2'])}{c.get("extra_css", "")}</style><link rel="stylesheet" href="../../assets/fiches-relief.css"></head>
<body>
<span class="nav-pills"><a class="home-pill" href="../../" aria-label="Retour à l’accueil">← Accueil</a><a class="home-pill search-pill" href="../../recherche/" aria-label="Recherche globale">⌕ Recherche</a></span>
<header class="hero"><div class="ico">{c['ico']}</div><h1>{escape(c['titre'])}</h1><p>{escape(c['sous'])}</p></header>
<main>
<a class="back" href="{c['retour']}">← Toutes les fiches {escape(c['niveau'])}</a>
{''.join(corps)}
<div>{nav}</div>
<p class="foot">{c['source']}</p>
</main><button class="th-toggle" type="button" aria-label="Basculer le thème clair / sombre" title="Basculer clair / sombre">◐</button></body></html>"""

SOURCE_P1S1 = "Fiche de cours non officielle, rédigée par une IA à partir de la liste des chapitres de Première S1 ; exemples calculés et vérifiés. À faire relire par ton professeur, qui peut compléter avec le programme officiel de ta série."

def mk(num, **kw):
    kw.setdefault("niveau", "Première S1")
    kw.setdefault("sous", f"Fiche leçon · Première S1 · Mathématiques · Chapitre {num}")
    kw.setdefault("source", SOURCE_P1S1)
    return kw

# ---- aides graphiques (SVG) ----
def svg_open(w, h, label, fs=22):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}" '
            f'font-family="Spectral, system-ui, sans-serif" font-size="{fs}"><rect width="{w}" height="{h}" fill="#fff" rx="10"/>')

def courbe(f, x0, x1, ox, oy, sx, sy, n=120, col="#0e6655", w=3.5):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f"{ox + sx * x:.1f},{oy - sy * f(x):.1f}")
    return f'<path d="M{" L".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'

def axes(ox, oy, x0, x1, y0, y1):
    return (f'<line x1="{x0}" y1="{oy}" x2="{x1}" y2="{oy}" stroke="#5b6785" stroke-width="1.5"/>'
            f'<line x1="{ox}" y1="{y0}" x2="{ox}" y2="{y1}" stroke="#5b6785" stroke-width="1.5"/>')

def txt(x, y, t, col="#1d2540", anchor="middle", bold=True):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}"' + (' font-weight="700"' if bold else '') + f'>{t}</text>'

def pt(x, y, col="#c0392b", r=6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
