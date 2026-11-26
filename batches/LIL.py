# Académie de Lille (Nord 59, Pas-de-Calais 62). First pass from web search.
BATCH = "LIL"

S("eur_29sep", "Euronews (AFP/AP)", "Blocus des lycées : le mouvement s'étend, des affrontements avec la police", "2026-09-29",
  "https://fr.euronews.com/2026/09/29/blocus-des-lycees-le-mouvement-setend-des-affrontements-avec-la-police-dautres-professions")
S("sud_29sep", "Sud Radio (AFP)", "Blocus des lycées : la mobilisation s'amplifie, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP 2026-09-29")
S("bonbon_6oct", "Le Bonbon Lille", "Blocages, dégâts, fac fermée : la mobilisation des lycéens et étudiants continue ce mardi à Lille", "2026-10-06",
  "https://lebonbon.fr/lille/news/blocages-degats-fac-fermee-mobilisation-lyceens-etudiants-continue-ce-mardi-a-lille/", author="Valentine Ballot",
  stype="City media")
S("letud_1oct", "L'Etudiant", "Blocus des lycées : des blocages dans une trentaine de facs, selon l'Union étudiante", "2026-10-01",
  "https://www.letudiant.fr/lifestyle/engagement-et-vie-associative/article/blocus-des-lycees-les-universites-rejoignent-le-mouvement-plus-d-un-tiers-des-facs-bloquees-selon-l-union-etudiante.html",
  stype="Education media")
S("lcp_lens", "LCP", "Violence policière, drame, faute politique : la grave blessure d'un lycéen à Lens suscite de vives réactions", "2026-10-05",
  "https://lcp.fr/actualites/violence-policiere-drame-faute-politique-la-grave-blessure-d-un-lyceen-a-lens-suscite-de",
  author="Raphaël Marchal", stype="Parliamentary broadcaster")
S("pm_lens", "Paris Match Belgique", "Manifestation des lycéens en France: un ado a eu la main arrachée en ramassant une grenade policière", "2026-10-05",
  "https://www.parismatch.be/actualites/monde/2026/10/05/manifestation-des-lyceens-en-france-un-ado-a-eu-la-main-arrachee-en-ramassant-une-grenade-policiere-XKENFYHCUVB7FAD3OCLUTCHXGU/")
S("sud_lens", "Sud Radio (AFP)", "A Lens, « colère » et « incompréhension » après la main arrachée d'un lycéen", "2026-10-06",
  "https://www.sudradio.fr/societe/a-lens-colere-et-incomprehension-apres-la-main-arrachee-dun-lyceen", agency="AFP")
S("lpj_mineurs", "Le Petit Journal (AFP)", "Lycées : plusieurs mineurs blessés à la suite d'interventions des forces de l'ordre", "2026-10-05",
  "https://lepetitjournal.com/fil-afp/lycees-plusieurs-mineurs-blesses-la-suite-dinterventions-des-forces-de-lordre-455337", agency="AFP")
S("ps_36igpn", "Public Sénat", "Mobilisation lycéenne : Laurent Nuñez annonce l'ouverture de 36 enquêtes par l'IGPN", None,
  "https://www.publicsenat.fr/actualites/politique/mobilisation-lyceenne-laurent-nunez-annonce-louverture-de-36-enquetes-par-ligpn-dont-quatre-pour-des-blessures-mutilantes",
  stype="Parliamentary broadcaster")
S("ilfoglio", "Il Foglio (English)", "What is happening in France with the student protests", "2026-10-02",
  "https://www.ilfoglio.it/en/world/2026/10/02/news/what-is-happening-in-france-with-the-student-protests--409426", stype="Foreign daily")
S("ps_564", "Public Sénat (AFP)", "Blocus lycéens : 564 établissements perturbés, le gouvernement cherche une sortie de crise", "2026-10-02",
  "https://www.publicsenat.fr/actualites/politique/blocus-lyceens-564-etablissements-perturbes-le-gouvernement-cherche-une-sortie-de-crise",
  stype="Parliamentary broadcaster")
S("courrier_29", "Le Courrier de l'Atlas", "Blocus des lycées : mouvement généralisé et violences condamnées", "2026-09-29",
  "https://www.lecourrierdelatlas.com/?p=217665")

# ---- Lille ----
E("baggio_29", "2026-09-29", "Masked students gathered outside lycée César-Baggio, set bins on fire and pulled down a traffic light; police faced students at the entrance.",
  "eur_29sep", "Des élèves masqués se sont rassemblés et ont incendié des poubelles", ins=("UAI:0590121L",), status="Independently corroborated",
  more=(("sud_29sep", "Event_Summary", "Une fumée noire s'élève des poubelles et des vélos en feu"),),
  notes="Described by Euronews as the most violent clashes of the day. One AFP caption wrongly calls Baggio a 'collège'.")
INC("baggio_29", "2026-09-29", "Material damage", "Fire affecting refuse containers", "Bins and bicycles set on fire near the school.",
    "High school students", "Public property", "eur_29sep", "ont incendié des poubelles", attribution="Attributed by AFP photographer to masked students")
INC("baggio_29", "2026-09-29", "Material damage", "Damage to public property", "A traffic light was pulled down.",
    "High school students", "Public property", "eur_29sep", "Des élèves arrachent un feu tricolore près du lycée Baggio")
INT("baggio_29", "2026-09-29", "Police deployment", "Police faced students at the school entrance.", "eur_29sep",
    "Des policiers français font face à des élèves devant l'entrée du lycée Baggio")
E("montebello_29", "2026-09-29", "Blockade of lycée international Montebello; classes suspended; USL president Ryad Rani spoke to AFP outside.",
  "sud_29sep", "devant lycée Montebello de Lille, où les cours ont été suspendus", ins=("Montebello", "Lille"),
  more=(("courrier_29", "Primary_Event_Type", "Des élèves participent au blocage du lycée international Montebello"),),
  status="Independently corroborated", orgs=(("USL", "National president present"),), demands=("support_staff", "posts"))
CON("montebello_29", "Classes suspended", "les cours ont été suspendus", "sud_29sep")
E("faidherbe_wk", "2026-09-28", "Lycée Faidherbe named among the Lille schools at the heart of the mobilization from late September; action form not specified.",
  "bonbon_6oct", "notamment les lycées César-Baggio et Faidherbe", ins=("Faidherbe", "Lille"), prec="week", end="2026-10-02", typ="SBL",
  status="Provisionally documented", notes="Week precision; check Voix du Nord.")
E("lille_univ_1oct", "2026-10-01", "Students of the Université de Lille joined the lycéens; the Moulins campus (law faculty) was blocked.",
  "bonbon_6oct", "Le campus Moulins, où se trouve notamment la faculté de droit, a été bloqué", typ="UBL", ins=("Université de Lille", "Lille"),
  mun="Lille", place="Campus Moulins", orgs=(("UE", "Calling organisation"),))
E("lille_pdb_1oct", "2026-10-01", "The Pont-de-Bois campus of the Université de Lille was among about thirty universities blocked.",
  "letud_1oct", "le campus de Pont de Bois de l'université de Lille", typ="UBL", ins=("Université de Lille", "Lille"),
  mun="Villeneuve-d'Ascq", place="Campus Pont-de-Bois", orgs=(("UE", "Calling organisation"),))
AGG("2026-09-29", "2026-09-29", "Department", "Nord", "Lycées disrupted; arrests (mid-morning)", "quatre interpellations depuis ce matin et 12 lycées concernés", "Préfecture du Nord", "sud_29sep", value=12)
AGG("2026-10-01", "2026-10-01", "Department", "Nord", "Arrests", "112 interpellations dans le département", "Préfecture du Nord", "bonbon_6oct", value=112, notes="32 firefighter call-outs, mainly street fires")
RESP("2026-10-01", "PREFECTURE", "Préfecture du Nord", "Bans gatherings within 100 m of certain schools affected by incidents", "bonbon_6oct",
     quote="interdisant les rassemblements dans un rayon de 100 mètres")
RESP("2026-10-02", None, "Florence Delannoy, head of lycée Montebello", "School switched to distance teaching", "ps_564")

# ---- Lens and Pas-de-Calais ----
E("lens_5oct", "2026-10-05", "Gathering of some 200 young people near lycée Auguste-Béhal; objects thrown at police; a CRS company deployed. A 15-year-old pupil of the school lost his hand when a police grenade exploded around 10 am.",
  "lcp_lens", "une compagnie de CRS a été déployée pour rétablir l'ordre", ins=("UAI:0620110H",), typ="RAL", time="10:00",
  status="Independently corroborated",
  more=(("pm_lens", "Event_Summary", "Un lycéen de 15 ans a eu la main arrachée lundi matin"),),
  notes="Exact size unverified; a foreign outlet cites the prefect for 200 to 250 people. Linked to the vocational lycée Auguste-Béhal, where the injured pupil studies (seconde bac pro); the general lycée shares the name.")
INT("lens_5oct", "2026-10-05", "Reported use of other equipment (stun or dispersal grenade)", "CRS used grenades; one exploded in a pupil's hand.",
    "lcp_lens", "une grenade jetée par les CRS", force="Police (CRS)", reason="Restore order after objects thrown",
    outcome="Serious injury of a 15-year-old", status="Independently corroborated")
INC("lens_5oct", "2026-10-05", "Police interventions", "Grenade injury", "A 15-year-old lost his hand; sources differ on whether he picked the grenade up or it landed on him.",
    "Police (CRS)", "High school students", "pm_lens", "après que l'adolescent a ramassé une grenade, selon une source policière",
    status="Disputed", disputed="Disputed: picked up (police source) or thrown at him (unclear per prosecutor)")
CON("lens_5oct", "Injury", "la main arrachée", "lcp_lens", value=1, pop="High school students", severity="Hand amputated", authority="Procureur de Béthune", inc=1,
    status="Independently corroborated")
CON("lens_5oct", "Investigation by police oversight body", "L'enquête de l'IGPN devra notamment établir si le lycéen a ramassé la grenade", "ps_36igpn", inc=1)
RESP("2026-10-05", "PARQUET", "Étienne Thieffry, procureur de Béthune", "Cannot say whether the pupil picked up the grenade or it was thrown at him", "lcp_lens",
     quote="Je ne suis pas en mesure de dire formellement", ev="lens_5oct")
RESP("2026-10-05", "PREFECTURE", "François-Xavier Lauch, préfet du Pas-de-Calais", "The pupil's life is not in danger", "lpj_mineurs", ev="lens_5oct")
E("lens_6oct", "2026-10-06", "Acte III march in Lens the day after the injury, described as stunned; placards called for less repression and more education.",
  "sud_lens", "appelant à moins de répression et plus d'éducation", typ="DEM", mun="Lens", demands=("policing", "resources"),
  status="Directly documented by one identifiable source")
REL("lens_5oct", "lens_6oct", "Response to injuries", "Grievance over police use of force shapes slogans at next march", "E2",
    "AFP: placard calling for less repression; march 'anesthésié' by the shock of the injury",
    alt="Acte III was a national day called before the injury (USL call of 2 Oct)")

E("auchel_1oct", "2026-10-01", "Head teacher of a lycée in Auchel struck by a firework mortar and taken to hospital.",
  "ilfoglio", "struck by a firework mortar rocket and taken to hospital", typ="SBL", ins=("UAI:0620018H",), place="Lycée professionnel Fernand Degrugillier",
  status="Reported by one identifiable source", prec="week", end="2026-10-02",
  notes="Source spells the school 'Dregrugillier'; resolved to LP Fernand Degrugillier, the only close match in Auchel. Date given only as this week.")
INC("auchel_1oct", None, "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Head teacher hit by a firework mortar; hospitalised.",
    "Unknown", "Teachers and educational staff", "ilfoglio", "struck by a firework mortar rocket")

SEARCH("Lens lycée Auguste-Béhal 5 octobre 2026 main arrachée grenade circonstances", "62", "5-6 Oct", 17, 12, 2)
SEARCH("Lille lycées bloqués octobre 2026 Faidherbe Baggio Montebello police", "59", "Sept-Oct", 18, 10, 5)
SEARCH("Nord Pas-de-Calais blocus lycée Roubaix Tourcoing Douai Denain octobre 2026 interpellations", "59-62", "Oct", 18, 4, 1)
COVER("Hauts-de-France", "Nord", "Lille", 2, 7, 6, "Partial",
      "Only Lille city covered; Roubaix, Tourcoing, Douai, Denain, Valenciennes, Dunkerque not found; curfews of 19 Oct in Lille, Douai, Denain, Wattignies relate to vie chère riots; November not searched")
COVER("Hauts-de-France", "Pas-de-Calais", "Lille", 2, 5, 2, "Partial", "Lens case well covered; Arras, Calais, Boulogne, Béthune not searched; Auchel school unidentified")
