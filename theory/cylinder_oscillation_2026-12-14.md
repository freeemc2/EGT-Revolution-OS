# Cylinder + axial oscillation (t118u), 2026-12-14

Status: sealed, local only, nothing pushed. Pre-seal 942bf9cb (2026-12-14 05:18:19 EST), written before reading prior files or running code.
Script: `t118u_cylinder_osc.py`. Exact integers, Fraction and sympy only. **15,059 exact checks, 0 failures**, about 2 s run.
Baselines: single-move `34b0352` (theory/all_scales_expansion_2026-12-11.md, Target 4) and two-beat `7ab2309` (theory/two_beat_cycle_2026-12-12.md, Stage 5).
All values are collective EGT / Two Rocks framework outputs.

## Verdict
- **(a) Forces x²+y²+z²? NO.** Axial oscillation singles out z. It cuts the 48-element cubic group down to the 16-element axial group (or 8 if the offsets are one-sided), leaving 2 independent quadratics a(x²+y²) + b z². The cubic form comes back only under a SUPPLIED amplitude match.
- **(b) Closes the empty shells? NOT by counting alone.** On the same axis (O1) the 48 empties are unchanged. With an independent 4th axis (O2) every 4D shell fills (Jacobi exact), but the 3D projection keeps the same 48 empties: they are hidden, not closed. No finite oscillation amplitude closes them. **One earned closure:** a SUPPLIED half-step axial offset (z in Z+1/2) fills every shell r² = j + 1/4, proved for all j and checked to j = 4000, but that lattice has only axial symmetry and the closure breaks for any axial weight other than 1.
- **(iii) Roundness without a supplied degree-2 coupling? NO.** Variance additivity derives degree-2 dominance only in the large-count limit (κ4/κ2² = −2/n). Second-order isotropy needs a SUPPLIED equal-amplitude match. Exact 4th-order isotropy at finite n needs SUPPLIED step multiplicities, 6th order needs one more supplied shell, 8th order fails with those shells, and no finite step set is isotropic at all orders.

## Model
- SUPPLIED S1: cubic lattice landing set Z³ (co-primitive canon).
- SUPPLIED S2: oscillation offset patterns and amplitudes. Fixed ±a alternation; uniform offsets 0..A; symmetric −A..A; sum of k unit ±1 steps (multiplicity C(k,j)).
- SUPPLIED S3: radial step model. Either planar 4-choice (±x̂, ±ŷ) or per-axis independent ±1 in x and y.
- SUPPLIED S9: the shell label x²+y²+z² used in the enumeration is itself the degree-2 choice, as in both baselines.
- D1 DERIVED: per-cycle offset variances are a² (alternation), A(A+2)/12 (0..A), A(A+1)/3 (−A..A), k (k unit steps), each exact over a range of amplitudes.

## Branch 1: modeling the oscillation, both readings
- **Reading O1 (same axis, z_total = z_stack + w).**
  - D2 DERIVED: the z support is the interval Minkowski sum, and variance adds (stack var 4 + osc var 1, 4, 5/4, 4 for alt1, alt2, unif3, steps4). The map (x,y,z_s,w) → (x,y,z_s+w) has rank 3. **O1 adds no dimension; it only convolves and widens the axial distribution.**
  - D3 DERIVED: every landing radius lies in the Z³ radius set. Empties for n ≤ 300: **48, first n = 7, longest run 2**. The Legendre form 4^a(8b+7) is checked exactly for n ≤ 4000.
  - D4 DERIVED: the alt1 cylinder cap (|z| = 4, |x|,|y| ≤ 3) carries 10 squared radii {16, 17, 18, 20, 21, 24, 25, 26, 29, 34}. That is a box, not a sphere, same as baseline {9, 10, 13, 18}.
  - **Null N1 (E1 EJECTED):** O1 is not a new counting axis.
- **Reading O2 (independent 4th coordinate w, S5 SUPPLIED).**
  - D5 DERIVED: r4(n) = 8·Σ_{d|n, 4∤d} d holds exactly for n = 1..1000, with min r4 = 8 and r4(7) = 64. **0 empty 4D shells** (Lagrange). r3(n) = 0 exactly when n = 4^a(8b+7), for n ≤ 1000.
  - D6 DERIVED: projecting a 4D shell to 3D gives several radii. n = 7 gives {3, 6}, n = 28 gives {3, 12, 19, 24, 27}, n = 300 gives 16 radii, and 999 of 999 shells for n = 2..1000 carry more than one radius. The 3D radii of all projected points leave **the same 48 empties** for n ≤ 300.
  - **Null N2 (E2 EJECTED):** O2 hides the 3D empties in 4D; it does not close them.

## Branch 2: forced quadratic?
- D7 DERIVED (Reynolds rank, sympy). Invariant dimensions for degrees 0..4:
  - Oh (48): [1, 0, 1, 0, 2]
  - D4h (16, axial with z flip): [1, 0, 2, 0, 4]
  - C4v (8, one-sided): [1, 1, 2, 2, 4]
- D8 DERIVED: exact symmetry of the one-cycle step distribution.
  - planar-4 + alt1: D4h
  - per-axis ±1 + alt1: Oh
  - per-axis + alt2: D4h
  - per-axis + unif 0..1: C4v
  - per-axis + 2 unit steps: D4h
- **Null N3 (E3 EJECTED):** oscillation does not force x²+y²+z². The cubic form comes back only when the z distribution equals the x distribution. **Exact condition: equal step law on every axis** (S4 SUPPLIED).

## Branch 3: the variance route
- D9 DERIVED: matching var_z = var_x with integer amplitudes up to 1000:
  - Planar-4 radial (var 1/2): no match for any pattern (a² = 1/2 has no rational root).
  - Per-axis radial (var 1): matches only alternation a = 1 and k = 1 unit step; uniform 0..A and −A..A never match.
- D10 DERIVED: random ±1 stack plus ±1 oscillation on the same axis gives var_z = 2 vs var_x = 1.
- D11 DERIVED: exact second-moment tensors, n = 1..8, off-diagonal 0:
  - M1 planar-4 + alt1: n·diag(1/2, 1/2, 1)
  - M2 per-axis + alt1: n·I
  - M3 one channel per cycle: (n/3)·I
  - M5 per-axis + alt2: n·diag(1, 1, 4)
  - **Second-order isotropy is DERIVED only under the S4 equal-amplitude match.**
- D12 DERIVED (M2): ⟨x⁴⟩ = 3n² − 2n and ⟨x²y²⟩ = n², with z identical to x. In the baseline measures:
  - A1 = (⟨x⁴⟩ − 3⟨x²y²⟩)/⟨x⁴⟩ = **−2/(3n − 2)**, vs single-move 2/(3n − 1).
  - A2 = ⟨x⁴⟩/(3⟨x²y²⟩) − 1 = **−2/(3n)**, vs two-beat 1/(n − 1).
  - At n = 10: A1 = −1/14 vs 2/29, and A2 = −1/15 vs 1/9. Same size, opposite sign, never 0 at finite n.
- D13 DERIVED (M3): A2 = 1/(n − 1) and A1 = 1/n. This reproduces the two-beat value.
- D14 DERIVED: per-axis κ4/κ2² = −2/n. Degree 2 dominates only as n grows (the cumulant route earns the limit, not a finite count).
- **Null N4 (E6 EJECTED):** 4th-order roundness is not exact at any finite n for single-shell steps.
- **Null N5 (E13 EJECTED):** finite-n walk counts are not functions of radius. At n = 6, M2 has two different counts on radius² 36 and M3 has two on radius² 18.

## Branch 4: empty shells
- Same axis (O1): 48 empties, first 7, longest run 2. Same as both baselines (D3).
- 4th axis (O2): 0 empties in 4D, 48 in 3D (D5, D6).

## Successor branches (at least three per null, each run to an exact earn or kill)
- **N1 (O1 adds no dimension):**
  - S1a: osc doubling or tripling the axial count. x²+y²+2z² has 23 empties (first 14; exactly 4^a(16b+14), n ≤ 300). x²+y²+3z² has 37 empties (first 6). **KILL (E9).**
  - S1b: half-step alternation ±1/2, so z ∈ Z+1/2 (S7 SUPPLIED). r² = j + 1/4 is occupied for **every j ≤ 4000 (0 empties)**. Proof for all j (D20): 4j+1 is never 4^a(8b+7), so it is a sum of three squares. Squares mod 4 are 0 or 1, so exactly one is odd (checked for every representation, j < 200), giving (2x, 2y, 2z+1). **EARN: closure, with S7 supplied.**
  - S1c: parity-locked ±1 on every axis (bcc landing set) has 198 empties for n ≤ 300, first 1. **KILL (E10).**
- **N1b (successors of the S1b hit):**
  - D21: Z²×(Z+1/2) is closed under z → −z but not under x ↔ z, so the symmetry is D4h and the invariant quadratics stay 2-dimensional. (a) is not earned.
  - D22: an axial weight b ≠ 1 reopens gaps. Among the shells 4r² = 4(x²+y²) + b(2z+1)², j ≤ 300: b = 2 has 75 empties, b = 3 has 38, b = 4 has 112. **KILL (E12): the closure needs weight exactly 1, i.e. the supplied form.**
  - (iii) still not earned: the shell label is S9.
- **N2 (O2 hides, does not close):**
  - S2a: bounded oscillation |w| ≤ k (S8). 3D-uncovered counts for n ≤ 4000, k = 0..8: 665, 40, 9, 9, 2, 2, 2, 2, 0. First uncovered: 112 (k = 1), 448 (k = 2, 3), 1792 (k = 4..7).
  - D25: the minimal |w| covering n = 7·4^a is [1, 1, 2, 4, 8, …, 256] for a = 0..9, i.e. 2^(a−1) for a ≥ 2. Proof: for a ≥ 2, odd w gives 7 mod 8 (excluded), and even w = 2u reduces a by 1. **No finite amplitude closes every shell. KILL (E11).**
  - S2b: treat the 4D shell as the surface. Its 3D projection carries more than one radius in 999 of 999 shells (D6). **KILL as a 3D sphere.**
  - S2c: unbounded w is the full SUPPLIED 4th axis. It closes 4D shells only (D26), same as the two-beat S10. **EARN in 4D only.**
- **N3 (z anisotropy):**
  - S3a: per-axis ±1 with ±1 oscillation restores Oh. **EARN, with S4 supplied.**
  - S3b: uniform 0..A and −A..A never match (A ≤ 1000). **KILL (E5).**
  - S3c: k unit steps match only at k = 1. **EARN at k = 1 (supplied), KILL for k ≥ 2.**
  - S3d: planar-4 radial has no integer match. **KILL (E4).**
- **N4 (finite-n 4th-order anisotropy):**
  - S4a: axial and face-diagonal moves at multiplicity 2:1 (S6). Order-4 condition w100 = 2·w110. Then ⟨x⁴⟩ = 3⟨x²y²⟩ and ⟨x²⟩ = ⟨z²⟩ exactly for n = 1..5, and for all n since ⟨x⁴⟩ − 3⟨x²y²⟩ = n(E sx⁴ − 3 E sx²sy²) (D15). **EARN 4th order, supplied.** 6th order breaks: ⟨x⁶⟩/⟨x⁴y²⟩ = 3, vs 5 for isotropy.
  - S4b: shells {100, 110, 111} admit only the zero solution at order 6. Adding {200} gives w100:w110:w111:w200 = **16:8:2:1**, with 4th and 6th order exact for n = 1..3 (D16). **EARN 6th order, one more supplied shell.**
  - S4c: order 8 with those four shells has only the zero solution (D17). **KILL (E8).**
  - S4d (D18): a finite step set cannot be isotropic at every order. If all its direction moments matched the uniform sphere they would be the same measure (Stone–Weierstrass on the sphere), but the uniform measure has no atoms. **Roundness at all orders is a limit only.**
- **N5 (degree 2 not derived at finite n):**
  - S5a: κ4/κ2² = −2/n, so degree 2 holds in the limit only (D14).
  - S5b: walk-count level sets are not radial at n = 6 (KILL).
  - S5c: the S1b closure still relies on the S9 degree-2 label and weight 1 (D22). **Degree 2 stays SUPPLIED.**

## Comparison table
| test | single-move (34b0352, T4) | two-beat (7ab2309, S5) | cylinder + oscillation (this run) |
|---|---|---|---|
| (a) x²+y²+z² forced? | only by Oh once degree 2 is supplied | evenness derived; isotropy from Oh | **No**: oscillation lowers Oh to D4h/C4v (2 quadratics); Oh comes back only with the S4 amplitude match |
| (b) empty shells closed? | no (first 7) | no (48 for n ≤ 300); closed only by a supplied 4th axis or width 3 | **No by counting**: O1 48 empties, O2 hides them, no finite amplitude closes them; **closed with the S7 half-step offset** (0 empties, all j), but D4h and weight-1 only |
| (iii) roundness without supplied degree 2? | no; A1 = 2/(3n−1) | no; A2 = 1/(n−1) | **No**: A1 = −2/(3n−2), A2 = −2/(3n); exact 4th/6th order only with supplied multiplicities 2:1 or 16:8:2:1; never at all orders |

**SUPPLIED → DERIVED shifts in this run:** none for (a) or (iii). One SUPPLIED-for-SUPPLIED trade for (b): the two-beat 4th axis (S10) or shell width 3 is replaced by a 3D half-step offset (S7) that is proved to close every shell. New derived facts: O1 has rank 3; the hiding theorem for O2 projection; minimal amplitude 2^(a−1); the isotropy conditions w100 = 2·w110 (order 4) and 16:8:2:1 (order 6) as exact counts.

## Ledger
- DERIVED (26): D1–D14 in Branches 1–3; D15–D18 in N4 successors (S4a–S4d); D19 = S1a, D20 = S1b, D21–D22 in N1b, D23 = S1c, D24 = S2a, D25 minimal amplitude, D26 = S2c. D5 Jacobi, D15 order-4 identity, D18 all-orders impossibility, D20 half-offset closure, and D25 minimal amplitude carry proofs; the rest are exact enumerations over the stated ranges.
- SUPPLIED (9): S1 Z³ lattice; S2 oscillation patterns and amplitudes; S3 radial step model; S4 equal-amplitude match; S5 independent 4th axis; S6 step multiplicities 2:1 and 16:8:2:1 (incl. the 200 shell); S7 half-step offset; S8 bounded amplitude k; S9 degree-2 shell label.
- ASSERTED: 0.
- EJECTED (13): E1 O1 as a new axis; E2 O2 closing 3D shells; E3 oscillation forcing x²+y²+z²; E4 planar-4 integer match; E5 uniform-pattern match; E6 finite-n 4th order with single-shell steps; E7 6th order with three nearest shells or the 2:1 set; E8 8th order with four shells; E9 scaled axial forms; E10 bcc parity lock; E11 finite bounded amplitude; E12 axial weight b ≠ 1 with the half offset; E13 radial walk-count level sets.
- Open items: 0.
