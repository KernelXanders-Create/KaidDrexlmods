"""Pack v13: pack v12 plus an access fill to the 5-F.3 arti-base pad (AI). Planner pass 3 found no road to the pad: the planner leaves a pad
from its edge midpoints, and all four open onto water (MEASURED). This fill runs from the NW edge midpoint (the side facing the fortress)
straight out to the first point where the ground stays above +0.5 m for 10 m. It is 32 m wide: the router keeps a road centre 10 m (2 cells) off water (planner.py wband, MEASURED from the rule), so 16 m each side at +0.75 m (the pad's level).
Fill only: ground above +0.75 is never cut. Usage: build_pack_drop2_v13.py <pack v12> <pack v13> <artipad json>"""
import sys, json, math, shutil, numpy as np
A, B, J = sys.argv[1:4]
shutil.copytree(A, B, dirs_exist_ok=True)
H = np.load(A + "/ground/height_whole_cm.npz")["height_cm"].astype(float) / 100
log = json.load(open(A + "/ground_requests_applied.json"))
R = json.load(open(J)); p = R["best"][0]; hx = R["hull_m"][0] / 2
a = math.radians(p["yaw"]); v = -np.array([math.cos(a), -math.sin(a)])        # -x side of the pad: NW at turn 45
m0 = np.array([p["x"], p["y"]]) + v * (hx + 1.5); z = lambda q: H[int(round(q[1] / 5)), int(round(q[0] / 5))]
L = None
for d in np.arange(0, 400, 1.0):
    if all(z(m0 + v * (d + k)) > 0.5 for k in range(0, 11)): L = d; break
assert L is not None, "no dry ground within 400 m on the NW side"
L += 5.0      # run 5 m onto the dry ground
yy, xx = np.mgrid[0:H.shape[0], 0:H.shape[1]]; X, Y = xx * 5.0 - m0[0], yy * 5.0 - m0[1]
along = X * v[0] + Y * v[1]; across = np.abs(-X * v[1] + Y * v[0])
m = (along >= -3) & (along <= L) & (across <= 16.0)
before = H.copy(); H[m] = np.maximum(H[m], 0.75); d_ = H - before
log.append(dict(decision="pack 7 planner pass 3 (AI): access fill to the 5-F.3 pad", kind="access fill", site="5-F.3 NW edge",
                from_xy=[round(float(m0[0]), 1), round(float(m0[1]), 1)], to_xy=[round(float((m0 + v * L)[0]), 1), round(float((m0 + v * L)[1]), 1)],
                length_m=round(float(L), 1), width_m=32.0, level_m=0.75, fill_m3=int(d_.sum() * 25), cells_changed=int((d_ > 0.005).sum()),
                source="length, volume MEASURED on the 5 m grid; width from the router rule"))
np.savez_compressed(B + "/ground/height_whole_cm.npz", height_cm=np.rint(H * 100).astype(np.int32))
json.dump(log, open(B + "/ground_requests_applied.json", "w"), indent=1); print(log[-1], len(log))
