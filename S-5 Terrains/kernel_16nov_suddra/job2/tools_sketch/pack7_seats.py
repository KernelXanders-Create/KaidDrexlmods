"""Pack 7 answers (HUMAN unless marked) applied to the op 5 / op 6 site lists. A site tuple is (id, name, comp, hx, hy, ev, xy, radius, water mode).
A pinned seat has a 5 m search radius and one turn, so the planner keeps it where it is (it may still level it in place).
Planner yaw is in 0-180 (a pad rectangle is the same turned 180), so the builder's 270 / 315 / 330 are 90 / 135 / 150.
Hull axes (which side is the long one) are ASSUMED: the first number is the comp's local x."""
import json, os
_A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../job5/drop2_check/pack7", os.environ.get("ARTIPAD", "artipad5f_435x208_v1.json"))))
_AH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../job5/drop2_check/pack7", os.environ.get("ARTIPAD", "artipad5f_435x208_v1.json"))))["hull_m"]
_A = _A["best"][0]
PIN = {   # id: (comp or None to keep, hx, hy, ev, xy, yaw)
 "5-F":    (None, 68.0, 39.0, "REAL HULL: 136 x 78 m at the builder's seat (pack 7 OPS56-17 5-F A, HUMAN)", (3000.0, 11000.0), 90),
 "5-F.3":  (None, _AH[0] / 2, _AH[1] / 2, f"REAL HULL: {_AH[0]:.0f} x {_AH[1]:.0f} m on its pack pad (OPS56-14 part 1 C, HUMAN; spot AI)", (_A["x"], _A["y"]), _A["yaw"]),
 "5-M1.2": (None, 20.5, 74.0, "REAL HULL: 41 x 148 m at the builder's seat (OPS56-17 5-M1 A, HUMAN)", (3400.0, 9472.0), 135),
 "5-08.2": (None, 29.9, 40.8, "KNOWN (built) pad size; seat moved 16 m NE (OPS56-15 B, HUMAN)", (4240.0, 13795.0), 90),
 "6-02":   (None, 84.0, 56.0, "REAL HULL: 168 x 112 m at the builder's seat (OPS56-17 6-02 A, HUMAN)", (12370.0, 11957.0), 150),
}
NEAR = {  # id: (comp or None, hx, hy, ev, xy): searched near the spot (60 m, every turn)
 "6-M2":   (None, 197.0, 83.5, "REAL HULL: 394 x 167 m at the builder's spot 456 m north (OPS56-14 part 2 A, HUMAN)", (11691.0, 12065.0)),
}
COMP = {  # id: (new comp, hx, hy, ev); hx None = no size known: the site becomes a road target point (pad NOT MEASURED)
 "5-M2":  ("Tukata Turret Bunker", 15.0, 15.0, "ASSUMED: 30 x 30 m (OPS56-7 B, HUMAN)"),
 "5-M3":  ("CIS Small Artillery Base with GPs", 64.0, 31.5, "KNOWN (built): 128 x 63 m (OPS56-14 part 3 C, HUMAN)"),
 "6-03":  ("CIS Double Pcannon Checkpoint with GPs", 35.5, 25.5, "KNOWN (built): 71 x 51 m (OPS56-11 B, HUMAN)"),
 "6-01":  ("CIS Guard Tower (PCannon) with GPS", None, None, "NOT MEASURED: no size (OPS56-7 B, HUMAN)"),
}
def apply(sites, points):
    out, kw = [], {}
    for t in sites:
        sid, name, comp, hx, hy, ev, xy, rad, wm = t
        if sid in COMP:
            c, h1, h2, e = COMP[sid]
            if h1 is None: points[sid] = xy; continue
            comp, hx, hy, ev = c, h1, h2, e
        if sid in PIN:
            c, hx, hy, ev, xy, yaw = PIN[sid]; comp = c or comp; rad = 5; kw[sid] = dict(yaws=(yaw,))
            if sid == "5-F.3": wm = "beach"      # its filled pad comes to the water's edge: dry pad, may touch the shore
            if sid == "5-M1.2": wm = True         # planner v2 run: its water rule (+0.3 m, 15 m off) fails here; lowest ground +0.28 m (MEASURED) passes the builder's +0.25 dry rule
        elif sid in NEAR:      # planner v2 run: the 394 x 167 m rectangle is 95 % at or under +0.5 m here on our ground (MEASURED); the builder's
            points[sid] = NEAR[sid][4]; continue   # real-outline seat is theirs, so the road goes to the builder's spot as a target point (pad NOT MEASURED)
        if sid == "5-M1.3": rad = 150     # planner pass 3: no pad within 144 m once the trunk road to 5-M1.2 holds its ground; the open ground alone has one 35 m away (MEASURED)
        out.append((sid, name, comp, hx, hy, ev, xy, rad, wm))
    return out, points, kw
