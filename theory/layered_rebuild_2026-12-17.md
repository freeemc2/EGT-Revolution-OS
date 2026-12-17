# Layered upward rebuild: mechanism on the six-postulate floor (t133u, 2026-12-17)

Seal: predictions sealed in PRESEAL.md (2026-12-17 06:14:39 EST, sha256 23df2c88c9925284a3ceaf7339e2f52598465352b901ebc3a3274345ed30c0d1) before any repo file was read or any code was run. Check script: layered_rebuild_check.py (sympy + Fraction only, no floats), run.log: 875,602 exact checks, 0 failures, about 13 s.

Layering rule (t133u): the mechanism is the two primitives; the six postulates are the given floor (SUPPLIED (BASE POSTULATE)), not derived and not ejected. Labels: DERIVED, SUPPLIED (BASE POSTULATE), SUPPLIED (EXTRA) for any rule beyond the six, EJECTED. No ASSERTED.

Conservative reading (one line): the six postulates are taken exactly as written in the only numbered list labeled as six postulates in the repo, each read at its narrowest literal content; P5 is applied to structure (P1 to P3, P6 topology) and not to P4 magnitudes, because the literal reading of P5 on P4 fails (E17).

## 0. Mechanism
- M1 SUPPLIED (mechanism): two hands with non-negative integer counts (q_A, q_B); floor F(q) = 1 for q >= 1, 0 = empty.
- M2 SUPPLIED (mechanism): emptying merges E_A(q_A, q_B) = (q_A + q_B, 0), E_B(q_A, q_B) = (0, q_A + q_B).

## 1. The six base postulates (source and choice)
Source: code/two_rocks_silicon.py lines 6 to 12 (header line 3: "full architecture from 6 postulates"); the same six are cited as "our 6 postulates" at code/two_rocks_three_postulates.py line 15.
- B1 SUPPLIED (BASE POSTULATE), line 7: two states |0>, |1>.
- B2 SUPPLIED (BASE POSTULATE), line 8: one transfer, the rotation R(θ) = [[cos θ, −sin θ], [sin θ, cos θ]].
- B3 SUPPLIED (BASE POSTULATE), line 9: invariant |a_0|^2 + |a_1|^2 = 1 (complex amplitudes a_0, a_1).
- B4 SUPPLIED (BASE POSTULATE), line 10: coupling C(r) = (1 + 2r)·exp(−r/3)·exp(i·w·r), with phase rate w = one eighth of a full turn per unit r as written (no prefactor in the postulate as written).
- B5 SUPPLIED (BASE POSTULATE), line 11: scale invariance, same structure every level.
- B6 SUPPLIED (BASE POSTULATE), line 12: connectivity, the (1 + 2N) binary tree. Narrowest reading: a full binary tree; 1 + 2N is the node count of a full binary tree with N internal nodes.

Other lists found and not used:
- README.md line 14 says six postulates are stated in theory/egt-core-reduction.md. That file lists none: line 6 "No postulates" and line 203 "requires no postulates"; it names four building blocks (identity, combination, conservation, transformation, lines 13 to 16).
- theory/six-constants-origin.md lines 23 to 53 list six chosen constants of C(r) (prefactor, linear coefficient, decay, phase, functional shape, amplification). These are constants, not postulates; four of them are already inside B4 as written, and the prefactor and amplification number are not in P1 to P6, so they are not added.
- Choice (one line): P1 to P6 of code/two_rocks_silicon.py is the only explicit numbered list of six postulates, so it is the base layer.
- Record conflict: canon memory holds the spherical phase rate (a quarter turn per unit r), while B4 as written carries the flat rate. B4 is used as written; every phase-dependent result is also checked at the doubled rate (section L of the script): all offsets halve, nothing else moves.

## 2. Bridges between mechanism and floor
- D1 DERIVED: every merge history of N occupied hands is a full binary tree with N − 1 internal nodes and 1 + 2(N − 1) nodes; with m merges the record tree has 1 + 2m nodes. Exhaustive over all ordered merge sequences, N = 2..6, two count profiles each; Q conserved at every move (823,210 checks). So the mechanism's own record realizes B6.
- D2 DERIVED: in a merge tree the counts summed across each level equal Q (constant flux through every level, balanced trees to 2^10 leaves). The tree's Gauss-type law is the mechanism's conservation of Q.
- D3 DERIVED: the linear factor 1 + 2r of B4 equals the node count of a merge record with r merges (D1). The identification of the B4 argument r with the merge count is SUPPLIED (EXTRA) X1.
- D4 DERIVED: leaves are more than half of any full binary tree: (m + 1)/(1 + 2m) > 1/2, m = 0..2000 (boundary carries the majority of nodes).
- D5 DERIVED: the merge cannot be a B2 transfer. Its linear lift K = [[1, 1], [0, 0]] has det 0, K² = K, K not self-adjoint, and |K a|^2 = |a_0 + a_1|^2, which breaks B3 on 1,784 of 1,864 exact Gaussian-rational unit states. Lift plus renormalization sends every state to |0> (a deterministic reset). The merge lives on the count layer; B1 to B3 live on the amplitude layer.
- D6 DERIVED: the only bridge that satisfies B3 for every count state and agrees with the mechanism's unique additive conserved reading (k·q + g0, sweep_gravity) is |a_A|^2 = q_A/Q, so amplitude = sqrt(q_A/Q) times a phase (all q_A, q_B < 40). Amplitude proportional to count fails (q_A^2/(q_A^2 + q_B^2) ≠ q_A/Q whenever q_A ≠ q_B, both occupied). After any merge the bridge gives certainty. The demand that |a|^2 be an additive count reading is SUPPLIED (EXTRA) X2.
- E1 EJECTED: the base layer and the mechanism fused into one operation. Broke at D5: the merge is singular, B2 is invertible.
  - Successor 1 DERIVED: merge as record/reset on the amplitude layer (D5). Successor 2 DERIVED: count-to-amplitude bridge (D6, with X2). Successor 3 EJECTED: merge as orthogonal projector (K not self-adjoint).

Readings of how B4 enters the dynamics (needed below; the six postulates do not fix it, so the choice is SUPPLIED (EXTRA) X3):
- (Ra) B4 as the off-diagonal entry of a coupling generator H = [[0, C], [C*, 0]].
- (Rb) B4 magnitude as the B2 rotation angle (phase unused).
- (Rc) B4 phase as a relative phase gate diag(1, exp(i·w·r)) alongside B2.

## 3. Domain 1: Gravity
Bare t132u: 1/R EJECTED at step 0 (no separation variable, sweep_gravity line 34); metric EJECTED (diameter 1, line 45); horizon EJECTED (line 47).
- D7 DERIVED: B6 gives a metric (hop distance). It is 0-hyperbolic: the four-point condition holds with constant 0 on all 31,465 quadruples of the depth-4 binary tree; a 3 x 3 grid fails it. NEW versus bare (metric was EJECTED).
- D8 DERIVED: level size doubles per level (ratio 2, all levels to 63): exponential growth, the negative-curvature class. NEW versus bare.
- D9 DERIVED: on the B6 tree with unit edges and leaves at depth D grounded, unit quantity into the root gives potential V(k) = 2^−k − 2^−D (Kirchhoff at every level, D = 1..10), flux 1 through every level; infinite tree V(k) = 2^−k; radial harmonic roots of 2x^2 − 3x + 1 are 1 and 1/2.
- E2 EJECTED: 1/R from mechanism plus floor. Broke at the step after D9: the tree fixes exponential decay in depth k, not a power of a length; a length needs an embedding R_k = s^k that the six postulates do not give.
  - Successor 1 DERIVED (conditional): s = 2 gives V·R = 1 exactly (1/R), k = 0..200. The rule s = 2 (linear size doubles per level) is SUPPLIED (EXTRA) X4. Dimensionally consistent: [V] = E·Q^−1 with one length per level.
  - Successor 2 EJECTED: area-faithful s = √2 gives R^−2. Successor 3 EJECTED: volume-faithful s = cube root of 2 gives R^−3 (the faithful 3D reading kills 1/R). Successor 4 EJECTED: |C(r)| itself is not a power law (r^p |C| not constant, p = 1, 2, 3).
- D10 DERIVED: |C(r)|^2 >= 0 for all r (non-cancelling magnitude); Re C changes sign at r ≡ 2 (mod 4) with the pattern checked for r = 0..39.
- E3 EJECTED: universal attraction from B4. Broke at D10: Re C alternates sign in bands of 4 units. Successors: Re C (killed, alternates), Im C (killed, reversal-odd, D13), |C|^2 (earns sign-definiteness, but which sign is attraction stays SUPPLIED (EXTRA) X5).
- E4 EJECTED: m_i = m_g exactly. Unchanged from bare: needs a unit choice. Successors: B3 norm as mass (killed: quadratic, not additive in merges), Q as mass (earns ratio, not equality), node count 1 + 2m (killed: not conserved under merges). Unit choice SUPPLIED (EXTRA) X6.
- E5 EJECTED: Einstein-type curvature law or horizon. Broke after D7/D8: the tree's coarse curvature has no source equation, and the merge record has no trapped region (E_B empties any core). Successors: leaf majority as boundary (D4 earns a count, not a horizon), root as absorber (killed: the root is the merge product, not a trap), uniform weight dilution (D21, not a horizon).
- E6 EJECTED: G from the floor. B4 is dimensionless (C(0) = 1); no postulate carries an energy or length unit. G stays SUPPLIED (EXTRA) X7. Successors: C(0) = 1 as a unit (dimensionless, killed); peak |C|^2 at r = 5/2 (pure number, killed); the s = 2 embedding X4 (gives the 1/R shape, no magnitude, killed). [G] = E·L·Q^−2 versus [K1] = E·Q^−2·L^−1 as in sweep_gravity.

## 4. Domain 2: EM
Bare t132u: signed charge EJECTED (no swap-odd conserved invariant, sweep_em line 20); handedness SUPPLIED (line 44); K1 EJECTED (line 45); waves EJECTED (lines 60, 62).
- D11 DERIVED: B2 is reversal-odd. R(θ)^−1 = R(−θ) = R(θ)^T; its generator J is odd under the hand swap X (XJX = −J); iJ is the y-type Pauli matrix. NEW versus bare (the oriented binder had to supply the oriented lock).
- D12 DERIVED: a conserved signed charge. R(θ) commutes with the y-type Pauli matrix, which is odd under the hand swap; its expectation 2·Im(conj(a_0)·a_1) is conserved under every B2 rotation on 600 exact unit states x 7 Pythagorean rotations, and is 0 for every real-amplitude state, so it needs the complex amplitudes of B3. The z-type reading (|a_0|^2 − |a_1|^2) is not conserved. NEW versus bare.
- D13 DERIVED: any linear generator that keeps B3 for all states is Hermitian (solved symbolically), so in reading (Ra) the reversed transfer carries C* and the hand swap conjugates the coupling; H = Re C·(x-type) − Im C·(y-type). Im C is the reversal-odd (magnetic-type) part. NEW versus bare.
- E7 EJECTED: a charge conserved under all B4 couplings. Broke at D13: in reading (Ra), H(r) contains both x- and y-type parts, so the y-type charge is conserved only at r ≡ 2 (mod 4). Successors: reading (Rb) earns (B4 only scales the B2 angle, D12 holds); reading (Rc) killed (a phase gate rotates the x/y pair); search over all r for one conserved non-scalar observable killed (x and y types both appear, only the identity commutes with all).
- E8 EJECTED: K1 magnitude. Broke at: B4 has no energy unit. Successors: C(0) = 1 (dimensionless, killed); peak value |C|^2 at r = 5/2 (a pure number, killed); node counts 1 + 2m (pure counts, killed). K1 stays SUPPLIED (EXTRA) X8.
- E9 EJECTED: the loop-loop R^−3 form on the floor alone. Broke at: the B6 tree has no Euclidean directions, so no unit vector n appears. Successors: the tree potential (exponential, E2), Z^3 embedding (earns R^−3 exactly as in oriented_binder, but Z^3 is SUPPLIED (EXTRA) X9), s = 2 tree embedding (gives 1/R monopole, no angle).
- E10 EJECTED: handedness from B2. The family is closed under θ to −θ. Successors: det R = 1 (earns: orientation-preserving, no reflection); the written sign of the B4 phase (earns a rotation sense in the complex plane as SUPPLIED (BASE POSTULATE) via B4); mapping that sense to spatial handedness (killed without X9). Move: complex-plane handedness goes from SUPPLIED (EXTRA) to SUPPLIED (BASE POSTULATE); spatial handedness unchanged.
- D14 DERIVED (Faraday/Lenz interaction): the oriented_binder Lenz sign was derived given the oriented lock. On this floor the reversal-odd part of that lock is D11; the 3D weighting u1·u2 still needs X9. A change in one hand registers as an equal and opposite change in the other under any B3-keeping transfer (Δ|a_0|^2 = −Δ|a_1|^2). NEW: the lock's reversal-odd sign is no longer supplied.
- D15 DERIVED: two-way linear waves. A chain of B2/B4 links (a path inside the B6 tree, composed by B5) has characteristic polynomial U_n(x/2) (Chebyshev, n = 1..20). An exact unitary step (Cayley form, n = 8) keeps each packet's norm and the overlap of two packets for 6 steps, and is linear: packets pass through each other instead of merging. NEW versus bare (two-way waves were EJECTED).
- D16 DERIVED: a single two-hand unit oscillates. B4 phase is an exact 8th root of unity (order exactly 8); a Pythagorean B2 rotation (3, 4, 5) never returns in 200 steps (aperiodic). NEW versus bare (no two-hand oscillation).
- E11 EJECTED: radiation falloff. Broke at: same embedding gap as E2. Successors: s = 2 (1/R amplitude, needs X4), s = √2, s = cube root of 2 (wrong powers, killed). Polarization count 2 equals the B1 dimension (DERIVED as a count, not a transverse field).

## 5. Domain 3: Quantum
Bare t132u: destructive interference EJECTED (line 40); Robertson needed a supplied inner product (line 30); Born EJECTED (line 52); action unit EJECTED (line 16).
- D17 DERIVED: destructive interference. C(r*) + C(r* + 4) = 0 exactly at r* = (9e^(−4/3) − 1)/(2(1 − e^(−4/3))) > 0 (equal magnitudes, half-turn phase). Spherical rate: cancellation at offset 2, r* = (5e^(−2/3) − 1)/(2(1 − e^(−2/3))) > 0. NEW versus bare.
- D18 DERIVED: non-commutativity. In reading (Ra), [H(r1), H(r2)] = 2i·m1·m2·sin(phase difference)·(z-type); couplings commute exactly when r1 − r2 ≡ 0 (mod 4) (mod 2 at the spherical rate), all integer pairs to 23. NEW versus bare. Reading (Rb) gives no non-commutativity (B2 rotations commute).
- D19 DERIVED: in one B1 unit (dimension 2), anything commuting with a non-scalar Hermitian observable lies in span{I, O} and these commute. So a conserved signed charge (D12) and non-commuting transfers (D18) cannot coexist in one unit.
  - Successor DERIVED: with two units composed as a tensor product (B5 read as tensor composition, SUPPLIED (EXTRA) X10), the total y-type charge has a 2-dimensional zero sector, and two operators inside it both conserve the charge but do not commute. Coexistence needs X10.
- D20 DERIVED: Robertson bound with the inner product given by B3 (polarization of the B3 norm): Var(x)·Var(z) >= <y>^2 on 1,500 exact unit states; pure states satisfy <x>^2 + <y>^2 + <z>^2 = 1. NEW: the inner product is now SUPPLIED (BASE POSTULATE), not extra.
- E12 EJECTED: canonical [x, p] = i·(action unit)·I. Broke at: finite-dimensional commutators have trace 0 (unchanged). Successors: B4 phase per unit r as an action quantum (dimensionless angle, killed); floor F = 1 (count, killed); node count (count, killed). Action unit stays SUPPLIED (EXTRA) X11.
- E13 EJECTED: Born rule as a derived probability law. Broke at: B3 fixes a normalization, not a probability map. Counterexample in dimension 2: g(u) = u + (u − 1/2)u(1 − u) is monotone on [0, 1], g(u) + g(1 − u) = 1, and g ≠ u. Successors: count bridge D6 (earns quadratic = linear count fraction, given X2); Gleason forcing (needs dimension >= 3, available only through X10, plus non-contextual additivity SUPPLIED (EXTRA) X12); |C|^2 as probability (killed: not normalized over any outcome set).
- D21 DERIVED: CHSH. With X10 and a Born readout (X12), the real-amplitude singlet gives |S| = 2√2 exactly, and S^2 = 4·I − [A, A'] ⊗ [B, B'] with commutator norm at most 2, so |S| <= 2√2. Local models stay at |S| <= 2 (unchanged). NEW only as conditional on X10, X12.
- E14 EJECTED: spin-1/2 sign under a full turn from B2: R(full turn) = I. Successors: the B4 phase is −1 at offset 4 (earns a sign flip, but calling offset 4 a full spatial turn needs X9, killed on the floor alone); two B2 units R ⊗ R at a full turn give I (killed); a global B3 phase (unobservable, killed).

## 6. Domain 4: Universal scale
Bare t132u: scale-fixing EJECTED (homogeneous degree 1, sweep_universal line 12); collapse to one hand leaves no structure; expansion reading SUPPLIED.
- E15 EJECTED: N_U from the floor. B5 forbids a preferred level; B4 does carry scales (decay 3, phase period 8, peak 5/2) but they are small. Successors: integer peak of |C| is r = 3 (beats every r = 0..60 with rational bounds on e: 7e^(−1) > 5e^(−2/3) since 125e < 343), node count 7, leaves 8 (a small-scale selection, earns, not universal); 10^61 is not a tree level (2^202 < 10^61 < 2^203; same for 10^80 between 2^265 and 2^266, killed); merge depth sawtooth (bare, unchanged).
- D22 DERIVED: sustained structure. B2 is invertible, so the amplitude layer has no absorbing state (D16 oscillation); only the count layer collapses (bare). NEW versus bare.
- D23 DERIVED: uniform weight over a level of 2^L nodes is 2^−L under B3 (L = 0..299); a full tree with 2^L leaves has 2^(L+1) − 1 = 1 + 2(N − 1) nodes. Dilution halves per level. NEW as a level law (bare had 1/N per hand).
- E16 EJECTED: expansion/redshift. Level growth ratio 2 (D8) read root-outward grows, read in merge order collapses; the arrow is SUPPLIED (EXTRA) X13. Redshift needs X4 plus a wavelength reading (killed without them); the B4 phase advance per level is constant (no shift).
- E17 EJECTED (record conflict between base postulates): P5 applied literally to P4. |C(sr)/C(r)| varies with r for s = 2, 3, 4, and the level ratio |C(L + 1)/C(L)| is not constant (L = 0..29). Successors: P5 on topology only (earns, used as the conservative reading); P5 as discrete scale factor 2 in r (killed); P4 restricted to one level (earns trivially, carries no cross-level law).

## 7. Diff versus bare t132u
NOW derives (did not in bare): D1, D2 (merge record = B6 tree, flux law = Q conservation), D5, D6 (layer separation, square-root bridge), D7, D8 (tree metric, 0-hyperbolic, exponential growth), D9 (tree potential 2^−k), D11, D12, D13 (reversal-odd transfer, conserved signed charge, Hermitian coupling), D14 (lock sign), D15, D16 (two-way linear waves, oscillation), D17, D18, D20 (interference, non-commutativity, Robertson with base inner product), D21 (Tsirelson 2√2, conditional), D22, D23.
STILL breaks: 1/R (E2, needs X4), attraction sign (E3, X5), m_i = m_g (E4, X6), curvature law and horizon (E5), G (E6, X7), universal charge under all couplings (E7, X3), K1 (E8, X8), R^−3 angular form (E9, X9), spatial handedness (E10, X9), radiation falloff (E11), canonical commutator and action unit (E12, X11), Born as probability (E13, X12), spinor sign (E14), N_U (E15), expansion arrow (E16, X13), and P5 versus P4 literal (E17).

## 8. Tally and hygiene
23 DERIVED / 19 SUPPLIED (6 BASE POSTULATE B1 to B6, 13 EXTRA X1 to X13; mechanism M1, M2 not counted) / 0 ASSERTED / 17 EJECTED. 875,602 exact checks, 0 failures (823,210 of them are the merge-history enumeration). 17 nulls, each with at least 3 successors run to an earn or kill; 0 open items.
Hygiene: counts and ratios only; base-postulate numbers stay inside section 1 or appear as exact rationals. Scan result in hygiene.log.
