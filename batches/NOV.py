# November extension and far-right counter-actions on campuses.
BATCH = "NOV"

S("gaz_nancy", "La Gazette France", "Nancy : évacuation de la présidence de l'Université de Lorraine après une occupation étudiante", "2026-11-09",
  "https://www.lagazettefrance.fr/article/nancy-evacuation-de-la-presidence-de-l-universite-de-lorraine-apres-une-occupation-etudiante")
S("macommune", "macommune.info", "Fac de Lettres : la présidence de l'université déplore le maintien du blocage", "2026-11-19",
  "https://www.macommune.info/fac-de-lettres-la-presidence-de-luniversite-deplore-le-maintien-du-blocage/", stype="Local online media (Besançon)")
S("letud_far", "L'Etudiant", "« J'ai une trace de semelle sur le front » : dans certaines facs, des manifestants agressés par l'extrême droite", None,
  "https://www.letudiant.fr/lifestyle/j-ai-une-trace-de-semelle-sur-le-front-dans-certaines-facs-des-manifestants-agresses-par-l-extreme-droite.html",
  stype="Education media")
S("snes_10nov", "SNES-FSU", "Mobilisation du 10 novembre (communiqué)", "2026-11-10", "https://www.snes.edu/?p=204384", stype="Trade union website")
S("snes_tens", "SNES-FSU", "De plus en plus de tensions devant les lycées", None, "https://www.snes.edu/?p=206801", stype="Trade union website")
S("dh_3nov", "DH (AFP)", "Crise dans l'éducation: les blocages de retour sous surveillance policière", "2026-11-03",
  "https://www.dhnet.be/dernieres-depeches/2026/11/03/crise-dans-leducation-les-blocages-de-retour-sous-surveillance-policiere-RYRIWCXFQND6LGY45ZMZ5JIOWM/", agency="AFP")
S("dh_2nov", "DH (AFP)", "Crise dans l'éducation: des lycées bloqués à l'aube d'une semaine de mobilisation", "2026-11-02",
  "https://www.dhnet.be/dernieres-depeches/2026/11/02/crise-dans-leducation-des-lycees-bloques-a-laube-dune-semaine-de-mobilisation-JJWOSI7VUVGMHAZHONCJIWVFPQ/", agency="AFP")
S("brut_17", "Brut (AFP)", "Contestation de la jeunesse : le gouvernement durcit le ton face aux violences", "2026-11-16",
  "https://www.brut.media/fr/articles/contestation-de-la-jeunesse-le-gouvernement-durcit-le-ton-face-aux-violences", agency="AFP")
S("maireinfo_17", "Maire-info", "Mouvement lycéen : le gouvernement durcit le ton", "2026-11-17", "https://www.maire-info.com/imprimer2.php?param=31293",
  stype="Local-government news service")

E("lorraine_9nov", "2026-11-09", "About forty demonstrators occupied the presidency building of the Université de Lorraine in Nancy from 14:30 to demand automatic validation of the semester; police evacuated them at the end of the day.",
  "gaz_nancy", "une quarantaine de manifestants ont occupé le bâtiment de la présidence", typ="OCC", ins=("UAI:0542493S",), mun="Nancy",
  place="Présidence, cours Léopold", time="14:30", part=(("University students", "une quarantaine de manifestants", "Not specified"),),
  status="Directly documented by one identifiable source")
INT("lorraine_9nov", "2026-11-09", "Evacuation of occupied building", "Police evacuated the occupied presidency at the request of the university.", "gaz_nancy",
    "la direction a fait évacuer les locaux par les forces de l'ordre", outcome="Occupation ended")
E("besancon_17nov", "2026-11-17", "After three hours of talks the presidency, the arts faculty and a delegation of students and staff reached an agreement; it was not respected the next day and the blockade continued.",
  "macommune", "L'accord conclu la veille, mardi 17 novembre 2026", typ="UBL", cat="B", ins=("UAI:0252044L",), place="Faculté des lettres", mun="Besançon",
  end="2026-11-19", prec="day", status="Directly documented by one identifiable source",
  notes="Continuation of the faculty blockade coded as EVT in batch REG (besancon_lettres).")
E("assas_13oct", "2026-10-13", "Far-right activists disrupted the blockade of Université Paris-Panthéon-Assas; a student was punched by a member of La Cocarde.",
  "letud_far", "un coup de poing d'un jeune de la Cocarde lors du blocus de l'université d'Assas", typ="UBL", ins=("UAI:0756305W",),
  status="Reported by one identifiable source", notes="Counter-mobilization violence.")
INC("assas_13oct", "2026-10-13", "Physical violence and confrontations", "Assault by counter-demonstrators", "Student punched by a far-right activist.",
    "Counter-demonstrators (La Cocarde)", "University students", "letud_far", "Un étudiant est pris en charge après avoir reçu un coup de poing")
E("catho_lille", "2026-10-01", "Masked far-right activists attacked the blockade of the Université catholique de Lille campus; claimed by La Cocarde Lilloise and Génération Zemmour; Lille prosecutor opened an inquiry.",
  "letud_far", "revendiqués par « La Cocarde Lilloise » et « Génération Zemmour »", typ="UBL", ins=("UAI:0590344D",), prec="month",
  notes="Date not given in snippet; October 2026.")
CON("catho_lille", "Judicial investigation", "ouvrir une enquête pour « violences en réunion »", "letud_far", authority="Parquet de Lille")
AGG("2026-11-02", "2026-11-02", "National", "France", "Lycées blocked (claim)", "150 établissements bloqués lundi", "Union syndicale lycéenne", "dh_2nov", value=150)
AGG("2026-11-02", "2026-11-03", "National", "France", "Lycées blocked at 9:30", "étaient bloqués mardi à 9H30, contre 41 la veille",
    "Ministère de l'Éducation nationale", "dh_3nov", value=48, notes="41 on 2 Nov; no disruption in three quarters of departments")
AGG("2026-11-05", "2026-11-05", "National", "France", "Lycées blocked, partly blocked or on distance learning (claim)", "près de 1000 lycées concernés pour la journée de mobilisation du 5 novembre",
    "SNES-FSU", "snes_tens", vmax=1000)
AGG("2026-11-10", "2026-11-13", "Department", "Seine-Saint-Denis", "Lycées on distance teaching", "près de la moitié des lycées du 93 passent en distanciel",
    "SNES-FSU", "snes_10nov")
CALL("2026-11-16", "UE", "Union étudiante", "Social media", "Strike and mobilization on 17 November", "Call to strike for grants, wages and studies on 17 November", "brut_17",
     quote="Mobilisé·es pour nos bourses, nos salaires, nos études et nos vies")
ANN("2026-11-16", "2026-11-20", "Youth demonstration in several European countries against militarisation and armed conflict, called by a coalition of youth organisations.",
    "maireinfo_17", action="Demonstration", actor="Youth organisations", status="Announced", notes="USL, UE, UNEF, Interfac and CRE called to join (AFP)")

SEARCH("lycée bloqué 17 novembre 2026", "National", "Nov", 18, 5, 0)
SEARCH("blocage université novembre 2026 assemblée générale levée blocus", "National", "Nov", 17, 4, 2, notes="Lyon 2 and Caen campus 1 results undated or from earlier movements; excluded")
SEARCH("mouvement lycéen 24 novembre 2026", "National", "Nov", 19, 4, 0, notes="Aix-en-Provence fire around 10 Nov seen in a truncated snippet; Jehan-de-Chelles violence undated; both to retrieve")
COVER("Grand Est", "Meurthe-et-Moselle", "Nancy-Metz", 2, 2, 2, "Insufficient", "Lycée-level events not retrieved beyond Cyffle fire")
COVER("National", "All", "All", 3, 9, 0, "Partial", "Weeks of 9, 16 and 23 Nov thin: national figures only, few dated local events")
