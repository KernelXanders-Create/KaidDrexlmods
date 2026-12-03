"""Op 5 on pack v14 (pack 6 Calls 31-45, HUMAN): op5i plus the comp swaps of swaps3145 (5-03, 5-05.2). Benches (Call 38 B) are in the ground.
The 5-F.3 arti-base seat is the v2 spot (the one packs v12-v14 carry), so ARTIPAD defaults to artipad5f_435x208_v2.json here."""
import os; os.environ.setdefault("ARTIPAD", "artipad5f_435x208_v2.json")
from op5i import *          # noqa: F401,F403
import op5i, swaps3145
SITES = swaps3145.apply(op5i.SITES)
