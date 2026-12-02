"""Pack v12 (replaces v11, whose pad had no dry way in: planner pass 2 found no road to it): pack v9 (that is, v10 without the P16 cut: pack 7 OPS56-18 B, HUMAN) plus the 5-F arti-base pad (pack 7 OPS56-14 part 1 C, HUMAN;
spot from artipad5f.py v2, the least cut + fill beside the fortress with a dry land link: AI, as Kernel left the spot to the builder).
Usage: build_pack_drop2_v12.py <pack v9> <pack v12> <artipad json>
The pad (hull + 1.5 m) is set to its level: ground above is cut, ground below is filled. The 5-12 causeway (R2) stays (OPS56-18 B)."""
import sys, json, shutil, numpy as np
sys.path.insert(0, __file__.rsplit("/job5/", 1)[0] + "/job2/tools_sketch")
from planner import offsets, C
A, B, J = sys.argv[1:4]
shutil.copytree(A, B, dirs_exist_ok=True)
H = np.load(A + "/ground/height_whole_cm.npz")["height_cm"].astype(float) / 100
log = json.load(open(A + "/ground_requests_applied.json"))
assert not any("P16" in str(e.get("decision")) for e in log), "v12 is built from v9: P16 must not be in it"
R = json.load(open(J)); p = R["best"][0]; hx, hy = R["hull_m"][0] / 2, R["hull_m"][1] / 2
dj, di = offsets(hx, hy, p["yaw"], 1.5); jj = int(round(p["y"] / C)) + dj; ii = int(round(p["x"] / C)) + di
before = H[jj, ii].copy(); H[jj, ii] = p["level_m"]; d = H[jj, ii] - before
log.append(dict(decision="pack 7 OPS56-14 part 1 C (HUMAN); spot AI (least earthwork, artipad5f.py)", kind="pad earthwork (cut and fill)",
                site="5-F.3 [Burnzy] CIS Arti-base + Flower Tower 2", x=p["x"], y=p["y"], yaw=p["yaw"], hull_m=R["hull_m"], level_m=p["level_m"],
                cut_m3=int(np.clip(-d, 0, None).sum() * C * C), fill_m3=int(np.clip(d, 0, None).sum() * C * C), cells_changed=int((np.abs(d) > 0.005).sum()),
                source="level, volumes MEASURED on the 5 m grid; hull from pack 7 (MEASURED by the builder); hull axes ASSUMED"))
np.savez_compressed(B + "/ground/height_whole_cm.npz", height_cm=np.rint(H * 100).astype(np.int32))
json.dump(log, open(B + "/ground_requests_applied.json", "w"), indent=1); print(log[-1], len(log))
