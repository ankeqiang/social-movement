# Codebook: French student mobilizations, 17 September to 25 November 2026

Version 0.1, locked after the Phase 0 pilot (académie de Créteil, 17 to 30 September 2026). Changes after this point are recorded in the change log at the end.

## 1. General conventions

- Field names, analytical categories and summaries in English; institution and organisation names, slogans and quotations in their original language.
- Dates in ISO format (YYYY-MM-DD). Times in local French time; free values such as "morning" are allowed when no clock time is reported.
- Coordinates in decimal degrees, WGS 84. Event coordinates are copied from the Institutions table when the event takes place at an institution; they are never estimated.
- Empty cells mean null. The reason for a null value is given by the Verification_Status of the record or by an Evidence row. Zero is written only when a source explicitly reports zero.
- UTF-8 encoding throughout.

## 2. Identifiers

Reference tables use permanent IDs: MUN_nnnnn (municipality), INS_nnnnn (institution record), SIT_nnnnn (physical site), MOV_nnnnn (movement), ORG_nnnnn (organisation), DEM_nnnnn (demand).

Research batches use provisional IDs with a batch code: EVT_CRE_nnnnn, CLU_CRE_nnnnn, INC_CRE_nnnnn, INT_CRE_nnnnn, SRC_CRE_nnnnn, EVD_CRE_nnnnn and so on. Batch codes are the first three letters of the academy (CRE Créteil, PAR Paris, VER Versailles, LIL Lille, and so on); the national chronology batch uses NAT. Phase 5 assigns final IDs and writes an ID_Crosswalk table (Provisional_ID, Final_ID, Merge_Decision, Notes). Provisional IDs are never reused.

## 3. Controlled vocabularies

### 3.1 Primary_Event_Type and Event_Type

| Code | Meaning | Note |
|---|---|---|
| DEM | Street demonstration | Moving march |
| RAL | Protest rally | Static gathering, including outside a school when no blockade is reported |
| SBL | School blockade | Entrances physically obstructed, or the source uses "blocus"/"blocage" |
| UBL | University blockade | |
| OCC | Occupation of premises | Participants inside the building |
| STR | Student strike | Collective refusal to attend class, without blockade |
| TST | Staff strike | Added in pilot. Only when linked to a student mobilization (Category B) |
| RBL | Road blockade | |
| CAM | Campus protest gathering | |
| RIOT | Riot or urban unrest | Only when sources describe sustained collective violence beyond the protest itself; never for an isolated incident |

### 3.2 Student_Relationship_Category

A student-initiated; B joint (students with staff, parents, unions or parties); C broader mobilization with documented student participation; D related contextual mobilization (relevance must be stated in Notes).

### 3.3 Date_Precision

day; day (disputed); week (the event happened within the Start_Date to End_Date range but the day is unknown); month; unknown.

### 3.4 Verification_Status (all record tables)

Independently corroborated (two sources not derived from the same dispatch, photo or statement); Directly documented by one identifiable source (eyewitness, journalist on site, official confirmation); Reported by one identifiable source (second-hand); Provisionally documented; Disputed; Unverified.

### 3.5 Actor categories (incidents, interventions, sequences)

High school students; University students; Students, unspecified; Other demonstrators; Teachers and educational staff; Parents; Police; Police (CRS); Gendarmerie; Other law enforcement personnel; Counter-demonstrators; Unidentified individuals; Third parties (journalists, passers-by, shopkeepers); Unknown. "Parents" and "Police (CRS)" were added in the pilot.

### 3.6 Incident_Type and Incident_Subtype

Physical violence and confrontations (Physical assault; Confrontation with police; Confrontation with other persons; Throwing of projectiles; Throwing of projectiles (mortar fireworks); Use of physical force; Assault and insults against journalists).
Police interventions (used in Incidents only when the police action itself is the incident, for example an injury).
Material damage (Fire affecting educational institution; Fire affecting vehicles; Fire affecting refuse containers; Fire (object not specified); Damage to educational premises; Damage to public property; Damage to commercial premises; Damage to private property; Broken windows).
Looting (Looting; Attempted looting).

Fires, damage and looting are never merged.

### 3.7 Intervention_Type

Police deployment; Intervention during a demonstration; Intervention at a school or university; Forced dispersal; Forced evacuation; Reported use of tear gas; Reported use of batons; Reported use of LBD; Reported use of other equipment; Arrests and detentions; Post-incident investigation. Several types at one event are separate rows.

### 3.8 Evidence_Category (Event_Relationships)

E0 no evidence; E1 temporal association only; E2 asserted by an identifiable source or participant; E3 multiple independent sources and a documented mechanism; E4 systematic comparative and process-tracing evidence; EU insufficient information. A movement-level claim ("the movement spread from Créteil") does not raise a dyad-level relationship above E1.

### 3.9 Evidence_Directness

Full text; Full text (tool paraphrase); Search snippet; Search snippet (headline); Title only; Mirror lead paragraph. Rows marked "tool paraphrase" carry English wording produced by the reading tool and must be checked against the original before publication.

### 3.10 Access_Status (Sources)

Full text read; Search snippet only; Title and date only; page refused automated access; page fetch failed; mirror read. A source is never described as read when only its snippet was seen.

## 4. Coding rules settled in the pilot

1. **Daily blockades.** A blockade reported on successive days at the same school is coded as one event per day, linked by Continuation relationships. A single continuous event is used only when a source states the blockade was uninterrupted (for example overnight occupation).
2. **Start-date conflicts.** When sources give different starting dates, first check whether each date refers to a different action (staff strike, student strike, first blockade). Code each action as its own event before declaring a dispute.
3. **Resolving relative dates.** "Jeudi" in an article dated Friday is resolved to the preceding Thursday and the article date is kept in Sources. If the weekday cannot be anchored, use Date_Precision "week".
4. **Homonyms.** Every place and school is resolved to an INSEE code and a UAI before coding. Known traps: Saint-Ouen-sur-Seine (93) and Saint-Ouen-l'Aumône (95); lycées named Saint-Exupéry in Créteil, Lyon and Mantes-la-Jolie; Paul-Éluard in Saint-Denis and the Paul-Éluard district of Bobigny.
5. **Year confusion.** Results about the 10 and 18 September 2025 mobilizations ("Bloquons tout") look similar. Check the year of every result before coding.
6. **Aggregate figures.** National, regional, police-zone and academy counts go to Aggregate_Observations, never to Consequence_Observations. Note the scope exactly: the Préfecture de police zone covers Paris and departments 92, 93, 94, which spans two academies.
7. **Agency copies.** Every syndicated copy of a dispatch is a separate Sources row with Original_Source_ID pointing to the first copy read. Copies do not count as independent corroboration, but they are kept because syndicated versions can differ in length.
8. **Disputed victims.** When sources disagree on who was injured or when, record one Consequence_Observation per source and mark the Incident as Disputed. Do not choose.
9. **Institution role.** Event_Institutions.Institution_Role is "Site of action" only when the source names the school as the location; otherwise give the inference and flag it for checking.
10. **Low-quality sources.** Aggregator, SEO and AI-generated pages (for example pages marked "image générée par IA") are not used as evidence. They may be used only as leads to an original source.

## 5. Tables added in the pilot

| Table | Key fields | Purpose |
|---|---|---|
| Aggregate_Observations | Aggregate_ID, Period_Start, Period_End, Scope_Type, Scope_Name, Measure, Exact_Value, Minimum_Value, Maximum_Value, Original_Expression, Reporting_Authority, Source_ID | Counts that cannot be tied to one event |
| Announced_Events | Announced_ID, Announced_Date, Planned_Date, Municipality_ID, Institution_ID, Planned_Action, Announcing_Actor, Content, Occurrence_Status, Source_ID | The supplementary register required by protocol 3.1 |
| Mobilization_Calls | Call_ID, Call_Date, Organization_ID, Speaker, Channel, Target_Date, Content, Quotation, Source_ID | Calls to mobilize, needed to test the feedback hypothesis against national calls |
| Public_Responses | Response_ID, Response_Date, Organization_ID, Speaker, Related_Event_ID, Content, Quotation, Source_ID | Official, political and union reactions linked to events |
| ID_Crosswalk | Provisional_ID, Final_ID, Merge_Decision, Notes | Created in Phase 5 |

Consequence_Observations.Event_ID may now be empty when the consequence attaches to an announced action (for example a municipal order); Notes then names the Announced_ID.

## 6. Change log

- 0.1 (25 Nov 2026): pilot lock. Added TST, Parents, Police (CRS), Date_Precision "week" and "day (disputed)", Evidence_Directness values, four new tables, ten coding rules.
