# Open-web survey, round 2 (26 Nov): 17 October in other cities, 14 November (acte V), 17 November strike,
# national figures for 29 Sept to 2 Oct, Grenoble and Le Havre.
BATCH = "WB2"

S("ecom_19oct", "Économie Matin", "Manifestations du 17 octobre : un week-end marqué par des violences, des pillages et d'importantes dégradations", "2026-10-19",
  "https://www.economiematin.fr/?p=234353", stype="Economic news site")
S("amf_bilan", "Maire-info (AMF)", "17 octobre : premier bilan d'une journée de chaos dans plus d'une vingtaine de villes", "2026-10-19",
  "https://www.amf.asso.fr/documents-17-octobre-premier-bilan-dune-journee-chaos-dans-plus-dune-vingtaine-villes/43371", stype="Local-government news service")
S("dh_pill", "DH (AFP)", "Les grandes villes en proie aux pillages en marge des manifestations", "2026-10-17",
  "https://www.dhnet.be/dernieres-depeches/2026/10/17/les-grandes-villes-en-proie-aux-pillages-en-marge-des-manifestations-YXOUR7ZPWFFDLGUOMQJKYRVG2U/", agency="AFP")
S("rfi_18oct", "RFI (via Dakaractu)", "« La France tourne mal »: un 17 octobre marqué par une forte mobilisation sociale et des violences", "2026-10-18",
  "https://www.dakaractu.com/La-France-tourne-mal-un-17-octobre-marque-par-une-forte-mobilisation-sociale-et-des-violences_a277183.amp.html",
  stype="Public international radio (relayed)")
S("fnh_17oct", "Finances News Hebdo", "France : la colère contre la vie chère embrase plusieurs villes", "2026-10-17",
  "https://fnh.ma/articles/france-la-colere-contre-la-vie-chere-embrase-plusieurs-villes", stype="Foreign news site")
S("gaz_actev", "La Gazette France (AFP)", "Acte V du mouvement social : des revendications variées, un peu moins d'affluence", "2026-11-14",
  "https://www.lagazettefrance.fr/article/pour-l-acte-v-du-mouvement-social-samedi-des-mobilisations-aux-revendications-variees", agency="AFP")
S("eur_14nov", "Euronews", "Vie chère, moyens pour l'éducation, protection infantile : nouveau samedi de mobilisation dans toute la France", "2026-11-14",
  "https://fr.euronews.com/video/2026/11/14/vie-chere-moyens-pour-leducation-protection-infantile-nouveau-samedi-de-mobilisation-dans-")
S("noovo_14nov", "Noovo Info (AFP)", "Acte 5 du mouvement social en France: des revendications variées, un peu moins d'affluence", "2026-11-14",
  "https://www.noovo.info/nouvelles/international/article/acte-5-du-mouvement-social-en-france-des-revendications-variees-un-peu-moins-daffluence/")
S("kt_14nov", "Kuwait Times (AFP caption)", "French protesters chant against inflation, police", "2026-11-14",
  "https://kuwaittimes.com/article/53610/top-stories/french-protesters-chant-against-inflation-police/")
S("eur_17nov", "Euronews", "Grève du 17 novembre : les syndicats maintiennent la pression sur le gouvernement", "2026-11-17",
  "https://fr.euronews.com/2026/11/17/greve-du-17-novembre-les-syndicats-maintiennent-la-pression-sur-le-gouvernement")
S("noovo_17nov", "Noovo Info (AFP)", "Manifestations de fonctionnaires, jeunes et salariés du privé en France", "2026-11-17",
  "https://www.noovo.info/nouvelles/international/article/manifestations-de-fonctionnaires-jeunes-et-salaries-du-prive-en-france/")
S("rfi_17nov", "RFI (via Dakaractu)", "Nouvelle journée de manifestations et de grève partout en France", "2026-11-17",
  "https://www.dakaractu.com/Nouvelle-journee-de-manifestations-et-de-greve-partout-en-France_a278289.amp.html", stype="Public international radio (relayed)")
S("ap_17nov", "Acteurs publics", "Journée de mobilisation : 2,59 % de grévistes dans la fonction publique d'État", "2026-11-17",
  "https://acteurspublics.fr/articles/journee-de-mobilisation-259-de-grevistes-dans-la-fonction-publique-detat/", stype="Specialist public-sector media")
S("lt_10nov", "Latin Times (AFP caption)", "France education strike: unions call new protests", "2026-11-10",
  "https://www.latintimes.com/france-education-strike-unions-new-protests-601128")
S("letud_prepa", "L'Etudiant", "« Nous comprenons les revendications » : les étudiants en prépa tiraillés face aux blocus des lycées", "2026-10-12",
  "https://www.letudiant.fr/etudes/classes-prepa/nous-comprenons-les-revendications-les-etudiants-en-prepa-tirailles-face-aux-blocus-des-lycees.html",
  stype="Education media")
S("s75_1oct", "75secondes", "Mouvement lycéen : le 1er octobre 2026", "2026-10-01", "https://www.75secondes.fr/?p=195305",
  stype="Online news aggregator (low editorial standards)")
S("sud_2oct", "Sud Radio (AFP)", "Blocage des lycées : un vendredi sous haute tension, les syndicats reçus par le ministre", "2026-10-02",
  "https://www.sudradio.fr/societe/blocage-des-lycees-un-vendredi-sous-haute-tension-les-syndicats-recus-par-le-ministre", agency="AFP")
S("bn_2oct", "Business News (AFP)", "France : nouvelles violences autour des lycées", "2026-10-02", "https://businessnews.com.tn/?p=1421193", agency="AFP")
S("amn", "Amnesty International France", "France : mouvement lycéen, blocus des lycées, point sur la situation", None,
  "https://www.amnesty.fr/actualites/france-mouvement-lyceens-blocus-lycees-point-sur-la-situation/", stype="Human rights organisation")
S("letud_2oct", "L'Etudiant", "Blocus des lycées : les syndicats lycéens appellent à poursuivre la mobilisation", "2026-10-02",
  "https://www.letudiant.fr/lycee/blocus-des-lycees-les-syndicats-lyceens-appellent-a-poursuivre-la-mobilisation.html", stype="Education media")

# ---------------- 29 September to 2 October: national ----------------
AGG("2026-09-29", "2026-09-29", "National", "France", "Arrests", "440 interpellations le 29 septembre", "Ministère de l'Intérieur (relayed by Amnesty)", "amn", value=440)
AGG("2026-09-30", "2026-09-30", "National", "France", "Arrests", "625 interpellations le 30 septembre", "Ministère de l'Intérieur (relayed by Amnesty)", "amn", value=625)
AGG("2026-10-01", "2026-10-01", "National", "France", "Actions outside lycées", "900 actions ont été dénombrées devant des lycées", "Authorities", "sud_2oct", value=900,
    notes="All departments affected; nearly 2,000 arrests")
RESP("2026-10-02", "PREFECTURE", "All prefects", "Orders banning demonstrations near closed lycées on Friday 2 October", "sud_2oct",
     quote="Tous les préfets ont pris des arrêtés d'interdiction de manifester vendredi")
AGG("2026-10-02", "2026-10-02", "National", "France", "Establishments disrupted", "plus de 500 établissements ont fait l'objet de perturbations", "Not specified (L'Etudiant)", "letud_2oct", vmin=500)
RESP("2026-10-02", "PARQUET", "Parquet de Paris", "Opened an investigation after images of a policewoman assaulted near the lycée blockades circulated", "bn_2oct",
     quote="ouvert une enquête après « la diffusion sur les réseaux sociaux d'images d'une policière agressée")
AGG("2026-10-01", "2026-10-01", "Municipality", "Le Havre", "Lycées closed", "Fermeture totale de l'ensemble des lycées de la ville du Havre", "Municipality (reported)", "s75_1oct",
    notes="Low-reliability aggregator; confirm with Paris-Normandie or the Rectorat de Normandie")
AGG("2026-10-12", "2026-10-12", "Municipality", "Grenoble", "Lycées with preparatory classes blocked (qualitative)", "quasiment la totalité à Grenoble", "Student testimony (L'Etudiant)", "letud_prepa",
    notes="Comparison: very few in Versailles. Grenoble lycées not yet coded individually")

# ---------------- 17 October: other cities ----------------
for city, val, q in (("Toulouse", 32000, "32 000 à Toulouse"), ("Lyon", 20000, "20 000 à Lyon et à Nantes"),
                     ("Nantes", 20000, "20 000 à Lyon et à Nantes"), ("Bordeaux", 7000, "7 000 à Bordeaux")):
    AGG("2026-10-17", "2026-10-17", "Municipality", city, "Demonstrators", q, "Ministère de l'Intérieur", "amf_bilan", value=val)
E("tls_17oct", "2026-10-17", "Vie chère and youth march in Toulouse: 32,000 according to the Interior Ministry.", "amf_bilan", "32 000 à Toulouse",
  typ="DEM", cat="D", mun="Toulouse", mov="MOV_00003", part=(("Total participants", "32 000", "Ministère de l'Intérieur", 32000),))
E("nantes_17oct", "2026-10-17", "Vie chère and youth march in Nantes: 20,000 according to the Interior Ministry.", "amf_bilan", "20 000 à Lyon et à Nantes",
  typ="DEM", cat="D", mun="Nantes", mov="MOV_00003", part=(("Total participants", "20 000", "Ministère de l'Intérieur", 20000),))
E("rennes_17oct", "2026-10-17", "Day of tension in Rennes with several clashes; looting in the evening, including the Galeries Lafayette; about twenty shops looted and 94 arrests.",
  "ecom_19oct", "une soirée marquée par des pillages, notamment aux Galeries Lafayette", typ="DEM", cat="D", mun="Rennes", mov="MOV_00003",
  more=(("rfi_18oct", "Event_Summary", "À Rennes, plusieurs commerces ont été pris pour cible"),), status="Independently corroborated")
INC("rennes_17oct", "2026-10-17", "Looting", "Looting of shops", "About twenty shops looted.", "Unidentified individuals", "Commercial premises", "ecom_19oct",
    "Une vingtaine de commerces ont été touchés par des pillages selon un premier bilan préfectoral", attribution="Préfecture d'Ille-et-Vilaine")
CON("rennes_17oct", "Arrest", "94 interpellations avaient été réalisées samedi soir", "ecom_19oct", value=94, pop="Not specified")
E("nice_17oct", "2026-10-17", "Clashes and looting in Nice on the vie chère day.", "ecom_19oct", "Nice a également connu des affrontements et des pillages", typ="DEM", cat="D",
  mun="Nice", mov="MOV_00003")
INC("nice_17oct", "2026-10-17", "Looting", "Looting of shops", "Looting during the day.", "Unidentified individuals", "Commercial premises", "ecom_19oct", "des affrontements et des pillages")
for k, city, q in (("bdx_loot_17oct", "Bordeaux", "Apple de Bordeaux, celui de Lille"), ("lille_loot_17oct", "Lille", "Apple de Bordeaux, celui de Lille"),
                   ("rouen_loot_17oct", "Rouen", "une boutique Swarovski à Rouen"), ("mtp_loot_17oct", "Montpellier", "un Monoprix à Montpellier")):
    E(k, "2026-10-17", f"Looting of shops in {city} on the margins of the vie chère marches.", "dh_pill", q, typ="RIOT", cat="D", mun=city, mov="MOV_00003",
      notes="Separate from the march; perpetrators not identified. In Bordeaux, Le Monde describes looting by groups outside the movement (FNH).")
    INC(k, "2026-10-17", "Looting", "Looting of shop", "Named shop looted.", "Unidentified individuals", "Commercial premises", "dh_pill", q)

AGG("2026-10-17", "2026-10-17", "National", "France", "Arrests (provisional, evening)", "Environ 400 personnes ont été interpellées, selon un bilan provisoire", "Not specified",
    "fnh_17oct", value=400, notes="Later count: 1,200 (Prime Minister)")

# ---------------- 14 November: acte V ----------------
AGG("2026-11-14", "2026-11-14", "National", "France", "Demonstrators", "106 000 personnes ont défilé dans le pays, dont 24 000 à Paris", "Ministère de l'Intérieur", "eur_14nov",
    value=106000, notes="200 000 according to the youth intersyndicale (Noovo/AFP)")
AGG("2026-11-14", "2026-11-14", "National", "France", "Demonstrators (youth intersyndicale)", "De 106 000 à 200 000 personnes ont défilé dans le pays", "Intersyndicale jeune", "noovo_14nov", value=200000)
E("paris_14nov", "2026-11-14", "Acte V in Paris, called by gilets jaunes, unions and lycée and university students: a single march from République to Nation via Bastille, largely calm; 24,000 according to the Interior Ministry.",
  "gaz_actev", "la manifestation parisienne s'est déployée largement dans le calme de la place de la République", typ="DEM", cat="C", mun="Paris", mov="MOV_00003",
  part=(("Total participants", "24 000 à Paris", "Ministère de l'Intérieur", 24000),),
  more=(("kt_14nov", "Event_Summary", "organized by Yellow Vest movement, labor unions and high school and university"),), status="Independently corroborated")
for k, city, val, quote, auth in (("caen_14nov", "Caen", 4000, "de Caen (4.000 personnes, selon les autorités)", "Authorities"),
                                 ("rennes_14nov", "Rennes", 2900, "à Rennes (2.900)", "Authorities"),
                                 ("angers_14nov", "Angers", 2400, "en passant par Angers (2.400)", "Authorities"),
                                 ("stras_14nov", "Strasbourg", 2000, "la manifestation de Strasbourg a rassemblé, selon la préfecture, quelque 2.000 personnes", "Préfecture du Bas-Rhin"),
                                 ("besancon_14nov", "Besançon", 2000, "quelque 2.000 personnes, autant à Besançon", "Préfecture du Doubs")):
    E(k, "2026-11-14", f"Acte V march in {city}.", "gaz_actev", quote, typ="DEM", cat="D", mun=city, mov="MOV_00003",
      part=(("Total participants", quote, auth, val),), notes="Strasbourg march undeclared." if city == "Strasbourg" else None)
E("tls_14nov", "2026-11-14", "Thousands marched in Toulouse for acte V.", "eur_14nov", "des milliers de personnes qui défilent dans la ville de Toulouse", typ="DEM", cat="D",
  mun="Toulouse", mov="MOV_00003")
E("lyon_14nov", "2026-11-14", "Acte V march in Lyon for higher wages and in support of the lycée protest movement.", "noovo_14nov",
  "en soutien au mouvement de protestation des lycéens, à Lyon", typ="DEM", cat="C", mun="Lyon", mov="MOV_00003")

# ---------------- 10 and 17 November ----------------
E("nantes_10nov", "2026-11-10", "Demonstration in Nantes on the national day of strike and mobilization in education.", "lt_10nov",
  "a national day of strike and mobilization in education in Nantes", typ="DEM", cat="B", mun="Nantes")
E("paris_17nov", "2026-11-17", "Public-sector strike march in Paris with unions and lycéens; CGT and UNEF leaders in the cortège.", "eur_17nov",
  "Le cortège de manifestants, syndicats et lycéens à Paris le 17 novembre 2026", typ="DEM", cat="C", mun="Paris", mov="MOV_00004",
  orgs=(("CGT", "Participating organisation"), ("UNEF", "Participating organisation")))
for k, city in (("lille_17nov", "Lille"), ("lyon_17nov", "Lyon"), ("bdx_17nov", "Bordeaux"), ("stras_17nov", "Strasbourg"),
                ("larochelle_17nov", "La Rochelle"), ("metz_17nov", "Metz")):
    E(k, "2026-11-17", f"Public-sector strike march in {city}: thousands, fewer than at previous days according to AFP journalists.", "noovo_17nov",
      "ont également défilé à Lille, Lyon, Bordeaux, Strasbourg, La Rochelle ou Metz", typ="DEM", cat="D", mun=city, mov="MOV_00004")
RESP("2026-11-16", "TA", "Tribunal administratif de Lyon", "Authorised a march place Bellecour, in the hyper-centre, for the first time since 17 October", "rfi_17nov",
     quote="la justice a autorisé lundi la tenue d'une manifestation place Bellecour")
AGG("2026-11-17", "2026-11-17", "National", "France", "Strike rate, state civil service", "un taux de grévistes de 2,59 % dans la fonction publique d'État", "Ministère de l'Action et des Comptes publics",
    "ap_17nov", value=2.59, notes="About 10% on 5 November")

SEARCH("17 octobre 2026 manifestation Montpellier Nîmes Toulouse Rennes Grenoble pillages bilan", "National", "17 Oct", 17, 8, 9,
       notes="stephanelarue.com (AI) and jeanmarcmorandini.com excluded; 2025 'Bloquons tout' results excluded")
SEARCH("manifestation 14 novembre 2026 vie chère acte V villes", "National", "14 Nov", 14, 6, 8)
SEARCH("17 novembre 2026 grève fonction publique manifestation lycéens Lyon Bordeaux Nantes", "National", "17 Nov", 19, 6, 7,
       notes="WSWS figures for 29 Sept and a 2018 Public Sénat article excluded")
SEARCH("Grenoble lycée blocus Mounier Champollion octobre 2026 lycéens manifestation", "38", "Oct", 20, 1, 0, notes="Still no school-level Grenoble report")
SEARCH("Rouen Caen Le Havre lycées blocus octobre 2026 interpellations", "76, 14", "Oct", 19, 3, 0, notes="2025 Le Havre result excluded")
SEARCH("Nancy Metz lycée blocus octobre 2026 incendie lycéens", "54, 57", "Oct", 15, 1, 0,
       notes="Metz collège Rabelais fire (2 Oct) out of scope (collège, link not established); April 2026 Nancy blockade before window")
