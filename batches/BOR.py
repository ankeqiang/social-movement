# Académie de Bordeaux (33, 24, 40, 47, 64). First pass, Gironde only.
BATCH = "BOR"

S("bd_29", "Bourse Direct (AFP)", "Blocus des lycées: la mobilisation s'amplifie, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.boursedirect.fr/fr/actualites/categorie/politique/blocus-des-lycees-la-mobilisation-s-amplifie-des-tensions-dans-plusieurs-villes-afp-f9faf1c071ef58072c54ffc39c129eba688d288c",
  agency="AFP")
S("tdn_eiffel", "Le Tribunal du Net (citing Sud Ouest)", "Blocus à Bordeaux : dégradations et incendie au lycée Gustave-Eiffel", "2026-10-01",
  "https://www.letribunaldunet.fr/actualites/blocus-a-bordeaux-degradations-et-incendie-au-lycee-gustave-eiffel-video.html",
  stype="Online media (low editorial standards)", notes="Figures attributed to Sud Ouest; check original.")
S("sud_30", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi", "2026-09-30",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi", agency="AFP")
S("dh_1oct", "DH (AFP)", "Blocage des lycées : Matignon condamne des « violences urbaines » et incrimine LFI", "2026-10-01",
  "https://www.dhnet.be/dernieres-depeches/2026/10/01/blocage-des-lycees-matignon-condamne-des-violences-urbaines-et-incrimine-lfi-G63VXBGCRZGI7PG73CKDVHFV5Q/", agency="AFP")
S("sud_2oct", "Sud Radio (AFP)", "Blocage des lycées : un vendredi sous haute tension", "2026-10-02",
  "https://www.sudradio.fr/societe/blocage-des-lycees-un-vendredi-sous-haute-tension-les-syndicats-recus-par-le-ministre", agency="AFP")
S("qfab", "Quoi faire à Bordeaux", "Voici les 10 lycées de Bordeaux et la métropole qui sont fermés aujourd'hui", "2026-10-05",
  "https://quoifaireabordeaux.com/?p=20026726", stype="City media")
S("courrier_215", "Le Courrier de l'Atlas", "Mobilisation lycéenne : 215 élèves blessés depuis le 18 septembre", "2026-10-06",
  "https://lecourrierdelatlas.com/mobilisation-lyceenne-215-eleves-blesses")
S("sud_iris", "Sud Radio (AFP)", "Un lycée en partie saccagé près de Bordeaux et des violences après la manifestation", "2026-10-08",
  "https://www.sudradio.fr/societe/un-lycee-en-partie-saccage-pres-de-bordeaux-et-des-violences-apres-la-manifestation", agency="AFP")
S("gaz_12", "La Gazette France (AFP)", "Des lycées perturbés, Macron appelle au calme avant un « Acte V » mardi", "2026-10-12",
  "https://www.lagazettefrance.fr/article/nouvelle-semaine-de-mobilisation-lyceenne-le-gouvernement-espere-une-accalmie", agency="AFP")

E("magendie_29", "2026-09-29", "Several hundred students blocked the entrance of lycée Magendie.", "bd_29", "plusieurs centaines de lycéens ont bloqué l'entrée du lycée Magendie",
  ins=("Magendie", "Bordeaux"), part=(("High school students", "plusieurs centaines de lycéens", "Journalists (AFP)"),), status="Directly documented by one identifiable source")
E("eiffel_30", "2026-09-30", "Several hundred students blocked lycée Gustave-Eiffel from 7 am; a bin fire spread to the facades of two neighbouring houses; mortars fired.",
  "tdn_eiffel", "Un feu de poubelle a gagné la façade de deux maisons voisines", ins=("Gustave Eiffel", "Bordeaux"), time="07:00",
  status="Independently corroborated", part=(("High school students", "Plusieurs centaines de lycéens", "Journalists"),),
  more=(("sud_30", "Event_Summary", "Une façade de maison brûlée après un feu de poubelle"),))
INC("eiffel_30", "2026-09-30", "Material damage", "Fire affecting private property", "Bin fire spread to the facades of two houses.", "Unknown", "Private property",
    "sud_30", "Une façade de maison brûlée après un feu de poubelle", status="Independently corroborated")
INC("eiffel_30", "2026-09-30", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Mortars fired.", "Unknown", "Unknown",
    "tdn_eiffel", "des mortiers d'artifice ont été tirés")
AGG("2026-09-30", "2026-09-30", "Department", "Gironde", "Arrests", "Dix jeunes ont été interpellés en Gironde", "Sud Ouest (relayed)", "tdn_eiffel", value=10)
E("bdx_1oct", "2026-10-01", "Lycée protest in Bordeaux; mobile gendarmes charged a demonstrator aiming a mortar at them.",
  "dh_1oct", "Des gendarmes mobiles chargent un manifestant pointant un mortier d'artifices vers eux", typ="DEM", mun="Bordeaux",
  more=(("sud_2oct", "Event_Summary", "Des lycéens manifestent à Bordeaux devant le lycée Gustave-Eiffel le 1er octobre"),),
  status="Independently corroborated", notes="Photo captions; gathering outside Gustave-Eiffel the same day.")
INT("bdx_1oct", "2026-10-01", "Forced dispersal", "Mobile gendarmes charged a demonstrator aiming a mortar.", "dh_1oct", "Des gendarmes mobiles chargent un manifestant",
    force="Gendarmerie", reason="Mortar aimed at gendarmes", status="Directly documented by one identifiable source")
REL("eiffel_30", "bdx_1oct", "Continuation", "Repeated gathering at Gustave-Eiffel", "E1", "Same school, consecutive days")
AGG("2026-09-28", "2026-10-05", "Academy", "Bordeaux", "Peak number of lycéens at gatherings", "environ 6 000 lycéens avaient participé aux rassemblements", "Académie de Bordeaux (relayed)", "qfab",
    value=6000, notes="Bordeaux, Lormont, Mérignac, Bègles, Libourne, Langon; 10 metro lycées closed on 5 Oct")
E("bdx_6oct", "2026-10-06", "Acte III lycée demonstration in Bordeaux; a police officer used an LBD 40 (AFP photo).", "courrier_215",
  "Un policier utilise un lanceur de balles de défense (LBD 40)",
  typ="DEM", mun="Bordeaux", status="Directly documented by one identifiable source")
INT("bdx_6oct", "2026-10-06", "Reported use of LBD", "An officer used an LBD 40 during the demonstration.", "courrier_215",
    "Un policier utilise un lanceur de balles de défense (LBD 40)")
E("iris_8oct", "2026-10-08", "Youths ransacked part of lycée Les Iris: broken windows, furniture overturned, computer equipment damaged; judicial police inspected the site.",
  "sud_iris", "après que des jeunes ont saccagé une partie de l'établissement", ins=("Les Iris", "Lormont"), status="Directly documented by one identifiable source")
INC("iris_8oct", "2026-10-08", "Material damage", "Damage to educational premises", "Windows broken, furniture and IT equipment damaged inside the school.",
    "Unidentified individuals", "Educational institution", "sud_iris", "Des vitres brisées dans un couloir du lycée")
RESP("2026-10-08", "PREFECTURE", "Sophie Brocas, préfète de Gironde", "Regrets damage while dialogue has begun", "sud_iris", quote="il est \"très regrettable que d'autres dégradent\"", ev="iris_8oct")
E("bdx_8oct", "2026-10-08", "Lycée demonstration in Bordeaux with bins burnt.", "sud_iris", "Des poubelles brûlées lors d'une manifestation de lycéens à Bordeaux",
  typ="DEM", mun="Bordeaux", status="Directly documented by one identifiable source")
E("merignac_12", "2026-10-12", "Near a lycée in Mérignac a group of young people lit a fire on the road and threw projectiles at police; 15 arrests.",
  "gaz_12", "15 interpellations ont eu lieu à Mérignac", mun="Mérignac", status="Reported by one identifiable source", notes="School not named.")
INC("merignac_12", "2026-10-12", "Physical violence and confrontations", "Throwing of projectiles", "Projectiles thrown at police; road fire.",
    "Unidentified individuals", "Police", "gaz_12", "lancé des projectiles sur des policiers")
CON("merignac_12", "Arrests", "15 interpellations", "gaz_12", value=15, pop="Unknown")
AGG("2026-10-12", "2026-10-12", "Department", "Gironde", "Lycées closed", "13 lycées étaient fermés", "Not specified (AFP)", "gaz_12", value=13)

SEARCH("Bordeaux Mérignac lycée Gustave-Eiffel Magendie blocus octobre 2026 LBD", "33", "Sept-Oct", 19, 9, 8)
COVER("Nouvelle-Aquitaine", "Gironde", "Bordeaux", 1, 9, 8, "Partial", "Sud Ouest not searched directly; November not searched; Libourne, Langon named without events")
COVER("Nouvelle-Aquitaine", "Dordogne, Landes, Lot-et-Garonne, Pyrénées-Atlantiques", "Bordeaux", 0, 0, 0, "Not searched", "No search")
