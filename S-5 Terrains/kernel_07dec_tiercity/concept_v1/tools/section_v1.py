"""Cross-section and module sketch for the tiered-city concept (v1).
Run: python3 section_v1.py  -> writes ../section_v1.png and ../module_kit_v1.png
All levels are AI proposals from CONCEPT_v1.md (open decisions D2, D3)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

OUT = os.path.join(os.path.dirname(__file__), "..")
DECK_T = 1.5
TIERS = [("T0 Floor (terrain, roads)", 0), ("T1 Lower decks", 16), ("T2 Mid decks", 32), ("T3 Upper decks", 48)]
STEEL, DECK, WALK, SKY = "#4a5058", "#6b737d", "#d9a441", "#1d2229"

fig, ax = plt.subplots(figsize=(16, 8.5), dpi=110)
ax.set_facecolor(SKY)
# terrain floor
ax.add_patch(Rectangle((-10, -6), 220, 6, color="#2b2f35"))
ax.plot([-10, 210], [0, 0], color=WALK, lw=3)
# outer enclosure walls (megastructure ring)
for x0 in (-10, 190):
    ax.add_patch(Rectangle((x0, 0), 20, 150, color="#30353c", ec="#555", lw=1))
    for z in range(8, 150, 8):
        ax.add_patch(Rectangle((x0 + 3, z), 14, 1.2, color="#e7b35a", alpha=0.25))
ax.text(0, 152, "edge wall\n(non-enterable,\n150 m+)", color="w", ha="center", fontsize=8)
ax.text(200, 152, "edge wall", color="w", ha="center", fontsize=8)
# tower cores (columns) carrying decks
cores = [(30, 16), (88, 16), (146, 16)]
for cx, w in cores:
    ax.add_patch(Rectangle((cx, 0), w, 110, color=STEEL, ec="#777", lw=1))
    for z in range(4, 110, 4):
        ax.add_patch(Rectangle((cx + 2, z), w - 4, 0.8, color="#8fb8d8", alpha=0.25))
    ax.text(cx + w / 2, 112, "tower core\n(enterable\nfloors at each tier)", color="w", ha="center", fontsize=7.5)
# decks per tier, spanning between cores, with gaps (light wells)
spans = {16: [(10, 30), (46, 88), (104, 130)], 32: [(46, 70), (104, 146), (162, 190)], 48: [(10, 30), (62, 88), (104, 120)]}
for name, z in TIERS[1:]:
    for a, b in spans[z]:
        ax.add_patch(Rectangle((a, z - DECK_T), b - a, DECK_T, color=DECK, ec="#999", lw=0.8))
        ax.plot([a, b], [z, z], color=WALK, lw=2.5)
        # railings
        for x in (a + 0.3, b - 0.3):
            ax.plot([x, x], [z, z + 1.1], color="#bbb", lw=1)
        # under-deck girders
        for gx in range(int(a) + 3, int(b), 6):
            ax.plot([gx, gx], [z - DECK_T, z - DECK_T - 1.2], color="#888", lw=1)
# ramps / stairs between tiers
ax.plot([120, 146 - 0.1], [16, 32], color=WALK, lw=2, ls="--")
ax.text(128, 25, "stair / ramp\ntower link", color=WALK, fontsize=8, rotation=0)
ax.plot([70, 88], [32, 48], color=WALK, lw=2, ls="--")
ax.text(72, 41, "lift shaft\n(scripted)", color=WALK, fontsize=8)
# elevated bridge
# T0 street contents
ax.add_patch(Rectangle((50, 0), 6, 2.8, color="#7a8f6a"))
ax.text(53, 3.5, "MSE\n2.8 m", color="w", ha="center", fontsize=7)
ax.add_patch(Rectangle((112, 0), 0.6, 1.8, color="w"))
ax.text(113, 2.3, "1.8 m", color="w", fontsize=7)
# dimension labels
for name, z in TIERS:
    ax.annotate("", xy=(-14, z), xytext=(-14, max(z - 16, 0)), arrowprops=dict(arrowstyle="<->", color="w")) if z else None
    ax.text(-16, z + 0.6, f"{name}  +{z} m", color=WALK, ha="right", fontsize=9, fontweight="bold")
ax.text(60, 8, "14.5 m clear under each deck\n(16 m tier step - 1.5 m deck)", color="w", fontsize=9)
ax.text(150, 62, "spires above T3: visual only\n(simple objects, no walk LODs)", color="#aaa", fontsize=8.5)
ax.text(95, -4.5, "T0: terrain heightmap, real Arma road network -> AI vehicles drive here", color="w", ha="center", fontsize=9)
ax.set_xlim(-75, 215)
ax.set_ylim(-7, 165)
ax.set_aspect("equal")
ax.set_xlabel("metres (one street block, schematic)")
ax.set_title("Tier city concept v1 - cross-section (AI proposal: 16 m tier step, 3 walkable deck tiers over a terrain floor)", fontsize=11)
ax.grid(color="#333", lw=0.4)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "section_v1.png"))

# ---- module kit plan sheet -------------------------------------------------
fig, axs = plt.subplots(2, 4, figsize=(16, 8.5), dpi=110)
G = 12  # grid, metres
mods = [
    ("D1 deck 12x12", [(0, 0, 12, 12)], "base tile; rails optional per edge"),
    ("D2 deck 12x24", [(0, 0, 12, 24)], "long span between cores"),
    ("B1 bridge 6x24", [(3, 0, 6, 24)], "footbridge over a light well"),
    ("R1 ramp 12x24", [(0, 0, 12, 24)], "+8 m half-tier at 1:3 (18 deg)\n(two per tier link)"),
    ("S1 stair tower 12x12", [(0, 0, 12, 12)], "switchback stair, T0 to T3,\nexits every 16 m"),
    ("C1 corner/junction 12x12", [(0, 0, 12, 12)], "X / T / L variants by rail set"),
    ("P1 pillar / girder set", [(5, 5, 2, 2)], "simple object; 12 m grid points"),
    ("E1 deck-edge shopfront", [(0, 0, 12, 4)], "enterable 1-storey unit\non a deck edge"),
]
for axx, (name, rects, note) in zip(axs.flat, mods):
    axx.set_facecolor("#20252b")
    for x, y, w, h in rects:
        axx.add_patch(Rectangle((x, y), w, h, color=DECK, ec=WALK, lw=1.5))
    if name.startswith("R1"):
        for i in range(0, 24, 2):
            axx.plot([0, 12], [i, i], color="#888", lw=0.6)
        axx.annotate("up", xy=(6, 22), xytext=(6, 3), arrowprops=dict(arrowstyle="->", color=WALK), color=WALK, ha="center")
    if name.startswith("S1"):
        for i in range(1, 11, 1):
            axx.plot([1, 5.5], [i, i], color="#999", lw=0.6)
            axx.plot([6.5, 11], [i, i], color="#999", lw=0.6)
    axx.set_xlim(-2, 26)
    axx.tick_params(labelsize=7)
    axx.set_ylim(-2, 26)
    axx.set_aspect("equal")
    axx.set_xticks(range(0, 25, 12))
    axx.set_yticks(range(0, 25, 12))
    axx.grid(color="#444", lw=0.5)
    axx.set_title(name, fontsize=10)
    axx.text(25, 25, note, ha="right", va="top", fontsize=8, color="w")
fig.suptitle("Walkable module kit v1 - plans on a 12 m grid (AI proposal, decision D4)", fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "module_kit_v1.png"))
print("ok")
