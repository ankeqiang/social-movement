# Académie de Rennes (35, 22, 29, 56). First pass, Rennes and Brest.
BATCH = "REN"

S("eur_29r", "Euronews", "Des lycéens français bloquent des établissements pour réclamer davantage de moyens", "2026-09-29",
  "https://fr.euronews.com/2026/09/29/des-lyceens-francais-bloquent-des-etablissements-pour-reclamer-davantage-de-moyens")
S("sud_29", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation s'amplifie, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP")
S("unidivers", "Unidivers", "Blocages lycéens, manif, école en crise", None, "https://unidivers.fr/blocages-lyceens-manif-ecole-crise/",
  stype="Local cultural online media")
S("brut_1oct", "Brut (AFP)", "Manifestations lycéennes : des universités rejoignent la contestation", "2026-10-01",
  "https://www.brut.media/fr/articles/manifestations-lyceennes-des-universites-rejoignent-la-contestation")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/", agency="AFP")
S("letud_prive", "L'Etudiant", "Dans les lycées privés aussi, les élèves se mobilisent", "2026-10-21",
  "https://www.letudiant.fr/lycee/beaucoup-de-gens-etaient-choques-qu-on-fasse-le-blocus-dans-un-etablissement-aussi-strict-ces-eleves-en-lycee-prive-se-mobilisent.html",
  stype="Education media")

E("breq_29", "2026-09-29", "Students barricaded the entrance of lycée Bréquigny, the largest in Brittany; bins burnt; police faced demonstrators.",
  "eur_29r", "des élèves ont barricadé l'entrée du lycée Bréquigny", ins=("UAI:0350028R",), status="Independently corroborated",
  more=(("sud_29", "Event_Summary", "ça se tend à Bréquigny, qui est complètement bloqué"),), demands=("class_size", "timetable"))
INC("breq_29", "2026-09-29", "Material damage", "Fire affecting refuse containers", "Bins set on fire.", "Unknown", "Public property", "eur_29r", "où des poubelles ont été incendiées")
INT("breq_29", "2026-09-29", "Police deployment", "Police faced demonstrators.", "eur_29r", "les forces de l'ordre ont fait face aux manifestants")
E("mace_29", "2026-09-29", "Lycée Jean-Macé completely blocked, per a police source.", "sud_29", "tout comme le lycée Jean Macé", ins=("Jean Mace", "Rennes"))
REL("breq_29", "breq_1oct", "Continuation", "Repeated blockade", "E1", "Same school")
E("breq_1oct", "2026-10-01", "Bréquigny blocked by a crowd at one entrance early morning; fires and barricades; projectiles thrown at police and tear gas used.",
  "unidivers", "les projectiles lancés en direction des policiers et les gaz lacrymogènes", ins=("UAI:0350028R",),
  more=(("brut_1oct", "Event_Summary", "le lycée Bréquigny, le plus gros de Bretagne, était bloqué par un attroupement"),),
  status="Independently corroborated")
INC("breq_1oct", "2026-10-01", "Physical violence and confrontations", "Throwing of projectiles", "Projectiles thrown towards police.", "Unknown", "Police",
    "unidivers", "les projectiles lancés en direction des policiers")
INT("breq_1oct", "2026-10-01", "Reported use of tear gas", "Tear gas used.", "unidivers", "et les gaz lacrymogènes")
AGG("2026-10-02", "2026-10-02", "Municipality", "Rennes", "Arrests", "quatorze interpellations à Rennes", "Not specified (Unidivers)", "unidivers", value=14,
    notes="21 firefighter call-outs in Ille-et-Vilaine")
AGG("2026-09-28", "2026-10-03", "Jurisdiction", "Parquet de Rennes", "Police custody (cumulative)", "29 gardes à vue depuis le début du mouvement, dont quatre concernant des majeurs",
    "Parquet de Rennes", "unidivers", value=29)
AGG("2026-10-05", "2026-10-05", "Municipality", "Rennes", "Lycées closed (distance teaching)", "Dix-sept lycées de Rennes doivent rester fermés ce lundi", "Not specified (Unidivers)", "unidivers", value=17)
E("breq_2nov", "2026-11-02", "About thirty students tried to block lycée Bréquigny on the first day back.", "dh_3nov",
  "ont essayé, comme la veille, de bloquer le lycée Bréquigny", ins=("UAI:0350028R",), status="Reported by one identifiable source",
  notes="Inferred from 'comme la veille' in the 3 Nov dispatch.")
E("breq_3nov", "2026-11-03", "From 7:30 about thirty students again tried to block lycée Bréquigny; tension with a school administrator.", "dh_3nov",
  "le ton est monté entre une administratrice et une trentaine d'élèves", ins=("UAI:0350028R",), time="07:30",
  part=(("High school students", "une trentaine d'élèves", "Journalists (AFP)"),), status="Directly documented by one identifiable source")
REL("breq_2nov", "breq_3nov", "Continuation", "Repeated attempt", "E2", "AFP: 'comme la veille'")
for d in ("2026-10-01", "2026-10-08"):
    E(f"croixrouge_{d[-2:]}", d, "Blockade of the private lycée La Croix-Rouge in Brest; pupils denounced discrimination.", "letud_prive",
      "Au lycée privé La Croix rouge à Brest, bloqué le 1er et le 8 octobre", ins=("UAI:0290335G",),
      notes="Private school; demands include denouncing discrimination. Registry has two UAIs at the same address (0290335G, 0292140U); first used.")

SEARCH("Rennes lycée Bréquigny blocus Rennes 2 occupation octobre 2026", "35", "Sept-Nov", 19, 6, 7,
       notes="10 Sept 2025 'Bloquons tout' Rennes results excluded; Rennes 2 occupation with barricades seen only in an encyclopaedia caption")
COVER("Bretagne", "Ille-et-Vilaine", "Rennes", 1, 5, 6, "Partial", "Ouest-France not accessible; Rennes 2 occupation undated; Zola, Coëtlogon, Descartes, Joliot-Curie results were from earlier years")
COVER("Bretagne", "Finistère, Côtes-d'Armor, Morbihan", "Rennes", 0, 1, 2, "Insufficient", "Only Brest private school")
