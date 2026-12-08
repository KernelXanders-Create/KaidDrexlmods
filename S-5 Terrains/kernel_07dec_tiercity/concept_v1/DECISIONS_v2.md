# Tier city concept: decisions log v2

v2 records Kernel's rulings of 7 Dec on v1's open rows. HUMAN = Kernel's pick; AI = my suggestion, not reviewed; OPEN = waiting on a ruling.

| # | date | question | options | pick | source |
|---|---|---|---|---|---|
| D1 | 7 Dec | Map name and setting | (a) an original name now; (b) codename until later | OPEN (AI: (b), must be original) | AI |
| D2 | 7 Dec | Terrain size | (a) 2048 m; (b) 4096 m; (c) 8192 m | Whole map no smaller than 5 x 5 km. AI proposal: 5120 x 5120 m (2560 heightmap, 2 m cells). How much of it is full-density tiers: OPEN (D2b) | HUMAN (size floor); AI (5120) |
| D2b | 7 Dec | How much of the map is the full-density tiered city | (a) about 2.5 x 2.5 km core, ground-level districts and edge walls around it; (b) about 3.5 x 3.5 km; (c) the whole 5 x 5 km | OPEN (AI: (a), raise after perf test T5) | AI |
| D3 | 7 Dec | Tiers and step | (a) 3 at 16 m; (b) 2 at 20 m; (c) 4 at 12 m | 3 tiers minimum, more if performance allows. AI: 16 m step; T4 (+64 m) in the core districts if T5 passes | HUMAN (minimum); AI (step, T4) |
| D4 | 7 Dec | Module grid | (a) 12 m; (b) 10 m; (c) 16 m | (a) 12 m | HUMAN |
| D5 | 7 Dec | Districts | the five in §4 | OPEN (AI: keep all five) | AI |
| D6 | 7 Dec | AI on upper tiers | (a) block-as-building; (b) loose tiles; (c) hybrid | (a) block-as-building: each city block is one object with one Paths LOD | HUMAN |
| D7 | 7 Dec | "Enclosed" means | (a) edge walls + smog, open sky; (b) partial roof; (c) full roof | No open roof. Walls and smog plus an overhead cover: how it is built is OPEN (D7b) | HUMAN |
| D7b | 7 Dec | How the overhead is closed | (a) a real roof over the whole map; (b) a real roof over the core, smog ceiling elsewhere; (c) smog ceiling only: permanent overcast, fog and tall spires, no roof object | OPEN | AI |
| D8 | 7 Dec | Deck surfaces vs bullets | (a) solid plate; (b) plate and grating | (a) solid everywhere | HUMAN |
