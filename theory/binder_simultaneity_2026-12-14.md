# Binder as Simultaneity (t120u)

Date: 2026-12-14. Local only, nothing pushed. Base commit 00f50b0.
Pre-seal: binder_simultaneity_2026-12-14/PRE_SEAL.md, sealed 2026-12-14 06:05:37 EST, sha256 b891f73e8b374ec43cc8bc150cd31b5676a6428d1da4aa294ab2e13096e67da4. Written before reading any prior file or running any code.
Verifier: t120u_binder.py (integers, Fraction, sympy; zero floats), log run.log: **6,826 exact checks, 0 failures**.
Ledger: 20 DERIVED, 12 SUPPLIED, 0 ASSERTED, 15 EJECTED. Open items: 0.

## Verdict
| Test | Binder alone | With supplied structure | Label |
|---|---|---|---|
| (1) falls with separation | **No.** The lock is boolean and dilation invariant: value 1 in all 11 separation classes tested (D5). | Pass-through chains on the lattice cross each graph shell exactly once: shell total = q for R=1..10 (D6). Mean per-site share q/(4R^2+2) exactly, exponent 2 = dimension minus one (D7). Per-site share is not isotropic: max/min ratio 1, 2, 15/2, 85/4, ... grows strictly (D8). | null DERIVED; exponent DERIVED given S1, S4; isotropic split SUPPLIED (S6) |
| (2) shifts with relative orientation | **No.** The lock is unchanged when any transfer is reversed (D9). | Shared-hand incidence sign is reversal-odd but angle-blind (D10, D11). O_h forces the unique reversal-odd pair coupling a*(u1.u2), a 1-dimensional space (D12); scale and sign of a are SUPPLIED (S7). Two-beat polarity: s1 s2 u1.u2 is odd under direction-only reversal, even under full-beat reversal (D13). | null DERIVED; form DERIVED given S1; magnitude SUPPLIED |
| (3) regenerates Faraday | **No.** The move rule never reads the lock; adding or removing locks changes no hand quantity (D14). | Contact registration dq_B = inc*f*dq_A through a shared hand (D15). Discrete Stokes holds for every field (D16, contentless). Gradient-blind registration forces the circulation form a1*circ (D17); a1 and the Lenz sign are SUPPLIED (S11). The lock graph has 3120 4-cycles on Z_4^3, only 192 of them plaquettes (D18). | null DERIVED; Stokes DERIVED but contentless; coupling SUPPLIED |

**SUPPLIED -> DERIVED shifts: none.** What the binder run does earn is the form of the binder itself. It is the shared-hand lock (D3, D4), symmetric and non-transitive (D2). It also earns three structural forms once the co-primitive lattice is in place: the shell exponent 2, the reversal-odd form u1.u2, and the circulation form. Every coefficient in those forms stays SUPPLIED.

## B0: formalize
- Transfer event e = (source hand, receiving hand, step, polarity, a beat label at each hand counted by that hand only). "Instant" means membership in the lock relation L, never a coordinate. "Change" means a beat-count difference.
- **D1 DERIVED:** an equivalence relation on events is exactly the kernel of a label map f (e1 ~ e2 iff f(e1) = f(e2)). Checked both directions on 200 random relations. So a transitive binder is a global labeling of co-instant classes.
- **D3 DERIVED:** the shared-hand lock (e1 L e2 iff they share a hand at the same beat label of that hand) is invariant under independent per-hand beat shifts, per-hand count reversal, all 48 O_h ops, and translations. It has zero parameters and no preferred frame, under the S3 reading.
- **D4 DERIVED:** offset locks L_m (k_h(e1) = k_h(e2) + m) map to L_-m under count reversal. Only m = 0 is fixed and symmetric, so symmetry is forced. E3 ejects m != 0, which carries a free integer and a count direction.
- **E2 EJECTED:** a global-stamp lock (the same label across different hands) changes 7944 pairs under one per-hand shift.
- **D2 DERIVED:** the shared-hand lock is reflexive, symmetric, and non-transitive. Non-transitive triples for N=3..6 (arrival labeling) are 20, 72, 128, 216; round labeling gives 68, 180, 362, 648.
- **Null N0 (prediction P0a partly missed).** Transitivity is not killed by the foliation argument in every labeling. In the arrival labeling (a hand counts each arrival as its own beat), closure classes stay bounded (largest 7, 11, 11, 7 for N=3..6), which are local clusters, not a global now. Successors:
  1. Round labeling: the closure classes equal the connected components of the transfer graph. In the dense all-neighbor round, one class holds all 6N^3 events (162, 384, 750, 1296) while the direct lock degree stays 22 for every N. That is a global now, so it is forbidden (D2b).
  2. In both labelings the closure adds locks between events that share no hand at that beat (arrival: 46, 280, 386, 504; round: 92, 492, 3950, 1800). Those are nonlocal locks with no zero-parameter source.
  3. Offset and global-stamp alternatives are killed (E2, E3).
  Result: **E1 EJECTED** (transitive binder). The binder is forced to be the symmetric, non-transitive shared-hand lock. Its locked graph is the line graph of the per-beat transfer graph.

## B1: separation falloff
- **D5 DERIVED (null N1):** the lock value is 1 in every locked separation class (squared-step pairs (1,1) through (4,3), 11 classes), and the lock relation is unchanged under dilation by 2. The bare lock is scale-free. E4 is EJECTED.
- Successors:
  - **E5 EJECTED (all-partner budget):** with a conserved budget over the L-inf ball, the per-partner share is 1/((2R+1)^3 - 1) (1/26, 1/124, 1/342, 1/728). It is uniform in separation and goes to 0 for unbounded locking.
  - **E6 EJECTED (constant per-shell budget):** M shells times q_s exceeds q_A (q_s = 1/10 breaks at M = 11). Conservation forces q_s = 0.
  - **D6, D7 DERIVED given S1, S4 (pass-through flux):** every outward chain crosses each graph-distance shell exactly once, so the shell total is q for R=1..10. That is a Gauss-type count, and q is counted at each crossing, not consumed. Shell sizes are 4R^2+2 (L1) and 24R^2+2 (L-inf, checked R<50). The mean per-site share is q/(4R^2+2), and the limit of shell size over R^2 is 4 or 24, so the exponent 2 is DERIVED and the coefficient depends on the shell choice.
  - **E7 EJECTED (Euclidean shells):** r3(n) = 0 at 48 shells with n <= 300 (first n = 7, every one of the form 4^a(8b+7)), so q/r3(n) is undefined there.
  - **E8 EJECTED (shortest-chain counts):** the weight is multinomial/6^n, which decays exponentially. It is anisotropic: diagonal/axis = 6 at n = 3.
- **Null N1c (D8):** under S5 the per-site share is equal on each O_h orbit but not uniform across orbits. The max/min ratio for R=1..10 is 1, 2, 15/2, 85/4, 3925/48, 19625/48, 852875/576, 43958125/6912, 219790625/6912, 15859821875/124416, strictly growing from R=2. Successors:
  1. Orbit equality is DERIVED.
  2. Uniform split keeps the same mean law but is SUPPLIED (S6).
  3. The ratio sequence kills exact per-site isotropy for R<=10.

## B2: orientation shift
- **D9 DERIVED (null N2):** reversing any transfer (swapping its hands and labels) leaves every lock unchanged. E9 is EJECTED.
- Successors:
  - **D10, D11 DERIVED (lock + conservation):** the net change at the shared hand is the sum of inc*q, with inc = +1 into the hand and -1 out. Reversing T2 changes the net from q1 - q2 to q1 + q2, so T2's contribution is odd. The net is identical across all 30 non-colliding direction pairs: odd, but angle-blind.
  - **D12 DERIVED, S7 SUPPLIED (lock + lattice orientation):** O_h orbits on the 36 unit-step pairs have sizes 6, 6, 24. Solving f(u1,-u2) = -f(u1,u2) exactly gives a 1-dimensional space, f = a*(u1.u2), with perpendicular pairs forced to 0. That is the unique zero-parameter odd form, but a is not fixed and the lock does not force a != 0.
  - **E10 EJECTED (longer steps):** the 26-step set gives 28 orbits and an 11-dimensional odd space, so more free coefficients.
  - **E11 EJECTED (lock + cylinder axis, S8):** D4h orbits are 2, 2, 4, 4, 8, 8, 8 and the odd space is 2-dimensional (axial and planar coefficients), so the cylinder adds a supplied ratio.
  - **D13 DERIVED given S2 (lock + two-beat polarity):** forward (s=+1, u) and return (s=-1, -u). The current s*u is invariant under the return. A cycle has displacement 0 but current 2u. The pair coupling s1 s2 u1.u2 is odd under direction-only reversal and even under full-beat reversal. The one-beat offset sum is +2 u1.u2 with polarity and -2 u1.u2 without. Reversal-oddness is present only in the direction-only sense, and only after a is supplied.

## B3: Faraday
- **D14 DERIVED (null N3):** the move rule updates hand quantities from incident transfers only and never reads L. Quantities are identical with or without locks, and the total is conserved. E12 is EJECTED.
- Successors:
  - **D15 DERIVED given S9 (shared-hand fraction):** if T_A feeds T_B's source, then dq_B = +f dq_A. If both draw from the shared hand, dq_B = -f dq_A. If T_A deposits on T_B's receiver side, dq_B = 0. Checked over 27 (f, Q, dq) triples per case. It is odd under reversal of T_A, separation-blind, angle-blind, and contact only. **E13 EJECTED:** Lenz opposition is not a general consequence, since it appears only for co-sourced pairs.
  - **E14 EJECTED (chains):** an n-link chain registers f^n dq_A, which is exponential, not an inverse power. The non-transitive lock gives no direct link beyond one shared hand.
  - **D16 DERIVED (contentless):** rectangle circulation equals the sum of enclosed plaquette curls for every rectangle with odd sides in an 8x8 grid, 5 random integer fields. The curl of a gradient is 0, and the closed-cube curl flux is 0. It holds for every field, so it carries no physics.
  - **D17 DERIVED given S10:** the general plaquette-local linear map a1 E_b + a2 E_r + a3 E_t + a4 E_l that kills every gradient solves exactly to a2 = a1, a3 = -a1, a4 = -a1, which is a1*(circulation). The coefficient a1 and its sign (Lenz) are SUPPLIED (S11).
  - **D18 DERIVED, E15 EJECTED:** the shared-hand lock graph on periodic Z_4^3 (192 edges, degree 10) has 3120 4-cycles, of which 192 are plaquettes. The lock does not single out faces, so it cannot supply the curl.
  - **D19 DERIVED given S2, S12 (two-beat loop):** with polarity, the circulation of current around a plaquette is steady at 4 per beat during cycling. Its beat difference is nonzero only at onset (+4) and stop (-4) and sums to 0. Without polarity the circulation alternates +4/-4 and differs at every beat (+-8). Registration of change happens only at switching, consistent with the canon "cross field only while cycling, clears after stopping".

## Ledger
DERIVED (20): D1, D2, D2b, D3 to D19.
SUPPLIED (12): S1 cubic lattice; S2 polarity = charge sign; S3 reading of no preferred frame; S4 pass-through outward chain; S5 equal weight across outward moves; S6 uniform per-site split; S7 odd-coupling scale and sign; S8 cylinder axis; S9 fraction f; S10 gradient-blind reading; S11 Faraday coefficient and Lenz sign; S12 firing schedule.
EJECTED (15): E1 to E15 as listed above.
ASSERTED: 0.

## Count-only hygiene
"Instant" is lock membership and "change" is a beat-count difference. No clock coordinate, signal ratio, or rate appears in any expression. The automated scan is in hygiene.log.

## Pre-seal comparison
P0a partly missed: transitivity becomes a global now only on connected round patterns, but it is ejected in every labeling because it adds locks with no shared hand. P0b, P0c, P1, P2, P3, and the global prediction (no SUPPLIED -> DERIVED shift) all hit.
