# Social movement: French lycée and university mobilizations, autumn 2026

A source-based relational dataset of the lycée and university mobilizations in metropolitan France from 17 September 2026, and of the broader protests they joined or overlapped with: the vie chère Saturdays, the interprofessional strike days, road blockades, riots and looting.

Every event, incident, police intervention and consequence is tied to at least one identified source and to a short verbatim quotation (15 words or fewer). City-level demonstrations and every blockade or incident that a source names are coded as events. Figures that sources give only in aggregate (department, academy or national totals) are kept as aggregate observations.

Principal investigator: Christian Henriot, Aix-Marseille University (IrAsia, UMR 7306).

Status: work in progress. Coverage is uneven across academies and the dataset should not yet be used for counts.

## Repository structure

**Documentation**

- `CODEBOOK.md`: definitions of all tables and fields, student relationship categories (A to D), the typology of collective action (DEM, RAL, SBL, UBL, OCC, STR, RBL, CAM, RIOT) and ID conventions.
- `PILOT_REPORT.md`: method and results of the pilot on the Créteil academy.
- `EXPANSION_REPORT.md`: national and regional expansion, including the broader mobilizations.

**`batches/`: the coding**

One Python file per survey round or region (for example `NAT.py` national, `AIX.py` Aix-Marseille, `VIE.py` vie chère movement, `WEB3.py` regional press). Each file declares sources, events, incidents, police interventions, consequences, aggregate figures, public responses, mobilization calls and search-log entries with short helper calls. Corrections are made here, never in the output tables.

**`scripts/`: processing**

- `build_reference_tables.py`: builds `dataset/Institutions.csv` and `dataset/Locations.csv` from the national open-data directories.
- `build_pilot_creteil.py`: builds the pilot dataset.
- `build_batches.py`: reads every batch, validates it (institution codes, quotation length, unused sources, vocabularies), assigns stable IDs and writes the merged dataset with a build report.
- `build_europresse_queries.py`: generates the Europresse search queries.
- `parse_europresse.py`, `parse_result_list.py`: read Europresse exports and pasted result lists (local use only; see below).

**`dataset/`: outputs**

- `Institutions.csv`, `Locations.csv`, `Sources.csv`: reference tables (lycées and higher-education institutions with UAI codes; municipalities, departments, academies).
- `pilot_creteil/`: the pilot dataset as produced.
- `batches/<CODE>/`: tables for each batch.
- `merged/`: the current dataset, 27 linked CSV tables (Events, Event_Institutions, Event_Sources, Evidence, Incidents, Police_Interventions, Consequence_Observations, Aggregate_Observations, Participation_Estimates, Movements, Event_Clusters, Public_Responses, Mobilization_Calls, Search_Log, Coverage_Audit, ID_Crosswalk and others), with `build_report.txt` and `registers.md`.

**`europresse/`**

Only the query files are published. Exports, article texts and result lists from Europresse are licensed (CEDROM) and are kept locally.

## Rebuilding the dataset

Requirements: Python 3.10 or later and pandas (`pymupdf` only for parsing Europresse exports).

1. Download the two open-data directories as CSV into the repository root:
   - Annuaire de l'éducation: https://data.education.gouv.fr/explore/dataset/fr-en-annuaire-education/
   - Principaux établissements d'enseignement supérieur: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/
2. `python3 scripts/build_reference_tables.py`
3. `python3 scripts/build_pilot_creteil.py`
4. `python3 -I scripts/build_batches.py`

The build report lists events by academy and by week, possible duplicates and any validation problems.

## Licence

- Code (`scripts/`, `batches/`): MIT License, see `LICENSE`.
- Data and documentation (`dataset/`, `europresse/epr_sources.csv`, the query files, README, codebook and reports): CC BY 4.0, see `LICENSE-DATA`.

Please cite as: Henriot, Christian. 2026. Social movement: French lycée and university mobilizations, autumn 2026 (dataset). https://github.com/ankeqiang/social-movement

## Sources and quotations

Sources are press articles, agency dispatches, regional television websites, official statements and court decisions. Quotations are limited to short excerpts needed to document each coded fact; full texts are not reproduced. URLs point to the original publications.
