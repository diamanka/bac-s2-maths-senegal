# -*- coding: utf-8 -*-
"""H18 : la SDN, le droit, son application et la voix d'un État africain.
Dossier à partir du Pacte original et de deux documents diplomatiques publics.
"""
from .modele import fig
PACTE='https://www.ungeneva.org/en/about/league-of-nations/covenant'
GILBERT='https://history.state.gov/historicaldocuments/frus1935v01/d560'
ENGERT='https://history.state.gov/historicaldocuments/frus1935v01/d588'

# Reformulations pédagogiques, non citations du texte des sources.
DOCS=[
 ('A — Le Pacte de la SDN (1919)', 'Articles 5, 10, 12, 15 et 16 : protection de l’indépendance des membres, recherche d’un règlement des différends, procédure de décision et mesures collectives en cas de violation des engagements. L’accord unanime constitue la règle générale, avec des exceptions prévues.'),
 ('B — Rapport diplomatique (1935)', 'Le consul américain à Genève observe que les gouvernements concernés demeurent individuellement responsables de l’application des mesures prévues à l’article 16. Leur coordination peut faciliter l’action commune, mais des divergences politiques et des contraintes de droit interne compliquent la réalisation des engagements.'),
 ('C — Position éthiopienne (1935)', 'Le représentant américain en Éthiopie rapporte une déclaration de l’empereur Haïlé Sélassié : celui-ci refuse un règlement franco-britannique qui, selon lui, menacerait l’intégrité du territoire et l’indépendance de son pays. Il estime qu’un tel compromis fragiliserait aussi la sécurité d’autres petits États.')]

def docs():
    return '<div class="tbl"><table><thead><tr><th>Document et nature</th><th>Synthèse reformulée (pas une citation)</th></tr></thead><tbody>'+''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td></tr>' for a,b in DOCS)+'</tbody></table></div>'

def diagramme():
    blocs=[('Pacte de 1919','#e3edf8','Quels droits et engagements ?','Norme juridique'),('Rapport du consul','#e4f2e7','Comment les États les appliquent-ils ?','Observation diplomatique'),('Déclaration éthiopienne','#fff0d9','Quels droits un État défend-il ?','Position politique rapportée')]
    parts=[]
    for i,(name,col,q,typ) in enumerate(blocs):
        y=37+i*83
        parts.append(f'<rect x="14" y="{y}" width="332" height="70" rx="8" fill="{col}" stroke="#62798e"/><text x="25" y="{y+18}" font-size="14" fill="#203650" font-weight="800">{name}</text><text x="25" y="{y+37}" font-size="12" fill="#203650">{q}</text><text x="25" y="{y+56}" font-size="11" fill="#203650" font-style="italic">{typ}</text>')
    return fig('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 295" role="img" aria-label="Trois types de sources pour analyser la sécurité collective" font-family="system-ui,sans-serif"><rect width="360" height="295" rx="8" fill="#fff"/><text x="12" y="20" font-size="14" font-weight="800" fill="#203650">Trois éclairages sur la sécurité collective</text>'+''.join(parts)+'</svg>', 'Schéma méthodologique original : mettre en relation les documents sans confondre ce qu’une règle prescrit, ce qu’un diplomate observe et ce qu’un acteur revendique.')

def enrichir(hist):
    c=hist[17]
    c['retenir'] += [
        'L’unanimité constitue la règle générale du Pacte, mais elle connaît des exceptions ; la SDN ne se réduit pas à un seul mécanisme de vote.',
        'La crise éthiopienne montre le décalage entre les obligations collectives et l’application des mesures par les États, ainsi que l’importance de la souveraineté pour un État africain membre de la SDN.'
    ]
    c['vocab'] += [
        '<b>Unanimité</b> : accord de tous les membres concernés par une décision, suivant la procédure applicable.',
        '<b>Arbitrage</b> : règlement d’un différend par un tiers dont les parties acceptent la décision dans les conditions fixées.',
        '<b>Sanctions collectives</b> : mesures prises par plusieurs États en réponse à un manquement défini par un accord ; leur existence dans le texte ne prouve pas leur exécution concrète.'
    ]
    c['sections'].append(('Le Pacte : distinguer décision, règlement et mise en œuvre',
        '<p><strong class="study-key">Question centrale :</strong> pourquoi une règle internationale commune ne suffit-elle pas à assurer son application ? En 1919, le Pacte de la SDN organise plusieurs voies de règlement et de coopération. L’article 5 exige généralement l’accord de tous les membres représentés, sauf dispositions particulières. Les décisions de procédure peuvent être prises à la majorité. Le Conseil est chargé de rechercher des solutions aux différends.</p>'
        '<div class="tbl"><table><thead><tr><th>Article</th><th>Ce que prévoit le Pacte (reformulation)</th></tr></thead><tbody>'
        '<tr><td><strong>5</strong></td><td>Règle générale d’unanimité ; exceptions prévues et majorité pour la procédure.</td></tr>'
        '<tr><td><strong>10</strong></td><td>Respect de l’intégrité territoriale et de l’indépendance politique des États membres.</td></tr>'
        '<tr><td><strong>12–15</strong></td><td>Recours à l’arbitrage, à la justice ou à l’examen du Conseil selon le différend ; l’article 15 distingue notamment rapport adopté et accord unanime hors parties au différend.</td></tr>'
        '<tr><td><strong>16</strong></td><td>Mesures communes, notamment économiques et financières, lorsque le recours à la guerre viole des engagements des articles 12, 13 ou 15.</td></tr></tbody></table></div>'
        '<p><strong>Piège fréquent.</strong> Dire « toutes les décisions de la SDN exigent toujours l’unanimité » est trop absolu. Dire qu’elle ne prévoit aucun moyen de réagir est également faux : la réalité du problème tient à la procédure, au périmètre des obligations et à leur mise en œuvre par des gouvernements aux intérêts différents.</p>'))
    c['sections'].append(('Le cas de l’Éthiopie : comparer un engagement et une revendication',
        '<p>La crise italo-éthiopienne de l’entre-deux-guerres est étudiée ici sous l’angle du droit international et des réactions diplomatiques. Les trois documents ci-dessous n’ont pas le même statut : le Pacte fixe des engagements, un diplomate rapporte des observations, une déclaration exprime la position du gouvernement éthiopien. Les extraits sont reformulés en français pour rendre le dossier autonome.</p>'
        +docs()+diagramme()+
        '<p><strong>Lecture historique.</strong> Dans son rapport de 1935, le consul Gilbert souligne le rôle de chaque gouvernement dans la mise en œuvre de sanctions communes. Le document rapporté par Engert la même année insiste sur la souveraineté éthiopienne et critique le compromis proposé. Cette mise en relation permet de comprendre que les petits États ne subissent pas simplement les relations internationales : ils peuvent invoquer les règles communes et formuler leurs propres positions.</p>'
        '<p>Pour comprendre la portée de la SDN, il faut aussi considérer la composition de ses membres et le contexte colonial. L’article 22 du Pacte organise des mandats sur d’anciens territoires coloniaux ou impériaux ; cela ne correspond pas à une reconnaissance générale de la souveraineté de tous les peuples. L’ambition de sécurité collective ne signifie donc pas une égalité politique effective universelle.</p>'
        '<p><strong>Méthode.</strong> Un document diplomatique contemporain établit qu’une position ou une observation a été formulée. Il ne prouve pas à lui seul l’application effective de toutes les décisions ni les conséquences pour les populations. Croiser la règle, les archives des institutions, les données économiques et les sources des sociétés concernées.</p>'))
    c['exercices'].append((
        '<div class="exercise-document"><p><strong>Commentaire de documents — La sécurité collective entre règle et pratique.</strong> Dossier A et B, synthèses du Pacte (articles 5, 10, 12–16) et du rapport du consul américain en 1935.</p>'+docs()+
        '<p><strong>1.</strong> Présente les documents A et B (nature, date, objet).</p><p><strong>2.</strong> Montre, à partir de ces deux documents, la différence entre obligation collective et application concrète. Explique pourquoi l’unanimité ne constitue pas l’unique explication des limites du système.</p><p><strong>3.</strong> Indique une autre source qui permettrait de vérifier ce qui a réellement été mis en œuvre.</p></div>',
        '<p><strong>1.</strong> A : accord international adopté en 1919, qui fixe les engagements des membres de la SDN. B : rapport diplomatique américain de 1935, qui observe les discussions et les contraintes de mise en application des mesures.</p>'
        '<p><strong>2.</strong> Le Pacte définit des obligations et des procédures ; le rapport montre que les décisions communes exigent une exécution par les gouvernements, avec contraintes juridiques et divergences d’intérêts. L’unanimité est une règle générale avec exceptions ; même lorsqu’un accord existe, son exécution peut rester insuffisante.</p>'
        '<p><strong>3.</strong> Consulter par exemple des résolutions et comptes rendus de la SDN, des textes nationaux d’application ou des statistiques commerciales de la période. Les comparer pour distinguer engagement officiel et effets constatés.</p>'))
    c['exercices'].append((
        '<div class="exercise-document"><p><strong>Sujet type — Commentaire historique : l’Éthiopie et la souveraineté des États.</strong> Relis A et C du dossier.</p><p><strong>1.</strong> Identifie le principe du Pacte sur lequel s’appuie la déclaration de l’empereur.</p><p><strong>2.</strong> Explique en quoi cette déclaration dépasse la seule situation diplomatique de l’Éthiopie.</p><p><strong>3.</strong> Rédige une conclusion argumentée : que révèle ce dossier sur les limites de la sécurité collective ? Indique une limite documentaire.</p></div>',
        '<p><strong>1.</strong> L’intégrité territoriale et l’indépendance politique des membres (article 10). Le gouvernement éthiopien conteste un règlement qu’il estime incompatible avec ce principe.</p>'
        '<p><strong>2.</strong> Il estime que la protection de la souveraineté intéresse aussi d’autres États moins puissants ; la crédibilité de l’organisation dépend de la cohérence entre ses règles et ses actions. Le dossier permet de prendre en compte un point de vue africain sur les relations internationales.</p>'
        '<p><strong>3. Proposition.</strong> La SDN constitue un effort de coopération internationale mais la protection de ses membres dépend de la volonté pratique des gouvernements. Dans le dossier, la position éthiopienne met en évidence les limites d’un compromis diplomatique incompatible, selon elle, avec les engagements de souveraineté. Le rapport transmet une déclaration par un intermédiaire diplomatique : il faut la recouper avec les textes et archives éthiopiens et ceux de la SDN pour apprécier l’issue du conflit et les conséquences sociales.</p>'))
    c['source']+=' Sources primaires complémentaires (consultation facultative) : <a href="'+PACTE+'">ONU Genève, Pacte de la SDN, art. 5, 10, 12–16 et 22</a> ; <a href="'+GILBERT+'">FRUS 1935, vol. I, document 560, rapport de Gilbert, p. 673–674</a> ; <a href="'+ENGERT+'">FRUS 1935, vol. I, document 588, déclaration rapportée par Engert, p. 717</a>. Dossier reformulé, schéma et sujets corrigés originaux.'
    return hist
