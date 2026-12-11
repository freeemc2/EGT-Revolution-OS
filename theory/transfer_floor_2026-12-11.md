# Transfer Floor — t110u sealed floor (2026-12-11)

Supersedes all prior derivations for the floor. Prior files untouched for audit and not read.
Pre-seal: `/workspace/egt_audit/floor_2026-12-11/PRE_SEAL.md` (sealed before computation).
Verification: `verify_floor.py` → `verify_floor_output.log`: 12,444 exact checks (sympy + Fraction, 0 floats), 0 failures, 0 open items.

## Supplied
- **S1 (t110u):** hand L holds q_L ≥ 0, hand R holds q_R ≥ 0, any values (0, 1, 3/2, 8 all allowed).
- **S2 (t110u):** ONE transfer moves Δ from one hand (origin) to the other (arrival). Update L→R: (q_L, q_R) → (q_L − Δ, q_R + Δ); R→L symmetric. A transfer moves something: Δ > 0; it cannot move more than the origin holds: Δ ≤ q_origin.
- **S3 (t110u):** the transferred quantity carries its completed count/energy E_Δ (and count c_Δ) with it.
- **S4 (t110u):** the empty hand is the record of origin, not absence. Formalized as a flag rec_h: rec = true iff hand h reached q = 0 by being the origin of a full transfer (Δ = q_origin).
- **S5 (brief, beyond t110u):** Reading B — the transfer event itself adds +1 completed count at the arrival hand.
- **S6 (brief, beyond t110u):** uniform density E_Δ = u·Δ (optional, tested separately).
- **S7 (brief, beyond t110u):** c_Δ ≥ 0 and composition of more than one transfer (Branch 1).

## Single-transfer floor — DERIVED
- **D1 Q conserved.** Q = q_L + q_R; (q_L − Δ) + (q_R + Δ) = Q. ΔQ = 0 comes from the update rule itself, not an extra axiom.
- **D2 Difference shift.** D = q_R − q_L; ΔD = (+Δ) − (−Δ) = +2Δ (L→R), −2Δ (R→L). The 2 is one side subtracting and the other adding; no count of objects enters.
- **D3 Bounds.** D = Q − 2q_L with 0 ≤ q_L ≤ Q ⇒ −Q ≤ D ≤ Q, span 2Q.
- **D4 Legality.** Move legal iff 0 < Δ ≤ q_origin. Grid: 882 legal, 1,176 blocked, every block exactly Δ > q_origin.
- **D5 Boundary cases.** (0,1): L→R blocked, R→L gives (1,0) with R flagged origin. (1,1) → (0,2), L flagged. (3/2,8) full → (0,19/2), L flagged. (3/2,8) partial Δ = 1/2 → (1,17/2), no flag. Q = 0: every move blocked.

## Carried count/energy — both readings closed
| | Reading A (carried only, S3) | Reading B (carried + 1 per transfer, S3+S5) |
|---|---|---|
| Update L→R | E_L − E_Δ, E_R + E_Δ | c_L − c_Δ, c_R + c_Δ + 1 |
| Total | ΔE_tot = 0 (DERIVED) | ΔC_tot = +1 (DERIVED) |
| Difference | ΔD_E = ±2E_Δ (DERIVED) | Δ(c_R − c_L) = ±(2c_Δ + 1) (DERIVED), always odd |
| Direction from totals alone | no | yes: sign of Δ(c_R − c_L), given c_Δ ≥ 0 (S7) |
| Untouched (0,Q) vs emptied (0,Q) | indistinguishable by E_tot | C_tot = C_0 vs C_0 + 1 — separated by count alone |
| Scale h > 0 | invariant | NOT invariant: h(c + 1) − (hc + 1) = h − 1; the +1 fixes a unit of one per transfer |

- **D6** B − A on counts is exactly +1 at the arrival hand (sympy).
- **D7** Without S6, E_Δ is unconstrained by Δ (three different E_Δ accepted for one Δ). Sign of energy is not fixed by the primitive (null).
- **D8** Under S6, E = u·q persists through every move (sympy).

## Empty hand = record of origin — DERIVED (given S4)
- **D9** Untouched zero (q = 0, rec = false) and emptied origin zero (q = 0, rec = true) have the same quantities but differ in record. (0, 19/2) untouched ≠ (0 [origin], 19/2 [arrival]) after (3/2,8) full transfer.
- **D10** Full transfer: all pre-states (a, Q − a), 0 < a ≤ Q, give one after-state (0 [origin L], Q [arrival R]). Origin and arrival hands are recoverable from the after-state alone; the pre-split (q_L, q_R) is not (≥ 2 pre-states per Q, checked Q = 1, 19/2, 8), except when q_R = 0 before, where Δ = Q.
- **D11** Partial transfer (0 < Δ < q_origin): neither hand is empty, no record exists, and each tested after-state has predecessors in both directions. Recovery needs (before, after) — which returns Δ, direction, and E_Δ exactly (all 882 legal grid moves) — or the Reading B count increment (+1 lands on arrival).
- **D12** Reading A alone hides splits: (3,5;E 3,0) and (2,6;E 2,1) full transfers end at the same (0,8) with the same E_tot.

## Branch 1 — composition (S7 SUPPLIED), DERIVED within it
- **D13** Path independence: final (q, E) depends only on signed sums Σ sΔ, Σ sE_Δ (all legal sign patterns, k = 1…5). C_tot = C_0 + k records the number of transfers.
- **D14** Invertibility: reverse move restores (q, E) exactly; a round trip still gives C_tot → C_0 + 2. Permanent count record of the round trip.
- **D15** Reachability: any two same-Q quantity states connect in ≤ 1 move. Joint (q, E) with q unchanged and E changed needs exactly 2 moves (one move always changes q since Δ > 0).
- **D16** Closed loops in (q, E) exist for every k = 2…12, odd and even (e.g. (3/2,8) → (1,17/2) → (1/4,37/4) → (3/2,8)). No parity trap. C_tot never returns: C_0 + k = C_0 has no solution for k ≥ 1.
- **D17** Equal-quantity heterogeneous swap: Δq = 0, ΔE_L = E_2 − E_1, ΔE_tot = 0, ΔC_tot = +2.

## Branch 2 — symmetries and nulls, DERIVED
- **D18** Hand swap L ↔ R with direction flip maps every legal move to a legal move and every illegal to illegal (all grid cases).
- **D19** Positive scaling g on quantity, h on energy preserves every Reading A law; Reading B's +1 does not scale (D-table).
- **D20 Nulls** (do not derive from the transfer): no preferred quantity unit; no discrete step (Δ = 1/d legal for d = 1…39 from q = 1); no forced count 2, 32, or 64; no parity trap on (q, E); no π; no normalization constant; no sign or size constraint on E_Δ; no relation between E_Δ and Δ without S6. The only invariants from the primitive are Q and E_tot. The only fixed number is Reading B's +1 per transfer, and it enters as S5, not derived.

## Asserted
None.

## Label count
DERIVED 20 (D1–D20). SUPPLIED 7 (S1–S4 by t110u; S5–S7 by the brief beyond t110u). ASSERTED 0.
Open items: 0.
