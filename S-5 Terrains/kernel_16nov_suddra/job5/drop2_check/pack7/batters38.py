"""Side batters of the three Call 38 benches built into pack v14 (5-07, 5-11, 6-09): the sloped ground between each bench edge and the
natural ground. Slope 1 vertical in 2 horizontal (ASSUMED). Outside the bench, at distance d from its edge, the batter face is level + d/2
(cut side) or level - d/2 (fill side); the earth moved is wherever the ground lies beyond that face. Measured on the 5 m grid of the pack the
benches went into (its ground outside the benches is untouched). Usage: batters38.py <pack v14 npz> <ground_requests_applied.json> <out json>"""
import sys, json, math, numpy as np
G, LOG, OUT = sys.argv[1:4]; S = 2.0
H = np.load(G)["height_cm"] / 100.0; yy, xx = np.mgrid[0:H.shape[0], 0:H.shape[1]]; XX, YY = xx * 5.0, yy * 5.0
rows = []
for b in (r for r in json.load(open(LOG)) if r.get("kind") == "bench"):
    cx, cy = b["centre"]; hx, hy = b["size_m"][0] / 2, b["size_m"][1] / 2; a = math.radians(b["yaw"]); z = b["level_m"]
    ex = (math.cos(a), -math.sin(a)); ey = (math.sin(a), math.cos(a)); dx, dy = XX - cx, YY - cy
    u = np.abs(dx * ex[0] + dy * ex[1]) - hx; v = np.abs(dx * ey[0] + dy * ey[1]) - hy
    d = np.hypot(np.clip(u, 0, None), np.clip(v, 0, None)); ring = (d > 0) & (d <= 4.0 * S * 3)      # far enough for a 12 m face
    cut = np.clip(H - (z + d / S), 0, None) * ring; fill = np.clip((z - d / S) - H, 0, None) * ring
    reach = float(d[(cut > 0.01) | (fill > 0.01)].max()) if ((cut > 0.01) | (fill > 0.01)).any() else 0.0
    rows.append(dict(site=b["site"], level_m=z, slope="1 in 2 (ASSUMED)", batter_cut_m3=int(cut.sum() * 25), batter_fill_m3=int(fill.sum() * 25),
                     batter_reach_m=round(reach, 1), bench_cut_m3=b["cut_m3"], bench_fill_m3=b["fill_m3"],
                     total_cut_m3=int(cut.sum() * 25) + b["cut_m3"], total_fill_m3=int(fill.sum() * 25) + b["fill_m3"]))
json.dump(dict(rules=__doc__, sites=rows), open(OUT, "w"), indent=1)
for r in rows: print(r)
