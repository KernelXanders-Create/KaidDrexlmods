"""Pack 6 Call 36 B (HUMAN): a boat channel through the Refinery (6-F) crater rim to the nearest boat water. Measures, for every 5 degrees,
a straight channel from the crater lake's edge out to the first boat_core cell outside the lake.
Usage: boatchannel6f.py <drop2 dir> <op 6 plan json> <out json>
Lake: the water cells joined to the crater centre (11000, 11000) (the drafts' centre). Channel: 20 m wide (ASSUMED), floor -1.5 m
(the masks' designed boat depth, 'designed 1.5 m deep or more'). Cut = ground above the floor inside the channel, MEASURED on the 4 m grid.
Also reports where each channel crosses an op 6 road (a bridge or a culvert needed there) and the highest ground it cuts through."""
import sys, json, math, numpy as np
from scipy import ndimage
from shapely.geometry import LineString
D, PLAN, OUT = sys.argv[1:4]
M = np.load(D + "/suddra_masks.npz"); H = np.load(D + "/suddra_height_cm.npz")["height_cm"] / 100.0; C = 4.0
water = M["water"].astype(bool); boat = M["boat_core"].astype(bool)
lab, _ = ndimage.label(water); L0 = lab[int(11000 / C), int(11000 / C)]; assert L0 > 0, "crater centre is not water"
lake = lab == L0
ys, xs = np.nonzero(lake); cx, cy = xs.mean() * C, ys.mean() * C
outside_boat = boat & ~lake
roads = [(r["id"], LineString(r["points"])) for r in json.load(open(PLAN))["roads"]]
W, FLOOR = 20.0, -1.5
rows = []
for b in range(0, 360, 5):
    v = np.array([math.sin(math.radians(b)), math.cos(math.radians(b))])
    d, edge, hit = 0.0, None, None
    while d < 6000:
        x, y = np.array([cx, cy]) + v * d; i, j = int(y / C), int(x / C)
        if not (0 <= i < 4096 and 0 <= j < 4096): break
        if lake[i, j]: edge = d
        elif edge is not None and outside_boat[i, j]: hit = d; break
        d += 2.0
    if edge is None or hit is None: continue
    a = np.array([cx, cy]) + v * edge; z = np.array([cx, cy]) + v * hit
    n = np.array([-v[1], v[0]]); cut = 0.0; top = -99.0
    for s in np.arange(0, hit - edge + 0.1, C):
        for w in np.arange(-W / 2, W / 2 + 0.1, C):
            x, y = a + v * s + n * w; h = H[int(y / C), int(x / C)]; cut += max(0.0, h - FLOOR) * C * C; top = max(top, h)
    ln = LineString([tuple(a), tuple(z)])
    rows.append(dict(bearing=b, from_xy=[round(a[0]), round(a[1])], to_xy=[round(z[0]), round(z[1])], length_m=round(hit - edge), highest_ground_m=round(top, 2),
                     cut_m3=int(cut), crosses_op6_roads=[rid for rid, rl in roads if rl.buffer(W / 2 + 3.5).intersects(ln)]))
rows.sort(key=lambda r: r["cut_m3"])
json.dump(dict(lake_centre=[round(cx), round(cy)], lake_cells=int(lake.sum()), width_m=W, floor_m=FLOOR, rules=__doc__, best=rows[:12], all=rows), open(OUT, "w"), indent=1)
for r in rows[:8]: print(r)
print(len(rows), "bearings reach boat water")
