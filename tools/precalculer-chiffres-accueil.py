#!/usr/bin/env python3
"""Calcule les chiffres de l'accueil sur la copie publiée, sans requête réseau.
Reproduit la logique de refreshStats d'accueil-prototype.js, y compris les
décomptes existants et la déduplication du bac. Aucun fichier pédagogique modifié.
"""
from argparse import ArgumentParser
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import json
import re

LEGACY = "https://diamanka.github.io/bac-s2-maths-senegal/"
SERIES = ("s4-s5", "t1-t2", "s1a", "s2a", "s1", "s2", "s3", "s4", "s5", "l1", "l2", "la", "lar", "steg", "stidd", "f6")
PRINCIPALES = ("s1", "s2", "l1", "l2")
KEYS = ("sujets", "sujetsCorriges", "corriges")
ROWS = ("cfee", "bac", *PRINCIPALES, "bfem", "concours", "total")
VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
MARK = re.compile(r'<script\s+type="application/json"\s+id="ap-stats-precalcule">.*?</script>\s*', re.S)

@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)
    def walk(self):
        for x in self.children:
            if isinstance(x, Node):
                yield x
                yield from x.walk()
    def text(self):
        return "".join(x.text() if isinstance(x, Node) else x for x in self.children)
    def has(self, name):
        return name in self.attrs.get("class", "").split()
    def first(self, pred):
        return next((x for x in self.walk() if pred(x)), None)

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("")
        self.stack = [self.root]
    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs})
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return
    def handle_data(self, data):
        self.stack[-1].children.append(data)

def parse(text):
    p=Parser(); p.feed(text); p.close(); return p.root

def txt(node):
    return " ".join(node.text().split()) if node is not None else ""

def status(card):
    return (txt(card.first(lambda n:n.has("ann-ok"))) or txt(card.first(lambda n:n.tag=="summary"))).lower()

def links(card):
    return [(txt(x).lower(), x.attrs.get("href", "")) for x in card.walk() if x.tag=="a"]

def subject(card, st, ls):
    if "pas de sujet" in st: return False
    return bool(txt(card.first(lambda n:n.has("ann-ok")))) or any(l.startswith("sujet") for l,h in ls) or "sujet seul" in st or "pdf à retrouver" in st

def correction(card, st, ls):
    return card.first(lambda n:n.has("ann-correction")) is not None or "corrigé" in st or any("corrigé" in l for l,h in ls)

def group(card):
    g=card.attrs.get("data-g", "")
    metas=" | ".join(txt(n) for n in card.walk() if n.has("ann-meta")).lower()
    return "remp" if "remplacement" in metas or g in ("3","4") else "g1" if g=="1" else "autre"

def norm_href(href, year):
    try:
        u=urlsplit(urljoin(LEGACY+f"annees/{year}/",href))
        return u.path+("?" + u.query if u.query else "")
    except ValueError:
        return href

def normalized_anchors(card, year):
    return [(txt(x).lower(), norm_href(x.attrs["href"], year))
            for x in card.walk() if x.tag=="a" and "href" in x.attrs]

def subject_id(card, year, matiere, g):
    pdfs=[]; readers=[]
    for label,n in normalized_anchors(card,year):
        if not label.startswith("sujet"): continue
        (pdfs if n.split("?",1)[0].lower().endswith(".pdf") else readers).append(n)
    if pdfs: return "pdf:"+pdfs[0]
    corr=card.first(lambda n:n.has("ann-correction"))
    excluded={id(corr),*(id(x) for x in corr.walk())} if corr else set()
    img=next((x for x in card.walk() if "data-images" in x.attrs and id(x) not in excluded),None)
    if img: return "img:"+img.attrs.get("data-images","")
    if readers: return "reader:"+readers[0]
    return f"nofile:{year}:{matiere}:{g}"

def corr_id(card, year, matiere, g):
    pdfs=[]; pages=[]
    for label,n in normalized_anchors(card,year):
        if "figure" in label: continue
        if "corrig" not in label and "/corrections/" not in n and "corrig" not in n.lower(): continue
        path=n.split("?",1)[0]
        if path.lower().endswith(".pdf"): pdfs.append(n)
        elif re.search(r"\.html?",path,re.I) and "sujets.html" not in n: pages.append(n)
    if pdfs: return "pdf:"+pdfs[0]
    if pages: return "html:"+pages[0]
    corr=card.first(lambda n:n.has("ann-correction"))
    img=corr.first(lambda n:"data-images" in n.attrs) if corr else None
    if img: return "img:"+img.attrs.get("data-images","")
    return f"nocorr:{year}:{matiere}:{g}"

def series_matiere(s):
    return next(((x,s[len(x)+1:]) for x in SERIES if s.startswith(x+"-")), ("",s))

def cards(doc):
    return (n for n in doc.walk() if n.tag=="details" and n.has("ann-card"))

def links_from(doc,prefix):
    seen=set()
    out=[]
    for n in doc.walk():
        if n.tag!="a" or "href" not in n.attrs: continue
        try: path=urlsplit(urljoin(LEGACY+prefix,n.attrs["href"])).path
        except ValueError: continue
        path=re.sub(r"^/bac-s2-maths-senegal/","",path)
        # Cloudflare remplace uniquement certains liens absolus par /chemin.
        # La fonction JS historique conserve ce comportement ; ne pas élargir le décompte ici.
        if not path.startswith(prefix): continue
        rest=re.sub(r"/$","",path[len(prefix):])
        if not rest or "/" in rest or re.search("liens-externes",path,re.I): continue
        if not path.endswith("/") and not re.search(r"\.html?$",path,re.I): path+="/"
        if path not in seen: out.append(path); seen.add(path)
    return out

def empty(): return {k:0 for k in KEYS}

def add(bucket,s,c):
    bucket["sujets"]+=int(s)
    bucket["corriges"]+=int(c)
    bucket["sujetsCorriges"]+=int(s and c)

def calculate(load):
    rows={x:empty() for x in ROWS}; slots={}
    ids=set(); corr_ids=set(); ids_corr=set(); read=0
    def doc(p):
        nonlocal read
        read+=1
        return parse(load(p))
    for year in range(1997,2027):
        d=doc(f"annees/{year}/")
        secs=[(*series_matiere(n.attrs.get("id","")),n) for n in d.walk()
              if n.tag=="section" and "id" in n.attrs]
        shared={m for s,m,n in secs if s=="s4-s5"}
        for s,m,n in secs:
            if s in ("s4","s5") and m in shared:continue
            for card in cards(n):
                st=status(card); ls=links(card); subj=subject(card,st,ls); corr=correction(card,st,ls)
                g=card.attrs.get("data-g","")
                if subj:
                    sid=subject_id(card,year,m,g);ids.add(sid)
                    if corr: ids_corr.add(sid)
                if corr: corr_ids.add(corr_id(card,year,m,g))
                if s in PRINCIPALES:
                    add(rows[s],subj,corr)
                    slot=slots.setdefault((s,m,year),set())
                    if subj:slot.add(group(card))
            if s in PRINCIPALES:slots.setdefault((s,m,year),set())
    rows["bac"]={"sujets":len(ids),"sujetsCorriges":len(ids_corr),"corriges":len(corr_ids)}
    bfem=doc("college/bfem/")
    for path in links_from(bfem,"college/bfem/"):
        for card in cards(doc(path)):
            st=status(card);ls=links(card)
            if "corrigé seul" in st:
                rows["bfem"]["corriges"]+=1
            else:
                add(rows["bfem"],subject(card,st,ls),correction(card,st,ls))
    concours=doc("concours/")
    for path in links_from(concours,"concours/"):
        if re.search(r"(^|/)cfee(/|$)",path,re.I):continue
        for card in cards(doc(path)):
            st=status(card); ls=links(card)
            add(rows["concours"],subject(card,st,ls),correction(card,st,ls))
    for card in cards(doc("college/cfee/annales/")):
        st=status(card); ls=links(card)
        add(rows["cfee"],subject(card,st,ls),correction(card,st,ls))
    rows["total"]={k:sum(rows[x][k] for x in ("cfee","bac","bfem","concours")) for k in KEYS}
    cov={s:{"slots":0,"covered":0} for s in PRINCIPALES}
    for (s,m,y),groups in slots.items():
        cov[s]["slots"]+=1;cov[s]["covered"]+=int(bool(groups & {"g1","remp"}))
    cov["all"]={k:sum(cov[s][k] for s in PRINCIPALES) for k in ("slots","covered")}
    return {"version":1,"rows":rows,"cov":cov},read

def inject(root):
    root=root.resolve()
    index=root/"index.html"
    old=MARK.sub("",index.read_text(encoding="utf-8"))
    def loader(path):
        p=(root/path).resolve()
        p.relative_to(root)
        if p.is_dir():p=p/"index.html"
        return p.read_text(encoding="utf-8")
    try:
        data,read=calculate(loader)
        # Contrôle de cohérence : les champs ne doivent jamais rendre zéro si la
        # structure d'un catalogue a changé ou si un build incomplet est fourni.
        assert all(data["rows"][r]["sujets"]>0 for r in ROWS)
        assert all(0<=d["sujetsCorriges"]<=d["sujets"] for d in data["rows"].values())
        payload=json.dumps(data,ensure_ascii=True,separators=(",",":"))
        assert "<" not in payload and old.count("</body>")==1
        index.write_text(old.replace("</body>",f'<script type="application/json" id="ap-stats-precalcule">{payload}</script>\n</body>'),encoding="utf-8")
        print(f"Chiffres accueil : {read} HTML parcourus à la compilation, {len(payload)} octets intégrés.")
        return data
    except Exception as e:
        # Pas de blocage de la publication : le calcul historique côté navigateur
        # est conservé comme repli et un éventuel bloc périmé est retiré.
        index.write_text(old, encoding="utf-8")
        print(f"Chiffres accueil non précalculés, repli navigateur : {e}")
        return None

if __name__=="__main__":
    ap=ArgumentParser();ap.add_argument("--root",type=Path,required=True)
    inject(ap.parse_args().root)
