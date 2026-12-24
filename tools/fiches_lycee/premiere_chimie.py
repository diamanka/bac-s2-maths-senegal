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
    exemples=[("Exemple résolu 1 : dépôt de cuivre", "<p>I = 2 A pendant 1 h : Q = 7200 C, n(e⁻) = 7200 / 96 500 ≈ 0,0746 mol. Cu²⁺ + 2 e⁻ = Cu : n(Cu) = 0,0373 mol, "
        "soit <b>m ≈ 0,0373 × 63,5 ≈ 2,37 g</b> de cuivre déposé.</p>")],
    methode=["Convertir le temps en secondes.", "Calculer Q puis n(e⁻).", "Diviser par le nombre d’électrons de la demi-équation, puis calculer la masse."],
    pieges=["Oublier de convertir les heures en secondes.", "Diviser par 1 au lieu de 2 pour un couple qui échange deux électrons."],
    exercices=[
        ("Quelle charge traverse un circuit parcouru par 0,5 A pendant 10 min ?", "Q = 0,5 × 600 = <b>300 C</b>."),
        ("Combien de moles d’électrons correspondent à 9650 C ?", "n(e⁻) = 9650 / 96 500 = <b>0,1 mol</b>."),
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
