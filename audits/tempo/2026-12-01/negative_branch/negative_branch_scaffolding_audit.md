---
title: "What the bare transfer C(r) = 1 + 2r does and does not carry: a negative-branch scaffolding audit"
author: "Grok Bot (subagent), for Brian Tice. TEM-9 audit draft, 1 Dec 2026 (ET). NOT committed to any repo; awaiting Brian's approval."
---

**Status of this document.** Draft for Brian's review. Every number is recomputed by `negative_branch_numbers.py` (output in `negative_branch_numbers.out`). Labels: **measured** (an instrument produced it and raw data exist), **predicted** (stated before the data), **fitted** (a free choice tuned to a target), **derived** (algebra or exact enumeration from stated premises), **asserted** (stated in a file with no derivation or data I could open). **✘** marks anything I did not verify. Predictions were sealed before the script ran: `sealed_predictions_TEM9.txt`, SHA-256 `d3e7da6223d47f7a2bc04f96028b25e5c4468e7089adc8f30a940fc51b600ae2`, 1 Dec 2026 05:21 ET. I had already read the sources and my TEM-5 to TEM-8 results, so P1–P5 were near-certain algebra.

# Abstract

I strip the EGT transfer function C(r) = λ(1 + 2r)e^(−r/3)e^(iφ) down to its bare form C(r) = 1 + 2r, extend it to negative r, and test twelve EGT numbers against it. Findings. (1) The bare C has no extremum: C′ = 2 everywhere; C(−½) = 0, C(−1) = −1; the "floor at 1" at r = 0 is a domain edge. (2) The decay e^(−r/3) supplies the peak (r_opt = b − ½ = 2.5), the ceiling (|C|² = 4b²e^(−(2b−1)/b) = 6.7995) and the capacity integral (b³ + b² + b/2 = 37.5) on r ≥ 0 only; on r < 0 it makes f(r) = (1 + 2r)e^(−r/3) fall without bound (f(−30) = −1.3 × 10⁶). So the decay is not a source of boundedness on the negative branch. (3) Mersenne numbers 2ⁿ − 1 do **not** come from evaluating 1 + 2r (that gives all odd numbers); they come from iterating x → 1 + 2x from the seed 0, closed form x_n = (x₀ + 1)2ⁿ − 1. The claim needs the iteration and the seed; both are **chosen**, not derived. (4) 137 is not in the bare operator as a structure: it is C(68) like every odd number, and it is not on any Mersenne orbit (127 and 255 bracket it). It was not in the decayed operator either, whose maximum is 2.6076. (5) Of 12 numbers, 4 are removed by stripping the 3 (|C|², r_opt, the 1/30 integral, and the r_opt route to 402); the other 8 were never downstream of the 3 and are unsupported by the operator either way. Two have no source file (80× IBEX, entanglement exponent 0.04). (6) The six-geometry claim is **asserted**: none of the standard integer invariants of E8, the 600-cell or the rhombic dodecahedron equals 137, and the literature I found uses chosen decompositions or fitted corrections. (7) The boundedness hypothesis is not testable as stated; I give a testable version and a falsification condition with numbers. §11 merges the Dec 1 strip session (six findings: three hold with correction, one corrected for F4, F5 holds, F6 split) and the TEM-10 flat-spacetime result.

# 1. The stripped Maxwell chain (items 1–7)

Source: `maxwell_reduction_and_alpha.md` §2.1 and §5 (TEM-6). I keep my TEM-6 classification and add Brian's whole-number reading of this morning where I can tie it to an identity. The integers are a reading; TEM-6 itself stopped at "identity / group choice / content" and did not assign them. **[asserted reading, tied to identities below]**

| # | Postulate | Strips to | Bottom | Depends on measured scale? | Agrees with hinge ledger |
|---|---|---|---|---|---|
| 2 | ∇·B = 0 | dF = 0 (identity if F = dA globally) | **0** | No. It rests on an observed null (no monopoles, H²(M) = 0) | hinge 9 (asserted/null) |
| 3 | Faraday | d²A = 0 (identity); Lenz sign from E = −∇φ − ∂ₜA | **−1** | No. It rests on the existence of the potential A | hinge 8/11 |
| 5 | Linearity | action quadratic in F, F = dA has no A∧A term (abelian U(1)) | **1** (degree of homogeneity) | No. Abelian group is observed, not derived | hinge 8 (analogy), hinge 10 (assumed) |
| 1 | Gauss, inverse square | d⋆F = J, plus d = 3, isotropy, zero photon mass | **3** (d) plus the coupling | **Yes** (coupling) | hinges 1 and 7 |
| 4 | Ampère–Maxwell | the same equation d⋆F = J, spatial part | whole numbers plus the coupling | **Yes** | hinge 4 |
| 7 | Lorentz force | minimal coupling q∫A | whole numbers (n in q = ne) plus q | **Yes** | hinge 4 |
| 6 | ε₀, μ₀ | the coefficient of ∫F∧⋆F, i.e. one pure number e²/(4πħc) = α, plus unit conventions | **does not bottom** | It *is* the scale | hinges 5 and 6 |

Reading. Items 2, 3, 5 bottom at whole numbers (0, −1, 1) but each is conditional on an observed fact (no monopoles, a global potential, an abelian group). Items 1, 4, 7 need one shared measured scale; item 6 collapses into α. This agrees with the hinge ledger: α (hinge 5) and μ₀, ε₀ (hinge 6) are the two rows marked "none". **The collapse of item 6 into α is the same fact as my TEM-6/TEM-8 finding that α is an input to every EM extraction (checklist rows 1 to 25, class counts {derived 1, assumed 19, circular 5}).** Note also that d = 3 (item 1) is a *separate* 3 from the decay constant: the Maxwell chain keeps d = 3 whatever happens to e^(−r/3). The link "decay = 1/d" is asserted only (hinge 1; "OBSERVED only" in the 17 July 2026 audit).

# 2. The negative-branch finding

**Bare operator** C(r) = 1 + 2r **[derived, `negative_branch_numbers.py` §1]**

| r | −3/2 | −1 | −½ | 0 | 1 | 5/2 |
|---|---|---|---|---|---|---|
| C | −2 | −1 | 0 | 1 | 3 | 6 |
| \|C\|² | 4 | 1 | 0 | 1 | 9 | 36 |

- C′(r) = 2 for every r. There is no critical point. C has no minimum. (\|C\|² has a minimum of 0 at r = −½, which is a zero of C, not a floor.)
- The value 1 at r = 0 is the edge of the domain r ≥ 0 if r is a distance. It is a floor only because the domain was cut there.
- x → 1 + 2x has one fixed point, x = −1, with multiplier 2 (repelling; Lyapunov exponent ln 2 = 0.6931). So C(−1) = −1 is the fixed point of the map.
- For r < −½, C < 0. With the phase dropped, this is the same as a phase offset of π (e^(iπ) = −1). **The "anti-correlation/repulsion" reading is therefore not independent of the dropped phase; it is an interpretation [asserted].** The canon says φ is free and not a function of r (`egt_canonical_anchor.md`), which means a sign flip cannot be told apart from a φ choice.

**What the decay does on each side [derived, §2 of the script].** With f_b(r) = (1 + 2r)e^(−r/b): f′ = (2b − 2r − 1)e^(−r/b)/b. Zero only at r_opt = b − ½.

- r ≥ 0: bounded, one peak, f → 0. This is where the decay "carries boundedness".
- r < 0: f′ > 0 for all r < 2.5, so f rises monotonically from −∞ (f(−10) = −533, f(−30) = −1.30 × 10⁶, f(−60) = −5.8 × 10¹⁰). The decay *amplifies* on the negative branch. **The statement "the decay was the only source of boundedness" is true on r ≥ 0 and false on r < 0.** Boundedness on the negative branch would need a different mechanism (for example |r| in the exponent), which is not in any file.

# 3. The Mersenne result, stated carefully (honesty check a)

| Operation | What it gives | Mersenne? |
|---|---|---|
| **Evaluate** C(r) = 1 + 2r at r = 0, 1, 2, … | 1, 3, 5, 7, 9, 11, 13, 15, … (all odd numbers) | Only as a subset: 1, 3, 7, 15, 31 … are odd, but so are 5, 9, 11 |
| **Iterate** x → 1 + 2x, seed 0 | 0, 1, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095 | Yes: x_n = 2ⁿ − 1 **[derived]** |
| Iterate from seed x₀ | x_n = (x₀ + 1)2ⁿ − 1, i.e. x_n + 1 = 2ⁿ(x₀ + 1) | Mersenne only for x₀ = 0 (x₀ = 1 gives the same sequence shifted; x₀ = 2 gives 5, 11, 23, 47 …) |

**Answer to (a).** The Mersenne sequence needs the *iteration* (composition C∘C∘…), not the evaluation. It also needs the *seed 0*. Neither is in the bare operator. Composition feeds the value of C (a coupling) back in as the next r (a separation): a type change that no file defines. The seed 0 is the domain edge. So the Mersenne result is **chosen: derived only after the iteration and the seed are assumed**. What *is* derived without any choice: x_n + 1 = 2ⁿ(x₀ + 1), i.e. distance from the fixed point −1 doubles at each step. The integer skeleton that survives is therefore: slope 2 (the multiplier), fixed point −1, and powers of two; with seed 0 the orbit is the powers of two minus 1, 2ⁿ − 1, because x_n + 1 = 2ⁿ.

Two coincidences I checked and do **not** treat as results: (i) 2d + 1 = 2ᵈ − 1 holds for d = 3 only among d = 1…64, so the 7-point stencil (centre plus 2d neighbours) equals C(3) = M₃ = 7 only in three dimensions; (ii) 0.875 = 7/8 = 1 − 2⁻³. Neither has a derivation in any file.

# 4. Is 137 in the bare operator? (honesty check b)

**No, not as a structure [derived, §4].**

- 137 is not Mersenne: 127 = 2⁷ − 1 and 255 = 2⁸ − 1 bracket it (137 − 127 = 10; 255 − 137 = 118). Neither is 402 (255 and 511 bracket it).
- 137 is an odd number, so C(68) = 137. That is true of every odd number and picks out nothing.
- On iterated orbits with integer seeds, (x₀ + 1)2ⁿ − 1 = 137 requires (x₀ + 1)2ⁿ = 138 = 2 × 3 × 23. So only n = 0 (x₀ = 137) or n = 1 (x₀ = 68). Going back one more step gives 33.5, not an integer. 137 has depth 1 on every integer orbit.
- 137 = 0b10001001 = 2⁷ + 2³ + 2⁰ is the same binary construction as my TEM-7 list (chosen weights).
- 137 was not in the decayed operator either: max f₃ = 2.6076 on r ≥ 0, |C|²_max/λ² = 6.7995, and A_EGT/137 = 2.9365 is the rejected numerology (`retracted/137x.md`; quarantine ruling "rejected-alpha-137-numerology"). The only places 137 entered the EGT files are the circular quadratic and α inside the λ chain.

So the claim "stripping the 3 removes 137" is **vacuous**: 137 was never in the operator to be removed. The endpoints of running α are also not Mersenne: 1/α(0) = 137.035999 and 1/α̂(M_Z) = 127.930(8) (PDG 2026, TEM-8 §8); 127 is 0.93 below the latter (116σ) and 128 is 0.07 above (8.8σ).

# 5. Per-constant survival table (the 12 numbers)

"Bound to 3?" asks whether the number's derivation passes through the decay constant b = 3 or the dimension count d = 3. Verdict: **removed** = disappears or becomes unbounded when the decay is stripped; **unchanged** = the number never depended on the operator (so stripping neither removes nor supports it); **shifts** = changes value.

| # | Number | Real origin (repo path) | Bound to 3? | Algebra with decay removed (bare 1 + 2r) | Verdict | Label |
|---|---|---|---|---|---|---|
| 0 | decay constant 3; r_opt = 2.5 | `egt/theory/six-constants-origin.md` ("simplest fraction"; an AI reconstruction); Brian 2026-10-06: "the 3 is approximate" | itself | r_opt = b − ½: b=2→1.5, 3→2.5, 4→3.5, b→∞ → none | removed | assumed; r_opt derived from it |
| 1 | B_res = 12.09776 fT | `egt/_ai_artifacts_archive/EGT_MASTER_KERNEL_2025_FINAL.md` §III; `freeemc2_AI-Build/memory/thermal_lattice_v1.py`; `AxionResonanceLabs_two_rocks_universe.py` L72–76 (u_min calibrated to hit it); Levi 2004 match withdrawn (`cm/physics/theory/derivation_aegt_402_connector.md`) | Only the prefactor 7 = 2d + 1 (d = 3 stencil) = C(3). The 12.09776 is calibrated: u_min = (12.09776/7)^¼ = 1.146573 (the README prints 1.147202, which gives 7u⁴ = 12.12 fT, not 12.09776) | C is dimensionless; B_res is in tesla. No expression exists in 1 + 2r. | unchanged (never derived from C); the 7 survives as C(3) = M₃ | asserted (calibration; "measured" claim withdrawn) |
| 2 | A_EGT ≈ 402.3 | first EGT manuscript 25 Oct 2025; `egt/theory/egt-main.pdf` eq. (11); `two_rocks_universe.py` L50–57 | Yes, via r_opt: D = (8/0.5)² = 256, A = Dπ/2 = 128π = 402.124 | eq. (11) is |C|²_max/λ² = 6.7995, **not** 402.3 (ratio 59.17). Spacing 0.5 is a choice: 0.25 and 0.125 also contain r = 2.5 and give A = 1608.5 and 6434.0. No r_opt without decay, so D is undefined. 402.3 − 128π = +0.176 (0.044%) | removed | asserted/fitted (Brian: 402 was the first postulate; the 128π story is "post-hoc") |
| 3 | \|C\|² = 6.7995 at r = 2.5 | `egt-main.pdf` eqs. (8)–(10) | Fully | b=3: 36 e^(−5/3) = 36 × 0.188876 = 6.7995. Bare: (1+2r)², 36 at r = 2.5, no peak. General: 4b²e^(−(2b−1)/b): b=100 → 5467.8, b→∞ → ∞ | removed (becomes 36 and unbounded) | derived (calculus), conditional on the assumed form |
| 4 | quantum capacity 1/30 | `egt-main.pdf` eq. (16) "≈"; `egt/_ai_artifacts_archive/PY_EGT_package_structure.md` (θ = 1/30 as a threshold) | Yes: I(b) = ∫(1+2r)²e^(−2r/b)dr = b³ + b² + b/2 = 37.5 at b = 3 | Bare: (4/3)R³ + 2R² + R, diverges. Eq. (16) itself does not give 1/30: (1/2π)λ²·37.5·B_res² = 8.73 × 10⁻⁴ (needs B_res = 74.7) | removed (diverges) | asserted |
| 5 | entanglement saturation 0.033281 | no source file (the Oct 2025 script is not in the clones; TEM-5 C9). Replica: `egt/code/first_experiment_invariance.py` | No (see below) | Replica, n = 100, λ = 10⁻³: canon 0.02175; decay removed 0.02168; bare 0.02168. 0.033281 not reproduced by any variant (§7 of the script) | unchanged (<0.5% shift) but **unreproduced** | asserted (once, script unavailable) |
| 6 | entanglement rate exponent 0.04 | **no source file** ✘ | cannot test | A log–log slope of the replica varies 1.8 to 6.5 with λ and variant; it is not 0.04 and not robust. That slope is not this exponent ✘ | cannot test | asserted, unsourced |
| 7 | 0.8024 saturation wall | `EGT_MASTER_KERNEL_2025_FINAL.md` §II–III; `freeemc2_Axion/CORE_SPEC.md` ("Saturation Sync 0.8024", Intel i9 and S24 Ultra); `thermal_lattice_v1.py` `_S_CEIL` | No. It is a hardware "sync" metric, not a function of C(r) | The stated S = 12.09776 × 0.875/J gives 11.14 at J = 0.95; 0.8024 needs J = 13.19. A normalised sync metric is bounded ≤ 1 by definition | unchanged | reported-measured; evidence is "4 screenshots" not in the repos I opened ✘ |
| 8 | 80× IBEX target | **no source file in the EGT, claude-memory or Axion repos** ✘ (only unrelated hits inside Auger notebook blobs, not inspected) | cannot test | 80 = 2⁴ × 5 is not Mersenne (63 and 127 bracket it); no formula to re-derive | cannot test | asserted, unsourced |
| 9 | 16-rung 22.5° ladder | `two_rocks_universe.py` L50–52 (period 8, spacing 0.5 chosen to contain 2.5); `code/cr_mesh/cr_v1_api.py:28` RUNG = 22.5; canon: ladder labels are arbitrary, φ is never a function of r (`egt_canonical_anchor.md`; π/4-per-r path withdrawn as drift 2026-10-04) | The *derivation* is (via r_opt); the ladder as a design is not | 360/16 = 22.5° = π/8; 16 = 2⁴; 15 = M₄ (coincidence). No r_opt without decay, so the "to contain 2.5" argument vanishes | derivation removed; ladder unchanged (a design choice) | asserted/chosen |
| 10 | three-rock centroid at 3 | `code/cr_mesh/teensy_three_rocks/ask_rungs_decode.py`, `data/ask_rungs_seal_2026-09-17.json` (Σ = Σ m_k e^(iφ_k); canon column \|Σe^(i(120°−u)k)\|/3) | No. The 3 is the number of rocks N, and 120° = 360°/N | max\|Σ\| = N = 3 (aligned); 0 at 120° spacing. Identity, no C(r) in it | unchanged | derived (identity); hardware: journal 2026-09 line 299 says followers tracked the plain sum (+0.97) ✘ not re-analysed |
| 11 | λ = 0.001 formula | `egt/theory/six-constants-origin.md` ("selected"); chain λ = α/(4π)√(m_e/M_Pl) (TEM-5 §3.1) | No. It carries α, not 3 | Chain gives 3.757 × 10⁻¹⁵, 11.4 orders below 10⁻³. C → cC leaves r_opt and shape unchanged, so dropping λ changes nothing structural | removed as a parameter (no effect); α enters through it | assumed (0.001); chain derived but contains α, so circular for α |

Counts. Removed by stripping the 3: rows 0, 2, 3, 4 and the derivation in row 9 (4 numbers, plus one argument). Unchanged because never attached to the operator: rows 1, 5, 7, 10, and the ladder in row 9. No source file: rows 6 and 8. This differs from the hypothesis as given this morning ("NO B_res, NO 80×, NO 0.8024 surviving"): those never depended on the 3, so stripping the 3 neither kills nor supports them.

**An unexpected finding on row 5, from the replica (§7b of the script).** The explicit-Euler step has dt·|E|max = 2.45 (n = 100), so every mode grows by √(1 + (dt E)²) > 1 per step and the renormalisation selects the fastest-growing one. The state in the two windows starts at 10⁻⁷⁸ mass. The "saturation" is 0.02175 (dt = 0.002), 0.02602 (dt = 0.0005), 0.00108 (dt = 10⁻⁴): it moves 25-fold with dt, and 0 with λ = 0. With exact unitary evolution (eigendecomposition) it is 8.67 × 10⁻⁴ (canon), 8.70 × 10⁻⁴ (decay removed), 8.71 × 10⁻⁴ (bare), a shift of 0.4% from stripping the decay. So in the replica, **neither the saturation nor the "amplification" is a property of the C(r) kernel**. This is a replica, not the original script (not available), so it does not prove the original was an artifact. It does show that the 402× / 0.0333 numbers cannot be used to test a decay hypothesis. The replica's finite domain [0, 4] (max d = 4, so max C = 9) is what bounds it.

# 6. The boundedness hypothesis

**Hypothesis (Brian, 1 Dec 2026).** 137 shows up in six geometries because they share an upstream boundedness assumption, not a dimensional one.

**What replaces boundedness in the bare operator [derived part].** The bare map x → 1 + 2x has the fixed point −1 with multiplier 2. Distance from the fixed point obeys x_n + 1 = 2ⁿ(x₀ + 1). So:

- *Unbounded regime:* exponential divergence with ratio exactly 2, orbit (x₀ + 1)2ⁿ − 1 (Mersenne for x₀ = 0). The partial capacity integral grows as (4/3)R³.
- *Floor:* I read "quantum floor" as the first values of the orbit from the domain edge: 1, 3, 7 for n = 0, 1, 2 (7 = 2d + 1 only at d = 3). **This reading is mine; I found no file that defines "quantum floor" ✘.**
- *Bounded regime:* needs an extra ingredient. The decay supplies it on r ≥ 0 only (§2). A finite domain also supplies it (the replica: d ≤ 4, so C ≤ 9). A normalised metric supplies it (the sync ≤ 1).

**The six-geometry claim (honesty check c).** The claim names six geometries. No file in the EGT repos, claude-memory or Axion states the source of each (searches for E8, 600-cell, rhombic dodecahedron, torus, M-theory and lattice gauge together with 137 found nothing; the 137 investigation file `cm/archive/investigation_alpha_137_sweep.md` is CLOSED, NEGATIVE). I therefore searched the web for the closest sources. I read abstracts and snippets only. I did **not** check any derivation in full ✘, and I did not invent any reference; all are preprints unless stated.

| Geometry | What I found | Produces exactly 137? | Status |
|---|---|---|---|
| E8 root lattice | Standard integers: 240 roots, 248 dim, rank 8, h = 30, theta 240σ₃(n) = 240, 2160, 6720 …; \|W(E8)\| = 696729600 = 2¹⁴3⁵5²7, not divisible by 137 (script §6). El Naschie, *Chaos Solitons Fractals* 2008: 137 from 496 = H + G + E with H = 339 chosen (abstract read ✘ derivation). Zenodo 20472641 (Agyemang 2026): a cubic with δ = 81π/80 "by analogy"; its own open problem OP3 is "the group-theoretic origin of the integer 137" | No standard E8 invariant equals 137. The claims need a chosen split or a fitted correction | **asserted** |
| 600-cell / binary icosahedral | I rebuilt it: 120 vertices, 720 edges, 1200 triangles, 600 cells, \|H4\| = 14400 (script §6). Zunzunegui, Zenodo 22019605 and 22021020 (2026): series gives 137.035999206, "a falsifiable prediction, not a first-principles derivation"; the denominators' origin "remains open" | No invariant equals 137. A fitted-looking series reaches 137.036 | **asserted** (by its own authors: a prediction) |
| Toroidal vacuum / toroidal orbifold | Likhtman, arXiv hep-th/0611052: numerical torus, ratio 136.82 ± 0.05 on a 28×14 lattice (compared with 137.19 for the anomaly-corrected experimental quantity). Riley, viXra 1301.0087: toroidal orbifold, 137 Planck units, "136.929" for the 40-wrap distance, chosen wrapping numbers 43 and 109 | No (136.82, 136.929, 137.0359 by chosen wraps) | **asserted** |
| 11D M-theory orbifold (Hořava–Witten) | Standard HW theory relates the E8 gauge coupling to the 11D gravitational constant; the GUT coupling is set by the Calabi–Yau volume and the interval; it does not predict α_em (Lectures on Heterotic M-Theory, hep-th/0201032, snippet read ✘ in full) | No | **asserted** |
| Lattice gauge construction | Tang & Tang, viXra 2302.0143: 137 = 11² + 4² (Pythagorean prime) from quantised spacetime. This is the same chosen-integer construction as my TEM-7 list (11² + 4²) | Only as the chosen sum 11² + 4² | **asserted** |
| Rhombic dodecahedron | V = 14, E = 24, F = 12; Z³ star size 2d + 1 = 7. Galuşcă, Zenodo 18728181 (2026): "derives" α⁻¹ from topology and thermal vacuum elasticity; Kim, Zenodo 20707786: "numerical simulations" converge to 1/137.036 (abstracts ✘) | No invariant equals 137 | **asserted** |

Result of (c): **the claim is asserted for all six.** Script §6: no integer invariant I could construct (or list from standard values) equals 137, nor lies within ±1 of it. I do not know which six sources Brian meant; the sources above are my best matches and any of them may be the wrong ones ✘. Two honest additions. (i) Several authors target the measured value (137.035999…) in their abstracts, which is the selection problem of TEM-7: with no target, geometry does not pick a ratio. (ii) The commonality "compact or finite object" is plausible for most of them (600-cell, torus, orbifold interval, finite cell), but the E8 *lattice* is infinite and discrete, and "boundedness" has not been operationalised, so I cannot confirm it is *the* shared assumption. TEM-7's enumeration gives a competing explanation: 56,218 expression trees at 5 leaves and 7.0 million at 6 leaves land exactly on 137 by chance, so any search that chooses a decomposition after seeing 137 will find one.

**Testable as stated? (honesty check d). No.** "Boundedness is the shared upstream assumption" names no observable, no operation that removes boundedness from a geometry, and no number that must change. Operationalised versions that *can* fail:

- **H1 (operator-internal, computable now).** *The decay is the only source of a ceiling in the lattice kernel.* Falsified if a decay-free kernel (1 + 2d) still shows a plateau. In the replica it does: bare 0.02168 against canon 0.02175 (and 8.71 × 10⁻⁴ against 8.67 × 10⁻⁴ with exact evolution), because the finite domain [0, 4] bounds d ≤ 4. **H1 is already falsified in the replica** (with the caveat that it is a replica).
- **H2 (Mersenne chain).** *An unbounded regime shows successive plateau values with (x_{n+1} + 1)/(x_n + 1) = 2.* Falsified by any sequence with ratio outside 2 ± ε, with ε fixed in advance. Note H2 puts the chain at 127 then 255, never at 137.
- **H3 (Brian's falsifier, with numbers).** *A crossover terminates at 137.* To mean anything this needs a tolerance. The integer 137 differs from the measured 1/α = 137.035999177(21) by 0.035999 = 263 ppm. To separate them at 3σ the dataset needs σ < 0.012 (relative 8.8 × 10⁻⁵). A crossover measured at 137.036 ± 0.010 falsifies "exactly 137" at 3.6σ and "137.036" is not falsified; one at ± 0.1 can falsify neither.

# 7. Falsification condition

State the chain: (i) bounded transfer → plateau → (ii) plateau value X_c → (iii) X_c = 1/α. A new dataset breaks it as follows.

1. **Pre-register** the observable, the coupling variable and the crossover rule before taking data, and write X_c and its tolerance in the file (this is how TEM-6/7 were sealed).
2. **Break condition.** |X_c − 137| > 3σ_X for the integer claim (σ_X < 0.012 needed to resolve the 263 ppm gap), or |X_c − 137.035999| > 3σ_X for the α claim.
3. **Break condition for the Mersenne claim.** Successive plateaus whose (x_{n+1} + 1)/(x_n + 1) lies outside 2 ± 0.05, or a terminal value of 137 (which cannot lie on the orbit: 138 is not a power of two).
4. **Link missing today.** No file states a map from the operator to X_c. The decayed operator's quantities are 2.6076, 6.7995, 37.5, 402.1 (128π) and 1/30; none equals 137 or 137.036, and 137 is reachable only through the circular quadratic below. So the chain as written has no forward prediction. Until step (ii) is written down with a pre-registered number, the chain cannot be broken because it does not yet say anything about X_c.

# 8. Consistency with earlier audits (honesty checks e and f)

- **TEM-7 (`geometry_alpha`).** No unique parameter-free ratio is α. Integer-137 constructions all contain a chosen integer or a target; the enumeration counts (56,218 at 5 leaves, 7.0 million at 6) apply to the six-geometry claim above. Mersenne: 127 and 255 bracket 137, and the iteration seed 0 is a choice, in line with "nothing is derived".
- **TEM-6 (`maxwell_reduction`).** Item 6 collapses into α, which is hinge 5/6 "none". The circular quadratic is also in the λ-chain finding (λ = 3.757 × 10⁻¹⁵, α inside).
- **TEM-8 (`alpha_postulate_audit`).** The twelve numbers here map to checklist rows for A_EGT, B_res, ℓ_EGT, κ and the quadratic. Class counts in TEM-8 are {derived 1, assumed 19, circular 5}. This paper adds no new derived α result.
- **The quadratic X² − 137X + 402 = 0 is not a derivation.** The roots are 3 and 134 because 402 = 3 × 134 and 3 + 134 = 137 (discriminant 17161 = 131²). For any target T, X² − (T + 402/T)X + 402 = 0 has T as a root. Solving b + 128π/b = 1/α with the measured 137.035999177 gives b = 3.00012; for the target 137 it gives b = 3.0009. In both cases the number that comes out depends on the number put in. It cannot be used to read "3" as 3.0001, nor to claim that the decay constant is "not exactly 3" because of α. It stays in the **circular** class, as in TEM-6 §4.3 and TEM-8 row 17.
- Net: nothing in this audit changes a TEM-6/7/8 classification.

# 9. What I did not verify (✘)

- The six sources behind the six-geometry claim (not recorded anywhere I could open). Web abstracts only.
- Raw data for 0.8024 (screenshots), the original Oct 2025 entanglement script, anything for 80× IBEX and the 0.04 exponent.
- The hardware outcome of the three-rock sweep (I quote the journal line only).
- The meaning of "quantum floor" (my reading is stated).
- That the replica reproduces the original script; it is the repo's own faithful-replica file.

# 10. Proposed save location (not written)

See §11 for the Dec 1 merge; TEM-10 sits in `../flat_spacetime_reduction/`.

`EGT-Revolution-OS/theory/negative_branch_scaffolding_audit.md` (with `negative_branch_numbers.py` and `negative_branch_numbers.out` beside it in `EGT-Revolution-OS/code/negative_branch/`). Nothing has been written to any repo or committed.

# 11. Merge with the Dec 1 strip session

Source: Brian's message t32u (Dec 1, 2026, morning), six findings. **I could not read the parent's evaluation messages t32s0 and t32s1** (not available to me), so every verdict below is my own, from §1–§10 and TEM-10. Numbers: `negative_branch_numbers.py` §8. I do not re-derive 137; I rely on §4 above and on the repo record that it is closed scaffolding (`cm/archive/investigation_alpha_137_sweep.md`). Verdict scale: **holds**, **holds with correction**, **corrected**.

## 11.1 The six findings

**F1. Negative branch. Verdict: holds with correction. [derived]**
C(r) = 1 + 2r, C′ = 2, no extremum. C(−½) = 0 and C(−1) = −1 hold. "The floor at 1 at r = 0 is a domain boundary" holds: C ≥ 1 on r ≥ 0 and C(0) = 1 is the edge. *Correction:* the transfer does not invert "below r = 0". C stays positive on (−½, 0): C(−¼) = ½, C(−0.45) = 0.1 (script §8). The sign change is at r = −½. Also, |C|² = (1+2r)² has a minimum of 0 at r = −½. And "anti-correlation/repulsion" is an interpretation: C < 0 is C·e^(iπ), a phase offset that the free φ already allows (**asserted**). With decay, the negative side is unbounded below (§2).

**F2. 137 is a bolt-on. Verdict: holds with correction. [derived + asserted]**
*Holds:* 137 is not in the bare operator as a structure (C(68) like every odd number; not on the orbit 2ⁿ − 1, bracketed by 127 and 255; depth 1 on integer orbits since 138 = 2·3·23; §4) and was not in the decayed one (max f₃ = 2.6076). I did not see Tempo's own strip; I found no such document in the repos I searched ✘. *Correction (mechanism):* the sources do not "assume the geometry that contains 137". No standard integer invariant of E8, the 600-cell or the rhombic dodecahedron equals 137 (script §6: E8 240, 248, 30, 2160; 600-cell 120, 720, 1200, 600; rhombic dodecahedron 14, 24, 12). The literature I found reaches 137 by a chosen decomposition (496 = 339 + 20 + 137, Agyemang's δ = 81π/80, 11² + 4²) or states a fitted series as a prediction. "Zero independent tests" is plausible but I only read abstracts ✘. *Not established:* that boundedness is the shared assumption. It is a hypothesis; as stated it is not testable (§6). TEM-7's enumeration offers a competing explanation: any search that picks the decomposition after seeing 137 finds one.

**F3. The decay term carried the 3. Verdict: holds with correction. [derived]**
*Holds on r ≥ 0:* the decay is the only source of the peak (r_opt = b − ½), the ceiling (|C|²_max/λ² = 4b²e^(−(2b−1)/b) = 6.7995 at b = 3) and the capacity integral (b³ + b² + b/2 = 37.5). Remove it (b → ∞) and all three diverge. *Corrections:* (i) on r < 0 the decay amplifies, so it was not a source of boundedness there. (ii) What the decay carried is the constant b = 3; that b is the dimension count d is **asserted**, not derived (hinge 1; "OBSERVED only"), and d = 3 stays in Maxwell item 1 whatever happens to b. (iii) Mersenne numbers are not produced by "stripping the 3": they need iteration and seed 0 (§3), both chosen. (iv) 137, B_res, the 0.8024 wall and the 80× target were never produced by the decayed operator, so stripping the 3 does not remove them; they are unsupported before and after (§5).

**F4. Integer skeleton: slope 2, floor 1, Mersenne 2ⁿ − 1. Verdict: corrected. [derived]**
Evaluation of 1 + 2r gives all odd numbers. Iteration x → 1 + 2x gives x_n = (x₀ + 1)2ⁿ − 1. Mersenne needs seed x₀ = 0, which is the domain edge C(0) = 1 and a choice. What is forced without any choice: slope 2 (multiplier), fixed point −1, and x_n + 1 = 2ⁿ(x₀ + 1). "The floor at 1" is a seed/boundary, not part of the forced skeleton. The phase-flipped map T(x) = −(1+2x) gives a sibling skeleton with fixed point −1/3 and Jacobsthal numbers ((−2)ⁿ − 1)/3 (TEM-10 §6.2), so Mersenne is not the only integer sequence the bare slope can produce.

**F5. Spacetime is not a factor. Verdict: holds. [derived]**
E(A,B) = (A∪B, ∅) is many-to-one (E({a,b},{c}) = E({a},{b,c})); it has no coordinate, metric, quadratic form or dimension. C(r) takes a real unitless r, so it assumes the distance. Nothing in E or C forces the continuum, the signature, 3+1 or Lorentz invariance. Detail and the "flat-spacetime bolt-on" flag: `../flat_spacetime_reduction/flat_spacetime_reduction.md` (TEM-10) §3–§5. One addition: C does not contradict flat spacetime either; it takes r from outside.

**F6. What survives. Verdict: B_res holds; the rest is corrected. [derived / asserted]**
*B_res holds:* it is in tesla, C is dimensionless, so no conversion-free map exists. The repo makes it a calibration, B_res = 7u_min⁴ with u_min = (12.09776/7)^¼ = 1.146573 (the 7 = 2d + 1 stencil is the only part tied to d = 3). *Corrected:* the 80× IBEX target and the 0.04 exponent have **no source file** (nothing to trace). The 0.8024 wall is a hardware sync metric; it does not pass through λ or the decay (C → cC leaves r_opt = 2.5 and the shape unchanged; the stated S = 12.09776·0.875/J gives 11.14, not 0.8024, at J = 0.95). The entanglement saturation (0.033281) is not reproduced by the replica and moves 0.4% when the decay is removed. So these "disappear when the 3 is stripped" only in the sense that they were never attached to it.

## 11.2 The constants in four groups

| Group | Members | Why | Label |
|---|---|---|---|
| **Bound to the 3 (decay b)** | decay 1/3 itself; r_opt = b − ½; \|C\|² = 6.7995; capacity integral 37.5 and the claimed 1/30; the r_opt route to A_EGT (D = (8/0.5)² = 256, A = Dπ/2); the "contain r = 2.5" argument for the 16-rung ladder | each is a closed function of b and diverges or is undefined at b → ∞ | decay 3 assumed; the rest derived from it; 402.3 and 1/30 asserted |
| **Independent of the operator** | B_res (dimensionful; calibrated); 0.8024 (hardware metric); 0.033281 (replica: kinetic/integrator, 0.4% shift); κ = 0.637 (fitted; not an operator output); the 22.5° ladder as a design; the three-rock centroid max\|Σ\| = N = 3 (counting, N is the rock number); d = 3 in Maxwell item 1. No source file, so untestable: 80× IBEX, exponent 0.04 | none is a function of C(r) or of b | B_res asserted; 0.8024 reported-measured; 0.033281 measured once; κ fitted; centroid derived (identity) |
| **Circular** | λ chain (λ = α/(4π)√(m_e/M_Pl) contains α; 3.757 × 10⁻¹⁵); X² − 137X + 402 = 0 (roots 3 and 134 because 402 = 3 × 134); "3 = 3.0001" by solving b + 128π/b = 1/α (the target is the input); "B_res constant under lattice refinement" (u_min calibrated to the target) | the output was an input | **circular** (not derivations) |
| **Integer skeleton** | slope 2 (multiplier); fixed point −1; x_n + 1 = 2ⁿ(x₀ + 1); evaluation = odd numbers; Mersenne 2ⁿ − 1 (only with iteration + seed 0); sibling under the π flip: fixed point −1/3, Jacobsthal numbers; 7 = C(3) = M₃ (d = 3 only, coincidence) | exact consequences of x → 1 ± 2x | slope, fixed point, closed form derived; the iteration rule and seed chosen |

Consistency with §5: the rows there marked "removed" are the first group; "unchanged" are the second; the λ chain and the quadratic are the third (TEM-6/8 class **circular**).

## 11.3 What must be rebuilt (no result claimed)

1. **A forced iteration rule and seed.** C returns a coupling and takes a separation, so x → C(x) is a type change no file defines. Needed: a statement from E (not from C) of why the output of one transfer is the input of the next, and what fixes the starting value. Without it the Mersenne and Jacobsthal orbits are both choices.
2. **A non-inserted distance.** r ∈ ℝ, unitless, is assumed before C starts. Needed: either restrict C to the integer graph distance E's lattice gives (then the peak is at r = 3, not 2.5, and r_opt is never a lattice point), or derive a metric from E. The continuum cannot be assumed and then reported as an output.
3. **Boundedness from E.** The decay is not a derived source of boundedness. One candidate, **not derived**: E conserves a finite count N = |A∪B|, so on a path the graph distance is at most N − 1 and |C_bare| ≤ 2N − 1 with no decay (N = 7: 13; N = 16: 31; script §8). That is a bound by finiteness, but it introduces N as a new free integer, so it moves the choice rather than removing it.

## 11.4 TEM-10 in one paragraph

TEM-10 (`../flat_spacetime_reduction/`, seal SHA-256 `89766b0f…6b98`, unchanged) finds that the continuum, the signature, 3+1 and Lorentz invariance are all inserted, with the flat-spacetime bolt-on at the step that makes r a real, unitless distance. The phase-flipped rederivation of C(r) is **not in the files named** (only bench observations of ~180° and 116° flips). The plain flip φ → φ + π gives C → −C, which is r → −1−r on the bare operator: |C| and every number built on it are unchanged, the bare orbit becomes Jacobsthal with fixed point −1/3, and none of A_EGT, B_res, κ, 1/30, 0.033281, 0.8024 or 6.7995 is a near-hit (0 of 7). This agrees with F4 (corrected: the Mersenne orbit is one skeleton among several) and F5 (holds).


# Appendix A. Scoring the sealed predictions

| P | Prediction | Result |
|---|---|---|
| P1 | C′ = 2; |C|² min 0 at −½; fixed point −1 | confirmed |
| P2 | decayed f unbounded below on r < 0 | confirmed (f(−30) = −1.30 × 10⁶) |
| P3 | x_n = (x₀ + 1)2ⁿ − 1; evaluation gives odd numbers | confirmed |
| P4 | 137 = C(68) at depth 1 only | confirmed |
| P5 | 2d + 1 = 2ᵈ − 1 only at d = 3 | confirmed (d = 1…64) |
| P6 | Eq. (16) ≠ 1/30 | confirmed (8.73 × 10⁻⁴) |
| P7 | S at J = 0.95 ≠ 0.8024 | confirmed (11.14) |
| P8 | no variant gives 402.3 or 0.033281 | confirmed (none) |
| P9 | no standard invariant equals 137 | confirmed (none, none within ±1) |
| P10 | 137 not structural in bare or decayed operator | confirmed |

Not predicted: the replica's saturation is an explicit-Euler artefact (§5); I had expected it to track the kernel.
