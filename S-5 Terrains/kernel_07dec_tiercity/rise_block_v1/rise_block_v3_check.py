# Mirrors place_rise_block_v1.sqf's maths with the props' measured sizes (streets_v1/prop_sizes_v1.txt)
# to check the layout and draw RISE_BLOCK_v3_plan.png. Ladder sizes are unmeasured: 10/5/3 m assumed.
import math, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
DW, DL, DH = 4.0, 12.0, 0.517993            # catwalk laid on its 4 x 12 m plate (v3)
RL = 4.00006                                  # railing
PH = 5.64449                                  # pipe pillar
LAD = [10, 5, 3]
tiers = [(16, 48, 48), (32, 36, 36), (48, 24, 24), (64, 12, 12)]
side = "NESW"
def spread(a, b, p):
    n = max(1, math.ceil((b - a) / p)); return [a + (b - a) * i / n for i in range(n + 1)]
below, prev, problems, count = 0, None, [], 0
decks, pillars, ladders = [], [], []
for k, (H, tw, tl) in enumerate(tiers):
    nx, ny = max(1, round(tw / DW)), max(1, round(tl / DL)); hw, hl = nx * DW / 2, ny * DL / 2
    decks.append((H, hw, hl)); count += nx * ny
    span = H - DH - below; m = max(1, math.ceil(span / PH))
    for px in spread(-hw + 2, hw - 2, 12):
        for py in spread(-hl + 2, hl - 2, 12):
            pillars.append((px, py, below, H - DH)); count += m
            if prev and not (abs(px) < prev[0] and abs(py) < prev[1]): problems.append(f"T{k+1} pillar off the deck below at {px:.1f},{py:.1f}")
    lp = {"N": (0, hl + .6), "E": (hw + .6, 0), "S": (0, -hl - .6), "W": (-hw - .6, 0)}[side[k]]
    if prev and not (abs(lp[0]) < prev[0] and abs(lp[1]) < prev[1]): problems.append(f"T{k+1} ladder off the deck below")
    tot, pieces = 15, 2
    while tot < H - below + 1: tot += 3; pieces += 1
    ladders.append((lp, H + 1 - tot, H + 1)); count += pieces
    for e, ln in (("N", 2*hw), ("S", 2*hw), ("E", 2*hl), ("W", 2*hl)):
        c = int(ln // RL); count += sum(1 for i in range(c) if not (e == side[k] and abs(-(c*RL)/2 + RL*(i+.5)) < 2.5))
    count += 4
    print(f"T{k+1} +{H}: deck {2*hw:.1f} x {2*hl:.1f} m ({nx}x{ny} catwalks), pillars {m} high, ladder {side[k]} from {H+1-tot:.0f} m ({pieces} pieces)")
    below, prev = H, (hw, hl)
lamps = [(24.6, s) for s in (-17, 17)] + [(35.4, s) for s in (-17, 17)]
lamps += [(-x, y) for x, y in lamps] ; lamps += [(y, x) for x, y in lamps]; count += len(lamps)
for lx, ly in lamps:
    for px, py, *_ in pillars:
        if abs(lx - px) < 1.5 and abs(ly - py) < 1.5: problems.append(f"lamp {lx},{ly} hits pillar {px:.1f},{py:.1f}")
print(f"about {count} objects; problems: {problems or 'none'}")
fig, (a, b) = plt.subplots(1, 2, figsize=(15, 7.5))
cols = ["#8aa1b8", "#6f87a0", "#55708a", "#3c5873"]
for (H, hw, hl), c in zip(decks, cols):
    a.add_patch(plt.Rectangle((-hw, -hl), 2*hw, 2*hl, fc=c, ec="k", alpha=.55)); a.text(hw - 1, hl - 3, f"+{H}", ha="right", fontsize=9)
    b.add_patch(plt.Rectangle((-hw, H - DH), 2*hw, DH, fc=c, ec="k"))
for px, py, z0, z1 in pillars:
    a.plot(px, py, "s", ms=3, c="#333"); b.plot([px, px], [z0, z1], c="#555", lw=.6)
for (lx, ly), z0, z1 in ladders:
    a.plot(lx, ly, "^", c="#c33", ms=8); b.plot([lx, lx], [z0, z1], c="#c33", lw=2)
for lx, ly in lamps: a.plot(lx, ly, "o", c="#e9b200", ms=5)
for s in (1, -1):
    a.axhspan(s*24, s*36, color="#bbb", alpha=.35, zorder=0); a.axvspan(s*24, s*36, color="#bbb", alpha=.35, zorder=0)
a.set(xlim=(-40, 40), ylim=(-40, 40), aspect="equal", title="Plan: decks, pillars (squares), ladders (red), street lights (yellow); grey = T0 streets")
b.set(xlim=(-40, 40), ylim=(-2, 70), aspect="equal", title="Side view from the south"); b.axhline(0, c="k")
for H in (16, 32, 48, 64): b.axhline(H, ls=":", c="#999", lw=.6)
plt.tight_layout(); plt.savefig("RISE_BLOCK_v3_plan.png", dpi=110)
