# Sweep Track 3 — Quantum — EGT framework (2026-12-17)

Pre-seal: `/workspace/egt_audit/exhaustive_sweep_2026-12-17/quantum/PRESEAL.md`, sealed 2026-12-17 05:53:17 EST, sha256 c1292b9c8a4df175693bb8330fa8dc99d1775835c199882313563b488adac063 (sealed before any file read or computation).
Script: `sweep_quantum.py` (sympy + Fraction, exact, 17,885 checks, 0 failures, run under 4 s).

**Conservative reading (one line):** two discrete hands with non-negative integer counts (q_A, q_B); occupied means q >= 1 (floor F = 1), 0 = empty; the only moves are the emptying merges E_A(q_A,q_B) = (q_A+q_B, 0) and E_B(q_A,q_B) = (0, q_A+q_B); any sign, phase, inner product, lattice, probability rule or unit transfer is SUPPLIED.

Record note: the sweep order fixes the emptying merge as the reading. Standing canon (t115u) holds the fractional transfer (0 < q < q_A, both hands occupied). Here the one-unit transfer is imported only where labeled SUPPLIED.

## Q1 — Quantization / action floor

- Q1-D1 **[DERIVED]** Both merges conserve Q = q_A + q_B and are idempotent (E_A E_A = E_A, E_B E_B = E_B). Checked on all 1,681 states with 0 <= q_A, q_B <= 40.
- Q1-D2 **[DERIVED]** As linear maps on (q_A, q_B), E_A = [[1,1],[0,0]] and E_B = [[0,0],[1,1]] are projectors with spectrum {0, 1}.
- Q1-D3 **[DERIVED]** Merge-only orbits hold at most 3 states: {(q_A,q_B), (Q,0), (0,Q)}. Observed orbit sizes are {1, 2, 3}. Once a merge has acted, a both-occupied state is never reached again.
- Q1-D4 **[DERIVED]** So the reachable spectrum of the count N_A under merges is {q_A, 0, Q}. That is a two-level, all-or-nothing spectrum with gap Q, not an equally spaced ladder.
- Q1-E1 **[EJECTED]** A Planck-like action unit. **What broke:** at step Q1-D3, the only invariant is the count Q. There is no conjugate pair and no second quantity to multiply against a count, so no action-type product forms.
- Successor Q1-s1 **[DERIVED]** Define a moved-quantity tally per merge (the definition is SUPPLIED, see Q1-S1). Every tally is an integer, and the minimal nonzero tally is 1, which equals the floor.
- Q1-S1 **[SUPPLIED]** The moved-quantity tally definition.
- Successor Q1-s2 **[DERIVED]** The only closed merge loop is (Q,0) -> (0,Q) -> (Q,0), with loop tally 2Q (checked for Q = 1..40). The loop "quantum" is the even integers. The unit is the floor itself, so no new constant appears.
- Successor Q1-s3 **[DERIVED]** With a SUPPLIED one-unit transfer S (q_A -> q_A + 1), N_A has the equally spaced spectrum 0, 1, ..., Q (checked for Q = 1..8).
- Q1-S2 **[SUPPLIED]** The one-unit transfer S (canon fractional transfer, not in this reading).
- Q1-E2 **[EJECTED]** Any dimensioned action constant from Q1-s1, Q1-s2 or Q1-s3. **What broke:** all three return the floor count 1 and carry no second unit.

## Q2 — Non-commutativity and uncertainty

- Q2-D1 **[DERIVED]** E_A E_B = E_A and E_B E_A = E_B (applied right to left). {E_A, E_B} is closed and has 2 elements: a non-commuting band where each product returns its left factor.
- Q2-D2 **[DERIVED]** [E_A, E_B] = E_A - E_B = [[1,1],[-1,-1]]. It has trace 0 and is nilpotent (its square is the zero matrix).
- Q2-D3 **[DERIVED]** Hand swap W = [[0,1],[1,0]] conjugates E_A into E_B. The closure of {E_A, E_B, W} is {I, W, E_A, E_B}, with 4 elements.
- Q2-E1 **[EJECTED]** A canonical relation [x, p] = i·hbar·I. **What broke:** for symbolic n x n matrices (n = 2, 3), the trace of any commutator is 0, so no finite-hand commutator is a nonzero multiple of I. Q2-D2 is that case.
- Q2-E2 **[EJECTED]** A Robertson bound from the primitive. **What broke:** it needs an inner product and self-adjoint observables. E_A is not symmetric, and no inner product is in the reading.
- Successor Q2-s1 **[DERIVED]** Given SUPPLIED S (Q1-S2), the ladder relation is [N_A, S] = S exactly (Q = 1..8), with no i and no hbar. The trace of [S, S^T] is 0, so it truncates and cannot be canonical.
- Successor Q2-s2 **[DERIVED]** The integer roots of unity are only +1 and -1. A clock-shift pair with clock +1 commutes. With clock -1, a SUPPLIED sign, Z X = -X Z holds exactly when the shift length is even (checked n = 2..6). That gives an order-2, Pauli-type anticommuting pair. A third Pauli element needs i (SUPPLIED), and a continuous hbar never appears.
- Q2-S1 **[SUPPLIED]** The sign -1 for the clock (two-beat polarity, read as a sign).
- Successor Q2-s3 **[DERIVED]** The deterministic state (Q,0) has zero count spread, and both merge outcomes are fixed. So the joint spread is 0 and no positive lower bound exists. This kills the uncertainty bound.
- Successor Q2-s4 **[SUPPLIED]** Adding a real inner product and symmetric operators would allow a Robertson inequality. Its right side would come entirely from the supply, so Q2-E2 stands.

## Q3 — Superposition and interference

- Q3-D1 **[DERIVED]** The number of merge paths of length k from any state sums to 2^k. Every reachable final state has a positive count, so no cancellation is possible (states 0..5 squared, k = 1..10).
- Q3-E1 **[EJECTED]** Destructive interference from the primitive. **What broke:** at step Q3-D1, a sum of non-negative integers is 0 only if every term is 0.
- Successor Q3-s1 **[DERIVED]** With a SUPPLIED sign (-1)^moves (two-beat polarity), adjacent path lengths partly cancel in 70 tested cases. The signed series into (Q,0) is -1, 1, -3, 5, -11, 21, -43, 85. Every partial sum is odd, so it is never exactly 0 (the parity kill).
- Q3-S1 **[SUPPLIED]** The path sign (-1)^moves.
- Successor Q3-s2 **[DERIVED]** With a SUPPLIED quarter-turn phase i^moves, the amplitudes into (Q,0) are i, -2+i, -2-3i, 6-3i, 6+13i. None is 0, so there is no node.
- Q3-S2 **[SUPPLIED]** The phase i^moves.
- Successor Q3-s3 **[DERIVED]** The hand swap generates S_2, and its sign character is the only nontrivial one-dimensional representation. If amplitudes are weighted by that sign (weighting SUPPLIED), the antisymmetric part f(q_A,q_B) - f(q_B,q_A) vanishes whenever q_A = q_B, which is an exclusion-type zero (checked 0..40). This is the one exact cancellation, and it rests on a SUPPLIED weighting.
- Q3-S3 **[SUPPLIED]** Weighting amplitudes by the swap sign character.

## Q4 — Born rule

- Q4-D1 **[DERIVED]** Counting units gives the linear measure q_A/(q_A + q_B) (checked 0..20 squared).
- Q4-D2 **[DERIVED]** Unit additivity plus swap symmetry force the linear measure. The squared measure fails additivity: mu(2,1) = 4/5, not 2/3.
- Q4-E1 **[EJECTED]** The Born rule from merge-tree counting. **What broke:** at step Q4-D2, additivity over units is linear in counts.
- Successor Q4-s1 **[DERIVED]** Ordered unit pairs conditioned on landing in the same hand give exactly q_A^2/(q_A^2 + q_B^2) (checked 0..20 squared). The squared form appears.
- Q4-S1 **[SUPPLIED]** The pair-sampling plus same-hand conditioning rule.
- Successor Q4-s2 **[EJECTED]** Defining amplitude = sqrt(count). **What broke:** |amplitude|^2 = count only restates the linear measure, which is circular.
- Successor Q4-s3 **[EJECTED]** A Gleason-type forcing with two hands. **What broke:** dimension 2 admits non-quadratic frame functions. f(u) = u_x^4/(u_x^4 + u_y^4) satisfies f(u) + f(u_perp) = 1 exactly, yet at (3/5, 4/5) it gives 81/337, not the squared value 9/25. A third hand plus an inner product would both be SUPPLIED.

## Q5 — Entanglement and CHSH

- Q5-D1 **[DERIVED]** All 16 deterministic ±1 assignments give |S| = 2. Mixtures over hidden shared merge states are convex, so |S| <= 2. A sampled check over 2,000 hidden-count mixtures (Q <= 4) gave a maximum of 66/37.
- Q5-D2 **[DERIVED]** A shared-hand lock, where both outcomes are functions of one shared hand, also gives |S| <= 2.
- Q5-E1 **[EJECTED]** S > 2 from the primitive. **What broke:** at step Q5-D1, every model built from shared counts is a local hidden-count model.
- Successor Q5-s1 **[DERIVED]** With a SUPPLIED real two-dimensional inner product and correlation -(a·b), S = -2·sqrt(2), so S^2 = 8 exactly. The excess over 2 comes entirely from the supply.
- Q5-S1 **[SUPPLIED]** The real inner product and correlation rule.
- Successor Q5-s2 **[EJECTED]** A setting-dependent (PR-type) correlation reaches S = 4. **What broke:** it signals, so it is non-local and is not in the primitive.
- Successor Q5-s3 **[DERIVED]** Reading an empty hand as no record (reading SUPPLIED) and post-selecting on both hands recorded, a local model with only 2 hidden values reaches post-selected S = 4. An exhaustive search over 2 and 3 hidden values gives a maximum of 4.
- Q5-S2 **[SUPPLIED]** Reading an empty hand as no record.
- Q5-E2 **[EJECTED]** Q5-s3 as evidence of a quantum correlation. **What broke:** it is a detection-type post-selection artifact of a local model.

## Overall

- QX-E1 **[EJECTED]** Quantum mechanics from the bare two-hand emptying-merge primitive. Each of Q1–Q5 breaks at the step named above. Every quantum feature that appears (ladder, Pauli-type anticommutation, interference, squared measure, S^2 = 8) appears only after a SUPPLIED structure.
- QX-D1 **[DERIVED]** These earned structural results were not sealed before in the EGT framework: the merge band (Q2-D1), the nilpotent commutator (Q2-D2), the 3-state merge orbit (Q1-D3), parity non-cancellation (Q3-s1), the swap-sign exclusion zero (Q3-s3), and the empty-hand post-selection artifact S = 4 (Q5-s3). None of them is a quantum derivation.

## Pre-seal scoring

- P1 **miss (partial)**: integer spectra and the {0,1} projector spectrum held, and the action unit was ejected. But merges alone do not give a step-1 ladder; their spectrum is {q_A, 0, Q}, and the ladder needs SUPPLIED S.
- P2: hit. P3: hit. P4: hit. P6: hit.
- P5: hit (|S| <= 2, S^2 = 8 with supply). Unpredicted: the post-selection artifact S = 4 (Q5-s3).

## Tally

25 DERIVED / 10 SUPPLIED / 0 ASSERTED / 12 EJECTED. 17,885 exact checks, 0 failures. The automated hygiene scan found 0 hits. Nulls: 5 primary, each with at least 3 successors run to an exact earn or kill. 0 open items.
