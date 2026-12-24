# -*- coding: utf-8 -*-
"""Mise en relief sobre des termes pédagogiques déjà explicités dans chaque fiche.
Ne crée ni ne remplace aucun mot : seuls des <strong> sont ajoutés au texte courant.
"""
from html import unescape
import re

_TAGS=re.compile(r'(<[^>]*>)')
_PROTECTED={'svg','math','script','style','pre','code','a','b','strong','span','textarea','button'}
_TERM=re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿĀ-ž][A-Za-zÀ-ÖØ-öø-ÿĀ-ž ’'\-–]{2,44}")

def _plain(x):return unescape(re.sub(r'<[^>]+>','',str(x))).strip()

# Les lexiques bilingues donnent parfois un mot différent de celui du texte.
# Termes relus dans les six leçons ; ils préservent les formes et l'orthographe originales.
_TERMS_REVIEWED={
    'arabe-auteurs-lecture':['Ahmed Shawqi','Madiakhaté Kala','الثعلب والديك','وصف بلاد كجور','genre','interprétation','fable','patrimoine sénégalais'],
    'arabe-nombres-tamyiz':['genre opposé','pluriel génitif','tamyīz','singulier accusatif','singulier génitif','ordinal','الترتيب','التمييز'],
    'espagnol-invasion-napoleonica':['Constitution de Cadix','occupation napoléonienne','résistance espagnole','conditionnel','Hipótesis','Cortes','guerre d’Indépendance espagnole','Constitución de Cádiz'],
    'italien-donne':['égalité','concession','subjonctif','Anche se','Benché','opportunità','competenze','discriminazione'],
    'italien-salute-natalita':['taux de natalité','consentement libre','contraception','naissances vivantes','population moyenne','tasso di natalità','fonti affidabili','per mille'],
    'italien-valori':['tradition','expressions de fréquence','quantificateurs','Non tutti','nessuno','alcuni','molti','abitudini'],
}

def termes(c):
    out=list(_TERMS_REVIEWED.get(c.get("slug"),[]))
    for item in c.get('vocab',[]):
        match=re.search(r'<(?:b|strong)(?:\s[^>]*)?>(.*?)</(?:b|strong)>',str(item),re.I)
        phrase=_plain(match.group(1) if match else item)
        if not match:phrase=re.split(r'\s[—–]\s|\s*:\s*',phrase,maxsplit=1)[0].strip()
        if _TERM.fullmatch(phrase) and phrase.casefold() not in {x.casefold() for x in out}:out.append(phrase)
    # Les intitulés de repères ne sont proposés qu'en complément du vocabulaire explicite.
    for row in c.get('formules',[]):
        if not row:continue
        phrase=_plain(row[0]);
        if _TERM.fullmatch(phrase) and phrase.casefold() not in {x.casefold() for x in out}:out.append(phrase)
    return out[:8]

def relief(markup,terms,seen,limit=5):
    if not terms or not markup:return markup
    pat=re.compile(r'(?<!\w)(?:'+'|'.join(re.escape(x) for x in sorted(terms,key=len,reverse=True))+r')(?!\w)',re.I)
    chunks=_TAGS.split(markup);stack=[];count=0
    def mark(m):
        nonlocal count
        key=m.group(0).casefold()
        if key in seen or count>=limit:return m.group(0)
        seen.add(key);count+=1
        return '<strong class="study-key">'+m.group(0)+'</strong>'
    for i,chunk in enumerate(chunks):
        if i%2:
            tag=re.match(r'<\s*(/?)\s*([A-Za-z][\w:-]*)\b',chunk)
            if tag:
                closing,name=tag.group(1),tag.group(2).lower()
                if name in _PROTECTED:
                    if closing:
                        if name in stack:stack.remove(name)
                    elif not chunk.rstrip().endswith('/>'):stack.append(name)
            continue
        if not stack:chunks[i]=pat.sub(mark,chunk)
    return ''.join(chunks)
