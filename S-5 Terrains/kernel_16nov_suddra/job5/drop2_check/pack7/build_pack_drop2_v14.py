"""Packs v14 and v15 (pack 6 Calls 38 B and 36 B, HUMAN; lines and levels MEASURED in benches38_v1.json and boatchannel6f_v1.json).
v14 = v13 + graded benches at the three Call 38 sites our plans do not seat (5-07, 5-11, 6-09): the grade square at the measured
turn and level (cut and fill to the level; side batters NOT MEASURED, not built). 5-F, 5-M3 and 6-04 are already benched by the planner's pads.
v15 = v14 + the Refinery boat channel, bearing 15 (Kernel, 3 Dec): 20 m wide (ASSUMED), cut to -1.5 m, from 10 m inside the lake edge to
10 m into the boat water. Cut only. The plans run on v14 (the router cannot bridge); v15 is the ground for the next drop, and the road it
crosses is listed as a bridge.  Usage: build_pack_drop2_v14.py <pack v13> <pack v14> <pack v15> <benches json> <channel json>"""
import sys, json, math, shutil, numpy as np
A, B, C, BJ, CJ = sys.argv[1:6]
H = np.load(A + "/ground/height_whole_cm.npz")["height_cm"].astype(float) / 100
log = json.load(open(A + "/ground_requests_applied.json"))
yy, xx = np.mgrid[0:H.shape[0], 0:H.shape[1]]; XX, YY = xx * 5.0, yy * 5.0
def rect(cx, cy, hx, hy, deg):
    a = math.radians(deg); ex = (math.cos(a), -math.sin(a)); ey = (math.sin(a), math.cos(a)); dx, dy = XX - cx, YY - cy
    return (np.abs(dx * ex[0] + dy * ex[1]) <= hx) & (np.abs(dx * ey[0] + dy * ey[1]) <= hy)
for s in json.load(open(BJ))["sites"]:
    if s["site"] not in ("5-07", "5-11", "6-09"): continue
    g = s["grade_square"]; m = rect(*s["xy"], g["size_m"][0] / 2, g["size_m"][1] / 2, g["yaw"])
    before = H.copy(); H[m] = g["level_m"]; d = H - before
    log.append(dict(decision="pack 6 Call 38 B (HUMAN): graded bench", kind="bench", site=s["site"], centre=s["xy"], size_m=g["size_m"], yaw=g["yaw"],
                    level_m=g["level_m"], cut_m3=int((-d).clip(0).sum() * 25), fill_m3=int(d.clip(0).sum() * 25), cells_changed=int((np.abs(d) > 0.005).sum()),
                    source="volumes MEASURED on the 5 m grid; side batters NOT MEASURED"))
def save(P, H, log):
    shutil.copytree(A, P, dirs_exist_ok=True)
    np.savez_compressed(P + "/ground/height_whole_cm.npz", height_cm=np.rint(H * 100).astype(np.int32))
    json.dump(log, open(P + "/ground_requests_applied.json", "w"), indent=1)
save(B, H, log); print(*log[-3:], len(log), sep="\n")
ch = next(r for r in json.load(open(CJ))["all"] if r["bearing"] == 15)
a, z = np.array(ch["from_xy"], float), np.array(ch["to_xy"], float); v = (z - a) / np.linalg.norm(z - a); L = float(np.linalg.norm(z - a))
X, Y = XX - a[0], YY - a[1]; along = X * v[0] + Y * v[1]; across = np.abs(-X * v[1] + Y * v[0])
m = (along >= -10) & (along <= L + 10) & (across <= 10.0)
H2 = H.copy(); H2[m] = np.minimum(H2[m], -1.5); d = H - H2
log2 = log + [dict(decision="pack 6 Call 36 B (HUMAN, line bearing 15 picked 3 Dec): Refinery boat channel", kind="channel", from_xy=ch["from_xy"], to_xy=ch["to_xy"],
                   length_m=round(L + 20), width_m=20.0, floor_m=-1.5, cut_m3=int(d.sum() * 25), cells_changed=int((d > 0.005).sum()),
                   crosses_roads=ch["crosses_op6_roads"], source="volume MEASURED on the 5 m grid; width ASSUMED; floor = the masks' designed boat depth")]
save(C, H2, log2); print(log2[-1], len(log2))
