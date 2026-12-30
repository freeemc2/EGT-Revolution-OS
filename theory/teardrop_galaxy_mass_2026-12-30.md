# Teardrop galactic mass, tail volume and the taper-gradient bridge (t170u, 2026-12-30)

Pre-seal: local run folder `/workspace/egt_audit/teardrop_galaxy_mass_2026-12-30/PRESEAL.md`, sealed 2026-12-30 07:08:57 EST, sha256 `c453ca63ad95458fa457e52aeddae59d450886ffeffe5c3516445d9a66529fef`.
Frame: teardrop / stretched-sphere only. Prior EGT constants are reference points only and are not used as targets here. Measured rotation curves and luminous masses are MEASURED inputs.
Labels: MEASURED, DERIVED, FITTED, EMPIRICAL INPUT, SUPPLIED, ASSUMED, EXTERNAL-POSTULATE-UN-REBUILT.
Numbers below are rounded values of the run outputs; literal values are in the local findings file.

## Results first

1. Teardrop mass against the circular-plane estimate. Redistributing the same luminous mass into a teardrop leaves the mass unchanged: M_teardrop = M_bar (DERIVED by construction). Giving the tail the nose density, with the nose keeping its share of M_bar (SUPPLIED density rule), gives M_teardrop = M_bar times (one + V_tail/V_nose) = 2 (spheroid), 27/11 (T1), 128/47 (T2), independent of stretch s (DERIVED, exact volumes; nose/tail split at the maximum-radius station).
2. Dynamical mass from the measured curve, M_dyn = V_obs squared times R_last / G (spherical estimator; G EXTERNAL-POSTULATE-UN-REBUILT), divided by M_bar: NGC 3198 about 68/10, NGC 2403 about 94/10, NGC 2841 about 11 (DERIVED from MEASURED values). M_bar uses Upsilon_disk = 1/2 and Upsilon_bulge = 7/10 solar at the 36/10 micron band, and gas = 133/100 times M_HI (EMPIRICAL INPUT, SPARC fiducial).
3. Tail volume and the rotation-curve discrepancy: NO. With the same M_bar, teardrop rotation speeds at R_last are between about 1/5 and 1/2 of V_obs. With the tail at nose density, the best case reaches about 65/100 of V_obs. All these model curves decline in the outer third (FITTED log-slopes negative, about -1/5 to -3/5), while the measured curves are flat or rising (FITTED outer slopes small and positive).
4. Matching V_obs at R_last with the tail held at the s = 1 nose density requires a FITTED stretch: s about 9/2 to 6 (NGC 3198), about 67/10 to 93/10 (NGC 2403), about 8 to 111/10 (NGC 2841), with total mass about 66/10 to 121/10 times M_bar. The match holds at one radius only: the fitted curves peak inside at about 17/10 to 13/5 of the measured maximum and decline outward, and every fitted tip lies inside R_last.
5. Beyond the tip of a finite teardrop the rotation speed falls as R to the power -1/2 (DERIVED check: slope -1/2 exactly, both orientations). A flat curve needs enclosed mass growing in proportion to R, so mass must extend to each radius; a teardrop closing at a tip does not provide this.
6. EM to gravity through the taper gradient: inverse-square falloff does not emerge from the taper geometry alone. The overlap gradient has compact support (zero for any gap) and rises from contact as positive powers of penetration. Inverse-square needs a SUPPLIED conserved-flux postulate, which uses the sphere area and not the taper (t166u findings; target-free inverse-connector rerun, `theory/inverse_connector_teardrop_2026-12-30.md`). The galaxy calculation itself uses Newtonian gravity as EXTERNAL-POSTULATE-UN-REBUILT.

## Per-galaxy table (rounded values)

| galaxy | M_bar (solar) | M_dyn(<R_last) (solar) | M_dyn/M_bar | V_obs at R_last | same-mass teardrop at R_last | tail at nose density, best | FITTED s range |
|---|---|---|---|---|---|---|---|
| NGC 2403 | about 93 times 10^8 | about 87 times 10^9 | about 94/10 | 134 km/s | about 29 to 49 km/s | about 74 km/s | about 67/10 to 93/10 |
| NGC 2841 | about 116 times 10^9 | about 128 times 10^10 | about 11 | 294 km/s | about 57 to 100 km/s | about 150 km/s | about 8 to 111/10 |
| NGC 3198 | about 34 times 10^9 | about 23 times 10^10 | about 68/10 | 149 km/s | about 38 to 65 km/s | about 97 km/s | about 9/2 to 6 |

Speeds in km/s are MEASURED (V_obs) or DERIVED (model). Model speeds: numerical summation of Newtonian accelerations over Gauss-Legendre mass elements; outside a uniform sphere the method matches the exact result to better than one part in 10^8; outer values good to about one to two parts in 100.

## Model choices (ASSUMED)

- Nose scale a = disk scale length of each galaxy; rotation centre = maximum-radius station.
- Stretches s = 1, s = 2, and the stretch that puts the tip at R_last.
- Tail axis perpendicular to the disk, or in the disk plane (azimuthal average of the inward radial acceleration).
- Density cases: uniform; exponential along the axis from the nose end; tail at nose density.

## Premise check

"Literature assumes a circular disk / spherical halo" is partly true. SPARC mass models use observed surface-brightness profiles for disk and bulge and the HI surface density for gas, not uniform circles; the conversion M = V squared times R / G is spherical, and spherical halo profiles are common, but flattened and triaxial halos have been studied (Hayashi et al 2004, triaxial halo axis ratios 1/2 : 3/5 : 1).

## Data sources

SPARC, Lelli, McGaugh and Schombert 2016: database https://astroweb.cwru.edu/SPARC/ ; rotation-curve models Rotmod_LTG.zip (NGC2403, NGC2841, NGC3198); galaxy table SPARC_Lelli2016c.mrt lines 143, 145, 152; bulge luminosities Bulges.mrt.

## Seal scores

P1 HIT; P2 HIT; P3 HIT; P4 PARTIAL (a tail along the rotation axis does change the in-plane curve; lensing not computed); P5 HIT; P6 HIT; P7 HIT; P8 HIT.
