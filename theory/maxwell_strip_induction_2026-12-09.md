# Maxwell strip — Induction pair (postulates 3, 4)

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
| 3 | Faraday: ∇×E = −∂B/∂t | A time-varying enclosed quantity induces an opposite circulation. | A time primitive t, fields E and B, continuum curl; optionally E = −∇V − ∂A/∂t (vector potential) | **EJECTED** as a time law. Residue: the phase rate πρ/2 gives a fixed quadrature dC/dρ ∋ (iπ/2)C with no vector potential, but in ρ, not in k or t. | quadrature residue [derived]; induction over k [asserted, needs Δρ/Δk] |
| 4 | Ampère–Maxwell: ∇×B = μ0 J + μ0ε0 ∂E/∂t | A changing E flux sources B, as conduction current does. | B, E, J, time, curl, μ0, ε0, c = 1/√(μ0ε0) | **REDERIVED (conditional on asserted ordering k)**: J and the displacement term collapse into one count increment I_n(k) = ΔM_n(k). "Sources B" is **EJECTED**. | merge of the two terms [derived, conditional]; ordering [asserted]; B side [asserted] |

## 2. Postulate 3: Faraday's law

**Question: does the spherical phase rate πρ/2 produce induction without assuming a vector potential?**

### 2.1 Core and what it leans on
- Core principle: a change of the enclosed quantity (B flux) over time induces a circulation of E with the opposite sign. [supplied: standard form]
- Leans on: (a) a time primitive t and ∂/∂t; (b) two fields E and B; (c) the curl on a 3-D continuum; (d) in potential form, A with E = −∇V − ∂A/∂t. [asserted: none of (a)–(d) is in the axiom list]

### 2.2 Math
1. Log-derivative of the kernel in ρ: d ln C/dρ = 2/(1+2ρ) − 1/3 + iπ/2. [derived: product rule on λ(1+2ρ)·e^(−ρ/3)·e^(iπρ/2); λ drops out]
   - Analytic and numeric values agree (compute_out.txt): ρ = 0: 1.666667 + 1.570796i; ρ = 1: 0.333333 + 1.570796i; ρ = 2: 0.066667 + 1.570796i; ρ = 2.5: 0.000000 + 1.570796i; ρ = 4: −0.111111 + 1.570796i.
2. The imaginary part is π/2 = 1.570796 at every ρ. It is set by the phase rate alone. [derived]
3. At ρ = 2.5 the real part is 0, so dC/dρ = (iπ/2)·C exactly: the change is 90° to C. [derived] ρ = 2.5 is the magnitude peak set by the kernel coefficients 2 and 1/3. It was baked in, not derived from the axiom. [supplied record status]
4. One ladder step: C(ρ + 1/16)/C(ρ) = [(1 + 2ρ + 1/8)/(1 + 2ρ)]·e^(−1/48)·e^(iπ/32). The phasor advances π/32 per step. [derived]
5. Circulation: over 64 steps the phase advances 64·π/32 = 2π, giving winding number 1 at ρ = 4. [derived] This is a fixed loop phase set by the supplied law. It does not depend on any count.
6. No vector potential: steps 1–5 use only C(ρ). A, V and B do not appear. [derived: inspection]
7. Induction needs change over the ordering index k: ΔC/Δk = (dC/dρ)·(Δρ/Δk). The rate Δρ/Δk (how far a shell index moves per completion) is not in the inputs. [asserted if used] With Δρ/Δk = 0, ΔC/Δk = 0, so there is no induction. [derived]
8. Sign: Faraday in phasor form has ∇×E = −iωB, a factor −i. The kernel's ρ-derivative carries +i(π/2). [derived: step 2] Getting −i needs the direction reversed (ρ decreasing, i.e. inward), which is not supplied. [asserted if used] The half-turn gives e^(iπ(ρ+2)/2)/e^(iπρ/2) = −1 at every ρ, so a sign reversal exists at Δρ = 2. [derived] Identifying it with the Lenz minus sign is [asserted].
9. Dimensions: everything in steps 1–8 is dimensionless. Faraday's ω carries s⁻¹, which needs the cesium reference. [supplied SI scaffolding]

### 2.3 Answer and verdict
- The phase rate πρ/2 produces a fixed quadrature (90°) rotation per unit ρ with no vector potential (2.2.2–2.2.6). [derived]
- It does not produce induction. Induction is change over ordering, the kernel has no k-dependence, and Δρ/Δk is not supplied (2.2.7). [derived from the input list]
- Verdict: **EJECTED** as a time law (no derived replacement in k), per the sealed time rule. The radial quadrature is recorded as residue. [verdict per sealed rule]
- Not FOUNDATIONAL: the kernel and the sphere construction run with no time derivative. [derived: no supplied construction item uses t or k]

## 3. Postulate 4: Ampère–Maxwell law

**Question: is the displacement current the same object as the transfer count, or a separate postulate?**

### 3.1 Core and what it leans on
- Core principle: the circulation of B is sourced by the conduction current plus the rate of change of E flux. The second term keeps charge continuity: taking the divergence gives ∇·J + ∂ρ_q/∂t = 0 via Gauss. [supplied: standard form and the standard divergence step]
- Leans on: B, E, J (C·m⁻²·s⁻¹), t, the curl, μ0 (N/A²), ε0 (F/m), and c = 1/√(μ0ε0) = 299 792 458 m/s. [supplied SI scaffolding; none of these is in the axiom list]

### 3.2 Math
1. Count form of the E flux: the enclosed count M_n (rederived Gauss, maxwell_strip_gauss_2026-12-09.md §2). This is the count analogue of ε0Φ_E. [derived there; the analogue reading is asserted]
2. Ordering: index the completions by k. [asserted, §0a] ΔM_n(k) ≡ M_n(k+1) − M_n(k). [definition]
3. Each completed transfer is one count, and counts accumulate. [supplied] So the enclosed count changes only by completions landing inside shell ≤ n: ΔM_n(k) = I_n(k), where I_n(k) is the number of completed transfers landing inside during the step. [derived, conditional on step 2 and on reading "landing inside" as "adds to M_n"]
4. In count form the conduction term (I_n) and the displacement term (ΔM_n) are the same number from the same event. There is one object, not two terms. [derived, conditional on steps 2–3] Answer: the displacement current is the transfer count increment, not a separate postulate, provided ordering is admitted. [conditional derived]
5. Sign: counts only accumulate, so ΔM_n ≥ 0 and I_n ≥ 0. [derived] The standard ∂ρ_q/∂t can be negative (discharge). That case has no count form here. [derived: no count-removal operation in the axiom]
6. Left side, "sources B": B is ejected (Gauss file §3). The only circulation available is the loop phase 2π per closure, which depends on ρ only, so ΔM_n does not change it. No relation ΔM_n → circulation is produced. [derived: φ = πρ/2 has no M or k argument]
7. Wave: the quarter phase is supplied, since e^(iπ·1/2) = i at ρ = 1. [supplied] A wave equation needs ∂²/∂t² and c. Neither is produced (§2.2.7), and c = 1/√(μ0ε0) is scaffolding. [derived from the input list]
8. Dimensions: I_n and ΔM_n are counts per step, dimensionless, so they close. μ0ε0 has units s²/m², which is scaffolding. [derived]

### 3.3 Answer and verdict
- Verdict: **REDERIVED, conditional on the asserted ordering k**. Replacement statement: I_n(k) = ΔM_n(k) ≥ 0, a single count increment. Conduction and displacement are one object. [conditional derived]
- The "sources B" half is **EJECTED**: B, μ0, ε0 and c are not produced. [derived from the input list]
- Not FOUNDATIONAL: the kernel and the sphere run without J, B or the displacement term. [derived: inspection]

## 4. Record conflicts

1. **Prior strip, 2026-12-03 (TEM-15).** Seal `ebaec1949a64deff3003f5ef002e3b8e68990a1d1eca61ff01fce63825b73b65`, 2026-12-03 04:51:17 ET. Box only (/workspace/egt_audit/maxwell_bare_strip/); no copy found by grepping "Maxwell" in freeemc2/EGT-Revolution-OS (4c1f9a4) or freeemc2/claude-memory (86b344a).
   - 1a. Faraday. On 12-03: "only the minus sign, as phase π (derived); no curl, no time", with gaps G4 (curl) and G5 (time); the minus came from C(−1−r) = −C(r). Here, that antisymmetry fails under the spherical kernel (Gauss file §4, 1c), and the minus comes from the half-turn e^(iπ) = −1 (§2.2.8). The quadrature +i(π/2) is a layer the 12-03 strip excluded ("phase i excluded"). It is present here because the kernel is supplied with e^(iπρ/2); that restoration is stated, not hidden. G4 is partly addressed: a fixed loop phase 2π exists (§2.2.5), but no curl operator. G5 is still open.
   - 1b. Ampère–Maxwell. On 12-03: "only the opposite sign; no quarter phase among {±1} (derived), so no wave", with gaps G6 (μ0J), G7 (displacement current) and G8 (wave, c, quarter phase). Here, the quarter phase is supplied (§3.2.7), which closes the quarter-phase part of G8 by input, not by derivation. The wave and c remain open. G7 is now conditionally rederived as ΔM_n (§3.2.4). G6 remains open.
2. **claude-memory physics/theory/insight_unified_coupling.md, line 56** (ee548bc, 2026-10-17), verbatim: "c emerges as maximum transfer rate." No transfer-rate primitive (counts per second) is supplied. c is not obtained here (§3.2.7).
3. **claude-memory canon_egt_two_postulates.md, lines 66–67** (6947e39, 2026-10-06), verbatim: "Origin: the weak-coupling (λ→0.001, LOW power — Brian's Maxwell insight)". Regate 4c1f9a4 records λ = 0.001 as [asserted]. Nothing in this file depends on λ (log-derivatives and ratios), and no Maxwell-to-λ step is produced here.

## 5. Open items

- O1. An ordering-to-time map: k → t needs the cesium reference (scaffolding). Ordering itself is [asserted] from "accumulate".
- O2. Δρ/Δk (shell motion per completion) is not supplied. Without it there is no induction (§2.2.7).
- O3. The sign of the quadrature: the kernel gives +i and Faraday's phasor form has −i. Inward reading is [asserted] if used.
- O4. Discharge (ΔM < 0) has no count form.
- O5. No relation between a count increment and a circulation. B is ejected and the loop phase is fixed by the supplied law.
- O6. μ0, ε0 and c are scaffolding. α and 1/137 are not used.
