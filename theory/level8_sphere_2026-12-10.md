# Level 8 — SPHERE: only what survives Levels 1–7; S² tested by strip-and-rebuild (2026-12-10)

Pipeline: t99u ordered bottom-up derivation, Level 8 of 8 (final). Rules in force: t102u (reach back to sealed levels for primitives; invent none) and t103u (a stall is the next derivation target: strip, reduce to the two-rocks axiom, rebuild, then DERIVED or EJECTED with the missing axiom named, before the seal).
Seal: `level8_sphere/SEALED_RULES.md`, SHA-256 `9f0d46327901cac6180c18ff123e51700e0a7bcfc70cc4583358e4556ccf13ac`, sealed 2026-12-10 06:26:06 EST, before any file read. Files read after sealing: `theory/level1_axiom_2026-12-10.md` through `theory/level7_area_measure_2026-12-10.md` at commit `893cb56`, plus `level6_second_axis/enum6.py` (to reuse its history and σ rule). Levels 1–7 are not modified.
Labels: DERIVED (follows from sealed Levels 1–7 by the stated steps or by exhaustive exact enumeration), SUPPLIED (taken as given, not reduced; includes external theorems cited and not re-proved), ASSERTED (stated, not shown), EJECTED (stripped to its core, the rebuild fails, the missing axiom is named). CONDITIONAL = exact mathematics that holds once a named SUPPLIED input is granted. It is never counted as DERIVED. Framing: collective EGT / Two Rocks.
No time, c, or velocity: k is a count of completions. Not used: λ, δ, α, 1/137, r = 2.5, the circular quadratic, decimal π. All decisions use exact integers and exact rational ranks (`level8_sphere/enum8.py` → `enum8_out.txt`; `level8_sphere/betti8.py` → `betti8_out.txt`).

## 1. Inputs (cited, not re-derived)
- Level 1: S1–S4, D1–D7 (n pairwise distinct rocks, C(n, 2) pairs).
- Level 2: E(A, B) = (A ∪ B, ∅) on disjoint non-empty blocks; T5 (k → k + 1, b → b − 1), T6 (k + b = n), T7 (k ≤ n − 1), T9 (c(S) = |S| − 1).
- Level 3: F1–F4 (floor |S| = 1), M3/M4 (possible blocks = non-empty subsets, 2^n − 1), O4 (n free).
- Level 4 Part 2: W6 (n!(n − 1)! slot-labeled complete histories), W7 (donor slot inert), W13 (slot graph = spanning tree), W14/W15 (η = ±1 tree 2-colouring, σ(e) = η(r(e)), σ(e₁) = +1 by convention), W16, W17 (incomplete-history residual).
- Level 5 Part 2 survivors: ℤ/2 (global flip −I, role swap S, (−1)^k), Klein group Q3, M = 2 poles b(k) = 1 − (−1)^k ∈ {0, 2} (Q14). Ejections kept: ℤ/M (M ≥ 3, Q1), J / i (Q3–Q5, needs one-coordinate flip D), 64 (Q10–Q12), M = 4 equator (Q15), cosine embedding and equal-height banding (Q16/Q17).
- Level 6 survivors: (n₊, n₋) ↦ (k, m), det −2, parity sublattice (A1/A2); m ∈ {3 − n, …, n − 1} (B3), pooled {1 − n, …, n − 1} (B4); B(n) = n − 1 (C1). Ejections kept: 90°, √(k² + m²) (A10/A11), no count-fixed bilinear form (A8), R = 32, B = 64.
- Level 7 survivors: A_fix = 1 + C(n, 2), A_pool = C(n + 1, 2) (G2/G3), Σ_m H(n, m) = n!(n − 1)!, n! | H (G10/G11), index |det| = 2 by counting (G15), height count 2(n − 1) (K6). Ejections kept: π, continuous ρ, S² rotations, equal-area projection, 2πρ (K1–K5), 4πρ², 64 × 64 (K8–K10), discrete Archimedes (K11/K12).
- No new primitive is supplied at Level 8. The topological constructions used in §3 to *test* S² (cell complex from facets, order complex of a poset) are SUPPLIED test instruments. They are labeled as such. No result built with them is counted as a derivation of the Two Rocks object.

## 2. Component 8A — the complete surviving Two Rocks object 𝒯_n

### 2.1 Inventory (all DERIVED unless marked)
- I1 Ground set. R with |R| = n, n ≥ 2 a free integer (O4). The only n singled out by the axiom's self-consistency is n ∈ {1, 2} (L5 Q12). Rocks are pairwise distinct (S2, SUPPLIED at Level 1).
- I2 Blocks and floor. Possible blocks are the 2^n − 1 non-empty subsets of R (M3/M4). The floor is |S| = 1, c = 0 (F1–F4).
- I3 Operation. E is defined on disjoint non-empty blocks. It is irreversible (no inverse, P4), non-injective (L5 Q1) and count-conserving (T1). Each completion gives Δk = +1, Δb = −1, so k + b = n and k ∈ {0, …, n − 1} (T5–T7).
- I4 History space. ℋ_n is the set of slot-labeled complete histories, |ℋ_n| = n!(n − 1)! (W6). It is a finite set of maximal chains in a finite graded poset, the slot-labeled state poset (state counts 3, 10, 41, 196 for n = 2…5, `enum8_out.txt` T4). Forgetting slots maps that poset onto the set-partition lattice Π_n (M2/M3: every partition is reachable).
- I5 Per-history structure. Each history carries a spanning tree on its n slots (V − E = 1, connected, 0 cycles; T1: verified on all 89,438 histories for n = 2…6). The tree carries a proper 2-colouring η, unique up to global flip (W14), and σ(e) = η(r(e)) ∈ {±1} with σ(e₁) = +1 (W15). Scope: σ is defined on complete histories only (W17).
- I6 Count lattice. The map (n₊, n₋) ↦ (k, m) = (n₊ + n₋, n₊ − n₋) has matrix [[1, 1], [1, −1]] and det −2. Its image lies in the index-2 parity sublattice Λ = {(k, m) ∈ ℤ² : k ≡ m (mod 2)} (L6 A1/A2, L7 G15). The rank is 2: two independent integer count coordinates per history.
- I7 Reachable region. The reference-fixed triangle is Δ_n = {(0, 0)} ∪ {(j, m) : 1 ≤ j ≤ n − 1, m ≡ j (mod 2), 2 − j ≤ m ≤ j}, with |Δ_n| = 1 + C(n, 2) (G2). The pooled triangle is {(j, m) : 0 ≤ j ≤ n − 1, |m| ≤ j, m ≡ j}, with C(n + 1, 2) cells (G3). The boundary is m = j, the lower edge m = 2 − j (pooled m = −j), and the last frame j = n − 1.
- I8 Measures. Cell count (triangular, quadratic in extent, leading coefficient 1/2, no π) (G6). History weight H(n, m) with Σ_m H = n!(n − 1)! and n! | H(n, m) (G10/G11). Equal history weight n!(n − 1)! per frame (G13). Cell index 2 (G15). Height count 2(n − 1) (K6).
- I9 Symmetries (finite only). S_n acts on slot labels, freely on ℋ_n, and preserves m (G11). V₄ = {I, −I, S, −S} ≅ ℤ/2 × ℤ/2 acts on (η(r), η(d)) labels. Every element squares to I, and no element has order ≥ 3 (L5 Q3; T7 re-verified). (−1)^k is a function of k (L4 Route E).
- I10 Spheres present. The only sphere in the inventory is S⁰ = {−1, +1}, two points with χ(S⁰) = 2. It appears as the η/σ values, the M = 2 poles {0, 2} (L5 Q14), and at n = 2 the two final slot-labeled states (T4: χ = 2).

### 2.2 Exact mathematical description (DERIVED)
𝒯_n is a finite, graded, irreversible merge system on n labeled points. Its parts are:
- the slot-labeled partition-merge poset, which forgets slots to Π_n;
- its n!(n − 1)! maximal chains, each carrying a spanning tree with its unique-up-to-flip bipartition;
- the push-forward of those chains, as ±1 lattice-path prefixes, onto a 2-coloured triangle of 1 + C(n, 2) (fixed) or C(n + 1, 2) (pooled) cells in the index-2 parity sublattice Λ ⊂ ℤ², with |det| = 2;
- the finite symmetry groups S_n (slots) and V₄ (labels);
- an integer counting measure (cells, or history weights divisible by n!).

All of it is discrete, finite, bounded, integer-valued and rank 2, with one free integer n. It contains no continuum, metric, angle, closed cycle of states, or group element of order ≥ 3 on labels.

## 3. Component 8B — strip-and-rebuild of S²

S² is stripped into its core postulates. Each is reduced to what it leans on and tested against 𝒯_n.

### 8B-1 Closed 2-manifold without boundary, χ(S²) = 2
Strip. This leans on (a) 2-cells, i.e. a surface; (b) every edge lying in exactly two faces, i.e. no boundary; (c) χ = V − E + F = 2; and (d) dimension exactly 2.

Tests (exact, `enum8_out.txt`, `betti8_out.txt`):
- S1 (DERIVED, T1) Slot tree: V − E = n − (n − 1) = 1 for every complete history (n = 2…6, 89,438 histories, all connected). A tree is contractible with χ = 1. It is not closed and has no 2-cells.
- S2 (DERIVED, T2) Prefix-walk graph on Δ_n (vertices = reachable cells, edges = realized ±1 steps). Its χ = V − E is 1, 1, 0, −2, −5 for n = 2…6, and its cycle rank is 0, 0, 1, 3, 6. These cycles come from pooling different histories through the same cells. No state recurs (L5 R3), so they are not cycles of states.
- S3 (SUPPLIED filling, CONDITIONAL) Fill every realized diamond (j, m) → (j + 1, m ± 1) → (j + 2, m) with a 2-cell (F = 0, 0, 1, 3, 6). This gives χ_filled = 1 for every n = 2…6, a disk, with non-empty boundary (boundary edges 1, 3, 7, 11, 15). The boundary is the triangle's own edges (I7). χ = 1, not 2. The filling rule is not derived, and even with it the object is a disk and not closed.
- S4 (DERIVED count; SUPPLIED order-complex instrument) The slot-forgotten state lattice Π_n, order complex of the proper part. Exact Möbius gives μ(0̂, 1̂) = (−1)^{n−1}(n − 1)!, and χ = 1 + μ = 0, 3, −5, 25, −119 for n = 2…6. Exact rational Betti numbers:
  - n = 3: [3] (two S⁰ wedged);
  - n = 4: [1, 6] (six circles wedged);
  - n = 5: [1, 0, 24] (24 two-spheres wedged, matching the SUPPLIED external theorem that the proper part of Π_n is a wedge of (n − 1)! spheres of dimension n − 3).

  This is the only place a 2-dimensional spherical class appears. It is a wedge of 24 copies with b₂ = 24 and χ = 25. It is not one S² (which needs b₂ = 1, χ = 2), it sits only at n = 5 (n is not fixed, O4), and it depends on a SUPPLIED topological construction applied to a slot-forgotten quotient.
- S5 (DERIVED count; SUPPLIED order-complex instrument) Slot-labeled state poset, minus the initial state: χ = 2, −3, 28, −255 for n = 2…5. With the initial and final states also removed: χ = 0, 6, −36, 370. χ = 2 occurs only at n = 2, where the complex is two points, S⁰.
- S6 (DERIVED count; SUPPLIED facet-complex instrument) Colouring complex. Take as facets the realized slot colourings η ∈ {±1}^n. Pooled over the flip, the realized set equals all non-constant vectors, 2^n − 2 of them (exhaustive, n = 2…6). The two constant colourings are never realized, because every tree edge has η(r) = −η(d) (W14). The complex is the boundary of the n-cross-polytope minus two opposite facets, with χ = 1 + (−1)^n (2, 0, 2, 0, 2 for n = 2…6) and boundary ridges 4, 6, 8, 10, 12. At n = 3, the only 2-dimensional case:
  - f = (6, 12, 6) and Betti [1, 1, 0]: an octahedron with two opposite triangles removed. This is an annulus with boundary, χ = 0.
  - Reference fixed: 3 facets, χ = 0, all 9 edges on the boundary.
  - χ = 2 at even n is a coincidence of a bordered complex of dimension n − 1 ≠ 2. It is not a closed surface.
- S7 (DERIVED, T6) The two-label join on one transfer, (η(r), η(d)): realized pairs are 2 of 4, giving two disjoint segments with χ = 2 and 4 boundary points. This shows χ = 2 is not enough. It is S⁰ × interval, not a sphere.
- S8 (CONDITIONAL counterfactuals, not adopted)
  - Admitting the 2 constant colourings at n = 3 gives the full octahedron: f = (6, 12, 8), every edge in exactly 2 faces, Betti [1, 0, 1], χ = 2, a combinatorial S².
  - Admitting all 4 pairs in S7 gives a 4-cycle, S¹.
  - Both need the one-coordinate flip D that Level 5 Q5 ejected, because it violates η(r) = −η(d). The S² version also needs n = 3 fixed.

8B-1 verdict: EJECTED. Every derived or derived-plus-instrument complex is bordered (χ ≠ 2 or boundary ridges > 0), wrong-dimensional, or a wedge of many spheres. Closure fails at the same rule that killed J: η(r) = −η(d) forbids the two colourings that would close the octahedron. S⁰ (χ = 2, two points) is DERIVED (I10) and is not promoted to S².

### 8B-2 Continuous SO(3) symmetry / constant curvature K > 0
Strip. This leans on (a) a continuum of rotations, uncountable and a Lie group over ℝ; (b) three independent axes; (c) a positive-definite invariant form; and (d) a metric with curvature, which needs lengths and angles.

Tests:
- G1 (DERIVED, I9) The derived symmetries are S_n (order n!) and V₄ (order 4). They are finite, and on labels every element squares to I. No ℤ/M with M ≥ 3 exists on labels (L5 Q3), so not even SO(2)'s finite cyclic subgroups of order ≥ 3 are present on labels.
- G2 (SUPPLIED external group theory, CONDITIONAL) Abstractly, V₄ ≅ D₂ (three half-turns about perpendicular axes), S₄ ≅ the rotation group of the octahedron, and A₅ ≤ S₅ ≅ the icosahedral rotation group. Realizing any of them as rotations needs ℝ³ with a Euclidean form (8B-4 X1–X3). These are finite polyhedral groups. A finite group is not SO(3), which has the cardinality of the continuum.
- G3 (DERIVED null, L6 A8) Counts select no bilinear form, since flip-invariant forms [[c, b], [b, c]] leave c and b free. So there is no metric, no length, and no curvature.
- G4 (EJECTED, L7 K1) Discrete curvature by angle defect, 2π − Σ angles, needs π and angles (L6 A10). Combinatorial Gauss–Bonnet, Σ(6 − deg) = 6χ, needs a closed triangulated surface first, which 8B-1 rejects.
- G5 (DERIVED, I6) The derived count lattice has rank 2. A third independent axis is absent.

8B-2 verdict: EJECTED. Missing: ℝ, a third independent coordinate, and a positive-definite form fixed by counts. The derived finite groups are recorded as DERIVED. Their identification with polyhedral rotation groups is SUPPLIED and conditional on that same missing ambient space.

### 8B-3 Spherical metric, equator, area 4πρ²
Strip. This leans on π, continuous ρ, a round metric, an equator as an M ≥ 4 ring (L5), and equal-area or equal-height projection.

Tests (all reach-back, labels kept from the sealed levels):
- M1 (EJECTED, L5 Q15–Q17) The equator: the M = 4 equator rides on the ejected J. The general cos(2πk/M) embedding needs a derived ℤ/M and a number system beyond ℤ (for M = 64, V₁ = 2cos(2π/64) is a degree-16 algebraic number).
- M2 (EJECTED, L6 A10/A11) The Euclidean angle and norm.
- M3 (EJECTED, L7 K1–K5, K12) 4πρ² and 2πρ: π, continuous ρ, S² rotations and an equal-area projection are all absent. The derived frames are unequal (1, 2, …, n cells), which contradicts equal-area banding.
- M4 (DERIVED survivors) The two poles (S⁰, b ∈ {0, 2}), the quadratic count growth C(n + 1, 2) (the count analogue of ρ² scaling), and the height count 2(n − 1) (the count analogue of the height 2R of the canon Archimedes reading). None of these is an area of S².

8B-3 verdict: EJECTED.

### 8B-4 Minimal missing-axiom ledger for S²
These are what E(A, B) = (A ∪ B, ∅) plus Levels 1–7 lack. "Minimal" means each listed item is necessary, by the test that fails without it, and the set is sufficient once added. There are two routes, because S² can be meant metrically or topologically.

Route M — the round (metric) S² of the spherical canon:
- X1 A continuum number system ℝ ⊃ ℤ, which carries π, √ and a continuous ρ. Without it there is no manifold, no SO(3) and no 4πρ² (L5 Q16, L6 A11, L7 K1/K2).
- X2 A third independent coordinate (rank 3). The derived count lattice is rank 2 (I6). Without X2, the level set of a form is S¹ (and S¹ itself still needs X1 and X3).
- X3 A positive-definite symmetric bilinear form fixed by counts (L6 A8 shows none is selected). Without it there is no sphere {x : B(x, x) = ρ²}, no orthogonal group and no curvature.

  Given X1–X3, standard mathematics (SUPPLIED) gives S² = {B(x, x) = ρ²}, χ = 2, SO(3) as the isometry group, K = 1/ρ² and area 4πρ².
- X4 (bridge, needed for S² to be Two Rocks' own object rather than an ambient stage) A rule mapping 𝒯_n onto S². 𝒯_n is finite (I4), so any injection works, and no such map is selected by counts. A *generated* sphere also needs the boundary of Δ_n glued closed, which is the ejected inverse/reset of E (L5 Q1) or an equal-area projection rule (L7 K4).

Route C — the combinatorial (topological) S²:
- Y1 A 2-cell rule: a face/filling construction that turns counted configurations into a cell complex. Levels 1–7 give only 0-cells (states, cells) and 1-cells (transfers, steps), and every complex in §8B-1 uses a SUPPLIED instrument.
- Y2 Admission of the two constant colourings, equivalent to the one-coordinate flip D or to dropping η(r) = −η(d) (L5 Q5). Without Y2, the n = 3 complex is an annulus (Betti [1, 1, 0]). With it, it is the octahedron (Betti [1, 0, 1]).
- Y3 A rule fixing n = 3 (the complex has dimension n − 1). n is free (O4), and self-consistency selects only n ∈ {1, 2} (L5 Q12), which gives S⁰-type objects, not S².

  Given Y1–Y3, the derived 2-colourings close to ∂β₃ ≅ S² (S8). Dropping any one fails.

Not in the minimal S² ledger, but required by the canon *construction* of the sphere as a 64-step ring stacked into bands: an inverse/reset of E (ℤ/M, L5), the flip D (J, L5), an exponent/n-fixing rule (64, R = 32, B = 64; L5/L6), and equal-area projection (L7). Each is already ejected and named at its level.

## 4. Labels (Level 8)
- DERIVED: I1–I10 and §2.2 (the object 𝒯_n); S1, S2; the counts and Betti numbers in S4–S7 (exact integer and rational computation); G1, G3, G5; M4; S⁰ with χ = 2.
- SUPPLIED: the facet-complex, diamond-filling and order-complex test instruments (S3–S7); the external theorem on the homotopy type of Π_n's proper part (S4, checked only through χ and n ≤ 5 Betti numbers); the polyhedral identifications in G2; the counterfactual inputs in S8; and standard mathematics after X1–X3 or Y1–Y3.
- CONDITIONAL: S3 (disk), S8 (octahedron / 4-cycle), G2.
- EJECTED: S² as a closed 2-manifold (8B-1); SO(3) and K > 0 (8B-2); the spherical metric, equator and 4πρ² (8B-3).
- ASSERTED: none.

## Record of Conflicts
Recorded only. No canon file is read or edited at this level.
- RC-8-1. Spherical EGT canon S² (the "sphere" as the generative frame, including the spherical phase law πρ/2, ρ = 1 as the quarter-turn radius, and ring-to-sphere stacking) is EJECTED as a derivation from the two-rocks axiom. The phase law rides on J (L5) and π. The quarter turn is ejected (L5 Q3–Q5). This agrees with the subject line of the earlier survey commit `8e491e1` ("0 of 9 generative uses reduce to the axiom"). That file was not read at this level.
- RC-8-2. 4πρ² (canon shell area): EJECTED (L7 K1–K5, here 8B-3). The count survivor is C(n + 1, 2) / 1 + C(n, 2), which is triangular, not spherical.
- RC-8-3. The 64-step ring (ℤ/64, 64 bands, R = 32, 64 × 64 = 4096): EJECTED at Levels 5–7 and not revived here. S² is not rescued by a supplied 64, because the obstruction in 8B-1 holds for every n.
- RC-8-4. A_EGT = 128π − δ: not derived. 128 = 2^7 needs a supplied n (L5 Q12/O4), π is ejected (L7 K1), and δ is outside the allowed inputs and unfixed by counts. The A_EGT → B_res bridge and κ remain open hinges and are not addressed by this pipeline.
- RC-8-5. Inside the pipeline, S⁰ (two points) was already implicit in L4 W14 (η = ±1) and L5 Q14 (poles). Level 8 names it as the sole derived sphere. This adds no new content to those levels, which are unedited.
- RC-8-6. S4 shows that 2-dimensional spherical homology does occur in a Two-Rocks-derived poset under a supplied construction, as 24 wedged S² at n = 5. This is a fact to keep on the record. It is not a single sphere, and it is not evidence for canon S².

## Final Level 8 verdict
CLOSED — S² EJECTED.
- Surviving (DERIVED): the finite object 𝒯_n of §2 and S⁰ = {±1} with χ = 2.
- EJECTED, with the minimal missing axioms named:
  - closed 2-manifold: Y1 2-cell rule, Y2 flip D / constant colourings, Y3 n = 3;
  - SO(3) and K > 0: X1 ℝ, X2 rank 3, X3 positive-definite form;
  - spherical metric, equator and 4πρ²: X1–X3, plus the L5/L7 ring and projection ejections;
  - S² as Two Rocks' own object additionally needs the X4 bridge.

## 8-level pipeline summary (all local, unpushed)
| Level | Commit(s) | File SHA-256 (current, prefix) | Seal SHA-256 (prefix) | Verdict |
|---|---|---|---|---|
| 1 Axiom | `a659e38` | `cc74d7fb` | `f8c994fb` | CLOSED |
| 2 Transfer | `1d1eaef` | `0c625f84` | `a7f99c02` | CLOSED |
| 3 Floor | `982c943` | `852f7aec` | `abb69de0` | CLOSED (n free) |
| 4 Polarity | `ffab9b3`, `391e24e` | `39014761` | `5c06f11a`, `1eb45efd` | CLOSED on complete histories (Part 2) |
| 5 Ring | `e6c1ceb`, `8a8d826` | `5918d6e1` | `32fa6d61`, `0cf0cf4c` | CLOSED WITH EJECTIONS (ℤ/M ≥ 3, J, 64, equator, cosine) |
| 6 Second Axis | `4589520` | `4bb78546` | `7f58a58a` | CLOSED WITH EJECTIONS (90°, norm, R = 32, B = 64) |
| 7 Area Measure | `893cb56` | `4cd6c88b` | `b5f3ccc9` | CLOSED WITH EJECTIONS (4πρ², 4096, Archimedes) |
| 8 Sphere | this commit | this file | `9f0d4632` | CLOSED — S² EJECTED; S⁰ DERIVED |

No push.
