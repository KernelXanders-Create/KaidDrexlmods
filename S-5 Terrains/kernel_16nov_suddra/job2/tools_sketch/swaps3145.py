"""Pack 6 Calls 40 B (op 5 half) and 42 A (HUMAN): comp swaps carried into the planner's site tuples.
- 5-03 and 6-10: "Small Wall with Bunker" -> "CIS Small Wall (Bunker) with GPs" (Call 42 A).
- 5-05: its second CIS Basic Trenchline (site 5-05.2) -> "CIS Small Wall (Bunker) with GPs" (Call 40 B, op 5 half; clash 3 keeps op 6 as drafted).
The GP wall bunker is not in our size table; its pad keeps the 40 x 24 m ASSUMED for the plain wall bunker (AI: the same wall, with garrison points)."""
NEW = "CIS Small Wall (Bunker) with GPs"; EV = "ASSUMED: 40 x 24 m (as the plain Small Wall with Bunker; GP version not in the size table)"
SWAP = {"5-03": NEW, "6-10": NEW, "5-05.2": NEW}
def apply(sites):
    out = []
    for s in sites:
        if s[0] in SWAP:
            name = s[1].replace(" (member 2)", "") + (" (member 2)" if s[0] == "5-05.2" else "")
            s = (s[0], name, SWAP[s[0]], 20.0, 12.0, EV) + tuple(s[6:])
        out.append(s)
    return out
