# Extension batch: Créteil after 30 Sept, private lycées, extra regional events, 29 Sept university blockades,
# national aggregates not yet in NAT.
BATCH = "EXT"

S("gettyfeed", "Sinclair stations (Getty Images captions)", "Photos: French students clash with police amid school protests", "2026-10-01",
  "https://news3lv.com/news/nation-world/photos-french-students-clash-with-police-amid-school-protests-france", stype="Photo agency captions (syndicated)")
S("gettyfeed2", "Sinclair stations (Getty Images captions)", "Photos: French students clash with police amid school protests", "2026-10-01",
  "https://katu.com/news/nation-world/photos-french-students-clash-with-police-amid-school-protests-france", stype="Photo agency captions (syndicated)")
S("sud_1oct", "Sud Radio (AFP)", "Blocage des lycées : Matignon condamne des « violences urbaines » et incrimine LFI", "2026-10-01",
  "https://www.sudradio.fr/societe/blocage-des-lycees-matignon-condamne-des-violences-urbaines-et-incrimine-lfi", agency="AFP")
S("ahram", "Ahram Online (AFP)", "In Photos: French school protests spread as fires, blockades deepen unrest", "2026-10-01",
  "https://english.ahram.org.eg/News/577984.aspx")
S("gaz_eluard", "La Gazette France (AFP)", "Rassemblement contre la « répression policière et administrative » dans un lycée en grève à Saint-Denis", None,
  "https://www.lagazettefrance.fr/article/rassemblement-contre-la-repression-policiere-et-administrative-dans-un-lycee-en-greve-a-saint-denis", agency="AFP",
  notes="Publication date not visible in snippet (after 2 Nov).")
S("letud_prive", "L'Etudiant", "Dans les lycées privés aussi, les élèves se mobilisent", "2026-10-21",
  "https://www.letudiant.fr/lycee/beaucoup-de-gens-etaient-choques-qu-on-fasse-le-blocus-dans-un-etablissement-aussi-strict-ces-eleves-en-lycee-prive-se-mobilisent.html",
  stype="Education media")
S("eur_8oct", "Euronews", "Des lycéens affrontent la police alors que les blocages se poursuivent", "2026-10-08",
  "https://fr.euronews.com/2026/10/08/des-lyceens-affrontent-la-police-alors-que-les-blocages-se-poursuivent")
S("sud_30", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi", "2026-09-30",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi", agency="AFP")
S("sud_14oct", "Sud Radio (AFP)", "Mobilisation des lycéens : blocages et appel à manifester avec les gilets jaunes", "2026-10-14",
  "https://www.sudradio.fr/societe/toujours-des-blocages-de-lycees-au-lendemain-de-la-cinquieme-journee-de-mobilisation", agency="AFP")
S("gaz_29", "La Gazette France (AFP)", "Blocus des lycées : Geffray dénonce des « violences inqualifiables », les lycéens maintiennent la pression", "2026-09-29",
  "https://www.lagazettefrance.fr/article/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP")
S("sud_28", "Sud Radio (AFP)", "Blocus des lycées : le gouvernement dénonce des « violences urbaines »", "2026-09-28",
  "https://www.sudradio.fr/societe/blocus-des-lycees-nunez-denonce-des-violences-urbaines-bras-de-fer-entre-lfi-et-le-gouvernement", agency="AFP")
S("eur_3nov", "Euronews", "Des lycées et des universités bloqués en amont de l'appel à la grève générale", "2026-11-03",
  "https://fr.euronews.com/2026/11/03/des-lycees-et-des-universites-bloques-en-amont-de-lappel-a-la-greve-generale")
S("brut_5oct", "Brut (AFP)", "Cours suspendus dans 400 à 500 lycées lundi, annonce le ministre de l'Éducation nationale", "2026-10-03",
  "https://www.brut.media/fr/articles/cours-suspendus-dans-400-a-500-lycees-lundi-enonce-le-ministre-de-l-education-nationale", agency="AFP")
# Créteil after 30 Sept
E("corbusier_aub_1oct", "2026-10-01", "Students marched through Aubervilliers; clashes with police near lycée Le Corbusier; police fired tear gas; a burning barricade in front of the school.",
  "gettyfeed", "French students clash with police near Lycée Le Corbusier", typ="DEM", ins=("UAI:0930117X",), status="Independently corroborated",
  more=(("sud_1oct", "Event_Summary", "une barricade en feu pendant la mobilisation lycéenne devant le lycée Le Corbusier"),))
INT("corbusier_aub_1oct", "2026-10-01", "Reported use of tear gas", "Police fired tear gas towards students.", "gettyfeed", "Police fire tear gas towards French students")
INC("corbusier_aub_1oct", "2026-10-01", "Material damage", "Fire (barricade)", "Burning barricade in front of the school.", "Unknown", "Public property",
    "sud_1oct", "une barricade en feu")
E("suger_1oct", "2026-10-01", "Police guarded the entrance of lycée Suger as students protested.", "gettyfeed2",
  "French police guard the entrance to Lycée Suger high school as students stage protests", ins=("UAI:0932121A",), typ="RAL",
  status="Directly documented by one identifiable source")
INT("suger_1oct", "2026-10-01", "Police deployment", "Police guarded the school entrance.", "gettyfeed2", "French police guard the entrance to Lycée Suger")
RESP("2026-10-01", "MAIRIE", "Bally Bagayoko (mayor of Saint-Denis)", "Defended visiting protesters outside Paul-Éluard as an elected official's duty",
     "ahram", quote="It is the place of an elected official")
E("eluard_13oct", "2026-10-13", "Lycée Paul-Éluard blocked by students, with police outside.", "gaz_eluard",
  "Des policiers devant le lycée Paul-Eluard à Saint-Denis", ins=("UAI:0930125F",),
  status="Directly documented by one identifiable source")
E("eluard_strike_2nov", "2026-11-02", "Nearly half of the staff of lycée Paul-Éluard voted a renewable strike.", "gaz_eluard",
  "près de la moitié du personnel de ce lycée a voté une grève", typ="TST", cat="B", ins=("UAI:0930125F",),
  notes="Later a rally of a few hundred at Saint-Denis town hall against 'répression policière et administrative' (Sunday, date not given).")
REL("eluard_13oct", "eluard_strike_2nov", "Continuation", "Staff join after student blockades", "E1", "Same school")
E("ledoux_vin", "2026-10-01", "Blockade of lycée Claude-Nicolas-Ledoux in Vincennes from 1 to 6 October; the head reportedly filmed participants and threatened sanctions.",
  "letud_prive", "qui a été bloqué du 1er au 6 octobre", ins=("UAI:0940822H",), end="2026-10-06",
  notes="L'Etudiant calls it a private lycée; the registry lists Claude-Nicolas-Ledoux in Vincennes as public. To verify.")
CON("ledoux_vin", "Threat of disciplinary sanction", "en les menaçant de sanctions", "letud_prive", authority="Head of establishment", status="Reported by one identifiable source")
# Paris and Lille private
E("hboucher_8oct", "2026-10-08", "Students danced and chanted facing police outside the blocked lycée Hélène-Boucher; police pushed the crowd back, used tear gas and dismantled a barricade.",
  "eur_8oct", "Les forces de l'ordre refoulent la foule, utilisent des gaz lacrymogènes", ins=("UAI:0750714U",))
INT("hboucher_8oct", "2026-10-08", "Forced dispersal and barricade removal", "Crowd pushed back, tear gas, barricade dismantled.", "eur_8oct",
    "démontent une barricade dressée par les élèves")
E("stremi_roubaix", "2026-10-12", "Blockade of the private lycée Saint-Rémi in Roubaix during the week before the autumn holidays.", "letud_prive",
  "ont participé au blocus de leur établissement la semaine précédant les vacances", ins=("UAI:0592921E",), prec="week", end="2026-10-16")
# Rennes, Nantes, Montpellier
E("stvincent_rennes_8oct", "2026-10-08", "Bins on fire near lycée Saint-Vincent Providence before firefighters arrived.", "eur_8oct",
  "des poubelles en feu sont visibles près du lycée Saint-Vincent Providence", ins=("UAI:0350776D",))
INC("stvincent_rennes_8oct", "2026-10-08", "Material damage", "Fire affecting refuse containers", "Bins on fire.", "Unknown", "Public property",
    "eur_8oct", "des poubelles en feu")
E("guisthau_30", "2026-09-30", "New blockade of lycée Guist'hau; the head cancelled classes; the prefecture reported several blockades around Rennes.", "sud_30",
  "le proviseur du lycée Guist'hau a annoncé ... l'annulation des cours après un nouveau blocage", ins=("Guist'hau", "Nantes"))
CON("guisthau_30", "Cancellation of classes", "l'annulation des cours", "sud_30", authority="Head of establishment")
E("mtp_13oct", "2026-10-13", "Lycéen demonstration in Montpellier on acte V.", "sud_14oct", "Manifestation de lycéens le 13 octobre 2026 à Montpellier", typ="DEM", mun="Montpellier",
  status="Directly documented by one identifiable source")
# Universities, 29 Sept
for k, frag, ins in (("uca_29", "Université Clermont Auvergne", ("UAI:0632084Y",)),
                     ("poitiers_29", "Université de Poitiers", ("UAI:0860856N",)),
                     ("tls2_29", "Toulouse 2", ("UAI:0311383K",)),
                     ("tls3_29", "Toulouse 3", ("UAI:0313218E",)),
                     ("scpolyon_29", "Sciences Po Lyon", ("UAI:0690173N",))):
    E(k, "2026-09-29", f"{frag} reported blocked in the morning, according to the Union étudiante.", "gaz_29",
      "Les universités de Clermont-Ferrand, Poitiers, Toulouse 2 et Toulouse 3", typ="UBL", ins=ins,
      status="Reported by one identifiable source", notes="Claim by Union étudiante." + (" Toulouse 3 (Paul-Sabatier) is now part of Université de Toulouse; UAI of the merged university used." if k == "tls3_29" else ""))
# National aggregates not in NAT
AGG("2026-09-28", "2026-09-28", "National", "France", "Arrests near lycées", "164 interpellations aux abords des lycées", "Ministère de l'Intérieur", "sud_28", value=164)
AGG("2026-09-17", "2026-10-03", "National", "France", "Establishments burnt or ransacked (cumulative)", "24 établissements scolaires ont été « incendiés ou saccagés »",
    "Ministère de l'Éducation nationale", "brut_5oct", value=24)
AGG("2026-11-03", "2026-11-03", "National", "France", "Disruptions (morning)", "15 % des établissements supérieurs et environ 1 % des lycées", "Not specified (Euronews)", "eur_3nov",
    notes="Compare USL claim of 500 lycées the same day")

SEARCH("lycée Aubervilliers Saint-Denis blocus octobre 2026 police", "93", "Oct", 16, 6, 4)
SEARCH("blocus lycée Clermont-Ferrand Dijon Poitiers Limoges octobre 2026", "63, 21, 86, 87", "Oct", 18, 2, 5, notes="Only national mentions; Dijon and Limoges nothing for 2026")
SEARCH("mobilisation lycéenne 26 novembre 2026 appel blocage", "National", "Nov", 18, 4, 1, notes="No call for 26 Nov found")
SEARCH("blocus lycée Montpellier Amiens Caen octobre 2026", "34, 80, 14", "Oct", 19, 3, 1, notes="Montpellier Clemenceau and Joffre mentioned only for testimonies; Amiens nothing")
COVER("Île-de-France", "Seine-Saint-Denis (after 30 Sept)", "Créteil", 1, 3, 4, "Partial", "Gutenberg, Paris 8 and 15 Oct events not yet retrieved")
COVER("Bourgogne-Franche-Comté", "Saône-et-Loire", "Dijon", 1, 1, 1, "Insufficient", "Rural mobilization in Cluny (about fifty people) and Louhans reported by L'Etudiant on 12 Nov without dates; not coded as events")
COVER("Nouvelle-Aquitaine", "Vienne", "Poitiers", 1, 1, 1, "Insufficient", "University blockade claim only")
COVER("Auvergne-Rhône-Alpes", "Puy-de-Dôme", "Clermont-Ferrand", 1, 2, 1, "Insufficient", "University claim; head teacher assaulted 1 Oct (AFP, no school named)")
COVER("Hauts-de-France", "Somme, Aisne, Oise", "Amiens", 1, 0, 0, "Insufficient", "No 2026 result")
COVER("Nouvelle-Aquitaine", "Haute-Vienne, Corrèze, Creuse", "Limoges", 1, 0, 0, "Insufficient", "No 2026 result")
COVER("Corse", "2A, 2B", "Corse", 0, 0, 0, "Not searched", "No search")
