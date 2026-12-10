# Level 4 — POLARITY: the transfer's before-after direction (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 4 of 8. Seal: `level4_polarity/SEALED_RULES.md`, SHA-256 `5c06f11a7235da24c17a2a1300746e4b6d6a46e4a2eacaf12e1fca1681406b47`, sealed 2026-12-10 05:52:16 EST, before any file read. Files read after sealing: `theory/level1_axiom_2026-12-10.md` (`a659e38`), `theory/level2_transfer_2026-12-10.md` (`1d1eaef`), `theory/level3_floor_2026-12-10.md` (`982c943`) only.
Labels: DERIVED (follows from Levels 1–3 by the stated steps), SUPPLIED (taken as given, not reduced), ASSERTED (stated, not shown). Framing: collective EGT / Two Rocks.
"Before" and "after" mean input state and output state of E only. No clock, no time factor, no c, no velocity. k is a count of completions.

## 1. Inputs (cited, not re-derived)
- Level 1: S1–S4; D1 (distinction symmetric, irreflexive), D5/D6 (unordered pairs, C(n,2)). L1 §4: no ordering, no direction.
- Level 2: L2-S1 (blocks; state = n slots, each holding a block or ∅), L2-S2 (E(A, B) = (A ∪ B, ∅); "first slot receives the union; second slot is the one emptied (slot notation as supplied)"), L2-S3, L2-S4; T1, T3, T4, T5, T6, T8 (C(b,2) *unordered* pairs), T9, T11. L2 §3: A ∪ B = B ∪ A; k, b, c(S), |A ∪ B| unchanged under swapping which slot is emptied; slot convention supplied, not reduced.
- Level 3: F1 (|S| ≥ 1), F3 (no downward operation), F4, M3, O4. L3 §3: rock indices assign no order.
- No new primitive is supplied at Level 4. Any input that would be needed is named in §4 as a break point, not adopted.

## 2. The before → after arrow (CLOSES)
- P1 (DERIVED, L2-S2 + T5) Before-state of one completion: two occupied slots A, B (b blocks, count k). After-state: one slot A ∪ B, one slot ∅ (b − 1 blocks, count k + 1). Δb = −1, Δk = +1.
- P2 (DERIVED, F1 + T1) Before ≠ after. |A|, |B| ≥ 1 and |A ∪ B| = |A| + |B|, so |A ∪ B| > max(|A|, |B|). Hence A ∪ B ∉ {A, B}, and the multiset of slot contents {A, B} ≠ {A ∪ B, ∅} (the after-state contains ∅, the before-state does not; the after-state contains a block larger than any before-block).
- P3 (DERIVED, P2 + L2-S1) Strict inclusion: A ⊊ A ∪ B and B ⊊ A ∪ B (B ≠ ∅ and A ∩ B = ∅ give A ∪ B ≠ A; same for B). Each completion relates each input block to its output block by proper inclusion ⊊, which is irreflexive and antisymmetric (S ⊊ S′ and S′ ⊊ S cannot both hold, by sizes). So "before → after" is an asymmetric relation, not a symmetric one.
- P4 (DERIVED, F3 + T4) No after → before event. No splitting operation is defined (T4), and no operation lowers |S| or raises b (F3). The inverse (A ∪ B, ∅) ↦ (A, B) is not an event in Levels 1–3.
- P5 (DERIVED, T5 + T11) Per-event value of the arrow: completion = +1 (Δk = +1); non-completion = 0 (state and count unchanged, T11). The value set is {0, +1}. No event has value −1.
- P6 (DERIVED, T6 + P5, induction on events) Along any history, k is non-decreasing and strictly increases at each completion; b = n − k is non-increasing. The count k is a rank that orders the states of one history before → after. It is a count, not a time.
- P7 (DERIVED, P3, A ↔ B symmetric) Both input blocks point the same way: A → A ∪ B and B → A ∪ B, both "up" the inclusion order. The arrow has one sign. It does not separate A from B.

Arrow result (DERIVED, no new primitive): every completed transfer carries an irreversible before → after direction, Δb = −1, Δk = +1, by proper inclusion. One-way, value set {0, +1}.

## 3. Two-signed polarity σ ∈ {+1, −1} — routes tested
Requirement (from the t99u Level 4/6 text): two distinguishable opposite values +1 and −1 per completion, not a constant +1.

- Route A — before vs after (DERIVED null). P5: completions give +1, non-completions give 0, no event gives −1 (P4). Reading an event "backwards" is a reading, not an event. Value set {0, +1}. Does not give ±1.
- Route B — ordered arguments / slots.
  - B1 (DERIVED, D5 + T8) The pair acted on is unordered: T8 counts C(b, 2) unordered pairs. E(A, B) and E(B, A) give the same output set A ∪ B = B ∪ A (L2 §3).
  - B2 (DERIVED, conditional on slots persisting) If the n slots of L2-S1 keep their identities from state to state, then E(A, B) (A's slot receives) and E(B, A) (B's slot receives) are two different after-states for one unordered pair, and inside one event the slot sizes change by +|B| on the receiving slot and −|B| on the emptied slot (T1: sum 0). So a receiver/donor pair of opposite signs exists inside every completion, conditional on slot identity.
  - B3 (DERIVED, L2 §3) Every count in Levels 1–3 (k, b, c(S), |A ∪ B|, M_n, o_n) is unchanged by which slot receives. Slot identity has no count consequence anywhere in Levels 1–3. L2-S2 states the slot placement as notation, and L2 §3–§4 leaves it supplied, not reduced.
  - B4 (DERIVED, B2 + L1 §4 + L3 §3) Even with slot identity, turning "which slot receives" into σ = +1 or −1 needs a reference orientation of each slot pair (which outcome counts as +1). For a consistent sign across events it needs one orientation of all slots. Levels 1–3 supply none: rocks are unordered (L1 §4), indices assign no order (L3 §3). Without it, B2's ± inside an event sums to 0 and gives no event-level sign.
  - Route B verdict: BREAKS. σ = ±1 needs two inputs not present in Levels 1–3: persistent receiver/slot identity raised from notation to a count-bearing primitive, and a reference orientation.
- Route C — size asymmetry sign(|A| − |B|) (DERIVED null). On the unordered pair (B1) only |(|A| − |B|)| ≥ 0 is defined, a one-sign quantity. A signed value needs an ordering of the pair (B4). At the floor every first completion has |A| = |B| = 1 (F2), giving 0. Does not give ±1.
- Route D — completion vs non-completion (DERIVED null). Values {+1, 0} (P5). Setting non-completion to −1 would count an event that leaves no record (T11); that is ASSERTED and rejected.
- Route E — parity of the count (DERIVED as a number, rejected as P). (−1)^k is ±1 from integers alone, and b's parity flips each completion. But it is a function of k: the running sum Σ_{j=1}^{k} (−1)^j ∈ {−1, 0} is fixed by k. It carries no information independent of k and uses no feature of the event's direction. Rejected as P.

## 4. Exact break point
Two-signed polarity P, σ ∈ {+1, −1}, does not derive from Levels 1–3. The break is at L2-S2's slot placement: Levels 1–3 never give "which slot receives" any count weight (B3), and no orientation exists to sign it (B4). To get σ = ±1, two inputs would have to be SUPPLIED (not adopted here):
- P-gap-1: receiver (slot) identity persists across states and is count-bearing, not notation.
- P-gap-2: a reference orientation of slot pairs fixing which receiver outcome is +1.
These are new primitives. They are not derived.

## 5. Summary of labels
- SUPPLIED: Levels 1–3 inputs only (S1–S4, L2-S1–S4, L3-S1, F5). Nothing new supplied.
- DERIVED: P1–P7 (before → after arrow, Δb = −1, Δk = +1, proper inclusion, irreversible, value set {0, +1}); B1–B4 (pair unordered; conditional ± pair inside an event; slot choice count-invisible; orientation absent); nulls of Routes A, C, D; Route E as a k-function.
- ASSERTED: none adopted. Rejected: "non-completion = −1" (Route D); "slot placement = polarity" without P-gap-1/2.
- Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, time, c, velocity.
- Levels 5–8 not touched. Levels 1–3 cited, not re-derived, not contradicted.

## 6. Verdict
SPLIT, stated plainly:
- One-way before → after arrow: CLOSED (DERIVED, P1–P7).
- Two-signed polarity P, σ ∈ {+1, −1}: BROKE (§4). It needs P-gap-1 and P-gap-2. The running sum m used at Level 6 has no derived σ to sum.
