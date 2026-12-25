# -*- coding: utf-8 -*-
"""Actualisation des regroupements régionaux sans changer les intitulés de 2004."""
from .premiere_svt_complements import p,T,svg
from .premiere_hg_approfondir_types import dossier
from .modele import fig
from html import escape

ECOWAS='https://www.ecowas.int/creationhistoire/?lang=fr'
WITHDRAW='https://www.ecowas.int/communique-de-presse-2/?lang=fr'
UEMOA='https://www.uemoa.int/presentation'
EURO='https://european-union.europa.eu/institutions-law-budget/euro/countries-using-euro_en'
USMCA='https://www.ustr.gov/trade-agreements/free-trade-agreements/united-states-mexico-canada-agreement'
def tx(x,y,txt,size=12,w=400,col='#203650'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{w}" fill="{col}">{escape(txt)}</text>'
def membership():
    b=tx(180,20,'CEDEAO et UEMOA : membres en 2026',15,800)+tx(180,37,'Groupes d’appartenance, pas une carte',11)
    for x,y,w,h,fill,stroke,lab,sub,lines in [
        (14,52,162,94,'#e1eff8','#286b8b','CEDEAO : 12 États','5 communs + 7 propres',[]),
        (184,52,162,94,'#faecd8','#9b6b28','UEMOA : 8 États','5 communs + 3 propres',[]),
        (14,157,332,105,'#e1f1e7','#477a58','Membres des deux organisations','5 États', ['Bénin · Côte d’Ivoire','Guinée-Bissau · Sénégal · Togo']),
        (14,272,332,102,'#e1eff8','#286b8b','CEDEAO uniquement','7 États',['Cabo Verde · Gambie · Ghana','Guinée · Liberia · Nigeria · Sierra Leone']),
        (14,384,332,88,'#faecd8','#9b6b28','UEMOA uniquement','3 États',['Burkina Faso · Mali · Niger']),
    ]:
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}"/>'
        if lines:
            b+=tx(x+w/2,y+22,lab,15,800)+tx(x+w/2,y+41,sub,13,700)
            for i,l in enumerate(lines):b+=tx(x+w/2,y+63+i*17,l,12)
        else:
            b+=tx(x+w/2,y+24,lab,14,800)
            b+=tx(x+w/2,y+52,sub,12,700)+tx(x+w/2,y+72,'voir les groupes ci-dessous',10)
    return fig(svg('Appartenance à la CEDEAO et à l’UEMOA en 2026 : cinq États communs, sept CEDEAO seulement et trois UEMOA seulement',b,486),'Diagramme de classement original, état documenté au 25 décembre 2026 selon les listes institutionnelles. Les ensembles se recoupent sans être emboîtés. Les rectangles ne représentent pas des superficies.')
def enrichir(G):
    c=G[22];assert len(c['exercices'])==5
    c['pieges']=[s.replace('l’UEMOA est un ensemble plus intégré, dans la même zone géographique.', 'les deux organisations se recoupent mais leurs compositions diffèrent ; l’UEMOA a une monnaie commune.') for s in c['pieges']]
    c['sections'].append(('Actualisation : comparer la composition et les objectifs',p('Le programme de 2004 cite des institutions dont la composition et les accords ont évolué. Le <strong>29 janvier 2025</strong>, le retrait du Burkina Faso, du Mali et du Niger de la CEDEAO a pris effet. La CEDEAO indique douze États membres ; l’UEMOA continue de répertorier huit États, dont les trois pays précités. Le Sénégal appartient aux deux ensembles. Il faut donc distinguer <strong>appartenance institutionnelle</strong> et coopération concrète : des modalités de transition peuvent continuer à organiser certaines relations après un retrait. Elles ne constituent pas une règle immuable ni un conseil sur les conditions de voyage ou de commerce.')+membership()+T(['Ensemble','Repères comparatifs'],[['CEDEAO (1975)','12 États en 2026 ; coopération et intégration régionales, sans monnaie unique pour l’ensemble.'],['UEMOA (1994)','8 États ; monnaie commune, franc CFA (XOF) émis par la BCEAO, union économique et monétaire.'],['Union européenne','27 États ; marché unique et union douanière. En 2026, 21 utilisent l’euro ; les 27 ne partagent donc pas tous la même monnaie.'],['ALENA / ACEUM','ALENA historique ; remplacé le 1er juillet 2020 par l’ACEUM, dit USMCA ou T-MEC, accord commercial entre Canada, États-Unis, Mexique.']])+p('<strong>Méthode de comparaison.</strong> Commence par identifier la date, les membres et les objectifs de l’accord. Compare ensuite les règles et institutions (droits de douane, obstacles non tarifaires, circulation, monnaie). Enfin, confronte objectifs et effets à des données de commerce, coûts de transport ou accès aux marchés. Une monnaie commune facilite certaines transactions mais ne supprime pas automatiquement toutes les formalités ni toutes les disparités.')))
    c['exercices'].append(dossier('Les ensembles régionaux peuvent se recouper','Synthèse originale d’après CEDEAO et UEMOA, état documenté en 2026 ; UE et ACEUM, repères institutionnels comparatifs.',['Ensemble','Nombre d’États','Composante monétaire'],[['CEDEAO','12','Pas de monnaie unique de tout l’ensemble'],['UEMOA','8','Franc CFA, XOF'],['UE','27','Euro dans 21 États'],['ACEUM','3','Monnaies nationales distinctes']],['D’après le diagramme du cours, cite deux pays appartenant aux deux organisations ouest-africaines et deux pays de l’UEMOA hors CEDEAO.','Calcule la part des membres de l’UEMOA qui sont également membres de la CEDEAO.','Compare UEMOA, UE et ACEUM sans utiliser le seul nombre de pays comme indicateur du degré d’intégration.'],[('Appartenance','Par exemple Sénégal et Bénin sont membres des deux. Burkina Faso et Mali (ou Niger) appartiennent à l’UEMOA, mais se sont retirés de la CEDEAO en janvier 2025.'),('Proportion','5 ÷ 8 × 100 = 62,5 % des membres de l’UEMOA font partie de la CEDEAO.'),('Comparaison','L’UEMOA associe un cadre économique et monétaire ; l’UE réunit marché unique et monnaie commune dans une partie de ses États ; l’ACEUM est un accord commercial sans monnaie commune. Le nombre d’États n’indique pas à lui seul l’intensité de l’intégration ; comparer règles et mise en œuvre.')]))
    c['source']=c['source'].replace('Les données des activités sont fictives.','Les données fictives et repères institutionnels réels sont distingués dans les exercices.')
    c['source']+=' Actualisation datée décembre 2026 : <a href="'+ECOWAS+'">CEDEAO, histoire et membres</a> ; <a href="'+WITHDRAW+'">communiqué du 29 janvier 2025</a> ; <a href="'+UEMOA+'">UEMOA, présentation</a> ; <a href="'+EURO+'">Union européenne, membres de la zone euro</a> ; <a href="'+USMCA+'">USTR, ACEUM</a> (références facultatives).'
