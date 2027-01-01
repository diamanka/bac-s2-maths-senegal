#!/usr/bin/env python3
"""Régressions du calcul à la publication : entièrement hors ligne."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import runpy

M=runpy.run_path(str(Path(__file__).with_name("precalculer-chiffres-accueil.py")))
calc,inject=M["calculate"],M["inject"]
def card(label,subject="",corr="",g="1",status=""):
    a=f'<a href="{subject}">Sujet</a>' if subject else ""
    b=f'<div class="ann-correction"><a href="{corr}">Corrigé</a></div>' if corr else ""
    return f'<details class="ann-card" data-g="{g}"><summary>{label} </summary>{status}{a}{b}</details>'
def page(*pieces):return "<!doctype html><html><body>"+"".join(pieces)+"</body></html>"
def section(s, *cs):return f'<section id="{s}">{"".join(cs)}</section>'

def fixture():
    # Deux séries consultent le même sujet/corrigé ; la ligne bac les déduplique.
    same=card("Sujet + corrigé","../../shared/sujet.pdf","../../shared/corrige.pdf",
              status='<small class="ann-ok">Sujet + corrigé</small>')
    l=card("Sujet seul","../../langues/l-sujet.pdf",g="2")
    missing=card("Pas de sujet disponible",corr="../../isolated/corrige.pdf")
    shared=card("Sujet seul","../../shared/tech.pdf",g="3")
    docs={f"annees/{y}/":page() for y in range(1997,2027)}
    docs["annees/1997/"]=page(section("s1-maths",same),section("s2-maths",same),
                             section("l1-francais",l),section("l2-francais",l,missing),
                             section("s4-s5-maths",shared),section("s4-maths",shared))
    docs["college/bfem/"]=page('<a href="maths/">Maths</a><a href="maths/">Double</a>')
    docs["college/bfem/maths/"]=page(card("Sujet","s.pdf","c.pdf"),
          '<details class="ann-card"><summary>Corrigé seul</summary><a href="seul.pdf">Corrigé seul</a></details>')
    docs["concours/"]=page('<a href="crem/">CREM</a><a href="cfee/">CFEE à exclure</a>')
    docs["concours/crem/"]=page(card("Sujet","s.pdf","c.pdf"))
    docs["college/cfee/annales/"]=page(card("Sujet","s.pdf","c.pdf"))
    return docs

def main():
    docs=fixture()
    d,n=calc(docs.__getitem__)
    assert n==35,n # 30 années, 2 index, 2 catégories et CFEE
    assert d["rows"]["bac"]=={"sujets":3,"sujetsCorriges":1,"corriges":2},d
    assert d["rows"]["s1"]==d["rows"]["s2"]=={"sujets":1,"sujetsCorriges":1,"corriges":1}
    assert d["rows"]["l2"]=={"sujets":1,"sujetsCorriges":0,"corriges":1}
    assert d["rows"]["bfem"]=={"sujets":1,"sujetsCorriges":1,"corriges":2}
    assert d["rows"]["total"]=={"sujets":6,"sujetsCorriges":4,"corriges":6}
    assert d["cov"]["all"]=={"covered":2,"slots":4}
    with TemporaryDirectory() as t:
        root=Path(t)
        homepage=page("<main>Mon accueil</main>")
        (root/"index.html").write_text(homepage,encoding="utf-8")
        for p,body in docs.items():
            dest=root/p/"index.html"
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_text(body,encoding="utf-8")
        assert inject(root)==d
        once=(root/"index.html").read_text()
        assert '"version":1' in once and '<main>Mon accueil</main>' in once
        # Idempotence : la page et ses catalogues ne sont pas altérés.
        assert inject(root)==d and (root/"index.html").read_text()==once
        assert M["MARK"].sub("",once)==homepage
        (root/"college/bfem/maths/index.html").unlink()
        assert inject(root) is None and (root/"index.html").read_text()==homepage
    print("OK : déduplication, corrigé seul, séries, total, couverture, injection idempotente et secours.")

if __name__=="__main__":main()
