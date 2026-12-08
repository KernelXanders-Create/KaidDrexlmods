# K1, landform A: THE SOUND (sheet v1)

Plan view: `K1_A_SOUND_PLAN_v2.png` (HUMAN: accepted; v2 enlarges the peak and moves the Sound label clear of the ice-road poles; v1 kept for the record). Choices behind it: `K1_DECISION_LOG_v1.md`.

## Landform story (HUMAN: drafted by the assistant in Kernel's chosen direction, read and approved by Kernel; every line ASSUMED as design)

1. **Bedrock.** The province is old, hard granite and gneiss. Ice ground it into two plateaus 150-250 m high, the north one (the airfield) and the south one (the farm belt). The farm belt's open fields lie on a skin of rubble and soil the ice left behind.
2. **The lone peak.** The peak is a younger plug of even harder rock that the ice could not grind down. The ice parted round it, so it stands alone at about 900 m. Where the hot plug baked the rock around it, a ring of hard, mineral-rich hills formed. That ore is why the mine is in the ring hills.
3. **The Sound.** The ice sheet poured west off the high ground along an old river line and gouged the fjord: deep, nearly straight, with walls 100-150 m high. Its two narrows are where the rock was hardest.
4. **The sill.** Where the glacier's front stood longest, it dumped a bar of rubble across the mouth. That bar is the sill, 10-15 m under water. Swell and current keep the sea outside it open, so the ice ends there.
5. **The Port's bench.** During the same halt, meltwater spread a broad gravel fan on the south side of the mouth. It is the only low, flat, dry ground at the water's edge, and the Port's 45 ha stand on it.
6. **The terraces.** As the ice thinned and the land rose back up, old shorelines were left as steps along the fjord walls. The Capital climbs them at the head, where they are widest, and the fishing town sits on one on the north wall.
7. **River and reservoir.** Meltwater off the peak cut the valley the river follows down to the head of the Sound. The dam closes that valley at its narrowest point, below the ring hills.
8. **The west coast.** Hard rock stands out as headlands (the lighthouse point, the points at the north beach) with sandy coves between them. The drift runs south, so the longest beaches are where the coast curves round to the south: the south beach and the south coast. A flat rock shelf, cut by the waves, runs 600-900 m out at 0-20 m deep.
9. **The Keep hills.** An older block of folded rock in the south-east is too rough to farm and was left to forest. It provides the timber and the crag for the Keep.
10. **Where the other towns stand:** the garrison town and the airfield on the flat north plateau; the rail-yard town on a broad saddle where the two lines meet; the company town on the floor of the ring valley; the resort town on a bench at the peak's foot; the sawmill town on a flat by a stream in the Keep hills; the cannery town in a cove behind a headland.

## Numbers (HUMAN: accepted 7 Dec)

| Measure | Landform A | Tag |
|---|---|---|
| Land area | 186 km² (plus 7.2 km² of walkable ice; open sea 32 km²) | MEASURED: cells counted on the concept plan at 15 m |
| Coast length | 17.1 km open coast, plus 14.1 km of Sound shore | MEASURED: length of the drawn shoreline at plan scale; a real shoreline with every cove will be longer |
| Land under 10° | 88.6 % (89 % on v1; the broader peak on v2) | ASSUMED: slope of illustrative heights, not a heightmap; house-rule floor is 75 % |
| Forest share | 39.4 % of land (dark frame 35.4 % + Keep block 4.0 %) | MEASURED on the plan; below Chernarus's 44 % by choice (decisions 8 and 10) |
| Start to the Seat | north beach 11.3 km; south beach 14.2 km; south coast 14.1 km; south edge 13.1 km | MEASURED: straight line to the Seat at 13,300 / 12,700 |
| Port city bench | 45 ha | ASSUMED: inside K2's 40-50 ha target |
| Capital bench | 57 ha (north terrace 32 + south terrace 25) | ASSUMED: inside K2's 50-60 ha target; must hold with ramps of 8 % or less, unproven (weak point) |

## Districts (HUMAN: accepted 7 Dec)

Centres are the centroids of each district's objectives in `objectives_draft.json` (MEASURED). Reasons unchanged from the design summary.

| District | Centre (x / y) | How it sits on landform A |
|---|---|---|
| Port city | 3,340 / 6,500 | Gravel bench at the sill, south shore |
| North shore | 4,160 / 10,440 | Terraces on the fjord's north wall and the beaches beyond the mouth; two fishing towns on the shore ring road |
| Capital | 8,200 / 7,700 | The terraces either side of the fjord head, with the two high bridges |
| Farm belt | 5,930 / 3,380 | Open plateau south of the Sound, lightly treed under the dark frame; the inland main line crosses it |
| Rail junction | 10,830 / 5,570 | Where the coastal and inland lines meet and split for the south and east edges |
| Airfield plateau | 8,600 / 12,260 | Open plateau above the north wall; runway on its flattest part; spur from the north ring road |
| Keep hills | 12,300 / 2,350 | South-east, in their own forest block |
| Mines valley | 12,020 / 8,520 | Ring hills on the peak's south side; the dam upstream |
| The Seat | 13,130 / 12,450 | The lone peak, the resort town at its foot |

Flags: the airfield plateau is the Seat's nearest neighbour (4.7 km, MEASURED: straight line from its centre to the Seat at 13,300 / 12,700); the north-west and west-coast squares have one site each (from the design summary's coverage check, section 3.2; for K3).

## Honest weak points (HUMAN: Kernel chose these three from six candidates)

1. **Lanes along the Sound.** The coastal rail runs on a shelf on the fjord wall, the shore ring roads sit on narrow terraces, and the ice itself is open with no cover. Fights along the Sound may squeeze into long, narrow corridors, which the house rules work against. (ASSUMED: judged from the plan, not tested.)
2. **The ice is unproven.** No ice texture exists in the modset, so the Sound is snow-covered flat land at sea level beside open sea. UNSURE: whether it reads as ice or as a white field, whether the edge at the sill reads as a beach, and whether AI and vehicles treat it as normal ground. Settled by an engine test on the first prototype cell, ice-road objects included.
3. **A bright inland.** At 39.4 % forest, below Chernarus's 44 %, the farm belt and the airfield plateau are wide snowfields: glare under low grey light and long crossings with no cover, the "bare, bright, sparse" problem from Thirra. (ASSUMED.)
