# MSE test build v5

Load it the same way as before (see `README_test_build_v2.md`): `@MSE_Test` in this folder, together with your FST mod.

## What changed since build v4

- **The turret has its weapons again.** Diagnostics v2 showed that the turret animation works (the forced aim and your mouse both turned it) but the gunner seat had no weapons at all, so the AI gunner never turned it. The cause was in `config.cpp`: it redeclared the Sabre's 30 mm cannon and missile launcher without their parent classes. In Arma that strips a class's inheritance, so the MSE's cannon and launcher, which inherit from them, couldn't be fitted.
- **The Sabre was affected too.** The fix also matters for the Sabre: while the MSE test mod was loaded, the same broken classes may have left the Sabre's own cannon and missiles unusable.
- **Guarded:** the model checker now fails if any class is redeclared this way.

## Please check

Run `MSE_diagnostics_v2.sqf` again. This time:
- the `turret weapons:` line should list the 50 mm cannon, the 50 mm AP cannon and the VLS launcher;
- the AI aim test should move the muzzle.

Then try it by hand from the gunner seat:
- fire the cannon (HE and AP);
- select the VLS launcher, which should open the eight roof lids, and fire a missile.
