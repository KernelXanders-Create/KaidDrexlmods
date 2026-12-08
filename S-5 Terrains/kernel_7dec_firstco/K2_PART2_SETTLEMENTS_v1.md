# K2 Part 2: settlements on landform A

Choices behind this part: K2-4 (landform A), K2-5 (2 cities, 7 towns, 16 villages), K2-6 (villages weighted to the farm belt), K2-7 (sized by intel threads). All HUMAN.

## (a) Cities and towns (HUMAN: accepted 8 Dec)

Sizing rule (HUMAN, K2-7) worked through by the assistant:
- Cities stay at the team's targets (ASSUMED): Capital 350 real, Port 300 real.
- Towns in 3-thread districts: 120 real. Towns in 2-thread districts: 70 real. Both inside the team's 60-150 range.
- "With sheds" = real x 1.85 (ratio MEASURED on Chernarus, 3,094 real of 5,774 all).
- Footprint at about 15 buildings (all) per ha (ASSUMED, from the Chernarus 40-149 median of 74 buildings on 4.9 ha).

Working names, landmarks and the "what happens" lines are AI drafts for Kernel to accept, change or reject. Objective ids are from `objectives_draft.json` (MEASURED).

| # | Working name | District (threads) | Job | Class | Real | With sheds | Footprint | Landmark (AI) | What happens in an op |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Capital | Capital (4) | Seat of government on the fjord-head terraces | City | 350 | 650 | 57 ha | Assembly Hall spire on the top terrace | CA Assembly Hall, CB Treasury Archive, CC Two Bridges, CD Terminus Yard, LB Ice Road Station |
| 2 | Port | Port (2) | Harbour and customs at the sill | City | 300 | 555 | 45 ha | Customs House tower over the quay | PA Customs House, PB Container Quay, PC Breakwater Battery, PD Tank Farm, LA Shore Town Toll |
| 3 | Fishing town | North shore (3) | Fleet on a terrace of the north wall | Town | 120 | 220 | 15 ha | Relay mast on the terrace edge | ND North Shore Relay, LC Coast Road Post |
| 4 | Cannery town | North shore (3) | Fish works in a cove behind the headland | Town | 120 | 220 | 15 ha | Cannery cold-store stack | NC Cannery Billets; NA Lighthouse Head and NB Grounded Runner close by |
| 5 | Garrison town | Airfield plateau (3) | Barracks and housing beside the airbase | Town | 120 | 220 | 15 ha | Airbase control spire | AB Barracks Town; AA Airbase and AD North Road Fort close by |
| 6 | Rail-yard town | Rail junction (2) | Where the two lines meet on the saddle | Town | 70 | 130 | 9 ha | Droid Works assembly hall | JA Marshalling Yard, JC Droid Works; JB Rail Bridge Fort close by |
| 7 | Company town | Mines valley (2) | Miners' housing on the ring-valley floor | Town | 70 | 130 | 9 ha | Rudnek headframe | MD Company Town Post; MA Rudnek Mine and MC Ore Railhead close by |
| 8 | Sawmill town | Keep hills (2) | Timber on a stream flat | Town | 70 | 130 | 9 ha | Mill conveyor gantry | KB Sawmill Town; KC The Lodge close by |
| 9 | Resort town | The Seat (2) | Lodge town on a bench at the peak's foot | Town | 70 | 130 | 9 ha | Lift-station pylon line | SA Lower Station |

Totals (MEASURED from the table): cities 650 real (1,205 with sheds), towns 640 real (1,180 with sheds).

Flag for section (b): under K2-7 the farm belt has 2 threads, so its seven villages come out at about 20 real each, the small end of the 15-40 range.

## (b) Villages (HUMAN: accepted 8 Dec)

Counts from K2-6 and sizes from K2-7 (HUMAN): 4-thread district 40 real, 3-thread 35, 2-thread 20. "With sheds" = real x 1.85; footprint at about 15 buildings per ha (ASSUMED). Each village differs by what players find there (K2-9, HUMAN). Names and finds are AI drafts. Where a find touches a district thread, the thread is named; threads per district are from `objectives_draft.json` (MEASURED).

These are things inside villages, not sites or objectives. K3 places sites and may move or drop any of them.

| # | Working name (AI) | District (threads) | Real | With sheds | Footprint | What players find (AI) | Thread |
|---|---|---|---|---|---|---|---|
| V1 | Cache village | Farm belt (PURSE, VOICE) | 20 | 37 | 2.5 ha | A buried cash box under a barn floor | PURSE |
| V2 | Co-op village | Farm belt | 20 | 37 | 2.5 ha | A tithe ledger page in the co-op office | PURSE |
| V3 | Radio village | Farm belt | 20 | 37 | 2.5 ha | A farmer who hid a radio and will talk | VOICE |
| V4 | Barn-relay village | Farm belt | 20 | 37 | 2.5 ha | A relay antenna rigged inside a hay barn | VOICE |
| V5 | Machine-shed village | Farm belt | 20 | 37 | 2.5 ha | A fuel and vehicle dump in the machine sheds | none |
| V6 | Roadblock village | Farm belt | 20 | 37 | 2.5 ha | A militia roadblock at the village bridge | none |
| V7 | School village | Farm belt | 20 | 37 | 2.5 ha | A field hospital in the school | none |
| V8 | Boatshed village | North shore (DOOR, FACE, VOICE) | 35 | 65 | 4.3 ha | A hidden sled in a boatshed, for crossing the ice | DOOR |
| V9 | Watched village | North shore | 35 | 65 | 4.3 ha | The harbour master's family, under guard | FACE |
| V10 | Belfry village | North shore | 35 | 65 | 4.3 ha | A listening post in the church loft | VOICE |
| V11 | Hunter's village | Keep hills (VOICE, FACE) | 20 | 37 | 2.5 ha | A hunter who knows a way north past the Keep | none |
| V12 | Woodpile village | Keep hills | 20 | 37 | 2.5 ha | A weapons cache under the woodpiles | none |
| V13 | Forger's village | Capital outskirts (FACE, PURSE, HOST, DOOR) | 40 | 74 | 4.9 ha | A workshop forging travel passes | DOOR |
| V14 | Pilots' village | Airfield (DOOR, GUARD, VOICE) | 35 | 65 | 4.3 ha | An off-duty pilot's lodgings with the flight roster | DOOR |
| V15 | Signal-box village | Rail junction (HOST, GUARD) | 20 | 37 | 2.5 ha | A signal box with the sealed-train timetable | HOST |
| V16 | Powder village | Mines valley (HOST, GUARD) | 20 | 37 | 2.5 ha | An explosives store for the mine | GUARD |

Totals (MEASURED from the table): 400 real, 740 with sheds.

## (c) Farm and hamlet groups (HUMAN: accepted 8 Dec)

Pattern (HUMAN, K2-11): even scatter like Chernarus, about every 1-1.5 km along roads across all open land. Kinds and shares are AI drafts. K3 places the actual groups.

**How many: about 44 groups.**
- Chernarus has 53 groups of 8-14 buildings (median 10), MEASURED from `CHERNARUS_SETTLEMENTS_MEASURED.csv`. The file counts nothing under 8 buildings, so lone farms are not in that number (UNSURE how many there are).
- Scaled from Chernarus's 225 km² map to A's 186 km² of land: 44 (ASSUMED).
- Cross-check: A's plan has 62 km of drawn road (48 km main, 14 km secondary, MEASURED). One group per 1-1.5 km gives 41-62, less the road inside towns and forest, so about 44 fits (ASSUMED).

**How big:** 8-14 buildings each with sheds, about 5 real (ASSUMED from the 54 % real share). In all about 440 buildings, about 240 real.

**Spacing rules (AI):**
- One group per 1-1.5 km of road, set back 50-150 m on its own track.
- None within 500 m of a village or town edge, so they do not blur into the settlement.
- None inside forest blocks; woodcutters' yards sit at forest edges only.
- A few off-road at the end of field tracks, so not every one is on a road.

**Kinds (AI):**

| Kind | Share | About how many | What it is |
|---|---|---|---|
| Farmstead | 50 % | 22 | House, barn, sheds, fenced yard |
| Barn and store group | 20 % | 9 | Barns and silos, no house |
| Woodcutters' yard | 15 % | 7 | Hut and log stacks at a forest edge |
| Roadside stop | 10 % | 4 | Fuel pump and workshop on a main road |
| Utility post | 5 % | 2 | Sci-fi relay or weather mast with a hut |

Totals (MEASURED from the table): 44 groups.

Open question for the owner: the house rule on 60 % sci-fi by volume names towns. Whether it applies to hamlets too is UNSURE; as drafted, only the utility posts are sci-fi. Kernel left this open.
