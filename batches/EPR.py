# Europresse batch 1: query EP_0001 (Aix-en-Provence, broader movements), exports EP_0001_a/b/c.
# Sources are defined from europresse/articles.csv (built by scripts/parse_europresse.py, kept local), so that
# each source carries its Europresse document ID, geographic coverage and access type (full text or teaser).
# When articles.csv is present the batch refreshes europresse/epr_sources.csv, a metadata-only extract of the
# articles used here; on a public clone, where articles.csv is absent, the batch reads that extract instead.
BATCH = "EPR"

import csv as _csv
import os as _os
import re as _re

_EPDIR = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "europresse")
_FULL = _os.path.join(_EPDIR, "articles.csv")          # local only (licensed material, not published)
_SNAP = _os.path.join(_EPDIR, "epr_sources.csv")       # published: bibliographic metadata of the sources used here
_SNAP_COLS = ["Doc_ID", "Query_IDs", "Source", "Source_Type", "Coverage", "Date", "Title", "Access", "URL", "Duplicate_Of"]
_HAVE_FULL = _os.path.exists(_FULL)
_ART = list(_csv.DictReader(open(_FULL if _HAVE_FULL else _SNAP, encoding="utf-8")))
_USED = []


def EPS(key, title_fragment, date=None):
    """Define a source from the Europresse article table by title fragment (and date when ambiguous)."""
    m = [r for r in _ART if title_fragment in r["Title"] and not r["Duplicate_Of"] and (date is None or r["Date"] == date)]
    m.sort(key=lambda r: (r["Access"] != "Full text", r["Coverage"] not in ("Régionale", "Provinciale")))
    if not m:
        raise ValueError(f"EPS: no Europresse article for {title_fragment!r}")
    r = m[0]
    _USED.append(r)
    url = r["URL"] if r["URL"].startswith("http") else "europresse:" + r["Doc_ID"]
    S(key, r["Source"], r["Title"], r["Date"], url, access="Europresse " + ("full text" if r["Access"] == "Full text" else "teaser"),
      stype=(r["Source_Type"] or "Press").replace("Presse • ", ""), coverage=r["Coverage"],
      notes=f"Europresse {r['Doc_ID']}; query {r['Query_IDs']}")


# ---------------- sources ----------------
EPS("lp_breves", "Brèves manifestations", "2026-10-07")
EPS("fi_5oct", "les accusations de violences policières se multiplient")
EPS("fi_10mes", "dix mesures d’urgence")
EPS("nm_7oct", "Plus il attend, plus le gouvernement")
EPS("afp_13oct", "à quoi s'attendre pour \"l'acte V\"")
EPS("actu_6oct", "7000 manifestants à Marseille")
EPS("lp_24oct", "Des commerçants entre crainte et expectative")
EPS("lpt_24oct", "à Marseille, un calme étrange")
EPS("lpa_19oct", "Démission refusée de Laurent Nuñez")
EPS("fb_19oct", "Après le chaos, la colère")
EPS("lp_23oct", "Manifs interdites, couvre-feu élargi")
EPS("lp_25oct", "L’interdiction de manifester avait été en partie suspendue")
EPS("fb_24oct", "un cortège intersyndical s'est élancé des Réformés")
EPS("int_24oct", "Manifestations du 24 octobre, en direct")
EPS("lp_1nov", "Un défilé porteur")
EPS("nm_3nov", "Manif du 31 octobre à Nice")
EPS("lpa_30oct", "31 octobre : Rennes, Bordeaux, Lyon, Nice")
EPS("lp_6nov_aix", "Une manif massive au départ de la Rotonde")
EPS("lp_6nov_salon", "Travailleurs et lycéens mobilisés")
EPS("fb_lettres", "La faculté des Lettres d'Aix-en-Provence")
EPS("actu_5nov", "Grève du 5 novembre à Marseille : entre 14.000 et 150.000")
EPS("lp_7nov", "La fac bloquée, avant une nouvelle manif")
EPS("lp_8nov", "450 manifestants hier")
EPS("fb_7nov", "5 200 manifestants à Marseille")
EPS("mar_8nov", "17 interpellations et des tensions à Marseille")
EPS("afp_10nov_a", "étudiants et lycéens restent mobilisés dans la rue", "2026-11-10")
EPS("afp_10nov_b", "étudiants, lycéens et enseignants à nouveau mobilisés mardi", "2026-11-10")
EPS("fig_zola", "Couloirs calcinés")
EPS("sop_11nov", "49 lycées bloqués, une élue agressée")
EPS("yah_25nov", "Deux ados arrêtés après l’incendie")
EPS("ofw_10nov", "La mobilisation des lycéens s’est poursuivie ce mardi")
EPS("oml_11nov", "Pas de trêve pour la jeunesse")
EPS("fb_14nov", "Mobilisation en baisse à Marseille")
EPS("mar_20nov", "manifestations non déclarées interdites ce week-end dans huit communes")
EPS("lp_22nov", "Une mobilisation en demi-teinte")
EPS("mar_22nov", "4 600 participants")
EPS("f3_21nov", "tracé officiel pas respecté")

# ---------------- 5-8 October ----------------
AGG("2026-10-05", "2026-10-05", "National", "France", "Establishments with actions or disruptions", "589 établissements «ont fait ou font l’objet d’actions ou de perturbations»",
    "Ministère de l'Éducation nationale", "fi_5oct", value=589)
AGG("2026-10-05", "2026-10-05", "National", "France", "University sites blocked (claim)", "l’Union étudiante a recensé 32 sites universitaires bloqués ce lundi", "Union étudiante", "fi_5oct", value=32)
AGG("2026-10-05", "2026-10-05", "National", "France", "Arrests; police and gendarmes injured", "quelque 984 interpellations ce lundi", "Ministère de l'Intérieur", "fi_5oct", value=984,
    notes="65 members of the security forces injured the same day")
E("sorbonne_nouvelle_5oct", "2026-10-05", "A CRS company removed about 500 students gathered inside the Sorbonne Nouvelle site in the 12th arrondissement, according to the CGT.",
  "fi_5oct", "les agents ont délogé les quelque 500 étudiants rassemblés à l’intérieur de l’université", typ="OCC", ins=("UAI:0751719L",),
  part=(("University students", "les quelque 500 étudiants", "CGT", 500),), status="Reported by one identifiable source")
INT("sorbonne_nouvelle_5oct", "2026-10-05", "Evacuation of occupied building", "CRS company removed students from the building.", "fi_5oct",
    "une importante opération menée par une compagnie de CRS", force="Police (CRS)", outcome="Occupation ended")
AGG("2026-10-05", "2026-10-05", "National", "France", "Universities blocked on the eve of 6 Oct (claim)", "18 universités étaient bloquées – sur un total de 30 sites différents",
    "Union étudiante", "fi_10mes", value=18)
for k, mun, frag, uai, summary, quote, typ, cat in (
        ("isle_6oct", "L'Isle-sur-la-Sorgue", "Benoit", "UAI:0840021S", "A few demonstrators at lycée Benoît; the gendarmerie closed the entrance but let non-demonstrators through; one arrest.",
         "l’entrée du lycée Benoît était fermée par la gendarmerie", "RAL", "A"),
        ("carpentras_6oct", "Carpentras", "Fabre", "UAI:0840015K", "Pupils demonstrated calmly outside lycée Fabre, with many teachers and parents in support.",
         "devant le lycée Fabre, les enseignants étaient nombreux à soutenir les élèves", "RAL", "B")):
    E(k, "2026-10-06", summary, "lp_breves", quote, typ=typ, cat=cat, ins=(uai,), status="Directly documented by one identifiable source",
      notes="Brief in La Provence (Vaucluse edition), 7 Oct, relayed under another title in Europresse.")
INT("isle_6oct", "2026-10-06", "Police deployment and arrest", "Gendarmerie closed the entrance; one arrest.", "lp_breves", "Les forces de l’ordre ont procédé à une seule interpellation",
    force="Gendarmerie")
CON("isle_6oct", "Arrest", "une seule interpellation", "lp_breves", value=1, pop="Not specified")
RESP("2026-10-06", "PREFECTURE", "Préfet de Vaucluse", "Banned gatherings near lycée Val de Durance in Pertuis; the order was overturned by the administrative court of Nîmes hours later",
     "lp_breves", quote="décision finalement retoquée par le tribunal administratif de Nîmes")
E("aix_6oct", "2026-10-06", "Acte III march in Aix-en-Provence, joined in the morning by teachers and pupils of lycée Val de Durance (Pertuis) after the ban near their school.",
  "lp_breves", "professeurs et élèves ont rejoint Aix-en-Provence dans la matinée afin de participer à la manifestation", typ="DEM", cat="B",
  mun="Aix-en-Provence", status="Reported by one identifiable source", notes="Size of the Aix march not given in this brief.")
AGG("2026-10-06", "2026-10-06", "Department", "Bouches-du-Rhône", "Demonstrators and arrests", "7000 manifestants à Marseille et dans les Bouches-du-Rhône, 8 interpellations",
    "Not specified (actu.fr)", "actu_6oct", value=7000, notes="Europresse teaser; 8 arrests")
AGG("2026-10-06", "2026-10-06", "National", "France", "Lycées disrupted; demonstrators in Paris", "56 000 manifestants à Paris et 891 lycées perturbés", "Gouvernement", "nm_7oct",
    value=891, notes="266 000 demonstrators nationally; 488 arrests and 43 police and gendarmes injured")
AGG("2026-10-06", "2026-10-06", "National", "France", "Arrests", "488 interpellations ont eu lieu mardi", "Ministère de l'Intérieur", "nm_7oct", value=488)
AGG("2026-10-08", "2026-10-08", "National", "France", "Demonstrators (range)", "entre 72 000 et 130 000 jeudi 8 octobre", "Police and unions", "afp_13oct", vmin=72000, vmax=130000)
AGG("2026-09-28", "2026-10-12", "National", "France", "Arrests (cumulative), share of minors", "6 500 interpellations (dont 86 % de mineurs)", "Not specified (AFP-relayed article)", "afp_13oct",
    value=6500, notes="IGPN seized 24 times for aggravated violence documented on video")

# ---------------- 17-25 October ----------------
E("aix_17oct", "2026-10-17", "About 4,000 people marched without incident in Aix-en-Provence over the weekend of 17-18 October.", "lp_24oct",
  "4 000 manifestants qui ont défilé sans heurt le week-end des 17 et 18 octobre", typ="DEM", cat="C", mun="Aix-en-Provence", mov="MOV_00003",
  end="2026-10-18", prec="day", part=(("Total participants", "les quelque 4 000 manifestants", "Not specified", 4000),), demands=("vie_chere",))
E("bdr_roads_17oct", "2026-10-17", "Undeclared gatherings blocked traffic on several public roads around Aix-en-Provence, Arles and Salon-de-Provence, as recalled by the administrative court.",
  "lp_25oct", "ont \" bloqué la circulation sur plusieurs voies publiques\"", typ="RBL", cat="D", mun="Aix-en-Provence", mov="MOV_00003",
  place="Roads around Aix-en-Provence, Arles, Salon-de-Provence", notes="Several sites; split when local reports are available.")
E("aix_motorway_oct", "2026-10-24", "The Convergence citoyenne 13 collective blocked portions of motorway on the outskirts of Aix-en-Provence on Saturdays in the weeks before 7 November.",
  "lp_7nov", "bloquer des axes en périphérie de la ville comme cela s’est fait les semaines précédentes", typ="RBL", cat="D", mun="Aix-en-Provence",
  mov="MOV_00005", prec="month", end="2026-10-31", notes="Exact Saturdays not given; collective meets each Saturday since 17 Oct.")
AGG("2026-10-17", "2026-10-17", "Municipality", "Marseille", "Shops damaged; police injured", "quelque 600 magasins ont été dégradés, si ce n'est ravagés et une centaine de policiers blessés",
    "Not specified (Le Point)", "lpt_24oct", value=600)
AGG("2026-10-17", "2026-10-19", "National", "France", "Arrests; police and gendarmes injured", "2 400 personnes ont été interpellées quand près d’un millier de forces de l’ordre ont été blessées",
    "Not specified (Le Parisien)", "lpa_19oct", value=2400, notes="Weekend of 17-18 Oct; further looting in Paris on Sunday evening")
RESP("2026-10-18", "ELYSEE", "Emmanuel Macron", "Televised address condemning the violence of 17 October; wishes to let prefects and mayors ban demonstrations",
     "fb_19oct", quote="disant vouloir laisser la main aux préfets et aux maires pour éventuellement interdire des manifestations")
RESP("2026-10-19", "MININT", "Laurent Nuñez", "Offered his resignation after the looting and riots, considering himself responsible; refused",
     "lpa_19oct", quote="en se considérant comme « responsable de tout ce qui se passe »")
E("louvre_19oct", "2026-10-19", "The Louvre was blocked on Monday morning by demonstrators, including art students, in support of the lycéens.", "lpa_19oct",
  "Le musée du Louvre est bloqué ce lundi matin par des manifestants", typ="RAL", cat="B", mun="Paris", place="Musée du Louvre",
  status="Reported by one identifiable source", notes="Europresse dates the item 26 Oct; its URL and content place it on Monday 19 Oct.")
RESP("2026-10-20", "PREFECTURE", "Préfet des Bouches-du-Rhône", "Curfew for minors from Tuesday night in central Marseille and the commercial zones of Les Paluds and Plan-de-Campagne",
     "lp_23oct", quote="il concernait uniquement les mineurs depuis mardi soir dans le centre-ville de Marseille")
RESP("2026-10-22", "PREFECTURE", "Jacques Witkowski, préfet des Bouches-du-Rhône", "Banned all demonstrations, declared or not, on 24 October in the 31 communes of over 10,000 inhabitants and extended the curfew to adults",
     "lp_23oct", quote="le préfet interdit le samedi toutes les manifestations, déclarées ou non déclarées")
RESP("2026-10-24", "TA", "Tribunal administratif de Marseille", "Partly suspended the ban at the request of the CGT, LDH and Syndicat de la magistrature, allowing rallies in Gardanne, Istres, Martigues, Miramas and Tarascon",
     "lp_25oct", quote="avait finalement été suspendue partiellement par le tribunal administratif de Marseille")
E("mars_24oct", "2026-10-24", "Acte II intersyndical march in Marseille from the Réformés to the Porte d'Aix on a route avoiding the hyper-centre, under a heavy police presence (six CRS companies, armoured vehicles, water cannon); the mayor praised the police set-up.",
  "fb_24oct", "Le cortège part des Réformés à 14h pour rejoindre la Porte d'Aix", typ="DEM", cat="D", mun="Marseille", mov="MOV_00003", time="14:00",
  more=(("lpt_24oct", "Event_Summary", "Six compagnies de CRS et des Centaure"), ("int_24oct", "Event_Summary", "ayant permis à des dizaines de milliers de personnes de manifester pacifiquement")),
  status="Independently corroborated", demands=("vie_chere",))
INT("mars_24oct", "2026-10-24", "Police deployment and preventive arrests", "Heavy deployment; a young man arrested after a bag check at the top of the Canebière.",
    "lpt_24oct", "un jeune homme vient d'être interpellé après le contrôle de son sac", force="Police (CRS)")
E("clermont_24oct", "2026-10-24", "Tensions on the margins of the Clermont-Ferrand march: a protester lost two fingers and a CRS officer was taken to hospital as an emergency.",
  "int_24oct", "un manifestant a perdu deux doigts, tandis qu'un CRS blessé a dû être transporté d'urgence", typ="DEM", cat="D", mun="Clermont-Ferrand", mov="MOV_00003",
  status="Reported by one identifiable source", notes="L'Internaute citing Le Parisien.")
CON("clermont_24oct", "Injury", "un manifestant a perdu deux doigts", "int_24oct", value=1, pop="Demonstrators", severity="Loss of two fingers")
CON("clermont_24oct", "Injury", "un CRS blessé a dû être transporté d'urgence au CHU", "int_24oct", value=1, pop="Police and gendarmes", severity="Hospitalised")

# ---------------- 31 October ----------------
RESP("2026-10-30", "PREFECTURE", "Emmanuelle Dubée, préfète d'Ille-et-Vilaine", "Banned the march declared by the unions in Rennes for 31 October, for lack of agreement on the route",
     "lpa_30oct", quote="l’interdiction de la manifestation déclarée par les syndicats, faute d’accord sur le parcours")
RESP("2026-10-30", "PREFECTURE", "Marc Zarrouati, préfet délégué (Gironde)", "Agreed the intersyndicale route through central Bordeaux for 31 October",
     "lpa_30oct", quote="la préfecture a trouvé un accord avec l’intersyndicale pour le parcours")
E("aix_31oct", "2026-10-31", "Despite the prefectoral ban on undeclared demonstrations, about 800 people (700 at the peak according to the police) marched calmly from the Rotonde; lycéens took part; police blocked the march before the courthouse.",
  "lp_1nov", "un cortège d’environ 800 manifestants a défilé dans le calme à Aix", typ="DEM", cat="C", mun="Aix-en-Provence", mov="MOV_00003", time="14:00",
  part=(("Total participants", "environ 800 manifestants", "Journalists", 800), ("Total participants", "700 au plus fort", "Police", 700)), demands=("vie_chere",))
INT("aix_31oct", "2026-10-31", "Blocking of route", "Police blocked the march around 15:00 before the courthouse.", "lp_1nov", "fait face à un obstacle, juste avant le tribunal judiciaire")
E("nice_31oct", "2026-10-31", "Acte III march in Nice declared by Solidaires 06 (4,200 according to the prefecture) on a route avoiding avenue Jean-Médecin; masked groups and mortar fire after the dispersal; eight people in custody, five of them minors.",
  "nm_3nov", "avait réuni 4 200 personnes selon la préfecture", typ="DEM", cat="D", mun="Nice", mov="MOV_00003",
  part=(("Total participants", "4 200 personnes", "Préfecture des Alpes-Maritimes", 4200),), demands=("vie_chere",))
INC("nice_31oct", "2026-10-31", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Masked groups and mortar fire after the dispersal.",
    "Unidentified individuals", "Police", "nm_3nov", "Des regroupements de personnes masquées et des tirs de mortiers")
CON("nice_31oct", "Police custody", "Huit personnes ont été placées en garde à vue", "nm_3nov", value=8, pop="Persons arrested", authority="Procureur de Nice", notes="Five minors")

# ---------------- 5-7 November ----------------
E("aix_5nov", "2026-11-05", "Interprofessional strike march in Aix-en-Provence from the Rotonde: students, workers, retirees and gilets jaunes, about 4,000 (2,100 police, 15,000 CGT); students spoke outside the rectorat.",
  "lp_6nov_aix", "un cortège diversifié, fort d’environ 4 000 personnes", typ="DEM", cat="C", mun="Aix-en-Provence", mov="MOV_00004", time="10:30",
  part=(("Total participants", "environ 4 000 personnes", "Journalists", 4000), ("Total participants", "2 100 selon la police", "Police", 2100),
        ("Total participants", "15 000 pour la CGT", "CGT", 15000)), demands=("vie_chere", "parcoursup"))
E("salon_5nov", "2026-11-05", "Interprofessional strike march in Salon-de-Provence from the town hall, with pupils of lycée de l'Empéri.", "lp_6nov_salon",
  "La manifestation de Salon-de-Provence a commencé devant l’hôtel de ville à 10 h 30", typ="DEM", cat="C", mun="Salon-de-Provence", mov="MOV_00004", time="10:30",
  more=(("lp_6nov_salon", "Event_Summary", "les élèves du lycée de l’Empéri ne s’étaient pas mobilisés"),))
E("mars_5nov", "2026-11-05", "Interprofessional strike march in Marseille: between 14,000 and 150,000 according to the sources; first tensions in the city centre.", "actu_5nov",
  "entre 14.000 et 150.000 manifestants ont défilé, premières tensions en centre-ville", typ="DEM", cat="D", mun="Marseille", mov="MOV_00004",
  part=(("Total participants", "entre 14.000 et 150.000", "Police / unions (range)", None),), notes="Europresse teaser.")
E("aixlettres_5nov", "2026-11-05", "Students of the Faculté des Lettres in Aix obtained the reopening of the faculty on condition that they could organise their actions there.", "fb_lettres",
  "Les étudiants de la Faculté des Lettres ont obtenu une ouverture de leur faculté", typ="CAM", ins=("UAI:0134009M",), mun="Aix-en-Provence",
  place="Faculté des lettres (Schuman campus area)", status="Reported by one identifiable source", notes="Europresse teaser; the teaser's '5 octobre' read as 5 November (article date).")
E("aixdroit_6nov", "2026-11-06", "Blockade of the law and political science faculty of Aix-Marseille Université (avenue Robert-Schuman) and other university sites in Aix; the dean, who had asked police not to intervene, was floured by people outside the blockade.",
  "lp_7nov", "fait l’objet d’un blocus ce vendredi", typ="UBL", ins=("UAI:0134009M",), mun="Aix-en-Provence",
  place="Faculté de droit, campus Schuman", status="Directly documented by one identifiable source")
INC("aixdroit_6nov", "2026-11-06", "Physical violence and confrontations", "Assault on staff (flouring)", "The dean was floured around 10:00.", "Individuals not part of the blockade",
    "Education staff", "lp_7nov", "est enfariné par des individus qui n’étaient pas dans le blocus")
E("aix_7nov", "2026-11-07", "Acte IV unauthorised march in Aix led mainly by students (400 to 500 according to the police), with about thirty gilets jaunes; passed the law and arts faculties; a young man reportedly arrested by a plain-clothes officer at the dispersal.",
  "lp_8nov", "plutôt dans les 400 à 500 personnes - et c'est la police qui le dit", typ="DEM", cat="C", mun="Aix-en-Provence", mov="MOV_00003", time="14:00",
  part=(("Total participants", "400 à 500 personnes", "Police", 450),), more=(("fb_7nov", "Event_Summary", "plus de 500 à Aix-en-Provence"),),
  status="Independently corroborated")
CON("aix_7nov", "Police custody", "un jeune aurait été interpellé par un policier en civil et placé en garde à vue", "lp_8nov", value=1, pop="Demonstrators",
    status="Reported by one identifiable source", notes="Witness accounts")
E("mars_7nov", "2026-11-07", "Acte IV march in Marseille for youth and against the cost of living: 5,200 participants; 17 arrests and tensions.", "fb_7nov",
  "à Marseille, 5 200 personnes ont manifesté", typ="DEM", cat="C", mun="Marseille", mov="MOV_00003",
  part=(("Total participants", "5 200 personnes", "Not specified", 5200),), more=(("mar_8nov", "Event_Summary", "La journée de mobilisation pour la jeunesse et contre la vie chère"),),
  status="Independently corroborated", notes="Europresse teasers.")
CON("mars_7nov", "Arrest", "17 interpellations", "mar_8nov", value=17, pop="Not specified")

# ---------------- 9-10 November ----------------
E("rennes2_9nov", "2026-11-09", "Police intervened on Monday evening at Rennes 2 to end the blockade and occupation by 300 students; the university stayed closed on 10 November amid great tension.",
  "oml_11nov", "lever le blocage et l’occupation de 300 étudiants, dans un contexte de grande tension", typ="OCC", ins=("UAI:0350937D",),
  part=(("University students", "300 étudiants", "Présidence de Rennes 2", 300),), status="Independently corroborated",
  more=(("afp_10nov_b", "Event_Summary", "les policiers sont intervenus lundi soir pour lever un blocage"),))
INT("rennes2_9nov", "2026-11-09", "Evacuation of occupied building", "Police ended the blockade and occupation.", "oml_11nov", "les policiers étaient intervenus dans cette université",
    outcome="Occupation ended")
CON("rennes2_9nov", "Closure of institution", "reste fermée mardi dans un contexte de \"grande tension\"", "afp_10nov_b", authority="Présidence de Rennes 2")
E("stseb_9nov", "2026-11-09", "Mortar fire outside a lycée in Saint-Sébastien-sur-Loire; several pupils slightly injured; a 16-year-old arrested the next day.", "ofw_10nov",
  "interpellé après des tirs de mortiers devant le lycée", typ="RIOT", mun="Saint-Sébastien-sur-Loire",
  status="Reported by one identifiable source", notes="Which of the town's lycées is not named; RIOT used for mortar fire at a school.")
CON("stseb_9nov", "Injury", "plusieurs élèves légèrement blessés lundi", "ofw_10nov", pop="High school students", severity="Light")
CON("stseb_9nov", "Arrest", "un adolescent de 16 ans a été interpellé", "ofw_10nov", value=1, pop="Minors")
AGG("2026-11-09", "2026-11-09", "Municipality", "Bègles", "Head teacher injured", "un proviseur a été blessé à la tête à Bègles", "Ministre de l'Éducation nationale", "ofw_10nov", value=1)
AGG("2026-09-17", "2026-11-10", "National", "France", "Persons injured: education staff (cumulative)", "Soit 240 personnels de l’Éducation nationale depuis septembre",
    "Ministre de l'Éducation nationale", "ofw_10nov", value=240)
E("chelles_10nov", "2026-11-10", "Outside lycée Gaston-Bachelard, a pupil threw a closed bottle full of petrol at the chest of a regional councillor and deputy mayor who was mediating for classes to resume; complaint filed, investigation for attempted murder.",
  "afp_10nov_a", "Elle a reçu sur le torse une bouteille d'essence fermée et pleine", typ="SBL", ins=("UAI:0770922J",),
  more=(("sop_11nov", "Event_Summary", "Une élue a été heurtée hier par une bouteille d’essence"),), status="Independently corroborated")
INC("chelles_10nov", "2026-11-10", "Physical violence and confrontations", "Assault on elected official (thrown object)", "Bottle of petrol thrown at a local elected official.",
    "High school student", "Elected official", "afp_10nov_a", "un élève a jeté une bouteille d'essence sur une élue")
CON("chelles_10nov", "Judicial investigation", "une enquête pour tentative d'homicide volontaire a été ouverte", "afp_10nov_a")
RESP("2026-11-10", "MEN", "Édouard Geffray", "Condemned the attack and visited lycée Gaston-Bachelard", "afp_10nov_a", quote="un comportement qui s'appelle un crime", ev="chelles_10nov")
RESP("2026-11-10", "ELYSEE", "Emmanuel Macron", "Reacted to the attack on the councillor in Chelles", "sop_11nov", quote="La violence n’a pas sa place en démocratie", ev="chelles_10nov")
E("zola_10nov", "2026-11-10", "Around 5:40, several individuals entered lycée Émile-Zola, regularly blocked since the start of the movement, and set fire to a bin outside a classroom; 40 classrooms affected; school closed all day.",
  "fig_zola", "plusieurs individus se sont introduits dans l’établissement et ont mis le feu à une poubelle", typ="RIOT", ins=("UAI:0130001F",), time="05:40",
  more=(("sop_11nov", "Event_Summary", "régulièrement bloqué depuis le début du mouvement lycéen"),), status="Independently corroborated",
  notes="Prosecutor: no link with the protest movement established at this stage (10-11 Nov). Two teenagers arrested on 25 Nov (Europresse teaser, 20 Minutes/AFP).")
INC("zola_10nov", "2026-11-10", "Material damage", "Fire affecting educational institution", "Deliberate fire; corridors charred, 40 classrooms affected.", "Unidentified individuals",
    "Educational institution", "sop_11nov", "« Quarante salles de classe sont impactées, les couloirs calcinés", attribution="Région: deliberate; parquet: no link with movement established")
CON("zola_10nov", "Closure of school", "qui est resté fermé toute la journée, a indiqué le rectorat", "sop_11nov", authority="Rectorat d'Aix-Marseille")
CON("zola_10nov", "Judicial investigation", "dégradation par moyen dangereux et mise en danger de la vie d’autrui", "sop_11nov", authority="Parquet d'Aix-en-Provence")
CON("zola_10nov", "Arrest", "Deux ados arrêtés après l’incendie d’un lycée à Aix-en-Provence", "yah_25nov", value=2, pop="Minors", notes="25 Nov; Europresse teaser")
E("stexupery_lyon_10nov", "2026-11-10", "About 200 demonstrators gathered outside lycée Saint-Exupéry in Lyon; two young people slightly injured when police used tear gas in response to mortar fire; two arrests.",
  "afp_10nov_b", "Environ 200 manifestants se sont retrouvés devant le lycée Saint-Exupéry", typ="RAL", ins=("UAI:0690031J",),
  part=(("Total participants", "Environ 200 manifestants", "Journalists (AFP)", 200),), status="Directly documented by one identifiable source")
INC("stexupery_lyon_10nov", "2026-11-10", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Mortar fire at police.", "Unknown", "Police",
    "afp_10nov_b", "en réponse à des tirs de mortiers")
INT("stexupery_lyon_10nov", "2026-11-10", "Reported use of tear gas", "Tear gas in response to mortar fire.", "afp_10nov_b", "les forces de l'ordre ont fait usage de lacrymogène")
CON("stexupery_lyon_10nov", "Injury", "deux jeunes ont été légèrement blessés", "afp_10nov_b", value=2, pop="Young people", severity="Light")
CON("stexupery_lyon_10nov", "Arrest", "Deux personnes ont été interpellées, selon la préfecture", "afp_10nov_b", value=2, pop="Not specified")
AGG("2026-11-10", "2026-11-10", "Department", "Rhône", "Lycées closed (distance teaching)", "13 lycées et l'université Lyon 2 restent fermés, avec des cours en distanciel",
    "Not specified (AFP)", "afp_10nov_b", value=13, notes="Gatherings outside seven establishments early in the morning")
E("paris_10nov", "2026-11-10", "Youth organisations and teachers marched calmly from the Panthéon to place d'Italie: 5,900 according to the police prefecture, 10,000 according to Interfac IDF.",
  "oml_11nov", "reliant Panthéon à la Place d’Italie", typ="DEM", cat="B", mun="Paris",
  part=(("Total participants", "5 900 selon la préfecture de police", "Préfecture de police", 5900), ("Total participants", "10 000 selon Interfac IDF", "Interfac IDF", 10000)),
  status="Independently corroborated", more=(("afp_10nov_a", "Event_Summary", "ont défilé dans le calme et une ambiance bon enfant"),))
E("tls_10nov", "2026-11-10", "3,500 people, many of them young, demonstrated in central Toulouse, according to the prefecture.", "oml_11nov",
  "À Toulouse, 3 500 personnes, dont de nombreux jeunes, ont manifesté dans le centre", typ="DEM", cat="B", mun="Toulouse",
  part=(("Total participants", "3 500 personnes", "Préfecture de la Haute-Garonne", 3500),))
E("rennes_10nov", "2026-11-10", "A very young cortège walked calmly through Rennes for two hours; police blocked its advance 300 m before the end, where an impromptu concert followed.",
  "afp_10nov_a", "un cortège très jeune a déambulé dans le calme pendant deux heures", typ="DEM", mun="Rennes")
INT("rennes_10nov", "2026-11-10", "Blocking of route", "Police blocked the march 300 m from its end.", "afp_10nov_a", "les forces de l'ordre bloquaient l'avancée des manifestants")

# ---------------- 14-22 November ----------------
E("mars_14nov", "2026-11-14", "Acte V march in Marseille: 3,500 according to the police prefecture, 2,000 fewer than the previous Saturday.", "fb_14nov",
  "3 500 personnes ont défilé selon la préfecture de police", typ="DEM", cat="D", mun="Marseille", mov="MOV_00003",
  part=(("Total participants", "3 500 personnes", "Préfecture de police des Bouches-du-Rhône", 3500),), notes="Europresse teaser.")
RESP("2026-11-20", "PREFECTURE", "Préfet des Bouches-du-Rhône", "Banned undeclared demonstrations and rallies from 20 November 19:00 to 23 November 05:00 in eight communes",
     "lp_22nov", quote="d’interdire les manifestations et rassemblements revendicatifs non déclarés")
RESP("2026-11-20", "PREFECTURE", "Préfet des Bouches-du-Rhône", "Orders covering eight communes for the weekend of 21 November", "mar_20nov",
     quote="manifestations non déclarées interdites ce week-end dans huit communes")
E("aix_21nov", "2026-11-21", "Acte VI in Aix: only about a hundred people gathered at the Rotonde in response to the call of lycéens, students and political parties, despite the prefectoral ban.",
  "lp_22nov", "une petite centaine de manifestants s'est réunie hier à 14h au niveau de la Rotonde", typ="DEM", cat="C", mun="Aix-en-Provence", mov="MOV_00003",
  time="14:00", part=(("Total participants", "une petite centaine de manifestants", "Journalists", 100),))
E("mars_21nov", "2026-11-21", "Acte VI march in Marseille (4,600 participants); the official route was not respected; bins and two cars set on fire; tensions in the 4th and 5th arrondissements.",
  "mar_22nov", "4 600 manifestants ont défilé cet après-midi du samedi 21 novembre 2026", typ="DEM", cat="D", mun="Marseille", mov="MOV_00003", time="15:00",
  part=(("Total participants", "4 600 manifestants", "Not specified", 4600),), more=(("f3_21nov", "Event_Summary", "tracé officiel pas respecté, des poubelles et deux voitures incendiées"),),
  status="Independently corroborated", notes="Europresse teasers.")
INC("mars_21nov", "2026-11-21", "Material damage", "Fire affecting vehicles", "Bins and two cars set on fire.", "Unidentified individuals", "Private property",
    "f3_21nov", "des poubelles et deux voitures incendiées")

SEARCH("EP_0001 (Europresse): Aix-en-Provence AND broader-movement terms AND action terms; exports a (50), b (43), c (204, full range)",
       "13", "Sept-Nov", 207, 75, 39,
       notes="Europresse; 122 teasers and 85 full texts after merging; off-topic hits (Daillet trial, lifestyle, Medef) ignored; national roundups used for national figures")
COVER("Provence-Alpes-Côte d'Azur", "Bouches-du-Rhône (Aix, Marseille, Salon) and Vaucluse", "Aix-Marseille", 1, 75, 39, "Partial",
      "Europresse query EP_0001 only; Marseille school-level queries (EP_0004 to EP_0006) not yet run")


# ---------------- refresh the published metadata extract ----------------
if _HAVE_FULL:
    _seen = set()
    with open(_SNAP, "w", encoding="utf-8", newline="") as _fh:
        _w = _csv.DictWriter(_fh, fieldnames=_SNAP_COLS, extrasaction="ignore")
        _w.writeheader()
        for _r in sorted(_USED, key=lambda r: r["Doc_ID"]):
            if _r["Doc_ID"] not in _seen:
                _seen.add(_r["Doc_ID"])
                _w.writerow(_r)
