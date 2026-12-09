# The separation: what is "a boundary that holds"? — Two Rocks (2026-12-09)

Labels: **[derived]** follows by stated math from stated inputs (finite-model checks in `boundary_check.out`, reproduced below); **[supplied]** given input; **[asserted]** stated without derivation, or needs an operation E lacks; **[derived-from-strip]** a verdict that a candidate fails a sealed criterion.
Counting convention: count index k = number of completed E applications so far (k = 0: none). "Before", "after", "holds over" mean count index. No clock, no rate, no c.
Repo base: freeemc2/EGT-Revolution-OS `2a170c6`.

## 0. Seal
Sealed, including the operational definitions of fail and repair, before any repository file was read.

| Item | Value |
|---|---|
| File | SEALED_RULES.md (box: /workspace/egt_audit/separation_boundary/) |
| SHA-256 | `0a78c7a75ed6f0f2892d1443cf77f12e7a280b30aa9e3246136e5973d582e3d1` |
| Sealed | 2026-12-09 06:07:24 EST |
| Check script | boundary_check.py `9630f8837f089753cf7653260e4fe36798a483e1b20b39dd98213c86350484da`; output boundary_check.out `ec93c084857a9b3f4fa7fcf6b487b07d42be89cc95ca7bd93d65e4098f0052bb` |

Supplied (verbatim) [supplied]:
> "THE SEPARATION: Below the transfer, before any crossing, two rocks are distinguished by a boundary that holds. Derive what the boundary IS from two-rock primitives alone — no imported topology. Brian traces this to life: a boundary that holds is one that can fail and be repaired, and the repair is the first count."

Axiom [supplied]: E(A,B) = (A∪B, ∅). Carried results [derived earlier, box files]: E(A,B) = E(B,A); |A∪B| = |A|+|B| iff A∩B = ∅; E(A,A) = (A,∅) registers no count; no count-removal operation; the inverse of E is a relation, not a function; distinction is irreducible and a boundary or partition presupposes it (distinction strip, candidate b); a store is an available unmerged disjoint pair (`theory/life_reversal_2026-12-09.md` §3.1).

Sealed definitions:
- **Model.** n labeled singleton rocks. State = the set of available blocks (pairwise disjoint sets of rocks). Move = E on two available blocks. A designation splits the rocks into O (inside) and X (outside); it is a labeling, not part of E.
- **Boundary** Bd(A,B) := A∩B = ∅ for blocks A, B. **Designated boundary** Bd(O,X) := no available block meets both O and X.
- **Holds** at count index k: Bd is true after k moves and stays true across every following move until a move involves it.
- **Fail:** F1 overlap (A∩B ≠ ∅ for sets treated as separate; outside the E-reachable states); F2 crossing (E applied to a block meeting O and a block meeting X).
- **Repair:** a state reached from a failed state in which Bd(O,X) is true again for the same designation, with no count removed. Tested under (i) E only; (ii) E plus the inverse relation (splitting a block into two disjoint blocks); (iii) redesignation of (O,X).
- **Decision rule.** Derived: the boundary equals the disjointness condition, or is built only from blocks, E and count index. Asserted: it needs a holding or repair operation E lacks. "Repair = first count" reduces only if a failed state exists at index 0 and an E move at index 1 yields Bd for the same designation.

## 1. Prior files
Search of EGT-Revolution-OS (theory/, README.md, predictions/, drafts-unpublished/, balance/, empirical/) at `2a170c6` and claude-memory (`0753184`: physics/, crew/, rules/, top-level canon files) for boundary, separation, membrane, repair, "that holds", partition. [measured search result]

**No file derives a boundary from E, defines a repair, or treats "a boundary that holds". "Repair" does not occur in any physics file. "Membrane" does not occur. [measured]** Nearby hits:
- `theory/two_rocks_core_derivation_2026-12-08.md:121` (2.3) "The floor is where counting terminates, the boundary below which no further subdivision is possible." [supplied] A boundary of subdivision, not between rocks.
- `theory/egt-core-reduction.md:121` "It encodes information on its boundary (holographic behavior)." A black-hole statement; boundary undefined.
- `theory/maxwell_strip_gauss_2026-12-09.md:98,100,150` "flux through the boundary of shell n" is an interpretation [asserted]; "No transfer-crossing operator is defined in the axiom. [asserted]" This file's F2 defines a crossing as an E move across a designation, which is not a crossing operator.
- claude-memory `egt_reconstruction_from_two_rocks.md:27` "(1 + 2r) … the growth of the shared boundary between the two rocks." A kernel reading; the boundary is undefined there.
- claude-memory `physics/theory/egt_compute_frame.md:65` "P1 two states → locked (below floor) vs unlocked (above); the gate is the boundary." A bench-frame reading.
- `theory/life_reversal_2026-12-09.md:52,95,101` (RC4, H2): organism/environment partition and "a boundary that holds" listed as an open item. This file is that item.
- `theory/egt-core-reduction.md:78,81` "its inverse (separation)": separation as an inverse operator.

## 2. Derivation
### 2.1 What the boundary is [derived]
- For blocks A, B the relation Bd(A,B) = (A∩B = ∅) is the exact condition under which E(A,B) conserves count (carried result). For singleton rocks it equals a ≠ b.
- So the boundary between two rocks (or two blocks) **is the disjointness relation**, built only from blocks, set intersection and the empty set. No topology, no space and no metric enters. [derived]
- Dependence on distinction [derived-from-strip]: disjointness is "not each other" for blocks. The boundary is distinction applied to blocks, not something below it. Distinction is an input here, not an output.
- It exists at count index 0, with no count and no transfer. This agrees with "below the transfer, before any crossing". [derived]
- The boundary involves no operation: it is a relation on available blocks.

### 2.2 What "holds" is [derived]
- E on available blocks preserves pairwise disjointness in every reachable state (n = 4: 15 reachable states, invariant true in all) (check 1).
- Bd(a,b) held across the move E(c,d) (check 13). The boundary between two rocks persists until a move puts both in one block.
- A move consumes exactly one inter-block boundary. Number of blocks after k counts is n − k; the boundary count C(b,2) runs 6, 3, 1, 0 for n = 4 (checks 2, 3). The n − 1 counts of a complete history are the n − 1 boundaries consumed. [derived]
- So "holds" = the absence of a completed E across it. No holding operation is needed; this is the same absence that makes a store in the life-reversal file. A stored transfer **is** a held boundary. [derived]
- Designated boundary (organism/environment, life-reversal H2): Bd(O,X) holds under moves inside O or inside X. A move across makes a block meet both. For n = 4, O = {a,b}, X = {c,d}: the first crossing falls at count 1 in 12 of 18 histories, at count 2 in 4, at count 3 in 2; every complete history crosses (check 5). Internal moves possible before a crossing is forced: (|O|−1) + (|X|−1) = n − 2. Checked for n = 4, 5, 6: the crossing falls by count n − 1 at the latest (check 15). A designated boundary holds for at most n − 2 counts. [derived, finite model]

### 2.3 What "fail" is [derived]
- **F2 crossing:** a completed E with one argument meeting O and the other meeting X. It is itself a count at index k ≥ 1. So a failure by crossing is a count. [derived]
- **F1 overlap:** E applied to overlapping sets gives one block of size |A∪B| and loses |A∩B| (check 11: E({0,1},{1,2}) gives 3 of 4, loss 1). The state is outside the reachable states of 2.2, which start from disjoint blocks. [derived]

### 2.4 What "repair" would be [asserted]
- **(i) E only:** from a crossed state the reachable states by E alone are 5, none with Bd(O,X) true (checks 4, 7). Bd(O,X) false is absorbing, because blocks only coarsen and a block meeting both stays inside a larger block. **E has no operation that restores the boundary.** [derived]
- **(ii) E plus the inverse relation:** with block-splitting added, Bd(O,X) is restored (check 8). The split is not a function (the full block of 4 rocks has 7 splits; check 9) and removes a completed E, which returns the state to count index k − 1. Count removal is absent from E. [derived] So repair needs an operation E lacks. [asserted]
- **(iii) Redesignation:** from the crossed state the 6 designations that are unions of blocks include none equal to (O,X) (check 10). Redesignation moves the boundary to a new place instead of restoring it. It is a labeling outside E. [asserted]
- Result: **repair is asserted**: it needs a count-removing or labeling operation that the axiom does not supply.

### 2.5 "The repair is the first count" [asserted; does not reduce]
Order by count index only.
- **Reading F2 (the failure is a crossing).** The failure is a completed E at index k ≥ 1. A repair must come after it, at an index above k, so it cannot be count 1. In addition no E restores the boundary (2.4 i). The statement is contradictory in E terms. [derived]
- **Reading F1 (the failure sits at index 0).** The failed state is an overlapping pair. Count 1 = E on that pair. The result is one block; pairwise disjointness holds trivially (check 14). It is statable as a repair of the state's disjointness, but it fuses A and B: the boundary between A and B no longer exists (A and B are not available as separate blocks), and count conservation is violated by |A∩B| (check 11). This reading restores the invariant and destroys the boundary. [derived]
- **What does reduce [derived]:** in every history count 1 consumes one inter-block boundary (2.2). The first count is the first crossing, and a boundary ends at the first completed E across it. So the first count is a **consumption** of a boundary, and a consumption is not a repair (nothing is restored).
- "A boundary that holds is one that can fail" is derived (2.3): it fails by a count. "And be repaired" is asserted (2.4). "The repair is the first count" is asserted: it holds only as the F1 fusion, which erases the boundary, and not for the designated boundary.

## 3. Verdict (split, by the sealed rule)
| Part | Verdict | Label |
|---|---|---|
| What the boundary IS | the disjointness relation Bd(A,B) = A∩B = ∅ on available blocks; for rocks, "not each other" | **derived** (from blocks, ∩, ∅, count index); it presupposes distinction and is not below it [derived-from-strip] |
| "holds" | absence of a completed E across it; persists under every move not crossing it; held for at most n − 2 counts for a designated boundary | **derived** |
| "fail" | a completed E across it (a count), or overlap outside the reachable states | **derived** |
| "repair" | needs count removal (block-splitting) or a redesignation; E has neither | **asserted** |
| "repair = first count" | contradictory for the crossing failure; statable for overlap only as fusion that erases the boundary | **asserted; does not reduce** |
| What the first count is | the first boundary consumed (first crossing) | **derived** |

## 4. Record conflicts (stated; none reconciled)
- **RC1 direction.** The supplied text says rocks are "distinguished by a boundary". The derivation here, and the distinction strip, give the opposite dependency: the boundary is distinction on blocks, kept as a relation until a crossing. Both statements are on record.
- **RC2 below the transfer.** The supplied text puts the boundary below the transfer. At count index 0 the disjointness relation exists with no count (agrees), but in this file it is also consumed by each count (the transfer ends the boundary it crosses). The supplied text pairs a boundary that holds with a repair; the derivation gives consumption.
- **RC3 repair as first count vs life-reversal.** `life_reversal_2026-12-09.md` §3.3 treats early completion as a reordering of E; here a completion across a designated boundary is a crossing, not a repair.
- **RC4** `egt-core-reduction.md:78,81` calls separation the inverse of E and lists it as a lattice edge. Here the inverse is not a function and removes a count (2.4 ii), so it is not an allowed operation of the axiom.
- **RC5** `maxwell_strip_gauss_2026-12-09.md:150` states that no transfer-crossing operator is defined. F2 defines a crossing as a predicate on an E move (a block meeting both sides), not an operator. The two statements do not conflict, but "crossing" in the supplied text ("before any crossing") now has a definition.
- **RC6** claude-memory `egt_reconstruction_from_two_rocks.md:27` ("growth of the shared boundary") and `egt_compute_frame.md:65` use "boundary" for a kernel factor and a bench gate; neither is this relation.
- **RC7** `two_rocks_core_derivation_2026-12-08.md:121` (2.3) uses "boundary" for the floor of subdivision; this file's boundary is between blocks. Different objects under one word.
- **RC8** `insight_unified_coupling.md:58` (claude-memory): "merged into one loses distinguishability, which the axiom prohibits". Here a merge consumes the boundary between its arguments (2.2); the distinction between the two original blocks is not retained at the block level.

## 5. Open hinges
- **BH1** Repair needs an operation E lacks (count removal, or redesignation). Whether the framework supplies one (a "living" operation) is not derived.
- **BH2** Redesignation is a labeling outside E. What fixes (O,X), and whether a designation can be made without a prior boundary, is open. Same as life-reversal H1 and H2.
- **BH3** The boundary is distinction on blocks. Whether it has content beyond distinction plus persistence across counts is not shown.
- **BH4** The holding bound n − 2 is computed for n = 4, 5, 6 only (singleton rocks, one designation). A proof for all n and for composite rocks is not given.
- **BH5** F1 overlap (a failed state at index 0) is outside the reachable states. The record does not say whether overlapping rocks exist.
- **BH6** Whether a crossing across a designated boundary should be read as a failure, or as the transfer itself (every E crosses a boundary). Both readings are consistent with 2.2.
- **BH7** The supplied "traces this to life" is not tested: no definition of life exists in the record, and no count observable distinguishes a designated boundary from any other designation.

## 6. Not used
No time quantity, no c, no velocity dimension. α/137 is not used; the quadratic X² − 137X + 402 = 0 does not appear. λ is not used. No sealed file is edited.
