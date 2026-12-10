# Level 6 — SECOND AXIS: the second coordinate from polarity's running sum m; radius 32; 64 bands (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 6 of 8, under t102u (reach back to sealed levels, no new primitives) and t103u (a stall is the next derivation target: strip, reduce to the two-rocks axiom, rebuild, then DERIVED or EJECTED with the missing axiom named, before the seal).
Seal: `level6_second_axis/SEALED_RULES.md`, SHA-256 `7f58a58a39ea303ff4a27c26258fd69a46e5761ee43b5f31e36ba62f0b8f8689`, sealed 2026-12-10 06:15:57 EST, before any file read. Files read after sealing: `theory/level1_axiom_2026-12-10.md` through `theory/level5_ring_2026-12-10.md` at commit `8a8d826` only. Levels 1–5 are not modified.
Labels: DERIVED (follows from sealed Levels 1–5 by the stated steps), SUPPLIED (taken as given, not reduced), ASSERTED (stated, not shown), EJECTED (stripped to core, rebuild fails, missing axiom named). CONDITIONAL-DERIVED = exact algebra that holds once a named SUPPLIED input is granted (used as in Level 5). Framing: collective EGT / Two Rocks.
No time, c, or velocity: k is a count of completions. Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π. Decisions use exact integers and `fractions.Fraction` (`level6_second_axis/enum6.py`, `enum6_out.txt`), plus sympy for one linear-algebra check.

## 1. Inputs (cited, not re-derived)
- Level 1: S2 (pairwise distinct rocks), S4 (integer counting, equality, integer arithmetic).
- Level 2: T5, T6 (k + b = n), T7 (k = n − 1 at b = 1).
- Level 3: O4 (n is free; any specific n is SUPPLIED if used).
- Level 4 Part 2: W4–W8 (slot labels, receiver r(e), donor d(e)), W7 (donor inert), W13 (complete-history slot graph is a tree), W14 (η = ±1 2-colouring, σ(e) = η(r(e))), W15 (σ(e_{k=1}) = +1, naming convention), W16 (m = Σσ not a function of k), W17 (incomplete-history residual).
- Level 5 Part 2: Q2/Q9 (derived order-2 operations: global flip −I, i.e. m ↦ −m; role swap S), Q3 (Klein group, no J), the ejection of J / i / 90° quarter turn, the ejection of 64 (no exponent-fixing rule), Q12 (the axiom's self-consistency singles out n ∈ {1, 2} only).
- No new primitive is supplied at Level 6.

## 2. Exact enumeration (DERIVED, exhaustive, n = 2…7)
All slot-labeled complete histories (Π_{b=2}^{n} b(b − 1) = n!(n − 1)!), with σ(e) = η(r(e)) and η(r(e_1)) = +1:

| n | k = n−1 | histories | m (count of histories) | m_min | m_max | distinct m |
|---|---|---|---|---|---|---|
| 2 | 1 | 2 | 1 (2) | 1 | 1 | 1 |
| 3 | 2 | 12 | 0 (6), 2 (6) | 0 | 2 | 2 |
| 4 | 3 | 144 | −1 (48), 1 (72), 3 (24) | −1 | 3 | 3 |
| 5 | 4 | 2880 | −2 (360), 0 (1320), 2 (1080), 4 (120) | −2 | 4 | 4 |
| 6 | 5 | 86400 | −3 (2880), −1 (26640), 1 (39600), 3 (16560), 5 (720) | −3 | 5 | 5 |
| 7 | 6 | 3628800 | −4 (25200), −2 (549360), 0 (1522080), 2 (1260000), 4 (267120), 6 (5040) | −4 | 6 | 6 |

- E1 (DERIVED) Parity m ≡ k (mod 2): 0 violations in 3,718,238 histories. The n = 3…6 rows reproduce Level 4 W16 exactly.
- E2 (DERIVED) Every step-2 value between m_min and m_max is attained, for every n checked.

## 3. Component 6A — the second axis from m

### 6A-1 A second independent integer coordinate
- A1 (DERIVED, W14/W15) Each completion carries σ ∈ {+1, −1}. Let n_+ and n_− be the numbers of +1 and −1 completions in a complete history. Then n_+ + n_− = k (each completion has one σ) and n_+ − n_− = m (definition of m). Also n_+ ≥ 1, because σ(e_1) = +1.
- A2 (DERIVED, S4) The map (n_+, n_−) ↦ (k, m) is the integer matrix [[1, 1], [1, −1]], with determinant −2. It is injective. Its image is exactly the parity-matched pairs {(k, m) : k ≡ m (mod 2)}, an index-2 sublattice of ℤ². The inverse is n_+ = (k + m)/2 and n_− = (k − m)/2, both integers by E1. Enumeration: the number of distinct (n_+, n_−) classes equals the number of distinct m values for every n = 2…7.
- A3 (DERIVED, E2 + W16) m is not a function of k. At fixed k = n − 1, m takes n − 1 distinct values: 2 values at n = 3, 3 at n = 4, and n − 1 in general. So for n ≥ 3, the pair (k, m), equivalently (n_+, n_−), is a two-coordinate integer label, and the second coordinate carries information that k does not (the count of −1 transfers).
- A4 (DERIVED, T5 + W14) Along one complete history, the prefix walk (j, m_j), j = 1…k, takes steps (1, +1) or (1, −1). These are the basis vectors e_+ and e_− of the (n_+, n_−) count lattice.
- A5 (DERIVED, W17, enumeration) Scope limit. A prefix's signs are not always fixed by the prefix itself. At n = 5, 120 of 1700 proper prefixes have σ values that depend on later events: for example, two disjoint pairs merged first get their relative sign only from a later join. At n ≤ 4, 0 such prefixes occur. So m_j is a well-defined label of the complete history, read in hindsight. It is not a quantity carried forward event by event. This is W17 made quantitative.
- 6A-1 verdict: DERIVED. The second integer coordinate exists on complete histories with n ≥ 3, as (n_+, n_−) or, equivalently, (k, m) on the parity sublattice.

### 6A-2 Geometric perpendicularity — strip and rebuild
Core of "perpendicular": a symmetric bilinear form B with B(k̂, m̂) = 0. A right angle as an angle measure needs a quarter turn J or π. A Euclidean length needs a positive-definite form and √.
- A6 (DERIVED, Level 5 Q2/Q9) The derived involution is the global flip F, η ↦ −η. In (n_+, n_−) coordinates it swaps n_+ ↔ n_−, which is m ↦ −m with k fixed. In the counting basis the k-direction is (1, 1), with F-eigenvalue +1, and the m-direction is (1, −1), with F-eigenvalue −1.
- A7 (CONDITIONAL-DERIVED, exact; sympy) If any symmetric bilinear form B is granted that is invariant under the derived flip, F^T G F = G, then G = [[c, b], [b, c]] with b and c free, and B(k̂, m̂) = 0 identically. Proof: B(k̂, m̂) = B(F k̂, F m̂) = B(k̂, −m̂) = −B(k̂, m̂). So the k-axis and m-axis are orthogonal under every flip-invariant form. The orthogonality is forced. The form is not.
- A8 (DERIVED null) No form is selected by counts. The invariant family has two free parameters. B(k̂, k̂) = 2(c + b) and B(m̂, m̂) = 2(c − b), so the relative scale of the two axes is free, and the zero form also satisfies A7. Levels 1–5 contain no count that fixes b/c or requires positive-definiteness. The standard dot product (b = 0) is one SUPPLIED choice among many.
- A9 (DERIVED null) Statistical orthogonality fails. Over the pooled prefix points (j, m_j) of all complete histories, the exact covariance is 0 (n = 2, 3), −1/9 (n = 4), −7/48 (n = 5), −13/75 (n = 6) and −1/5 (n = 7). It is non-zero for n ≥ 4, so zero correlation does not hold. At fixed k = n − 1, the covariance is trivially 0 because Var(k) = 0, and that is degenerate rather than orthogonal.
- A10 (EJECTED) A 90° angle as a derived angle measure needs J with J² = −I, or π. J was EJECTED at Level 5: the derived operations close at the Klein group, where every square is I. Decimal π is excluded.
- A11 (EJECTED) The Euclidean norm √(k² + m²) needs (i) a SUPPLIED positive-definite form (A8) and (ii) square roots outside ℤ: √(k² + m²) is irrational for (k, m) = (1, 1). Neither is produced by E.
- 6A-2 verdict: algebraic orthogonality (B(k̂, m̂) = 0 for every flip-invariant form) is CONDITIONAL-DERIVED. The axes are eigenlines of the derived flip with opposite signs. Metric perpendicularity is EJECTED, with the missing axioms named: (a) a bilinear form, or metric, fixed by counts, which is absent (A8); (b) an angle measure, the quarter turn J or π, which is absent (Level 5 ejection, A10); (c) a number system with √, beyond ℤ (A11).

6A overall: the second coordinate is DERIVED. "Perpendicular" survives only as eigen-orthogonality under the derived flip, conditional on a supplied invariant form. Right angle and Euclidean norm are EJECTED.

## 4. Component 6B — radius 32

### Strip
In count-only arithmetic, a "radius" of m can mean one of three things: (i) the half-span (m_max − m_min)/2; (ii) max|m|; (iii) M/2 for a ring of M steps.

### Rebuild: general formulas
- B1 (DERIVED, A1) Upper bound: m ≤ k = n − 1, attained. A star into the reference receiver gives σ = +1 every time. Enumeration: n! histories at m_max for n = 2…7.
- B2 (DERIVED, A1 + W15) Lower bound: σ(e_1) = +1 is fixed and every other σ ≥ −1, so m ≥ 1 − (n − 2) = 3 − n. It is attained. Construction: after e_1, a new slot receives from the reference receiver, giving σ = −1, and each later slot donates into that receiver, giving σ = −1 each time. Enumeration: m_min = 3 − n for n = 2…7.
- B3 (DERIVED, B1 + B2 + E2) m ∈ {3 − n, 5 − n, …, n − 1}. The span is 2n − 4, the half-span is n − 2, the centre is +1, not 0, and max|m| = n − 1. The +1 shift is the reference convention (W15).
- B4 (DERIVED, A6) With the global flip unfixed, both conventions pooled, m ∈ {1 − n, …, n − 1}, symmetric about 0. The half-span is n − 1 and max|m| = n − 1.
- B5 (DERIVED, Level 5 Q12) The only n values singled out by the axiom's self-consistency are n ∈ {1, 2}. They give radius values: half-span n − 2 = 0 at n = 2; max|m| ∈ {0, 1}.

### Test of R = 32
- Half-span (B3): n − 2 = 32 requires n = 34.
- max|m| (B3), or the symmetric half-span (B4): n − 1 = 32 requires n = 33.
- M/2: requires M = 64, and ℤ/64 and 64 were EJECTED at Level 5.
- No Level 1–5 rule selects n = 33 or 34 (O4, R11, Q12).
- 6B verdict: the general radius formulas (B1–B4) are DERIVED. R = 32 is EJECTED as a derived integer. Missing axiom: a rule that fixes the rock count n (n = 33 or 34 here), the same missing exponent/count-fixing rule as Level 5's 64 ejection. Route (iii) inherits the Level 5 ejection of 64.

## 5. Component 6C — 64 bands

### Strip
A "band" can mean one of three things: (i) a distinct m value, which is a step-2 stratum; (ii) a unit interval of the m-span; (iii) one of M ring steps.

### Rebuild: general formulas
- C1 (DERIVED, B3 + E2) The number of distinct m values with the reference fixed is B(n) = n − 1, verified for n = 2…7. With the flip pooled (B4), it is n.
- C2 (DERIVED, B3/B4) The number of unit intervals of the span is 2n − 4 with the reference fixed, or 2n − 2 pooled. This equals 2 × half-span by definition.
- C3 (DERIVED, C1 + B3/B4) Bands and radius are tied. Counted as distinct values, B = R_half + 1 in both conventions: (n − 1) = (n − 2) + 1 with the reference fixed, and n = (n − 1) + 1 pooled. So R = 32 forces 33 value-bands, not 64. The pair (R = 32, B = 64) is consistent only under reading (ii), where 64 = 2 × 32 holds by definition, not by count.

### Test of B = 64
- Reading (i): n − 1 = 64 requires n = 65; pooled, n = 64.
- Reading (ii): 2n − 4 = 64 requires n = 34; 2n − 2 = 64 requires n = 33.
- Reading (iii): M = 64, which was EJECTED at Level 5.
- At the self-consistent n ∈ {1, 2} (B5), B(n) = 1.
- 6C verdict: B(n) = n − 1 (n pooled) and the span formulas are DERIVED. B = 64 is EJECTED as a derived integer. Missing axiom: a rule fixing n (n = 64 or 65 for value-bands; n = 33 or 34 for unit intervals). Reading (iii) inherits Level 5's ejection of ℤ/64. The joint claim "radius 32 with 64 bands", with bands read as distinct m values, is inconsistent with the count (C3): it gives 33.

## 6. Labels (summary)
- DERIVED: E1, E2; A1–A6; A8 and A9 (nulls); B1–B5; C1–C3. That is, the second integer coordinate (n_+, n_−) ≅ (k, m) on the parity sublattice; m ∈ {3 − n, …, n − 1} in steps of 2; half-span n − 2; centre +1; max|m| = n − 1; n − 1 value-bands; 2n − 4 unit intervals.
- CONDITIONAL-DERIVED: A7, the eigen-orthogonality of the k- and m-axes under any flip-invariant form, which is SUPPLIED.
- SUPPLIED: Level 4 W15 naming convention σ(e_1) = +1. Any bilinear form, if used. Any specific n.
- EJECTED: metric perpendicularity, meaning a 90° angle (needs J or π) and the Euclidean norm (needs a count-fixed positive-definite form and √ beyond ℤ); R = 32 (needs an n-fixing rule); B = 64 (needs an n-fixing rule, or the ejected ℤ/64).
- ASSERTED: none.
- New primitives: none.

## Record of Conflicts
- RC-6-1. Level 5 Part 1 R2 states m ∈ {−(n − 1), …, n − 1}. With σ(e_1) = +1 fixed (W15), the exact range is {3 − n, …, n − 1} (B2), so −(n − 1) and −(n − 3) are never attained for n ≥ 2. The R2 range is correct only with the flip pooled (B4). R2 is left unedited, and the correction is recorded here.
- RC-6-2. The t99u Level 6 wording, "radius 32, 64 bands", is EJECTED as derived content. Only the n-dependent formulas survive. Read as distinct m values, the two numbers are also mutually inconsistent: B = R + 1 gives 33 (C3).
- RC-6-3. "Perpendicular second axis", read as a Euclidean right angle: the right angle and the norm are EJECTED. Only eigen-orthogonality under the derived flip survives, conditional on a supplied form (A7). Earlier files that draw (k, m) or (m, radius) as a Euclidean plane are recorded only. They are not read or edited at this level.
- RC-6-4. Level 4 Part 1 §6 ("the running sum m used at Level 6 has no derived σ to sum") was already superseded by Level 4 Part 2. Level 6 uses the Part 2 σ.

## Final Level 6 verdict
CLOSED WITH EJECTIONS.
- Surviving (DERIVED): the second integer axis (n_+, n_−) ≅ (k, m), with k ≡ m (mod 2), an index-2 sublattice, and m not a function of k for n ≥ 3; m ∈ {3 − n, …, n − 1}, with half-span n − 2, centre +1 and max|m| = n − 1; B(n) = n − 1 value-bands and 2n − 4 unit intervals; eigen-orthogonality of the axes under the derived flip (conditional on a supplied invariant form).
- EJECTED, with the missing axioms named:
  - metric perpendicularity, the 90° angle and √(k² + m²): no count-fixed bilinear form, no J or π (Level 5), no √ in ℤ;
  - R = 32: no rule fixing n (n = 33 or 34);
  - B = 64: no rule fixing n (n = 64 or 65, or 33 or 34), or the ejected ℤ/64.

Level 7 not opened. No push.
