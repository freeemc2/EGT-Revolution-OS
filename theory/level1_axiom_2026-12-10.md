# Level 1 — AXIOM: two distinct rocks, no action (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 1 of 8. Seal: `level1_axiom/SEALED_RULES.md`, SHA-256 `f8c994fb2bf5530a2abfe9d90b2df027aa42e4f19f17e25d5478ee511681a288`, sealed 2026-12-10 05:46:36 EST, before any file read.
Labels: DERIVED (follows from supplied inputs by the stated steps), SUPPLIED (input taken as given, not reduced), ASSERTED (stated, not shown). Framing: collective EGT / Two Rocks.

## 1. Supplied inputs (the whole of Level 1)
- S1 (SUPPLIED) There are rocks. A rock is one atomic unit: it is represented by the one-member set {X} of itself. Nothing inside a rock is opened at this level.
- S2 (SUPPLIED) Distinction: for rocks A, B, A ≠ B. For n rocks, every pair is distinct (pairwise).
- S3 (SUPPLIED) No action: no transfer, no completion count. Count of completions k = 0.
- S4 (SUPPLIED) Integer counting and equality are available (equality is reflexive and symmetric).

## 2. Derivations
- D1 (DERIVED, S2 + S4) Distinction is symmetric: A ≠ B ⇔ B ≠ A (equality symmetric). Distinction is irreflexive: X ≠ X is false for every rock. So a rock is never distinct from itself, and separation needs two rocks.
- D2 (DERIVED, S1 + S2) Disjointness: {A} ∩ {B} = ∅. Any common member would be a rock equal to both A and B, which gives A = B, contradicting S2. Shared membership = 0.
- D3 (DERIVED, D2) Disjointness is symmetric, and it is the same statement as distinction: A ≠ B ⇔ {A} ∩ {B} = ∅. Separation introduces no input beyond S2.
- D4 (DERIVED, D2) Element count: |{A} ∪ {B}| = |{A}| + |{B}| = 1 + 1 = 2. The sum rule holds because the intersection is empty (D2). Here ∪ is only a way of listing the two rocks together; it is not the action E and no completion is counted (S3).
- D5 (DERIVED, D1 + D4) Pair count, two rocks: the 2-element subsets of {A, B} number exactly 1, namely {A, B}. A 2-element subset needs two distinct members (D1), and only one such subset exists.
- D6 (DERIVED, S2 + D5, induction on n) Pair count, n rocks, P(n) = number of unordered distinct pairs.
  - P(1) = 0 (D1, no pair from one rock). P(2) = 1 (D5).
  - Adding rock n+1 creates the pairs {X, new} for each of the n existing rocks X. These are n pairs, all distinct from each other (different X) and from the earlier pairs (they contain the new rock). So P(n+1) = P(n) + n.
  - P(n) = 0 + 1 + … + (n−1) = n(n−1)/2 = C(n, 2). The closed form is integer arithmetic only (pair the first and last summand: each pair sums to n−1, there are n/2 of them). No rock ordering is used. The induction adds rocks one at a time as a counting device; it assigns no order to the rocks.
- D7 (DERIVED, D6) For n = 2, C(2, 2) = 1; for n = 3, C(3, 2) = 3; for n = 4, C(4, 2) = 6. Each is the n(n−1)/2 above with the value of n put in.

## 3. What Level 1 establishes
- Distinction A ≠ B is the single input (SUPPLIED), and disjointness {A} ∩ {B} = ∅ is the same statement (DERIVED).
- 2 distinct elements, 1 unordered distinct pair; C(n, 2) pairs for n rocks (DERIVED).
- The relation is symmetric and irreflexive (DERIVED).

## 4. What Level 1 does not establish (outside the boundary)
- No action or transfer E, no completion count (k = 0 held, S3). No count beyond 2 elements and the pair counts.
- No direction or polarity: the pair {A, B} is unordered; A→B versus B→A is not defined here.
- No ordering of rocks, no time factor, no c, no velocity, no geometry, no π.
- No floor or subdivision (a rock's inner structure is not opened; S1 is supplied, not reduced). That belongs to Level 3.
- The reading of a rock as a one-member set (S1) and the pairwise reading of S2 for n rocks are supplied, not derived.
- Not used: λ, δ, α, 1/137, r = 2.5, and the circular quadratic.

## 5. Verdict
CLOSED. Break criteria (sealed): no input beyond S1–S4 was needed, and 2, 1 and C(n, 2) came without ordering, direction or any excluded item.

## Strip-and-Rebuild Re-Run (2026-12-10, Supersedes Prior Seal)

Brief t104u (re-run under the t103u strip-and-rebuild standard; t102u reach-back). Seal: `rerun_L1_L4/level1/SEALED_RULES.md`, SHA-256 `5712b7bbb6739acd77493379b7c18779335b608a8034939bfd6e8320fd7fd01c`, sealed before this file was read. The section above (old seal, file SHA-256 `cc74d7fb…633b`) is kept byte-for-byte and is superseded by this section.
Labels: DERIVED (follows from the two-rocks merge by counting, shown), SUPPLIED (needed to state the merge at all; named, not reduced), ASSERTED (stated, not shown), EJECTED (cannot be rebuilt from the two-rocks merge, or the merge runs without it).

### R1. Rebuild base
- AX (SUPPLIED, the axiom): two rocks A, B and the single act E(A, B) = (A ∪ B, ∅). This is the only primitive. Level 1 is the state before the act.
- Status test (sealed): if the two-rocks merge runs without an item, eject it; if the merge cannot be written without it, it is foundational (SUPPLIED) or follows from it (DERIVED).

### R2. Strip of each old item
- S1 rock = one-member set {X}. Core: the axiom writes E with ∪ and ∅, so rocks must be things that ∪ can combine and that can be absent (∅). The merge cannot be written without this.
  - "A rock is represented by {X}", with ∪, ∩, ∅ and |·|: SUPPLIED (representational frame of AX; foundational by the status test). It was SUPPLIED before and stays SUPPLIED, but it is now named as the set-notation frame of the axiom, not as a separate physical input.
  - "Nothing inside a rock is opened": ASSERTED boundary (a statement of what Level 1 leaves out; no content). Rock atomicity as a *floor* is not claimed here (Level 3).
- S2 A ≠ B. Core: the axiom says *two* rocks. If A = B then {A} ∪ {B} = {A}, |{A} ∪ {B}| = 1 ≠ 2, so there would be one rock, not two. So A ≠ B follows from the count "two" plus the S1 frame and S4 counting.
  - S2 for the pair: SUPPLIED → DERIVED (from "two" + S1 + S4).
  - S2 "pairwise for n rocks": EJECTED as Level 1 content (rests on n > 2, see D6).
- S3 k = 0. Core: k is "number of completed E acts". A counter of completions is defined only once E acts are counted, which is Level 2's subject. At Level 1 no act has happened and no counter has been built, so the value "k = 0" names an object that does not exist yet.
  - "k = 0": EJECTED from Level 1 (moved to Level 2, where it must be rebuilt as the count of acts before the first act).
  - "No action has occurred at Level 1": kept as ASSERTED boundary (Level 1 is defined as the pre-act state of AX; no content).
- S4 integer counting and equality. Core: "two rocks" cannot be stated without the counts 1 and 2 and without equality (needed to say A ≠ B). The merge cannot be written without it.
  - Counting 0, 1, 2 and equality (reflexive, symmetric): SUPPLIED (foundational), unchanged label, now named as the count frame of AX.
  - General integer counting beyond 2 at Level 1: not needed by the two-rock merge; kept only as part of the SUPPLIED frame and used below only inside the quarantined extension X1.
- D1 distinction symmetric and irreflexive: DERIVED from S4 equality. Unchanged.
- D2 {A} ∩ {B} = ∅: DERIVED from S1 frame + S2 (now itself derived). Unchanged label; its chain is shorter (S2 no longer an input).
- D3 disjointness ⇔ distinction: DERIVED. Unchanged.
- D4 |{A} ∪ {B}| = 2: DERIVED. Unchanged. (It is the axiom's own count read back.)
- D5 one unordered pair from two rocks: DERIVED. Unchanged.
- D6 P(n) = C(n, 2) for n rocks. Core: the induction step "add rock n + 1" adds a rock. The two-rocks axiom has two rocks, and E never makes a rock: from ({A}, {B}) the reachable states are exactly 3, namely ({A}, {B}), ({A, B}, ∅), (∅, {A, B}) (enumerated), with at most 1 act and no third rock. So n > 2 cannot be produced from AX, and the two-rock merge runs without it.
  - C(n, 2) as a derived count of the axiom: DERIVED → EJECTED.
  - It survives only as X1 (SUPPLIED extension, quarantined): "there are n ≥ 2 rocks, pairwise distinct, and AX applies to any two of them." Under X1, P(n) = n(n − 1)/2 is a correct count (enumeration check n = 1…10, 0 mismatches) and is labeled CONDITIONAL on X1, not DERIVED from two rocks.
- D7 values C(2, 2) = 1, C(3, 2) = 3, C(4, 2) = 6: n = 2 value DERIVED (= D5); n = 3, 4 values CONDITIONAL on X1 (DERIVED → EJECTED as derived).

### R3. Delta vs Old Seal
| Item | Old label | New label | Reason |
|---|---|---|---|
| S1 {X} frame, ∪, ∩, ∅, \|·\| | SUPPLIED | SUPPLIED (foundational frame of AX) | E cannot be written without ∪ and ∅; renamed as notation of the axiom, not a separate input |
| S1 atomicity "not opened" | SUPPLIED | ASSERTED boundary | carries no content at Level 1; floor claim belongs to Level 3 |
| S2 A ≠ B (pair) | SUPPLIED | DERIVED | A = B gives \|{A} ∪ {B}\| = 1, contradicting "two" |
| S2 pairwise for n rocks | SUPPLIED | EJECTED (→ X1 SUPPLIED extension) | rests on n > 2, not in the axiom |
| S3 k = 0 | SUPPLIED | EJECTED from Level 1 | no completion counter exists before E is counted; moved to Level 2 for rebuild |
| S3 "no action yet" | SUPPLIED | ASSERTED boundary | definition of the pre-act state, no content |
| S4 counting 0–2, equality | SUPPLIED | SUPPLIED (foundational) | "two" and "≠" cannot be stated without it |
| D1, D3, D4, D5 | DERIVED | DERIVED | unchanged |
| D2 | DERIVED | DERIVED | unchanged; chain now rests on derived S2 |
| D6 C(n, 2), n > 2 | DERIVED | EJECTED as derived; CONDITIONAL on X1 | two-rock merge reaches 3 states, ≤ 1 act, never makes a rock; n > 2 is not produced |
| D7 n = 2 | DERIVED | DERIVED | = D5 |
| D7 n = 3, 4 | DERIVED | CONDITIONAL on X1 | as D6 |
| X1 multi-rock extension | (implicit in S2, D6) | SUPPLIED (new, named, quarantined) | every later level uses n rocks; this is now an explicit labeled input |

### R4. Re-run verdict
CLOSED (narrowed). Level 1 = two rocks, distinct (DERIVED from "two"), disjoint, one unordered pair, with the set frame and 0–2 counting SUPPLIED as the notation of the axiom. k = 0 is EJECTED from Level 1 (to Level 2). General n and C(n, 2) are EJECTED as derived and survive only as the named SUPPLIED extension X1. Not used: time, c, velocity, λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π.
