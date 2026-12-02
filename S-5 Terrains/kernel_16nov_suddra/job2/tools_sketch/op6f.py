"""Op 6 on pack v11 (pack 7 answers, HUMAN): op6e with the seats and comps of pack7_seats. 6-05 stays on your P1 pad (OPS56-17 6-05 B)."""
from op6e import *          # noqa: F401,F403
import op6e, pack7_seats
SITES, POINT_TARGETS, SITE_KW = pack7_seats.apply(op6e.SITES, dict(op6e.POINT_TARGETS))
NETS = {"op 6": [k for k in op6e.NETS["op 6"] if k in {s[0] for s in SITES} or k in POINT_TARGETS]}
