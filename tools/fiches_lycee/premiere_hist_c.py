# -*- coding: utf-8 -*-
# Histoire de Première : thèmes complémentaires (liste trouvée par DeepSeek, non officielle), ajoutés aux 8 chapitres
# confirmés par Ousmane. Contenu rédigé par une IA : à relire par un professeur.
from .modele import hl, dt
from .premiere_hist_a import mkh

SRC_C = ("Thème complémentaire : intitulé repris d’une liste trouvée en ligne (DeepSeek), non officielle ; "
         "à vérifier avec le programme officiel. Fiche rédigée par une IA : à faire relire par un professeur.")

def mkc(num, titre, ico, **kw):
    h = mkh(num, titre, ico, **kw)
    h["source"] = SRC_C
    return h

H9 = mkc(9, "Le syndicalisme et le socialisme", "🛠️",
    retenir=[
        "Avec l’industrialisation, les ouvriers s’organisent en syndicats pour défendre salaires et conditions de travail.",
        "Le socialisme propose de remplacer le capitalisme par la propriété collective des moyens de production.",
        "Les partis socialistes et les syndicats progressent fortement avant 1914 ; la Charte d’Amiens (1906) affirme l’indépendance du syndicalisme.",
    ],
    formules=[[dt("Repère"), hl("1848 : Manifeste du parti communiste (Marx et Engels) · 1864 : Association internationale des travailleurs · 1884 : légalisation des syndicats en France · 1906 : Charte d’Amiens")]],
    vocab=["<b>Syndicat</b> : association de travailleurs qui défend leurs intérêts face aux patrons.", "<b>Grève</b> : arrêt collectif du travail pour obtenir des revendications.", "<b>Socialisme</b> : doctrine qui critique le capitalisme et vise une société plus égalitaire."],
    sections=[
        ("Naissance du mouvement ouvrier", "<p>L’industrialisation crée une classe ouvrière nombreuse, dans des conditions souvent très dures : longues journées, salaires faibles, travail des enfants. Les ouvriers se regroupent d’abord clandestinement, puis légalement. En France, la loi du 21 mars 1884 autorise les syndicats.</p>"),
        ("Les courants socialistes", "<p>Marx et Engels publient le Manifeste en 1848 et analysent la lutte des classes. Les socialistes se répartissent entre partis réformistes, qui veulent conquérir le pouvoir par les élections, et courants révolutionnaires, comme le communisme après 1917.</p>"),
        ("Syndicalisme et politique", "<p>La Charte d’Amiens (1906) affirme que la CGT doit rester indépendante des partis politiques. Avant 1914, le SPD allemand devient le premier parti socialiste d’Europe, et les grèves se multiplient.</p>"),
    ],
    exemples=[("Une grève célèbre", "<p>Les grandes grèves minières et textiles de la fin du XIXe siècle montrent la force du mouvement ouvrier et la violence des affrontements avec les forces de l’ordre.</p>")],
    methode=["Distinguer syndicalisme (défense des travailleurs) et socialisme (projet de société).", "Présenter les étapes légales et les courants.", "Relier le mouvement ouvrier à l’industrialisation."],
    pieges=["Confondre syndicat et parti politique.", "Dire que tous les socialistes veulent la révolution armée."],
    exercices=[
        ("Quelle loi française autorise les syndicats en 1884 ?", "La loi du 21 mars 1884, dite loi Waldeck-Rousseau."),
        ("Que défend la Charte d’Amiens ?", "L’indépendance du syndicalisme vis-à-vis des partis politiques."),
    ])

H10 = mkc(10, "L’impérialisme en Asie", "🏯",
    retenir=[
        "En Asie, les puissances européennes contrôlent l’Inde britannique et l’Indochine française, et imposent des concessions en Chine.",
        "Le Japon s’ouvre à l’Occident puis devient lui-même impérialiste (Corée annexée en 1910).",
        "Les révoltes asiatiques (révolte des cipayes, Boxers) répondent à la domination étrangère.",
    ],
    formules=[[dt("Repère"), hl("1857 : révolte des cipayes en Inde · 1858 : Raj britannique · 1839–1842 : guerre de l’Opium · 1900 : révolte des Boxers · 1910 : annexion de la Corée")]],
    vocab=["<b>Raj britannique</b> : domination directe de la Grande-Bretagne sur l’Inde, à partir de 1858.", "<b>Concession</b> : territoire loué à une puissance étrangère, avec des droits particuliers.", "<b>Cipayes</b> : soldats indiens au service de la Compagnie des Indes orientales."],
    sections=[
        ("L’Inde britannique", "<p>La Compagnie des Indes orientales conquiert progressivement l’Inde. La révolte des cipayes (1857) est réprimée, et la couronne britannique prend directement le contrôle en 1858.</p>"),
        ("La Chine et les concessions", "<p>Après les guerres de l’Opium, les puissances obtiennent des ports ouverts et des concessions. La révolte des Boxers (1900), contre les étrangers, est écrasée par une coalition internationale.</p>"),
        ("L’Indochine et le Japon", "<p>La France établit son protectorat puis sa domination sur l’Indochine (Union indochinoise en 1887). Le Japon, ouvert de force en 1853, se modernise (ère Meiji) et annexe la Corée en 1910.</p>"),
    ],
    exemples=[("La guerre de l’Opium", "<p>Pour imposer la vente d’opium, la Grande-Bretagne affronte la Chine (1839–1842), et obtient le port de Hong Kong et l’ouverture de ports au commerce.</p>")],
    methode=["Présenter les puissances présentes et leurs territoires.", "Expliquer les formes de domination (colonie, protectorat, concession).", "Montrer les résistances asiatiques."],
    pieges=["Oublier que le Japon devient lui-même une puissance impérialiste.", "Confondre protectorat et colonie."],
    exercices=[
        ("En quelle année la Grande-Bretagne prend-elle directement le contrôle de l’Inde ?", "En 1858, après la révolte des cipayes."),
        ("Quelle puissance asiatique annexe la Corée en 1910 ?", "Le Japon."),
    ])

H11 = mkc(11, "L’impérialisme en Amérique et dans les Caraïbes : fondements, méthodes, manifestations", "🌴",
    retenir=[
        "La doctrine Monroe (1823) affirme que l’Amérique doit rester à l’écart des Européens ; les États-Unis en font une justification de leur hégémonie.",
        "La guerre hispano-américaine (1898) donne aux États-Unis Porto Rico, Guam et les Philippines, et leur permet de contrôler Cuba.",
        "Les interventions dans les Caraïbes et en Amérique centrale, ainsi que le canal de Panama, illustrent une domination économique et militaire.",
    ],
    formules=[[dt("Repère"), hl("1823 : doctrine Monroe · 1898 : guerre hispano-américaine · 1903–1914 : canal de Panama · 1915–1934 : occupation d’Haïti")]],
    vocab=["<b>Doctrine Monroe</b> : principe américain de non-intervention européenne sur le continent, qui sert aussi à justifier l’hégémonie américaine.", "<b>Gros bâton</b> (big stick) : politique de Theodore Roosevelt, fondée sur la menace militaire.", "<b>Protectorat</b> : État formellement indépendant mais sous contrôle étranger."],
    sections=[
        ("Des fondements anciens", "<p>Les États-Unis, sortis de la colonisation britannique, s’étendent vers l’ouest puis vers le Pacifique. La doctrine Monroe leur sert de cadre pour étendre leur influence sur l’ensemble du continent.</p>"),
        ("Méthodes et manifestations", "<p>La guerre hispano-américaine (1898) fait passer Cuba, Porto Rico, Guam et les Philippines sous influence ou contrôle américain. Le canal de Panama, construit de 1903 à 1914, relie les deux océans et renforce la présence américaine dans la région.</p><p>Les interventions militaires se multiplient dans les Caraïbes et en Amérique centrale (Haïti, Nicaragua, République dominicaine). Les entreprises américaines, comme les compagnies bananières, dominent l’économie locale.</p>"),
    ],
    exemples=[("Le canal de Panama", "<p>Le canal, ouvert en 1914, raccourcit considérablement la route maritime entre les deux océans. Les États-Unis en gardent le contrôle pendant près d’un siècle.</p>")],
    methode=["Présenter les fondements (doctrine, expansion territoriale).", "Distinguer méthodes militaires, économiques et diplomatiques.", "Donner des exemples précis par pays."],
    pieges=["Confondre doctrine Monroe et isolationnisme : les États-Unis interviennent beaucoup dans leur hémisphère.", "Oublier l’aspect économique (bananes, investissements)."],
    exercices=[
        ("Quelle guerre permet aux États-Unis d’obtenir Porto Rico et les Philippines ?", "La guerre hispano-américaine de 1898."),
        ("Que signifie la doctrine Monroe ?", "L’idée que les puissances européennes ne doivent plus intervenir sur le continent américain."),
    ])

H12 = mkc(12, "La révolution russe", "☭",
    retenir=[
        "La révolution de février 1917 renverse le tsar Nicolas II ; un gouvernement provisoire, puis les bolcheviks d’octobre 1917 prennent le pouvoir.",
        "Lénine signe la paix de Brest-Litovsk (mars 1918), puis la guerre civile oppose les bolcheviks à leurs adversaires jusqu’en 1921.",
        "L’URSS est créée en 1922 ; la révolution transforme la Russie et influence le mouvement communiste mondial.",
    ],
    formules=[[dt("Repère"), hl("1905 : révolution avortée après la défaite face au Japon · mars 1917 : abdication du tsar · octobre 1917 : prise du pouvoir par les bolcheviks · 1922 : création de l’URSS")]],
    vocab=["<b>Bolcheviks</b> : membres du parti dirigé par Lénine, qui deviennent communistes en 1918.", "<b>Soviet</b> : conseil d’ouvriers ou de soldats élus pendant la révolution.", "<b>Guerre civile</b> : conflit opposant les bolcheviks (les Rouges) à leurs adversaires (les Blancs)."],
    sections=[
        ("Les causes", "<p>La Russie tsariste est autoritaire, très inégalitaire et paysanne. La défaite face au Japon (1905) et les pertes de la Première Guerre mondiale affaiblissent le régime. Les grèves et les mutineries s’étendent.</p>"),
        ("Les étapes de la révolution", "<p>En février 1917, le tsar abdique. Un gouvernement provisoire lui succède, mais il continue la guerre. En octobre 1917, les bolcheviks de Lénine prennent le pouvoir, avec le slogan « la paix, la terre, le pain ». Le traité de Brest-Litovsk (mars 1918) retire la Russie de la guerre.</p>"),
        ("Les conséquences", "<p>La guerre civile (1918-1921) se termine par la victoire des bolcheviks. L’Union soviétique est créée en 1922. Le régime instaure un parti unique et une économie planifiée. Le modèle révolutionnaire influence la création de partis communistes dans le monde.</p>"),
    ],
    exemples=[("Le décret sur la terre", "<p>Les bolcheviks nationalisent les terres et les répartissent entre les paysans, ce qui leur assure un soutien important dans les campagnes.</p>")],
    methode=["Distinguer les deux révolutions de 1917 (février et octobre).", "Expliquer le contexte de la guerre et de la défaite.", "Présenter les conséquences politiques et internationales."],
    pieges=["Confondre février et octobre 1917.", "Dire que la révolution a eu lieu en une seule fois."],
    exercices=[
        ("Quel traité sort la Russie de la Première Guerre mondiale ?", "Le traité de Brest-Litovsk, signé en mars 1918."),
        ("En quelle année l’Union soviétique est-elle créée ?", "En 1922."),
    ])

H13 = mkc(13, "La Chine de 1911 à 1945", "🇨🇳",
    retenir=[
        "La révolution de 1911 renverse l’empire Qing et proclame la République de Chine en 1912.",
        "Le pays se fragmente entre seigneurs de la guerre, puis le Guomindang et le Parti communiste chinois s’affrontent.",
        "L’invasion japonaise (1937) entraîne une guerre sino-japonaise qui s’achève en 1945.",
    ],
    formules=[[dt("Repère"), hl("1911 : révolution Xinhai · 1912 : République de Chine · 1921 : fondation du PCC · 1931 : invasion de la Mandchourie · 1937 : guerre sino-japonaise · 1945 : fin de la guerre")]],
    vocab=["<b>Guomindang</b> : parti nationaliste fondé par Sun Yat-sen, dirigé ensuite par Tchang Kaï-chek.", "<b>Seigneurs de la guerre</b> : chefs militaires régionaux qui contrôlent des territoires.", "<b>Longue Marche</b> : retraite stratégique des communistes chinois (1934-1935)."],
    sections=[
        ("La chute de l’empire et la République", "<p>Une révolte éclate en 1911. L’empire Qing s’effondre et la République est proclamée en 1912, mais le pouvoir central est faible et le pays se fragmente.</p>"),
        ("Guerre civile et invasion", "<p>Le Guomindang tente de réunifier le pays, tandis que le Parti communiste chinois (fondé en 1921) se développe dans les campagnes. Après 1927, les deux partis se combattent. L’invasion japonaise de la Mandchourie (1931), puis la guerre à partir de 1937, impose une alliance provisoire.</p>"),
        ("La fin de la guerre", "<p>La défaite japonaise de 1945 laisse la Chine divisée. La guerre civile reprend, et les communistes prennent le pouvoir en 1949.</p>"),
    ],
    exemples=[("La Longue Marche", "<p>Pour échapper aux nationalistes, les communistes effectuent une retraite de plus de dix mille kilomètres (1934-1935), qui renforce leur direction autour de Mao Zedong.</p>")],
    methode=["Replacer les événements dans leur séquence : révolution, fragmentation, guerre, fin.", "Expliquer le rôle de l’invasion japonaise dans l’évolution politique.", "Distinguer les deux grands partis."],
    pieges=["Confondre République de Chine et République populaire de Chine (1949).", "Oublier la fragmentation politique des années 1910-1920."],
    exercices=[
        ("En quelle année est proclamée la République de Chine ?", "En 1912."),
        ("Quel événement de 1937 marque le début de la guerre sino-japonaise ?", "L’invasion japonaise de la Chine (guerre ouverte à partir de juillet 1937)."),
    ])

H14 = mkc(14, "Le Sénégal dans la Première Guerre mondiale", "🇸🇳",
    retenir=[
        "Pendant la Première Guerre mondiale, la France recrute des tirailleurs sénégalais, qui combattent notamment sur le front de l’Ouest.",
        "La loi de 1916 accorde la citoyenneté française aux habitants des quatre communes du Sénégal (Saint-Louis, Gorée, Dakar, Rufisque).",
        "La guerre pèse sur le Sénégal : réquisitions, hausse des prix, départs des hommes, et revendications d’égalité après la guerre.",
    ],
    formules=[[dt("Repère"), hl("1914–1918 : guerre · 1916 : loi Diagne sur la citoyenneté et le recrutement · 1917 : combats et mutineries sur le front")]],
    vocab=["<b>Tirailleurs sénégalais</b> : soldats africains de l’armée française, appelés ainsi par extension.", "<b>Blaise Diagne</b> : premier député africain à l’Assemblée nationale française, chargé du recrutement pendant la guerre.", "<b>Citoyenneté</b> : statut donnant des droits civiques et politiques."],
    sections=[
        ("Le recrutement", "<p>Pour compenser les pertes de la guerre, la France fait appel aux colonies. Blaise Diagne mène une campagne de recrutement au Sénégal ; la loi de 1916 accorde la citoyenneté aux habitants des quatre communes. Le recrutement est jugé pénible par les populations rurales, qui ne sont pas concernées par la citoyenneté.</p>"),
        ("Les combats", "<p>Les tirailleurs sénégalais combattent sur plusieurs fronts, notamment en France, où ils sont engagés dans les batailles de 1916 et 1917. Ils subissent de lourdes pertes.</p>"),
        ("Les conséquences au Sénégal", "<p>La guerre pèse sur l’économie : réquisitions de vivres, hausse des prix, baisse des travailleurs dans les campagnes. Après la guerre, les anciens combattants et les élites réclament l’égalité de droits, ce qui nourrit les revendications politiques des années 1920.</p>"),
    ],
    exemples=[("Blaise Diagne", "<p>Blaise Diagne est le premier député noir africain élu à la Chambre des députés française (1914). Son action en faveur des droits des Sénégalais reste célèbre.</p>")],
    methode=["Relier la guerre au contexte colonial (recrutement, citoyenneté).", "Présenter les conséquences humaines et économiques.", "Replacer le rôle des tirailleurs dans la mémoire de la guerre."],
    pieges=["Dire que tous les habitants du Sénégal sont devenus citoyens : seuls ceux des quatre communes le sont.", "Oublier les pertes humaines."],
    exercices=[
        ("Quelle loi de 1916 accorde la citoyenneté aux habitants des quatre communes ?", "La loi Diagne de 1916."),
        ("Quelles sont les quatre communes concernées ?", "Saint-Louis, Gorée, Dakar et Rufisque."),
    ])

H_C = [H9, H10, H11, H12, H13, H14]
