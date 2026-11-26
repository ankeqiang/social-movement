# National chronology batch (Phase 1): 17 September to 26 November 2026.
# National days are recorded as aggregates, calls and responses; only Paris
# marches with documented local detail are coded as events (Paris academy).
BATCH = "NAT"

# ---------------- sources ----------------
S("vox", "VoxPublic", "Mouvement social 2026 : chronologie des mobilisations et des réponses institutionnelles", None,
  "https://www.voxpublic.org/CHRONOLOGIE-DES-MOBILISATIONS-ET-DES-REPONSES-INSTITUTIONNELLES.html?lang=fr",
  access="Full text read (tool summary)", stype="Civil society organisation", notes="Secondary chronology; figures not checked by VoxPublic.")
S("wiki_soc", "Wikipédia", "Mouvement social d'automne 2026 en France", "2026-11-26",
  "https://fr.wikipedia.org/wiki/Mouvement_social_d'automne_2026_en_France", stype="Encyclopaedia",
  access="Search snippet only; page fetch failed", notes="Lead only; used for start date and contested death toll.")
S("courrier_1oct", "Le Courrier de l'Atlas", "Le mouvement lycéen se durcit et s'étend", "2026-10-02",
  "https://www.lecourrierdelatlas.com/?p=217846")
S("gaz_2oct", "La Gazette France (AFP)", "Le mouvement de blocage des lycées devrait se poursuivre vendredi", "2026-10-02",
  "https://www.lagazettefrance.fr/article/le-mouvement-de-blocage-des-lycees-devrait-se-poursuivre-vendredi", agency="AFP")
S("maireinfo_2oct", "Maire info", "400 établissements scolaires fermés face à l'extension du mouvement lycéen", "2026-10-02",
  "https://www.maire-info.com//400-etablissements-scolaires-fermes-face-à-l'extension-du-mouvement-lyceen-et-la-flambee-de-violences-article2-31137",
  stype="Specialised news")
S("bdt_1oct", "Banque des Territoires", "Rejoint par les étudiants, le mouvement lycéen prend de l'ampleur", "2026-10-01",
  "https://www.banquedesterritoires.fr/rejoint-par-les-etudiants-le-mouvement-lyceen-prend-de-lampleur-et-le-premier-ministre-convoque-une",
  stype="Specialised news")
S("letud_1oct", "L'Etudiant", "Blocus des lycées : des blocages dans une trentaine de facs, selon l'Union étudiante", "2026-10-01",
  "https://www.letudiant.fr/lifestyle/engagement-et-vie-associative/article/blocus-des-lycees-les-universites-rejoignent-le-mouvement-plus-d-un-tiers-des-facs-bloquees-selon-l-union-etudiante.html",
  stype="Education media")
S("cidj_1oct", "CIDJ", "La colère lycéenne gagne les universités", "2026-10-01",
  "https://www.cidj.com/s-engager/la-colere-lyceenne-gagne-les-universites", stype="Public information service")
S("pm_6oct", "Paris Match Belgique (AFP)", "Mouvement lycéen en France: plus de 250.000 manifestants dans les rues", "2026-10-06",
  "https://www.parismatch.be/actualites/monde/2026/10/06/mouvement-lyceen-en-france-plus-de-250000-manifestants-dans-les-rues-la-mobilisation-appelee-a-se-poursuivre-EOPSKOPQAVAJBHRVJAMTH5CY5M/",
  agency="AFP")
S("f24_16oct", "France 24 (AFP)", "Avant les vacances scolaires, cinq questions sur le mouvement lycéen", "2026-10-16",
  "https://www.france24.com/fr/info-en-continu/20261016-avant-les-vacances-scolaires-cinq-questions-sur-le-mouvement-lyc%C3%A9en", agency="AFP")
S("gaz_13oct", "La Gazette France (AFP)", "Les lycéens de nouveau dans la rue, avant un appel à manifester samedi", "2026-10-13",
  "https://www.lagazettefrance.fr/article/les-lyceens-de-nouveau-dans-la-rue-pour-un-acte-v-du-mouvement", agency="AFP")
S("gaz_mineurs", "La Gazette France (AFP)", "Lycées : plusieurs mineurs blessés à la suite d'interventions des forces de l'ordre", "2026-10-05",
  "https://www.lagazettefrance.fr/article/lycees-plusieurs-mineurs-blesses-a-la-suite-d-interventions-des-forces-de-l-ordre", agency="AFP")
S("ps_18igpn", "Public Sénat", "Blocus des lycées : dix-huit enquêtes IGPN ouvertes, l'usage des grenades assourdissantes suspendu", "2026-10-07",
  "https://www.publicsenat.fr/actualites/politique/blocus-des-lycees-dix-huit-enquetes-igpn-ouvertes-lusage-des-grenades-assourdissantes-suspendu",
  stype="Parliamentary broadcaster")
S("ps_36igpn", "Public Sénat", "Mobilisation lycéenne : Laurent Nuñez annonce l'ouverture de 36 enquêtes par l'IGPN", None,
  "https://www.publicsenat.fr/actualites/politique/mobilisation-lyceenne-laurent-nunez-annonce-louverture-de-36-enquetes-par-ligpn-dont-quatre-pour-des-blessures-mutilantes",
  stype="Parliamentary broadcaster")
S("letud_10m", "L'Etudiant", "Mobilisation lycéenne : la jeunesse propose 10 mesures d'urgence", "2026-10-05",
  "https://www.letudiant.fr/lycee/mobilisation-lyceenne-la-jeunesse-propose-10-mesures-d-urgence.html", stype="Education media")
S("letud_19oct", "L'Etudiant (EducPros)", "La mobilisation lycéenne gagne la communauté étudiante", "2026-10-19",
  "https://www.letudiant.fr/educpros/actualite/la-mobilisation-lyceenne-gagne-la-communaute-etudiante.html", stype="Education media")
S("letud_2nov", "L'Etudiant", "Faire des blocus utiles face à la fermeture des facs", "2026-11-02",
  "https://www.letudiant.fr/lifestyle/faire-des-blocus-utiles-face-a-la-fermeture-des-facs-une-nouvelle-forme-de-mobilisation.html",
  stype="Education media")
S("tdn_18oct", "Le Tribunal du Net", "Un manifestant mort boulevard Magenta, 1 200 interpellations, 150 blessés", "2026-10-18",
  "https://www.letribunaldunet.fr/actualites/17-octobre-lendemain-manifestant-mort-boulevard-magenta-bilan.html",
  stype="Online media (low editorial standards)", notes="Figures to be checked against PP communiqués.")
S("i24_17oct", "i24NEWS", "Un homme meurt d'un arrêt cardio-respiratoire pendant la manifestation à Paris", "2026-10-17",
  "https://www.i24news.tv/fr/actu/france/artc-un-homme-meurt-d-un-arret-cardio-respiratoire-pendant-la-manifestation-a-paris")
S("telquel_20oct", "TelQuel", "Paris, une capitale sous le choc au lendemain du 17 octobre", "2026-10-20",
  "https://telquel.ma/2026/10/20/paris-une-capitale-sous-le-choc-au-lendemain-du-17-octobre_2014012")
S("politis_17oct", "Politis", "En images : « Nous sommes le pouvoir », la mobilisation du 17 octobre à Paris", "2026-10-19",
  "https://www.politis.fr/articles/2026/10/reportage-en-images-nous-sommes-le-pouvoir-la-mobilisation-du-17-octobre-a-paris/")
S("euronews_4nov", "Euronews", "France : grève générale le 5 novembre après trois samedis de manifestations", "2026-11-04",
  "https://fr.euronews.com/2026/11/04/france-greve-generale-le-5-novembre-apres-trois-samedis-de-manifestations")
S("wsws_5nov", "WSWS", "La grève du 5 novembre intervient sur fond de mouvement des jeunes", "2026-11-08",
  "https://www.wsws.org/fr/articles/2026/11/08/dnft-n08.html", stype="Political publication (Trotskyist)")
S("cidj_3nov", "CIDJ", "Les lycéens reprennent les blocus, malgré les inquiétudes face à l'avenir", "2026-11-03",
  "https://www.cidj.com/s-engager/s-engager-pour-une-cause/les-lyceens-reprennent-les-blocus-malgre-les-inquietudes-face-a-l-avenir",
  stype="Public information service")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/",
  agency="AFP")
S("gouv_26oct", "info.gouv.fr", "Parcoursup, classes, bourses : ce qui change pour les lycéens et les étudiants", "2026-10-27",
  "https://www.info.gouv.fr/actualite/parcoursup-classes-bourses-ce-qui-change-pour-les-lyceens-et-les-etudiants", stype="Official government")
S("dh_26oct", "DH (AFP)", "Crise lycéenne: les pistes du gouvernement ne désamorcent pas les appels à la mobilisation", "2026-10-26",
  "https://www.dhnet.be/dernieres-depeches/2026/10/26/apres-un-mois-de-crise-lyceenne-le-gouvernement-promet-lundi-des-reponses-tres-concretes-PQCA73EZPRDMZNK4AFE36VWDAY/",
  agency="AFP")
S("men_5nov", "Ministère de l'Éducation nationale", "Mouvement social du jeudi 5 novembre 2026", "2026-11-05",
  "https://www.education.gouv.fr/mouvement-social-du-jeudi-5-novembre-2026-506652", stype="Official government")
S("altplus", "Actu Alt Plus", "Prochaine manifestation lycéenne : jeudi 26 novembre 2026", "2026-11-25",
  "https://www.actu-alt-plus.com/idees-solutions/prochaine-manifestation-lyceenne-26-novembre-2026-blocus/44431/",
  stype="Online media", notes="Low-to-medium reliability; used only for the call and the absence of official counts.")
S("eur_4oct", "Euronews", "Mobilisation lycéenne en France : 400 à 500 établissements fermés", "2026-10-04",
  "https://fr.euronews.com/2026/10/04/mobilisation-lyceenne-en-france-400-a-500-etablissements-fermes-totalement-ou-partiellemen")
S("lcp_2oct", "LCP", "Lycées bloqués: interdiction de manifester autour des 400 établissements fermés vendredi", "2026-10-02",
  "https://lcp.fr/actualites/lycees-bloques-interdiction-de-manifester-autour-des-400-etablissements-fermes-vendredi",
  stype="Parliamentary broadcaster")
S("lpj_2oct", "Le Petit Journal (AFP)", "Blocage des lycées: un vendredi sous haute tension, les syndicats reçus par le ministre", "2026-10-02",
  "https://lepetitjournal.com/expat-politique/actualites/blocage-des-lycees-un-vendredi-sous-haute-tension-les-syndicats-recus-par-le-ministre-454985",
  agency="AFP")

# ---------------- Paris national marches (local events) ----------------
E("par_6oct", "2026-10-06", "Acte III: national youth march in Paris, part of about thirty demonstrations nationwide.",
  "pm_6oct", "dont 56.000 à Paris, selon le ministère de l'Intérieur", typ="DEM", cat="B", mun="Paris",
  part=(("Total participants", "56.000 à Paris", "Ministère de l'Intérieur", 56000),),
  orgs=(("USL", "Calling organisation"), ("UE", "Calling organisation")), status="Directly documented by one identifiable source",
  demands=("resources", "parcoursup"))
E("par_13oct", "2026-10-13", "Acte V: student and lycée march in Paris from place d'Italie towards the Invalides.",
  "gaz_13oct", "lycéens et étudiants sont de nouveau massivement descendus dans la rue", typ="DEM", cat="A", mun="Paris",
  orgs=(("UE", "Calling organisation"),), notes="Route from AFP announcement; size in Paris not retrieved.")
E("par_17oct", "2026-10-17", "Paris march against the high cost of living joined by lycéens, students and former gilets jaunes; clashes around place de la République, looting and fires; at least one death reported.",
  "politis_17oct", "de très nombreux jeunes sont présents ce 17 octobre à Paris", typ="DEM", cat="C", mun="Paris", mov="MOV_00003",
  place="Place de la République and route", status="Independently corroborated",
  more=(("i24_17oct", "Event_Summary", "Un homme est mort samedi 17 octobre à Paris après avoir fait un malaise"),),
  orgs=(("GJ", "Participating movement"), ("CGT", "Participating organisation")), demands=("vie_chere", "resources"))
E("par_5nov", "2026-11-05", "General strike day: Paris march with lycéen and student contingents.",
  "wsws_5nov", "575 000, dont 65 000 à Paris, selon le ministère de l'Intérieur", typ="DEM", cat="C", mun="Paris", mov="MOV_00004",
  part=(("Total participants", "65 000 à Paris", "Ministère de l'Intérieur", 65000), ("Total participants", "350 000 à Paris", "CGT", 350000)),
  orgs=(("INTERSYNDICALE", "Calling coalition"), ("USL", "Joined call")), demands=("vie_chere",))
E("par_10nov", "2026-11-10", "Strike day of students, lycéens and teachers: march in Paris.",
  "vox", "Entre 6 000 et 10 000 personnes défilent à Paris", typ="DEM", cat="B", mun="Paris",
  part=(("Total participants", "Entre 6 000 et 10 000", "Not specified (VoxPublic summary)"),),
  notes="Figures from a secondary chronology; authority of each bound not given.")

INC("par_17oct", "2026-10-17", "Fatalities", "Death during demonstration",
    "Death of a man during the Paris demonstration; police prefecture reported cardio-respiratory arrest.",
    "Unknown", "Other demonstrators", "i24_17oct", "il aurait été victime d'un arrêt cardio-respiratoire",
    status="Disputed", disputed="Disputed: cause and number of deaths differ between sources")
INC("par_17oct", "2026-10-17", "Looting", "Looting", "Shops looted and set on fire near République and Les Halles.",
    "Unidentified individuals", "Commercial premises", "vox", "Des magasins et bâtiments publics sont dégradés",
    status="Independently corroborated")
CON("par_17oct", "Fatalities", "Morts: 2 manifestants (Paris, 17 octobre)", "wiki_soc", value=2, pop="Other demonstrators",
    status="Disputed", notes="Encyclopaedia infobox; one death elsewhere attributed to cardiac arrest.")
CON("par_17oct", "Fatalities", "Un manifestant mort boulevard Magenta", "tdn_18oct", value=1, pop="Other demonstrators", status="Disputed")
CON("par_17oct", "Arrests", "855 interpellés à Paris", "tdn_18oct", value=855, pop="Unknown", status="Unverified",
    notes="Low-reliability outlet; check PP communiqué.")

# ---------------- national aggregates ----------------
A = AGG
A("2026-10-01", "2026-10-01", "National", "France", "Establishments affected", "1 027 établissements ... dont 222 blocages", "Ministère de l'Intérieur", "courrier_1oct", value=1027, notes="222 blockades")
A("2026-10-01", "2026-10-01", "National", "France", "Arrests", "1 949 personnes ont été interpellées", "Ministère de l'Intérieur", "courrier_1oct", value=1949)
A("2026-10-01", "2026-10-01", "National", "France", "Persons injured: police and gendarmes", "305 policiers et gendarmes blessés", "Ministère de l'Intérieur", "courrier_1oct", value=305)
A("2026-10-01", "2026-10-01", "Region", "Île-de-France", "Lycées disrupted", "plus de 200 lycées étaient perturbés", "Région Île-de-France", "courrier_1oct", vmin=200, notes="About fifty with violence, clashes or damage")
A("2026-10-01", "2026-10-01", "National", "France", "Lycée actions (morning)", "340 actions ... 169 blocages", "Police reports", "bdt_1oct", value=340)
A("2026-10-01", "2026-10-01", "National", "France", "Universities blockaded", "29 universités étaient concernées par un blocus", "Union étudiante", "letud_1oct", value=29)
A("2026-10-01", "2026-10-01", "National", "France", "Lycées blockaded (claim)", "plus de 640 lycées bloqués", "Union étudiante", "cidj_1oct", vmin=640)
A("2026-09-17", "2026-10-01", "National", "France", "Persons injured: education staff (cumulative)", "235 personnes de l'Éducation nationale ont été blessées", "Ministère de l'Éducation nationale", "courrier_1oct", value=235)
A("2026-10-02", "2026-10-02", "National", "France", "Lycées closed as safety measure", "près de 400 des 3 700 lycées", "Ministère de l'Éducation nationale", "lpj_2oct", value=400)
A("2026-10-01", "2026-10-01", "National", "France", "Lycées with severe damage (cumulative)", "plus d'une centaine de lycées ont connu des dégradations sévères", "Ministère de l'Éducation nationale", "maireinfo_2oct", vmin=100)
A("2026-09-28", "2026-10-02", "National", "France", "Arrests (cumulative)", "près de 5 000 personnes depuis lundi", "Ministère de l'Intérieur", "eur_4oct", value=5000)
A("2026-09-17", "2026-10-05", "National", "France", "Persons injured: students (cumulative)", "215 élèves ont été blessés", "Matignon", "gaz_mineurs", value=215)
A("2026-09-17", "2026-10-05", "National", "France", "Persons injured: police and gendarmes (cumulative)", "715 policiers ou gendarmes", "Ministère de l'Intérieur", "gaz_mineurs", value=715)
A("2026-09-17", "2026-10-05", "National", "France", "IGPN investigations (cumulative)", "Dix enquêtes de l'IGPN", "Ministère de l'Intérieur", "gaz_mineurs", value=10)
A("2026-09-17", "2026-10-07", "National", "France", "IGPN investigations (cumulative)", "l'IGPN avait été saisie de 18 enquêtes", "Ministre de l'Intérieur", "ps_18igpn", value=18)
A("2026-09-17", None, "National", "France", "IGPN investigations (cumulative)", "36 enquêtes ... dont quatre pour des « blessures mutilantes »", "Ministre de l'Intérieur", "ps_36igpn", value=36, notes="Date of statement not retrieved")
A("2026-10-06", "2026-10-06", "National", "France", "Demonstrators", "Quelque 256.000 manifestants", "Ministère de l'Intérieur", "pm_6oct", value=256000)
A("2026-10-06", "2026-10-06", "National", "France", "Demonstrators (range across sources)", "entre 266.000 et 450.000 personnes selon les sources", "Ministère / organisations", "f24_16oct", vmin=266000, vmax=450000, notes="Lower bound differs from the 256,000 reported the same day")
A("2026-10-13", "2026-10-13", "National", "France", "Demonstrators (range across sources)", "entre 161.500 et 480.000 manifestants", "Ministère / organisations", "f24_16oct", vmin=161500, vmax=480000)
A("2026-10-13", "2026-10-13", "National", "France", "Lycées closed", "214 fermetures d'établissements scolaires, contre \"800 mardi\" 6 octobre", "Ministère de l'Éducation nationale", "gaz_13oct", value=214, notes="800 closures on 6 Oct, peak")
A("2026-10-13", "2026-10-13", "National", "France", "Higher-education establishments disrupted", "environ 35% des établissements", "Gouvernement", "f24_16oct", notes="Union étudiante claimed 90% blocked or closed")
A("2026-10-13", "2026-10-13", "National", "France", "Universities blocked or closed (claim)", "90% des universités étaient \"bloquées\" ou \"fermées\"", "Union étudiante", "letud_19oct")
A("2026-10-26", "2026-10-26", "National", "France", "Higher-education establishments disrupted", "entre 25 et 40% d'établissements perturbés", "Ministre de l'Enseignement supérieur", "letud_2nov", vmin=25, vmax=40)
A("2026-10-17", "2026-10-17", "National", "France", "Demonstrators (range across sources)", "entre 550 000 et 800 000 personnes selon la police et les organisateurs", "Police / organisateurs", "telquel_20oct", vmin=550000, vmax=800000)
A("2026-10-31", "2026-10-31", "National", "France", "Demonstrators", "320 000 personnes, dont 70 000 à Paris", "Ministère de l'Intérieur", "euronews_4nov", value=320000)
A("2026-11-03", "2026-11-03", "National", "France", "Lycées blockaded (claim)", "plus de 500 lycées et 50 campus ont été bloqués", "Union syndicale lycéenne", "cidj_3nov", vmin=500)
A("2026-11-03", "2026-11-03", "National", "France", "Lycées blockaded (claim contesting official figures)", "500 établissements bloqués", "Union syndicale lycéenne", "dh_3nov", value=500, notes="Official figures not in snippet")
A("2026-11-05", "2026-11-05", "National", "France", "Demonstrators", "575 000, dont 65 000 à Paris", "Ministère de l'Intérieur", "wsws_5nov", value=575000, notes="CGT: 1.6 million")
A("2026-11-05", "2026-11-05", "National", "France", "Strike rate, second-degree staff", "Moyenne pondérée 2nd degré :13,53 %", "Ministère de l'Éducation nationale", "men_5nov", value=13.53)
A("2026-11-07", "2026-11-07", "National", "France", "Demonstrators (range)", "entre 146 000 et 250 000 manifestant·es", "Not specified (VoxPublic summary)", "vox", vmin=146000, vmax=250000)
A("2026-11-10", "2026-11-10", "National", "France", "Lycées blocked; higher education", "49 lycées et au moins 25 % des établissements du supérieur", "Not specified (VoxPublic summary)", "vox", value=49)
A("2026-11-14", "2026-11-14", "National", "France", "Demonstrators (range)", "entre 106 000 et 200 000 personnes", "Not specified (VoxPublic summary)", "vox", vmin=106000, vmax=200000)
A("2026-11-21", "2026-11-21", "National", "France", "Demonstrators (range)", "entre 80 000 et 150 000 personnes", "Not specified (VoxPublic summary)", "vox", vmin=80000, vmax=150000)
A("2026-11-15", "2026-11-25", "National", "France", "Official count of blockaded lycées", "Aucun décompte officiel des lycées bloqués", "Government (as reported)", "altplus", notes="Government speaks of a very limited number of establishments")

# ---------------- calls ----------------
CALL("2026-09-29", "USL", "Union syndicale lycéenne", "Communiqué", "2026-10-01", "Calls for blockades to continue on Thursday 1 Oct (acte II)", "gaz_2oct")
CALL("2026-10-02", "USL", "Lycée representatives after Élysée meeting", "Public statement", "2026-10-06", "Continue mobilization; march on Tuesday 6 Oct", "letud_1oct")
CALL("2026-10-05", "UE", "Union étudiante with USL, UNEF, FAGE, Solidaires", "Platform", None, "Ten emergency measures as basis for talks", "letud_10m", quote="10 propositions d'urgence pour la jeunesse")
CALL("2026-10-13", None, "Youth organisations", "Public statement", "2026-10-17", "Join Saturday demonstrations against the high cost of living", "gaz_13oct")
CALL("2026-10-21", "INTERSYNDICALE", "Seven trade union confederations", "Joint call", "2026-11-05", "General strike on 5 Nov after failed talks at Matignon", "vox")
CALL("2026-10-31", "USL", "USL and Union étudiante", "Joint call", "2026-11-03", "Block establishments on Tuesday and Thursday", "vox")
CALL("2026-10-31", "LYCEENS", "Les Lycéens !", "Call", "2026-11-02", "Blockades from Monday", "vox")
CALL("2026-11-16", "CNL", "Coordination nationale lycéenne", "Call (relayed by NPA Jeunes révolutionnaires)", "2026-11-26", "New massive day of lycée and student mobilization", "altplus",
     quote="une nouvelle journée massive de mobilisation lycéenne et étudiante")

# ---------------- official and public responses ----------------
RESP("2026-09-30", "MEN", "Édouard Geffray", "Announces a consultation platform for lycéens", "vox")
RESP("2026-10-01", "MATIGNON", "Sébastien Lecornu", "Convenes a crisis cell at the Interior ministry", "bdt_1oct")
RESP("2026-10-01", "MININT", "Ministère de l'Intérieur", "All prefects ban gatherings near lycées closed on Friday", "gaz_2oct", quote="Tous les préfets ont pris jeudi soir des arrêtés d'interdiction de manifester")
RESP("2026-10-02", "MININT", "Ministère de l'Intérieur", "Same instruction given in every department", "lcp_2oct", quote="Dans tous les départements, la même consigne a été donnée")
RESP("2026-10-01", "PREFECTURE", "Prefects of Loire, Bas-Rhin, Yvelines, Vosges", "Bans on gatherings near lycées; drone surveillance authorised in Bas-Rhin", "vox")
RESP("2026-10-05", "TA", "Administrative courts of Strasbourg, Nancy, Toulouse, Lyon", "Suspend several prefectoral bans (5 to 7 Oct)", "vox")
RESP("2026-10-07", "MININT", "Laurent Nuñez", "Suspends stun grenades for the lycée movement after the Lens injury", "ps_18igpn")
RESP("2026-10-16", "MININT", "Laurent Nuñez", "All intermediate weapons may be used again in case of serious urban violence", "vox")
RESP("2026-10-19", "MATIGNON", "Sébastien Lecornu", "Partial curfews in Lille, Douai, Denain, Wattignies and parts of Paris; 200 investigators on looting", "vox")
RESP("2026-10-23", "ELYSEE", "Emmanuel Macron", "Receives lycée representatives; acknowledges need for a deep overhaul of Parcoursup", "vox")
RESP("2026-10-26", "MATIGNON", "Lecornu, Geffray, Baptiste", "Parcoursup replaced in 2028; 28 pupils max in seconde; 15,000 places in higher education", "gouv_26oct",
     quote="28 élèves maximum par classe de seconde à partir de la rentrée 2027")
RESP("2026-10-26", "USL", "USL, UE, UNEF, FAGE", "Announcements judged insufficient; calls to continue", "dh_26oct")
RESP("2026-10-28", None, "Sénat", "Adopts the 'casseurs-payeurs' bill (229 to 105)", "vox")
RESP("2026-11-09", "MATIGNON", "Government", "SMIC +1.6% from 1 Dec, fuel bonus extended (social conference)", "vox")
RESP("2026-11-20", None, "Sénat", "Final adoption of presumption of self-defence for police ('permis de tuer' bill)", "vox")

SEARCH("mouvement lycéen chronologie octobre novembre 2026", "National", "Sept-Nov", 10, 9, 0)
SEARCH("blocus lycées novembre 2026 mobilisation", "National", "Nov", 19, 10, 0)
SEARCH("manifestation contre la vie chère lycéens étudiants 2026", "National", "Oct-Nov", 17, 10, 1)
SEARCH("universités bloquées Union étudiante octobre 2026", "National", "Oct", 17, 9, 0)
SEARCH("lycéens blocus 24 novembre 2026", "National", "Nov", 9, 3, 0, notes="Extended search")
SEARCH("17 octobre 2026 manifestation vie chère morts Paris lycéens", "Paris", "17 Oct", 12, 7, 1)
SEARCH("acte V 13 octobre 2026 lycées bloqués interpellations ministère bilan", "National", "Oct", 17, 10, 0)
SEARCH("6 octobre 2026 manifestation lycéenne bilan blessés interpellations Lens main arrachée", "National", "Oct", 18, 12, 0)
SEARCH("17 octobre 2026 deux morts Paris manifestation République", "Paris", "17 Oct", 16, 9, 0)
SEARCH("5 novembre 2026 grève générale lycéens étudiants manifestants ministère Intérieur", "National", "Nov", 17, 9, 1)
SEARCH("IGPN 18 enquêtes mouvement lycéen œil blessé main arrachée mâchoire", "National", "Oct", 18, 9, 0)
SEARCH("26 octobre 2026 annonces lycéens Parcoursup remplacé 28 élèves seconde réaction USL", "National", "Oct", 17, 8, 0)
