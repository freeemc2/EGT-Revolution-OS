# Oriented binder (t130u): the lock carries the relative orientation of the two displacement axes

EGT / Two Rocks framework. Exact math only (integers, Fraction, sympy). Local run, nothing pushed.

Pre-seal: oriented_binder_2026-12-17/PRESEAL.md, sealed 2026-12-17 05:51:02 EST, sha256 ce90db4bebedc891b8463ae36a7fbae90ee03635e70bb2c316590b7bd9067e56. It was written before any file read or computation and has not been edited since.
Verifier: oriented_binder_check.py (sha256 ccf8ac1b112520c1962d6c67c9952fa47043e579a3646990969980f8378548dc). Log: run.log (sha256 02c10f48e9c36b8f938cab0a787993ace8f56068793cc9312602450baf9619c6). Result: **81,749 exact checks, 0 failures**.
Baselines: binder (30e765c), orientation gap (db3e0a1), return path (e2bf3cb), large-body threshold (b5f9533).

## Audit of the two prior branches (verified against the committed files)
- **Branch One, binder as simultaneity** (30e765c, theory/binder_simultaneity_2026-12-14.md, sha256 a6fe2a496bd515ca402962cec7b196a14a3c4fbd64d5e2772944a52d351e4554; 6,826 checks; 20 DERIVED / 12 SUPPLIED / 0 ASSERTED / 15 EJECTED).
  - Positive: the binder is forced to be the shared-hand lock, which is symmetric, non-transitive and frame-free. A transitive lock is EJECTED because it amounts to a global now.
  - Dead end: the lock alone gives no falloff, no orientation and no Faraday. The move rule never reads the lock. Discrete Stokes is contentless. The Faraday coefficient a1 and the Lenz sign stay SUPPLIED (S11). Lenz opposition is EJECTED as a general consequence (E13), since it appears only for co-sourced pairs.
  - Moves from SUPPLIED to DERIVED: none.
- **Branch Two, magnetic orientation** (db3e0a1, theory/orientation_gap_2026-12-14.md, sha256 43643e0330929029c12d360394858ff9e4bc3b365169f60ec6239f889bd4efa0; 442,565 checks; 31 DERIVED / 10 SUPPLIED / 0 ASSERTED / 14 EJECTED).
  - Positive: a reversal-odd coupling O = (1/4) sum eps*eta*g(s + eta*a - eps*t) is DERIVED, given polarity read as charge sign.
  - Dead end: O is exactly -1/4 of the electric dipole-dipole energy (D11), and closed loops of it sum to exactly 0 (D30). The separated magnetic K1, handedness, the falloff family and the relative beat lock all stay SUPPLIED.

## Formalism
- Transfer T = (A -> B, u, q), with u one of the 6 unit steps and 0 < q < q_A. The transfer sits at its edge midpoint, the half-step derived in e2bf3cb. Its current is J = q u.
- The oriented lock weights a locked pair (T1, T2) by an O_h-invariant observable of (u1, u2, s), where s runs between the two midpoints. Hypothesis S3: the lock weights a pair by u1.u2, and a chain of shared-hand locks carries the direction unchanged.
- Coupling: U = (K/2) sum over pairs (u_i.u_j) q_i q_j G(s_ij). For two closed loops this gives U = (K/2)(L1 q1^2 + 2 M q1 q2 + L2 q2^2).

## Results
| item | result | label |
|---|---|---|
| (1) reversal-odd feel | Any lock bilinear in J1 and J2 flips sign under u1 -> -u1, is even under the joint flip, and is invariant under hand-swap (u,q) -> (-u,-q). The 36-pair table for u1.u2 is +1 (6), -1 (6), 0 (24). | DERIVED given S3 (D1, D2) |
| (1) closed-loop survival | With a constant kernel the sum is 0 on every loop (null N1). With any separation kernel g(\|s\|^2), the oriented sum is non-zero in 2538 of 3078 plaquette placements. The electric endpoint term is identically 0 in all 3078, for every kernel. So the oriented lock is the magnetic slot, distinct from db3e0a1. | DERIVED (D3, D4, D5) |
| (1) power and form | With kernel 1/\|s\|, the R^-1 and R^-2 coefficients are exactly 0. The R^-3 coefficient is exactly 3(m1.n)(m2.n) - m1.m2 in all 4464 configurations, and R^-4 is 0 for centred plaquettes. The tensor kernel (u1.s)(u2.s)/\|s\|^3 gives the identical leading term. | DERIVED given the kernel (D6, D7) |
| (2) Faraday | A change dq1 changes the receiver circulation of A by K M dq1, and only at changes. The geometric factor M is now DERIVED from the chain kernel; K stays SUPPLIED. Discrete Stokes remains contentless. The result is a registration counted per change, not a rate law. | DERIVED given S3, S4 (D13) |
| (2) Lenz sign | The Green operator is positive definite, so L1 > 0, L2 > 0 and L1 L2 > M^2. Under each of three response rules (stationary, frozen linkage, E_tot-conserving exchange) the induced linkage opposes the change, and K cancels. Boundedness alone does not fix the sign, because q is bounded (null N3). The magnitude depends on the rule. | sign DERIVED given S3, S4 and any tested rule (D11, D14, D15); magnitude SUPPLIED (S6) |
| (3) separation | A shared-hand-only lock gives 0 on all 1018 disjoint placements (null N2). A chain of shared-hand locks with per-link weight w, with 6w = 1 forced by Q conservation, gives the resolvent of the conservation operator. Its long-range form is G ~ A_inf/R (e2bf3cb). The binary lock stays non-transitive, and the long-range part is a weighted chain sum, not a lock, so no global now. | DERIVED given S3, S4 (D8, D9, D10, D16) |
| (3) handedness | The closed-loop coupling is invariant under all 48 O_h elements. m transforms as a pseudovector, and the bilinear dipole form is unchanged under the opposite-hand convention. u1 x u2 and s.(u1 x u2) flip under the 24 improper elements. | energy handedness-free DERIVED (D17, D18); handedness SUPPLIED only for the m/B direction (S7) |

## Tests in detail
- D1 DERIVED: parity table over 36 pairs x 125 separations. dot, tensor and cubic are odd under a single flip, even under the joint flip, and O_h-invariant. |dot| is even under every flip. The triple product is odd and pseudoscalar. u1 x u2 equals det(g) g (u1 x u2) for all 48 x 36 cases.
- D2 DERIVED: a lock bilinear in J = q u is reversal-odd and hand-swap invariant.
- D3 DERIVED (null N1): a constant kernel gives exactly 0 on 3078 plaquette pairs and on a 1x2 rectangle, because sum u = 0 on any closed loop.
- D4 DERIVED: the electric endpoint dictionary is empty for 3078 placements, so the electric term is 0 for every kernel. This reproduces db3e0a1 D30.
- D5 DERIVED: the oriented dictionary keyed by \|s\|^2 is non-zero in 2538 of 3078 placements.
- D6 DERIVED: multipole series in Fraction to order R^-5 over 9 normal pairs x 4 circulations x 124 directions. R^-1 = R^-2 = 0. R^-3 = 3(m1.n)(m2.n) - m1.m2 exactly, positive for coaxial co-circulating loops. R^-4 = 0. R^-5 is non-zero in 3408 of 4464 configurations, a loop-shape correction.
- D7 DERIVED: the tensor kernel matches at leading order. This is a gauge freedom: only the closed-loop sum is observable.
- D8 DERIVED (null N2): the shared-hand-only lock is 0 on 1018 disjoint placements. Touching placements give -2 or 1.
- D9 DERIVED: one pass moves at most what it holds, so 6w <= 1, with equality exactly when nothing is lost.
- D10 DERIVED: at w = 1/6 the chain sum is the resolvent 6(6I - W)^-1, the Green function of the conservation operator. In a 6^3 Dirichlet box (180 sites per component), six partial chain sums rise monotonically and stay below the resolvent, which is positive at every site.
- D11 DERIVED: every pivot of 6I - W is positive. So the Gram matrix of every tested loop pair is positive definite, with exact rationals in 10 configurations.
- D12 DERIVED: in the box, M > 0 for coaxial R = 1, 2, 3 and M < 0 for coplanar R = 2, which is the dipole sign pattern. Reversing the receiver circulation gives exactly -M.
- D13 DERIVED: the receiver circulation of A from source loop 1 is K M q1. Its change is K M dq1. With polarity, it registers only at onset and stop (Branch One D19).
- D14 DERIVED: under stationarity dU/dq2 = 0, q2 = -M q1/L2, and K cancels. The frozen-linkage rule gives the same value. Both give L2 dq2 + M dq1 = 0, exact opposition. The E_tot exchange rule starting from q2 = 0 gives dq2 = -(L1/M) dq1, also opposing. 60 sign checks in total.
- D15 DERIVED: the screened self-energy is (K/2)(L1 - M^2/L2) q1^2 > 0, and the source work equals its change, so the E_tot bookkeeping closes. Q is conserved at every loop vertex (D20).
- D16 DERIVED: the binary shared-hand lock has 5064 non-transitive triples in the 3^3 box (60 anchors).
- D17 DERIVED: the oriented dictionary is invariant under all 48 O_h elements applied to both loops, and the dipole form is unchanged under the opposite-hand convention (9936 checks).
- D18 DERIVED: s.(u1 x u2) is pseudoscalar, so it is excluded from a handedness-free lock.
- D19 DERIVED: under the two-beat with polarity as charge sign (S2), J = sigma u is steady across beats: (+)(u) on the out beat and (-)(-u) on the return. The coupling therefore survives with no separated beat lock. Without S2, J alternates and the unlocked phase average is exactly 0.
- D21 DERIVED: in the box, the leaky chain (w = 1/7) has a smaller R3/R1 ratio than w = 1/6 (exact rationals in run.log).
- D22 DERIVED: the cubic-anisotropic kernel sum u1k u2k s_k^2/\|s\|^3 has zero R^-1 and R^-2 terms, but its R^-3 coefficient is not proportional to the dipole form (16 distinct ratios).

## Nulls and successor branches (all closed)
- **N1: a constant kernel gives a closed-loop sum of 0.** What killed it: sum u = 0 on any loop. Successors:
  - 1/\|s\| kernel: earns (D6).
  - Tensor kernel: earns (D7).
  - Cubic-anisotropic kernel: killed (E9, D22).
  - Shared-hand kernel: null N2.
- **N2: the shared-hand-only lock gives 0 for disjoint loops.** What killed it: contact only. Successors:
  - w = 1/6 chain: earns (D9 to D12).
  - w < 1/6: exponential falloff, EJECTED (E4).
  - w > 1/6: creates quantity, EJECTED (E5).
  - Complete binary lock: global now, EJECTED (E6).
- **N3: boundedness does not fix the Lenz sign.** What killed it: q < q_A bounds every energy. Successors:
  - Stationary rule: earns.
  - Frozen linkage: earns.
  - E_tot exchange: the sign earns, but the magnitude differs (E13).
  - Aiding sign: needs L < 0, which contradicts D11 (E7).
- **N4: without S2, the current alternates under the two-beat.** Successors:
  - S2 steady current: earns (D19).
  - Beat-label propagation along chains: EJECTED, because the lock is invariant under per-hand beat shifts (E11, Branch One D3).
  - Global beat stamp: EJECTED (E12).
  - Unlocked average: killed, since it is exactly 0.
- **N5: the m and B directions need handedness.** Successors:
  - 48-element invariance of the energy: earns (D17).
  - Triple-product term: EJECTED (E10).
  - Opposite-hand convention: earns, since the form is unchanged.
- Open items: 0.

## SUPPLIED -> DERIVED moves
- Lenz sign: was SUPPLIED (Branch One S11). It is now DERIVED given S3 and S4, and it holds under every tested response rule.
- Separation kernel: was SUPPLIED (db3e0a1 S3, the g = R^-k family). It is now DERIVED as the conservation Green function, given S3, S4 and Q conservation.
- Closed-loop magnetic coupling: db3e0a1 E14 had ejected it for the derived electric term. It is now DERIVED with the R^-3 dipole form, given S3.
- Faraday coefficient: the geometric factor M is DERIVED. The scale K stays SUPPLIED.
- Separated beat lock (db3e0a1 S5): not needed, given S2.
- Still SUPPLIED: K1 (magnitude and sign); the oriented-lock primitive S3 itself; equal xyz weighting; the magnitude-setting response rule; the handedness convention for the m/B direction (it drops out of every energy); polarity as charge sign.

## Ledger
DERIVED (22): D1 to D22.
SUPPLIED (8):
- S1 Z^3 lattice with O_h (co-primitive canon).
- S2 polarity read as charge sign.
- S3 the oriented-lock primitive (u1.u2 weighting, direction carried along shared-hand chains).
- S4 equal xyz pass-through weighting.
- S5 K1 magnitude and sign.
- S6 the receiver response rule (magnitude only).
- S7 the handedness convention for the m/B direction.
- S8 the finite Dirichlet box used for the exact-rational demonstration (computational boundary; the long-range form is taken from e2bf3cb).

EJECTED (13):
- E1 the \|u1.u2\| lock (reversal-even).
- E2 the constant-kernel oriented lock as magnetism.
- E3 the shared-hand-only lock for separated loops.
- E4 the leaky chain w < 1/6.
- E5 w > 1/6.
- E6 the complete binary non-local lock (global now).
- E7 the aiding (anti-Lenz) sign.
- E8 energy boundedness as the source of the Lenz sign.
- E9 the cubic-anisotropic term as a free addition.
- E10 the triple product in a handedness-free lock.
- E11 beat-label propagation along chains.
- E12 a global beat stamp.
- E13 E_tot conservation alone fixing the induced magnitude.

ASSERTED: 0.
**Tally: 22 DERIVED, 8 SUPPLIED, 0 ASSERTED, 13 EJECTED. 81,749 exact checks, 0 failures.**

## Pre-seal comparison
- Hits:
  - P1, P2, P3 and P4 (including the positive coaxial sign).
  - P5, P6, P7 and P8.
  - P9: all three rules oppose, and the magnitude depends on the rule.
  - P10 and P11. The cubic term changes the form, so its coefficient is 0 in the componentwise chain construction.
  - P13.
- Miss:
  - P12. The prediction was that separated loops need a SUPPLIED beat lock. They do not: given S2 the current is steady across beats (D19).
- Tally prediction: hit (at least 8 DERIVED, 0 ASSERTED, at least 5 EJECTED). The SUPPLIED count was 8, against a prediction of about 6.

## Hygiene
Counts only: no rate, clock or signal-ratio symbol appears in any expression. The automated scan (hygiene_scan.py, same banned list as e2bf3cb) is in hygiene.log.
