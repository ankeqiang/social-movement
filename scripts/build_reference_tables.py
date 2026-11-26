#!/usr/bin/env python3
"""
build_reference_tables.py

Builds the reference tables of the student-mobilization dataset
(France, 17 September - 25 November 2026) from two official registries:

  - Annuaire de l'education (fr-en-annuaire-education.csv), lycees and EREA
  - Principaux etablissements d'enseignement superieur
    (fr-esr-principaux-etablissements-enseignement-superieur.csv)

Outputs (UTF-8 CSV, in ./dataset/):
  Locations.csv      one row per metropolitan municipality hosting an institution
  Institutions.csv   one row per physical institution record (site level)
  Sources.csv        the two registries, as SRC_00001 and SRC_00002
  reference_build_report.txt   counts and checks

Scope: metropolitan France only (mainland and Corsica).
Run from the Social_Movement folder:  python3 scripts/build_reference_tables.py
"""

import math
import os
import sys
from datetime import date

import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANNUAIRE = os.path.join(BASE, "fr-en-annuaire-education.csv")
ESR = os.path.join(BASE, "fr-esr-principaux-etablissements-enseignement-superieur.csv")
OUT = os.path.join(BASE, "dataset")
ACCESS_DATE = date.today().isoformat()

SRC_ANNUAIRE = "SRC_00001"
SRC_ESR = "SRC_00002"

# Same-site threshold: a section or multi-site record within this distance
# of its parent is treated as the same physical site.
SAME_SITE_METRES = 150

PRECISION_MAP = {
    "Numéro de rue": "address",
    "PLAQUE_ADRESSE": "address",
    "Parfaite": "address",
    "Correcte": "address",
    "BATIMENT": "building",
    "ENTREE PRINCIPALE": "building",
    "CENTRE_PARCELLE": "parcel",
    "CENTRE_PARCELLE_PROJETE": "parcel",
    "Rue": "street",
    "Lieu-dit": "locality",
    "ZONE_ADRESSAGE": "locality",
    "Ville": "municipality",
    "COMMUNE": "municipality",
    "NE SAIT PAS": "unknown",
}


def norm_dept(code):
    """'001' -> '01', '02A' -> '2A', 'D045' -> '45', 'D02B' -> '2B'."""
    if code is None or (isinstance(code, float) and math.isnan(code)):
        return None
    c = str(code).strip().upper().lstrip("D")
    if c.endswith("A") or c.endswith("B"):
        return c[-2:] if c[-2:] in ("2A", "2B") else c
    c = c.lstrip("0")
    return c.zfill(2) if len(c) <= 2 else c


def is_metropolitan(dept):
    if dept is None:
        return False
    if dept in ("2A", "2B"):
        return True
    return dept.isdigit() and 1 <= int(dept) <= 95


def haversine_m(lat1, lon1, lat2, lon2):
    if any(pd.isna(v) for v in (lat1, lon1, lat2, lon2)):
        return None
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def clean(s):
    if s is None or (isinstance(s, float) and math.isnan(s)):
        return None
    s = " ".join(str(s).split())
    return s or None


def join_address(*parts):
    vals = [clean(p) for p in parts]
    vals = [v for v in vals if v]
    return ", ".join(vals) if vals else None


# --------------------------------------------------------------------------
# 1. Lycees and EREA from the Annuaire
# --------------------------------------------------------------------------
def load_secondary():
    a = pd.read_csv(ANNUAIRE, sep=";", dtype=str, encoding="utf-8-sig")
    a = a[a["Type_etablissement"].isin(["Lycée", "EREA"])].copy()
    a["dept"] = a["Code_departement"].map(norm_dept)
    a = a[a["dept"].map(is_metropolitan)].copy()
    a = a[a["etat"] == "OUVERT"].copy()
    a["lat"] = pd.to_numeric(a["latitude"], errors="coerce")
    a["lon"] = pd.to_numeric(a["longitude"], errors="coerce")
    a = a.sort_values(["Identifiant_de_l_etablissement", "Nom_etablissement",
                       "Adresse_1"], na_position="last").reset_index(drop=True)

    rows = []
    for _, r in a.iterrows():
        nature = clean(r["libelle_nature"])
        rattach = clean(r["type_rattachement_etablissement_mere"])
        if r["Type_etablissement"] == "EREA":
            itype = "EREA"
        elif rattach == "FILIERE OU DEPARTEMENT OU SECTION":
            itype = "Lycée section"
        elif rattach == "ANNEXE GEOGRAPHIQUE":
            itype = "Lycée annex"
        else:
            itype = "Lycée"
        rows.append({
            "uai": r["Identifiant_de_l_etablissement"],
            "Official_Name": clean(r["Nom_etablissement"]),
            "Alternative_Name": None,
            "Institution_Type": itype,
            "Institution_Nature": nature,
            "Public_Private": clean(r["Statut_public_prive"]),
            "Supervising_Ministry": clean(r["ministere_tutelle"]),
            "Parent_UAI": clean(r["etablissement_mere"]),
            "Attachment_Type": rattach,
            "Campus_Name": None,
            "insee": clean(r["Code_commune"]),
            "commune": clean(r["Nom_commune"]),
            "dept": r["dept"],
            "dept_name": clean(r["Libelle_departement"]),
            "region_code": clean(r["Code_region"]),
            "region_name": clean(r["Libelle_region"]),
            "academy": clean(r["Libelle_academie"]),
            "Address": join_address(r["Adresse_1"], r["Adresse_2"], r["Adresse_3"]),
            "Latitude": r["lat"],
            "Longitude": r["lon"],
            "Geolocation_Precision": PRECISION_MAP.get(clean(r["precision_localisation"]), "unknown"),
            "Geolocation_Source": SRC_ANNUAIRE if pd.notna(r["lat"]) else None,
            "Institution_Website": clean(r["Web"]),
            "Opening_Date": clean(r["date_ouverture"]),
            "Source_ID": SRC_ANNUAIRE,
        })
    return pd.DataFrame(rows), a


# --------------------------------------------------------------------------
# 2. Higher education from the ESR registry (head-office level)
# --------------------------------------------------------------------------
def load_higher():
    e = pd.read_csv(ESR, sep=";", dtype=str, encoding="utf-8-sig")
    e["dept"] = e["Code département"].map(norm_dept)
    e = e[e["dept"].map(is_metropolitan)].copy()
    e = e.sort_values(["uai - identifiant", "libellé"]).reset_index(drop=True)

    rows = []
    for _, r in e.iterrows():
        lat = lon = None
        g = clean(r["géolocalisation"])
        if g and "," in g:
            try:
                lat, lon = (float(x) for x in g.split(",")[:2])
            except ValueError:
                lat = lon = None
        alt = [clean(r["sigle"]), clean(r["nom court"]), clean(r["libellé"])]
        official = clean(r["uo_lib_officiel"]) or clean(r["libellé"])
        alt = [x for x in dict.fromkeys(alt) if x and x != official]
        rows.append({
            "uai": clean(r["uai - identifiant"]),
            "Official_Name": official,
            "Alternative_Name": " | ".join(alt) if alt else None,
            "Institution_Type": clean(r["type d'établissement"]),
            "Institution_Nature": clean(r["typologie d'universités et assimilés"]),
            "Public_Private": clean(r["secteur d'établissement"]),
            "Supervising_Ministry": None,
            "Parent_UAI": None,
            "Attachment_Type": None,
            "Campus_Name": None,
            "insee": clean(r["Code commune"]),
            "commune": clean(r["Commune"]),
            "dept": r["dept"],
            "dept_name": clean(r["Département"]),
            "region_code": clean(r["Code région"]),
            "region_name": clean(r["Région"]),
            "academy": clean(r["Académie"]),
            "Address": join_address(r["Adresse"], r["Lieu dit"],
                                    " ".join(x for x in [clean(r["Code postal"]), clean(r["Localité"])] if x)),
            "Latitude": lat,
            "Longitude": lon,
            "Geolocation_Precision": "head office" if lat is not None else "unknown",
            "Geolocation_Source": SRC_ESR if lat is not None else None,
            "Institution_Website": clean(r["site internet"]),
            "Opening_Date": clean(r["date_creation"]),
            "Source_ID": SRC_ESR,
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 3. Assemble, assign IDs, group physical sites
# --------------------------------------------------------------------------
def main():
    for f in (ANNUAIRE, ESR):
        if not os.path.exists(f):
            sys.exit(f"Missing input file: {f}")
    os.makedirs(OUT, exist_ok=True)

    sec, raw_sec = load_secondary()
    hig = load_higher()
    sec["Sector"] = "secondary"
    hig["Sector"] = "higher"
    inst = pd.concat([sec, hig], ignore_index=True)

    # Locations: one row per municipality, sorted by INSEE code
    loc = (inst.dropna(subset=["insee"])
               .groupby("insee", as_index=False)
               .agg(Municipality_Name=("commune", "first"),
                    Department_Code=("dept", "first"),
                    Department_Name=("dept_name", "first"),
                    Region_Code=("region_code", "first"),
                    Region_Name=("region_name", "first"),
                    Academy_Name=("academy", lambda s: s.dropna().mode().iloc[0] if s.dropna().size else None))
               .sort_values("insee").reset_index(drop=True))
    loc.insert(0, "Municipality_ID", [f"MUN_{i:05d}" for i in range(1, len(loc) + 1)])
    loc = loc.rename(columns={"insee": "INSEE_Code"})
    loc["Latitude"] = None
    loc["Longitude"] = None
    loc["Coordinate_Source"] = None
    loc = loc[["Municipality_ID", "Municipality_Name", "INSEE_Code", "Department_Code",
               "Department_Name", "Region_Code", "Region_Name", "Academy_Name",
               "Latitude", "Longitude", "Coordinate_Source"]]
    mun_of = dict(zip(loc["INSEE_Code"], loc["Municipality_ID"]))

    # Institution IDs: secondary first (sorted by UAI), then higher education
    inst["Institution_ID"] = [f"INS_{i:05d}" for i in range(1, len(inst) + 1)]
    inst["Municipality_ID"] = inst["insee"].map(mun_of)

    # Parent links: section/annex -> the parent UAI's main record
    main_of_uai = {}
    for _, r in inst.iterrows():
        if r["uai"] and (r["Institution_Type"] in ("Lycée", "EREA") or r["Sector"] == "higher"):
            main_of_uai.setdefault(r["uai"], r["Institution_ID"])
    for _, r in inst.iterrows():  # fallback: any record for a UAI
        main_of_uai.setdefault(r["uai"], r["Institution_ID"])
    inst["Parent_Institution_ID"] = inst["Parent_UAI"].map(main_of_uai)

    # Multi-site UAIs: same UAI on several records
    dup_counts = inst.groupby("uai")["uai"].transform("size")
    inst["Multi_Site_UAI"] = dup_counts > 1

    # Physical sites: a section or annex within SAME_SITE_METRES of its parent
    # shares the parent's site; every other record is its own site.
    by_id = inst.set_index("Institution_ID")
    site_of = {}
    dist_note = {}
    for _, r in inst.iterrows():
        pid = r["Parent_Institution_ID"]
        if isinstance(pid, str) and pid != r["Institution_ID"]:
            p = by_id.loc[pid]
            d = haversine_m(r["Latitude"], r["Longitude"], p["Latitude"], p["Longitude"])
            dist_note[r["Institution_ID"]] = d
            if d is not None and d <= SAME_SITE_METRES:
                site_of[r["Institution_ID"]] = pid
                continue
        site_of[r["Institution_ID"]] = r["Institution_ID"]
    # resolve chains
    def root(i):
        seen = set()
        while site_of[i] != i and i not in seen:
            seen.add(i)
            i = site_of[i]
        return i
    roots = {i: root(i) for i in site_of}
    site_ids = {rt: f"SIT_{n:05d}" for n, rt in enumerate(sorted(set(roots.values())), 1)}
    inst["Site_ID"] = inst["Institution_ID"].map(lambda i: site_ids[roots[i]])

    def note(r):
        parts = []
        if r["Sector"] == "higher":
            parts.append("Registry gives head-office location only; campuses to be added as child records when documented.")
        if r["Multi_Site_UAI"]:
            parts.append("UAI shared by several sites in the Annuaire.")
        d = dist_note.get(r["Institution_ID"])
        if d is not None:
            parts.append(f"Distance to parent record: {d:.0f} m.")
        if isinstance(r["Parent_UAI"], str) and pd.isna(r["Parent_Institution_ID"]):
            parts.append(f"Parent UAI {r['Parent_UAI']} not found among metropolitan open records.")
        return " ".join(parts) or None
    inst["Notes"] = inst.apply(note, axis=1)
    inst["Verification_Status"] = "Directly documented by one identifiable source"
    inst = inst.rename(columns={"uai": "Official_Institution_Code"})

    cols = ["Institution_ID", "Official_Name", "Alternative_Name", "Institution_Type",
            "Official_Institution_Code", "Campus_Name", "Municipality_ID", "Address",
            "Latitude", "Longitude", "Institution_Website", "Verification_Status", "Notes",
            # extensions to the protocol's Table 5
            "Sector", "Institution_Nature", "Public_Private", "Supervising_Ministry",
            "Parent_Institution_ID", "Attachment_Type", "Site_ID", "Multi_Site_UAI",
            "Geolocation_Precision", "Geolocation_Source", "Opening_Date", "Source_ID"]
    inst = inst[cols]

    src = pd.DataFrame([
        {"Source_ID": SRC_ANNUAIRE, "Source_Type": "Official registry",
         "Publication_Name": "Ministère de l'Éducation nationale, data.education.gouv.fr",
         "Article_Title": "Annuaire de l'éducation (fr-en-annuaire-education)",
         "Author": "Ministère de l'Éducation nationale", "Publication_Date": "2026-11-25",
         "Update_Date": "2026-11-25",
         "URL": "https://data.education.gouv.fr/explore/dataset/fr-en-annuaire-education/",
         "Access_Date": ACCESS_DATE, "Original_Source_ID": None, "Agency_Dispatch": None,
         "Geographical_Coverage": "France", "Access_Status": "Full dataset downloaded",
         "Notes": "Export of 25 Nov 2026 (date_maj_ligne). Lycée and EREA records used."},
        {"Source_ID": SRC_ESR, "Source_Type": "Official registry",
         "Publication_Name": "Ministère de l'Enseignement supérieur, data.enseignementsup-recherche.gouv.fr",
         "Article_Title": "Principaux établissements d'enseignement supérieur",
         "Author": "Ministère de l'Enseignement supérieur et de la Recherche", "Publication_Date": None,
         "Update_Date": None,
         "URL": "https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/",
         "Access_Date": ACCESS_DATE, "Original_Source_ID": None, "Agency_Dispatch": None,
         "Geographical_Coverage": "France", "Access_Status": "Full dataset downloaded",
         "Notes": "Head-office level only; no campus breakdown."},
    ])

    loc.to_csv(os.path.join(OUT, "Locations.csv"), index=False, encoding="utf-8")
    inst.to_csv(os.path.join(OUT, "Institutions.csv"), index=False, encoding="utf-8")
    src.to_csv(os.path.join(OUT, "Sources.csv"), index=False, encoding="utf-8")

    # Report
    sec_i = inst[inst["Sector"] == "secondary"]
    lines = [
        f"Build date: {ACCESS_DATE}",
        f"Municipalities: {len(loc)}",
        f"Academies: {loc['Academy_Name'].nunique()} -> {sorted(loc['Academy_Name'].dropna().unique())}",
        f"Institution records: {len(inst)} (secondary {len(sec_i)}, higher {len(inst) - len(sec_i)})",
        "Secondary by type:",
        sec_i["Institution_Type"].value_counts().to_string(),
        f"Secondary physical sites (Site_ID): {sec_i['Site_ID'].nunique()}",
        f"Main lycées (type Lycée, excluding sections and annexes): {(sec_i['Institution_Type'] == 'Lycée').sum()}",
        f"Records sharing a UAI: {int(inst['Multi_Site_UAI'].sum())}",
        f"Sections/annexes without a matched parent: {int((inst['Attachment_Type'].notna() & inst['Parent_Institution_ID'].isna()).sum())}",
        f"Sections merged into parent site (<= {SAME_SITE_METRES} m): {int(((inst['Institution_Type'] == 'Lycée section') & (inst['Site_ID'] == inst['Parent_Institution_ID'].map(dict(zip(inst['Institution_ID'], inst['Site_ID']))))).sum())}",
        f"Records without coordinates: {int(inst['Latitude'].isna().sum())}",
        "Geolocation precision:",
        inst["Geolocation_Precision"].value_counts().to_string(),
        "Higher education by type:",
        inst[inst["Sector"] == "higher"]["Institution_Type"].value_counts().to_string(),
        "Secondary records by academy:",
        sec_i.merge(loc[["Municipality_ID", "Academy_Name"]], on="Municipality_ID")["Academy_Name"].value_counts().to_string(),
    ]
    with open(os.path.join(OUT, "reference_build_report.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
