"""Op 6 on pack v11, pack 7 approach re-route (Kernel, HUMAN: 6-M2's 179-degree approach "S past 6-01" gets a road, option B).
op6f with the 6-M2.2 Turbolaser Tower (the seated member nearest the site centre) joining the net before the arti-base's target point,
so the tower's own road is the one that reaches the net toward 6-01 (AI: how the re-route is set up)."""
from op6f import *          # noqa: F401,F403
import op6f
_o = [k for k in op6f.NETS["op 6"] if k != "6-M2.2"]
_o.insert(_o.index("6-M2"), "6-M2.2")
NETS = {"op 6": _o}
