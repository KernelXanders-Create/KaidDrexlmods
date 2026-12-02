# Suddra pack 7: the work Kernel's answers opened — v1

Made 2 Dec 2026. Every decision is Kernel's (HUMAN) unless marked AI. Every number is MEASURED (how is said), ASSUMED or NOT MEASURED.
Kernel's answers are in `PACK7_ANSWERS_v4.md`. This doc covers only what we did with them on our side:
- the ground packs;
- the 5-F arti-base pad and its way in;
- the planner re-runs for ops 5 and 6;
- the approaches re-check.

Each planner run was wrapped in `timeout 6900`.

## 1. Ground: pack v13 is the pack for the next terrain drop

| Pack | Built from | What it adds | Builder |
|---|---|---|---|
| v11 | v9 | the 5-F arti-base pad at (3390, 10770) | `pack7/build_pack_drop2_v11.py`. Replaced: no dry way in (section 2) |
| v12 | v9 | the 5-F arti-base pad at (3350, 10770), with a dry land link | `pack7/build_pack_drop2_v12.py` |
| **v13** | v12 | the 32 m access fill from that pad's NW edge to dry ground | `pack7/build_pack_drop2_v13.py` |

All three are built from **v9**, which is v10 without the P16 cut (OPS56-18 B, HUMAN). The 5-12 causeway (R2) stays (OPS56-18 B, HUMAN).

What pack v13 changes against pack v10 (MEASURED on the 5 m grid):

| Change | Where | Level | Cut | Fill | Source |
|---|---|---|---|---|---|
| P16 cut at the 5-12 road join | (2733, 11760) | — | dropped (was 209 m³) | — | OPS56-18 B, HUMAN |
| 5-F.3 arti-base pad, 435 x 208 m hull + 1.5 m | (3350, 10770), turned 45 | +0.75 | 0 m³ | 52,665 m³ | OPS56-14 part 1 C, HUMAN; spot AI |
| 5-F.3 access fill, 66 m x 32 m | (3195, 10925) to (3149, 10972) | +0.75 | 0 m³ | 2,331 m³ | AI (section 2) |

Pack v13 holds 41 ground changes (MEASURED: counted from its `ground_requests_applied.json`). No change lands on an ops 7-8 site: the new pad and fill are 2,966 m from the nearest ops 7-8 point (7-06) and 4,387 m from the nearest ops 7-8 member hull (7-M3) (MEASURED).

Op 6 was planned on v11. v11 and v13 differ only round the 5-F pad. The new pad and fill are 5,170 m from the nearest op 6 pad (6-04) and 5,206 m from the nearest op 6 road (MEASURED), so the op 6 plan holds on v13.

## 2. The 5-F arti-base pad (`pack7/artipad5f.py`; the spot is AI, as Kernel left it to the builder)

**Search rules** (ASSUMED where marked, as written in the script):
- every 10 m and every 15 degrees;
- 17 m or more clear of the fortress (at the builder's seat) and of every other op 5 pad;
- "beside" = no more than 150 m of hull gap to the fortress (ASSUMED);
- level = the median ground, never below +0.75;
- score = cut + fill;
- **land link** (added in v2 of the script): the straight line from the pad to the fortress, at their nearest points, stays above +0.5 m.

**Two sizes.** Pack 7 gives 394 x 167 m (Call OPS56-14) and 435 x 208 m (its "real comp sizes" table). Both were searched on pack v9 with the land link (MEASURED):

| Hull | Best spot | Turn | Level | Cut | Fill | Gap to fortress |
|---|---|---|---|---|---|---|
| 394 x 167 m | (3180, 11030) | 90 | +0.75 | 5,463 m³ | 29,819 m³ | 57.5 m |
| 435 x 208 m | (3350, 10770) | 45 | +0.75 | 0 m³ | 52,666 m³ | 117.0 m |

- **Used: 435 x 208 m** (AI). That pad also holds the smaller hull.
- **For the builder:** please confirm which size is real. With 394 x 167 m, the nearer spot needs about 17,500 m³ less earthwork and no access fill.
- Both are well under the 84,000 m³ cut + 19,400 m³ fill of the 5-M3 level-in-place (pack 7, MEASURED by the builder). 5-M3 now takes the Small Artillery Base instead (OPS56-14 part 3 C, HUMAN).

**Way in (AI).**
- The planner leaves a pad only from its edge midpoints. At all four of this pad's midpoints, the ground 2-60 m out is under +0.3 m (MEASURED).
- So pack v13 adds a fill from the NW edge midpoint (the side facing the fortress) to the first ground that stays above +0.5 m for 10 m: 66 m long.
- It is 32 m wide because the router keeps a road's centre line 10 m (2 cells) off water. That is `wband` in `planner.py`; a 12 m fill was tried first and no road could use it.

## 3. Seats and comps given to the planner (`job2/tools_sketch/pack7_seats.py`, `op5i.py`, `op6f.py`)

The planner keeps turns in 0-180 (a rectangle is the same turned 180), so the builder's 270 / 315 / 330 are 90 / 135 / 150. Which side of a hull is the long one is ASSUMED (the first number is the comp's local x).

| Site | What | From |
|---|---|---|
| 5-F Mini Fortress | pinned at the builder's seat (3000, 11000), turned 90 (270), real hull 136 x 78 m | OPS56-17 5-F A |
| 5-F.3 arti-base | pinned on its pack pad, 435 x 208 m, beach mode | OPS56-14 part 1 C |
| 5-M1.2 TKTA Checkpoint | pinned at the builder's seat (3400, 9472), turned 135 (315), real hull 41 x 148 m. It is now the op 5 trunk's stop (AI, see 4.1) | OPS56-17 5-M1 A |
| 5-M1, 5-M1.3 | searched round the TKTA checkpoint; 5-M1.3 out to 150 m (AI, see 4.1) | — |
| 5-08.2 Heavy Gun Position | pinned at (4240, 13795), turned 90 | OPS56-15 B |
| 5-M2 | Tukata Turret Bunker (ASSUMED 30 x 30 m) in place of the rejected tunnel comp; still the P3 foot link | OPS56-7 B |
| 5-M3 | CIS Small Artillery Base with GPs, 128 x 63 m (KNOWN, built) | OPS56-14 part 3 C |
| 5-M2.4 | unchanged: the builder re-seats at your pad on f6c | OPS56-17 5-M2 B |
| 6-02 Zavala Outpost | pinned at the builder's seat (12370, 11957), turned 150 (330), real hull 168 x 112 m | OPS56-17 6-02 A |
| 6-M2 arti-base | road target point at the builder's spot (11691, 12065); pad NOT MEASURED (see 4.3) | OPS56-14 part 2 A |
| 6-03 | CIS Double Pcannon Checkpoint with GPs, 71 x 51 m (KNOWN, built) | OPS56-11 B |
| 6-01 | CIS Guard Tower (PCannon) with GPS: no size known, so a road target point (pad NOT MEASURED) | OPS56-7 B |
| 6-05 | unchanged: your pad and P1 apron; the builder re-seats the AA base at +3.75 | OPS56-17 6-05 B |

Not given to the planner: the OPS56-16 adds (the builder seats them).

`run_op.py` has one new line: a size marked `REAL HULL` skips the Thirra built-pad size. That is the same way `REDUCED: the stack` already did.

## 4. Planner runs

### 4.1 What each pass found and what changed (AI fixes)

| Pass | Folder | Found | Fix |
|---|---|---|---|
| 1 | `planner_pack7_v1` (v11) | 5-M1.2 had no pad at the builder's seat. 5-F.3 had no road. 6-M2's arti-base had no pad within 144 m of the builder's spot | 5-M1.2: the planner's water rule waived there. Its lowest ground is +0.28 m, which passes the builder's +0.25 dry rule (MEASURED). 5-F.3 tries every edge. 6-M2's arti-base becomes a target point |
| 2 | `planner_pack7_v2` (v11) | op 6 clean. Op 5: 5-M1.2 still had no pad, because its hull overlaps the planner's own 5-M1 and 5-M1.3 seats (0 m gap, MEASURED). 5-F.3 still had no road | 5-M1.2 becomes the op 5 trunk stop and is seated first. Land-link rule added to the pad search, giving pack v12 |
| 3 | `planner_pack7_v3` (v12) | 5-M1.2 seated. 5-M1.3 had no pad within 144 m once the trunk took its ground (35 m away on open ground, MEASURED). 5-F.3 had no road: every edge midpoint opens onto water | access fill (pack v13); 5-M1.3 searched out to 150 m |
| **4** | **`planner_pack7_v4` (v13)** | op 5 clean | — |
| **5** | **`planner_pack7_v5` (v11), op 6 only** | the approaches re-check (section 5): 6-M2's 179-degree approach had no road. Kernel: re-route (HUMAN) | `op6g.py`: the 6-M2.2 tower joins the net before the arti-base's target point (AI), so its own road reaches the net toward 6-01 |

### 4.2 Final plans: op 5 `planner_pack7_v4/op5`, op 6 `planner_pack7_v5/op6`

| Op | Pack | Roads | Length | Worst grade | Only check not passed |
|---|---|---|---|---|---|
| 5 | v13 | 20 | 25.2 km | 12.8 % | One connected net: only 5-02 is not reached; it was already foot / boat / air in the v3 return |
| 6 | v11 | 18 | 33.9 km | 13.8 % | One connected net: only 6-M3 is off the net (roads R2, accepted) |

All MEASURED from each plan's checks file. Every other check passes. Before pack 7 (v3 return), op 5 had 19 roads, 24.4 km, 12.8 %, and op 6 had 18 roads, 33.0 km, 13.8 %.

- **Op 5:**
  - 5-M2.5 is on the net now; it was off before (P10).
  - Junction steps are all 0.25 m or less, and no ramp is needed.
  - 5-F.3 joins the fortress by a 112 m road.
  - 5-M1.2 is at the builder's seat (level +0.5). 5-M1 is at (3385, 9385) and 5-M1.3 at (3330, 9330), both turned 135.
- **Op 6:**
  - The 6-03 join step is 0.32 m. That is within your P7 ramp allowance (0.7 m; the ramp spec covers a 0.67 m rise). The other join steps are 0.26 m or less.
  - The 6-M2.2 → 6-01 road is 1,231 m long, worst grade 7.4 %.
- **6-02 roads (OPS56-17 A):** the 6-02 → 6-M2 road no longer runs north past 7-M2. Its nearest pass to 7-M2's members (op 7-8 layout seats) is now:
  - 1,207 m from the Medium Logistics Base, whose size is ASSUMED (before: 63 m);
  - 1,328 m from the Turbolaser Tower;
  - 1,390 m from the Landing Position.

  The 6-M4 → 6-02 road comes no closer than 878 m. All MEASURED, member edge to road centre line.
- **For Comedian (ops 7-8): the 7-M2 pass has moved, not gone.** The road from the arti-base's new spot north of 6-M2 (OPS56-14 part 2 A) winds 5.9 km to the 6-M2.2 tower. It passes 7-M2's members at these distances (MEASURED, member edge to road centre line):

  | 7-M2 member | Distance |
  |---|---|
  | Medium Logistics Base (size ASSUMED) | 67 m |
  | Landing Position | 102 m |
  | Turbolaser Tower | 148 m |

  The old 6-02 → 6-M2 road passed at 63 m. No other op 6 road comes within 150 m of any ops 7-8 member.

### 4.3 6-M2 arti-base: the builder's spot and our ground disagree (a question for the builder)
- On pack v11, a 394 x 167 m rectangle at (11691, 12065) is 95-98 % at or under +0.5 m at every turn, and dips to -0.3 to -2.0 m (MEASURED).
- Our grid matches the builder's: at 6-M2's planned spot we also measure a low corner of +0.13 (pack 7 says +0.13).
- So the difference is likely the hull: the builder uses the comp's real outline (about 5.2 ha); we used a full rectangle (6.6 ha).
- The road goes to the builder's spot as a target point. The pad and its seat stay the builder's: NOT MEASURED by us.
- If the builder's outline is wet there too, this comes back to Kernel as a call.

## 5. Approaches re-check (`approaches36/approaches36_pack7_v1.json`)
`approach36.py` was run on op 3 `run_a6`, op 4 v5 and op 5 pack 7 pass 4. Op 6 was checked twice: on pass 2 (`approaches36_pack7_v1.json`) and on pass 5, the final (`approaches36_pack7_v2.json`). Its tolerance is 45 degrees (ASSUMED in the script).

| Result | Before (v4) | Op 6 pass 2 | Final (op 6 pass 5) |
|---|---|---|---|
| A road leaves the site on that side | 22 | 20 | 21 |
| No road at the site | 10 | 10 | 10 |
| No road on that side | 7 | 9 | 8 |
| Not a land way | 1 | 1 | 1 |

On pass 2, two approaches lost their road, both as a result of the pack 7 picks (MEASURED):
- **5-M3 North-west Battery, approach at 117 degrees:** the 5-M3 → 5-08 road now leaves 55 degrees off it.
- **6-M2 Terrace Batteries, approach at 179 degrees:** the 6-M2.2 → 6-M2 road leaves 55 degrees off it, now that the arti-base stands 456 m north.

Kernel's calls (`PACK7_ANSWERS_v5.md`, rows "approach 5-M3" and "approach 6-M2"):
- **5-M3: accept (HUMAN).** The approach is recorded as "no road on that side" by Kernel's decision.
- **6-M2: re-route (HUMAN).** Done in pass 5. The 6-M2.2 → 6-01 road now leaves at 191 degrees, 12 degrees off the approach (MEASURED).

## 6. Not done here
- The tree sweep, gap check and facing check from the 29 Nov lessons. Those are the builder's checks on the built sites.
- The town joins, hamlet and ways-in checks were not re-run. They do not touch the sites that moved.
- Calls 31-42, 44 and 45 (only if time) were not taken.
