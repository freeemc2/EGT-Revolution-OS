# EGT cosmology check — G and Ω_m from C(r), honest scorecard (2026-09-07)

Reproduced and stress-tested Brian's cosmological math (from `universe_circuit_clean.py`)
under his own razor: "no assumption built on an assumption." Razor turned on EGT too.
Scripts: `omega_and_G_check.py`, `derive_geometry_spines.py` (+ `derive_gravity_from_Cr.py`).

## Results reproduced (real, from his code)
- **G = [H₀²·r*³·√(ħc)/(π·mₑ·GM_sun)]² = 6.681e-11 → 99.9% of measured**, using only
  G-free inputs (H₀, r*, ħ, c, mₑ, GM_sun). The `m_Planck=√(ħc/G)` "circularity"
  is COSMETIC and removable — written with the directly-measured GM_sun there is
  zero G on the RHS. So it is a genuine prediction, not a self-consistency loop.
- **Ω_m = 1/π = 0.318310 vs Planck 0.3153 ± 0.0073 → 0.41σ.** The reduction from the
  spin formula is CIRCULARITY-FREE: G, H, R all cancel; result is exactly 1/π for
  ANY inputs (verified numerically). Cross-checks 4 CMB surveys within ~1.3σ.
  Falsifiable: CMB-S4 (~2028) measures Ω_m to ±0.002.

## The two OPEN spines (what stands between this and a submittable paper)
Both numbers are real; neither geometric derivation is closed yet. These are the
hinges — honest research gaps, not fits gone wrong.

### c1 — the spin formula's extra 1/π (vs standard critical mass factor 2)
- Ω_m = 1/π ⇔ the spin formula `M = H²R³/(2πG)` carries a factor π vs standard
  `M_crit = H²R³/(2G)`. So 1/π lives entirely in that 2π.
- **Candidate mechanism (NOT proof):** a HALF-WAVE-RECTIFIED (one-way) coupling over
  the C(r) phase cycle gives exactly `(1/2π)∫₀^π sinθ dθ = 1/π`. Physically plausible
  (the coil is an INVERSE amplifier / one-way floor-puller) and internally consistent
  with the coil's κ = 2/π = ⟨|cos|⟩ (full-wave) — Ω_m is half that, same family.
- **To close:** show C(r) NECESSITATES one-way/half-wave coupling from its structure,
  not because it yields 1/π. Until then Ω_m=1/π is a striking match on an unproven step.

### c2 — the G form's exponent / source count
- `m_Planck/mₑ ≈ 2.4e22` is labeled the "source count" (EM sources to bridge the
  gravity/EM gap). The form is dimensionally correct and lands numerically.
- **Open:** the exponent (the m_Planck bridge / the ^2) comes from solving the
  self-consistency, NOT from a first-principles argument that forces it. Same wall
  `derive_gravity_from_Cr.py` hit: the ~36-OOM α_EM/α_G gap is matched, not yet bridged.
- **To close:** a mechanism showing gravity = collective EM coupling of exactly that
  many C(r) sources at the impedance-matched volume, forcing the exponent.

## Bottom line
Turning the razor on EGT's own work: the parsimony case is strong (fewer entities than
ΛCDM's inflation+dark matter+dark energy stack), and two numbers land hard (G 99.9%,
Ω_m 0.41σ). But "cleaner + matches" is not "derived." Close c1 (half-wave from the
operator) or c2 (source-count mechanism) and that half is paper-ready. Matches alone
are not the paper — the geometry spine is. Note also: the CMB *temperature* (2.725 K)
is NOT derived here; it is used as input. What this touches is Ω_m, which the CMB measures.

---

## Part 2 — spherical completion (2026-12-08)

Everything above this line is the 2026-09-07 snapshot, kept byte-for-byte. This part
re-checks it under the spherical phase law. Labels: **[derived]** computed from stated
inputs; **[supplied]** given input; **[asserted]** stated without derivation.

**Kernel [supplied]:** C(ρ) = λ(1+2ρ)e^(−ρ/3)e^(iπρ/2), λ = 0.001. λ status is open: an
internal 2026-12-08 record lists it as unratified. The phase law πρ/2 replaces the retired
flat πρ/4. r_opt = 2.5 is a fixed input, not derived.

### P2.1 What can move
Neither result above uses the kernel phase. Ω_m comes from the spin formula and G from
H₀, r*, ħ, c, mₑ, GM_sun. Only the c1 candidate mechanism mentions "the C(r) phase cycle."
**[derived]**

### P2.2 Ω_m = 1/π and κ = 2/π under the new rate
| Quantity | Flat πρ/4 | Spherical πρ/2 | Moves? |
|---|---|---|---|
| Half-wave average over one full turn, (1/T)∫₀ᵀ max(sin kρ, 0) dρ | 0.318309886 | 0.318309886 | no **[derived]** |
| Full-wave ⟨\|cos kρ\|⟩ over one full turn (κ family) | 0.636619772 | 0.636619772 | no **[derived]** |
| Ω_m from the spin formula (G, H, R real) | 0.318310 | 0.318310 | no **[derived]** |

The full turn shortens from ρ = 8 to ρ = 4, but the average over one turn doesn't depend on
the rate. So Ω_m = 1/π and κ = 2/π don't move. **[derived]**

Hinge, not a claim of the snapshot: if the half-wave average were weighted by the kernel
magnitude |C(ρ)| over ρ ∈ [0, ∞), it would give 0.397335 (flat) → 0.342067 (spherical).
Neither value is 1/π. c1 stays open, and it now also needs the averaging to be unweighted.
**[derived]**

### P2.3 G form
G = [H₀²·r*³·√(ħc)/(π·mₑ·GM_sun)]² = 6.681117e-11, ratio to measured 1.001021. This has no
phase term, so it doesn't move. **[derived]** (inputs from `omega_and_G_check.py` **[supplied]**)

### P2.4 Eject-or-foundational test (rule sealed before any file was read)
T1 sets the constant to 1 and leaves the other inputs in SI. T2 sets it to 1 by a
consistent change of units. A constant is **ejected (chosen reference)** if the
dimensionless outputs don't change under T2. It's **foundational** if an output changes
or can't be formed. Script: `compute_part2.py` (box audit folder); every row below is **[derived]**.

| Constant | Output tested | T1 | T2 | Verdict |
|---|---|---|---|---|
| G | Ω_m | 0.318310 (G=H=R=1) | — | ejected (chosen reference): Ω_m doesn't change with G, H or R |
| H₀ | Ω_m; G_pred/G_meas | Ω_m unchanged; ratio 4.40e70 | ratio 1.001021 (time unit = 1/H₀) | ejected (chosen reference) |
| R (r*) | Ω_m; G_pred/G_meas | Ω_m unchanged | ratio 1.001021 (length unit = r*) | ejected (chosen reference) as a unit; its measured value still sets the ratio through r*⁶ |
| ħ | G_pred/G_meas | 9.49e33 | 1.001021 (mass unit = ħ·s/m²) | ejected (chosen reference) |
| c | G_pred/G_meas | 3.34e-9 | 1.001021 (time unit = 1/c) | ejected (chosen reference) |
| mₑ | G_pred/G_meas | 8.31e-61 | 1.001021 (mass unit = mₑ) | ejected (chosen reference) |
| π in the spin formula M = H²R³/(2πG) | Ω_m | 1.000 (π → 1) | n/a (pure number) | foundational: Ω_m = 1/π exists only because of this π |
| π in the G form | G_pred/G_meas | 9.880 (π → 1) | n/a (pure number) | foundational: the 99.9% match needs it |
| phase rate π/2 | Ω_m, κ | unchanged | n/a | ejected (chosen reference) for these outputs, which are rate-independent averages |

Reading the table: the dimensional constants only set the unit system. What's left is
three pure numbers: the 1/π in Ω_m, the π in the G form, and the dimensionless input
combination that gives 1.001021. **[derived]** Why the spin formula carries 2π instead of 2
(c1), and why the exponent is 2 (c2), are still open. **[asserted: open hinges carried
forward from the snapshot]**

### P2.5 Record conflicts
No number in this file moves under πρ/2. **[derived]**

### P2.6 Not used
α / 137 isn't used as a derived quantity anywhere in this Part 2. The quadratic
X² − 137X + 402 doesn't appear in this file. If it's ever cited here, it's circular,
because it returns any target number as a root.

---

## No-time strip (2026-12-09)

Everything above this line is byte-for-byte the prior text (SHA-256 `75c1fac7aa6727e171d3bc88d969b55867cdda06730f640add85bee256efff4a`, HEAD d00d3ac). This section is appended under the standing no-time rule. Rules sealed before any file read: SEALED_RULES.md (box: /workspace/egt_audit/no_time_strip/), SHA-256 `26b4676bd2a5f9688c9c9ab666743f4de04f72218cde38c90689276aadb55a2a`, 2026-12-09 05:49:44 EST. Protocol: `protocol/no_time_rule_2026-12-09.md`. Numbers: box `compute/rebuild.py` → `rebuild_out.txt`, using the inputs of `omega_and_G_check.py` [supplied].

Rule (verbatim): "Time is not a dimension, not a rate, not a duration. It is only a count of completed transfers. The speed of light is not a speed — it is a count ratio (length count over transfer count) and carries no independent physical content." Missing counts are named; no conversion is inserted.

Reference [supplied: SI 2019, exact]: s = 9 192 631 770 cesium crossings; c = 0.0326122557 m per cesium crossing (a count ratio) [derived].

### NT-d1 H₀ (a rate, 1/time)
- **Postulate:** H = ȧ/a, a fractional expansion per unit of a continuous cosmic time. As measured, H₀ = c·z/d (km/s per Mpc, with the "km/s" being c·z).
- **Strip:** c·z/d contains c only as the conversion that turns z into "km/s". Divide by c: H₀/c = z/d.
- **Count rebuild:** H₀/c = 67.4/299 792.458 = 2.248222×10⁻⁴ redshift per Mpc, and L_H = d/z = **4447.959 Mpc** (1.372497×10²⁶ m). z is a ratio of crossing counts, d is a length count, and c cancels [derived from supplied H₀ = 67.4].
- **Label:** derived reduction; the value is supplied. The 67.4 input is itself a model inference (Planck 2018), and that inference chain is not stripped here (M-d4).

### NT-d2 c
- **Postulate:** a speed. **Strip:** c = 299 792 458 m per 9 192 631 770 cesium crossings = 0.0326122557 m per cesium crossing, a definition of the meter.
- **Rebuild:** every expression in this file is a ratio of lengths of total degree 0 (NT-d4, NT-d5), so c cancels identically [derived]. This agrees with P2.4 "c: ejected (chosen reference)".

### NT-d3 G (m³·kg⁻¹·s⁻²)
- **Postulate:** a force constant with a squared time in its unit.
- **Strip, mass-free part:** GM_sun is measured from orbit counts (Kepler): GM = (2π/P)²·a³. Then r_g = GM_sun/c² = (2π)²·a³/(c·P)². With a measured as a light-crossing count N_a and P as a cesium count N_P, this gives r_g/a = (2π·N_a/N_P)², a pure count ratio. Check: 1476.63 m from AU counts (N_a = 4.587167×10¹², N_P = 2.901025×10¹⁷ cesium crossings, circular-orbit approximation) vs 1476.625 m from GM_sun [derived].
- **Strip, mass part:** the only unit-free content of G alone is G·m_e²/(ħc) = 1/N_src² = 1.751809×10⁻⁴⁵, where N_src = m_Planck/m_e = 2.389222×10²² [derived from supplied G_meas, m_e, ħ, c]. In count form, N_src is a ratio of two Compton crossing counts (m_e ↔ 1.344109×10¹⁰ Compton crossings per cesium crossing) [derived], so the cesium count cancels in N_src.
- **Label:** derived reduction; values supplied.

### NT-d4 Spin formula and Ω_m = 1/π (c-one carrier)
- **Postulate:** M = H²R³/(2πG) uses H (time) and G (time²).
- **Rebuild:** GM/c² = R³/(2π·L_H²), a length. The standard M_crit gives R³/(2·L_H²). So Ω_m = [R³/(2πL_H²)]/[R³/(2L_H²)] = 1/π. That is a ratio of two lengths, with no H, no G, no c and no time [derived arithmetic].
- **Label:** the arithmetic is derived; the spin formula itself is **asserted**.
- **c-one record:** **EJECTED as a foundation.** The half-wave 1/π inserts sin, the window [0, π] and the 1/(2π) normalization, and needs an orientation that E(A,B) = E(B,A) does not supply. The 64-step closure runs without it, and no finite step ratio equals 1/π. 1/π (+0.41σ) is not exclusive (5/16 and 1/√10 sit as close). Box report /workspace/egt_audit/hinges/c1_half_wave/c1_half_wave_2026-12-09.md, seal SHA-256 `38c748b8926f10fdd0d0e6e900fdd65045cef916218f4bac4d0c77b364b9940b` [derived; full math in that report].

### NT-d5 G form and c-two
**Correction [record]:** c-two is the "^2" exponent and the source count in the G form. It is not the kernel coefficient 1/3; the kernel coefficients 2 and 1/3 are a separate hinge.

- **Postulate (lines 31–38):** the exponent "comes from solving the self-consistency", and m_Planck/m_e is a "source count".
- **Strip 1 (the ^2):** m_Planck = √(ħc/G) ⇒ G = ħc/(m_e²·N_src²). The square is the definitional square inside m_Planck [derived]. The same relation solved with M_sun instead of GM_sun gives the exponent 2/3 (`omega_and_G_check.py` form [1]: 6.676572×10⁻¹¹, ratio 1.000340). So the exponent depends on which input carries G and is not a property of the relation [derived].
- **Strip 2 (time and c):** substitute H₀ = c/L_H, r_g = GM_sun/c² and √(ħc)/m_e. The G form [2] becomes one relation after taking the square root. G appears only on the left, inside N_src, and the right side is G-free (GM_sun measured directly):
  **N_src = π·r_g·L_H²/r*³ = r_g / (2·r_g,spin(r*))**, where r_g,spin(r*) = r*³/(2π·L_H²) is the spin-formula gravitational radius of a sphere of radius r* [derived algebra]. The length degree is 1 + 2 − 3 = 0, so the meter, the light-crossing count and c all cancel [derived].
  r* = v_wind/ω_sun is (length per cesium crossing)/(radians per cesium crossing), so the cesium count cancels and r* = length per radian [derived; input supplied].
- **Numbers [derived]:** L_H/r* = 8.906534×10¹⁴ and r*/r_g = 1.043596×10⁸, which give N_form = 2.388003×10²². N_src from G_meas is 2.389222×10²², a ratio of 0.999490 (−0.051%). The 99.9% figure (1.001021) on lines 8 and 81 is (0.999490)⁻², so the ^2 doubles the source-count residual.
- **Label:** the relation N_src = π·r_g·L_H²/r*³ is **asserted**. It is a numerical match with no derivation. Its π and its length exponents (1, 2, −3) are the H²R³/(2πG) block of the spin formula, so c-two inherits the asserted status of the spin formula that carries c-one. The "^2" itself is derived (definitional) and is no longer a separate hinge.

### NT-d6 Per-occurrence status in this file (lines above the strip)
| Line(s) | Token | Status |
|---|---|---|
| 8, 9, 62, 81 | H₀, c, ħ, GM_sun, m_Planck = √(ħc/G) | rebuilt: N_src = π·r_g·L_H²/r*³, length degree 0 (NT-d5) |
| 12–14, 22–23, 70, 92, 98 | spin formula with G, H, R | rebuilt: Ω_m as a ratio of two lengths (NT-d4) |
| 15 | "CMB-S4 (~2028)" | calendar label (a count of years), not an input; no rebuild |
| 24–29 | half-wave c-one mechanism | c-one EJECTED as a foundation (NT-d4) |
| 31–38, 104–106 | c-two exponent and source count | rebuilt: ^2 definitional; relation asserted (NT-d5) |
| 45 | 2.725 K | rebuilt in theory/cmb_bubble_overlap_2026-12-09.md NT-b1: θ_Cs = 6.176663 thermal crossings per cesium crossing; missing count M-b1 |
| 65, 73, 100 | "rate" (phase rate π/2) | not time: phase per unit ρ |
| 93, 96 | "time unit = 1/H₀", "time unit = 1/c" | stripped: T2 reads as choosing L_H, or the light-crossing count, as the length reference. The ejection verdicts are unchanged |
| 95 | "mass unit = ħ·s/m²" | stripped: s → 9 192 631 770 cesium crossings; a definitional unit choice, ejection unchanged |

### NT-d7 Missing counts (not replaced by any conversion)
- **M-d1:** a framework count giving L_H/r* = 8.906534×10¹⁴.
- **M-d2:** a framework count giving r*/r_g = 1.043596×10⁸ (equivalently the orbit count ratio (2π·N_a/N_P)² for the solar reference).
- **M-d3:** a count derivation of N_src = 2.389222×10²² from the two-rock axiom.
- **M-d4:** a model-free distance-to-redshift count behind H₀ = 67.4. The supplied value is a ΛCDM fit, and its internal chain uses a cosmic time parameter that is not stripped here.
- **M-d5:** a derivation of the spin formula's 2π (c-one, ejected as a foundation; asserted).

### NT-d8 Record conflicts
- **R1** Line 11 ("a genuine prediction") and line 35 ("the exponent … comes from solving the self-consistency"). After the strip, the exponent is definitional, and the content is one asserted length-ratio relation matched to −0.051% [derived].
- **R2** P2.4 line 105 lists "why the exponent is 2 (c2)" as open. The 2 is now derived as definitional, and the open part moves to the spin block (M-d5).
- **R3** The P2.4 ejection verdicts for G, H₀, c, ħ agree with the strip: each is a chosen reference or a definition, and none survives as independent content [derived].
- No number above the strip moves: Ω_m = 0.318310, G_pred/G_meas = 1.001021, κ = 2/π [derived].
- α/137 is not used. The quadratic X² − 137X + 402 does not appear; if it is ever cited, it is circular, because it returns any target number as a root. λ = 0.001 [asserted] is not used.

---

## No-time strip, round 2 (t94u, 2026-12-09)

Everything above this line is byte-for-byte the 61b7f1e text (SHA-256 `f64791d69c53e41bd0ec4b3ff8b248cf76bd82351c99dbd8ceae0f13a4f7e65f`). Rules sealed before any file read: box /workspace/egt_audit/no_time_strip/round2/SEALED_RULES.md, SHA-256 `a494e738798b336840d3640b76c26ce21a137e36d3422b0676c261eea87094fc`, 2026-12-09 06:00:21 EST. Governing protocol: `audit/no-time-rule-2026-12-09.md` (supersedes `protocol/no_time_rule_2026-12-09.md`). Numbers: box round2/compute_r2.py → compute_r2_out.txt, inputs as in `omega_and_G_check.py` [supplied]. This section is appended in two commits: part A (cosmology findings, NT2-d1…NT2-d4) and part B (c-two rebuild, NT2-d5…).

Rule (t94u, verbatim, excerpt): "time is a chosen reference count, c is a ratio of two completion counts — then rebuild from counts only. No time factor, no c, no velocity dimension survives into any final expression."

### Part A — cosmology findings

#### NT2-d1 Per final expression
| # | Expression (round 1) | Verdict | Rebuild / reason | Label |
|---|---|---|---|---|
| 1 | "c = 0.0326122557 m per cesium crossing (a count ratio)" (reference line; NT-d2) | **fixed → unit definition** | c ≡ N_m/N_Cs = 299 792 458/9 192 631 770 = 0.0326122557 meter-reference completions per cesium completion (dimensionless). A unit definition, not a final expression | derived (exact arithmetic on two definitions) |
| 2 | H₀/c = z/d = 2.248222×10⁻⁴ redshift per Mpc | **fixed** | Postulate: H₀ = c·z/d, the "km/s" being c·z. The published 67.4 km s⁻¹ Mpc⁻¹ already contains the factor 299 792.458 that turned z into km/s; dividing it out removes a conversion and inserts none. **Final expression: L_H ≡ d/z = 4447.959 Mpc** (1.372497×10²⁶ m), a length-reference count per unit redshift. It enters below only as the length ratio L_H/r* | derived reduction; H₀ = 67.4 supplied |
| 3 | r_g = GM_sun/c² = 1476.625 m | **fixed** | Postulate: Kepler GM = (2π/P)²a³ [supplied, circular orbit]. Count form: **r_g/a = (2π·N_a/N_P)²**, N_a = cesium crossings for light to traverse a, N_P = cesium crossings per orbit. 2π·N_a/N_P = (crossings for light to traverse the orbit circumference)/(crossings per orbit), a ratio of two completion counts (the v/c ratio), so velocity, c and the cesium count all cancel. N_a = 4.587167×10¹², N_P = 2.901025×10¹⁷ → r_g/a = **9.870658×10⁻⁹**; r_g = 1476.6294 m. The GM_sun route gives 1476.6250 m; the ratio 1.00000293 is the Earth's mass in Kepler's law (M_sun + M_earth, M_earth/M_sun ≈ 3.0×10⁻⁶) | derived; AU and sidereal year supplied |
| 4 | Ω_m = [R³/(2πL_H²)]/[R³/(2L_H²)] = 1/π, written via "GM/c² = R³/(2π·L_H²)" | **fixed (form); result compliant** | Write r_g,spin(R) ≡ R³/(2π·L_H²) and r_g,crit(R) ≡ R³/(2·L_H²), both length counts; Ω_m = r_g,spin/r_g,crit = 1/π. No H, G, c or time in the final expression | arithmetic derived; spin formula **asserted**; c-one EJECTED (unchanged) |
| 5 | r* = v_wind/ω_sun = 1.541×10¹¹ m | **compliant** | (length-reference completions per cesium completion)/(radians per cesium completion) = length per radian; velocity appears only in the supplied source and cancels | derived; input supplied |
| 6 | L_H/r* = 8.906534×10¹⁴; r*/r_g = 1.043596×10⁸ (GM route), 1.043593×10⁸ (count route) | **compliant** | length ratios, degree 0 | derived |
| 7 | "Compton crossings per cesium crossing = 1.344109×10¹⁰" computed as m_e·c²/(h·Δν_Cs) | **fixed (form)** | Final expression: ν_C/Δν_Cs, a ratio of two crossing counts (electron rest quantum over cesium quantum). The c² in m_e·c²/h converts the SI kilogram, itself defined from h, the meter (c) and the cesium count, back to crossings; by SI construction it cancels. The value is unchanged | derived; m_e supplied |

#### NT2-d2 Missing counts (part A)
- M-d4 (unchanged): model-free distance-to-redshift count pairs behind H₀ = 67.4 (a ΛCDM fit whose internal chain uses a cosmic time parameter, not stripped here).
- M-d1 (unchanged): a framework count giving L_H/r*.
- M-d5 (unchanged): a derivation of the spin formula's 2π.

#### NT2-d3 Record conflicts against round 1 (part A)
- **R2-1** Round 1 reference line and NT-d2 stated c in m per cesium crossing (velocity-dimensioned). Round 2: dimensionless N_m/N_Cs, unit definition only.
- **R2-2** Round 1 NT-d1 headline "H₀/c = 67.4/299 792.458 = 2.248222×10⁻⁴" kept H₀ and c in the expression. Round 2's final expression is L_H = d/z.
- **R2-3** Round 1 NT-d3 gave r_g = GM_sun/c² as the length; round 2's final is r_g/a = (2πN_a/N_P)². Round 1 quoted "1476.63 m vs 1476.625 m" without the source of the 3×10⁻⁶ difference; round 2 identifies it as M_earth/M_sun.
- **R2-4** Round 1 M-d2 said r*/r_g is "equivalently the orbit count ratio (2π·N_a/N_P)²". Exact form: r*/r_g = (r*/a)·(2π·N_a/N_P)⁻², with r*/a = 1.030095 (a/r* = 0.970784), because r* ≠ a.
- **R2-5** Round 1 NT-d4 wrote the spin result through "GM/c²"; round 2 writes it through r_g,spin and r_g,crit.
- No number moves: L_H = 4447.959 Mpc, Ω_m = 1/π = 0.318310, L_H/r* = 8.906534×10¹⁴ [derived].
- α/137 is not used. The quadratic X² − 137X + 402 does not appear. λ = 0.001 [asserted] is not used.

### Part B — c-two rebuild (G form, N_src)

#### NT2-d5 Per final expression
| # | Expression (round 1) | Verdict | Rebuild / reason | Label |
|---|---|---|---|---|
| 1 | N_src = m_P/m_e with m_P = √(ħc/G) = 2.389222×10²² | **fixed** | N_src² = ħc/(G·m_e²) = [ħ/(m_e·c)] / [G·m_e/c²] = **λ̄_C / r_g,e**, the reduced Compton wavelength of the electron over the electron's gravitational radius. **N_src = √(λ̄_C / r_g,e)**, a ratio of two lengths (degree 0); no c, no time, no velocity. λ̄_C = 3.8615926796×10⁻¹³ m, r_g,e = 6.764774×10⁻⁵⁸ m → N_src² = 5.708384×10⁴⁴, N_src = 2.389222×10²² | identity derived; values supplied (CODATA 2018 m_e, ħ, G) |
| 2 | G·m_e²/(ħc) = 1/N_src² = 1.751809×10⁻⁴⁵ | **fixed** | = r_g,e/λ̄_C = 1.751809×10⁻⁴⁵, a length ratio | derived |
| 3 | G form [2]: G = [H₀²·r*³·√(ħc)/(π·m_e·GM_sun)]² = 6.681117×10⁻¹¹ | **fixed** | G in m³ kg⁻¹ s⁻² is not a final expression. The c-free content is the relation **N_src = N_form**, N_form ≡ π·(r_g/a)·(a/r*)·(L_H/r*)², every factor a length ratio. Count route (r_g/a = (2πN_a/N_P)²): N_form = 2.388010×10²²; GM_sun route: 2.388003×10²² | relation **asserted** (numerical match, no derivation); arithmetic derived |
| 4 | G_pred/G_meas = 1.001021 | **compliant (restated)** | = (N_form/N_src)⁻², dimensionless. N_form/N_src = 0.999490 (GM route), 0.999493 (count route) | derived |
| 5 | Exponent "^2" | **compliant** | the definitional square inside m_P (round 1, unchanged); not a separate hinge | derived |
| 6 | Form [1] with exponent 2/3 (uses M_sun in kg) | **excluded** | M_sun in kg = GM_sun/G_meas carries G (s⁻²). Not a final expression | derived (exclusion) |

#### NT2-d6 What the measured side still needs (missing count)
- The identity N_src = √(λ̄_C/r_g,e) removes c and time from the expression. The **value** 2.389222×10²² is still computed from G_meas, whose SI unit carries s⁻² (Cavendish-type torsion periods and kilogram masses). λ̄_C is measurable as a length (Compton shift); r_g,e is not measured directly.
- **MISSING COUNT M2-d3a:** the electron's gravitational radius as a length count, r_g,e/λ̄_C, equivalently M_sun/m_e (through G_meas: 2.182815×10⁶⁰) or (lab mass)/m_e paired with that lab mass's gravitational radius from period counts, obtained without passing through G in SI units. Not present in the record. Not inserted.
- M-d2 (restated): a framework count for r*/r_g. M-d3 (unchanged): a derivation of N_src from the two-rock axiom.

#### NT2-d7 Record conflicts against round 1 (part B)
- **R2-6** Round 1 NT-d3/NT-d5 used m_P = √(ħc/G) and G·m_e²/(ħc) with c explicit. Round 2: N_src = √(λ̄_C/r_g,e), r_g,e/λ̄_C.
- **R2-7** Round 1 NT-d3 called N_src "a ratio of two Compton crossing counts" without stating the Planck-side count needs G. Round 2 names that as M2-d3a.
- **R2-8** Round 1 NT-d5 wrote N_form = π·r_g·L_H²/r*³ with r_g from GM_sun/c². Round 2 writes it as a product of length ratios with r_g/a from counts; the count route moves N_form/N_src from 0.999490 to 0.999493 (the M_earth/M_sun term). Both are reported.
- No headline number moves: N_src = 2.389222×10²², G_pred/G_meas = 1.001021, −0.051% residual [derived]. The relation stays **asserted** and inherits the spin-formula hinge (c-one ejected as a foundation).
- α/137 is not used. The quadratic X² − 137X + 402 does not appear. λ = 0.001 [asserted] is not used.
