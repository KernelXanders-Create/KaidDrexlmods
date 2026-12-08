# K2 Part 3: the Port city (landform A)

Choices behind this file: K2-13 (two layouts go to the owner: one long quay; two basins) and K2-14 (six districts, the same set in both layouts). Both HUMAN.

## (a) District numbers, shared by both layouts (HUMAN: accepted 8 Dec)

Totals from Part 2 (HUMAN, K2-8): 300 real buildings, 555 with sheds, 45 ha. The split, shares and tallest buildings below are AI drafts; every figure is ASSUMED until a layout is drawn and counted. Street angles and positions differ by layout and go in each layout's own table.

| District | Real | With sheds | Area | Sci-fi share of volume | In abutting blocks | Tallest | Objectives |
|---|---|---|---|---|---|---|---|
| Docks | 45 | 83 | 9 ha | 80 % | 40 % | Gantry cranes (sci-fi) | PB Container Quay; PC Breakwater Battery on the mole |
| Civic core | 35 | 65 | 5 ha | 75 % | 70 % | Customs House tower (sci-fi): the city's tallest | PA Customs House |
| Old quarter | 70 | 130 | 7 ha | 30 % | 85 % | Church (ordinary CUP), kept lower than the Customs tower | none |
| Worker blocks | 80 | 148 | 9 ha | 70 % | 80 % | Sci-fi housing tower | none |
| Rail yard | 25 | 46 | 7 ha | 70 % | 20 % | Signal gantry (sci-fi) | none |
| Industry | 45 | 83 | 8 ha | 85 % | 30 % | Tank-farm flare stack (sci-fi) | PD Tank Farm |
| **Port** | **300** | **555** | **45 ha** | **about 69 % (rule: 60 %)** | **62 % (rule: 60 %)** | Customs House tower | LA Shore Town Toll stands at the city edge on the shore road |

How the two rule checks were worked (ASSUMED inputs, arithmetic MEASURED from the table):
- Abutting: 45 x 0.40 + 35 x 0.70 + 70 x 0.85 + 80 x 0.80 + 25 x 0.20 + 45 x 0.30 = 184.5 of 300 = 62 %.
- Sci-fi volume: district shares weighted by area as a stand-in for volume = 69 %. A real check needs model volumes from `LIBRARY_MEASURED_SIZES.csv` once buildings are picked (UNSURE until then).

## (b) Layout 1: one long quay (HUMAN: accepted 8 Dec)

Plan: `K2_PORT_LAYOUT1_PLAN_v1.png`. Arrangement from K2-16 (HUMAN): quay along the west coast, tank farm and industry at the north end by the breakwater and the Sound mouth, old quarter at the south end. Everything else below (shapes, angles, streets, squares, ways in) is an AI draft. Geometry is ASSUMED; lengths and areas are MEASURED on the drawing.

| District | Where | Street angle | Area (drawn) | Abutting blocks / standalone |
|---|---|---|---|---|
| Docks | Strip behind the quay, middle 600 m | 0° (along the quay) | 9.0 ha | Warehouses abut in rows behind the quay; cranes and sheds stand alone |
| Industry | North end, between the breakwater root and the Sound shore | 85° (along the Sound shore) | 8.0 ha | Tanks and halls stand alone |
| Old quarter | South end of the quay | 20° | 7.0 ha | Street walls round Market Square and along the coast road |
| Civic core | Behind the middle of the quay | 45° | 5.0 ha | Street walls round Customs Square; the Customs House tower stands alone |
| Worker blocks | Inland east of the civic core | 12° | 9.0 ha | Abutting housing blocks; the housing tower stands alone |
| Rail yard | Inland north-east, where the two rail lines meet | 62° (along the rail) | 7.0 ha | Sheds and the signal gantry stand alone |

All six districts total 45.0 ha (MEASURED on the drawing, matches K2-15).

**Main road:** the coast road comes in from the south through the old quarter and Customs Square, then turns east as the shore road toward the Capital.
**Rail:** the coast line (from the east) and the inland line (from the south-east) meet in the rail yard, with a spur along the back of the docks. On the K1 plan the two lines ended separately near the Port; joining them here is an AI change (ASSUMED).
**Waterfront:** quay 1,000 m; breakwater 440 m, with the battery at its tip; the industry district fronts the Sound mouth where open water meets the ice at the sill (MEASURED on the drawing).
**Bridges:** none; no river crosses this window.
**Squares:** Customs Square (civic core) and Market Square (old quarter).

**Objectives:** PA Customs House on Customs Square; PB Container Quay mid-quay; PC Breakwater Battery at the mole's tip; PD Tank Farm in the industry district; LA Shore Town Toll on the shore road at the east edge.

**Ways in for a platoon (no order implied):**
- South: along the coast road into the old quarter.
- East: along the shore road and the rail past LA into the rail yard; or by the secondary road from the south-east into the worker blocks.
- North: across the Sound ice onto the industry shore at PD.
- West: from the sea onto the quay, by boat only (open water).

## (c) Layout 2: two basins (draft, pending Kernel's review)

Plan: `K2_PORT_LAYOUT2_PLAN_v1.png`. Arrangement from K2-18 (HUMAN): old quarter on the neck at the sill; docks and civic core on the outer (sea) basin; industry along the far shore of the frozen inner basin, facing the Sound; worker blocks and rail yard inland. Everything else below is an AI draft. Geometry is ASSUMED; lengths and areas are MEASURED on the drawing.

| District | Where | Street angle | Area (drawn) | Abutting blocks / standalone |
|---|---|---|---|---|
| Docks | L-shape on the east and south sides of the outer basin | 0° | 9.0 ha | Warehouses abut in rows behind the quays; cranes and sheds stand alone |
| Industry | East shore of the inner basin, facing the Sound | 80° | 8.0 ha | Tanks and halls stand alone |
| Old quarter | The neck at the sill, between the two basins | 30° | 7.0 ha | Street walls round Harbour Square, facing the frozen inner basin |
| Civic core | South shore of the inner basin, beside the docks | 45° | 5.0 ha | Street walls round Customs Square; the Customs House tower stands alone |
| Worker blocks | Inland, south of the civic core | 12° | 9.0 ha | Abutting housing blocks; the housing tower stands alone |
| Rail yard | Inland, east | 62° (along the rail) | 7.0 ha | Sheds and the signal gantry stand alone |

All six districts total 45.0 ha (MEASURED on the drawing, matches K2-15).

**Main road:** the coast road comes in from the south between the docks and the worker blocks, through Customs Square, then runs east along the industry district's south edge as the shore road.
**Rail:** as in layout 1, the two K1 lines meet in the rail yard (ASSUMED change); the spur runs to the outer basin's south quay.
**Waterfront:** outer basin quays 575 m; breakwater 385 m, with the battery at its tip; frozen inner basin 9.2 ha, ringed by the old quarter (west), the civic core (south) and industry (east) (MEASURED on the drawing).
**Bridges:** none; no river crosses this window.
**Squares:** Customs Square (civic core) and Harbour Square (old quarter).

**Objectives:** PA Customs House on Customs Square; PB Container Quay on the outer basin's east quay; PC Breakwater Battery at the mole's tip; PD Tank Farm in the industry district; LA Shore Town Toll on the shore road at the east edge.

**Ways in for a platoon (no order implied):**
- South: along the coast road between the docks and the worker blocks.
- East: along the shore road and the rail past LA into the industry district and the rail yard; or by the secondary road from the south-east.
- North: across the Sound ice and over the frozen inner basin, straight into the old quarter, the civic core or industry. The inner basin brings the ice into the middle of the city.
- West: from the sea into the outer basin, by boat only (open water).

**Difference from layout 1 to tell the owner (MEASURED on the two drawings):** quay length 575 m against 1,000 m; the frozen inner basin opens the city's middle to an approach over the ice, where layout 1 meets the ice only at the industry shore.
