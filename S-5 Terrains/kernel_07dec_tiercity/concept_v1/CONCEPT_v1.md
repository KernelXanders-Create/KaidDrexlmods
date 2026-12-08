# Tier city: concept v1 (working codename, map name open: D1)

An all-urban, enclosed Arma 3 terrain: a canyon of metal megastructure with street tiers stacked over a ground floor. In the spirit of a smuggler's-moon undercity or a planet-wide capital's lower levels, as an **original setting**: our own names, models and textures, no copied assets.

Tags follow the Suddra jobs: **HUMAN** = your pick; **AI** = my suggestion, not reviewed; **UNSURE** = needs an engine test; **ASSUMED** = a number I chose that a test or a model may change. Nothing here has been tested in Arma (no Arma 3 in this container). Every pick below is AI until you rule on it in `DECISIONS_v1.md`.

Drawings: `section_v1.png` (cross-section), `module_kit_v1.png` (walkable kit plans). Source: `tools/section_v1.py`.

---

## 1. The idea in one paragraph

The heightmap is the **floor** (T0): a flat-ish grid of real Arma roads where vehicles, AI convoys and hover armour fight in permanent shade. Above it, **three walkable deck tiers** (T1-T3) hang between **tower cores**, joined by bridges, ramps, stair towers and scripted lifts. Light wells (gaps in the decks) let the sun and air units down to the floor. A ring of tall, non-enterable **edge walls** closes the horizon on every side, so the player never sees open country: the map is "enclosed" by architecture and smog, not by a roof. Above T3, spires and antennas are visual only.

## 2. Why this shape (Arma constraints that drive it)

| Constraint | What it means for us | Tag |
|---|---|---|
| Vehicles and AI drivers only path reliably on **terrain roads** (and road-linked bridges) | All vehicle traffic lives on T0. Upper tiers are infantry, hover and air. | AI; vehicle AI on raised decks UNSURE (test T2) |
| Infantry AI plans paths on the **terrain** plus each building's **Paths LOD**; it does not treat a loose deck object as navmesh | AI on decks is the project's biggest risk. Decks must be built so AI can use them (see §5), or upper-tier AI is garrison-only. | UNSURE, test T1 first |
| Walking on an object needs a **Roadway LOD**; collision needs a **Geometry LOD** of convex parts; bullets need **Fire Geometry**; AI sight needs **View Geometry** | Every walkable module carries all four, plus Paths LOD. This is the core modelling work. | engine fact |
| Arma has **no real occlusion culling** and no baked ambient occlusion | A dense city renders everything in view distance and the under-deck streets will look too bright. Low view distance + smog fog is both the look and the performance fix; under-deck light needs dark materials and placed lamps. | UNSURE until test T4 |
| Very large single objects (over ~50-100 m) can pop or misbehave in collision | Build towers and edge walls from stacked sections, not one mesh. | ASSUMED size limit |
| A heightmap cannot overhang | Every tier above T0 is objects. The heightmap only shapes the floor (and can drop into a deep "sump" district). | engine fact |

## 3. Scale and levels (AI proposal; D2, D3)

| Item | Proposal | Note |
|---|---|---|
| Terrain size | 4096 x 4096 m, heightmap 2048 (2 m cells); playable city about 2 x 2 km in the middle, the rest edge walls and backdrop | 2 x 2 km of full-density city is already ~50-100k objects (ASSUMED, measure in test T5) |
| Tier step | **16 m** floor-to-floor: T0 +0, T1 +16, T2 +32, T3 +48 | gives 14.5 m clear under a 1.5 m deck: room for hover armour, walkers and gunships at low speed |
| Deck thickness | 1.5 m (girders under a plate) | ASSUMED |
| Module grid | **12 m** (every walkable piece is 6, 12 or 24 m on a side) | one T0 road lane set fits 12 m; matches 3 x 4 m storeys in tower cores |
| Tower cores | 16-24 m square, 80-150 m tall, enterable at each tier only (not every floor) | keeps interiors few and Paths LODs short |
| Edge walls | 150 m+ tall, non-enterable, windows lit by emissive material | the "enclosure" |
| Spires | 150-400 m, simple objects, no walk LODs | skyline only |

## 4. Districts (first pass; D5)

1. **Sump** (floor sunk 10-20 m in the heightmap): flooded drains, scrap, the darkest streets. Vehicle-hostile.
2. **Freight grid** (T0): wide roads, depots, loading bays. The vehicle battle space.
3. **Market decks** (T1-T2): dense deck-edge shopfronts, narrow bridges, light wells. Close-quarters infantry.
4. **Spire quarter** (T2-T3): broad open decks, landing pads, tower lobbies. Long sightlines between towers, air insertions.
5. **Spaceport cut**: one big open bay through all tiers for gunship landings and a vertical fight.

## 5. The walkable prop kit (the main modelling job; D4, D6)

All modules on the 12 m grid, all metal plate and girder, all with these LODs:

| LOD | Purpose | Rule for our kit |
|---|---|---|
| Resolution 0-3 | what you see | ~5-15k tris for a deck tile at LOD0 (ASSUMED budget) |
| Geometry | collision, mass | convex boxes only; deck plate, each rail, each girder as its own component |
| Roadway | where feet (and wheels) stand | top face of the deck, ramp, stair treads as a smooth ramp; surface type metal |
| Fire Geometry | bullets | plate is solid; grating decks let rounds through (a gameplay choice, D6) |
| View Geometry | AI sight | rails and grates transparent, plate opaque |
| Paths | AI routes | in/out points at every deck edge that can meet a neighbour |
| Shadow volume | sun shadows under decks | closed, simple slab: this is what darkens the streets below |
| Memory | ladders, lamps, lift ends | `ladders[]` start/end points; light points for lamps |

| Module | Size (m) | Use |
|---|---|---|
| D1 deck | 12 x 12 | base tile, rails optional per edge |
| D2 deck | 12 x 24 | long span between cores |
| B1 footbridge | 6 x 24 | over a light well |
| R1 ramp | 12 x 24 | +8 m half-tier at 1:3 (18°); two plus a landing link one tier |
| S1 stair tower | 12 x 12, 64 m tall | switchback stairs T0 to T3, an exit at each tier |
| C1 junction | 12 x 12 | X / T / L by rail set |
| P1 pillar / girder set | on grid points | simple object, not walked |
| E1 deck-edge unit | 12 x 4 | enterable one-storey shopfront |
| L1 lift shaft | 6 x 6 | scripted cab between tiers (players; AI teleport or none) |
| K1 tower core section | 16 x 16 x 16 | one tier of a tower; stack to height; lobby variant at each tier |

**AI on decks: three ways to build it (D6 asks you to choose).**
- (a) **Block-as-building:** a whole city block (cores + decks + ramps) is ONE object with one Paths LOD, so AI walks the whole block. Heavy, less modular, but AI works inside it.
- (b) **Loose tiles:** small modules placed in Terrain Builder. Fully modular; AI on decks likely broken, so upper tiers are garrison/static AI and players.
- (c) **Hybrid:** loose tiles for looks, plus a few "block" objects where AI must move (objective areas).

My lean is (c), but only after test T1 shows what AI does on a plain deck. That test needs no art, just a grey box.

## 6. Look

Rusted and painted steel, grating, rivet strips, pipe bundles under decks, hazard stripes at edges, holo-sign boards (emissive), steam vents (particle effects), cables slung between towers. Colour: dark gunmetal and rust with sodium-orange and cyan light. Fog always on, 300-600 m view distance in missions. All original models; the 41st's 3AS/Legion props can dress the streets.

## 7. First tests (before any final art)

| # | Test | Pass |
|---|---|---|
| T1 | Grey-box D1 x 4 + R1 at +16 m on a flat test terrain (or VR). Order an AI squad from the ground onto the deck and across it, 5 runs | AI reaches the far edge without falling or walking to the ground below |
| T2 | Same with the block-as-building version (one object, one Paths LOD) | AI routes up the ramp and across |
| T3 | Players walk, run, prone, and vault on deck, ramp, stairs; drop a vehicle on a deck | no falling through, no jitter at tile joins |
| T4 | Shadow volume on a 24 x 24 deck at +16 m: how dark is the street below at noon? | visibly shaded street |
| T5 | 500 m x 500 m of duplicated modules: FPS at 400 m view distance, 10 players | playable FPS (target to agree) |
| T6 | Gunship flies under a T1 deck between cores | no collision surprises |

## 8. What I can build here next

- A **Blender build script** (like the MSE ones) for the grey-box test modules D1 and R1 with all LODs named for the Arma Object Builder add-on, ready to export for tests T1-T4.
- Then the art pass on the kit once D2-D6 are settled.
