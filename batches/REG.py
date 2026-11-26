# Smaller first-pass findings for academies of Strasbourg, Nice, Normandie, Nancy-Metz, Besançon,
# Orléans-Tours, Reims, Montpellier. Split into academy batches when each is searched in depth.
BATCH = "REG"

S("dh_1oct", "DH (AFP)", "Blocage des lycées : Matignon condamne des « violences urbaines » et incrimine LFI", "2026-10-01",
  "https://www.dhnet.be/dernieres-depeches/2026/10/01/blocage-des-lycees-matignon-condamne-des-violences-urbaines-et-incrimine-lfi-G63VXBGCRZGI7PG73CKDVHFV5Q/", agency="AFP")
S("aj_1oct", "Al Jazeera (AFP)", "School protests spread as fires, blockades deepen unrest in France", "2026-10-01",
  "https://www.aljazeera.com/amp/news/2026/10/1/school-protests-spread-as-fires-blockades-deepen-unrest-in-france")
S("std", "The Standard (AFP)", "Smouldering bins, halted trams as French pupils protest", "2026-10-01",
  "https://www.standardmedia.co.ke/business/world/article/2001559161/smouldering-bins-halted-trams-as-french-pupils-protest")
S("bernama", "Bernama", "French protests (Strasbourg clashes)", "2026-10-02", "https://www.bernama.com/tv/news.php?id=2614764", stype="Foreign news agency")
S("politis_mul", "Politis", "En images : « Nous sommes le pouvoir », la mobilisation du 17 octobre à Paris (encadré Mulhouse)", "2026-10-19",
  "https://www.politis.fr/articles/2026/10/reportage-en-images-nous-sommes-le-pouvoir-la-mobilisation-du-17-octobre-a-paris/")
S("sud_28", "Sud Radio (AFP)", "Blocus des lycées : le gouvernement dénonce des « violences urbaines »", "2026-09-28",
  "https://www.sudradio.fr/societe/blocus-des-lycees-nunez-denonce-des-violences-urbaines-bras-de-fer-entre-lfi-et-le-gouvernement", agency="AFP")
S("amnesty", "Amnesty International France", "France : mouvement lycéen, blocus des lycées, point sur la situation", None,
  "https://www.amnesty.fr/actualites/france-mouvement-lyceens-blocus-lycees-point-sur-la-situation/", stype="Human rights organisation")
S("gaz_rouen", "La Gazette France (AFP)", "Le mouvement de blocage des lycées devrait se poursuivre vendredi", "2026-10-02",
  "https://www.lagazettefrance.fr/article/le-mouvement-de-blocage-des-lycees-devrait-se-poursuivre-vendredi", agency="AFP")
S("saudi", "Saudi Gazette (AFP caption)", "Teenager loses hand picking up grenade amid French school protests", "2026-10-06",
  "https://saudigazette.com.sa/article/665159")
S("f3", "France 3 Régions", "Mobilisation des lycéens : toute l'actualité en région (page thématique)", "2026-11-24",
  "https://france3-regions.franceinfo.fr/societe/education/blocage-des-lycees", stype="Public regional TV (topic page)")
S("sud_30", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi", "2026-09-30",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi", agency="AFP")
S("tdn_tours", "Le Tribunal du Net", "Policier mis en examen après le tir de LBD qui a éborgné un lycéen à Tours", None,
  "https://www.letribunaldunet.fr/faits-divers/policier-mis-en-examen-lbd-lyceen-eborgne-tours.html", stype="Online media (low editorial standards)")

# Strasbourg
E("kleber_1oct", "2026-10-01", "Students clashed with police amid tear gas outside lycée Kléber during a blockade; trams halted by the prefect; students burned barriers on tram tracks.",
  "dh_1oct", "font face à la police au milieu des gaz lacrymogènes devant le lycée Kléber", ins=("Kleber", "Strasbourg"),
  status="Independently corroborated", more=(("std", "Event_Summary", "Students clash with police during a student-led blockade protest at the Kleber"),))
INT("kleber_1oct", "2026-10-01", "Reported use of tear gas", "Tear gas used against students.", "dh_1oct", "au milieu des gaz lacrymogènes")
INC("kleber_1oct", "2026-10-01", "Material damage", "Damage to public property", "Barriers burnt on tram tracks.", "High school students", "Public property",
    "aj_1oct", "students burned barriers on tram tracks", attribution="Authorities")
CON("kleber_1oct", "Disruption of public transport", "trams were halted", "aj_1oct", authority="Préfet du Bas-Rhin")
E("stras_2oct", "2026-10-02", "Protesters outside a Strasbourg lycée, pushed back by police, moved towards a campus of the University of Strasbourg.",
  "bernama", "protests outside a high school advanced toward a campus of the University of Strasbourg", typ="DEM", mun="Strasbourg")
INT("stras_2oct", "2026-10-02", "Forced dispersal", "Police pushed protesters back from the school.", "bernama", "after protesters were pushed back by law enforcement")
E("mulhouse_17oct", "2026-10-17", "During the 17 October demonstrations in Mulhouse a 17-year-old lost the sight of one eye after a tear-gas grenade shot; IGPN referral.",
  "politis_mul", "à Mulhouse, une jeune de 17 ans perd la vision d'un œil", typ="DEM", cat="C", mun="Mulhouse", demands=("vie_chere",), mov="MOV_00003")
CON("mulhouse_17oct", "Injury", "perd la vision d'un œil après un tir de grenade lacrymogène", "politis_mul", value=1, pop="Persons injured, category unknown",
    severity="Loss of sight in one eye")
CON("mulhouse_17oct", "Investigation by police oversight body", "l'IGPN saisie", "politis_mul")
# Nice
AGG("2026-09-28", "2026-09-28", "Department", "Alpes-Maritimes", "Lycées disrupted", "dix lycées ont vu leur fonctionnement perturbé", "Préfecture des Alpes-Maritimes", "sud_28", value=10,
    notes="Mainly Nice, Grasse, Cagnes-sur-Mer, Menton; 'généralement dans le calme'")
E("calmette_1oct", "2026-10-01", "Lycéens gathered outside lycée Calmette facing a large police deployment.", "amnesty",
  "des lycéens se sont rassemblés devant un important dispositif policier", ins=("Calmette", "Nice"), typ="RAL")
INT("calmette_1oct", "2026-10-01", "Police deployment", "Large police deployment outside the school.", "amnesty", "un important dispositif policier")
# Normandie
E("sembat_1oct", "2026-10-01", "Municipal workers cleaned up outside lycée Marcel-Sembat after a lycéen and student demonstration.",
  "gaz_rouen", "Des employés municipaux nettoient devant le lycée Marcel-Sembat", ins=("UAI:0760110G",), typ="DEM",
  notes="AFP caption says Rouen; the school is in Sotteville-lès-Rouen (registry).")
AGG("2026-10-01", "2026-10-01", "Multi-region", "Normandie, Clermont-Ferrand, Pas-de-Calais", "Head teachers assaulted (qualitative)",
    "Plusieurs proviseurs ont été agressés ou molestés", "Journalists (AFP)", "dh_1oct")
# Nancy-Metz
E("cyffle_5oct", "2026-10-05", "Firefighters put out a fire in front of lycée Jean-Louis-Cyffle.", "saudi", "Firefighters extinguish a fire in front of Jean-Louis Cyffle high-school",
  ins=("Cyffle", "Nancy"), prec="day", status="Reported by one identifiable source", notes="Caption in a 6 Oct article; date of fire 5 or 6 Oct to confirm.")
INC("cyffle_5oct", None, "Material damage", "Fire (object not specified)", "Fire in front of the school.", "Unknown", "Unknown", "saudi", "Firefighters extinguish a fire")
# Besançon
E("besancon_lettres", "2026-10-01", "The arts faculty in Besançon (Université Marie et Louis Pasteur, formerly Université de Franche-Comté) has been blocked for almost two months; some students want classes to resume.",
  "f3", "Depuis bientôt deux mois, la faculté de lettres de Besançon (Doubs) est bloquée", typ="UBL", ins=("UAI:0252044L",),
  place="Faculté des lettres", prec="month", end="2026-11-24", status="Reported by one identifiable source", notes="Start date approximate; ongoing at 24 Nov.")
# Orléans-Tours
E("tours_30", "2026-09-30", "A lycéen was seriously injured in the eye during the blockade of his lycée in Tours; a bin fire near lycée Paul-Louis-Courier.",
  "amnesty", "gravement blessé à l'œil lors du blocus de son lycée à Tours le 30 septembre", mun="Tours",
  more=(("sud_30", "Event_Summary", "un feu de poubelle à proximité du lycée Paul-Louis-Courier"),),
  notes="School of the injured pupil not named; Paul-Louis-Courier fire possibly a separate site.")
CON("tours_30", "Injury", "gravement blessé à l'œil", "amnesty", value=1, pop="High school students", severity="Eye injury (later reported as loss of the eye)")
CON("tours_30", "Judicial proceedings", "Policier mis en examen après le tir de LBD qui a éborgné un lycéen à Tours", "tdn_tours", value=1, pop="Police",
    status="Reported by one identifiable source", notes="Low-reliability outlet; confirm with prosecutor of Tours")
# Reims, Montpellier
AGG("2026-10-01", "2026-10-01", "Department", "Marne", "Police officers lightly injured", "Dans la Marne, 13 policiers nationaux ont été légèrement blessés", "Préfecture de la Marne", "dh_1oct", value=13)
E("perpignan_1oct", "2026-10-01", "Six lycées blocked in Perpignan; a girl was injured during a demonstration by a projectile from the crowd, according to police.",
  "dh_1oct", "A Perpignan, où six lycées ont été bloqués, une jeune fille a été blessée", typ="DEM", mun="Perpignan")
CON("perpignan_1oct", "Injury", "une jeune fille a été blessée ... par un projectile venant de la foule", "dh_1oct", value=1, pop="Persons injured, category unknown", authority="Police")
AGG("2026-10-01", "2026-10-01", "Municipality", "Perpignan", "Lycées blocked", "six lycées ont été bloqués", "Journalists (AFP)", "dh_1oct", value=6)

SEARCH("Strasbourg lycée Kléber blocus gaz lacrymogène drones préfet Bas-Rhin octobre 2026", "67", "Oct", 14, 6, 2, notes="May 2026 Gaza blockade at Fustel-de-Coulanges excluded (before window)")
SEARCH("Nice lycée Calmette Masséna blocus octobre 2026 police", "06", "Oct", 19, 4, 1)
SEARCH("Grenoble lycée Mounier Champollion blocus octobre 2026 université Grenoble Alpes", "38", "Oct", 20, 0, 0, notes="No 2026 event found; results from 2025 or earlier")
for acad, deps in (("Strasbourg", "67, 68"), ("Nice", "06, 83"), ("Normandie", "14, 27, 50, 61, 76"), ("Nancy-Metz", "54, 55, 57, 88"),
                   ("Besançon", "25, 39, 70, 90"), ("Orléans-Tours", "18, 28, 36, 37, 41, 45"), ("Reims", "08, 10, 51, 52"),
                   ("Montpellier", "11, 30, 34, 48, 66"), ("Grenoble", "07, 26, 38, 73, 74")):
    COVER(None, deps, acad, 1 if acad in ("Strasbourg", "Nice", "Grenoble") else 0, 0, 0, "Insufficient",
          "Only national-dispatch mentions; academy not yet searched in depth")
