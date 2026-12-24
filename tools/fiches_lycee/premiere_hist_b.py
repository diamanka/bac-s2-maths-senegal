# -*- coding: utf-8 -*-
# Histoire de Première : chapitres 5 à 8 (liste fournie par Ousmane). Contenu rédigé par une IA, non officiel : à relire.
from .modele import hl, dt
from .premiere_hist_a import mkh

H5 = mkh(5, "La Première Guerre mondiale et ses conséquences", "💥",
    retenir=[
        "La guerre (1914-1918) résulte des rivalités impérialistes, des nationalismes, de la course aux armements et des alliances, déclenchée par l’attentat de Sarajevo (28 juin 1914).",
        "Guerre de tranchées, grandes batailles (Verdun, la Somme) et guerre totale mobilisent les sociétés ; l’armistice est signé le 11 novembre 1918.",
        "Les traités de paix (Versailles, 1919) redessinent l’Europe, créent la Société des Nations et laissent des ressentiments durables.",
    ],
    formules=[[dt("Chronologie"), hl("28 juin 1914 : Sarajevo · 1916 : Verdun et la Somme · avril 1917 : entrée des États-Unis · 11 novembre 1918 : armistice · 28 juin 1919 : traité de Versailles")]],
    vocab=["<b>Tranchée</b> : fossé fortifié où s’installent les soldats ; symbole de la guerre de position.", "<b>Guerre totale</b> : guerre qui mobilise toute la société, économie et population civile comprises.", "<b>Société des Nations (SDN)</b> : organisation internationale créée en 1920 pour régler les conflits par la négociation."],
    sections=[
        ("Les causes", "<p>Les rivalités impérialistes opposent les puissances. Les nationalismes exacerbent les tensions, notamment dans les Balkans. La course aux armements et le système d’alliances transforment un conflit local en guerre générale : d’un côté la Triple-Entente (France, Royaume-Uni, Russie), de l’autre la Triplice (Allemagne, Autriche-Hongrie, Italie). L’attentat de Sarajevo, le 28 juin 1914, déclenche le conflit.</p>"),
        ("Le déroulement", "<p>Après une guerre de mouvement en 1914, le front se stabilise en tranchées. Verdun (1916) et la Somme (1916) font des centaines de milliers de morts sans percée décisive. La guerre devient totale : économie de guerre, mobilisation des femmes, propagande. L’entrée des États-Unis en avril 1917 et la sortie de la Russie après la révolution de 1917 modifient l’équilibre. L’armistice est signé le 11 novembre 1918.</p>"),
        ("Les conséquences", "<p>Le bilan humain est très lourd : environ dix millions de militaires morts, des millions de blessés et de civils touchés. Les traités de paix, dont celui de Versailles avec l’Allemagne (28 juin 1919), imposent des réparations et des pertes territoriales. Les empires austro-hongrois, russe et ottoman disparaissent ; de nouveaux États apparaissent en Europe centrale. La SDN est créée en 1920. Le ressentiment allemand nourrit les tensions des années 1920 et 1930.</p>"),
    ],
    exemples=[("Une guerre mondiale", "<p>Des soldats venus des colonies, dont des tirailleurs sénégalais, combattent en Europe. Cette participation alimente des revendications sur l’égalité et la citoyenneté après la guerre.</p>")],
    methode=["Présenter les causes en distinguant les causes lointaines (impérialisme, nationalismes) et l’élément déclencheur (Sarajevo).", "Décrire le déroulement en trois temps : mouvement, tranchées, guerre totale.", "Évaluer les conséquences : humaines, territoriales, politiques."],
    pieges=["Réduire les causes à l’attentat de Sarajevo.", "Oublier les conséquences à long terme : crise de 1929 et fascismes."],
    exercices=[
        ("Citez deux causes de la Première Guerre mondiale.", "Rivalités impérialistes, nationalismes, course aux armements, système d’alliances (deux réponses suffisent)."),
        ("Quel traité impose des réparations à l’Allemagne ?", "Le traité de Versailles (28 juin 1919)."),
    ], duree="2 h")

H6 = mkh(6, "La crise économique de 1929", "📉",
    retenir=[
        "Le krach de Wall Street (octobre 1929) déclenche une crise mondiale qui touche d’abord les États-Unis puis l’Europe.",
        "Le mécanisme : effondrement boursier, faillites bancaires, baisse de la consommation et de l’investissement, chômage, protectionnisme.",
        "Les réponses diffèrent : le New Deal de Roosevelt (États-Unis) et l’intervention de l’État, les régimes autoritaires en Europe.",
    ],
    formules=[[dt("Chaîne de causes"), hl("krach → faillites → baisse de la consommation → chômage → protectionnisme → effondrement du commerce mondial")]],
    vocab=["<b>Krach boursier</b> : chute brutale des cours de la Bourse.", "<b>Protectionnisme</b> : politique de barrières douanières pour protéger la production nationale.", "<b>New Deal</b> : ensemble de réformes de Franklin D. Roosevelt à partir de 1933 pour relancer l’économie et protéger les travailleurs."],
    sections=[
        ("Les causes", "<p>Avant 1929, la production dépasse la demande (surproduction agricole et industrielle), les revenus sont très inégaux, et la spéculation boursière est forte, financée par un crédit facile. Les épargnants américains investissent massivement en Bourse.</p>"),
        ("Le déroulement", "<p>Le 24 octobre 1929 (jeudi noir) puis le 29 octobre (mardi noir), les cours s’effondrent à Wall Street. Les banques, fragilisées, font faillite en grand nombre. Les ménages consomment moins, les entreprises réduisent leur production et licencient. Le chômage explose aux États-Unis et en Allemagne. Les États adoptent le protectionnisme (loi Hawley-Smoot, 1930), ce qui réduit encore le commerce mondial.</p>"),
        ("Les réponses", "<p>Aux États-Unis, Roosevelt lance le New Deal dès 1933 : soutien aux banques, travaux publics, protection sociale naissante. En Europe, certains États choisissent l’intervention, d’autres des régimes autoritaires. Keynes, dans sa Théorie générale (1936), défend l’idée que l’État doit relancer la demande.</p>"),
    ],
    exemples=[("Une crise qui touche tout le monde", "<p>Les pays producteurs de matières premières, dont les colonies, subissent la chute des prix. Au Sénégal, le prix de l’arachide baisse fortement, ce qui pèse sur les paysans.</p>")],
    methode=["Présenter la chaîne des causes et des effets.", "Comparer les réponses américaines et européennes.", "Montrer comment la crise favorise la montée des régimes autoritaires."],
    pieges=["Confondre krach et crise : le krach est un événement, la crise est un processus durable.", "Dire que la crise ne touche que les États-Unis."],
    exercices=[
        ("Quelle est la première conséquence du krach de 1929 sur les banques ?", "Les faillites bancaires, qui réduisent le crédit et l’épargne."),
        ("Qu’est-ce que le New Deal ?", "Un ensemble de réformes de Roosevelt pour relancer l’économie américaine à partir de 1933."),
    ])

H7 = mkh(7, "La montée des fascismes en Europe", "🚩",
    retenir=[
        "Les fascismes (Italie, Allemagne, Espagne, Japon) sont des régimes autoritaires à parti unique, fondés sur le nationalisme et le rejet de la démocratie libérale et du communisme.",
        "Ils prennent le pouvoir dans un contexte de crise économique, d’humiliation après 1918 et de peur du communisme.",
        "En Allemagne, Hitler devient chancelier en janvier 1933 et instaure une dictature en quelques mois.",
    ],
    formules=[[dt("Caractères communs"), hl("parti unique · chef charismatique · nationalisme · propagande · police politique · expansionnisme")]],
    vocab=["<b>Fascisme</b> : régime autoritaire et nationaliste, né en Italie, avec un parti unique et un chef.", "<b>Totalitarisme</b> : régime qui cherche à contrôler toute la vie sociale et politique.", "<b>NSDAP</b> : parti national-socialiste des travailleurs allemands, dirigé par Hitler."],
    sections=[
        ("L’Italie et l’Allemagne", "<p>En Italie, Mussolini prend le pouvoir après la marche sur Rome (octobre 1922) et instaure une dictature. En Allemagne, le NSDAP progresse avec la crise de 1929 ; Hitler est nommé chancelier le 30 janvier 1933, puis obtient les pleins pouvoirs en mars 1933.</p>"),
        ("Les caractères communs", "<p>Ces régimes rejettent la démocratie parlementaire et le communisme. Ils exaltent la nation, le chef et la violence politique. La propagande, la censure et la police politique (Gestapo, OVRA) encadrent la société. L’Allemagne nazie ajoute un racisme biologique et antisémite, qui conduira à la Shoah.</p>"),
        ("Les causes de leur succès", "<p>La crise économique frappe les classes moyennes et ouvrières. Le traité de Versailles est vécu comme une humiliation en Allemagne. La peur du communisme pousse une partie des élites à soutenir ces régimes. Les démocraties apparaissent faibles et divisées.</p>"),
    ],
    exemples=[("La guerre d’Espagne", "<p>En Espagne, le général Franco se soulève en 1936 contre la République ; la guerre civile (1936-1939) voit l’appui de l’Allemagne et de l’Italie aux insurgés.</p>")],
    methode=["Définir le fascisme et le distinguer du totalitarisme.", "Montrer les étapes de la prise de pouvoir (crise, nomination, dictature).", "Expliquer le succès par des causes économiques, politiques et idéologiques."],
    pieges=["Mettre tous les régimes dans le même sac sans nuance.", "Oublier que le racisme est central dans le nazisme."],
    exercices=[
        ("Quand Hitler devient-il chancelier ?", "Le 30 janvier 1933."),
        ("Citez deux caractères communs aux régimes fascistes.", "Parti unique, chef charismatique, nationalisme, propagande, police politique (deux réponses suffisent)."),
    ])

H8 = mkh(8, "La Seconde Guerre mondiale", "🕊️",
    retenir=[
        "La guerre commence le 1er septembre 1939 avec l’invasion de la Pologne ; elle devient mondiale avec l’entrée des États-Unis en décembre 1941.",
        "Elle se termine en Europe par la capitulation allemande (8 mai 1945) et dans le Pacifique par celle du Japon (2 septembre 1945), après Hiroshima et Nagasaki.",
        "La Shoah (génocide des Juifs) et la guerre totale causent des dizaines de millions de morts ; la paix prépare la création de l’ONU et la guerre froide.",
    ],
    formules=[[dt("Chronologie"), hl("1er sept. 1939 : Pologne · juin 1940 : défaite française · 7 déc. 1941 : Pearl Harbor · 6 juin 1944 : Normandie · 8 mai 1945 : fin en Europe")]],
    vocab=["<b>Blitzkrieg</b> : « guerre éclair », fondée sur la rapidité des blindés et de l’aviation.", "<b>Shoah</b> : extermination systématique des Juifs d’Europe par le régime nazi.", "<b>ONU</b> : Organisation des Nations unies, créée en 1945 pour maintenir la paix."],
    sections=[
        ("Les grandes phases", "<p>Après l’invasion de la Pologne, les armées allemandes conquièrent rapidement l’Europe de l’Ouest. La France est vaincue en juin 1940, et l’appel du 18 juin lancé depuis Londres par le général de Gaulle prolonge la résistance. En juin 1941, l’Allemagne attaque l’URSS. Pearl Harbor (7 décembre 1941) entraîne les États-Unis dans la guerre.</p><p>Le tournant a lieu en 1942-1943 (Stalingrad, El Alamein). Le débarquement de Normandie (6 juin 1944) ouvre la voie à la libération de l’Europe de l’Ouest.</p>"),
        ("Génocide et bombardements", "<p>Le régime nazi organise la Shoah : environ six millions de Juifs sont assassinés, ainsi que d’autres victimes des politiques raciales. Les bombardements de Hiroshima (6 août 1945) et Nagasaki (9 août 1945) provoquent la capitulation japonaise.</p>"),
        ("Les conséquences", "<p>La guerre fait des dizaines de millions de morts, dont une grande majorité de civils. Les procès de Nuremberg (1945-1946) jugent les responsables nazis. L’ONU est créée (charte signée en juin 1945). Le monde se divise ensuite entre deux blocs, c’est la guerre froide, et la décolonisation s’accélère.</p>"),
    ],
    exemples=[("Les tirailleurs sénégalais", "<p>Des tirailleurs sénégalais combattent dans l’armée française en 1940 et pendant la libération. Leur rôle est une part importante de la mémoire africaine de la guerre.</p>")],
    methode=["Présenter les grandes phases en trois temps : expansion, tournant, victoire.", "Distinguer l’aspect militaire, politique et génocidaire.", "Relier la fin de la guerre aux institutions et aux transformations du monde."],
    pieges=["Oublier le front du Pacifique.", "Confondre la défaite française de 1940 et la libération de 1944."],
    exercices=[
        ("Quel événement entraîne les États-Unis dans la guerre en décembre 1941 ?", "L’attaque de Pearl Harbor, le 7 décembre 1941."),
        ("Quelle organisation internationale est créée en 1945 ?", "L’Organisation des Nations unies (ONU)."),
    ])

H_B = [H5, H6, H7, H8]
