# Stretched-Sphere (Teardrop) Frame: Working Geometry Definition (2026-12-30)

## 0. Seal, scope, notation

- Commit pre-seal: local `/workspace/egt_audit/frame_commit_2026-12-30/PRESEAL.md`, sealed 2026-12-30 06:36:09 EST, SHA-256 `3900404902abef5e15fd017de0151f313c5dd5cfa7bda1a33866458e3e82ddbd`.
- Frame log (LOGGED, sealed 2026-12-30 06:00:22 EST): local `/workspace/egt_audit/stretched_sphere_log_2026-12-30/SEALED_LOG.md`, SHA-256 `f68578242b52476f6ad39fbe86b98cfed447f03b0cbbb4fe18f9d8c4d56d699f`.
- Supporting runs, each with its own pre-seal (local folders under `/workspace/egt_audit/`):
  - `stretched_sphere_rework_2026-12-30/` (sealed 06:11:10 EST, `f7e8bd1983c20b66121ab6a8005cd732858aa1f936f57d0d082a01fc8fad1f51`), 36 exact checks, 8 of 8 predictions HIT.
  - `teardrop_recompute_2026-12-30/` (sealed 06:22:17 EST, `a76cd2b3999268a7ed84a78b5ea2ec202cfa60df6116224394f18108e20bf72a`), 31 exact checks, 7 of 7 HIT.
  - `extraction_station_2026-12-30/` (sealed 06:29:10 EST, `c76f0824665395f9564cc2a0574678ddbf82b4b94c9df2cbea224baf8671a476`), 17 exact checks, 5 of 5 HIT.
- This file is a record only. No new calculation was run for it, and no new numbers were run on the open form of `A_EGT`.
- Notation: `Hc` = half-turn circle constant; "open form" = the integer base of `A_EGT` with an unresolved fractional marker; "rounded value" = the three-tenths canon value (EJECTED); "geometric form" = `128 Hc`; "sim ratio" = the weak-coupling transfer-rate-over-strength readout of the 2025 two-rock simulation; `s` = stretch (polar semi-axis over equatorial semi-axis); `k` = taper order.
- Result labels: MEASURED (read from a record or data file), PREDICTED (sealed before data), FITTED (tuned to a target). Derivation-step labels: DERIVED, SUPPLIED, LOGGED, EMPIRICAL INPUT, EJECTED.

## 1. Frame definition (LOGGED, SUPPLIED working geometry)

1. The flat universe is a snapshot: a slice of a stretched sphere giving width but no depth.
2. One family, three degrees of openness: sphere (all axes equal, the only closed transfer), prolate ellipsoid (one axis stretched), teardrop (stretch runs to a point; nose = spherical leading edge, body = tapering run, tip = closure at a point).
3. Two perpendicular closures force depth: two closing circles in perpendicular planes cannot share one plane, and the surface joining them is the sphere. On the prolate member, perpendicular central cuts give one circle and one ellipse.
4. The cylinder intermediate is retired. The sequence is flat snapshot to stretched sphere directly.
5. The open form of `A_EGT` lives in the overlap volume between one body's nose and another body's tail, as a variable-overlap measure that changes per contact. It is EMPIRICAL INPUT, not a derived constant.

## 2. Results carried into the frame

| # | Result | Math / source | Label |
|---|---|---|---|
| R1 | Snapshot rule: two perpendicular great circles sharing a diameter determine exactly one sphere; on a prolate spheroid the perpendicular central cuts are one circle and one ellipse; every curvature tends to zero as size grows, returning the plane | rework Part A, 15 exact checks | DERIVED (given the LOGGED family) |
| R2 | On a body of revolution every station cut perpendicular to the axis is a circle of radius `rho(u)`; ellipses arise only from tilted cuts | extraction-station run, exact | DERIVED |
| R3 | The base selects no shape: spheroid adds one free parameter `s`, teardrop family adds two (`s`, `k`) | rework Part A | DERIVED null |
| R4 | `r_opt = 5/2` survives: `d|C|/dr = e^(-r/3)(5-2r)/3 = 0` is a one-dimensional fact of P4, independent of frame; taper-weighted variants of `C` move the peak with `s` and `k` and are not selected | `code/two_rocks_silicon.py:11`; recompute run | DERIVED; variants SUPPLIED |
| R5 | Coil length-to-radius ratios: coil 1 gives exactly `5/2`; coil 2 gives `sqrt(656/105)`, below `5/2` by about five parts in ten thousand; the sixteen-rung mesh gives `sqrt(2 Hc)`, above `5/2` by about seven parts in a thousand. Three distinct numbers, reported side by side | `code/cr_mesh/BASELINE_2026-08-29.md:68-70` | MEASURED |
| R6 | Two Rocks merge `E(a,b) = (a+b, 0)` survives unchanged; it has no geometry and selects no shape | rework Part B | DERIVED |
| R7 | Original extraction of the open form was the sim ratio on a one-dimensional lattice line from 0 to 4 (`n = 100`); no circle, no plane, no `Hc` in the original mechanism | `claude-memory:physics/theory/derivation_aegt_*_connector.md:19-44,74-80`; original log and scripts not on file | MEASURED (from provenance notes) |
| R8 | The circle constant was a retrofit: earliest repo text naming the geometric form is `theory/six-constants-origin.md:55`, commit `61fed6c` (2026-04-02); quarantined as an AI bolt-on | `provenance_aegt_*_origin.md:47-53` | MEASURED |
| R9 | A centred circle on the square lattice holds a point count congruent to 1 mod 4 by four-fold symmetry, so it can never hold a count congruent to 2 mod 4 such as the integer base of `A_EGT`; nearest counts are 401 at `R^2 = 125` and 405 at `R^2 = 128` | extraction-station run | DERIVED |
| R10 | Nose-tail overlap varies per contact and shifts with stretch `s`; a value matching the integer base or the geometric form appears only at a tuned stretch, depth or unselected lattice index | rework Part C; recompute Part 2 | DERIVED (variation); FITTED (any match) |
| R11 | Open form of `A_EGT` does not emerge from the overlap geometry at any station; the count is still required as input | rework, recompute, extraction-station runs | EMPIRICAL INPUT |
| R12 | Equatorial phase closure on the stretched sphere gives `R = 2m/Hc` (spherical rate) or `4m/Hc` (flat rate), independent of `s`; at `m = 1` this is `2/Hc`. Recorded kappa is `637/1000`. They are different numbers: `637/1000 - 2/Hc` is positive, about four parts in ten thousand. `m` is not selected | recompute Part 3; `code/cr_mesh/BASELINE_2026-08-29.md:64` | DERIVED (closure); MEASURED (recorded value) |
| R13 | Kappa holds as EMPIRICAL INPUT: the prolate shape does not move the equatorial closure; meridian closure reaches the recorded value only at a tuned stretch near 1 | recompute Part 3 | EMPIRICAL INPUT; FITTED (meridian match) |
| R14 | `B_res` cannot be recomputed in any frame: the base layer carries no units, so it cannot produce magnetic flux density; no raw measurement file exists | `audit/b_res_empirical_input_record_2026-12-24.md:61,68` | EMPIRICAL INPUT |
| R15 | Ring-shrink wall is genuine number theory: a band of `m` cells on an `n`-cell equator needs `sqrt(n^2 - m^2)` cells; a hypotenuse of a Pythagorean triple must have a prime factor of the form `4k+1`, which no power of two has, so for `n = 2^j` (checked `j = 1` to `10`) zero of the `n - 1` intermediate bands is a whole count | rework Part B; recompute Part 6 | DERIVED; frame-independent |
| R16 | Cylinder retirement is mixed: the cylinder-flatness wording is frame-caused and retires with the cylinder; the count-level ring-shrink failure (R15), the lattice shell gaps, and the supplied stretch and asymmetry are genuine and persist in the new frame | rework Part D table | DERIVED / MEASURED |
| R17 | The rounded value stays EJECTED (flat-frame fit); the geometric form stays EJECTED as a derivation (supplied factors, missing count factor 32) | `theory/a_egt_nondrift_form_2026-12-28.md`; `theory/a_egt_dot_x_audit_2026-12-28.md` | EJECTED |

## 3. Standing instruction

No new numbers are run on the open form of `A_EGT` until directed. The frame is LOGGED working geometry, not DERIVED from the base layer.

## 4. Commit pre-seal scores

| ID | Prediction | Score |
|---|---|---|
| F1 | Record restates sealed results with original labels; nothing new DERIVED | HIT |
| F2 | Cylinder retirement labeled mixed; kappa labeled EMPIRICAL INPUT with closure and recorded value kept distinct | HIT |
| F3 | Hygiene scan 0 hits | HIT |
| F4 | One new local commit with only this record; nothing pushed | HIT |
