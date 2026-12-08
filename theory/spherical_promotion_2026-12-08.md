# Spherical promotion record — 2026-12-08

**Date:** 2026-12-08
**Author:** Brian Tice Sr. (EGT / Two Rocks), record assembled by Tempo

**Labels:** [derived] · [sealed-prediction] · [measured] · [null] · [asserted] · [supplied]

---

## SEALED ASSUMPTIONS

1. The spherical phase rate φ = πρ/2 is the working law, pending bench confirmation. [asserted]
2. The solar-wind-to-ρ mapping is asserted, not derived. [asserted]
3. The 220 Ω floor is hardware-verified. [supplied (Brian)]

---

## 1. Spherical promotion of C(ρ)

- The flat-frame phase rate πρ/4 is retired. [supplied]
- The spherical rate is πρ/2. [supplied]
- Landmarks: quarter-turn at ρ = 1, half-turn at ρ = 2, full turn at ρ = 4. [supplied] Check: πρ/2 at ρ = 1, 2, 4 gives π/2, π, 2π. [derived]
- The ρ = 2-as-quarter-turn label was a stale flat-frame anchor — struck and replaced with ρ = 1. [supplied]
- The lobe cascade: lobe at 0.25, quarter-turn at 1, half-turn at 2, full turn at 4, each a clean factor of four (0.25 × 4 = 1; 1 × 4 = 2; 2 × 4 = 4). [supplied]

## 2. Ring rebuild

- 32 steps per half-cycle (not 16). [supplied]
- 32 × 32 = 1024 pairings (not 256). [derived] (arithmetic)
- The 16-step ring and 256 pairings were flat-frame artifacts of the doubled phase rate. [asserted]

## 3. Four-oh-two lens derivation

- 1024 × π/8 = 402.12 (128π = 402.1239). [derived] (arithmetic)
- The one-eighth lobe width is the polar cap from the pole to ρ = 0.25 (the unfinished rotation zone). [asserted]
- Two shells of radius 32, centers 62 apart (unit intrusion depth = 1 = the quarter-turn radius), lens surface = 4π × 32 × 1 = 402.12. [supplied] Arithmetic: 4π × 32 = 402.1239. [derived]
- The flat-frame 256 × π/2 version is retired. [supplied]
- The Bohmian postulate is retired — the arc's solid angle carries what it stood in for. [asserted]

## 4. Four hinges closed

- (a) Lobe width = π/8, derived from the phase-rate doubling cascade. [derived] (Brian) Check: πρ/2 at ρ = 0.25 gives π/8. [derived]
- (b) Unit intrusion depth = 1, derived as the quarter-turn radius. [derived] (Brian)
- (c) Nesting termination at powers of two (ρ = 4, 8, 16, 32, 64...), each shell defined by completed rotation count, forced because a shell can't be both 8-turns and 16-turns at one radius. [asserted]
- (d) Integer generation on the floor — below the pole, inversion through zero-extent point, N crossings give 2^N − 1 (Mersenne), the lens overlap rule. [asserted]

## 5. 137 killed

- 137 killed: flat-frame artifact. [asserted]
- Every geometry producing 137 assumed a closed discrete surface (compact dimension, Brillouin zone, discrete root system). [asserted]
- The sphere closes by shape — no count needed. [asserted]
- Scaffolding hypothesis confirmed: 137 appears because of shared upstream boundedness assumption, not dimensional. [asserted]

## 6. Hydrogen-through-uranium

- Spherical C(ρ) ran smooth from hydrogen (2.15) to uranium (2.58), peak 2.61 at ρ = 2.5. [supplied]
- No break at iron. [supplied]
- The flat-plane iron wall was a projection artifact. [asserted]
- Binding-energy peak at 8.79 MeV does not correspond to any C(ρ) extremum. [supplied]
- Cap fraction per proton drops steadily from helium onward. [supplied]

## 7. Bench sweep results (December 7–8)

- Coarse 0–60 Hz sweep, 84 frequencies, three channels. [measured]
- Five negative pull-down zones identified. [supplied]
- Fine sweeps: 2 Hz zone (1.0–3.0 @ 0.1), 4 Hz zone (3.0–5.0 @ 0.1), 6 Hz zone (5.0–7.0 @ 0.1), 50.8 Hz zone (50.50–51.10 @ 0.05), 51.6 Hz zone (51.30–51.90 @ 0.05). [measured] (zone windows in the fine-sweep JSON)
- Regime change at 3.9 Hz: c0 std jumps 5× (6k→30k), c2 std collapses to ~190, c0 goes deeply negative on both ON and OFF. Same signature in 50–52 Hz zone. [measured] (fine-sweep JSON: at 3.8 Hz c0 ON std 6012; at 3.9 Hz c0 ON std 30395, c2 ON std 187)
- 51.3 Hz = highest ON in entire sweep (c0 = 5031, c1 = 5371, c2 = 5062). [measured] (coarse 84-point file, on_mean)
- 51.6 Hz = deepest pull-down (c0 = −967, c1 = −495, c2 = −960), ~6000-count swing in 0.3 Hz. [measured] (coarse 84-point file, on_mean; 5031 − (−967) = 5998)
- 54 Hz second highest (5099 / 5369 / 5217). [measured] (coarse 84-point file, on_mean)
- 220 Ω resistor in series with pot: at pot zero branches read 220.5 / 220.4 / 220.3 Ω. [supplied]
- Pre- and post-resistor runs are different circuits, must not be pooled. [supplied]
- TinySA ULTRA on COM6 sweeping 22.9–23.15 MHz, floor ~−71 dBm, peak −66.0 dBm at 23.022 MHz. [supplied]
- Data files: `freq_sweep_0_60hz_20261207_222754/` and the fine-sweep JSON (`freq_pulldown_fine_20261207_224141/freq_pulldown_fine.json`). [measured]

## 8. Sealed public-data tests (all null or underpowered)

- Pulsar DM residuals (NANOGrav 15-year, four sources) — no quarter/half/full-turn walk under either solar-wind-to-ρ mapping (z = 0.91, −2.80). [sealed-prediction] [null]
- Schumann drift (Drozdovo) — CME week 0.180 Hz higher but mostly pre-existing seasonal; slope 6.9×–6900× predictions. [supplied]
- e-CALLISTO type-III — undetermined, file-boundary cutoffs. [supplied]
- GNSS-R / CYGNSS — blocked on Earthdata token. [supplied] (blocked, not tested)
- Solar-wind-to-ρ mapping remains ASSERTED, not derived. [asserted]

## 9. Tempo's error catches

- 4π × 32 is circumference product not surface area (real surface at ρ = 32 is 4π × 32² ≈ 12868). [derived]
- Volume-to-surface = 1/3 only at ρ = 1 not everywhere. [derived]
- Phase law self-contradiction (πρ/2 gives half-turn at ρ = 2 not quarter) — fixed by retiring ρ = 2 quarter-turn label. [derived]

## 10. Teensy firmware audit

- No changes needed, plain data streamer, no C(r) phase math in firmware. [derived]
- Host-side π/8 binning is the only swap point for the 32-step ring. [derived]

## 11. Config notes already in journal

- 220 Ω resistor series with pot. [supplied]
- C(ρ) = λ(1 + 2ρ) e^(−ρ/3) e^(iπρ/2), λ = 0.001 is canon. [supplied] (kernel (1 + 2ρ)e^(−ρ/3): canon; phase πρ/2: supplied)
- Flat πr/4 retired. [supplied]

---

## Record conflicts (factual, with sources)

- **Item 3 vs item 9:** 4π × 32 × 1 = 402.12 is 4πR·(depth 1). The sphere area at ρ = 32 is 4π·32² ≈ 12,868; 128π equals the area at ρ = √32. Source: TEM-20 audit, `/workspace/egt_audit/spherical_h_fe/SPHERICAL_H_FE_REDERIVATION.md` §3. [derived]
- **Item 7, sealed 84-point pass:** scored ON−OFF at 51.6 Hz: c0 −1836, c1 −1739, c2 −1913 counts; z_loc −2.19 / −2.26 / −2.28; below the sealed −3σ bar. Source: `/workspace/egt_audit/sweep_negatives/REPORT.md`, seal 56b40925…c958. [measured] [sealed-prediction]
- **Item 7, fine-zone pass:** 51.6 Hz did not reproduce (mean z −0.007). No p-values computable (empty null pool). Regime change starts at 3.9 Hz. Source: `/workspace/egt_audit/sweep_negatives/passB/REPORT.md`, seal 860bbcf3…caff4. [measured]
- **Item 7, resistor placement:** the sweep file metadata records "220 ohm in series with pot on c0", with c0 = 1100 Ω (220 Ω series + 880 Ω pot) and c1/c2 = 220 Ω fixed. Source: `freq_sweep_0_60hz_20261207_222754/freq_sweep_0_60hz.json` metadata (box copy `/workspace/egt_audit/sweep_negatives/data/`). [measured]
- **Item 7, branch floor:** the 220.5 / 220.4 / 220.3 Ω values in Tempo's bench model were derived as 220 + winding DCR (0.5 / 0.4 / 0.3 Ω), not measured. Source: `/workspace/egt_audit/bench_model/BENCH_MODEL_three_coil.md`. [derived]
- **Item 7, Brian's values:** 51.3 Hz ON 5031 / 5371 / 5062, 51.6 Hz ON −967 / −495 / −960 and 54 Hz ON 5099 / 5369 / 5217 match the coarse 84-point file `on_mean`. They are not in the fine-sweep scored output `/workspace/egt_audit/sweep_negatives/passB/out/passB_points.csv` (columns are ON−OFF; fine-sweep JSON at 51.6 Hz: ON c0 −1382, c1 95, c2 30; ON−OFF c0 +5772, c1 +60, c2 −10). [measured]
- **Item 8, pulsars:** the Dec 7 pass-2 sealed test (I-LOFAR + InPTA 2024 epochs, amplitude rule δX = X_conv·Re C) was UNDERPOWERED: â = −88.8 ± 66.3, separation 0.015σ. The type III re-run on stitched files was undetermined, with 0 candidates. Source: `/workspace/egt_audit/spherical_phase_walk/pass2/REPORT.md`, seal 68d76a68…2415. [sealed-prediction]
- **Item 8, Schumann Drozdovo:** not run by Tempo. [supplied]
- **Item 6:** the source paper and the sphere session were not found in any reachable location (TEM-20, `/workspace/egt_audit/spherical_h_fe/`). The peak at ρ = 2.5: r_opt = 2.5 is a fixed input, not derived. (1 + 2ρ)e^(−ρ/3) at ρ = 2.5 = 2.608 without λ. [supplied]
- **Item 2:** the repo has no definition of the 32-step ring. Host code currently bins on a π/8 ladder: 16 rungs per full turn, 8 per half-cycle. Source: `/workspace/egt_audit/teensy_phase_audit/REPORT.md`. [derived]
- **Item 11 / λ:** a memory note dated 2026-12-08 records Brian disowning λ = 0.001 as unknown, possibly inserted by another AI. Item 11 calls it canon. Both are recorded; Brian rules.
- **Item 4(c):** "quarter at ρ = 1, full at ρ = 4" puts the full turns at ρ = 4, 8, 12, 16…. Powers of two is a subset, stated as an asserted selection rule. [derived] / [asserted]
