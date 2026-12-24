# -*- coding: utf-8 -*-
"""Repères visuels originaux, à partir des supports linguistiques déjà présents."""
from html import escape as E
from .modele import fig
from .premiere_svt_complements import svg,chain

def cards(title,rows):
    h=32+len(rows)*62
    body=f'<text x="180" y="20" text-anchor="middle" font-size="13" font-weight="800" fill="#203650">{E(title)}</text>'
    colors=['#dcebf7','#e8f3e5','#fff1d2','#ede6fa']
    for i,(label,example) in enumerate(rows):
        y=31+i*62
        body+=f'<rect x="14" y="{y}" width="332" height="54" rx="8" fill="{colors[i%4]}" stroke="#60788e"/><text x="180" y="{y+17}" text-anchor="middle" font-size="12" font-weight="700" fill="#203650">{E(label)}</text><text x="180" y="{y+40}" text-anchor="middle" font-size="17" font-weight="700" fill="#203650">{E(example)}</text>'
    return fig(svg(title,body,h),"Repères de révision repris des exemples et notions de la fiche ; le texte correspondant reste disponible dans le cours.")

def hexametre(lang):
    title="Hexamètre : modèle de six pieds"
    b='<text x="180" y="20" font-size="13" font-weight="800" fill="#203650" text-anchor="middle">'+title+'</text>'
    groups=["— ∪ ∪","— ∪ ∪","— ∪ ∪","— —","— ∪ ∪","— ×"] if lang=='latin' else ["— ∪ ∪","— ∪ ∪","— ∪ ∪","— ∪ ∪","— ∪ ∪","— ×"]
    # Deux rangées lisibles au téléphone, numérotation explicite.
    for i,v in enumerate(groups):
        x=14+(i%3)*112;y=36+(i//3)*76;fill="#dcebf7" if i<4 else "#e8f3e5"
        b+=f'<rect x="{x}" y="{y}" width="108" height="64" rx="8" fill="{fill}" stroke="#60788e"/><text x="{x+54}" y="{y+20}" text-anchor="middle" font-size="12" fill="#203650" font-weight="700">Pied {i+1}</text><text x="{x+54}" y="{y+45}" text-anchor="middle" font-size="19" font-weight="700" fill="#203650">{v}</text>'
    b+='<text x="180" y="195" text-anchor="middle" font-size="12" fill="#203650">— longue · ∪ brève · × finale indifférente</text><text x="180" y="214" text-anchor="middle" font-size="12" fill="#203650">Dactyle : — ∪ ∪ ; spondée : — —</text>'
    return fig(svg(title,b,228),"Modèle de découpage donné dans la fiche. Pour les quatre premiers pieds, dactyle ou spondée sont possibles ; le cinquième est généralement dactylique et le sixième se termine par une syllabe indifférente. Les quantités syllabiques ne sont pas l’accent tonique.")

C={
"latin-cas-fonctions":("Cas du latin : forme et fonction",[
("Nominatif : sujet","puella"),
("Accusatif : complément direct","puellam"),
("Génitif ou datif : contexte nécessaire","puellae"),
("Ablatif : circonstance selon la construction","puella"),
("Vocatif : appel","Marce")]),
"latin-version-propositions":("Analyser une proposition latine",[
("Présent ou parfait : le contexte distingue","legit"),
("Imparfait","legebat"),
("Relatif féminin nominatif","quae"),
("Infinitive : sujet accusatif","dicit puerum legere")]),
"latin-theme":("Traduire par les fonctions",[
("Sujet, complément, verbe","Puella librum legit."),
("Destinataire au datif","Puero librum do."),
("Lieu : in et ablatif","in urbe"),
("Direction : in et accusatif","in urbem")]),
"latin-lecture-explication":("Repères pour commenter un texte",[
("Perception","video"),
("Opposition","sed"),
("Cause","quia"),
("Succession temporelle","postea")]),
"grec-cas-articles":("L’article accompagne le nom",[
("Nominatif : sujet","ὁ λόγος"),
("Accusatif : complément direct","τὸν λόγον"),
("Génitif : dépendance","τοῦ λόγου"),
("Datif : fonction selon le contexte","τῷ λόγῳ")]),
"grec-verbes-propositions":("Marques verbales à comparer",[
("Présent","γράφει"),
("Imparfait","ἔγραφεν"),
("Aoriste","ἔγραψεν"),
("Infinitive : sujet accusatif","λέγει τὸν μαθητὴν γράφειν")]),
"grec-theme":("Choisir le cas selon la construction",[
("Sujet et objet","Ὁ μαθητὴς τὸ βιβλίον βλέπει."),
("Lieu : en et datif","ἐν τῇ οἰκίᾳ"),
("Direction : eis et accusatif","εἰς τὴν οἰκίαν"),
("Adjectif épithète","ὁ ἀγαθὸς μαθητής")]),
"grec-explication-texte":("Indices pour commenter un texte grec",[
("Opposition","ἀλλά"),
("Coordination","καί"),
("Suite du récit","ἔπειτα"),
("Négation","οὐ")])
}

RU={
"six-cas":("Les six cas avec un nom animé",[
("Nominatif : sujet","новый ученик"),
("Génitif : possession, absence","нового ученика"),
("Datif : destinataire","новому ученику"),
("Accusatif : objet animé","нового ученика"),
("Instrumental : moyen / accompagnement","новым учеником"),
("Prépositionnel : thème (avec préposition)","о новом ученике")]),
"temps-aspect":("Comparer le temps et l’aspect",[
("Imperfectif : présent","читаю"),
("Imperfectif : futur composé","буду читать"),
("Perfectif : passé, action accomplie","прочитал"),
("Perfectif : futur simple","прочитаю")]),
"tchekhov-vanka":("La lettre de Vanka : éléments de lecture",[
("Personnage : garçon","мальчик"),
("Type de message : lettre","письмо"),
("Destinataire : grand-père","дедушка"),
("Intention : écrire et demander","писать · пожалуйста")]),
"tolstoi-fourmi-colombe":("Une fable et l’entraide : repères",[
("Premier personnage : la fourmi","муравей"),
("Second personnage : la colombe","голубка"),
("Aider","помогать"),
("Sauver","спасти")]),
"blok-nuit-ville":("Paysage urbain et lecture du poème",[
("Moment : nuit","ночь"),
("Lieu : rue","улица"),
("Éclairage : réverbère","фонарь"),
("Adjectif : terne, faible","тусклый")]),
"gogol-manteau":("Personnage et objet dans Le Manteau",[
("Personnage : fonctionnaire","чиновник"),
("Lieu de travail : administration","департамент"),
("Activité : recopier","переписывать"),
("Objet central : manteau","шинель")]),
"senegal-russie":("Décrire deux espaces sans généraliser",[
("Les pays à comparer","Сенегал · Россия"),
("Capitale","столица"),
("À l’ouest / à l’est","на западе · на востоке"),
("Comparaison : plus grand / plus petit","больше · меньше")])
}

def classiques(courses):
    for c in courses:
        slug=c['slug']
        if slug=='latin-versification':
            vis=hexametre('latin')
        elif slug=='grec-scansion':
            vis=hexametre('grec')
        elif slug in C:
            vis=cards(*C[slug])
        else:continue
        c['sections'].append(("Repères visuels",vis))

def russe(courses):
    for c in courses:
        slug=c['slug']
        if slug=='deplacements-lieux' and 'Première S2' in c.get('sous',''):
            c['sections'].append(("Repères visuels en russe",cards("Lieu, direction et provenance",[("Lieu : prépositionnel","в городе"),("Direction : accusatif","в город"),("Provenance : génitif","из города")])))
        elif slug in RU:
            c['sections'].append(("Repères visuels en russe",cards(*RU[slug])))
