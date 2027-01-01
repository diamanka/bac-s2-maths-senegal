#!/usr/bin/env python3
"""Régression des repères principaux dans les sept pages publiques générées du CFEE."""
import re
import runpy
import shutil
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
class Mains(HTMLParser):
    def __init__(self):
        super().__init__()
        self.opens = self.closes = self.depth = 0

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.opens += 1
            self.depth += 1
            assert self.depth == 1, "repère main imbriqué"

    def handle_endtag(self, tag):
        if tag == "main":
            self.closes += 1
            self.depth -= 1
            assert self.depth == 0, "fermeture main inattendue"

module = runpy.run_path(str(ROOT / "tools/rattacher-cfee-college.py"))
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    for rel in ("college/bfem/index.html", "college/bfem/mathematiques/index.html",
                "tools/fiches-cfee/panneaux.json"):
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    catalog = module["relocate_catalog"]((ROOT / "concours/cfee/index.html").read_text(encoding="utf-8"))
    module["pages_matieres"](root, catalog)
    paths = sorted((root / "college/cfee").rglob("index.html"))
    assert len(paths) == len(module["MATIERES"]) + 1
    cards = 0
    for p in paths:
        html = p.read_text(encoding="utf-8")
        m = Mains()
        m.feed(html)
        assert (m.opens, m.closes, m.depth) == (1, 1, 0), p
        assert '<div class="wrap"><p><a class="back"' in html, p
        cards += len(re.findall(r'<details class="ann-card(?:\s[^"]*)?"', html))
    assert cards == len(module["random_subjects"](catalog))
    print(len(paths), "pages à repère principal unique,", cards, "cartes préservées")
