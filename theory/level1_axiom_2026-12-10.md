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
