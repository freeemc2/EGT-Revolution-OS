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
