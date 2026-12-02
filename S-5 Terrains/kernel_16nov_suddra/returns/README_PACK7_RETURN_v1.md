# Suddra: Kernel's pack 7 return — v1

Made 2 Dec 2026. Data and proposals only; no scripts (they stay in the repository: `job2/tools_sketch`, `job5/drop2_check/pack7`).
Every decision is Kernel's (HUMAN) unless marked AI. Every number is MEASURED, ASSUMED or NOT MEASURED.

## What is in it

| File | What it holds |
|---|---|
| `PACK7_ANSWERS.md` | Kernel's answers, in the pack 7 return format. Every dated call is answered: 29, 30, OPS56-7, -11, -14, -15, -16, -17 and -18. Two more rows are Kernel's calls on two approach findings. Two AI rows give the 5-F pad spot and its access fill, which Kernel left to the builder |
| `docs/PACK7_WORK_v1.md` | What we did with the answers: ground packs v11 to v13, the 5-F arti-base pad, the planner passes, and the approaches re-check |
| `plans/op5/` | The op 5 plan on pack v13 (pass 4): plan, checks, map picture, run log |
| `plans/op6/` | The op 6 plan on pack v11 (pass 5): plan, checks, map picture, run log |
| `ground/ground_requests_applied_pack_v13.json` | All 41 ground changes in pack v13, in order. This is the ground for the next terrain drop |
| `checks/approaches36_pack7_v2.json` | The approaches check on the final plans |
| `checks/artipad5f_*_v2.json` | The 5-F arti-base pad search at both hull sizes |

## In short

- **Call 29 (the Refinery): C Rim Ring + core, as drawn (HUMAN).** It was picked after the Tue 09:00 deadline.
- **Call 30:** clean outside, with tufa towers; tank rafts (HUMAN).
- **Ground:** pack v13 = v10 without the P16 cut, plus the 5-F arti-base pad (52,665 m³ fill) and its access fill (2,331 m³). It holds 41 changes (MEASURED).
- **Plans** (only "one connected net" fails, at sites already accepted as off the net):

  | Op | Roads | Length | Worst grade | Off the net |
  |---|---|---|---|---|
  | 5 | 20 | 25.2 km | 12.8 % | 5-02 |
  | 6 | 18 | 33.9 km | 13.8 % | 6-M3 |

- **Approaches** (MEASURED): 21 with a road on that side, 10 with no road at the site, 8 with no road on that side, 1 not a land way.

## Open items for the builder
1. **The arti-base's real size.** Pack 7 gives 394 x 167 m (OPS56-14) and 435 x 208 m (its size table). We padded 5-F for the larger one.
2. **6-M2's arti-base spot.** On our ground, a 394 x 167 m rectangle at (11691, 12065) is 95 % at or under +0.5 m (MEASURED). Our grid matches yours at the planned spot (+0.13). Is the difference your real outline? The road goes to your spot as a target point.
3. **6-01's new comp,** CIS Guard Tower (PCannon) with GPS, has no size in our table. Its pad is NOT MEASURED.

## Open items for Comedian (ops 7-8)
- The road from 6-M2's new arti-base spot winds past 7-M2: 67 m from the Medium Logistics Base (size ASSUMED), 102 m from the Landing Position, 148 m from the Turbolaser Tower (MEASURED).
- Still waiting on Comedian: the Mound camp spot (then the third gun), call 28, and the Escape Pad against op 7's real outline.

## Not done
- Calls 31-42, 44 and 45 (only if time).
- The builder's own checks on built sites: tree sweep, gap check, facing check.
