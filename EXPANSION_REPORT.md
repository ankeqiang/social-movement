# Expansion to metropolitan France, 17 September to 26 November 2026

Build of 26 November 2026. Scripts: `scripts/build_batches.py` reading `batches/*.py`; merged output in `dataset/merged/`.

## What the merged dataset now holds

| Table | Rows |
|---|---|
| Events | 133 |
| Incidents | 43 |
| Police interventions | 31 |
| Consequence observations | 40 |
| Aggregate observations | 96 |
| Sources (after merging 45 duplicate URLs) | 152 |
| Evidence rows | 252 |

The build reports no problems: every institution resolves to a UAI in `Institutions.csv`, every quotation is 15 words or fewer, and every source is used.

Batches: pilot Créteil (CRE), NAT (national aggregates, calls, government responses, Paris marches), LIL, PAR, VER, LYO, AIX, BOR, TOU, NAN, REN, REG (first-pass findings for Strasbourg, Nice, Normandie, Nancy-Metz, Besançon, Orléans-Tours, Reims, Montpellier), EXT (Créteil after 30 September, private lycées, 29 September university blockades) and NOV (November).

### Events by academy

Paris 22, Créteil 19, Lyon 19, Lille 10, Versailles 10, Toulouse 9, Aix-Marseille 8, Rennes 8, Bordeaux 7, Nantes 7, Strasbourg 3, Montpellier 2, Nancy-Metz 2, Besançon 2, Clermont-Ferrand 1, Poitiers 1, Nice 1, Normandie 1, Orléans-Tours 1. No event yet for Amiens, Dijon, Grenoble, Limoges, Reims (aggregate only) or Corse.

### Events by week

| Week from | Events |
|---|---|
| 14 Sept | 2 |
| 21 Sept | 4 |
| 28 Sept | 72 |
| 5 Oct | 15 |
| 12 Oct | 19 |
| 19 Oct (holidays) | 1 |
| 2 Nov | 16 |
| 9 Nov | 2 |
| 16 Nov | 1 |
| 23 Nov | 1 |

Event types: SBL 67, DEM 26, UBL 19, RAL 13, TST 2, RIOT 2, CAM 2, STR 1, OCC 1.

## How to read the distribution

The peak in the week of 28 September is partly real (the ministry's figures for 1 October are the highest of the period) and partly an effect of sources: national AFP dispatches and photo captions for 29 September to 2 October name many schools, whereas later dispatches mostly give totals. From mid-October, and above all in November, the national aggregates (Aggregate_Observations) are a better guide to the scale of the movement than the event count. The thin November weeks reflect what could be retrieved, not a measured collapse of mobilization.

## Coverage audit

The Coverage_Audit table has 42 rows: 15 Partial, 20 Insufficient, 7 Not searched. No academy reaches Complete.

- Partial: Paris, Créteil (Seine-Saint-Denis, Val-de-Marne), Versailles, Lille, Lyon, Aix-Marseille, Bordeaux, Toulouse (Haute-Garonne), Nantes (Loire-Atlantique), Rennes (Ille-et-Vilaine).
- Insufficient: Strasbourg, Nice, Normandie, Nancy-Metz, Besançon, Orléans-Tours, Reims, Montpellier, Grenoble, Dijon, Poitiers, Clermont-Ferrand, Amiens, Limoges, and the non-metropolitan departments of most academies.
- Not searched: Corse, Seine-et-Marne, and the outer departments of Toulouse, Nantes and Rennes.

A blank academy means that nothing was found or nothing was searched; the Coverage_Audit row says which.

## Main limits

1. Regional dailies (Ouest-France, La Voix du Nord, Le Progrès, La Dépêche, Sud Ouest, actu.fr, France Bleu) cannot be read by the tools available here. Most local events in the dataset come from AFP dispatches relayed by DH, La Gazette France, Sud Radio and Brut, from photo captions, and from L'Etudiant. Local coverage is therefore biased towards large cities and spectacular episodes.
2. Almost all evidence is search-snippet level. Many events rest on a single caption. Status fields record this.
3. Several sources are partisan or low reliability (Breizh-Info, Le Tribunal du Net). They are labelled in Sources and used only where flagged, notably the custody of three minors after the Nelson-Mandela fire and the indictment of a police officer in Tours. Both need confirmation.
4. Two institutions changed structure: Toulouse 3 is coded under the merged Université de Toulouse (0313218E), and the Besançon arts faculty under Université Marie et Louis Pasteur (0252044L, formerly Franche-Comté).
5. The Lille duplicate warning (EVT_LIL_00004 and 00005) is a false positive: two campuses of the same university on the same day.

## Points to verify

- Vincennes, Claude-Nicolas-Ledoux: L'Etudiant calls it private, the registry lists it as public.
- Brest, La Croix-Rouge La Salle: the registry has two UAIs at one address; 0290335G was used.
- Nancy, Cyffle fire: 5 or 6 October.
- Tours eye injury: which school, and the LBD indictment.
- Sevran (pilot) and Marseilleveyre: disputed accounts, kept as such.
- Aix-en-Provence fire around 10 November and the Jehan-de-Chelles violence (Seine-et-Marne): seen only in truncated snippets, not coded.
- Rural mobilization (Cluny, Louhans): reported without dates, not coded.

## Next steps

1. Deepen the Insufficient academies, starting with Montpellier, Normandie, Grenoble, Nancy-Metz and Orléans-Tours.
2. Search the November weeks school by school (Saint-Denis, Rennes, Lyon, Marseille, Toulouse), where national figures show continuing activity.
3. Retrieve regional dailies by another route: Europresse through the university library, or manual exports you place in the folder, which the builder can then cite.
4. Run the thematic violence and policing pass (protocol phase 3) on the IGPN, Défenseur des droits and court material already flagged.
