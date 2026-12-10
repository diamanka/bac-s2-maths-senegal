"""Install subject tabs using the generated exercise catalogue."""
from pathlib import Path
import re
import runpy

C = runpy.run_path(str(Path(__file__).with_name('import-exercices.py')))
ROOT, rows, chapters = (C[k] for k in ('ROOT', 'rows', 'chapters'))
escape = C['escape']

def panel(ids):
    def items(mocks):
        return ''.join(f'<li><a href="../../exercices/{i}.html">{escape(chapters[i][0])}</a>'
                       + ('' if mocks else f' <small>({len(chapters[i][1])})</small>') + '</li>'
                       for i in ids if chapters[i][3] == mocks)
    regular, mocks = items(False), items(True)
    return ('<h2>Exercices corrigés</h2><p>Choisissez un chapitre ou un thème pour ouvrir ses exercices.</p>'
            + (f'<ul>{regular}</ul>' if regular else '')
            + (f'<h3>Sujets blancs corrigés</h3><ul>{mocks}</ul>' if mocks else ''))

def binding(ann, fic, fiche_panel):
    return f'''<script id="onglets-exercices-script">(()=>{{
const ann=document.getElementById('{ann}'), fic=document.getElementById('{fic}'), ex=document.getElementById('bt-exercices');
const tabs=[ann,fic,ex].filter(Boolean);
function select(button){{
  document.getElementById('app').hidden=button!==ann;
  const fiches=document.getElementById('{fiche_panel}'); if(fiches) fiches.hidden=button!==fic;
  document.getElementById('exercices').hidden=button!==ex;
  for(const tab of tabs){{tab.classList.toggle('on',tab===button);tab.setAttribute('aria-pressed',String(tab===button));}}
}}
tabs.forEach(button=>button.addEventListener('click',()=>select(button)));
select(location.hash==='#exercices'?ex:ann);
}})();</script>'''

count = 0
for ser, mats in rows.items():
    for mat, ids in mats.items():
        path = ROOT / ser / mat / 'index.html'
        html = panel(ids)
        if not path.is_file():
            folder = {'svt':'svt', 'physique': 'l2-physique', 'philosophie': 'philosophie'}[mat]
            title = f'{C["MAT"][mat]} — série {C["SERIES"][ser]}'
            fiche = ('<a href="../../fiches/philosophie/">Fiches de révision</a>' if folder == 'philosophie' else '')
            if folder == 'philosophie' and not (ROOT / 'fiches/philosophie/index.html').is_file():
                fiche = ''
            if (ser, mat) == ('l2', 'philosophie'):
                fiche = '<a href="../../l1/philosophie/">Annales communes aux séries littéraires</a>' + fiche
            content = (f'<nav><a href="../">← Matières de la série</a></nav><header class="intro"><h1>{escape(title)}</h1></header>'
                       f'<nav class="jump">{fiche}<a href="#exercices">Exercices</a></nav><section class="unit" id="exercices">{html}</section>')
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(C['page'](title, '../../', content))
            home = ROOT / ser / 'index.html'
            text = home.read_text()
            if f'href="{mat}/"' not in text:
                label = C['MAT'][mat]
                pattern = rf'<div class="ch off"><b>{re.escape(label)}</b>.*?</div>'
                card = f'<a class="ch" href="{mat}/"><b>{escape(label)}</b><small>Exercices corrigés</small></a>'
                text, n = re.subn(pattern, card, text, count=1, flags=re.I)
                if not n and (ser, mat) == ('l2', 'philosophie'):
                    text, n = re.subn(r'<a class="ch" href="\.\./l1/philosophie/">.*?</a>', card, text, count=1)
                if not n:
                    text = text.replace('<div class="grid">', '<div class="grid">\n'+card, 1)
                home.write_text(text)
            count += 1
            continue
        text = path.read_text()
        text = re.sub(r'<p id="lien-exercices"[^\n]*</p>\n?', '', text)
        if 'id="exercices"' in text or 'data-t="exercices"' in text or '["exercices","Exercices"]' in text:
            path.write_text(text)
            continue
        js_html = html.replace('\\','\\\\').replace("'", "\\'")
        if 'data-t="fic"' in text:
            text, n = re.subn(r'(data-t="fic">[^<]+</button>)',
                 lambda m: m[0]+'''<button class="tab'+(tab==="exercices"?' on':'')+'" data-t="exercices">Exercices</button>''', text, count=1)
            assert n and ' if(tab==="ann"){' in text
            text = text.replace(' if(tab==="ann"){', f' if(tab==="exercices"){{h+=\'{js_html}\';}}else if(tab==="ann"){{', 1)
        elif '["fic","📚 Fiches de révision"]' in text:
            text = text.replace('["fic","📚 Fiches de révision"]','["fic","📚 Fiches de révision"],["exercices","Exercices"]',1)
            assert "  if(SEC==='fic')" in text
            text = text.replace("  if(SEC==='fic')", f"  if(SEC==='exercices'){{app.innerHTML=h+'{js_html}';bindSec();return;}}\n  if(SEC==='fic')",1)
        else:
            ann, fic, fp, cls = ('bt-ann','bt-fic','pt-fic','tab') if 'id="bt-fic"' in text else ('pt-ann','pt-fic','pt-panel','pt-tab')
            ex_button = f'<button class="{cls}" id="bt-exercices" aria-pressed="false" type="button">Exercices</button>'
            block = f'<section id="exercices" hidden>{html}</section>'
            if f'id="{fic}"' in text:
                pattern = rf'(<button[^>]*id="{fic}"[^>]*>[^<]+</button>)'
                text, n = re.subn(pattern,lambda m:m[0]+ex_button,text,count=1)
                assert n and '</main>' in text
                text=text.replace('</main>',block+'</main>',1)
            else:
                # Annals-only legacy pages: keep their app element and expose matching maths sheets when available.
                marker = '<main id="app"></main>'
                assert marker in text, path
                cls = 'sec'
                nav = '<button class="sec on" id="pt-ann" type="button">Annales du Bac</button>'
                fiche = ''
                if mat == 'maths':
                    nav += '<button class="sec" id="pt-fic" type="button">Fiches de révision</button>'
                    fiche = '<section id="pt-panel" hidden><p><a href="../../fiches/l/maths/">Fiches de mathématiques des séries littéraires</a></p></section>'
                text = text.replace(marker, f'<main><div class="secs">{nav}{ex_button.replace("pt-tab",cls)}</div><div id="app"></div>{fiche}{block}</main>',1)
            text = text.replace('</body>',binding(ann,fic,fp)+'</body>',1)
        path.write_text(text)
        count += 1
print(f'{count} pages série/matière avec une section locale Exercices')
