"""Ajoute à la recherche les ressources des catalogues hors Terminale.

Les pages publiées sont la source : on conserve les intitulés, statuts et liens
des cartes. Aucun document distant ni résultat fictif n'est indexé.
"""
import json
import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

VOID = set("area base br col embed hr img input link meta param source track wbr".split())
ALIASES = {
    "cfee": "cm2 cfee entrée en sixième 6e certificat de fin d’études élémentaires primaire collège",
    "sixieme": "sixième 6e 6eme collège",
    "cinquieme": "cinquième 5e 5eme collège",
    "quatrieme": "quatrième 4e 4eme collège",
    "bfem": "bfem troisième 3e 3eme collège",
    "seconde": "seconde 2nde 2de lycée",
    "premiere": "première 1re 1ere 1ère lycée",
    "concours": "concours",
}
MATIERE_ALIASES = {
    "svt": "svt sciences de la vie et de la terre biologie géologie",
    "physique": "physique chimie pc sciences physiques",
    "physique-chimie": "physique chimie pc sciences physiques",
    "histoire-geographie": "histoire géographie hg",
    "maths": "mathématiques maths",
    "mathematiques": "mathématiques maths",
}
def plain(s):
    return " ".join(s.split())

def local_link(page, href):
    """Résout une adresse relative en chemin de site, sans suivre les liens externes."""
    u = urlsplit(href)
    if u.scheme or u.netloc or not u.path or u.path.startswith("/"):
        return None
    target = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(u.path)))
    if target == ".." or target.startswith("../"):
        return None
    if u.path.endswith("/"):
        target += "/"
    return target + ("#" + u.fragment if u.fragment else "")

class Catalogue(HTMLParser):
    """Extrait les cours et les lecteurs des cartes d'annales sans dépendance."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.courses = []
        self.cards = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        frame = {"tag":tag, "classes":classes}
        card = next((f["card"] for f in reversed(self.stack) if "card" in f), None)
        if tag == "details" and "ann-card" in classes:
            card = {"labels":[], "links":[]}
            frame["card"] = card
            self.cards.append(card)
        in_read = any("ann-reader" in f["classes"] for f in self.stack)
        in_note = any("ann-note" in f["classes"] for f in self.stack)
        summary = next((f for f in reversed(self.stack) if f["tag"] == "summary"), None)
        if tag == "summary" and self.stack and "card" in self.stack[-1]:
            frame["card_summary"] = True
        if tag in ("b","small") and summary and summary.get("card_summary") and card:
            frame["label"] = []
            frame["card_ref"] = card
        if tag == "a" and a.get("href"):
            if not card and ("fiche" in classes or ("fiches/premiere-" in a["href"] and any("intro-box" in f["classes"] for f in self.stack))):
                frame["course"] = {"href":a["href"],"title":[],"supplement":"fiche" not in classes}
                self.courses.append(frame["course"])
            elif card and in_read and not in_note:
                lnk = {"href":a["href"],"text":[],"correction":any("ann-correction" in f["classes"] for f in self.stack)}
                card["links"].append(lnk)
                frame["link"] = lnk
        if tag not in VOID:
            self.stack.append(frame)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID:self.handle_endtag(tag)
    def handle_data(self,data):
        label = next((f for f in reversed(self.stack) if "label" in f),None)
        if label is not None:label["label"].append(data)
        link = next((f for f in reversed(self.stack) if "link" in f),None)
        if link is not None:link["link"]["text"].append(data)
        course = next((i for i in range(len(self.stack)-1,-1,-1) if "course" in self.stack[i]),None)
        if course is not None and (self.stack[course]["course"]["supplement"] or any(f["tag"]=="b" for f in self.stack[course+1:])):
            self.stack[course]["course"]["title"].append(data)
    def handle_endtag(self,tag):
        k=next((i for i in range(len(self.stack)-1,-1,-1) if self.stack[i]["tag"]==tag),None)
        if k is None:return
        for f in self.stack[k:]:
            if "label" in f:
                txt=plain("".join(f["label"]))
                if txt:f["card_ref"]["labels"].append(txt)
        del self.stack[k:]

def indexer_portail(root, existing, exists=None):
    """Renvoie de nouvelles entrées, sans modifier la recherche Bac existante.

    `exists` est une fonction optionnelle pour vérifier les liens lors des tests
    sur un arbre Git sans recopier l’ensemble des PDF.
    """
    root=Path(root)
    if exists is None:
        exists=lambda p:(root/p).is_file()
    def file_for(u):
        p=u.split("#",1)[0].split("?",1)[0]
        return p+"index.html" if p.endswith("/") else p
    entries=[]; seen={(x.get("u","").removesuffix("index.html"),x.get("t","")) for x in existing}
    def add(t,u,k,kind):
        if not u or not exists(file_for(u)):return
        t=plain(t); u=u.removesuffix("index.html")
        key=(u,t)
        if key in seen:return
        seen.add(key)
        entries.append(dict(t=t,u=u,k=plain(k),scope="portail",kind=kind))
    p=root/"accueil-parcours.json"
    if not p.is_file():return []
    data=json.loads(p.read_text(encoding="utf-8"))
    add("Collège — Tous les niveaux","college/","collège cm2 cfee entrée en sixième sixième cinquième quatrième troisième bfem 6e 5e 4e 3e","Niveau")
    add("Lycée — Tous les niveaux","lycee/","lycée seconde première terminale bac","Niveau")
    for n in data.get("niveaux",[]):
        nid=n["id"]
        if nid=="terminale":continue
        aliases=ALIASES.get(nid,nid)
        for s in n.get("series",[]):
            level=s["label"]
            if nid=="cfee":level="CM2 – CFEE – Entrée en 6e"
            if nid=="bfem":level="Troisième – BFEM"
            if nid=="concours":level="Concours"
            terms=f"{aliases} {level}"
            add(f"{level} — Toutes les matières" if nid!="concours" else "Concours — Tous les concours",s["u"],terms+" matières catalogue","Niveau")
            for m in s.get("matieres",[]):
                path=file_for(m["u"])
                source=root/path
                if not source.is_file():continue
                label=m["label"]
                matter=PureName(m["u"])
                mterms=f"{terms} {label} {MATIERE_ALIASES.get(matter,matter.replace('-',' '))}"
                context=f"{level} · {label}"
                if nid in ("sixieme","cinquieme","quatrieme") and "/fiches/" not in source.read_text(encoding="utf-8"):
                    add(f"{context} — Fiches et exercices en préparation",m["u"],mterms+" fiches exercices préparation","Matière")
                else:
                    add(f"{context} — Catalogue",m["u"],mterms+" catalogue fiches exercices" if nid in ("bfem","seconde","premiere") else mterms+" sujets corrigés annales catalogue","Matière")
                parser=Catalogue()
                parser.feed(source.read_text(encoding="utf-8"))
                courses={}
                for c in parser.courses:
                    target=local_link(path,c["href"])
                    if not target:continue
                    title=plain("".join(c["title"]))
                    if not title:continue
                    base,_,anchor=target.partition("#")
                    if not base.startswith("fiches/") or not base.endswith(".html"):continue
                    item=courses.setdefault(base,{"title":title,"has_course":False,"has_exos":False,"supplement":c["supplement"]})
                    if anchor=="entrainement":item["has_exos"]=True
                    elif not anchor:item["has_course"]=True
                for target,info in courses.items():
                    if not info["has_course"] and not info["has_exos"]:continue
                    tag="Fiche et exercices corrigés" if info["has_course"] and info["has_exos"] else ("Fiche de révision" if info["has_course"] else "Exercices corrigés")
                    if info["supplement"]:tag="Complément de cours · "+tag
                    href=target if info["has_course"] else target+"#entrainement"
                    title=info["title"]
                    if title.casefold().startswith((label+" · ").casefold()):title=title[len(label)+3:]
                    add(f"{context} — {title} ({tag})",href,mterms+" "+tag,"Cours")
                for card in parser.cards:
                    # Préserver les mentions « partiel », « adapté », « référence »,
                    # les années et les groupes ; ne jamais déduire « officiel ».
                    labels=[x for x in card["labels"] if x not in ("Sujet","Corrigé","Sujet + corrigé")]
                    detail=" · ".join(labels)
                    for link in card["links"]:
                        target=local_link(path,link["href"])
                        if not target:continue
                        if not target.split("#",1)[0].lower().endswith((".pdf",".html",".jpg",".jpeg",".png",".webp")):continue
                        txt=plain("".join(link["text"]))
                        correction=link["correction"] or "corrigé" in txt.lower() and "sujet" not in txt.lower()
                        role=txt or ("Corrigé" if correction else "Sujet")
                        name=f"{context} · {detail} — {role}" if detail else f"{context} — {role}"
                        stem=posixpath.basename(target).rsplit(".",1)[0].replace("_"," ").replace("-"," ")
                        add(name,target,mterms+" "+stem+" "+("corrigé correction" if correction else "sujet épreuve annales"),"Corrigé" if correction else "Sujet")
    return entries

def PureName(u):
    return u.rstrip("/").rsplit("/",1)[-1]
