# Maxwell strip — Lorentz force (postulate 5)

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
| 5 | Lorentz: F = q(E + v×B) | The effect on an entity is its coupling times the local share, plus a motion-dependent transverse part. | Force as an entity (mass, inertia, kg·m·s⁻²), charge q as an attribute separate from the entity, fields E and B, velocity v (space and time), cross product (3 oriented axes) | **EJECTED**. "Force" and "charge" reduce to one completed-transfer count plus one kernel weight C(ρ). The split C = q·E is not determined, and v×B has no axes. | reduction steps [derived]; "C(ρ) is the effect on a rock" [asserted] |

## 2. Postulate 5: Lorentz force

**Question: is having "force" and "charge" as separate entities the smuggled layer?**

### 2.1 Core and what it leans on
- Core principle: force equals charge times field, i.e. the coupling strength times the local share, plus a velocity-dependent part q·v×B. [supplied: standard form]
- Leans on:
  - (a) Force, with units N = kg·m·s⁻². That needs mass, space and time. [supplied: SI units] Mass, space and time are not in the axiom. [supplied: the axiom says "no space, no time, no field, no mass"]
  - (b) Charge q, in C = A·s, as an attribute carried by an entity. [supplied: SI units]
  - (c) The fields E and B. [ejected in the Gauss file]
  - (d) The velocity v = displacement per time. [asserted if used]
  - (e) The cross product, which needs three oriented axes. [supplied: standard vector algebra]

### 2.2 Math
1. The only interaction is a transfer between the two rocks, which completes or doesn't. [supplied]
2. With exactly two entities, every completed transfer involves both. If N_A and N_B are the completed transfers involving A and B, then N_A = N_B = N. [derived from 1]
3. Charge as a separate attribute: a rock attribute q_A ≠ q_B would need a count that distinguishes A from B. By step 2 the counts are equal, so no separate charge attribute is produced. [derived]
4. Sign: Re C(ρ) = λ(1+2ρ)e^(−ρ/3)cos(πρ/2). Sign changes fall at ρ = 1, 3, 5 (numeric 1.001, 3.001, 5.001 on a 0.001 grid, compute_out.txt). Re C > 0 on [0,1) and (3,5); Re C < 0 on (1,3). [derived] The sign is a function of separation ρ, not of which rock is which. [derived] Reading the sign as attraction or repulsion (like/unlike) is [asserted].
5. The product q·E: a completed transfer at ρ has one kernel weight C(ρ). [supplied kernel] Writing C(ρ) = q·E(ρ) is not unique: for any constant q ≠ 0, E(ρ) = C(ρ)/q reproduces the same product. So q is an undetermined scale. [derived] The kernel already has one such scale, λ, and it is [asserted] (4c1f9a4). Identifying q with λ is [asserted] and is not used here.
6. Merge: E(A,B) = (A∪B, ∅). After a merge there is one entity and an empty slot, so no pair remains for a force to act between. [supplied operator; consequence derived] The one-rock transfer is a separate operator and is not used here. [supplied]
7. Magnetic part: v = Δρ/Δk is not supplied. [asserted if used] The radial shells give one index ρ and no transverse axes, so v×B has no count form. [derived from the input list]
8. Inertia: F = m·a needs m, and the axiom has no mass. [supplied] "Kilogram = ring contraction count" is [asserted] in the Two Rocks core paper (§7.2).
9. Dimensions: N, C(ρ), ρ and sign are dimensionless. F (N), q (C), E (V/m) and B (T) are SI scaffolding with no count form here. [derived]
10. FOUNDATIONAL test: removing force, charge, v or the cross product leaves every supplied construction item intact (C(ρ), φ = πρ/2, the 32-step ladder, closure at ρ = 4). [derived: inspection] So none of them is foundational.

### 2.3 Answer and verdict
- Yes, in the sense of the sealed rules: force and charge as separate entities are not supplied by the axiom. Both reduce to one completed-transfer count N (step 2) and one kernel weight C(ρ) (step 5). The q·E split is not determined (step 5), and the sign belongs to ρ, not to a rock (step 4). [derived]
- Calling that layer "smuggled" means it is an import that is not in the axiom list. [asserted]
- Verdict: **EJECTED**. No law of motion is produced as a derived replacement, because there is no time, mass or transverse axis. The statement "the effect of a transfer at ρ is C(ρ)" is a reading of the supplied kernel, not a derivation. [asserted] [verdict per sealed rule]

## 3. Record conflicts

1. **Prior strip, 2026-12-03 (TEM-15).** Seal `ebaec1949a64deff3003f5ef002e3b8e68990a1d1eca61ff01fce63825b73b65`, 2026-12-03 04:51:17 ET. Box only (/workspace/egt_audit/maxwell_bare_strip/); no copy found by grepping "Maxwell" in freeemc2/EGT-Revolution-OS (4c1f9a4) or freeemc2/claude-memory (86b344a).
   - 1a. Lorentz. On 12-03: "a signed transfer between two entities (the like/unlike reading is asserted)", with gaps G11 (force, inertia), G12 (v×B) and G13 (the charge value e). Here, the signed-transfer reading stands, and the like/unlike reading stays [asserted]. New under the spherical kernel: the sign of Re C flips with ρ at 1, 3, 5 (§2.2.4). On 12-03, C = 1+2r changed sign once, between r = −1 and 0, with the zero at −½ (not a lattice point, G0); for r ≥ 0 the sign was fixed. G11, G12 and G13 remain open.
   - 1b. The 12-03 strip also treated linearity (#5) and ε0/μ0 (#6). They are not among today's five postulates and were not re-tested. The 12-03 results for them stand as recorded there.
2. **Two Rocks core paper (4c1f9a4), §7.2.** "Kilogram = ring contraction count" is [asserted]. §2.2.8 inherits that status.

## 4. Open items

- O1. The charge value e has no count form (12-03 G13). α and 1/137 are not used.
- O2. Velocity Δρ/Δk and transverse axes are not supplied, so v×B is not produced.
- O3. The sign of Re C is a ρ-property, so a rock-attribute sign (like/unlike) is not produced. Reading the sign as attraction or repulsion is [asserted].
- O4. The q·E split is not determined; q, like λ, is a free scale.
- O5. Mass and inertia are not in the axiom, and the kilogram reduction is [asserted].
