#!/usr/bin/env python3
"""
build_pilot_creteil.py

Phase 0 pilot of the student-mobilization dataset:
Academie de Creteil (Seine-et-Marne 77, Seine-Saint-Denis 93, Val-de-Marne 94),
17-30 September 2026.

All coded records live in this script as Python data, so every coding
decision is versioned and the tables can be rebuilt at any time.
Institution and municipality IDs are taken from the reference tables
built by build_reference_tables.py (dataset/Institutions.csv, Locations.csv).

Outputs go to dataset/pilot_creteil/ :
  one CSV per table, registers (Outputs C, D, E) in Markdown, and a
  validation report.

Run from the Social_Movement folder:  python3 scripts/build_pilot_creteil.py
"""

import csv
import os
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(BASE, "dataset")
OUT = os.path.join(REF, "pilot_creteil")
ACCESS = "2026-11-25"
BATCH = "CRE"

def eid(n):  return f"EVT_{BATCH}_{n:05d}"
def cid(n):  return f"CLU_{BATCH}_{n:05d}"
def sid(n):  return f"SRC_{BATCH}_{n:05d}"
def iid(n):  return f"INC_{BATCH}_{n:05d}"
def nid(n):  return f"INT_{BATCH}_{n:05d}"

# ---------------------------------------------------------------------------
# Reference IDs (from dataset/Institutions.csv and Locations.csv)
# ---------------------------------------------------------------------------
INS = {
    "saint_exupery_creteil": "INS_05201",
    "blanqui_saint_ouen": "INS_05063",
    "jean_moulin_blanc_mesnil": "INS_05149",
    "bude_limeil": "INS_05232",
    "paul_eluard_saint_denis": "INS_05062",
    "cendrars_sevran": "INS_05140",
    "louise_michel_champigny": "INS_05199",
    "arago_vsg": "INS_05277",
}
MUN = {
    "Créteil": "MUN_01673",
    "Saint-Ouen-sur-Seine": "MUN_01655",
    "Le Blanc-Mesnil": "MUN_01633",
    "Limeil-Brévannes": "MUN_01680",
    "Saint-Denis": "MUN_01654",
    "Sevran": "MUN_01656",
    "Champigny-sur-Marne": "MUN_01668",
    "Villeneuve-Saint-Georges": "MUN_01692",
    "Ozoir-la-Ferrière": "MUN_01357",
}

# ---------------------------------------------------------------------------
# Sources (Table 14). Access_Status distinguishes full text from snippets.
# ---------------------------------------------------------------------------
S = {}
def src(n, **kw):
    S[n] = dict(Source_ID=sid(n), Access_Date=ACCESS, **kw)

src(1, Source_Type="Local online media", Publication_Name="Citoyens.com (Val-de-Marne)",
    Article_Title="Premiers mouvements lycéens et quelques blocus dans l'académie de Créteil",
    Author=None, Publication_Date="2026-09-25", Update_Date=None,
    URL="https://citoyens.com/2026/premiers-mouvements-lyceens-et-quelques-blocus-dans-lacademie-de-creteil,25-09-2026.html",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Val-de-Marne",
    Access_Status="Full text read (tool summary with quotations)", Notes="Reports rectorat statements on the first week.")
src(2, Source_Type="Regional daily (national edition)", Publication_Name="Ouest-France",
    Article_Title="Blocage des lycées : les élèves à l'origine du premier blocus appellent à la fin des violences et des débordements",
    Author=None, Publication_Date=None, Update_Date=None,
    URL="https://www.ouest-france.fr/societe/blocage-des-lycees-les-eleves-a-lorigine-du-premier-blocus-appellent-a-la-fin-des-violences-et-des-debordements-adc54178-be71-11f1-aef6-9f33a81faeff",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only; page refused automated access", Notes="Publication date not visible; probably early October 2026.")
src(3, Source_Type="Magazine", Publication_Name="Esprit",
    Article_Title="Mobilisation lycéenne : quand le blocus fait école", Author="David Noël",
    Publication_Date=None, Update_Date=None,
    URL="https://esprit.presse.fr/actualites/david-noel/mobilisation-lyceenne-quand-le-blocus-fait-ecole-46867",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Dated October 2026 on page.")
src(4, Source_Type="National weekly", Publication_Name="Politis",
    Article_Title="Lycéens·nes : « On veut juste pouvoir étudier dans de bonnes conditions ! »", Author="Céline Martelet",
    Publication_Date="2026-10-01", Update_Date=None,
    URL="https://www.politis.fr/articles/2026/10/reportage-mobilisation-lyceenne-on-veut-juste-pouvoir-etudier-dans-de-bonnes-conditions/",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Val-de-Marne",
    Access_Status="Search snippet only", Notes="Reportage at lycée Gutenberg, Créteil, 1 Oct (outside pilot window).")
src(5, Source_Type="Specialised news (local government)", Publication_Name="Maire info",
    Article_Title="400 établissements scolaires fermés face à l'extension du mouvement lycéen et la flambée de violences",
    Author=None, Publication_Date=None, Update_Date=None,
    URL="https://www.maire-info.com//400-etablissements-scolaires-fermes-face-à-l'extension-du-mouvement-lyceen-et-la-flambee-de-violences-article2-31137",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only; page unreachable", Notes="Probably 2 Oct 2026 (refers to closures announced for Friday).")
src(6, Source_Type="Human rights organisation", Publication_Name="Amnesty International France",
    Article_Title="France : mouvement lycéen, blocus des lycées, point sur la situation", Author=None,
    Publication_Date=None, Update_Date=None,
    URL="https://www.amnesty.fr/actualites/france-mouvement-lyceens-blocus-lycees-point-sur-la-situation/",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(7, Source_Type="Public information service", Publication_Name="CIDJ",
    Article_Title="Blocus des lycées : les lycéens poursuivent la mobilisation, un « acte II » annoncé", Author="Perrine Basset Fériot",
    Publication_Date="2026-10-01", Update_Date=None,
    URL="https://www.cidj.com/s-engager/les-lyceens-poursuivent-la-mobilisation",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(8, Source_Type="News agency (syndicated)", Publication_Name="Sud Radio (AFP)",
    Article_Title="Blocus de lycées franciliens : la mobilisation s'amplifie, le ministre dénonce une instrumentalisation politique",
    Author="AFP", Publication_Date="2026-09-25", Update_Date=None,
    URL="https://www.sudradio.fr/societe/blocus-de-lycees-franciliens-la-mobilisation-samplifie-le-ministre-denonce-une-instrumentalisation-politique",
    Original_Source_ID=None, Agency_Dispatch="AFP 2026-09-25", Geographical_Coverage="Île-de-France",
    Access_Status="Full text read (tool summary with quotations)", Notes="Published 20:48. Same dispatch as SRC_CRE_00009.")
src(9, Source_Type="News agency (syndicated)", Publication_Name="Bourse Direct (AFP)",
    Article_Title="Blocus de lycées franciliens: la mobilisation s'amplifie, le ministre dénonce une instrumentalisation politique",
    Author="AFP", Publication_Date="2026-09-25", Update_Date=None,
    URL="https://www.boursedirect.fr/fr/actualites/categorie/politique/blocus-de-lycees-franciliens-la-mobilisation-s-amplifie-le-ministre-denonce-une-instrumentalisation-politique-afp-1b388aaccd9ea207a9d1ccfe989398b72dccf476",
    Original_Source_ID=sid(8), Agency_Dispatch="AFP 2026-09-25", Geographical_Coverage="Île-de-France",
    Access_Status="Search snippet only; page fetch failed", Notes="Not independent of SRC_CRE_00008.")
src(10, Source_Type="News agency (syndicated)", Publication_Name="Sud Radio (AFP)",
    Article_Title="Blocus des lycées : Nuñez dénonce des « violences urbaines », bras de fer entre LFI et le gouvernement",
    Author="AFP", Publication_Date="2026-09-28", Update_Date="2026-10-06",
    URL="https://www.sudradio.fr/societe/blocus-des-lycees-nunez-denonce-des-violences-urbaines-bras-de-fer-entre-lfi-et-le-gouvernement",
    Original_Source_ID=None, Agency_Dispatch="AFP 2026-09-28", Geographical_Coverage="National",
    Access_Status="Full text read (tool summary with quotations)", Notes=None)
src(11, Source_Type="News agency (syndicated)", Publication_Name="Bourse Direct (AFP)",
    Article_Title="Blocus des lycées: Nuñez dénonce des \"violences urbaines\", bras de fer entre LFI et le gouvernement",
    Author="AFP", Publication_Date="2026-09-28", Update_Date=None,
    URL="https://www.boursedirect.fr/fr/actualites/categorie/politique/blocus-des-lycees-nunez-denonce-des-violences-urbaines-bras-de-fer-entre-lfi-et-le-gouvernement-afp-d4e0e345c2ced286b02b4885ecb1746ea6d9829a",
    Original_Source_ID=sid(10), Agency_Dispatch="AFP 2026-09-28", Geographical_Coverage="National",
    Access_Status="Search snippet only; page fetch failed",
    Notes="Snippet carries the Créteil academy statement absent from the Sud Radio version: versions of one dispatch differ.")
src(12, Source_Type="News agency (syndicated)", Publication_Name="Sud Radio (AFP)",
    Article_Title="Blocus des lycées : la mobilisation se poursuit, des tensions dans plusieurs villes",
    Author="AFP", Publication_Date="2026-09-29", Update_Date=None,
    URL="https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes",
    Original_Source_ID=None, Agency_Dispatch="AFP 2026-09-29", Geographical_Coverage="National",
    Access_Status="Full text read (tool summary with quotations)", Notes="Published 21:58.")
src(13, Source_Type="News agency (syndicated)", Publication_Name="La Gazette France (AFP)",
    Article_Title="Blocus des lycées : la mobilisation se poursuit, des tensions dans plusieurs villes",
    Author="AFP", Publication_Date="2026-09-29", Update_Date=None,
    URL="https://www.lagazettefrance.fr/article/blocus-des-lycees-la-mobilisation-se-poursuit-des-tensions-dans-plusieurs-villes",
    Original_Source_ID=sid(12), Agency_Dispatch="AFP 2026-09-29", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Not independent of SRC_CRE_00012.")
src(14, Source_Type="News agency (syndicated)", Publication_Name="Bourse Direct (AFP)",
    Article_Title="Blocus des lycées: la mobilisation s'amplifie, des tensions dans plusieurs villes",
    Author="AFP", Publication_Date=None, Update_Date=None,
    URL="https://www.boursedirect.fr/fr/actualites/categorie/politique/blocus-des-lycees-la-mobilisation-s-amplifie-des-tensions-dans-plusieurs-villes-afp-f9faf1c071ef58072c54ffc39c129eba688d288c",
    Original_Source_ID=None, Agency_Dispatch="AFP, probably 2026-09-29", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Date inferred from 'perturbé la veille' wording; speaker of the gates quote not identified in snippet.")
src(15, Source_Type="News agency (syndicated)", Publication_Name="Sud Radio / La Gazette France (AFP)",
    Article_Title="Blocus des lycées : la mobilisation continue, appel à un « acte deux » jeudi",
    Author="AFP", Publication_Date="2026-09-30", Update_Date=None,
    URL="https://www.sudradio.fr/societe/blocus-des-lycees-la-mobilisation-continue-appel-a-un-acte-deux-jeudi",
    Original_Source_ID=None, Agency_Dispatch="AFP 2026-09-30", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(16, Source_Type="International broadcaster", Publication_Name="Euronews (French)",
    Article_Title="Blocage des lycées : 625 interpellations et 119 blessés depuis le début de la contestation",
    Author=None, Publication_Date="2026-09-30", Update_Date="2026-10-02",
    URL="https://fr.euronews.com/2026/09/30/blocage-des-lycees-625-interpellations-et-119-blesses-depuis-le-debut-de-la-contestation",
    Original_Source_ID=None, Agency_Dispatch="Partly AFP", Geographical_Coverage="National",
    Access_Status="Full text read (tool summary with quotations)", Notes=None)
src(17, Source_Type="Parliamentary broadcaster", Publication_Name="LCP",
    Article_Title="Blocus de lycées: Jean-Luc Mélenchon demande aux insoumis de \"s'interposer\" entre les lycéens et les forces de l'ordre",
    Author="Maxence Kagni", Publication_Date="2026-09-28", Update_Date="2026-09-28",
    URL="https://lcp.fr/actualites/blocus-de-lycees-jean-luc-melenchon-demande-aux-insoumis-de-s-interposer-entre-les",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(18, Source_Type="Online media", Publication_Name="Le Courrier de l'Atlas",
    Article_Title="Blocus des lycées : mouvement généralisé et violences condamnées", Author=None,
    Publication_Date="2026-09-29", Update_Date=None, URL="https://www.lecourrierdelatlas.com/?p=217665",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Quotes USL communiqué of 26 Sept.")
src(19, Source_Type="Activist publication", Publication_Name="Contre Attaque",
    Article_Title="Mouvement lycéen : les personnels éducatifs et les parents d'élèves sont aussi victimes de violences policières",
    Author=None, Publication_Date="2026-10-05", Update_Date=None,
    URL="https://contre-attaque.net/2026/10/05/mouvement-lyceen-les-personnels-educatifs-et-les-parents-deleves-sont-aussi-victimes-de-violences-policieres/",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only; page unreachable", Notes="Partisan source; claims kept as reported, not corroborated.")
src(20, Source_Type="Public regional radio", Publication_Name="ICI Île-de-France",
    Article_Title="Blocage des lycées : l'IGPN saisie de trois enquêtes en Île-de-France", Author=None,
    Publication_Date=None, Update_Date=None,
    URL="https://www.ici.fr/ile-de-france/blocage-des-lycees-l-igpn-saisie-de-trois-enquetes-en-ile-de-france-7847890",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Île-de-France",
    Access_Status="Search snippet only; page fetch failed", Notes="Probably 30 Sept or 1 Oct 2026.")
src(21, Source_Type="Public regional radio", Publication_Name="ICI",
    Article_Title="Blocage des lycées : œil blessé, main arrachée, mâchoire cassée, ce que l'on sait des enquêtes confiées à l'IGPN",
    Author=None, Publication_Date=None, Update_Date=None,
    URL="https://www.ici.fr/infos/faits-divers-justice/blocage-des-lycees-18-enquetes-ont-ete-confiees-a-l-igpn-depuis-le-debut-du-mouvement-2568189",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Probably 7 Oct 2026.")
src(22, Source_Type="Trade union", Publication_Name="SNES-FSU Créteil",
    Article_Title="Communiqué des enseignant.es du lycée Blaise Cendrars de Sevran concernant les violences policières",
    Author="Teachers of lycée Blaise Cendrars", Publication_Date="2026-09-30", Update_Date=None,
    URL="https://www.creteil.snes.edu/Communique-des-enseignant-es-du-lycee-Blaise-Cendrars-de-Sevran-concernant-les.html",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Seine-Saint-Denis",
    Access_Status="Title and date only; body not retrieved", Notes="Priority for manual reading.")
src(23, Source_Type="Parliamentary document", Publication_Name="Assemblée nationale",
    Article_Title="Proposition de loi n° 3522 portant amnistie des délits reprochés aux mineurs (mouvement lycéen 2026)",
    Author="Deputies (not identified in snippet)", Publication_Date="2026-11-24", Update_Date=None,
    URL="https://www.assemblee-nationale.fr/dyn/17/textes/l17b3522_proposition-loi.pdf",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Advocacy text; secondary for facts.")
src(24, Source_Type="News agency photo caption", Publication_Name="Honolulu Star-Advertiser (Reuters)",
    Article_Title="Hundreds detained in France as some student protests turn violent", Author="Reuters",
    Publication_Date="2026-09-30", Update_Date=None,
    URL="https://www.staradvertiser.com/2026/09/30/breaking-news/hundreds-detained-in-france-as-some-student-protests-turn-violent/",
    Original_Source_ID=None, Agency_Dispatch="Reuters", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes="Photo by Abdul Saboor, dated Sept 29.")
src(25, Source_Type="News agency photo caption", Publication_Name="The Star (Reuters)",
    Article_Title="Injuries and arrests as high school students keep up blockade of French schools", Author="Reuters",
    Publication_Date="2026-09-30", Update_Date=None,
    URL="https://www.thestar.com.my/news/world/2026/09/30/dozens-injured-in-french-student-protests-over-school-resources",
    Original_Source_ID=None, Agency_Dispatch="Reuters", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(26, Source_Type="Foreign daily (AFP photo caption)", Publication_Name="Le Temps",
    Article_Title="En France, la mobilisation des lycéens exigeant des conditions d'apprentissage décentes prend de l'ampleur",
    Author=None, Publication_Date="2026-09-30", Update_Date=None,
    URL="https://www.letemps.ch/articles/en-france-la-mobilisation-des-lyceens-exigeant-des-conditions-d-apprentissage-decentes-prend-de-l-ampleur",
    Original_Source_ID=None, Agency_Dispatch="AFP photo (Thomas Samson)", Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(27, Source_Type="National weekly", Publication_Name="Politis",
    Article_Title="Lycéen·nes : « Nous continuerons jusqu'à ce que nos revendications soient entendues »",
    Author="Elina Doumbia (student, carte blanche)", Publication_Date="2026-09-29", Update_Date=None,
    URL="https://www.politis.fr/articles/2026/09/carte-blanche-lyceens-nous-continuerons-jusqua-ce-nos-revendications-soient-entendues/",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Val-de-Marne",
    Access_Status="Search snippet only", Notes="Participant account.")
src(28, Source_Type="Education media", Publication_Name="L'Etudiant (EducPros)",
    Article_Title="ÉDITO. Que nous dit l'onde de choc de la mobilisation lycéenne ?", Author=None,
    Publication_Date=None, Update_Date=None,
    URL="https://www.letudiant.fr/educpros/actualite/edito-que-nous-dit-l-onde-de-choc-de-la-mobilisation-lyceenne.html",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="National",
    Access_Status="Search snippet only", Notes=None)
src(29, Source_Type="Public radio", Publication_Name="franceinfo",
    Article_Title="À la genèse du mouvement lycéen, un établissement du Val-de-Marne, où le calme est revenu depuis",
    Author=None, Publication_Date=None, Update_Date=None,
    URL="https://www.franceinfo.fr/replay-radio/le-tour-de-la-question/a-la-genese-du-mouvement-lyceen-un-etablissement-du-val-de-marne-ou-le-calme-est-revenu-depuis_8222884.html",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Val-de-Marne",
    Access_Status="Search snippet only; page refused automated access", Notes="Probably 5 Oct 2026.")
src(30, Source_Type="Press aggregator mirroring local media", Publication_Name="titrespresse.com (actu.fr)",
    Article_Title="Blocage des lycées : violences, affrontements, dégradations… plusieurs établissements touchés en Seine-et-Marne",
    Author=None, Publication_Date="2026-09-29", Update_Date=None,
    URL="https://actu.fr/ile-de-france/ozoir-la-ferriere_77350/blocage-des-lycees-violences-affrontements-degradations-plusieurs-etablissements-touches-en-seine-et-marne_64856250.html",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Seine-et-Marne",
    Access_Status="Mirror read (lead paragraph only); actu.fr original blocked",
    Notes="URL slug points to Ozoir-la-Ferrière; body names no lycée. Mirror URL: https://www.titrespresse.com/23239512603/seine-marne-blocage")
src(31, Source_Type="Activist publication", Publication_Name="Le Bonbon",
    Article_Title="Blocage des lycées : la colère toujours plus vive, quelle est la suite du mouvement ?",
    Author="Lucie Guerra", Publication_Date="2026-10-02", Update_Date=None,
    URL="https://lebonbon.fr/paris/news/blocage-lycees-colere-toujours-plus-vive-quelle-est-suite-mouvement/",
    Original_Source_ID=None, Agency_Dispatch=None, Geographical_Coverage="Paris region",
    Access_Status="Search snippet only", Notes="City lifestyle media; used only for the start-date comparison.")
for k in S:
    S[k].setdefault("Notes", None)

# ---------------------------------------------------------------------------
# Movements, clusters
# ---------------------------------------------------------------------------
MOVEMENTS = [
    dict(Movement_ID="MOV_00001", Movement_Name="Mouvement lycéen 2026 (blocus des lycées)",
         Start_Date="2026-09-17", End_Date=None, Geographical_Scope="National, metropolitan France",
         Main_Demands="Staffing (unreplaced teachers, missing posts), class sizes, timetables, building conditions",
         Movement_Description="Lycée mobilization that sources trace to lycée Saint-Exupéry, Créteil, and that became national from 28-29 Sept 2026.",
         Relationship_to_Student_Mobilization="Core movement",
         Verification_Status="Independently corroborated",
         Notes="Start date disputed in sources (17, 18 or 21 Sept); the pilot shows these dates refer to different actions."),
    dict(Movement_ID="MOV_00002", Movement_Name="Journée de grève et de mobilisation de la fonction publique, 29 septembre 2026",
         Start_Date="2026-09-29", End_Date="2026-09-29", Geographical_Scope="National",
         Main_Demands="Public-sector resources and pay", Movement_Description="Public-sector strike day chosen by the USL as the date for nationwide lycée blockades.",
         Relationship_to_Student_Mobilization="Category D context: date anchor for USL call",
         Verification_Status="Independently corroborated", Notes=None),
]

CLUSTERS = [
    (1, "Créteil: lycée Saint-Exupéry (origin)", "Créteil", "2026-09-17", None),
    (2, "Saint-Ouen-sur-Seine: lycée Auguste-Blanqui", "Saint-Ouen-sur-Seine", "2026-09-24", "2026-09-24"),
    (3, "Le Blanc-Mesnil: lycée Jean-Moulin", "Le Blanc-Mesnil", "2026-09-25", "2026-09-25"),
    (4, "Limeil-Brévannes: lycée Guillaume-Budé", "Limeil-Brévannes", "2026-09-21", "2026-09-30"),
    (5, "Saint-Denis: lycée Paul-Éluard", "Saint-Denis", "2026-09-28", "2026-09-30"),
    (6, "Sevran: lycée Blaise-Cendrars", "Sevran", "2026-09-28", "2026-09-29"),
]

# ---------------------------------------------------------------------------
# Events (Table 3)
# ---------------------------------------------------------------------------
EVENTS = []
def ev(n, **kw):
    base = dict(Event_ID=eid(n), Parent_Event_ID=None, Start_Time=None, End_Time=None,
                Address=None, Latitude=None, Longitude=None, Geolocation_Precision="institution",
                Geolocation_Source="Institutions table (Annuaire de l'éducation)", Event_Status="Completed", Notes=None)
    base.update(kw)
    EVENTS.append(base)

ev(1, Start_Date="2026-09-17", End_Date="2026-09-17", Date_Precision="day",
   Municipality_ID=MUN["Créteil"], Location_Name="Lycée Saint-Exupéry", Primary_Event_Type="TST",
   Student_Relationship_Category="B", Immediate_Trigger="Missing teaching and administrative posts at the start of the school year",
   Event_Summary="Part of the teaching staff of lycée Saint-Exupéry went on strike over missing staff. Several later accounts date the start of the student movement to this day.",
   Verification_Status="Reported by one identifiable source",
   Notes="Staff strike coded B because two sources (Politis, Esprit) place student mobilization on the same day. Proposed new type code TST.")
ev(2, Start_Date="2026-09-18", End_Date="2026-09-18", Date_Precision="day",
   Municipality_ID=MUN["Créteil"], Location_Name="Lycée Saint-Exupéry", Primary_Event_Type="STR",
   Student_Relationship_Category="A", Immediate_Trigger="Solidarity with striking teachers; demand for new posts",
   Event_Summary="Students of lycée Saint-Exupéry went on strike in solidarity with their teachers to demand new posts.",
   Verification_Status="Reported by one identifiable source",
   Notes="Two further sources date the movement's start to 18 Sept without describing the action.")
ev(3, Start_Date="2026-09-21", End_Date=None, Date_Precision="day",
   Municipality_ID=MUN["Créteil"], Location_Name="Lycée Saint-Exupéry", Primary_Event_Type="SBL",
   Student_Relationship_Category="B", Immediate_Trigger="Unfilled posts; cancelled classes",
   Event_Summary="First reported blockade of lycée Saint-Exupéry; one account describes pupils, parents and teachers gathered at the gates. Classes later resumed after demands were reportedly met.",
   Verification_Status="Independently corroborated",
   Notes="End date not reported. franceinfo snippet says pupils obtained satisfaction about ten days after mid-September and resumed classes.")
ev(4, Start_Date="2026-09-24", End_Date="2026-09-24", Date_Precision="day", Start_Time="morning",
   Municipality_ID=MUN["Saint-Ouen-sur-Seine"], Location_Name="Lycée Auguste-Blanqui", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger="Overcrowded classes and timetables (students' account)",
   Event_Summary="Morning blockade of lycée Auguste-Blanqui, confirmed by the rectorat, followed by damage, mortar fireworks and fire traces; a student described a peaceful start that went too far.",
   Verification_Status="Directly documented by one identifiable source",
   Notes="Saint-Ouen-sur-Seine (93), not Saint-Ouen-l'Aumône (95): homonym trap. 'Jeudi' in an article of Friday 25 Sept resolved to 24 Sept.")
ev(5, Start_Date="2026-09-25", End_Date="2026-09-25", Date_Precision="day", Start_Time="07:00",
   Municipality_ID=MUN["Le Blanc-Mesnil"], Location_Name="Lycée Jean-Moulin", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger="Staff shortages; overloaded timetables; dirty toilets",
   Event_Summary="A crowd of students gathered from 7 am outside lycée Jean-Moulin as part of the blockade wave reported by AFP.",
   Verification_Status="Reported by one identifiable source",
   Notes="Action form inferred from dispatch context (blockades); the student account mentions only a crowd at the gate.")
ev(6, Start_Date="2026-09-21", End_Date="2026-09-25", Date_Precision="week",
   Municipality_ID=MUN["Limeil-Brévannes"], Location_Name="Lycée Guillaume-Budé", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger="Class overload, heat, Parcoursup pressure (student's account)",
   Event_Summary="A student of lycée Guillaume-Budé told AFP that the mobilization had been peaceful and that several people were arrested for mortar fire.",
   Verification_Status="Reported by one identifiable source",
   Notes="Date known only as on or before 25 Sept; the student's account does not name the day.")
ev(7, Start_Date="2026-09-30", End_Date="2026-09-30", Date_Precision="day",
   Municipality_ID=MUN["Limeil-Brévannes"], Location_Name="Lycée Guillaume-Budé", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger=None,
   Event_Summary="AFP observed the blockade continuing at lycée Guillaume-Budé, although classes were held and some students could enter.",
   Verification_Status="Directly documented by one identifiable source", Notes=None)
ev(8, Start_Date="2026-09-28", End_Date="2026-09-28", Date_Precision="day",
   Municipality_ID=MUN["Saint-Denis"], Location_Name="Lycée Paul-Éluard", Primary_Event_Type="RAL",
   Student_Relationship_Category="A", Immediate_Trigger=None,
   Event_Summary="Several hundred students gathered outside lycée Paul-Éluard, where the ground was strewn with burnt bins; the mayor of Saint-Denis came to the site.",
   Verification_Status="Directly documented by one identifiable source",
   Notes="Coded RAL; a later AFP line calls the school 'fortement perturbé' that day. Euronews account appears AFP-derived, so not counted as independent.")
ev(9, Start_Date="2026-09-29", End_Date="2026-09-29", Date_Precision="day", Start_Time="morning",
   Municipality_ID=MUN["Saint-Denis"], Location_Name="Lycée Paul-Éluard", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger="Public-sector strike day; USL call to block lycées",
   Event_Summary="Several hundred students gathered at lycée Paul-Éluard. An arrest for earlier acts set off a crowd surge; police struck students and an AFP journalist with shields; the school gates gave way.",
   Verification_Status="Independently corroborated", Notes="See Event_Sequences for the reported order of actions.")
ev(10, Start_Date="2026-09-30", End_Date="2026-09-30", Date_Precision="day",
   Municipality_ID=MUN["Saint-Denis"], Location_Name="Lycée Paul-Éluard", Primary_Event_Type="SBL",
   Student_Relationship_Category="A", Immediate_Trigger=None,
   Event_Summary="The blockade of lycée Paul-Éluard continued, although classes were officially maintained and students could enter.",
   Verification_Status="Independently corroborated", Notes="AFP text and a Reuters photo caption.")
ev(11, Start_Date="2026-09-30", End_Date="2026-09-30", Date_Precision="day",
   Municipality_ID=MUN["Saint-Denis"], Location_Name="Saint-Denis (street)", Primary_Event_Type="DEM",
   Student_Relationship_Category="A", Immediate_Trigger=None,
   Geolocation_Precision="municipality", Geolocation_Source="Locations table",
   Event_Summary="Students marched in Saint-Denis to demand substitute teachers, more resources and decent learning conditions (AFP photo caption).",
   Verification_Status="Reported by one identifiable source", Notes="Route and size not reported.")
ev(12, Start_Date="2026-09-28", End_Date="2026-09-29", Date_Precision="day (disputed)",
   Municipality_ID=MUN["Sevran"], Location_Name="Lycée Blaise-Cendrars", Primary_Event_Type="SBL",
   Student_Relationship_Category="B", Immediate_Trigger=None,
   Event_Summary="Blockade of lycée Blaise-Cendrars with a human chain of parents and staff between students and police, per one account; police used an LBD, and reportedly tear gas and mounted officers. Teachers issued a communiqué on police violence on 30 Sept.",
   Verification_Status="Disputed",
   Notes="Sources disagree on the day (28 Sept, 'mardi' 29 Sept, or 1 Oct) and on who was hit by the LBD. The 1 Oct date conflicts with the IGPN referral announced on 30 Sept. Category B because parents and staff took part.")

# Supplementary register: announced or unverified actions (protocol 3.1)
ANNOUNCED = [
    dict(Announced_ID="ANN_CRE_00001", Announced_Date="2026-09-25", Planned_Date="2026-09-25",
         Municipality_ID=MUN["Champigny-sur-Marne"], Institution_ID=INS["louise_michel_champigny"],
         Planned_Action="Class boycott", Announcing_Actor="Students",
         Content="Students planned to skip class on Friday to protest the closure of terminale classes.",
         Occurrence_Status="Not verified", Source_ID=sid(1),
         Notes="Number of closed terminale classes differs: two (Citoyens.com) or one (student in Politis, 29 Sept)."),
    dict(Announced_ID="ANN_CRE_00002", Announced_Date="2026-09-21/25", Planned_Date=None,
         Municipality_ID=MUN["Villeneuve-Saint-Georges"], Institution_ID=INS["arago_vsg"],
         Planned_Action="Blockade and bin burning", Announcing_Actor="Unidentified (leaflet)",
         Content="A leaflet called for a blockade of lycée Arago and for bins to be burnt outside it; the municipality then banned leafleting in the town for one year.",
         Occurrence_Status="Not verified", Source_ID=sid(1),
         Notes="Municipal order recorded in Consequence_Observations; the order is contested according to the source."),
]

# ---------------------------------------------------------------------------
# Linking tables
# ---------------------------------------------------------------------------
CLUSTER_EVENTS = [(1, 1), (1, 2), (1, 3), (2, 4), (3, 5), (4, 6), (4, 7), (5, 8), (5, 9), (5, 10), (5, 11), (6, 12)]
EVENT_INSTITUTIONS = [
    (1, "saint_exupery_creteil", "Site of action"), (2, "saint_exupery_creteil", "Site of action"),
    (3, "saint_exupery_creteil", "Site of action"), (4, "blanqui_saint_ouen", "Site of action"),
    (5, "jean_moulin_blanc_mesnil", "Site of action"), (6, "bude_limeil", "Site of action"),
    (7, "bude_limeil", "Site of action"), (8, "paul_eluard_saint_denis", "Site of action"),
    (9, "paul_eluard_saint_denis", "Site of action"), (10, "paul_eluard_saint_denis", "Site of action"),
    (11, "paul_eluard_saint_denis", "Participants' institution (inferred from same-day blockade; to verify)"),
    (12, "cendrars_sevran", "Site of action"),
]
EVENT_TYPES = [(1, "TST", 1), (1, "STR", 2), (2, "STR", 1), (3, "SBL", 1), (3, "RAL", 2), (4, "SBL", 1),
               (5, "SBL", 1), (6, "SBL", 1), (7, "SBL", 1), (8, "RAL", 1), (8, "SBL", 2), (9, "SBL", 1),
               (9, "RAL", 2), (10, "SBL", 1), (11, "DEM", 1), (12, "SBL", 1)]

ORGS = [
    ("ORG_00001", "Union syndicale lycéenne", "USL", "High school student union", "National", None),
    ("ORG_00002", "La France insoumise", "LFI", "Political party", "National", None),
    ("ORG_00003", "SNES-FSU, section académique de Créteil", "SNES-FSU Créteil", "Teachers' union", "Academy", None),
    ("ORG_00004", "Rectorat de l'académie de Créteil", None, "Educational authority", "Academy", None),
    ("ORG_00005", "Préfecture de police de Paris", "PP", "Police authority", "Paris and petite couronne (75, 92, 93, 94)", None),
    ("ORG_00006", "Ministère de l'Intérieur", None, "Government ministry", "National", None),
    ("ORG_00007", "Ministère de l'Éducation nationale", None, "Government ministry", "National", None),
    ("ORG_00008", "Région Île-de-France", None, "Regional authority (owner of lycée buildings)", "Region", None),
    ("ORG_00009", "Inspection générale de la police nationale", "IGPN", "Police oversight body", "National", None),
    ("ORG_00010", "Ville de Saint-Denis", None, "Municipal authority", "Municipality", None),
    ("ORG_00011", "Ville de Villeneuve-Saint-Georges", None, "Municipal authority", "Municipality", None),
]
EVENT_ORGS = [
    (3, "ORG_00002", "Political support visit (deputy Louis Boyard; date not reported)"),
    (8, "ORG_00010", "Mayor present at site"), (9, "ORG_00010", "Mayor present at site"),
    (9, "ORG_00002", "Political figures commenting (deputy Eric Coquerel quoted)"),
    (9, "ORG_00001", "Calling organisation for 29 Sept blockades"),
    (12, "ORG_00003", "Published staff communiqué on police violence"),
    (12, "ORG_00009", "Investigation opened (Sevran case)"),
    (4, "ORG_00004", "Confirmed the blockade"),
]

DEMANDS = [
    ("DEM_00001", "Staffing", "Teachers", "Replacement of absent teachers", "profs absents non remplacés"),
    ("DEM_00002", "Staffing", "Posts", "Creation of missing teaching and administrative posts", "postes manquants"),
    ("DEM_00003", "Conditions of study", "Class size", "Smaller classes", "surcharge des classes"),
    ("DEM_00004", "Conditions of study", "Timetables", "Lighter timetables", "emplois du temps trop surchargés"),
    ("DEM_00005", "Educational provision", "Class closures", "Reopening of closed terminale classes", "fermeture de deux classes de terminale"),
    ("DEM_00006", "Staffing", "Support staff", "More education assistants, nurses, social workers, management", "manque d'assistants d'éducation, d'infirmières"),
    ("DEM_00007", "Buildings", "Sanitary and thermal conditions", "Clean toilets, bearable temperatures", "toilettes sales"),
    ("DEM_00008", "Orientation", "Parcoursup", "Less Parcoursup pressure", "la pression de Parcoursup"),
    ("DEM_00009", "Resources", "General", "More resources for schools", "manque de moyens"),
]
EVENT_DEMANDS = [(1, "DEM_00002", 1), (2, "DEM_00002", 1), (3, "DEM_00002", 1), (3, "DEM_00001", 2),
                 (4, "DEM_00003", 1), (4, "DEM_00004", 2), (5, "DEM_00006", 1), (5, "DEM_00004", 2),
                 (5, "DEM_00007", 3), (6, "DEM_00003", 1), (6, "DEM_00008", 2), (11, "DEM_00001", 1),
                 (11, "DEM_00009", 2)]

# ---------------------------------------------------------------------------
# Participation estimates (Table 8)
# ---------------------------------------------------------------------------
PARTICIPATION = [
    (4, "Other participants", None, None, None, "approximate", "une quinzaine", "Student (Lokman, 16) via Citoyens.com", 1, "Outside youths, per the student."),
    (5, "High school students", None, None, None, "qualitative", "une foule d'élèves", "Student (Shaïna) via AFP", 8, None),
    (8, "High school students", None, None, None, "qualitative", "plusieurs centaines d'élèves", "Journalists (AFP)", 10, None),
    (9, "High school students", None, None, None, "qualitative", "plusieurs centaines d'élèves", "Journalists (AFP)", 12, None),
]

# ---------------------------------------------------------------------------
# Incidents (Table 9) and police interventions (Table 10)
# ---------------------------------------------------------------------------
INCIDENTS = [
    (1, 4, "2026-09-24", "morning", "Lycée Auguste-Blanqui", "Material damage", "Damage to educational premises",
     "Damage and vandalism during the blockade.", "Unidentified individuals", "Educational institution",
     "Alleged by a student and the rectorat (outside youths)", "Not disputed in consulted sources", "Reported by one identifiable source"),
    (2, 4, "2026-09-24", "morning", "Lycée Auguste-Blanqui", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)",
     "Mortar fireworks fired.", "Unknown", "Unknown", "Not established", "Not disputed", "Reported by one identifiable source"),
    (3, 4, "2026-09-24", "morning", "Lycée Auguste-Blanqui", "Material damage", "Fire (object not specified)",
     "Fire traces on the ground; an overturned bin and trolley.", "Unknown", "Public property", "Not established", "Not disputed", "Reported by one identifiable source"),
    (4, 6, None, None, "Lycée Guillaume-Budé", "Physical violence and confrontations", "Throwing of projectiles (mortar fireworks)",
     "Mortar fire given as the reason for several arrests.", "Unknown", "Unknown", "Not established; arrests imply police attribution", "Not disputed", "Reported by one identifiable source"),
    (5, 8, "2026-09-28", None, "Lycée Paul-Éluard", "Material damage", "Fire affecting refuse containers",
     "Ground outside the school strewn with burnt bins.", "Unknown", "Public property", "Not established", "Not disputed", "Directly documented by one identifiable source"),
    (6, 9, "2026-09-29", None, "Lycée Paul-Éluard", "Material damage", "Damage to educational premises (gates)",
     "The school gates gave way.", "Unknown", "Educational institution", "Not established", "Not disputed", "Reported by one identifiable source"),
    (7, 9, "2026-09-29", "morning", "Lycée Paul-Éluard", "Physical violence and confrontations", "Use of physical force (shields)",
     "Police struck students and an AFP journalist with shields after a crowd surge.", "Police", "High school students; journalist",
     "Reported by AFP", "Not disputed in consulted sources", "Directly documented by one identifiable source"),
    (8, 9, "2026-09-29", None, "Lycée Paul-Éluard", "Physical violence and confrontations", "Assault and insults against journalists",
     "BFMTV journalists 'molestés et insultés'; BFMTV filed a complaint.", "Unknown", "Third parties (journalists)",
     "Initiator not named in consulted text", "Not disputed", "Reported by one identifiable source"),
    (9, 12, None, None, "Lycée Blaise-Cendrars", "Police interventions", "Reported use of LBD causing injury",
     "One person hit in the legs by an LBD round.", "Police", "Disputed: parent representative or student",
     "Reported by media and activist sources; IGPN referral", "Disputed (victim identity and date)", "Disputed"),
]
INTERVENTIONS = [
    (1, 4, "2026-09-24", None, "Police", "Post-incident investigation", None, "Damage during blockade",
     "Forensic police collected evidence on site.", None, None, "Reported by Citoyens.com", "Reported by one identifiable source"),
    (2, 6, None, None, "Police", "Arrests and detentions", "Mortar fire", None,
     "Several arrests for mortar fire.", None, None, "Student testimony via AFP", "Reported by one identifiable source"),
    (3, 9, "2026-09-29", "morning", "Police", "Arrests and detentions", "Acts committed on an earlier day (per neighbourhood commissioner, as relayed by a deputy)",
     "Gathering of several hundred students described as calm", "One arrest in front of the school.", "Crowd surge",
     "Police used shields on students and an AFP journalist", "Eric Coquerel (LFI) citing the neighbourhood commissioner, via AFP", "Reported by one identifiable source"),
    (4, 9, "2026-09-29", None, "Police (CRS)", "Police deployment", None, "Blockade",
     "CRS riot police stood guard at the school entrance.", None, None, "Reuters photo caption", "Directly documented by one identifiable source"),
    (5, 12, None, None, "Police", "Reported use of LBD", None, "Blockade; human chain of parents and staff (per one source)",
     "LBD round fired; one person hit in the legs.", None, "IGPN referral", "Media and activist sources disagree", "Disputed"),
    (6, 12, None, None, "Police", "Reported use of tear gas; mounted police", None, None,
     "Police intervened on horseback and gassed students (parliamentary bill text).", None, None, "Single advocacy source; date ambiguous", "Unverified"),
    (7, 12, None, None, "Police", "Arrests and detentions", None, None,
     "A teacher was detained and later denounced the police deployment on leaving the station.", None, None, "Single activist source", "Unverified"),
]

CONSEQUENCES = [
    # (n, event, incident, category, population, exact, min, max, original, unit, severity, authority, source, status, notes)
    (1, 9, 6, "Reported financial cost", "Région Île-de-France", None, None, None, "environ 100.000 euros", "EUR", None,
     "Région Île-de-France (Valérie Pécresse)", 13, "Reported by one identifiable source", "Bill announced to the mayor; scope of damage not itemised."),
    (2, 12, 9, "Injury", "Parent representative", 1, None, None, "une représentante des parents d'élèves reçoit une balle de LBD", "persons", "Legs",
     "Contre Attaque", 19, "Disputed", "Dated 28 Sept by this source."),
    (3, 12, 9, "Injury", "High school students", 1, None, None, "un élève ... a reçu un tir de LBD dans les jambes", "persons", "Legs",
     "ICI Île-de-France", 20, "Disputed", "Dated 'mardi' (29 Sept) by this source; 1 Oct in a later ICI article."),
    (4, 12, 9, "Investigation by police oversight body", None, 1, None, None, "trois enquêtes ... Sevran", "investigations", None,
     "Ministre de l'Intérieur", 16, "Directly documented by one identifiable source", "Announced 30 Sept."),
    (5, 9, 8, "Complaint filed", "Journalists", None, None, None, None, "complaints", None, "BFMTV via AFP", 12,
     "Reported by one identifiable source", "Exact French wording not retrieved; reading tool reported that BFMTV filed a complaint."),
    (6, 6, 4, "Arrests", "Unknown", None, None, None, "plusieurs interpellations", "persons", None, "Student via AFP", 8,
     "Reported by one identifiable source", None),
    (7, 9, None, "Arrests", "Unknown", 1, None, None, "une interpellation", "persons", None, "Eric Coquerel via AFP", 12,
     "Reported by one identifiable source", None),
    (8, 12, None, "Arrests", "Teachers and educational staff", 1, None, None, "le professeur ... à sa sortie du commissariat", "persons", None,
     "Contre Attaque", 19, "Unverified", None),
    (9, 3, None, "Demands met; return to classes", "High school students", None, None, None, "ils obtiennent satisfaction et reprennent les cours", None, None,
     "franceinfo", 29, "Reported by one identifiable source", "Minister later said the staffing problem had been 'réglé' (Maire info)."),
    (10, 10, None, "Classes maintained during blockade", None, None, None, None, "les cours étaient officiellement maintenus", None, None, "AFP", 15,
     "Directly documented by one identifiable source", None),
    (11, 7, None, "Classes maintained during blockade", None, None, None, None, "des cours ont été maintenus", None, None, "AFP", 15,
     "Directly documented by one identifiable source", None),
    (12, None, None, "Municipal restriction", None, None, None, None, None, None, None,
     "Ville de Villeneuve-Saint-Georges", 1, "Reported by one identifiable source", "Linked to ANN_CRE_00002 (no event). One-year ban on leafleting in the town; exact wording not retrieved."),
]

# ---------------------------------------------------------------------------
# Event sequences (Table 12) for the Paul-Éluard and Blanqui cases
# ---------------------------------------------------------------------------
SEQUENCES = [
    # (event, incident, intervention, order, time, precision, actor, action, description, affected, response, consequence, status)
    (9, None, None, 1, "morning", "relative", "High school students", "Gathering", "Several hundred students gather outside the school.", None, None, None, "Independently corroborated"),
    (9, None, 4, 2, None, "unknown", "Police (CRS)", "Deployment", "CRS stand guard at the entrance.", "High school students", None, None, "Directly documented by one identifiable source"),
    (9, None, 3, 3, None, "relative", "Police", "Arrest", "Arrest of one person for acts of an earlier day.", "Unknown", "Crowd surge", None, "Reported by one identifiable source"),
    (9, None, None, 4, None, "relative", "High school students", "Crowd surge", "The crowd surges after the arrest.", "Police", None, None, "Reported by one identifiable source"),
    (9, 7, None, 5, None, "relative", "Police", "Use of force (shields)", "Police strike students and an AFP journalist with shields.", "High school students; journalist", None, None, "Directly documented by one identifiable source"),
    (9, 6, None, 6, None, "unknown", "Unknown", "Damage", "School gates give way (position in sequence unknown).", "Educational institution", None, None, "Reported by one identifiable source"),
    (4, None, None, 1, "morning", "relative", "High school students", "Blockade", "Blockade begins peacefully (student account).", None, None, None, "Reported by one identifiable source"),
    (4, 1, None, 2, None, "relative", "Unidentified individuals", "Damage, mortars, fire", "About fifteen outside youths join; damage and mortar fire follow (student account).", "Educational institution", None, None, "Reported by one identifiable source"),
    (4, None, 1, 3, None, "relative", "Police", "Evidence collection", "Forensic police collect evidence.", None, None, None, "Reported by one identifiable source"),
]

# ---------------------------------------------------------------------------
# Event relationships (Table 13)
# ---------------------------------------------------------------------------
RELATIONSHIPS = [
    (1, 2, "Solidarity", "Students strike in solidarity with striking teachers", "E2",
     "Maire info: students struck 'en solidarité avec leurs enseignants'", None, None),
    (2, 3, "Continuation", "Same school, same grievance, escalation from strike to blockade", "E1", "Dates and institution only", None, None),
    (8, 9, "Continuation", "Repeated daily blockade at the same school", "E2", "AFP: school 'déjà fortement perturbé la veille'", None, "Daily re-blocking or continuous action not distinguished"),
    (9, 10, "Continuation", "Repeated daily blockade", "E2", "AFP: 'le blocage continuait'", None, None),
    (6, 7, "Continuation", "Repeated blockade", "E2", "AFP: 'le blocage se poursuivait'", None, "Days between 25 and 30 Sept not documented"),
    (10, 11, "Common mobilization", "Same-day blockade and march in the same town", "E1", "Same date and town", None, "Participants of the march not identified"),
]
for later in (4, 5, 6, 8, 12):
    RELATIONSHIPS.append((3, later, "Geographical diffusion", "Spread from Saint-Exupéry through social media, as asserted at movement level",
                          "E1", "Movement-level assertions only (rectorat: 'effet d'entraînement sur les réseaux sociaux'; USL: 'ça s'est élargi très vite')",
                          None, "Common cause: shared staffing grievances across the academy; national calls from 26 Sept"))

# ---------------------------------------------------------------------------
# Proposed new tables, tested in the pilot
# ---------------------------------------------------------------------------
AGGREGATES = [
    # (n, start, end, scope_type, scope_name, measure, value, min, max, original, authority, source, notes)
    (1, "2026-09-21", "2026-09-25", "Academy (93 and 94)", "Créteil", "Lycées with blockade actions", None, None, None, "une dizaine de lycées", "Rectorat de Créteil", 1, "Since start of week"),
    (2, "2026-09-25", "2026-09-25", "Academy", "Créteil", "Lycées newly blockaded that day", None, None, None, "une grosse dizaine", "Rectorat de Créteil", 8, None),
    (3, "2026-09-25", "2026-09-25", "Police zone (75, 92, 93, 94)", "Agglomération parisienne", "Arrests", 31, None, None, "31 interpellations", "Préfecture de police", 8, "Bilan at 17:00"),
    (4, "2026-09-28", "2026-09-28", "Police zone (75, 92, 93, 94)", "Agglomération parisienne", "Lycées temporarily blocked", 28, None, None, "28 lycées", "Préfecture de police", 10, None),
    (5, "2026-09-28", "2026-09-28", "Police zone (75, 92, 93, 94)", "Agglomération parisienne", "Police officers injured", 9, None, None, "Neuf policiers", "Préfecture de police (as reported by AFP)", 10, "Same paragraph also reports one principal and one female student injured; locations not given"),
    (6, "2026-09-28", "2026-09-28", "Academy", "Créteil", "Trend statement", None, None, None, "la mobilisation semble s'intensifier", "Académie de Créteil", 11, "Notably 94 and 93, also 77"),
    (7, "2026-09-28", "2026-09-28", "National", "France", "Arrests", 164, None, None, "164 interpellations", "Ministère de l'Intérieur", 18, None),
    (8, "2026-09-28", "2026-09-28", "National", "France", "Establishments affected", 180, None, None, "180 établissements", "Ministère de l'Intérieur", 18, None),
    (9, "2026-09-28", "2026-09-28", "National", "France", "Persons injured: police and gendarmes", 12, None, None, "12 membres des forces de l'ordre", "Ministère de l'Intérieur", 10, None),
    (10, "2026-09-28", "2026-09-28", "National", "France", "Persons injured: teaching staff", 8, None, None, "8 personnels enseignants (dont 3 chefs d'établissement)", "Ministère de l'Intérieur", 10, None),
    (11, "2026-09-28", "2026-09-28", "National", "France", "Persons injured: high school students", None, None, None, "une douzaine de lycéens", "Ministère de l'Intérieur", 10, None),
    (12, "2026-09-29", "2026-09-29", "Police zone (75, 92, 93, 94)", "Agglomération parisienne", "Actions", 58, None, None, "58 actions", "Préfecture de police", 12, "Few blockades"),
    (13, "2026-09-29", "2026-09-29", "Police zone (75, 92, 93, 94)", "Agglomération parisienne", "Arrests", 70, None, None, "70 interpellations", "Préfecture de police", 12, None),
    (14, "2026-09-29", "2026-09-29", "Region", "Île-de-France", "Establishments disrupted", 75, None, None, "75 établissements", "Région Île-de-France", 12, "20 with clashes, violence or damage; 20 injured"),
    (15, "2026-09-29", "2026-09-29", "National", "France", "Arrests", 440, None, None, "440 interpellations", "Ministère de l'Intérieur", 12, "Two-thirds placed in police custody"),
    (16, "2026-09-29", "2026-09-29", "National", "France", "Establishments affected", 416, None, None, "416", "Ministère de l'Éducation nationale", 12, "338 still affected, 45 blocked, 31 injured"),
    (17, "2026-09-29", "2026-09-29", "National", "France", "Establishments blocked", 400, None, None, "400 établissements bloqués", "Union syndicale lycéenne", 13, "Claim; definitional difference with ministry figure"),
    (18, "2026-09-29", "2026-09-29", "Department", "Seine-et-Marne", "Qualitative", None, None, None, "a dégénéré devant plusieurs lycées", "Journalists (actu.fr)", 30, "Clashes with police; no lycée named in text read"),
    (19, "2026-09-30", "2026-09-30", "National", "France", "Arrests", 625, None, None, "625 interpellations", "Ministère de l'Intérieur", 16, None),
    (20, "2026-09-30", "2026-09-30", "National", "France", "Persons injured: police and gendarmes", 83, None, None, "83", "Ministère de l'Intérieur", 16, None),
    (21, "2026-09-17", "2026-09-30", "National", "France", "Persons injured: students and staff (cumulative)", 119, None, None, "119 élèves et personnels", "Ministère de l'Éducation nationale", 16, "Of whom 34 staff"),
    (22, "2026-09-30", "2026-09-30", "Region", "Île-de-France", "Lycées disrupted", 75, None, None, "75 lycées perturbés", "Région Île-de-France", 16, "36 with violence, clashes or damage"),
    (23, "2026-09-01", "2026-09-25", "Region", "Île-de-France", "Interventions of regional security brigades", 120, None, None, "120 fois", "Région Île-de-France", 1, "71 in same period of previous year"),
    (24, "2026-09-17", "2026-09-29", "Region", "Île-de-France", "Material damage cost (cumulative)", None, None, 1000000, "près d'un million d'euros", "Région Île-de-France", 12, None),
]

RECONSTRUCTED = {3, 12, 13, 14, 15, 16, 24}

CALLS = [
    ("CAL_CRE_00001", "2026-09-25", "ORG_00002", "Louis Boyard (LFI deputy, Val-de-Marne)", "Social media (X)", None, "Calls for the lycée movement to spread", "Le mouvement lycéen doit s'étendre", 8),
    ("CAL_CRE_00002", "2026-09-26", "ORG_00001", "Union syndicale lycéenne", "Communiqué", "2026-09-29", "Calls for lycée blockades on Tuesday 29 Sept", "nous appelons au blocage des lycées ce mardi 29 septembre", 18),
    ("CAL_CRE_00003", "2026-09-28", "ORG_00002", "Jean-Luc Mélenchon", "Public statement", None, "Asks LFI members to place themselves between students and police", "s'interposer", 17),
    ("CAL_CRE_00004", "2026-09-29", "ORG_00001", "Union syndicale lycéenne", "Public statement", "2026-10-01", "Calls for blockades to continue on Thursday", None, 12),
]

RESPONSES = [
    ("RSP_CRE_00001", "2026-09-25", "ORG_00004", "Rectorat de Créteil", None, "Describes a pupils' movement, not a political one, spread by social media", "il ne s'agit pas d'un mouvement politique, mais d'un mouvement d'élèves", 1),
    ("RSP_CRE_00002", "2026-09-28", "ORG_00010", "Mairie de Saint-Denis", eid(8), "Calls the students' demands legitimate", "légitimes", 10),
    ("RSP_CRE_00003", "2026-09-29", "ORG_00010", "Bally Bagayoko, mayor of Saint-Denis", eid(9), "Says violence can at some point be legitimate, while better avoided", "peut être légitime", 12),
    ("RSP_CRE_00004", "2026-09-29", "ORG_00008", "Valérie Pécresse, Région Île-de-France", eid(9), "Accuses the mayor of encouraging rioters; will bill him about 100,000 euros", "encouragé les casseurs", 13),
    ("RSP_CRE_00005", "2026-09-30", "ORG_00003", "Teachers of lycée Blaise-Cendrars (via SNES-FSU Créteil)", eid(12), "Communiqué on police violence", None, 22),
    ("RSP_CRE_00006", "2026-09-28", "ORG_00007", "Édouard Geffray, minister of education", None, "Asks rectors to convene lycée life councils by end of week", None, 10),
]

# ---------------------------------------------------------------------------
# Evidence (Table 15): supporting quotations, original language
# ---------------------------------------------------------------------------
EVIDENCE = []
def evd(source, rtype, rid, field, value, quote, ctype="Reported fact", direct="Secondary report", status="Reported", contra=False, notes=None, lang="fr"):
    EVIDENCE.append(dict(Evidence_ID=f"EVD_{BATCH}_{len(EVIDENCE)+1:05d}", Source_ID=sid(source), Record_Type=rtype,
                         Record_ID=rid, Field_Name=field, Reported_Value=value, Supporting_Quotation=quote,
                         Original_Language=lang,
                         Claim_Type=ctype, Evidence_Directness=direct, Verification_Status=status,
                         Contradiction_Flag=contra, Notes=notes))

evd(2, "Event", eid(1), "Start_Date", "2026-09-17", "jeudi 17 septembre 2026", direct="Search snippet")
evd(2, "Event", eid(1), "Primary_Event_Type", "TST", "une partie des professeurs du lycée Saint-Exupéry s'est mise en grève", direct="Search snippet")
evd(4, "Event", eid(1), "Student_Relationship_Category", "B", "les élèves d'un lycée de Créteil ... ont lancé le mouvement le 17 septembre", direct="Search snippet", contra=True,
    notes="Attributes the 17 Sept start to students, not teachers.")
evd(3, "Event", eid(1), "Start_Date", "2026-09-17", "lycée Saint-Exupéry de Créteil mobilisé le 17 septembre", direct="Search snippet")
evd(5, "Event", eid(2), "Start_Date", "2026-09-18", "Tout a commencé le vendredi 18 septembre", direct="Search snippet", contra=True,
    notes="Dates the movement's start to 18 Sept.")
evd(5, "Event", eid(2), "Primary_Event_Type", "STR", "se sont mis en grève, en solidarité avec leurs enseignants", direct="Search snippet")
evd(28, "Movement", "MOV_00001", "Start_Date", "2026-09-18", "Depuis le 18 septembre et les premières revendications de lycéens de Créteil", direct="Search snippet", contra=True)
evd(31, "Movement", "MOV_00001", "Start_Date", "2026-09-18", "C'est le 18 septembre 2026, au lycée Saint-Exupéry de Créteil", direct="Search snippet", contra=True)
evd(6, "Event", eid(3), "Start_Date", "2026-09-21", "Tout a commencé le 21 septembre 2026 au lycée Saint-Exupéry", direct="Search snippet", contra=True,
    notes="Dates the movement's start to 21 Sept.")
evd(6, "Event", eid(3), "Event_Summary", "pupils, parents and teachers at gates", "Élèves, parents et professeurs rassemblés devant les grilles", direct="Search snippet")
evd(7, "Event", eid(3), "Primary_Event_Type", "SBL", "La contestation démarre avec le blocage du lycée Saint-Exupéry", direct="Search snippet")
evd(29, "Consequence_Observation", "CON_CRE_00009", "Original_Expression", "Demands met; classes resumed", "Dix jours plus tard, ils obtiennent satisfaction et reprennent les cours", direct="Search snippet")
evd(5, "Consequence_Observation", "CON_CRE_00009", "Notes", "Problem settled per minister", "un véritable problème de ressources humaines", direct="Search snippet")
evd(18, "Event_Organization", eid(3), "Organization_Role", "LFI visit", "Louis Boyard, député LFI du Val-de-Marne, s'y était déplacé", direct="Search snippet")
evd(1, "Event", eid(4), "Start_Date", "2026-09-24", "Il y a eu ce (jeudi) matin un blocus du lycée Auguste Blanqui", ctype="Official statement (rectorat)", direct="Full text")
evd(1, "Participation_Estimate", eid(4), "Original_Expression", "une quinzaine", "une quinzaine", ctype="Participant testimony", direct="Full text")
evd(1, "Event", eid(4), "Event_Summary", "Peaceful start, then excesses", "Au départ, c'était un blocus pacifique, mais c'est allé trop loin", ctype="Participant testimony", direct="Full text")
evd(1, "Incident", iid(1), "Reported_Initiating_Actor_Category", "Unidentified individuals", "des jeunes de l'extérieur qui viennent et qu'on a du mal à identifier", ctype="Official statement (rectorat)", direct="Full text")
evd(1, "Aggregate_Observation", "AGG_CRE_00001", "Original_Expression", "une dizaine de lycées", "dizaine de lycées", ctype="Official statement (rectorat)", direct="Full text")
evd(1, "Event_Relationship", "REL", "Proposed_Mechanism", "Social media", "un effet d'entraînement sur les réseaux sociaux", ctype="Official statement (rectorat)", direct="Full text")
evd(9, "Event", eid(5), "Start_Time", "07:00", "s'être postée dès 7H00 devant son lycée Jean-Moulin au Blanc-Mesnil", ctype="Participant testimony", direct="Search snippet")
evd(9, "Event", eid(6), "Event_Summary", "Arrests for mortar fire", "plusieurs interpellations \"pour des tirs de mortiers\"", ctype="Participant testimony", direct="Search snippet")
evd(9, "Aggregate_Observation", "AGG_CRE_00002", "Original_Expression", "une grosse dizaine", "une \"grosse dizaine\" de lycées", ctype="Official statement (rectorat)", direct="Search snippet")
evd(9, "Movement", "MOV_00001", "Movement_Description", "Origin at Saint-Exupéry", "Ca a commencé au lycée Saint-Exupéry", ctype="Organisation statement (USL)", direct="Search snippet")
evd(15, "Event", eid(7), "Event_Summary", "Blockade continuing, classes held", "le blocage se poursuivait même si des cours ont été maintenus", direct="Search snippet")
evd(10, "Event", eid(8), "Event_Summary", "Burnt bins; several hundred students", "le sol était jonché de poubelles incendiées", direct="Search snippet")
evd(10, "Participation_Estimate", eid(8), "Original_Expression", "plusieurs centaines d'élèves", "plusieurs centaines d'élèves s'étaient réunis devant l'établissement", direct="Search snippet")
evd(14, "Event_Relationship", f"{eid(8)}>{eid(9)}", "Supporting_Evidence", "Disrupted day before", "un établissement déjà fortement perturbé la veille", direct="Search snippet")
evd(14, "Incident", iid(6), "Incident_Description", "Gates gave way", "les grilles de deux lycées ont cédé", direct="Search snippet",
    notes="Speaker ('elle') not identified in snippet.")
evd(13, "Event", eid(9), "Event_Summary", "Arrest for earlier acts", "interpellation pour des faits qui ne se sont pas produits aujourd'hui", ctype="Political actor statement relaying police", direct="Search snippet")
evd(12, "Incident", iid(7), "Incident_Description", "Shields used", "Officers struck pupils and an AFP journalist with shields", ctype="Journalist observation", direct="Full text (tool paraphrase)", lang="en",
    notes="Paraphrase by the reading tool; exact French wording to be checked.")
evd(13, "Public_Response", "RSP_CRE_00003", "Quotation", "Violence can be legitimate", "la violence, à un moment donné, peut être légitime", ctype="Political actor statement", direct="Search snippet")
evd(13, "Consequence_Observation", "CON_CRE_00001", "Original_Expression", "about 100,000 euros", "la facture, d'environ 100.000 euros", ctype="Political actor statement", direct="Search snippet")
evd(24, "Police_Intervention", nid(4), "Intervention_Description", "CRS at entrance", "French CRS riot police stand guard in front of the entrance", ctype="Photo caption", direct="Search snippet", lang="en")
evd(15, "Event", eid(10), "Event_Summary", "Blockade continued; classes maintained", "le blocage continuait au lycée Paul-Eluard, même si les cours étaient officiellement maintenus", direct="Search snippet")
evd(25, "Event", eid(10), "Primary_Event_Type", "SBL", "students block the access to the Lycee Paul Eluard", ctype="Photo caption", direct="Search snippet", lang="en")
evd(26, "Event", eid(11), "Event_Summary", "Students marching in Saint-Denis", "Des élèves manifestent pour réclamer le recrutement de professeurs remplaçants", ctype="Photo caption", direct="Search snippet")
evd(19, "Incident", iid(9), "Affected_Actor_Category", "Parent representative, 28 Sept", "une représentante des parents d'élèves reçoit une balle de LBD", ctype="Activist report", direct="Search snippet", status="Disputed", contra=True)
evd(19, "Event", eid(12), "Event_Summary", "Human chain of parents and staff", "Une chaîne humaine de parents et du personnel éducatif se forme", ctype="Activist report", direct="Search snippet", status="Unverified")
evd(20, "Incident", iid(9), "Affected_Actor_Category", "Student, Tuesday", "a reçu un tir de LBD dans les jambes", direct="Search snippet", status="Disputed", contra=True)
evd(21, "Incident", iid(9), "Incident_Date", "2026-10-01", "À Sevran le jeudi 1er octobre", direct="Search snippet", status="Disputed", contra=True,
    notes="Conflicts with IGPN referral announced 30 Sept.")
evd(16, "Consequence_Observation", "CON_CRE_00004", "Original_Expression", "IGPN referral incl. Sevran", "Sevran (Seine-Saint-Denis), Saint-Ouen-l'Aumône (Val-d'Oise) et", ctype="Official statement (minister)", direct="Full text")
evd(23, "Police_Intervention", nid(6), "Intervention_Description", "Mounted police, tear gas", "la police est intervenue à cheval et a gazé les élèves", ctype="Advocacy text", direct="Search snippet", status="Unverified")
evd(22, "Public_Response", "RSP_CRE_00005", "Response", "Teachers' communiqué on police violence", "Communiqué des enseignant.es du lycée Blaise Cendrars de Sevran", direct="Title only")
evd(11, "Aggregate_Observation", "AGG_CRE_00006", "Original_Expression", "Intensifying", "la mobilisation semble s'intensifier cette semaine", ctype="Official statement (académie)", direct="Search snippet")
evd(17, "Mobilization_Call", "CAL_CRE_00003", "Quotation", "Mélenchon call", "demande aux insoumis de \"s'interposer\"", ctype="Political actor statement", direct="Search snippet (headline)")
evd(18, "Mobilization_Call", "CAL_CRE_00002", "Quotation", "USL call for 29 Sept", "nous appelons au blocage des lycées ce mardi 29 septembre", ctype="Organisation statement (USL)", direct="Search snippet")
evd(8, "Mobilization_Call", "CAL_CRE_00001", "Quotation", "Boyard call", "Le mouvement lycéen doit s'étendre", ctype="Political actor statement", direct="Full text")
evd(1, "Announced_Event", "ANN_CRE_00002", "Content", "Leaflet; municipal ban", "interdiction de tractage", ctype="Reported fact", direct="Full text (tool paraphrase)",
    notes="Wording to check against the article.")
evd(27, "Announced_Event", "ANN_CRE_00001", "Notes", "One terminale class closed", "la fermeture d'une classe de terminale", ctype="Participant testimony", direct="Search snippet", contra=True)
evd(30, "Aggregate_Observation", "AGG_CRE_00018", "Original_Expression", "Several lycées in 77", "a dégénéré devant plusieurs lycées de Seine-et-Marne", direct="Mirror lead paragraph")
evd(12, "Aggregate_Observation", "AGG_CRE_00013", "Value", "70 arrests (PP zone)", "70 arrests, mostly for violence and/or damage", ctype="Official statement (PP)", direct="Full text (tool paraphrase)", lang="en")
evd(16, "Aggregate_Observation", "AGG_CRE_00021", "Value", "119 injured", "c'est 34 personnels qui ont été blessés au total", ctype="Official statement (minister)", direct="Full text")

# ---------------------------------------------------------------------------
# Search log (Table 16) and coverage audit (Table 17)
# ---------------------------------------------------------------------------
SEARCHES = [
    ("mobilisation lycéenne 17 septembre 2026", "National", "17 Sept", "", 18, 12, 0, "Preliminary national chronology (earlier session step)"),
    ("blocus lycées police septembre 2026 vie chère", "National", "Sept-Nov", "", 15, 10, 0, None),
    ("lycée Saint-Exupéry Créteil blocus septembre 2026 professeurs absents", "Créteil", "17-30 Sept", "Saint-Exupéry", 9, 5, 3, "Extended search"),
    ("Seine-Saint-Denis lycées bloqués septembre 2026", "93", "17-30 Sept", "", 19, 9, 2, None),
    ("Val-de-Marne blocus lycée police interpellations septembre 2026", "94", "17-30 Sept", "", 20, 8, 1, None),
    ("Seine-et-Marne blocus lycée Meaux Melun septembre 2026", "77", "17-30 Sept", "", 18, 2, 0, "No 77 lycée named"),
    ("Sevran lycée blocus lycéen blessé IGPN septembre 2026", "93", "28 Sept-1 Oct", "Blaise-Cendrars", 18, 6, 1, None),
    ("lycée Paul-Éluard Saint-Denis blocus interpellation 29 septembre 2026", "93", "28-30 Sept", "Paul-Éluard", 17, 10, 3, None),
    ("Saint-Exupéry Créteil grève élèves 18 septembre 21 septembre blocus rectorat postes", "94", "17-21 Sept", "Saint-Exupéry", 19, 9, 0, "Confirms 2025 false positives (18 Sept 2025 strike, Lyon Saint-Exupéry)"),
    ("actu.fr blocus lycée Seine-et-Marne 29 septembre 2026", "77", "29 Sept", "", 18, 3, 0, "actu.fr original blocked; Ozoir-la-Ferrière slug as lead"),
    ("Sevran lycée blocus lycéen blessé policier septembre 2026 Blaise-Cendrars", "93", "17-30 Sept", "Blaise-Cendrars", 7, 5, 0, "Extended search"),
    ("Mélenchon lycée Créteil 28 septembre 2026 blocus", "94", "28 Sept", "", 15, 4, 0, "Unnamed Créteil lycée visited: lead"),
    ("Montreuil Bobigny Aubervilliers lycée blocus septembre 2026 poubelles police", "93", "Sept", "", 17, 3, 0, "Aubervilliers results dated 1 Oct (outside window)"),
    ("Paris 8 Saint-Denis université blocage étudiants septembre 2026 lycéens", "93", "Sept", "Université Paris 8", 17, 3, 0, "First Paris 8 blockade found: 6 Oct"),
    ("la-marne actu.fr lycée bloqué Chelles Meaux Pontault septembre 2026", "77", "Sept", "", 9, 1, 0, "Extended search; no event"),
    ("lycéenne blessée acide chlorhydrique blocus 28 septembre 2026 lycée", "Île-de-France", "28 Sept", "", 16, 2, 0, "Location of acid incident not found"),
    ("Val-de-Marne lycées bloqués 29 septembre 2026 Vitry Ivry Champigny Créteil", "94", "29 Sept", "", 19, 5, 1, None),
    ("leparisien blocus lycée Seine-et-Marne Torcy Noisiel Lognes septembre 2026", "77", "Sept", "", 18, 0, 0, "No Le Parisien result returned"),
    ("\"Blaise-Cendrars\" Sevran police cheval lycéens gazés", "93", "Sept", "Blaise-Cendrars", 18, 0, 0, "Only pre-2026 results"),
]

COVERAGE = [
    ("Île-de-France", "Val-de-Marne", "Créteil", 7, 14, 6, "Partial",
     "Le Parisien 94 edition and actu.fr not searched or blocked; Créteil lycée visited by Mélenchon (28 Sept) unidentified; days 26-29 Sept at Budé undocumented"),
    ("Île-de-France", "Seine-Saint-Denis", "Créteil", 8, 18, 6, "Partial",
     "Body of Blaise-Cendrars communiqué not read; Saint-Denis march route and size; other 93 lycées implied by rectorat counts not named"),
    ("Île-de-France", "Seine-et-Marne", "Créteil", 4, 1, 0, "Insufficient",
     "Only a department-level statement for 29 Sept; actu.fr blocked; La Marne / Le Pays briard not searched"),
    ("Île-de-France", "Universities in the academy (UPEC, Paris 8, Sorbonne Paris Nord, Gustave Eiffel)", "Créteil", 1, 1, 0, "Insufficient",
     "No university event found in window; Paris 8 first blockade found on 6 Oct; absence not established"),
]

# ---------------------------------------------------------------------------
# Writers
# ---------------------------------------------------------------------------
def write(name, rows, cols):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: ("" if r.get(c) is None else r.get(c)) for c in cols})
    return path


def load_ref(name):
    with open(os.path.join(REF, name), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main():
    os.makedirs(OUT, exist_ok=True)
    ins_ref = {r["Institution_ID"]: r for r in load_ref("Institutions.csv")}
    mun_ref = {r["Municipality_ID"]: r for r in load_ref("Locations.csv")}

    # coordinates from the Institutions table for institution-level events
    ev_ins = {}
    for n, key, role in EVENT_INSTITUTIONS:
        if role == "Site of action":
            ev_ins[eid(n)] = INS[key]
    for e in EVENTS:
        if e["Geolocation_Precision"] == "institution" and e["Event_ID"] in ev_ins:
            r = ins_ref[ev_ins[e["Event_ID"]]]
            e["Latitude"], e["Longitude"], e["Address"] = r["Latitude"], r["Longitude"], r["Address"]

    write("Movements.csv", MOVEMENTS, ["Movement_ID", "Movement_Name", "Start_Date", "End_Date", "Geographical_Scope",
                                       "Main_Demands", "Movement_Description", "Relationship_to_Student_Mobilization",
                                       "Verification_Status", "Notes"])
    write("Event_Clusters.csv", [dict(Cluster_ID=cid(n), Movement_ID="MOV_00001", Cluster_Name=name, Municipality_ID=MUN[m],
                                      Start_Date=s, End_Date=e, Cluster_Description=None,
                                      Verification_Status="Provisionally documented", Notes=None)
                                 for n, name, m, s, e in CLUSTERS],
          ["Cluster_ID", "Movement_ID", "Cluster_Name", "Municipality_ID", "Start_Date", "End_Date",
           "Cluster_Description", "Verification_Status", "Notes"])
    write("Events.csv", EVENTS, ["Event_ID", "Parent_Event_ID", "Start_Date", "End_Date", "Start_Time", "End_Time",
                                 "Date_Precision", "Event_Status", "Municipality_ID", "Location_Name", "Address",
                                 "Latitude", "Longitude", "Geolocation_Precision", "Geolocation_Source",
                                 "Primary_Event_Type", "Student_Relationship_Category", "Immediate_Trigger",
                                 "Event_Summary", "Verification_Status", "Notes"])
    write("Announced_Events.csv", ANNOUNCED, list(ANNOUNCED[0].keys()))
    write("Movement_Clusters.csv", [dict(Movement_ID="MOV_00001", Cluster_ID=cid(n)) for n, *_ in CLUSTERS], ["Movement_ID", "Cluster_ID"])
    write("Cluster_Events.csv", [dict(Cluster_ID=cid(c), Event_ID=eid(e)) for c, e in CLUSTER_EVENTS], ["Cluster_ID", "Event_ID"])
    write("Event_Institutions.csv", [dict(Event_ID=eid(n), Institution_ID=INS[k], Institution_Role=r) for n, k, r in EVENT_INSTITUTIONS],
          ["Event_ID", "Institution_ID", "Institution_Role"])
    write("Event_Types.csv", [dict(Event_ID=eid(n), Event_Type=t, Type_Priority=p) for n, t, p in EVENT_TYPES],
          ["Event_ID", "Event_Type", "Type_Priority"])
    write("Organizations.csv", [dict(Organization_ID=a, Official_Name=b, Abbreviation=c, Organization_Type=d,
                                     Geographical_Scope=e, Parent_Organization_ID=None, Website=None, Notes=f)
                                for a, b, c, d, e, f in ORGS],
          ["Organization_ID", "Official_Name", "Abbreviation", "Organization_Type", "Geographical_Scope",
           "Parent_Organization_ID", "Website", "Notes"])
    write("Event_Organizations.csv", [dict(Event_ID=eid(n), Organization_ID=o, Organization_Role=r) for n, o, r in EVENT_ORGS],
          ["Event_ID", "Organization_ID", "Organization_Role"])
    write("Demands.csv", [dict(Demand_ID=a, Demand_Category=b, Demand_Subcategory=c, Standardized_Description=d,
                               Original_French_Expression=e, Notes=None) for a, b, c, d, e in DEMANDS],
          ["Demand_ID", "Demand_Category", "Demand_Subcategory", "Standardized_Description", "Original_French_Expression", "Notes"])
    write("Event_Demands.csv", [dict(Event_ID=eid(n), Demand_ID=d, Demand_Priority=p) for n, d, p in EVENT_DEMANDS],
          ["Event_ID", "Demand_ID", "Demand_Priority"])
    write("Participation_Estimates.csv",
          [dict(Estimate_ID=f"EST_{BATCH}_{i:05d}", Event_ID=eid(n), Population_Category=pop, Estimate_Value=v,
                Estimate_Minimum=mn, Estimate_Maximum=mx, Estimate_Qualifier=q, Original_Expression=o,
                Estimating_Authority=a, Source_ID=sid(s), Estimate_Date=None,
                Verification_Status="Reported by one identifiable source", Notes=nt)
           for i, (n, pop, v, mn, mx, q, o, a, s, nt) in enumerate(PARTICIPATION, 1)],
          ["Estimate_ID", "Event_ID", "Population_Category", "Estimate_Value", "Estimate_Minimum", "Estimate_Maximum",
           "Estimate_Qualifier", "Original_Expression", "Estimating_Authority", "Source_ID", "Estimate_Date",
           "Verification_Status", "Notes"])
    write("Incidents.csv",
          [dict(Incident_ID=iid(n), Event_ID=eid(e), Incident_Date=d, Incident_Time=t, Location_Name=loc,
                Incident_Type=ty, Incident_Subtype=st, Incident_Description=desc,
                Reported_Initiating_Actor_Category=ia, Affected_Actor_Category=aa, Attribution_Status=att,
                Disputed_Status=disp, Verification_Status=vs, Notes=None)
           for n, e, d, t, loc, ty, st, desc, ia, aa, att, disp, vs in INCIDENTS],
          ["Incident_ID", "Event_ID", "Incident_Date", "Incident_Time", "Location_Name", "Incident_Type", "Incident_Subtype",
           "Incident_Description", "Reported_Initiating_Actor_Category", "Affected_Actor_Category", "Attribution_Status",
           "Disputed_Status", "Verification_Status", "Notes"])
    write("Police_Interventions.csv",
          [dict(Intervention_ID=nid(n), Event_ID=eid(e), Intervention_Date=d, Intervention_Time=t,
                Law_Enforcement_Category=lec, Intervention_Type=ty, Reported_Reason=rr, Preceding_Circumstances=pc,
                Intervention_Description=desc, Immediate_Response=ir, Immediate_Outcome=io, Attribution_Status=att,
                Verification_Status=vs, Notes=None)
           for n, e, d, t, lec, ty, rr, pc, desc, ir, io, att, vs in INTERVENTIONS],
          ["Intervention_ID", "Event_ID", "Intervention_Date", "Intervention_Time", "Law_Enforcement_Category",
           "Intervention_Type", "Reported_Reason", "Preceding_Circumstances", "Intervention_Description",
           "Immediate_Response", "Immediate_Outcome", "Attribution_Status", "Verification_Status", "Notes"])
    write("Consequence_Observations.csv",
          [dict(Observation_ID=f"CON_{BATCH}_{n:05d}", Event_ID=eid(e) if e else None, Incident_ID=iid(i) if i else None,
                Consequence_Category=cat, Affected_Population=pop, Exact_Value=ex, Minimum_Value=mn, Maximum_Value=mx,
                Original_Expression=o, Unit=u, Severity=sev, Reporting_Authority=a, Source_ID=sid(s),
                Verification_Status=vs, Notes=nt)
           for n, e, i, cat, pop, ex, mn, mx, o, u, sev, a, s, vs, nt in CONSEQUENCES],
          ["Observation_ID", "Event_ID", "Incident_ID", "Consequence_Category", "Affected_Population", "Exact_Value",
           "Minimum_Value", "Maximum_Value", "Original_Expression", "Unit", "Severity", "Reporting_Authority",
           "Source_ID", "Verification_Status", "Notes"])
    write("Event_Sequences.csv",
          [dict(Sequence_ID=f"SEQ_{BATCH}_{k:05d}", Event_ID=eid(e), Incident_ID=iid(i) if i else None,
                Intervention_ID=nid(v) if v else None, Sequence_Order=o, Date=next(x["Start_Date"] for x in EVENTS if x["Event_ID"] == eid(e)),
                Time=t, Time_Precision=tp, Actor_Category=a, Action_Type=at, Action_Description=d,
                Affected_Actor_Category=aff, Immediate_Response=r, Immediate_Consequence=c, Verification_Status=vs, Notes=None)
           for k, (e, i, v, o, t, tp, a, at, d, aff, r, c, vs) in enumerate(SEQUENCES, 1)],
          ["Sequence_ID", "Event_ID", "Incident_ID", "Intervention_ID", "Sequence_Order", "Date", "Time", "Time_Precision",
           "Actor_Category", "Action_Type", "Action_Description", "Affected_Actor_Category", "Immediate_Response",
           "Immediate_Consequence", "Verification_Status", "Notes"])
    write("Event_Relationships.csv",
          [dict(Relationship_ID=f"REL_{BATCH}_{k:05d}", Earlier_Event_ID=eid(a), Later_Event_ID=eid(b), Relationship_Type=t,
                Proposed_Mechanism=m, Evidence_Category=ec, Supporting_Evidence=se, Contradictory_Evidence=ce,
                Alternative_Explanation=ae, Verification_Status="Provisionally documented", Notes=None)
           for k, (a, b, t, m, ec, se, ce, ae) in enumerate(RELATIONSHIPS, 1)],
          ["Relationship_ID", "Earlier_Event_ID", "Later_Event_ID", "Relationship_Type", "Proposed_Mechanism",
           "Evidence_Category", "Supporting_Evidence", "Contradictory_Evidence", "Alternative_Explanation",
           "Verification_Status", "Notes"])
    write("Aggregate_Observations.csv",
          [dict(Aggregate_ID=f"AGG_{BATCH}_{n:05d}", Period_Start=s, Period_End=e, Scope_Type=st, Scope_Name=sn, Measure=m,
                Exact_Value=v, Minimum_Value=mn, Maximum_Value=mx, Original_Expression=o, Reporting_Authority=a,
                Source_ID=sid(src_), Notes=nt)
           for n, s, e, st, sn, m, v, mn, mx, o, a, src_, nt in [
              (x[:12] + (((x[12] + ". ") if x[12] else "") + "Original_Expression reconstructed from the reading tool's summary; check wording.",)
               if x[0] in RECONSTRUCTED else x) for x in AGGREGATES]],
          ["Aggregate_ID", "Period_Start", "Period_End", "Scope_Type", "Scope_Name", "Measure", "Exact_Value",
           "Minimum_Value", "Maximum_Value", "Original_Expression", "Reporting_Authority", "Source_ID", "Notes"])
    write("Mobilization_Calls.csv",
          [dict(Call_ID=a, Call_Date=b, Organization_ID=c, Speaker=d, Channel=e, Target_Date=f, Content=g, Quotation=h, Source_ID=sid(s))
           for a, b, c, d, e, f, g, h, s in CALLS],
          ["Call_ID", "Call_Date", "Organization_ID", "Speaker", "Channel", "Target_Date", "Content", "Quotation", "Source_ID"])
    write("Public_Responses.csv",
          [dict(Response_ID=a, Response_Date=b, Organization_ID=c, Speaker=d, Related_Event_ID=e, Content=f, Quotation=g, Source_ID=sid(s))
           for a, b, c, d, e, f, g, s in RESPONSES],
          ["Response_ID", "Response_Date", "Organization_ID", "Speaker", "Related_Event_ID", "Content", "Quotation", "Source_ID"])
    write("Sources.csv", [S[k] for k in sorted(S)],
          ["Source_ID", "Source_Type", "Publication_Name", "Article_Title", "Author", "Publication_Date", "Update_Date",
           "URL", "Access_Date", "Original_Source_ID", "Agency_Dispatch", "Geographical_Coverage", "Access_Status", "Notes"])
    # Event_Sources derived from evidence
    es = set()
    for e in EVIDENCE:
        if e["Record_Type"] == "Event":
            es.add((e["Record_ID"], e["Source_ID"]))
    write("Event_Sources.csv", [dict(Event_ID=a, Source_ID=b, Source_Role="Supports event record") for a, b in sorted(es)],
          ["Event_ID", "Source_ID", "Source_Role"])
    write("Evidence.csv", EVIDENCE, list(EVIDENCE[0].keys()))
    write("Search_Log.csv",
          [dict(Search_ID=f"SCH_{BATCH}_{k:05d}", Search_Date=ACCESS, Search_Engine_or_Database="Claude WebSearch",
                Search_Query=q, Geographical_Scope=g, Temporal_Scope=t, Institutions_Searched=i, Results_Examined=r,
                Relevant_Results=rel, New_Events_Identified=new, Access_Limitations=None, Notes=n)
           for k, (q, g, t, i, r, rel, new, n) in enumerate(SEARCHES, 1)],
          ["Search_ID", "Search_Date", "Search_Engine_or_Database", "Search_Query", "Geographical_Scope", "Temporal_Scope",
           "Institutions_Searched", "Results_Examined", "Relevant_Results", "New_Events_Identified", "Access_Limitations", "Notes"])
    write("Coverage_Audit.csv",
          [dict(Coverage_ID=f"COV_{BATCH}_{k:05d}", Region_Name=r, Department_Name=d, Academy_Name=a, Period_Start="2026-09-17",
                Period_End="2026-09-30", Searches_Conducted=s, Sources_Examined=so, Events_Identified=e,
                Coverage_Status=st, Outstanding_Gaps=g, Notes=None)
           for k, (r, d, a, s, so, e, st, g) in enumerate(COVERAGE, 1)],
          ["Coverage_ID", "Region_Name", "Department_Name", "Academy_Name", "Period_Start", "Period_End",
           "Searches_Conducted", "Sources_Examined", "Events_Identified", "Coverage_Status", "Outstanding_Gaps", "Notes"])

    # ---------------- validation ----------------
    issues = []
    ev_ids = {e["Event_ID"] for e in EVENTS}
    src_ids = {S[k]["Source_ID"] for k in S}
    for n, k, _ in EVENT_INSTITUTIONS:
        if INS[k] not in ins_ref: issues.append(f"Unknown institution {INS[k]}")
    for e in EVENTS:
        if e["Municipality_ID"] not in mun_ref: issues.append(f"Unknown municipality in {e['Event_ID']}")
        if mun_ref[e["Municipality_ID"]]["Academy_Name"] != "Créteil": issues.append(f"{e['Event_ID']} outside Créteil academy")
        if not ("2026-09-17" <= e["Start_Date"] <= "2026-09-30"): issues.append(f"{e['Event_ID']} outside window")
    for a in ANNOUNCED:
        if a["Institution_ID"] not in ins_ref: issues.append(f"Unknown institution in {a['Announced_ID']}")
    for e in EVIDENCE:
        if e["Source_ID"] not in src_ids: issues.append(f"Evidence {e['Evidence_ID']} has unknown source")
        q = e["Supporting_Quotation"] or ""
        if len(q.split()) > 15: issues.append(f"Evidence {e['Evidence_ID']} quotation over 15 words")
        if e["Record_Type"] == "Event" and e["Record_ID"] not in ev_ids: issues.append(f"Evidence {e['Evidence_ID']} orphan event")
    supported = {e["Record_ID"] for e in EVIDENCE if e["Record_Type"] == "Event"}
    unsupported = sorted(ev_ids - supported)
    for c in CONSEQUENCES:
        if c[1] and eid(c[1]) not in ev_ids: issues.append(f"Consequence {c[0]} orphan event")
    for i in INCIDENTS:
        if eid(i[1]) not in ev_ids: issues.append(f"Incident {i[0]} orphan event")
    for r in RELATIONSHIPS:
        if eid(r[0]) not in ev_ids or eid(r[1]) not in ev_ids: issues.append(f"Relationship {r} orphan")
    per_src = defaultdict(int)
    for e in EVIDENCE:
        per_src[e["Source_ID"]] += 1
    unused = sorted(src_ids - set(per_src))

    # ---------------- registers ----------------
    ins_name = {k: ins_ref[v]["Official_Name"] for k, v in INS.items()}
    lines = ["# Pilot registers: académie de Créteil, 17 to 30 September 2026", "",
             "Generated by scripts/build_pilot_creteil.py from the pilot tables. Category D context is listed separately.", "",
             "## Output C. Chronological register of events", "",
             "| Event | Date | Municipality | Institution | Type | Cat. | Participation | Police intervention | Incidents | Sources |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    part = defaultdict(list)
    for n, pop, v, mn, mx, q, o, a, s, nt in PARTICIPATION:
        part[eid(n)].append(o)
    inter = defaultdict(list)
    for x in INTERVENTIONS:
        inter[eid(x[1])].append(x[5])
    inc = defaultdict(list)
    for x in INCIDENTS:
        inc[eid(x[1])].append(x[6])
    evsrc = defaultdict(set)
    for e in EVIDENCE:
        if e["Record_Type"] == "Event":
            evsrc[e["Record_ID"]].add(e["Source_ID"].replace(f"SRC_{BATCH}_", ""))
    ins_of = {eid(n): ins_name[k] for n, k, r in EVENT_INSTITUTIONS}
    for e in sorted(EVENTS, key=lambda x: (x["Start_Date"], x["Event_ID"])):
        d = e["Start_Date"] + (f" to {e['End_Date']}" if e["End_Date"] and e["End_Date"] != e["Start_Date"] else "")
        lines.append(f"| {e['Event_ID']} | {d} ({e['Date_Precision']}) | {mun_ref[e['Municipality_ID']]['Municipality_Name']} | "
                     f"{ins_of.get(e['Event_ID'], '')} | {e['Primary_Event_Type']} | {e['Student_Relationship_Category']} | "
                     f"{'; '.join(part[e['Event_ID']]) or 'not reported'} | {'; '.join(inter[e['Event_ID']]) or 'not reported'} | "
                     f"{'; '.join(inc[e['Event_ID']]) or 'not reported'} | {', '.join(sorted(evsrc[e['Event_ID']]))} |")
    lines += ["", "Category D context: MOV_00002, public-sector strike day of 29 September, chosen by the USL as the date for nationwide blockades.", "",
              "Announced or unverified actions (supplementary register):", ""]
    for a in ANNOUNCED:
        lines.append(f"- {a['Announced_ID']}: {a['Content']} Status: {a['Occurrence_Status']}.")
    lines += ["", "## Output D. Register of incidents and police interventions", "",
              "| Record | Event | Date | Type | Description | Initiating actor | Affected | Status |", "|---|---|---|---|---|---|---|---|"]
    for x in INCIDENTS:
        lines.append(f"| {iid(x[0])} | {eid(x[1])} | {x[2] or 'not reported'} | {x[6]} | {x[7]} | {x[8]} | {x[9]} | {x[12]} |")
    for x in INTERVENTIONS:
        lines.append(f"| {nid(x[0])} | {eid(x[1])} | {x[2] or 'not reported'} | {x[5]} | {x[8]} | {x[4]} | | {x[12]} |")
    lines += ["", "## Output E. Initial phase, documented sequence and open questions", "",
              "Documented sequence (each step tied to a source in Evidence.csv):", "",
              "1. 17 Sept: part of the Saint-Exupéry staff strike over missing posts (EVT_CRE_00001).",
              "2. 18 Sept: Saint-Exupéry students strike in solidarity (EVT_CRE_00002).",
              "3. 21 Sept: first reported blockade of Saint-Exupéry (EVT_CRE_00003). Sources that date the movement to 17, 18 or 21 September refer to these three different actions; the start date is therefore not contradictory once actions are separated.",
              "4. 21 to 25 Sept: the rectorat counts about ten lycées with blockades in 93 and 94, then 'une grosse dizaine' of new ones on Friday 25; first named cases are Blanqui (Saint-Ouen-sur-Seine, 24 Sept, damage and mortars, forensic police) and Jean-Moulin (Le Blanc-Mesnil, 25 Sept). The rectorat attributes the spread to social media; an LFI deputy calls for the movement to spread on 25 Sept.",
              "5. 26 Sept: the USL calls for nationwide blockades on Tuesday 29, the public-sector strike day.",
              "6. 28 to 30 Sept: repeated daily actions at Paul-Éluard (Saint-Denis) and Blaise-Cendrars (Sevran), with the first documented police use of force in the academy (shields at Paul-Éluard on 29 Sept; LBD at Sevran, date disputed) and the first public responses on police violence (Sevran teachers, 30 Sept).", "",
              "What the pilot does not yet show:", "",
              "- No mobilization in the academy explicitly called in response to a police intervention within the window (feedback relationships remain E0 or E1 at event level).",
              "- Policing does not appear among demands in Créteil-academy sources before 30 Sept; a national platform demand on 'répression' appears on 6 Oct, outside the window.",
              "- The rise of 28 to 29 Sept coincides with the USL call and the public-sector strike day, a competing explanation that predates the documented interventions.", ""]
    with open(os.path.join(OUT, "pilot_registers.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    rep = [f"Events: {len(EVENTS)}; announced: {len(ANNOUNCED)}; incidents: {len(INCIDENTS)}; interventions: {len(INTERVENTIONS)}",
           f"Consequences: {len(CONSEQUENCES)}; aggregates: {len(AGGREGATES)}; evidence rows: {len(EVIDENCE)}; sources: {len(S)}",
           f"Events without a direct Evidence row: {unsupported or 'none'}",
           f"Sources not used by any Evidence row: {unused or 'none'}",
           f"Integrity issues: {issues or 'none'}"]
    with open(os.path.join(OUT, "validation_report.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
