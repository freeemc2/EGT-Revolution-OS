# Level 2 — TRANSFER: one rock acts on the other; completion or not; the count (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 2 of 8. Seal: `level2_transfer/SEALED_RULES.md`, SHA-256 `a7f99c02eb0dc0d3306695dd500b0efa62458c6116dd287051920b294c69787f`, sealed 2026-12-10 05:48:11 EST, before any file read. Only file read after sealing: `theory/level1_axiom_2026-12-10.md` (commit `a659e38`).
Labels: DERIVED (follows from Level 1 + the Level 2 primitive by the stated steps), SUPPLIED (taken as given, not reduced), ASSERTED (stated, not shown). Framing: collective EGT / Two Rocks.
"Before" and "after" below mean only input state and output state of E. No clock, no time factor, no c, no velocity. The index k is a count of completions, not a time.

## 1. Inputs
From Level 1 (all SUPPLIED there): S1 rock = one-member set {X}; S2 distinct rocks pairwise; S3 no action, k = 0; S4 integer counting and equality. Level 1 results used: D1 (distinction symmetric, irreflexive), D2/D3 (distinction ⇔ empty intersection), D4 (sum rule |X ∪ Y| = |X| + |Y| when X ∩ Y = ∅), D6 (C(n,2) unordered pairs among n distinct items).

Level 2 primitive:
- L2-S1 (SUPPLIED) A *block* is a non-empty set of rocks. A *state* is n rocks arranged in slots, each slot holding one block or ∅. The initial state is n singleton blocks, one per rock, so b = n non-empty blocks and k = 0 (S1, S3).
- L2-S2 (SUPPLIED) The transfer E acts on two disjoint non-empty blocks A, B (one acts on the other): E(A, B) = (A ∪ B, ∅). Input: two occupied slots. Output: one slot holds A ∪ B, the other slot is ∅. The first slot receives the union; the second slot is the one emptied (slot notation as supplied).
- L2-S3 (SUPPLIED) An event is a *completion* if E's output is produced, and *not a completion* if it is not. The completion count k counts completions only. E applies to any two disjoint non-empty blocks, including blocks that are themselves outputs of earlier completions (extension of Level 1's rock-level separation to blocks).
- L2-S4 (SUPPLIED, bookkeeping definition) c(S), the internal count of a block S, is the number of completions whose output lies inside S (the completions that built S). c of a singleton is 0 (S3).

## 2. Derivations
- T1 (DERIVED, L2-S1/S2 + D4) Output well-formed and count-conserving. A ≠ ∅ and B ≠ ∅, so A ∪ B ≠ ∅. A ∩ B = ∅, so |A ∪ B| = |A| + |B| (D4 with blocks in place of rocks). Total rocks in the two slots before = |A| + |B| = total after. E creates and destroys no rock.
- T2 (DERIVED, D1) E needs two distinct blocks. E(A, A) is excluded: A ∩ A = A ≠ ∅, so the disjointness required by L2-S2 fails (and A ∪ A = A would break the sum rule, |A| ≠ 2|A|). One block cannot act on itself, which is Level 1's irreflexivity carried up to blocks.
- T3 (DERIVED, L2-S1/S2) Closure: the blocks stay pairwise disjoint. For any other block C, A ∩ C = ∅ and B ∩ C = ∅, so (A ∪ B) ∩ C = ∅. The state after a completion is again a set of pairwise disjoint non-empty blocks plus one ∅ slot, so E can be applied to it again. Every rock is in exactly one block at every stage.
- T4 (DERIVED, L2-S3 + T1) Binary outcome, no partial transfer. E has one output form, (A ∪ B, ∅) (L2-S2). The two cases are: completion, output produced, k → k + 1 (counted +1, T5); no completion, input left as it is, k unchanged (+0, L2-S3). A third form such as (A ∪ B′, B∖B′) with B′ a proper non-empty part of B is not an output of E, and no operation that splits a block is defined at this level. Caveat: "no partial transfer" follows from E being supplied with one output form; it is not an independent result.
- T5 (DERIVED, L2-S1/S2/S3 + T1) One completion changes the state by exactly: k → k + 1; non-empty blocks b → b − 1 (two non-empty slots become one, A ∪ B ≠ ∅, all other blocks untouched, T3); rocks conserved (T1). A non-completion changes none of k, b, or the rock count.
- T6 (DERIVED, T5 + induction on the number of completions) k + b = n always. Start: k = 0, b = n (L2-S1). Each completion adds 1 to k and subtracts 1 from b (T5), each non-completion changes neither, so k + b = n is kept. Hence k = n − b.
- T7 (DERIVED, T6 + T3) Range of k. Every block is non-empty and every rock sits in exactly one block (T3), so n ≥ 1 gives b ≥ 1 and k = n − b ≤ n − 1. If b ≥ 2, any two of the b blocks are distinct non-empty blocks, hence disjoint (T3), so a completion is available. If b = 1 there is no second block and none is available (T2). Therefore for n distinct rocks exactly n − 1 completions are possible in total, k = n − 1 is reached exactly when b = 1, and no history can exceed it. The total does not depend on which pairs were chosen. For n = 2: k ∈ {0, 1}, one completion, ({A},{B}) → ({A,B}, ∅).
- T8 (DERIVED, T3 + T7) Available choices at a state with b blocks: C(b, 2) unordered pairs of distinct blocks (D6 with blocks as the items; blocks are pairwise distinct because they are disjoint and non-empty). At b = 1 this is 0, matching T7. At the start (b = n) it is C(n, 2), the Level 1 pair count.
- T9 (DERIVED, L2-S4 + T1/T3/T5, induction on block formation) c(S) = |S| − 1 for every block S, and c(A ∪ B) = c(A) + c(B) + 1 on completion.
  - Every earlier completion has both inputs inside one block and its output inside that block; blocks are disjoint and only grow by union (T3), so each earlier completion lies inside exactly one current block. The completions inside A ∪ B are therefore those inside A, those inside B, and the new one: c(A ∪ B) = c(A) + c(B) + 1.
  - Singleton: c = 0 = |S| − 1. Step: c(A ∪ B) = (|A| − 1) + (|B| − 1) + 1 = |A| + |B| − 1 = |A ∪ B| − 1 (T1).
  - c(S) depends only on |S|, not on how S was built.
- T10 (DERIVED, T9 + T6) Consistency: the sum of c(S) over the b blocks is Σ(|S| − 1) = n − b = k. The internal counts add up to the total completion count, and T6 is recovered by a second route.
- T11 (DERIVED, L2-S3 + T5) A non-completion leaves the state exactly as it was and adds +0, so the count and the state cannot tell "applied and not completed" from "not applied". Level 2 has no record of an attempt that fails.

## 3. Exact boundary of Level 2
What E(A, B) = (A ∪ B, ∅) gives:
- The output set is symmetric (DERIVED): A ∪ B = B ∪ A, so E(A, B) and E(B, A) have the same output (A ∪ B, ∅) when read as sets in the same slot arrangement. The output carries no sign of which block "acted".
- The event has a before-state and an after-state (DERIVED, T5): before, two occupied slots; after, one occupied and one empty; b drops by 1, k rises by 1. This is a difference between an input state and an output state. It is not a duration.

What it does not give:
- No polarity (not asserted, not derived). The slot notation puts ∅ in the second slot (L2-S2). At this level k, b, c(S) and |A ∪ B| are all unchanged under swapping which slot is emptied (DERIVED from T1–T9, none of which use slot position). Whether the before-after structure defines a direction P is not claimed here. That is Level 4.
- No floor, and no 2^n − 1 (no subdivision of a rock, no counting of all non-empty unions). That is Level 3.
- No ordering of completions beyond the count k, no ring, no phase, no step closure, no geometry, no π, no time, c, or velocity.
- Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic.

## 4. Summary of labels
- SUPPLIED: L2-S1 (blocks, states, initial n singletons), L2-S2 (E), L2-S3 (completion/non-completion, count of completions only, E on any disjoint blocks), L2-S4 (definition of c). Plus Level 1 S1–S4.
- DERIVED: T1–T11 above.
- ASSERTED: none.
- Open at this level, not resolved: reading E on blocks (L2-S3 extension) and the slot convention (which slot is emptied) are supplied, not reduced.

## 5. Verdict
CLOSED. Break criteria (sealed): no polarity, ordering, time, geometry, or 2^n − 1 floor was needed; k = n − b (T6) and c(S) = |S| − 1 (T9) came from E plus Level 1 alone; no Level 1 item was contradicted.
