"""Op 5 on pack v11 (pack 7 answers, HUMAN): op5e with the seats and comps of pack7_seats. P16 is gone with v10 (OPS56-18 B)."""
from op5e import *          # noqa: F401,F403
import op5e, pack7_seats
SITES, POINT_TARGETS, SITE_KW = pack7_seats.apply(op5e.SITES, dict(op5e.POINT_TARGETS))
