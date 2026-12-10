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

## Part 2 — Widened Reach-Back Test Against Sealed Levels 1 and 2 (t102u, 2026-12-10)

Seal: `level4_polarity/SEALED_RULES_WIDENED.md`, SHA-256 `1eb45efdeb8e857ada0bab9dfaefd765253506d621d73a58a4d9c3ba37131cea`, sealed 2026-12-10 06:01:51 EST, before any file read in this pass. Files read after sealing: `theory/level1_axiom_2026-12-10.md` (`a659e38`), `theory/level2_transfer_2026-12-10.md` (`1d1eaef`), `theory/level3_floor_2026-12-10.md` (`982c943`), `theory/level4_polarity_2026-12-10.md` (`ffab9b3`, Part 1 above, unchanged). Levels 1–3 not modified.
Rule (t102u): reach back to sealed Levels 1–3 only; no new primitive; no ejection of Level 4. Part 1 is kept byte-for-byte; where Part 2 changes a Part 1 verdict, it is listed in §2.6.
Labels as in Part 1. Enumeration script and output: `level4_polarity/widened/enum.py`, `enum_out.txt` (box copy).

### 2.1 Test 1 — P-gap-1, slot identity, against Level 1 (and L2-S1/L2-S2)
- W1 (DERIVED, S2 + T3) Rock identity persists. Every rock is in exactly one block in every state (T3), and rocks are pairwise distinct (S2). Inside A ∪ B, both A and B are present: A ⊊ A ∪ B and B ⊊ A ∪ B (P3).
- W2 (DERIVED, W1 + P7) Level 1 alone does NOT name the receiver. The after-state, read as its set of blocks, is {A ∪ B} (∅ is not a block, L2-S1). It is the same for E(A, B) and E(B, A), because A ∪ B = B ∪ A (L2 §3). Membership relates both A and B to A ∪ B in the same way (P7). So rock distinction by itself says that A and B both survive inside the union. It does not say which location holds the union.
- W3 (DERIVED, D1 + L2-S2) The receiver role is a property of the ordered event. L2-S2 defines E on an argument pair (A, B), with the first slot receiving and the second emptied. By D1, (A, B) = (B, A) would need A = B, so the two ordered events on one unordered pair are distinct: 2 per pair (T8 counts C(b, 2) unordered pairs, so there are 2·C(b, 2) = b(b − 1) ordered events).
- W4 (DERIVED, S2 + L2-S1) Slot labels come from Level 1 distinction. L2-S1 places n singletons in n slots, one per slot, at k = 0. Label slot j by the rock {r_j} it held at k = 0. This is a bijection because rocks are pairwise distinct (S2) and there is one per slot. The labels are distinct because the rocks are, which is the t102u reading "rocks differ = distinguishable = slot identity", made exact.
- W5 (SUPPLIED, L2-S2 text; DERIVED, T3/T5) Slots persist. L2-S2 writes the output into the same two slots as the input ("one slot holds A ∪ B, the other slot is ∅"), and T3/T5 leave every other slot untouched. So a slot label from W4 refers to the same slot in every later state. Persistence is supplied in L2-S2's wording. It is not new at Level 4.
- W6 (DERIVED, W3–W5 + S4) Count weight. In slot-labeled states, the two ordered events on {A, B} give 2 distinct after-states: the slot of A holds A ∪ B and the slot of B holds ∅, or the reverse. As sets of blocks they give 1 after-state (W2). Over complete histories of n rocks (enumerated, `enum_out.txt`):
  - slot-labeled histories number Π_{b=2}^{n} b(b − 1) = n!(n − 1)!, namely 2, 12, 144, 2880 and 86400 for n = 2…6;
  - unordered histories number Π C(b, 2) = n!(n − 1)!/2^{n−1}, namely 1, 3, 18, 180 and 2700;
  - the final live slot takes all n labels, each in (n − 1)!² histories (1, 4, 36, 576, 14400), against 1 set-state, {R}.
  Receiver identity therefore changes a count: the number of distinct final states is n with slot identity and 1 without. The receiver's occupancy changes by +|B| and the donor's by −|B| (Part 1 B2), now with persistent labels.
- W7 (DERIVED, W5 + L2-S2) A donor slot is inert afterwards. It holds ∅, and E acts only on non-empty blocks. So each slot's role sequence is (receive)* followed by at most one donate, which is terminal. Each slot pair carries at most one completion.

Test 1 verdict: CLOSED by reach-back to Level 1 (S2) together with Level 2 (L2-S1, L2-S2). The exact statement:
- Level 1's distinction alone (W1, W2) does not give slot identity, because the merged set A ∪ B is symmetric in A and B.
- Slot identity is the ordered-pair property of the event (W3), with labels taken from rock distinction (W4) and persistence taken from L2-S2 (W5).
- It is count-bearing: n final slot-labeled states against 1 (W6).
- No new primitive is used. The ingredient that Part 1 called "notation" is L2-S2's supplied slot placement, and W6 shows that it carries a count.

### 2.2 Test 2a — per-event direction against Level 2
- W8 (DERIVED, W4–W6 + L2-S2) Each completion has a donor slot d(e), the slot that becomes ∅, and a receiver slot r(e), the slot that becomes A ∪ B. Both can be read off the slot-labeled before and after states without the tuple order: the receiver's occupancy goes up by |B| and the donor's goes down to 0. Direction d(e) → r(e). The reverse event is the other ordered event on the same pair (W3). The direction is intrinsic to the slot-labeled event.
- W9 (DERIVED, L2-S2) Of L2-S2's "one acts on the other", the count-defined part is donor → receiver. Which of the two "acts" is a word with no count attached. Only the receiver/donor split is used.

Test 2a verdict: CLOSED (DERIVED, given Test 1).

### 2.3 Test 2b — sign across events (reference orientation)
- W10 (DERIVED, W7) A same-pair reference never exists. After one completion on slot pair {i, j}, the donor is inert (W7), so no pair hosts a second transfer. A sign cannot come from comparing repeated transfers on one fixed pair.
- W11 (DERIVED, L1 §4 + L3 §3) A label-based alignment of disjoint pairs fails. Proof: let π be any permutation of the rock labels that swaps C and D and fixes A and B. All Level 1–3 structure is invariant under π, because S2 is pairwise distinction only, rocks are unordered (L1 §4), indices assign no order (L3 §3), and every count is label-free. π fixes the event (B → A) and sends (D → C) to (C → D). Suppose a rule defined from labels alone gave (B → A) and (D → C) the same relative sign. Then by invariance it would give (B → A) and (C → D) the same sign as well, so (C → D) and (D → C) would have the same sign. Then no ±1 is distinguished. So no Level 1–3 relation aligns {A, B} with {C, D} through labels.
- W12 (DERIVED, W8) Events that share a live slot do have a relative sign. If events e and f share slot s, let ρ(e, s) = +1 if s = r(e) and −1 if s = d(e), and define τ(e, f) = ρ(e, s)·ρ(f, s), using integer ±1 multiplication (S4).
  - τ = +1 means s plays the same role in both events (both into s).
  - τ = −1 means s receives in one and donates in the other.
  - This uses only the roles from Test 1 and 2a and no ordering of labels.
  - Two events share at most one slot, because a shared pair would be a repeated pair (W10), so τ is well-defined.
- W13 (DERIVED, T5 + T7 + F4) The slot graph of a complete history is a tree. Take slots as nodes and each completion as an edge {r(e), d(e)}. Each completion joins the blocks of two different slots, and so two different components. There are n − 1 completions at b = 1 (T7). So the graph is connected with n nodes and n − 1 edges: a tree.
- W14 (DERIVED, W13 + S4) A tree has a unique 2-colouring up to one global flip. Let η(s) be the parity of the path length from a root slot, which is a count, with η = ±1. Every edge joins opposite colours, so η(r(e)) = −η(d(e)).
  - Define σ(e) = η(r(e)). Then for every pair of events sharing a slot s, σ(e)·σ(f) = τ(e, f) (W12).
  - Check, s = r(e) = r(f): σσ = η(s)² = +1 = τ. Check, s = r(e) = d(f): σ(f) = η(r(f)) = −η(s), so σσ = −1 = τ.
  - Exhaustive count for n = 2…6: 0 inconsistencies over 2 + 12 + 144 + 2880 + 86400 histories (`enum_out.txt`).
  - Two events on disjoint pairs are aligned through the tree path that joins them (W13). It is the history's structure, not the labels (W11), that supplies the alignment, so π-invariance holds: π maps the history to a different history with the same relative signs.
- W15 (DERIVED, P6) Reference transfer. The completion with k = 1 is unique in every history (P6 ranks completions). Fix the global flip by σ(e_{k=1}) = +1.
  - The existence and uniqueness of the reference event are DERIVED.
  - Calling its value +1 rather than −1 is a naming convention (SUPPLIED by t102u's own wording, "reference transfer"). The only count consequence of the other choice is m ↦ −m.
- W16 (DERIVED, enumeration) σ ∈ {+1, −1} with both values attained, and m = Σσ is not a function of k. Every complete history has k = n − 1, yet m varies:

  | n | m (count of histories) |
  |---|---|
  | 3 | 0 (6), 2 (6) |
  | 4 | −1 (48), 1 (72), 3 (24) |
  | 5 | −2 (360), 0 (1320), 2 (1080), 4 (120) |
  | 6 | −3 (2880), −1 (26640), 1 (39600), 3 (16560), 5 (720) |

  The parity m ≡ k (mod 2) is fixed, and m = k − 2·(number of −1 events) carries the number of opposite-direction transfers. This is independent information, unlike Route E's (−1)^k.
- W17 (DERIVED, W13 limit) Residual scope. In a history that stops before b = 1 (non-completions only from then on, T11), the slot graph is a forest. Events in components that do not contain e_{k=1} have no sign relative to the reference until a later completion joins the components. Across never-joined components, W11 applies and no relative sign exists.

Test 2b verdict: CLOSED on complete histories (b = 1, k = n − 1) using Level 2's donor → receiver direction, the k = 1 reference event and the tree 2-colouring. No new primitive is used, and the sign of the reference is a convention (W15). Two residuals are stated plainly:
- It does NOT close as a label-based or same-pair alignment (W10, W11).
- It does NOT close across components of an incomplete history (W17).

### 2.4 Labels (Part 2)
- SUPPLIED (reach-back, sealed): S2, S4 (Level 1); L2-S1, L2-S2 including slot placement and output-in-same-slots (Level 2). The naming convention σ(e_{k=1}) = +1 is taken from the t102u "reference transfer" wording.
- DERIVED: W1–W17.
- ASSERTED: none.
- New primitives: none. Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, time, c, velocity, π, 64, 32.

### 2.5 Verdict (Part 2)
- Test 1, slot identity: CLOSED (Level 1 S2 labels plus Level 2 L2-S1/L2-S2 persistence; count-bearing, W6). Level 1 distinction alone is not enough (W2).
- Test 2, reference orientation: CLOSED on complete histories (2a W8; 2b W12–W16). It fails as a label-based alignment of disjoint pairs (W11) and on unjoined components of incomplete histories (W17).
- Level 4 two-signed polarity σ ∈ {+1, −1}: CLOSED, scoped to complete histories, with σ(e) = η(r(e)). It is not ejected. Levels 5–8 are not opened in this pass.

### 2.6 Record conflicts with Part 1
- RC-W1. Part 1 B3 says slot identity has no count consequence in Levels 1–3. Part 2 W6 shows that it does once slots are labeled (n final states against 1). B3 stands for the counts it lists (k, b, c(S), |A ∪ B|, M_n, o_n), which remain receiver-invariant.
- RC-W2. Part 1 §4 lists P-gap-1 and P-gap-2 as new primitives. Part 2 finds both inside sealed Levels 1–2 (W4, W5, W8) and P6 (W15), with no new primitive.
- RC-W3. Part 1 §6 records two-signed P as BROKE. Part 2 records it as CLOSED on complete histories, and keeps the W11 and W17 residuals.

## Strip-and-Rebuild Re-Run (2026-12-10, Supersedes Prior Seal)

Brief t104u (t103u strip-and-rebuild; t102u reach-back to re-sealed Levels 1–2). Seal: `rerun_L1_L4/level4/SEALED_RULES.md`, SHA-256 `c2498e160ddf7744f5aac9b1a27fdd691205ecec344575c98229d4905f989d30`, sealed before this file was read. Other files read: re-sealed Levels 1–3 (`aaa8768`, `8cbfa71`, `bd74c0e`). Parts 1 and 2 above (old seals `5c06f11a`, `1eb45efd`; file SHA-256 `39014761…`) are kept byte-for-byte and are superseded here.
Labels: DERIVED, SUPPLIED, ASSERTED, EJECTED, CONDITIONAL (given named extensions X1, X2, or the gauge G).

### H1. Base carried from re-sealed Levels 1–3
AX (SUPPLIED) with its per-event position (SUPPLIED, AX form: in E(A, B) the output A ∪ B takes A's position, ∅ takes B's). X1, X2 (SUPPLIED extensions). Cross-event slot persistence: EJECTED at Level 2. "One acts on the other": EJECTED from Level 2. Non-completion / +0: EJECTED at Level 2. X3 ensemble and 2^n − 1: CONDITIONAL only, not used here.

### H2. Slot identity rebuilt without persistent slots (mandatory audit, W4/W5)
- Old W4 labelled slots by their k = 0 rock and old W5 took persistence from L2-S2's text. L2-S2's persistence is now EJECTED, so W5 has no support and W4 as stated falls with it.
- Rebuild (reach-back to AX per-event position + X1 + X2 only, no new primitive): define the *lineage* of a block.
  - A rock {r} starts lineage r (L1: rocks distinct, so lineages are distinct).
  - In an act E(A, B), AX's own form puts A ∪ B in A's position, so A ∪ B carries A's lineage; B's position gets ∅, which is not a block, so B's lineage ends (it can never be an input again under X2).
  - Untouched blocks are unchanged sets, so they keep their lineage by content.
  - This needs no address that outlives an act: each act reads roles from its own ordered pair, and blocks are identified by content (distinct rock sets).
- Computed (`rerun_L1_L4/level4/check_l4.py`, n = 2…6, lineage reading, no slots): histories 2, 12, 144, 2,880, 86,400 = n!(n − 1)!; final block carries each of the n lineages in (n − 1)!² histories (1, 4, 36, 576, 14,400). Identical to old W6.
- Verdict: slot identity survives as lineage identity. W4: DERIVED → DERIVED (rebuilt on AX per-event position + X1 + X2; no longer on L2-S2 persistence). W5 slot persistence: SUPPLIED → EJECTED (replaced by lineage, which does the same counting work).
- Without AX's per-event position (pure set reading, 1/2^(n−1) as many histories: 1, 3, 18, 180, 2,700) no act has a receiver, no lineage exists, and no polarity of any kind can be defined. So the whole two-signed result is CONDITIONAL on the per-event position being part of AX's form. That piece is SUPPLIED, not DERIVED.

### H3. σ on complete histories (mandatory audit, W12–W16)
- Lineage graph: nodes = n lineages, edge per act {receiver lineage, donor lineage}. Computed: a tree in every complete history (0 failures, n = 2…6), 2-colourable uniquely up to one global flip; σ(e) = η(receiver lineage) agrees with τ on every pair of acts sharing a lineage (0 inconsistencies).
- Relative signs τ(e, f) and σ(e)σ(f) for any two acts in a complete history: DERIVED (CONDITIONAL on X1+X2; on AX per-event position).
- W15 σ(e_{k=1}) = +1: existence and uniqueness of the k = 1 act DERIVED; the value +1 is a gauge choice G (SUPPLIED). Old file called it a naming convention but listed W15 as DERIVED; now split: uniqueness DERIVED, sign SUPPLIED (G).
- W16 absolute σ ∈ {+1, −1} and m = Σσ distribution: CONDITIONAL on G. Computed under G: n = 3: m = 0 (6), 2 (6); n = 4: −1 (48), 1 (72), 3 (24); n = 5: −2 (360), 0 (1,320), 2 (1,080), 4 (120); n = 6: −3 (2,880), −1 (26,640), 1 (39,600), 3 (16,560), 5 (720). Identical to old W16. Gauge-free content (DERIVED): the unordered pair {m, −m} per history, and m ≡ k (mod 2).
- n = 2 (AX alone): one act, one edge, σ = +1 by G, m = 1. Two-signed content (both values attained, m not fixed by k) needs n ≥ 3, so it rests on X1+X2.

### H4. Strip of Part 1
- P1 before/after of one act: DERIVED (restated on blocks: {A, B} → {A ∪ B}; Δb = −1, Δk = +1). The "two occupied slots / one ∅ slot" wording rests on ejected slot persistence and is dropped; per-event ∅ position is AX form (SUPPLIED).
- P2 before ≠ after, P3 strict inclusion, P4 no inverse act, P7 both inputs point up: DERIVED, unchanged.
- P5 value set {0, +1}: the 0 branch is the non-completion event, EJECTED at Level 2. Value set per act = {+1}. P5: DERIVED → partly EJECTED (0 removed).
- P6 k ranks the states of one history: DERIVED at n = 2; CONDITIONAL on X1+X2.
- Route A null, Route C null, Route E rejection: DERIVED, unchanged. Route D: moot (its object, non-completion, is ejected).
- B1 unordered output set: DERIVED. B2 receiver/donor ± inside an act "conditional on slots persisting": now DERIVED on lineage (H2), no persistence needed. B3 Level 1–3 counts receiver-invariant: DERIVED, unchanged. B4 "no orientation in Levels 1–3": DERIVED for label-based orientation; superseded for history-based orientation by H3.
- Part 1 verdict "two-signed P BROKE": superseded (H3).

### H5. Strip of Part 2 items not covered above
- W1 rock identity persists inside blocks, W2 rock distinction alone does not name the receiver: DERIVED, unchanged.
- W3 receiver role is a property of the ordered act: DERIVED from AX per-event position (SUPPLIED) — previously cited L2-S2 (which bundled persistence).
- W6 count weight: DERIVED on lineage (H2), CONDITIONAL on X1+X2.
- W7 donor inert afterwards: DERIVED (donor position gets ∅; ∅ is not a block; X2 acts on blocks only). No persistence needed.
- W8 receiver/donor read per act, W9 only the receiver/donor split carries count: DERIVED on lineage.
- W10 no same-pair reference, W11 label-based alignment fails, W12 τ, W13 tree, W14 2-colouring, W17 forest residual: DERIVED, now on the lineage graph (0 failures, n = 2…6).

### H6. Delta vs Old Seal
| Item | Old label | New label | Reason |
|---|---|---|---|
| W5 slot persistence | SUPPLIED (L2-S2 text) | EJECTED | L2 cross-event persistence ejected; replaced by lineage |
| W4 slot identity | DERIVED (S2 + L2-S1 slots) | DERIVED as lineage identity, on AX per-event position + X1 + X2 | same counts (n!(n − 1)!, (n − 1)!² per final label) with no persistent addresses |
| Per-event position as base of all polarity | implicit in L2-S2 | SUPPLIED (AX form), named | pure set reading has no receiver and no polarity |
| W3, W6, W7, W8, W9 | DERIVED (via L2-S2) | DERIVED via lineage; CONDITIONAL X1+X2 for n ≥ 3 | persistence not needed |
| W12–W14, W17 | DERIVED (slot graph) | DERIVED (lineage graph) | tree/2-colouring/τ reproduced, 0 failures |
| W15 σ(e_{k=1}) = +1 | DERIVED (with convention note) | uniqueness DERIVED; sign SUPPLIED as gauge G | the +1 is a choice; the other choice gives m ↦ −m |
| W16 absolute σ, m distribution | DERIVED | CONDITIONAL on G; gauge-free {m, −m} and m ≡ k (mod 2) DERIVED | absolute sign is gauge |
| Two-signed content at n = 2 | (not split) | trivial (one act, m = 1) | non-trivial ±1 needs n ≥ 3 (X1+X2) |
| P1 slot wording | DERIVED | DERIVED on blocks; slot wording dropped | rests on ejected persistence |
| P5 value set {0, +1} | DERIVED | {+1}; the 0 branch EJECTED | non-completion ejected at Level 2 |
| P6 | DERIVED | DERIVED (n = 2) / CONDITIONAL X1+X2 | general n |
| B2 | DERIVED conditional on slot persistence | DERIVED on lineage | condition removed |
| Route D | DERIVED rejection | moot | object ejected |
| P2, P3, P4, P7, B1, B3, Routes A, C, E, W1, W2, W10, W11 | DERIVED | DERIVED | unchanged |
| Part 1 verdict "σ BROKE" / Part 2 "σ CLOSED" | BROKE → CLOSED | CLOSED, CONDITIONAL on AX per-event position and gauge G | see H2, H3 |

### H7. Re-run verdict
CLOSED (narrowed). The one-way before → after arrow is DERIVED, with per-act value {+1} only (the 0 branch is ejected). Slot identity survives only as lineage identity, rebuilt from AX's per-event position plus X1 + X2; persistent slots are EJECTED. Relative signs between acts on complete histories are DERIVED from the lineage tree. The absolute σ ∈ {+1, −1} and the m distribution are CONDITIONAL on the gauge G (σ(e_{k=1}) = +1, SUPPLIED). Non-trivial two-signed content needs n ≥ 3. Not used: time, c, velocity, λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π, 64, 32.
