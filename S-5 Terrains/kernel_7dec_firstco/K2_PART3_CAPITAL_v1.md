# K2 Part 3: the Capital (landform A)

Choices behind this file: K2-20 (two layouts go to the owner: two terraces across the ice; twin city) and K2-21 (six districts, the same set in both layouts). Both HUMAN.

## (a) District numbers, shared by both layouts (HUMAN: accepted 8 Dec)

Totals from Part 2 (HUMAN, K2-8): 350 real buildings, 650 with sheds, 57 ha (north terrace 32 ha, south terrace 25 ha, from K1). The split, shares and tallest buildings below are AI drafts; every figure is ASSUMED until a layout is drawn and counted.

| District | Real | With sheds | Area | Sci-fi share of volume | In abutting blocks | Tallest | Objectives |
|---|---|---|---|---|---|---|---|
| Civic core | 50 | 93 | 8 ha | 80 % | 70 % | Assembly Hall spire (sci-fi): the city's tallest | CA Assembly Hall; CB Treasury Archive |
| Old town | 90 | 167 | 10 ha | 30 % | 85 % | Church (ordinary CUP), kept lower than the spire | none |
| Worker blocks | 100 | 186 | 12 ha | 70 % | 80 % | Sci-fi housing tower | none |
| Terminus yard | 30 | 56 | 9 ha | 70 % | 20 % | Dispatch tower (sci-fi) | CD Terminus Yard |
| Industry | 45 | 83 | 10 ha | 85 % | 30 % | Generator stack (sci-fi) | none |
| Ice-front | 35 | 65 | 8 ha | 65 % | 50 % | Ice-road beacon mast (sci-fi) | LB Ice Road Station; CC Two Bridges (bridgeheads) |
| **Capital** | **350** | **650** | **57 ha** | **about 66 % (rule: 60 %)** | **65 % (rule: 60 %)** | Assembly Hall spire | |

How the two rule checks were worked (ASSUMED inputs, arithmetic MEASURED from the table):
- Abutting: 50 x 0.70 + 90 x 0.85 + 100 x 0.80 + 30 x 0.20 + 45 x 0.30 + 35 x 0.50 = 228.5 of 350 = 65 %.
- Sci-fi volume: district shares weighted by area as a stand-in for volume = 66 %. UNSURE until model volumes from `LIBRARY_MEASURED_SIZES.csv`.

Carried from K1 (weak point, unproven): both terraces must hold their districts with ramps of 8 % or less and no terrace-wall grids.

## (b) Layout 1: two terraces across the ice (HUMAN: accepted 8 Dec)

Plan: `K2_CAPITAL_LAYOUT1_PLAN_v1.png`. Arrangement from K2-20 and K2-23 (HUMAN): north terrace holds the civic core (Assembly Hall on the top step), old town, half the worker blocks and half the ice-front; south terrace holds the terminus yard, industry, the other halves; the Two Bridges span the Sound head. Everything else below is an AI draft. Geometry is ASSUMED; lengths and areas are MEASURED on the drawing. The bridges stand where K1 drew them (x 7,850 and x 8,250).

| District | Terrace | Where | Street angle | Area (drawn) | Abutting blocks / standalone |
|---|---|---|---|---|---|
| Civic core | North | Top step, round Assembly Square | 0° (on the axis of the bridges) | 8.1 ha | Street walls round Assembly Square; the Assembly Hall spire stands alone |
| Old town | North | Middle step, west | 25° | 10.0 ha | Street walls round Market Square |
| Worker blocks N | North | Middle step, east, above the river mouth | 115° | 6.0 ha | Abutting housing blocks; the housing tower stands alone |
| Ice-front N | North | Lowest step along the shore, the two north bridgeheads | 100° (along the shore) | 4.0 ha | Half and half: shore-front rows abut, the station and the beacon mast stand alone |
| Terminus yard | South | West, on the coast line | 88° (along the rail) | 9.0 ha | Sheds and the dispatch tower stand alone |
| Worker blocks S | South | Middle, behind Bridge Square | 15° | 6.0 ha | Abutting housing blocks; the housing tower stands alone |
| Industry | South | East, where the rail turns south-east | 120° | 10.0 ha | Halls and the generator stack stand alone |
| Ice-front S | South | Lowest step along the shore, the two south bridgeheads | 80° (along the shore) | 4.0 ha | As the north ice-front |

North terrace 28.1 ha, south terrace 29.0 ha, total 57.1 ha (MEASURED on the drawing; matches K2-22 within rounding).

**Main roads:** the north ring road comes in from the west through the old town and the civic core and leaves north-east up the river; the south ring road comes in from the west below the south terrace and leaves south-east for the rail junction. Streets run down from each terrace to the bridges.
**Rail:** the coast line runs through the south terrace, through the terminus yard and industry, and on south-east to the junction (from K1). It is a through line, so "Terminus Yard" (CD) is a name only; UNSURE whether the owner wants a true end-of-line terminus.
**Waterfront:** the frozen Sound head and the frozen river mouth. The ice road from the west ends at the north ice-front.
**Bridges:** the Two Bridges, 365 m (west) and 225 m (east), 400 m apart (MEASURED on the drawing).
**Squares:** Assembly Square (civic core), Market Square (old town), Bridge Square (south terrace, at the west bridge).
**Levels:** the north terrace climbs about 450 m from the shore to the civic core. At 8 % that allows about 36 m of rise (ASSUMED; the real height comes with the heightmap).

**Objectives:** CA Assembly Hall and CB Treasury Archive in the civic core; CC the Two Bridges (both bridgeheads); CD Terminus Yard on the coast line; LB Ice Road Station at the west end of the north ice-front, where the ice road lands.

**Ways in for a platoon (no order implied):**
- West, north bank: along the north ring road into the old town.
- West, south bank: along the south ring road and the coast line into the terminus yard.
- East: from the junction road and the rail into industry; or down the river road into the north worker blocks.
- Over the ice: along the ice road or across the Sound onto either ice-front; LB stands where the ice road lands.

**Change to tell the owner:** the terraces are 28 / 29 ha here, against K1's 32 / 25 ha (K2-23).

## (c) Layout 2: twin city (draft, pending Kernel's review)

Plan: `K2_CAPITAL_LAYOUT2_PLAN_v1.png`. Arrangement from K2-20 and K2-25 (HUMAN): each terrace is a half-city with its own centre; old north (Assembly half, old town, north worker blocks, north ice-front), new south (Treasury half, south worker blocks, terminus yard, industry, south ice-front); one avenue joins the two centres over the Two Bridges. Which bridge carries the avenue, and everything else below, is an AI draft. Geometry is ASSUMED; lengths and areas are MEASURED on the drawing. The bridges stand where K1 drew them.

| District | Terrace | Where | Street angle | Area (drawn) | Abutting blocks / standalone |
|---|---|---|---|---|---|
| Civic core N (Assembly) | North | Top step, round Assembly Square, at the avenue's north end | 0° (on the avenue) | 4.0 ha | Street walls round Assembly Square; the Assembly Hall spire stands alone |
| Old town | North | Middle step, west | 25° | 10.0 ha | Street walls round Market Square |
| Worker blocks N | North | Middle step, east | 115° | 6.0 ha | Abutting housing blocks; the housing tower stands alone |
| Ice-front N | North | Shore, the two north bridgeheads | 100° | 4.0 ha | Shore-front rows abut; the station and the beacon mast stand alone |
| Civic core S (Treasury) | South | Round Treasury Square, at the avenue's south end | 0° (on the avenue) | 4.0 ha | Street walls round Treasury Square; the Treasury tower stands alone, lower than the spire |
| Terminus yard | South | West, on the coast line | 88° | 9.0 ha | Sheds and the dispatch tower stand alone |
| Worker blocks S | South | Middle, beside the Treasury | 15° | 6.0 ha | Abutting housing blocks; the housing tower stands alone |
| Industry | South | East, where the rail turns south-east | 120° | 10.0 ha | Halls and the generator stack stand alone |
| Ice-front S | South | Shore, the two south bridgeheads | 80° | 4.0 ha | As the north ice-front |

North terrace 24.0 ha, south terrace 33.0 ha, total 57.0 ha (MEASURED on the drawing; matches K2-22).

**The Avenue (AI):** one straight street from Assembly Square to Treasury Square, about 1.1 km, over the west bridge (365 m). The east bridge (225 m) carries an ordinary street. The avenue crosses the coast line just north of Treasury Square; an underpass is ASSUMED.
**Main roads:** the north ring road runs through Assembly Square and leaves north-east up the river; the south ring road runs below the south half and leaves south-east for the rail junction.
**Rail:** the coast line runs through the south half, through the terminus yard and industry (from K1); as in layout 1, "Terminus Yard" is a name on a through line (UNSURE).
**Waterfront and bridges:** as layout 1; the ice road lands at the north ice-front.
**Squares:** Assembly Square, Market Square (old town), Treasury Square.

**Objectives:** CA Assembly Hall in the north centre; CB Treasury Archive in the south centre, about 1.1 km apart on the avenue; CC the Two Bridges; CD Terminus Yard; LB Ice Road Station at the north ice-front.

**Ways in for a platoon (no order implied):**
- West, north bank: along the north ring road into the old town and Assembly Square.
- West, south bank: along the south ring road and the coast line into the terminus yard.
- East: from the junction road and the rail into industry; or down the river road into the north worker blocks.
- Over the ice: along the ice road or across the Sound onto either ice-front.

**Difference from layout 1 to tell the owner (MEASURED on the two drawings):** CA and CB stand about 1.1 km apart on opposite banks here, against about 150 m apart in one civic core in layout 1; terraces are 24 / 33 ha here, against 28 / 29 ha in layout 1 and K1's 32 / 25 ha.
