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

## Strip-and-Rebuild Re-Run (2026-12-10, Supersedes Prior Seal)

Brief t104u (t103u strip-and-rebuild; t102u reach-back to re-sealed Level 1 only). Seal: `rerun_L1_L4/level2/SEALED_RULES.md`, SHA-256 `a31b5bfa77001d1028265e42d2be29926cacc462e2a992d97fb619d137159c4e`, sealed before this file was read. Only other file read: re-sealed Level 1 (commit `aaa8768`). The section above (old seal, file SHA-256 `0c625f84…`) is kept byte-for-byte and is superseded here.
Labels: DERIVED, SUPPLIED, ASSERTED, EJECTED, and CONDITIONAL (correct count, but only given a named SUPPLIED extension X1/X2).

### Q1. Base carried from re-sealed Level 1
AX (SUPPLIED): two rocks A, B; E(A, B) = (A ∪ B, ∅). A ≠ B (DERIVED). {A} ∩ {B} = ∅ (DERIVED). Set frame and 0–2 counting (SUPPLIED, foundational). X1 (SUPPLIED extension, quarantined): n ≥ 2 pairwise distinct rocks, AX applies to any two. k = 0 arrives EJECTED from Level 1 and must be rebuilt here.

### Q2. Strip of E(A, B) = (A ∪ B, ∅) and slot persistence (mandatory audit)
Three distinct pieces were bundled in old L2-S2:
1. Merge content {A, B} → A ∪ B. In AX. DERIVED facts about it: A ∪ B ≠ ∅, |A ∪ B| = |A| + |B| (L1 D2/D4). As a set, A ∪ B = B ∪ A.
2. Per-event position: the output is an ordered pair whose first entry sits where A sat and second entry (∅) sits where B sat. This is the written form of AX itself. Label: SUPPLIED (part of the axiom's form). Check: from ({A}, {B}) both ({A, B}, ∅) and (∅, {A, B}) are reachable (Level 1 re-run enumeration), so at n = 2 the positional reading gives 2 outcomes where the set reading gives 1.
3. Cross-event slot persistence: for n > 2 states, (a) the emptied slot stays as a permanent addressable ∅, (b) untouched slots keep their addresses, (c) AX's output pair is written back into the same addresses it was read from, at every later act. With two rocks there is exactly one act (Level 1 re-run: 3 states, ≤ 1 act), so cross-event persistence never arises in AX; it is not in X1 either (X1 says AX applies to any two rocks, not where its output is stored).
   - Status test, computed (`rerun_L1_L4/level2/check_l2.py`, n = 2…6): every Level 2 count — k, b, k + b = n, Σ c(S) = k — is identical under the slot-persistent reading and the pure set-of-blocks reading, 0 violations in both (slot histories 2, 12, 144, 2,880, 86,400; set-partition chains 1, 3, 18, 180, 2,700; the slot histories project onto exactly the set chains). Level 2 runs without slot persistence.
   - Verdict: cross-event slot persistence is EJECTED from Level 2 (not rebuilt from the two-rocks merge; not needed by any Level 2 count). Old L2-S2 bundled it as SUPPLIED; it no longer stands as a Level 2 primitive.
   - Recorded consequence (DERIVED count, for downstream): slot-labelled complete histories = n!(n − 1)!; set-partition chains = n!(n − 1)!/2^(n−1). The factor 2^(n−1) is exactly one receiver/donor bit per act and exists only with slot positions.

### Q3. Strip of every old item
- L2-S1 block = non-empty set of rocks: DERIVED for the AX output (A ∪ B is a non-empty set of rocks). Was SUPPLIED.
- L2-S1 state = n slots each holding a block or ∅: EJECTED as Level 2 primitive (slot persistence, Q2). Replaced by: state = set of pairwise disjoint non-empty blocks (DERIVED reading, CONDITIONAL on X1 for n > 2).
- L2-S1 initial b = n singletons: n = 2 DERIVED (AX input ({A}, {B})); general n CONDITIONAL on X1.
- k = 0 (from Level 1): rebuilt. k := number of AX acts that have occurred (count frame applied to acts). Before the first act, k = 0. DERIVED (definition + count), now at Level 2 where acts exist.
- L2-S2 E acts on two disjoint non-empty blocks: disjointness DERIVED (L1 D2 for rocks; T3 for blocks). E on non-singleton blocks: the two-rock axiom never applies E to an output (one act only), so applying AX to merged blocks is a second extension, X2 (SUPPLIED, quarantined): "AX applies to any two disjoint blocks, not only rocks." Old L2-S3 had this as a SUPPLIED clause; it is now named and isolated.
- L2-S2 "one acts on the other": EJECTED from Level 2. The merge content is symmetric (A ∪ B = B ∪ A); the only asymmetry is AX's per-event position (Q2 item 2, SUPPLIED). "Acts/receives" is a Level 4 reading, not Level 2 content.
- L2-S2 slot persistence: EJECTED (Q2 item 3).
- L2-S3 completion vs non-completion; +1 / +0: an act of AX is counted +1 (DERIVED: counting acts). A "non-completion" is an event with no AX output; T11 already showed it leaves state and count exactly as "no event". The merge runs without it (status test), so non-completion events and the +0 branch are EJECTED. "Binary completion" reduces to: the count of acts, nothing else.
- L2-S4 c(S) = acts whose output lies inside S: SUPPLIED bookkeeping definition (no content), unchanged.
- T1 conservation |A ∪ B| = |A| + |B|: DERIVED (n = 2); blocks CONDITIONAL on X2.
- T2 E(A, A) excluded: DERIVED (L1 D1/D2). Unchanged.
- T3 closure (blocks stay disjoint): DERIVED given X2; trivially DERIVED at n = 2 (one block left).
- T4 one output form, no partial transfer: DERIVED (AX has a single output form). The "binary +0 outcome" part: EJECTED (Q3 L2-S3).
- T5 k → k + 1, b → b − 1 per act: DERIVED (n = 2: (k, b) = (0, 2) → (1, 1)); general CONDITIONAL on X1+X2. "Non-completion changes nothing": EJECTED with non-completion.
- T6 k + b = n, k = n − b: n = 2 DERIVED (0 + 2 = 1 + 1 = 2); general CONDITIONAL on X1+X2 (0 violations, n = 2…6, both readings).
- T7 exactly n − 1 acts, independent of choices: n = 2 DERIVED (1 act); general CONDITIONAL on X1+X2.
- T8 C(b, 2) choices: n = 2 DERIVED (1); general CONDITIONAL on X1 (L1 D6 now conditional). In the slot reading the ordered count is b(b − 1), and this doubling rides on the per-event position (SUPPLIED in AX).
- T9 c(S) = |S| − 1, c(A ∪ B) = c(A) + c(B) + 1: n = 2 DERIVED (c({A, B}) = 1 = 2 − 1); general CONDITIONAL on X2.
- T10 Σ c(S) = k: n = 2 DERIVED; general CONDITIONAL on X1+X2.
- T11 non-completion indistinguishable from no event: DERIVED; now used as the ejection argument for non-completion.
- §3 output set symmetric: DERIVED. Before/after = input state/output state of AX: DERIVED (no duration).
- §3 k, b, c invariant under swapping the emptied slot: DERIVED; now the status-test proof that Level 2 does not need slot positions (Q2).

### Q4. Delta vs Old Seal
| Item | Old label | New label | Reason |
|---|---|---|---|
| L2-S1 block = non-empty set | SUPPLIED | DERIVED | A ∪ B of AX is a non-empty set of rocks |
| L2-S1 state = n slots with ∅ | SUPPLIED | EJECTED (Level 2 primitive) | slot persistence not in AX/X1; Level 2 counts identical without it (n = 2…6) |
| L2-S1 initial b = n | SUPPLIED | DERIVED (n = 2) / CONDITIONAL on X1 | general n is the X1 extension |
| k = 0 | SUPPLIED (Level 1 S3) | DERIVED at Level 2 | k defined as count of AX acts; value before the first act |
| E per-event position (A ∪ B where A was, ∅ where B was) | bundled in L2-S2 SUPPLIED | SUPPLIED (form of AX) | written form of the axiom; n = 2 gives 2 positional outcomes vs 1 set outcome |
| Cross-event slot persistence | bundled in L2-S2 SUPPLIED | EJECTED from Level 2 | never arises with two rocks (1 act); not in X1; no Level 2 count uses it |
| "One acts on the other" | SUPPLIED (wording) | EJECTED from Level 2 | merge content symmetric; actor/receiver is not Level 2 content |
| E on merged blocks | SUPPLIED (L2-S3 clause) | SUPPLIED as named extension X2 | two-rock AX has one act and never merges an output |
| Non-completion event, +0 branch | SUPPLIED (L2-S3) | EJECTED | indistinguishable from no event (T11); merge runs without it |
| +1 per act | SUPPLIED/DERIVED | DERIVED | counting acts |
| L2-S4 c(S) | SUPPLIED | SUPPLIED (definition) | unchanged |
| T1, T3, T5, T6, T7, T9, T10 | DERIVED | DERIVED at n = 2; CONDITIONAL on X1+X2 for general n | general n and block merging are named extensions |
| T8 C(b, 2) | DERIVED | DERIVED at n = 2; CONDITIONAL on X1 | L1 D6 now conditional |
| T4 no partial transfer | DERIVED (with caveat) | DERIVED | AX has one output form |
| T4/T5 +0 / non-completion parts | DERIVED | EJECTED | object ejected (T11) |
| T2, T11, §3 symmetry, before/after | DERIVED | DERIVED | unchanged (T11 now the ejection argument) |
| New DERIVED count | — | slot histories n!(n − 1)!, set chains n!(n − 1)!/2^(n−1) | receiver/donor bit per act exists only with slot positions |

### Q5. Re-run verdict
CLOSED (narrowed). Level 2 = the AX act counted: k = number of acts (k = 0 before the first), k + b = n, c(S) = |S| − 1, Σ c = k, one output form — DERIVED at n = 2, CONDITIONAL on X1+X2 for general n. Per-event position stays SUPPLIED as the form of AX. Cross-event slot persistence, "one acts on the other", and the non-completion/+0 branch are EJECTED from Level 2. Not used: time, c, velocity, λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π.
