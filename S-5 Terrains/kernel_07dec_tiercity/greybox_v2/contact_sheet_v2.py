"""Contact sheet of the ten BLK48 v2 renders + a plan sheet of every tier. Run after the build."""
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from blk48_variants_v2 import VARIANTS, cells

here = os.path.dirname(os.path.abspath(__file__))
stats = {s["variant"]: s for s in json.load(open(os.path.join(here, "variant_stats_v2.json")))}
W, H = 900, 700
sheet = Image.new("RGB", (W * 5, H * 2), (20, 22, 26))
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 30); small = ImageFont.truetype("DejaVuSans.ttf", 20)
except OSError:
    font = small = ImageFont.load_default()
for k, vn in enumerate(VARIANTS):
    im = Image.open(os.path.join(here, "previews", f"BLK48_{vn}_v2.png")).convert("RGB")
    x, y = (k % 5) * W, (k // 5) * H
    sheet.paste(im, (x, y))
    d = ImageDraw.Draw(sheet)
    s = stats[vn]
    d.text((x + 20, y + 16), vn.replace("_", " ", 1), fill=(230, 180, 80), font=font)
    d.text((x + 20, y + 56), f"{s['tiers']} tiers, {s['cells']} deck cells, {s['pos']} AI positions, top {s['height']} m",
           fill=(220, 220, 220), font=small)
sheet.save(os.path.join(here, "BLK48_v2_contact_sheet.png"))

TC = {16: "#8a929c", 32: "#b9a06a", 48: "#d07a3a", 64: "#c04848"}
fig, axs = plt.subplots(2, 5, figsize=(20, 10.5), dpi=100)
for ax, (vn, V) in zip(axs.flat, VARIANTS.items()):
    ax.set_facecolor("#1d2127")
    for T in sorted(V["T"]):
        for (c, r) in cells(V["T"][T]):
            off = (T - 16) / 16 * 1.1
            ax.add_patch(Rectangle((c * 12 + off, r * 12 + off), 12 - 2.2, 12 - 2.2, color=TC[T], alpha=0.85))
    ax.add_patch(Rectangle((36, 36), 12, 12, color="#3a4a5c", ec="w", lw=1))
    ax.text(42, 42, "core", ha="center", va="center", color="w", fontsize=8)
    for (T, col, row, d) in V["stairs"]:
        dx, dy = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}[d]
        sx, sy = col * 12 + 6, row * 12 + 6
        ax.annotate("", xy=(sx + dx * 18, sy + dy * 18), xytext=(sx - dx * 4, sy - dy * 4),
                    arrowprops=dict(arrowstyle="->", color="#f2d24b", lw=2))
        ax.text(sx, sy, f"{int(T)}>{int(T + 16)}", color="#f2d24b", fontsize=7)
    for (T, side, idx) in V["stubs"]:
        x, y = {"W": (-6, idx * 12 + 3), "E": (48, idx * 12 + 3), "S": (idx * 12 + 3, -6), "N": (idx * 12 + 3, 48)}[side]
        ax.add_patch(Rectangle((x, y), 6, 6, color=TC[T], ec="w", lw=1))
    if V["ramp"]:
        ax.add_patch(Rectangle((24, -12), 24, 12, fill=False, ec="#f2d24b", lw=1.5, ls="--"))
        ax.text(36, -6, "ramp to T1", color="#f2d24b", ha="center", va="center", fontsize=7)
    ax.set_xlim(-8, 56); ax.set_ylim(-14, 56); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(vn + "\n" + textwrap.fill(V["note"], 48), fontsize=8.5)
h = [Rectangle((0, 0), 1, 1, color=c) for c in TC.values()]
fig.legend(h, ["T1 +16", "T2 +32", "T3 +48", "T4 +64"], loc="lower center", ncol=4, fontsize=10)
fig.suptitle("BLK48 v2: ten block layouts, plans (north up, 12 m cells; higher tiers drawn offset up-right; yellow arrows = open stairs; small squares = bridge stubs)", fontsize=12)
fig.subplots_adjust(top=0.88, bottom=0.07, left=0.01, right=0.99, hspace=0.32, wspace=0.05)
fig.savefig(os.path.join(here, "BLK48_v2_plans.png"))
print("ok")
