# Horizon as Compression Ratio + Ringdown vs Phase Walk — Two Rocks (2026-12-09)

Labels: **[derived]** = follows by stated math from stated inputs, checked numerically (compute_out.txt, q_compare.txt, map_variant.txt, delta_cross.txt; key numbers reproduced below); **[supplied]** = given input (text, published value); **[asserted]** = stated without derivation.
Repo base: freeemc2/EGT-Revolution-OS `6b4c632`. Builds on `6b4c632` (Schwarzschild reduction: count-out = count-in at every shell, o_(n+1) = 1 + M_n; a kernel-weight crossing ρ* = 2.4689 under an assumed mapping).

## 0. Seal
Sealed before any repository file was read and before any observed ringdown value was looked up.

| Item | Value |
|---|---|
| File | SEALED_RULES.md (box: /workspace/egt_audit/horizon_compression_ratio/) |
| SHA-256 | `1a20e666a746aeabea96f18dc375e3a28574db8ff1686809da1a75ca4d5805cc` |
| Sealed | 2026-12-09 05:36:37 EST |

Ordering disclosure: one scratch line run just before the seal evaluated Q_eff at ρ = 11.5 (= π) after reading Q ≈ 3.14 in the task text. That is a fit-to-target check, not a prediction, and is labeled so in §4.4.

Sealed predictions [predicted, kernel alone]: Q_kernel = ω/(2γ) = (π/2)/(2·(1/3)) = 3π/4 = 2.356194; cycles per e-fold N = ω/(2πγ) = 0.75; Q_eff(ρ) = (π/2)/(2(1/3 − 2/(1+2ρ))) with Q_eff > 3π/4 for all ρ > 2.5 and → 3π/4 from above. Sealed decision rules reproduced in §1.2 and §4.5.

Supplied text (verbatim) [supplied]:
> "A black hole is not infinite space or a hole. It is a compression ratio. Information never leaves; it stacks at the fold. The ringdown is that stack relaxing — the compressed count re-expanding as the shell sheds what it cannot hold. Build from that: the horizon is the depth where outgoing transfer count folds back into the shell instead of escaping, and the compression ratio is outgoing count divided by accumulated count at that shell. Derive whether that ratio produces a single distinguished shell, and whether the ringdown maps to the phase walk under the spherical rate πρ/2."

Kernel: C(ρ) = λ(1+2ρ)e^(−ρ/3)e^(iπρ/2), λ = 0.001 [supplied kernel; λ asserted per regate 4c1f9a4]. Record: o_n = 2^(n−1), M_n = 2^n − 1 [derived, 141dabf]; Δρ = 1/16 [derived from supplied 32 steps per half-cycle, two_rocks_core 3.5]; 4πρ² [asserted]; no c, no force law, no n→ρ map.

## Record conflicts (stated factually)
- RC1 In the t84u instruction the horizon was not to be treated as a fold depth or as a recurrence that turns back. The t85u text reintroduces "fold" ("the depth where outgoing transfer count folds back into the shell instead of escaping"). Both instructions are on record. This file tests "fold" only as the operational candidates F1–F4 in §3 and does not use a recurrence that turns back (the Mersenne recurrence is monotone, 6b4c632).
- RC2 6b4c632 §2.6 found count-out = count-in is an identity at every shell with the supplied "own + accumulated" definition. Here "compression ratio = outgoing / accumulated" is a different ratio (R_a, R_b, …); its values are not 1 identically except R_a(n) − 1 = 1/(2^n − 1) → 0.
- RC3 two_rocks_core 6.4 ("Schwarzschild factor: transfer feeding back into its own count") remains [asserted]; nothing here derives it.
- RC4 egt-core-reduction.md §5 says a black hole "bounces information back into the lattice over time"; the supplied text says "information never leaves; it stacks". Both are in the record; neither is derived.
- RC5 Supplied core says "compares at the shell itself"; R_out (§1.4) uses an integral to infinity and is reported as a reference only.

## 1. Compression ratio R = outgoing / accumulated

### 1.1 Definitions (sealed)
R_a = o_(n+1)/M_n; R_b = o_n/M_n (inclusive); R_b' = o_n/M_(n−1) (exclusive); R_k(ρ) = |C(ρ)|/∫_0^ρ|C|; R_c(ρ) = |C(ρ)|/|∫_0^ρ C|; R_ring(k) = |C(kΔ)|/Σ_(j≤k)|C(jΔ)|, Δ = 1/16 (inclusive and exclusive); R_out(ρ) = ∫_ρ^∞|C| / ∫_0^ρ|C|. All are identifications of "outgoing" and "accumulated" [asserted]; none is supplied beyond the text's words.

### 1.2 Decision rule (sealed)
Distinguished shell = an interior extremum, an inflection, or a crossing of a SUPPLIED threshold. Supplied threshold: R = 1 (the supplied balance count-out = count-in). 1/2, 2, 2e^(−1/3) and others are CHOSEN. Monotone with a limit only at n → ∞ or ρ → ∞ = no distinguished shell. Report dependence on λ, Δ, n→ρ map.

### 1.3 Results
| Reading | Values [derived] | Extremum / inflection | Supplied threshold R = 1 | Chosen threshold | λ / Δ / map |
|---|---|---|---|---|---|
| R_a = 2^n/(2^n−1) | 2, 1.3333, 1.1429, 1.0667, 1.0323, …, 1.000244 (n = 12) | strictly decreasing, convex: none | > 1 at every finite n; → 1 only as n → ∞ | none reached | none |
| R_b = 2^(n−1)/(2^n−1) | 1, 0.6667, 0.5714, 0.5333, …, 0.500122 (n = 12) | strictly decreasing, convex: none | = 1 only at n = 1 (the floor) | 1/2 reached only as n → ∞ (R_b − 1/2 = 1/(2(2^n−1)) > 0) | none |
| R_b' = o_n/M_(n−1) | ∞ (n=1), 2, 1.3333, 1.1429, … | monotone: none | > 1 at every finite n (= R_a shifted by one shell) | — | none |
| R_k (continuous) | R_k ≈ 1/ρ as ρ → 0 (10000.8 at 1e−4); 1.2999 (ρ=1); 0.6327 (2); 0.4870 (2.5); 0.2596 (4); 2.5e−3 (20) | strictly decreasing on (0, 60], no inflection | crosses 1 at ρ = 1.3035 (unique) | 1/2 at ρ = 2.4463 | λ cancels; **depends on the unit of ρ (see below)** |
| R_ring inclusive (Δ = 1/16) | 1 (k=0), 0.5242 (k=1), 0.1377 (ρ=0.5), 0.0767 (ρ=1), 0.0298 (ρ=2.5) | strictly decreasing | = 1 only at k = 0 (own weight is the whole sum) | — | Δ |
| R_ring exclusive | ∞ (k=0), 1.1018 (k=1), 0.5705 (k=2), 0.0831 (ρ=1) | strictly decreasing for k ≥ 1 | crosses 1 between k = 1 and k = 2 (ρ = 0.0625–0.125) | 1/2 between k=2 and 3 | Δ, grid, inclusive/exclusive choice |
| R_c (complex) | 100.8 (ρ=0.01), 1.4345 (1), 0.9440 (2), 0.9306 (2.5), 1.0410 (3), 2.5672 (4), 0.8429 (6), 0.5118 (12) | extrema near ρ = 2.311, 4.426, 6.596, 8.391, 10.841, 12.131 | crosses 1 at ρ = 1.726, 2.876, 5.646, 7.496, 9.091 (multiple) | — | λ cancels; no unique shell |
| R_out (to infinity) | monotone decreasing | none | = 1 at ρ = 4.5948 (median of \|C\|) | — | uses the infinity limit [RC5] |
| R_map (Mersenne-weighted, n = ρ chosen; added after seal) | 1, 0.7049, 0.5858, 0.5191, …, 0.3205 (n = 40) | monotone decreasing; step ratio w_n/w_(n−1) → 2e^(−1/3) = 1.4331 | = 1 only at n = 1 | limit 1 − e^(1/3)/2 = 0.3022 as n → ∞ | n→ρ map (chosen), λ cancels |

### 1.4 Reading of the table
- Count-only readings (R_a, R_b, R_b') give **no distinguished shell**: monotone, convex, limit only at n → ∞ [derived]. The only R = 1 point of R_b is the floor n = 1.
- R_k has a unique crossing of the supplied threshold, ρ = 1.3035 [derived]. It is **not geometry-alone**: R_k = |C|/∫|C|dρ has units of 1/[ρ], so "R = 1" depends on the unit of ρ. Rescaling by the supplied ring step gives Δ·R_k = 1 at ρ = 0.0656 (Δ = 1/16), 0.2930 (Δ = 1/4), 1.3035 (Δ = 1) (delta_cross.txt). So the location is set by the chosen step/unit, and the sealed rule marks it "conditional on Δ" [derived].
- R_ring crossings of 1 are artifacts of the grid and of inclusive vs exclusive accumulation [derived].
- R_c has several crossings and extrema, no unique shell [derived].
- λ cancels in every kernel ratio [derived]. No n→ρ map is used except in R_map [chosen].
- **Answer:** no single distinguished shell comes out of the compression ratio from counts and kernel alone. The one unique crossing (R_k = 1 at ρ = 1.3035) exists only for the unit Δ = 1; with the supplied ring step it moves.

## 2. Information stacking as counts
- "Stacks" = M_n accumulates monotonically: M_(n+1) = M_n + 2^n > M_n [derived]. Nothing is removed (no count-removal operation in the axiom; Maxwell strip induction).
- Bound on stacking: the closed set is finite at any structure [supplied, two_rocks_core 2.2], but no bound on n is supplied; M_n = 2^n − 1 is finite at every finite n and unbounded in n [derived].
- Kernel-weighted accumulation is bounded: ∫_0^∞ |C| = 21λ = 0.021 [derived; λ asserted]. Mersenne-weighted accumulation under the chosen map n = ρ diverges: step ratio → 2e^(−1/3) = 1.4331 > 1 (R_map table; consistent with the Maxwell-strip statement that the Mersenne-weighted sum diverges) [derived; map chosen].
- "Shed what it cannot hold" requires a capacity. None is supplied. No count in the record exceeds a capacity at a finite shell [derived: no bound exists in the record].
- "Information" as a count is [asserted]; no information measure is defined.

## 3. Fold operational tests
| Test | Statement | Location | Unique? | λ | Δ | map |
|---|---|---|---|---|---|---|
| F1 | outgoing kernel weight smaller than inward, \|C(ρ+Δ)\| < \|C(ρ)\| | ρ*(Δ) = [2Δ/(e^(Δ/3)−1) − 1]/2 = 2.468859 (1/16), 2.376736 (1/4), 2.027726 (1); Δ → 0: 2.5 | one transition (R2 > 1 below, < 1 above) | cancels | **depends** | none |
| F2 | sign reversal of Re C = λ(1+2ρ)e^(−ρ/3)cos(πρ/2) | ρ = 1, 3, 5, 7, 9, … (numeric 1, 3, 5, 7, 9) | **periodic**, period 2 in ρ; Re C < 0 on (1,3), (5,7), … | cancels | none | none |
| F3 | R crossing 1 | §1.3 (R_k: 1.3035, unit-dependent) | R_k unique but Δ-dependent | cancels | depends | none |
| F4 | interior extremum of R | none for R_a, R_b, R_k, R_ring; several for R_c | — | — | — | — |

F2 detail [derived]: first zero ρ = 1 is the quarter-turn landmark (φ = π/2); half-turn ρ = 2 lies inside the first negative lobe; Im C zeros at ρ = 0, 2, 4, …; Re C extrema at ρ = 0.3248, 2.0254, 3.9559, 5.9283. Sign reversal repeats; it picks out no single shell. The kernel envelope |C| is positive at every zero of Re C (e.g. |C(1)| = 2.14959e−3, |C(3)| = 2.575e−3, |C(5)| = 2.078e−3 with λ = 0.001) [derived].
Result: "fold" as F1 gives one Δ-dependent transition (6b4c632); as F2 gives a periodic sequence; neither is a unique, constant-free shell.

## 4. Ringdown vs the phase walk at πρ/2

### 4.1 Kernel as a damped oscillation in ρ
|C(ρ)| ∝ (1+2ρ)e^(−ρ/3); phase φ = πρ/2. Pure exponential factor: amplitude e^(−γρ), γ = 1/3; angular rate ω = π/2 per unit ρ [supplied: kernel coefficients].
For amplitude decay e^(−γx) with angular rate ω: Q = ω/(2γ) (energy decays at 2γ); cycles per e-fold N = ω/(2πγ) = Q/π [derived].

### 4.2 Sealed predictions [predicted, kernel alone]
- Q_kernel = (π/2)/(2/3) = 3π/4 = **2.356194**.
- N = (1/4)/(1/3) = **0.75** cycles per e-fold (the text's (π/2)/(2π)·3).
- Prefactor correction: d ln|C|/dρ = 2/(1+2ρ) − 1/3, so γ_eff(ρ) = 1/3 − 2/(1+2ρ) (zero at the peak ρ = 2.5, positive beyond), Q_eff(ρ) = (π/2)/(2γ_eff(ρ)) [derived]. Values: ρ = 3: 16.49; 4: 7.069; 5: 5.184; 8: 3.641; 12: 3.100; 20: 2.760; 50: 2.505; 200: 2.392; → 3π/4 as ρ → ∞. Q_eff > 3π/4 at every finite ρ > 2.5 [derived]. The prefactor raises Q above 3π/4; it is a ρ-dependent correction, so Q_kernel = 3π/4 is the ρ → ∞ value.

### 4.3 Comparison with published GW150914 values
Published [supplied; LVK, PRL 116, 221101 (2016), 90% credible]: remnant GR-predicted least-damped mode f_220 = 251 ± 8 Hz, τ_220 = 4.0 ± 0.3 ms (obtained from the remnant mass and spin posteriors).
Dimensionless forms [derived]:
- Q_obs = π f τ = 3.1542 (central); outer interval (product of the marginal 90% bounds, a conservative outer interval) [2.8246, 3.4988].
- f·τ = 1.0040 (central), outer [0.8991, 1.1137].
- Q_kernel/Q_obs(central) = 0.7470; N/(fτ) = 0.7470.
- 3π/4 = 2.3562 lies 0.4684 (16.6%) below the lower end of the outer interval; N = 0.75 lies below 0.8991.
**Verdict per sealed rule: MISS** against the GR-predicted f, τ interval for the asymptotic Q_kernel = 3π/4 and N = 0.75.
Not compared: the ringdown-only damped-sinusoid fit of GW150914 appears in the same paper as 90% contours in the {f0, τ} plane (Fig. 5); numeric bounds are not in the text and were not extracted, and the paper cautions the measured quality factor could be biased by other modes. Against that measured contour the comparison is undetermined.

### 4.4 With the prefactor (fitted, not predicted)
Q_eff(ρ) lies inside [2.8246, 3.4988] for ρ ∈ [8.686, 17.591]; Q_eff = π exactly at ρ = 11.5 (1 + 2ρ = 24) [derived]. No ringdown ρ is supplied, so this is a fit with one free parameter, not a prediction. It is labeled fit-to-target (see §0 disclosure).

### 4.5 Mapping status
- The kernel is a damped oscillation in ρ and GW ringdown a damped oscillation in time, so a dimensionless Q or N can be compared without a ρ↔time map [derived].
- That the ringdown **is** the kernel phase walk or the compressed count relaxing is [asserted]. No derivation links a shell (ρ) to a time, a frequency to Δφ, or the ringdown to a count re-expansion. The count-based observable (what quantity relaxes, on what ρ range) is not defined.
- Sealed hit/miss rule: hit = Q_kernel inside the interval; miss = outside; undetermined = inside the outer interval with the central value differing. Result: miss (§4.3).
- Phase-walk landmark relations (supplied) do not enter Q: Q depends on ω/γ only.

## 5. Open hinges
- H1 No ρ↔time map; no count-to-Hz or count-to-second reference (same class as the cesium second).
- H2 "Accumulated" and "outgoing" are identifications [asserted]; R_k's threshold depends on the unit Δ.
- H3 No capacity bound; "sheds what it cannot hold" has no count form.
- H4 Ringdown as count re-expansion: no observable derived.
- H5 Q_eff depends on ρ; no ρ for the ringdown is supplied.
- H6 Measured ringdown-only f0, τ bounds not extracted.
- H7 λ = 0.001 [asserted]; cancels in every ratio, Q and N.
- H8 The decay rate 1/3 and the coefficient 2 are not derived from the axiom (two_rocks_core 4.2).
- H9 "Information" has no count definition.

## 6. Result summary
- Compression ratio: no single distinguished shell from counts alone (R_a, R_b monotone, limit n → ∞). Kernel-weighted R_k has one R = 1 crossing (ρ = 1.3035) that moves with the chosen unit Δ (0.0656 / 0.2930 / 1.3035). R_c has multiple crossings.
- Fold: F1 gives a Δ-dependent transition (ρ* = 2.4689 at Δ = 1/16); F2 (Re C sign reversal) is periodic at ρ = 1, 3, 5, …
- Ringdown: sealed Q_kernel = 3π/4 = 2.3562, N = 0.75; published GW150914 Q ≈ 3.154 (outer [2.825, 3.499]), fτ ≈ 1.004: miss by 25% in the central ratio (0.747). The ρ-dependent Q_eff reaches the published range at ρ ≈ 8.7–17.6 (fit).

---

## No-time strip (2026-12-09)

Everything above this line is byte-for-byte the 83039cc text (SHA-256 `ffb51a3dc97c414d262b9c50f64efd421716c894289fa98356690c4f6199538d`). This section is appended under the standing no-time rule. Rules sealed before any file read: SEALED_RULES.md (box: /workspace/egt_audit/no_time_strip/), SHA-256 `26b4676bd2a5f9688c9c9ab666743f4de04f72218cde38c90689276aadb55a2a`, 2026-12-09 05:49:44 EST. Protocol: `protocol/no_time_rule_2026-12-09.md`. Numbers: box `compute/rebuild_out.txt`.

Rule (verbatim): "Time is not a dimension, not a rate, not a duration. It is only a count of completed transfers. The speed of light is not a speed — it is a count ratio (length count over transfer count) and carries no independent physical content." Missing counts are named; no conversion is inserted.

### NT-c1 Postulates in the ringdown section
- f (Hz) leans on the cesium second: f = oscillation cycles per 9 192 631 770 cesium crossings [supplied definition].
- τ (ms) leans on the same reference: τ = cesium crossings per amplitude e-fold, divided by 9 192 631 770 [supplied definition].
- Q = π·f·τ leans on both, but only through their product.

### NT-c2 Strip
f·τ = (cycles per cesium crossing) × (cesium crossings per amplitude e-fold) = **cycles per amplitude e-fold**. The cesium count cancels exactly. A detector's sampling (a fixed number of samples per cesium crossing) cancels the same way [derived].

Count rebuild: Z = zero crossings per amplitude e-fold = 2·f·τ (2 zero crossings per cycle), and Q = (π/2)·Z [derived].

### NT-c3 Rebuild results
| Quantity | Count form | Value | Label |
|---|---|---|---|
| Z_obs (GW150914 l=m=2 mode, values as in §4.3) | 2·f·τ | **2.008** (outer [1.7982, 2.2274]) | derived from supplied f, τ |
| Q_obs | (π/2)·Z_obs | 3.1542 (outer [2.8246, 3.4988]) | derived; same as §4.3 |
| Kernel e-fold length | 1/γ = 3 ρ-units = **48 ring steps** (Δρ = 1/16) | 48 | derived from supplied γ = 1/3 and 32 steps per half-cycle |
| Kernel zero-crossing spacing (Re C) | π/ω = 2 ρ-units = **32 ring steps** | 32 | derived from supplied ω = π/2 |
| Z_kernel | 48 / 32 | **3/2** | derived; equals ω/(πγ), so Δρ cancels |
| Q_kernel | (π/2)·(3/2) | 3π/4 = 2.356194 | derived; same as sealed §4.2 |

- **Verdict, count form: MISS (unchanged).** Z_kernel = 1.5 lies 0.2982 below the outer lower bound of 1.7982, which is 16.6% below. The count form gives the same verdict as §4.3, because Q and Z differ only by the factor π/2 [derived].
- The published f and τ are GR (Kerr) predictions from the remnant mass and spin (§4.3). For a Kerr quasi-normal mode, f scales as 1/M and τ as M (in units of GM/c³), so f·τ depends only on the dimensionless spin. G, M and c cancel in Z_obs [supplied: Kerr QNM scaling; cancellation derived]. Z_obs therefore carries no time, no c and no G.
- Q survives the strip as crossings per decay count: "Z = zero crossings per amplitude e-fold" [derived].

### NT-c4 What does NOT survive (missing counts)
- **M-c1:** f alone or τ alone needs ring steps per cesium crossing (or per detector sample). No such map exists in the record (H1). Not inserted.
- **M-c2:** Q_eff(ρ) (§4.2, §4.4) needs the ring index k = 16ρ at which a ringdown sits. None is supplied, so Q_eff = π at k = 184 (ρ = 11.5) stays a one-parameter fit [fitted].
- **M-c3:** "the stack relaxing" needs the relaxing count and a capacity (H3). Neither is defined, so there is no count observable for re-expansion.
- Information as a count is still undefined (H9).

### NT-c5 Per-occurrence status in this file (lines above the strip)
| Line(s) | Token | Status |
|---|---|---|
| 20 | "spherical rate πρ/2" (supplied text) | not a time quantity: phase per ring unit, φ = π/2 per ρ = π/32 per ring step |
| 28 | "over time" (quoted from egt-core-reduction.md §5) | stripped reading "over successive transfer counts"; record conflict R2 |
| 81, 82 | "angular rate ω", "energy decays at 2γ" | not time: ω = phase per unit ρ, γ = e-folds per unit ρ (1/48 per ring step) |
| 116 | "decay rate 1/3" | not time: e-folds per unit ρ |
| 90 | f_220 = 251 ± 8 Hz, τ_220 = 4.0 ± 0.3 ms | rebuilt as Z_obs = 2fτ (NT-c3) |
| 92–94, 96, 97, 114, 122 | f·τ, πfτ, "f0, τ" | rebuilt (Z = 2fτ; cesium count cancels) |
| 103 | "damped oscillation in time" | rebuilt: damped oscillation in reference counts; comparing Z needs no map [derived] |
| 104, 109 | "a time, a frequency", "count-to-Hz or count-to-second reference" | missing count M-c1 (ring steps per reference crossing) |

### NT-c6 Record conflicts
- **R1** H1 (line 109) calls the cesium second the comparison class. Under the rule it is the cesium crossing count, and H1 becomes M-c1.
- **R2** egt-core-reduction.md §5 "over time" (quoted in RC4) is a time phrase in another file. It is listed in the protocol file and not edited here.
- No number above the strip moves. Q_kernel = 3π/4, N = 0.75 (= Z_kernel/2), Q_obs = 3.1542, the MISS verdict and every §1–§3 shell result are unchanged [derived].
- λ = 0.001 [asserted] cancels in Z and Q. α/137 is not used, and the quadratic X² − 137X + 402 does not appear.

---

## No-time strip, round 2 (t94u, 2026-12-09)

Everything above this line is byte-for-byte the e58980b text (SHA-256 `1e967dc7f3b925efb79743e25dc0ef907fc59b439d281db28f268fd5dc3013c4`). Rules sealed before any file read: box /workspace/egt_audit/no_time_strip/round2/SEALED_RULES.md, SHA-256 `a494e738798b336840d3640b76c26ce21a137e36d3422b0676c261eea87094fc`, 2026-12-09 06:00:21 EST. Governing protocol: `audit/no-time-rule-2026-12-09.md` (supersedes `protocol/no_time_rule_2026-12-09.md`). Numbers: box round2/compute_r2.py → compute_r2_out.txt.

Rule (t94u, verbatim, excerpt): "time is a chosen reference count, c is a ratio of two completion counts — then rebuild from counts only. No time factor, no c, no velocity dimension survives into any final expression."

### NT2-c1 Per final expression
| # | Expression (round 1) | Verdict | Rebuild / reason | Label |
|---|---|---|---|---|
| 1 | Z_obs = 2·f·τ = 2.008 | **fixed (form)** | Final expression: **Z_obs = N_zc / N_efold = 2.008 zero crossings per amplitude e-fold** (outer range [1.7982, 2.2274]). f = 251 ± 8 Hz and τ = 4.0 ± 0.3 ms appear only as the supplied source of this measured count: f·τ = (cycles per cesium crossing)·(cesium crossings per e-fold), the cesium count cancels, and 2 zero crossings per cycle gives Z. Neither f nor τ is a final expression | derived from supplied f, τ (GW150914, LIGO/Virgo) |
| 2 | Q_obs = (π/2)·Z_obs = 3.1542 | **compliant** | π/2 per zero crossing × crossings per e-fold; dimensionless | derived |
| 3 | Kernel: 48 ring steps per e-fold, 32 ring steps per zero crossing, Z_kernel = 3/2, Q_kernel = 3π/4 | **compliant** | ring-step counts; Δρ cancels; no time | derived from supplied γ = 1/3, ω = π/2 |
| 4 | Verdict MISS: Z_kernel = 1.5 vs outer lower bound 1.7982 (16.6% below) | **compliant** | ratio of two crossings-per-e-fold counts | derived |
| 5 | "f scales as 1/M and τ as M (in units of GM/c³), so f·τ depends only on the dimensionless spin" | **fixed** | c and G appeared in the cancellation argument. Restated: for the Kerr l = m = 2, n = 0 mode, Q depends only on the spin ratio χ = (Kerr spin length)/(gravitational radius), a ratio of two lengths. Fit (Berti, Cardoso & Will 2006, Phys. Rev. D 73, 064030): Q = 0.7000 + 1.4187·(1 − χ)^(−0.4990) [supplied fit]. At χ = 0.67 (GW150914 remnant, supplied): Q = 3.1669, Z = 2Q/π = 2.0161, vs Z_obs = 2.008 (0.4%). χ = 0.60 / 0.72 → Z = 1.8724 / 2.1503. No time, c, G or M in the final expression | derived arithmetic on supplied fit and χ |
| 6 | Q_eff = π at k = 184 (ρ = 11.5) | **compliant** | ring index count | fitted (unchanged) |

### NT2-c2 Missing counts (unchanged)
- M-c1: ring steps per reference crossing (or per detector sample); blocks f alone and τ alone. Not inserted.
- M-c2: ring index of a ringdown.
- M-c3: the relaxing count and its capacity; information as a count undefined (H9).

### NT2-c3 Record conflicts against round 1 (NT-c1…NT-c6)
- **R2-1** Round 1 NT-c3 table listed the count form as "2·f·τ". Round 2 states the final expression as N_zc/N_efold; f and τ are only the supplied source.
- **R2-2** Round 1 NT-c3 cited "in units of GM/c³" for the cancellation. Round 2 replaces it with Q(χ), χ a length ratio; the Kerr-fit Z at χ = 0.67 (2.0161) agrees with Z_obs (2.008), a consistency check of supplied values, not a framework result.
- No number moves: Z_obs = 2.008, Q_obs = 3.1542, Z_kernel = 3/2, Q_kernel = 3π/4, MISS unchanged [derived].
- λ = 0.001 [asserted] cancels in Z and Q. α/137 is not used. The quadratic X² − 137X + 402 does not appear.
