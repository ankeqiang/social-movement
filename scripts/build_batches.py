#!/usr/bin/env python3
"""
build_batches.py

Builds the relational dataset from research batch files.

Each batch is a Python data file in batches/ (for example batches/NAT.py,
batches/LIL.py) written with the small vocabulary defined below:

    BATCH = "LIL"                     batch code used in IDs
    S(key, ...)                       a source
    E(key, date, ...)                 an event
    INC(event_key, ...)               an incident
    INT(event_key, ...)               a police intervention
    CON(event_key, ...)               a consequence observation
    AGG(...)                          an aggregate observation (not tied to one event)
    REL(earlier_key, later_key, ...)  an event relationship
    CALL(...), RESP(...)              mobilization calls, public responses
    SEARCH(...), COVER(...)           search log, coverage audit
    ANN(...)                          announced or unverified action

Institutions are named as (name fragment, municipality) and resolved
against dataset/Institutions.csv; unresolved or ambiguous names are
reported and never guessed.

Outputs:
  dataset/batches/<BATCH>/*.csv      one folder per batch
  dataset/merged/*.csv               all batches plus the Créteil pilot,
                                     sources deduplicated by URL
  dataset/merged/registers.md        chronological registers (Outputs C, D)
  dataset/merged/build_report.txt    resolution problems and integrity checks

Run from the Social_Movement folder:  python3 scripts/build_batches.py
"""

import csv
import glob
import os
import re
import runpy
import sys
import unicodedata
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(BASE, "dataset")
BATCH_DIR = os.path.join(BASE, "batches")
OUT_B = os.path.join(REF, "batches")
OUT_M = os.path.join(REF, "merged")
PILOT = os.path.join(REF, "pilot_creteil")
ACCESS = "2026-11-26"
WINDOW = ("2026-09-17", "2026-11-26")

# ---------------------------------------------------------------------------
# Reference data and name resolution
# ---------------------------------------------------------------------------
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(s.split())

def read(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))

INSTITUTIONS = read(os.path.join(REF, "Institutions.csv"))
LOCATIONS = read(os.path.join(REF, "Locations.csv"))
MUN_BY_ID = {r["Municipality_ID"]: r for r in LOCATIONS}
INS_BY_ID = {r["Institution_ID"]: r for r in INSTITUTIONS}
for r in INSTITUTIONS:
    r["_n"] = norm(r["Official_Name"] + " " + (r["Alternative_Name"] or ""))
    r["_m"] = norm(MUN_BY_ID[r["Municipality_ID"]]["Municipality_Name"]) if r["Municipality_ID"] in MUN_BY_ID else ""
STOP = {"lycee", "de", "du", "la", "le", "les", "d", "l", "des", "et"}

def mun_match(mnorm, target):
    return mnorm == target or mnorm.startswith(target + " ")  # Paris 12e, Lyon 3e, Marseille 1er

def resolve_municipality(name):
    t = norm(name)
    hits = [r for r in LOCATIONS if norm(r["Municipality_Name"]) == t]
    if not hits:
        hits = [r for r in LOCATIONS if mun_match(norm(r["Municipality_Name"]), t)]
    if not hits:
        return None, f"municipality not found: {name}"
    if len({h["Municipality_Name"] for h in hits}) > 1 and t not in ("paris", "lyon", "marseille"):
        return None, f"ambiguous municipality: {name}"
    # for Paris/Lyon/Marseille without arrondissement, take the lowest INSEE code as the city record
    return sorted(hits, key=lambda h: h["INSEE_Code"])[0]["Municipality_ID"], None

def resolve_institution(fragment, municipality=None):
    if fragment.upper().startswith("UAI:"):
        uai = fragment[4:].strip().upper()
        hits = [r for r in INSTITUTIONS if uai in (r["Official_Institution_Code"] or "").upper().split(";")]
        return (sorted(hits, key=lambda r: r["Institution_ID"])[0]["Institution_ID"], None) if hits else (None, f"UAI not found: {uai}")
    toks = [t for t in norm(fragment).split() if t not in STOP]
    m = norm(municipality)
    cand = [r for r in INSTITUTIONS if mun_match(r["_m"], m) and all(t in r["_n"].split() or t in r["_n"] for t in toks)]
    if not cand:
        return None, f"institution not found: {fragment} ({municipality})"
    mains = [r for r in cand if r["Institution_Type"] in ("Lycée", "EREA") or r["Sector"] == "higher"]
    pool = mains or cand
    sites = {r["Site_ID"] for r in pool}
    if len(sites) > 1:
        names = "; ".join(sorted({r["Official_Name"] for r in pool}))
        return None, f"ambiguous institution: {fragment} ({municipality}) -> {names}"
    return sorted(pool, key=lambda r: r["Institution_ID"])[0]["Institution_ID"], None

MOVEMENTS = {  # Level 1 movements beyond the pilot (MOV_00001 lycée movement, MOV_00002 29 Sept public-sector day)
    "MOV_00003": dict(Movement_Name="Mobilisation contre la vie chère (journées samedi, actes)", Start_Date="2026-10-17", End_Date=None,
        Geographical_Scope="National, metropolitan France", Main_Demands="Prices, fuel, wages and purchasing power; public services",
        Movement_Description="Saturday days of action against the high cost of living called by former gilets jaunes figures and collectives, joined by unions (CGT), farmers' and climate groups; 17 Oct, 31 Oct, then weekly Saturdays in November.",
        Relationship_to_Student_Mobilization="Category C or D: USL and student unions called to join from 17 Oct ('convergence des luttes'); joint platform with vie chère demands",
        Verification_Status="Independently corroborated", Notes="Acte numbering varies across sources"),
    "MOV_00004": dict(Movement_Name="Journées de grève interprofessionnelle (5 et 17 novembre 2026)", Start_Date="2026-11-05", End_Date="2026-11-17",
        Geographical_Scope="National", Main_Demands="Wages, SMIC, 2027 budget, public services",
        Movement_Description="Intersyndicale strike and demonstration days; 5 Nov (CFDT, CGT, FO, Unsa, FSU against the 2027 budget) and the 17 Nov public-sector pay strike.",
        Relationship_to_Student_Mobilization="Category C or D: lycée and student organisations called blockades and participation on these days",
        Verification_Status="Independently corroborated", Notes=None),
    "MOV_00005": dict(Movement_Name="Coordination des gilets jaunes (actes 2026)", Start_Date="2026-10-17", End_Date=None,
        Geographical_Scope="National", Main_Demands="Vie chère, fuel prices, political demands",
        Movement_Description="Gilets jaunes coordination calling blockades and marches ('5 novembre du peuple', acte IV).",
        Relationship_to_Student_Mobilization="Category D: explicit calls for convergence with the lycée movement",
        Verification_Status="Reported by several sources", Notes="Overlaps with MOV_00003; assign events to MOV_00003 unless a source names the coordination as organiser"),
    "MOV_00006": dict(Movement_Name="Mobilisation des transporteurs routiers contre le prix du carburant", Start_Date="2026-10-01", End_Date=None,
        Geographical_Scope="National", Main_Demands="Fuel prices and payment of government aid",
        Movement_Description="Hauliers' and coach operators' actions (OTRE, FAI), including the 21 Oct convergence on Paris.",
        Relationship_to_Student_Mobilization="Category D: part of the vie chère context; no student participation documented",
        Verification_Status="Reported by one identifiable source", Notes=None),
}

# ---------------------------------------------------------------------------
# Batch vocabulary
# ---------------------------------------------------------------------------
class Batch:
    def __init__(self):
        self.reset()

    def reset(self):
        self.code = None
        self.offset = {}
        self.sources, self.events, self.incidents, self.interventions = {}, {}, [], []
        self.consequences, self.aggregates, self.relationships = [], [], []
        self.calls, self.responses, self.searches, self.coverage, self.announced = [], [], [], [], []
        self.evidence, self.participation, self.problems = [], [], []

B = Batch()

def S(key, pub, title, date, url, access="Search snippet only", stype="Media", author=None, agency=None, orig=None, coverage=None, notes=None):
    B.sources[key] = dict(key=key, Source_Type=stype, Publication_Name=pub, Article_Title=title, Author=author,
                          Publication_Date=date, URL=url, Agency_Dispatch=agency, orig=orig,
                          Geographical_Coverage=coverage, Access_Status=access, Notes=notes)

def E(key, date, summary, src, quote, typ="SBL", cat="A", end=None, prec="day", ins=None, mun=None, place=None,
      status="Reported by one identifiable source", trigger=None, more=(), part=(), demands=(), orgs=(), notes=None, time=None,
      types=(), cluster=None, mov=None):
    """src/quote: main supporting source; more: extra (src, field, quote) evidence; part: (population, expression, authority)."""
    B.events[key] = dict(key=key, date=date, end=end or date if prec == "day" else end, prec=prec, ins=ins, mun=mun, place=place,
                         typ=typ, cat=cat, summary=summary, status=status, trigger=trigger, notes=notes, time=time,
                         types=types, demands=demands, orgs=orgs, cluster=cluster,
                         mov=mov or ("MOV_00001" if cat in ("A", "B") else None))
    if B.events[key]["mov"] is None:
        B.problems.append(f"{B.code}/{key}: category {cat} event needs mov=")
    elif B.events[key]["mov"] not in MOVEMENTS and B.events[key]["mov"] not in ("MOV_00001", "MOV_00002", "UNASSIGNED"):
        B.problems.append(f"{B.code}/{key}: unknown movement {B.events[key]['mov']}")
    B.evidence.append(("Event", key, "Event_Summary", summary[:80], src, quote, "Search snippet"))
    for m in more:
        s2, field, q = m
        B.evidence.append(("Event", key, field, None, s2, q, "Search snippet"))
    for p in part:
        B.participation.append((key,) + tuple(p) + (src,))

def INC(ev, date, itype, subtype, desc, initiator, affected, src, quote, status="Reported by one identifiable source",
        attribution="As reported", disputed="Not disputed in consulted sources"):
    B.incidents.append(dict(ev=ev, date=date, itype=itype, subtype=subtype, desc=desc, initiator=initiator,
                            affected=affected, status=status, attribution=attribution, disputed=disputed, src=src))
    B.evidence.append(("Incident", len(B.incidents), "Incident_Description", desc[:80], src, quote, "Search snippet"))

def INT(ev, date, itype, desc, src, quote, force="Police", reason=None, preceding=None, outcome=None,
        status="Reported by one identifiable source"):
    B.interventions.append(dict(ev=ev, date=date, itype=itype, desc=desc, force=force, reason=reason,
                                preceding=preceding, outcome=outcome, status=status, src=src))
    B.evidence.append(("Police_Intervention", len(B.interventions), "Intervention_Description", desc[:80], src, quote, "Search snippet"))

def CON(ev, cat, expr, src, value=None, pop=None, unit=None, severity=None, authority=None,
        status="Reported by one identifiable source", notes=None, inc=None):
    B.consequences.append(dict(ev=ev, cat=cat, expr=expr, value=value, pop=pop, unit=unit, severity=severity,
                               authority=authority, src=src, status=status, notes=notes, inc=inc))

def AGG(start, end, scope_type, scope, measure, expr, authority, src, value=None, vmin=None, vmax=None, notes=None):
    B.aggregates.append(dict(start=start, end=end, scope_type=scope_type, scope=scope, measure=measure, expr=expr,
                             authority=authority, src=src, value=value, vmin=vmin, vmax=vmax, notes=notes))

def REL(a, b, rtype, mechanism, ecat, support, alt=None, contra=None):
    B.relationships.append(dict(a=a, b=b, rtype=rtype, mechanism=mechanism, ecat=ecat, support=support, alt=alt, contra=contra))

def CALL(date, org, speaker, channel, target, content, src, quote=None):
    B.calls.append(dict(date=date, org=org, speaker=speaker, channel=channel, target=target, content=content, quote=quote, src=src))

def RESP(date, org, speaker, content, src, quote=None, ev=None):
    B.responses.append(dict(date=date, org=org, speaker=speaker, content=content, quote=quote, src=src, ev=ev))

def SEARCH(query, scope, period, examined, relevant, new, notes=None):
    B.searches.append(dict(query=query, scope=scope, period=period, examined=examined, relevant=relevant, new=new, notes=notes))

def COVER(region, dept, academy, searches, sources, events, status, gaps, start=WINDOW[0], end=WINDOW[1]):
    B.coverage.append(dict(region=region, dept=dept, academy=academy, searches=searches, sources=sources, events=events,
                           status=status, gaps=gaps, start=start, end=end))

def ANN(date, planned, content, src, ins=None, mun=None, action=None, actor=None, status="Not verified", notes=None):
    B.announced.append(dict(date=date, planned=planned, content=content, src=src, ins=ins, mun=mun, action=action,
                            actor=actor, status=status, notes=notes))

VOCAB = dict(S=S, E=E, INC=INC, INT=INT, CON=CON, AGG=AGG, REL=REL, CALL=CALL, RESP=RESP, SEARCH=SEARCH,
             COVER=COVER, ANN=ANN)

# ---------------------------------------------------------------------------
# Building one batch
# ---------------------------------------------------------------------------
def write(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: ("" if r.get(c) is None else r.get(c)) for c in cols})

COLS = {
    "Sources": ["Source_ID", "Source_Type", "Publication_Name", "Article_Title", "Author", "Publication_Date", "Update_Date",
                "URL", "Access_Date", "Original_Source_ID", "Agency_Dispatch", "Geographical_Coverage", "Access_Status", "Notes"],
    "Events": ["Event_ID", "Parent_Event_ID", "Start_Date", "End_Date", "Start_Time", "End_Time", "Date_Precision",
               "Event_Status", "Municipality_ID", "Location_Name", "Address", "Latitude", "Longitude", "Geolocation_Precision",
               "Geolocation_Source", "Primary_Event_Type", "Student_Relationship_Category", "Immediate_Trigger",
               "Event_Summary", "Verification_Status", "Notes"],
    "Event_Institutions": ["Event_ID", "Institution_ID", "Institution_Role"],
    "Event_Types": ["Event_ID", "Event_Type", "Type_Priority"],
    "Event_Demands": ["Event_ID", "Demand_ID", "Demand_Priority"],
    "Event_Organizations": ["Event_ID", "Organization_ID", "Organization_Role"],
    "Event_Sources": ["Event_ID", "Source_ID", "Source_Role"],
    "Event_Clusters": ["Cluster_ID", "Movement_ID", "Cluster_Name", "Municipality_ID", "Start_Date", "End_Date",
                       "Cluster_Description", "Verification_Status", "Notes"],
    "Cluster_Events": ["Cluster_ID", "Event_ID"],
    "Participation_Estimates": ["Estimate_ID", "Event_ID", "Population_Category", "Estimate_Value", "Estimate_Minimum",
                                "Estimate_Maximum", "Estimate_Qualifier", "Original_Expression", "Estimating_Authority",
                                "Source_ID", "Estimate_Date", "Verification_Status", "Notes"],
    "Incidents": ["Incident_ID", "Event_ID", "Incident_Date", "Incident_Time", "Location_Name", "Incident_Type",
                  "Incident_Subtype", "Incident_Description", "Reported_Initiating_Actor_Category", "Affected_Actor_Category",
                  "Attribution_Status", "Disputed_Status", "Verification_Status", "Notes"],
    "Police_Interventions": ["Intervention_ID", "Event_ID", "Intervention_Date", "Intervention_Time", "Law_Enforcement_Category",
                             "Intervention_Type", "Reported_Reason", "Preceding_Circumstances", "Intervention_Description",
                             "Immediate_Response", "Immediate_Outcome", "Attribution_Status", "Verification_Status", "Notes"],
    "Consequence_Observations": ["Observation_ID", "Event_ID", "Incident_ID", "Consequence_Category", "Affected_Population",
                                 "Exact_Value", "Minimum_Value", "Maximum_Value", "Original_Expression", "Unit", "Severity",
                                 "Reporting_Authority", "Source_ID", "Verification_Status", "Notes"],
    "Aggregate_Observations": ["Aggregate_ID", "Period_Start", "Period_End", "Scope_Type", "Scope_Name", "Measure",
                               "Exact_Value", "Minimum_Value", "Maximum_Value", "Original_Expression", "Reporting_Authority",
                               "Source_ID", "Notes"],
    "Event_Relationships": ["Relationship_ID", "Earlier_Event_ID", "Later_Event_ID", "Relationship_Type", "Proposed_Mechanism",
                            "Evidence_Category", "Supporting_Evidence", "Contradictory_Evidence", "Alternative_Explanation",
                            "Verification_Status", "Notes"],
    "Mobilization_Calls": ["Call_ID", "Call_Date", "Organization_ID", "Speaker", "Channel", "Target_Date", "Content",
                           "Quotation", "Source_ID"],
    "Public_Responses": ["Response_ID", "Response_Date", "Organization_ID", "Speaker", "Related_Event_ID", "Content",
                         "Quotation", "Source_ID"],
    "Announced_Events": ["Announced_ID", "Announced_Date", "Planned_Date", "Municipality_ID", "Institution_ID",
                         "Planned_Action", "Announcing_Actor", "Content", "Occurrence_Status", "Source_ID", "Notes"],
    "Evidence": ["Evidence_ID", "Source_ID", "Record_Type", "Record_ID", "Field_Name", "Reported_Value",
                 "Supporting_Quotation", "Original_Language", "Claim_Type", "Evidence_Directness", "Verification_Status",
                 "Contradiction_Flag", "Notes"],
    "Search_Log": ["Search_ID", "Search_Date", "Search_Engine_or_Database", "Search_Query", "Geographical_Scope",
                   "Temporal_Scope", "Institutions_Searched", "Results_Examined", "Relevant_Results", "New_Events_Identified",
                   "Access_Limitations", "Notes"],
    "Coverage_Audit": ["Coverage_ID", "Region_Name", "Department_Name", "Academy_Name", "Period_Start", "Period_End",
                       "Searches_Conducted", "Sources_Examined", "Events_Identified", "Coverage_Status", "Outstanding_Gaps", "Notes"],
}

ORG_IDS = {  # shared organisation register (Organizations.csv in merged output)
    "USL": ("ORG_00001", "Union syndicale lycéenne", "USL", "High school student union", "National"),
    "LFI": ("ORG_00002", "La France insoumise", "LFI", "Political party", "National"),
    "SNES": ("ORG_00003", "SNES-FSU", "SNES-FSU", "Teachers' union", "National"),
    "RECTORAT": ("ORG_00004", "Rectorats (académies)", None, "Educational authority", "Academy"),
    "PP": ("ORG_00005", "Préfecture de police de Paris", "PP", "Police authority", "Paris and petite couronne"),
    "MININT": ("ORG_00006", "Ministère de l'Intérieur", None, "Government ministry", "National"),
    "MEN": ("ORG_00007", "Ministère de l'Éducation nationale", None, "Government ministry", "National"),
    "REGION_IDF": ("ORG_00008", "Région Île-de-France", None, "Regional authority", "Region"),
    "IGPN": ("ORG_00009", "Inspection générale de la police nationale", "IGPN", "Police oversight body", "National"),
    "UE": ("ORG_00012", "Union étudiante", "UE", "Student union", "National"),
    "UNEF": ("ORG_00013", "Union nationale des étudiants de France", "UNEF", "Student union", "National"),
    "FAGE": ("ORG_00014", "Fédération des associations générales étudiantes", "FAGE", "Student union", "National"),
    "LYCEENS": ("ORG_00015", "Les Lycéens !", None, "High school student collective", "National"),
    "CGT": ("ORG_00016", "Confédération générale du travail", "CGT", "Trade union confederation", "National"),
    "INTERSYNDICALE": ("ORG_00017", "Intersyndicale interprofessionnelle", None, "Trade union coalition", "National"),
    "PREFECTURE": ("ORG_00018", "Préfectures (État dans les départements)", None, "State territorial authority", "Department"),
    "MATIGNON": ("ORG_00019", "Premier ministre (Matignon)", None, "Government", "National"),
    "ELYSEE": ("ORG_00020", "Présidence de la République", None, "Head of State", "National"),
    "MESR": ("ORG_00021", "Ministère de l'Enseignement supérieur", None, "Government ministry", "National"),
    "TA": ("ORG_00022", "Juridictions administratives", None, "Courts", "National"),
    "PARQUET": ("ORG_00023", "Parquets (ministère public)", None, "Prosecution service", "Local"),
    "LDH": ("ORG_00024", "Ligue des droits de l'Homme", "LDH", "Human rights organisation", "National"),
    "FCPE": ("ORG_00025", "Fédération des conseils de parents d'élèves", "FCPE", "Parents' federation", "National"),
    "DDD": ("ORG_00026", "Défenseur des droits", None, "Independent authority", "National"),
    "GJ": ("ORG_00027", "Gilets jaunes (mouvance)", None, "Informal movement", "National"),
    "CNL": ("ORG_00028", "Coordination nationale lycéenne", None, "High school student coordination", "National"),
    "MAIRIE": ("ORG_00029", "Municipalités", None, "Municipal authority", "Municipality"),
}

DEMAND_IDS = {
    "posts": "DEM_00002", "replacement": "DEM_00001", "class_size": "DEM_00003", "timetable": "DEM_00004",
    "closures": "DEM_00005", "support_staff": "DEM_00006", "buildings": "DEM_00007", "parcoursup": "DEM_00008",
    "resources": "DEM_00009", "policing": "DEM_00010", "university_places": "DEM_00011", "vie_chere": "DEM_00012",
    "bac_reform": "DEM_00013", "investment": "DEM_00014",
}
EXTRA_DEMANDS = [
    ("DEM_00010", "Policing", "Repression", "End to police repression of the movement", "Mettre fin à la répression et aux violences policières"),
    ("DEM_00011", "Higher education", "Places", "Places in higher education for students without admission", None),
    ("DEM_00012", "Cost of living", "Purchasing power", "Measures against the high cost of living", "contre la vie chère"),
    ("DEM_00013", "Curriculum", "Bac and lycée reform", "Reversal of the bac and lycée reform", None),
    ("DEM_00014", "Resources", "Investment", "10 billion euros investment in education", "10 milliards d'euros d'investissement"),
]


def build_batch(path):
    B.reset()
    ns = dict(VOCAB)
    data = runpy.run_path(path, init_globals=ns)
    code = data["BATCH"]
    off = data.get("OFFSET", {})
    folder = os.path.join(OUT_B, code)
    os.makedirs(folder, exist_ok=True)

    def nid(prefix, n, kind):
        return f"{prefix}_{code}_{n + off.get(kind, 0):05d}"

    src_id = {k: nid("SRC", i, "SRC") for i, k in enumerate(B.sources, 1)}
    ev_id = {k: nid("EVT", i, "EVT") for i, k in enumerate(B.events, 1)}

    def sref(k):
        if k not in src_id:
            B.problems.append(f"{code}: unknown source key {k}")
            return None
        return src_id[k]

    # sources
    srcrows = []
    for k, s in B.sources.items():
        r = dict(s, Source_ID=src_id[k], Access_Date=ACCESS, Original_Source_ID=src_id.get(s["orig"]) if s["orig"] else None)
        srcrows.append(r)

    # events
    evrows, evins, evtypes, evdem, evorg, clusters, cl_ev = [], [], [], [], [], {}, []
    for k, e in B.events.items():
        mun_id, ins_id, geo = None, None, ("municipality", "Locations table")
        if e["ins"]:
            ins_id, err = resolve_institution(*e["ins"])
            if err:
                B.problems.append(f"{code}/{k}: {err}")
            elif e["mun"]:
                pass  # campus or site elsewhere than the registry address: municipality given explicitly
            else:
                mun_id = INS_BY_ID[ins_id]["Municipality_ID"]
                geo = ("institution", "Institutions table")
        if not mun_id and (e["mun"] or (e["ins"] and len(e["ins"]) > 1 and e["ins"][1])):
            mun_id, err = resolve_municipality(e["mun"] or e["ins"][1])
            if err:
                B.problems.append(f"{code}/{k}: {err}")
        lat = lon = addr = None
        if ins_id and geo[0] == "institution":
            ir = INS_BY_ID[ins_id]
            lat, lon, addr = ir["Latitude"], ir["Longitude"], ir["Address"]
        loc_name = e["place"] or (INS_BY_ID[ins_id]["Official_Name"] if ins_id else (MUN_BY_ID[mun_id]["Municipality_Name"] if mun_id else None))
        if not (WINDOW[0] <= e["date"] <= WINDOW[1]):
            B.problems.append(f"{code}/{k}: date {e['date']} outside window")
        if mun_id and MUN_BY_ID[mun_id]["Department_Code"] not in [str(i).zfill(2) for i in range(1, 96)] + ["2A", "2B"]:
            B.problems.append(f"{code}/{k}: outside metropolitan France")
        evrows.append(dict(Event_ID=ev_id[k], Start_Date=e["date"], End_Date=e["end"], Start_Time=e["time"],
                           Date_Precision=e["prec"], Event_Status="Completed" if (e["end"] or e["prec"] != "day") else "Completed",
                           Municipality_ID=mun_id, Location_Name=loc_name, Address=addr, Latitude=lat, Longitude=lon,
                           Geolocation_Precision=geo[0] if mun_id else "unknown", Geolocation_Source=geo[1] if mun_id else None,
                           Primary_Event_Type=e["typ"], Student_Relationship_Category=e["cat"], Immediate_Trigger=e["trigger"],
                           Event_Summary=e["summary"], Verification_Status=e["status"], Notes=e["notes"]))
        if ins_id:
            evins.append(dict(Event_ID=ev_id[k], Institution_ID=ins_id, Institution_Role="Site of action"))
        evtypes.append(dict(Event_ID=ev_id[k], Event_Type=e["typ"], Type_Priority=1))
        for j, t in enumerate(e["types"], 2):
            evtypes.append(dict(Event_ID=ev_id[k], Event_Type=t, Type_Priority=j))
        for j, d in enumerate(e["demands"], 1):
            evdem.append(dict(Event_ID=ev_id[k], Demand_ID=DEMAND_IDS[d], Demand_Priority=j))
        for o, role in e["orgs"]:
            evorg.append(dict(Event_ID=ev_id[k], Organization_ID=ORG_IDS[o][0], Organization_Role=role))
        ckey = e["cluster"] or (("I", ins_id) if ins_id else (("M", mun_id) if mun_id else None))
        if ckey:
            ckey = (e["mov"], ckey)
            clusters.setdefault(ckey, []).append((ev_id[k], e["date"], mun_id, loc_name))
    clrows = []
    for i, (ck, items) in enumerate(sorted(clusters.items(), key=lambda x: min(d for _, d, _, _ in x[1])), 1):
        cid = nid("CLU", i, "CLU")
        clrows.append(dict(Cluster_ID=cid, Movement_ID=None if ck[0] == "UNASSIGNED" else ck[0], Cluster_Name=f"{MUN_BY_ID[items[0][2]]['Municipality_Name'] if items[0][2] else ''}: {items[0][3]}",
                           Municipality_ID=items[0][2], Start_Date=min(d for _, d, _, _ in items), End_Date=max(d for _, d, _, _ in items),
                           Verification_Status="Provisionally documented"))
        cl_ev += [dict(Cluster_ID=cid, Event_ID=x[0]) for x in items]

    def evref(k):
        if k is None:
            return None
        if k not in ev_id:
            B.problems.append(f"{code}: unknown event key {k}")
            return None
        return ev_id[k]

    incrows = [dict(Incident_ID=nid("INC", i, "INC"), Event_ID=evref(x["ev"]), Incident_Date=x["date"], Incident_Type=x["itype"],
                    Incident_Subtype=x["subtype"], Incident_Description=x["desc"], Reported_Initiating_Actor_Category=x["initiator"],
                    Affected_Actor_Category=x["affected"], Attribution_Status=x["attribution"], Disputed_Status=x["disputed"],
                    Verification_Status=x["status"], Notes=f"Source {sref(x['src'])}")
               for i, x in enumerate(B.incidents, 1)]
    introws = [dict(Intervention_ID=nid("INT", i, "INT"), Event_ID=evref(x["ev"]), Intervention_Date=x["date"],
                    Law_Enforcement_Category=x["force"], Intervention_Type=x["itype"], Reported_Reason=x["reason"],
                    Preceding_Circumstances=x["preceding"], Intervention_Description=x["desc"], Immediate_Outcome=x["outcome"],
                    Attribution_Status="As reported", Verification_Status=x["status"], Notes=f"Source {sref(x['src'])}")
               for i, x in enumerate(B.interventions, 1)]
    conrows = [dict(Observation_ID=nid("CON", i, "CON"), Event_ID=evref(x["ev"]),
                    Incident_ID=nid("INC", x["inc"], "INC") if x["inc"] else None, Consequence_Category=x["cat"],
                    Affected_Population=x["pop"], Exact_Value=x["value"], Original_Expression=x["expr"], Unit=x["unit"],
                    Severity=x["severity"], Reporting_Authority=x["authority"], Source_ID=sref(x["src"]),
                    Verification_Status=x["status"], Notes=x["notes"]) for i, x in enumerate(B.consequences, 1)]
    aggrows = [dict(Aggregate_ID=nid("AGG", i, "AGG"), Period_Start=x["start"], Period_End=x["end"], Scope_Type=x["scope_type"],
                    Scope_Name=x["scope"], Measure=x["measure"], Exact_Value=x["value"], Minimum_Value=x["vmin"],
                    Maximum_Value=x["vmax"], Original_Expression=x["expr"], Reporting_Authority=x["authority"],
                    Source_ID=sref(x["src"]), Notes=x["notes"]) for i, x in enumerate(B.aggregates, 1)]
    relrows = [dict(Relationship_ID=nid("REL", i, "REL"), Earlier_Event_ID=evref(x["a"]), Later_Event_ID=evref(x["b"]),
                    Relationship_Type=x["rtype"], Proposed_Mechanism=x["mechanism"], Evidence_Category=x["ecat"],
                    Supporting_Evidence=x["support"], Contradictory_Evidence=x["contra"], Alternative_Explanation=x["alt"],
                    Verification_Status="Provisionally documented") for i, x in enumerate(B.relationships, 1)]
    callrows = [dict(Call_ID=nid("CAL", i, "CAL"), Call_Date=x["date"], Organization_ID=ORG_IDS[x["org"]][0] if x["org"] else None,
                     Speaker=x["speaker"], Channel=x["channel"], Target_Date=x["target"], Content=x["content"], Quotation=x["quote"],
                     Source_ID=sref(x["src"])) for i, x in enumerate(B.calls, 1)]
    resprows = [dict(Response_ID=nid("RSP", i, "RSP"), Response_Date=x["date"], Organization_ID=ORG_IDS[x["org"]][0] if x["org"] else None,
                     Speaker=x["speaker"], Related_Event_ID=evref(x["ev"]), Content=x["content"], Quotation=x["quote"],
                     Source_ID=sref(x["src"])) for i, x in enumerate(B.responses, 1)]
    annrows = []
    for i, x in enumerate(B.announced, 1):
        ins_id = mun_id = None
        if x["ins"]:
            ins_id, err = resolve_institution(*x["ins"])
            if err: B.problems.append(f"{code}/ANN{i}: {err}")
            else: mun_id = INS_BY_ID[ins_id]["Municipality_ID"]
        if not mun_id and x["mun"]:
            mun_id, err = resolve_municipality(x["mun"])
            if err: B.problems.append(f"{code}/ANN{i}: {err}")
        annrows.append(dict(Announced_ID=nid("ANN", i, "ANN"), Announced_Date=x["date"], Planned_Date=x["planned"],
                            Municipality_ID=mun_id, Institution_ID=ins_id, Planned_Action=x["action"], Announcing_Actor=x["actor"],
                            Content=x["content"], Occurrence_Status=x["status"], Source_ID=sref(x["src"]), Notes=x["notes"]))
    partrows = [dict(Estimate_ID=nid("EST", i, "EST"), Event_ID=ev_id[p[0]], Population_Category=p[1], Original_Expression=p[2],
                     Estimating_Authority=p[3], Estimate_Value=p[4] if len(p) > 5 else None,
                     Estimate_Qualifier="qualitative" if (len(p) <= 5 or p[4] is None) else "exact or approximate",
                     Source_ID=sref(p[-1]), Verification_Status="Reported by one identifiable source")
                for i, p in enumerate(B.participation, 1)]
    evdrows, evsrc = [], set()
    for i, (rtype, rkey, field, value, s, q, direct) in enumerate(B.evidence, 1):
        if rtype == "Event":
            rid = ev_id.get(rkey)
            evsrc.add((rid, sref(s)))
        elif rtype == "Incident":
            rid = nid("INC", rkey, "INC")
        else:
            rid = nid("INT", rkey, "INT")
        if q and len(q.split()) > 15:
            B.problems.append(f"{code}: quotation over 15 words ({q[:40]}...)")
        evdrows.append(dict(Evidence_ID=nid("EVD", i, "EVD"), Source_ID=sref(s), Record_Type=rtype, Record_ID=rid,
                            Field_Name=field, Reported_Value=value, Supporting_Quotation=q,
                            Original_Language="en" if q and re.search(r"\b(the|and|was|were|police)\b", q) else "fr",
                            Claim_Type="Reported fact", Evidence_Directness=direct, Verification_Status="Reported",
                            Contradiction_Flag=False))
    srows = [dict(Search_ID=nid("SCH", i, "SCH"), Search_Date=ACCESS, Search_Engine_or_Database="Claude WebSearch",
                  Search_Query=x["query"], Geographical_Scope=x["scope"], Temporal_Scope=x["period"], Results_Examined=x["examined"],
                  Relevant_Results=x["relevant"], New_Events_Identified=x["new"], Notes=x["notes"]) for i, x in enumerate(B.searches, 1)]
    covrows = [dict(Coverage_ID=nid("COV", i, "COV"), Region_Name=x["region"], Department_Name=x["dept"], Academy_Name=x["academy"],
                    Period_Start=x["start"], Period_End=x["end"], Searches_Conducted=x["searches"], Sources_Examined=x["sources"],
                    Events_Identified=x["events"], Coverage_Status=x["status"], Outstanding_Gaps=x["gaps"]) for i, x in enumerate(B.coverage, 1)]
    used = {r for _, _, _, _, r, _, _ in B.evidence} | {x["src"] for x in B.consequences + B.aggregates + B.calls + B.responses + B.announced}
    for k in B.sources:
        if k not in used:
            B.problems.append(f"{code}: source {k} not used")

    tables = dict(Sources=srcrows, Events=evrows, Event_Institutions=evins, Event_Types=evtypes, Event_Demands=evdem,
                  Event_Organizations=evorg, Event_Sources=[dict(Event_ID=a, Source_ID=b, Source_Role="Supports event record") for a, b in sorted(evsrc)],
                  Event_Clusters=clrows, Cluster_Events=cl_ev, Participation_Estimates=partrows, Incidents=incrows,
                  Police_Interventions=introws, Consequence_Observations=conrows, Aggregate_Observations=aggrows,
                  Event_Relationships=relrows, Mobilization_Calls=callrows, Public_Responses=resprows, Announced_Events=annrows,
                  Evidence=evdrows, Search_Log=srows, Coverage_Audit=covrows)
    for name, rows in tables.items():
        write(os.path.join(folder, name + ".csv"), rows, COLS[name])
    return code, tables, list(B.problems)

# ---------------------------------------------------------------------------
# Merge all batches with the pilot; registers; report
# ---------------------------------------------------------------------------
def main():
    os.makedirs(OUT_B, exist_ok=True)
    os.makedirs(OUT_M, exist_ok=True)
    merged = defaultdict(list)
    problems = []
    # pilot first (its own column sets are a subset of COLS)
    for name in COLS:
        p = os.path.join(PILOT, name + ".csv")
        if os.path.exists(p):
            merged[name] += read(p)
    for path in sorted(glob.glob(os.path.join(BATCH_DIR, "*.py"))):
        code, tables, probs = build_batch(path)
        problems += probs
        for name, rows in tables.items():
            merged[name] += rows

    # source deduplication by URL
    seen, remap, crosswalk = {}, {}, []
    dedup = []
    for r in merged["Sources"]:
        u = (r.get("URL") or "").strip().rstrip("/")
        if u and u in seen:
            remap[r["Source_ID"]] = seen[u]
            crosswalk.append(dict(Provisional_ID=r["Source_ID"], Final_ID=seen[u], Merge_Decision="Same URL", Notes=None))
        else:
            seen[u] = r["Source_ID"]
            dedup.append(r)
    merged["Sources"] = dedup
    for name, rows in merged.items():
        for r in rows:
            for c in ("Source_ID", "Original_Source_ID"):
                if r.get(c) in remap:
                    r[c] = remap[r[c]]
            if name in ("Incidents", "Police_Interventions") and r.get("Notes"):
                for a, b in remap.items():
                    r["Notes"] = r["Notes"].replace(a, b)

    # integrity
    ev_ids = {r["Event_ID"] for r in merged["Events"]}
    src_ids = {r["Source_ID"] for r in merged["Sources"]}
    for name in ("Incidents", "Police_Interventions", "Event_Institutions", "Event_Types", "Event_Sources", "Cluster_Events"):
        for r in merged[name]:
            if r.get("Event_ID") and r["Event_ID"] not in ev_ids:
                problems.append(f"orphan {name} row -> {r['Event_ID']}")
    for name in ("Evidence", "Consequence_Observations", "Aggregate_Observations", "Mobilization_Calls", "Public_Responses", "Event_Sources"):
        for r in merged[name]:
            if r.get("Source_ID") and r["Source_ID"] not in src_ids:
                problems.append(f"{name} row with unknown source {r['Source_ID']}")
    supported = {r["Event_ID"] for r in merged["Event_Sources"]} | {r["Record_ID"] for r in merged["Evidence"] if r["Record_Type"] == "Event"}
    for e in ev_ids - supported:
        problems.append(f"event without source: {e}")
    # possible duplicates: same institution and same date in different batches
    by_key = defaultdict(list)
    ins_of = defaultdict(set)
    for r in merged["Event_Institutions"]:
        ins_of[r["Event_ID"]].add(r["Institution_ID"])
    for e in merged["Events"]:
        for i in ins_of.get(e["Event_ID"], {None}):
            by_key[(i, e["Start_Date"], e["Primary_Event_Type"])].append(e["Event_ID"])
    dups = [v for k, v in by_key.items() if k[0] and len(v) > 1]

    # reference tables copied into merged
    for name in ("Movements", "Organizations", "Demands", "Movement_Clusters", "Event_Sequences"):
        p = os.path.join(PILOT, name + ".csv")
        if os.path.exists(p):
            merged[name] = read(p)
    orgs = {r["Organization_ID"]: r for r in merged["Organizations"]}
    for k, (oid, name, abbr, typ, scope) in ORG_IDS.items():
        orgs.setdefault(oid, dict(Organization_ID=oid, Official_Name=name, Abbreviation=abbr, Organization_Type=typ,
                                  Geographical_Scope=scope))
    merged["Organizations"] = [orgs[k] for k in sorted(orgs)]
    dem = {r["Demand_ID"]: r for r in merged["Demands"]}
    for a, b, c, d, e in EXTRA_DEMANDS:
        dem.setdefault(a, dict(Demand_ID=a, Demand_Category=b, Demand_Subcategory=c, Standardized_Description=d, Original_French_Expression=e))
    merged["Demands"] = [dem[k] for k in sorted(dem)]
    merged["ID_Crosswalk"] = crosswalk

    extra_cols = {"Movements": ["Movement_ID", "Movement_Name", "Start_Date", "End_Date", "Geographical_Scope", "Main_Demands",
                                "Movement_Description", "Relationship_to_Student_Mobilization", "Verification_Status", "Notes"],
                  "Organizations": ["Organization_ID", "Official_Name", "Abbreviation", "Organization_Type", "Geographical_Scope",
                                    "Parent_Organization_ID", "Website", "Notes"],
                  "Demands": ["Demand_ID", "Demand_Category", "Demand_Subcategory", "Standardized_Description", "Original_French_Expression", "Notes"],
                  "Movement_Clusters": ["Movement_ID", "Cluster_ID"],
                  "Event_Sequences": ["Sequence_ID", "Event_ID", "Incident_ID", "Intervention_ID", "Sequence_Order", "Date", "Time",
                                      "Time_Precision", "Actor_Category", "Action_Type", "Action_Description", "Affected_Actor_Category",
                                      "Immediate_Response", "Immediate_Consequence", "Verification_Status", "Notes"],
                  "ID_Crosswalk": ["Provisional_ID", "Final_ID", "Merge_Decision", "Notes"]}
    movs = {r["Movement_ID"]: r for r in merged["Movements"]}
    for mid, row in MOVEMENTS.items():
        movs.setdefault(mid, dict(Movement_ID=mid, **row))
    merged["Movements"] = [movs[k] for k in sorted(movs)]
    merged["Movement_Clusters"] = merged["Movement_Clusters"] + [dict(Movement_ID=r["Movement_ID"], Cluster_ID=r["Cluster_ID"])
                                                                for r in merged["Event_Clusters"] if r["Movement_ID"] and r["Cluster_ID"] not in {m["Cluster_ID"] for m in merged["Movement_Clusters"]}]
    for name, rows in merged.items():
        write(os.path.join(OUT_M, name + ".csv"), rows, COLS.get(name) or extra_cols[name])

    # registers
    mun = MUN_BY_ID
    inc_by, int_by = defaultdict(list), defaultdict(list)
    for r in merged["Incidents"]:
        inc_by[r["Event_ID"]].append(r.get("Incident_Subtype") or r.get("Incident_Type"))
    for r in merged["Police_Interventions"]:
        int_by[r["Event_ID"]].append(r["Intervention_Type"])
    part_by = defaultdict(list)
    for r in merged["Participation_Estimates"]:
        part_by[r["Event_ID"]].append(r["Original_Expression"])
    src_by = defaultdict(set)
    for r in merged["Event_Sources"]:
        src_by[r["Event_ID"]].add(r["Source_ID"])
    L = ["# Chronological registers (merged dataset)", "", f"Built {ACCESS}. Window {WINDOW[0]} to {WINDOW[1]}.", "",
         "## Output C. Events", "", "| Event | Date | Academy | Municipality | Location | Type | Cat. | Participation | Police | Incidents | Sources |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for e in sorted(merged["Events"], key=lambda r: (r["Start_Date"], mun.get(r["Municipality_ID"], {}).get("Academy_Name", ""), r["Event_ID"])):
        m = mun.get(e["Municipality_ID"], {})
        L.append(f"| {e['Event_ID']} | {e['Start_Date']} | {m.get('Academy_Name', '')} | {m.get('Municipality_Name', '')} | {e['Location_Name'] or ''} | "
                 f"{e['Primary_Event_Type']} | {e['Student_Relationship_Category']} | {'; '.join(part_by[e['Event_ID']])} | "
                 f"{'; '.join(int_by[e['Event_ID']])} | {'; '.join(inc_by[e['Event_ID']])} | {', '.join(sorted(src_by[e['Event_ID']]))} |")
    L += ["", "## Output D. Incidents and police interventions", "", "| Record | Event | Date | Type | Description | Initiator | Affected | Status |", "|---|---|---|---|---|---|---|---|"]
    rows = [(r.get("Incident_Date") or "", r["Incident_ID"], r["Event_ID"], r.get("Incident_Subtype") or r["Incident_Type"], r["Incident_Description"],
             r["Reported_Initiating_Actor_Category"], r["Affected_Actor_Category"], r["Verification_Status"]) for r in merged["Incidents"]]
    rows += [(r.get("Intervention_Date") or "", r["Intervention_ID"], r["Event_ID"], r["Intervention_Type"], r["Intervention_Description"],
              r["Law_Enforcement_Category"], "", r["Verification_Status"]) for r in merged["Police_Interventions"]]
    for d, *rest in sorted(rows):
        L.append(f"| {rest[0]} | {rest[1]} | {d or 'not reported'} | " + " | ".join(str(x or '') for x in rest[2:]) + " |")
    with open(os.path.join(OUT_M, "registers.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")

    # report
    acad = Counter(mun.get(e["Municipality_ID"], {}).get("Academy_Name", "unknown") for e in merged["Events"])
    week = Counter()
    import datetime as dt
    for e in merged["Events"]:
        d = dt.date.fromisoformat(e["Start_Date"])
        week[(d - dt.timedelta(days=d.weekday())).isoformat()] += 1
    rep = [f"Build {ACCESS}",
           f"Events {len(merged['Events'])}; incidents {len(merged['Incidents'])}; interventions {len(merged['Police_Interventions'])}; "
           f"consequences {len(merged['Consequence_Observations'])}; aggregates {len(merged['Aggregate_Observations'])}; "
           f"sources {len(merged['Sources'])} (after merging {len(crosswalk)} duplicate URLs); evidence {len(merged['Evidence'])}",
           "", "Events by academy:"] + [f"  {k}: {v}" for k, v in sorted(acad.items(), key=lambda x: -x[1])] + \
          ["", "Events by week (Monday):"] + [f"  {k}: {v}" for k, v in sorted(week.items())] + \
          ["", "Possible duplicate events (same institution, date and type):"] + [f"  {v}" for v in dups] + \
          ["", f"Problems ({len(problems)}):"] + [f"  {p}" for p in problems]
    with open(os.path.join(OUT_M, "build_report.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
