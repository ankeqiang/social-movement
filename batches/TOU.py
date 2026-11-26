# Académie de Toulouse (31, 09, 12, 32, 46, 65, 81, 82). First pass, Toulouse area only.
BATCH = "TOU"

S("khal", "Khaleej Times (AFP)", "New clashes erupt as protests disrupt over 560 French schools", "2026-10-02",
  "https://www.khaleejtimes.com/world/europe/clashes-erupt-protests-disrupt-french-schools?amp=1")
S("aj_2oct", "Al Jazeera (Reuters photo)", "Protests shutter hundreds of French schools as violence flares", "2026-10-02",
  "https://www.aljazeera.com/amp/news/2026/10/2/protests-shutter-hundreds-of-french-schools-as-violence-flares")
S("heart", "Heart (Sky News)", "Hundreds of French schools to stay closed after violent student protests", "2026-10-02",
  "https://www.heart.co.uk/news/uk-world/french-schools-set-alight-by-students-in-viol/")
S("letud_ps", "L'Etudiant", "Mobilisation lycéenne : derrière les annonces sur Parcoursup, peu de nouveautés et beaucoup de flou", "2026-10-28",
  "https://www.letudiant.fr/etudes/parcoursup/parcoursup-2027-derriere-les-annonces-peu-de-nouveautes-et-beaucoup-de-flou.html", stype="Education media")
S("gaz_2nov", "La Gazette France (AFP)", "Nouvel appel à bloquer facs et lycées avec la grève de jeudi en ligne de mire", "2026-11-02",
  "https://www.lagazettefrance.fr/article/nouvel-appel-a-bloquer-facs-et-lycees-avec-la-greve-de-jeudi-en-ligne-de-mire", agency="AFP")
S("lpj_2nov", "Le Petit Journal (AFP)", "Crise dans l'éducation: des lycées bloqués à l'aube d'une semaine de mobilisation", "2026-11-02",
  "https://lepetitjournal.com/expat-politique/actualites/crise-dans-leducation-des-lycees-bloques-laube-dune-semaine-de-mobilisation-457749", agency="AFP")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/", agency="AFP")
S("eur_tourne", "Euronews", "Incendie, tirs de mortiers... Un lycée près de Toulouse endommagé en marge des manifestations", "2026-11-05",
  "https://fr.euronews.com/2026/11/05/incendie-tirs-de-mortiers-un-lycee-pres-de-toulouse-endommage-en-marge-des-manifestations")
S("f3", "France 3 Régions", "Mobilisation des lycéens : toute l'actualité en région (page thématique)", "2026-11-24",
  "https://france3-regions.franceinfo.fr/societe/education/blocage-des-lycees", stype="Public regional TV (topic page)")

E("tls_1oct", "2026-10-01", "Toulouse lycée protest: police used tear gas; protesters gave each other eye drops; clashes with police (AFP images).",
  "khal", "protesters administered eye drops to each other after police used tear gas", typ="DEM", mun="Toulouse")
INT("tls_1oct", "2026-10-01", "Reported use of tear gas", "Police used tear gas.", "khal", "after police used tear gas")
E("deodat_2oct", "2026-10-02", "Bins burnt outside lycée Déodat-de-Séverac; CRS detained a protester; police made further arrests.",
  "aj_2oct", "French CRS riot police detain a protester outside the Lycee Deodat-de-Severac", ins=("Deodat de Severac", "Toulouse"),
  status="Independently corroborated", more=(("heart", "Event_Summary", "showed bins on fire and police making more arrests"),))
INT("deodat_2oct", "2026-10-02", "Arrests and detentions", "CRS detained protesters.", "aj_2oct", "French CRS riot police detain a protester", force="Police (CRS)")
INC("deodat_2oct", "2026-10-02", "Material damage", "Fire affecting refuse containers", "Bins on fire.", "Unknown", "Public property", "heart", "bins on fire")
E("tls_24oct", "2026-10-24", "Demonstrators against Parcoursup marched in Toulouse on the second Saturday against the high cost of living.",
  "letud_ps", "Des manifestants contre Parcoursup à Toulouse, le 24 octobre 2026", typ="DEM", cat="C", mun="Toulouse", demands=("parcoursup", "vie_chere"), mov="MOV_00003",
  status="Directly documented by one identifiable source")
E("sernin_2nov", "2026-11-02", "Bins and placards outside lycée Saint-Sernin on the first day back after the holidays.", "gaz_2nov",
  "Des poubelles et des pancartes devant le lycée Saint-Sernin à Toulouse", ins=("UAI:0310041B",), status="Directly documented by one identifiable source")
AGG("2026-11-02", "2026-11-02", "Municipality", "Toulouse", "Establishments blocked", "au moins sept établissements étaient bloqués, a constaté l'AFP", "Journalists (AFP)", "lpj_2nov", vmin=7)
E("lautrec_3nov", "2026-11-03", "Students with placards outside lycée Toulouse-Lautrec; gendarmes checked pupils' bags at the entrance.", "dh_3nov",
  "Des gendarmes contrôlent les sacs de lycéens devant l'établissement Toulouse-Lautrec", ins=("Toulouse Lautrec", "Toulouse"), typ="RAL",
  status="Directly documented by one identifiable source")
INT("lautrec_3nov", "2026-11-03", "Police deployment (bag checks)", "Gendarmes checked pupils' bags at the entrance.", "dh_3nov", "Des gendarmes contrôlent les sacs de lycéens", force="Gendarmerie")
E("tourne_5nov", "2026-11-05", "About thirty masked people dressed in black entered a lycée in Tournefeuille around 8 am and fired mortars inside the building.",
  "eur_tourne", "Une trentaine de personnes masquées et habillées en noir se sont introduites dans un lycée", typ="RIOT", mun="Tournefeuille", time="08:00",
  notes="Intrusion by masked group; relation to students not established. School not named in snippet.")
INC("tourne_5nov", "2026-11-05", "Material damage", "Fire affecting educational institution", "Mortars fired inside the school; fire and damage.", "Unidentified individuals",
    "Educational institution", "eur_tourne", "avant de tirer des mortiers d'artifice à l'intérieur de l'établissement")
E("scpo_23nov", "2026-11-23", "General assembly of Sciences Po Toulouse students voted to lift the blockade of the school, which reopened on 24 November; mobilization continues.",
  "f3", "les étudiants lèvent le blocage, pas la mobilisation", typ="CAM", ins=("Institut d'etudes politiques de Toulouse", "Toulouse"),
  notes="Start date of the blockade not retrieved.")
CON("scpo_23nov", "End of blockade", "Sciences Po Toulouse rouvre mardi", "f3")

SEARCH("Toulouse lycées bloqués octobre 2026 Saint-Sernin Toulouse-Lautrec Mirail interpellations", "31", "Oct-Nov", 19, 7, 7)
COVER("Occitanie", "Haute-Garonne", "Toulouse", 1, 9, 7, "Partial", "La Dépêche not searched; Mirail and Paul-Sabatier universities not found; 7 Oct TA Toulouse suspension in NAT")
COVER("Occitanie", "Other departments of the academy", "Toulouse", 0, 0, 0, "Not searched", "No search")
