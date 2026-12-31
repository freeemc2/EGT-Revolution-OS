# C(r)-to-count rule on the flat two-circle contact (2026-12-31)

Status: FLAT-LAYER. Combined full-stack run: INCOMPLETE. Active components together: none can run as a non-trivial count simulation. The merge E(a,b) = (a+b, 0) (theory/egt-core-reduction.md:28-39) conserves integer counts and assumes no geometry (lines 42-46); P4 (code/two_rocks_silicon.py:10) supplies the complex field C(r); P5 (line 11) does not fix the radius scale or grid; P1, P2, P3 and P6 (lines 7-9, 12) have no operational reading on a flat two-circle contact. This is INCOMPLETE, never null or falsified.

Sealed before reading canon or computing: PRESEAL.md, sha256 03c479841151d13d77b58b4e9b222678d4236959d9760c07e82b6bf3fb7aa5a1. Literal values and tables are in the local findings file. Hc denotes the half-turn constant. Phase rates are written Hc r/4 (flat, code/two_rocks_silicon.py:10) and Hc r/2 (spherical, theory/spherical_promotion_2026-12-08.md:12,20-21; claude-memory journal lines 3366 and 3384). Canon also contains a phase-free reading in claude-memory canon files (canon_egt_two_postulates.md:42,87; egt_canonical_anchor.md:3,22; egt_reconstruction_from_two_rocks.md:31; egt_proven_coupling_canon.md:19). Both rates were tested and give the same verdict.

## Result: the circular rule
Conservative reading: a derived map N = f(C, geometry) must be forced at every step by canon or by C(r) itself, with no free choice of unit, scale, threshold, rounding, grid or phase origin. No non-trivial map is forced on the flat two-circle contact.

The circular rule leaving the system column undetermined has three linked parts:
1. Scale circularity: C(r) carries built-in radial scales (decay length 3, linear crossover 1/2, phase period 8 under Hc r/4 or 4 under Hc r/2), while the two-circle geometry is scale-free in R1 (depending only on rho = R2/R1 and x = D/R1). Every non-trivial integer candidate depends on the choice of R1 in C's radial units, and no canon file fixes R1 on a flat contact.
2. Continuous-to-integer circularity: C(r) is a complex field and the merge requires non-negative integer counts. Every canon file audited is silent on a rule converting C(r) into an integer count per cell (theory/egt-core-reduction.md, theory/six-constants-origin.md, theory/egt-main.tex, theory/egt-constants.json, code/two_rocks_silicon.py, README.md, and the five claude-memory canon files: canon_egt_two_postulates.md, egt_reconstruction_from_two_rocks.md, egt_canonical_anchor.md, egt_proven_coupling_canon.md, CANON_CONSTITUTION.md). theory/sweep_gravity_2026-12-17.md:60 applies to occupied hands at the integer floor, not to C(r) on lattice cells.
3. Postulate-embedding gap: P1, P2, P3 and P6 have no operational mapping onto the flat two-circle contact, and the core reduction assumes no geometry.

## Candidate verdicts (DERIVED unless marked EXPLORATORY)
- K1a (full phase turns across the lens radial span): NOT FORCED. Needs path and endpoint choice, rounding and phase origin, R1 in radial units, and a 1D-to-2D cell rule. Scales linearly with R1.
- K1b (zero crossings of Re C or Im C): NOT FORCED. Needs Re vs Im choice (phase origin), slice choice, R1 in radial units, and a 1D-to-2D cell rule. Re and Im counts differ; both scale linearly with R1.
- K1c (winding number of C along the closed lens boundary): FORCED to 0, DEGENERATE. Because 1 + 2r > 0 for all r >= 0 and the phase is single-valued on the plane, the closed-loop phase change vanishes identically for centre 1, centre 2, and the two-body product, across all radius ratios, separations, scales and both phase rates (1710 numerical checks confirm 0). It is independent of R1 only trivially and cannot populate nonzero merge counts.
- K2a (ring steps, step 1/16, 64 per closure): NOT FORCED. theory/cmb_bubble_overlap_2026-12-09.md:48 explicitly marks the ring supplied and the 64-step threshold asserted on a spherical shell. Scales linearly with R1 and needs a 1D-to-2D cell rule.
- K2b (floor of |C|^2): NOT FORCED. Needs choice of functional, prefactor convention, rounding, grid spacing and R1. With the 1/1000 prefactor (README.md:19, theory/egt-main.tex:28), |C|^2 stays strictly below 1 everywhere, so its floor is 0 everywhere. Without that prefactor (code/two_rocks_silicon.py:10), an EXPLORATORY unit-grid sum depends on R1 and drops off once the lens passes the radius where |C|^2 falls below 1.
- K2c (P-postulate integer statements): NOT FORCED. P1 two states and P6 (1+2N) binary tree have no canon embedding onto a flat two-circle lens.
- K2d (floor-makes-source-integer and remaining canon files): NOT FORCED. All audited files are silent on a C(r)-to-cell-count map.
- K3 (unit-lattice cell counts in the lens): NOT FORCED (EXPLORATORY). Needs unit spacing relative to R1, grid alignment, lattice type and boundary tie-breaking; grows as R1^2 and does not use C(r).

## System column
Only K1c = 0 is forced, giving trivial E(0,0) = (0,0) with P1, P2, P3 and P6 still inactive. No non-trivial candidate was fed into the full stack as derived. The system column for all four Euclidean results (derivative equals minus L, three-halves contact law, A/L^2 decreasing, vanishing at external contact) remains undetermined (FLAT-LAYER, INCOMPLETE).

## Seal scores
PRESEAL.md: P_K1a HIT, P_K1b HIT, P_K1c HIT, P_K2a HIT, P_K2b HIT, P_K2c HIT, P_K2d HIT, P_K3 HIT, P_SCALE HIT.

No promotion to the teardrop or to three dimensions. Old constants were reference points only.
