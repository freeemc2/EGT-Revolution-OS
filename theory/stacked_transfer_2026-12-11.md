# Stacked non-resetting transfer — t111u (2026-12-11)

Pre-seal: `PRE_SEAL.md` sealed 2026-12-11 06:31:48 EST, SHA-256 `55de5b1b1ea8c0a1c2007871a748462d634e6e9f5a367c85d44a7c999fba3598` (before any computation).
Verification: `stacked_transfer.py` (SHA-256 `bb58ce25f240fec1fcbdb39922a275e7d30970ed83c8309e9253061fff67b703`), log `run.log` (SHA-256 `82e0630523e0cecba401b3dfa2348d3dbd5c975cea1074b2eb14fde455d40db2`).
Exact arithmetic only (sympy 1.14.0 symbolic + `fractions.Fraction`); 0 floats. **3,766,887 checks, 0 failures, 0 open items.**

Labels: **SUPPLIED** = given by the brief or an added step rule; **DERIVED** = follows from SUPPLIED items by exact algebra and is checked in the log; **ASSERTED** = claimed without derivation (none in this file).

## Supplied
- **S1** Two hands L, R hold non-negative quantities q_L, q_R (any values, including 0).
- **S2** One transfer moves 0 < Δ ≤ q_origin from the origin hand to the other: (q_L, q_R) → (q_L − Δ, q_R + Δ) for L→R.
- **S3** The transfer carries energy E_Δ with it: (E_L, E_R) → (E_L − E_Δ, E_R + E_Δ). The primitive puts no bound or sign on E_Δ and no tie between E_Δ and Δ.
- **S4** (t111u) Non-resetting stacking: transfer k+1 starts from the state transfer k left; k = 1, 2, 3, … without stopping.
- **S5** (added step rule, Regime 2) Fixed fraction: Δ_k = f · q_origin(k−1), 0 < f ≤ 1. Dimensionless, needs no outside scale.
- **S6** (added step rule, Regime 3) Fixed step: Δ_k = Δ constant, 0 < Δ ≤ Q.
- **S7** (added energy rule, Regime 4) Well-mixed hand: E_Δ = (Δ / q_origin) · E_origin.

S5–S7 are not in the primitive. Everything that depends on them is derived *given* them, not from the transfer alone.

## Regime 1 — unrestricted stacking (S1–S4 only)
Write s_j = +1 for L→R, −1 for R→L; X(k) = Σ_{j≤k} s_j Δ_j; W(k) = Σ_{j≤k} Δ_j; Σ_E(k) = Σ_{j≤k} s_j E_j.
- **D1** q_L(k) = q_L(0) − X(k), q_R(k) = q_R(0) + X(k); E_L(k) = E_L(0) − Σ_E(k), E_R(k) = E_R(0) + Σ_E(k). (Induction on S2/S3.)
- **D2** Q = q_L + q_R and E_tot = E_L + E_R are the same after every transfer of any stack depth.
- **D3** The stack is legal iff −q_R(0) ≤ X(j) ≤ q_L(0) at every j ≤ k (that is, 0 ≤ q_L(j) ≤ Q). The rule is checked exactly at every step of 67,868 legal stacks (depth 1–4, 6 starts incl. (0,1), (1,1), (3/2,8), (7,0), (0,0)), plus random stacks of depth 50.
- **D4** D(k) = q_R(k) − q_L(k) = D(0) + 2X(k), with −Q ≤ D(k) ≤ Q. The 2 is one hand losing what the other gains.
- **D5** Gross moved W(k) ≥ |X(k)|. Equality holds iff every s_j has the same sign. If the stack reverses direction even once, then W(k) − |X(k)| > 0. W(k) and k grow by Δ_j > 0 and 1 per transfer, without bound, while X(k) stays inside [−q_R(0), q_L(0)].
- **D6** Empty-hand blocking: if q_L(k) = 0 (X = q_L(0)), every L→R is illegal. If Q > 0, R→L stays legal, so the only next move reverses direction. The same holds mirrored for q_R(k) = 0. This occurred 5,808 times in the exhaustive run, with 0 exceptions. If Q = 0, every move is blocked.
- **D7** The state depends only on (X, Σ_E). Every legal reordering of the same transfers ends in the same state (400 random 6-transfer sets, all 720 orders each). (k, W) carries what the state does not: a stack of n out-and-back pairs returns exactly to the start state with k = 2n and W = 2nΔ (checked to k = 100).
- **D8** Nulls: from S1–S4 no step size, no unit, no fixed count and no bound on k arise. Q and E_tot are the only invariants. Stacking by itself gives no settling state, because any legal state is one transfer away from any other state with the same Q.

## Regime 2 — fixed fraction (S5)
- **D9** One-way L→R. f = 1 gives (0, Q) in 1 transfer, then blocks (D6). For 0 < f < 1: q_L(k) = (1−f)^k q_L(0), q_R(k) = Q − (1−f)^k q_L(0), W(k) = q_L(0)[1 − (1−f)^k]. If q_L(0) > 0, then q_L(k) > 0 for every finite k, so the empty-hand state is never reached. It is only approached. (Symbolic, plus exact to k = 50.)
- **D10** Alternating L→R, R→L, … starting from a non-empty hand. By hand-swap symmetry, start R→L when q_L(0) = 0. With A = Q/(2−f), for all k ≥ 0:
  q_L(k) = A_k + (1−f)^k (q_L(0) − A), where A_k = A for even k (after R→L) and (1−f)A for odd k (after L→R).
  Two-step recurrence: q_L(2m+2) = fQ + (1−f)² q_L(2m). The alternation never blocks.
- **D11** Period-2 settling state: ((1−f)Q/(2−f), Q/(2−f)) after L→R ↔ (Q/(2−f), (1−f)Q/(2−f)) after R→L. Started exactly on it, the stack stays on it exactly (checked to k = 50).
- **D12** Contraction (1−f)² per two transfers. Two different starting splits differ at step k by exactly (1−f)^k × (initial difference) (checked to k = 50), so the settling state does not depend on the start.
- **D13** On the settling state, Δ* = fQ/(2−f) and |D*| = fQ/(2−f). Special cases: f = 1/2 gives (Q/3, 2Q/3) ↔ (2Q/3, Q/3) with Δ* = Q/3. f → 0⁺ gives (Q/2, Q/2). f = 1 gives (0, Q) ↔ (Q, 0), which holds exactly from step 1 for any split with a non-empty starting hand.
- **D14** Null: the settling state is set by f, which is supplied. No particular value of f is selected by the transfer.

## Regime 3 — fixed step (S6)
- **D15** One-way L→R ends after m = ⌊q_L(0)/Δ⌋ legal transfers, leaving remainder r = q_L(0) − mΔ, with 0 ≤ r < Δ. Then it blocks.
- **D16** Alternating with Δ ≤ q_L(0) is exactly period 2: (q_L(0), q_R(0)) ↔ (q_L(0) − Δ, q_R(0) + Δ), with no drift (checked to k = 50).
- **D17** Any-direction stacks reach exactly the finite set {q_L(0) + jΔ : −⌊q_L(0)/Δ⌋ ≤ j ≤ ⌊q_R(0)/Δ⌋}, which has ⌊q_L(0)/Δ⌋ + ⌊q_R(0)/Δ⌋ + 1 members. Checked by exhaustive closure. Every reached value is an integer number of steps from the start, so there is no remainder drift. The count depends on the supplied Δ.

## Regime 4 — carried energy under stacking
- **D18** Uncoupled (S3 only). Out with E_1, back with E_2, using the same Δ: Δq = 0, ΔE_L = E_2 − E_1, ΔE_tot = 0. Two transfers move any energy between hands with zero net quantity shift.
- **D19** Well-mixed (S7), with u = E/q. L→R of Δ gives u_L' = u_L (the origin hand's density is unchanged) and u_R' = (q_R u_R + Δ u_L)/(q_R + Δ). So with g = u_R − u_L: g' = [q_R/(q_R+Δ)] g. R→L gives g' = [q_L/(q_L+Δ)] g. Exact identities: u_L = E_tot/Q − (q_R/Q) g and u_R = E_tot/Q + (q_L/Q) g.
- **D20** Under any well-mixed stack where both hands stay non-empty, |g| strictly decreases at every transfer, or stays 0 once it is 0 (300 random depth-50 stacks). Quantities can always be put back (D7), but a density difference cannot be restored by well-mixed transfers. This is a one-way record in the energy.
- **D21** Alternating fixed fraction (S5 + S7): on the settling state each transfer multiplies g by exactly (1−f), so g(k) = (1−f)^k g(0) and the factor is (1−f)² per two transfers (symbolic + exact to k = 50). From any start the per-step factor is exact (D19). By D12 the quantities converge to the settling state, so the per-step factors converge to (1−f) < 1, the product of factors goes to 0, and g → 0. So so both densities go to u* = E_tot/Q while quantities settle per D11.
- **D22** One-way well-mixed: the factors telescope to g(k) = g(0) q_R(0)/q_R(k), so |g(k)| > |g(0)| q_R(0)/Q > 0 for g(0) ≠ 0. One-way stacking never equalizes density. Alternation does.
- **D23** Alternating fixed step well-mixed: g is multiplied by exactly q_R(0)(q_L(0)−Δ)/((q_R(0)+Δ)q_L(0)) per two transfers (checked to 25 pairs).
- **D24** f = 1 (full emptying): the emptied hand has q = 0 and its density is undefined. All energy moves each transfer, (0, E_tot) ↔ (E_tot, 0), with no mixing (checked to k = 50).

## Tally
**SUPPLIED 7** (S1–S7) · **DERIVED 24** (D1–D24) · **ASSERTED 0**. Open items: **0**. Nothing pushed.

## Record conflicts / carried notes
- The parent brief quoted "memory decays as (1−f)^k". D12 confirms this is exact per transfer, i.e. (1−f)² per two transfers. No conflict.
- D21 off the settling state: the per-step factor is state-dependent (D19, exact) and converges to (1−f). Exactly (1−f) holds only on the settling state.
