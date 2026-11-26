# Académie de Nantes (44, 49, 53, 72, 85). First pass, Nantes only.
BATCH = "NAN"

S("eur_29", "Euronews (AFP/AP)", "Blocus des lycées : le mouvement s'étend, des affrontements avec la police", "2026-09-29",
  "https://fr.euronews.com/2026/09/29/blocus-des-lycees-le-mouvement-setend-des-affrontements-avec-la-police-dautres-professions")
S("amnesty", "Amnesty International France", "France : mouvement lycéen, blocus des lycées, point sur la situation", None,
  "https://www.amnesty.fr/actualites/france-mouvement-lyceens-blocus-lycees-point-sur-la-situation/", stype="Human rights organisation")
S("breizh", "Breizh-Info", "Nantes : le lycée Mandela incendié, le RN dénonce des « violences gauchistes »", "2026-10-02",
  "https://www.breizh-info.com/2026/10/02/264412/nantes-le-lycee-mandela-incendie-le-rn-denonce-des-violences-gauchistes/",
  stype="Partisan online media (far right)", notes="Used only for list of schools cited by an RN official; not for attribution of violence.")
S("info_mandela", "info.fr", "Nantes : le hall du lycée Nelson-Mandela ravagé par un incendie en marge d'un blocus", "2026-10-01",
  "https://info.fr/nantes-lycee-nelson-mandela-incendie-blocus-lyceen/", stype="Online media")
S("eur_1oct", "Euronews", "Blocages des lycées : violences, incendies et affrontements", "2026-10-01",
  "https://fr.euronews.com/2026/10/01/blocages-des-lycees-violences-incendies-et-affrontements-lecornu-accuse-lfi-et-lultra-gauc")
S("lcp_1oct", "LCP", "Manifestations lycéennes: Matignon convoque une cellule de crise", "2026-10-01",
  "https://lcp.fr/actualites/manifestations-lyceennes-matignon-convoque-une-cellule-de-crise-edouard-geffray-demande", stype="Parliamentary broadcaster")
S("gaz_2oct", "La Gazette France (AFP)", "Blocage des lycées : une journée sous haute tension", "2026-10-02",
  "https://www.lagazettefrance.fr/article/blocage-des-lycees-une-journee-sous-haute-tension", agency="AFP")
S("breizh_gav", "Breizh-Info", "Incendie du lycée Nelson-Mandela à Nantes : 3 élèves mineurs en garde à vue", "2026-11-04",
  "https://www.breizh-info.com/2026/11/04/265228/incendie-du-lycee-nelson-mandela-a-nantes-3-eleves-mineurs-en-garde-a-vue/",
  stype="Partisan online media (far right)", notes="Custody figure to confirm in Ouest-France or AFP.")
S("gaz_16nov", "La Gazette France (AFP)", "Reprise des cours au lycée de Nantes incendié, le ministre hué", "2026-11-16",
  "https://www.lagazettefrance.fr/article/reprise-des-cours-au-lycee-de-nantes-incendie-le-ministre-hue", agency="AFP")
S("sud_2oct", "Sud Radio (AFP)", "Lycées : les cours suspendus lundi dans 400 à 500 établissements avant l'acte III", "2026-10-03",
  "https://www.sudradio.fr/societe/lycees-les-cours-suspendus-lundi-dans-400-a-500-etablissements-avant-lacte-iii", agency="AFP")
S("gaz_12", "La Gazette France (AFP)", "Des lycées perturbés, Macron appelle au calme avant un « Acte V » mardi", "2026-10-12",
  "https://www.lagazettefrance.fr/article/nouvelle-semaine-de-mobilisation-lyceenne-le-gouvernement-espere-une-accalmie", agency="AFP")
S("f24", "France 24 (AFP)", "Avant les vacances scolaires, cinq questions sur le mouvement lycéen", "2026-10-16",
  "https://www.france24.com/fr/info-en-continu/20261016-avant-les-vacances-scolaires-cinq-questions-sur-le-mouvement-lyc%C3%A9en", agency="AFP")

E("guisthau_29", "2026-09-29", "Teenagers piled dozens of bins to block access to lycée Gabriel-Guist'hau.", "eur_29",
  "Des adolescents ont entassé des dizaines de poubelles pour bloquer l'accès du lycée Gabriel-Guist'hau", ins=("Guist'hau", "Nantes"),
  status="Directly documented by one identifiable source", notes="Students of Guist'hau later denounced outsiders who made their movement degenerate (relayed by partisan source).")
E("nantes_29", "2026-09-29", "Lycéens marched in Nantes on the national day of action.", "amnesty", "Mardi 29 septembre 2026, lycéens manifestent à Nantes", typ="DEM", mun="Nantes",
  status="Directly documented by one identifiable source")
E("mandela_1oct", "2026-10-01", "During a blockade of lycée Nelson-Mandela, a fire that started in bins spread into the entrance hall around 8 am and destroyed it; pupils and staff were evacuated; riot police on site.",
  "info_mandela", "Le hall du lycée Nelson-Mandela ... a été ravagé par un incendie jeudi 1er octobre", ins=("Nelson Mandela", "Nantes"), time="08:00",
  status="Independently corroborated", more=(("eur_1oct", "Event_Summary", "Selon la proviseure adjointe, l'incendie serait volontaire"),))
INC("mandela_1oct", "2026-10-01", "Material damage", "Fire affecting educational institution", "Entrance hall destroyed and facade damaged; deputy head says deliberate, origin not established.",
    "Unknown", "Educational institution", "eur_1oct", "Le feu a endommagé l'entrée et une partie de la façade", status="Independently corroborated",
    attribution="Pupils blame 'casseurs'; deputy head: deliberate; origin not established")
CON("mandela_1oct", "Closure of school", "gardera portes closes jusqu'aux vacances de la Toussaint", "gaz_2oct", status="Directly documented by one identifiable source")
CON("mandela_1oct", "Police custody", "3 élèves mineurs en garde à vue", "breizh_gav", value=3, pop="High school students", status="Reported by one identifiable source",
    notes="About one month after the fire; partisan source")
CON("mandela_1oct", "Reopening", "réouverture des portes du lycée Nelson-Mandela", "gaz_16nov", notes="Reopened 16 Nov; minister booed")
AGG("2026-10-01", "2026-10-01", "Municipality", "Nantes", "Establishments set on fire", "À Nantes, trois établissements ont été incendiés", "Préfecture de Loire-Atlantique", "lcp_1oct", value=3)
RESP("2026-11-16", "MEN", "Édouard Geffray", "Booed while visiting the reopening of lycée Nelson-Mandela", "gaz_16nov", quote="a été hué lors de son déplacement", ev="mandela_1oct")
E("nantes_2oct", "2026-10-02", "Students demonstrated in Nantes.", "sud_2oct", "Des étudiants manifestent à Nantes, le 2 octobre 2026", typ="DEM", cat="A", mun="Nantes",
  status="Directly documented by one identifiable source")
E("nantes_9oct", "2026-10-09", "Thousands of people demonstrated in Nantes.", "gaz_12", "Des milliers de personnes manifestent, le 9 octobre 2026 à Nantes", typ="DEM", cat="C", mun="Nantes", mov="UNASSIGNED",
  part=(("Total participants", "Des milliers de personnes", "Journalists (AFP)"),), status="Directly documented by one identifiable source")
E("nantes_13oct", "2026-10-13", "Lycéen demonstration in Nantes on acte V.", "f24", "Manifestation de lycéens à Nantes le 13 octobre 2026", typ="DEM", mun="Nantes",
  status="Directly documented by one identifiable source")
ANN("2026-10-02", None, "An RN official listed lycées affected in Nantes during the week: Guist'hau, La Chauvinière, the vocational lycée Michelet, then Mandela.",
    "breizh", mun="Nantes", action="Blockades (dates not given)", actor="Third party (political official)", status="Not verified",
    notes="La Chauvinière and Michelet to verify in Ouest-France")

SEARCH("Nantes lycée Nelson-Mandela incendie hall 1er octobre 2026 Guist'hau blocus", "44", "Sept-Nov", 19, 12, 6, notes="AI-generated site excluded")
COVER("Pays de la Loire", "Loire-Atlantique", "Nantes", 1, 12, 6, "Partial", "Ouest-France not accessible; La Chauvinière, Michelet, La Colinière, Saint-Nazaire not documented")
COVER("Pays de la Loire", "Maine-et-Loire, Mayenne, Sarthe, Vendée", "Nantes", 0, 0, 0, "Not searched", "Clisson private lycée (44) support mentioned without date")
