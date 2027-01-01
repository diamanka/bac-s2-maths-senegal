# -*- coding: utf-8 -*-
"""Lecture de documents fictifs : respiration et fermentation, Première S1/S2.
Aucun protocole expérimental ; données et schémas pédagogiques originaux."""
from .premiere_svt_complements import T, p, svg
from .modele import fig

def intensite():
    body = '''
<g font-size="12" fill="#203650">
<text x="180" y="21" font-size="15" font-weight="800" text-anchor="middle">Comparer deux intervalles</text>
<text x="46" y="43">O₂ restant (mL)</text>
<path d="M58 50V180H324" stroke="#334155" stroke-width="2" fill="none"/>
<g stroke="#cbd5e1" stroke-dasharray="4 3"><path d="M58 60H324M58 90H324M58 120H324M58 150H324"/></g>
<g text-anchor="end"><text x="49" y="64">40</text><text x="49" y="94">30</text><text x="49" y="124">20</text><text x="49" y="154">10</text><text x="49" y="184">0</text></g>
<path d="M58 60L191 66L324 72" stroke="#475569" stroke-width="3" stroke-dasharray="6 4" fill="none"/>
<path d="M58 60L191 96L324 114" stroke="#087e6b" stroke-width="3" fill="none"/>
<g fill="#087e6b"><circle cx="58" cy="60" r="4"/><circle cx="191" cy="96" r="4"/><circle cx="324" cy="114" r="4"/></g>
<text x="238" y="59" font-weight="700">Témoin</text><text x="239" y="133" font-weight="700">Échantillon</text>
<g text-anchor="middle"><text x="58" y="198">0</text><text x="191" y="198">5</text><text x="324" y="198">10</text><text x="191" y="221">Temps (min)</text></g>
<text x="180" y="244" text-anchor="middle" font-weight="700">Données fictives, masse : 2 g</text></g>'''
    return fig(svg("Quantités fictives de dioxygène : échantillon et témoin",body,256),
        "Les courbes indiquent le volume d’O₂ restant, non le volume consommé. Les valeurs sont données dans le tableau pour un calcul exact.")

def carbone():
    body = '''
<g fill="#203650" text-anchor="middle" font-size="13">
<text x="180" y="21" font-size="15" font-weight="800">Suivre les six carbones</text>
<rect x="104" y="34" width="152" height="43" rx="8" fill="#dbeafe" stroke="#42678c"/>
<text x="180" y="51" font-weight="700">Glucose</text>
<g fill="#294a64"><circle cx="130" cy="64" r="5"/><circle cx="150" cy="64" r="5"/><circle cx="170" cy="64" r="5"/><circle cx="190" cy="64" r="5"/><circle cx="210" cy="64" r="5"/><circle cx="230" cy="64" r="5"/></g>
<path d="M180 78V94H92V112M180 94H268V112" fill="none" stroke="#45566e" stroke-width="2"/>
<rect x="12" y="112" width="160" height="107" rx="7" fill="#dcfce7" stroke="#468369"/>
<rect x="188" y="112" width="160" height="107" rx="7" fill="#ffedd5" stroke="#96633c"/>
<text x="92" y="132" font-weight="700">Voie lactique</text><text x="268" y="132" font-weight="700">Voie alcoolique</text>
<text x="92" y="153">2 lactates (3 C)</text><text x="268" y="153">2 éthanols (2 C)</text>
<g fill="#294a64"><circle cx="41" cy="169" r="5"/><circle cx="56" cy="169" r="5"/><circle cx="71" cy="169" r="5"/><circle cx="113" cy="169" r="5"/><circle cx="128" cy="169" r="5"/><circle cx="143" cy="169" r="5"/><circle cx="223" cy="169" r="5"/><circle cx="238" cy="169" r="5"/><circle cx="298" cy="169" r="5"/><circle cx="313" cy="169" r="5"/></g>
<text x="92" y="197">6 C dans les lactates</text><text x="268" y="191">2 CO₂ (1 C)</text>
<g fill="#b45309"><circle cx="252" cy="204" r="5"/><circle cx="284" cy="204" r="5"/></g>
<text x="180" y="242" font-weight="700">Bilan de carbone : 6 = 6</text>
<text x="180" y="260" font-size="11.5">Un point représente un atome de carbone.</text>
</g>'''
    return fig(svg("Répartition des carbones de glucose dans les deux bilans de fermentation",body,270),
        "Schéma de comptabilité des atomes de carbone, sans représentation de la structure moléculaire. Les deux voies usuelles fournissent deux ATP nets par glucose via la glycolyse.")

def enrichir(c):
    if c["slug"] == "respiration":
        # Deux courbes figurent maintenant dans la fiche : nommer la première.
        q, a = c["exercices"][3]
        assert q.startswith("Dans le graphique fictif,")
        c["exercices"][3] = (q.replace("Dans le graphique fictif,", "Dans la première courbe (rubrique Mise en évidence sur documents),"), a)
        # Délimiter les anciennes formules, pour que la ponctuation reste du texte.
        c["exemples"][0] = ("Intensité et quotient", r"Un échantillon de 4 g consomme 24 mL O₂ et rejette 18 mL CO₂ en 12 min. On calcule \(IR=24/(4\times12)=0{,}50\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\). Puis \(QR=18/24=0{,}75\).")
        c["exemples"][1] = ("Comparaison sur données fictives", r"Deux échantillons de 2 g consomment respectivement 8 et 12 mL d’O₂ en 10 min. On obtient \(IR_A=8/(2\times10)=0{,}4\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\) et \(IR_B=12/(2\times10)=0{,}6\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\). Le second a une intensité plus forte dans les conditions du document.")
        c["retenir"].append("<strong>Interpréter une mesure :</strong> tenir compte du témoin, de la durée du relevé et de la masse avant de comparer des intensités respiratoires.")
        c["sections"].extend([
            ("Lire un dossier d’échanges gazeux",p("Les deux courbes fictives partent du même volume de dioxygène. Le témoin varie légèrement : le dossier pose l’hypothèse d’une dérive additive identique pour les deux relevés. Soustraire cette variation à la diminution observée pour estimer la consommation nette imputable à l’échantillon.")+
             intensite()+T(["Temps (min)","O₂ échantillon (mL)","O₂ témoin (mL)"],[["0","40","40"],["5","28","38"],["10","22","36"]])+
             p(r"De 0 à 5 minutes : \((40-28)-(40-38)=10\ \mathrm{mL}\). De 5 à 10 minutes : \((28-22)-(38-36)=4\ \mathrm{mL}\). L’intensité massique nette vaut respectivement \(10/(2\times5)=1\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\) et \(4/(2\times5)=0{,}4\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\). L’activité respiratoire nette estimée diminue.")),
            ("Distinguer constat et explication",p("La pente plus faible sur le deuxième intervalle indique une consommation nette plus faible dans ce modèle. Le document seul n’explique pas la cause : disponibilité des substrats ou de l’oxygène, changement d’activité des cellules ou autre facteur. Le quotient respiratoire ne peut pas être tiré de ces seules données : il faut également connaître le CO₂ rejeté, dans les mêmes conditions."))])
        c["exercices"].extend([
            ("À partir du tableau « Lire un dossier d’échanges gazeux » (échantillon de 2 g et témoin), calculer le volume net de dioxygène consommé entre 0 et 10 min, puis l’intensité respiratoire massique moyenne. Est-elle égale à la somme des deux intensités ?",r"Consommation nette : \((40-22)-(40-36)=14\ \mathrm{mL}\). Pour 2 g et 10 min, \(IR=14/(2\times10)=0{,}7\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\). C’est la moyenne des deux intensités (intervalles égaux), pas leur somme."),
            ("Dans un nouveau dossier fictif, 3 g de cellules consomment 15 mL de O₂ en 10 min après correction du témoin. Le CO₂ net rejeté vaut 12 mL dans les mêmes conditions. Calculer IR et QR, puis expliquer pourquoi le QR ne prouve pas l’utilisation d’un seul nutriment.",r"\(IR=15/(3\times10)=0{,}50\ \mathrm{mL\cdot g^{-1}\cdot min^{-1}}\). \(QR=12/15=0{,}80\), sans unité. Plusieurs mélanges de substrats peuvent donner un quotient voisin ; il ne suffit pas à identifier le nutriment."), 
            ("Un dossier indique seulement une diminution de la quantité d’O₂ pendant 10 minutes, sans témoin ni mesure du CO₂. Peut-on calculer l’intensité nette imputable à la respiration et le quotient respiratoire ?", "On peut calculer un débit apparent si les volumes sont chiffrés. Sans témoin ou confirmation de l’absence de dérive, la consommation nette imputable aux cellules n’est pas établie. Sans CO₂ rejeté, le <strong>QR ne peut pas être calculé</strong>.")])
        c["source"]+=' Repères scientifiques : <a href="https://openstax.org/books/biology-2e/pages/7-chapter-summary">OpenStax Biology 2e, chapitre 7</a>. Dossier et courbes fictifs.'
    elif c["slug"] == "fermentation":
        c["retenir"].append("<strong>Conservation du carbone :</strong> le glucose n’est pas totalement oxydé dans les deux fermentations usuelles ; des atomes de carbone restent dans les produits organiques.")
        c["sections"].extend([
            ("Suivre le carbone dans les bilans",p("Une molécule de glucose contient six atomes de carbone. Dans la voie lactique usuelle, ils sont tous retrouvés dans les deux lactates (trois carbones chacun). Dans la voie alcoolique usuelle, quatre se retrouvent dans les deux éthanols et deux dans les deux molécules de CO₂. Le bilan ne crée ni ne détruit les atomes.")+carbone()+p("Dans les deux cas, la régénération du NAD⁺ permet à la glycolyse de continuer. Les deux ATP nets proviennent de celle-ci ; la transformation des produits de la glycolyse régénère le NAD⁺, sans ajouter d’ATP dans ces voies usuelles.")),
            ("Exploiter les indices d’un document",T(["Dossier fictif","CO₂ net","Produit organique détecté","Interprétation compatible"],[["A","Détecté","Éthanol","Voie alcoolique"],["B","Non détecté","Lactate","Voie lactique"],["C","Détecté","Non renseigné","Indices insuffisants"]])+p("La seule émission de CO₂ ne permet pas de reconnaître le phénomène : la respiration aérobie en produit également. On croise les informations sur les produits et les échanges gazeux. Une absence de détection est une limite de mesure, pas une preuve absolue d’absence. Les données sont fictives et ne constituent pas une activité de culture."))])
        c["exercices"].extend([
            ("Dans les deux bilans usuels représentés, suivre les six carbones d’une molécule de glucose. Combien restent dans les produits organiques en fermentation alcoolique et lactique ?", "Alcoolique : deux éthanols de 2 carbones, soit <strong>4 carbones organiques</strong>, et deux CO₂ de 1 carbone. Lactique : deux lactates de 3 carbones, soit <strong>6 carbones organiques</strong>. Dans chaque voie, le total reste six."),
            ("Un document fictif indique uniquement que du CO₂ est détecté. Un élève affirme : « c’est nécessairement une fermentation alcoolique ». Corriger son raisonnement et citer deux indices complémentaires.", "La présence de CO₂ est compatible avec la fermentation alcoolique, mais aussi avec la respiration aérobie. Il faut par exemple disposer de données sur le <strong>produit organique</strong> (éthanol) et sur la consommation de dioxygène ; aucun indice isolé ne démontre à lui seul la voie."),
            ("Un bilan schématique attribue les deux ATP nets à la conversion du pyruvate en lactate. Corriger l’erreur et préciser le rôle de cette conversion.", "Les deux ATP nets sont formés lors de la <strong>glycolyse</strong>. La conversion du pyruvate en lactate participe à la régénération du NAD⁺, nécessaire à la poursuite de la glycolyse, sans ATP supplémentaire dans cette voie usuelle.")])
        c["source"]+=' Repères scientifiques : <a href="https://openstax.org/books/biology-2e/pages/7-2-glycolysis">OpenStax Biology 2e, glycolyse</a> et <a href="https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen">métabolisme sans dioxygène</a>. Schéma et dossiers fictifs.'
    else:
        return
    assert len(c["exercices"]) == 10, (c["slug"],len(c["exercices"]))
