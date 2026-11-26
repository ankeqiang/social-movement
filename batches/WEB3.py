# Regional press survey (26 Nov): Ouest-France group (Ouest-France, Presse Océan, Le Maine Libre, Le Courrier de l'Ouest,
# all served from ouest-france.fr) and France 3 Régions, by region. The other regional titles listed by the user
# (La Provence, Nice-Matin, Le Dauphiné, Le Progrès, Sud Ouest, La Dépêche, Midi Libre, La Voix du Nord, etc.)
# could not be searched directly and are left to the Europresse lists.
BATCH = "WB3"

OF = "Ouest-France"
PO = "Presse Océan (ouest-france.fr)"
ML = "Le Maine Libre (ouest-france.fr)"
F3 = "France 3 Régions"
RS = "Regional daily"
TV = "Regional public television (web)"

# One event per institution: when a source names several lycées in one sentence, the first keeps the key, counts and
# extra evidence; each further lycée gets a sibling event (key_2, key_3...) without participant figures.
_E = E
def E(key, *a, ins=None, **k):
    if ins and len(ins) > 1:
        _E(key, *a, ins=(ins[0],), **k)
        k2 = dict(k, part=(), more=())
        for i, u in enumerate(ins[1:], 2):
            _E(f"{key}_{i}", *a, ins=(u,), **k2)
    else:
        _E(key, *a, ins=ins, **k)

# ---------------- Sources: Ouest-France group ----------------
S("of_talensac_ex", OF, "Après l'incendie de la façade du lycée Talensac lors des blocus à Nantes, quatre lycéens exclus définitivement", "2026-11-26",
  "https://www.ouest-france.fr/societe/manifestation/apres-lincendie-de-la-facade-du-lycee-talensac-lors-des-blocus-a-nantes-quatre-lyceens-exclus-definitivement-b36555dc-e7f7-11f1-9b33-2f81462d3339", stype=RS)
S("po_talensac", PO, "Blocage des lycées : à Nantes, un feu détruit les portes d'entrée d'un établissement de centre-ville", "2026-10-01",
  "https://www.ouest-france.fr/pays-de-la-loire/nantes-44000/blocage-des-lycees-a-nantes-un-feu-detruit-les-portes-dentree-dun-etablissement-de-centre-ville-48d974ac-bd66-11f1-8ea4-97dc4d7cca62", stype=RS)
S("of_talensac_15oct", OF, "Mobilisation lycéenne : sept adolescents interpellés ce jeudi matin pour l'incendie de la façade d'un lycée à Nantes", "2026-10-15",
  "https://www.ouest-france.fr/education/mobilisation-lyceenne-sept-adolescents-interpelles-ce-jeudi-matin-pour-lincendie-de-la-facade-dun-lycee-a-nantes-b42195fc-c872-11f1-9522-1f9ae0711c0a", stype=RS)
S("of_la_1oct", OF, "Blocages des lycées en Loire-Atlantique : 24 gardés à vue à Nantes dont seulement deux majeurs indique la police", "2026-10-01",
  "https://www.ouest-france.fr/education/ecole/direct-blocages-dans-les-lycees-suivez-une-nouvelle-journee-de-mobilisation-en-loire-atlantique-a2834f2e-f4bd-42d4-8359-a639a67a4f13", stype=RS)
S("po_carcouet", PO, "VIDEO. Blocage des lycées à Nantes : feux de poubelles et tirs de mortiers bloquent la circulation", "2026-10-01",
  "https://www.ouest-france.fr/societe/manifestation/video-mobilisation-lyceenne-situation-tendue-a-carcouet-a-nantes-26464af1-40fe-4def-8aac-f8f80683f7e6", stype=RS)
S("po_arrete", PO, "Après les incidents, le préfet interdit tout rassemblement aux abords de nombreux lycées en Loire-Atlantique", "2026-10-02",
  "https://www.ouest-france.fr/pays-de-la-loire/nantes-44000/apres-les-incidents-le-prefet-interdit-tout-rassemblement-aux-abords-de-nombreux-lycees-en-loire-atlantique-3b077fea-be1f-11f1-b7db-555e86a524f6", stype=RS)
S("of_la_8oct", OF, "Blocus des lycées : en Loire-Atlantique, des milliers de manifestants réunis dans le calme", "2026-10-08",
  "https://www.ouest-france.fr/education/direct-blocus-des-lycees-plusieurs-manifestations-en-cours-en-loire-atlantique-ce-jeudi-8-octobre-b187c789-39e1-4fdb-8323-348e8a84eab0", stype=RS)
S("of_la_14oct", OF, "Intrusion, personnel frappé, blocus… La mobilisation des lycéens se poursuit ce mercredi en Loire-Atlantique", "2026-10-14",
  "https://www.ouest-france.fr/education/intrusion-personnel-frappe-blocus-la-mobilisation-des-lyceens-se-poursuit-ce-mercredi-en-loire-atlantique-daa0a21c-c7a1-11f1-9522-1f9ae0711c0a", stype=RS)
S("po_31oct", PO, "« Des lycées seront bloqués dès lundi » : de nouvelles mobilisations se préparent, le point en Loire-Atlantique", None,
  "https://www.ouest-france.fr/education/des-lycees-seront-bloques-des-lundi-de-nouvelles-mobilisations-se-preparent-le-point-en-loire-atlantique-e6898fdc-d5f0-11f1-84f3-5611f158a658", stype=RS,
  notes="Published around 1 November 2026")
S("of_harteloire", OF, "Au lycée de l'Harteloire, à Brest, un blocage aux airs de « pique-nique » pour défendre l'établissement", "2026-10-05",
  "https://www.ouest-france.fr/education/au-lycee-de-lharteloire-a-brest-un-blocage-aux-airs-de-pique-nique-pour-defendre-letablissement-04452f7c-c0ac-11f1-b7db-555e86a524f6", stype=RS)
S("of_lesven_7oct", OF, "« Les dégâts collatéraux de l'éducation » : boulevard bloqué et voiture brûlée au blocus du lycée Jules-Lesven, à Brest", "2026-10-07",
  "https://www.ouest-france.fr/education/ecole/feux-de-poubelles-et-de-grilles-500-personnes-mobilisees-devant-le-lycee-jules-lesven-a-brest-ec8ad97c-c21d-11f1-97ef-829bf84bf59f", stype=RS)
S("of_brest_7oct", OF, "Blocus des lycées : à Brest, sept interpellations, au moins deux policiers et trois personnels blessés lors de violences", "2026-10-07",
  "https://www.ouest-france.fr/education/violences-aux-abords-du-lycee-jules-lesven-a-brest-trois-personnels-blessees-dont-la-proviseure-03683bfe-c259-11f1-97ef-829bf84bf59f", stype=RS)
S("of_lesven_14oct", OF, "Mobilisation lycéenne en Finistère: à Brest, blocus au lycée Jules-Lesven, voiture en feu détruite et arrêt de bus cassé", "2026-10-14",
  "https://www.ouest-france.fr/education/ecole/mobilisations-dans-les-lycees-a-brest-des-blocus-devant-jules-lesven-et-kerichen-ce-mercredi-efa1285a-c79f-11f1-b3f5-183597cb1094", stype=RS)
S("of_brest_15oct", OF, "À Brest, un jeudi lycéen mouvementé, quatre jeunes interpellés au port", "2026-10-15",
  "https://www.ouest-france.fr/education/ecole/a-brest-un-jeudi-lyceen-mouvemente-quatre-jeunes-interpelles-au-port-e62afd62-c8a0-11f1-b3f5-183597cb1094", stype=RS)
S("of_quimper_1oct", OF, "Au lycée de Cornouaille à Quimper, des lycéens partagés entre revendications et crainte des débordements", "2026-10-01",
  "https://www.ouest-france.fr/bretagne/quimper-29000/au-lycee-de-cornouaille-a-quimper-des-lyceens-partages-entre-revendications-et-crainte-des-debordements-63dbabda-bd75-11f1-8ea4-97dc4d7cca62", stype=RS)
S("of_quimper_3nov", OF, "Environ 400 lycéens protestent dans le calme devant trois lycées publics de Quimper", "2026-11-03",
  "https://www.ouest-france.fr/education/ecole/environ-400-lyceens-protestent-dans-le-calme-devant-trois-lycees-publics-de-quimper-8c0a174c-d763-11f1-b736-5b9907ef0b5a", stype=RS)
S("of_quimper_region", OF, "Blocus des lycées à Quimper : pressions dénoncées, dialogue avec les élèves… Où en est la mobilisation ?", None,
  "https://www.ouest-france.fr/societe/manifestation/blocus-des-lycees-a-quimper-pressions-denoncees-dialogue-avec-les-eleves-ou-en-est-la-mobilisation-6327230a-df75-11f1-b029-43a761592972", stype=RS,
  notes="Published mid-November 2026")
S("of_ta_rennes", OF, "La justice ordonne la reprise des cours « sans délais », au sein de deux lycées visés par des blocages à Rennes", "2026-11-16",
  "https://www.ouest-france.fr/societe/justice/la-justice-ordonne-la-reprise-des-cours-sans-delais-au-sein-des-deux-lycees-vises-par-des-blocages-a-rennes-45109dd8-e1cd-11f1-b029-43a761592972", stype=RS)
S("of_descartes_20nov", OF, "La justice avait ordonné la reprise des cours dans ce lycée à Rennes : l'établissement évacué après une intrusion", "2026-11-20",
  "https://www.ouest-france.fr/societe/manifestation/la-justice-avait-ordonne-la-reprise-des-cours-dans-ce-lycee-a-rennes-letablissement-evacue-apres-une-intrusion-4873784c-e4f7-11f1-bd4e-6f30b8f49e21", stype=RS)
S("of_rennes_5nov", OF, "Grève du 5 novembre à Rennes : un record avec 32 000 manifestants, des heurts et un hôtel dégradé, revivez la journée", "2026-11-05",
  "https://www.ouest-france.fr/economie/greve/direct-greve-du-5-novembre-a-rennes-une-cinquantaine-dappels-a-la-greve-en-ille-et-vilaine-0d63c3bb-74a4-4a95-bc9a-797c454a2df4", stype=RS)
S("of_rennes_dmg", OF, "Portails incendiés, vitres brisées… Plus de 500 000 € de dégâts dans les lycées publics de Rennes lors des blocus", None,
  "https://www.ouest-france.fr/societe/manifestation/portails-incendies-vitres-brisees-plus-de-500-000-euros-de-degats-dans-les-lycees-publics-de-rennes-lors-des-blocus-5501603c-df6c-11f1-b029-43a761592972", stype=RS,
  notes="Published mid-November 2026")
S("ml_mans_gare", ML, "VIDÉO. Manifestations du 17 octobre : une partie du cortège tente de forcer l'entrée de la gare du Mans", "2026-10-17",
  "https://www.ouest-france.fr/societe/manifestation/video-manifestations-du-17-octobre-une-partie-du-cortege-tente-de-forcer-l-entree-de-la-gare-du-mans-74f9d0b8-2316-4b38-80f0-822bae4751b9", stype=RS)
S("of_mans_pill", OF, "Manifestation du 17 octobre au Mans : des pillages en cours dans le centre-ville, une cellule de crise ouverte", "2026-10-17",
  "https://www.ouest-france.fr/faits-divers/violences/manifestation-du-17-octobre-au-mans-des-pillages-en-cours-dans-le-centre-ville-une-cellule-de-crise-ouverte-a677c34c-ca64-11f1-b8bc-a46147b584ed", stype=RS)
S("ml_mans_bilan", ML, "Interpellations, vitrines cassées… Premier bilan après les heurts en marge de la manifestation du 17 octobre au Mans", "2026-10-18",
  "https://www.ouest-france.fr/societe/manifestation/interpellations-vitrines-cassees-premier-bilan-apres-les-heurts-en-marge-de-la-manifestation-du-17-octobre-au-mans-859c2d7e-cac4-11f1-b8bc-a46147b584ed", stype=RS)
S("of_angers_17oct", OF, "Manifestations du 17 octobre en Maine-et-Loire : environ 800 manifestants à Angers face aux forces de l'ordre", "2026-10-17",
  "https://www.ouest-france.fr/societe/manifestation/manifestations-du-17-octobre-en-maine-et-loire-3-000-personnes-rassemblees-a-angers-ce-matin-ef1557a2-c9f8-11f1-b8bc-a46147b584ed", stype=RS)
S("of_17oct", OF, "Manifestations du 17 octobre : des violences urbaines, 1 200 interpellations, 550 000 à 800 000 personnes dans les rues", "2026-10-17",
  "https://www.ouest-france.fr/societe/manifestation/direct-manifestations-du-17-octobre-gilets-jaunes-lyceens-de-nombreux-rassemblements-prevus-en-france-aujourdhui-731bacb4-0b8e-4f3e-8689-991dabf2a5dc", stype=RS)
S("of_caen_1oct", OF, "REPORTAGE. Blocus des lycées : à Caen, poubelles incendiées et affrontements émaillent le mouvement de colère", "2026-10-01",
  "https://www.ouest-france.fr/education/ecole/reportage-blocus-des-lycees-a-caen-poubelles-incendiees-et-affrontements-emaillent-le-mouvement-de-colere-9da75bf0-bd77-11f1-81a4-4fea3020cab7", stype=RS)
S("of_norm_1oct", OF, "Blocages des lycées en Normandie : barricades, affrontements, tensions… Revivez les mobilisations de ce 1er octobre", "2026-10-01",
  "https://www.ouest-france.fr/education/direct-blocages-des-lycees-a-caen-des-barricades-devant-malherbe-rostand-fresnel-et-laplace-ce-jeudi-abfc5637-e9e5-4e8f-aeb9-73acb9dfd040", stype=RS)
S("of_caen_5oct", OF, "Blocages des lycées à Caen : environ 400 personnes ont manifesté ce lundi matin, un établissement toujours bloqué", "2026-10-05",
  "https://www.ouest-france.fr/education/blocages-des-lycees-a-caen-de-nouvelles-mobilisations-ce-lundi-malgre-la-fermeture-de-plusieurs-etablissements-ec5603ba-c087-11f1-bc1c-de747933f8a6", stype=RS)
S("of_caen_8oct", OF, "VIDÉO. Blocus des lycées à Caen : feux, dégradations à Laplace… Des moments de vives tensions ce jeudi 8 octobre 2026", "2026-10-08",
  "https://www.ouest-france.fr/education/video-blocus-des-lycees-a-caen-feux-degradations-a-laplace-des-moments-de-vives-tensions-ce-jeudi-8-octobre-2026-a0a9de97-446a-430a-b256-089a68b9ace0", stype=RS)
S("of_norm_8oct", OF, "Blocus des lycées en Normandie : entre 3 000 et 4 000 personnes mobilisées ce jeudi, principalement à Caen", "2026-10-08",
  "https://www.ouest-france.fr/education/direct-blocus-des-lycees-en-normandie-un-feu-allume-devant-un-lycee-de-caen-la-police-intervient-ccbe1ea6-cb89-498f-af50-800d5d42284e", stype=RS)
S("of_nat_12oct", OF, "Mobilisation lycéenne : 130 établissements fermés ce lundi, les appels à manifester mardi se multiplient", "2026-10-12",
  "https://www.ouest-france.fr/education/direct-mobilisation-lyceenne-130-etablissements-fermes-et-au-moins-huit-personnels-de-leducation-blesses-ce-matin-63985c28-c0c1-4735-a949-229644cfbb21", stype=RS)

# ---------------- Sources: France 3 Régions ----------------
S("f3_gre_1oct", F3, "Blocage des lycées : l'accueil d'un établissement incendié près de Grenoble, des tensions avec les forces de l'ordre", "2026-10-01",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/blocage-des-lycees-l-accueil-d-un-etablissement-incendie-pres-de-grenoble-des-tensions-avec-les-forces-de-l-ordre-3426159.html", stype=TV)
S("f3_gre_tram", F3, "Blocage des lycées : « La situation est devenue incontrôlable », plus aucun tram ni bus ne circule à Grenoble", "2026-10-01",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/blocage-des-lycees-la-situation-est-devenue-incontrolable-plus-aucun-tram-ni-bus-ne-circule-a-grenoble-3426180.html", stype=TV)
S("f3_gre_2oct", F3, "Blocus des lycées : établissements fermés, tensions à Annecy, transports interrompus à Grenoble… Le point sur la journée du 2 octobre", "2026-10-02",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/blocus-des-lycees-etablissements-fermes-tensions-a-annecy-transports-interrompus-a-grenoble-le-point-sur-la-journee-du-2-octobre-3426729.html", stype=TV)
S("f3_drome_ta", F3, "Blocage des lycées : les élèves pourront finalement se rassembler dans la Drôme", "2026-10-05",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/drome/blocage-des-lyceens-les-eleves-pourront-finalement-se-rassembler-dans-la-drome-3428511.html", stype=TV)
S("f3_gre_8oct", F3, "Colère des lycéens : « On manifestera jusqu'à être entendus », plusieurs centaines de manifestants dans les rues de Grenoble", "2026-10-08",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/colere-des-lyceens-on-manifestera-jusqu-a-etre-entendus-plusieurs-centaines-de-manifestants-dans-les-rues-de-grenoble-3429945.html", stype=TV)
S("f3_gre_24oct", F3, "Mobilisation du 24 octobre : 10.000 manifestants à Grenoble dans une ambiance festive, dégradations et heurts en marge du cortège", "2026-10-24",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/direct-manifestations-du-24-octobre-a-grenoble-un-premier-rassemblement-disperse-mairie-et-rectorat-barricades-suivez-la-situation-en-temps-reel-3437826.html", stype=TV)
S("f3_gre_2nov", F3, "VIDÉO. Blocus des lycées : Tirs de mortiers, feux de poubelles, gaz lacrymogènes... Rentrée sous tension dans plusieurs établissements à Grenoble", "2026-11-02",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/blocus-des-lycees-tirs-de-mortiers-feux-de-poubelles-gaz-lacrymogenes-rentree-sous-tension-dans-plusieurs-etablissements-a-grenoble-3442683.html", stype=TV)
S("f3_gre_mounier", F3, "« Leur but, c'est de faire peur » : un mineur interpellé devant le lycée Mounier à Grenoble, élèves et parents rassemblés en solidarité", "2026-11-04",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/leur-but-c-est-de-faire-peur-un-mineur-interpelle-devant-le-lycee-mounier-a-grenoble-eleves-et-parents-rassembles-en-solidarite-3444372.html", stype=TV)
S("f3_gre_20nov", F3, "Mobilisation des lycéens : palpations, fouilles, gardes à vue, situation tendue dans plusieurs établissements de Grenoble", "2026-11-20",
  "https://france3-regions.franceinfo.fr/auvergne-rhone-alpes/isere/grenoble/mobilisation-des-lyceens-palpations-fouilles-gardes-a-vue-situation-tendue-dans-plusieurs-etablissements-de-grenoble-une-partie-des-eleves-est-traumatisee-3453294.html", stype=TV)
S("f3_mtp_29sep", F3, "Blocage de lycée à Montpellier : « Ils ont foncé sans sommation », témoignage d'un manifestant sur l'intervention policière", "2026-09-29",
  "https://france3-regions.franceinfo.fr/occitanie/herault/montpellier/blocage-de-lycee-a-montpellier-ils-ont-fonce-sans-sommation-temoignage-d-un-manifestant-sur-l-intervention-policiere-jugee-musclee-voire-brutale-3425537.html", stype=TV)
S("f3_mtp_1oct", F3, "Tirs de mortier, feux de palettes, interpellations : opération « bloquons tout », la colère des lycéens gagne les étudiants de l'université", "2026-10-01",
  "https://france3-regions.franceinfo.fr/occitanie/herault/montpellier/tirs-de-mortier-feux-de-palettes-blocages-operation-bloquons-tout-la-colere-des-lyceens-ne-faiblit-pas-et-gagne-les-etudiants-de-l-universite-3426138.html", stype=TV)
S("f3_mtp_2nov", F3, "Lycées bloqués à Montpellier : évacuations, tensions et poursuite du mouvement… Ce que l'on sait", "2026-11-02",
  "https://france3-regions.franceinfo.fr/occitanie/herault/montpellier/lycees-bloques-a-montpellier-evacuations-tensions-et-poursuite-du-mouvement-ce-que-l-on-sait-3442800.html", stype=TV)
S("f3_mtp_nurse", F3, "Mobilisation et blocages des lycéens : nouveaux soupçons visant l'infirmière scolaire interpellée à Montpellier, le parquet rouvre l'enquête", "2026-11-04",
  "https://france3-regions.franceinfo.fr/occitanie/herault/montpellier/mobilisation-et-blocages-des-lyceens-de-nouveaux-soupcons-et-elements-videos-visant-l-infirmiere-scolaire-interpellee-a-montpellier-le-parquet-rouvre-l-enquete-3444258.html", stype=TV)
S("f3_perp_2oct", F3, "« 38 par classe, 38 degrés par salle ! » : à Perpignan, les lycéens mobilisés confrontés aux violences et aux interpellations", "2026-10-02",
  "https://france3-regions.franceinfo.fr/occitanie/pyrenees-orientales/perpignan/38-par-classe-38-degres-a-perpignan-les-lyceens-mobilises-pour-leurs-conditions-d-etudes-confrontes-aux-violences-et-aux-interpellations-3427092.html", stype=TV)
S("f3_occ_6oct", F3, "« Ils ne sont pas seuls » : quand parents et enseignants rejoignent le mouvement de colère des lycéens", "2026-10-06",
  "https://france3-regions.franceinfo.fr/occitanie/herault/montpellier/ils-ne-sont-pas-seuls-quand-parents-et-enseignants-rejoignent-le-mouvement-de-colere-des-lyceens-3428700.html", stype=TV)
S("f3_nimes_29sep", F3, "« Bloquons tout » : la colère des lycéens s'étend dans les rues de cette grande ville, la police mobilisée face aux blocages", "2026-09-29",
  "https://france3-regions.franceinfo.fr/occitanie/gard/nimes/bloquons-tout-la-colere-des-lyceens-s-etend-dans-les-rues-de-cette-grande-ville-la-police-mobilisee-3425006.html", stype=TV,
  notes="The 'Bloquons tout' label here refers to the 2026 lycée movement, not the 2025 movement")
S("f3_perp_3nov", F3, "Journée noire dans les universités : palettes, barrages filtrants, les campus de Perpignan et Montpellier perturbés par des blocages étudiants", "2026-11-03",
  "https://france3-regions.franceinfo.fr/occitanie/pyrenees-orientales/perpignan/journee-noire-dans-les-universites-palettes-barrages-filtrants-les-campus-de-perpignan-et-montpellier-perturbes-par-des-blocages-etudiants-3443469.html", stype=TV)
S("f3_str_29sep", F3, "Des lycéens strasbourgeois rejoignent la mobilisation pour la fonction publique, certains établissements partiellement bloqués", "2026-09-29",
  "https://france3-regions.franceinfo.fr/grand-est/bas-rhin/strasbourg-0/des-lyceens-strasbourgeois-rejoignent-la-mobilisation-pour-la-fonction-publique-certains-etablissements-partiellement-bloques-3424901.html", stype=TV)
S("f3_als_6oct", F3, "Mobilisations du 6 octobre : journée calme à Mulhouse, à Strasbourg des tensions en fin de journée et quinze interpellations", "2026-10-06",
  "https://france3-regions.franceinfo.fr/grand-est/alsace/mobilisations-du-6-octobre-plusieurs-rassemblements-devant-des-lycees-et-universites-avant-des-manifestations-a-strasbourg-et-mulhouse-3428592.html", stype=TV)
S("f3_str_8oct", F3, "Mobilisation lycéenne : près de 3000 personnes à Strasbourg, des établissements toujours bloqués ce 8 octobre", "2026-10-08",
  "https://france3-regions.franceinfo.fr/grand-est/bas-rhin/strasbourg-0/mobilisation-lyceenne-pres-de-3000-personnes-a-strasbourg-des-etablissements-toujours-bloques-ce-8-octobre-3430113.html", stype=TV)
S("f3_str_12oct", F3, "Colère des lycéens : la mobilisation se poursuit à Strasbourg, des incidents et 13 interpellations", "2026-10-12",
  "https://france3-regions.franceinfo.fr/grand-est/bas-rhin/strasbourg-0/colere-des-lyceens-la-mobilisation-se-poursuit-a-strasbourg-des-incidents-et-11-interpellations-3432213.html", stype=TV)
S("f3_als_3nov", F3, "Malgré l'interdiction, nouvelles tentatives de blocage devant des lycées et des universités en Alsace ce 3 novembre", "2026-11-03",
  "https://france3-regions.franceinfo.fr/grand-est/alsace/malgre-l-interdiction-nouvelles-tentatives-de-blocage-devant-des-lycees-et-des-universites-en-alsace-ce-3-novembre-3443313.html", stype=TV)
S("f3_metz_1oct", F3, "Lycées bloqués en Lorraine : la mobilisation monte d'un cran, 25 personnes placées en garde à vue à Metz", "2026-10-01",
  "https://france3-regions.franceinfo.fr/grand-est/meurthe-et-moselle/nancy/lycees-bloques-en-lorraine-la-mobilisation-monte-d-un-cran-on-reclame-des-moyens-mais-tout-ce-qu-on-nous-donne-ce-sont-des-coups-3426201.html", stype=TV)
S("f3_nancy_3nov", F3, "Blocus des lycées : un appel suivi dans 3 établissements dans l'académie Nancy-Metz", "2026-11-03",
  "https://france3-regions.franceinfo.fr/grand-est/meurthe-et-moselle/nancy/blocus-des-lycees-un-appel-suivi-dans-3-etablissements-dans-l-academie-nancy-metz-3443622.html", stype=TV)
S("f3_nancy_10nov", F3, "Mobilisation lycéenne : deux lycées bloqués à Nancy, la police intervient pour mettre fin aux blocages", "2026-11-10",
  "https://france3-regions.franceinfo.fr/grand-est/meurthe-et-moselle/nancy/mobilisation-lyceenne-deux-lycees-bloques-a-nancy-la-police-intervient-pour-mettre-fin-aux-blocages-3447228.html", stype=TV)
S("f3_nancy_5nov", F3, "Manifestations du 5 novembre : des milliers de personnes réunies, quelques petites tensions à Nancy en fin de rassemblement", "2026-11-05",
  "https://france3-regions.franceinfo.fr/grand-est/meurthe-et-moselle/nancy/greve-du-5-novembre-plusieurs-rassemblements-prevus-en-lorraine-3444729.html", stype=TV)
S("f3_dijon_30sep", F3, "Blocage des lycées : après les scènes de tension à Dijon, élèves et professeurs dénoncent la « répression » des policiers", "2026-09-30",
  "https://france3-regions.franceinfo.fr/bourgogne-franche-comte/cote-d-or/dijon/blocage-des-lycees-apres-les-scenes-de-tension-a-dijon-eleves-et-professeurs-denoncent-la-repression-des-policiers-3426171.html", stype=TV)
S("f3_dijon_2oct", F3, "Blocage des lycées : 20 personnes en garde à vue en Côte-d'Or, tensions et feux de poubelles à Dijon", "2026-10-02",
  "https://france3-regions.franceinfo.fr/bourgogne-franche-comte/cote-d-or/dijon/en-images-blocage-des-lycees-le-mouvement-se-poursuit-a-dijon-des-degradations-urbaines-en-marge-des-etablissements-3426675.html", stype=TV)
S("f3_dijon_6oct", F3, "Mobilisations du 6 octobre : lycées bloqués, université de Bourgogne fermée... 3000 personnes ont manifesté à Dijon selon les syndicats", "2026-10-06",
  "https://france3-regions.franceinfo.fr/bourgogne-franche-comte/mobilisations-du-6-octobre-blocages-des-lycees-manifestations-que-va-t-il-se-passer-a-dijon-nevers-auxerre-et-chalon-sur-saone-3428571.html", stype=TV)
S("f3_bes_1oct", F3, "Mineurs en garde à vue, manifestants et policiers blessés, accusations politiques... Retour sur une nouvelle journée de blocages dans les lycées de Franche-Comté", "2026-10-01",
  "https://france3-regions.franceinfo.fr/bourgogne-franche-comte/doubs/besancon/blocage-des-lycees-en-franche-comte-de-nombreux-etablissements-impactes-tensions-avec-les-forces-de-l-ordre-suivez-la-situation-en-direct-3426147.html", stype=TV)
S("f3_tours_ta", F3, "Blocage des lycées : le syndicat des avocats de France obtient l'annulation des arrêtés interdisant les manifestations", "2026-10-05",
  "https://france3-regions.franceinfo.fr/centre-val-de-loire/blocage-des-lycees-le-syndicat-des-avocats-de-france-obtient-l-annulation-des-arretes-interdisant-les-manifestations-3428457.html", stype=TV)
S("f3_lim_29sep", F3, "« On n'était pas là pour faire n'importe quoi » : blocage des lycées, la mobilisation à Limoges et Brive", "2026-09-29",
  "https://france3-regions.franceinfo.fr/nouvelle-aquitaine/correze/brive/blocage-des-lycees-le-mouvement-de-contestation-a-limoges-et-brive-3424988.html", stype=TV)
S("f3_lim_2oct", F3, "Mobilisations lycéennes : établissements bloqués, interpellations, feux de poubelles... le point sur la situation à Limoges, Brive, Tulle et Aubusson", "2026-10-02",
  "https://france3-regions.franceinfo.fr/nouvelle-aquitaine/haute-vienne/limoges/mobilisations-lyceennes-etablissements-bloques-interpellations-feux-de-poubelles-le-point-sur-la-situation-a-limoges-brive-et-gueret-3426801.html", stype=TV)
S("f3_poit_2oct", F3, "Blocage des lycées : « nous avons de vraies causes à défendre », les lycéens poursuivent leurs manifestations dans la rue", "2026-10-02",
  "https://france3-regions.franceinfo.fr/nouvelle-aquitaine/vienne/poitiers/blocage-des-lycees-nous-avons-de-vraies-causes-a-defendre-les-lyceens-poursuivent-leurs-manifestations-dans-la-rue-3426795.html", stype=TV)
S("f3_amiens_30sep", F3, "« Quand les forces de l'ordre sont arrivées, ça s'est dégradé » : la mobilisation des lycéens prend de l'ampleur en Picardie", "2026-09-30",
  "https://france3-regions.franceinfo.fr/hauts-de-france/somme/quand-les-forces-de-l-ordre-sont-arrivees-ca-s-est-degrade-la-mobilisation-des-lyceens-prend-de-l-ampleur-en-picardie-3425631.html", stype=TV)
S("f3_amiens_12oct", F3, "« J'allais bloquer normalement, mais arrivé là j'ai vu des flammes » : à Amiens, des lycéens racontent un début de troisième semaine de mobilisation", "2026-10-12",
  "https://france3-regions.franceinfo.fr/hauts-de-france/somme/amiens/j-allais-bloquer-normalement-mais-arrive-la-j-ai-vu-des-flammes-a-amiens-des-lyceens-racontent-un-debut-de-troisieme-semaine-de-mobilisation-3432246.html", stype=TV)
S("f3_nice_5oct", F3, "Des manifestations à Nice et Toulon, des fermetures de lycées et d'université... On fait le point sur la mobilisation du mardi 6 octobre", "2026-10-05",
  "https://france3-regions.franceinfo.fr/provence-alpes-cote-d-azur/alpes-maritimes/nice/des-manifestations-a-nice-et-toulon-des-fermetures-de-lycees-et-d-universite-on-fait-le-point-sur-la-mobilisation-du-mardi-6-octobre-dans-les-alpes-maritimes-et-le-var-3428301.html", stype=TV)
S("f3_am_1oct", F3, "Plusieurs lycées fermés ce vendredi 2 octobre, 59 gardes à vue : le blocus des lycées se poursuit dans les Alpes-Maritimes et le Var", "2026-10-01",
  "https://france3-regions.franceinfo.fr/provence-alpes-cote-d-azur/alpes-maritimes/nice/plusieurs-lycees-fermes-ce-vendredi-2-octobre-59-gardes-a-vue-le-blocus-des-lycees-se-poursuit-dans-les-alpes-maritimes-3426537.html", stype=TV)
S("f3_carlone", F3, "Mouvement lycéen : blocus du campus Carlone à Nice, tirs de pétards... encore des rassemblements ce vendredi dans les Alpes-Maritimes", "2026-10-09",
  "https://france3-regions.franceinfo.fr/provence-alpes-cote-d-azur/alpes-maritimes/nice/mouvement-lyceen-blocus-du-campus-carlone-a-nice-tirs-de-petards-encore-des-rassemblements-ce-vendredi-dans-les-alpes-maritimes-3430530.html", stype=TV)
S("f3_corse_6oct", F3, "Blocage des lycées : la mobilisation se poursuit en Corse", "2026-10-06",
  "https://france3-regions.franceinfo.fr/corse/blocage-des-lycees-la-mobilisation-se-poursuit-en-corse-3428616.html", stype=TV)
S("f3_tls_2nov", F3, "Lycées bloqués, interpellation, tram à l'arrêt : à Toulouse, la mobilisation repart, « les vacances ne l'ont pas amoindrie »", "2026-11-02",
  "https://france3-regions.franceinfo.fr/occitanie/haute-garonne/toulouse/lycees-bloques-interpellation-tram-a-l-arret-a-toulouse-la-mobilisation-repart-les-vacances-ne-l-ont-pas-amoindrie-3442677.html", stype=TV)
S("f3_tls_bellevue", F3, "Le blocage du lycée Bellevue à Toulouse dégénère, les CRS interviennent à nouveau jusqu'au campus de Paul-Sabatier", "2026-11-06",
  "https://france3-regions.franceinfo.fr/occitanie/haute-garonne/toulouse/le-blocage-du-lycee-bellevue-a-toulouse-degenere-les-crs-interviennent-a-nouveau-jusqu-au-campus-de-paul-sabatier-3445407.html", stype=TV)
S("f3_lille_2nov", F3, "Mobilisation lycéenne à Lille : « tant qu'on ne nous donne pas des chaises, des tables et des profs, on continue de bloquer »", "2026-11-02",
  "https://france3-regions.franceinfo.fr/hauts-de-france/nord-0/lille/mobilisation-lyceenne-a-lille-tant-qu-on-ne-nous-donne-pas-des-chaises-des-tables-et-des-profs-on-continue-de-bloquer-3442638.html", stype=TV)
S("f3_lille_10nov", F3, "« L'État est un mauvais patron » : la colère des enseignants se joint à celle de leurs élèves ce 10 novembre", "2026-11-10",
  "https://france3-regions.franceinfo.fr/hauts-de-france/nord-0/lille/l-etat-est-un-mauvais-patron-la-colere-des-enseignants-se-joint-a-celle-de-leurs-eleves-ce-10-novembre-3447567.html", stype=TV)

# ======================= PAYS DE LA LOIRE =======================
E("talensac_1oct", "2026-10-01", "During the blockade of the private lycée Talensac in Nantes a fire lit in front of the building destroyed the entrance doors and part of the facade.",
  "po_talensac", "un feu allumé devant le lycée privé Talensac qui a détruit les portes d'entrée",
  ins=("UAI:0442725Y",), mun="Nantes", more=(("of_talensac_ex", "Event_Summary", "l'incendie de portes et de la façade du lycée Talensac, le 1er octobre 2026"),),
  status="Independently corroborated")
INC("talensac_1oct", "2026-10-01", "Material damage", "Fire affecting educational institution", "Fire destroyed the entrance doors and damaged the facade.",
    "Unidentified individuals", "Lycée Talensac", "po_talensac", "un feu allumé devant le lycée privé Talensac qui a détruit les portes d'entrée")
CON("talensac_1oct", "Arrest", "Sept lycéens ont été interpellés à leur domicile, tôt ce jeudi 15 octobre", "of_talensac_15oct", value=7, pop="Pupils",
    notes="Arrests at home two weeks after the fire, during the investigation into the arson")
CON("talensac_1oct", "Administrative sanctions", "quatre élèves mis en cause, attendant d'être jugés, en ont été exclus définitivement", "of_talensac_ex", value=4,
    pop="Pupils", notes="Permanent exclusion decided before trial; parents have gone to court")
E("carcouet_1oct", "2026-10-01", "Bin fires and mortar fireworks outside lycée Carcouët in Nantes blocked traffic during the blockade.", "po_carcouet",
  "des tirs de mortiers et des feux de poubelles empêchent les véhicules de passer", ins=("UAI:0441993C",), mun="Nantes")
INC("carcouet_1oct", "2026-10-01", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)", "Mortar fireworks and bin fires blocked vehicles.",
    "Unidentified individuals", "Road users", "po_carcouet", "des tirs de mortiers et des feux de poubelles empêchent les véhicules de passer")
E("briand_1oct", "2026-10-01", "About 300 pupils blocked lycée Aristide-Briand in Saint-Nazaire; tense face-off with police and one arrest.", "of_la_1oct",
  "Ils sont environ 300 jeunes à s'être mobilisés pour bloquer l'établissement", ins=("UAI:0440069L",), mun="Saint-Nazaire",
  part=(("Total participants", "environ 300 jeunes", "Ouest-France", 300),))
CON("briand_1oct", "Arrest", "Une interpellation d'un jeune a eu lieu", "of_la_1oct", value=1, pop="Young people")
for k, u, m in (("perrin_1oct", "0440062D", "Rezé"), ("retz_1oct", "0441992B", "Pornic")):
    E(k, "2026-10-01", "Blockade of the lycée on the day of the strongest mobilization in Loire-Atlantique.", "of_la_1oct",
      "des blocages ont eu lieu dans de nombreux lycées", ins=("UAI:" + u,), mun=m,
      notes="Named in a list of blocked lycées; no detail on numbers")
AGG("2026-10-01", "2026-10-01", "Department", "Loire-Atlantique", "Establishments damaged", "Neuf établissements ont été dégradés", "Préfecture de Loire-Atlantique", "of_la_1oct", value=9)
AGG("2026-10-01", "2026-10-01", "Municipality", "Nantes", "Police custody", "Bilan à Nantes : 36 gardes à vue depuis le début de la semaine, 24 aujourd'hui", "Police", "of_la_1oct",
    value=24, notes="36 since the start of the week; only two of those detained on 1 October were adults")
RESP("2026-10-01", "PREFECTURE", "Préfet de Loire-Atlantique Laurent Hottiaux", "After meeting heads of establishment, signed an order banning gatherings near many lycées and reinforced police presence from 2 October",
     "po_arrete", quote="la présence des forces de l'ordre allait être renforcée à compter de ce vendredi 2 octobre")
E("nantes_8oct", "2026-10-08", "Lycée and student march in Nantes, about 8,000 at its peak; a CRS cordon stopped the cortège from reaching place Bouffay.", "of_la_8oct",
  "À Nantes, ils étaient 8 000 au plus fort de la mobilisation", typ="DEM", mun="Nantes",
  part=(("Total participants", "8 000 au plus fort", "Ouest-France / Presse Océan", 8000),))
INT("nantes_8oct", "2026-10-08", "Blocking of route", "A CRS cordon prevented the cortège from reaching place Bouffay.", "of_la_8oct",
    "Un gros cordon de CRS a empêché les manifestants de passer", force="CRS")
CON("nantes_8oct", "Arrest", "treize personnes ont été interpellées à Nantes, en marge des blocages, dont deux personnes majeures", "of_la_8oct", value=13, pop="Mostly minors")
E("stnaz_8oct", "2026-10-08", "Nearly 200 people gathered outside the cité scolaire in Saint-Nazaire from 10:00 and then marched through the streets.", "of_la_8oct",
  "près de 200 personnes se sont réunies devant la cité scolaire de Saint-Nazaire", typ="DEM", mun="Saint-Nazaire",
  part=(("Total participants", "près de 200", "Ouest-France", 200),))
E("briand_14oct", "2026-10-14", "During a blockade at lycée Aristide-Briand in Saint-Nazaire, protesters tore off part of the fence and entered the building.", "of_la_14oct",
  "plusieurs manifestants ont arraché un morceau de grillage du lycée Artistide-Briand", ins=("UAI:0440069L",), mun="Saint-Nazaire", time="10:10")
INC("briand_14oct", "2026-10-14", "Material damage", "Forced entry into public building", "Part of the fence torn down and the lycée entered.",
    "Protesters", "Lycée Aristide-Briand", "of_la_14oct", "ont pénétré à l'intérieur de l'établissement")
AGG("2026-10-31", "2026-10-31", "Department", "Loire-Atlantique (Nantes and Saint-Nazaire)", "Arrests", "À Nantes et Saint-Nazaire, 52 interpellations à 22 h 30 ce samedi",
    "Préfecture de Loire-Atlantique", "po_31oct", value=52, notes="Acte III Saturday, 31 October")

E("mans_17oct", "2026-10-17", "Vie chère march in Le Mans (more than 4,500 according to Ouest-France); part of the cortège tried to force the station doors; clashes and looting after 17:00.",
  "of_mans_pill", "Plus de 4 500 personnes ont défilé dans les rues du Mans", typ="DEM", cat="D", mun="Le Mans", mov="MOV_00003",
  part=(("Total participants", "Plus de 4 500 personnes", "Ouest-France", 4500),),
  more=(("ml_mans_gare", "Event_Summary", "Le cortège a convergé vers la gare de la ville sarthoise"),), status="Independently corroborated",
  notes="Le Maine Libre gives more than a thousand earlier in the day")
INC("mans_17oct", "2026-10-17", "Material damage", "Forced entry into public building", "Young people tried to force a sliding door of the station.",
    "Young protesters", "Gare du Mans", "ml_mans_gare", "Certains jeunes ont alors pris d'assaut une des portes coulissantes", status="Reported by one identifiable source")
INC("mans_17oct", "2026-10-17", "Looting", "Looting of shops", "Looting and attempted looting in the town centre in the evening.", "Unidentified individuals",
    "Commercial premises", "of_mans_pill", "des pillages en cours dans le centre-ville", attribution="Préfecture de la Sarthe")
CON("mans_17oct", "Arrest", "Deux personnes interpellées, deux policiers blessés", "ml_mans_bilan", value=2, pop="Not specified")
CON("mans_17oct", "Injury", "deux policiers blessés", "ml_mans_bilan", value=2, pop="Police officers")
E("angers_17oct", "2026-10-17", "About 800 people marched in Angers in the morning on the gilets jaunes call against the cost of living; tear gas was used as the cortège moved towards the station.",
  "of_angers_17oct", "Quelque 800 personnes se sont rassemblées et déambulent dans les rues à Angers", typ="DEM", cat="D", mun="Angers", mov="MOV_00003",
  part=(("Total participants", "Quelque 800 personnes", "Ouest-France", 800),))
INT("angers_17oct", "2026-10-17", "Reported use of tear gas", "Tear gas used as the cortège headed towards the station.", "of_angers_17oct",
    "le cortège se dirige vers la gare, les gaz lacrymogènes sont utilisés")

# ======================= BRETAGNE =======================
E("harteloire_5oct", "2026-10-05", "Calm blockade of lycée de l'Harteloire in Brest, with tables and board games, described as a picnic.", "of_harteloire",
  "un blocage aux airs de « pique-nique » pour défendre l'établissement", ins=("UAI:0290010D",), mun="Brest")
E("lesven_7oct", "2026-10-07", "About 500 people at the blockade of lycée Jules-Lesven in Brest; boulevard blocked, bins and a car burnt; seven arrests, two police officers and three staff injured including the head.",
  "of_lesven_7oct", "500 personnes se sont notamment mobilisées devant le lycée Jules-Lesven", ins=("UAI:0290013G",), mun="Brest",
  part=(("Total participants", "Près de 500 personnes", "Ouest-France", 500),), more=(("of_brest_7oct", "Event_Summary", "Près de 500 personnes étaient mobilisées lors de ce blocus"),),
  status="Independently corroborated")
INC("lesven_7oct", "2026-10-07", "Material damage", "Fire affecting vehicles", "A car burnt near the cité scolaire Kerichen.", "Unidentified individuals", "Private vehicle",
    "of_lesven_7oct", "Une voiture en feu, près de la cité scolaire Kerichen")
CON("lesven_7oct", "Arrest", "sept interpellations", "of_brest_7oct", value=7, pop="Not specified")
CON("lesven_7oct", "Injury", "au moins deux policiers et trois personnels blessés", "of_brest_7oct", value=5, pop="Police officers and school staff",
    notes="Includes the head of the lycée")
RESP("2026-10-07", "MAIRIE", "Stéphane Roudaut, maire de Brest", "Condemned the violence and estimated the damage in the establishments at several hundred thousand euros",
     "of_brest_7oct", quote="Il estime à plusieurs centaines de milliers d'euros les dégâts", ev="lesven_7oct")
E("lesven_14oct", "2026-10-14", "About 300 people at the blockade of lycée Jules-Lesven in Brest; big bin fire, a car burnt, a bus shelter broken; police did not intervene.",
  "of_lesven_14oct", "Environ 300 personnes se sont rassemblées devant le lycée Jules-Lesven", ins=("UAI:0290013G",), mun="Brest",
  part=(("Total participants", "Environ 300 personnes", "Ouest-France", 300),))
INC("lesven_14oct", "2026-10-14", "Material damage", "Fire affecting vehicles", "A car burnt and a bus shelter broken.", "Unidentified individuals", "Private vehicle; public property",
    "of_lesven_14oct", "Malgré un grand feu de poubelles et une voiture brûlée")
E("kerichen_15oct", "2026-10-15", "About a hundred pupils gathered from 7:15 outside the La Pérouse-Kerichen school complex in Brest; a large fire blocked traffic outside lycée Lesven and a car burnt; four young people arrested at the port.",
  "of_brest_15oct", "Une centaine de lycéens s'est rassemblée devant le groupe scolaire La Pérouse-Kerichen", ins=("UAI:0290007A",), mun="Brest", time="07:15")
INC("kerichen_15oct", "2026-10-15", "Material damage", "Fire (barricade)", "Large fire blocking traffic outside lycée Lesven; a car set alight.", "Unidentified individuals",
    "Road users; private vehicle", "of_brest_15oct", "Les jeunes ont allumé un grand feu devant le lycée Lesven, empêchant la circulation")
CON("kerichen_15oct", "Police custody", "Quatre jeunes, un majeur et trois mineurs seraient en garde à vue", "of_brest_15oct", value=4, pop="One adult, three minors")
E("brest_17oct", "2026-10-17", "Vie chère march in Brest with 15,000 people, followed by clashes.", "of_17oct",
  "À Brest, 15 000 personnes ont manifesté dans la ville avant que des affrontements n'éclatent", typ="DEM", cat="D", mun="Brest", mov="MOV_00003",
  part=(("Total participants", "15 000 personnes", "Ouest-France", 15000),))
E("cornouaille_1oct", "2026-10-01", "From 6:00 pupils of lycée de Cornouaille in Quimper blocked their lycée, joined by pupils of Le Likès and Chaptal; about 400 protesters according to police around 9:00.",
  "of_quimper_1oct", "Vers 9 h, la police dénombrait environ 400 manifestants", ins=("UAI:0290098Z",), mun="Quimper", time="06:00",
  part=(("Total participants", "environ 400 manifestants", "Police", 400),), demands=("buildings", "parcoursup", "resources"))
E("quimper_3nov", "2026-11-03", "About 400 pupils calmly blocked three public lycées in Quimper: about 200 at Brizeux, 150 at Chaptal and fifty at Cornouaille.",
  "of_quimper_3nov", "environ 200 devant le lycée Auguste-Brizeux, 150 devant Chaptal et une cinquantaine à Cornouaille",
  ins=("UAI:0290069T", "UAI:0290070U", "UAI:0290098Z"), mun="Quimper", part=(("Total participants", "environ 400 lycéens", "Ouest-France", 400),),
  more=(("of_quimper_region", "Notes", "la Région Bretagne a rencontré les lycéens"),),
  notes="Région Bretagne later met the pupils and confirmed 10.2 million euros of works at lycée de Cornouaille")
E("brequigny_5nov", "2026-11-05", "On the interprofessional strike day lycée Bréquigny in Rennes was briefly blocked; parents, striking teachers and unionists tried to stand between pupils and police; protesters dispersed with tear gas.",
  "of_rennes_5nov", "À Bréquigny, momentanément bloqué, les manifestants ont été dispersés à l'aide de gaz lacrymogène",
  ins=("UAI:0350028R",), mun="Rennes", cat="A")
INT("brequigny_5nov", "2026-11-05", "Reported use of tear gas", "Protesters dispersed with tear gas.", "of_rennes_5nov", "dispersés à l'aide de gaz lacrymogène")
E("rennes_5nov", "2026-11-05", "Record interprofessional strike march in Rennes, 32,000 according to Ouest-France, with clashes and a damaged hotel.", "of_rennes_5nov",
  "un record avec 32 000 manifestants, des heurts et un hôtel dégradé", typ="DEM", cat="C", mun="Rennes", mov="MOV_00004",
  part=(("Total participants", "32 000 manifestants", "Ouest-France", 32000),))
RESP("2026-11-16", "TA", "Tribunal administratif de Rennes", "Ordered the authorities to take without delay all measures restoring secure access to lycées Bréquigny and Descartes, with temporary distance teaching if needed",
     "of_ta_rennes", quote="enjoint de prendre « sans délai » toutes mesures visant à rétablir un accès sécurisé")
E("descartes_20nov", "2026-11-20", "Four days after the court order, lycée René-Descartes in Rennes was blocked and then temporarily evacuated after an intrusion.", "of_descartes_20nov",
  "Le lycée Descartes a été bloqué puis évacué dans la matinée, vendredi 20 novembre 2026", ins=("UAI:0351907H",), mun="Rennes")
INC("descartes_20nov", "2026-11-20", "Material damage", "Forced entry into public building", "Intrusion into the lycée leading to its evacuation.", "Unidentified individuals",
    "Lycée René-Descartes", "of_descartes_20nov", "l'établissement a pourtant dû être temporairement évacué à la suite d'une intrusion")
AGG("2026-09-28", "2026-11-15", "Municipality", "Rennes", "Damage to public lycées (euros)", "À Rennes, cela représente 511 000 €", "Conseil régional de Bretagne", "of_rennes_dmg",
    value=511000, notes="Since the start of the movement; Bréquigny the most damaged; repeated fires at Coëtlogon")

# ======================= NORMANDIE =======================
E("caen_1oct", "2026-10-01", "Several lycées in the Caen area joined the movement; bins, pallets and bikes burnt outside several gates and clashes with police outside lycée Jean-Rostand.",
  "of_caen_1oct", "des affrontements avec la police ont éclaté devant Jean-Rostand", ins=("UAI:0140017T",), mun="Caen",
  more=(("of_norm_1oct", "Event_Summary", "les lycées Malherbe, Allende, Rostand, Laplace et Fresnel, notamment, ont été touchés"),), status="Independently corroborated")
INC("caen_1oct", "2026-10-01", "Material damage", "Fire affecting refuse containers", "Bins, pallets and sometimes bikes set on fire outside several lycées.", "Unidentified individuals",
    "Public property", "of_caen_1oct", "Poubelles, palettes et parfois vélos ont été incendiés")
for k, u in (("malherbe_1oct", "0140013N"), ("laplace_1oct", "0142133T"), ("fresnel_1oct", "0140014P")):
    E(k, "2026-10-01", "Lycée affected by the 1 October blockades in Caen.", "of_norm_1oct", "les lycées Malherbe, Allende, Rostand, Laplace et Fresnel",
      ins=("UAI:" + u,), mun="Caen", notes="Named in a list; no detail")
E("vhugo_caen_5oct", "2026-10-05", "Blockades continued in Caen on a smaller scale with four lycées closed by the académie; bin fires outside lycée Victor-Hugo; about 400 people marched in the morning.",
  "of_caen_5oct", "Plusieurs feux de poubelles ont été allumés", ins=("UAI:0142059M",), mun="Caen")
INC("vhugo_caen_5oct", "2026-10-05", "Material damage", "Fire affecting refuse containers", "Bin fires outside the lycée.", "Unidentified individuals", "Public property",
    "of_caen_5oct", "Plusieurs feux de poubelles ont été allumés")
E("caen_8oct", "2026-10-08", "Blockades with fires outside lycées Dumont-d'Urville/Laplace and Victor-Hugo in Caen; damage inside Laplace after an intrusion; clashes with police.",
  "of_caen_8oct", "Des incendies ont été allumés devant chacun des trois établissements", ins=("UAI:0142133T", "UAI:0142059M"), mun="Caen")
INC("caen_8oct", "2026-10-08", "Material damage", "Damage to educational premises", "Damage inside lycée Laplace after dozens of people entered.", "Unidentified individuals",
    "Lycée Laplace", "of_norm_8oct", "Des dégâts dans le lycée Laplace après l'intrusion de dizaines de personnes")
E("caen_8oct_march", "2026-10-08", "Lycée march of about 2,000 people to the rectorat in Caen.", "of_norm_8oct", "2 000 personnes se rendent au rectorat de Caen",
  typ="DEM", mun="Caen", part=(("Total participants", "2 000 personnes", "Ouest-France", 2000),))
AGG("2026-10-08", "2026-10-08", "Region", "Basse-Normandie", "Demonstrators", "Entre 3 000 et 4 000 personnes mobilisées en Basse-Normandie ce matin", "Ouest-France", "of_norm_8oct",
    vmin=3000, vmax=4000)
E("claudel_12oct", "2026-10-12", "Bin fire in front of the gates of lycée Camille-Claudel in Caen in late morning.", "of_nat_12oct",
  "Un feu de poubelles a été allumé devant les grilles du lycée Camille-Claudel", ins=("UAI:0140019V",), mun="Caen")
E("grignard_12oct", "2026-10-12", "About a hundred protesters outside lycée Victor-Grignard in Cherbourg.", "of_nat_12oct",
  "Une centaine de manifestants devant le lycée Victor-Grignard à Cherbourg", ins=("UAI:0501828R",), mun="Cherbourg-en-Cotentin",
  part=(("Total participants", "Une centaine", "Ouest-France", 100),))

# ======================= AUVERGNE-RHÔNE-ALPES (Grenoble) =======================
E("champollion_1oct", "2026-10-01", "Entrance of lycée Champollion in Grenoble blocked with street furniture before 8:00; clashes between lycéens and police across the agglomeration; M Tag stopped all trams and buses.",
  "f3_gre_1oct", "l'entrée du lycée Champollion a été bloquée par du mobilier urbain", ins=("UAI:0380027Y",), mun="Grenoble")
CON("champollion_1oct", "Disruption of public transport", "La circulation des trams et bus est totalement interrompue à Grenoble", "f3_gre_tram",
    notes="M Tag staff representatives feared violence from clashes between lycéens and police")
E("stendhal_1oct", "2026-10-01", "Pupils of lycée Stendhal blocked the tram tracks in central Grenoble.", "f3_gre_1oct",
  "Des élèves du lycée Stendhal ont également bloqué les voies du tramway", ins=("UAI:0380028Z",), mun="Grenoble", typ="RBL")
E("neruda_1oct", "2026-10-01", "Hundreds of lycéens outside lycée Pablo-Neruda in Saint-Martin-d'Hères; bin fires around 8:30.", "f3_gre_1oct",
  "des feux de poubelles ont eu lieu vers 8h30 aux abords du lycée Pablo-Neruda", ins=("UAI:0382203N",), mun="Saint-Martin-d'Hères")
INC("neruda_1oct", "2026-10-01", "Material damage", "Fire affecting refuse containers", "Bin fires near the lycée.", "Unidentified individuals", "Public property",
    "f3_gre_1oct", "des feux de poubelles ont eu lieu vers 8h30")
AGG("2026-10-02", "2026-10-02", "Department", "Isère", "Lycées closed (distance teaching)", "La situation de ces 29 établissements ne permet pas d'assurer l'accueil des élèves",
    "Préfecture de l'Isère", "f3_gre_2oct", value=29)
RESP("2026-10-05", "TA", "Tribunal administratif de Grenoble (juge des référés)", "On an urgent application by Vigie Liberté, annulled the ban on gatherings near lycées in the Drôme",
     "f3_drome_ta", quote="a annulé, ce lundi, l'interdiction de rassemblement qui visait les lycées")
E("gre_8oct", "2026-10-08", "Student cortège left the Saint-Martin-d'Hères campus at 14:00 for the rectorat in Grenoble, joined by lycéens and teachers; several hundred marchers.",
  "f3_gre_8oct", "un cortège d'étudiants s'est élancé depuis le campus de Saint-Martin-d'Hères à 14 heures", typ="DEM", mun="Grenoble", time="14:00")
E("gre_24oct", "2026-10-24", "Vie chère Saturday march in Grenoble: 10,000 in a festive mood, with damage and clashes on the margins.", "f3_gre_24oct",
  "10.000 manifestants à Grenoble dans une ambiance festive", typ="DEM", cat="D", mun="Grenoble", mov="MOV_00003",
  part=(("Total participants", "10.000 manifestants", "France 3", 10000),))
E("champollion_2nov", "2026-11-02", "On the first day back several Grenoble lycées were blocked by pupils supported by some parents and teachers; police cleared the barrage filtrant at Champollion; mortars, bin fires, tear gas; 10 arrests.",
  "f3_gre_2nov", "Les forces de l'ordre sont intervenus ce lundi matin devant le lycée Champollion", ins=("UAI:0380027Y",), mun="Grenoble")
INT("champollion_2nov", "2026-11-02", "Forced dispersal", "Police cleared the blockades of Grenoble lycées.", "f3_gre_2nov", "Les forces de l'ordre sont intervenues pour lever les blocages")
CON("champollion_2nov", "Arrest", "Selon la police, 10 individus ont été interpellés", "f3_gre_2nov", value=10, pop="Not specified")
E("mounier_4nov", "2026-11-04", "From 7:00 lycéens held a barrage filtrant at lycée Emmanuel-Mounier in Grenoble; a minor was arrested and placed in custody; pupils and parents rallied in solidarity.",
  "f3_gre_mounier", "un mineur interpellé devant le lycée Mounier à Grenoble", ins=("UAI:0380032D",), mun="Grenoble", time="07:00")
CON("mounier_4nov", "Police custody", "appréhendé par la police et placé en garde à vue", "f3_gre_mounier", value=1, pop="Minor")
E("argouges_20nov", "2026-11-20", "Pupils of lycée André-Argouges rallied outside the police station for three lycéens in custody; at lycée Vaucanson teachers struck against searches imposed on pupils.",
  "f3_gre_20nov", "Plusieurs élèves du lycée André-Argouges se sont rassemblés devant le commissariat", typ="RAL", ins=("UAI:0381603L", "UAI:0380033E"), mun="Grenoble")
CON("argouges_20nov", "Police custody", "soutenir trois lycéens placés en garde à vue", "f3_gre_20nov", value=3, pop="Lycéens")

# ======================= OCCITANIE =======================
E("monnet_mtp_29sep", "2026-09-29", "About fifty lycéens blockaded lycée Jean-Monnet in Montpellier from 6:30; forceful police evacuation caused scuffles.", "f3_mtp_29sep",
  "L'évacuation musclée du blocus devant le lycée Jean-Monnet", ins=("UAI:0341736C",), mun="Montpellier", time="06:30")
INT("monnet_mtp_29sep", "2026-09-29", "Forced dispersal", "Police evacuated the blockade.", "f3_mtp_29sep", "la police déloge des lycéens qui bloquaient les accès au lycée Jean Monnet")
AGG("2026-10-01", "2026-10-01", "Department", "Hérault", "Lycées blocked (partly or fully)", "13 établissements ont été partiellement ou complètement bloqués", "France 3", "f3_mtp_1oct",
    value=13, notes="Seven in Montpellier: Jean Monnet, Jean Mermoz, Jules Guesde, Joffre, Clemenceau, Pierre-Mendès France, Léonard de Vinci")
E("guesde_1oct", "2026-10-01", "Lycéens set bins on fire in front of the gates of lycée Jules-Guesde in Montpellier.", "f3_mtp_1oct",
  "mis le feu à des poubelles devant les grilles de l'établissement Jules Guesde", ins=("UAI:0340040J",), mun="Montpellier")
E("upv_1oct", "2026-10-01", "In support of repressed lycéens, the Syndicat de Combat Universitaire de Montpellier blocked the whole main campus of Université Paul-Valéry.",
  "f3_mtp_1oct", "bloque intégralement le campus principal de l'Université Paul-Valéry", typ="UBL", ins=("UAI:0342569H",), mun="Montpellier",
  notes="Organised by the Syndicat de Combat Universitaire de Montpellier (SCUM)")
E("mtp_2nov", "2026-11-02", "On the first day back barrages filtrants at lycées Clemenceau and Joffre in Montpellier, with police keeping access open; protesters at Jean-Monnet evacuated roughly.",
  "f3_mtp_2nov", "Au lycée Jean Monnet, des manifestants ont été évacués sans ménagement", ins=("UAI:0340039H", "UAI:0340038G", "UAI:0341736C"), mun="Montpellier")
INT("mtp_2nov", "2026-11-02", "Forced dispersal", "Protesters at lycée Jean-Monnet evacuated.", "f3_mtp_2nov", "des manifestants ont été évacués sans ménagement")
RESP("2026-11-04", "PARQUET", "Procureur de la République de Montpellier", "Reopened the inquiry into a school nurse violently arrested at a blockade on 2 November, for insulting officers and taking part in a gathering after dispersal orders",
     "f3_mtp_nurse", quote="sur des faits d'outrage et de participation sans arme à un attroupement", ev="mtp_2nov")
AGG("2026-10-01", "2026-10-01", "Municipality", "Perpignan", "Lycées blocked; arrests", "quatre lycées bloqués et 14 interpellations", "France 3", "f3_perp_2oct",
    value=14, notes="Earlier coded source gives six lycées blocked on 1 October")
E("perp_2oct", "2026-10-02", "Second day of blockades at several Perpignan lycées; classes suspended after mortar fire and arrests; prefecture condemned the tension.",
  "f3_perp_2oct", "plusieurs lycées de Perpignan ont été bloqués, vendredi 2 octobre 2026", mun="Perpignan", demands=("class_size", "buildings"))
E("perp_6oct", "2026-10-06", "Acte III in Perpignan: lycéens converged on the centre before 8:00 targeting lycée Arago, under police watch; nearly 2,000 joined them.",
  "f3_occ_6oct", "près de 2000 personnes se sont rassemblées pour rejoindre les lycéens", typ="DEM", ins=("UAI:0660010C",), mun="Perpignan",
  part=(("Total participants", "près de 2000 personnes", "France 3", 2000),))
E("nimes_29sep", "2026-09-29", "Several hundred lycéens blocked lycées Alphonse-Daudet and Dhuoda in Nîmes and marched towards the Gard prefecture.", "f3_nimes_29sep",
  "plusieurs centaines de lycéens ont bloqué les lycées Daudet et Dhuoda de Nîmes", ins=("UAI:0300021K", "UAI:0300026R"), mun="Nîmes",
  demands=("class_size", "posts"))
E("upvd_3nov", "2026-11-03", "From 5:00 about fifteen students built barricades at the main entrance of a Université de Perpignan Via Domitia campus, filtering pedestrians, during a 'journée noire'.",
  "f3_perp_3nov", "une quinzaine d'étudiants mobilisés ont bloqué l'entrée principale du campus", typ="UBL", mun="Perpignan", time="05:00",
  notes="UPVD not found in the institutions register; coded at municipality level")
E("tls_2nov", "2026-11-02", "About fifteen lycées in Toulouse and its suburbs blocked on the first day back according to lycée organisations; fires at the cité scolaire Rive Gauche needed firefighters; one arrest; tram stopped.",
  "f3_tls_2nov", "Une quinzaine de lycées de Toulouse et sa proche périphérie sont bloqués", mun="Toulouse", place="Cité scolaire Rive Gauche (Mirail)",
  notes="Rive Gauche not found in the institutions register; coded at municipality level")
E("bellevue_6nov", "2026-11-06", "Blockade of lycée Bellevue in Toulouse joined by students; CRS intervened up to the Paul-Sabatier campus; tear gas, mortar fire and a fire reported; one person reportedly injured.",
  "f3_tls_bellevue", "des lycéens ont commencé à bloquer leur établissement", ins=("UAI:0310038Y",), mun="Toulouse")
INT("bellevue_6nov", "2026-11-06", "Reported use of tear gas", "CRS used tear gas between the lycée and the campus.", "f3_tls_bellevue", "Des gaz lacrymogènes ont ensuite été lancés", force="CRS")

# ======================= GRAND EST =======================
E("fustel_29sep", "2026-09-29", "About twenty pupils blocked lycée Fustel-de-Coulanges in Strasbourg at 8:00, linking their lycée's lack of resources to the public-sector day.",
  "f3_str_29sep", "une vingtaine d'entre eux avait décidé d'en bloquer l'accès", ins=("UAI:0670079X",), mun="Strasbourg", time="08:00",
  part=(("Total participants", "une vingtaine", "France 3", 20),))
E("str_6oct", "2026-10-06", "Acte III in Strasbourg: about a hundred pupils outside the Fustel-de-Coulanges annex after 8:00, thousands on place Kléber at 14:00, tension at the end of the day and fifteen arrests.",
  "f3_als_6oct", "à Strasbourg des tensions en fin de journée et quinze interpellations", typ="DEM", mun="Strasbourg", ins=("UAI:0670079X",))
CON("str_6oct", "Arrest", "quinze interpellations", "f3_als_6oct", value=15, pop="Not specified")
E("str_8oct", "2026-10-08", "About 3,000 marched in Strasbourg while blockades prevented the planned discussion sessions in some lycées.", "f3_str_8oct",
  "Une manifestation a réuni 3000 personnes à Strasbourg", typ="DEM", mun="Strasbourg", part=(("Total participants", "3000 personnes", "France 3", 3000),))
E("str_12oct", "2026-10-12", "Blockades at lycées Fustel-de-Coulanges, Marie-Curie, Kléber, Jean-Monnet and Les Pontonniers in Strasbourg; police intervened at Kléber; 13 arrests.",
  "f3_str_12oct", "Fustel de Coulanges, Marie-Curie, Kléber, Jean-Monnet, Les Pontonniers", mun="Strasbourg",
  ins=("UAI:0670079X", "UAI:0670083B", "UAI:0670080Y", "UAI:0670078W", "UAI:0670081Z"))
CON("str_12oct", "Arrest", "des incidents et 13 interpellations", "f3_str_12oct", value=13, pop="Not specified")
E("unistra_3nov", "2026-11-03", "Despite a ban, access to the Cardo, Patio, Portique, Palais universitaire, Escarpe and law faculty buildings of the Université de Strasbourg was blocked.",
  "f3_als_3nov", "Les accès aux bâtiments du Cardo, du Patio, du Portique, du Palais universitaire", typ="UBL", ins=("UAI:0673021V",), mun="Strasbourg")
E("fabert_1oct", "2026-10-01", "Lycée Fabert in Metz became the rallying point of the lycée movement in Moselle; damage reported; 25 people placed in custody in Metz.",
  "f3_metz_1oct", "c'est au lycée Fabert, à Metz, que le mouvement a pris le plus d'ampleur", ins=("UAI:0570054Z",), mun="Metz")
CON("fabert_1oct", "Police custody", "25 personnes placées en garde à vue à Metz", "f3_metz_1oct", value=25, pop="Not specified")
E("jda_nancy_3nov", "2026-11-03", "At 7:30 about a hundred lycéens, mostly in première and terminale, blocked both entrances of lycée Jeanne-d'Arc in central Nancy; access restored at 13:00.",
  "f3_nancy_3nov", "une centaine de lycéens a bloqué le lycée Jeanne d'Arc au centre-ville de Nancy", ins=("UAI:0540039Z",), mun="Nancy", time="07:30",
  part=(("Total participants", "une centaine", "France 3", 100),), notes="Rectorat: three lycées followed the call in Lorraine, no blockade at the Université de Lorraine")
E("nancy_10nov", "2026-11-10", "Lycées Jeanne-d'Arc and Henri-Poincaré in Nancy blocked from about 8:00, with about 200 pupils on place Dombasle; blockades lifted after police intervened.",
  "f3_nancy_10nov", "Les blocus ont été levés après l'intervention des forces de l'ordre", ins=("UAI:0540039Z", "UAI:0540038Y"), mun="Nancy", time="08:00")
INT("nancy_10nov", "2026-11-10", "Forced dispersal", "Police ended the blockades.", "f3_nancy_10nov", "la police intervient pour mettre fin aux blocages")
E("nancy_5nov", "2026-11-05", "Interprofessional strike march in Nancy from place Dombasle to place Carnot: at least 5,000 according to police, 10,000 according to the intersyndicale; minor tension at the end.",
  "f3_nancy_5nov", "Au moins 5000 personnes sont réunies à Nancy d'après la police, 10000 d'après l'intersyndicale",
  typ="DEM", cat="C", mun="Nancy", mov="MOV_00004",
  part=(("Total participants", "Au moins 5000", "Police", 5000), ("Total participants", "10000", "Intersyndicale", 10000)))

# ======================= BOURGOGNE-FRANCHE-COMTÉ / CENTRE =======================
E("castel_30sep", "2026-09-30", "At least 400 lycéens gathered outside lycée Le Castel in Dijon; police deployed to prevent the blockade; three arrests.", "f3_dijon_30sep",
  "« au moins 400 lycéen.ne.s » se sont réunis devant l'établissement", ins=("UAI:0210019G",), mun="Dijon",
  part=(("Total participants", "au moins 400", "Intersyndicale étudiante", 400),))
INT("castel_30sep", "2026-09-30", "Police deployment", "Police present to prevent the blockade.", "f3_dijon_30sep", "Cette présence policière a été décidée afin « d'empêcher le blocage »")
CON("castel_30sep", "Arrest", "Trois personnes ont été interpellées au terme de la mobilisation", "f3_dijon_30sep", value=3, pop="Not specified")
E("montchapet_2oct", "2026-10-02", "About 200 pupils blocked lycée Montchapet in Dijon early, joined by pupils of Eiffel and Saint-Bénigne; bin fires near lycée Carnot and Les Arcades.",
  "f3_dijon_2oct", "Le lycée Montchapet a été bloqué tôt ce matin vendredi par environ 200 élèves", ins=("UAI:0210017E",), mun="Dijon",
  part=(("Total participants", "environ 200 élèves", "France 3", 200),))
INC("montchapet_2oct", "2026-10-02", "Material damage", "Fire affecting refuse containers", "Bin fires near lycée Carnot, rue Thiery.", "Unidentified individuals", "Public property",
    "f3_dijon_2oct", "des feux de poubelles sont à déplorer aux abords du lycée Carnot")
AGG("2026-10-02", "2026-10-02", "Department", "Côte-d'Or", "Police custody", "20 personnes en garde à vue en Côte-d'Or", "France 3", "f3_dijon_2oct", value=20)
E("dijon_6oct", "2026-10-06", "Acte III in Dijon: hundreds outside lycée Montchapet in the morning, 2,000 to 3,000 marched; the Université de Bourgogne closed its sites.",
  "f3_dijon_6oct", "comme à Dijon où 2000 à 3000 personnes ont manifesté", typ="DEM", mun="Dijon",
  part=(("Total participants", "2000 à 3000", "Syndicats", 3000),))
CON("dijon_6oct", "Closure of institution", "L'Université de Bourgogne a dû fermer ses sites", "f3_dijon_6oct", pop="Université de Bourgogne")
E("vhugo_bes_1oct", "2026-10-01", "300 to 400 lycéens blocked lycée Victor-Hugo in Planoise, Besançon.", "f3_bes_1oct",
  "ce sont 300 à 400 lycéens qui sont mobilisés devant les grilles", ins=("UAI:0250007X",), mun="Besançon", time="09:30",
  part=(("Total participants", "300 à 400 lycéens", "France 3", 400),))
RESP("2026-10-05", "TA", "Tribunal administratif d'Orléans", "On an application by the Syndicat des avocats de France, suspended the Indre-et-Loire prefect's orders banning demonstrations near lycées from 2 to 7 October",
     "f3_tours_ta", quote="a ordonné la suspension des arrêtés du préfet d'Indre-et-Loire")

# ======================= NOUVELLE-AQUITAINE / HAUTS-DE-FRANCE =======================
E("valadon_29sep", "2026-09-29", "Dozens of pupils blocked lycée Suzanne-Valadon in Limoges; police present, no clashes.", "f3_lim_29sep",
  "Des dizaines de lycéens ont bloqué le lycée Valadon de Limoges", ins=("UAI:0870019Y",), mun="Limoges")
E("limoges_2oct", "2026-10-02", "Hundreds of lycéens demonstrated outside lycées Gay-Lussac, Raoul-Dautry, Jean-Monnet and Suzanne-Valadon in Limoges; twelve arrests.",
  "f3_lim_2oct", "des centaines de lycéens ont manifesté devant les lycées Gay-Lussac, Raoul Dautry, Jean Monnet", mun="Limoges",
  ins=("UAI:0870015U", "UAI:0870118F", "UAI:0871030X", "UAI:0870019Y"), notes="Lycée Marcel Pagnol also named")
CON("limoges_2oct", "Arrest", "Douze interpellations à Limoges vendredi", "f3_lim_2oct", value=12, pop="Not specified")
AGG("2026-10-01", "2026-10-01", "Department", "Charente-Maritime", "Arrests", "en Charente-Maritime, 15 personnes ont été interpellées", "France 3", "f3_poit_2oct", value=15)
AGG("2026-10-01", "2026-10-01", "Department", "Vienne", "Police custody", "six personnes, dont un majeur, ont été placées en garde à vue", "Procureure de Poitiers", "f3_poit_2oct", value=6)
E("luzarches_30sep", "2026-09-30", "Pupils of lycée Robert-de-Luzarches in Amiens blocked their lycée before joining those of lycée La Hotoie.", "f3_amiens_30sep",
  "les lycéens de Robert de Luzarches ont bloqué leur établissement", ins=("UAI:0801841S", "UAI:0801882L"), mun="Amiens")
E("michelis_12oct", "2026-10-12", "Between 150 and 200 pupils blocked lycée Madeleine-Michelis in Amiens; tension rose quickly at the cité scolaire.", "f3_amiens_12oct",
  "entre 150 et 200 élèves bloquaient ce matin le lycée Madeleine-Michelis", ins=("UAI:0800010B",), mun="Amiens",
  part=(("Total participants", "entre 150 et 200", "France 3", 200),))
E("lille_2nov", "2026-11-02", "On the first day back lycées Montebello, Fénelon and Faidherbe in Lille were still blocked by pupils demanding chairs, tables, heating and teachers.",
  "f3_lille_2nov", "les établissements Montebello, Fénelon et Faidherbe sont toujours bloqués", ins=("UAI:0595867G", "UAI:0590116F", "UAI:0590119J"), mun="Lille",
  demands=("resources", "posts", "buildings"))
E("lille_10nov", "2026-11-10", "On the education strike day teachers joined pupils in Lille; lycées Faidherbe, Pasteur, Fénelon, Prouvé, Sévigné and Queneau disrupted.",
  "f3_lille_10nov", "les lycées Faidherbe, Pasteur, Fénelon, Prouvé, Sévigné et Queneau ont connu des perturbations", mun="Lille",
  ins=("UAI:0590119J", "UAI:0590116F"), notes="Pasteur, Prouvé, Sévigné and Queneau not resolved to UAI")

# ======================= PACA / CORSE =======================
E("massena_5oct", "2026-10-05", "A planned blockade at lycée Masséna in Nice did not take place because of a strong police presence; 28 lycées in the Alpes-Maritimes stayed closed and Université Côte d'Azur kept its campuses shut.",
  "f3_nice_5oct", "Un blocage devant le lycée Massena, à Nice, n'a finalement pas eu lieu", ins=("UAI:0060030A",), mun="Nice", notes="Attempted blockade, prevented by police")
INT("massena_5oct", "2026-10-05", "Police deployment", "Strong police presence prevented the blockade.", "f3_nice_5oct", "en raison d'une forte présence policière")
AGG("2026-10-06", "2026-10-06", "Department", "Alpes-Maritimes", "Lycées closed", "En plus des 28 lycées qui doivent rester fermés", "France 3", "f3_nice_5oct", value=28)
AGG("2026-10-01", "2026-10-01", "Department", "Alpes-Maritimes", "Establishments with blockade actions", "24 établissements ont été concernés par des actions de blocage", "Rectorat de Nice",
    "f3_am_1oct", value=24, notes="Strongest tension in Nice and Antibes; 59 gardes à vue over the period in the title")
E("carlone_9oct", "2026-10-09", "About 80 people blocked the Carlone campus (faculty of letters) of Université Côte d'Azur in Nice, with CRS positioned at the entrances.",
  "f3_carlone", "un blocus est en cours sur le campus Carlone, bloqué par environ 80 personnes", typ="UBL", ins=("UAI:0062205P",), mun="Nice",
  part=(("Total participants", "environ 80 personnes", "Préfecture des Alpes-Maritimes", 80),))
E("corse_6oct", "2026-10-06", "Partial blockades at lycées Fesch and Jules-Antonini in Ajaccio.", "f3_corse_6oct",
  "à Ajaccio, les lycées Fesch et Jules Antonini sont partiellement bloqués", ins=("UAI:6200001G", "UAI:6200003J"), mun="Ajaccio")
E("giocante_6oct", "2026-10-06", "Pallets and bins placed at the entrance of lycée Giocante de Casabianca in Bastia.", "f3_corse_6oct",
  "Des palettes et poubelles ont été disposées à l'entrée du lycée Giocante de Bastia", ins=("UAI:7200009X",), mun="Bastia")

# ---------------- Search log and coverage ----------------
SEARCH("site:ouest-france.fr blocus lycées by town (Nantes, Saint-Nazaire, Brest, Quimper, Rennes, Caen, Le Mans, Angers)", "Ouest-France group websites",
       "2026-09-17/2026-11-26", 60, 40, 33, notes="Includes Presse Océan, Le Maine Libre and Le Courrier de l'Ouest copy hosted on ouest-france.fr")
SEARCH("site:france3-regions.franceinfo.fr blocus lycées by region", "France 3 Régions", "2026-09-17/2026-11-26", 90, 60, 45,
       notes="Grenoble, Montpellier, Perpignan, Nîmes, Strasbourg, Metz, Nancy, Dijon, Besançon, Tours, Limoges, Poitiers, Amiens, Nice, Corse, Toulouse, Lille")
SEARCH("site-restricted search on nicematin.com, ledauphine.com, leprogres.fr, sudouest.fr, ladepeche.fr, midilibre.fr, lavoixdunord.fr, estrepublicain.fr and others",
       "Regional dailies outside the Ouest-France group", "2026-09-17/2026-11-26", 0, 0, 0,
       notes="Domain restriction refused by the search service for these titles; to be covered through Europresse result lists")
