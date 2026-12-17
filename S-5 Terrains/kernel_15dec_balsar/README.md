# Balsar set pieces: Kernel return K1 (Stage A, concepts)

**Done:** all 6 concepts (S1-A, S1-B, S1-C, S2-A, S2-B, S2-C), every part chosen or approved by Kernel (HUMAN). Included are CONCEPTS.md, 6 massing PNGs and concepts.json.
**Not done:** no sketches or side views. Nothing has been checked in game or on the heightmap. No class or comp name has been verified, and no room outside the outlines has been agreed.

| Id | Name | Tier | Objective | Kit |
|---|---|---|---|---|
| S1-A | North Headland Foundry | 2S | take the prototype out | vanilla bones, CIS skin |
| S1-B | East Shore Pump Station | P | close the valves, then blow the crown | CIS buildings, vanilla pipes |
| S1-C | River-Mouth Sluice | 2S | open the gates | library tower comps, built gate |
| S2-A | Dam Keep | P | pull the battle plans | vanilla bunkers, CIS skin |
| S2-B | Toe Line | P | silence the towers | library comps on built walls |
| S2-C | North-West Hive | P | stop the stream | CIS prefab bays |

## Assumptions
- The massing PNGs are drawn at **2 px = 1 m**, not 1 px = 1 m, so the labels can be read. Each one shows the scale and a scale bar.
- Ground levels come from the 5 m contours on the slot pictures. They're MEASURED there, but UNSURE against the heightmap. Two reference boards (S1-B and S2-C) were corrected after the contours were re-read.
- Heights, cut and fill, times and object counts are ASSUMED. `objects_estimate` in concepts.json is the top of each range.
- The slot outlines are used as given. G12 South Shore stays where it is.

## Open questions
1. **Room outside the outlines:**
   - S1-A: about 30-50 m more at the neck.
   - S1-B: about 20-30 m more east of the crown.
   - S2-C: room for the ridge pad past the west edge.
2. **AI inside buildings:**
   - S1-A and S2-A are vanilla. They wait on BLK48's large-vanilla-building test.
   - S1-B and S2-C use modset prefabs, which are untested.
   - S1-C and S2-B use library comps with tested garrison points.
3. **AI on placed decks:** the S1-A quays, the S1-C gate deck, the S2-B wall tops and the S2-C gallery. Suddra's W3 result isn't in the repo.
4. **Mission scripting needed:**
   - S1-A: a reinforcement wave.
   - S1-C: the gate effects and holding both towers.
   - S2-A: the terminal holds.
   - S2-C: the spawning stream, which is the whole objective.
5. **The shared dam:** S1-B's E1 at the east end, S2-A's crest block and S2-B's rear way in. Slot 1 and Slot 2 picks can touch here.
6. **G12 nearby** (MEASURED):

   | Concept | Distance to G12 |
   |---|---|
   | S2-A | 570 m |
   | S2-B | 245 m |
   | S2-C | 470 m |

   Are they in the same op?
7. **Heron Knob's anti-air range** over the S1-B pad and the S1-C LZ.
8. **The untested lake water** at the S1-A quays, the S1-B intake and the S1-C apron. Nothing needs a boat.
9. **The deepest cuts before the freeze:** S2-A about 10 m, S2-C about 8 m, S1-B about 6 m.
10. **S2-B is at the 1,500-object cap.**
11. **G05's name:** SLOTS.md has it as "to be renamed", but the command map still says 116078 Lakeside Works.
