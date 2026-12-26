# Sources réseaux sociaux et institutionnelles — veille du fil d'actualités (Sénégal)

Fichier de référence pour la veille quotidienne du fil d'actualités de l'accueil (`accueil-fil.json`).
Établi le 26 décembre 2026. Au Sénégal, les ministères, universités et organismes publient souvent
plus vite sur Facebook que sur leur site ; Facebook n'étant pas lisible sans connexion par le script
automatique (`tools/maj-fil-actualites.py`), cette liste sert à une veille humaine ou assistée qui
reporte les annonces vérifiées dans `tools/accueil-fil-manuel.json`.

Méthode de vérification :
- **site officiel** : le lien figure sur le site officiel de l'organisme (pied de page ou icônes sociales), relevé le 26/12/2026 ;
- **X (API)** : le compte a été retrouvé par l'API X, avec son nom et sa description ;
- **recherche** : la page apparaît dans les résultats de recherche sous le nom de l'organisme, sans lien depuis le site officiel. Facebook bloque la lecture sans connexion : ces pages sont à recontrôler à l'œil avant de citer une publication.

Règles éditoriales du fil :
- n'ajouter que des annonces réelles, datées, avec une URL réelle (officielle de préférence) ;
- 5 catégories : `education` (Éducation), `concours` (Concours), `universites` (Universités), `site` (Nouveautés du site), `autres` (Autres) ;
- titre au format `Sujet : phrase descriptive` (le sujet avant « : » est coloré automatiquement) ;
- fraîcheur : ne pas publier d'informations vieilles de plusieurs mois (en particulier BAC et examens passés) ; garder seulement les nouveautés du site et les repères encore utiles (échéances à venir). Les flux automatiques sont limités à 45 jours (Office du bac, APS) ou 60 jours (autres sources).

## 1. Ministères, examens, orientation, bourses

| Organisme | Site | Facebook | X | Vérification |
|---|---|---|---|---|
| Ministère de l'Éducation nationale (MEN) | https://www.education.sn/ | https://www.facebook.com/221men | https://x.com/221men (@221men) | site officiel + X (API) |
| SIMEN (système d'information du MEN) | — | https://www.facebook.com/simen221 | https://x.com/simen221 (@simen221) | site officiel du MEN ; compte X quasi inactif (0 abonné) |
| MESRI | https://mesrisenegal.sn/ | https://www.facebook.com/mesr.sn | https://x.com/mesrisenegal (@mesrisenegal) | X : site officiel + API ; Facebook : recherche |
| Direction des Bourses (MESRI) — bourses nationales et étrangères, paiements, renouvellements | https://directiondesbourses.mesrisenegal.sn/public/ (page MESRI : https://mesrisenegal.sn/page/direction-des-bourses-mesri) | https://www.facebook.com/directionbourses | — (suivre @mesrisenegal) | Facebook : recherche ; site protégé par une vérification anti-robot |
| Espace Universitaire (MESRI) | https://espaceuniversitaire.mesrisenegal.sn/ | — | — | flux RSS utilisé par le script |
| Office du baccalauréat | https://officedubac.sn/ | non trouvée (un groupe Facebook non officiel existe, ne pas l'utiliser comme source) | non trouvé | site officiel |
| DEXCO (Direction des examens et concours, MEN) | https://www.education.sn/pages/direction-des-examens-et-concours-dexco | non vérifiée | non vérifié | site officiel |
| Campusen (orientation des bacheliers) | https://www.campusen.sn/ | non vérifiée | https://x.com/campusensn (@CampusenSN) | site officiel + X (API) |
| DECPC (examens et concours professionnels, MEFPT) | https://decpc.net/ | https://www.facebook.com/decpc.sn | — | site officiel |
| ONFP | https://www.onfp.sn/ | https://www.facebook.com/profile.php?id=61566912421177 | https://x.com/ONFP_Officiel (@ONFP_Officiel) | site officiel + X (API) |
| 3FPT | https://www.3fpt.sn/ | https://web.facebook.com/fffptcellulecom | https://x.com/fondsfpt (@fondsfpt) | site officiel + X (API) |
| Mirador (mouvement des enseignants, MEN) | https://mirador.education.gouv.sn/ | — | — | déjà cité dans le fil |

## 2. Présidence, Conseil des ministres, institutions

| Source | Site | Facebook | X | Vérification |
|---|---|---|---|---|
| Présidence de la République du Sénégal | https://www.presidence.sn/fr/ | https://www.facebook.com/PresidenceSenegal/ | https://x.com/PR_Senegal (@PR_Senegal, certifié « government ») | site officiel + X (API) |
| Conseil des ministres (rubrique Présidence) | https://www.presidence.sn/fr/actualites/categorie/conseil-des-ministres | — | — | site officiel (page rendue en JavaScript) |
| Vie-Publique.sn (documents publics, Conseil des ministres, Assemblée, concours) | https://www.vie-publique.sn/ — Conseil des ministres : https://www.vie-publique.sn/conseil-des-ministres (flux : https://www.vie-publique.sn/conseil-des-ministres/rss.xml, flux général : https://www.vie-publique.sn/rss.xml) | https://www.facebook.com/ViePubliqueSenegal | https://x.com/ViePubliqueSN (@ViePubliqueSN) | site officiel + X (API) |
| Assemblée nationale du Sénégal (seulement éducation / enseignement supérieur) | https://www.assemblee.sn/ | https://www.facebook.com/assembleesn | https://x.com/assembleesn (@assembleesn) | site officiel ; X (API) ; Facebook : recherche |
| Bassirou Diomaye Faye, Président de la République (seulement éducation, écoles, universités, bourses, concours) | — | — | https://x.com/PR_Diomaye (@PR_Diomaye, certifié « government ») | X (API) |
| Ousmane Sonko, Président de l'Assemblée nationale (seulement éducation, écoles, universités, bourses, concours) | — | — | https://x.com/SonkoOfficiel (@SonkoOfficiel, certifié « government ») | X (API) |

Vérification systématique chaque semaine : lire le **compte rendu du Conseil des ministres du mercredi**
sur la Présidence et sur Vie-Publique.sn, et recouper tout ce qui touche au MEN et au MESRI
(nominations, réformes, rentrées, bourses, concours). Au 26/12/2026, les derniers comptes rendus
publiés sur Vie-Publique.sn sont ceux du 10 et du 16 décembre 2026 ; ils ne contiennent, pour
l'éducation, que des nominations administratives.

## 3. Les 9 universités publiques

Mots-clés de veille : UCAD / Université Cheikh Anta Diop ; UGB / Université Gaston Berger ;
UASZ / Université Assane Seck de Ziguinchor ; UADB / Université Alioune Diop de Bambey ;
UIDT / Université Iba Der Thiam de Thiès ; USSEIN / Université du Sine Saloum El-Hâdj Ibrahima Niass ;
UAM / Université Amadou Mahtar Mbow ; UN-CHK / Université Numérique Cheikh Hamidou Kane (ex-UVS) ;
UMSO / Université du Sénégal Oriental.

| Université | Site | Facebook | X | Vérification |
|---|---|---|---|---|
| UCAD — Université Cheikh Anta Diop de Dakar | https://www.ucad.sn/ | https://www.facebook.com/ucad-senegal | https://x.com/UCAD_Senegal (@UCAD_Senegal) | site officiel + X (API) |
| UCAD — FSJP (Faculté des sciences juridiques et politiques) | https://fsjp.ucad.sn/ | https://fr-fr.facebook.com/wafacdroit.fsjp.ucad/ | — | site officiel |
| UCAD — FST (Faculté des sciences et techniques) | https://fst.ucad.sn/ | https://www.facebook.com/fstucad.sn/ | https://x.com/FstUcad (@FstUcad) | site officiel + X (API) |
| UGB — Université Gaston Berger de Saint-Louis | https://www.ugb.sn/ | https://www.facebook.com/www.ugb.sn | https://x.com/UGBSN (@UGBSN) | site officiel + X (API) |
| UASZ — Université Assane Seck de Ziguinchor | https://uasz.sn/ | https://www.facebook.com/profile.php?id=100082501965483 | — | site officiel |
| UADB — Université Alioune Diop de Bambey | https://uadb.edu.sn/ | https://www.facebook.com/www.uadb.edu.sn | — | site officiel + recherche (« Officiel ») |
| UIDT — Université Iba Der Thiam de Thiès | https://www.uidt.sn/ | https://www.facebook.com/univthies | — | recherche |
| USSEIN — Université du Sine Saloum El-Hâdj Ibrahima Niass | https://www.ussein.sn/ | https://www.facebook.com/ussein.sn | https://x.com/univsinesaloum (@univsinesaloum) | site officiel + X (API) |
| UAM — Université Amadou Mahtar Mbow | https://uam.sn/ | https://www.facebook.com/UAMMB | https://x.com/MahtarMbow (@MahtarMbow) | site officiel + X (API) |
| UN-CHK — Université numérique Cheikh Hamidou Kane | https://www.unchk.sn/ | https://www.facebook.com/unchksn/ | https://x.com/unchk_sn (@unchk_sn) | site officiel + X (API) |
| UMSO — Université du Sénégal Oriental | site non joignable le 26/12/2026 | https://www.facebook.com/p/Universit%C3%A9-du-S%C3%A9n%C3%A9gal-Oriental-61581385575333/ | — | recherche |

## 4. Grandes écoles, lycées d'excellence et concours

| Organisme | Site | Facebook | X | Vérification |
|---|---|---|---|---|
| ESP Dakar | https://esp.sn/ | https://www.facebook.com/espdakar | https://x.com/esp_dakar (@esp_dakar) | site officiel + X (API) |
| EPT Thiès | https://ept.sn/ | https://www.facebook.com/eptthies | https://x.com/EPT_officiel (@EPT_officiel) | site officiel + X (API) |
| ESMT | https://www.esmt.sn/ | https://www.facebook.com/ESMTSenegal | https://x.com/esmtdakar (@esmtdakar) | site officiel + X (API) |
| FASTEF | https://fastef.ucad.sn/ | https://web.facebook.com/FASTEF2008 | — | site officiel + recherche |
| ENA — École nationale d'administration | https://www.ena.sn/ | https://www.facebook.com/EcoleNationaleAdministrationSN (« l'Officiel ») | — | recherche (site injoignable depuis la machine de veille). « INAC » entendu en vocal correspond très probablement à l'ENA ; aucun institut « INAC » sénégalais trouvé |
| ENSA Thiès, IPSL, ESEA | — | non vérifiées | non vérifiés | sites injoignables le 26/12/2026 |
| Gendarmerie nationale (concours ESOGN, EOGN) | https://www.gendarmerie.sn/ — ESOGN : https://esogn.gendarmerie.sn/ | https://www.facebook.com/profile.php?id=61551511761572 | https://x.com/gendarmeriena18 (@gendarmeriena18) | site officiel + X (API) |
| Douanes sénégalaises | https://www.douanes.sn/ | lien de partage seulement (https://www.facebook.com/share/1DCRrbxUS9/) | https://x.com/douanesenegal (@DouaneSenegal) | site officiel + X (API) |
| Police nationale | — | https://www.facebook.com/PoliceNationaleSN | — | recherche |
| Prytanée militaire de Saint-Louis | https://prytanee.sn/ | https://www.facebook.com/prytaneemilitairedesaitlouis | — | recherche |
| Maison d'éducation Mariama Bâ (Gorée) | — | https://www.facebook.com/people/Maison-dEducation-Mariama-BA/100081750294083/ | — | recherche |
| Lycée scientifique d'excellence de Diourbel (LSED) | https://lsed.sn/ (site « en construction ») | non vérifiée | — | — |
| Armée / DIRPA | — | non vérifiée | non vérifié | site injoignable le 26/12/2026 |

## 5. Relais et pages utiles

| Source | Site | Facebook | X | Vérification |
|---|---|---|---|---|
| APS (Agence de presse sénégalaise) | https://aps.sn/ | — | https://x.com/APS_Senegal (@APS_Senegal) | X (API) ; API WordPress utilisée par le script |
| NetcomSN (concours, examens, bourses ; cite ses sources officielles) | https://netcomsn.com/education/ | https://www.facebook.com/netcomsn | https://x.com/netcomsn221 | liens du site |
| Samba Seck (page personnelle qui relaie résultats et chiffres du BAC, du BFEM et du Concours général) | — | https://www.facebook.com/people/Samba-Seck/100066290071498/ | non trouvé | recherche : publications « Concours Général 2025 – Les chiffres… » et « Bac Technique 2026 : des résultats… ». Relais non officiel : toujours recouper avec la source officielle. D'autres profils « Samba Seck » existent (dont 100081250701574) |
| Sama Bac | https://www.samabac.sn/ | https://www.facebook.com/samabacsn/ | — | déjà cité dans `tools/generer-concours.py` |
| Meilleure École du Sénégal (épreuves BFEM) | — | https://www.facebook.com/mesenegal | — | déjà cité dans `tools/generer-college.py` |

## 6. Mots-clés de veille

Examens : BAC, baccalauréat, BFEM, CFEE, entrée en sixième, Concours général, résultats, proclamations, calendrier scolaire, rentrée scolaire, vacances scolaires.
Orientation et bourses : Campusen, orientation des bacheliers, Direction des Bourses, paiement des bourses, renouvellement, trousseau, bourses étrangères, COUD, CROUS.
Universités : les 9 universités ci-dessus, rentrée universitaire, calendrier académique, démarrage des cours, inscriptions, réinscriptions, FSJP, FST, FLSH.
Concours et grandes écoles : ENA, ESP, EPT, FASTEF, ESOGN, EOGN, Douanes, Police, Gendarmerie, Armée, DECPC, ENSAE, concours de la fonction publique.
Lycées d'excellence : Lycée scientifique d'excellence de Diourbel (LSED), Maison d'éducation Mariama Bâ (Gorée), Prytanée militaire de Saint-Louis, LYNAQE.
Institutions : Conseil des ministres, MEN, MESRI, Présidence, Assemblée nationale.
