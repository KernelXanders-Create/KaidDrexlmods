"""Op 5 on pack v14 (pack 6 Calls 31-45, HUMAN): op5i plus the comp swaps of swaps3145 (5-03, 5-05.2). Benches (Call 38 B) are in the ground."""
from op5i import *          # noqa: F401,F403
import op5i, swaps3145
SITES = swaps3145.apply(op5i.SITES)
