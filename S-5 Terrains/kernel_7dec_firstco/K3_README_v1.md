# FIRSTCO_KERNEL_RETURN_K3: the small sites on landform A

Return for `JOB_K3_SITE_SCATTER.md`, worked from pack `KERNEL_HANDOFF_FIRSTCO_20261206_v2` (7 Dec). Status of this README: HUMAN (Kernel read and accepted it).

Every design choice in this return was made by Kernel one item at a time from two or three options. The assistant drafted the detail (names, positions, threads, comps, the "why here" and "what players do" text); Kernel read and accepted it in two sections, the 20 line stations (K3-7) and the 45 ordinary sites (K3-11). So every row is drafted by AI and accepted by HUMAN, and each row says so. Every number carries MEASURED, ASSUMED or UNSURE. Nothing is assigned to an op or a week, and no site is numbered. The full trail is in `K3_DECISION_LOG_v1.md` (K3-1 to K3-13).

## What is in it

| File | What |
|---|---|
| `K3_NEW_SITES_v1.json` | The 65 new rows in the `objectives_draft.json` shape (id, name, district, tier, x, y, thread, why_here, players_do), plus main_comp, member_comps, annex_kit, line, source and accepted |
| `K3_SITES_v1.md` | The same 65 as tables: (a) the 20 stations of the five line objectives, (b) the 45 ordinary sites by district, with GP, objects and grade for each, and the checks |
| `K3_SITES_MAP_v1.png` | All 107 sites on the landform A plan: letter ids, shape = grade, colour = draft objective / new line station / new ordinary site; starts and the final |
| `K3_COVERAGE_v1.png` | Sites per 3.75 km square, before and after |
| `K3_DECISION_LOG_v1.md` | Every choice in order, with the options not picked, and the route-count method |

## How the numbers were made

- **Positions** are ASSUMED design on the K1 landform A plan (v2). Each was checked to stand on land, not in the sea, the Sound, the reservoir or the river (MEASURED against the plan's outlines).
- **Grades** are summed from the library comps named on each row, from `LIBRARY_MEASURED_SIZES.csv` (MEASURED). The annex kit adds nothing until it is built and measured (ASSUMED).
- **Routes:** sites are nodes; two sites within 2.5 km straight line are linked; a start links to every site within 2.5 km. Independent ways = the most start-to-final paths sharing no site (node connectivity). Terrain is not checked. On the 41 objectives and the final this reproduces the design summary's 1 / 2 / 1 for the three coast starts, so it is the same count the job used.
- **Coverage** counts every site, the final included, in each 3.75 km square, origin south-west.

## Check table (the job's item 6)

| Check | Result |
|---|---|
| Sites with an empty "why here" | 0 of 65 (MEASURED) |
| Sites named for a target with no action on it | 0 of 65 (read row by row) |
| Comps on the banned list (and superseded, filler or "(D)") | 0 (MEASURED against `COMP_LISTS.md`) |
| Independent ways to the final, before / after | north beach 1 / 3; south beach 2 / 5; south coast 1 / 4; south edge 1 / 3; the Old Keep 1 / 5 (MEASURED, method above). No single site cuts any of them after |
| Built from more than one comp | 32 of the 65 new sites (49 %); a third is 22 (MEASURED). The 41 draft objectives name no comps, so they are not counted |
| Squares with no site | 1 before (south-west), 0 after; every square now holds 2 or more (MEASURED) |
| Intel sites findable with no marker | All 35 rows on a thread carry the annex kit (tall black mast, red light, banner) or are a station of a line objective |

Sites per district by grade (MEASURED), new / all 107:

| District | Squad | Two-squad | Platoon |
|---|---|---|---|
| Capital | 4 / 5 | 5 / 8 | 3 / 4 |
| Airfield plateau | 4 / 6 | 2 / 4 | 3 / 4 |
| North shore | 5 / 8 | 3 / 5 | 1 / 1 |
| Port city | 3 / 5 | 2 / 4 | 1 / 2 |
| Farm belt | 4 / 9 | 1 / 2 | 1 / 1 |
| Rail junction | 2 / 3 | 3 / 4 | 1 / 2 |
| Mines valley | 3 / 6 | 2 / 3 | 1 / 2 |
| Keep hills | 3 / 6 | 2 / 2 | 1 / 2 |
| The Seat | 2 / 4 | 2 / 3 | 1 / 1 |
| **All** | **30 / 52** | **22 / 35** | **13 / 19** |

The final is not counted in the grade table.

## The line objectives (the job's item 3)

Five, any station of a line does the job (K3-4, K3-5):

| Line | Stations | Action | Thread |
|---|---|---|---|
| Rail line | 5 halts | Open the sealed wagons | HOST |
| Mast net | 5 masts | Pull the code cylinder, then drop the mast | VOICE |
| Coast watch | 4 posts | Take the patrol rota | GUARD |
| Ice road | 3 stations | Take the route log | DOOR |
| Power line | 3 substations | Plant charges, cut the feed | none |

## Not done

- **The 41 draft objectives are not moved or re-checked.** They stand where the pack's draft put them; PC (Breakwater Battery) sits on the Sound mouth, which suits a breakwater. Their comps and grades are not set.
- **Towns, villages, hamlets and the 16 village finds from K2 are not placed as sites.** The K2 README expected K3 to place them; the 65 new sites stand beside them, not in place of them.
- **Routes are straight lines.** No terrain, cliff, ice or road is checked; a heightmap would settle it.
- **The annex kit is not built.** Its size and its effect on grades are ASSUMED to be nil.
- **Nothing is tested in the engine.**

## Swaps the owner must be told about (changes to the job or the design summary)

- **Five line objectives, not four.** The job named the rail line, the ice road, the power line and the mast net; the coast watch (GUARD) is added.
- **The route gaps were four chokepoints, not two.** Besides the north beach and the south coast, the south edge and the Old Keep also had one way only (both through JC). All four are closed.
- **Ids carry the district letter**, as in the draft objectives (CE, AF, PE...), and the stations use the line's letter (H rail, I ice, V mast, W coast, E power). Letters only, no order.
- **The Seat takes 5 new sites**, one fewer than the other small districts (K3-3, AI default, accepted).

## Flags for the next jobs

**K4 (centrepiece)**
- SD (Seat AA Crown) and SG (Back Road Checkpoint) stand on the Seat's shoulder, 1.6 and 2.0 km from the final (MEASURED). The centrepiece's footprint must leave them room, or move them.
- SE (Lift Drive House) ties to the resort lift that K2 flagged climbing toward the Seat.
- The DOOR thread ends at the Seat's shuttle pad, and the back road (SG) leaves the mountain: the centrepiece should show both.

## Open questions

1. **Is there a repeat rule for comps?** `COMP_LISTS.md` names one (the artillery pick is exempt from it), but the pack does not give it. As drafted, "CIS Small Checkpoint with GPs" is used 23 times, mostly as a member, and "CIS Double Pcannon Checkpoint with GPs" 10 times (MEASURED). UNSURE whether that breaks it.
2. **Four pairs of Capital sites are 282-390 m apart** (CH-CL, CF-CJ, LB-CO, CD-CN; MEASURED). They are city blocks apart, which suits a city fight; the owner may want them spread.
3. **Does "squad, two-squad and platoon in every district" count only new sites?** It was worked on new sites only, the stricter reading; it holds either way.
4. **The ice and snow-roof questions from K1 and K2 still stand.** Three ice stations and the sled yard depend on walkable ice.
