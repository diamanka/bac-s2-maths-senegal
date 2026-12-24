# -*- coding: utf-8 -*-
"""Illustrations originales : chimie L2 et deux fiches de méthode économique."""
from .modele import fig
from .premiere_svt_complements import svg,chain,p
from .premiere_geo_suite import bars

def isomeres():
    return fig(svg("Deux isomères de chaîne de C4H10",
    '<text x="180" y="19" font-size="13" font-weight="800" text-anchor="middle" fill="#203650">C₄H₁₀ : deux enchaînements distincts</text>'
    '<rect x="14" y="31" width="332" height="82" rx="8" fill="#eaf4fb" stroke="#60788e"/><text x="180" y="52" font-size="14" font-weight="800" fill="#203650" text-anchor="middle">Butane</text>'
    '<g stroke="#203650" stroke-width="2.6"><path d="M68 79H110M145 79H187M222 79H264"/></g><g font-size="16" font-weight="700" fill="#203650" text-anchor="middle"><text x="47" y="85">CH₃</text><text x="128" y="85">CH₂</text><text x="205" y="85">CH₂</text><text x="286" y="85">CH₃</text></g><text x="180" y="103" font-size="12" fill="#203650" text-anchor="middle">Chaîne linéaire : quatre carbones successifs</text>'
    '<rect x="14" y="125" width="332" height="127" rx="8" fill="#e8f3e5" stroke="#60788e"/><text x="180" y="147" font-size="14" font-weight="800" fill="#203650" text-anchor="middle">2-méthylpropane</text>'
    '<g stroke="#203650" stroke-width="2.6"><path d="M112 202H160M201 202H249M180 177V188"/></g><g font-size="16" font-weight="700" fill="#203650" text-anchor="middle"><text x="90" y="208">CH₃</text><text x="180" y="208">CH</text><text x="270" y="208">CH₃</text><text x="180" y="174">CH₃</text></g><text x="180" y="240" font-size="12" fill="#203650" text-anchor="middle">Chaîne ramifiée : un carbone relié à trois autres</text>',264),
    "Formules semi-développées originales : les hydrogènes sont regroupés autour de leur carbone. Les deux molécules possèdent quatre carbones et dix hydrogènes ; l’ordre des liaisons diffère.")

def physique(courses):
    c=next(x for x in courses if x['slug']=='generalites-chimie-organique')
    c['sections']=[(t,s.replace("Pour des composés C/H/O, attribuer 12, 1, 16 g/mol aux éléments puis vérifier la masse molaire.","Pour un composé contenant du carbone, de l’hydrogène et de l’oxygène, utiliser respectivement 12, 1 et 16 g/mol comme masses molaires atomiques scolaires, puis vérifier la masse molaire moléculaire.")) for t,s in c['sections']]
    c['sections'].append(("Visualiser l’isomérie à partir de la chaîne",isomeres()+p("Dans une formule semi-développée, les liaisons entre carbones sont visibles ; les hydrogènes portés par chaque carbone sont regroupés. Tourner ou retourner une formule sans changer l’enchaînement ne crée pas une nouvelle molécule. Pour reconnaître un isomère de constitution, comparer les liaisons et non la seule orientation du dessin.")))
    c['exercices'].append(("Un élève écrit CH₃–CH₂–CH₂–OH puis HO–CH₂–CH₂–CH₃. S’agit-il d’isomères ?","Non. Les deux écrivent l’enchaînement de la même molécule, le propan-1-ol, dans des sens opposés. Les groupes et les liaisons sont identiques."))
    c['source']+=' Références documentaires facultatives : OpenStax Chemistry 2e, § 3.2 ; Organic Chemistry, § 3.2. Schéma autonome original.'

def economie(courses):
    d={c['slug']:c for c in courses}
    c=d['economie-methodologie-documents']
    c['sections'].append(("Visualiser une part et ne pas la confondre avec un montant",bars("Alimentation dans le budget du ménage",[("Ménage fictif A",50,"#24748b"),("Ménage fictif B",40,"#a76d3e")],"Données pédagogiques fictives du tableau de cours : A 50 000 F CFA sur 100 000 ; B 64 000 F CFA sur 160 000.")+p("La barre de B est plus courte bien que sa dépense alimentaire soit supérieure de 14 000 F CFA. Lire d’abord l’unité (% ici), puis comparer les valeurs de même nature. Le dénominateur est le budget total du ménage.")))
    c=d['economie-methodologie-question-analyse']
    c['sections'].append(("Schéma d’une réponse économique argumentée",chain("Organiser la réponse sans réciter",["Lire le verbe de consigne et le thème","Définir les concepts et poser la question","Exposer un mécanisme et l’illustrer","Discuter une condition ou une limite","Conclure en répondant au problème"],"Démarche pédagogique ; l’ordre des paragraphes dépend du sujet et des arguments.")+p("Un paragraphe économique relie une affirmation à un mécanisme, puis introduit une illustration dont la portée est précisée. La condition ou la limite évite une généralisation excessive. La conclusion ne doit pas introduire un argument entièrement nouveau.")))
