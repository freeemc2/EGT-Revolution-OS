# Life reversal: new axiom, or the same rule with reversed initiative? (2026-12-09)

Labels: **[derived]** follows by stated math from stated inputs (finite-model checks in `life_check.out`, reproduced below); **[supplied]** given input; **[asserted]** stated without derivation, or a stated choice; **[derived-from-strip]** a verdict that a candidate fails a sealed criterion. Data labels do not occur: no measurement is used.
Counting convention: the framework has counts only. Ordering means count index (the position of a completed transfer in the sequence of completed transfers). No clock, no rate, no c enters.
Repo base: freeemc2/EGT-Revolution-OS `61b7f1e`.

## 0. Seal
Sealed before any repository file was read.

| Item | Value |
|---|---|
| File | SEALED_RULES.md (box: /workspace/egt_audit/life_reversal/) |
| SHA-256 | `5758cae9e83839c18027ebc4b28d4171f67409fef55d6275756ad50e7e0edf4a` |
| Sealed | 2026-12-09 06:02:21 EST |
| Check script | life_check.py `5820ea3825eef24a31a4f4716ffdca1d0c6cebb1ba4f27ac310892741e0e4e08`; output life_check.out `4c24555d716d96f28c06d87c0f917c86192a108fc72ffbef23dc1a09138ff06a` |

Supplied (verbatim) [supplied]:
> "LIFE REVERSAL DERIVATION: The two-rock transfer arrow runs event-to-count in physics. Life runs count-to-event — the organism spends a stored transfer to initiate before the environment demands it. Derive whether this is a new axiom or the same rule with reversed initiative. Check repos for any prior file on this reversal."

Axiom [supplied]: E(A,B) = (A∪B, ∅).
Sealed decision rule:
- **Same rule:** count-to-event is expressible with E alone, through a relabeling or a reordering of the same E applications, with no new operation.
- **New axiom:** it requires an operation E lacks (spending as count removal, deferral, or an initiative orientation).
- **Undetermined:** it rests on orientation or storage that is neither derived nor supplied.

Inputs carried from the distinction strip (box: /workspace/egt_audit/hinges/distinction/v2/distinction_strip_2026-12-09.md; not pushed) [derived there]: E(A,B) = E(B,A); count conservation |A∪B| = |A|+|B| holds iff A∩B = ∅; E(A,A) = (A,∅) registers no count.

## 1. Prior files
Search of theory/, README.md, predictions/, drafts-unpublished/, balance/, empirical/, hardware/, lightning-equalization/ and code/*.md in EGT-Revolution-OS, and of physics/, crew/, rules/ and the top-level files of claude-memory (`0753184`), for: life, living, alive, organism, initiative, initiate, reversal, count-to-event, event-to-count, anticipat*, stored transfer, spend, arrow. [measured search result]

**No file states a life reversal, a count-to-event arrow, an organism, or a stored transfer. [measured]** The hits that touch nearby words:
- `README.md:81` "Not a claim of biological rejuvenation, disease cure, or antigravity." A non-claim.
- `theory/maxwell_strip_induction_2026-12-09.md:74` "Ordering: the axiom says counts accumulate. [supplied] A before/after index k on completions is read from 'accumulate'; the set of counts itself carries no order and no metric." Ordering is a count index, [asserted] from "accumulate" (`:143`, O1).
- `theory/maxwell_strip_induction_2026-12-09.md:123` "counts only accumulate, so ΔM_n ≥ 0 … That case has no count form here." No count removal.
- `theory/horizon_compression_ratio_2026-12-09.md:61` "Nothing is removed (no count-removal operation in the axiom)."
- `theory/two_rocks_core_derivation_2026-12-08.md:107` (1.2) "one rock acting on the other" (an oriented phrase); `:109` (1.3) "complete / not complete"; `:117` (2.1) "Each completed transfer is one count. Counts accumulate."
- `theory/egt-core-reduction.md:78,81` "its inverse (separation)", "applications of E or its inverse".
- claude-memory `physics/theory/project_egt_two_rocks.md:16` "move one rock from right hand to left" (an oriented transfer); `:18` "The zero is not absence."
- The only "arrow" hit is the phrase in the supplied text itself; no repo file uses "arrow" for the transfer. [measured]

## 2. Strip of the supplied text
Each phrase is stripped to its postulate and rebuilt in counts. Time-like words ("before", "demands") become count index.

| Phrase | Postulate it leans on | Count form | Label |
|---|---|---|---|
| "arrow runs event-to-count" | an orientation of the transfer; a count follows its event | a count is a completed transfer (2.1); a count has no existence without its completion | the orientation is [asserted]; the identity count = completed event is [supplied] |
| "count-to-event" | a count that exists before its event | literal reading contradicts 2.1: a count without a completed transfer is not a count | not statable as a count [derived] |
| "stored transfer" | a store | a transfer in state "not complete" (1.3) that stays available | see 3.1 |
| "spends" | removal from the store | completion of an available pair, which adds one count | see 3.2 |
| "initiate" | an initiator | a selector that picks which available pair completes at the next count index | see 3.3; no selector in E |
| "before the environment demands it" | an ordering in time | count index i for the organism's transfer, j > i for the environment's transfer | ordering is count index [asserted] |
| "organism", "environment" | a partition of the rocks into an inside and an outside | a split of the rock set into two subsets | needs the distinction and the boundary (hinge, 4) |

## 3. Derivation
Finite model: n labeled singleton rocks; state = the set of currently available disjoint sets; a move = E applied to two available sets. (n = 4 gives 18 complete histories; formula n!(n−1)!/2^(n−1) = 18 [derived].)

### 3.1 A store needs no new object
- Axiom 1.3: a transfer either completes or it does not [supplied].
- An unmerged disjoint pair (A,B) is available until a move uses one of its members. A merge that uses neither member leaves the pair available (checked: after E(c,d) the pair (a,b) is still available) [derived].
- No count-removal operation exists [derived earlier; `horizon_compression_ratio_2026-12-09.md:61`], so nothing deletes an available pair. Availability persists by the absence of removal.
- So "stored transfer" = an available disjoint pair on which E has not been applied. A "held count" is a potential count. A potential count is not a count under 2.1. [derived]
- Result: storage is built from E plus the absence of removal. It is not a new operation. [derived]

### 3.2 Spending is completion, not removal
- Applying E to the stored pair completes the transfer and adds one count. The closed set gains a count and loses none [derived].
- "Spend" in the sense of count removal from the closed set is not available. The inverse of E is a relation, not a function: on subsets of {0,1,2}, E over disjoint pairs has 8 outputs and one output has 8 preimages, so (A∪B, ∅) does not determine (A,B) [derived]. "Separation" (`egt-core-reduction.md:78`) cannot be a count-removing operation.
- Result: spending = completing. No new operation. [derived]

### 3.3 Early completion is a reordering
- For disjoint pairs (a,c) and (b,d), E commutes: both orders reach {a∪c, b∪d} (checked) [derived].
- Over all 18 histories of 4 rocks, the standalone pair (a,c) completes at count index 1 or 2 (checked). The histories with (a,c) at index 1 and at index 2 reach the same final state with the same number of counts (3) (checked) [derived]. So "completing a stored pair at a lower count index than the environment's pair" is a reordering of the same E applications.
- All 18 histories end in the same state (the union of all rocks) with exactly n − 1 = 3 completed transfers (checked) [derived]. The count content does not depend on the path.
- For overlapping pairs (a,b) and (a,c): after E(a,b), a is inside {a,b}, so the standalone pair (a,c) is no longer available; {a,b} can merge with c instead (checked) [derived]. An earlier completion changes which pairs remain available, and it never changes the count total.
- A store cannot be spent on itself: E(S,S) = (S,∅) adds 0 to the content (checked, S = {0,1}). A completion needs a disjoint partner [derived]. So an organism's initiating transfer always pairs with something other than itself.
- Result: count-to-event, read as "a stored pair completes at a lower count index than another pair", is a reordering of E applications with no new operation. [derived]

### 3.4 What E does not contain: the selector
- In 3.3 every history is an E-sequence; E does not say which available pair completes next. The choice of history (the path in the lattice) is a selection that E, being symmetric, does not carry. [derived]
- "Initiative" = attribution of the selection to one side (the organism), and "demand" = attribution to the other (the environment). Both attributions assign the same E-sequence, with the same counts and the same final state (3.3). The difference between "physics" and "life" histories is therefore not visible in E, counts or final state. [derived]
- An attribution of a selection to a side needs an orientation (a first mover) and a partition of the rocks into inside and outside. E(A,B) = E(B,A) supplies neither. [derived]
- The unqualified count-to-event reading (a count that exists before its event) is unstatable (section 2) [derived].

## 4. Verdict
**By the sealed rule: SAME RULE, for the content that E can express.** [derived]
- Chain: store = available unmerged disjoint pair (3.1) → spend = completion that adds a count (3.2) → early initiation = reordering of E applications (3.3) → no new operation is needed.
- The sealed test for a new axiom (count removal, deferral as an operation, or an initiative orientation inside E) is not met for the first two. Deferral is not an operation; it is the absence of an application, which the axiom's "complete / not complete" and the absence of removal already provide.
- **What "reversed initiative" adds:** only a label on a selection. The reversal is a relabeling (the sealed rule counts relabeling as same rule), and it has no E-content: both arrows give identical counts and final states. [derived]
- **Not shown:** that anything makes a selection by an organism rather than by the environment. The selector (who picks the next pair) is an orientation that is neither derived nor supplied. For that part the sealed rule gives **UNDETERMINED**, and it stays open (H1). [asserted: open]
- The statement "Life runs count-to-event" is [asserted] in the record. As a literal count-before-event it is unstatable; as a stored pair completing at a lower count index it is the same rule. [derived]

## 5. Record conflicts (stated; none reconciled)
- **RC1** `two_rocks_core_derivation_2026-12-08.md:107` (1.2) "one rock acting on the other" and `project_egt_two_rocks.md:16` "move one rock from right hand to left" are oriented. E is symmetric (E(A,B) = E(B,A)). The supplied "arrow" and "initiative" rely on the oriented reading.
- **RC2** `maxwell_strip_induction_2026-12-09.md:74,143` takes count ordering as [asserted] from "accumulate". This file uses count index as the only ordering, which inherits that status.
- **RC3** The supplied text calls the transfer arrow "event-to-count" in physics. No repo file states an arrow for the transfer. `egt-core-reduction.md:78` lists an inverse (separation); here the inverse is a relation that does not remove counts (3.2).
- **RC4** t89u item 2 (queued, not run): a boundary "that holds" distinguishes the rocks. The distinction strip (box) finds a boundary presupposes distinction. "Organism" and "environment" (the inside and the outside) are a partition, so this file's initiative claim depends on that open item.
- **RC5** claude-memory `insight_unified_coupling.md:58` (distinguishability axiom, "merged into one loses distinguishability") vs E(A,B) = (A∪B, ∅), where the merge is the transfer itself (distinction file RC5). Unchanged.
- **RC6** Earlier arithmetic in this record (Maxwell strip, horizon file) found that count-out = count-in at every shell and that the Mersenne recurrence is monotone. Nothing in this file contradicts it: the reordering changes no count.

## 6. Open hinges
- **H1** The selector: what picks the next completing pair, and how its attribution to an organism or an environment is defined. Neither E nor the record supplies it. This is the same item as hinge DH6 (orientation) in the distinction strip.
- **H2** Organism and environment as a partition of the rocks, and "a boundary that holds" (t89u item 2): not derived.
- **H3** Count ordering is [asserted] from "accumulate" (RC2); a derived ordering is not available.
- **H4** Whether a potential count (3.1) is a legitimate object in the count framework, since 2.1 defines a count as a completed transfer. It is used only as the unmerged pair, with no count value.
- **H5** An observable that distinguishes a history chosen by one side from a history chosen by the other. None exists in counts (3.4). A test would need a count quantity that depends on the path, and none was found: total count n − 1 and the final state are path-independent.
- **H6** The model is finite and uses singleton rocks; composite rocks, repeated merges at the floor and the Mersenne structure are not tested here.

## 7. Not used
No time quantity, no c, no velocity dimension. α/137 is not used; the quadratic X² − 137X + 402 = 0 does not appear. λ is not used. No sealed file is edited.
