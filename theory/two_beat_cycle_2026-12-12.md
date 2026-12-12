# Two-Beat Cycle Through the Expansion Stack (t117u)

Collective EGT / Two Rocks framework record. Local only, nothing pushed.
Pre-seal: two_beat_cycle_2026-12-12/PRE_SEAL.md, sealed 2026-12-12 14:14:43 EST, sha256 ebcb57487fbcf2d624eb9371888e6d7a170bcce0308b38378182d54b5479f841.
Verifier: two_beat_cycle_check.py (sympy + Fraction, zero floats), log run.log: **216,080 exact checks, 0 failures**, wall clock about 3 s.
Baselines: single-move fractional model (90c1818), all-scales expansion and addendum (5a6cfb5, 34b0352).

## Verdict
**Degree-two coupling: partly earned.** Beat 2 (sigma -> -sigma, read as the reflection Dx -> -Dx) DERIVES evenness: every odd-degree cycle observable cancels and degree two is the lowest non-constant survivor (D27). That holds without the lattice.
**The sphere is still not derived.** (i) Z2 alone allows all 6 quadratics, including x^2 - y^2 (E6). Isotropy x^2+y^2+z^2 comes from the co-primitive cubic lattice O_h, which already contains -I, so evenness was already present in 34b0352 (D29). (ii) Z2 does not pick degree 2 over degree 4 as the closure surface: O_h keeps 2 even quartic invariants, including x^4+y^4+z^4 (E7). (iii) Fixed radius is not conserved. Beat 1 changes |x|^2 by r(r + 2 x.u), and on the lattice it changes in 2058/2058 moves (D30, E2). The radius still needs the SUPPLIED fixed hand separation (S8), and lattice shells are still empty at 4^a(8b+7) (first n = 7; 48 empty for n <= 300) (D31).
**What moved:** the direction alternation (return leg) went from SUPPLIED to DERIVED. The neutral partner charge went from a bolt-on to part of the t117u primitive (monopole exactly 0), but only under the SUPPLIED reading "polarity = charge sign" (S2). The independent magnetic coefficient K_1 stays SUPPLIED.

## Stage 1: single cycle
- D1 DERIVED: Q and E_tot are conserved across M and P on both readings and for both sigma (symbolic).
- D2 DERIVED: P o P = identity. P has no fixed point on sigma in {+1,-1}, so (state, sigma) and (state, -sigma) are distinct conjugates.
- D3 DERIVED (pair-existence asymmetry): on Reading W, M alone leaves (0,Q) with sigma = +1, and the next M moves exactly 0, which is a null transfer. M, then P, then M returns (Q,0). On Reading F, M alone stays one-way (the 90c1818 pinning), and M then P forces the return.
- D4 DERIVED (Reading F, same as 90c1818): u_A' = u_A, g' = q_B g/(q_B+q), q_A' = (1-f)q_A > 0.
- D5 DERIVED: Reading W is the f = 1 limit. It brings back the empty hand q_A' = 0 that 90c1818 removed.

## Stage 2: stacking
- D6 DERIVED: sigma_k = (-1)^k sigma_0 (400 checks). **Alternation is forced by the primitive.** In 90c1818 it was SUPPLIED. One-way stalling cannot happen.
- D7 DERIVED: the Reading F two-cycle map is q_A -> (1-f)^2 q_A + fQ. Attractor Q/(2-f) <-> (1-f)Q/(2-f). Contraction is (1-f)^2 per two cycles.
- D8 DERIVED: the gap ratio at the attractor is (1-f) per move, so (1-f)^2 per two cycles. In 15 runs x 60 cycles the gap kept its sign, shrank strictly, and both hands stayed occupied, so densities -> E_tot/Q. The one-way residual g -> (q_B(0)/Q) g(0) from 90c1818 cannot happen.
- D9 DERIVED (Reading W): exact period 2, Delta X_2 = 0, gross W(2m) = 2mQ (m = 1..50).
- D10 DERIVED: a single pair caps accumulation at Q_acc <= Q/(2-f), so R_eff <= 1 + Q/((2-f) q_p). In 34b0352 (one-way) it tended to Q. **Null N6: repetition count alone cannot grow mass in one pair.** Successors:
  - D11 DERIVED (in-phase star, N partners on one hand, topology S12): leaf attractor = centre peak = Q/(N(1-f)+1). The share falls with N (f = 1/7: 7/13 -> 7/43). With unit leaves the absolute peak rises 14/13 -> 49/43, bounded by 1/(1-f). Break at N = ceil(1/f), the same count as the 34b0352 crowding (7 f values). E10 EJECTED: fan-in does not concentrate share.
  - D12 DERIVED (one-beat offset star): the break moves to N = 2 ceil(1/f) (3 f values).
  - D13 DERIVED with S9 SUPPLIED: unequal fractions cap at f_r Q/(f_f + f_r - f_f f_r). Mass bias needs a supplied asymmetry.

## Stage 3: parallel cycles (K = 1/d SUPPLIED S3; polarity read as charge sign S2)
- D14 DERIVED: the pair carries +q at the giver and -q at the receiver, so the monopole is 0. In 8 orientation configurations the 1/R and 1/R^2 coupling terms vanish exactly, and 1/R^3 = q1 q2 r1 r2 [u1.u2 - 3(u1.Rh)(u2.Rh)]. The 34b0352-style moved-charge-only baseline keeps q1 q2/R. **Monopole neutrality moves from SUPPLIED to DERIVED-from-the-primitive (given S2).** The counter-charge sits at the partner hand at distance r, not at the origin, so the electric dipole survives.
- D15 DERIVED (beat sums per 4 beats): in-phase gives dipole-dipole 4, move-move 2, and move-standing 2 each way. One-beat offset gives dipole-dipole 0, move-move 0, and move-standing +2 (pair 1 moving past pair 2 standing) and -2 (the reverse). That is an exact antisymmetric lead/lag read, a lens-direction candidate.
- **Null N3: K_1 is not derived.** Successors:
  - D16 DERIVED: a beat-difference shift telescopes. 20 closed square loops give exactly 0, so K_1 = K_0' yields no circulation. EJECTED (E1, first route).
  - D17 DERIVED: a polarity-odd kernel K_0(1 + eta s1 s2) only rescales in-phase (4(1+eta)) and cancels in offset (4). No independent coefficient without eta (S11). EJECTED (E1, second route).
  - D15 offset lead/lag: its coefficient is the gradient of K_0, which is electric induction, not an independent K_1. EJECTED (E1, third route).
  - D18 DERIVED with S4 SUPPLIED K_1: the discrete Neumann sum for two side-2 loops at height 1 is 8 + 4 sqrt2 - 8 sqrt5/5 - 4 sqrt6/3, and it flips sign exactly on reversal. Earned only with K_1 supplied.

## Stage 4: bipolar two-beat rings (stencil 1/d, source map, gradient read SUPPLIED S6)
- D19 DERIVED: the bipolar ring equals the single ring minus the single ring shifted by one beat. This holds exactly at every site and step in 1D, and at the origin in 2D.
- D20 DERIVED (1D): single-beat interior values {0,1} (1befcf2 plateau); bipolar interior values {-1,1}. Conserved energy is 1 for single and 2 for bipolar.
- D21 DERIVED (2D origin, n <= 26): single is nonzero on 6 steps and bipolar on 13. Bipolar is smaller on only 11 of 23 steps. **Null N7 / E8 EJECTED: the bipolar ring does not clean the wake.**
- D22 DERIVED: exact pass-through u_total - sum u_i = 0 on 100,467 site-steps, both simultaneous and one-beat staggered.
- D23 DERIVED: v1 x v2 flips exactly when one pair reverses and is unchanged when both reverse (240 checks). Post-passage max/peak = 70503675/6576668672 (simultaneous) and 42302205/1879048192 (staggered) at n = 25; decaying.
- **Null N4: no persistence after firing.** Successors:
  - D24 DERIVED: a finite-support static field must satisfy the discrete harmonic condition. Only zero solves it on 12 1D supports and 16 2D boxes. E9 EJECTED.
  - D25 DERIVED with S7 SUPPLIED schedule: sustained period-4 firing (+,-,-,+) gives a count-summed cross over 8 beats that is nonzero at 5/5 probes, with an exact sign flip.
  - D26 DERIVED: after 8 beats of firing then stop, the 1D window |x| <= 20 is identically 0 from step 31 to 80. Clearing, not persistence.
  - F1 split, DERIVED from the primitive's form (P maps state to state and never invokes M). F1a, the direction of the return leg, is now DERIVED (D6). F1b, whether the next cycle fires at all, stays SUPPLIED (S7). The cycle is not self-triggering.

## Stage 5: degree-two sphere test
- D27 DERIVED (5A): Z2 Reynolds averaging kills every odd monomial of degree <= 7 and keeps every even one. Over a W cycle pair, (Dx)^k + (-Dx)^k = 0 for odd k <= 11. The lowest non-constant survivor is degree 2.
- D28 DERIVED: on Reading F, forward minus return moved quantity = -f(Q + f q - 2q). That is zero only at the attractor, so odd cancellation is exact only there.
- D29 DERIVED: invariant dimensions (Z2, O_h) by degree 0..4 are (1,1), (0,0), (6,1), (0,0), (15,2). -I is in O_h. x^2 - y^2 is Z2-invariant and averages to 0 under O_h. The O_h average of x^2 is (x^2+y^2+z^2)/3. **Isotropy comes from the lattice (S5), not from Beat 2.** Null N5 (E6, E7), with successors D29 (O_h earns isotropy), D35 (large-count limit), and E7 (degree 4 is not excluded).
- D30 DERIVED: Beat 1 changes |x|^2 by r(r + 2 x.u). On the lattice 2058/2058 moves change it (parity). Beat 2 inversion conserves |x|^2. **Null N1: fixed radius is not conserved (E2).** Successors:
  - D31 DERIVED with S8 SUPPLIED fixed separation: shells earned, but for n <= 300 they are empty exactly at the 48 values 4^a(8b+7).
  - D32 DERIVED: the only quadratic form invariant under both move maps is (q_A+q_B)^2 = Q^2. No radius budget, so E3 EJECTED.
  - D33 DERIVED: the count-budget octahedron has 4n^2+2 sites and is inversion-closed, with vertex/face squared-radius ratio 3. Closed, not round, so E4 EJECTED.
  - D34 DERIVED: a single pair under forced inversion visits exactly 2 points (k <= 40). E5 EJECTED.
  - D35 DERIVED: an ensemble of n independent pair steps has E[x^2] = n/3, E[x^4] = n^2/3, E[x^2 y^2] = n(n-1)/9, and anisotropy 1/(n-1) (n = 2..6). Round only in the large-count limit.
- **Null N2: empty shell at n = 7.** Successors:
  - D36 DERIVED with S10 SUPPLIED 4th axis: every shell n = 1..300 is nonempty.
  - D37 DERIVED: two interpenetrating sublattices (bcc, offset S10) leave the same 48 empties. E11 EJECTED.
  - D38 DERIVED: the longest run of consecutive empty shells for n <= 4000 is 2 (first at 111, 112), with no triples. A SUPPLIED shell tolerance spanning 3 consecutive n (S10) closes every gap.

## Supplied ledger
S1 the t117u two-beat primitive (both readings); S2 polarity read as charge sign; S3 K = 1/d; S4 independent K_1; S5 cubic lattice O_h (co-primitive canon); S6 stencil 1/d, source map, gradient read; S7 next-cycle firing schedule (F1b); S8 fixed hand separation (radius); S9 fraction values, unequal f_f, f_r; S10 4th axis / bcc offset / shell tolerance; S11 eta; S12 star co-location topology.

## Comparison table: two-beat cycle vs single-move baseline
| Item | Single move (90c1818 / 34b0352) | Two-beat (this run) | Shift |
|---|---|---|---|
| Q, E_tot conservation | DERIVED | DERIVED | stays DERIVED |
| Return-leg direction / alternation | SUPPLIED | DERIVED (sigma_k = (-1)^k sigma_0) | SUPPLIED -> DERIVED |
| One-way pinning g -> (q_B/Q) g | DERIVED possible | impossible; g -> 0 at (1-f)^2 | changed |
| Empty hand | removed (fractional) | returns on Reading W only | reading-dependent |
| Single-pair accumulation | -> Q | capped at Q/(2-f) | changed |
| Crowding break ceil(1/f) | DERIVED | DERIVED, forced by Beat 2 (2 ceil(1/f) offset) | stays DERIVED |
| Neutral partner charge (monopole 0) | SUPPLIED | inside the primitive, given S2 | bolt-on -> primitive |
| Independent K_1 | SUPPLIED | SUPPLIED (3 routes EJECTED) | stays SUPPLIED |
| Next-cycle firing F1 | SUPPLIED | F1a DERIVED, F1b SUPPLIED | split |
| Persistence F2 / scattering F3 | SUPPLIED | SUPPLIED; static residue EJECTED | stays |
| Ring pass-through | DERIVED | DERIVED | stays DERIVED |
| Wake clearing | plateau / decay | bipolar wake not cleaner | EJECTED |
| Evenness (degree 2 lowest) | via O_h (-I) only | DERIVED from Beat 2 alone | new route |
| Isotropy x^2+y^2+z^2 | lattice | lattice | stays SUPPLIED (S5) |
| Degree 2 over degree 4 | SUPPLIED | SUPPLIED (E7) | stays |
| Fixed radius | SUPPLIED | SUPPLIED (E2, E3) | stays |
| Empty shells 4^a(8b+7) | DERIVED | DERIVED, same 48 | stays |

## Audit
- Labels: 38 DERIVED, 12 SUPPLIED, 0 ASSERTED, 12 EJECTED. Nulls N1 through N7 each have at least three successors run to an exact earn or kill. Open items: 0.
- Hygiene: the automated scan (hygiene_scan.py, banned list encoded in the script) covers this file, the verifier, the log, and the pre-seal.
