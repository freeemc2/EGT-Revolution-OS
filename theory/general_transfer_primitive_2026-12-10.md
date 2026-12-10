# General Transfer Primitive — sealed derivation (t109u), 2026-12-10

Supersedes the t108u two-rock draft (never computed, never committed; its pre-seal sits in `../two_rocks_transfer/PRE_SEAL.md` for audit). No prior repo file was read. Pre-seal: `general_transfer/PRE_SEAL.md` (SHA-256 `33aacb5c…`), written before computation.

Verification: `verify_general_transfer.py` → `verify_output.log`. 3,342 exact checks pass, using sympy symbols plus `fractions.Fraction`. No floats are used.

Labels: **DERIVED** = follows from S1–S4 (plus S5/S6 where cited) and is checked by the script. **SUPPLIED** = given by the brief, or a rule added beyond the single move. **ASSERTED** = stated without derivation.

## 0. Primitive
- **S1 (SUPPLIED, t109u):** two hands L, R. Quantities q_L ≥ 0 and q_R ≥ 0. No integer restriction and no count restriction.
- **S2 (SUPPLIED):** one transfer moves a quantity Δ with 0 < Δ ≤ q_origin from the origin hand to the arrival hand. It carries energy E_Δ. Write s = +1 for L→R and s = −1 for R→L.
- **S3 (SUPPLIED):** after the move, (q_L, q_R) → (q_L − sΔ, q_R + sΔ) and (E_L, E_R) → (E_L − sE_Δ, E_R + sE_Δ).
- **S4 (SUPPLIED):** Q = q_L + q_R and E_tot = E_L + E_R are conserved.
- **S5 (SUPPLIED, beyond one move):** composition. A transfer may follow a transfer, and each step must satisfy S2 from the state it starts in.
- **S6 (SUPPLIED, optional):** uniform density. E_Δ = uΔ, and initially E_L = u·q_L and E_R = u·q_R.
- **Note on S4 (DERIVED):** S4 is not independent of S3. ΔQ = −sΔ + sΔ = 0 and ΔE_tot = −sE_Δ + sE_Δ = 0. S3 already implies S4.

## 1. Single-transfer core
- **D1 (DERIVED):** ΔQ = 0 and ΔE_tot = 0 in both directions (sympy).
- **D2 (DERIVED):** Let D = q_R − q_L and D_E = E_R − E_L. Then ΔD = 2sΔ and ΔD_E = 2sE_Δ. The 2 arises because Δ leaves one hand (−Δ) and enters the other (+Δ), and the difference counts both changes. No rock count enters.
- **D3 (DERIVED):** 0 < Δ ≤ q_origin ≤ Q, because the other hand is ≥ 0.
  - −Q ≤ D ≤ Q, because D = Q − 2q_L with 0 ≤ q_L ≤ Q.
  - The total span of D is 2Q.
  - After any legal move, D' stays in [−Q, Q]: for L→R, D' = D + 2Δ ≤ D + 2q_L = Q.
  - Checked on all 64 grid states and all 1,152 (state, direction, Δ) cases: 544 legal and 608 blocked.
  - Every blocked case is blocked only by Δ > q_origin.
- **D4 (DERIVED) — boundary cases:**
  - **Full emptying (Δ = q_origin):** (0,1)→(1,0) by R→L. (1,1)→(0,2) by L→R. (3/2, 8)→(0, 19/2).
  - **Partial transfer:** (3/2, 8)→(1, 17/2) with Δ = 1/2. Both hands stay positive.
  - **Zero-origin hand:** with q_L = 0, 0 < Δ ≤ 0 has no solution, so L→R is blocked. R→L with 0 < Δ ≤ q_R exists. (0,1)→(1,0) closes on its own, and its reverse returns to (0,1).
  - **Q = 0:** there is no legal move in either direction.
- **D5 (DERIVED) — recovery from (before, after):** sΔ = q_R' − q_R = q_L − q_L', and sE_Δ = E_R' − E_R = E_L − E_L'. Because Δ > 0, the sign gives the direction. Δ, the direction, and E_Δ are each recovered uniquely.
- **D6 (DERIVED) — the after-state alone does not recover the move:**
  - **(a) After-state (0, Q), Q > 0:**
    - It is consistent with "no move happened" (S1 allows any starting state).
    - It is also consistent with L→R emptying from (x, Q − x) for every 0 < x ≤ Q. Checked for x = 1/4, 1/2, 1 with Q = 1.
    - It cannot come from R→L, because q_L' = q_L + Δ > 0.
    - So if a move happened, its direction is fixed (L→R), but Δ is not. Whether a move happened at all cannot be read from the state.
  - **(b) Partial after-state (q_L' > 0, q_R' > 0):**
    - It has predecessors in both directions: L→R by any Δ ∈ (0, q_R'] and R→L by any Δ ∈ (0, q_L']. Both intervals are non-empty.
    - Instance: (1, 17/2) is reached from (3/2, 8) by L→R with Δ = 1/2, from (1/2, 9) by R→L with Δ = 1/2, and from (2, 15/2) by L→R with Δ = 1.
    - Neither the origin hand nor Δ is recoverable.
  - **(c) Energy history is hidden:** (E_L, E_R, E_Δ) = (3, 5, 3) and (2, 6, 2) give the same after-energies (0, 8).
  - **Comment:** the empty hand works as a record of origin only in case (a), and only given that a move happened.

## 2. Branch 1 — composition and cancellation (rests on S5)
- **D7 (DERIVED):** for any k steps, q_L = q_L⁰ − Σs_iΔ_i and E_L = E_L⁰ − Σs_iE_i (the same holds for R). The net state depends only on the signed sums. This is symbolic for all sign patterns with k = 1…5 (62 patterns).
  - Path independence holds among legal paths. Legality is checked step by step: 0 ≤ q_L ≤ Q at every intermediate state.
- **D8 (DERIVED) — cancellation:** (s, Δ, E_Δ) followed by (−s, Δ, E_Δ) restores both the quantities and the energies identically.
  - The reverse move is always legal: after L→R, q_R' = q_R + Δ ≥ Δ. This is checked on all 544 legal cases.
  - The transfer is invertible.
- **D9 (DERIVED) — reachability in at most one move:** take any (q_L, q_R) and target (q_L', q_R') with the same Q.
  - Use Δ = |q_R' − q_R| and s = sign(q_R' − q_R).
  - The move is legal because Δ = q_L − q_L' ≤ q_L when s = +1, and symmetrically when s = −1.
  - Checked against every same-Q target in the grid.
- **D10 (DERIVED) — no parity constraint:**
  - A closed loop of length 1 is impossible, because Δ > 0 changes D.
  - For every k ≥ 2 and every Q > 0 there is a closed loop: k − 1 steps of q_src/k out of a non-empty hand, then one return of (k − 1)·q_src/k.
  - Checked for k = 2…12 from (0,1), (1,1), (3/2, 8), and (1,0).
  - Stated instance: (3/2, 8) → (1, 17/2) → (1/4, 37/4) → (3/2, 8), using +1/2, +3/4, −5/4. ΔQ = 0 at every step. With energies +2, +1/3, −7/3, the net energy returns exactly.
  - Odd-length loops exist.

## 3. Branch 2 — how energy couples to quantity
- **D11 (DERIVED):** S1–S4 contain no relation between E_Δ and Δ. E_Δ is a free parameter of the move. Only E_tot is constrained.
  - The bound 0 ≤ E_Δ ≤ E_origin is **not derived**. It needs energy to be non-negative, which the primitive does not state. That bound would be SUPPLIED if adopted.
  - Similarly, whether a hand's energy can be split unevenly across its quantity is not addressed by the primitive. It is left free, not asserted.
- **D12 (DERIVED, conditional on S6):** E_L = u·q_L and E_R = u·q_R are preserved by every move, and D_E = u·D.
  - The ratio form E/q = u is undefined at q = 0. The product form E = u·q is the form that holds.
- **D13 (DERIVED, under S5 and D11) — equal-quantity swap:** L→R (Δ, E_1), then R→L (Δ, E_2).
  - Δq = 0 for both hands, ΔE_L = E_2 − E_1, ΔE_R = E_1 − E_2, and ΔE_tot = 0.
  - Instance: (1,1), (3,5) → (1,1), (6,2), with Δ = 1/2, E_1 = 1, E_2 = 4.
  - If S6 holds, then E_1 = E_2 = uΔ and the shift is zero.

## 4. Branch 3 — symmetries
- **D14 (DERIVED):** hand swap L↔R together with s → −s maps every move to a legal move.
  - Δ is unchanged, s flips, so the signed change sΔ → −sΔ. Also D → −D and D_E → −D_E.
- **D15 (DERIVED):** reversal (before ↔ after, s → −s) maps every legal move to a legal move (D8).
- **D16 (DERIVED):** scaling (q_L, q_R, Δ) → (g·q_L, g·q_R, g·Δ) for g > 0, with energies scaled independently by h > 0, preserves S1–S4 and D1–D3.
  - Checked symbolically, and on (0,1), (1,1), (3/2, 8) with g = 1/3, 2, 7/5.
  - The laws do not depend on the specific numbers or units.

## 5. What did not come out (reported as plainly as the hits)
- No preferred unit, no discrete step, no count, and no parity rule follow from the primitive. These are DERIVED absences, D10 and D16.
- The single move is a pure linear shift on (q, E), bounded by non-negativity. The only invariants are Q and E_tot.
- The only distinguished states are the boundaries q_L = 0, q_R = 0 (direction blocked) and Q = 0 (no move).

## Label tally
- **SUPPLIED: 6** (S1–S6). S5 is composition and S6 is optional uniform density. Energy non-negativity would be a 7th and was not adopted.
- **DERIVED: 16** (D1–D16), plus the note that S3 implies S4.
- **ASSERTED: 0.**

## Open branches
- None. Every branch was run to completion before sealing. Nothing pushed.
