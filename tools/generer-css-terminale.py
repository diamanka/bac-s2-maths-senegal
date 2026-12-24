#!/usr/bin/env python3
"""Régénère le bloc « Cartes des matières / séries (terminale) » de mobile-fix.css.
Les couleurs de base viennent de tools/generer-lycee.py ; on ajoute ici les matières
et séries propres à la terminale (séries A, techniques, STEG, STIDD, F6…)."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "tools/generer-lycee.py").read_text(encoding="utf-8")
seg = src[src.index("SERIE_STYLE ="):src.index("LANG_STYLE =")]
ns = {}
exec(seg, ns)
MS = dict(ns["MATIERE_STYLE"]); DM = dict(ns["DECO_MATIERE"])

EXTRA = {
 "connaissance-du-monde": ("🌐", "#00796b", "#80cbc4", "🌐  🧭\nMonde actuel\n🗺️  📰"),
 "cmc": ("🌐", "#00796b", "#80cbc4", "🌐  🧭\nMonde actuel\n🗺️  📰"),
 "phytotechnie": ("🌱", "#558b2f", "#aed581", "🌱  🌾\nSols · cultures\n🚜  💧"),
 "transformation-conservation-agroalimentaire": ("🥫", "#e65100", "#ffb74d", "🥫  🍞\nConservation\n🧊  🌡️"),
 "informatique-gestion": ("💻", "#263238", "#26c6da", "01  10\n💻  </>\nSQL  { }"),
 "construction-mecanique": ("🔩", "#4e342e", "#a1887f", "⚙️  🔩\nCotation\n📏  ⌀"),
 "analyse-fabrication-technologie-automatisme": ("🏭", "#bf360c", "#ff8a65", "🏭  ⚙️\nGamme · CN\n🤖  ⛓️"),
 "genie-electrique": ("⚡", "#e65100", "#fdd835", "⚡  🔌\nU = R·I\n〰️  Ω"),
 "genie-mecanique": ("🔧", "#424242", "#fb8c00", "🔧  ⚙️\nCouple · N·m\n🛠️  📐"),
 "etc": ("🛠️", "#00695c", "#9ccc65", "🛠️  📐\nSchémas\n⚙️  ⚡"),
 "technique-labo": ("🥼", "#5d4037", "#a1887f", "🥼  🧫\nTitrage\n🧪  ⚖️"),
 "technologie-maladies": ("🩺", "#c62828", "#ff8a80", "🩺  ⚠️\nSécurité\n🧤  😷"),
 "chimie": ("🧪", "#ad1457", "#f06292", "H₂O  CO₂\n🧪  ⚗️\npH  mol"),
 "t1-mecanique": ("⚙️", "#37474f", "#78909c", "⚙️  🔩\nRDM · mécanique\n📏  ⌀"),
 "t1-metallurgie": ("🔥", "#b71c1c", "#ff9800", "🔥  ⚒️\nFer · acier\n🏗️  °C"),
 "t2-ase": ("🔌", "#1565c0", "#26c6da", "🔌  ⚡\nSchémas\n📟  〰️"),
 "t2-electrotechnique": ("⚡", "#f57f17", "#e65100", "⚡  🔋\nU = R·I\n〰️  Ω"),
 "litterature-arabe": ("📜", "#5d4037", "#d4ac0d", "أدب\n📜  ✒️\nشعر"),
 "civilisation": ("🕋", "#1a5276", "#d4ac0d", "🕋  🌙\nحضارة\n🏛️  📿"),
 "etudes-islamiques": ("📿", "#0b3d2e", "#c9a227", "📿  📖\nعلوم\n🌙  ☪"),
}
for k, (i, a, b, d) in EXTRA.items():
    MS[k] = (i, a, b); DM[k] = d

SERIES = {  # href exact -> (icône, c1, c2, motif)
 "s1a": ("📐", "#0d47a1", "#4fc3f7", "∑  ∫  π\n🕌  ⚛\nF = m·a"),
 "s2a": ("🧬", "#1b5e20", "#81c784", "🧬  ⚗️  🔬\nADN · pH\n🕌  🌿"),
 "s3": ("⚙️", "#37474f", "#ff8a65", "⚙️  🔩\nAutomatisme\n📏  🏭"),
 "s4": ("🌱", "#558b2f", "#aed581", "🌱  🌾\nPhytotechnie\n🚜  💧"),
 "s4-s5": ("🌐", "#00796b", "#80cbc4", "🌐  🧭\nCMC\n🗺️  📰"),
 "s5": ("🥫", "#e65100", "#ffb74d", "🥫  🍞\nAgroalimentaire\n🧊  🌡️"),
 "steg": ("📊", "#455a64", "#26a69a", "📈  %  €\nCompta · gestion\n📊"),
 "stidd": ("🏭", "#1565c0", "#ff7043", "🏭  ⚡\nDéveloppement durable\n♻️  🔧"),
 "t1-t2": ("⚡", "#f57f17", "#37474f", "⚡  ⚙️\nÉlectro · méca\n🔌  🔥"),
 "f6": ("🧪", "#ad1457", "#f06292", "H₂O  CO₂\n🧪  ⚗️\npH  mol"),
}

def rule(sels, icon, c1, c2, deco):
    s = ",".join(sels)
    def w(suffix=""): return ",".join(x + suffix for x in sels)
    d = deco.replace("\n", "\\A ").replace('"', '\\"')
    return (
     f'{s}{{position:relative;overflow:hidden;background:linear-gradient(135deg,{c1},{c2});border:0;border-radius:18px;padding:18px;color:#fff;box-shadow:0 2px 6px rgba(20,30,60,.15)}}\n'
     f'{w(" b")},{w(" small")}{{position:relative;color:#fff}}{w(" small")}{{opacity:.92}}\n'
     f'{w("::before")}{{content:"{icon}";display:inline-block;font-size:1.9rem;line-height:1.2;background:rgba(255,255,255,.2);border-radius:12px;padding:2px 10px;margin-bottom:8px;position:relative}}\n'
     f'{w("::after")}{{content:"{d}";white-space:pre;position:absolute;right:12px;top:10px;text-align:right;font:700 1.05rem/1.35 "IBM Plex Mono",monospace;opacity:.26;pointer-events:none}}\n')

out = ["/* Cartes des matières (terminale) : couleur, icône et motif propres à chaque matière et série */\n"]
for slug, (i, a, b) in MS.items():
    out.append(rule([f'a.ch[href^="{slug}/"]', f'a.ch[href*="/{slug}/"]'], i, a, b, DM.get(slug, "Aa  Bb\nHello\n✨")))
for slug, (i, a, b, d) in SERIES.items():
    out.append(rule([f'a.ch[href^="{slug}/"]', f'a.ch[href="../{slug}/"]'], i, a, b, d))
p = ROOT / "mobile-fix.css"
t = p.read_text(encoding="utf-8")
t = t[:t.index("/* Cartes des matières (terminale)")]
p.write_text(t + "".join(out), encoding="utf-8")
print(len(MS), "matières,", len(SERIES), "séries")
