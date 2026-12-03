"""Pack 6 Call 38 B (HUMAN): graded benches at the six high-ground sites, kept at their K3 points.
Usage: benches38.py <ground npz (5 m, H[j,i], x=5i, y=5j)> <drop2 masks npz> <sketch json> <op5 plan> <op6 plan> <out json>
Two footprints per site: (1) the call's grade square (squad 60, two-squad 90, platoon 120 m), turned 0-85 deg in 5 deg steps, best kept;
(2) the real comp footprint where our plans already seat it (planner's half sizes, yaw and level). Bench level = the median ground
(least earth moved) unless the planner gave one. Cut and fill are inside the footprint only; side batters are NOT MEASURED."""
import sys, json, math, numpy as np
G, MK, SK, P5, P6, OUT = sys.argv[1:7]
H = np.load(G)["height_cm"] / 100.0; W = np.load(MK)["water"].astype(bool)
sk = {s["id"]: s for s in json.load(open(SK))["sites"]}
seat = {s["id"]: s for f in (P5, P6) for s in json.load(open(f))["sites"]}
SIDE = {"squad": 60, "two_squad": 90, "platoon": 120}
def cells(cx, cy, hx, hy, a):
    a = math.radians(a); ex = np.array([math.cos(a), -math.sin(a)]); ey = np.array([math.sin(a), math.cos(a)])
    r = math.hypot(hx, hy); xs = np.arange(cx - r, cx + r + 1, 5.0); ys = np.arange(cy - r, cy + r + 1, 5.0)
    X, Y = np.meshgrid(np.round(xs / 5) * 5, np.round(ys / 5) * 5); dx, dy = X - cx, Y - cy
    m = (np.abs(dx * ex[0] + dy * ex[1]) <= hx) & (np.abs(dx * ey[0] + dy * ey[1]) <= hy)
    return X[m], Y[m]
def bench(cx, cy, hx, hy, a, z=None):
    X, Y = cells(cx, cy, hx, hy, a); h = H[(Y / 5).astype(int), (X / 5).astype(int)]
    z = float(np.median(h)) if z is None else z; d = h - z
    wet = W[(Y / 4).astype(int).clip(0, 4095), (X / 4).astype(int).clip(0, 4095)].mean()
    return dict(yaw=a, size_m=[2 * hx, 2 * hy], level_m=round(z, 2), cut_m3=int(d.clip(0).sum() * 25), fill_m3=int((-d).clip(0).sum() * 25),
                max_cut_m=round(float(d.max()), 2), max_fill_m=round(float(-d.min()), 2), range_p2_p98_m=round(float(np.percentile(h, 98) - np.percentile(h, 2)), 2),
                over_4m=bool(max(d.max(), -d.min()) > 4.0), water_pct=round(100 * float(wet), 1))
rows = []
for sid in ("5-F", "5-M3", "5-11", "5-07", "6-09", "6-04"):
    s = sk[sid]; cx, cy = s["xy"]; L = SIDE[s["grade"]] / 2
    sq = min((bench(cx, cy, L, L, a) for a in range(0, 90, 5)), key=lambda b: b["cut_m3"] + b["fill_m3"])
    r = dict(site=sid, name=s["name"], grade=s["grade"], xy=[cx, cy], comps=s["comps"], grade_square=sq)
    if sid in seat:
        p = seat[sid]; r["real_footprint"] = dict(comp=p["comp"], centre=[p["x"], p["y"]], size_note=p.get("size_note"),
                                                  **bench(p["x"], p["y"], p["hx"], p["hy"], p["yaw"], p["z"]))
    rows.append(r)
json.dump(dict(rules=__doc__, ground=G, sites=rows), open(OUT, "w"), indent=1)
for r in rows: print(json.dumps(r))
