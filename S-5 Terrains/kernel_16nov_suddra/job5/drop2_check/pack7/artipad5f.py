"""Pack 7 OPS56-14 part 1 (C, HUMAN; spot: builder picks the least earthwork beside the fortress, AI).
Searches a levelled pad for the [Burnzy] CIS Arti-base + Flower Tower 2 at its real size beside the 5-F Mini Fortress
at the builder's seat (OPS56-17 5-F A, HUMAN). Usage: artipad5f.py <pack> <hx> <hy> <out.json>
Rules: pad = hull + 1.5 m; level = median ground under the pad, never below +0.75 m (the pack's fill level);
clear of the fortress hull and the 5-F trench line by SEP 17 m; 'beside' = hull gap to the fortress no more than GAP_MAX (ASSUMED 150 m);
clear of every other op 5 pad of the v4 plan by 17 m; v2 (AI): a land link: the straight line between the pad and the fortress
at their nearest points stays above +0.5 m (sampled every 5 m), so a road can reach the pad over dry ground. Score = cut + fill (m3). Every volume is MEASURED on the pack grid (5 m cells)."""
import sys, json, math, numpy as np
sys.path.insert(0, __file__.rsplit("/job5/", 1)[0] + "/job2/tools_sketch")
from planner import rect, offsets, C, SEP
from shapely.geometry import Polygon
from shapely.ops import nearest_points
pack, HX, HY, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
H = np.load(pack + "/ground/height_whole_cm.npz")["height_cm"].astype(float) / 100
GAP_MAX = 150.0; ZMIN = 0.75
FORT = dict(x=3000.0, y=11000.0, hx=68.0, hy=39.0, yaw=270)        # builder seat, real hull 136 x 78 m (pack 7 OPS56-17); hull axes ASSUMED x = 136
fort = Polygon(rect(FORT["x"], FORT["y"], FORT["hx"], FORT["hy"], FORT["yaw"]))
plan = json.load(open(__file__.rsplit("/pack7/", 1)[0] + "/planner_ops56_v4/op5_main/op5_plan.json"))
others = [Polygon(rect(s["x"], s["y"], s["hx"], s["hy"], s["yaw"])) for s in plan["sites"] if s["id"] not in ("5-F", "5-F.3")]
best = []
for yaw in range(0, 180, 15):
    dj, di = offsets(HX, HY, yaw, 1.5)
    for cx in np.arange(2000, 4001, 10.0):
        for cy in np.arange(10000, 12001, 10.0):
            pol = Polygon(rect(cx, cy, HX, HY, yaw))
            g = pol.distance(fort)
            if g < SEP or g > GAP_MAX: continue
            if any(pol.distance(o) < SEP for o in others): continue
            p1, p2 = nearest_points(pol, fort); L = max(1, int(p1.distance(p2) // 5))
            if any(H[int(round((p1.y + (p2.y - p1.y) * k / L) / C)), int(round((p1.x + (p2.x - p1.x) * k / L) / C))] <= 0.5 for k in range(L + 1)): continue
            hz = H[int(round(cy / C)) + dj, int(round(cx / C)) + di]
            z = max(ZMIN, round(float(np.median(hz)) * 4) / 4)
            cut = float(np.clip(hz - z, 0, None).sum() * C * C); fill = float(np.clip(z - hz, 0, None).sum() * C * C)
            best.append((cut + fill, cx, cy, yaw, z, cut, fill, float(hz.min()), float(hz.max()), round(g, 1)))
best.sort()
keys = ("total_m3", "x", "y", "yaw", "level_m", "cut_m3", "fill_m3", "ground_min_m", "ground_max_m", "gap_to_fortress_m")
R = dict(pack=pack, hull_m=[2 * HX, 2 * HY], rules=__doc__, n_candidates=len(best), best=[dict(zip(keys, [round(v, 2) if isinstance(v, float) else v for v in b])) for b in best[:10]])
json.dump(R, open(out, "w"), indent=1); print(json.dumps(R["best"][:3], indent=1), len(best))
