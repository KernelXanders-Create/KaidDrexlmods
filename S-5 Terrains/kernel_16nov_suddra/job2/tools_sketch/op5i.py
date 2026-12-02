"""Op 5 on pack v11 (pack 7 answers, HUMAN): op5e with the seats and comps of pack7_seats. P16 is gone with v10 (OPS56-18 B)."""
from op5e import *          # noqa: F401,F403
import op5e, pack7_seats
SITES, POINT_TARGETS, SITE_KW = pack7_seats.apply(op5e.SITES, dict(op5e.POINT_TARGETS))
ALL_EDGES = tuple(op5e.ALL_EDGES) + ("5-F.3",)     # planner v2 run: the filled 5-F.3 pad faces water on its near edges, so it tries every edge
# planner v2 run: the TKTA checkpoint's builder seat overlaps the planner's 5-M1 and 5-M1.3 seats (0 m gap, MEASURED), so the trunk stops at
# 5-M1.2 (seated first, astride the road from the op 5 start) and 5-M1 joins the net like the other members (AI)
TRUNKS = [[dict(op5e.TRUNKS[0][0]), dict(op5e.TRUNKS[0][1], stop=("site", "5-M1.2"))]]
NETS = {"op 5": ["5-M1" if k == "5-M1.2" else k for k in op5e.NETS["op 5"]]}
