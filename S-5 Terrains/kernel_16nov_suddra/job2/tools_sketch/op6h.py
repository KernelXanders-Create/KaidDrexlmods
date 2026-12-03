"""Op 6 on pack v14 (pack 6 Calls 31-45, HUMAN): op6g plus the comp swap of swaps3145 (6-10). The 6-09 bench (Call 38 B) is in the ground.
The boat channel (Call 36 B) is in pack v15 only: the router cannot bridge, so the 6-M2 to 6-M2.2 road keeps its line and the crossing is listed as a bridge."""
from op6g import *          # noqa: F401,F403
import op6g, swaps3145
SITES = swaps3145.apply(op6g.SITES)
