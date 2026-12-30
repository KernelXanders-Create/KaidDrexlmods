# MSE test build v6

Load it the same way as before (see `README_test_build_v2.md`): `@MSE_Test` in this folder, together with your FST mod. Build v6 includes everything from build v5 (the turret weapons fix).

## What changed since build v5

- **The barrel is open.** Up to v5 the 50 mm barrel was a solid rod. The muzzle ended in a closed plug, and the muzzle brake's ports were small disks stuck on its surface. The model is now `MSE_v6`, with real cut geometry:
  - a 50 mm bore about 0.75 m deep;
  - a hollow expansion chamber inside the muzzle brake;
  - 24 round ports through the brake wall into the chamber.
- **Inside surfaces:** these use a near-black patch of the existing gun texture, so the bore reads as a dark hole, and the texture files are unchanged.
- **Turret:** every new vertex belongs to the gun, so the bore elevates and turns with the barrel.
- **Triangles:** about 68,000 now.

`MSE/previews/MSE_v6_muzzle_before_after.png` shows v5 (left) and v6 (right).

## Please check

- Look at the muzzle up close: the bore should be an open dark hole, and you should be able to see through the ports.
- The checks from build v5 still apply: three turret weapons, the cannon firing, and the VLS lids opening.
