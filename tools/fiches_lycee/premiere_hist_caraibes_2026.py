# -*- coding: utf-8 -*-
"""H12 : distinguer cession territoriale et souveraineté limitée.
Textes diplomatiques de 1898 et 1903, paraphrases pédagogiques originales.
"""
from .modele import fig

PARIS = "https://history.state.gov/historicaldocuments/frus1898/d712a"
PLATT = "https://www.archives.gov/milestone-documents/platt-amendment"
WAR = "https://history.state.gov/milestones/1866-1898/spanish-american-war"
ARCHIVES = "https://www.archives.gov/legislative/guide/house/chapter-13.html"

def schema():
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 293" role="img" aria-label="Comparaison des trajectoires de Porto Rico et de Cuba après le traité de Paris" font-family="system-ui,sans-serif">'
           '<rect width="360" height="293" rx="8" fill="#ffffff"/>'
           '<g fill="#203b56" text-anchor="middle"><text x="180" y="20" font-size="15" font-weight="800">Deux trajectoires après 1898</text>'
           '<text x="180" y="39" font-size="12">Traité de Paris : fin de la souveraineté espagnole</text></g>'
           '<path d="M180 47V57H90V66M180 57H270V66" stroke="#526d80" stroke-width="1.7" fill="none"/>'
           '<rect x="10" y="66" width="160" height="101" rx="8" fill="#e1eff8" stroke="#216f99"/>'
           '<rect x="190" y="66" width="160" height="101" rx="8" fill="#f3e7d6" stroke="#986c3c"/>'
           '<g fill="#203b56" text-anchor="middle"><text x="90" y="88" font-size="16" font-weight="800">Porto Rico</text>'
           '<text x="90" y="111" font-size="12">Article II : cession</text><text x="90" y="129" font-size="12">aux États-Unis</text>'
           '<text x="90" y="149" font-size="12" font-weight="700">Transfert territorial</text>'
           '<text x="270" y="88" font-size="16" font-weight="800">Cuba</text>'
           '<text x="270" y="111" font-size="12">Article I : renonciation</text><text x="270" y="129" font-size="12">de l’Espagne ; occupation</text>'
           '<text x="270" y="149" font-size="11" font-weight="700">Sans cession aux États-Unis</text></g>'
           '<path d="M90 168v16m-4 -5 4 5 4 -5M270 168v16m-4 -5 4 5 4 -5" fill="none" stroke="#526d80" stroke-width="1.7"/>'
           '<rect x="10" y="187" width="160" height="77" rx="8" fill="#e1eff8" stroke="#216f99"/>'
           '<rect x="190" y="187" width="160" height="77" rx="8" fill="#f3e7d6" stroke="#986c3c"/>'
           '<g fill="#203b56" text-anchor="middle"><text x="90" y="208" font-size="12" font-weight="700">Souveraineté américaine</text>'
           '<text x="90" y="230" font-size="12">Le Congrès règle</text><text x="90" y="247" font-size="12">le statut politique (art. IX)</text>'
           '<text x="270" y="208" font-size="12" font-weight="700">1902 : République</text>'
           '<text x="270" y="230" font-size="12">1903 : traité qui limite</text><text x="270" y="247" font-size="12">l’autonomie effective</text>'
           '<text x="180" y="282" font-size="11">Schéma juridique : pas une carte ni une chronologie à l’échelle.</text></g></svg>')
    return fig(svg, "Schéma original fondé sur les articles I, II et IX du traité de Paris et les dispositions de 1901 reprises par le traité de 1903. Les deux formes de domination ne sont pas identiques.")

def doc_a():
    return ('<div class="tbl"><table><tr><th>Article du traité de Paris (1898)</th><th>Disposition, reformulée</th></tr>'
            '<tr><td><strong>I – Cuba</strong></td><td>Renoncement espagnol à la souveraineté ; occupation temporaire par les États-Unis.</td></tr>'
            '<tr><td><strong>II – Porto Rico et Guam</strong></td><td>Cession aux États-Unis.</td></tr>'
            '<tr><td><strong>III – Philippines</strong></td><td>Cession aux États-Unis ; le texte prévoit 20 millions de dollars versés à l’Espagne.</td></tr>'
            '<tr><td><strong>IX – Territoires cédés</strong></td><td>Le Congrès américain décidera du statut politique et des droits civils des habitants autochtones des territoires cédés.</td></tr></table></div>')

def doc_b():
    return ('<div class="tbl"><table><tr><th>Dispositions de l’amendement Platt reprises en 1903</th><th>Effet juridique, reformulé</th></tr>'
            '<tr><td><strong>I – Relations extérieures</strong></td><td>Restriction des accords susceptibles de compromettre l’indépendance cubaine ou d’accorder un contrôle territorial à une autre puissance.</td></tr>'
            '<tr><td><strong>II – Dette publique</strong></td><td>Endettement limité par la capacité budgétaire de l’État.</td></tr>'
            '<tr><td><strong>III – Intervention</strong></td><td>Reconnaissance d’un droit d’intervention des États-Unis, présenté comme une garantie de l’indépendance et de l’ordre.</td></tr>'
            '<tr><td><strong>VIII – Durée</strong></td><td>Ces engagements doivent figurer dans un traité permanent entre les deux États.</td></tr></table></div>')

def enrichir(hist):
    c=hist[11]
    c["retenir"] += [
       "La cession de Porto Rico et le statut de Cuba après 1902 illustrent deux formes juridiques distinctes de domination.",
       "Les déclarations d’indépendance doivent être confrontées aux droits effectivement reconnus à chaque État et à ses populations."
    ]
    c["vocab"] += [
       "<b>Cession territoriale</b> : transfert de la souveraineté sur un territoire entre États, consacré par un accord.",
       "<b>Occupation</b> : contrôle de fait d’un territoire par une puissance extérieure, qui ne constitue pas nécessairement un transfert de souveraineté.",
       "<b>Relation asymétrique</b> : relation dans laquelle les deux parties ne disposent pas de la même capacité à décider et à imposer leurs conditions."
    ]
    c["sections"].append(("Étude comparée : Porto Rico et Cuba, de 1898 à 1903",
       "<p>Les luttes indépendantistes cubaines précèdent l’intervention des États-Unis. Après la guerre de 1898, le traité de Paris est signé le 10 décembre entre l’Espagne et les États-Unis. La négociation ne comprend pas de délégation mandatée par les sociétés des territoires concernés. Le texte entre en vigueur en 1899.</p>"
       "<p><strong class=\"study-key\">Document A : traité de Paris, 10 décembre 1898.</strong> Le tableau présente quatre dispositions reformulées en français. Il faut distinguer le terme de renonciation, utilisé pour Cuba, et celui de cession, utilisé notamment pour Porto Rico.</p>"
       +doc_a()+schema()+
       "<p>La cession place Porto Rico sous souveraineté américaine ; elle ne signifie pas que les habitants ont d’emblée les mêmes droits politiques que ceux des États fédérés. À Cuba, après l’occupation américaine, une République est établie en 1902. La domination américaine ne disparaît pas pour autant.</p>"))
    c["sections"].append(("L’indépendance cubaine et ses limites : lire les clauses d’un traité",
       "<p>En 1901, le Congrès des États-Unis définit les conditions de mise en place d’un gouvernement cubain. L’amendement Platt est intégré à la constitution cubaine, puis ses dispositions sont reprises par le traité du 22 mai 1903. Cette chronologie permet de ne pas confondre 1901 (adoption de l’amendement), 1902 (République) et 1903 (traité).</p>"
       "<p><strong class=\"study-key\">Document B : traité américano-cubain de 1903.</strong> Les dispositions suivantes sont résumées, sans reproduire le texte original.</p>"
       +doc_b()+
       "<p>Le texte reconnaît un gouvernement cubain distinct mais prévoit des restrictions dans des domaines essentiels à la souveraineté. C’est pourquoi les historiens parlent d’un protectorat de fait. Il faut néanmoins éviter de qualifier Cuba de territoire cédé aux États-Unis au même titre que Porto Rico. L’amendement Platt est abrogé en 1934 dans le cadre d’une redéfinition des relations interaméricaines ; toutes les dispositions antérieures ne disparaissent pas en pratique, notamment le bail de Guantánamo.</p>"
       "<p><strong>Méthode du commentaire.</strong> Distinguer ce que le document prescrit (la norme juridique) et ce que les populations vivent (les pratiques). Les deux textes sont des actes diplomatiques : ils expliquent des mécanismes politiques mais ne suffisent pas à mesurer les investissements, le commerce, les conditions sociales ou les opinions locales. Les confronter à des archives cubaines et portoricaines, à des statistiques et à des témoignages.</p>"))
    c["exercices"].append((
       '<div class="exercise-document"><p><strong>Commentaire de documents — Les suites de la guerre de 1898.</strong> Le tableau résume quatre dispositions du traité signé le 10 décembre 1898.</p>'+doc_a()+
       '<p><strong>1.</strong> Présente le document (nature, date, parties, contexte).</p><p><strong>2.</strong> Compare le sort juridique de Cuba et de Porto Rico. Pourquoi faut-il distinguer les deux situations ?</p><p><strong>3.</strong> Que permet de comprendre l’article IX sur les habitants des territoires cédés ? Indique une limite du document.</p></div>',
       '<p><strong>1.</strong> Il s’agit du traité de paix conclu entre l’Espagne et les États-Unis après la guerre hispano-américaine de 1898. Il règle notamment le destin de territoires jusque-là sous souveraineté espagnole. Le document est un acte juridique et non un récit du conflit.</p>'
       '<p><strong>2.</strong> Pour Cuba, l’Espagne renonce à la souveraineté et les États-Unis occupent l’île après son retrait, sans clause de cession à ces derniers. Porto Rico est cédé aux États-Unis (article II). La République cubaine est établie en 1902, tandis que Porto Rico relève de la souveraineté américaine. Une occupation et une cession ne sont pas juridiquement synonymes.</p>'
       '<p><strong>3.</strong> Le statut et les droits des habitants des territoires cédés sont laissés à une décision du Congrès américain ; le texte ne démontre ni l’égalité immédiate des droits ni le consentement des populations. Pour connaître les réactions locales, il faut consulter des archives et témoignages distincts.</p>'))
    c["exercices"].append((
       '<div class="exercise-document"><p><strong>Sujet type — Indépendance juridique et autonomie réelle.</strong> Les dispositions de 1901 reprises dans le traité de 1903 sont présentées ci-dessous.</p>'+doc_b()+
       '<p><strong>1.</strong> Classe les articles I, II et III selon les domaines de souveraineté concernés.</p><p><strong>2.</strong> Explique en quoi ce texte permet de comprendre l’expression « protectorat de fait » et pourquoi elle ne signifie pas annexion.</p><p><strong>3.</strong> Propose une problématique et un plan en deux parties pour étudier les rapports entre Cuba et les États-Unis de 1898 à 1934, en signalant les sources qu’il faudrait encore consulter.</p></div>',
       '<p><strong>1.</strong> I : relations diplomatiques et autonomie extérieure ; II : finances publiques ; III : autonomie politique et droit d’intervention. L’article VIII permet de donner une durée conventionnelle à ces dispositions.</p>'
       '<p><strong>2.</strong> Cuba a un État et un gouvernement distincts. Pourtant, des obligations juridiques restreignent son pouvoir de décision et une puissance étrangère bénéficie d’un droit d’intervention. Il s’agit d’une relation asymétrique, et non d’un transfert de souveraineté territoriale par le traité de 1898 comme à Porto Rico.</p>'
       '<p><strong>3.</strong> Problématique possible : comment l’affirmation de l’indépendance cubaine a-t-elle coexisté avec une forte tutelle américaine ? <b>I. La fin de la domination espagnole et l’établissement d’une République (1898–1902)</b> : luttes cubaines, traité de Paris, occupation puis République. <b>II. L’indépendance sous contraintes et sa remise en question (1901–1934)</b> : dispositions Platt et traité de 1903, effets et contestations, abrogation en 1934. Les textes diplomatiques doivent être comparés à des archives cubaines, des sources économiques et des témoignages pour distinguer discours, normes et réalités.</p>'))
    c["source"] += (
      ' Références supplémentaires, facultatives : <a href="'+PARIS+'">Traité de Paris du 10 décembre 1898, articles I, II, III et IX, FRUS 1898</a> ; '
      '<a href="'+PLATT+'">traité américano-cubain du 22 mai 1903 reprenant l’amendement Platt de 1901, National Archives</a> ; '
      '<a href="'+WAR+'">Office of the Historian, guerre hispano-américaine</a> ; '
      '<a href="'+ARCHIVES+'">National Archives, Guide to House Records, § 13.95</a>, pour le statut de Cuba en 1902. Tableaux et schéma originaux, paraphrases pédagogiques.')
    return hist
