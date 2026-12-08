# Tier city concept: decisions log v8

v8 adds Kernel's rulings on D16-D18. v7 added Kernel's 8 Dec rulings on the street layouts and the new open items D16-D18. v6 added the street-layout questions (D10b, D15) to v5. v5 added Kernel's fourth set of 7 Dec rulings to v4. HUMAN = Kernel's pick; AI = my suggestion, not reviewed; OPEN = waiting.

| # | date | question | pick | source |
|---|---|---|---|---|
| D1 | 7 Dec | Map name and setting | OPEN (AI: codename until later; must be original) | AI |
| D2 | 7 Dec | Terrain size | at least 5 x 5 km; AI: 5120 x 5120 m | HUMAN / AI |
| D2b | 7 Dec | Tiered city | 2.5 x 2.5 km stacked in the centre; outlying areas are approaches from two angles | HUMAN |
| D3 | 7 Dec | Tiers | 3 minimum, more if possible; AI: 16 m step, T4 +64 m where performance allows | HUMAN / AI |
| D4 | 7 Dec | Grid | 12 m | HUMAN |
| D5 | 7 Dec | Districts | 5 for now; revise after performance tests | HUMAN |
| D6 | 7 Dec | AI on upper tiers | block-as-building | HUMAN |
| D7 | 7 Dec | Overhead | open sky, smog roof | HUMAN |
| D8 | 7 Dec | Deck surfaces | solid everywhere | HUMAN |
| D9 | 7 Dec | Approach angles | south and west | HUMAN |
| D10 | 7 Dec | What the approaches hold | a gate and at least one CIS checkpoint each; AI: library comp checkpoint 400-800 m out on the road | HUMAN / AI |
| D11 | 7 Dec | Block size and variety | 48 x 48 m; at least ten variations of scaffolding and of streets | HUMAN |
| D12 | 7 Dec | The ten block layouts (greybox v2) | approved as built | HUMAN |
| D13 | 7 Dec | The ten street variations (`STREETS_v1.md`) | approved | HUMAN |
| D13b | 7 Dec | Street props | 3AS props (class names to collect from the editor) | HUMAN |
| D14 | 7 Dec | The city gate | gatehouse approved in principle; may be edited after visual confirmation (`gate_greybox_v1/`) | HUMAN |
| D10b | 8 Dec | CIS checkpoint on each approach | 3AS `3AS_CIS_Checpoint`, as mission objects (Zeus can move or rebuild it); AI: 600 m short of each gate | HUMAN / AI |
| D15 | 8 Dec | Street prop layouts S1-S10 | approved (v1); v2 adds our models (`streets_v2/`) | HUMAN |
| D15b | 8 Dec | New models the streets need | build them ourselves; greybox v1 done: STR_DRAIN48, STR_STAIR48, STR_BAYS48 (`street_kit_greybox_v1/`) | HUMAN / AI |
| D15c | 8 Dec | S2 market stall roofs | metal awnings: STR_AWNING6 (ours) | HUMAN |
| D15d | 8 Dec | S7 track | base-game Apex `Land_Track_01_10m_F` | HUMAN |
| D16 | 8 Dec | Sump floor depth | 16 m below T0 (one tier step); STR_STAIR48 is built to it | HUMAN |
| D17 | 8 Dec | Heightmap resolution | 1.25 m cells (4096 px for 5120 m); needed for the drain trough | HUMAN |
| D18 | 8 Dec | Class-name tag for our models | `Kernel_Streets` (e.g. `Kernel_Streets_Drain48`); mod folder `kernel_streets` | HUMAN |
