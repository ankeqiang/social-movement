# Académie d'Aix-Marseille (13, 84, 04, 05). First pass, Marseille only.
BATCH = "AIX"

S("mim_1oct", "Made in Marseille", "Mobilisation lycéenne : importants incidents à Marseille", "2026-10-01",
  "https://madeinmarseille.net/?p=211785", stype="Local online media")
S("dh_1oct", "DH (AFP)", "Blocage des lycées : Matignon condamne des « violences urbaines » et incrimine LFI", "2026-10-01",
  "https://www.dhnet.be/dernieres-depeches/2026/10/01/blocage-des-lycees-matignon-condamne-des-violences-urbaines-et-incrimine-lfi-G63VXBGCRZGI7PG73CKDVHFV5Q/", agency="AFP")
S("national_2oct", "The National (AFP)", "Hundreds of French schools close after youth protests turn violent", "2026-10-02",
  "https://www.thenationalnews.com/news/europe/2026/10/02/hundreds-of-french-schools-close-after-youth-protests-turn-violent/")
S("lcp_1oct", "LCP", "Manifestations lycéennes: Matignon convoque une cellule de crise", "2026-10-01",
  "https://lcp.fr/actualites/manifestations-lyceennes-matignon-convoque-une-cellule-de-crise-edouard-geffray-demande", stype="Parliamentary broadcaster")
S("viral_vh", "Viral Mag", "Essence jetée sur la direction du lycée Victor-Hugo", None,
  "https://viralmag.fr/essence-jetee-sur-la-direction-du-lycee-victor-hugo/", stype="Online media (low editorial standards)")
S("letud_mars", "L'Etudiant (video)", "Mouvement lycéen : à Marseille, lycéens et étudiants réunis pour manifester", "2026-10-05",
  "https://www.letudiant.fr/lycee/mouvement-lyceen-a-marseille-lyceens-et-etudiants-reunis-pour-manifester.html", stype="Education media")
S("medit_15", "Mediaterranee", "Lycée Marseilleveyre : des élèves confinés face à un fort dispositif de CRS", "2026-10-15",
  "https://www.mediaterranee.com/index%2ephp/1542026-lycee-marseilleveyre-des-eleves-confines-face-un-fort-dispositif-de-crs.html", stype="Local online media")
S("hesp_17", "Hespress FR (AFP)", "Mobilisation du 17 octobre : des milliers de manifestants en région, vives tensions à Paris et Marseille", "2026-10-17",
  "https://fr.hespress.com/492775-mobilisation-du-17-octobre-des-milliers-de-manifestants-en-region-vives-tensions-a-paris-et-marseille.html", agency="AFP")
S("dh_2nov", "DH (AFP)", "Crise dans l'éducation: des lycées bloqués à l'aube d'une semaine de mobilisation", "2026-11-02",
  "https://www.dhnet.be/dernieres-depeches/2026/11/02/crise-dans-leducation-des-lycees-bloques-a-laube-dune-semaine-de-mobilisation-JJWOSI7VUVGMHAZHONCJIWVFPQ/", agency="AFP")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/", agency="AFP")

E("vhugo_1oct", "2026-10-01", "Outside lycée Victor-Hugo, members of the management were assaulted and splashed with petrol; an attempted fire burnt the entrance door; CRS deployed against bin fires and clashes that moved to the Saint-Charles station forecourt.",
  "mim_1oct", "Des membres de la direction ont été éclaboussés d'essence", ins=("Victor Hugo", "Marseille"), status="Independently corroborated",
  more=(("dh_1oct", "Event_Summary", "des membres de la direction du lycée Victor Hugo ont été agressés"),))
INC("vhugo_1oct", "2026-10-01", "Physical violence and confrontations", "Physical assault", "Members of the school management assaulted and splashed with petrol.",
    "Unidentified individuals", "Teachers and educational staff", "dh_1oct", "des membres de la direction du lycée Victor Hugo ont été agressés",
    status="Independently corroborated")
INC("vhugo_1oct", "2026-10-01", "Material damage", "Fire affecting educational institution (attempted)", "Attempted fire; entrance door burnt.",
    "Unidentified individuals", "Educational institution", "viral_vh", "La porte d'entrée a brûlé", status="Reported by one identifiable source")
INT("vhugo_1oct", "2026-10-01", "Police deployment", "Large CRS deployment from early morning against bin fires and clashes.", "mim_1oct",
    "un important dispositif de CRS a été déployé dès le début de matinée", force="Police (CRS)")
E("stcharles_1oct", "2026-10-01", "Students blocked lycée Saint-Charles; e-scooters burnt nearby; police charged pupils at Saint-Charles station.",
  "dh_1oct", "Des lycéens bloquent le lycée Saint-Charles à Marseille", ins=("UAI:0130039X",), status="Independently corroborated",
  more=(("national_2oct", "Event_Summary", "Police officers charge at pupils at Saint-Charles train station"),))
INT("stcharles_1oct", "2026-10-01", "Forced dispersal", "Police charged pupils at the station.", "national_2oct", "Police officers charge at pupils at Saint-Charles train station")
INC("stcharles_1oct", "2026-10-01", "Material damage", "Fire affecting vehicles", "E-scooters set on fire near the school.", "Unknown", "Private property",
    "national_2oct", "Burning e-scooters near the Saint-Charles secondary school")
E("stex_1oct", "2026-10-01", "Outside lycée Saint-Exupéry, hundreds of young people forced firefighters to flee and set their truck on fire.",
  "national_2oct", "hundreds of young people forced firefighters to flee their lorry and then set it alight", ins=("Saint Exupery", "Marseille"),
  typ="RIOT", status="Independently corroborated", more=(("dh_1oct", "Event_Summary", "des pompiers pris à partie lors d'une intervention sur un feu"),),
  notes="Coded RIOT: collective attack on emergency services beyond the protest; Marseille homonym of the Créteil school.")
INC("stex_1oct", "2026-10-01", "Material damage", "Fire affecting vehicles", "Fire engine set alight after firefighters were driven off.", "Unidentified individuals", "Third parties (firefighters)",
    "national_2oct", "set it alight", status="Independently corroborated")
AGG("2026-10-01", "2026-10-01", "Municipality", "Marseille", "Lycées fully blocked", "dix-huit lycées sont intégralement bloqués", "Not specified (LCP)", "lcp_1oct", value=18,
    notes="RTM public transport interrupted")
E("mars_5oct", "2026-10-05", "Students joined lycéens in a Marseille march.", "letud_mars", "les étudiants ont rejoint les lycéens dans leur mobilisation",
  typ="DEM", cat="B", mun="Marseille", status="Directly documented by one identifiable source")
E("mveyre_15", "2026-10-15", "Blockade of lycée Marseilleveyre; around 9:30 a large police deployment arrived; pupils were kept inside; the principal says the blockade was lifted in order, an assembly of pupils voted to continue.",
  "medit_15", "un important dispositif policier s'est déployé devant le lycée Marseilleveyre", ins=("Marseilleveyre", "Marseille"), time="09:30",
  status="Disputed", notes="Accounts differ on whether the blockade was lifted; reinforcements were redeployed from a football match.")
INT("mveyre_15", "2026-10-15", "Police deployment", "Large CRS deployment at the blockaded school.", "medit_15", "un important dispositif policier s'est déployé",
    force="Police (CRS)", outcome="Blockade lifted according to principal; continued according to pupils' assembly", status="Disputed")
E("mars_17oct", "2026-10-17", "Marseille demonstration against the high cost of living with tensions and an intrusion into the city hall.",
  "hesp_17", "Mobilisation du 17 octobre : des milliers de manifestants en région", typ="DEM", cat="C", mun="Marseille", demands=("vie_chere",), mov="MOV_00003")
S("pm_1200m", "Paris Match Belgique (AFP)", "Bilan de 1.200 interpellations après la journée de manifestation chaotique du 17 octobre", "2026-10-18",
  "https://www.parismatch.be/actualites/monde/2026/10/18/bilan-de-1200-interpellations-apres-la-journee-de-manifestation-chaotique-du-17-octobre-6LNL4S2QX5HTHFQD5OVZZP2PZI/", agency="AFP")
INC("mars_17oct", "2026-10-17", "Material damage", "Forced entry into public building", "Several dozen protesters forced the door and briefly entered the city hall.",
    "Demonstrators", "Public building", "pm_1200m", "plusieurs dizaines de manifestants ont brièvement pénétré dans le hall de la mairie")
E("montgrand_2nov", "2026-11-02", "Entrance of lycée Montgrand blocked with waste skips piled against the gates.", "dh_2nov",
  "l'entrée du lycée Montgrand était bloquée dans la matinée par plusieurs bennes", ins=("Montgrand", "Marseille"),
  status="Directly documented by one identifiable source")
E("mars_3nov", "2026-11-03", "Lycée movement march in Marseille.", "dh_3nov", "Des manifestants défilent à Marseille dans le cadre du mouvement lycéen",
  typ="DEM", mun="Marseille", status="Directly documented by one identifiable source")

SEARCH("Marseille lycée Saint-Charles Montgrand Thiers blocus octobre 2026 incendie", "13", "Oct-Nov", 16, 9, 8,
       notes="10 Sept 2025 Montgrand barricade results excluded")
COVER("Provence-Alpes-Côte d'Azur", "Bouches-du-Rhône", "Aix-Marseille", 1, 10, 8, "Partial",
      "La Provence not searched; L'Estaque principal locked in office not identified; Aix-en-Provence, Vitrolles, Martigues not searched")
COVER("Provence-Alpes-Côte d'Azur", "Vaucluse, Alpes-de-Haute-Provence, Hautes-Alpes", "Aix-Marseille", 0, 0, 0, "Not searched", "No search")
