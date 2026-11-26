# Académie de Paris (75). First pass from web search. Paris national marches are in NAT.
BATCH = "PAR"

S("eur_29sep", "Euronews (AFP/AP)", "Blocus des lycées : le mouvement s'étend, des affrontements avec la police", "2026-09-29",
  "https://fr.euronews.com/2026/09/29/blocus-des-lycees-le-mouvement-setend-des-affrontements-avec-la-police-dautres-professions")
S("gaz_29sep", "La Gazette France (AFP)", "Blocus des lycées : la mobilisation se poursuit, des tensions dans plusieurs villes", "2026-09-29",
  "https://www.lagazettefrance.fr/article/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes", agency="AFP")
S("eur_1oct", "Euronews", "Blocages des lycées : violences, incendies et affrontements, Lecornu accuse LFI et l'ultra gauche", "2026-10-01",
  "https://fr.euronews.com/2026/10/01/blocages-des-lycees-violences-incendies-et-affrontements-lecornu-accuse-lfi-et-lultra-gauc")
S("eur_v2oct", "Euronews (video)", "Les lycéens français affrontent la police, les protestations scolaires s'étendent à tout le pays", "2026-10-02",
  "https://fr.euronews.com/video/2026/10/02/les-lyceens-francais-affrontent-la-police-les-protestations-scolaires-setendent-a-tout-le")
S("eur_400", "Euronews (video)", "400 lycées fermés, plus de 2 000 interpellations : la mobilisation lycéenne ne faiblit pas", "2026-10-02",
  "https://fr.euronews.com/video/2026/10/02/400-lycees-fermes-plus-de-2-000-interpellations-la-mobilisation-lyceenne-ne-faiblit-pas")
S("courrier_1oct", "Le Courrier de l'Atlas", "Le mouvement lycéen se durcit et s'étend", "2026-10-02", "https://www.lecourrierdelatlas.com/?p=217846")
S("lpj_2oct", "Le Petit Journal (AFP)", "Blocage des lycées: un vendredi sous haute tension, les syndicats reçus par le ministre", "2026-10-02",
  "https://lepetitjournal.com/expat-politique/actualites/blocage-des-lycees-un-vendredi-sous-haute-tension-les-syndicats-recus-par-le-ministre-454985", agency="AFP")
S("eur_5oct", "Euronews", "Mobilisation lycéenne : nouvelles tensions avant la journée d'action de mardi", "2026-10-05",
  "https://fr.euronews.com/2026/10/05/mobilisation-lyceenne-nouvelles-tensions-avant-la-journee-daction-de-mardi")
S("bonbon_2oct", "Le Bonbon Paris", "Blocage des lycées : la colère toujours plus vive, quelle est la suite du mouvement ?", "2026-10-02",
  "https://lebonbon.fr/paris/news/blocage-lycees-colere-toujours-plus-vive-quelle-est-suite-mouvement/", stype="City media")
S("lpj_14oct", "Le Petit Journal (AFP)", "Toujours des blocages au lendemain de la cinquième journée de mobilisation lycéenne", "2026-10-14",
  "https://lepetitjournal.com/expat-politique/actualites/toujours-des-blocages-au-lendemain-de-la-cinquieme-journee-de-mobilisation-lyceenne-456264", agency="AFP")
S("letud_cond", "L'Etudiant (video)", "Avec les lycéens de Condorcet, à Paris, au montage du blocus", "2026-10-12",
  "https://www.letudiant.fr/lycee/avec-les-lyceens-de-condorcet-a-paris-au-montage-du-blocus.html", stype="Education media")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/", agency="AFP")
S("letud_matisse", "L'Etudiant", "Dans les lycées privés aussi, les élèves se mobilisent", None,
  "https://www.letudiant.fr/lycee/beaucoup-de-gens-etaient-choques-qu-on-fasse-le-blocus-dans-un-etablissement-aussi-strict-ces-eleves-en-lycee-prive-se-mobilisent.html",
  stype="Education media", notes="Henri-Matisse is in Montreuil (Créteil academy); coded in this batch for convenience, academy resolved from registry.")

E("arago_29", "2026-09-29", "About thirty students faced a police contingent outside lycée Arago; students stood on piled bins at the entrance.",
  "eur_29sep", "une trentaine d'élèves faisaient face à un contingent de policiers devant le lycée Arago",
  ins=("Arago", "Paris"), status="Independently corroborated", part=(("High school students", "une trentaine d'élèves", "Journalists (AFP)"),),
  more=(("gaz_29sep", "Event_Summary", "Des manifestants se tiennent debout sur des poubelles empilées"),))
INT("arago_29", "2026-09-29", "Police deployment", "A police contingent faced students outside the school.", "eur_29sep", "faisaient face à un contingent de policiers")
E("lamartine_29", "2026-09-29", "About 80 students rallied outside lycée Lamartine with placards on overloaded timetables.",
  "eur_29sep", "environ 80 élèves se sont rassemblés devant l'établissement", typ="RAL", ins=("Lamartine", "Paris"),
  part=(("High school students", "environ 80 élèves", "Journalists (AFP)", 80),), demands=("timetable",),
  more=(("eur_29sep", "Slogan", "plus d'heures de cours que de sommeil"),), status="Directly documented by one identifiable source")
E("voltaire_1oct", "2026-10-01", "Students blocked the entrance of lycée Voltaire.", "eur_1oct", "Des lycéens bloquent l'entrée du lycée Voltaire",
  ins=("Voltaire", "Paris"), status="Independently corroborated", demands=("resources",))
E("voltaire_2oct", "2026-10-02", "Students again blocked the entrance of lycée Voltaire.", "eur_400", "Des élèves bloquent l'entrée du lycée Voltaire à Paris",
  ins=("Voltaire", "Paris"), status="Directly documented by one identifiable source")
REL("voltaire_1oct", "voltaire_2oct", "Continuation", "Repeated daily blockade", "E1", "Same school, consecutive days")
E("h4_lam_1oct", "2026-10-01", "Students gathered outside lycées Henri-IV and Lamartine; bins were set on fire (video).",
  "eur_v2oct", "élèves rassemblés devant les lycées Henri IV et Lamartine à Paris", typ="RAL", ins=("Henri IV", "Paris"),
  notes="Video caption covers two schools; Lamartine part not split. Fire location not specified between the two.")
INC("h4_lam_1oct", "2026-10-01", "Material damage", "Fire affecting refuse containers", "Bins set on fire.", "High school students", "Public property",
    "eur_v2oct", "mettant le feu à des poubelles")
E("hboucher_2oct", "2026-10-02", "Students gathered for a blockade action outside lycée Hélène-Boucher.", "courrier_1oct",
  "Des lycéens se rassemblent lors d'une action de blocage devant le lycée Hélène-Boucher", ins=("Helene Boucher", "Paris"),
  status="Directly documented by one identifiable source")
E("vinci_bach_wk", "2026-09-28", "Fires at lycées Léonard-de-Vinci (15th) and Gaston-Bachelard (13th) during the first week of national mobilization.",
  "bonbon_2oct", "le lycée Léonard-de-Vinci (15e) et le lycée Gaston-Bachelard (13e) ont fait l'objet d'incendies",
  ins=("UAI:0754475G",), prec="week", end="2026-10-02", status="Reported by one identifiable source",
  notes="Two schools in one statement; Bachelard recorded as separate event.")
INC("vinci_bach_wk", None, "Material damage", "Fire affecting educational institution", "Fire at lycée Léonard-de-Vinci.", "Unknown", "Educational institution",
    "bonbon_2oct", "ont fait l'objet d'incendies")
E("bachelard_wk", "2026-09-28", "Fire at lycée Gaston-Bachelard.", "bonbon_2oct", "le lycée Gaston-Bachelard (13e) ont fait l'objet d'incendies",
  ins=("Gaston Bachelard", "Paris"), prec="week", end="2026-10-02", status="Reported by one identifiable source")
INC("bachelard_wk", None, "Material damage", "Fire affecting educational institution", "Fire at lycée Gaston-Bachelard.", "Unknown", "Educational institution",
    "bonbon_2oct", "ont fait l'objet d'incendies")
E("vauquelin_5oct", "2026-10-05", "Lycée Vauquelin closed for the day after incidents.", "eur_5oct", "le lycée Vauquelin de Paris est fermé pour la journée",
  ins=("Vauquelin", "Paris"), typ="SBL", status="Reported by one identifiable source", notes="Nature of incidents not given; type provisional.")
CON("vauquelin_5oct", "Closure of school", "fermé pour la journée", "eur_5oct")
E("cond_12oct", "2026-10-12", "Students of lycée Condorcet set up a blockade from 5 am.", "letud_cond", "À 5 h du matin au lycée Condorcet, le mouvement continue",
  ins=("Condorcet", "Paris"), time="05:00", status="Directly documented by one identifiable source")
for k, frag in (("voltaire_14", "Voltaire"), ("hboucher_14", "Helene Boucher"), ("balzac_14", "Balzac")):
    E(k, "2026-10-14", f"Blockade observed by AFP the day after acte V ({frag}).", "lpj_14oct",
      "dont les lycées Voltaire, Hélène-Boucher, et la cité scolaire Balzac", ins=(frag, "Paris"), status="Directly documented by one identifiable source")
E("llg_3nov", "2026-11-03", "Lycée Louis-le-Grand blocked with waste skips placed before the entrance, a rare case for the school.",
  "dh_3nov", "le lycée Louis-Le-Grand ... était bloqué par des bennes", ins=("Louis le Grand", "Paris"), status="Reported by one identifiable source")
E("matisse_6oct", "2026-10-06", "Blockade of the private Catholic lycée Henri-Matisse from 6 to 9 October, per a participating student.",
  "letud_matisse", "a participé au blocus de son établissement du 6 au 9 octobre", ins=("Henri Matisse", "Montreuil"), end="2026-10-09",
  prec="day", status="Reported by one identifiable source", notes="Private school; multi-day blockade, daily structure unknown.")
RESP("2026-10-02", "PP", "Patrice Faure, préfet de police", "Bans gatherings near 13 Paris lycées closed on Friday, listed by name", "lpj_2oct",
     quote="a interdit les rassemblements aux abords de 13 lycées parisiens")
RESP("2026-11-03", "MATIGNON", "Matignon", "It is regularly the same lycées that are blocked; asks for analysis of each local context", "dh_3nov",
     quote="ce sont régulièrement les mêmes lycées qui sont bloqués")
AGG("2026-11-03", "2026-11-03", "National", "France", "Lycées blocked at 9:30", "Quarante-huit lycées ... étaient bloqués mardi à 9H30, contre 41 la veille",
    "Ministère de l'Éducation nationale", "dh_3nov", value=48, notes="41 on 2 Nov; no disruption in three quarters of departments")

SEARCH("Paris lycée Hélène-Boucher Voltaire Henri IV Lamartine blocus octobre 2026 incendie", "75", "Sept-Nov", 17, 9, 10,
       notes="Results also include 10 Sept 2025 'Bloquons tout' lists: excluded")
COVER("Île-de-France", "Paris", "Paris", 1, 13, 14, "Partial",
      "Only AFP/Euronews-visible schools; 13 lycées named in the PP order of 2 Oct not identified; November weeks thin; universities (Tolbiac, Sorbonne, Nanterre is Versailles) not yet searched")
