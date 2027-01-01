#!/usr/bin/env python3
"""Régression de structure : un repère principal accessible par page BFEM."""
from pathlib import Path
from html.parser import HTMLParser
import runpy

ROOT=Path(__file__).resolve().parents[1]
class Mains(HTMLParser):
    def __init__(self):
        super().__init__()
        self.visible=0
        self.depth=0
    def handle_starttag(self,tag,attrs):
        if tag=="main":
            if "hidden" not in dict(attrs): self.visible+=1
            self.depth+=1
    def handle_endtag(self,tag):
        if tag=="main": self.depth-=1

def check(source, label):
    p=Mains();p.feed(source);p.close()
    assert p.visible==1 and p.depth==0,(label,p.visible,p.depth)

def main():
    m=runpy.run_path(str(ROOT/"tools/generer-college.py"))
    # Test des gabarits uniquement : les annales existantes ne sont ni ouvertes ni régénérées.
    g=m["matiere_corps"].__globals__
    g["annales_html"]=lambda slug,nom:'<section><details class="ann-card"><summary>Exemple local</summary></details></section>'
    g["onglets_sujet"]=lambda corps,slug:'<div class="panel">'+corps+'</div>'
    h,t=m["modele"]()
    items=[("index.html",m["accueil_corps"]())]+[(f"{s}/index.html",m["matiere_corps"](s,n)) for s,n,*_ in m["MATIERES"]]+[("liens-externes/index.html",m["liens_externes_corps"]())]
    for path,c in items:
        check(m["page"]("../../../" if "/" in path else "../../","college/bfem/"+path,"Test","Description",c,h,t),path)
        check((ROOT/"college/bfem"/path).read_text(encoding="utf-8"),path)
    print(f"{len(items)} gabarits et pages BFEM : un seul main visible, balises équilibrées.")
if __name__=="__main__":main()
