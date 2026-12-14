# Large-Body Threshold Audit (t127u)

EGT framework, Two Rocks primitive. Local run, exact arithmetic only (Fraction), no target number used or chased.

## Pre-seal
- File: /workspace/egt_audit/large_body_threshold_2026-12-14/PRESEAL.md, written 2026-12-14 15:44:26 EST before any file read or computation.
- sha256: ca843b872cdbe04f0cd7c487159b908e29399351f82088a97688704ebe73d16e (unchanged after writing).

## Answers
1. **Does a large-body threshold derive? NO as a contact. YES as a saturation count.**
   - DERIVED: no stacking of neutral closed circuits, at any count N or density n, produces an R^-1 or R^-2 term (D2). A threshold that switches on a term which is absent for one circuit cannot come out of any linear kernel (D1).
   - DERIVED given S1 and S12: one countable threshold exists, the hand-saturation count N* = n_coh * V, with n_coh = min(4, ceil(1/f) - 1)/4 coherent circuits per site (D8 to D10). Above N*, the body moment stops growing: M = min(N, N*) * m. That is a cap, not a new long-range regime. The coupling form stays R^-3.
2. **Form.**
   - Coherent bodies: U = K1 * min(N1,N*) * min(N2,N*) * [3(m1.n)(m2.n) - m1.m2] / R^3. The form is DERIVED and K1 is SUPPLIED. It is linear in each count, has no sign change in N, and gives no R^-1 or R^-2.
   - Random bodies: mean 0. Second moment (2/3) N1 N2 R^-6 (DERIVED). With a SUPPLIED linear response it gives the induced term -chi K1^2 N1 N2 / R^6: sign-independent but R^-6.
   - The only 1/R threshold form found is U = K1 s (N1 - N*)(N2 - N*)(u1.u2) / R from refused moves above N*. Its form is DERIVED given SUPPLIED one-sided rationing (S14) and the current kernel (S11). It averages to 0 over the unlocked two-beat phase. It turns sign-independent only with SUPPLIED relaxation (S6) or a SUPPLIED phase lock plus alignment (S15, S16).
3. **Supplied vs derived.** Every count and form below is DERIVED. Every strength (K1, G, chi), the source rule (S7), the rationing rule (S14), the inter-body phase lock or relaxation (S6, S16) and in-body alignment (S15) is SUPPLIED. ASSERTED: 0.

## Audit table (sealed runs, inherited labels)
| run | where accumulation / stacking / many bodies appears | threshold or regime change | label |
|---|---|---|---|
| single-move / all-scales (34b0352) | R_eff = 1 + k for k prior transfers (checked to k = 10^61) | none: linear, no switch | DERIVED, no threshold |
| single-move / all-scales | flux crowding, simultaneous outgoing moves from one hand | forbidden move at m = ceil(1/f) | DERIVED (count); rationing rule SUPPLIED |
| single-move / all-scales | path bending around a core | bends iff Q > 2q (tie at Q = 2q) | DERIVED given SUPPLIED step-cost identification (S12 there); test-path effect, not body-body contact |
| single-move / all-scales | capacity N_cap = ceil((C_max - q0)/q); closure counts k_min, k_close, m_close | countable | DERIVED given SUPPLIED C_max / resolution floor; local, no inter-body coupling |
| single-move / all-scales | mass proxy vs gravity proxy, S = 1..10^61 | identical by definition | definitional; no independent contact |
| two-beat cycle (7ab2309) | single-pair accumulation | capped at Q/(2-f); repetition cannot grow mass (N6) | DERIVED |
| two-beat cycle | in-phase star, N partners | share break at N = ceil(1/f); offset star 2 ceil(1/f) | DERIVED; fan-in does not concentrate share (E10 there) |
| two-beat cycle | parallel pairs | monopole 0; first term R^-3; move-move term per beat | DERIVED given polarity = charge sign; K1 SUPPLIED |
| cylinder + oscillation (00f50b0) | stacked axial steps | variance additivity; roundness only as count grows (kappa4/kappa2^2 = -2/n) | DERIVED, asymptotic, no switch |
| binder (30e765c) | many transfers sharing hands | shared-hand lock, non-transitive; chain f^n; constant per-shell budget fails at M = 11 for q_s = 1/10 | lock DERIVED; budget EJECTED there; no coupling (move rule never reads the lock) |
| orientation gap (db3e0a1) | closed loops of oriented transfers | electric reversal-odd term sums to 0 on closed loops | DERIVED; no large-body term |
| return path (e2bf3cb) | neutral circuits, aggregates | R^-3 loop-loop form; orientation sum 0; zero-moment aggregates R^-5 / R^-6; 1/R only with S7 | DERIVED given S11; S6, S7, K1 SUPPLIED |

Audit verdict: **no sealed run derives a contact that appears only between large bodies.** The countable thresholds present (ceil(1/f), Q > 2q, Q/(2-f), M = 11) are local saturation or path effects. None adds a long-range coupling.

## Stacking tests (this run)
Model: unit plaquette circuits on Z^3 (S1). Each edge carries displacement d at midpoint p. Body-body coupling M = sum over edge pairs (d_a.d_b) Phi(R n + p_b - p_a) with Phi = 1/r (S11, shape from return-path D12), expanded exactly through the Legendre recurrence (l+1) a_(l+1) = (2l+1) b a_l - l |d|^2 a_(l-1), b = n.d. Directions n: (1,0,0), (0,0,1), (0,3,4)/5, (2,3,6)/7, (1,2,2)/3.

- **D1 DERIVED (superposition):** for any kernel linear in each edge, the body coupling is the sum of circuit-pair couplings. A coefficient that is 0 for every single pair is 0 for every N. A count threshold that switches on a new power therefore needs a nonlinear rule.
- **D2 DERIVED (closure theorem):** for any closed lattice flow (any weights, positions, N, density) sum d = 0. The symmetric first moment is also 0, because edge u to v gives d_i p_j + d_j p_i = v_i v_j - u_i u_j, which telescopes. So the R^-1 and R^-2 coefficients are 0, and the R^-3 coefficient is 3(M1.n)(M2.n) - M1.M2 with the total moments. Checked on 40 random weighted bodies, 2 directions, with the 9 symmetric-moment entries per body.
- **D3 DERIVED (coherent stacking):** M = N m exactly, including spacing 1, where neighbouring circuits share edges and the shared currents cancel. The R^-3 coefficient equals N1 N2 times the single-pair value. 60 configurations: k = 1..3 per side (N up to 27), spacing 1..3, mixed families. **No faster-than-linear growth, no sign change, no N*.**
- **D4 DERIVED (shape):** for centred cubic bodies, R^-4 = 0, and R^-5 equals N1 N2 times the single-circuit value exactly (shape excess 0 in 26 cases). Body size adds nothing below R^-5. Uncentred bodies carry an R^-4 term from the reference offset only (31 of 60).
- **D5 DERIVED (random orientation):** with 6 equally weighted orientations per circuit, E[U] = 0 and E[U^2] = tr(T^2)/9 * N1 N2 = (2/3) N1 N2 at R^-6, where T = 3nn - I and tr(T^2) = 6. Exhaustive for N1, N2 up to 3.
- **D6 DERIVED given S13 (linear response m_ind = chi K1 T M1 / R^3):** E|T M1|^2 = 2 N1 (exhaustive, N1 = 1..5), so U_ind = -(chi/2) K1^2 N2 E|T M1|^2 / R^6 = -chi K1^2 N1 N2 / R^6. It is sign-independent, linear in each count, R^-6.
- **D7 DERIVED given S6 (discrete relaxation):** E||T M1||_inf per circuit = 4/3, 7/9, 2/3, 59/108, 122/243 for N1 = 1..5, strictly decreasing, so it is sublinear. Power R^-3.
- **D8 DERIVED (canon q < q_A):** a hand can carry at most m_max = ceil(1/f) - 1 simultaneous outgoing fractional moves, since m f < 1. Checked on 28 unit fractions and 120 further fractions.
- **D9 DERIVED (lock + cap + S1):** circuits sharing a hand are locked together (binder D, t120u), so per-site incidence must stay at or below m_max. Counting gives 4P = sum of incidences, so the density is at most min(12, m_max)/4 circuits per site. That bound is attained for every m = 0..12 (explicit constructions on the L = 4 torus). With one family and one sense (coherent), the cap is min(4, m_max)/4.
- **D10 DERIVED given S12 (uniform f):** the coherent body moment is min(N, N*) m with N* = n_coh V. **This is the one countable threshold. It is a cap and leaves the power R^-3.**
- **D11 DERIVED:** if the refused set is inversion-symmetric about the body centre, the open legs give J = 0 exactly (20 trials).
- **D12 DERIVED given S14 (one-sided rationing):** if refused circuits stop after a common first leg u, the R^-1 coefficient is exactly (N1 - N*)(N2 - N*)(u1.u2). It is 0 below N*. Checked for f = 1/3, 1/5, 1/7 with V = 27, 6 excess pairs, 2 directions.
- **D13 DERIVED:** with unbiased random refusal, E[J1.J2] = 0 and E[(J1.J2)^2] = (N1 - N*)(N2 - N*)/3 (exhaustive, excesses 1..3).
- **D14 DERIVED:** two-beat polarity inversion flips J each beat. A relative offset of 0 gives +, 1 gives -, and the phase average is 0.
- **D15 DERIVED (open-flow theorem):** for any open flow, the R^-1 coefficient equals J1.J2 (30 clipped random bodies). One two-beat pair is already an open flow, so the move-move R^-1 term exists at N = 1.
- **D16 DERIVED:** polarity charge per body is conserved and nets to 0, because each move books +q and -q. So refused legs add only electric R^-3 and steeper terms (given S2).

## Successor branches (dead-end policy)
- **Null N1: linear stacking gives no threshold and no R^-1 or R^-2.** Killed by D1 and D2. Successors:
  - D5, random variance: KILL (mean 0, R^-6).
  - D6, induced: EARN sign-independence, KILL as contact (R^-6).
  - D7, relaxed discrete: KILL (R^-3, sublinear).
  - D4, shape: KILL (nothing below R^-5).
  - D8 to D10, saturation: EARN the countable N*, KILL as contact.
- **Null N2: symmetric saturation gives no new long-range term (D11, J = 0).** Successors:
  - D12, one-sided rationing: EARN a conditional threshold 1/R form.
  - D13, random rationing: KILL (mean 0).
  - D16, electric channel: KILL (charge 0, R^-3).
  - S7 quantity source: present at N = 1, no N*, so KILL as a threshold (E10).
- **Null N3: the D12 form averages to 0 over the unlocked beat phase (D14).** Successors:
  - Phase lock through binder chains: KILL (f^n, exponential, binder E14).
  - SUPPLIED phase lock S16: EARN a signed form, but the orientation average over u1, u2 is 0, so KILL as sign-independent.
  - SUPPLIED relaxation S6: EARN -K1 |(N1 - N*)(N2 - N*)(u1.u2)| / R. The form is sign-independent, and every rule behind it is supplied.
- **Null N4: the open-pair move-move 1/R (D15) exists at N = 1, so it is not a large-body term.** Successors:
  - Count scaling: linear, KILL.
  - Coherent in-body alignment: needs S15, SUPPLIED.
  - Random in-body alignment: E|J|^2 = N (D13 type), square-root growth, KILL as a threshold.
- Open items: 0.

## Supplied-rule statement for the missing contact
Count units: E (energy count), L (lattice step count), Q (quantity count). Beats are pure counts.
- **Rule A (S7 + S8):** positive quantity sources the conservation operator, and the receiver couples to it: U = -G Q1 Q2 / R, with G and the attractive sign SUPPLIED. It is sign-independent because q > 0 by canon, and it never cancels. It has **no threshold**: it is already present for single hands. Dimension: [G] = E L Q^-2, so G Q^2 / L = E. **Consistent.**
- **Rule B (S11 + S14 + S6 or S16 + K1):** U = -K1 |(N1 - N*)(N2 - N*)(u1.u2)| q^2 / R above the DERIVED count N*, and 0 below it. This is the only form found that appears only for dense bodies. Dimension: [K1] = E Q^-2 L^-1, the same constant as the R^-3 dipole term (K1 m1 m2 / R^3 with m = Q L^2), and J = Q L per beat. **Consistent.** One constant covers both terms.
- Rule for the induced term (S13): [chi] = L^4 Q^2 E^-1. **Consistent**, but R^-6.
- G and K1 differ in dimension (E L Q^-2 vs E L^-1 Q^-2), so Rule A cannot be read as a regime of the circuit constant K1. A 1/R contact between neutral bodies with no threshold needs a second, independent SUPPLIED constant.

## Ledger
- DERIVED (16): D1 to D16.
- SUPPLIED (11):
  - S1 lattice Z^3 (co-primitive)
  - S2 polarity = charge sign
  - S6 relaxation
  - S7 quantity-sources-field rule
  - S8 strengths K1, G, chi and the contact sign
  - S11 current kernel Phi = 1/r
  - S12 uniform fraction f
  - S13 linear response
  - S14 rationing rule (which move is refused)
  - S15 in-body alignment
  - S16 inter-body phase lock
- ASSERTED: 0.
- EJECTED (12):
  - E1 linear-stacking threshold
  - E2 R^-1 or R^-2 from neutral closed bodies
  - E3 random-orientation mean contact
  - E4 induced term as contact
  - E5 relaxed discrete as contact
  - E6 shape terms as contact
  - E7 symmetric saturation as a long-range regime
  - E8 open-pair move-move as a large-body term
  - E9 phase-averaged threshold 1/R
  - E10 S7 as a threshold
  - E11 binder-chain phase lock
  - E12 electric channel of refused legs
- Exact checks: 1,842 (t127u_large_body.py) + 57 (t127u_shape.py) = 1,899. Logs: run.log, run_shape.log.

## Pre-seal hits and misses
- P1: partial MISS. The no-contact half held. "No countable N*" missed: the saturation count N* derives.
- P2: HIT (bilinear in the counts, R^-3, no sign change).
- P3: HIT (1/R needs a SUPPLIED source rule plus one constant).
- S1: HIT.
- S2: HIT (coefficient 2/3).
- S3: HIT (R^-6, N1 N2).
- S4: partial. HIT for no R^-1 or R^-2, and the centred R^-4 is 0. MISS on the predicted R^-5 shape correction: the excess is 0 for cubes.
- S5: HIT (cap at a countable density, R^-3 kept).
- S6: MISS. The cap from q < q_A, combined with the lock, does give the threshold.
- S7: HIT ([G] = E L Q^-2, consistent).
- S8: MISS on "all kill". The conditional threshold 1/R (Rule B) earned its form with supplied rules. No R^-2 appears anywhere (HIT).
