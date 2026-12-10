# Level 3 — FLOOR: where subdivision terminates; Mersenne integers 2^n − 1 (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 3 of 8. Seal: `level3_floor/SEALED_RULES.md`, SHA-256 `abb69de08a750da4f993dbafd5d7ac5fb420d5d6624bed586bba897970d2e21f`, sealed 2026-12-10 05:50:10 EST, before any file read. Files read after sealing: `theory/level1_axiom_2026-12-10.md` (commit `a659e38`) and `theory/level2_transfer_2026-12-10.md` (commit `1d1eaef`) only.
Labels: DERIVED (follows from Levels 1–2 by the stated steps), SUPPLIED (taken as given, not reduced), ASSERTED (stated, not shown). Framing: collective EGT / Two Rocks.
No time factor, no c, no velocity. "Adding a rock" below is a counting device on the ground set, not an event and not a time.

## 1. Inputs (cited, not re-derived)
- Level 1: S1 (rock = one-member set {X}, interior not opened), S2 (rocks pairwise distinct), S3, S4 (integer counting, equality); D1–D7.
- Level 2: L2-S1 (block = non-empty rock set; ∅ is not a block), L2-S2 (E(A, B) = (A ∪ B, ∅) on disjoint non-empty blocks), L2-S3, L2-S4; T1–T11. In particular T1 (|A ∪ B| = |A| + |B|), T2 (E(A, A) excluded), T3 (blocks pairwise disjoint in every state), T4 (no splitting operation defined), T5 (one completion: b → b − 1, exactly one new block), T7 (n − 1 completions max), T9 (c(S) = |S| − 1, c(A ∪ B) = c(A) + c(B) + 1).
- L3-S1 (SUPPLIED, reading of "overlap rule" from the t99u brief) The *overlap count* counts candidate blocks as subsets of the ground set R of n rocks, without requiring them to be disjoint from one another. Two counted blocks may share rocks. Disjointness (T3) is a rule inside one state, not across different states or histories. Levels 1–2 do not define an "overlap rule"; this reading is supplied here.

## 2. The floor (where subdivision terminates)
- F1 (DERIVED, L2-S1) Lower bound. Every block is non-empty, so |S| ≥ 1. Size 0 is ∅, which is not a block. Sizes are integers (S4), so nothing lies between 0 and 1.
- F2 (DERIVED, S1 + L2-S1) The bound is attained: each singleton {X} is a block (the initial state, L2-S1). With T9, c({X}) = 0.
- F3 (DERIVED, T4 + T5) No operation goes downward. E only merges (b → b − 1), and no splitting operation is defined (T4). No history produces a block smaller than a block it already had.
- F4 (DERIVED, T9, strict descent) Subdivision as reverse decomposition terminates at the floor. Any block S with |S| ≥ 2 was output by a completion E(A, B) with S = A ∪ B, A, B non-empty and disjoint. By T9, c(A) + c(B) + 1 = c(S), so c(A) < c(S) and c(B) < c(S). Repeating on A and B gives a strictly decreasing sequence of non-negative integers along every branch, so every branch stops. It stops exactly at c = 0, which by T9 is |S| = 1 (a singleton {X}). The decomposition of S has |S| floor pieces and c(S) = |S| − 1 merge steps (T9).
- F5 (SUPPLIED, not reduced) The singleton is the floor because S1 does not open a rock's interior. Levels 1–2 give no operation on the inside of {X}. F1–F4 show that the counts terminate at |S| = 1, c = 0. They do not show that a rock *cannot* have parts. That is supplied by S1.

Floor result (DERIVED given S1, L2-S1): subdivision terminates at |S| = 1, c = 0, the single rock. No smaller block and no fractional rock exists in Levels 1–3.

## 3. Mersenne integers 2^n − 1 from the overlap count
Let R = {r_1, …, r_n} be n distinct rocks (S2). The index on r_j is a label for counting only and assigns no order to the rocks.
- M1 (DERIVED, T1 + T3) Every block is a non-empty subset of R. Blocks are unions of singletons (F4), and E creates no rock (T1).
- M2 (DERIVED, L2-S2/S3 + T3 + T7) Every non-empty subset S ⊆ R is a block in some history. Start from the n singletons and apply E to the singletons of S one after another. Each step joins two disjoint non-empty blocks inside S, and |S| − 1 completions give the block S (T7 applied to the rocks of S). For |S| = 1 no completion is needed (F2).
- M3 (DERIVED, M1 + M2) The set of possible blocks (blocks in some state of some history) is exactly the set of non-empty subsets of R.
- M4 (DERIVED, S2 + S4 + M3) Count. Each rock of R is either in a subset or out of it. That is 2 choices per rock, and the rocks are distinct (S2), so different choices give different subsets: 2 × 2 × … × 2 = 2^n subsets. The empty subset is not a block (L2-S1). M_n = 2^n − 1.
- M5 (DERIVED, M3, adding one rock) Recurrence. Write M_{n−1} for the non-empty subsets of R∖{r_n}. The non-empty subsets of R that contain r_n are {r_n} itself and {r_n} ∪ S for each of the M_{n−1} non-empty S ⊆ R∖{r_n}. Here r_n ∉ S, so {r_n} ∩ S = ∅ and each {r_n} ∪ S is an admissible E output (L2-S2) with |{r_n} ∪ S| = |S| + 1 (T1). So the new blocks number o_n = 1 + M_{n−1}, and M_n = M_{n−1} + o_n = 2 M_{n−1} + 1 with M_0 = 0 (no rocks, no blocks).
- M6 (DERIVED, M5 + M4) o_n = 1 + (2^{n−1} − 1) = 2^{n−1}, and M_n = o_1 + o_2 + … + o_n = 1 + 2 + … + 2^{n−1} = 2^n − 1. The "+1" in the recurrence is the new floor block {r_n} (F2). The doubling is the M_{n−1} old blocks plus their M_{n−1} unions with r_n.
- M7 (DERIVED, M3 + S4) By size, M_n = C(n,1) + C(n,2) + … + C(n,n). The size-1 term is n, the floor blocks (F2). The size-2 term is C(n, 2), the Level 1 pair count (D6) and the Level 2 initial pair count (T8).
- M8 (DERIVED, values) M_1 = 1, M_2 = 3, M_3 = 7, M_4 = 15 (o_n = 1, 2, 4, 8). Each is 2^n − 1 with the value of n put in.

## 4. What the overlap count is and is not (stated plainly)
- O1 (DERIVED, M3 + L3-S1) M_n = 2^n − 1 counts distinct *possible* blocks across all histories, as overlapping subsets of R. Two of them can share rocks: for n ≥ 2, {r_1} and {r_1, r_2} are both counted and {r_1} ∩ {r_1, r_2} = {r_1} ≠ ∅.
- O2 (DERIVED, T3 + T6) Blocks that share rocks never sit together in one state, because blocks in a state are pairwise disjoint (T3). The number of blocks alive at once is b = n − k ≤ n. For n ≥ 2, 2^n − 1 > n, so M_n is never the number of blocks alive at once (equality holds only at n = 1).
- O3 (DERIVED, T5 + T7) One complete history shows exactly 2n − 1 distinct blocks: the n singletons plus one new block per completion, n − 1 completions. This matches 2^n − 1 only for n = 1, 2 (1 = 1, 3 = 3). For n = 3 it is 5 versus 7. So 2^n − 1 is not the count of any single history. It is the overlap count over all histories (L3-S1).
- O4 (DERIVED, M4) 2^n − 1 does not fix n. Every integer n ≥ 1 gives a Mersenne integer, and Levels 1–3 contain no rule that selects one value of n. 1023 needs n = 10 and 63 needs n = 6. Any such value is SUPPLIED if used, and none is derived here. n stays a free integer index at Level 3.
- O5 (not claimed) No primality of 2^n − 1 is claimed or used. No 64, no 32, no ring, no polarity, no geometry and no π appears at this level.

## 5. Summary of labels
- SUPPLIED: Level 1 S1–S4; Level 2 L2-S1–S4; L3-S1 (the overlap-count reading); F5 (a rock has no interior parts, which is S1 itself).
- DERIVED: F1–F4 (floor |S| = 1, c = 0; reverse decomposition terminates); M1–M8 (possible blocks = non-empty subsets, M_n = 2^n − 1, o_n = 2^{n−1}, M_n = 2M_{n−1} + 1); O1–O4 (overlap count vs. simultaneous b ≤ n vs. 2n − 1 per history; n free).
- ASSERTED: none.
- Open, not resolved here: why the overlap count (across histories) rather than a per-state or per-history count should be the physical count. L3-S1 supplies it; nothing in Levels 1–3 selects it. The value of n is open.
- Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, time, c, velocity.

## 6. Verdict
CLOSED. Break criteria (sealed): the floor used no input beyond Levels 1–2 except as labeled SUPPLIED (S1, L2-S1). 2^n − 1 came from n distinct rocks plus E/union counting (M2–M6). M_n is stated not to be the simultaneous block count (O2, O3). n is stated free (O4). Levels 1–2 are cited, not re-derived, and not contradicted.

## Strip-and-Rebuild Re-Run (2026-12-10, Supersedes Prior Seal)

Brief t104u (t103u strip-and-rebuild; t102u reach-back to re-sealed Levels 1–2). Seal: `rerun_L1_L4/level3/SEALED_RULES.md`, SHA-256 `12f6dcc25f3d1b67e339fa8ca99d7b92ad2cd292ef519326437b38c02b97586c`, sealed before this file was read. Other files read: re-sealed Level 1 (`aaa8768`) and Level 2 (`8cbfa71`). The section above (old seal, file SHA-256 `852f7aec…`) is kept byte-for-byte and is superseded here.
Labels: DERIVED, SUPPLIED, ASSERTED, EJECTED, CONDITIONAL (correct count given named extensions X1, X2, X3).

### G1. Base carried from re-sealed Levels 1–2
AX (SUPPLIED). A ≠ B, disjointness (DERIVED). Set frame, 0–2 counting (SUPPLIED). X1: n ≥ 2 distinct rocks (SUPPLIED extension). X2: AX applies to merged blocks (SUPPLIED extension). k = count of acts, k + b = n, c(S) = |S| − 1 (DERIVED at n = 2; CONDITIONAL on X1+X2). Per-event position SUPPLIED (AX form). Slot persistence, non-completion: EJECTED. Rock "not opened": ASSERTED boundary. All counts below use the set reading (no slot persistence).

### G2. Enumeration (set reading, `rerun_L1_L4/level3/check_l3.py`, n = 1…7)
| n | blocks reachable over all histories | 2^n − 1 | blocks in one complete history | 2n − 1 | max blocks at once | complete histories | reachable blocks containing a fixed rock | 2^(n−1) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 3 | 3 | 3 | 3 | 2 | 1 | 2 | 2 |
| 3 | 7 | 7 | 5 | 5 | 3 | 3 | 4 | 4 |
| 4 | 15 | 15 | 7 | 7 | 4 | 18 | 8 | 8 |
| 5 | 31 | 31 | 9 | 9 | 5 | 180 | 16 | 16 |
| 6 | 63 | 63 | 11 | 11 | 6 | 2,700 | 32 | 32 |
| 7 | 127 | 127 | 13 | 13 | 7 | 56,700 | 64 | 64 |
Every single history (every one, not on average) shows exactly 2n − 1 blocks; 0 exceptions.

### G3. Strip of the Mersenne 2^n − 1 (mandatory audit)
- Pure two-rock AX (n = 2): the blocks are {A}, {B}, {A, B}: 3 = 2^2 − 1 = 2·2 − 1. One history, one act. Here the per-history count, the reachable count and the Mersenne value coincide. DERIVED from AX alone.
- n ≥ 3: a single history yields 2n − 1 blocks (DERIVED count, CONDITIONAL on X1+X2), and at most n blocks exist at once (b ≤ n). 2^n − 1 appears only when blocks are pooled across *all* histories: S counts if *some* sequence of AX acts produces S. That pooling is not an AX act and is not in X1 or X2. It is a third extension:
  - X3 (SUPPLIED, ensemble quantification, quarantined): "count every block reachable in some history, pooled over all histories, overlaps allowed." (Old L3-S1 reading, now named as an extension.)
  - Given X1+X2+X3: reachable blocks = non-empty subsets of R (M1–M3), count 2^n − 1 (M4), recurrence M_n = 2M_{n−1} + 1 (M5), o_n = 2^(n−1) (M6), size split Σ C(n, j) (M7). All CONDITIONAL, all exact (enumeration above, 0 mismatches n = 1…7).
- Status test on X3 as a *physical* rule (old L3-S1 + §5 open item "why the overlap count is the physical count"): the merge runs without pooling across histories; nothing in AX, X1 or X2 selects the pooled count over the per-history 2n − 1 or the per-state b. So "2^n − 1 is the physical floor count of the merge" is EJECTED. 2^n − 1 survives only as a CONDITIONAL combinatorial count of the X3 ensemble.
- Slot persistence (ejected at Level 2) does not affect any count in this level: reachable sets and per-history counts are the same in both readings.

### G4. Strip of the floor
- F1 |S| ≥ 1: DERIVED (blocks are non-empty, re-sealed L2).
- F2 floor attained by singletons, c = 0: DERIVED (AX inputs are {A}, {B}).
- F3 no downward operation: DERIVED (AX has one output form, a union; no split form exists).
- F4 reverse decomposition terminates at |S| = 1 after |S| − 1 steps: n = 2 DERIVED ({A, B} → {A}, {B}, 1 step); general CONDITIONAL on X1+X2.
- F5 "a rock cannot have parts" (SUPPLIED from S1): EJECTED. Level 1's "not opened" is now an ASSERTED boundary, and the merge runs without any claim that a rock has no parts; it only never opens one. What survives (DERIVED): AX gives no operation inside a rock, so counts stop at |S| = 1, c = 0. Indivisibility of a rock is not claimed.

### G5. Strip of every other old item
- L3-S1 overlap-count reading: SUPPLIED → SUPPLIED as named extension X3 (combinatorial count) and EJECTED as physical selection rule (G3).
- M1 every block is a subset of R: DERIVED (n = 2); CONDITIONAL on X1+X2.
- M2 every non-empty subset is reachable in some history: CONDITIONAL on X1+X2 ("some history" is X3's quantifier; reachability of one named S by one explicit sequence is X1+X2 only).
- M3–M7: CONDITIONAL on X1+X2+X3 (were DERIVED).
- M8 values: M_2 = 3 DERIVED (AX); M_1 = 1 degenerate (one rock, no AX act); M_3 = 7, M_4 = 15 CONDITIONAL.
- O1 2^n − 1 counts possible blocks across histories with overlap: DERIVED as a statement about X3 (it says what X3 counts).
- O2 simultaneous b ≤ n < 2^n − 1 for n ≥ 2: DERIVED (CONDITIONAL on X1+X2 for n ≥ 3).
- O3 one history = 2n − 1, equal to 2^n − 1 only at n = 1, 2: DERIVED (enumeration, every history, n = 1…7). Promoted: it is now the main per-history count of the floor level.
- O4 n free: DERIVED; n is the free parameter of X1.
- O5 no primality, no 64, 32, ring, polarity, geometry, π: unchanged.

### G6. Delta vs Old Seal
| Item | Old label | New label | Reason |
|---|---|---|---|
| F1, F2, F3 | DERIVED | DERIVED | unchanged; chains now rest on re-sealed L2 |
| F4 decomposition terminates | DERIVED | DERIVED at n = 2; CONDITIONAL on X1+X2 | general n needs X1, X2 |
| F5 rock has no parts | SUPPLIED | EJECTED | L1 "not opened" is only an ASSERTED boundary; merge runs without indivisibility |
| Floor "counts stop at \|S\| = 1, c = 0" | DERIVED given S1 | DERIVED (no S1 dependence) | AX has no operation inside a rock |
| L3-S1 overlap count | SUPPLIED | SUPPLIED as X3 (ensemble extension) | pooling across histories is not an AX act |
| "2^n − 1 is the physical floor count" | open / implied by verdict | EJECTED | nothing selects the pooled count over 2n − 1 per history or b per state |
| M1 | DERIVED | DERIVED (n = 2) / CONDITIONAL X1+X2 | general n |
| M2 | DERIVED | CONDITIONAL X1+X2 (existential = X3) | "some history" is ensemble |
| M3–M7 (M_n = 2^n − 1, o_n = 2^(n−1), recurrence, Σ C(n, j)) | DERIVED | CONDITIONAL on X1+X2+X3 | require the ensemble pooling |
| M8 M_2 = 3 | DERIVED | DERIVED from AX alone | per-history = pooled at n = 2 |
| M8 M_3, M_4 | DERIVED | CONDITIONAL | as M3–M7 |
| O1 | DERIVED | DERIVED (describes X3) | unchanged in content |
| O2, O4, O5 | DERIVED / not claimed | unchanged | — |
| O3 per history 2n − 1 | DERIVED | DERIVED, promoted to the per-history floor count | every history, n = 1…7, 0 exceptions |

### G7. Re-run verdict
CLOSED (narrowed). The floor survives: counts stop at |S| = 1, c = 0, no downward operation (DERIVED). Rock indivisibility is EJECTED. Per history the merge shows 2n − 1 blocks and at most n at once (DERIVED, CONDITIONAL on X1+X2 for n ≥ 3). The Mersenne 2^n − 1 and o_n = 2^(n−1) survive only as CONDITIONAL counts of the named ensemble extension X3; as a physical floor count of the merge they are EJECTED. From AX alone (n = 2) the only Mersenne value is 3. n stays free. Not used: time, c, velocity, λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π.
