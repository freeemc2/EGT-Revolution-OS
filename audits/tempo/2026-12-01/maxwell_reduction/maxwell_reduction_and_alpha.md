---
title: "Reducing the Maxwell Postulates to Their Core with Two Rocks Operators, and What Remains of α"
subtitle: "A stripped-down audit of the electromagnetic scale. DRAFT v0.1 for review"
author: "Prepared for Brian Tice Sr. (executor draft, Grok Bot)"
date: "30 November 2026"
---

**Scope and status.** This is a draft for Brian's review, not submitted anywhere. It does one thing: it strips the seven classical Maxwell postulates down as far as the mathematics allows, maps each layer to an EGT / Two Rocks operator *only where the canon actually supplies one*, and then asks whether the electromagnetic scale α ≈ 1/137 can be produced from the bare Two Rocks transfer and C(r). All numbers are recomputed by `run_all.sh` (`maxwell_numbers.py`, `alpha_search.py`). Repos were read-only; nothing was committed.

**Label legend.** *measured* (instrument or published measurement), *datasheet* (published constant, CODATA 2022 or PDG), *derived* (mathematics or arithmetic from stated inputs, script named), *fitted* (a parameter was tuned to the target), *predicted* (stated before computing; see seal), *asserted* (written in the canon with no derivation or data located), *assumed* (an input I chose).

**Seal.** The predictions I made before any computation are in `sealed_predictions_TEM6.txt`, SHA-256 `fb1d6eb2b2934b0857faa458d86e9b0d053e276d6b90fb4079391fb74fc3ff73`, written 30 Nov 2026 07:03 ET before the canon survey, the enumeration or the Laplacian were run. Appendix A scores them. They are predictions about the outcome of my own computations, not about a future lab measurement; this paper makes no prediction about a future measurement.

**Measured α is never an input.** The CODATA 2022 value 1/α = 137.035999177(21) appears only as the comparison target. Where the SI relations are shown (§4.1) α is *reported* from the measured μ₀, never fed into a derivation.

**A note on the Frame Law.** `CANON_CONSTITUTION.md` Article II bans standard-physics framings from mesh *ballots*. This paper is not a ballot; Brian asked directly for the Maxwell reduction and the α question, which are questions about standard physics. The honesty clause of the same Article (nulls and failed predictions are always reportable) is what this paper follows.

---

# 1. Canon survey: everything EGT says about E, B, charge, ε₀/μ₀, c, gauge and α

I read `theory/egt-main.tex`, `theory/egt-core-reduction.md`, `theory/six-constants-origin.md`, `theory/egt-constants.json`, `README.md`, `predictions/verification-matrix.md` (all in EGT-Revolution-OS) and `MEMORY_physics.md` plus the canon files it links (claude-memory). Search terms: Maxwell, permittivity, permeability, ε₀, μ₀, fine-structure, 1/137, α, gauge, charge, speed of light, field. **Zero hits for ε₀, μ₀ or permittivity/permeability in any canon file.** "Gauge" appears only as "large-N gauge theories" in a citation line. Every EM-related statement found:

| # | file:line | Statement (quoted) | Label |
|---|---|---|---|
| 1 | `egt-core-reduction.md:43-45` | "No geometry assumed. No forces assumed. No fields assumed." | asserted |
| 2 | `egt-core-reduction.md:88` | "Fields, forces, and geometry are **emergent descriptions** of patterns in this lattice." | asserted |
| 3 | `egt-core-reduction.md:104-105,111-112` | speed of information "not necessarily equal to the speed of light"; "Light‑speed (c) is a **local property** of a particular field configuration, not a universal limit." | asserted |
| 4 | `egt-core-reduction.md:76-78` | iterating the merge "and its inverse (separation)" generates the lattice | asserted |
| 5 | `README.md:3` | "gravity is emergent from electromagnetism through a discrete two-state connectivity operator" | asserted |
| 6 | `README.md:14` | "Six postulates emerge from this reduction; each is stated in `theory/egt-core-reduction.md`." | asserted. **Conflict:** that file states no Maxwell-type postulates; its content is the merge, identity/conservation/number, lattice, information speed, black holes and the ladder (§1.1, F1) |
| 7 | `egt-main.tex:24,28,30` | "all physical interactions originate from a single … Operator (C)"; C = λ(1+2r)e^(−r/3)e^(iφ); "r is the dimensionless geometric distance" | asserted |
| 8 | `egt-main.tex:33-34` | r~opt~ = 2.5 from ∂C/∂r = 0 | derived (calculus, §3.8) |
| 9 | `egt-main.tex:52-53` | B~res~ "derived from the EGT factors", 12.09776 fT | asserted; no derivation in the file |
| 10 | `six-constants-origin.md:25,29-31,35-37` | λ = 0.001 "selected"; coefficient 2 "chosen"; decay 1/3 is "Yukawa-type screening … the simplest fraction" | assumed (chosen) |
| 11 | `six-constants-origin.md:49` | C(r) "closely resembles the form of massive propagator kernels and screened potentials" | asserted; the canon's own admission of the massive-mediator reading |
| 12 | `egt-constants.json:2-7` | A~EGT~ 402.3; G~M~ 1.324; B~res~ 12.09776; CCA_Shift 2.99e-14; w~DE~ −0.9975; seasonal 0.05 | asserted / fitted (G~M~) |
| 13 | `verification-matrix.md:8,16` | G = H₀²r*³m_Planck/(π m~e~ M☉), 99.95% | derived (formula) with measured inputs; **contains no e, ε₀, μ₀ or α** |
| 14 | `verification-matrix.md:61` | "α = 1/3 — attenuation (from d = 3)" | asserted. **Name collision:** this α is the decay rate, not α_EM |
| 15 | `verification-matrix.md:58` | N = m~P~/m~e~ = 2.389×10²² | derived (datasheet masses; I recompute 2.3892×10²²) |
| 16 | `canon_egt_two_postulates.md:62-63` | "You do not derive your postulates." | asserted (method) |
| 17 | `canon_egt_two_postulates.md:66-68` | A~EGT~ is "the low-power amplification/gain of the spinning charged circuit … Brian's Maxwell insight" | asserted |
| 18 | `canon_egt_two_postulates.md:77-79` | B~res~ "cosmic-web / galactic-web field … ~10 fT … exact-value origin OPEN" | asserted |
| 19 | `canon_egt_two_postulates.md:86` | "α = 1/137 → 402 — numerology (needs arbitrary fudge; rejected)" | asserted (retraction) |
| 20 | `egt_reconstruction_from_two_rocks.md:16` | "No κ, no 128π, no 2^N, **no α**, no πr/k, no Levi." | asserted |
| 21 | `egt_reconstruction_from_two_rocks.md:23-30` | each factor of C(r) "forced by Two Rocks": (1+2r) = growth of the shared boundary; e^(−r/3) = "screening in d=3"; e^(iφ) = geometric phase, φ free | labelled [DERIVED]. **Conflict:** `six-constants-origin.md:23-37` says the same factors were *chosen* (row 10); the Two Rocks structure (§3.1) contains no operation that yields them |
| 22 | `egt_reconstruction_from_two_rocks.md:55-57` | "Gravity is the emergent gain of the EM circuit. With r* = v~wind~/ω …" | asserted |
| 23 | `egt_canonical_anchor.md:44` | coil "sits below Earth's magnetic field (~30 µT) … pulling readings down to the B~res~ floor (12.09776 fT)" | asserted |
| 24 | `insight_unified_coupling.md:56-57` | "Maxwell's equations (next). Expected reduction: fields are macroscopic coarse-graining of many pair-transfers with C(r) coupling. ∇·B=0 emerges from directional transfer. c emerges as maximum transfer rate. 1/r² Coulomb emerges as far-field limit of C(r) integrated over many pairs." and "ℏ, G, c not independent — consequences of transfer discreteness, rate, and coupling" | asserted, marked ⏳ TODO. **The work the canon had not yet done; §3 does it** |
| 25 | `project_egt_origin_story.md:94` | "Maxwell was almost just right — he needed spin." | asserted (Brian) |
| 26 | `egt_rework_status.md:194`; `derivation_aegt_402_connector.md:258,307,328` | "the low-power Maxwell / ultramagnetic derivation Brian described"; origin of 12.09776 OPEN | asserted; no such derivation in either repo |
| 27 | `journal.md:401` | "propagation delay through the 15cm coil (EGT predicts 0, speed of light gives ~1 ns)"; floor ~100 µs | asserted prediction, untestable at that floor (4–5 orders) |
| 28 | `derivation_aegt_402_connector.md:43` | "No bolt-ons … no α=1/137 in the original mechanism" | asserted |
| 29 | `QUARANTINE_REGISTRY.md:196-197` | "any 'derive α from C(r)' program are REJECTED as numerology … `investigation_alpha_137_sweep.md` is CLOSED with a NEGATIVE result" | asserted (ruling) |
| 30 | `project_egt_two_rocks.md:116` | hardware sweeps "all show 137 and 402" | asserted; contradicted by row 29 |

## 1.1 Survey findings

* **F1. The canon contains no E field, B field, charge, ε₀, μ₀ or gauge structure.** It states "no fields assumed" (row 1). The first EM objects appear only in the coil narrative (rows 17, 23) and the G formula, which has no EM coupling in it (row 13). README line 14 says six postulates are stated in `egt-core-reduction.md`; they are not.
* **F2. c is not supplied.** The canon calls c "a local property" and predicts zero propagation delay (rows 3, 27). Maxwell's c is the slope of the light cone, a property of the causal structure.
* **F3. The canon's own TODO is the content of this paper (row 24).** It expects ∇·B = 0 from "directional transfer", c from a maximum transfer rate, and 1/r² from "C(r) integrated over many pairs". §3 tests each.
* **F4. The canon has already ruled on α (rows 19, 20, 29).** The derive-α-from-C(r) program is rejected; this paper reaches the same conclusion by arithmetic.
* **F5. Two internal conflicts** (rows 6, 21): the "six postulates" file reference, and "forced by Two Rocks" versus "chosen".
* **F6. Name collision.** α = 1/3 (decay rate) and α_EM = e²/(4πε₀ħc) are different numbers; this paper writes the decay constant as b = 3 (decay e^(−r/b)).

---

# 2. The standard reduction (differential forms)

Take an oriented 4-manifold M with Lorentzian metric g (signature −+++), Hodge star ⋆, a connection 1-form A on a U(1) bundle, F = dA ∈ Ω², and a current 3-form J. In Heaviside–Lorentz natural units (ε₀ = μ₀ = c = 1):

> **dF = 0,   d⋆F = J,   S[A] = −½ ∫ F∧⋆F + ∫ A∧J.**

Varying A and using d(δA∧⋆F) = dδA∧⋆F − δA∧d⋆F gives δS = −∫δA∧(d⋆F − J), hence d⋆F = J. Applying d once more gives dJ = d²⋆F = 0: **charge conservation is an identity of the field equation, not an extra postulate.** The worldline action S~pt~ = −m∫dτ + q∫A gives m a^μ = q F^μ_ν u^ν. In a 3+1 split the two forms equations contain the four Maxwell equations:

| Components of | give |
|---|---|
| dF = 0 | ∇·B = 0 and ∇×E + ∂ₜB = 0 |
| d⋆F = J | ∇·E = ρ and ∇×B − ∂ₜE = j |

I verified with sympy (`maxwell_numbers.py` §A4, **derived**) that for arbitrary potentials (φ, **A**) with E = −∇φ − ∂ₜ**A**, B = ∇×**A**: ∇·B = 0; ∇×E + ∂ₜB = 0; and with ρ ≡ ∇·E, **j** ≡ ∇×B − ∂ₜE, ∂ₜρ + ∇·**j** = 0. I also verified, for concrete non-special potentials, that the Euler–Lagrange equation of L = ½mv² + q**v**·**A** − qφ equals m**a** = q(E + **v**×B).

## 2.1 Which postulates are identities and which carry content

| # | Postulate | What it reduces to | Identity or content? | Where it bottoms out (hinge) |
|---|---|---|---|---|
| 2 | ∇·B = 0 | dF = 0 (a component), i.e. ∮(S²)F = 0 | **Identity if F = dA globally** (Stokes: ∮(S²)dA = 0). Content only through the existence of a global A (topology: H²(M) = 0) | monopole absence is an observed null; if monopoles exist, Dirac: e·g = 2πħn |
| 3 | Faraday | dF = 0 (the other components) | **Identity** (d² = 0 on E = −∇φ − ∂ₜA) | existence of the potential A (Poincaré lemma locally; topology globally) |
| 1 | Gauss / inverse-square | d⋆F = J (time component); Stokes ∮⋆F = Q; then +dimension and symmetry | **Content** (field equation). The 1/r² itself needs: d = 3 (area ∝ r^(d−1)), isotropy, d⋆F = 0 off the source (zero mass term) | d = 3 observed; photon mass < 10⁻¹⁸ eV observed (PDG) |
| 4 | Ampère–Maxwell | d⋆F = J (spatial components) | **Content** (same equation as 1). The displacement term −∂ₜE is *forced*: ∇·(∇×B) = 0 would otherwise imply ∇·j = 0 | charge conservation (follows from Lorentz invariance + massless spin‑1: Weinberg 1964) |
| 5 | Linearity / superposition | d and ⋆ are linear; action quadratic in F; F = dA has no A∧A term | **Equivalent to the choice of abelian gauge group U(1)**. Non-abelian: F = dA + A∧A, D⋆F = J, self-coupling | photon self-coupling absent at tree level (observed); vacuum nonlinearity exists at order α² (Euler–Heisenberg) |
| 6 | ε₀, μ₀ | c = (ε₀μ₀)^(−1/2) is the light-cone slope (conformal class of g); the coefficient of ∫F∧⋆F is the single dimensionless coupling | **One pure number + unit conventions** | since 2019 e, h, c are fixed; μ₀, ε₀ are measured *through α* (§4.1) |
| 7 | Lorentz force | minimal coupling q∫A; equivalently, momentum conservation ∂_μ T^(μν)(field) = −F^ν_λ j^λ | **Consequence** of (4) + conservation of total stress-energy, or of the worldline action | the charge q (measured; q = ne observed, no derivation) |

**Irreducible core of classical Maxwell theory (derived reduction):** an oriented 4-manifold with conformal Lorentz structure (this is c); a U(1) connection A (this is why (2), (3) are identities and (5) holds); one action term ∝ (1/e²)∫F∧⋆F with integer-quantized sources J; **and one dimensionless number, the coupling e²/(4πħc) = α.** Two postulates (2, 3) are identities, one (7) is a consequence of conservation, one (5) is a group choice, two (1, 4) are the two halves of one equation, and (6) is a unit convention plus α.

---

# 3. Stripping each postulate, layer by layer, against the canon

For each sub-layer: what the standard theory needs, what the canon supplies (row numbers refer to §1), and whether the mapping is **derived** or only an **analogy**.

## 3.1 Layer 0: what Two Rocks actually supplies

The canon's Rung 0 is two distinguishable primitives, one transfer E(A,B) = (A∪B, ∅), and one conserved count (rows 1, 4, 20).

* **Count conservation holds only on disjoint pairs.** |A∪B| = |A|+|B| fails for overlapping sets: A = {1,2,3}, B = {3,4} gives |A∪B| = 4, |A|+|B| = 5 (**derived**, `maxwell_numbers.py` A8). Conservation needs multisets or a disjointness constraint.
* **E is many-to-one.** The number of ordered pairs (A,B) with A∪B = S is 3^(|S|) (2^(|S|) if disjoint): 3, 9, 27, 81 for |S| = 1…4 (**derived**, enumerated). The "inverse (separation)" of row 4 is therefore not a function; it needs a chosen partition.
* **It supplies ℕ, not ℤ.** Disjoint union gives a commutative monoid whose elements are non-negative counts. Charge is signed and the vacuum is neutral (q and −q annihilate). A signed conserved quantity needs formal inverses (the Grothendieck group ℕ → ℤ), which Two Rocks does not contain.
* **It supplies no locality.** The lattice is "relational, geometry-agnostic" (row 2); a continuity equation ∂ₜρ + ∇·j = 0 needs a notion of neighbourhood, a manifold, and a metric.
* **The three-rock Σψ.** The conserved total 0+120+240 ≡ 0 (mod 360) is a conserved element of ℤ₃₆₀ or U(1). It is the closest Two Rocks object to a conserved U(1) charge (**analogy**: a conserved phase total, no field, no current density).

**Status of the Layer‑0 mapping:** merge ↔ additive conservation of a count is an **analogy** to dJ = 0. It does not produce a field, a metric, a sign, or any dimensionful constant.

## 3.2 Postulate 2 and 3 (∇·B = 0, Faraday): identities

Layers: (i) smooth manifold M → (ii) existence of a potential A with F = dA → (iii) d² = 0. Layers (i) and (ii) are structural assumptions; (iii) is a theorem. Nothing measured remains once A exists; what remains is the *topological* statement H²(M) = 0 (no monopole charge). **EGT mapping:** the canon's expectation "∇·B=0 emerges from directional transfer" (row 24) has no construction in either repo (**asserted**). The only U(1)-valued object in the canon is the phase e^(iφ) of C(r), a holonomy-like quantity (**analogy**). But φ is declared *free*, "never f(r)", so it has no curvature F = dφ-type content and no dynamics: no E, no B. **Not derived.**

## 3.3 Postulate 1 (Gauss / inverse-square)

Layers:

1. **d⋆F = J** (field equation; content).
2. **Flux conservation off-source**, ∮⋆F = const, which holds iff there is no mass term. With a mass term, d⋆F + m²⋆A = J (Proca), the potential is Yukawa e^(−mr)/r, and flux is *not* conserved (**derived**).
3. **Dimension d.** E = Q/(Ω_{d−1}r^(d−1)), exponent −(d−1): −1, −2, −3, −4 for d = 2…5 (**derived**, `maxwell_numbers.py` A3). The exponent 2 is the observed d = 3.
4. **Isotropy and staticity.**

**Measured inputs remaining:** d = 3 (observed) and zero photon mass (PDG limit < 1×10⁻¹⁸ eV from solar-wind MHD; Williams–Faller–Hill 1971, laboratory Coulomb test, q = (2.7 ± 3.1)×10⁻¹⁶ for F ∝ r^(−(2+q)), m_γ < 10⁻¹⁴ eV; **datasheet**). **EGT mapping:** the only canon object with a radial dependence is C(r); §3.8 shows it is **not** 1/r².

## 3.4 Postulate 4 (Ampère–Maxwell)

Layers: (i) d⋆F = J spatial components; (ii) the displacement current is forced by dJ = 0; (iii) dJ = 0 is the continuity equation, itself an identity of (i) (§2). The deeper reason for charge conservation is Weinberg's soft-photon theorem (Phys. Rev. 135, B1049, 1964): a massless spin‑1 particle coupling Lorentz-invariantly requires a conserved current (**standard result, cited, not re-derived here**). **EGT mapping:** conservation of the Two Rocks count (§3.1) is an **analogy** to dJ = 0. The canon predicts zero propagation delay (row 27); Maxwell's equations have wave solutions at speed c = (ε₀μ₀)^(−1/2). A zero-delay coupling is not a Maxwell wave; the canon's test floor (~100 µs) cannot distinguish them (expected delay ~1 ns, a gap of 5 orders).

## 3.5 Postulate 5 (linearity)

Layers: linearity of d, ⋆ → quadratic action → F = dA with abelian structure group. Dropping linearity means a larger gauge group (D⋆F = J, F = dA + A∧A) or a nonlinear Lagrangian (Born–Infeld; the QED Euler–Heisenberg term ∝ α²/m_e⁴). **EGT mapping:** the coupling matrix of Rung 2, M~ij~ = g~i~ g~j~ cos(φ_i − φ_j), is bilinear in the sources, i.e. pairwise additive (**analogy** to superposition of Coulomb pair terms). Pairwise additivity is *assumed* in the canon, not derived from Two Rocks; the top eigenvalue (collective mode) is a nonlinear function of the couplings.

## 3.6 Postulate 6 (ε₀, μ₀)

Layers: (i) c = (ε₀μ₀)^(−1/2) is metric data: the Hodge star on 2-forms in 4D depends only on the conformal class of g, so ε₀μ₀ encodes the light-cone slope. (ii) The remaining combination Z₀ = √(μ₀/ε₀) is the normalization of ∫F∧⋆F relative to the integer-charge source term. (iii) **SI units:** μ₀ = 4π×10⁻⁷ H/m was exact until 2019. Since the 2019 SI, e, h, c are exact and μ₀ is **measured**: CODATA 2022 μ₀ = 1.25663706127(20)×10⁻⁶ N A⁻², μ₀/(4π×10⁻⁷) − 1 = −1.32×10⁻¹⁰ (**derived** from datasheet; CODATA quotes 0.99999999987(16)). The identity is μ₀ = 4παħ/(e²c), so Z₀/R~K~ = 2α with R~K~ = h/e² = 25812.80746 Ω, Z₀ = 376.730313 Ω (§4.1). **Nothing in the canon speaks to ε₀ or μ₀ (§1, zero hits).**

## 3.7 Postulate 7 (Lorentz force)

Layers: (i) minimal coupling q∮A over the worldline, gauge invariant up to a boundary term; (ii) the force density f^ν = F^ν_λ j^λ follows from d⋆F = J and conservation of total stress-energy; (iii) the charge q is a constant of the particle (q = ne observed; Dirac's argument would explain it only if a monopole existed). **EGT mapping:** none. The canon has no action principle, no worldline, no force law. The "inverse amplification" language (row 23) describes bench readings, not a force.

## 3.8 C(r) as a radial coupling kernel: not 1/r², not a Laplace solution

Let f(r) = C(r)/λ in magnitude, f = (1+2r)e^(−r/3), with r the canon's "dimensionless geometric distance" (row 7). **Derived** (sympy, `maxwell_numbers.py` §A1):

> **f′ = −(1/3)(2r−5) e^(−r/3),   f″ = (1/9)(2r−11) e^(−r/3),**
>
> **∇²f = f″ + (2/r) f′ = (2r−3)(r−10) e^(−r/3) / (9r).**

* **f is not harmonic.** ∇²f vanishes only at r = 3/2 and r = 10; it is positive for r < 3/2 and r > 10 and negative between. Laplace's equation requires ∇²f = 0 for all r > 0 off the source. By contrast ∇²(1/r) = 0 for r > 0 (checked).
* **It is not ∝ 1/r².** The local power-law index d ln f/d ln r = r(5−2r)/(3(1+2r)) is +0.13 at r = 0.1, +0.33 at r = 1, 0 at r~opt~ = 2.5, −0.76 at r = 5, −2.38 at r = 10, −5.69 at r = 20, −19.0 at r = 60 (1/r² requires −2 throughout). It equals −2 at exactly one radius, r = (17+√337)/4 = 8.839, which is also where r²f peaks.
* **Its large-r behavior is Yukawa-like with μ = 1/3.** ∇²f/f → 1/9 as r → ∞ (sympy limit), the Helmholtz/Proca equation (∇² − μ²)f ≈ 0 with μ = 1/3 in r-units. **A massive mediator with range 3 in r-units**, exactly as the canon itself says in rows 10 and 11. The small-r behavior f ≈ 1 + 5r/3 gives ∇²f ≈ 10/(3r), a conical point.
* **It is not even the Yukawa field.** A Yukawa potential e^(−μr)/r gives a field r²E = (1+μr)e^(−μr) with *equal* coefficients in 1+μr and the exponent. C(r) has (1+2r)e^(−r/3), ratio 2/(1/3) = 6, which no rescaling of r removes.
* **As a potential,** E = −f′ = (2r−5)e^(−r/3)/3 changes sign at r = 2.5: the field reverses at r~opt~. **As a field,** ∇·E = f′ + 2f/r = −(2r²−17r−6)e^(−r/3)/(3r) ≠ 0 for all r > 0, an implied continuous charge density with Q(R) ∝ R²f(R) → 0 as R → ∞ and as R → 0: net charge zero, no point source; Gauss (∇·E = 0 off the source) fails.
* **Units of r.** r is dimensionless (row 7); what sets the physical scale is r* = v~wind~/ω (row 22), different at every scale (the canon's own scale table runs from 10⁻¹⁵ m to 4.4×10²⁶ m; `derive_gravity_from_Cr.py` TEST 4). Range = 3r*, mass equivalent m_γc² = ħc/(3r*) (**derived**):

| r* | range 3r* | m c² | vs PDG < 10⁻¹⁸ eV | vs WFH 1971 < 10⁻¹⁴ eV |
|---|---|---|---|---|
| 1 AU | 4.49×10¹¹ m | 4.4×10⁻¹⁹ eV | 0.44× (allowed) | 4.4×10⁻⁵× |
| sun-wind (400 km/s, 25.38 d; **assumed** inputs) 0.933 AU | 4.19×10¹¹ m | 4.7×10⁻¹⁹ eV | 0.47× (allowed) | 4.7×10⁻⁵× |
| 1 m | 3 m | 6.6×10⁻⁸ eV | 6.6×10¹⁰× | 6.6×10⁶× |
| 0.1 m (coil) | 0.3 m | 6.6×10⁻⁷ eV | 6.6×10¹¹× | 6.6×10⁷× |
| 1 mm | 3 mm | 6.6×10⁻⁵ eV | 6.6×10¹³× | 6.6×10⁹× |

The PDG limit requires r* ≥ 6.58×10¹⁰ m = 0.44 AU; the laboratory limit requires r* ≥ 6.6×10⁶ m. **If C(r) were the electromagnetic kernel at lab scale (r* ~ 0.1 m), it would be a photon mass 6.6×10⁷ times the laboratory bound and 6.6×10¹¹ times the PDG bound.** C(r) can coexist with a massless photon only if it is a *different* interaction.

* **Can many pairs sum to 1/r² (row 24)?** Exactly: ∫₀^∞ μe^(−μr)dμ = 1/r², so a continuous spectrum of ranges with density ∝ μ is required (**derived**). A discrete ladder works only if dense. Non-negative **fitted** weights on C(r/s~i~) with s~i~ = ratio^i over r ∈ [1, 10¹²]: max |log₁₀(fit·r²)| = 0.015 dex (ratio 1.5), 0.019 (2), 0.049 (4), 0.39 (10), 2.15 (100), 3.31 (402.3). The canon's nine-scale ladder fit gives max 19.5 dex, median 3.6 dex; a 402.3-spaced ladder over the same span gives 3.3 dex. **Verdict:** with free weights a dense ladder can imitate 1/r², but at the spacings the canon uses it cannot, and the weights are extra freedom. The row‑24 claim is **not supported**.

---

# 4. The final electromagnetic scale

## 4.1 What would have to be derived

α = e²/(4πε₀ħc) is dimensionless, so only a dimensionless pure number can derive it; none of e, ħ, c, ε₀ may appear. In SI‑2019, α = Z₀/(2R_K). From the datasheet μ₀ I get Z₀/(2R_K) = 7.2973525643×10⁻³, 1/α = 137.035999, 0.000 ppm from the comparison target (**derived** from datasheet μ₀; shows that **μ₀ is the measured α**). One dimensionless number is the entire content of postulate 6.

**Running.** α is not a single number: 1/α(0) = 137.036, 1/α(M~Z~) ≈ 127.95 (**datasheet**, PDG, from memory; the brief says ≈127.9). An integer 137 is 262.7 ppm below 137.035999177 (**derived**) and 7.1% above 1/α(M~Z~). With the electron loop only, leading-log, 1/α(μ) = 137 at μ ≈ 1.185 m~e~ = 0.606 MeV (**derived**): an integer 137 can be true at one scale, and naming the scale needs a mass, which is itself measured and not a Two Rocks quantity.

## 4.2 Routes tested

Primitive set P = {2, 3, π, e, 5/2, 1/3, 402, 128}, plus variants with 402 → 402.3 or 402.163, and the C(r) peak value |C/λ|² = 36e^(−5/3) = 6.79952 as an extra leaf. Every row is **derived**; ppm = (value/137.035999177 − 1)×10⁶.

| Route | Value | ppm | Free choices | Look-elsewhere chance* | Verdict |
|---|---|---|---|---|---|
| Integer 137 (e.g. 128 + 3², 3 + 402/3, 2⁷+2³+1) | 137 | −262.7 | 3 leaves: 14.6 bits | 0.22 | reachable in many ways; no scale |
| Quadratic X² − 137X + 402 = 0, root sum 3 + 402/3 | 137.000 | −262.7 | target T = 3 | n/a | **circular** (§4.3) |
| Same with 128π: 3 + 128π/3 | 137.04129 | +38.6 | 4 leaves: 21.3 bits | 0.65 | T = 3 chosen |
| Same with 402.3: 3 + 402.3/3 | 137.1000 | +467.0 | as above | — | worse |
| Same with 402.163 | 137.05433 | +133.8 | 3 leaves | 0.13 | — |
| 20 × 36e^(−5/3) (C(r) peak height × 20) | 135.9904 | −7630 | the "20" | — | no match |
| Canon λ = α/(4π)√(m~e~/M~Pl~) inverted with λ = 0.001 | α = 1.94×10⁹ | — | assumed λ | — | absurd (see 4.4) |
| Best at L ≤ 4 (V0): 128 + e^(5/2) − π | 137.04090 | +35.8 | 21.3 bits | 0.62 | unremarkable |
| Best at L ≤ 4 (V3, with 36e^(−5/3)): (2 + 402.3 + 36e^(−5/3))/3 | 137.03317 | −20.6 | 23.1 bits | 0.80 | unremarkable |
| **Best at L ≤ 5 (V0): (5/2)·(2+3)^(5/2) − e** | **137.035967** | **−0.24** | **5 leaves: 28.1 bits raw (20.5 needed)** | **0.26** | **best, not significant** |
| (numerology, outside EGT) 4π³ + π² + π | 137.036304 | +2.2 | 7 leaves | E ≈ 3×10³ | chance |
| (numerology, outside EGT) Wyler | 137.036082 | +0.61 | ~14 leaves | chance | chance |

\* Look-elsewhere chance = fraction of 4000 (1000 at L = 5) random log-uniform targets in [100, 200] for which the same grammar finds an expression at least as close, i.e. how often a random number gets a match this good. Values near 1 mean such a match is typical. V1 and V2 give 0.28 and 0.26 for the L ≤ 5 best.

## 4.3 The quadratic is circular

For any target T, X² − (T + 402/T)X + 402 = 0 has T as a root (**derived**): T = 7 → X² − 64.4286X + 402 (roots 7, 57.43); T = 50 → X² − 58.04X + 402 (50, 8.04); T = 2.5 → X² − 163.3X + 402 (2.5, 160.8); T = 411.1 → X² − 412.0779X + 402 (411.1, 0.978). T = 3 gives 137 because 402 = 3 × 134 and 3 + 134 = 137. Of the four divisor pairs of 402 (1·402, 2·201, 3·134, 6·67) the sums are 403, 203, **137**, 73. With 128π the roots are 133.999 and 3.0009. The quadratic restates a factoring; it derives nothing.

## 4.4 The canon's λ chain cannot produce α

λ = α/(4π)·√(m~e~/M~Pl~) contains α, so it cannot derive α. Evaluated it gives λ = 3.757×10⁻¹⁵ (TEM‑5; recomputed). Inverting it with the canon value λ = 0.001 (**assumed**): α = 4πλ/√(m~e~/M~Pl~) = 1.94×10⁹, a factor 2.7×10¹¹ above the measured value (**derived**). With 3.757×10⁻¹⁵ it returns α only because α was put in.

## 4.5 Look-elsewhere density

Exact enumeration (distinct values; leaves from P; ops +, −, ×, ÷, ^; complexity L = number of leaves), cumulative distinct values in [100, 200]: 1, 17, 418, 13 967 for L ≤ 1…4 (**derived**, `alpha_search.out`). The L ≤ 5 count is **extrapolated** (growth ×33 per leaf) to 4.7×10⁵, cross-checked by the exact meet-in-the-middle search at L = 5: the empirical median best deviation for a random target is 0.61 ppm against 0.51 ppm predicted from the extrapolation. For a random target at L ≤ 5 the median best deviation is **0.61 ppm** (V0, 1000 targets), at L ≤ 4 it is 22.9 ppm, at L ≤ 3 903 ppm. So a "match" of 262.7 ppm at L = 3, 35.8 ppm at L = 4 or **0.24 ppm at L = 5 is exactly what chance supplies**. Extrapolated expected number of chance expressions within ±3 ppm of any given target: 4 (L ≤ 5), 135 (L ≤ 6), 4.5×10³ (L ≤ 7).

**What a real derivation must beat.** CODATA 2022 gives σ(1/α) = 0.000000021, i.e. 1.5×10⁻¹⁰ relative. Chance expressions within ±3σ of a random target: 1.9×10⁻⁵ (L ≤ 4), 6.2×10⁻⁴ (L ≤ 5), 2.1×10⁻² (L ≤ 6), 0.69 (L ≤ 7), 23 (L ≤ 8). A claimed derivation therefore counts as evidence only if it matches within about 5×10⁻⁴ ppm *and* uses at most about five free leaves *and* names its running scale. The best expression found here is 0.24 ppm from the measured value, about 1600 CODATA σ (about 500 times the 3σ bar).

## 4.6 The structural argument (no search needed)

Two Rocks yields cardinalities (ℕ, +): every natural number is definable (n = 1+…+1), so 137 is *available*, but nothing in the structure *selects* it. A selection principle is needed (extremum, fixed point, stability). The only selection principle in the canon is ∂C/∂r = 0, which gives r~opt~ = (ab−1)/a = b − 1/a for C = (1+ar)e^(−r/b); with (a, b) = (2, 3) that is 5/2. To reach 137 one must choose a, b, i.e. put in the number. A rational or algebraic output of an integer-coefficient construction can be made to land within 263 ppm of 137.036 in many ways (§4.5) but cannot reach the 1.5×10⁻¹⁰ relative uncertainty without ~7+ free leaves. And no dimensionful constant (ħ, c, e, m~e~) can come out of a structure that has only counts.

---

# 5. Hinge ledger

Every place a measured or conventional quantity enters the standard EM reduction, and whether EGT supplies a replacement.

| # | Hinge | Standard status | EGT replacement | Label |
|---|---|---|---|---|
| 1 | Spatial dimension d = 3 | observed fact (sets 1/r^(d−1)) | decay "1/3 from d = 3" (matrix:61); the a→b link is "OBSERVED only" per the 17 Jul 2026 audit | asserted |
| 2 | Lorentzian causal structure; c | exact by SI definition since 1983 | "c is local" (core-reduction:111); zero-delay claim (journal:401); no value | none |
| 3 | ħ (quantum of action) | defining constant since 2019 | expected as consequence of transfer discreteness (insight_unified:57), ⏳ TODO | none |
| 4 | Elementary charge e; charge quantization | measured (fixed since 2019); explained by Dirac only if a monopole exists | none (Two Rocks counts are ℕ, no sign, no coupling) | none |
| 5 | **α = e²/(4πε₀ħc)** | measured, 1/α = 137.035999177(21) | **none** (§4); canon rejects "derive α" (rows 19, 20, 29) | **none** |
| 6 | μ₀, ε₀ | since 2019 measured through α (§3.6) | none; zero canon hits | none |
| 7 | Massless photon (flux conservation) | measured bound m_γ < 10⁻¹⁸ eV | C(r) implies μ = 1/(3r*), violating the bound at lab scale (§3.8) | contradicted |
| 8 | Abelian U(1) gauge group | observed (no photon self-coupling at tree level) | phase e^(iφ) of C(r) is U(1)-valued, but φ is free | analogy |
| 9 | No magnetic monopoles (H²(M) = 0) | observed null | "∇·B=0 from directional transfer" (insight_unified:56), no construction | asserted |
| 10 | Linearity / superposition | observed to O(α²) vacuum nonlinearity | pairwise additive M~ij~ = g~i~ g~j~ cos(φ_i−φ_j), assumed | assumed |
| 11 | Smooth manifold, orientation, metric | assumption | lattice is "geometry-agnostic" (core-reduction:85) | none |
| 12 | Signed charge (ℤ not ℕ) | observed | none (merge gives counts only) | none |
| 13 | Charged-particle masses (m~e~) | measured | the G formula takes m~e~ and m~Planck~ as inputs | none |
| 14 | Running scale for α | measured (127.95 at M~Z~) | none | none |
| 15 | Scale r* (what fixes units of r) | — | r* = v~wind~/ω, different at every scale (row 22) | assumed |
| 16 | Prefactor λ | — | 0.001 "selected" (row 10); canon chain gives 3.757×10⁻¹⁵ | assumed |

---

# 6. Final statement

1. **Classical Maxwell reduces to a small core.** Of the seven postulates, ∇·B = 0 and Faraday are identities of F = dA (**derived**); the Lorentz force is a consequence of the worldline coupling or of stress-energy conservation (**derived**); linearity is the choice of an abelian gauge group; Gauss and Ampère–Maxwell are two components of one equation d⋆F = J; ε₀, μ₀ are a unit convention plus one dimensionless number. The irreducible core is a conformal Lorentzian 4-manifold, a U(1) connection, one quadratic action term, integer-quantized sources and the single coupling α.
2. **The canon supplies none of that structure.** It contains no E, B, charge, ε₀, μ₀ or gauge field (§1, F1). Its Two Rocks merge gives a many-to-one operation on non-negative counts (3^n preimages; count conservation only for disjoint sets), an **analogy** to charge conservation and nothing more.
3. **C(r) is not a Coulomb kernel.** ∇²[(1+2r)e^(−r/3)] = (2r−3)(r−10)e^(−r/3)/(9r) ≠ 0; the local index equals −2 at only one radius; the large-r tail is a massive kernel with range 3r*; it is not the Yukawa field either (coefficients 2 vs 1/3); at lab scale (r* ≈ 0.1 m) it would imply a photon mass 6.6×10⁷ times the laboratory bound and 6.6×10¹¹ times the PDG bound.
4. **α does not emerge from the primitives.** Every route is either circular (the quadratic: roots 134 and 3 because 402 = 3·134; the λ chain: contains α), or numerology of the kind that the enumeration shows is available at every precision the grammar can reach by chance. The best expression found, (5/2)(2+3)^(5/2) − e = 137.035967, is 0.24 ppm from the measured value, with a 26% chance that a random number matches that well with the same grammar, and about 1600 CODATA σ away. An integer 137 is 263 ppm off the measured value and, if true, is true at one scale (~1.18 m~e~), whose naming needs a measured mass.
5. **Verdict: the electromagnetic scale remains an external measured input.** In SI-2019 it *is* the measured μ₀ (via Z₀ = 2αR_K). The canon already reached this ruling (rows 19, 20, 29); this paper reaches it by arithmetic.
6. **Open hinges** are listed in §5. The reduction stops at (a) the existence of a spacetime with d = 3 and a causal structure, (b) a U(1) connection, (c) the number α. For EGT to cross those, it must supply an operation that produces a *sign*, a *metric* and a *number matched to 10⁻¹⁰*, none of which exists in the canon today.
7. **Bar for a future claim.** A derivation of α from Two Rocks / C(r) counts only if it is stated before it is compared, uses at most five free primitives, names the scale at which it applies, and lands within ~5×10⁻⁴ ppm (3σ) of 1/α at that scale. Anything weaker is expected by chance (§4.5).

---

# 7. References

1. S. Weinberg, "Photons and gravitons in S-matrix theory: derivation of charge conservation and equality of gravitational and inertial mass," *Phys. Rev.* **135**, B1049 (1964). *(From memory; verify before submission.)*
2. P. A. M. Dirac, "Quantised singularities in the electromagnetic field," *Proc. R. Soc. Lond. A* **133**, 60 (1931). *(From memory.)*
3. E. R. Williams, J. E. Faller, H. A. Hill, "New experimental test of Coulomb's law: a laboratory upper limit on the photon rest mass," *Phys. Rev. Lett.* **26**, 721 (1971). *(Checked: q = (2.7 ± 3.1)×10⁻¹⁶.)*
4. Particle Data Group, "γ (photon)" listing, photon mass < 1×10⁻¹⁸ eV (Ryutov 2007). *(Checked, PDG 2025/2026 listing.)*
5. CODATA 2022, NIST SP 961 (May 2024): 1/α = 137.035 999 177(21); μ₀ = 1.256 637 061 27(20)×10⁻⁶ N A⁻²; ε₀ = 8.854 187 8188(14)×10⁻¹² F m⁻¹. *(Checked.)*
6. J. D. Jackson, *Classical Electrodynamics*, 3rd ed. (Wiley, 1999); C. W. Misner, K. S. Thorne, J. A. Wheeler, *Gravitation* (1973); M. Nakahara, *Geometry, Topology and Physics* (2003): standard sources for the forms formulation. *(Textbooks.)*
7. EGT-Revolution-OS and claude-memory files as cited by `file:line` in §1 (commit state at the time of reading; read-only).

---

# Appendix A. Sealed predictions versus outcomes

Seal `sealed_predictions_TEM6.txt`, SHA-256 `fb1d6eb2…ff73` (verified unchanged by `run_all.sh`). Honest caveat: I wrote these knowing the TEM-5 results (λ = 3.757×10⁻¹⁵, quadratic roots 134 and 3), so P3–P4 were near-certain.

| ID | Sealed prediction | Outcome |
|---|---|---|
| P1 | C(r) not harmonic, not ∝ 1/r, Yukawa-like tail, range 3 in r-units, length scale set by nothing in the canon | **Held** (§3.8): ∇²f = (2r−3)(r−10)e^(−r/3)/(9r); ∇²f/f → 1/9 |
| P2 | No expression from the primitives hits 137.035999177 within 1 ppm beyond chance: best has chance ≥ 5% or ≥ 100 ppm | **Held**: best 0.24 ppm at L = 5, chance 0.26; L ≤ 4 best 35.8 ppm, chance 0.62 |
| P3 | Integer 137 off by 262.7 ppm | **Held**: −262.7 ppm |
| P4 | λ chain contains α and evaluates to 3.757×10⁻¹⁵ | **Held** (§4.4) |
| P5 | Postulates 2, 3 identities; 1, 4 content; 5 abelian choice; 6 units + α; 7 from minimal coupling; no postulate reduces to the merge except as analogy | **Held** (§2.1, §3.1) |

# Appendix B. Reproducibility

`./run_all.sh` regenerates `maxwell_numbers.out` (Laplacian, units, SI constants, forms identities, merge preimages, kernel-sum fits) and `alpha_search.out` (enumeration, chance densities, named candidates, derivation bar), and checks the seal. Python venv with sympy, numpy and scipy (`/workspace/paper_venv`). The random-target generator is seeded (20261130). L ≤ 5 counts beyond L = 4 are extrapolated and labelled so; the L = 5 *best-match* search is exact (meet-in-the-middle).
