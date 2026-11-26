# Académie de Versailles (78, 91, 92, 95), plus three university campuses found in the same sources.
BATCH = "VER"

S("courrier_ddd", "Le Courrier de l'Atlas", "Blocus des lycées : le Défenseur des droits se saisit de la blessure d'un lycéen au visage", "2026-10-01",
  "https://www.lecourrierdelatlas.com/?p=217849")
S("eur_29sep_b", "Euronews", "Blocus des lycées : le ministre de l'Education nationale dénonce des « violences inqualifiables »", "2026-09-29",
  "https://fr.euronews.com/2026/09/29/blocus-des-lycees-le-ministre-de-leducation-nationale-denonce-des-violences-inqualifiables")
S("brut_mex", "Brut", "Lycéen blessé à Saint-Ouen-l'Aumône: le policier auteur du tir de lance-grenade mis en examen pour violences", None,
  "https://www.brut.media/fr/articles/lyceen-blesse-a-saint-ouen-l-aumone-le-policier-auteur-du-tir-de-lance-grenade-mis-en-examen-pour-violences")
S("lesoleil", "Le Soleil (AP)", "Manifestations en France: les tactiques de la police remises en question", "2026-10-08",
  "https://www.lesoleil.com/monde/2026/10/08/france-les-tactiques-de-la-police-sont-remises-en-question-GPY2HH2CSNAPJPE5AS7Q3RDWV4/")
S("gaz_29sep", "La Gazette France (AFP)", "Blocus des lycées : la mobilisation se poursuit, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.lagazettefrance.fr/article/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP")
S("iy_29", "Infos Yvelines", "Neuf lycées des Yvelines bloqués ce mardi", "2026-09-29",
  "https://www.infosyvelines.fr/articles/mantes-la-jolie-lycees-bloques-bilan-29-septembre-2026", stype="Local online media")
S("iy_29b", "Infos Yvelines", "Yvelines : tirs de mortiers et incendies devant les lycées de Poissy, Mantes et Limay", "2026-09-29",
  "https://www.infosyvelines.fr/articles/yvelines-lycees-bloques-poissy-mantes-la-jolie-limay-2026", stype="Local online media")
S("iy_1oct", "Infos Yvelines", "Mobilisation lycéenne : près d'un lycée sur trois bloqué ce jeudi dans les Yvelines", "2026-10-01",
  "https://www.infosyvelines.fr/articles/yvelines-lycees-bloques-1er-octobre-2026", stype="Local online media")
S("iy_pref", "Infos Yvelines", "Yvelines : 82 interpellations et des blessés, le préfet hausse le ton", "2026-10-01",
  "https://www.infosyvelines.fr/articles/yvelines-mouvement-lyceen-prefet-mesures-2026", stype="Local online media")
S("iy_15", "Infos Yvelines", "Manifestations interdites aux abords de 15 lycées", "2026-10-02",
  "https://www.infosyvelines.fr/articles/yvelines-manifestations-interdites-15-lycees-2-octobre-2026", stype="Local online media")
S("iy_45", "Infos Yvelines", "Yvelines : 45 interpellations devant les lycées", "2026-10-02",
  "https://www.infosyvelines.fr/articles/yvelines-45-interpellations-lycees-prefet-2-octobre-2026", stype="Local online media")
S("iy_8oct", "Infos Yvelines", "Yvelines : grève dans les lycées, crèches et cantines le 8 octobre", None,
  "https://www.infosyvelines.fr/articles/yvelines-greve-lycees-creches-cantines-8-octobre-2026", stype="Local online media")
S("sud_25", "Sud Radio (AFP)", "Blocus de lycées franciliens : la mobilisation s'amplifie", "2026-09-25",
  "https://www.sudradio.fr/societe/blocus-de-lycees-franciliens-la-mobilisation-samplifie-le-ministre-denonce-une-instrumentalisation-politique", agency="AFP")
S("sud_29", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation se poursuit, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP")
S("ara", "Ara (English)", "A police grenade tears off a hand and part of the forearm of a 15-year-old student", "2026-10-05",
  "https://en.ara.cat/international/police-grenade-tears-off-hand-and-part-of-the-forearm-of-15-year-old-student-in-the-protests-in-france_1_5870547.html",
  stype="Foreign daily")
S("letud_1oct", "L'Etudiant", "Blocus des lycées : des blocages dans une trentaine de facs, selon l'Union étudiante", "2026-10-01",
  "https://www.letudiant.fr/lifestyle/engagement-et-vie-associative/article/blocus-des-lycees-les-universites-rejoignent-le-mouvement-plus-d-un-tiers-des-facs-bloquees-selon-l-union-etudiante.html",
  stype="Education media")

E("epluches_28", "2026-09-28", "Blockade at the vocational lycée Château d'Épluches; around 10:30 a 14-year-old pupil was hit in the face at close range by a police grenade-launcher round after a scuffle, suffering a double jaw fracture.",
  "eur_29sep_b", "Alors qu'un blocage y était organisé, un lycéen a été blessé au visage", ins=("Chateau d'Epluches", "Saint-Ouen-l'Aumône"),
  time="10:30", status="Independently corroborated",
  more=(("courrier_ddd", "Event_Summary", "un policier a utilisé son lance-grenades contre le lycéen, à bout portant"),),
  notes="Initial prosecutor account (pupil struck a policewoman) and lawyer's account (pupil was filming) differ; see Incidents.")
INT("epluches_28", "2026-09-28", "Reported use of other equipment (Cougar grenade launcher)", "A police officer fired a grenade launcher into a pupil's face at close range.",
    "courrier_ddd", "un policier a utilisé son lance-grenades contre le lycéen, à bout portant", outcome="Serious facial injury",
    status="Independently corroborated")
INC("epluches_28", "2026-09-28", "Physical violence and confrontations", "Confrontation with police",
    "Physical exchange between the pupil and police before the shot; sources differ on who struck first and whether he was filming.",
    "Disputed", "High school students; police", "brut_mex", "L'un d'eux assène un premier coup à l'adolescent",
    status="Disputed", disputed="Disputed: parquet first said the pupil came into contact with a policewoman; lawyer says he was filming")
CON("epluches_28", "Injury", "double fracture de la mâchoire et de nombreuses dents cassées", "courrier_ddd", value=1, pop="High school students",
    severity="Double jaw fracture, teeth lost", authority="Lawyer Elsa Marcel")
CON("epluches_28", "Investigation by independent authority", "Le Défenseur des droits s'est saisi de l'affaire le 1er octobre", "courrier_ddd")
CON("epluches_28", "Judicial proceedings", "a été mis en examen mardi pour violences", "brut_mex", value=1, pop="Police",
    notes="Prosecutor: conditions of self-defence not met for lack of proportionality")
CON("epluches_28", "Administrative sanctions", "Suspendu de ses fonctions et privé de son arme", "lesoleil", value=1, pop="Police")
E("daubie_29", "2026-09-29", "Lycée Julie-Victoire-Daubié mobilized; LFI deputy Paul Vannier present outside the school.",
  "gaz_29sep", "comme Paul Vannier devant le lycée Julie-Victoire-Daubié d'Argenteuil", ins=("Julie Victoire Daubie", "Argenteuil"),
  orgs=(("LFI", "Political support visit (Paul Vannier)"),), status="Reported by one identifiable source",
  notes="Date taken from the AFP dispatch of 29 Sept; action form provisional.")
E("poissy_29", "2026-09-29", "Mortar fireworks fired outside lycée Le Corbusier (Beauregard district) during the blockade.",
  "iy_29b", "des tirs de mortiers d'artifice devant le lycée Le Corbusier", ins=("Le Corbusier", "Poissy"))
INC("poissy_29", "2026-09-29", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Mortar fireworks fired.", "Unknown", "Unknown",
    "iy_29b", "des tirs de mortiers d'artifice")
E("mantes_29", "2026-09-29", "Bin fires near lycée Jean-Rostand; firefighters called out.", "iy_29b", "des feux de poubelles près du lycée Jean-Rostand",
  ins=("Jean Rostand", "Mantes-la-Jolie"))
INC("mantes_29", "2026-09-29", "Material damage", "Fire affecting refuse containers", "Bin fires near the school.", "Unknown", "Public property",
    "iy_29b", "des feux de poubelles près du lycée Jean-Rostand")
E("limay_29", "2026-09-29", "Blockade in Limay with bin fires.", "iy_29", "des feux de poubelles à Limay", mun="Limay", status="Reported by one identifiable source",
  notes="School not named; Limay has one public lycée, to confirm.")
for k, frag in (("villon_29", "Francois Villon"), ("vaucanson_29", "Vaucanson")):
    E(k, "2026-09-29", f"Blockade of lycée {frag} in Les Mureaux without notable incident.", "iy_29",
      "ont également été bloqués, mais sans incident not", ins=(frag, "Les Mureaux"),
      notes="Explicitly reported without notable incident: comparison case (no reported confrontation).")
E("monge_29", "2026-09-29", "Gates of lycée Gaspard-Monge gave way during the blockade.", "sud_29", "Gaspard-Monge à Savigny-sur-Orge",
  ins=("Gaspard Monge", "Savigny-sur-Orge"))
INC("monge_29", "2026-09-29", "Material damage", "Damage to educational premises (gates)", "School gates gave way.", "Unknown", "Educational institution",
    "sud_29", "les grilles de deux lycées ont cédé")
E("sartrouville_5oct", "2026-10-05", "Clashes between youths and police in the streets of Sartrouville (photo caption).",
  "ara", "Police on the streets surrounding Paris during clashes with protesters", typ="RAL", mun="Sartrouville",
  status="Reported by one identifiable source", notes="Photo caption only; school and action form unknown.")
E("nanterre_1oct", "2026-10-01", "Blockade at Université Paris-Nanterre.", "letud_1oct", "ou encore à Paris-Nanterre", typ="UBL",
  ins=("Paris Nanterre", "Nanterre"), orgs=(("UE", "Calling organisation"),))
E("ugeiffel_1oct", "2026-10-01", "Blockade of the main campus of Université Gustave-Eiffel.", "letud_1oct", "au campus principal de l'université Gustave-Eiffel",
  typ="UBL", ins=("Universite Gustave Eiffel", "Champs-sur-Marne"), orgs=(("UE", "Calling organisation"),))
E("clignancourt_1oct", "2026-10-01", "Blockade of the Clignancourt campus of Sorbonne Université.", "letud_1oct", "au campus Clignancourt de Sorbonne Université",
  typ="UBL", ins=("UAI:0755890V",), mun="Paris", place="Campus Clignancourt", orgs=(("UE", "Calling organisation"),))

AGG("2026-09-25", "2026-09-25", "Department", "Essonne", "Lycées disrupted", "trois lycées de l'Essonne (sur 62 du département)", "Rectorat de Versailles", "sud_25", value=3)
AGG("2026-09-25", "2026-09-25", "Department", "Hauts-de-Seine", "Lycées mobilized", "cinq des Hauts-de-Seine (sur 65)", "Rectorat de Versailles", "sud_25", value=5)
AGG("2026-09-29", "2026-09-29", "Department", "Yvelines", "Lycées blocked; arrests", "Neuf lycées des Yvelines ont été bloqués", "Infos Yvelines", "iy_29", value=9, notes="3 arrests")
AGG("2026-10-01", "2026-10-01", "Department", "Yvelines", "Lycées blocked (10:30)", "une trentaine d'établissements étaient bloqués sur les 93", "Journalists (Infos Yvelines)", "iy_1oct", notes="Incidents in about ten communes")
AGG("2026-09-22", "2026-10-01", "Department", "Yvelines", "Arrests (cumulative)", "82 interpellations ont été recensées", "Préfecture des Yvelines", "iy_pref", value=82)
AGG("2026-10-01", "2026-10-01", "Department", "Yvelines", "Students injured by demonstrators' projectiles", "Deux lycéens ont été blessés par des projectiles lancés par des manifestants", "Préfecture des Yvelines", "iy_15", value=2, notes="Several police lightly injured")
AGG("2026-10-02", "2026-10-02", "Department", "Yvelines", "Arrests", "interpellant 45 personnes", "Préfecture des Yvelines", "iy_45", value=45)
AGG("2026-10-05", "2026-10-05", "Department", "Yvelines", "Lycées blocked", "35 des 93 établissements du département étaient bloqués", "Préfet des Yvelines", "iy_8oct", value=35, notes="About twenty with disorder")
RESP("2026-10-02", "PREFECTURE", "Brice Blondel, préfet des Yvelines", "Bans undeclared gatherings near 15 lycées in 13 communes from 2 Oct, 5 am", "iy_15",
     quote="les rassemblements et manifestations non déclarés sont interdits aux abords de 15 lycées")
RESP("2026-09-29", "MEN", "Édouard Geffray", "A head teacher injured by a mortar in Hauts-de-Seine among at least 10 staff injured", "gaz_29sep",
     quote="un proviseur blessé par un tir de mortier dans les Hauts-de-Seine")

SEARCH("Saint-Ouen-l'Aumône Château d'Épluches lycéen blessé grenade 28 septembre policier suspendu", "95", "28 Sept-Oct", 15, 7, 1,
       notes="AI-generated site stephanelarue.com excluded")
SEARCH("Yvelines Essonne Hauts-de-Seine lycées bloqués octobre 2026 Mantes Poissy Nanterre", "78-91-92", "Sept-Oct", 15, 11, 8)
COVER("Île-de-France", "Yvelines", "Versailles", 1, 8, 7, "Partial", "Good local source (Infos Yvelines) for late Sept to 8 Oct; later weeks not searched")
COVER("Île-de-France", "Val-d'Oise", "Versailles", 1, 4, 2, "Partial", "Only the Saint-Ouen-l'Aumône case and Argenteuil; Cergy, Sarcelles, Garges not searched")
COVER("Île-de-France", "Essonne", "Versailles", 0, 2, 1, "Insufficient", "Only Savigny-sur-Orge; Le Parisien 91 not searched")
COVER("Île-de-France", "Hauts-de-Seine", "Versailles", 0, 2, 1, "Insufficient", "Only Nanterre university; Levallois Léonard-de-Vinci closure (from 5 Oct) seen in an encyclopaedia lead only")
