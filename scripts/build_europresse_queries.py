#!/usr/bin/env python3
"""Generate Europresse queries that reach the regional press through place and school names.

Reads dataset/Institutions.csv and dataset/Locations.csv (built by build_reference_tables.py) and
dataset/merged/Coverage_Audit.csv, Events.csv, Event_Institutions.csv (built by build_batches.py).
Writes europresse/europresse_queries.csv and europresse/europresse_queries.xlsx.

Design
- One query per department chunk: (place or school names) AND (student OR broader-movement terms) AND (action terms).
- Ordinary municipalities are grouped by department and searched by town name.
- Large cities (8 or more lycées or higher-education sites) are searched by school names within the city,
  plus one city query for the broader movements (vie chère, strikes, unrest), which is what reaches
  local reporting of marches and incidents.
- Each query is kept under MAX_LEN characters; long lists are split into chunks.
- Priority: 1 = large cities; 2 = smaller towns in departments with events already coded; 3 = other towns.
  Within a priority, academies whose coverage is Not searched or Insufficient come first.
Date range is set in the Europresse interface: 17/09/2026 to 26/11/2026.
"""
import csv
import os
import re
import unicodedata
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DS = os.path.join(ROOT, "dataset")
OUT = os.path.join(ROOT, "europresse")
MAX_LEN = 900
MAX_WORDS = 1800  # Europresse limit is 2,000 words per query
BIG_CITY = 8
DATE_FROM, DATE_TO = "17/09/2026", "26/11/2026"

STUDENT = "(lycée* OR lycéen* OR étudiant* OR universit* OR fac OR campus)"
ACTION_S = "(blocus OR bloqu* OR blocage* OR manifest* OR rassemblement* OR occupation OR grève OR incendi* OR interpell*)"
BROAD = '("vie chère" OR "pouvoir d\'achat" OR "gilets jaunes" OR intersyndicale OR "grève interprofessionnelle")'
ACTION_B = "(manifest* OR cortège OR rond-point OR blocage* OR pillage* OR incendi* OR heurts OR interpell* OR émeute*)"
# one combined clause so that a single query reaches both student and broader events
COMBINED = f"(({STUDENT} AND {ACTION_S}) OR ({BROAD} AND {ACTION_B}))"

PREFIXES = [
    "lycée polyvalent privé", "lycée professionnel privé", "lycée technologique privé", "lycée général et technologique privé",
    "lycée général et technologique", "lycée polyvalent", "lycée professionnel agricole", "lycée professionnel", "lycée technologique",
    "lycée général", "lycée agricole", "lycée privé", "lycée des métiers de", "lycée des métiers", "lycée d'enseignement général et technologique",
    "lycée", "cité scolaire", "établissement régional d'enseignement adapté", "lp", "lpo", "lgt",
]
GENERIC = {"", "de", "du", "des", "la", "le", "les", "saint", "sainte", "notre dame", "polyvalent", "professionnel", "privé", "agricole"}


def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


LEAD = {"général", "generale", "générale", "et", "technologique", "régional", "regional", "hôtelier", "privé", "privée", "technique",
        "polyvalent", "professionnel", "agricole", "international", "internationale", "des", "métiers", "de", "du", "la", "le", "les",
        "l'", "d'", "municipal", "départemental", "climatique", "expérimental", "autogéré", "horticole", "maritime"}


def school_label(name, alt=""):
    """Short searchable label: the proper name of a lycée, or a usable short name for higher education."""
    if alt:
        alts = [a.strip() for a in alt.split("|") if len(a.strip()) >= 6]
        if alts and len(name) > 40:
            return min(alts, key=len)
    n = name.strip()
    low = n.lower()
    for p in PREFIXES:
        if low.startswith(p + " "):
            n = n[len(p) + 1:]
            break
    n = re.sub(r"\s*[-(].*?(campus|site|annexe).*$", "", n, flags=re.I)
    n = n.replace("-", " ").replace("’", "'")
    n = re.sub(r"\s+", " ", n).strip(" ,.")
    toks = n.split(" ")
    while toks and (toks[0].lower() in LEAD or toks[0].lower().startswith(("l'", "d'")) and len(toks) > 1 and toks[0].lower() in ("l'", "d'")):
        toks = toks[1:]
    n = " ".join(toks)
    return "" if len(n) > 60 else n


def quote(term):
    term = term.replace('"', "")
    return f'"{term}"' if (" " in term or "'" in term or "-" in term) else term


def chunk_terms(terms, budget):
    chunks, cur, size = [], [], 0
    for t in terms:
        add = len(t) + 4
        if cur and size + add > budget:
            chunks.append(cur)
            cur, size = [], 0
        cur.append(t)
        size += add
    if cur:
        chunks.append(cur)
    return chunks


def main():
    os.makedirs(OUT, exist_ok=True)
    locs = {r["Municipality_ID"]: r for r in read(os.path.join(DS, "Locations.csv"))}
    ins = read(os.path.join(DS, "Institutions.csv"))
    main_types = {"Lycée", "EREA", "Université", "Grand établissement", "École", "Autre établissement"}
    def keep(r):
        if r["Municipality_ID"] not in locs or r["Institution_Type"] not in main_types:
            return False
        n = r["Official_Name"].strip()
        if r["Institution_Type"] == "Lycée":  # registry 'Lycée' rows include private vocational schools; keep real lycées
            return n.lower().startswith(("lycée", "cité scolaire")) and "(LP PR HC)" not in n
        return True
    ins = [r for r in ins if keep(r)]

    # coverage and events per department
    merged = os.path.join(DS, "merged")
    cov = read(os.path.join(merged, "Coverage_Audit.csv")) if os.path.exists(os.path.join(merged, "Coverage_Audit.csv")) else []
    acad_status = {}
    rank = {"Not searched": 0, "Insufficient": 1, "Partial": 2, "Complete": 3}
    for r in cov:
        a = (r.get("Academy_Name") or "").strip()
        if a and a != "All":
            s = r.get("Coverage_Status") or "Not searched"
            acad_status[a] = min(acad_status.get(a, s), s, key=lambda x: rank.get(x, 0))
    ev_by_dep = Counter()
    if os.path.exists(os.path.join(merged, "Events.csv")):
        for e in read(os.path.join(merged, "Events.csv")):
            m = locs.get(e["Municipality_ID"])
            if m:
                ev_by_dep[m["Department_Code"]] += 1

    # group by municipality name within a department, so that Paris, Lyon and Marseille arrondissements form one city
    by_mun = defaultdict(list)
    first_loc = {}
    for r in ins:
        L = locs[r["Municipality_ID"]]
        city = re.sub(r"\s+\d+(e|er)\s+Arrondissement$", "", L["Municipality_Name"])
        key = (L["Department_Code"], city)
        by_mun[key].append(r)
        first_loc.setdefault(key, dict(L, Municipality_Name=city))
    locs_by_key = first_loc
    by_dep = defaultdict(list)
    for key in by_mun:
        by_dep[key[0]].append(key)

    def words(q):
        return len(re.findall(r"[^\s()\"]+", q))

    def school_terms(m):
        labels = sorted({school_label(r["Official_Name"], r.get("Alternative_Name") or "") for r in by_mun[m]} - {""})
        return [quote(l) for l in labels if strip_accents(l.lower()) not in GENERIC and len(l) > 3
                and not l.lower().startswith(("de ", "des ", "du ", "d'")) and (" " in l or len(l) > 4)
                and l.lower() not in ("provence", "viste", "floride", "montessori")]

    # one or a few queries per academy: components joined by OR, packed under the Europresse limit
    # (2,000 words per query; MAX_WORDS keeps a margin). Components:
    #   T: (towns) AND COMBINED                       smaller towns, student or broader-movement articles
    #   S: (city AND (schools) AND ACTION_S)          large cities, school-level articles
    #   B: ((large cities) AND BROAD AND ACTION_B)    large cities, broader movements
    # Paris, Lyon and Marseille broader-movement components are kept as separate queries (large result sets).
    by_acad = defaultdict(list)
    for key in by_mun:
        by_acad[locs_by_key[key]["Academy_Name"]].append(key)
    rows = []
    t_overhead = words(COMBINED) + 4
    for acad in sorted(by_acad):
        keys = sorted(by_acad[acad], key=lambda k: (locs_by_key[k]["Department_Code"], locs_by_key[k]["Municipality_Name"]))
        status = acad_status.get(acad, "Not searched")
        deps = sorted({locs_by_key[k]["Department_Code"] for k in keys})
        ev = sum(ev_by_dep.get(d, 0) for d in deps)
        region = locs_by_key[keys[0]]["Region_Name"]
        big = [k for k in keys if len(by_mun[k]) >= BIG_CITY]
        small = [k for k in keys if k not in big]
        comps = []  # (kind, scope, clause)
        towns = [quote(locs_by_key[k]["Municipality_Name"]) for k in small]
        cur = []
        for t in towns:
            if cur and words(" OR ".join(cur + [t])) + t_overhead > MAX_WORDS - 50:
                comps.append(("Towns", ", ".join(x.strip('"') for x in cur), f"(({' OR '.join(cur)}) AND {COMBINED})"))
                cur = []
            cur.append(t)
        if cur:
            comps.append(("Towns", ", ".join(x.strip('"') for x in cur), f"(({' OR '.join(cur)}) AND {COMBINED})"))
        for k in big:
            city = locs_by_key[k]["Municipality_Name"]
            st = school_terms(k)
            budget = MAX_WORDS - 50 - words(ACTION_S) - words(city) - 4
            chunk = []
            for t in st:
                if chunk and words(" OR ".join(chunk + [t])) > budget:
                    comps.append((f"Schools in {city}", ", ".join(x.strip('"') for x in chunk), f"({quote(city)} AND ({' OR '.join(chunk)}) AND {ACTION_S})"))
                    chunk = []
                chunk.append(t)
            if chunk:
                comps.append((f"Schools in {city}", ", ".join(x.strip('"') for x in chunk), f"({quote(city)} AND ({' OR '.join(chunk)}) AND {ACTION_S})"))
        heavy = {"Paris", "Lyon", "Marseille"}
        bigc = [locs_by_key[k]["Municipality_Name"] for k in big]
        for c in [c for c in bigc if c in heavy]:
            rows.append(dict(Academy=acad, Region=region, Departments=", ".join(deps), Coverage_Status=status, Events_Coded=ev,
                             Scope_Type=f"Broader movements in {c} (large: export by month if needed)", Scope=c,
                             Query=f"{quote(c)} AND {BROAD} AND {ACTION_B}"))
        rest = [c for c in bigc if c not in heavy]
        if rest:
            comps.append(("Broader movements in large cities", ", ".join(rest), f"(({' OR '.join(quote(c) for c in rest)}) AND {BROAD} AND {ACTION_B})"))
        # pack components
        packs, cur, cw = [], [], 0
        for comp in comps:
            w = words(comp[2]) + 1
            if cur and cw + w > MAX_WORDS:
                packs.append(cur)
                cur, cw = [], 0
            cur.append(comp)
            cw += w
        if cur:
            packs.append(cur)
        for p in packs:
            rows.append(dict(Academy=acad, Region=region, Departments=", ".join(deps), Coverage_Status=status, Events_Coded=ev,
                             Scope_Type=" + ".join(sorted({c[0].split(" in ")[0] for c in p})),
                             Scope=" | ".join(f"{c[0]}: {c[1]}" for c in p), Query=" OR ".join(c[2] for c in p)))
    rows.sort(key=lambda r: (rank.get(r["Coverage_Status"], 0), r["Academy"], r["Scope_Type"]))
    out = []
    for n, r in enumerate(rows, 1):
        out.append(dict(Query_ID=f"EQ_{n:03d}", Academy=r["Academy"], Region=r["Region"], Departments=r["Departments"],
                        Coverage_Status=r["Coverage_Status"], Events_Coded_In_Academy=r["Events_Coded"], Scope_Type=r["Scope_Type"],
                        Scope=r["Scope"], Query=r["Query"], Query_Words=words(r["Query"]), Query_Length=len(r["Query"]),
                        Date_From=DATE_FROM, Date_To=DATE_TO, Status="To run", Results_Count="", Export_File="", Notes=""))
    cols = list(out[0].keys())
    with open(os.path.join(OUT, "europresse_queries.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)

    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = "Queries"
    ws.append(cols)
    for r in out:
        ws.append([r[c] for c in cols])
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F3A5F")
    widths = dict(Query_ID=10, Priority=8, Academy=16, Region=20, Department_Code=8, Department=18, Coverage_Status=13,
                  Events_Coded_In_Department=10, Scope_Type=26, Scope=40, Query=90, Query_Length=8, Date_From=11, Date_To=11,
                  Status=10, Results_Count=10, Export_File=24, Notes=30)
    for i, c in enumerate(cols, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = widths.get(c, 12)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=c.column_letter in ("H", "I"), vertical="top")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions
    info = wb.create_sheet("How to use")
    for line in (
        "Set the date range to 17/09/2026 to 26/11/2026 (or the full range; the coding keeps only the study window) in Europresse advanced search; leave sources on all French press.",
        "Paste the Query column as it is (each query is under 2,000 words). Run top to bottom; academies with weaker coverage come first.",
        "Broader-movement queries for Paris, Lyon, Marseille, Toulouse, Bordeaux and Lille will be large: run them per anchor week (17 Oct, 31 Oct, 5 Nov) if the export limit is reached.",
        "If a query returns more articles than one export allows, split it by month (Sept-Oct, then Nov) and note it in Notes.",
        "Select all results, export as one PDF and save into Social_Movement/europresse/exports/ named after the Query_ID, e.g. EQ_001.pdf (or EQ_001_a.pdf, EQ_001_b.pdf if split).",
        "Fill Status (Done, Split, Error), Results_Count and Export_File; the coding pipeline matches exports to queries by Query_ID.",
        "If Europresse rejects a query (length or syntax), shorten the place list and note it; truncation uses * and phrases use double quotes.",
        "Test once whether a hyphenated name matches with spaces (Saint Denis vs Saint-Denis); queries use the spaced form.",
    ):
        info.append([line])
    info.column_dimensions["A"].width = 140
    wb.save(os.path.join(OUT, "europresse_queries.xlsx"))

    print(f"{len(out)} queries; max words {max(r['Query_Words'] for r in out)}; max length {max(r['Query_Length'] for r in out)}")
    print(Counter(r["Academy"] for r in out).most_common())


if __name__ == "__main__":
    main()
