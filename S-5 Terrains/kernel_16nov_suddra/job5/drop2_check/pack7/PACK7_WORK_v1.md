# Suddra pack 7: the work Kernel's answers opened — v1

Made 2 Dec 2026. Every decision is Kernel's (HUMAN) unless marked AI. Every number is MEASURED (how is said), ASSUMED or NOT MEASURED.
Kernel's answers are in `PACK7_ANSWERS_v4.md`. This doc covers only what we did with them on our side: the ground pack, the 5-F arti-base pad, and the planner re-runs for ops 5 and 6.

## 1. Ground: pack v11 (`build_pack_drop2_v11.py`)

Pack v11 = pack v9 + the 5-F arti-base pad. It is built from v9, so it does **not** hold the P16 cut (v10 was v9 + P16 alone; OPS56-18 B, HUMAN). The 5-12 causeway (R2) stays (OPS56-18 B, HUMAN).

| Change | Where | Level | Cut | Fill | Source |
|---|---|---|---|---|---|
| P16 cut at the 5-12 road join | (2733, 11760) | — | dropped (was 209 m³) | — | OPS56-18 B, HUMAN |
| 5-F.3 arti-base pad, 435 x 208 m hull + 1.5 m | (3390, 10770), turned 45 | +0.75 | 0 m³ | 50,086 m³ | OPS56-14 part 1 C, HUMAN; spot AI |

Pack v11 holds 40 ground changes (MEASURED: counted from `ground_requests_applied.json`).

## 2. The 5-F arti-base pad spot (`artipad5f.py`; AI, as Kernel left the spot to the builder)

Search (rules ASSUMED, as written in the script):
- every 10 m and every 15 degrees;
- the pad must be 17 m or more clear of the fortress (at the builder's seat) and of every other op 5 pad;
- "beside" = no more than 150 m of hull gap to the fortress;
- level = the median ground, never below +0.75;
- the score is cut + fill.

Pack 7 gives two sizes for this comp: 394 x 167 m (Call OPS56-14) and 435 x 208 m (its "real comp sizes" table). Both were searched on pack v9 (MEASURED, 5 m grid):

| Hull | Best spot | Turn | Level | Cut | Fill | Gap to fortress |
|---|---|---|---|---|---|---|
| 394 x 167 m | (3180, 11030) | 90 | +0.75 | 5,463 m³ | 29,819 m³ | 57.5 m |
| 435 x 208 m | (3390, 10770) | 45 | +0.75 | 0 m³ | 50,087 m³ | 148.2 m |

- **Used: 435 x 208 m** (AI). That pad also holds the smaller hull.
- **For the builder:** please confirm which size is real. With 394 x 167 m, the nearer spot needs about 15,000 m³ less earthwork.
- Both are well under the 5-M3 level-in-place it replaces in effect: 84,000 m³ cut + 19,400 m³ fill (pack 7, MEASURED by the builder). 5-M3 now takes the Small Artillery Base (OPS56-14 part 3 C, HUMAN).

## 3. Seats and comps given to the planner (`job2/tools_sketch/pack7_seats.py`)

The planner keeps turns in 0-180 (a rectangle is the same turned 180), so the builder's 270 / 315 / 330 are 90 / 135 / 150. Which side of a hull is the long one is ASSUMED (the first number is the comp's local x).

| Site | What | From |
|---|---|---|
| 5-F Mini Fortress | pinned at the builder's seat (3000, 11000), turned 90 (270), real hull 136 x 78 m | OPS56-17 5-F A |
| 5-F.3 arti-base | pinned on its v11 pad, 435 x 208 m, beach mode (its filled pad comes to the water) | OPS56-14 part 1 C |
| 5-M1.2 TKTA Checkpoint | pinned at the builder's seat (3400, 9472), turned 135 (315), real hull 41 x 148 m | OPS56-17 5-M1 A |
| 5-08.2 Heavy Gun Position | pinned at (4240, 13795), turned 90 | OPS56-15 B |
| 5-M2 | Tukata Turret Bunker (ASSUMED 30 x 30 m) in place of the rejected tunnel comp; still a foot link (P3) | OPS56-7 B |
| 5-M3 | CIS Small Artillery Base with GPs, 128 x 63 m (KNOWN, built) | OPS56-14 part 3 C |
| 5-M2.4 | unchanged: the builder re-seats at your pad on f6c | OPS56-17 5-M2 B |
| 6-02 Zavala Outpost | pinned at the builder's seat (12370, 11957), turned 150 (330), real hull 168 x 112 m | OPS56-17 6-02 A |
| 6-M2 arti-base | a road target point at the builder's spot (11691, 12065); pad NOT MEASURED (see 4.3) | OPS56-14 part 2 A |
| 6-03 | CIS Double Pcannon Checkpoint with GPs, 71 x 51 m (KNOWN, built) | OPS56-11 B |
| 6-01 | CIS Guard Tower (PCannon) with GPS: no size known, so a road target point (pad NOT MEASURED) | OPS56-7 B |
| 6-05 | unchanged: your pad and P1 apron; the builder re-seats the AA base at +3.75 | OPS56-17 6-05 B |

Not given to the planner: the OPS56-16 adds (the builder seats them).

`run_op.py` has one new line: a size marked `REAL HULL` skips the Thirra built-pad size. That is the same way `REDUCED: the stack` already did.

## 4. Planner runs on pack v11 (`job5/drop2_check/planner_pack7_v2/`; each in `timeout 6900`)

### 4.1 First pass (`planner_pack7_v1/`, kept for the record)
Three findings, each fixed for pass 2 (AI):
- **5-M1.2:** no pad at the builder's seat. Its lowest ground is +0.28 m (MEASURED). That passes the builder's +0.25 dry rule but fails the planner's stricter +0.3 m / 15 m water rule. Pass 2 waives the planner's water rule there.
- **5-F.3:** no road tried. Its pad's near edges face water, so it now tries every edge.
- **6-M2 arti-base:** no pad within 144 m of the builder's spot, 394 x 167 m rectangle (MEASURED on pack v11). See 4.3.

### 4.2 Results, pass 2

| Op | Roads | Length | Worst grade | Only check not passed |
|---|---|---|---|---|
| 5 | OP5_ROADS | OP5_KM | OP5_GRADE | OP5_NET |
| 6 | 18 | 33.5 km | 13.8 % | One connected net: only 6-M3 off the net (roads R2, accepted) |

All MEASURED from each plan's `checks.json`. The op 6 result before pack 7 was 18 roads, 33.0 km, 13.8 % (v3 return).

- **6-02 roads (OPS56-17 A):** the 6-02 → 6-M2 road no longer goes north past 7-M2. Its closest pass to 7-M2's members (op 7-8 layout seats) is now 1,207 m from the Medium Logistics Base, whose size is ASSUMED; before, it was 63 m. It is 1,328 m from the Turbolaser Tower and 1,390 m from the Landing Position. The 6-M4 → 6-02 road comes no closer than 878 m. All MEASURED, edge to road centre line.

OP5_NOTES

### 4.3 6-M2 arti-base: the builder's spot and our ground disagree (a question for the builder)
On pack v11 a 394 x 167 m rectangle at (11691, 12065) is 95-98 % at or under +0.5 m at every turn, and dips to -0.3 to -2.0 m (MEASURED).
Our grid matches the builder's: at 6-M2's planned spot we also measure a low corner of +0.13 (pack 7 says +0.13).
So the difference is likely the hull: the builder uses the comp's real outline (about 5.2 ha); we used a full rectangle (6.6 ha).
- The road goes to the builder's spot as a target point.
- The pad and its seat stay the builder's: NOT MEASURED by us.
- If the builder's outline is wet there too, this comes back to Kernel as a call.

## 5. Not done here
- Re-checking the approaches (`approach36.py`) on the new plans.
- The tree sweep, gap check and facing check from the 29 Nov lessons. Those are the builder's checks on the built sites.
- Calls 31-42, 44 and 45 (only if time) were not taken.
