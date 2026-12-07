"""Whole-map plan for tier city concept v2. Run: python3 map_plan_v2.py -> ../map_plan_v2.png
Sizes HUMAN (5120 map floor, 2.5 km core); approach sides and contents AI (D9, D10)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

M, C = 5120, 2500
c0 = (M - C) / 2
c1 = c0 + C
fig, ax = plt.subplots(figsize=(11, 11), dpi=110)
ax.set_facecolor("#15181d")
# backdrop zones (non-playable megastructure)
ax.add_patch(Rectangle((0, 0), M, M, color="#2a2e35"))
ax.text(M / 2, M - 330, "BACKDROP: non-enterable megastructure, spires and edge walls\n(visual only, simple objects; blocks the horizon)", color="#aaa", ha="center", fontsize=9)
# approach corridors: south and west (AI)
south = Polygon([(c0 - 150, c0), (c1 + 150, c0), (c1 - 300, 250), (c0 + 300, 250)], color="#4a4136")
west = Polygon([(c0, c0 - 150), (c0, c1 + 150), (250, c1 - 300), (250, c0 + 300)], color="#3a4446")
ax.add_patch(south)
ax.add_patch(west)
ax.text(M / 2, 900, "SOUTH APPROACH (ground level, T0)\nfreight highway, depots, toll gates,\nlow-rise industrial sprawl", color="w", ha="center", fontsize=9)
ax.text(780, M / 2 - 250, "WEST APPROACH\n(ground level, T0)\nSump canal, rail viaduct,\nscrap yards", color="w", ha="center", va="center", fontsize=9)
# core
ax.add_patch(Rectangle((c0, c0), C, C, color="#5b636e", ec="#d9a441", lw=2.5))
ax.text(M / 2, c1 - 160, "STACKED CORE  2.5 x 2.5 km\nT0 floor + T1 +16 / T2 +32 / T3 +48 m (T4 +64 in places)", color="#d9a441", ha="center", fontsize=10, fontweight="bold")
# districts in core (rough)
d = [("Sump\n(sunk floor)", c0, c0, 900, 800, "#3d4a4c"),
     ("Freight grid\n(T0 vehicles)", c0 + 900, c0, 1600, 800, "#4f4a42"),
     ("Market decks\n(T1-T2)", c0, c0 + 800, 1250, 1000, "#58606a"),
     ("Spire quarter\n(T2-T4)", c0 + 1250, c0 + 800, 1250, 1700, "#646d78"),
     ("Market decks", c0, c0 + 1800, 1250, 700, "#58606a")]
for name, x, y, w, h, col in d:
    ax.add_patch(Rectangle((x, y), w, h, color=col, ec="#222", lw=1))
    ax.text(x + w / 2, y + (h * 0.8 if "Spire" in name else h / 2), name, color="w", ha="center", va="center", fontsize=8.5)
ax.add_patch(Rectangle((c0 + 1500, c0 + 1300), 450, 450, color="#7a5f3a", ec="#d9a441", lw=1.5))
ax.text(c0 + 1725, c0 + 1525, "Spaceport\ncut", color="w", ha="center", va="center", fontsize=8.5)
# entry gates
for (x, y, t) in [(M / 2, c0, "South gate"), (c0, M / 2, "West gate")]:
    ax.plot(x, y, marker="s", ms=12, color="#d9a441")
    ax.text(x + 60, y + 60, t, color="#d9a441", fontsize=8.5)
# outer edge wall
ax.add_patch(Rectangle((0, 0), M, M, fill=False, ec="#d9a441", lw=4, ls="--"))
ax.text(60, 60, "map edge wall (5120 m)", color="#d9a441", fontsize=8.5)
# scale bar
ax.plot([M - 1100, M - 100], [120, 120], color="w", lw=3)
ax.text(M - 600, 160, "1 km", color="w", ha="center")
ax.set_xlim(0, M)
ax.set_ylim(0, M)
ax.set_aspect("equal")
ax.set_xticks(range(0, M + 1, 1024))
ax.set_yticks(range(0, M + 1, 1024))
ax.grid(color="#333", lw=0.5)
ax.set_title("Tier city concept v2 - whole map 5120 x 5120 m, north up\n(core size HUMAN; approach sides, district layout AI, decisions D9-D10)", fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(__file__), "..", "map_plan_v2.png"))
print("ok")
