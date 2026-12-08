# K3 decision log (site scatter, landform A)

Every K3 choice in order. HUMAN = Kernel picked it from the options offered; AI = the assistant's default, not picked.

| # | Item | Choice | Mark | Options not chosen |
|---|---|---|---|---|
| K3-1 | How many new sites | 65 new (about 107 in all with the 41 objectives and the final), the line and area objectives included | HUMAN | 55 (the floor); 75 (the top) |
| K3-2 | How the 65 are spread | By intel threads, as in K2: districts holding more threads get more sites; the route-gap fixes come out of each district's share | HUMAN | even across the districts; gaps and thin squares first |
| K3-3 | New sites per district | Capital 12, North shore 9, Airfield plateau 9, Farm belt 6, Port 6, Mines valley 6, Rail junction 6, Keep hills 6, the Seat 5 (65). The Seat takes the one cut (AI default, accepted). Line and area objectives count in the district holding most of their stations | HUMAN | change; reject |
| K3-4 | Line and area objectives | Five: the rail line (open the sealed wagons at any halt; HOST), the ice road (take the route log at any station; DOOR), the mast net (pull a code cylinder from any mast; VOICE), the power line (cut the feed at any substation), and the coast watch (any shore post holds the patrol rota; GUARD). Their stations count inside the 65 | HUMAN | the pack's four only; six, one per thread |
| K3-5 | Stations per line | Sized to each line's length, 20 in all: rail line 5, mast net 5, coast watch 4, ice road 3, power line 3. That leaves 45 ordinary sites | HUMAN | 3 per line (15); 4 per line (20) |

## Route count method (MEASURED; the count script is not part of the return)

Sites are nodes; any two sites within 2.5 km straight line are linked (terrain not checked), as in the design summary's 3.4. A start links to every site within 2.5 km of it. "Independent ways" = the largest number of start-to-final paths that share no site (node connectivity). On the 41 objectives and the final this reproduces the design summary's 1 / 2 / 1 for the three coast starts.

Baseline on the 42 (before K3), at 2.5 km links: north beach 1 (every path passes NA); south beach 2; south coast 1 (every path passes FC); south edge 1 (every path passes JC); from the Old Keep (KA) 1 (every path passes JC). At 3.0 km links the result is the same.
| K3-6 | How the route gaps are closed | Mixed: line stations where a line naturally passes a gap, new ordinary sites for the rest. Four chokepoints to break (NA for the north beach, FC for the south coast, JC for the south edge and for the Old Keep) | HUMAN | a second chain of ordinary sites only; line stations only |

## K3-7: the 20 line stations (HUMAN, accepted)
Kernel accepted `K3_SITES_v1.md` section (a) as drafted: 20 stations, 12 squad and 8 two-squad, 3 built from more than one comp. With them, the straight-line count gives 2 independent ways from all 4 starts and from the Old Keep (MEASURED). Names, positions, comps and text were AI drafts; acceptance is HUMAN.

Ordinary sites left per district (K3-3 total less stations): Capital 11, Airfield 8, North shore 5, the Seat 5, Port 4, Rail junction 4, Mines 3, Keep 3, Farm belt 2 = 45.

## K3-8: platoon sites weighted by size (HUMAN, option B)
Options were A minimum (1 platoon per district), B weighted by size, C fixed ratio. Kernel chose B. Platoon sites: Capital 3, Airfield 3, every other district 1 = 13 (the 3/3 within the offered "2-3" is AI, pending). The other 32 ordinary sites are squad or two-squad, filling what each district lacks first: Farm belt and Airfield lack a two-squad, the Capital lacks a squad, the Seat lacks both (MEASURED from the station grades).

## K3-9: squad and two-squad even (HUMAN, option A)
Options were A even, B lean squad, C lean two-squad. Kernel chose A. Grade table for the 45 ordinary sites (split per district is AI, pending):

| District | Squad | Two-squad | Platoon | Total |
|---|---|---|---|---|
| Capital | 4 | 4 | 3 | 11 |
| Airfield | 3 | 2 | 3 | 8 |
| North shore | 2 | 2 | 1 | 5 |
| The Seat | 2 | 2 | 1 | 5 |
| Port | 2 | 1 | 1 | 4 |
| Rail junction | 1 | 2 | 1 | 4 |
| Mines | 1 | 1 | 1 | 3 |
| Keep | 1 | 1 | 1 | 3 |
| Farm belt | 0 | 1 | 1 | 2 |
| **All** | **16** | **16** | **13** | **45** |

With the stations, every district has at least one squad, two-squad and platoon site (MEASURED).

## K3-10: draft all 45 in one go (HUMAN, option C)
Options were A district by district, B thread by thread, C all 45 in one draft. Kernel chose C. Draft is `K3_SITES_v1.md` section (b), pending review.

## K3-11: the 45 ordinary sites (HUMAN, accepted)
Kernel accepted `K3_SITES_v1.md` section (b) as drafted. All 65 new sites are now accepted. On all 107: 2 or more independent ways from every start (3 / 5 / 4 / 3, the Old Keep 5), 32 of 65 new sites built from more than one comp, every 3.75 km square holds 2 or more sites (all MEASURED).

## K3-12: images in the return (HUMAN, option C)
Options were A no image, B one site map, C the site map plus a coverage image. Kernel chose C. Made: `K3_SITES_MAP_v1.png` (all 107 sites, letter ids, shape = grade, colour = objective / new line station / new ordinary site; starts and the final; no routes, arrows, order or suggested areas) and `K3_COVERAGE_v1.png` (sites per 3.75 km square, before and after). Also written: `K3_NEW_SITES_v1.json`, the 65 new rows in the objectives_draft shape plus main_comp, member_comps, annex_kit, line, source and accepted.

## K3-13: README (HUMAN)
Options were A same layout as K1 and K2, B job checklist first, C check table first. Kernel chose A, then read and accepted `K3_README_v1.md`. Packed as `returns/FIRSTCO_KERNEL_RETURN_K3.zip` with the README on top as `README.md`.
