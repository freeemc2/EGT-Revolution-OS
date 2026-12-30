# Full teardrop volume and the rotation curve under the taper-gradient operator alone (2026-12-30)

Seals (local run folder): PRESEAL 07:38:58 EST, addendum 07:42:54 EST, second addendum 07:44:06 EST. The Newtonian case was withdrawn before refinement and is not reported.
Given frame, stated once: the teardrop is one stretched sphere (nose, taper, tip), a body of revolution with profile rho(u) = a sqrt(1 - u squared) times ((1 - u)/2)^k, stretch s scaling the whole body along its axis; mass proportional to the full volume; the only force is the taper-gradient overlap force F = -dV_overlap/dD between the galaxy body and a small test body of the same profile; dynamics v squared / R = |F| / m_test.
Labels: MEASURED, DERIVED, FITTED, EMPIRICAL INPUT. Numbers are rounded values; literal values are in the local findings file.

## Result

NO: under the operator alone, the full teardrop volume does not close the rotation curve of NGC 3198, NGC 2403 or NGC 2841 (DERIVED).

- The overlap of a test body is constant while fully engulfed and zero while fully outside, so the force is zero except in the boundary shell where the test body straddles the galaxy surface (DERIVED).
- Fraction of measured radii with nonzero force, test body size one fiftieth of the nose scale: perpendicular tail axis, at most one radius per galaxy; in-plane tail axis, at most five of 43 (NGC 3198), seven of 73 (NGC 2403), six of 50 (NGC 2841) (DERIVED). With test body one tenth of the nose scale, the in-plane maximum is 15/43, 23/73, 17/50.
- The nonzero fraction shrinks as the test body shrinks; at one thousandth of the nose scale it is zero of 43 for NGC 3198. A point test body has zero overlap volume everywhere, so zero force at every radius (DERIVED).
- Mass proportional to full volume multiplies the overlap by a constant and cannot make a zero force nonzero (DERIVED).
- The operator speed is zero at every radius in the outer third for every profile, stretch and orientation (DERIVED), while the measured curves are flat or rising (MEASURED).
- With one FITTED normalisation per case, the best reduced chi squared is about 27/10 times 10^3 (NGC 3198), about 15/10 times 10^4 (NGC 2403), about 26/10 times 10^3 (NGC 2841), against zero-model values about 45/10 times 10^3, about 21/10 times 10^3 times 10, and about 31/10 times 10^3 (DERIVED from MEASURED errors).

## Per-galaxy table (best FITTED case, minimum reduced chi squared)

| galaxy | test body / nose scale | profile, FITTED s, orientation | nonzero radii | reduced chi squared | model outer third | residuals at four radii (km/s) |
|---|---|---|---|---|---|---|
| NGC 3198 | 1/10 | T1, 16, in plane | 13/43 | about 27/10 times 10^3 | zero | -69, -132, -157, -149 |
| NGC 3198 | 1/50 | T1, 6, in plane | 3/43 | about 39/10 times 10^3 | zero | -69, -132, -157, -149 |
| NGC 2403 | 1/10 | T1, 8, in plane | 18/73 | about 15/10 times 10^4 | zero | -75, +55, -127, -134 |
| NGC 2403 | 1/50 | T2, 12, in plane | 6/73 | about 16/10 times 10^4 | zero | -75, -98, -127, -134 |
| NGC 2841 | 1/10 | T1, 6, in plane | 12/50 | about 26/10 times 10^3 | zero | -304, -323, -289, -294 |
| NGC 2841 | 1/50 | T1, 4, in plane | 6/50 | about 28/10 times 10^3 | zero | -304, -323, -289, -294 |

FITTED s values are grid values (1, 2, 4, 6, 8, 12, 16); they record which measured radii fall in the boundary shell and are not derived stretches.

## Data
SPARC, Lelli, McGaugh and Schombert 2016, https://astroweb.cwru.edu/SPARC/, rotation-curve files for NGC 3198, NGC 2403, NGC 2841; only radius, observed rotation speed and its error are used (MEASURED).

## Seal scores
Original seal: F1 HIT; F2 to F5 WITHDRAWN, UNSCORED (Newtonian case not run).
Addendum: A1 HIT, A2 HIT, A3 HIT, A4 HIT, A5 PARTIAL (force direction relative to the centre not separately computed), A6 HIT, A7 HIT.
Second addendum: B1 HIT, B2 HIT, B3 HIT.
