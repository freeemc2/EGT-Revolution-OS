# Exhaustive sweep, Track 1: GRAVITY (EGT framework), 2026-12-17

Pre-seal: exhaustive_sweep_2026-12-17/gravity/PRESEAL.md, written 2026-12-17 05:52:48 EST before any file read or computation, sha256 23916eaca86fff806e3ac89f90b912e6bfca20c2a10e761cf4cffbc9a4df2645.
Script: exhaustive_sweep_2026-12-17/gravity/sweep_gravity.py (Fraction + sympy only). Result: 43,961 exact checks, 0 failures.

Conservative reading (one line): two hands with non-negative integer counts (q_A, q_B); floor F(q) >= 1 for an occupied hand (q = 0 is empty); the only move is the emptying merge E_A(q_A,q_B) = (q_A+q_B, 0), E_B(q_A,q_B) = (0, q_A+q_B); every other structure is SUPPLIED and named.

Canon note: this sweep runs the emptying merge as ordered for the sweep. The fractional move (0 < q < q_A, both hands occupied) of the standing canon is a separate reading and is not used here.

Labels: DERIVED = exact algebra or exact check from the listed inputs. SUPPLIED = taken as given. EJECTED = a route killed by the test. ASSERTED: none.

## Supplied inputs (named once)
- S1 SUPPLIED: Z^3 lattice and nearest-neighbour adjacency (separation R exists only through S1).
- S2 SUPPLIED: isotropic random choice of which neighbour a packet merges into (equal weight 1/6), or a stated biased choice where used.
- S3 SUPPLIED: a reading rule, body 2 registers body 1 through the occupancy or capture field at its site.
- S4 SUPPLIED: coupling strength G and the energy and length units E, L.
- S5 SUPPLIED: attractive sign.
- S6 SUPPLIED: cap (a hand that refuses incoming merges), used only in the capture branch.
- S7 SUPPLIED: requirement that a mass reading be additive over hands and conserved by E.
- S8 SUPPLIED: intensive label per count (energy per count), used only for the resistance form.
- S9 SUPPLIED: unit choice k_i = k_g for exact equality of two mass readings.

## G1. Conservation, inertia, equivalence
- D1 DERIVED: E_A and E_B conserve Q = q_A + q_B (all 3,721 states with q <= 60, both moves).
- D2 DERIVED: E is idempotent on its image, not injective (the preimage of (Q,0) has exactly Q+1 states, Q = 0..60), and every split state reaches (Q,0) in one move. So every conserved reading of a state is a function of Q alone.
- D3 DERIVED given S7: the additive invariants g(q_A)+g(q_B) = g(q_A+q_B)+g(0) on 0..40 form a space of dimension exactly 2 (rank 39 on 41 unknowns), spanned by the constant and q. Every additive conserved reading is k q + g0.
- D4 DERIVED given S7: any two such readings (one called inertial, one called gravitational) have a ratio k_i / k_g that is the same for every body and every Q. The equivalence-principle shape (universal ratio) earns.
- E1 EJECTED: exact equality m_i = m_g as a derivation; it needs the unit choice S9. Successors run: q^2, q^3, 2^q and integer square root readings fail conservation (400, 400, 400, 369 counterexamples out of 400 pairs), so no non-linear reading rescues it; the floor q_min = 1 fixes the count unit of Q but naming both readings "the count" is definitional, not a derivation; non-additive conserved readings f(Q) exist but carry no unit.
- D5 DERIVED given S2 (biased choice 3/5 forward, 2/5 back): the merge moves the whole packet and its rule never reads Q, so the position law after 12 steps is identical for Q = 1..30 (mean drift 12/5). Response to any bias that enters only through the neighbour choice is Q-independent: universality of fall.
- D6 DERIVED: a probe q merged into a core Q carries share q/(Q+q) > 0 at every finite Q (checked to 10^61); with S8 the resistance ratio is R_eff = 1 + Q/q (symbolic). Same form as the 2026-12-11 sealed result; not new.
- E2 EJECTED: inertia as resistance from the bare primitive; it needs S8.

## G2. Inverse-distance contact
- E3 EJECTED: 1/R from the bare primitive. Step that breaks: step 0, the state is (q_A, q_B) only; no separation variable exists.
- Successor 1, E4 EJECTED: merge chains on N labelled hands without adjacency. Reachable states 10, 35, 126 for N = 3, 4, 5, all Q-conserving and closed under every label permutation, so any pair reading is the same for all pairs: no R dependence.
- Successor 2, E5 EJECTED: merge chains on S1. Shortest chain length equals the lattice step count (linear in R); the number of shortest chains is the multinomial (64 DP checks). Linear, not inverse.
- Successor 3, D7 DERIVED given S1, S2: expected occupancy of a merging packet obeys the discrete Laplace equation off the source, and r^(2-d) cancels the leading Laplacian term on Z^d with residual starting at r^-(d+2) (coefficients 7/2, 16, 45 for d = 3, 4, 5). In d = 3 this is 1/R; r^-2 and r^-3 leave residuals at r^-4 and r^-5 (not harmonic). The 1/R exponent is fixed by the supplied dimension 3, not by counting. Same as the 2026-12-14 return-path Green's function; not new.
- D8 DERIVED given S1, S2: unlike closed circuits, an emptying-merge body has monopole Q >= 1 (floor), so the 1/R slot that closure killed in the large-body audit is open here. With S3 and S4 the form is U = G Q1 Q2 / R, bilinear in counts.
- Successor 4, E6 EJECTED: entropic counting. Walk counts give the exact ratio W(L,x+2)/W(L,x) = (L-x)/(L+x+2) (all even L <= 40): a spring-like log-gradient, linear in x, not 1/R. Summing over all lengths returns D7.
- Successor 5, D9 DERIVED given S1, S2, S6: capture probability of a capped core inside a Dirichlet box of half-width 6 is harmonic off the core at every site and strictly decreasing along the axis (exact fractions, first value 167818022325725783/543725285065046753). By D7 its tail is 1/R. This is the same Green's function, not a new route.
- Successor 6, E7 EJECTED as a new route: state-dependent or anisotropic step weights (1/2, 1/3, 1/6). The continuum form (x^2/w_x + y^2/w_y + z^2/w_z)^(-1/2) is exactly harmonic: the exponent stays -1, only roundness changes.
- Result: 1/R earns only through S1 + S2 (dimension 3 plus isotropic walk); G, the reading rule and the sign stay SUPPLIED.

## G3. Metric, bending, curvature, horizon
- E8 EJECTED: a metric from the primitive. The state graph at fixed Q has every split state one move from the boundary {(Q,0),(0,Q)}: diameter 1, no bilinear form.
- D10 DERIVED: the boundary {(Q,0),(0,Q)} is closed under E and no move returns to a split state (checked Q = 1..49). An absorbing boundary exists in state space.
- E9 EJECTED: spatial horizon. Successors: E_B empties a merged core completely (full escape, Q = 1..49), so nothing is trapped without S6; the probe share q/(Q+q) never reaches 0 (D6); enclosure needs 2d capped neighbours under S6 (sealed 2026-12-11).
- D11 DERIVED given S1: merging the ball r^2 <= k into its centre empties exactly (ball count - 1) sites (ball counts 7, 19, 27, 33, 57, 81, 81, 93, 123, 147 for k = 1..10) and changes nothing outside.
- E10 EJECTED: that void as curvature; it is compact with no far tail.
- Bending with a density-weighted cost (bend iff Q > 2q, shell-count deficit) remains the 2026-12-11 sealed result under its supplied weights; not new.

## G4. Sign and non-cancellation
- D12 DERIVED: Q1 Q2 >= 0 for every pair (900 checks); positive counts never cancel.
- D13 DERIVED: under any merge sequence the number of occupied hands never rises and packets never split (coalescence arrow).
- E11 EJECTED: sign from counting. U = +G Q1 Q2 / R and U = -G Q1 Q2 / R both pass swap symmetry and superposition exactly; the coalescence arrow is unbiased in separation under S2. The sign is S5.
- E12 EJECTED: sign from the floor F >= 1; it bounds Q below, not the sign of U.

## G5. Count units
- D14 DERIVED: [G] = E L Q^-2 from U = G Q1 Q2 / R. The electric dipole constant (moment Q L) has the same units, so G / K_e is a pure number the counting does not fix. The magnetic K1 (moment Q L^2) gives G / K1 = L^2.
- D15 DERIVED given D8 and S4: the floor makes every source an integer count, so contact values are integer multiples of G/R.
- E13 EJECTED: G from counts. The primitive carries only Q; E and L enter only through S4.

## Pre-seal scorecard
- Held: P1, P2, P3, P4, P5, P7, P8, P9, P10, P12.
- Partial miss P6: chains and entropy died as predicted, but crowding capture (D9) earns a 1/R tail under S1, S2, S6.
- Partial miss P11: G vs K1 differs by L^2 as predicted, but G has the same units as the electric dipole constant (unpredicted).
- Unpredicted positive: D5 universality of fall from the Q-blind merge.

## Previously unsealed derivations
- D3 and D4: uniqueness of the additive conserved reading under the emptying merge, giving a universal inertial/gravitational ratio given S7.
- D5: universality of fall from the Q-blind merge, given S2.
- D10, D13: absorbing state-space boundary and coalescence arrow of the emptying merge.
- None of these yields 1/R, the attractive sign, or G.

## Tally
15 DERIVED (D1 to D15), 9 SUPPLIED (S1 to S9), 0 ASSERTED, 13 EJECTED (E1 to E13). 43,961 exact checks, 0 failures. Open items: 0.
