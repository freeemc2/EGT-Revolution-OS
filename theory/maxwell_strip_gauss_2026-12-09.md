# Maxwell strip — Gauss pair (postulates 1, 2)

Date: 2026-12-09. Framework: Two Rocks + spherical kernel C(ρ) = λ(1+2ρ)e^(−ρ/3)e^(iπρ/2), λ = 0.001. Flat-frame πρ/4 is retired.
Rule (supplied): reduce each postulate to its core principle and test whether it rebuilds from Two Rocks + C(ρ). If it rebuilds cleaner, keep it relabeled. If it leans on a postulate the geometry eliminated, eject or rederive it. If the sphere cannot run without it, it is foundational, not circular.
Labels: [derived] = step-by-step math from prior labeled items, with dimensions closing; [supplied] = framework input; [asserted] = everything else.
Companion files: theory/maxwell_strip_gauss_2026-12-09.md, theory/maxwell_strip_induction_2026-12-09.md, theory/maxwell_strip_lorentz_2026-12-09.md.

## 0. Seal

- File sealed: `SEALED_RULES.md`
- SHA-256: `db42973b44053e5e003dee3562b07776b6887ed7d4bbd6e4859df90eb9c79fbd`
- Sealed: 2026-12-09 05:06:47 EST, before any repo file, prior strip output or box clone was read.
- Kernel note: the request text wrote e^(−r/3); r is read as ρ throughout. [supplied]

Sealed text, verbatim:

````
# SEALED RULES — Maxwell strip under Two Rocks + spherical kernel (2026-12-09)

Sealed before any repo file, prior strip output, or box clone was read.

## Inputs (supplied)
- Axiom: two discrete entities (rocks). One operation: a transfer that completes or does not. No space, time, field, mass, or background primitive.
- Canonical merge E(A,B) = (A∪B, ∅). The one-rock transfer is a separate operator.
- Counts: each completed transfer = one count; finite closed set; floor = termination of subdivision; overlap rule gives 2^n − 1 (1, 3, 7, 15, ...).
- Radial shells at ρ; phase φ(ρ) = πρ/2 (spherical rate); landmarks ρ = 1 (quarter), 2 (half), 4 (full, 2π); 32 steps per half-cycle (Δρ = 1/16, Δφ = π/32).
- Kernel C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), λ = 0.001. The request text wrote e^(−r/3); r is read as ρ.
- Rule: reduce each postulate to its core principle; test whether it rebuilds from Two Rocks + C(ρ). Rebuilds cleaner → keep, relabeled. Leans on a postulate the geometry eliminated → eject or rederive. Sphere cannot run without it → foundational, not circular.

## Record status carried in (from regate commit 4c1f9a4, as supplied)
- λ = 0.001: asserted.
- Euclidean area 4πρ²: asserted, not derived from counting.
- Mersenne occupancy 2^(n−1) per shell → flux ∝ 2^−ρ (exponential), not ρ^−2; inverse-square unsupported.
- 402-from-256·π/8 path quarantined; 128π − δ retired.
- Any step needing inverse-square, 1/r² Coulomb, or a divergence theorem over a Euclidean sphere inherits asserted status.
- Exclusions: no α or 1/137 at any step; 137 not re-derived; X² − 137X + 402 = 0 never presented as a derivation; r = 2.5 was baked in, not derived.

## The five postulates (standard SI form, supplied)
1. Gauss (E): ∇·E = ρ_q / ε0
2. Gauss (B): ∇·B = 0
3. Faraday: ∇×E = −∂B/∂t
4. Ampère–Maxwell: ∇×B = μ0 J + μ0 ε0 ∂E/∂t
5. Lorentz: F = q(E + v×B)

## Label rules (fixed)
- [supplied]: an input listed above.
- [derived]: explicit step-by-step math from prior labeled items only, with units/dimensions stated, and dimensions close. A count is dimensionless; any SI constant (ε0, μ0, c, q) that appears must be tagged reference scaffolding or [asserted] — it cannot be [derived] from counts.
- [asserted]: everything else, including any identification (e.g. "X is the same object as Y") that is not forced by math.

## Decision rules (fixed in advance)
- REBUILDS (relabeled): the postulate's core principle follows as [derived] from the supplied inputs, with dimensions closing (SI constants only as scaffolding). Kept, relabeled.
- REDERIVED: the core principle does not follow in its stated form, but a replacement statement does follow as [derived] from the inputs; the replacement is stated and the original form retired.
- EJECTED: the core principle requires a primitive the axiom does not supply (field, continuous space, continuous time, vector potential, force-as-entity, charge-as-entity) and no [derived] replacement is produced. The leaning primitive is named.
- FOUNDATIONAL: only if removing the element makes the kernel/sphere construction fail, shown explicitly (name the step in the construction that breaks). Otherwise not foundational.
- If none of the above can be decided from the math: UNDETERMINED, stated plainly.

## Time rule (fixed)
- "Time-varying" needs a time primitive. Record whether the axiom supplies ordering (a sequence of counts) and whether ordering counts as t. Ordering of completed counts gives an index k (dimensionless). Treating k as t in seconds requires an external reference (cesium/chosen reference count) = scaffolding. ∂/∂t can at most rebuild as a difference over count index Δk; any claim that this equals a continuous time derivative is [asserted].

## Space rule (fixed)
- ρ is a shell index/radius in count units (dimensionless). ∇·, ∇× require a 3-D continuum with metric; if used, the metric/area is [asserted] (inherits 4πρ² status). Discrete analogues (shell-to-shell difference, closed-loop phase sum) may be [derived] if computed.

## Prior strip
- A prior strip of Maxwell's seven postulates (2026-12-03, bare primitives) will be searched for after this seal. Conflicts are recorded factually; no layer it removed is restored without saying so.
````

## 0a. Inputs used here

- Kernel C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), λ = 0.001. [supplied] λ is [asserted] per regate commit 4c1f9a4. Every verdict below uses ratios or signs of C, in which λ cancels. [derived: C(ρ₁)/C(ρ₂) has no λ]
- Phase φ(ρ) = πρ/2, landmarks ρ = 1, 2, 4 → π/2, π, 2π; 32 steps per half-cycle (Δρ = 1/16, Δφ = π/32). [supplied]
- Mersenne shells: cumulative count M_n = 2^n − 1, per-shell count o_n = M_n − M_(n−1) = 2^(n−1). [derived in 4c1f9a4 from the supplied 2^n − 1 rule]
- Euclidean area 4πρ²: [asserted] (4c1f9a4, R-4). Any inverse-square or divergence-theorem step over a Euclidean sphere inherits [asserted].
- Dimensions: counts, ρ, φ and C are dimensionless. [derived: C is a product of λ (pure number), polynomial and exponentials of the pure number ρ] Any SI constant (ε0 in F/m, μ0 in N/A², c in m/s, q in C) is reference scaffolding. [supplied rule, sealed]
- Ordering: the axiom says counts accumulate. [supplied] A before/after index k on completions is read from "accumulate"; the set of counts itself carries no order and no metric. [asserted] k is dimensionless; reading k as t in seconds needs the cesium reference count (9 192 631 770 per s), which is scaffolding. [supplied SI definition; use as t is asserted]
- Computation: `compute.py` / `compute_out.txt` (box: /workspace/egt_audit/maxwell_strip_2026-12-09/). Numbers below are copied from that output.

## 1. Summary table

| # | Postulate (standard form) | Core principle (one line) | Leans on | Verdict | Label |
|---|---|---|---|---|---|
| 1 | Gauss (E): ∇·E = ρ_q/ε0 | What leaves a closed region equals what is inside it. | A field E on a continuum, a volume density ρ_q, the charge unit q, ε0, Euclidean area 4πρ² for the 1/r² reading | **REDERIVED**: radial count form ΔM_n = o_n = 2^(n−1), Σ o_j = M_n = 2^n − 1. The field E, the density, ε0 and 1/r² are not produced. | count form [derived]; "field" layer [asserted]; 1/r² [asserted] |
| 2 | Gauss (B): ∇·B = 0 | A closed rotation carries no net source. | A second field B, a vector potential A with B = ∇×A, continuum calculus (div curl = 0) | **FOUNDATIONAL** (core, as phase closure: Σ_(j=0)^(63) e^(iπj/32) = 0). The field statement ∇·B = 0 and A are **EJECTED**. | closure zero-sum [derived]; failure on removal [derived]; closure = ∇·B = 0 [asserted] |

## 2. Postulate 1: Gauss's law for electricity

**Question: does Two Rocks produce a source density, or is "field" the smuggled postulate?**

### 2.1 Core and what it leans on
- Core principle: the divergence of a field equals a source density; in integral form, the net outflow through a closed surface equals the enclosed source. [supplied: standard form]
- Leans on: (a) a field E defined at every point of a 3-D continuum; (b) a volume density ρ_q, which needs a volume; (c) the charge unit q and ε0, which carry SI units; (d) the 1/r² Coulomb reading, which needs Euclidean area 4πρ². [asserted: none of (a)–(d) is in the axiom list]

### 2.2 Math
1. Per-shell source count: o_n = 2^(n−1). Values n = 1…7: 1, 2, 4, 8, 16, 32, 64. [derived in 4c1f9a4; recomputed in compute_out.txt]
2. Enclosed count: M_n = Σ_(j=1)^(n) o_j = Σ_(j=1)^(n) 2^(j−1) = 2^n − 1 (geometric series, ratio 2). Values: 1, 3, 7, 15, 31, 63, 127. [derived]
3. Discrete radial divergence: (∇_ρ M)_n ≡ M_n − M_(n−1) = 2^(n−1) = o_n. The shell difference of the enclosed count equals the per-shell source count. [derived]
4. Discrete integral form (telescoping): Σ_(j=1)^(n) (M_j − M_(j−1)) = M_n − M_0 = M_n, with M_0 = 2^0 − 1 = 0. [derived]
5. Dimensions: o_n, M_n and n are counts, so both sides are dimensionless and close. [derived]
6. Reading the shell difference as "flux through the boundary of shell n" is an interpretation of step 3, not forced by it. [asserted]
7. Source density: a density is count per volume. The axiom has no volume, so "density" is not produced; only count per shell (o_n) is. [derived from the axiom list: no volume primitive]
8. Field: E would be count per unit boundary element. With boundary size A(ρ) = 4πρ²: E ∝ M/ρ², the 1/r² form. [asserted: inherits 4πρ² status]
9. With boundary size taken as shell occupancy o_n (the only size the counting supplies): a single source at the floor gives a share ∝ 1/o_n ∝ 2^−n, which is exponential. [derived in 4c1f9a4] The enclosed-count share M_n/o_n = (2^n − 1)/2^(n−1) = 2 − 2^(1−n) gives 1, 1.5, 1.75, 1.875, 1.9375, 1.96875, 1.984375, which tends to 2 and does not fall off. [derived: compute_out.txt]
10. ε0 converts counts to C²/(N·m²) and q converts a count to coulombs. Both are reference scaffolding; neither appears in steps 1–5. [supplied rule]
11. Kernel far field: |C(ρ)|·ρ² = 5.1941e−2 (ρ=5), 7.4915e−2 (ρ=10), 2.0871e−2 (ρ=20), 2.0990e−4 (ρ=40), which tends to 0. So the kernel's far field is not a 1/ρ² law, because e^(−ρ/3) dominates. [derived: compute_out.txt]
12. Occupancy-weighted kernel sum Σ 2^(n−1)|C(n)|: the term ratio is 2.38844 (n=1), 1.69362 (n=5), 1.50297 (n=20), 1.44732 (n=100), with limit 2e^(−1/3) = 1.43306 > 1. The sum diverges, so there is no finite total under Mersenne occupancy. [derived] Under the asserted Euclidean weight it converges: ∫_0^∞ 4πρ²|C| dρ = 1.289310e+01 (dimensionless). [derived arithmetic on an asserted weight]

### 2.3 Answer and verdict
- Two Rocks produces a source **count** per shell (o_n = 2^(n−1)) and an enclosed count (M_n = 2^n − 1), related by a discrete radial divergence (steps 3–4). [derived]
- It does not produce a source **density** (no volume) or a **field** (no point-valued quantity on a continuum). "Field" is the layer the axiom does not supply. [derived from the axiom list] Calling the field "smuggled" means it is an import that is not in the axiom list. [asserted]
- Verdict: **REDERIVED**. Replacement statement: ΔM_n = o_n and Σ o_j = M_n, both dimensionless. The differential form ∇·E = ρ_q/ε0 is retired. E, ρ_q, ε0 and q are ejected as scaffolding, and 1/r² stays [asserted]. [verdict per sealed rule: core follows in replacement form as derived]
- Not FOUNDATIONAL: no step of the kernel or the sphere construction (C(ρ), φ = πρ/2, the 32-step ladder, closure at ρ = 4) uses E, ρ_q or ε0, so removing them breaks nothing. [derived: inspection of the supplied construction list]

## 3. Postulate 2: Gauss's law for magnetism

**Question: is ∇·B = 0 a real geometric constraint or an artifact of defining B = ∇×A?**

### 3.1 Core and what it leans on
- Core principle: a closed rotation carries no net source, i.e. no monopole. [supplied: standard reading]
- Leans on: a second field B; in potential form B = ∇×A, so ∇·B = ∇·(∇×A) = 0 holds identically for any smooth A on R³. [supplied: standard vector identity] In that form the law is a property of the curl definition: an artifact, not an independent constraint. [derived: the identity holds for every A, so it carries no physical input once B = ∇×A is assumed] Neither B nor A is in the axiom list. [derived from the axiom list]

### 3.2 Math
1. The phase ladder: Δφ = π/32 per step, so 64 steps make a full turn (64 · π/32 = 2π), at ρ = 64 · 1/16 = 4. [derived from supplied Δρ, Δφ]
2. Closure zero-sum: S_64 = Σ_(j=0)^(63) e^(iπj/32) = (1 − e^(i2π))/(1 − e^(iπ/32)) = 0. Numeric |S_64| = 4.284e−15 (round-off). [derived: geometric series]
3. Open cycle: S_63 = Σ_(j=0)^(62) e^(iπj/32) = −e^(iπ·63/32), |S_63| = 1.000000. An open rotation leaves a net residue of exactly one unit phasor. [derived]
4. Removal test, which is what FOUNDATIONAL requires: replace the rate by (π/2)(1+ε).
   - ε = 0.01: φ(4) = 2.02π (no return); 32 steps give 1.01π (not a half-cycle); |S_64| = 0.633819.
   - ε = 0.10: φ(4) = 2.2π; 32 steps give 1.1π; |S_64| = 5.725730.
   - Three supplied construction items fail: "full closure at ρ = 4 (2π)", "32 steps per half-cycle" and "rotation must return". [derived: compute_out.txt]
5. Half-turn sign: e^(iπ(ρ+2)/2)/e^(iπρ/2) = e^(iπ) = −1 for every ρ (checked at ρ = 0.3, 1.0, 2.5). Opposite points of the rotation cancel in pairs, which is why S_64 = 0. [derived]
6. Dimensions: phasors are dimensionless and the sum is dimensionless. [derived]
7. Reading S_64 = 0 as "∇·B = 0" or "no magnetic monopole" maps a phase-closure identity onto a field statement. [asserted]

### 3.3 Answer and verdict
- As written with B = ∇×A, ∇·B = 0 is a property of the curl definition (3.1). [derived] Without A it is an independent postulate about a field the axiom does not supply. [derived from the axiom list]
- The geometric residue the sphere does carry is phase closure: a full 64-step rotation sums to zero (3.2.2). Removing closure breaks the supplied construction (3.2.4). [derived]
- Verdict: **FOUNDATIONAL** for the core (closed rotation, no net residue), as a closure property of the supplied phase law φ = πρ/2. It is not circular: it is input to the construction, not output claimed as a result. [derived per sealed FOUNDATIONAL rule: removal shown to fail] The field form ∇·B = 0, B and A are **EJECTED**. [derived: no B or A primitive; the kernel never uses them]

## 4. Record conflicts

1. **Prior strip, 2026-12-03 (TEM-15).** Seal `ebaec1949a64deff3003f5ef002e3b8e68990a1d1eca61ff01fce63825b73b65`, 2026-12-03 04:51:17 ET. Found only on the box (/workspace/egt_audit/maxwell_bare_strip/). A grep for "Maxwell" in freeemc2/EGT-Revolution-OS (at 4c1f9a4) and freeemc2/claude-memory (at 86b344a) found no copy of it.
   - 1a. Gauss (E). The 12-03 strip kept "weights 2^k/(2^n−1) sum to 1 (derived)" and read 1+2r as a 1-D ball count (asserted); it left gaps G1 (inverse-square) and G2 (ε0, source strength). Here, the weight 2^k/(2^n−1) equals o_(k+1)/M_n, the same Mersenne object normalized by the enclosed count, so the two results agree. G1 and G2 remain open here. The 1+2r ball-count reading is not used here, because the spherical kernel's magnitude (1+2ρ)e^(−ρ/3) is read as overlap plus decay, not as a ball count. That is a change of reading, recorded and not reconciled.
   - 1b. Gauss (B). The 12-03 strip found ∇·B = 0 "vacuous; the antisymmetric zero-sum is an analogy (asserted)", with gap G3. Here, the closure zero-sum S_64 = 0 is [derived] and the verdict is FOUNDATIONAL. The difference comes from the input set: the 12-03 strip excluded phase i, while today's supplied kernel carries e^(iπρ/2). This restores the phase layer that the 12-03 strip removed, as stated in §0a. The identification with ∇·B = 0 stays [asserted], as on 12-03.
   - 1c. The 12-03 antisymmetry C(−1−r) = −C(r) held for C = 1+2r. Under the spherical kernel it fails: at ρ = 0, C(−1) = 1.3956e−3·i against −C(0) = −1.0e−3; at ρ = 1, C(−2) = 5.8432e−3 against −C(1) = −2.1496e−3·i. [derived: compute_out.txt] The pairing used here is instead the half-turn sign e^(iπ) = −1 (3.2.5).
2. **claude-memory physics/theory/insight_unified_coupling.md, line 56** (last commit ee548bc, 2026-10-17), verbatim: "Expected reduction: fields are macroscopic coarse-graining of many pair-transfers with C(r) coupling. ∇·B=0 emerges from directional transfer. c emerges as maximum transfer rate. 1/r² Coulomb emerges as far-field limit of C(r) integrated over many pairs."
   - Against §2.2.11–12: the far field of the spherical kernel falls off faster than ρ^−2 (|C|ρ² → 0), and the Mersenne-weighted sum diverges. 1/r² as a far-field limit of C is not obtained here.
   - Against §3: the ∇·B residue obtained here comes from phase closure, not from directional transfer. No directional-transfer computation was run.
3. **Regate 4c1f9a4 (R-4).** 4πρ² is [asserted]. §2.2.8 and the 1/r² reading inherit that status. Flux ∝ 2^−ρ (R-4) matches §2.2.9 for a single floor source.

## 5. Open items

- O1. "Flux through the shell boundary" (2.2.6) is an interpretation of the count difference. No transfer-crossing operator is defined in the axiom. [asserted]
- O2. A volume or area primitive is needed for any density or field. None is supplied, and 4πρ² stays [asserted].
- O3. Source sign: o_n ≥ 1 always, so counting gives only positive sources. Negative charge has no count form here. [derived: o_n = 2^(n−1) > 0]
- O4. The q value (e) and ε0 are scaffolding with no count origin. α and 1/137 are not used.
- O5. The ∇·B = 0 ↔ S_64 = 0 identification (3.2.7) is [asserted]. A monopole test in count form (a closed cycle with non-zero residue) is not defined.
- O6. r = 2.5 is not used in any verdict. Its status as baked in, not derived, is unchanged.
