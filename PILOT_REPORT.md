# Phase 0 pilot report: académie de Créteil, 17 to 30 September 2026

Date: 25 November 2026. Scripts: `scripts/build_reference_tables.py`, `scripts/build_pilot_creteil.py`. Tables: `dataset/pilot_creteil/`. Codebook: `CODEBOOK.md`.

## 1. What the pilot produced

| Item | Count |
|---|---|
| Events (academy, 17 to 30 Sept) | 12, in 6 clusters (Créteil, Saint-Ouen-sur-Seine, Le Blanc-Mesnil, Limeil-Brévannes, Saint-Denis, Sevran) |
| Announced or unverified actions | 2 (Champigny-sur-Marne, Villeneuve-Saint-Georges) |
| Incidents / police interventions | 9 / 7 |
| Consequence observations | 12 |
| Aggregate observations | 24 (academy, police zone, region, national) |
| Mobilization calls / public responses | 4 / 6 |
| Sources / evidence rows | 31 / 53 |
| Searches logged | 19 |

All keys resolve, every event has at least one Evidence row, every source is used, and no quotation exceeds 15 words (see `validation_report.txt`).

## 2. Substantive findings for the initial phase

**The start date is not really contradictory.** Sources give 17, 18 or 21 September, but they refer to three different actions at lycée Saint-Exupéry: a partial teachers' strike on Thursday 17, a student strike in solidarity on Friday 18, and the first reported blockade on Monday 21. Coded as three linked events, the chronology is coherent. The disagreement lies in which action each writer treats as the start of the movement.

**Spread inside the academy predates national calls and documented force.** The rectorat counted about ten lycées with blockades in Val-de-Marne and Seine-Saint-Denis during the week of 21 September, and a further "grosse dizaine" on Friday 25. It attributed the spread to social media. The USL national call came on 26 September; the first documented use of force by police in the academy dates from 28 or 29 September. Within this window, therefore, the first diffusion cannot be explained by police interventions.

**The first police interventions and the first responses to them are at the very end of the window.** Shields used on students and a journalist at Paul-Éluard (29 September); an LBD injury at Blaise-Cendrars, Sevran (28 or 29 September, disputed); a teachers' communiqué on police violence from Sevran (30 September). No mobilization in the academy is yet documented as an explicit response to police action. The feedback hypothesis has to be tested in the following week, which the protocol's 14-day window cuts off. The comparison window should run at least to 9 October.

**A strong competing explanation is visible.** The jump of 28 and 29 September coincides with the USL call (26 September) and the public-sector strike day (29 September). Any lagged analysis needs these calls as covariates; the new Mobilization_Calls table holds them.

## 3. What the pilot changed in the protocol

1. **Four new tables** (Aggregate_Observations, Announced_Events, Mobilization_Calls, Public_Responses) and an ID_Crosswalk for Phase 5. Without Aggregate_Observations, 24 of the pilot's numeric observations would have had no home.
2. **One new event type** (TST, staff strike linked to students) and two actor categories (Parents, Police (CRS)). Parents appear as participants and as alleged injury victims at Sevran.
3. **Ten coding rules** (codebook section 4), notably one event per day for repeated blockades, and dispute resolution by separating actions before declaring conflicts.
4. **Evidence_Directness values** that record whether a quotation comes from a full text, a search snippet or the reading tool's paraphrase. Five evidence rows are paraphrases and need checking against the originals.
5. **Comparison window**: extend the initial-phase window to 9 October for the feedback analysis, keeping 17 to 30 September for the reconstruction.

## 4. Limits of this batch

- **Seine-et-Marne is insufficiently covered.** One department-level statement for 29 September and no named lycée. actu.fr refused access, and Le Parisien's 77 edition returned nothing through web search.
- **Most sources are AFP copies or snippets.** Of 31 sources, 9 were read as full text; the rest are search snippets or titles. Ouest-France, franceinfo and actu.fr refused automated access. The Sevran teachers' communiqué was found but its body could not be retrieved.
- **The rectorat's counts are not decomposed.** "Une dizaine" and "une grosse dizaine" of lycées imply about 20 blockaded schools in the first week, of which only four are named.
- **No university events** were found in the academy in the window. The first Paris 8 blockade found is on 6 October. This is a gap in the search, not evidence that nothing happened.

## 5. Leads to follow up

- Unnamed Créteil lycée visited by Jean-Luc Mélenchon on 28 September (LCP).
- Location of the student injured by an acid device on 28 September in the Paris police zone.
- Ozoir-la-Ferrière (actu.fr URL of 29 September).
- Gutenberg (Créteil) and Le Corbusier (Aubervilliers) blockades of 1 October, just outside the window.
- Paul-Éluard events of 15 October (police entry into the school, Bobigny prosecutor and IGESR inquiries): a key case for the feedback analysis.

## 6. Recommendation for the next batches

Lock codebook 0.1 and run the remaining academies with the same script structure, one script per batch. For Seine-et-Marne and the regional press generally, use Europresse exports as the source backbone and keep web search for discovery; the pilot shows that web search alone leaves whole departments thinly covered.
