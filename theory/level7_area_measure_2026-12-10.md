# Level 7 — AREA MEASURE: frame-stacking count measure, not 4πρ² (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 7 of 8. Rules in force: t102u (reach back to sealed levels for primitives; invent none) and t103u (a stall is the next derivation target: strip it, reduce it to the two-rocks axiom, rebuild it, then record it as DERIVED or EJECTED with the missing axiom named, all before the seal).
Seal: `level7_area_measure/SEALED_RULES.md`, SHA-256 `b5f3ccc9958968d00b9e095a2c1031996855654bdd0e7814423a84d95e7e4191`, sealed 2026-12-10 06:21:05 EST, before any file read. Files read after sealing: `theory/level1_axiom_2026-12-10.md` through `theory/level6_second_axis_2026-12-10.md` at commit `4589520` (and the Level 6 enumerator `level6_second_axis/enum6.py`, read to reuse its history and σ rule). Levels 1–6 are not modified.
Labels: DERIVED (follows from sealed Levels 1–6 by the stated steps or exhaustive exact enumeration), SUPPLIED (taken as given, not reduced), ASSERTED (stated, not shown), EJECTED (stripped to its core, the rebuild fails, the missing axiom is named). CONDITIONAL = exact algebra that holds once a named SUPPLIED input is granted; it is never counted as DERIVED. Framing: collective EGT / Two Rocks.
No time, c or velocity: k is a count of completions. Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π. All decisions use exact integers (`level7_area_measure/enum7.py`, `enum7_out.txt`).

## 1. Inputs (cited, not re-derived)
- Level 1: S2 (rocks pairwise distinct), S4 (integer counting); D6 (C(n, 2)).
- Level 2: T5 (one completion: k → k + 1, b → b − 1), T6 (k + b = n), T7 (k ≤ n − 1, reached at b = 1).
- Level 3: F1–F4 (floor |S| = 1; sizes are integers, nothing between 0 and 1), M4/M6 (2^n family), O4 (n free).
- Level 4: W6 (n!(n − 1)! slot-labeled complete histories), W13 (complete-history slot graph is a spanning tree), W14/W15 (σ(e) = η(r(e)), σ(e₁) = +1 by naming convention), W16, W17.
- Level 5 survivors: ℤ/2 (global flip −I: m ↦ −m; role swap S; (−1)^k), the zero-sum 1 + (−1)^m = 0 for odd m, and the M = 2 poles b(k) = 1 − (−1)^k ∈ {0, 2}. Level 5 ejections that are kept: ℤ/M (M ≥ 3), J / i, 64, cos(2πk/M) embedding with equal-height banding (Q1–Q17).
- Level 6 survivors: (n₊, n₋) ↦ (k, m) = (n₊ + n₋, n₊ − n₋), matrix [[1, 1], [1, −1]], det −2, image = parity sublattice k ≡ m (mod 2) (A1, A2); prefix walk steps e₊ = (1, +1), e₋ = (1, −1) (A4); m ∈ {3 − n, …, n − 1} step 2 with the reference fixed, {1 − n, …, n − 1} pooled (B3, B4); B(n) = n − 1 value-bands (n pooled) (C1). Level 6 ejections that are kept: 90°, the Euclidean norm, R = 32, B = 64.
- No new primitive is supplied at Level 7.

## 2. Component 7A — discrete frame-stacking count measure

A *frame* is the set of (k, m) cells reachable at one fixed count k. *Stacking* is the union of frames for k = 0 … n − 1. The *measure* is the number of cells, or the number weighted by histories. It is a count. No metric, length or angle is used.

### 7A-1 Stacked reachable (k, m) cells
- G1 (DERIVED, W15 + A1 + T7) Frame content, reference fixed. Frame k = 0 is {(0, 0)}. For 1 ≤ j ≤ n − 1, the prefix sum m_j = 1 + Σ_{i=2}^{j} σ_i takes exactly the values {2 − j, 4 − j, …, j}, which is j values.
  - Bounds: σ₁ = +1 and every σ_i is ±1.
  - Every value is attained (construction). Let p ≥ 1 and q ≥ 0 with p + q = j. Take e₁: slot R receives from slot a, so σ = +1 and η(R) = +1. Then p − 1 times, a fresh slot donates into R (σ = +1). If q ≥ 1, R donates into a fresh slot Q, so η(Q) = −1 and σ = −1; then q − 1 times, a fresh slot donates into Q (σ = −1). This uses j + 1 ≤ n slots. All these events lie in one component with the reference, so their signs are fixed within the prefix (no W17 hindsight issue). The leftover slots then donate to complete the history. The result is m_j = p − q.
- G2 (DERIVED, G1) Stacked cell count, reference fixed: A_fix(n) = 1 + Σ_{j=1}^{n−1} j = 1 + C(n, 2). The pair count of Level 1 (D6) reappears, shifted by the origin cell.
- G3 (DERIVED, G1 + Level 5 global flip) Pooled over the unfixed flip, frame j is {−j, −j + 2, …, j}, which is j + 1 values, and A_pool(n) = Σ_{j=0}^{n−1} (j + 1) = C(n + 1, 2).
- G4 (DERIVED, exhaustive enumeration n = 2…7, `enum7_out.txt`) Every prefix cell (j, m_j) of all 3,718,238 complete histories was collected:

| n | A_fix = 1 + C(n,2) | fixed per-frame | A_pool = C(n+1,2) | pooled per-frame |
|---|---|---|---|---|
| 2 | 2 | 1,1 | 3 | 1,2 |
| 3 | 4 | 1,1,2 | 6 | 1,2,3 |
| 4 | 7 | 1,1,2,3 | 10 | 1,2,3,4 |
| 5 | 11 | 1,1,2,3,4 | 15 | 1,…,5 |
| 6 | 16 | 1,1,2,3,4,5 | 21 | 1,…,6 |
| 7 | 22 | 1,1,2,3,4,5,6 | 28 | 1,…,7 |

  The closed forms match exactly, and every cell has k ≡ m (mod 2).
- G5 (DERIVED, A2 inverse) Cross-check in count coordinates. Under (n₊, n₋) = ((k + m)/2, (k − m)/2), the pooled stack is the lattice triangle {n₊, n₋ ≥ 0, n₊ + n₋ ≤ n − 1}, with C(n + 1, 2) points. The fixed stack is {n₊ ≥ 1, n₊ + n₋ ≤ n − 1} plus the origin, with C(n, 2) + 1 points. Both routes give the same counts.
- G6 (DERIVED, G2/G3) Shape of the measure. Frame size grows by exactly 1 per frame, so the stacked measure is *triangular* (Σ j), not rectangular. It is a polynomial of degree 2 in the linear extent. With R_L6 = n − 1 = max|m| (Level 6 B4), A_pool = (R_L6 + 1)(R_L6 + 2)/2. A quadratic count measure derives. Its leading coefficient is 1/2, an integer-ratio count, and has nothing to do with π.

### 7A-2 Stacked ℤ/2 × B(n) frame product
- G7 (DERIVED, S4) As an abstract label product of two derived finite sets: |ℤ/2 × B(n)| = 2(n − 1) with the reference fixed, or 2n pooled.
- G8 (DERIVED, Level 5 Q14 + E1/A2) With ℤ/2 read as the two poles b(k) = 1 − (−1)^k, the pole label is a function of k, and k ≡ m (mod 2), so it is also fixed by m's parity. At the final frame k = n − 1 the realized (pole, m) cells number exactly B(n) = n − 1 out of 2(n − 1). Enumeration for n = 2…7: 1/2, 2/4, 3/6, 4/8, 5/10, 6/12. Over all stacked frames the realized (pole, m) cells are exactly the parity sublattice. Exactly half of the label product is occupied, and that factor 2 is the |det| = 2 of 7A-4.
- G9 (DERIVED, A6 + B3/B4) With ℤ/2 read as the global flip (convention s ∈ {+, −}), the labeled product (s, m) has 2(n − 1) entries, but the distinct m values number n. The two conventions' band sets {3 − n, …, n − 1} and {1 − n, …, n − 3} overlap in n − 2 values. The role swap S acts on m the same way (σ = η(r) ↦ η(d) = −η(r)), so it adds no new cell.
- 7A-2 verdict: 2(n − 1) and 2n are DERIVED only as label-set cardinalities. As realized cells the product does not stack freely. Occupancy is B(n) per frame (G8), or n distinct values (G9). Every derived ℤ/2 acts on the bands either as a function of k or as m ↦ −m. None is an independent ring factor.

### 7A-3 Weighted frame-stacking (history multiplicity per m-band)
- G10 (DERIVED, enumeration n = 2…7) Σ_m H(n, m) = n!(n − 1)!, matching Level 4 W6: 2, 12, 144, 2880, 86400, 3628800. H tables are as in Level 6 §2.
- G11 (DERIVED, proof plus check) n! divides H(n, m) for every m.
  - Proof: slot permutations π act on histories by (r, d) ↦ (π r, π d). The action is m-preserving, because η is built from the tree and the root r(e₁), and both are carried by π. The action is free, because the slot graph spans all n slots (W13), so π fixes a history only if it fixes every slot.
  - Check: every orbit has size n! and constant m. Verified exhaustively for n = 2…4, and on 2000 histories × all 120 permutations at n = 5.
  - h(n, m) = H/n!: [1]; [1, 1]; [2, 3, 1]; [3, 11, 9, 1]; [4, 37, 55, 23, 1]; [5, 109, 302, 250, 53, 1], with Σ_m h = (n − 1)!.
- G12 (DERIVED n = 3…7 by enumeration; ASSERTED for general n, not used further) Endpoints: H(n, n − 1) = n! (h = 1), and H(n, 3 − n) = n!(n − 2) (h = n − 2).
- G13 (DERIVED, T5 + T6) Weighted per-frame measure. Every complete history passes through each frame k = 0 … n − 1 exactly once, so each frame carries total weight n!(n − 1)!. The total weighted stacked measure is n · n!(n − 1)!. Enumeration: 4, 36, 576, 14400, 518400, 25401600. Equal weight per frame does derive. It is a conservation of histories (one cell per frame per history), not an equal-area property of a surface. No ring and no projection are involved (see 7B-3).

### 7A-4 Bilinear cell area Δk ∧ Δm from the Level 6 map
- G14 (DERIVED, A2 + S4) The (n₊, n₋) unit cell maps to the cell spanned by e₊ = (1, 1) and e₋ = (1, −1). Its signed area is e₊ ∧ e₋ = det [[1, 1], [1, −1]] = −2. Its unsigned area is 2 = the lattice index [ℤ² : Λ], where Λ is the parity sublattice.
- G15 (DERIVED, counting, no metric) Index 2 as a count: in every K × K box of integer (k, m) with K even, the parity points number K²/2. Checked for K = 2, 4, 6, 8, 10: 2/4, 8/16, 18/36, 32/64, 50/100. Each realized cell (one (n₊, n₋) step pair) accounts for 2 integer (k, m) sites. This is a ratio of counts against the integer reference lattice, and it needs no bilinear form, angle or length.
- G16 (SUPPLIED convention) The sign of the wedge (−2 rather than +2) follows the ordering (n₊, n₋). That ordering rests on the W15 naming σ(e₁) = +1, which is SUPPLIED. Only |det| = 2 is convention-free.
- G17 (EJECTED, Level 6 A10/A11) Converting cell area 2 into a Euclidean area, by dividing by |e₊||e₋| or reading √2 × √2, needs the ejected norm and right angle.

7A verdict: CLOSED. The frame-stacking count measure derives: A_fix = 1 + C(n, 2), A_pool = C(n + 1, 2), weighted H(n, m) with n! | H and Σ = n!(n − 1)!, and cell index |det| = 2.

## 3. Component 7B — strip-and-rebuild of 4πρ², 64 × 64, and the discrete Archimedes identity

### 7B-1 4πρ²
Strip. 4πρ² = (2πρ) × (2ρ), the hat-box: dA = 2πρ dz on z ∈ [−ρ, ρ]. Its core postulates:
- (a) π, the ratio of circumference to diameter of a continuous circle;
- (b) a continuous radius ρ, a real-valued length;
- (c) S² with rotational invariance, a continuous rotation group;
- (d) Archimedes equal-area projection, dA/dz constant, which is a projection of the sphere onto the pole axis;
- (e) the circumference factor 2πρ, a closed ring;
- (f) the height factor 2ρ, a pole axis.
Rebuild against Levels 1–6, reduced to E(A, B) = (A ∪ B, ∅):
- K1 (EJECTED) (a) π. Any route to it needs a closed ring (ℤ/M, M ≥ 3), or J, or the cos embedding. All three were EJECTED at Level 5 (Q1–Q5, Q16), and decimal π is excluded. Missing axiom: an inverse or reset of E (needed for any cycle), plus a number system beyond ℤ.
- K2 (EJECTED) (b) A continuous ρ. Level 3 F1–F4 make every size an integer, with nothing between 0 and 1, and k, m, n are integers (S4). Missing axiom: a continuum, meaning real numbers produced by counts. E produces none.
- K3 (EJECTED) (c) S² rotations. The derived operations close at the Klein group {I, −I, S, −S} (Level 5 Q3), which has no order-4 element, let alone a continuous group. Missing axiom: a continuous rotation group, or at minimum J.
- K4 (EJECTED) (d) Equal-area projection. Equal-height banding fell with the cos embedding (Level 5 Q17). The derived frames are not equal-count (G6: frame j has j + 1 cells). Missing axiom: a projection rule plus a derived ring.
- K5 (EJECTED) (e) Circumference 2πρ = K1 + K2 combined, with no derived ring (Level 5 R3/R4: states never recur, the tree has cycle rank 0).
- K6 (DERIVED, partial survivor) (f) Height 2R. The pooled m-span is 2(n − 1) = 2 R_L6 unit intervals (Level 6 C2/B4). A "2R" pole-axis count exists. Its scale is the free n.
- K7 (DERIVED / EJECTED split) The ρ² scaling has a count analogue: the stacked measure is quadratic in the extent (G6). The coefficient 4π is EJECTED. The derived coefficient is 1/2, triangular stacking.
- 7B-1 verdict: 4πρ² EJECTED. Missing axioms: (i) an inverse or reset of E giving a closed ring ℤ/M (M ≥ 3); (ii) a number system beyond ℤ (π, cosines, real ρ); (iii) a continuous rotation group (S² invariance); (iv) an equal-area projection rule. Survivors: the 2R height count and quadratic growth of a count measure.

### 7B-2 64 × 64 = 4096
Strip. M · B with M = 64 ring steps and B = 64 equal-count bands. Core postulates: (a) ℤ/64, (b) B = 64, (c) equal count per band (7B-3).
- K8 (EJECTED) (a) ℤ/64 and 64: EJECTED at Level 5 (no inverse or reset of E; no exponent-fixing rule).
- K9 (EJECTED) (b) B = 64: EJECTED at Level 6 (no n-fixing rule; reading as distinct m values requires n = 64 or 65).
- K10 (DERIVED null) 4096 in derived n-indexed counts: 2^n at n = 12; 2^{n−1} at n = 13; 1 + C(n, 2) = A_fix at n = 91 (91·90/2 + 1 = 4096); 2(n − 1) at n = 2049; 2n at n = 2048. It is never hit by 2^n − 1, C(n, 2), C(n + 1, 2), n!, (n − 1)! or n!(n − 1)! (searched n < 5000). Each hit needs a SUPPLIED n, and Level 3 O4 fixes none. The A_fix hit at n = 91 is a coincidence of the free index. It is not a derivation.
- 7B-2 verdict: 64 × 64 = 4096 EJECTED. Missing axioms: an inverse or reset of E (for ℤ/64), a rule fixing n (for 64 bands, or for any of the K10 hits), and the equal-count banding of 7B-3.

### 7B-3 Discrete Archimedes identity A = M · B
- K11 (CONDITIONAL) If a cyclic M-step ring and B bands each carrying exactly M cells are SUPPLIED, then stacking B frames gives A = Σ_{b=1}^{B} M = M · B. This is exact integer algebra. It is the count analogue of 2R · 2πR without π: each band has the same count M regardless of latitude, which is the discrete equal-area property. Label: CONDITIONAL / SUPPLIED. It is not DERIVED.
- K12 (DERIVED null) Test against the derived stack. The derived frame cell counts are 1, 2, …, n pooled (or 1, 1, 2, …, n − 1 fixed). They are unequal, and they grow by one per frame. The derived stack is the count analogue of a triangle or cone (½ base × height), not of the hat-box cylinder. The equal-count-per-band property is absent from the derived cell measure.
- K13 (DERIVED, G13; not Archimedes) The only equal-per-frame quantity that derives is the history weight, n!(n − 1)! per frame. It comes with no ring factor M and no sphere, so it cannot supply the hypothesis of K11.
- 7B-3 verdict: A = M · B is CONDITIONAL only. As a derived Level 7 statement it is EJECTED. Missing axioms: a derived ℤ/M (an inverse or reset of E) and an equal-count band rule.

## 4. Labels (summary)
- DERIVED: G1–G11, G13, G14, G15; K6, K10 (null), K12 (null), K13. That covers A_fix = 1 + C(n, 2), A_pool = C(n + 1, 2), the triangular quadratic stack, the occupancy of the ℤ/2 × B(n) label product (half, B(n) per frame), Σ_m H = n!(n − 1)!, n! | H(n, m), equal history weight per frame, the cell index |det| = 2 by counting, and the 2R height count.
- ASSERTED: G12 for general n (enumeration n = 3…7 only; not used in any verdict).
- SUPPLIED: the W15 naming σ(e₁) = +1, and with it the sign of the wedge (G16). The hypotheses of K11 if granted. Any specific n.
- CONDITIONAL: K11 (A = M · B given a supplied ring and equal-count bands).
- EJECTED: G17 (Euclidean cell area); K1–K5 (π, continuous ρ, S² rotations, equal-area projection, circumference); 4πρ² as a whole; K8, K9 and 64 × 64 = 4096; the discrete Archimedes property as a derived statement.
- New primitives: none.

## Record of Conflicts
- RC-7-1. The t99u Level 7 wording, "area measure built from frame-stacking": the measure derives, but it is triangular, A_pool = C(n + 1, 2), not rectangular M · B. Any earlier text treating frame-stacked area as M × B, or as 64 × 64 = 4096, as derived conflicts with K8–K12. Recorded only.
- RC-7-2. Repo canon outside the pipeline uses 4πρ² and an area-type constant A_EGT ≈ 402.3 written as 128π − δ (per the framework summary; those files were not read at this level). Both lean on π (K1) and δ (excluded), so neither is rebuilt here. 128 = 2 · 64 also leans on the ejected 64. Recorded only; not edited.
- RC-7-3. Level 6 C3 notes that (R = 32, B = 64) is consistent only if a band is a unit interval (64 = 2 × 32). At Level 7 the derived unit-interval count 2(n − 1) is the "2R" height factor (K6). It does not supply a ring circumference, so the pair still gives no area.
- RC-7-4. Level 5 R21 and Q17 record equal-height banding as SUPPLIED, then EJECTED. Level 7 K12 adds a positive count: the derived frames are unequal (j + 1 cells), so equal-count banding is contradicted by the derived measure, not merely absent from it.
- RC-7-5. G7 vs G8/G9: a literal reading of "ℤ/2 × B(n) = 2(n − 1) cells" overcounts realized cells by a factor of 2. Only the label set has 2(n − 1) entries.

## Final Level 7 verdict
CLOSED WITH EJECTIONS.
- Surviving (DERIVED): the frame-stacking count measure A_fix(n) = 1 + C(n, 2) and A_pool(n) = C(n + 1, 2), which is triangular and quadratic in the extent; the weighted measure H(n, m) with n! | H and Σ_m H = n!(n − 1)!, carrying equal weight n!(n − 1)! per frame; the cell index |det [[1, 1], [1, −1]]| = 2 by counting, with no metric; the ℤ/2 × B(n) product as a label set, half occupied; and the 2R height count.
- EJECTED, with the missing axioms named:
  - 4πρ²: an inverse or reset of E for a closed ring, a number system beyond ℤ (π, real ρ), a continuous rotation group, and an equal-area projection rule;
  - 64 × 64 = 4096: the ejected ℤ/64, a rule fixing n, and equal-count bands;
  - the discrete Archimedes A = M · B as derived: it is CONDITIONAL only, and the derived frames are unequal.
Level 8 not opened. No push.
