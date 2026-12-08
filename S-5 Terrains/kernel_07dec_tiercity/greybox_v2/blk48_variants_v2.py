"""Ten BLK48 block layouts (greybox v2). All layouts AI, for Kernel's review (D12).

Plans are 4 rows x 4 cells of 12 m, NORTH ROW FIRST, west to east:
    '#' deck at that tier, '.' open, 'C' tower core (always the NE cell).
Core doors: west face opens onto cell (col 2, row 3), south face onto (col 3, row 2),
whenever that cell has deck at the tier; both doors at ground level.
stairs: open scaffold stairs, one tier (16 m) each, as (tier_from, col, row, dir):
    the stair climbs over cells (col,row) and the next one in dir, and lands on the
    third cell at tier_from + 16. Those two cells must be open at the upper tier.
stubs: 6 x 6 m bridge stubs, (tier, side, index along that side 0..3 from W or S).
ramp: the v1 two-flight ground ramp on the south side up to T1 (needs cell col 3, row 0).
"""

VARIANTS = {
    "A_atrium": dict(
        note="v1 baseline: full T1 round a light well, L of T2, T3 round the core",
        T={16: ["###C", "####", "#.##", "####"],
           32: ["###C", "#...", "#...", "#..."],
           48: ["..#C", "..##", "....", "...."]},
        ramp=True, stairs=[], stubs=[(16, "E", 1), (32, "N", 0)]),
    "B_market_stack": dict(
        note="dense market block: three near-full tiers, one shaft through all",
        T={16: ["###C", "####", "#.##", "####"],
           32: ["###C", "####", "#.##", "####"],
           48: ["###C", ".###", "..##", "#..."]},
        ramp=True, stairs=[(32, 0, 2, "S")], stubs=[(16, "W", 2), (32, "E", 0), (48, "N", 0)]),
    "C_courtyard": dict(
        note="ring of decks round a 24 x 24 open court; ground stair, no ramp",
        T={16: ["###C", "#..#", "#..#", "####"],
           32: ["###C", "#..#", "#..#", "#..."],
           48: ["..#C", "...#", "....", "...."]},
        ramp=False, stairs=[(0, 1, 1, "N")], stubs=[(16, "S", 1), (32, "W", 1)]),
    "D_bridgehead": dict(
        note="T1 south half with stubs on three sides: a crossing point between blocks",
        T={16: ["..#C", ".###", "####", "####"],
           32: ["###C", "....", "....", "...."],
           48: ["..#C", "....", "....", "...."]},
        ramp=False, stairs=[(0, 0, 3, "S")], stubs=[(16, "W", 1), (16, "S", 1), (16, "E", 0), (32, "W", 3)]),
    "E_terraces": dict(
        note="stepped terraces down to the south, up to T4 (+64) on the north row",
        T={16: ["###C", "####", "####", "####"],
           32: ["###C", "####", "####", "...."],
           48: ["###C", "####", "....", "...."],
           64: ["###C", "....", "....", "...."]},
        ramp=True, stairs=[], stubs=[(16, "W", 0), (48, "E", 2), (64, "W", 3)]),
    "F_spire": dict(
        note="spire quarter: small decks clinging to the core at every tier to T4",
        T={16: ["..#C", "..##", "....", "...."],
           32: ["..#C", "...#", "....", "...."],
           48: [".##C", "..##", "....", "...."],
           64: ["..#C", "..##", "....", "...."]},
        ramp=False, stairs=[], stubs=[(16, "E", 2), (32, "N", 2), (48, "N", 1), (64, "E", 2)]),
    "G_gantry": dict(
        note="thin scaffold: one-cell walkways in a U at T1, cross gantries at T2",
        T={16: ["###C", "#..#", "#..#", "####"],
           32: ["###C", "#...", "####", "...."],
           48: ["..#C", "....", "....", "...."]},
        ramp=True, stairs=[], stubs=[(16, "W", 2), (32, "E", 1), (32, "W", 1)]),
    "H_sump_frame": dict(
        note="low Sump block: one broad T1 deck on a forest of columns, core to T3",
        T={16: ["###C", "####", "####", "####"],
           32: ["..#C", "....", "....", "...."],
           48: ["..#C", "....", "....", "...."]},
        ramp=True, stairs=[], stubs=[(16, "W", 1), (16, "N", 0)]),
    "I_crossroads": dict(
        note="T1 cross over a ground crossroads, stubs on all four sides; T2 ring, open stair in the middle",
        T={16: [".##C", "####", "####", "..#."],
           32: ["###C", "#..#", "#..#", "#..#"],
           48: ["..#C", "...#", "....", "...."]},
        ramp=False, stairs=[(0, 0, 0, "E"), (16, 1, 1, "E")], stubs=[(16, "W", 2), (16, "S", 2), (16, "E", 1), (16, "N", 1)]),
    "J_canyon": dict(
        note="market canyon: two deck walls either side of an open slot, bridged at T1 and T2",
        T={16: ["#.#C", "####", "#..#", "#..#"],
           32: ["#.#C", "#..#", "#..#", "####"],
           48: ["..#C", "...#", "...#", "...#"]},
        ramp=True, stairs=[(0, 1, 0, "N")], stubs=[(16, "W", 0), (32, "E", 0), (48, "E", 2)]),
}


def cells(plan):
    """plan rows north-first -> set of (col, row) with deck."""
    out = set()
    for r, line in enumerate(plan):
        row = 3 - r
        for col, ch in enumerate(line):
            if ch == "#":
                out.add((col, row))
    return out
