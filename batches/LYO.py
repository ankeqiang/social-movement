# Académie de Lyon (Rhône 69, Ain 01, Loire 42). Strong local live coverage (LyonMag, Lyon Capitale).
BATCH = "LYO"

S("lm_28", "LyonMag", "Quatre lycées touchés par des incidents près de Lyon : à Villeurbanne, la situation a complètement dégénéré", "2026-09-28",
  "https://www.lyonmag.com/article/154186/quatre-lycees-touches-par-des-incidents-pres-de-lyon-a-villeurbanne-la-situation-a-completement-degenere",
  stype="Local online media")
S("lm_29", "LyonMag", "Tensions dans plusieurs lycées autour de Lyon : la police intervient, 44 interpellations", "2026-09-29",
  "https://www.lyonmag.com/article/154190/tensions-dans-plusieurs-lycees-autour-de-lyon-la-police-intervient-44-interpellations/50", stype="Local online media")
S("gaz_30", "La Gazette France (AFP)", "Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi", "2026-09-30",
  "https://www.lagazettefrance.fr/article/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi", agency="AFP")
S("sud_30", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi", "2026-09-30",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi", agency="AFP")
S("lm_1oct", "LyonMag", "Mobilisation à Lyon : la façade d'un lycée incendiée, tirs de mortiers, collégien blessé", "2026-10-01",
  "https://www.lyonmag.com/article/154220/mobilisation-a-lyon-la-facade-d-un-lycee-incendiee-tirs-de-mortiers-collegien-blesse-la-matinee-demarre-sous-tension",
  stype="Local online media")
S("lm_1oct_b", "LyonMag", "Mobilisation lycéenne à Lyon : 41 établissements touchés, 38 interpellations et 15 blessés", "2026-10-01",
  "https://www.lyonmag.com/article/154220/mobilisation-a-lyon-la-facade-d-un-lycee-incendiee-tirs-de-mortiers-collegien-blesse-38-interpellations",
  stype="Local online media")
S("amnesty", "Amnesty International France", "France : mouvement lycéen, blocus des lycées, point sur la situation", None,
  "https://www.amnesty.fr/actualites/france-mouvement-lyceens-blocus-lycees-point-sur-la-situation/", stype="Human rights organisation")
S("lc_2oct", "Lyon Capitale", "Mouvement lycéen à Lyon en direct : 44 établissements fermés ce vendredi, des heurts dans le 6e", "2026-10-02",
  "https://www.lyoncapitale.fr/?p=520246", stype="Local online media")
S("lm_pref", "LyonMag", "Mobilisation lycéenne à Lyon : après les violences, le préfet prend des mesures fortes pour ce vendredi", "2026-10-01",
  "https://www.lyonmag.com/article/154233/mobilisation-lyceenne-a-lyon-apres-les-violences-le-prefet-prend-des-mesures-fortes-pour-ce-vendredi",
  stype="Local online media")
S("lc_12oct", "Lyon Capitale", "Mouvement lycéen en direct : l'université Lyon 2 bloquée, 27 établissements impactés et 13 interpellations", "2026-10-12",
  "https://www.lyoncapitale.fr/?p=522099", stype="Local online media")
S("dh_2nov", "DH (AFP)", "Crise dans l'éducation: des lycées bloqués à l'aube d'une semaine de mobilisation", "2026-11-02",
  "https://www.dhnet.be/dernieres-depeches/2026/11/02/crise-dans-leducation-des-lycees-bloques-a-laube-dune-semaine-de-mobilisation-JJWOSI7VUVGMHAZHONCJIWVFPQ/",
  agency="AFP")
S("lm_3nov", "LyonMag", "Mouvement lycéen et étudiant à Lyon : 23 lycées concernés, quatre établissements du supérieur bloqués", "2026-11-03",
  "https://www.lyonmag.com/article/154720/mouvement-lyceen-et-etudiant-a-lyon-23-lycees-concernes-quatre-etablissements-du-superieur-bloques",
  stype="Local online media")
S("noovo_5nov", "Noovo (AP)", "La grogne sociale monte en France: grèves et manifestations sous haute sécurité", "2026-11-05",
  "https://www.noovo.info/nouvelles/international/article/la-grogne-sociale-monte-en-france-greves-et-manifestations-sous-haute-securite/")

E("villeurbanne_28", "2026-09-28", "Attempted blockade at a Villeurbanne lycée turned tense; an asthmatic student was overcome by tear gas.",
  "lm_28", "À Villeurbanne, la situation a pris une tournure plus tendue dans la matinée", mun="Villeurbanne",
  notes="One of four metro lycées (Villeurbanne, Bron, Décines-Charpieu, Vaulx-en-Velin) with attempted blockades; school not named in snippet.")
INT("villeurbanne_28", "2026-09-28", "Reported use of tear gas", "Tear gas used; an asthmatic student needed emergency care.", "lm_28",
    "Une lycéenne asthmatique, fortement incommodée par les gaz lacrymogènes")
CON("villeurbanne_28", "Injury", "fortement incommodée par les gaz lacrymogènes", "lm_28", value=1, pop="High school students", severity="Gas inhalation, treated by emergency services")
AGG("2026-09-28", "2026-09-28", "Metropolis", "Métropole de Lyon", "Lycées with attempted blockades", "Quatre lycées de la métropole de Lyon", "Journalists (LyonMag)", "lm_28", value=4)
E("ampere_29", "2026-09-29", "Blockade of lycée Ampère continuing at noon; some teachers stood behind it.", "lm_29",
  "le blocage se poursuivait encore à midi", ins=("UAI:0690023A",), cat="B",
  notes="Teachers' presence makes it joint.")
E("merieux_29", "2026-09-29", "Blockade set up before 8 am at lycée Charles-Mérieux.", "lm_29", "un autre blocage a été mis en place avant 8 heures devant le lycée Charles-Mérieux",
  ins=("Charles Merieux", "Lyon"), time="before 08:00")
AGG("2026-09-29", "2026-09-29", "Department", "Rhône", "Arrests", "Les forces de l'ordre ont procédé à 44 interpellations", "Préfecture du Rhône", "lm_29", value=44)
E("cuzin_30", "2026-09-30", "A car was burnt during the protest outside lycée André-Cuzin.", "gaz_30", "Une voiture brûlée lors d'une manifestation de lycéens devant le lycée André Cuzin",
  ins=("Andre Cuzin", "Caluire-et-Cuire"), typ="RAL", status="Directly documented by one identifiable source")
INC("cuzin_30", "2026-09-30", "Material damage", "Fire affecting vehicles", "A car burnt.", "Unknown", "Private property", "gaz_30", "Une voiture brûlée")
AGG("2026-09-30", "2026-09-30", "Metropolis", "Lyon", "Arrests (mid-day)", "la police a procédé à 14 interpellations", "Police via AFP", "sud_30", value=14)
E("colbert_1oct", "2026-10-01", "A hostile group fired many mortars near lycée Colbert.", "lm_1oct", "Aux abords du lycée Colbert, de nombreux tirs de mortiers",
  ins=("Colbert", "Lyon"))
INC("colbert_1oct", "2026-10-01", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Many mortar fireworks fired by a group described as hostile.",
    "Unidentified individuals", "Unknown", "lm_1oct", "de nombreux tirs de mortiers ont été effectués par un groupe hostile")
E("ampere_1oct", "2026-10-01", "Large gathering outside lycée Ampère without reported overflow.", "lm_1oct", "où un rassemblement important est signalé",
  ins=("UAI:0690023A",), typ="RAL", more=(("amnesty", "Event_Summary", "Des lycéens manifestent devant le lycée Ampère à Lyon, le 1er octobre 2026"),),
  status="Independently corroborated", notes="Comparison case: no overflow observed at last update.")
AGG("2026-10-01", "2026-10-01", "Department", "Rhône", "Establishments affected; arrests; injured", "41 établissements touchés, 38 interpellations et 15 blessés", "Préfecture du Rhône", "lm_1oct_b", value=41)
RESP("2026-10-01", "PREFECTURE", "Préfet du Rhône", "Bans gatherings within 100 m of listed schools; recalls civil liability of parents", "lm_pref",
     quote="dans un rayon de 100 mètres autour des établissements concernés")
E("herriot_2oct", "2026-10-02", "Clashes outside lycée Édouard-Herriot; demonstrators set bins on fire; CRS massed at the school.",
  "lc_2oct", "Les heurts se poursuivent à Lyon, devant le lycée Edouard-Herriot", ins=("Edouard Herriot", "Lyon"), time="09:15")
INC("herriot_2oct", "2026-10-02", "Material damage", "Fire affecting refuse containers", "Bins set on fire.", "Other demonstrators", "Public property", "lc_2oct",
    "Les manifestants incendies des poubelles")
INT("herriot_2oct", "2026-10-02", "Police deployment", "CRS massed outside the school.", "lc_2oct", "Les CRS regroupés ce vendredi 2 octobre devant le lycée Edouard-Herriot",
    force="Police (CRS)")
E("lyon3_2oct", "2026-10-02", "Gathering at Université Jean-Moulin Lyon 3.", "lc_2oct", "Onze établissements (8 lycées, 2 collèges et l'université Lyon 3)",
  typ="CAM", ins=("Jean Moulin Lyon 3", "Lyon"))
AGG("2026-10-02", "2026-10-02", "Department", "Rhône", "Establishments closed", "44 établissement fermés ce vendredi", "Préfecture / Lyon Capitale", "lc_2oct", value=44)
E("lyon2_12oct", "2026-10-12", "Blockade of the Université Lumière Lyon 2 campuses; classes cancelled for the day.", "lc_12oct",
  "un blocus organisé sur les campus de la fac lyonnaise", typ="UBL", ins=("Lumiere Lyon 2", "Lyon"))
CON("lyon2_12oct", "Suspension of classes", "les cours étaient annulés ce lundi", "lc_12oct")
for k, frag, town in (("duchere_12", "Martiniere Duchere", "Lyon"), ("lacassagne_12", "Lacassagne", "Lyon"),
                      ("cbernard_12", "Claude Bernard", "Villefranche-sur-Saône")):
    E(k, "2026-10-12", f"Rally outside lycée {frag}.", "lc_12oct", "Des rassemblements ont notamment eu lieu au lycée", typ="RAL", ins=(frag, town))
AGG("2026-10-12", "2026-10-12", "Department", "Rhône", "Establishments impacted; arrests", "27 établissements impactés ... 13 interpellations", "Préfecture du Rhône", "lc_12oct", value=27,
    notes="19 lycées, 6 universities, 2 collèges")
RESP("2026-10-12", "PREFECTURE", "Préfet du Rhône", "Bans sale of fuel and mortar fireworks in the Rhône", "lc_12oct", quote="la vente de carburant et de mortiers interdite dans le Rhône")
E("ampere_2nov", "2026-11-02", "Bins blocked lycée Ampère on the first day back after the autumn holidays.", "dh_2nov", "Des poubelles bloquent le lycée Ampère à Lyon",
  ins=("UAI:0690023A",), status="Directly documented by one identifiable source")
REL("ampere_29", "ampere_1oct", "Continuation", "Repeated mobilization at the same school", "E1", "Same school")
REL("ampere_1oct", "ampere_2nov", "Continuation", "Resumption after holidays", "E1", "Same school", alt="National calls to resume on 2-3 Nov")
CON("ampere_2nov", "Distance teaching", "Le lycée Ampère passe en distanciel", "lm_3nov", notes="Applies to 3 Nov")
for k, frag in (("lyon1_3nov", "Claude Bernard Lyon 1"), ("lyon2_3nov", "Lumiere Lyon 2"), ("ens_3nov", "Ecole normale superieure de Lyon"), ("centrale_3nov", "Centrale")):
    E(k, "2026-11-03", f"Blockade of {frag} reported by the prefecture.", "lm_3nov", "Lyon 1, Lyon 2, l'École normale supérieure de Lyon et Centrale Lyon sont bloqués",
      typ="UBL", ins=({"Claude Bernard Lyon 1": ("UAI:0691774D",), "Lumiere Lyon 2": ("UAI:0691775E",), "Ecole normale superieure de Lyon": ("UAI:0694123G",), "Centrale": ("UAI:0690187D",)}[frag]))
AGG("2026-11-03", "2026-11-03", "Department", "Rhône", "Lycées with gatherings (9:30)", "des attroupements étaient recensés devant 23 lycées", "Préfecture du Rhône", "lm_3nov", value=23,
    notes="15 the day before; six arrests")
E("lyon_5nov", "2026-11-05", "Demonstration for higher wages in support of the lycée movement; riot police arrested demonstrators.",
  "noovo_5nov", "La police anti-émeute interpellent des manifestants", typ="DEM", cat="C", mun="Lyon", demands=("vie_chere",), mov="MOV_00004")
INT("lyon_5nov", "2026-11-05", "Arrests and detentions", "Riot police arrested demonstrators.", "noovo_5nov", "La police anti-émeute interpellent des manifestants")

SEARCH("Lyon lycée Ampère Cuzin Villeurbanne blocus octobre 2026 préfecture Rhône interpellations", "69", "Sept-Nov", 17, 15, 20,
       notes="One LyonMag live page (Condorcet, Lumière, Jean Perrin, Brossolette...) undated: kept as lead")
COVER("Auvergne-Rhône-Alpes", "Rhône", "Lyon", 1, 13, 22, "Partial", "Live pages read only in snippets; undated LyonMag list of ten blocked lycées to date; Bron, Vénissieux, Givors not detailed")
COVER("Auvergne-Rhône-Alpes", "Loire", "Lyon", 0, 0, 0, "Not searched", "Saint-Étienne: prefectoral bans suspended by TA Lyon on 7 Oct (NAT); no event coded")
COVER("Auvergne-Rhône-Alpes", "Ain", "Lyon", 0, 0, 0, "Not searched", "No search")
