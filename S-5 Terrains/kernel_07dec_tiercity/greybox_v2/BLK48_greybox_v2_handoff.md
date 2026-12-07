# BLK48 greybox v2: ten block layouts (handoff)

Ten 48 x 48 m blocks, each **one Arma object** (D6 (a)), grey art only, built from one script and one layout table. This answers D11 ("at least ten variations of scaffolding"). The street variations are a separate list for your review: `../concept_v2/STREETS_v1.md`. Nothing has been loaded in Arma yet: every in-engine claim is UNSURE.

- Build all: `python3 BLK48_greybox_v2_build.py --all --render previews`, then `python3 contact_sheet_v2.py`
- Layouts: `blk48_variants_v2.py` (one small table per block: deck plan per tier, open stairs, bridge stubs, ramp). Adding an 11th block is a new table entry.
- Output: `blends/BLK48_<variant>_v2.blend`, `previews/`, `BLK48_v2_contact_sheet.png`, `BLK48_v2_plans.png`, `variant_stats_v2.json`.

![contact sheet](BLK48_v2_contact_sheet.png)
![plans](BLK48_v2_plans.png)

## The ten (all layouts AI, for your review: D12)

| Variant | What it is | Tiers | Deck cells | AI positions | Ways in from ground | Top (m) | Tris | Geometry parts |
|---|---|---|---|---|---|---|---|---|
| A_atrium | v1 baseline: full T1 round a light well, L of T2, T3 round the core | 3 | 23 | 23 | 3 | 56.5 | 5,832 | 164 |
| B_market_stack | dense market block: three near-full tiers, one shaft through all | 3 | 37 | 37 | 3 | 56.5 | 8,328 | 223 |
| C_courtyard | ring of decks round a 24 x 24 open court; ground stair, no ramp | 3 | 21 | 21 | 3 | 56.5 | 6,372 | 158 |
| D_bridgehead | T1 south half with stubs on three sides: a crossing point between blocks | 3 | 16 | 16 | 3 | 56.5 | 5,640 | 123 |
| E_terraces | stepped terraces down to the south, up to T4 (+64) on the north row | 4 | 36 | 36 | 3 | 72.5 | 8,100 | 213 |
| F_spire | spire quarter: small decks clinging to the core at every tier to T4 | 4 | 12 | 12 | 2 | 72.5 | 5,328 | 124 |
| G_gantry | thin scaffold: one-cell walkways in a U at T1, cross gantries at T2 | 3 | 20 | 20 | 3 | 56.5 | 5,700 | 169 |
| H_sump_frame | low Sump block: one broad T1 deck on a forest of columns, core to T3 | 3 | 17 | 17 | 3 | 56.5 | 4,956 | 127 |
| I_crossroads | T1 cross over a ground crossroads, stubs on all four sides; T2 ring, open stair in the middle | 3 | 22 | 22 | 3 | 56.5 | 7,320 | 164 |
| J_canyon | market canyon: two deck walls either side of an open slot, bridged at T1 and T2 | 3 | 24 | 24 | 4 | 56.5 | 7,092 | 198 |

## What is the same in every block

- 12 m cells, decks at +16 / +32 / +48 (and +64 in E and F), 1.5 m thick, solid, 1.1 m solid parapets on open edges (HUMAN: D3, D4, D8; thicknesses ASSUMED).
- Tower core always in the NE cell, with the v1 switchback stair; a door at each tier where a deck meets its west or south face, and both doors at ground level. Rotate the block in Terrain Builder to put the core on another corner.
- Bridge stubs are 6 x 6 m on a cell's mid-point, so two blocks 60 m apart on centres meet across a 12 m street wherever their stubs face each other.

## New in v2

| Change | Why |
|---|---|
| Open scaffold stairs: 3 m wide, one tier (16 m) over two cells, 34 deg, 64 steps, rails both sides | a second way up that is not the core; gives blocks without a ramp a ground entry |
| Sloped Geometry under every stair flight (core and scaffold) | v1 had none, so a player could walk into a flight's underside |
| T4 (+64 m) and core height = top tier + 8 m | D3 "more if we can"; used in E and F only |
| Build fails if any deck cell is unreachable from a ground entry, or any AI path edge leaves the walkable surface | so a bad layout cannot be exported by mistake |

## Checks (MEASURED on each model; all ten pass)

- AI path edges sampled at 11 points: 0 leave the Roadway in every block.
- Every deck cell's AI position is reachable from a ground entry in every block.
- Steepest AI path edge: 34.2 deg (scaffold stairs); ramps 18.4 deg.
- Bounding sphere 43-53 m; E (T4) is the largest. Whether Arma is happy with that size: UNSURE (test T2).

## Your side and the tests

The Arma steps are the same as v1 (`../greybox_v1/BLK48_greybox_v1_handoff.md`): set LOD types, mass, roadway surface, export, a config class per block. **I suggest exporting only A, D and E first** for tests T2 (AI climbing), T2b (AI between two D blocks across stubs) and T3 (players). Then all ten go into the T5 performance field once one of them works in-engine.
