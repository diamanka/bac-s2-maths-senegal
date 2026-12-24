# -*- coding: utf-8 -*-
# Première S1 et S2 : chimie. Même contenu pour les deux séries (programme commun S1/S2).
# Fiches rédigées par nous, en nos mots. Équations et calculs vérifiés à la main.
from .modele import hl, dt
from .premiere_physique import SRC

def mkc(num, titre, ico, c1, c2, **kw):
    d = dict(slug=kw.pop("slug"), titre="Chimie · " + titre, ico=ico, c1=c1, c2=c2,
             niveau="Première", sous=f"Fiche leçon · Première · Physique-chimie · Chimie {num}", source=SRC)
    d.update(kw)
    return d

C1 = mkc(1, "Généralités sur la chimie organique", "🧪", "#117a65", "#a3e4d7", slug="chimie-organique-generalites",
    retenir=[
        f"La chimie organique étudie les composés du {hl('carbone')} ; le carbone forme 4 liaisons, l’hydrogène 1, l’oxygène 2, l’azote 3.",
        f"Une formule {hl('brute')} donne le nombre d’atomes (C₄H₁₀) ; une formule {hl('semi-développée')} montre les enchaînements.",
        f"Des {hl('isomères')} ont la même formule brute mais des enchaînements différents (butane et méthylpropane : C₄H₁₀).",
    ],
    formules=[
        [dt("Formule brute"), hl("C₄H₁₀")],
        [dt("Liaisons du carbone"), hl("4 liaisons")],
        [dt("Masse molaire"), hl("M = Σ (nombre d’atomes × masse molaire atomique)")],
    ],
    vocab=["<b>Isomères</b> : même formule brute, formules développées différentes.", "<b>Groupe fonctionnel</b> : atome ou groupe d’atomes qui donne ses propriétés à la molécule.", "<b>Chaîne carbonée</b> : enchaînement d’atomes de carbone."],
    sections=[
        ("Représenter une molécule", "<p>La formule développée montre toutes les liaisons. La semi-développée les regroupe. Les formules peuvent aussi être simplifiées en topologique (traits pour les liaisons C–C).</p>"),
        ("Isomérie", "<p>Deux molécules isomères ont des propriétés physiques et chimiques différentes. Il faut comparer les enchaînements des atomes, pas seulement la formule brute.</p>"),
    ],
    exemples=[("Exemple résolu 1 : masse molaire du propane", "<p>Propane C₃H₈ : M = 3 × 12 + 8 × 1 = <b>44 g/mol</b>.</p>")],
    methode=["Compter les atomes de la formule brute.", "Trouver les liaisons à partir de la valence (C : 4, H : 1, O : 2).", "Comparer les enchaînements pour repérer les isomères."],
    pieges=["Oublier une liaison C–H dans la formule développée.", "Croire que deux formules brutes identiques donnent la même molécule."],
    exercices=[
        ("Combien de liaisons porte un atome de carbone dans une molécule saturée ?", "Quatre liaisons (simples, si la molécule est saturée)."),
        ("Quelle est la masse molaire de l’éthanol C₂H₆O ?", "M = 2 × 12 + 6 × 1 + 16 = <b>46 g/mol</b>."),
    ])

C2 = mkc(2, "Les alcanes", "🛢️", "#117a65", "#a3e4d7", slug="alcanes",
    retenir=[
        f"Les alcanes ont pour formule générale {hl('CₙH₂ₙ₊₂')}, uniquement des liaisons simples.",
        "Noms : méthane (CH₄), éthane (C₂H₆), propane (C₃H₈), butane (C₄H₁₀).",
        f"Combustion complète : {hl('CH₄ + 2 O₂ → CO₂ + 2 H₂O')}.",
    ],
    formules=[
        [dt("Formule générale"), hl("CₙH₂ₙ₊₂")],
        [dt("Combustion complète du méthane"), hl("CH₄ + 2 O₂ → CO₂ + 2 H₂O")],
        [dt("Substitution (lumière)"), hl("CH₄ + Cl₂ → CH₃Cl + HCl")],
    ],
    vocab=["<b>Alcane</b> : hydrocarbure saturé.", "<b>Substitution</b> : un atome d’hydrogène est remplacé par un halogène.", "<b>Combustion</b> : réaction avec le dioxygène qui produit CO₂ et H₂O."],
    sections=[
        ("Nomenclature et formules", "<p>Le nom dépend du nombre d’atomes de carbone de la chaîne la plus longue. Les alcanes ne réagissent que difficilement, sauf par combustion et substitution.</p>"),
        ("Réactions caractéristiques", "<p>La combustion complète donne CO₂ et H₂O. La combustion incomplète produit aussi du carbone ou du CO.</p>"),
    ],
    exemples=[("Exemple résolu 1 : combustion du propane", "<p>C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. Vérification : 3 C et 8 H à gauche comme à droite ; 10 O à gauche (5 × 2), 6 + 4 = 10 à droite.</p>")],
    methode=["Compter les atomes C et H de chaque côté.", "Équilibrer le carbone, puis l’hydrogène, puis l’oxygène.", "Vérifier le bilan atome par atome."],
    pieges=["Équilibrer l’oxygène en premier.", "Oublier que la substitution demande de la lumière."],
    exercices=[
        ("Quelle est la formule brute d’un alcane à 5 atomes de carbone ?", "C₅H₁₂ (formule CₙH₂ₙ₊₂ avec n = 5)."),
        ("Équilibrer : C₂H₆ + O₂ → CO₂ + H₂O.", "2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O."),
    ])

C3 = mkc(3, "Les chaînes carbonées insaturées : alcènes et alcynes", "🧴", "#117a65", "#a3e4d7", slug="alcenes-alcynes",
    retenir=[
        f"Alcènes : une double liaison C=C, formule {hl('CₙH₂ₙ')} ; alcynes : une triple liaison C≡C, formule {hl('CₙH₂ₙ₋₂')}.",
        f"Addition du dibrome sur l’éthylène : {hl('CH₂=CH₂ + Br₂ → CH₂Br–CH₂Br')}.",
        "Règle de Markovnikov : l’hydrogène se fixe sur le carbone le plus hydrogéné.",
    ],
    formules=[
        [dt("Alcène"), hl("CₙH₂ₙ")],
        [dt("Alcyne"), hl("CₙH₂ₙ₋₂")],
        [dt("Addition"), hl("CH₂=CH₂ + H₂O → CH₃–CH₂OH")],
    ],
    vocab=["<b>Insaturé</b> : présence d’une double ou triple liaison.", "<b>Addition</b> : deux molécules se fixent sur la double liaison.", "<b>Markovnikov</b> : règle de régiosélectivité des additions."],
    sections=[
        ("Structure", "<p>La double liaison est formée d’une liaison σ et d’une liaison π. La liaison π est plus réactive et explique les additions.</p>"),
        ("Additions", "<p>Le dibrome, le dihydrogène et l’eau s’additionnent sur la double liaison. Le produit est saturé.</p>"),
    ],
    exemples=[("Exemple résolu 1 : addition de l’eau sur l’éthylène", "<p>CH₂=CH₂ + H₂O → CH₃–CH₂OH (éthanol). Un seul produit possible ici, car les deux carbones portent autant d’hydrogène.</p>")],
    methode=["Repérer la double ou triple liaison.", "Écrire la molécule ajoutée sur chaque carbone.", "Appliquer Markovnikov si le produit n’est pas symétrique."],
    pieges=["Confondre formule générale de l’alcène et de l’alcane.", "Oublier que l’addition transforme la double liaison en liaison simple."],
    exercices=[
        ("Quelle est la formule brute d’un alcène à 4 carbones ?", "C₄H₈."),
        ("Quel est le produit de l’addition de H₂ sur l’éthylène ?", "CH₂=CH₂ + H₂ → CH₃–CH₃ (éthane)."),
    ])

C4 = mkc(4, "Le benzène", "⬡", "#117a65", "#a3e4d7", slug="benzene",
    retenir=[
        f"Le benzène a pour formule {hl('C₆H₆')} : un cycle de 6 carbones, avec trois doubles liaisons alternées (formule de Kékulé).",
        "Le benzène est un composé aromatique : il réagit surtout par substitution, pas par addition.",
        f"Exemple de substitution : {hl('C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O')} (nitration).",
    ],
    formules=[
        [dt("Formule brute"), hl("C₆H₆")],
        [dt("Nitration"), hl("C₆H₆ + HNO₃ → C₆H₅–NO₂ + H₂O")],
        [dt("Masse molaire"), hl("M = 78 g/mol")],
    ],
    vocab=["<b>Aromatique</b> : cycle conjugué et stable.", "<b>Substitution</b> : un hydrogène du cycle est remplacé.", "<b>Nitration</b> : introduction du groupe nitro –NO₂."],
    sections=[
        ("Structure", "<p>Les six carbones sont dans un même plan. La stabilité du cycle explique la faible réactivité par addition.</p>"),
        ("Réactions", "<p>La substitution garde le cycle, contrairement à l’addition. C’est la réaction typique du benzène.</p>"),
    ],
    exemples=[("Exemple résolu 1 : masse molaire", "<p>M(C₆H₆) = 6 × 12 + 6 × 1 = <b>78 g/mol</b>.</p>")],
    methode=["Écrire la formule brute.", "Identifier le type de réaction (substitution pour un cycle aromatique).", "Équilibrer l’équation."],
    pieges=["Écrire des doubles liaisons non alternées.", "Croire que le benzène s’additionne facilement comme un alcène."],
    exercices=[
        ("Quelle est la masse de 0,5 mol de benzène ?", "m = 0,5 × 78 = <b>39 g</b>."),
        ("Le benzène réagit-il par addition ou substitution avec le dibrome sous catalyse ?", "Par <b>substitution</b> : un atome d’hydrogène est remplacé par un brome."),
    ])

C5 = mkc(5, "Les composés oxygénés", "🍷", "#117a65", "#a3e4d7", slug="composes-oxygenes",
    retenir=[
        f"Alcool : groupe {hl('–OH')} sur un carbone saturé. Primaire, secondaire ou tertiaire selon le nombre de carbones liés au carbone porteur.",
        f"Aldéhyde : groupe {hl('–CHO')} en bout de chaîne ; cétone : groupe {hl('C=O')} au milieu de la chaîne.",
        f"Acide carboxylique : groupe {hl('–COOH')}.",
    ],
    formules=[
        [dt("Éthanol"), hl("CH₃–CH₂–OH")],
        [dt("Éthanal (aldéhyde)"), hl("CH₃–CHO")],
        [dt("Acide éthanoïque"), hl("CH₃–COOH")],
    ],
    vocab=["<b>Groupe caractéristique</b> : partie de la molécule qui donne sa famille.", "<b>Alcool primaire</b> : le carbone porteur de –OH est lié à un seul autre carbone.", "<b>Oxydation</b> : un alcool primaire donne un aldéhyde puis un acide."],
    sections=[
        ("Familles et classification", "<p>Le groupe caractéristique définit la famille. Pour un alcool, le degré (primaire, secondaire, tertiaire) dépend du nombre de carbones liés au carbone portant –OH.</p>"),
        ("Oxydation ménagée", "<p>Un alcool primaire s’oxyde en aldéhyde puis en acide. Un alcool secondaire s’oxyde en cétone. Un alcool tertiaire ne s’oxyde pas facilement.</p>"),
    ],
    exemples=[("Exemple résolu 1 : classer un alcool", "<p>CH₃–CH(OH)–CH₃ : le carbone porteur de –OH est lié à deux carbones, c’est un <b>alcool secondaire</b>. Son oxydation donne la propanone (cétone).</p>")],
    methode=["Repérer le groupe caractéristique.", "Compter les carbones liés au carbone porteur du groupe.", "Déduire la famille et le produit d’oxydation."],
    pieges=["Confondre aldéhyde (–CHO, en bout) et cétone (C=O, au milieu).", "Oublier le degré de l’alcool avant de prévoir l’oxydation."],
    exercices=[
        ("Quelle est la famille de CH₃–CHO ?", "<b>Aldéhyde</b> (groupe –CHO en bout de chaîne)."),
        ("Quel produit obtient-on par oxydation ménagée du propan-1-ol (alcool primaire) ?", "Le propanal (aldéhyde), puis l’acide propanoïque avec une oxydation plus forte."),
    ])

C6 = mkc(6, "Notion de couple oxydant – réducteur", "⚗️", "#1d8348", "#abebc6", slug="couple-oxydant-reducteur",
    retenir=[
        f"Un oxydant capte des électrons ; un réducteur en cède. Demi-équation : {hl('Ox + n e⁻ = Red')}.",
        f"Exemple : {hl('Cu²⁺ + 2 e⁻ = Cu')} ; {hl('Zn = Zn²⁺ + 2 e⁻')}.",
        "Une réaction d’oxydoréduction associe deux couples : un oxydant de l’un réagit avec le réducteur de l’autre.",
    ],
    formules=[
        [dt("Demi-équation"), hl("Ox + n e⁻ = Red")],
        [dt("Couple cuivre"), hl("Cu²⁺ / Cu")],
        [dt("Couple zinc"), hl("Zn²⁺ / Zn")],
    ],
    vocab=["<b>Oxydation</b> : perte d’électrons.", "<b>Réduction</b> : gain d’électrons.", "<b>Couple oxydant-réducteur</b> : deux espèces liées par une demi-équation."],
    sections=[
        ("Demi-équations", "<p>Une demi-équation traduit le gain ou la perte d’électrons d’une seule espèce. Le nombre d’électrons doit être indiqué explicitement.</p>"),
        ("Couples de référence", "<p>Chaque couple a un pouvoir oxydant qui permet de le comparer aux autres. Un métal est réducteur ; son ion est oxydant.</p>"),
    ],
    exemples=[("Exemple résolu 1 : réaction du zinc et du cuivre II", "<p>Zn + Cu²⁺ → Zn²⁺ + Cu. On additionne Zn = Zn²⁺ + 2e⁻ et Cu²⁺ + 2e⁻ = Cu : les électrons se compensent.</p>")],
    methode=["Écrire chaque demi-équation avec ses électrons.", "Égaliser le nombre d’électrons.", "Additionner en supprimant les électrons."],
    pieges=["Oublier les électrons dans les demi-équations.", "Écrire la réduction du côté de l’oxydation."],
    exercices=[
        ("Quelle est la demi-équation du couple Fe³⁺ / Fe²⁺ ?", "Fe³⁺ + e⁻ = Fe²⁺ (oxydant Fe³⁺, réducteur Fe²⁺)."),
        ("Écrire la demi-équation du couple Ag⁺ / Ag.", "Ag⁺ + e⁻ = Ag."),
    ])

C7 = mkc(7, "Classification qualitative des couples oxydant-réducteur ion métallique/métal", "🥄", "#1d8348", "#abebc6", slug="classification-qualitative-oxydoreduction",
    retenir=[
        "Un métal plongé dans une solution de sel d’un autre métal peut réduire cet ion : le métal le plus réducteur donne ses électrons.",
        f"Exemple : {hl('Zn + Cu²⁺ → Zn²⁺ + Cu')} (spontané) ; {hl('Cu + Zn²⁺ ↛')} (pas de réaction).",
        "On classe les couples ion/métal selon leur pouvoir oxydant : le plus oxydant est l’ion qui réagit avec le plus de métaux.",
    ],
    formules=[
        [dt("Réaction spontanée"), hl("Zn + Cu²⁺ → Zn²⁺ + Cu")],
        [dt("Classement"), "Oxydant le plus fort en haut, réducteur le plus fort en bas"],
    ],
    vocab=["<b>Pouvoir oxydant</b> : capacité à capter des électrons.", "<b>Pouvoir réducteur</b> : capacité à en céder.", "<b>Réaction spontanée</b> : réaction qui se produit sans apport d’énergie."],
    sections=[
        ("Expériences", "<p>On plonge une lame de métal dans une solution d’un autre ion et on observe s’il se forme un dépôt. Le dépôt apparaît seulement si la réaction est spontanée.</p>"),
        ("Classement", "<p>Les expériences permettent de classer les couples. Un métal réagit avec les ions de couples qui sont moins oxydants que lui.</p>"),
    ],
    exemples=[("Exemple résolu 1 : prévoir une réaction", "<p>Le cuivre se dépose-t-il sur une lame de zinc plongée dans Cu²⁺ ? Oui : Zn réduit Cu²⁺ (Zn est plus réducteur). L’inverse (Cu avec Zn²⁺) ne se produit pas.</p>")],
    methode=["Repérer le métal réducteur et l’ion oxydant.", "Comparer leurs positions dans le classement.", "Conclure sur la spontanéité."],
    pieges=["Oublier que la réaction se fait dans un sens unique.", "Confondre métal qui se dissout et métal qui se dépose."],
    exercices=[
        ("Une lame d’argent est plongée dans une solution de sulfate de cuivre II. Se passe-t-il quelque chose ?", "Non : Ag est moins réducteur que Cu ; la réaction Ag + Cu²⁺ ne se produit pas."),
        ("Une lame de fer dans une solution de Cu²⁺ : que se passe-t-il ?", "Fe réduit Cu²⁺ : du cuivre se dépose, le fer passe en Fe²⁺."),
    ])

C8 = mkc(8, "Classification quantitative des couples oxydant-réducteur", "📊", "#1d8348", "#abebc6", slug="classification-quantitative-oxydoreduction",
    retenir=[
        f"Chaque couple est caractérisé par son potentiel standard {hl('E°')} (en volts) : plus E° est grand, plus l’oxydant est fort.",
        f"Une réaction est spontanée si l’oxydant du couple de potentiel le plus élevé réagit avec le réducteur du couple de potentiel le plus bas.",
        f"Force électromotrice d’une pile : {hl('f.é.m. = E°(cathode) − E°(anode)')}.",
    ],
    formules=[
        [dt("Potentiels"), "E°(Cu²⁺/Cu) = +0,34 V ; E°(Zn²⁺/Zn) = −0,76 V"],
        [dt("f.é.m. de la pile Daniell"), hl("E = 0,34 − (−0,76) = 1,10 V")],
    ],
    vocab=["<b>Potentiel standard</b> E° : potentiel d’un couple dans les conditions standard.", "<b>Pile</b> : dispositif qui convertit une réaction spontanée en courant.", "<b>Cathode / anode</b> : siège de la réduction / de l’oxydation."],
    sections=[
        ("Échelle des potentiels", "<p>Les couples sont rangés par potentiel croissant. Le couple de potentiel le plus élevé porte l’oxydant le plus fort.</p>"),
        ("Pile électrochimique", "<p>Dans une pile, la réaction spontanée se déroule en deux demi-piles reliées : l’électricité est produite par le transfert d’électrons.</p>"),
    ],
    exemples=[("Exemple résolu 1 : pile cuivre-zinc", "<p>E° est plus grand pour Cu²⁺/Cu (+0,34 V) : c’est la cathode (réduction). Zn est l’anode. f.é.m. = 0,34 − (−0,76) = <b>1,10 V</b>.</p>")],
    methode=["Repérer les deux couples et leurs potentiels.", "Attribuer la cathode (E° le plus grand) et l’anode.", "Calculer la f.é.m. par différence."],
    pieges=["Inverser cathode et anode.", "Oublier le signe moins devant un potentiel négatif."],
    exercices=[
        ("Avec E°(Ag⁺/Ag) = +0,80 V et E°(Cu²⁺/Cu) = +0,34 V, quelle f.é.m. obtient une pile argent-cuivre ?", "f.é.m. = 0,80 − 0,34 = <b>0,46 V</b>."),
        ("Le fer réduit-il Cu²⁺ spontanément ? (E°(Fe²⁺/Fe) = −0,44 V)", "Oui : E°(Cu²⁺/Cu) = +0,34 V est plus grand que −0,44 V, donc la réaction est spontanée."),
    ])

C9 = mkc(9, "Généralisation de l’oxydoréduction en solution aqueuse", "💧", "#1d8348", "#abebc6", slug="oxydoreduction-solution-aqueuse",
    retenir=[
        f"En solution aqueuse, les électrons ne restent pas libres : on équilibre la réaction avec des ions {hl('H⁺')} et des molécules {hl('H₂O')}.",
        f"Exemple : {hl('MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O')}.",
        "Il faut vérifier trois conservations : les atomes, la charge électrique et le nombre d’électrons échangés.",
    ],
    formules=[
        [dt("Demi-équation en milieu acide"), hl("MnO₄⁻ + 8 H⁺ + 5 e⁻ = Mn²⁺ + 4 H₂O")],
        [dt("Demi-équation du fer"), hl("Fe²⁺ = Fe³⁺ + e⁻")],
    ],
    vocab=["<b>Milieu acide</b> : solution contenant des ions H⁺.", "<b>Équilibrage</b> : ajuster les coefficients pour conserver les atomes et les charges.", "<b>Ion permanganate</b> : MnO₄⁻, oxydant puissant."],
    sections=[
        ("Équilibrer une demi-équation", "<p>D’abord les atomes autres que O et H, puis O avec H₂O, puis H avec H⁺, puis la charge avec les électrons.</p>"),
        ("Bilan de la réaction", "<p>On additionne les demi-équations en éliminant les électrons. Le nombre d’électrons cédés doit être égal au nombre d’électrons captés.</p>"),
    ],
    exemples=[("Exemple résolu 1 : permanganate et fer II", "<p>Oxydant : MnO₄⁻ + 8 H⁺ + 5 e⁻ = Mn²⁺ + 4 H₂O. Réducteur : 5 × (Fe²⁺ = Fe³⁺ + e⁻). "
        "Bilan : MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O. Charges : −1 + 10 + 8 = 17 = 2 + 15 ✓.</p>")],
    methode=["Écrire les deux demi-équations.", "Équilibrer O, H, puis les charges avec les électrons.", "Multiplier pour égaliser les électrons, puis additionner."],
    pieges=["Oublier les H⁺ en milieu acide.", "Vérifier seulement les atomes sans vérifier les charges."],
    exercices=[
        ("Équilibrer Cr₂O₇²⁻ / Cr³⁺ en milieu acide : demi-équation de l’oxydant.", "Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ = 2 Cr³⁺ + 7 H₂O."),
        ("Quelle est la charge totale du produit Mn²⁺ + 5 Fe³⁺ ?", "2 + 15 = <b>+17</b>, égale à celle des réactifs."),
    ])

C10 = mkc(10, "Électrolyses, bilan quantitatif", "🔋", "#1d8348", "#abebc6", slug="electrolyses-bilan-quantitatif",
    retenir=[
        f"Une électrolyse force une réaction non spontanée grâce à un générateur. Quantité d’électricité : {hl('Q = I Δt')} (en coulombs).",
        f"Nombre d’électrons échangés : {hl('n(e⁻) = Q / F')}, avec F ≈ 96 500 C/mol.",
        f"Relation de Faraday : {hl('n(substance) = n(e⁻) / n')} où n est le nombre d’électrons de la demi-équation.",
    ],
    formules=[
        [dt("Quantité d’électricité"), hl("Q = I × t")],
        [dt("Électrons"), hl("n(e⁻) = Q / F")],
        [dt("Masse déposée"), hl("m = n × M")],
    ],
    vocab=["<b>Électrolyse</b> : décomposition forcée par un courant.", "<b>Faraday</b> F : charge d’une mole d’électrons, ≈ 96 500 C/mol.", "<b>Cathode</b> : électrode où se produit la réduction (dépôt)."],
    sections=[
        ("Principe", "<p>Le générateur force les électrons à circuler dans le sens inverse de la réaction spontanée. Le courant I et la durée t donnent la charge transférée.</p>"),
        ("Bilan quantitatif", "<p>La charge transférée permet de connaître la quantité d’électrons, donc de matière formée ou consommée.</p>"),
    ],
    exemples=[("Exemple résolu 1 : dépôt de cuivre", "<p>I = 2 A pendant 1 h : Q = 7200 C, n(e⁻) = 7200 / 96500 ≈ 0,0746 mol. Cu²⁺ + 2 e⁻ = Cu : n(Cu) = 0,0373 mol, "
        "soit <b>m ≈ 0,0373 × 63,5 ≈ 2,37 g</b> de cuivre déposé.</p>")],
    methode=["Convertir le temps en secondes.", "Calculer Q puis n(e⁻).", "Diviser par le nombre d’électrons de la demi-équation, puis calculer la masse."],
    pieges=["Oublier de convertir les heures en secondes.", "Diviser par 1 au lieu de 2 pour un couple qui échange deux électrons."],
    exercices=[
        ("Quelle charge traverse un circuit parcouru par 0,5 A pendant 10 min ?", "Q = 0,5 × 600 = <b>300 C</b>."),
        ("Combien de moles d’électrons correspondent à 9650 C ?", "n(e⁻) = 9650 / 96500 = <b>0,1 mol</b>."),
    ])

C11 = mkc(11, "Oxydoréduction par voie sèche", "🔥", "#1d8348", "#abebc6", slug="oxydoreduction-voie-seche",
    retenir=[
        f"Par voie sèche, la réaction se fait à l’état solide ou gazeux, souvent à haute température : {hl('2 Al + Fe₂O₃ → Al₂O₃ + 2 Fe')} (aluminothermie).",
        f"Métallurgie du fer au haut-fourneau : {hl('Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂')}.",
        "Le réducteur est l’espèce qui s’oxyde pendant la réaction ; l’oxydant est celui qui se réduit.",
    ],
    formules=[
        [dt("Aluminothermie"), hl("2 Al + Fe₂O₃ → Al₂O₃ + 2 Fe")],
        [dt("Haut-fourneau"), hl("Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂")],
    ],
    vocab=["<b>Voie sèche</b> : réaction sans solvant.", "<b>Aluminothermie</b> : réduction d’un oxyde par l’aluminium.", "<b>Nombre d’oxydation</b> : indicateur du degré d’oxydation de chaque atome."],
    sections=[
        ("Réactions à haute température", "<p>Les réactions par voie sèche servent à produire des métaux à partir de leurs minerais. La chaleur accélère la réaction entre solides ou gaz.</p>"),
        ("Identifier oxydant et réducteur", "<p>Dans Fe₂O₃ + 3 CO, le fer passe de +III à 0 : il est réduit. Le carbone passe de +II à +IV : il est oxydé.</p>"),
    ],
    exemples=[("Exemple résolu 1 : nombres d’oxydation", "<p>Dans Fe₂O₃ : O = −II, donc 2 × (Fe) = +6, soit Fe = +III. Dans Fe : Fe = 0. Le fer gagne 3 électrons : il est réduit.</p>")],
    methode=["Calculer les nombres d’oxydation avant et après.", "Repérer ce qui augmente (oxydé) et ce qui diminue (réduit).", "Équilibrer l’équation."],
    pieges=["Confondre l’oxydant (qui se réduit) et le réducteur.", "Oublier le nombre d’atomes de fer dans Fe₂O₃."],
    exercices=[
        ("Quel est le nombre d’oxydation du soufre dans SO₂ ? (O = −II)", "S + 2 × (−II) = 0, donc S = <b>+IV</b>."),
        ("Dans 2 Al + Fe₂O₃ → Al₂O₃ + 2 Fe, quel élément est oxydé ?", "<b>L’aluminium</b> : il passe de 0 à +III."),
    ])

C12 = mkc(12, "Thèmes : phosphates, engrais, matières plastiques", "🌱", "#1d8348", "#abebc6", slug="phosphates-engrais-plastiques",
    retenir=[
        f"Les phosphates, comme le phosphate de calcium {hl('Ca₃(PO₄)₂')}, sont la source de phosphore des engrais.",
        "Un engrais NPK contient de l’azote (N), du phosphore (P) et du potassium (K) ; sa composition est donnée en pourcentage.",
        f"Une matière plastique est un polymère : {hl('n CH₂=CH₂ → (–CH₂–CH₂–)ₙ')} (polyéthylène).",
    ],
    formules=[
        [dt("Polyéthylène"), hl("n CH₂=CH₂ → (–CH₂–CH₂–)ₙ")],
        [dt("Masse molaire d’un motif"), hl("M(CH₂=CH₂) = 28 g/mol")],
    ],
    vocab=["<b>Polymère</b> : longue chaîne formée par la répétition d’un motif.", "<b>Monomère</b> : petite molécule qui sert de motif.", "<b>Engrais NPK</b> : engrais contenant azote, phosphore et potassium."],
    sections=[
        ("Phosphates et engrais", "<p>Les phosphates naturels sont traités pour donner des engrais plus solubles. Leur rôle est d’apporter le phosphore nécessaire aux plantes.</p>"),
        ("Polymérisation", "<p>La polymérisation assemble des milliers de monomères en une chaîne. Le polyéthylène est un plastique très répandu.</p>"),
    ],
    exemples=[("Exemple résolu 1 : masse d’un motif", "<p>Pour l’éthylène C₂H₄ : M = 2 × 12 + 4 = <b>28 g/mol</b>. Un polymère de 1000 motifs a une masse molaire d’environ 28 000 g/mol.</p>")],
    methode=["Identifier le monomère et son motif.", "Écrire la réaction de polymérisation avec n.", "Calculer la masse molaire à partir des motifs."],
    pieges=["Oublier le n devant le monomère.", "Confondre monomère et polymère."],
    exercices=[
        ("Quelle est la masse molaire de l’éthylène C₂H₄ ?", "<b>28 g/mol</b>."),
        ("Quel est l’élément apporté par le superphosphate ?", "Le <b>phosphore</b> (P), sous forme de phosphate soluble."),
    ])

CHIMIE = [C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12]

# ---- Enrichissement référencé IGEN 2008 (Première S1 et S2) ----
from .modele import fig
_URL_CH = "https://joobpc.yolasite.com/resources/PROGRAMME_DE_SC_PHY/Progr%201%C3%A8re%20S.pdf"
def _chsvg(label,body,h=205):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" role="img" aria-label="{label}"><rect width="360" height="{h}" rx="8" fill="#ffffff"/><g fill="#203044" font-family="Arial,sans-serif" font-size="12">{body}</g></svg>'
def _chadd(c,n,pg,h,sections=(),reperes=(),retenir=(),exercices=(),exemples=(),methode=(),pieges=()):
    c["source"]=f'Fiche non officielle, exercices originaux et données fictives. <a href="{_URL_CH}#page={pg[0]-99}">Programme national de sciences physiques, IGEN, août 2008, pp. {pg[0]}–{pg[1]}</a> (Première S1 et S2). Les transformations chimiques sont étudiées comme bilans ou résultats fournis, non comme protocoles.'
    c["sous"]=f"Fiche leçon · Première S1 et S2 · Chimie {n} · {h} h"
    c["exo_anchor"]=True
    c["sections"]+=list(sections)
    c["formules"] += [[dt(a),hl(b)] for a,b in reperes]
    c["retenir"]+=list(retenir)
    c["exercices"]+=list(exercices)
    c["exemples"]+=list(exemples)
    c["methode"]+=list(methode)
    c["pieges"]+=list(pieges)

_iso=_chsvg("Isomères de chaîne de formule C4H10",
'<rect x="14" y="12" width="332" height="76" rx="8" fill="#e0f2fe"/><text x="26" y="34" font-weight="bold">Butane</text><text x="26" y="62" font-size="17">CH₃–CH₂–CH₂–CH₃</text><rect x="14" y="102" width="332" height="91" rx="8" fill="#dcfce7"/><text x="26" y="123" font-weight="bold">2-méthylpropane</text><text x="26" y="151" font-size="17">CH₃–CH(CH₃)–CH₃</text><text x="26" y="176">Même formule brute ; connectivité différente.</text>')
_chadd(C1,1,(120,121),3,
sections=[("Analyse qualitative et quantitative","<p>Une analyse qualitative identifie les éléments présents dans un composé ; l’analyse quantitative évalue leurs masses ou proportions. Pour un composé de masse molaire M, la fraction massique w(X) d’un élément X permet de calculer son indice n(X)=w(X)×M/M(X). Les indices obtenus doivent être des entiers compatibles avec la masse molaire (tenir compte des arrondis). La présence de carbone ne suffit pas toujours à classer un composé comme organique, par exemple CO₂ ou les carbonates.</p>"),
 ("Isomérie plane",fig(_iso,"Isomères de chaîne : les quatre carbones ne sont pas connectés de la même façon.")+"<p>L’isomérie de chaîne concerne l’enchaînement des carbones ; celle de position, l’emplacement d’une liaison ou d’un groupe ; celle de fonction, le groupe caractéristique. La géométrie spatiale est abordée dans les chapitres suivants.</p>")],
reperes=[("Fraction massique","w(X) = m(X)/m"),("Indice d’un élément","n(X) = w(X) M / M(X)")],
exercices=[("Un composé C,H,O contient 40 % C, 6,67 % H et 53,33 % O ; M=60 g/mol. Formule ?","Indices C=0,40×60/12=2 ; H≈4 ; O≈2. <b>C₂H₄O₂</b>."),
 ("Calculer le pourcentage massique de carbone dans CH₄.","12/16×100=<b>75 %</b>."),
 ("Écrire deux isomères de chaîne de C₄H₁₀.","<b>CH₃–CH₂–CH₂–CH₃</b> et <b>CH₃–CH(CH₃)–CH₃</b>."),
 ("M=46 g/mol, 52,17 % C, 13,04 % H, reste O. Formule brute ?","C≈2, H≈6, O≈1 ; <b>C₂H₆O</b>."),
 ("CH₃–CH₂OH et CH₃–O–CH₃ : nature de l’isomérie ?","Isomérie de <b>fonction</b> : alcool et éther, même formule C₂H₆O.")],
methode=["Utiliser fractions massiques et masse molaire ; vérifier la cohérence des indices entiers."],
pieges=["Confondre fraction massique et nombre d’atomes."])
C1["retenir"][0]="La chimie organique étudie principalement les composés carbonés ; dans les structures usuelles neutres, C forme quatre liaisons, H une, O deux, N souvent trois."
C1["sections"][1]=("Isomérie","<p>Deux isomères de constitution ont même formule brute mais connectivité différente ; leurs propriétés peuvent différer. Il faut comparer les enchaînements.</p>")

_newman=_chsvg("Conformations de l’éthane en projection de Newman",
'<text x="20" y="21" font-weight="bold">Éclipsée</text><text x="208" y="21" font-weight="bold">Décalée</text><circle cx="87" cy="93" r="32" fill="#fff" stroke="#64748b" stroke-width="2"/><circle cx="87" cy="93" r="4" fill="#172b42"/><g stroke="#b45309" stroke-width="5" stroke-linecap="round"><path d="M87 61 V33 M115 109 L141 124 M59 109 L33 124"/></g><g stroke="#1d4ed8" stroke-width="2.5"><path d="M87 93 V36 M87 93 L139 123 M87 93 L35 123"/></g><text x="80" y="27">H</text><text x="146" y="131">H</text><text x="18" y="131">H</text><circle cx="267" cy="93" r="32" fill="#fff" stroke="#64748b" stroke-width="2"/><circle cx="267" cy="93" r="4" fill="#172b42"/><g stroke="#b45309" stroke-width="3"><path d="M295 77 L321 62 M267 125 V155 M239 77 L213 62"/></g><g stroke="#1d4ed8" stroke-width="2.5"><path d="M267 93 V36 M267 93 L319 123 M267 93 L215 123"/></g><text x="260" y="27">H</text><text x="326" y="131">H</text><text x="199" y="131">H</text><text x="324" y="62">H</text><text x="259" y="168">H</text><text x="199" y="62">H</text><text x="18" y="189" fill="#1d4ed8">Bleu : C avant</text><text x="190" y="189" fill="#b45309">Orange : C arrière</text>')
C2["retenir"][0]="Les alcanes acycliques saturés suivent CₙH₂ₙ₊₂ ; les cycloalcanes monocycliques saturés suivent CₙH₂ₙ."
C2["formules"][0]=[dt("Alcane acyclique"),hl("CₙH₂ₙ₊₂")]
_chadd(C2,2,(121,123),4,
sections=[("Géométrie et conformations",fig(_newman,"Vue selon l’axe C–C de l’éthane : deux conformations d’une même molécule.")+"<p>Un carbone saturé à quatre liaisons simples est approximativement tétraédrique (terme scolaire « tétragonal », angle ≈109,5°). Une projection de Newman regarde selon la liaison C–C. Les conformations décalée et éclipsée peuvent s’interconvertir par rotation autour de la liaison simple sans briser de liaison.</p>"),
 ("Nomenclature des chaînes ramifiées et cycliques","<p>Choisir la plus longue chaîne, numéroter avec les plus petits indices, repérer méthyle, éthyle et autres substituants. CH₃–CH(CH₃)–CH₂–CH₃ correspond au 2-méthylbutane. Pour une chaîne cyclique saturée monocyclique, le nom commence par cyclo-. Les formules générales supposent l’absence d’autres insaturations.</p>")],
reperes=[("Cycloalcane monocyclique","CₙH₂ₙ"),("Combustion complète théorique","CₙH₂ₙ₊₂ + (3n+1)/2 O₂ → n CO₂ + (n+1) H₂O")],
exercices=[("Nommer CH₃–CH(CH₃)–CH₃.","<b>2-méthylpropane</b>."),
 ("Nommer CH₃–CH₂–CH(CH₃)–CH₂–CH₃.","<b>3-méthylpentane</b>."),
 ("Formule du cyclohexane ?","<b>C₆H₁₂</b>."),
 ("Un alcane acyclique a M=58 g/mol. Déterminer n.","M=12n+(2n+2)=14n+2 ; n=(58−2)/14=4 ; <b>C₄H₁₀</b>."),
 ("La conformère décalée et l’éclipsée de l’éthane ont-elles des connectivités différentes ?","Non : conformations différentes d’une même molécule par rotation C–C.")],
pieges=["Appliquer CₙH₂ₙ₊₂ aux cycles saturés."])

_cistrans=_chsvg("Isomérie géométrique du but-2-ène",
'<text x="16" y="25" font-weight="bold">cis (Z)</text><text x="199" y="25" font-weight="bold">trans (E)</text><g stroke="#334155" stroke-width="2"><path d="M61 91 H116 M61 97 H116 M61 91 L36 56 M61 97 L36 132 M116 91 L141 56 M116 97 L141 132 M241 91 H296 M241 97 H296 M241 91 L216 56 M241 97 L216 132 M296 91 L321 56 M296 97 L321 132"/></g><g fill="#fff"><rect x="53" y="87" width="13" height="13"/><rect x="109" y="87" width="13" height="13"/><rect x="233" y="87" width="13" height="13"/><rect x="289" y="87" width="13" height="13"/></g><g font-size="13"><text x="55" y="98">C</text><text x="111" y="98">C</text><text x="235" y="98">C</text><text x="291" y="98">C</text><text x="14" y="51">CH₃</text><text x="137" y="51">CH₃</text><text x="27" y="146">H</text><text x="140" y="146">H</text><text x="195" y="51">CH₃</text><text x="320" y="51">H</text><text x="207" y="146">H</text><text x="315" y="146">CH₃</text></g><text x="18" y="182">Deux groupes CH₃</text><text x="18" y="197">du même côté</text><text x="198" y="182">Groupes CH₃</text><text x="198" y="197">de côtés opposés</text>')
C3["retenir"][0]="Alcènes et alcynes acycliques à une seule liaison multiple : CₙH₂ₙ (une double liaison) et CₙH₂ₙ₋₂ (une triple liaison)."
C3["retenir"][2]="Règle de Markovnikov (cas usuels d’addition électrophile de HX sur un alcène dissymétrique, sans conditions particulières) : H s’ajoute généralement au carbone portant le plus d’hydrogènes."
C3["sections"][1]=("Additions","<p>Une addition sur un alcène transforme généralement la double liaison en liaison simple. Sur un alcyne, une ou deux additions sont possibles selon la transformation ; un produit intermédiaire peut rester insaturé. Les équations illustrent des bilans, pas des conditions de préparation.</p>")
_chadd(C3,3,(123,124),5,
sections=[("Géométrie et stéréoisomérie",fig(_cistrans,"But-2-ène : la rotation autour de C=C est bloquée dans le modèle ; la géométrie différencie Z et E.")+"<p>Chaque carbone de la double liaison est trigonal plan (angles proches de 120°). Ceux d'une triple liaison sont linéaires (180°). L’isomérie Z/E nécessite deux substituants distincts sur chacun des carbones de la double liaison. Pour but-2-ène, CH₃ est prioritaire sur H : Z du même côté, E des côtés opposés.</p>"),
 ("Noms, tautomérie et polymères","<p>Numéroter la chaîne contenant la liaison multiple en minimisant son indice : but-1-ène ou but-2-yne. Deux tautomères sont des isomères de constitution en équilibre par déplacement d’un proton et d’une liaison multiple ; exemple conceptuel d’un énol et d’un composé carbonylé. Les motifs de polymères se déduisent des monomères : éthène → [–CH₂–CH₂–]ₙ ; chloroéthène (dérivé vinylique) → [–CH₂–CHCl–]ₙ. On ne traite pas de mécanismes ni de préparations.</p>")],
exercices=[("Nommer CH₃–CH₂–CH=CH₂.","<b>But-1-ène</b>."),
 ("Écrire la formule brute d’un alcyne acyclique mono-insaturé à 5 carbones.","<b>C₅H₈</b>."),
 ("Pourquoi but-1-ène n’a-t-il pas d’isomères Z/E ?","Le carbone terminal CH₂ porte deux hydrogènes identiques."),
 ("Dans le but-2-ène Z, les groupes CH₃ sont où ?","<b>Du même côté</b> de la double liaison."),
 ("Donner le motif du polypropylène à partir de CH₂=CH–CH₃.","<b>[–CH₂–CH(CH₃)–]ₙ</b>.")],
pieges=["Utiliser la règle de Markovnikov comme universelle ; préciser le cadre des additions étudiées."])

_arom=_chsvg("Positions de deux substituants sur un cycle aromatique",
'<g stroke="#334155" stroke-width="2" fill="none"><polygon points="58,51 88,68 88,103 58,120 28,103 28,68"/><circle cx="58" cy="85.5" r="21"/><polygon points="180,51 210,68 210,103 180,120 150,103 150,68"/><circle cx="180" cy="85.5" r="21"/><polygon points="302,51 332,68 332,103 302,120 272,103 272,68"/><circle cx="302" cy="85.5" r="21"/></g><g fill="#b45309"><circle cx="58" cy="51" r="5"/><circle cx="88" cy="68" r="5"/><circle cx="180" cy="51" r="5"/><circle cx="210" cy="103" r="5"/><circle cx="302" cy="51" r="5"/><circle cx="302" cy="120" r="5"/></g><text x="31" y="145" font-weight="bold">ortho</text><text x="42" y="160">1,2</text><text x="160" y="145" font-weight="bold">méta</text><text x="169" y="160">1,3</text><text x="288" y="145" font-weight="bold">para</text><text x="292" y="160">1,4</text><text x="16" y="185">Points orange = positions des deux substituants</text>',198)
C4["retenir"][0]="Le benzène C₆H₆ est un cycle plan aromatique ; les doubles liaisons alternées de Kekulé sont des représentations limites d’électrons π délocalisés."
C4["pieges"][0]="Prendre une représentation de Kekulé pour une alternance fixe de trois liaisons différentes."
_chadd(C4,4,(124,125),3,
sections=[("Cycle aromatique et dérivés","<p>Les six carbones du benzène ont une géométrie trigonale plane. Les électrons π délocalisés stabilisent le cycle ; les liaisons C–C sont équivalentes. Deux représentations de Kekulé ou un cercle inscrit dans l’hexagone traduisent cette délocalisation. Toluène (C₆H₅–CH₃), phénol (C₆H₅–OH) et aniline (C₆H₅–NH₂) sont des dérivés aromatiques.</p>"+fig(_arom,"Positions ortho, méta et para, illustrées sans règles de substitution ou conditions de synthèse.")),
 ("Reconnaître sans manipuler","<p>Pour deux substituants, les positions 1,2 (ortho), 1,3 (méta), 1,4 (para) correspondent à des isomères de position. Les règles d’orientation ne sont pas au programme. Le benzène est dangereux pour la santé ; le chapitre présente sa structure et des équations de principe, et non des instructions de réaction.</p>")],
exercices=[("Quel est le nombre total de carbones et d’hydrogènes du benzène ?","<b>6 C et 6 H</b>."),
 ("Pourquoi les représentations de Kekulé ne décrivent-elles pas des doubles liaisons fixes ?","Les électrons π sont <b>délocalisés</b> dans le cycle aromatique."),
 ("Deux substituants aux positions 1 et 3 : dénomination ?","<b>Méta</b>."),
 ("Quel est le nom usuel de C₆H₅–CH₃ ?","<b>Toluène</b> (méthylbenzène)."),
 ("Deux groupes méthyle sont séparés par un carbone dans le cycle. Isomère du xylène ?","Positions 1,3 : <b>méta-xylène</b>.")],
pieges=["Confondre stabilité aromatique et innocuité."])

_groupes=_chsvg("Fonctions oxygénées usuelles",
'<text x="15" y="21" font-weight="bold">Famille</text><text x="163" y="21" font-weight="bold">Groupe</text><g stroke="#cbd5e1"><path d="M12 30 H348 M12 60 H348 M12 90 H348 M12 120 H348 M12 150 H348 M12 180 H348"/></g><text x="15" y="49">Alcool</text><text x="163" y="49">R–<tspan fill="#0f766e" font-weight="bold">OH</tspan></text><text x="15" y="79">Éther-oxyde</text><text x="163" y="79">R–<tspan fill="#0f766e" font-weight="bold">O</tspan>–R′</text><text x="15" y="109">Aldéhyde</text><text x="163" y="109">R–<tspan fill="#0f766e" font-weight="bold">C(=O)–H</tspan></text><text x="15" y="139">Cétone</text><text x="163" y="139">R–<tspan fill="#0f766e" font-weight="bold">C(=O)</tspan>–R′</text><text x="15" y="169">Acide</text><text x="163" y="169">R–<tspan fill="#0f766e" font-weight="bold">C(=O)–OH</tspan></text><text x="15" y="199">Ester</text><text x="163" y="199">R–<tspan fill="#0f766e" font-weight="bold">C(=O)–O</tspan>–R′</text>',211)
C5["sections"][1]=("Pour mémoire : transformations des alcools (approfondissement Terminale)","<p>Le programme de Première cible la reconnaissance des fonctions et les tests d’aldéhydes/cétones. À titre d’aperçu seulement, l’oxydation ménagée d’un alcool primaire peut produire un aldéhyde puis un acide ; celle d’un secondaire, une cétone. Ce n’est pas un protocole, et les propriétés chimiques détaillées des alcools sont étudiées en Terminale.</p>")
C5["vocab"][1]="<b>Alcool primaire</b> : carbone porteur de –OH lié à un seul autre carbone (le méthanol est le cas limite)."
C5["methode"]=["Repérer le groupe caractéristique.","Pour les alcools, compter les carbones liés au carbone porteur d’OH.","Nommer la famille ; distinguer aldéhydes et cétones par les résultats fournis."]
_chadd(C5,5,(125,126),6,
sections=[("Les six familles oxygénées",fig(_groupes,"Groupes caractéristiques distingués par les liaisons et les atomes.")+"<p>Exemples : méthoxyméthane CH₃–O–CH₃ (éther-oxyde), propanone CH₃–CO–CH₃ (cétone), éthanoate de méthyle CH₃–COO–CH₃ (ester). L’isomérie de fonction peut opposer alcool/éther, aldéhyde/cétone ou acide/ester de même formule brute. Le carbone portant l’OH d’un alcool peut être primaire, secondaire ou tertiaire selon son voisinage.</p>"),
 ("Analyser les résultats de tests","<p>La DNPH donne classiquement un précipité avec aldéhydes et cétones. Le réactif de Schiff donne généralement une coloration caractéristique avec les aldéhydes simples ; Fehling et Tollens peuvent révéler des propriétés réductrices d’aldéhydes (avec limites et exceptions). Interpréter une observation fournie, sans reproduire ces manipulations ni en déduire une identité moléculaire unique sans données complémentaires.</p>")],
reperes=[("Éther-oxyde","R–O–R′"),("Cétone","R–CO–R′"),("Ester","R–COO–R′")],
exercices=[("Nommer CH₃–CO–CH₃ et identifier la fonction.","<b>Propanone</b>, cétone."),
 ("Identifier CH₃–O–CH₂–CH₃.","<b>Méthoxyéthane</b>, éther-oxyde."),
 ("Nommer CH₃–COO–CH₃.","<b>Éthanoate de méthyle</b>, ester."),
 ("Classer CH₃–CH(OH)–CH₂–CH₃.","<b>Alcool secondaire</b> : butan-2-ol."),
 ("Entre propanal et propanone, un document indique DNPH positive, Schiff positive. Espèce compatible ?","<b>Propanal</b> (aldéhyde) dans cet exemple scolaire.")],
pieges=["Confondre test de fonction et identification unique."],
methode=["Utiliser plusieurs observations et les comparer à un témoin ou au document de référence."])

_redox=_chsvg("Transfert d'électrons entre les couples Zn2+/Zn et Cu2+/Cu",
'<rect x="14" y="31" width="145" height="62" rx="8" fill="#e0f2fe"/><rect x="201" y="31" width="145" height="62" rx="8" fill="#dcfce7"/><text x="26" y="52" font-weight="bold">Oxydation</text><text x="26" y="73">Zn → Zn²⁺ + 2e⁻</text><text x="212" y="52" font-weight="bold">Réduction</text><text x="212" y="73">Cu²⁺ + 2e⁻ → Cu</text><path d="M90 95 V123 H271 V95" stroke="#b45309" stroke-width="2" fill="none"/><path d="M265 103 L271 95 L277 103" stroke="#b45309" stroke-width="2" fill="none"/><text x="127" y="116">2 électrons</text><text x="22" y="159" font-weight="bold">Bilan :</text><text x="75" y="159">Zn + Cu²⁺ → Zn²⁺ + Cu</text><text x="22" y="183">Charge +2 de chaque côté</text>')
_chadd(C6,6,(127,128),4,
sections=[("Ions, métaux et demi-équations",fig(_redox,"Électrons cédés et captés en nombre égal ; aucun électron ne figure dans l’équation-bilan.")+"<p>Une observation fournie d’un métal qui disparaît et d’un dépôt métallique qui apparaît peut être interprétée par transfert d’électrons. Les ions Cu²⁺ donnent souvent une solution bleue ; Fe²⁺ peut être vert pâle, Fe³⁺ jaune-brun selon conditions ; ces couleurs seules ne suffisent pas à établir l’identité. Le couple s’écrit oxydant/réducteur, que l'on considère la réduction ou l’oxydation.</p>"),
 ("Équilibrer et interpréter","<p>Écrire les deux demi-équations en conservant éléments et charges. Multiplier, si besoin, pour égaliser les électrons cédés et captés. Par exemple si Zn se transforme en Zn²⁺ et Ag⁺ en Ag, le bilan formel est Zn + 2 Ag⁺ → Zn²⁺ + 2 Ag. La charge totale est +2 de chaque côté.</p>")],
exercices=[("Compléter Zn → Zn²⁺ + … et nommer le processus.","<b>2 e⁻</b> ; oxydation."),
 ("Compléter Cu²⁺ + … → Cu.","<b>2 e⁻</b> ; réduction."),
 ("Dans le bilan Zn + 2 Ag⁺ → Zn²⁺ + 2 Ag, oxydant et réducteur ?","Oxydant : Ag⁺ ; réducteur : Zn."),
 ("Équilibrer sur le papier Fe + Ag⁺ → Fe²⁺ + Ag (réaction donnée).","<b>Fe + 2 Ag⁺ → Fe²⁺ + 2 Ag</b>."),
 ("Pourquoi les électrons ne figurent-ils pas au bilan ?","Leur nombre cédé égale leur nombre capté ; ils se simplifient en additionnant les demi-équations.")],
pieges=["Inverser systématiquement notation du couple et sens de la réaction."])

_gamma=_chsvg("Classement qualitatif et règle du gamma",
'<text x="15" y="21" font-weight="bold">Oxydants</text><text x="248" y="21" font-weight="bold">Réducteurs</text><g fill="#e2e8f0"><rect x="14" y="35" width="332" height="30" rx="5"/><rect x="14" y="72" width="332" height="30" rx="5"/><rect x="14" y="109" width="332" height="30" rx="5"/><rect x="14" y="146" width="332" height="30" rx="5"/></g><g font-size="15"><text x="27" y="55">Ag⁺</text><text x="271" y="55">Ag</text><text x="27" y="92">Cu²⁺</text><text x="271" y="92">Cu</text><text x="27" y="129">Fe²⁺</text><text x="271" y="129">Fe</text><text x="27" y="166">Zn²⁺</text><text x="271" y="166">Zn</text></g><path d="M88 87 H232 L96 161 H232" stroke="#b45309" stroke-width="3" fill="none"/><text x="101" y="82" font-weight="bold" fill="#b45309">Cu²⁺ / Zn</text><text x="15" y="195">Pouvoir oxydant croît vers le haut.</text><text x="15" y="210">Pouvoir réducteur croît vers le bas.</text>',221)
_chadd(C7,7,(128,129),6,
sections=[("Comparer et classer",fig(_gamma,"Exemple de classement usuel : règle du gamma pour choisir l’oxydant Cu²⁺ et le réducteur Zn.")+"<p>Sur cette échelle, plus le couple est haut, plus son oxydant est fort ; plus il est bas, plus son réducteur est fort. La règle du gamma aide à repérer une transformation favorable entre l’oxydant le plus fort et le réducteur le plus fort. Dans les conditions standard ou comparables, les produits sont l’oxydant et le réducteur les plus faibles. Une passivation ou des effets cinétiques peuvent empêcher une observation rapide.</p>"),
 ("Observations fictives et classement","<p>Supposons que Cu²⁺ réagisse avec Fe et que Ag⁺ réagisse avec Cu ; ces observations soutiennent l’ordre Fe²⁺/Fe &lt; Cu²⁺/Cu &lt; Ag⁺/Ag. La règle prédit alors une réaction favorable entre Ag⁺ et Fe, sous les hypothèses du classement. Un bilan chimique doit malgré tout conserver les charges et les atomes.</p>")],
exercices=[("À partir de l’échelle illustrée, quel métal est le réducteur le plus fort parmi Ag et Zn ?","<b>Zn</b>."),
 ("Cu²⁺ et Zn sont mis en présence dans un dossier de données. Bilan favorable attendu ?","<b>Cu²⁺ + Zn → Cu + Zn²⁺</b>."),
 ("Sur la même échelle, Ag⁺ peut-il oxyder Fe ?","Oui, sens favorable dans les conditions comparables : Fe + 2 Ag⁺ → Fe²⁺ + 2 Ag."),
 ("Fe²⁺ peut-il oxyder Cu dans les conditions comparables de l’échelle ?","Non dans le sens écrit : Cu n’est pas un réducteur assez fort par rapport à Fe²⁺."),
 ("Une réaction prévue favorable n’est pas observée immédiatement. Est-ce forcément une erreur de classement ?","Non : cinétique, passivation, concentrations et milieu peuvent intervenir.")],
pieges=["Confondre prévision thermodynamique et vitesse réelle."])

_cell=_chsvg("Pile Daniell et sens des transferts",
'<rect x="17" y="73" width="142" height="108" rx="6" fill="#dbeafe" stroke="#334155"/><rect x="201" y="73" width="142" height="108" rx="6" fill="#dbeafe" stroke="#334155"/><rect x="50" y="46" width="19" height="105" fill="#94a3b8" stroke="#334155"/><rect x="291" y="46" width="19" height="105" fill="#ea9a54" stroke="#92400e"/><path d="M60 46 V33 H300 V46" stroke="#334155" stroke-width="3" fill="none"/><path d="M115 33 H242 M233 26 L242 33 L233 40" stroke="#b45309" stroke-width="3" fill="none"/><text x="115" y="20" fill="#b45309" font-weight="bold">e⁻ : Zn → Cu</text><path d="M122 143 V78 Q122 62 144 62 H217 Q239 62 239 78 V143" stroke="#0f766e" stroke-width="8" fill="none"/><text x="141" y="55">Pont salin</text><text x="27" y="171">Zn²⁺</text><text x="264" y="171">Cu²⁺</text><text x="19" y="198">Zn : anode −</text><text x="251" y="198">Cu : cathode +</text>',211)
_chadd(C8,8,(129,130),6,
sections=[("Mesurer et comparer les potentiels","<p>On compare les potentiels standard de réduction E° à des conditions de référence, avec l’électrode standard à hydrogène (E°=0 V). Pour les couples donnés : Ag⁺/Ag +0,80 V ; Cu²⁺/Cu +0,34 V ; Fe²⁺/Fe −0,44 V ; Zn²⁺/Zn −0,76 V. Dans un modèle standard, E°pile=E°cathode−E°anode. Une différence positive indique le sens thermodynamiquement favorable standard ; ce n’est pas une garantie de rapidité.</p>"),
 ("Pile Daniell",fig(_cell,"Pile Daniell en décharge : électrons externes de Zn vers Cu ; le pont salin ferme le circuit par circulation ionique.")+"<p>Zn s’oxyde à l’anode négative, Cu²⁺ se réduit à la cathode positive. Le pont salin maintient l’électroneutralité des compartiments ; les électrons passent dans le conducteur extérieur. La tension standard à vide peut être modélisée par la différence de potentiels ; en charge la tension dépend notamment de la résistance interne et du courant.</p>")],
reperes=[("f.é.m. standard","E°pile = E°cathode − E°anode"),("Référence","E°(H⁺/H₂) = 0 V")],
exercices=[("E°(Cu²⁺/Cu)=+0,34 V et E°(Zn²⁺/Zn)=−0,76 V. f.é.m. standard de Daniell ?","0,34−(−0,76)= <b>1,10 V</b>."),
 ("E°(Ag⁺/Ag)=0,80 V et E°(Zn²⁺/Zn)=−0,76 V. Valeur standard ?","0,80−(−0,76)= <b>1,56 V</b>."),
 ("Quel est le sens du courant conventionnel extérieur de la pile Daniell ?","De la cathode + en cuivre vers l’anode − en zinc ; opposé aux électrons."),
 ("Le pont salin transporte-t-il les électrons ?","Non : <b>des ions</b> circulent pour maintenir l’électroneutralité."),
 ("E°pile positive signifie-t-elle toujours une réaction instantanée ?","Non : elle renseigne sur la thermodynamique standard, pas directement sur la vitesse.")],
pieges=["Multiplier E° par le coefficient stœchiométrique d’une demi-équation."])

_balance=_chsvg("Méthode d’équilibrage ion-électron",
'<rect x="14" y="12" width="332" height="43" rx="8" fill="#e0f2fe"/><text x="26" y="30" font-weight="bold">1. Équilibrer les éléments autres que O et H</text><text x="26" y="46">Puis O avec H₂O, H avec H⁺ en milieu acide</text><path d="M180 55 V71 M174 65 L180 71 L186 65" stroke="#334155" stroke-width="2" fill="none"/><rect x="14" y="74" width="332" height="43" rx="8" fill="#dcfce7"/><text x="26" y="92" font-weight="bold">2. Équilibrer la charge avec e⁻</text><text x="26" y="108">Écrire les deux demi-équations</text><path d="M180 117 V133 M174 127 L180 133 L186 127" stroke="#334155" stroke-width="2" fill="none"/><rect x="14" y="136" width="332" height="52" rx="8" fill="#ffedd5"/><text x="26" y="154" font-weight="bold">3. Égaliser et éliminer les électrons</text><text x="26" y="171">Vérifier atomes et charge globale</text>',201)
C9["retenir"][0]="En solution aqueuse, les électrons ne restent pas libres dans l’écriture globale ; en milieu acide, les demi-équations peuvent être équilibrées avec H⁺, H₂O et e⁻."
_chadd(C9,9,(130,131),5,
sections=[("Équilibrer en solution aqueuse",fig(_balance,"Étapes de la méthode ion-électron en milieu acide.")+"<p>Les couples ne se limitent pas aux ions métalliques et métaux. En milieu acide, on complète O avec H₂O, H avec H⁺ puis la charge avec e⁻. Si un bilan est écrit en milieu basique, on adapte en ajoutant OH⁻ pour neutraliser les H⁺ et simplifie l’eau ; vérifier les conditions indiquées. La conservation des atomes et charges doit être contrôlée séparément.</p>"),
 ("Quantités et données de réaction","<p>À partir d’une équation fournie, l’avancement fictif détermine les quantités consommées selon les coefficients stœchiométriques. Le réactif limitant est celui qui conduit au plus petit rapport ninitial/coefficient. Les exercices portent sur des calculs et bilans fournis, non sur des protocoles.</p>")],
exercices=[("Compléter la demi-équation de Fe³⁺/Fe²⁺ en réduction.","Fe³⁺ + <b>e⁻</b> → Fe²⁺."),
 ("Compléter la demi-équation de MnO₄⁻/Mn²⁺ en milieu acide.","MnO₄⁻ + 8 H⁺ + 5 e⁻ → <b>Mn²⁺ + 4 H₂O</b>."),
 ("Quel coefficient devant Fe²⁺ dans le bilan donné avec MnO₄⁻ (5 e⁻ captés par MnO₄⁻, un e⁻ cédé par Fe²⁺) ?","<b>5</b>, pour égaliser les électrons."),
 ("Vérifier la charge dans Cr₂O₇²⁻ +14 H⁺ +6 e⁻ → 2 Cr³⁺ +7 H₂O.","Gauche −2+14−6=+6 ; droite 2×3=+6. Charges conservées."),
 ("Dans le bilan fictif A + 2 B → produits, 0,10 mol A et 0,12 mol B. Réactif limitant et avancement maximal ?","A : 0,10/1 ; B : 0,12/2=0,06. <b>B limitant ; ξmax=0,06 mol</b>.")],
pieges=["Utiliser H⁺ sans vérifier le milieu demandé."])
_electro=_chsvg("Convention des électrodes en électrolyse",
'<rect x="21" y="86" width="318" height="96" rx="8" fill="#dbeafe" stroke="#334155" stroke-width="2"/><rect x="70" y="61" width="18" height="85" fill="#94a3b8" stroke="#334155"/><rect x="272" y="61" width="18" height="85" fill="#94a3b8" stroke="#334155"/><path d="M79 61 V36 H139 M221 36 H281 V61" stroke="#334155" stroke-width="2" fill="none"/><rect x="139" y="20" width="82" height="34" rx="5" fill="#f3f4f6" stroke="#334155"/><text x="151" y="40" font-weight="bold">+ DC −</text><text x="47" y="164" font-weight="bold">Anode (+)</text><text x="232" y="164" font-weight="bold">Cathode (−)</text><text x="47" y="177">Oxydation</text><text x="232" y="177">Réduction</text><text x="147" y="110">Électrolyte</text><text x="18" y="198">Modèle de principe : aucune manipulation proposée.</text>',211)
C10["vocab"][1]="<b>Constante de Faraday</b> F : charge en valeur absolue d’une mole d’électrons, ≈ 96 500 C/mol."
C10["vocab"][2]="<b>Cathode</b> : électrode où a lieu une réduction ; un dépôt métallique est un résultat possible, pas systématique."
C10["sections"][0]=("Principe","<p>Un générateur impose un courant qui provoque une transformation électrochimique. À l’anode positive se déroule une oxydation ; à la cathode négative, une réduction. Les espèces formées peuvent dépendre du soluté, du solvant et des électrodes ; l’observation des produits complète les prévisions. Le générateur fournit de l’énergie.</p>")
_chadd(C10,10,(131,132),6,
sections=[("Électrodes et bilan",fig(_electro,"Électrolyse : le générateur impose la transformation ; signe des électrodes différent de celui d’une pile en décharge.")+"<p>Le nombre de moles d’électrons est ne=It/F. Si z électrons participent à la formation d’une mole de produit, nproduit=ne/z dans le modèle à rendement faradique de 100 %. Les surtensions et réactions concurrentes peuvent modifier les produits et les rendements ; il faut utiliser les résultats et le modèle fournis dans l’exercice.</p>"),
 ("Applications","<p>Des applications industrielles incluent purification des métaux et dépôts de surface. Les données de courant, charge et quantité sont ici des problèmes théoriques, sans protocole ou conditions de préparation. Une électrolyse peut consommer ou produire une espèce à une électrode selon les demi-équations du dossier.</p>")],
reperes=[("Masse théorique","m = MIt/(zF)"),("Rendement faradique","ηF = n observée / n théorique")],
exercices=[("Une charge de 19 300 C correspond à combien de moles e⁻ ?","19300/96500 = <b>0,20 mol</b>."),
 ("Une demi-équation abstraite M²⁺ + 2 e⁻ → M reçoit 0,20 mol e⁻ dans un modèle idéal. Quantité M ?","0,20/2 = <b>0,10 mol</b>."),
 ("Dans le modèle précédent, masse molaire fictive M=50 g/mol. Masse formée ?","0,10×50=<b>5 g</b>."),
 ("La quantité théorique calculée vaut 0,10 mol, observée 0,08 mol. Rendement faradique ?","0,08/0,10 = <b>80 %</b>."),
 ("Dans une électrolyse, à quelle électrode a lieu une réduction ?","La <b>cathode négative</b> dans ce mode de fonctionnement.")],
pieges=["Confondre signe des électrodes d’une pile en décharge et d’une électrolyse."])

_oxnum=_chsvg("Nombres d’oxydation avant et après",
'<rect x="13" y="20" width="334" height="72" rx="8" fill="#fee2e2"/><text x="26" y="41" font-weight="bold">Oxydation : nombre augmente</text><text x="26" y="64">Fe : 0</text><path d="M89 60 H211 M200 53 L211 60 L200 67" stroke="#b45309" stroke-width="2" fill="none"/><text x="225" y="64">Fe : +II</text><rect x="13" y="108" width="334" height="72" rx="8" fill="#dbeafe"/><text x="26" y="129" font-weight="bold">Réduction : nombre diminue</text><text x="26" y="152">O : 0</text><path d="M89 148 H211 M200 141 L211 148 L200 155" stroke="#1d4ed8" stroke-width="2" fill="none"/><text x="225" y="152">O : −II</text><text x="20" y="195">Exemple conceptuel : 2 Fe + O₂ → 2 FeO</text>',209)
C11["sections"][0]=("Réactions sans solution aqueuse","<p>Des réactions d’oxydoréduction peuvent se produire entre phases solides ou gazeuses. La métallurgie exploite des transformations d’oxydes, et la corrosion illustre une oxydation plus lente. Les bilans donnés ici sont utilisés uniquement pour attribuer les nombres d’oxydation et raisonner, sans conditions de réalisation.</p>")
_chadd(C11,11,(132,133),4,
sections=[("Électronégativité et nombres d'oxydation",fig(_oxnum,"Évolution formelle de nombres d’oxydation ; les charges formelles ne sont pas un mécanisme expérimental.")+"<p>L’électronégativité (échelle de Pauling) mesure la tendance relative d’un atome à attirer les électrons d’une liaison. Pour attribuer un nombre d’oxydation, on considère formellement les électrons de liaison du côté de l’élément le plus électronégatif. Un corps simple a n.o.=0 ; un ion monoatomique a le n.o. égal à sa charge ; la somme vaut zéro dans une molécule neutre, la charge dans un ion polyatomique. O vaut habituellement −II sauf exceptions ; H habituellement +I avec les non-métaux.</p>"),
 ("Corrosion et prévention","<p>Le fer peut se corroder dans un milieu contenant notamment eau et dioxygène ; sels, état de surface et nature du milieu influencent les phénomènes. La corrosion peut toucher uniformément une surface ou se concentrer sur certaines zones. Les méthodes de protection étudiées qualitativement incluent revêtement isolant, passivation, alliage ou protection électrochimique. Choisir une solution réelle requiert une évaluation technique du milieu, sans recettes pratiques dans cette fiche.</p>")],
exercices=[("Nombre d’oxydation du carbone dans CO₂ (O=−II) ?","C+2(−II)=0 donc <b>+IV</b>."),
 ("Nombre d’oxydation du manganèse dans MnO₄⁻ (O=−II) ?","Mn−8=−1 donc <b>+VII</b>."),
 ("Dans 2 Mg + O₂ → 2 MgO, quel élément est oxydé et quel est réduit ?","Mg passe 0→+II, oxydé ; O passe 0→−II, réduit."),
 ("Pourquoi le nombre d’oxydation ne correspond-il pas toujours à une charge ionique réelle ?","C’est une attribution formelle des électrons, utile aussi dans les liaisons covalentes."),
 ("Donner deux catégories de protection contre la corrosion.","Revêtement isolant et passivation (alliage ou protection électrochimique possibles selon contexte).")],
pieges=["Attribuer systématiquement des charges ioniques réelles aux nombres d’oxydation."])

_polym=_chsvg("Du monomère éthène au motif de polyéthylène",
'<rect x="14" y="18" width="332" height="54" rx="8" fill="#e0f2fe"/><text x="28" y="39" font-weight="bold">Monomères</text><text x="28" y="59" font-size="16">CH₂=CH₂   CH₂=CH₂   CH₂=CH₂</text><path d="M180 73 V100 M173 92 L180 100 L187 92" stroke="#0f766e" stroke-width="2" fill="none"/><rect x="14" y="104" width="332" height="65" rx="8" fill="#dcfce7"/><text x="28" y="124" font-weight="bold">Motif de la chaîne</text><text x="36" y="149" font-size="17">…–CH₂–CH₂–CH₂–CH₂–…</text><path d="M83 154 V160 H166 V154" fill="none" stroke="#334155" stroke-width="1.5"/><text x="119" y="190" font-weight="bold">[–CH₂–CH₂–]ₙ</text>',204)
C12["retenir"][1]="Les engrais NPK apportent azote, phosphore et potassium ; la notation commerciale indique habituellement des pourcentages en masse de N, P₂O₅ équivalent et K₂O équivalent, non nécessairement du phosphore et potassium élémentaires."
_chadd(C12,12,(102,133),2,
sections=[("Phosphates et ressources du Sénégal","<p>Le Sénégal possède des ressources phosphatées, notamment à Taïba et dans d’autres zones du bassin sédimentaire. Les phosphates servent à produire des engrais phosphatés et d’autres produits industriels. N, P et K jouent des rôles différents dans la nutrition des plantes. Le choix d’un apport dépend du sol et des cultures ; les exercices portent sur la lecture théorique d’une étiquette, sans recommandation de préparation ou d’application.</p>"),
 ("Matières plastiques et cycle de vie",fig(_polym,"Le motif répétitif du polyéthylène provient du monomère éthène ; la chaîne est schématique.")+"<p>Le polyéthylène (PE), le polypropylène (PP) et le PVC possèdent des motifs distincts issus de monomères différents. Les plastiques sont utiles pour biens durables, isolation et emballages, mais leur gestion demande réduction, réemploi ou collecte selon le matériau et les filières disponibles. Un code de résine identifie la famille de matériau, non la garantie locale de recyclage.</p>")],
reperes=[("NPK x–y–z","% N ; % P₂O₅ équivalent ; % K₂O équivalent"),("Polypropylène","[–CH₂–CH(CH₃)–]ₙ"),("PVC","[–CH₂–CHCl–]ₙ")],
exercices=[("Sur une étiquette fictive 10–20–10, le deuxième nombre correspond-il à 20 % de P élémentaire ?","Non : <b>20 % en masse de P₂O₅ équivalent</b> dans la convention NPK usuelle."),
 ("Identifier le motif du PVC.","<b>[–CH₂–CHCl–]ₙ</b>."),
 ("Calculer la masse molaire du motif de polypropylène (C₃H₆).","3×12+6 = <b>42 g/mol</b>."),
 ("Un modèle de polyéthylène a 500 motifs de 28 g/mol, sans compter extrémités. Masse molaire modèle ?","500×28 = <b>14 000 g/mol</b>."),
 ("Citer une ressource phosphatée connue du Sénégal et un enjeu environnemental lié aux plastiques.","Phosphates de Taïba ; collecte/gestion des déchets, dispersion dans les milieux ou recyclage selon les filières.")],
pieges=["Confondre P₂O₅ équivalent et pourcentage de P élémentaire.","Présenter tous les plastiques comme automatiquement recyclables."])
C12["source"]='Fiche non officielle, exercices originaux et données fictives. <a href="'+_URL_CH+'#page=3">Sommaire IGEN 2008, p. 102</a> (C12 : 2 h), <a href="'+_URL_CH+'#page=34">indications p. 133</a>. <a href="https://energie-mines.gouv.sn/potentialites-minieres/">Ministère : potentialités minières du Sénégal</a>.'

from .premiere_pc_precision import enrichir as _precision_pc
for _c in CHIMIE:
    _precision_pc(_c)
