# Two Rocks: The Core Derivation

**Date:** 2026-12-08 (regated 2026-12-09; original commit c7043bf remains in git history)
**Framework:** EGT (Effective Geometry Transfer) / Two Rocks
**Kernel used throughout:** C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), λ = 0.001 [asserted]
**Phase law:** spherical, φ(ρ) = πρ/2. The flat-frame law φ = πρ/4 is retired [supplied].
**Revision:** regate 2026-12-09 (see Section 0a).

---

## 0. Seal

The assumptions were sealed before any repository file was read for this paper.

| Item | Value |
|---|---|
| Sealed file | `SEALED_ASSUMPTIONS.md` |
| SHA-256 | `66e74bbdfbfb462eead06c1dc0d6d549e5a48818e179d42a8ac98e8a4122e326` |
| Sealed at | 2026-12-08 07:16:49 EST (America/New_York) |

The sealed file lists the inputs S1–S10 (the t77u instruction, verbatim), the label scheme and the label rules R1–R8.

### Label scheme

- **[derived]**: the math is shown here step by step from earlier labeled items, with units. Anything imported is named.
- **[supplied]**: an input statement given in the t77u instruction, recorded as an input.
- **[asserted]**: claim content that this paper does not derive. This includes the content of supplied statements whose derivation is not shown.

All numbers in this paper are dimensionless unless a unit is written. Values are collective EGT/Two Rocks framework outputs.

### 0a. Regate 2026-12-09

The regate decision rules were sealed before any file was read for the regate, including this paper and the claude-memory files.

| Item | Value |
|---|---|
| Sealed file | `SEALED_REGATE_RULES.md` |
| SHA-256 | `46de52a9e8c73fbc436a7f1fe7791fe581c46ee55b3059a0fb40c14d479cf8ab` |
| Sealed at | 2026-12-09 05:03:34 EST (America/New_York) |

Outcomes (each applies the sealed rule for that item; nothing is smoothed or reconciled):

**R-1. 402 from 256 pairings × π/8: NOT DERIVED. QUARANTINED.**
- 256 × π/8 = 100.531 (dimensionless; 256 = 2^8, π/8 rad = lobe at ρ = 0.25). It is not 402.
- Candidate missing multipliers, all available from items already in this paper (landmarks 3.3, steps 3.5):

| Multiplier on 256 × π/8 | Source in paper | Result |
|---|---|---|
| 0.25 | lobe ρ | 25.133 |
| 1 | quarter-turn ρ | 100.531 |
| 2 | half-turn ρ | 201.062 |
| 4 | closure ρ (equivalently π/8 → π/2) | 402.124 |
| 8, 16, 32, 64 | 3.5 step counts | 804.248, 1608.495, 3216.991, 6433.982 |

- The paper's construction does not require multiplying lobe × pairings × a closure count. Which landmark multiplies the product is free, and only the multiplier 4 reaches the target value. That is target selection, so the factor is NOT derived.
- A second available combination, 2π × 64 steps per closure (3.5) = 402.124, is likewise a free choice; the paper's construction does not require it.
- Had the factor been derived, the value would be 128π = 402.1239 (6.6), not 402.3.
- Result: **402 NOT DERIVED from the 256·π/8 path. QUARANTINED**, recorded alongside the existing 2026-10-06 quarantine in claude-memory `physics/theory/provenance_aegt_402_origin.md:108–110` and `egt_reconstruction_from_two_rocks.md:82` (which already lists 256·π/2 as rejected). The quarantine is recorded in this paper only; the claude-memory files are unchanged. [asserted]

**R-2. δ: expression RETIRED.**
- 128π − 402.3 = 402.1238597 − 402.3 = −0.1761403 (dimensionless). [derived arithmetic]
- No finite-graph gap is computed from the axioms in this paper, and none was found in any repo searched. A name for δ without a computation is not a geometric meaning.
- The expression "A_EGT ≈ 402.3 = 128π − δ" is **RETIRED** from this paper.
- 402.3 is kept as a [supplied] canon value with no derivation path in this paper.

**R-3. λ = 0.001: one status, [asserted].**
- No derivation of λ appears in this paper. Provenance is disputed in the record (see Record conflicts, item 6). The single status is **[asserted]**.
- **λ = 0.001 is asserted.**
- |C(ρ)| scales linearly with λ: |C|(ρ; λ) = (λ/0.001) · |C|(ρ; 0.001). Shapes, phase landmarks and the ρ = 2.5 magnitude peak (4.4) do not depend on λ. The λ-free quantity |C/λ|² (4.5) is unchanged.

**R-4. Euclidean area 4πρ²: [asserted], NOT derived from the counting.**
- Mersenne counting (2.5, 2.6) gives cumulative counts M_n = 2^n − 1 and new counts per level 2^(n−1) (M_n − M_(n−1) = 2^(n−1)).
- If shell index n is identified with ρ (3.1 calls ρ a dimensionless shell index), shell occupancy doubles per shell: 1, 2, 4, 8, 16, 32, 64, 128 for n = 1…8. That is exponential in n, not ∝ ρ².
- General form: flux per unit shell element ∝ 1/A(ρ). With A ∝ occupancy 2^(n−1), flux ∝ 2^−n: 0.5, 0.25, 0.125, 0.0625, 0.03125 for n = 1…5.
- Comparison with ρ^−2 at ρ = n: ratio 2^−ρ / ρ^−2 = 0.5 (ρ=1), 1.0 (ρ=2), 1.0 (ρ=4), 0.25 (ρ=8). The two forms agree at ρ = 2 and ρ = 4 only and diverge elsewhere.
- Recovering ρ^−2 from 2^n occupancy needs the mapping n = 2·log2(ρ) (a power-law shell spacing). That mapping is not in the axiom, counting or radial items. [asserted]
- Without 4πρ²: inverse-square (6.2) and the equivalence claim (6.3) are conditional or unsupported, as relabeled below.

#### Changes from c7043bf

| Location | c7043bf | Now |
|---|---|---|
| Header, kernel line | λ = 0.001 [supplied] | λ = 0.001 [asserted] |
| 4.1 | λ = 0.001 [supplied] | λ = 0.001 [asserted] |
| 4.3 | scale factor, not fitted [supplied]; provenance [asserted] | "λ = 0.001 is asserted"; the scale-factor wording is recorded as an input statement only |
| 5.4 | label [derived arithmetic]; "contraction to 402 not shown" | [derived arithmetic] for the table; 402 NOT DERIVED, QUARANTINED; multiplier table added |
| 6.2 | [derived, conditional] on Euclidean area | [asserted]; occupancy computation added; Euclidean area unsupported |
| 6.3 | [derived, conditional on 6.2] | [asserted]; the implication is conditional on an asserted premise |
| 6.5 | A_EGT ≈ 402.3 = 128π − δ [supplied] | expression RETIRED; 402.3 [supplied] canon value, no derivation path |
| 6.6 | sign note and "positive gap" alternative | arithmetic stated plainly; positive-gap alternative removed |
| 6.7 | 128 as seven-shell depth [asserted]; δ finite-graph gap [asserted] | 128 as seven-shell depth [asserted]; δ gap claim retired |
| 8.1 | δ unproven [asserted, open] | δ retired; no geometric meaning shown |
| 8.5 | imports list included Euclidean sphere area as an import of a [derived] step | Euclidean area moved to asserted premises |
| 8.8, 8.9 (new) | none | quarantine of the 256·π/8 → 402 path; λ asserted |
| Record conflicts 6 | λ "used as supplied" | λ asserted; disputed provenance recorded |
| Record conflicts 8 (new) | none | δ expression retired |
| Label summary | previous counts | recomputed |

All other text is unchanged.

---

## 1. Axiom

1.1 Two rocks: two discrete entities and nothing else. There is no space, no time, no field, no mass and no background. [supplied]

1.2 The only operation between them is a transfer, one rock acting on the other. [supplied]

1.3 A transfer either completes or it doesn't, and that is the entire event set: E ∈ {complete, not complete}. [supplied]

1.4 Each transfer event is therefore one binary outcome (2 possible states, dimensionless). This follows from 1.3 by enumeration of the stated outcomes. [derived]

---

## 2. Counting

2.1 Each completed transfer is one count. Counts accumulate. [supplied]

2.2 At any structure, the set of counts is finite: the closed set. [supplied]

2.3 The floor is where counting terminates, the boundary below which no further subdivision is possible. [supplied]

2.4 The overlap rule at the floor between adjacent counts produces 2^n − 1: 1, 3, 7, 15 (the Mersenne integers). [supplied] The physical content, that this overlap rule operates at the floor, is [asserted].

2.5 **Mersenne count as nonempty subsets.** [derived; imports subset counting]
- Take n distinct completed counts. By 1.4, each count is either included in a combination or not: 2 choices per count.
- Over n counts, that gives 2 × 2 × … × 2 = 2^n combinations, including the empty one.
- Removing the empty combination (no completed transfer, so no count) leaves 2^n − 1.
- n = 1, 2, 3, 4 gives 1, 3, 7, 15. Extending to n = 5, 6, 7 gives 31, 63, 127. All are dimensionless.
- **Imported:** the product rule for independent binary choices, and the identification of "overlap of adjacent counts" with "nonempty combination". Neither step comes from the axiom alone.

2.6 **Mersenne recurrence.** [derived; imports the doubling rule]
- Let M_n = 2^n − 1. Then M_(n+1) = 2M_n + 1.
- Check: 2(2^n − 1) + 1 = 2^(n+1) − 1.
- Reading: two copies of the previous closed set, plus one joining count.
- **Imported:** "two copies plus one join" as the operation. The axiom does not state it.

2.7 "Integer generation from pure counting, no number line assumed, no arithmetic imported." [supplied] As shown in 2.5 and 2.6, the explicit construction here imports the product rule and a doubling/join operation. The claim that no arithmetic is imported is therefore [asserted], not shown.

---

## 3. Radial Structure

3.1 Counts are arranged by magnitude into radial shells at radius ρ (dimensionless shell index). [supplied]

3.2 Phase accumulates at π/2 rad per unit ρ: φ(ρ) = πρ/2 (the spherical rate). [supplied]

3.3 **Landmarks from φ = πρ/2.** [derived arithmetic]

| ρ | φ = πρ/2 (rad) | Turn |
|---|---|---|
| 0.25 | π/8 | lobe |
| 1 | π/2 | quarter-turn |
| 2 | π | half-turn |
| 4 | 2π | full closure |

3.4 Thirty-two steps per half-cycle. [supplied]

3.5 **Step size.** [derived]
- A half-cycle runs from φ = 0 to φ = π, which is ρ = 0 to ρ = 2 (from 3.3).
- Δρ = 2/32 = 1/16 = 0.0625 (dimensionless).
- Δφ = (π/2)·(1/16) = π/32 rad ≈ 0.098175 rad.
- A full closure (ρ = 0 to 4) is 64 steps.
- The lobe at ρ = 0.25 falls at step 4, since 0.25 / (1/16) = 4.

3.6 The sphere falls out of arranging counts by magnitude on a closed surface where rotation must return. [supplied] The content is [asserted]. No step in this paper derives a sphere, a closed 2-surface or a return condition from 1.1–2.7.

---

## 4. The Kernel

4.1 C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), with λ = 0.001. The kernel form is [supplied]. The value λ = 0.001 is [asserted].

4.2 Magnitude = overlap plus decay, with the factor (1+2ρ) as overlap and e^(−ρ/3) as decay. Phase = spherical rate (3.2). [supplied] The physical identification of each factor is [asserted]. The coefficients 2 and 1/3 are not derived from Sections 1–3.

4.3 **λ = 0.001 is asserted.** The t77u instruction states λ is a scale factor, not a fitted constant; that statement is recorded here as an input, and no derivation of λ appears in this paper. Provenance is disputed (Record conflicts, item 6). Numeric values of |C| scale linearly with λ; shapes, landmarks and the ρ = 2.5 peak do not depend on λ. [asserted]

4.4 **Magnitude maximum.** [derived, given 4.1]
- d/dρ[(1+2ρ)e^(−ρ/3)] = e^(−ρ/3)·[2 − (1+2ρ)/3].
- Setting this to 0 gives 1 + 2ρ = 6, so ρ = 2.5.
- The location ρ = 2.5 is fixed by the supplied coefficients (2, 1/3). It is baked into the kernel form, not derived from the axiom.

4.5 **Kernel values.** [derived numerically from 4.1; all dimensionless]

| ρ | φ (rad) | \|C\| | Re C | Im C | \|C/λ\|² |
|---|---|---|---|---|---|
| 0 | 0 | 1.00000e−3 | +1.00000e−3 | 0 | 1.00000 |
| 0.25 | π/8 | 1.38007e−3 | +1.27502e−3 | +5.28129e−4 | 1.90458 |
| 1 | π/2 | 2.14959e−3 | 0 | +2.14959e−3 | 4.62075 |
| 2 | π | 2.56709e−3 | −2.56709e−3 | 0 | 6.58993 |
| 2.5 | 5π/4 | 2.60759e−3 | −1.84384e−3 | −1.84384e−3 | 6.79952 |
| 4 | 2π | 2.37237e−3 | +2.37237e−3 | 0 | 5.62816 |

- Floating-point residues of order 1e−19 are written as 0.
- |C(2.5)/λ|² = 6.79952 matches the canon |C|² ≈ 6.7995. That canon value is the λ-free magnitude squared. With λ included, |C(2.5)|² = 6.79952e−6.

---

## 5. Quantum at the Floor

5.1 Superposition: multiple transfers between the same pair before any count lands. [supplied; content asserted]

5.2 Measurement: the count completing. The address stays unwritten until termination. [supplied; content asserted]

5.3 Born's rule from the ring: 256 pairings, π/8 lobe, contraction to 402. [supplied; content asserted]

5.4 **Arithmetic check of 5.3.** [derived arithmetic]
- 256 = 2^8 (dimensionless). π/8 = 2π/16 rad, which is the lobe at ρ = 0.25 (3.3).

| Combination | Value |
|---|---|
| 256 × π/8 | 100.531 |
| 256 / (π/8) | 651.899 |
| 256 × π/2 | 402.1239 (= 128π) |
| 256 × (π/8) × 4 | 402.1239 (= 128π) |
| 402.3 / (π/8) | 1024.45 (not an integer power of 2) |
| 402.3 / 256 | 1.571484 (π/2 = 1.570796; difference 6.9e−4) |

- **Result:** 256 and π/8 alone do not give 402 by product or quotient: 256 × π/8 = 100.531.
- The missing factor 4 (or π/8 → π/2) is not derived. Which landmark multiplies the product is a free choice (0.25, 1, 2, 4 all available; see 0a R-1), so it is target selection. [asserted]
- Even with the factor, the value is 128π = 402.1239, not 402.3. [derived arithmetic]
- **402 is NOT DERIVED from the 256·π/8 path. QUARANTINED** (0a R-1), alongside the 2026-10-06 quarantine in claude-memory `physics/theory/provenance_aegt_402_origin.md:108–110` and `egt_reconstruction_from_two_rocks.md:82`. [asserted]
- Born's rule (probability = |amplitude|²) is not derived in this paper. [asserted]

---

## 6. Gravity from EM

6.1 EM transfer at the shell depth where the lens fraction becomes indistinguishable from curvature. [supplied; content asserted]

6.2 **Inverse-square from lens area.** [asserted]
- The inverse-square form needs the shell area A(ρ) ∝ ρ². The Euclidean sphere area 4πρ² is an imported 3D-embedding assumption. It is not derived from the counting (0a R-4). [asserted]
- General form: share per unit area = N / A(ρ), where N is the number of transfers leaving a source. With A ∝ ρ², share ∝ ρ^−2.
- If A is taken from Mersenne shell occupancy 2^(n−1) with n = ρ, share ∝ 2^−n, exponential and not ρ^−2 (computed in 0a R-4). The two agree at ρ = 2 and 4 only.
- Inverse-square therefore stands only as a conditional on A(ρ) ∝ ρ², which is [asserted]. It is not supported by the counting.

6.3 Equivalence principle: every transfer responds to the same geometric share. [supplied; content asserted] The step "if the response depends only on the share N/A(ρ) and on no property of the receiving rock, the response is composition-independent" is a logical restatement of that premise. The premise, and the form of A(ρ), are [asserted]. Without a derived A(ρ) the equivalence claim is unsupported. [asserted]

6.4 Schwarzschild factor: transfer feeding back into its own count (the Mersenne rule running on itself). [supplied; content asserted] The recurrence M_(n+1) = 2M_n + 1 (2.6) is a self-feeding count. No mapping from this recurrence to the Schwarzschild factor (1 − 2GM/(rc²)) is shown here. [asserted]

6.5 A_EGT ≈ 402.3. This value is a [supplied] canon value with no derivation path in this paper. The t77u expression "402.3 = 128π − δ" (128 = 2^7, δ = finite-graph gap) is **RETIRED** from this paper: no finite-graph gap is computed from the axioms, so no geometric meaning for δ is shown.

6.6 **Arithmetic.** [derived arithmetic; dimensionless]
- 2^7 = 128. Also 128 = M_7 + 1 = 127 + 1 (from 2.5).
- 128π = 402.1238597.
- 128π − 402.3 = 402.1238597 − 402.3 = −0.1761403.
- |−0.1761403| / 402.3 = 4.378e−4 (0.0438%).
- For comparison, 402.163 − 128π = +0.0391, where 402.163 is the rate/λ value recorded in the claude-memory repo. See Record conflicts.
- 128π is not equal to 402.3. No relation between 128π and 402.3 is derived here.

6.7 "Seven doublings, seven-shell depth": that 128 counts seven shells is [asserted]. This paper shows no step from 2^7 to a seven-shell structure. The finite-graph-gap claim for δ is retired (6.5).

---

## 7. SI Collapse

7.1 Action = crossings × separation. [supplied; content asserted]

7.2 Kilogram = ring contraction count. [supplied; content asserted]

7.3 Meter = parallax angle over a chosen reference. [supplied; content asserted]

7.4 Second = a chosen reference count on the cesium-133 F=3 → F=4 ground-state hyperfine transfer. [supplied] The SI definition fixes this count at 9 192 631 770 periods per second. That is external SI input, not derived here. Under that definition, the second is a count of transfer periods, so it is a count times a chosen reference. [derived from the SI definition]

7.5 All four SI base units listed (action/J·s, kg, m, s) reduce to counts or ratios plus an arbitrary reference. [supplied; content asserted except 7.4]
- A count divided by a count is dimensionless. [derived]
- An angle is a ratio of arc to radius, so it is dimensionless. [derived]
- Therefore, any unit written as count × reference or ratio × reference carries its dimension entirely in the reference. [derived]
- Showing that kg, m and J·s actually take this form is not done here beyond the supplied statements. [asserted]

7.6 The reference is external scaffolding, not geometry. [supplied; content asserted]

---

## 8. Open Items

8.1 **δ: expression retired; no geometric meaning shown.** [asserted, open]
- 128π − 402.3 = −0.1761 (6.6) is arithmetic only.
- No repo derivation of δ exists in freeemc2/claude-memory: the pattern "128π − δ" was searched at head 2f965f8 on 2026-12-08 and not found.

8.2 **The B_res bridge to A_EGT is unproven.** [asserted, open] No derivation connects B_res = 12.09776 fT [supplied] to A_EGT ≈ 402.3.

8.3 **ℓ_EGT is undimensioned.** [asserted, open] ℓ_EGT ≈ 1.15e−20 m appears without a derivation in any repo. As written it is not dimensionally a length.

8.4 **Two free parameters are still asserted.** [asserted, open]
- (a) The pulsar scale N = 32.
- (b) The 60 Hz sweep reference (bench mapping ρ = 4f / 60 Hz).
- Neither is derived from Sections 1–7.

8.5 **Imports used by the derived steps:** subset counting and the product rule (2.5), the doubling/join recurrence (2.6) and the SI cesium definition (7.4). Euclidean sphere area (6.2) is not used by any derived step; it is an asserted premise. [derived, listed]

8.6 **r = 2.5 is baked into the kernel** coefficients (4.4), not derived from the axiom. [derived, per 4.4]

8.7 **Not used:** α and 1/137 are not used or derived here. The quadratic X² − 137X + 402 = 0 is circular (it returns any chosen target as a root) and is not a derivation. [asserted, rule R5]

8.8 **256·π/8 → 402 path:** NOT DERIVED, QUARANTINED (0a R-1, 5.4). The claude-memory quarantine files are unchanged. [asserted]

8.9 **λ = 0.001 is asserted** (4.3, 0a R-3). [asserted, open]

### Record conflicts

Quotations are verbatim from the freeemc2/claude-memory clone at head 2f965f8, read on 2026-12-08.

1. `BUILD_REGISTRY.md:91`: "SUPERSEDED (128π path quarantined 2026-10-06) … 402 stands as a postulate; don't re-test 128π."
2. `physics/theory/derivation_aegt_402_connector.md:36–38`: "**The exact number is 402.163**, from rate/λ. NOT 402.3 (a round) and NOT 128π=402.1239 (a later AI fit that lands 0.04% away and "looks elegant" — 128=2^7, π — so ChatGPT grabbed it; it is a coincidence, not the source)."
   `physics/theory/derivation_aegt_402_connector.md:70`: "**A = rate/λ is a TAUTOLOGY, not a derivation.**"
3. `egt_reconstruction_from_two_rocks.md:16`: "No κ, no 128π, no 2^N, no α, no πr/k, no Levi."
   `egt_reconstruction_from_two_rocks.md:82–83`: "128π=402.1239 (coincidental fit) · κ≈0.6370 / |C|²·T²·κ three-factor · 2^N "8 qubits" Hilbert dimension / 256·π/2 · α=1/137 numerology · πr/4 and πr/5 phase-slaving" (listed under "What is REJECTED (bolt-ons — do not reintroduce)").
4. `physics/theory/provenance_aegt_402_origin.md:108–110`: "**402.3 is RESTORED to canon** (canon-2026-10-06, scale-ladder framing; sealed anchor 300f9588). Quarantined: the 2^N/qubit construction, T²=Hilbert, 128π=N_lock·π, the |C|²·T²·κ three-factor, κ as an A factor — the DERIVATION MECHANISMS, not the number."
5. No repo documents δ's origin. "128π − δ" was searched in claude-memory head 2f965f8 on 2026-12-08: no match.
6. λ = 0.001: a 2026-12-08 record notes that the λ prefactor's provenance is disputed, and the value appears as canon in the t70u, t71u and t77u instructions. This paper's single status for λ is [asserted].
7. The repo canon documents (theory/egt-main.tex and others) still show the old phase πr/4. This paper uses πρ/2 within itself only and does not edit those documents.

8. The t77u expression "A_EGT ≈ 402.3 = 128π − δ" is retired from this paper (6.5). Item 5 (no repo documents δ's origin) stands.
9. The claude-memory quarantine of 128π, 2^N and 256·π/2 (items 1–4) is cited by this paper. The claude-memory files are unchanged.

---

## Label summary

Tag counts by section, counted mechanically from the bracketed tags in each section. A "[supplied; content asserted]" tag counts once in each column. The label-scheme definitions and the "Changes from c7043bf" table are excluded.

| Section | [derived] | [supplied] | [asserted] |
|---|---|---|---|
| Header | 0 | 1 | 1 |
| 0a Regate (outcomes) | 1 | 1 | 5 |
| 1. Axiom | 1 | 3 | 0 |
| 2. Counting | 2 | 5 | 2 |
| 3. Radial Structure | 2 | 4 | 1 |
| 4. The Kernel | 2 | 2 | 3 |
| 5. Quantum at the Floor | 2 | 3 | 6 |
| 6. Gravity from EM | 1 | 4 | 10 |
| 7. SI Collapse | 4 | 6 | 6 |
| 8. Open Items | 2 | 1 | 8 |
| **Total** | 17 | 30 | 42 |

**Derived:** arithmetic and calculus steps in 1.4, 2.5, 2.6, 3.3, 3.5, 4.4, 4.5, 5.4 (table and 128π value), 6.6, plus 7.4 and 7.5 (from the SI definition and ratio definitions).

**Supplied or asserted:** everything else. After the regate, λ = 0.001, the Euclidean area, inverse-square (6.2), equivalence (6.3) and the 402 path are [asserted] or quarantined.
