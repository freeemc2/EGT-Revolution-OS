# Two Rocks: The Core Derivation

**Date:** 2026-12-08
**Framework:** EGT (Effective Geometry Transfer) / Two Rocks
**Kernel used throughout:** C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), λ = 0.001 [supplied]
**Phase law:** spherical, φ(ρ) = πρ/2. The flat-frame law φ = πρ/4 is retired [supplied].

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

4.1 C(ρ) = λ(1+2ρ) e^(−ρ/3) e^(iπρ/2), with λ = 0.001. [supplied]

4.2 Magnitude = overlap plus decay, with the factor (1+2ρ) as overlap and e^(−ρ/3) as decay. Phase = spherical rate (3.2). [supplied] The physical identification of each factor is [asserted]. The coefficients 2 and 1/3 are not derived from Sections 1–3.

4.3 λ = 0.001 is a scale factor, not a fitted constant. [supplied] Its provenance is [asserted]; see Record conflicts, item 5.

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

- **Result:** 256 and π/8 alone do not give 402 by product or quotient.
- Reaching 402.12 requires one of two extra steps: an extra factor 4, or substituting the quarter-turn π/2 for the lobe π/8. Neither step is supplied as a rule.
- Even then, the value is 128π = 402.1239, not 402.3.
- The "contraction to 402" step is therefore not shown here. [asserted]
- Born's rule (probability = |amplitude|²) is not derived in this paper. [asserted]

---

## 6. Gravity from EM

6.1 EM transfer at the shell depth where the lens fraction becomes indistinguishable from curvature. [supplied; content asserted]

6.2 **Inverse-square from lens area.** [derived, conditional]
- **Assumption (not derived from Sections 1–3):** a fixed number N of transfers leaving a source is shared evenly over a closed shell of area A(ρ) ∝ ρ² (Euclidean sphere area 4πρ², imported).
- The share per unit area is N / (4πρ²) ∝ ρ^−2.
- Equivalently, the lens area per unit share shrinks as ρ^−2 with radius.
- The inverse-square form follows only under this imported area law and the 3.6 sphere, which is itself asserted.

6.3 Equivalence principle: every transfer responds to the same geometric share. [supplied; content asserted] If the response depends only on the share N/(4πρ²) and on no property of the receiving rock, the response is composition-independent. That step is [derived, conditional on 6.2]. Whether transfers in fact carry no internal label is [asserted].

6.4 Schwarzschild factor: transfer feeding back into its own count (the Mersenne rule running on itself). [supplied; content asserted] The recurrence M_(n+1) = 2M_n + 1 (2.6) is a self-feeding count. No mapping from this recurrence to the Schwarzschild factor (1 − 2GM/(rc²)) is shown here. [asserted]

6.5 A_EGT ≈ 402.3 = 128π − δ, where 128 = 2^7 (seven doublings, seven-shell depth) and δ is the finite-graph gap. [supplied]

6.6 **Arithmetic of 6.5.** [derived arithmetic; dimensionless]
- 2^7 = 128. Also 128 = M_7 + 1 = 127 + 1 (from 2.5).
- 128π = 402.1238597.
- δ = 128π − A_EGT = 402.1238597 − 402.3 = **−0.1761403**.
- **Sign:** A_EGT = 402.3 > 128π, so δ as written in "128π − δ" is negative. A positive gap would require writing A_EGT = 128π + |δ|, with |δ| = 0.1761.
- Relative size: |δ| / 402.3 = 4.378e−4 (0.0438%).
- **Comparison:** 402.163 − 128π = +0.0391 for the rate/λ value 402.163 recorded in the claude-memory repo. See Record conflicts.

6.7 "Seven doublings, seven-shell depth": that 128 counts seven shells is [asserted]. The geometric meaning of δ as a finite-graph gap is [asserted]: no finite-graph calculation producing −0.1761 (or +0.1761) is shown in this paper or found in any repo searched (see 8.1).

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

8.1 **δ's geometric meaning is unproven.** [asserted, open]
- δ = −0.1761 (6.6) is arithmetic only.
- No repo derivation of δ exists in freeemc2/claude-memory: the pattern "128π − δ" was searched at head 2f965f8 on 2026-12-08 and not found.

8.2 **The B_res bridge to A_EGT is unproven.** [asserted, open] No derivation connects B_res = 12.09776 fT [supplied] to A_EGT ≈ 402.3.

8.3 **ℓ_EGT is undimensioned.** [asserted, open] ℓ_EGT ≈ 1.15e−20 m appears without a derivation in any repo. As written it is not dimensionally a length.

8.4 **Two free parameters are still asserted.** [asserted, open]
- (a) The pulsar scale N = 32.
- (b) The 60 Hz sweep reference (bench mapping ρ = 4f / 60 Hz).
- Neither is derived from Sections 1–7.

8.5 **Imports used by the derived steps:** subset counting and the product rule (2.5), the doubling/join recurrence (2.6), Euclidean sphere area (6.2) and the SI cesium definition (7.4). [derived, listed]

8.6 **r = 2.5 is baked into the kernel** coefficients (4.4), not derived from the axiom. [derived, per 4.4]

8.7 **Not used:** α and 1/137 are not used or derived here. The quadratic X² − 137X + 402 = 0 is circular (it returns any chosen target as a root) and is not a derivation. [asserted, rule R5]

### Record conflicts

Quotations are verbatim from the freeemc2/claude-memory clone at head 2f965f8, read on 2026-12-08.

1. `BUILD_REGISTRY.md:91`: "SUPERSEDED (128π path quarantined 2026-10-06) … 402 stands as a postulate; don't re-test 128π."
2. `physics/theory/derivation_aegt_402_connector.md:36–38`: "**The exact number is 402.163**, from rate/λ. NOT 402.3 (a round) and NOT 128π=402.1239 (a later AI fit that lands 0.04% away and "looks elegant" — 128=2^7, π — so ChatGPT grabbed it; it is a coincidence, not the source)."
   `physics/theory/derivation_aegt_402_connector.md:70`: "**A = rate/λ is a TAUTOLOGY, not a derivation.**"
3. `egt_reconstruction_from_two_rocks.md:16`: "No κ, no 128π, no 2^N, no α, no πr/k, no Levi."
   `egt_reconstruction_from_two_rocks.md:82–83`: "128π=402.1239 (coincidental fit) · κ≈0.6370 / |C|²·T²·κ three-factor · 2^N "8 qubits" Hilbert dimension / 256·π/2 · α=1/137 numerology · πr/4 and πr/5 phase-slaving" (listed under "What is REJECTED (bolt-ons — do not reintroduce)").
4. `physics/theory/provenance_aegt_402_origin.md:108–110`: "**402.3 is RESTORED to canon** (canon-2026-10-06, scale-ladder framing; sealed anchor 300f9588). Quarantined: the 2^N/qubit construction, T²=Hilbert, 128π=N_lock·π, the |C|²·T²·κ three-factor, κ as an A factor — the DERIVATION MECHANISMS, not the number."
5. No repo documents δ's origin. "128π − δ" was searched in claude-memory head 2f965f8 on 2026-12-08: no match.
6. λ = 0.001: a 2026-12-08 record notes that the λ prefactor's provenance is disputed. Here λ is used as supplied by the t77u instruction.
7. The repo canon documents (theory/egt-main.tex and others) still show the old phase πr/4. This paper uses πρ/2 within itself only and does not edit those documents.

This paper writes A_EGT ≈ 402.3 = 128π − δ as supplied in t77u, labeled [supplied] / [asserted], with the conflicts above recorded alongside it.

---

## Label summary

Tag counts by section. A "[supplied; content asserted]" tag is counted once under supplied and once under asserted. Section 0 defines the scheme and is not counted.

| Section | [derived] | [supplied] | [asserted] |
|---|---|---|---|
| Header | 0 | 2 | 0 |
| 1 Axiom | 1 | 3 | 0 |
| 2 Counting | 2 | 5 | 2 |
| 3 Radial Structure | 2 | 4 | 1 |
| 4 The Kernel | 2 | 3 | 2 |
| 5 Quantum at the Floor | 1 | 3 | 5 |
| 6 Gravity from EM | 3 | 4 | 7 |
| 7 SI Collapse | 4 | 6 | 6 |
| 8 Open Items | 2 | 2 | 6 |

**Derived:** the arithmetic and calculus steps in 1.4, 2.5, 2.6, 3.3, 3.5, 4.4, 4.5, 5.4 and 6.6, plus the conditional steps in 6.2, 6.3, 7.4 and 7.5.

**Supplied or asserted:** everything else.
